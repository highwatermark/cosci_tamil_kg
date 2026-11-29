"""Build the §4 Wave 32 blind packet from the two independent Wave 31 presentations.

Run from the repository root with python3 -I scripts/stable_control_pool.py
kg/themes/sangam_grading/wave32. The selection is reproducible from Wave 31's
published bytes. Only packet_1.md and the archived grader brief go to each reader.
"""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_wave_gate as gate
from prepare_wave_publication import packet_blocks


def digest(data):
    return sha256(data).hexdigest()


def verified_round(run, session_ids, evidence=None):
    """Recover primary LINK blocks and votes after authenticating both independent receipts."""
    summary, _, _, hashes = gate.read_round(run)
    gate.require(summary['status'] != 'incomplete', f"{run}: {summary.get('problems')}")
    manifests = gate.run_models(run)
    gate.check_pair(manifests, gate.wave_number(run.name))
    tasks = gate.verified_tasks(run, hashes, gate.session_receipts(manifests))
    ids = {identity for identities, _, _ in tasks.values() for identity in identities}
    gate.require(not ids.intersection(session_ids), f'{run}: reused provider session or response')
    session_ids.update(ids)
    if evidence is not None:
        for filename, expected in evidence.items():
            gate.require(digest((run / filename).read_bytes()) == expected, f'{run / filename}: release digest differs')
    proposals = {}
    keys = [run / 'key.json'] if (run / 'key.json').is_file() else sorted(run.glob('*/key.json'))
    for key in keys:
        for n, parts in gate.packet_keys(key).items():
            path = key.parent / f'packet_{n}.md'
            blind = gate.sealed_inputs(run, path)
            brief_name, = set(blind) - {path.name}
            label = path.relative_to(run).with_suffix('').as_posix()
            readers = frozenset(identity for role in gate.ROLES for identity in tasks[label, role][0])
            votes = [gate.read_json(key.parent / 'graded' / f'{path.stem}.{role}.json')['links'] for role in gate.ROLES]
            blocks = packet_blocks(path.read_bytes(), parts['A'])
            for row, block, first, second in zip(parts['A'], blocks, *votes):
                if row['kind'] != 'proposal':
                    continue
                identity = gate.link_id(row)
                gate.require(identity not in proposals, f'{run}: repeated proposal {identity}')
                proposals[identity] = dict(
                    row=row, block=block.rstrip('\n'), brief_sha256=blind[brief_name], readers=readers,
                    grades=(first['grade'], second['grade']), packet=path.relative_to(run).as_posix(),
                    order=row['order'], run=run.name,
                )
    return proposals


def common_grade(presentations):
    """Return a unique grade reproduced by two independent pairs on the same printed evidence."""
    confirmed = set()
    for first, second in combinations(presentations, 2):
        grade = first['grades'][0]
        if (grade in ('sound', 'weak') and first['grades'] == second['grades'] == (grade, grade)
                and first['brief_sha256'] == second['brief_sha256'] and first['block'] == second['block']
                and first['readers'].isdisjoint(second['readers'])):
            confirmed.add(grade)
    return next(iter(confirmed)) if len(confirmed) == 1 else None


def wave31_examples(grading):
    base = grading / 'wave31-regrade'
    publication = gate.read_json(base / 'publication.json')
    seed = digest((base / 'publication.json').read_bytes())
    gate.require(seed == gate.read_json(base / 'verified-release.json')['publication_sha256'],
                 'Wave 31 publication differs from its release receipt')
    rounds = ['wave31-retry', 'wave31-regrade']
    gate.require(publication['status'] == 'accepted' and publication['grading_runs'] == rounds,
                 'expected the two accepted Wave 31 grading sources')
    sessions = set()
    source = [verified_round(grading / name, sessions, publication['evidence_sha256'][name]) for name in rounds]
    gate.require(set(source[0]) == set(source[1]), 'Wave 31 source proposal inventories differ')
    examples = {}
    for key, first in source[0].items():
        presentations = [first, source[1][key]]
        grade = common_grade(presentations)
        if grade:
            examples[key] = (grade, presentations)
    gate.require(Counter(grade for grade, _ in examples.values()) == {'sound': 24, 'weak': 7},
                 'expected 24 twice-sound and seven twice-weak Wave 31 proposals')
    return seed, examples


def selection(wave):
    seed, examples = wave31_examples(wave.parent)

    def rank(key, purpose):
        return sha256('\0'.join((seed, purpose, *key)).encode()).digest()

    chosen = []
    for grade, count in (('sound', 8), ('weak', 4)):
        candidates = [key for key, (known, _) in examples.items() if known == grade]
        chosen.extend(sorted(candidates, key=lambda key: rank(key, 'sample:' + grade))[:count])
    chosen.sort(key=lambda k: rank(k, 'order'))
    header = ('# Packet 1\n\nFollow docs/song-grader-brief.md. Read that brief before you start.\n\n'
              'Part A: 12 links. Part B: 0 poems.\n'
              'Write one JSON object: {"links": [one object per LINK, in order], '
              '"poems": [one object per POEM, in order]}, in the formats of docs/song-grader-brief.md.\n\n'
              '# Part A: links (12)\n\n')
    rows, blocks = [], []
    brief_hash = digest((wave / 'briefs/song-grader-brief.md').read_bytes())
    source_name = 'wave31-retry + wave31-regrade'
    for i, key in enumerate(chosen, 1):
        grade, pair = examples[key]
        gate.require(pair[0]['brief_sha256'] == brief_hash, f'{key}: grader brief differs from Wave 32')
        blocks.append(pair[0]['block'])
        rows.append(dict(pair[0]['row'], packet=1, order=i, kind='calibration', known=grade,
                         calibration_source=source_name))
    packet = header + '\n\n'.join(blocks) + '\n'
    gate.require('calibration' not in packet.lower(), 'blind packet discloses its purpose')
    provenance = []
    positions = {key: i for i, key in enumerate(chosen, 1)}
    for key in sorted(examples):
        grade, pair = examples[key]
        provenance.append(dict(
            a=key[0], b=key[1], type=key[2], known=grade,
            block_sha256=digest(pair[0]['block'].encode()), order=positions.get(key),
            presentations=[{field: p[field] for field in ('run', 'packet', 'order', 'grades')} for p in pair],
        ))
    metadata = dict(
        seed_publication='wave31-regrade/publication.json', seed_sha256=seed,
        method='Rank SHA-256 of the NUL-separated seed, sampling purpose and the three link identifiers. '
               'Take the eight and four lowest digests for sample:sound and sample:weak. '
               'Rank the combined set with purpose order.', eligible=provenance,
    )
    return packet, rows, metadata


def wave32_packet(wave32_path):
    packet, rows, _ = selection(Path(wave32_path))
    return packet, rows


def install_wave32(wave):
    packet, key, provenance = selection(wave)
    out = wave / 'calibration-check'
    brief = 'song-grader-brief.md'
    brief_data = (wave / 'briefs' / brief).read_bytes()
    def encoded(data):
        return (json.dumps(data, indent=2, ensure_ascii=False) + '\n').encode()

    seal = {'packet_1.md': digest(packet.encode()), brief: digest(brief_data)}
    files = {
        'packet_1.md': packet.encode(), 'briefs/' + brief: brief_data,
        'key.json': encoded(key), 'selection.json': encoded(provenance),
        'blind-inputs.json': encoded({'packet_1.md': seal}),
    }
    for name, data in files.items():
        path = out / name
        if path.exists():
            gate.require(path.read_bytes() == data, f'{path}: refusing to replace different sealed evidence')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    models = out / 'models.json'
    if not models.exists():
        assignments = dict(marker={}, marker_effort={}, graders=gate.PAIR,
                           grader_effort={role: 'high' for role in gate.ROLES}, marker_sessions=[], grader_sessions=[])
        models.write_bytes(encoded(assignments))
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('wave32', type=Path)
    args = parser.parse_args()
    print(install_wave32(args.wave32))
