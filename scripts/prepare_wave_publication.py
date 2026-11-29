"""Apply the current §4 publication rules to locally archived blind grades.

    python3 -I scripts/prepare_wave_publication.py GRADING_DIR/wave31-regrade [--write]
    python3 -I scripts/prepare_wave_publication.py GRADING_DIR/wave32 [--write]

Default: verify the inputs and existing destinations and report counts. --write
updates contested/queue.json and installs RUN/publication.json last. Repeating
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
from check_wave_gate import link_id, read_json, require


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


def read_round(run, session_ids):
    result = gate.wave_gate(run, history_root=run.parent)
    require(result['status'] == 'pass',
            f"{run.name}: current gate is {result['status']}: {result.get('problems', result.get('criteria'))}")
    _, verified, _, hashes = gate.read_round(run)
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
            brief_names = [s for s in seal if re.fullmatch(r'(song|epic|sangam|ethics)-grader-brief\.md', s)]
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
                require({'akam':'sangam','narrative':'epic'}.get(kind,kind) == brief,
                        f'{packet}: grader brief differs from field set')
            links = parts['A']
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
    session_ids.update(used)
    return rows, evidence


def publication(run):
    number = gate.wave_number(run.name)
    require(number is not None and number >= 31, 'expected the canonical Wave 31 or a later wave directory')
    runs = [run]
    if number == 31:
        require(run.name == 'wave31-regrade', 'Wave 31 must be published from wave31-regrade')
        runs.insert(0, run.parent / 'wave31-retry')
    rounds, evidence, sessions = {}, {}, set()
    for directory in runs:
        rounds[directory.name], evidence[directory.name] = read_round(directory, sessions)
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
    return manifest, queue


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


def prepare(run, write=False):
    run = run.resolve()
    # Serialize cooperating publishers against the common grading root without a lock-file artifact.
    fd = os.open(run.parent, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX if write else fcntl.LOCK_SH)
        manifest, additions = publication(run)
        for other in run.parent.glob('*/publication.json'):
            if other.parent != run and gate.wave_number(other.parent.name) == manifest['wave']:
                require(read_json(other).get('status') != 'accepted', f'another canonical release exists at {other}')
        path = run / 'publication.json'
        require(not path.exists() or read_json(path) == manifest, f'conflicting existing publication at {path}')
        queue = run.parent / 'contested/queue.json'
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
    args = parser.parse_args()
    try:
        print(json.dumps(prepare(args.run, args.write), indent=2))
    except (OSError, TypeError, KeyError, ValueError) as exc:
        sys.exit(f'Publication failed: {exc}')
