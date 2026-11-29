"""Exercise two-round controls, neutral packet composition and historical retirement cutoffs."""
from collections import Counter
import json
from pathlib import Path
import random
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import agreed_controls
import stable_control_pool as stable


class StableControls(unittest.TestCase):
    grading = Path(__file__).resolve().parents[1] / 'kg/themes/sangam_grading'

    def test_wave32_selection_and_complete_original_blocks(self):
        wave = self.grading / 'wave32'
        packet, rows, selection = stable.selection(wave)
        self.assertEqual(stable.wave32_packet(wave), (packet, rows))
        self.assertNotIn('calibration', packet.lower())
        self.assertEqual(Counter(r['known'] for r in selection['eligible']), {'sound':24, 'weak':7})
        self.assertEqual(Counter(r['known'] for r in rows), {'sound':8, 'weak':4})
        self.assertEqual([r['order'] for r in rows], list(range(1,13)))
        self.assertEqual(len({stable.gate.link_id(r) for r in rows}), 12)
        original = {stable.gate.link_id(r):r for r in selection['eligible']}
        blocks = stable.packet_blocks(packet.encode(), rows)
        for row, block in zip(rows, blocks):
            source = original[stable.gate.link_id(row)]
            self.assertEqual(row['known'], source['known'])
            self.assertEqual(stable.digest(block.rstrip('\n').encode()), source['block_sha256'])
            self.assertEqual([p['grades'] for p in source['presentations']], [(row['known'],)*2]*2)

    def test_copied_return_or_changed_evidence_cannot_establish_control(self):
        first = dict(block='a',brief_sha256='x',readers=frozenset(('g1-1','g2-1')),grades=('sound','sound'))
        second = dict(first,readers=frozenset(('g1-2','g2-2')))
        self.assertEqual(stable.common_grade([first, second]), 'sound')
        for altered in (dict(second, block='b'), dict(second, brief_sha256='y'),
                        dict(second, readers=frozenset(('g1-1','g2-2'))), dict(second, grades=('sound','weak'))):
            self.assertIsNone(stable.common_grade([first, altered]))
        self.assertEqual(stable.common_grade([first, second, dict(second, grades=('sound','weak'))]), 'sound')

    def test_pool_after_wave32_and_retirement_cutoff(self):
        with TemporaryDirectory() as tmp:
            grading = Path(tmp)
            for name in ('wave31-retry', 'wave31-regrade'):
                (grading/name).symlink_to(self.grading/name, target_is_directory=True)
            old = grading/'wave32'
            old.mkdir()
            future = grading/'wave34'
            future.mkdir()
            allow = lambda value, a, b: True
            pool = agreed_controls.pools(grading, 33, random.Random(55), allow)
            self.assertEqual({g:len(rows) for g,rows in pool.items()}, {'sound':24,'weak':7})
            a, b = pool['sound'][0], pool['weak'][0]
            for run, control in ((old,a), (future,b)):
                (run/'gate.json').write_text(json.dumps({'controls':{'retired_links':[
                    {'a':control['s'], 'b':control['o']}]}}))
            fresh = agreed_controls.pools(grading, 33, random.Random(55), allow)
            self.assertEqual({g:len(rows) for g,rows in fresh.items()}, {'sound':23,'weak':7})
            self.assertIn(b, fresh['weak'])
            self.assertTrue(all(c['_packet_block'].startswith('## LINK ') and
                                c['_control_fields']['calibration_source'] == 'wave31-retry + wave31-regrade'
                                for controls in fresh.values() for c in controls))


if __name__ == '__main__':
    unittest.main()
