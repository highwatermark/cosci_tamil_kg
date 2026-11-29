"""Regression tests for evidence-backed publication and queue migration (local files only)."""
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prepare_wave_publication as pub


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False))


def fieldset(run, brief, pairs):
    """Write one sealed packet with proposals, a hidden control and archived session records."""
    directory = run / brief
    brief_path = directory / 'briefs' / f'{brief}-grader-brief.md'
    brief_path.parent.mkdir(parents=True)
    brief_path.write_text(f'Grade the {brief} packet.\n')
    key, blocks = [], []
    returns = {role: [] for role in pub.gate.ROLES}
    for i, pair in enumerate([*pairs, ('sound', 'weak')], 1):
        ends = dict(a=f'{brief}:{i}', b=f'other:{i}', type='agrees')
        row = dict(ends, part='A', packet=1, order=i, brief=brief, note='First claim.', teaches='Joint reading.',
                   kind='proposal' if i <= len(pairs) else 'calibration')
        if row['kind'] == 'calibration':
            row['known'] = 'sound'
            # Each grader may miss at most one control. Only one fixture control splits.
            pair = pair if brief == 'song' else ('sound', 'sound')
        key.append(row)
        blocks.append(f"## LINK {row['a']} -> {row['b']} type=AGREES\nNote: {row['note']}\n"
                      f"Teaches: {row['teaches']}\n\n### {row['a']} (source)\n   1 அறம்\n\n"
                      f"### {row['b']}: target\nTamil: அறம்\n\n")
        for role, grade in zip(pub.gate.ROLES, pair):
            returns[role].append(dict(ends, grade=grade, teaches_holds=True, reason=f'{brief} {role} {i}'))
    field, tag_title, tag_key = ('song', 'SONG', 'songs') if brief == 'song' else ('narrative', 'UNIT', 'units')
    tag = dict(id=f'{brief}:1', part='B', packet=1, order=1, kind='retag', fieldset=field)
    key.append(tag)
    tag_entry = (dict(voice='poet', thinai=None, claims=False, schools=[]) if field == 'song'
                 else dict(claims=[], claims_rejected=[], echoes=[]))
    filename = 'packet_1.md'
    packet_path = directory / filename
    packet_path.write_text('# Packet 1\n\n# Part A: links\n' + ''.join(blocks)
                           + f"# Part B: re-tag\n\n## {tag_title} {tag['id']} (source)\n   1 அறம்\n")
    save(directory / 'key.json', key)
    seals = {f.name: pub.digest(f.read_bytes()) for f in (brief_path, packet_path)}
    save(directory / 'blind-inputs.json', {filename: seals})
    sessions = []
    for role, items in returns.items():
        grade_file = directory / 'graded' / f'packet_1.{role}.json'
        save(grade_file, {'links': items, tag_key: [dict(id=tag['id'], **tag_entry)]})
        model = pub.gate.PAIR[role]
        sessions.append(dict(role=role, packet=1, session_id=f'{brief}-{role}', uses=['production'],
                             requested_model=model, reported_model=model, effort='high',
                             started_utc='2026-11-29T00:00:00+00:00', elapsed_seconds=1,
                             input_sha256=seals, output_sha256=pub.digest(grade_file.read_bytes())))
    save(directory / 'models.json', dict(graders=pub.gate.PAIR, grader_sessions=sessions))
    return directory


class PublicationTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.queue = self.root / 'contested/queue.json'

    def test_wave31_real_intersection_and_legacy_migration(self):
        # Build and verify entirely outside the canonical history. Construct the old queue
        # from the historical evidence even after the repository has completed the migration.
        for name in ('wave31-retry', 'wave31-regrade'):
            shutil.copytree(pub.gate.HISTORY_ROOT / name, self.root / name,
                            ignore=shutil.ignore_patterns('publication.json'))
        run = self.root / 'wave31-regrade'
        manifest, additions = pub.publication(run)
        legacy = []
        for row in additions:
            pair = row['grades']['wave31-regrade']
            if pair['g1']['grade'] != pair['g2']['grade']:
                legacy.append({**{k:v for k,v in row.items() if k not in ('grades', 'proposal_sha256')},
                               'wave_gate':'fail',
                               **{r: vote['grade'] for r,vote in pair.items()}})
        self.assertEqual(len(legacy), 12)
        other = dict(wave=45,run='wave45',a='x:1',b='y:4',type='agrees',owner_note='preserve')
        save(self.queue, [*legacy, other])
        self.assertEqual(pub.prepare(run)['queue_size'], 17)
        self.assertFalse((run / 'publication.json').exists())
        self.assertEqual(pub.read_json(self.queue), [*legacy, other])
        summary = pub.prepare(run, write=True)
        self.assertEqual([summary[k] for k in ('proposals','published','contested','rejected')], [47,24,16,7])
        checked = pub.read_json(self.queue)
        self.assertEqual(checked, [*additions, other])
        self.assertEqual(len({pub.link_id(row) for row in additions}), 16)
        for row in additions:
            self.assertEqual(list(row['grades']), ['wave31-retry', 'wave31-regrade'])
            for name, votes in row['grades'].items():
                for role, vote in votes.items():
                    archived = pub.read_json(self.root / name / 'graded' / f"{Path(row['packet']).stem}.{role}.json")
                    entry = archived['links'][row['order'] - 1]
                    self.assertEqual(vote, {'grade':pub.gate.grade_of(entry),'reason':entry['reason']})
            self.assertEqual(pub.digest(row['packet_block'].encode()), row['block_sha256'])
        snapshot = self.queue.read_bytes()
        pub.prepare(run, write=True)
        self.assertEqual(self.queue.read_bytes(), snapshot)
        self.assertEqual(pub.read_json(run / 'publication.json'), manifest)

    def test_split_fieldsets_failed_provenance_and_collision(self):
        run = self.root / 'wave35'
        # Agreement is high enough that this fixture also works with the historical gate.
        pairs = [('sound','sound')]*3 + [('sound','weak')] + [('weak','weak')]*3
        song = fieldset(run, 'song', pairs)
        fieldset(run, 'epic', [(b,a) for a,b in pairs])
        manifest, queued = pub.publication(run)
        self.assertEqual((manifest['proposals'],len(manifest['published']),len(queued),len(manifest['rejected'])),
                         (14,6,2,6))
        for row in queued:
            self.assertEqual(row['packet'], f"{row['brief']}/packet_1.md")
            self.assertEqual(row['order'], 4)
        conflict = {**queued[0],'wave':42,'run':'wave42'}
        save(self.queue,[conflict])
        with self.assertRaisesRegex(ValueError, 'cross-wave'):
            pub.prepare(run, write=True)
        self.assertEqual(pub.read_json(self.queue), [conflict])
        self.assertFalse((run / 'publication.json').exists())
        file = song / 'graded/packet_1.g1.json'
        answers = pub.read_json(file)
        answers['links'][0]['reason'] += 'Changed after return.'
        save(file, answers)
        with self.assertRaisesRegex(ValueError, 'verified session|signed output digest'):
            pub.publication(run)

    def test_claim_and_tamil_must_be_in_sealed_block(self):
        run = self.root / 'wave33'
        directory = fieldset(run, 'song', [('sound','sound'),('weak','weak')])
        key = pub.read_json(directory/'key.json')
        key[0]['teaches'] = 'Different.'
        save(directory/'key.json', key)
        with self.assertRaisesRegex(ValueError,'sealed claim differs'):
            pub.publication(run)
        key[0]['teaches'] = 'Joint reading.'
        text = (directory/'packet_1.md').read_bytes().replace('Tamil: அறம்'.encode(),b'Marked reading: alone')
        with self.assertRaisesRegex(ValueError,'missing Tamil'):
            pub.packet_blocks(text, [row for row in key if row['part'] == 'A'])

    def test_failing_gate_and_noncanonical_wave31(self):
        run = self.root / 'wave34'
        fieldset(run,'song',[('sound','forced'),('sound','sound'),('weak','weak'),('sound','weak')])
        with self.assertRaisesRegex(ValueError,'current gate is fail'):
            pub.prepare(run, write=True)
        self.assertFalse(self.queue.exists())
        pub.prepare(run, write=True, failed_contested=True)
        first = self.queue.read_bytes()
        pub.prepare(run, write=True, failed_contested=True)
        self.assertEqual(self.queue.read_bytes(), first)
        row, = pub.read_json(self.queue)
        self.assertEqual(row['wave_gate'], 'fail')
        self.assertEqual(row['a'], 'song:4')
        self.assertEqual(pub.read_json(run / 'contested.json'), [row])
        self.assertFalse((run / 'publication.json').exists())
        with self.assertRaisesRegex(ValueError,'must be published from wave31-regrade'):
            pub.publication(self.root/'wave31-retry')

    def test_admitting_original_run_keeps_failed_queue_evidence_once(self):
        run = self.root / 'wave35'
        fieldset(run, 'song', [('sound','sound'),('sound','weak'),('weak','weak')])
        manifest, additions = pub.publication(run)
        old = dict(additions[0], wave_gate='fail')
        earlier = dict(old, run='wave35-initial', grades={'wave35-initial': old['grades']['wave35']})
        queue = pub.merge_queue([earlier, old], manifest, additions)
        self.assertEqual(queue, [earlier, *additions])
        self.assertEqual(pub.merge_queue(queue, manifest, additions), queue)
        changed = {**old, 'grades': {}}
        with self.assertRaisesRegex(ValueError, 'changed failed-run evidence'):
            pub.merge_queue([changed], manifest, additions)
        with self.assertRaisesRegex(ValueError, 'duplicate queued link'):
            pub.merge_queue([old, old], manifest, additions)


if __name__ == '__main__':
    unittest.main()
