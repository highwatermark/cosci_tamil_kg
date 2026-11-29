"""Field-wise grammar admission and a read-only replay of the sealed Wave 36 pilot."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_wave_gate as gate
import prepare_wave_publication as publication
import tholkappiyam_frame_release as frame


def blank():
    return dict(akam_puram="neither", frame_fit="none", thinai=None, thurai=None, mutal=None, karu=[],
                uri=None, meyppadu=[], meyppadu_cause=[], other_states=[],
                layers=dict(stated="A rule.", iraicchi=None, kurippu=None, ullurai=None),
                comparisons=[], uyir_mey="absent", note="")


class FrameFields(unittest.TestCase):
    def test_each_leaf_is_independent_and_actual_notes_are_preserved(self):
        votes = {r: blank() for r in frame.READERS}
        for r, note, sense in (("marker", "My note.", "One."), ("g1", "His note.", "One."),
                               ("g2", "Her note.", "one.")):
            votes[r]["note"] = note
            votes[r]["meyppadu"] = ["nakai", "uvagai"] if r == "g1" else ["uvagai", "nakai"]
            votes[r]["layers"]["kurippu"] = {"words": ["சொல்", "சொல்"], "sense": sense}
        votes["marker"]["layers"]["stated"] = "A rule. "
        votes["g1"]["mutal"] = {"nilam": [], "pozhudu": [], "negated": False}
        release, queue = frame.decide({"unit": votes})
        public = release["units"]["unit"]
        self.assertEqual(public["meyppadu"], ["nakai", "uvagai"])
        self.assertEqual(public["layers.kurippu.words"], ["சொல்"])
        self.assertEqual(public["karu"], [])
        self.assertIsNone(public["thinai"])
        self.assertIsNone(public["layers.iraicchi.sense"])
        self.assertNotIn("uncertain", public)
        refused = {row["field"]: row for row in queue}
        self.assertEqual(set(refused), {"note", "layers.stated", "layers.kurippu.sense",
                                       "mutal.nilam", "mutal.pozhudu", "mutal.negated"})
        self.assertEqual(set(public) | set(refused), set(frame.FIELDS))
        self.assertTrue(public.keys().isdisjoint(refused))
        self.assertEqual(refused["mutal.nilam"]["values"], {"marker": None, "g1": [], "g2": None})
        self.assertIs(refused["mutal.negated"]["values"]["g1"], False)
        for row in queue:
            self.assertEqual(row["notes"], {r: votes[r]["note"] for r in frame.READERS})
        self.assertGreater(release["agreement"]["published"], 0)
        self.assertEqual(release["agreement"]["withheld"], 6)

    def test_explicit_empty_and_independent_comparison_membership(self):
        votes = {r: blank() for r in frame.READERS}
        comparisons = [dict(vehicle="மலை", tenor="A", marker="போல", basis="vinai", type="explicit"),
                       dict(vehicle="மரம்", tenor="B", marker="none", basis="mey", type="metaphor")]
        for r in frame.READERS:
            votes[r]["mutal"] = {"nilam": [], "pozhudu": [], "negated": False}
            votes[r]["comparisons"] = deepcopy(comparisons)
        votes["g1"]["comparisons"].reverse()
        votes["g2"]["comparisons"][0]["tenor"] = "B"
        votes["g2"]["comparisons"][1]["tenor"] = "A"
        votes["g2"]["comparisons"][1]["basis"] = "vinai"
        release, rows = frame.decide({"unit": votes})
        public = release["units"]["unit"]
        self.assertEqual([r["field"] for r in rows], ["comparisons.basis"])
        self.assertEqual(public["comparisons.tenor"], ["A", "B"])
        self.assertNotIn("comparisons", public)
        self.assertEqual(public["note"], "")
        self.assertEqual(public["mutal.nilam"], [])
        self.assertIs(public["mutal.negated"], False)
        del votes["g1"]["thinai"]
        with self.assertRaisesRegex(ValueError, "expected the frame fields"):
            frame.decide({"unit": votes})

    def test_kappa_uses_whole_values_and_only_undefined_for_zero_denominator(self):
        self.assertIsNone(frame.pair_agreement([], [])["kappa"])
        self.assertIsNone(frame.pair_agreement([(), ()], [(), ()])["kappa"])
        self.assertEqual(frame.pair_agreement([(), ()], [(), ("nakai",)])["kappa"], 0)
        row = frame.pair_agreement(["a", "a", "b", "b"], ["a", "a", "a", "b"])
        self.assertEqual(row, {"n": 4, "exact": 3, "exact_rate": .75, "kappa": .5})
        measure = gate.calibration_metrics([("weak", "forced", "wrong"), ("sound", "weak", "weak"),
                                           ("sound", "weak", "sound")])
        self.assertFalse(measure["g1"]["pass"])
        self.assertTrue(measure["g2"]["pass"])


class SealedFramePilot(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.history = Path(self.temp.name)
        self.run = self.history / "wave36-pilot"
        self.run.mkdir()
        source = gate.HISTORY_ROOT / self.run.name
        for path in [source / name for name in ("key.json", "models.json", "blind-inputs.json")
                     ] + sorted(source.glob("packet_*.md")):
            shutil.copy2(path, self.run / path.name)
        for name in ("briefs", "graded"):
            shutil.copytree(source / name, self.run / name)
        for name in ("wave31-retry", "wave31-regrade"):
            (self.history / name).symlink_to(gate.HISTORY_ROOT / name, target_is_directory=True)

    def test_replay_and_idempotent_publication_leave_the_literary_queue_untouched(self):
        def input_hashes():
            return {p: sha256(p.read_bytes()).hexdigest() for p in self.run.rglob("*")
                    if p.is_file() and p.name != "publication.json"}

        originals = input_hashes()
        result = gate.wave_gate(self.run, self.history)
        self.assertEqual(result["criteria"], {"controls_each_all_but_one": True})
        self.assertEqual(result["status"], "pass")
        self.assertIsNone(result["pooled"]["joint_sound_pct"])
        for r in gate.ROLES:
            self.assertEqual(result["calibration"][r], {"n": 3, "exact": 3, "sound_agree": 3, "pass": True})
        agreement = result["frame_agreement"]
        self.assertEqual([agreement[k] for k in ("units", "fields_per_unit", "decisions", "published", "withheld")],
                         [59, 26, 1534, 1395, 139])
        self.assertEqual(agreement["fields"]["comparisons.basis"]["all_three_exact"], 56)
        self.assertEqual(agreement["fields"]["karu"]["pairs"]["g1_g2"]["kappa"], None)
        self.assertAlmostEqual(agreement["fields"]["comparisons.basis"]["pairs"]["g1_g2"]["kappa"], .6609195402)
        literary_queue = self.history / "contested/queue.json"
        literary_queue.parent.mkdir()
        literary_queue.write_bytes(b'[ ]\n')
        preview = publication.prepare(self.run)
        self.assertFalse((self.history / "contested/frame-queue.json").exists())
        self.assertEqual(preview["frame_withheld"], 139)
        publication.prepare(self.run, write=True)
        manifest_file = self.run / "publication.json"
        withholds_file = self.history / "contested/frame-queue.json"
        installed = manifest_file.read_bytes(), withholds_file.read_bytes()
        publication.prepare(self.run, write=True)
        self.assertEqual(installed, (manifest_file.read_bytes(), withholds_file.read_bytes()))
        self.assertEqual(literary_queue.read_bytes(), b'[ ]\n')
        self.assertEqual(originals, input_hashes())
        manifest, queue = map(json.loads, installed)
        self.assertEqual(manifest["published"] + manifest["rejected"] + manifest["contested"], [])
        release = manifest["frame_release"]
        self.assertEqual(release["agreement"], agreement)
        self.assertTrue(all("layers.stated" not in fields and "note" not in fields for fields in release["units"].values()))
        actual = {}
        gate.read_round(self.run, frame_ballots=actual)
        withheld = {(r["id"], r["field"]): r for r in queue}
        self.assertEqual(len(withheld), 139)
        for uid, ballots in actual.items():
            readings = {r: frame.field_values(tag) for r, tag in ballots.items()}
            for field in frame.FIELDS:
                values = {r: fields[field] for r, fields in readings.items()}
                if values["marker"] == values["g1"] == values["g2"]:
                    self.assertEqual(release["units"][uid][field], values["g2"])
                    self.assertNotIn((uid, field), withheld)
                else:
                    self.assertNotIn(field, release["units"][uid])
                    self.assertEqual(withheld[uid, field],
                                     {"wave": 36, "run": self.run.name, "id": uid, "field": field,
                                      "values": values, "notes": {r: tag["note"] for r, tag in ballots.items()}})
        withholds_file.write_text("[]")
        with self.assertRaisesRegex(ValueError, "missing its frame queue"):
            publication.prepare(self.run)

    def test_an_unsealed_marker_key_control_or_return_cannot_decide_a_field(self):
        key = self.run / "key.json"
        original = key.read_bytes()
        for target, field, changed, error in (("B", "tags", None, "differs from the original chapter"),
                                               ("A", "known", None, "twice-agreed source"),
                                               ("A", "kind", "proposal", "literary controls only")):
            rows = json.loads(original)
            row = next(r for r in rows if r["part"] == target)
            if field == "tags":
                row[field]["note"] += " Extra words."
            elif field == "known":
                row[field] = "weak" if row[field] == "sound" else "sound"
            else:
                row[field] = changed
            key.write_text(json.dumps(rows))
            with self.subTest(field=field):
                result = gate.wave_gate(self.run, self.history)
                self.assertEqual(result["status"], "incomplete")
                self.assertIn(error, str(result["problems"]))
        key.write_bytes(original)
        path = self.run / "graded/packet_1.g1.json"
        path.write_bytes(path.read_bytes() + b"\n")
        result = gate.wave_gate(self.run, self.history)
        self.assertIn("signed output digest", str(result["problems"]))
        self.assertEqual(result["status"], "incomplete")

    def test_primary_only_verification_rejects_extra_instructions_or_an_extra_line(self):
        path = self.run / "packet_1.md"
        original = path.read_bytes()
        seal_path = self.run / "blind-inputs.json"
        seals = gate.read_json(seal_path)
        for data, reason in ((b"Marker commentary.\n" + original, "unexpected blind frame packet instructions"),
                             (original + b"Marker commentary.\n", "complete numbered primary Tamil")):
            path.write_bytes(data)
            seals[path.name][path.name] = sha256(data).hexdigest()
            seal_path.write_text(json.dumps(seals))
            with self.assertRaisesRegex(ValueError, reason):
                gate.verify_frame_inputs(self.run, self.history, 36, gate.run_models(self.run))


if __name__ == "__main__":
    unittest.main()
