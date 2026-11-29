"""Wave 31 gate, retained raw controls, and independently verified cumulative ratings."""
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_wave_gate as gate


def binary_table(both, g1_only, g2_only, neither):
    return ([("sound", "sound")] * both + [("sound", "weak")] * g1_only
            + [("weak", "sound")] * g2_only + [("weak", "weak")] * neither)


def write_run(root, name, pairs, minute, *, retired=False, status="grading", **metadata):
    run = root / name
    (run / "graded").mkdir(parents=True)
    key, graded = [], {"g1": [], "g2": []}
    controls = [("check:1", "other:1", "sound", "sound", "wrong"),
                ("check:2", "other:2", "forced", "weak", "forced")]
    if retired:
        controls.append((*gate.RETIRED_CONTROL, "sound", "weak", "weak"))
    items = [(f"book:{i}", f"target:{i}", None, *pair) for i, pair in enumerate(pairs, 1)] + controls
    for i, (a, b, known, g1, g2) in enumerate(items, 1):
        common = {"a": a, "b": b, "type": "agrees"}
        row = dict(common, packet=1, order=i, part="A", brief="song", note="Fixture wording.",
                   teaches="Fixture observation.", kind="calibration" if known else "proposal")
        if known:
            row["known"] = known
        key.append(row)
        for role, grade in (("g1", g1), ("g2", g2)):
            graded[role].append(dict(common, grade=grade, teaches_holds=True, reason="Fixture judgment."))
    (run / "key.json").write_text(json.dumps(key))
    packet = run / "packet_1.md"
    packet.write_text("\n".join(f"## LINK {row['a']} -> {row['b']} type=AGREES" for row in key))
    brief = run / "briefs/song-grader-brief.md"
    brief.parent.mkdir()
    brief.write_text("Fixture brief.")
    seals = {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in (packet, brief)}
    (run / "blind-inputs.json").write_text(json.dumps({packet.name: seals}))
    sessions = []
    start = datetime(2026, 1, 1, tzinfo=timezone.utc) + timedelta(minutes=minute)
    for role in gate.ROLES:
        data = json.dumps({"links": graded[role], "poems": []}).encode()
        (run / "graded" / f"packet_1.{role}.json").write_bytes(data)
        sessions.append({"session_id": f"{name}-{minute}-{role}", "packet": 1, "role": role,
                         "reported_model": gate.PAIR[role], "effort": "high", "started_utc": start.isoformat(),
                         "elapsed_seconds": 2, "input_sha256": seals, "output_sha256": hashlib.sha256(data).hexdigest()})
    (run / "models.json").write_text(json.dumps(dict(graders=gate.PAIR, status=status,
                                                      grader_sessions=sessions, **metadata)))
    return run


class WaveGateTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.history = self.work / "history"
        self.history.mkdir()

    def test_kappa_is_diagnostic_including_undefined_and_exactly_half(self):
        for name, table, kappa in (("low", (3, 2, 2, 3), .2), ("constant", (7, 0, 0, 0), None),
                                   ("boundary", (7, 0, 8, 20), .5)):
            with self.subTest(name=name):
                run = write_run(self.work, "wave32-" + name, binary_table(*table), 2)
                report = gate.wave_gate(run, self.history)
                self.assertEqual(report["status"], "pass")
                self.assertEqual(report["pooled"]["kappa_sound"], kappa)
                self.assertEqual(report["rolling"]["kappa_sound"], kappa)
                self.assertFalse(report["rolling"]["warning"])
                self.assertEqual(set(report["criteria"]), {"joint_sound_at_least_20_percent", "controls_each_all_but_one",
                                                          "no_severe_sound_splits"})
        low_yield = write_run(self.work, "wave32-yield", binary_table(1, 0, 0, 5), 2)
        self.assertFalse(gate.wave_gate(low_yield, self.history)["criteria"]["joint_sound_at_least_20_percent"])

    def test_severe_veto_and_contested_ids_legacy_behavior(self):
        pairs = binary_table(15, 1, 1, 15) + [("sound", "forced"), ("wrong", "sound"), ("forced", "wrong")]
        run = write_run(self.work, "wave32", pairs, 3)
        report = gate.wave_gate(run, self.history)
        self.assertEqual(report["status"], "fail")
        for name, orders in (("severe_splits", [33, 34]), ("contested", [16, 17])):
            self.assertEqual(report[name]["n"], len(orders))
            self.assertEqual([(r["a"], r["b"], r["order"]) for r in report[name]["links"]],
                             [(f"book:{i}", f"target:{i}", i) for i in orders])
        old = write_run(self.work, "wave30", pairs, 1)
        self.assertEqual(gate.wave_gate(old), gate.local_gate(old)[0])
        self.assertEqual(gate.wave_gate(old)["status"], "pass")
        self.assertNotIn("rolling", gate.wave_gate(old))

    def test_only_named_wave31_release_control_retires_and_original_remains_required(self):
        pairs = binary_table(5, 0, 0, 5)
        for name in ("wave31", "wave31-retry", "wave31-regrade", "wave32"):
            run = write_run(self.work, name, pairs, 1, retired=True)
            report = gate.wave_gate(run, self.history)
            authorized = name in gate.RELEASE_ROUNDS
            self.assertEqual(report["status"], "pass" if authorized else "fail")
            c = report["controls"]
            self.assertEqual((c["total"], c["active"], c["retired"]), (3, 2, 1) if authorized else (3, 3, 0))
            self.assertEqual(c["original_calibration"]["g2"]["sound_agree"], 1)
            if authorized:
                self.assertEqual(report["calibration"]["g2"], {"n": 2, "exact": 1, "sound_agree": 1, "pass": True})
                self.assertEqual([(r["a"], r["b"], r["g1"], r["g2"]) for r in c["retired_links"]],
                                 [(*gate.RETIRED_CONTROL, "weak", "weak")])
        grade = self.work / "wave31-retry/graded/packet_1.g1.json"
        data = json.loads(grade.read_text())
        data["links"].pop()
        grade.write_text(json.dumps(data))
        self.assertEqual(gate.wave_gate(self.work / "wave31-retry", self.history)["status"], "incomplete")

    def test_warning_only_from_100_and_includes_failed_round(self):
        first = binary_table(10, 0, 11, 29)
        write_run(self.history, "wave31", first, 1, status="failed-wave")
        short = write_run(self.work, "wave32-short", binary_table(10, 11, 0, 28), 3)
        report = gate.wave_gate(short, self.history)
        self.assertLess(report["rolling"]["kappa_sound"], .5)
        self.assertEqual((report["rolling"]["n"], report["rolling"]["warning"]), (99, False))
        full = write_run(self.work, "wave32-full", [(b, a) for a, b in first], 3)
        report = gate.wave_gate(full, self.history)
        self.assertEqual((report["status"], report["rolling"]["n"], report["rolling"]["warning"]), ("pass", 100, True))
        self.assertAlmostEqual(report["rolling"]["kappa_sound"], 1039 / 2139)

    def test_real_completion_order_repeats_and_copied_tasks(self):
        pairs = binary_table(25, 0, 0, 25)
        original = write_run(self.history, "wave32-z-original", pairs, 1, status="failed-wave")
        shutil.copytree(original, self.history / "wave32-z-original-copy")
        fresh = write_run(self.history, "wave32-a-redo", pairs, 3, status="failed-wave")
        write_run(self.history, "wave32-later", pairs, 7)
        write_run(self.history, "wave30-external", pairs, 2)
        other = write_run(self.work, "wave33", pairs, 5)
        partial = gate.wave_gate(fresh, self.history)["rolling"]
        self.assertEqual([w["run"] for w in partial["waves"]], [original.name, fresh.name])
        self.assertEqual(partial["n"], 100)
        rolling = gate.wave_gate(other, self.history)["rolling"]
        self.assertEqual([w["run"] for w in rolling["waves"]], [original.name, fresh.name, other.name])
        self.assertEqual(rolling["n"], 150)
        self.assertEqual((rolling["unique_endpoint_pairs"], rolling["unique_proposals"],
                          rolling["repeated_proposal_ratings"]), (50, 50, 100))
        self.assertEqual(rolling["duplicate_copies"], ["wave32-z-original-copy"])

    def test_unverified_or_partly_reused_sessions_fail_closed(self):
        pairs = binary_table(5, 0, 0, 5)
        first = write_run(self.history, "wave31", pairs, 1, status="failed-wave")
        current = write_run(self.work, "audit-copy", pairs, 2, sealed_packets_from="wave32-retry")
        self.assertEqual(gate.wave_gate(current, self.history)["rolling"]["n"], 20)
        mp = current / "models.json"
        pristine = mp.read_text()
        m = json.loads(pristine)
        old_session = json.loads((first / "models.json").read_text())["grader_sessions"][0]
        m["grader_sessions"][0] = old_session
        mp.write_text(json.dumps(m))
        self.assertIn("reused or conflicting", str(gate.wave_gate(current, self.history)["problems"]))
        m = json.loads(pristine)
        m["grader_sessions"][0]["output_sha256"] = "0" * 64
        mp.write_text(json.dumps(m))
        self.assertIn("output digest", str(gate.wave_gate(current, self.history)["problems"]))
        mp.write_text(pristine)
        brief = current / "briefs/song-grader-brief.md"
        brief.write_text("Changed after grading.")
        self.assertIn("archived packet or grader brief", str(gate.wave_gate(current, self.history)["problems"]))
        brief.write_text("Fixture brief.")
        (first / "graded/packet_1.g2.json").unlink()
        self.assertEqual(gate.wave_gate(current, self.history)["status"], "incomplete")

    def test_same_provider_output_and_changed_sealed_brief_are_detected(self):
        pairs = binary_table(5, 0, 0, 5)
        prior = write_run(self.history, "wave31", pairs, 1)
        current = write_run(self.work, "wave32", pairs, 2)
        for run in (prior, current):
            path = run / "models.json"
            metadata = json.loads(path.read_text())
            metadata["grader_sessions"][0]["provider_output_sha256"] = "a" * 64
            path.write_text(json.dumps(metadata))
        report = gate.wave_gate(current, self.history)
        self.assertEqual(report["status"], "incomplete")
        self.assertIn("reused or conflicting", str(report["problems"]))
        (current / "briefs/song-grader-brief.md").write_text("A different brief.")
        self.assertIn("differs from its seal", str(gate.wave_gate(current, self.history)["problems"]))


if __name__ == "__main__":
    unittest.main()
