"""Apply the current §4 publication rules to locally archived blind grades.

    python3 -I scripts/prepare_wave_publication.py GRADING_DIR/wave31-regrade [--write]
    python3 -I scripts/prepare_wave_publication.py GRADING_DIR/wave32 [--write]
    python3 -I scripts/prepare_wave_publication.py GRADING_DIR/wave32 --failed-contested [--write]

Default: verify the inputs and existing destinations and report counts. --write
updates the appropriate contested queue and installs RUN/publication.json last. Repeating
the command checks the same evidence. Historical gates and returns stay intact.
"""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from tempfile import NamedTemporaryFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_wave_gate as gate
import tholkappiyam_frame_release as frame
from check_wave_gate import link_id, read_json, require
from make_sangam_packets import BRIEF


def digest(data):
    return hashlib.sha256(data).hexdigest()


def identity(row):
    return {key: row[key] for key in ('a', 'b', 'type')}


def production_sessions(run):
    sessions = {}
    for manifest in gate.run_models(run).values():
        for session in manifest.get('grader_sessions', []):
            if 'uses' in session and 'production' not in session['uses']:
                continue
            sid = session.get('session_id')
            require(isinstance(sid, str) and sid, f'{run}: missing production session ID')
            require(sid not in sessions or sessions[sid] == session,
                    f'{run}: conflicting evidence for session {sid}')
            sessions[sid] = session
    return sessions


def packet_blocks(data, links):
    parts = re.split(r'(?m)(?=^#{1,2} )', data.decode('utf-8'))
    blocks = [part for part in parts if part.startswith('## LINK ')]
    require(len(links) == len(blocks), 'sealed packet link count differs from key')
    for link, block in zip(links, blocks):
        head = [f"## LINK {link['a']} -> {link['b']} type={link['type'].upper()}",
                f"Note: {link['note']}", f"Teaches: {link['teaches']}"]
        if 'item' in link:
            head.append(f"Item: {link['item']} (item {link['item']} of {link['a']}'s marked items)")
        if 'list_adds' in link:
            head.append(f"List adds: {link['list_adds']}")
        if isinstance(link.get('gains'), dict):
            head.append(f"Gains: epic side: {link['gains'].get('a')} | other side: {link['gains'].get('b')}")
        passages = list(re.finditer(r'(?m)^### ([^ \n]+)(?: |$)', block))
        require([m[1].removesuffix(':') for m in passages] == [link['a'], link['b']],
                f'expected both sealed passage headings for {link_id(link)}')
        require(block[:passages[0].start()] == '\n'.join(head) + '\n\n',
                f'sealed claim differs from key for {link_id(link)}')
        for match, end in zip(passages, [passages[1].start(), len(block)]):
            require(re.search(r'(?m)^(?:Tamil: | *\d+ +)[^\n]*[\u0b80-\u0bff]',
                              block[match.end():end]), f'missing Tamil passage for {match[1]}')
    return blocks


def read_round(run, session_ids, required_gate='pass', result=None, *, frame_ballots=None):
    if result is None:
        result = gate.wave_gate(run, history_root=run.parent)
    require(result['status'] == required_gate,
            f"{run.name}: current gate is {result['status']}: {result.get('problems', result.get('criteria'))}")
    checked, verified, _, hashes = gate.read_round(run, frame_ballots=frame_ballots)
    require(checked['status'] != 'incomplete', f"{run}: original ballots differ from the gate")
    by_slot = {(row['packet'], row['order']): row for row in verified}
    sessions = production_sessions(run)
    used = set()
    rows, controls, evidence = {}, set(), {}
    keys = [run / 'key.json'] if (run / 'key.json').exists() else sorted(run.glob('*/key.json'))
    for key in keys:
        directory = key.parent
        packets = gate.packet_keys(key)
        seals = read_json(directory / 'blind-inputs.json')
        require(isinstance(seals, dict) and set(seals) == {f'packet_{n}.md' for n in packets},
                f'{directory}: blind-input manifest and key cover different packets')
        evidence[key.relative_to(run).as_posix()] = digest(key.read_bytes())
        for number, parts in sorted(packets.items()):
            packet_file = directory / f'packet_{number}.md'
            packet = packet_file.relative_to(run).as_posix()
            seal = seals[packet_file.name]
            brief_names = [Path(path).name for path in BRIEF.values() if Path(path).name in seal]
            require(len(brief_names) == 1 and set(seal) == {packet_file.name, *brief_names},
                    f'{packet}: expected just the sealed packet and grader brief')
            brief_name, = brief_names
            brief = brief_name.removesuffix('-grader-brief.md')
            brief_file = directory / 'briefs' / brief_name
            if not brief_file.exists():
                brief_file = run / 'briefs' / brief_name
            data = packet_file.read_bytes()
            require(digest(data) == seal[packet_file.name] and digest(brief_file.read_bytes()) == seal[brief_name],
                    f'{packet}: sealed packet or grader brief hash differs')
            evidence[packet] = seal[packet_file.name]
            evidence[brief_file.relative_to(run).as_posix()] = seal[brief_name]
            kind = next((r.get('fieldset', 'akam') for r in parts['B']), 'akam')
            if parts['B']:
                require({'akam':'sangam','narrative':'epic','frame':'tholkappiyam'}.get(kind,kind) == brief,
                        f'{packet}: grader brief differs from field set')
            links = parts['A']
            if brief == 'tholkappiyam':
                require(all(row['kind'] == 'calibration' and
                            all(not row[end].startswith('tholkappiyam:') for end in ('a', 'b')) for row in links),
                        f'{packet}: grammar Part A must contain literary controls only')
            blocks = packet_blocks(data, links)
            returns = {}
            for role in gate.ROLES:
                path = directory / 'graded' / f'{packet_file.stem}.{role}.json'
                match = [s for s in sessions.values() if s.get('role') == role and s.get('packet') == number
                         and s.get('input_sha256') == seal]
                require(len(match) == 1, f'{packet}/{role}: need one matching production session')
                session, = match
                sid = session['session_id']
                require(sid not in used and sid not in session_ids, f'reused grading session {sid}')
                require(session.get('reported_model') == gate.PAIR[role]
                        and session.get('effort') == 'high', f'{packet}/{role}: wrong model or effort')
                payload = path.read_bytes()
                output_hash = digest(payload)
                require(session.get('output_sha256') == output_hash == hashes[path],
                        f'{packet}/{role}: returned file differs from verified session')
                used.add(sid)
                evidence[path.relative_to(run).as_posix()] = output_hash
                returns[role] = json.loads(payload)['links']
            for index, (link, block) in enumerate(zip(links, blocks)):
                lid = link_id(link)
                if link['kind'] == 'calibration':
                    controls.add(lid)
                    continue
                require(lid not in rows and link.get('brief', brief) == brief,
                        f'{packet}: duplicate proposal or incorrect brief for {lid}')
                verified_row = by_slot[(Path(packet).with_suffix('').as_posix(), index + 1)]
                require(link_id(verified_row) == lid, f'{packet}: packet differs from the verified proposal')
                row = dict(identity(link), brief=brief, packet=packet, order=index+1,
                           packet_sha256=seal[packet_file.name], brief_sha256=seal[brief_name],
                           proposal_sha256=verified_row['proposal_sha256'],
                           block_sha256=digest(block.encode()), packet_block=block)
                rows[lid] = (row, {role: {'grade': verified_row[role], 'reason': items[index]['reason']}
                                   for role, items in returns.items()})
    require(not controls.intersection(rows), f'{run}: a hidden control is also a proposal')
    require(used == set(sessions), f'{run}: unused production sessions')
    require(result['expected']['proposal'] == len(rows), f'{run}: proposal count differs from gate')
    if result.get('policy') == 'tholkappiyam_frame':
        files = set(gate.run_models(run)) | {key.parent / 'blind-inputs.json' for key in keys}
        for path in sorted(files):
            evidence[path.relative_to(run).as_posix()] = digest(path.read_bytes())
    session_ids.update(used)
    return rows, evidence


def bind_wave32_calibration(run, result, evidence):
    """Bind the 83 preserved pairs and the separate qualifying packet to the release."""
    frozen = read_json(run / 'original-votes.json')
    original_returns = {path: sha for path, sha in evidence.items() if path.startswith('graded/')}
    require(original_returns == frozen['original_return_sha256'] and len(original_returns) == 28,
            'original Wave 32 returns differ from the pre-calibration evidence')
    require(evidence['key.json'] == frozen['original_key_sha256'] and
            digest((run / 'blind-inputs.json').read_bytes()) == frozen['original_blind_input_manifest_sha256'],
            'original Wave 32 input manifest or key changed')
    hashes = {name: digest((run / name).read_bytes()) for name in
              ('blind-inputs.json', 'original-votes.json', 'initial-gate.json', 'verified-hold.json')}
    require(hashes['initial-gate.json'] == frozen['original_gate_sha256'] ==
            read_json(run / 'verified-hold.json')['gate_sha256'], 'the original Wave 32 gate differs')
    votes = []
    for number, parts in sorted(gate.packet_keys(run / 'key.json').items()):
        for role in gate.ROLES:
            ballot = read_json(run / 'graded' / f'packet_{number}.{role}.json')['links']
            votes.extend([number, key['order'], role, vote] for key, vote in zip(parts['A'], ballot)
                         if key['kind'] == 'proposal')
    full_hash = digest(json.dumps(votes, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode())
    require(len(votes) == frozen['individual_proposal_votes'] == 166 and frozen['proposals'] == 83
            and full_hash == frozen['full_proposal_votes_sha256'], 'Wave 32 proposal votes changed')
    supplement = result['supplementary_calibration']
    require(supplement['directory'] == 'calibration-check', 'unexpected Wave 32 calibration directory')
    evidence.update(hashes)
    evidence.update(supplement['evidence_sha256'])
    return {'run': f"{run.name}/{supplement['directory']}", 'minimum_sound_matches': 11,
            'calibration': supplement['calibration'],
            'active_original_calibration': result['controls']['active_calibration']}


def publication(run):
    number = gate.wave_number(run.name)
    require(number is not None and number >= 31, 'expected the canonical Wave 31 or a later wave directory')
    runs = [run]
    if number == 31:
        require(run.name == 'wave31-regrade', 'Wave 31 must be published from wave31-regrade')
        runs.insert(0, run.parent / 'wave31-retry')
    rounds, evidence, sessions, frame_ballots = {}, {}, set(), {}
    for directory in runs:
        result = gate.wave_gate(directory, history_root=run.parent)
        rounds[directory.name], evidence[directory.name] = read_round(directory, sessions, result=result,
                                                                     frame_ballots=frame_ballots)
    canonical = rounds[run.name]
    if number == 31:
        original = runs[0].name
        require(rounds[original].keys() == canonical.keys(), 'Wave 31 proposal sets differ')
        original_inputs = {p: sha for p, sha in evidence[original].items() if 'graded' not in Path(p).parts}
        repeated_inputs = {p: sha for p, sha in evidence[run.name].items() if 'graded' not in Path(p).parts}
        require(original_inputs == repeated_inputs, 'Wave 31 sealed inputs or keys differ')
    manifest = dict(status='accepted',wave=number,run=run.name,grading_runs=list(rounds),proposals=len(canonical),
                    published=[],contested=[],rejected=[],evidence_sha256=evidence)
    queue = []
    for lid in sorted(canonical):
        row = canonical[lid][0]
        votes = {name: graded[lid][1] for name,graded in rounds.items()}
        grades = {vote['grade'] for pair in votes.values() for vote in pair.values()}
        if grades == {'sound'}:
            decision = 'published'
        elif 'sound' in grades:
            require(number == 31 or grades == {'sound', 'weak'}, f'unresolved severe split at {lid}')
            decision = 'contested'
            queue.append(dict(wave=number,run=run.name,**row,grades=votes))
        else:
            decision = 'rejected'
        manifest[decision].append(identity(row))
    if number == 31:
        require(len(canonical) == 47 and len(manifest['published']) == 24,
                'the specified Wave 31 intersection must publish 24 of 47 proposals')
    if number == 32:
        require(run.name == 'wave32' and len(canonical) == 83 and len(manifest['published']) == 49
                and len(queue) == 18, 'the specified Wave 32 release requires 49 admissions and 18 splits of 83')
        manifest['supplementary_calibration'] = bind_wave32_calibration(run, result, evidence[run.name])
        manifest['retired_controls'] = result['controls']['retired_links']
    if number >= 33 and result['controls']['retired_links']:
        manifest['retired_controls'] = result['controls']['retired_links']
        evidence[run.name]['control-retirements.json'] = hashlib.sha256((run/'control-retirements.json').read_bytes()).hexdigest()
    if result.get('policy') == 'tholkappiyam_frame':
        release, withheld = frame.decide(frame_ballots)
        require(not canonical and release['agreement'] == result['frame_agreement'],
                'frame decisions differ from the authenticated gate inputs')
        manifest['frame_release'] = release
        queue = [dict(wave=number, run=run.name, **row) for row in withheld]
    return manifest, queue


def merge_frame_queue(existing, manifest, additions):
    """Keep every prior frame decision and its notes; a repeated release must reproduce them."""
    require(isinstance(existing, list), 'frame queue must be a JSON list')
    units = manifest['frame_release']['units']
    old_rows, seen = [], set()
    for row in existing:
        require(isinstance(row, dict) and set(row) == {'wave', 'run', 'id', 'field', 'values', 'notes'}
                and type(row['wave']) is int and isinstance(row['run'], str) and isinstance(row['id'], str)
                and row['field'] in frame.FIELDS and all(isinstance(row[k], dict) and set(row[k]) == set(frame.READERS)
                                                         for k in ('values', 'notes'))
                and all(isinstance(note, str) for note in row['notes'].values()), 'malformed frame queue row')
        slot = (row['id'], row['field'])
        require(slot not in seen, f'duplicate field in frame queue: {slot}')
        seen.add(slot)
        if row['run'] == manifest['run']:
            old_rows.append(row)
        else:
            require(row['id'] not in units, f'frame unit already queued from a different run: {slot}')
    if old_rows:
        require(old_rows == additions, 'existing frame queue differs from the three original ballots')
        return existing
    return existing + additions


def merge_queue(existing, manifest, additions):
    require(isinstance(existing, list), 'contested queue must be a JSON list')
    current = {link_id(row): row for row in additions}
    wave_keys = {link_id(row) for decision in ('published', 'contested', 'rejected') for row in manifest[decision]}
    merged, seen = [], set()
    placed = False
    for old in existing:
        require(isinstance(old, dict) and all(isinstance(old.get(k), str) and old[k] for k in ('a','b','type','run'))
                and type(old.get('wave')) is int, 'malformed existing queue row')
        lid = link_id(old)
        if old.get('wave_gate') == 'fail' and old['wave'] >= 32:
            # Independent attempts keep their original ballots and reasons. On admission
            # of the very same run only its queue status may change.
            if old['run'] != manifest['run']:
                merged.append(old)
                continue
            new = current.get(lid)
            require(new and old == dict(new, wave_gate='fail'), f'changed failed-run evidence at {lid}')
            require(lid not in seen, f'duplicate queued link {lid}')
            seen.add(lid)
            if not placed:
                merged.extend(additions)
                placed = True
            continue
        require(lid not in seen, f'duplicate queued link {lid}')
        seen.add(lid)
        if old['wave'] != manifest['wave']:
            require(lid not in wave_keys, f'cross-wave queue collision at {lid}')
            merged.append(old)
            continue
        new = current.get(lid)
        require(new is not None and old['run'] == manifest['run'], f'conflicting queued proposal {lid}')
        if not placed:
            merged.extend(additions)
            placed = True
        if old == new:
            continue
        require(manifest['wave'] == 31, f'changed evidence for queued proposal {lid}')
        legacy = {k:v for k,v in new.items() if k not in ('grades', 'proposal_sha256')}
        legacy.update(wave_gate='fail', **{role: new['grades']['wave31-regrade'][role]['grade'] for role in gate.ROLES})
        require(legacy == old, f'Wave 31 queue migration conflicts with archived evidence at {lid}')
    if not placed:
        merged.extend(additions)
    return merged


def replace_json(path, value):
    data = (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()
    if path.exists() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        staged = Path(temp.name)
        try:
            os.fchmod(temp.fileno(), 0o644)
            temp.write(data)
            temp.flush()
            os.fsync(temp.fileno())
            os.replace(staged, path)
        finally:
            staged.unlink(missing_ok=True)


def log_failed(run, write):
    number = gate.wave_number(run.name)
    require(number is not None and number >= 32 and not (run / 'publication.json').exists(),
            'expected an unpublished Wave 32 or later attempt')
    result = gate.wave_gate(run, history_root=run.parent)
    require(result.get('policy') != 'tholkappiyam_frame', '--failed-contested is for literary proposals')
    props, _ = read_round(run, set(), required_gate='fail', result=result)
    additions = [dict(wave=number, run=run.name, wave_gate='fail', **row, grades={run.name: votes})
                 for _, (row, votes) in sorted(props.items())
                 if {v['grade'] for v in votes.values()} == {'sound', 'weak'}]
    queue = run.parent / 'contested/queue.json'
    rows = read_json(queue) if queue.exists() else []
    archive = run / 'contested.json'
    require(not archive.exists() or read_json(archive) == additions, 'changed archived contested evidence')
    existing = [r for r in rows if r.get('run') == run.name]
    require(not existing or existing == additions, 'changed queued evidence for this failed attempt')
    if not existing:
        rows.extend(additions)
    if write:
        replace_json(archive, additions)
        replace_json(queue, rows)
    return dict(wave=number, run=run.name, proposals=len(props), published=0, contested=len(additions),
                queue_size=len(rows), written=write)


def prepare(run, write=False, failed_contested=False):
    run = run.resolve()
    # Serialize cooperating publishers against the common grading root without a lock-file artifact.
    fd = os.open(run.parent, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX if write else fcntl.LOCK_SH)
        if failed_contested:
            return log_failed(run, write)
        manifest, additions = publication(run)
        frames = manifest.get('frame_release')
        for other in run.parent.glob('*/publication.json'):
            if other.parent == run:
                continue
            if gate.wave_number(other.parent.name) == manifest['wave']:
                require(read_json(other).get('status') != 'accepted', f'another canonical release exists at {other}')
            elif frames:
                previous = read_json(other)
                if previous.get('status') == 'accepted':
                    taken = previous.get('frame_release', {}).get('units', {})
                    require(frames['units'].keys().isdisjoint(taken), f'frame unit already published at {other}')
        path = run / 'publication.json'
        require(not path.exists() or read_json(path) == manifest, f'conflicting existing publication at {path}')
        queue = run.parent / 'contested/queue.json'
        if frames:
            frame_queue = run.parent / 'contested/frame-queue.json'
            existing = read_json(frame_queue) if frame_queue.exists() else []
            rows = merge_frame_queue(existing, manifest, additions)
            require(not path.exists() or rows == existing, 'accepted publication is missing its frame queue rows')
            if write:
                replace_json(frame_queue, rows)
                replace_json(path, manifest)
            agreement = frames['agreement']
            return dict(wave=manifest['wave'], run=run.name, proposals=0, published=0, contested=0, rejected=0,
                        queue_size=len(read_json(queue)) if queue.exists() else 0, frame_units=agreement['units'],
                        frame_published=agreement['published'], frame_withheld=agreement['withheld'],
                        frame_queue_size=len(rows), written=write)
        rows = merge_queue(read_json(queue) if queue.exists() else [], manifest, additions)
        if write:
            replace_json(queue, rows)
            replace_json(path, manifest)
        return dict(wave=manifest['wave'],run=run.name,proposals=manifest['proposals'],
                    published=len(manifest['published']),contested=len(additions),rejected=len(manifest['rejected']),
                    queue_size=len(rows),written=write)
    finally:
        os.close(fd)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('run', type=Path)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--failed-contested', action='store_true',
                        help='Save the complete sound/weak splits of a failed gate without publishing a wave')
    args = parser.parse_args()
    try:
        print(json.dumps(prepare(args.run, args.write, args.failed_contested), indent=2))
    except (OSError, TypeError, KeyError, ValueError) as exc:
        sys.exit(f'Publication failed: {exc}')
