"""Section 4 controls, supplemental Wave 32 scoring and verified cumulative ratings."""
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_wave_gate as gate


def binary_table(both, g1_only, g2_only, neither):
    return ([("sound", "sound")] * both + [("sound", "weak")] * g1_only
            + [("weak", "sound")] * g2_only + [("weak", "weak")] * neither)


def write_run(root, name, pairs, minute, *, retired=False, controls=None, status="grading", **metadata):
    run = root / name
    (run / "graded").mkdir(parents=True)
    key, graded = [], {"g1": [], "g2": []}
    if controls is None:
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

    def test_reviewed_retirement_uses_only_two_reversals_on_the_sealed_ballots(self):
        run = write_run(self.work, "wave33", binary_table(3, 1, 1, 2), 1,
                        controls=[("check:1", "other:1", "sound", "weak", "weak"),
                                  ("check:2", "other:2", "sound", "sound", "weak")])
        packet = "packet_1"
        original = gate.read_json(run / "key.json")[-2]
        review = {k: original[k] for k in ("a", "b", "type")}
        review.update(assessment="The proposed distinction requires a detail absent from the lines.",
                      input_sha256=gate.sealed_inputs(run, run / (packet+".md")),
                      ballot_sha256={g: hashlib.sha256((run/"graded"/f"{packet}.{g}.json").read_bytes()).hexdigest()
                                     for g in gate.ROLES})
        path = run / "control-retirements.json"
        path.write_text(json.dumps([review]))
        result = gate.wave_gate(run, self.history)
        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["controls"]["active"], 1)
        reasons = result["controls"]["retired_links"][0]["reasons"]
        self.assertEqual(reasons, {g:gate.read_json(run/"graded"/f"{packet}.{g}.json")["links"][-2]["reason"]
                                   for g in gate.ROLES})
        path.write_text(json.dumps([dict(review, a="check:2", b="other:2")]))
        self.assertEqual(gate.wave_gate(run, self.history)["status"], "incomplete")
        path.write_text(json.dumps([dict(review, ballot_sha256={})]))
        self.assertEqual(gate.wave_gate(run, self.history)["status"], "incomplete")

    def test_kappa_is_diagnostic_including_undefined_and_exactly_half(self):
        for name, table, kappa in (("low", (3, 2, 2, 3), .2), ("constant", (7, 0, 0, 0), None),
                                   ("boundary", (7, 0, 8, 20), .5)):
            with self.subTest(name=name):
                run = write_run(self.work, "wave34-" + name, binary_table(*table), 2)
                report = gate.wave_gate(run, self.history)
                self.assertEqual(report["status"], "pass")
                self.assertEqual(report["pooled"]["kappa_sound"], kappa)
                self.assertEqual(report["rolling"]["kappa_sound"], kappa)
                self.assertFalse(report["rolling"]["warning"])
                self.assertEqual(set(report["criteria"]), {"joint_sound_at_least_20_percent", "controls_each_all_but_one",
                                                          "no_severe_sound_splits"})
        low_yield = write_run(self.work, "wave34-yield", binary_table(1, 0, 0, 5), 2)
        self.assertFalse(gate.wave_gate(low_yield, self.history)["criteria"]["joint_sound_at_least_20_percent"])

    def test_severe_veto_and_contested_ids_legacy_behavior(self):
        pairs = binary_table(15, 1, 1, 15) + [("sound", "forced"), ("wrong", "sound"), ("forced", "wrong")]
        run = write_run(self.work, "wave34", pairs, 3)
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
        for name in ("wave31", "wave31-retry", "wave31-regrade", "wave34"):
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
        short = write_run(self.work, "wave34-short", binary_table(10, 11, 0, 28), 3)
        report = gate.wave_gate(short, self.history)
        self.assertLess(report["rolling"]["kappa_sound"], .5)
        self.assertEqual((report["rolling"]["n"], report["rolling"]["warning"]), (99, False))
        full = write_run(self.work, "wave34-full", [(b, a) for a, b in first], 3)
        report = gate.wave_gate(full, self.history)
        self.assertEqual((report["status"], report["rolling"]["n"], report["rolling"]["warning"]), ("pass", 100, True))
        self.assertAlmostEqual(report["rolling"]["kappa_sound"], 1039 / 2139)

    def test_real_completion_order_repeats_and_copied_tasks(self):
        pairs = binary_table(25, 0, 0, 25)
        original = write_run(self.history, "wave34-z-original", pairs, 1, status="failed-wave")
        shutil.copytree(original, self.history / "wave34-z-original-copy")
        fresh = write_run(self.history, "wave34-a-redo", pairs, 3, status="failed-wave")
        write_run(self.history, "wave34-later", pairs, 7)
        write_run(self.history, "wave30-external", pairs, 2)
        other = write_run(self.work, "wave35", pairs, 5)
        partial = gate.wave_gate(fresh, self.history)["rolling"]
        self.assertEqual([w["run"] for w in partial["waves"]], [original.name, fresh.name])
        self.assertEqual(partial["n"], 100)
        rolling = gate.wave_gate(other, self.history)["rolling"]
        self.assertEqual([w["run"] for w in rolling["waves"]], [original.name, fresh.name, other.name])
        self.assertEqual(rolling["n"], 150)
        self.assertEqual((rolling["unique_endpoint_pairs"], rolling["unique_proposals"],
                          rolling["repeated_proposal_ratings"]), (50, 50, 100))
        self.assertEqual(rolling["duplicate_copies"], ["wave34-z-original-copy"])

    def test_unverified_or_partly_reused_sessions_fail_closed(self):
        pairs = binary_table(5, 0, 0, 5)
        first = write_run(self.history, "wave31", pairs, 1, status="failed-wave")
        current = write_run(self.work, "audit-copy", pairs, 2, sealed_packets_from="wave34-retry")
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
        current = write_run(self.work, "wave34", pairs, 2)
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


class Wave32SupplementTest(unittest.TestCase):
    """Synthetic fixtures for the one-time gate; no provider is contacted."""
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.history = Path(tmp.name)
        for minute, name in enumerate(sorted(gate.RELEASE_ROUNDS), 1):
            write_run(self.history, name, binary_table(3, 0, 0, 2), minute)
        original = [(a, b, "sound", "weak", "weak") for a, b in sorted(gate.WAVE32_RETIRED)]
        original.extend((f"original:{i}", f"target:{i}", "sound", "weak" if i < 2 else "sound", "sound")
                        for i in range(7))
        self.run = write_run(self.history, "wave32", binary_table(49, 6, 12, 16), 3, controls=original)
        initial, _, _, digests = gate.read_round(self.run)
        initial_path = self.run / "initial-gate.json"
        self.save(initial_path, initial)
        sha = self.digest(initial_path)
        self.save(self.run / "verified-hold.json", {"gate_sha256": sha})
        self.save(self.run / "original-votes.json",
                  {"original_gate_sha256": sha, "proposals": 83, "individual_proposal_votes": 166,
                   "original_key_sha256": self.digest(self.run / "key.json"),
                   "original_blind_input_manifest_sha256": self.digest(self.run / "blind-inputs.json"),
                   "original_return_sha256": {p.relative_to(self.run).as_posix(): val for p, val in digests.items()}})
        controls = []
        for i in range(12):
            known = "sound" if i < 8 else "weak"
            controls.append((f"stable:{i}", f"target:{i}", known,
                             "weak" if i == 0 else known, "forced" if i == 11 else known))
        self.supp = write_run(self.run, "calibration-check", [], 5, controls=controls)
        for role in gate.ROLES:
            self.edit_ballot(role)
        self.expected = ((self.supp / "packet_1.md").read_text(), gate.read_json(self.supp / "key.json"))
        selection = patch("stable_control_pool.wave32_packet", return_value=self.expected)
        self.addCleanup(selection.stop)
        selection.start()

    @staticmethod
    def save(path, value):
        path.write_text(json.dumps(value))

    @staticmethod
    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def edit_ballot(self, role, changes=None):
        path = self.supp / "graded" / f"packet_1.{role}.json"
        ballot = gate.read_json(path)
        for i, item in enumerate(ballot["links"]):
            item["reason"] = f"{role} fixture reasoning on item {i + 1}."
        for i, grade in (changes or {}).items():
            ballot["links"][i]["grade"] = grade
        self.save(path, ballot)
        models_path = self.supp / "models.json"
        models = gate.read_json(models_path)
        session = next(r for r in models["grader_sessions"] if r["role"] == role)
        session.update(requested_model=gate.PAIR[role], uses=["production"], output_sha256=self.digest(path),
                       provider_output_sha256=hashlib.sha256(f"provider envelope {role}".encode()).hexdigest())
        self.save(models_path, models)

    def score(self):
        return gate.wave_gate(self.run, self.history)

    def test_11_passes_10_fails_and_union_of_misses_carries_both_reasons(self):
        report = self.score()
        self.assertEqual(report["status"], "pass", report.get("problems"))
        self.assertEqual(report["pooled"]["n"], 83)
        self.assertEqual(report["rolling"]["n"], 93)  # 83 + 5 proposals from each source round
        self.assertEqual(report["calibration"]["g1"], {"n": 12, "exact": 11, "sound_agree": 11, "pass": True})
        self.assertEqual(report["calibration"]["g2"], {"n": 12, "exact": 11, "sound_agree": 12, "pass": True})
        self.assertEqual([report["controls"][k]["g1"]["sound_agree"] for k in
                          ("original_calibration", "active_calibration")], [5, 5])
        self.assertEqual(report["controls"]["active_calibration"]["g2"]["sound_agree"], 7)
        self.assertEqual([len(r["reasons"]) for r in report["controls"]["retired_links"]], [2, 2])
        supplement = report["supplementary_calibration"]
        self.assertEqual(supplement["minimum_sound_matches"], 11)
        self.assertEqual(len(supplement["evidence_sha256"]), 7)
        self.edit_ballot("g2", {1: "weak", 8: "sound"})
        failed = self.score()
        self.assertEqual(failed["status"], "fail")
        self.assertFalse(failed["criteria"]["controls_each_all_but_one"])
        self.assertEqual(failed["calibration"]["g2"]["sound_agree"], 10)
        misses = failed["supplementary_calibration"]["misses"]
        self.assertEqual([(r["order"], r["missed_by"]) for r in misses], [(1, ["g1"]), (2, ["g2"]), (9, ["g2"])])
        for row in misses:
            self.assertEqual(row["reasons"], {g: f"{g} fixture reasoning on item {row['order']}." for g in gate.ROLES})
        self.assertEqual(failed["pooled"], report["pooled"])
        self.assertEqual(failed["rolling"], report["rolling"])

    def test_key_or_tamil_changes_and_missing_receipt_cannot_pass(self):
        path = self.supp / "packet_1.md"
        path.write_text(self.expected[0] + "Altered primary text.")
        self.assertIn("preselected", str(self.score()["problems"]))
        path.write_text(self.expected[0])
        key = self.supp / "key.json"
        self.save(key, [{**row, "known": "weak"} for row in self.expected[1]])
        self.assertIn("preselected", str(self.score()["problems"]))
        self.save(key, self.expected[1])
        models = self.supp / "models.json"
        m = gate.read_json(models)
        m["grader_sessions"].pop()
        self.save(models, m)
        self.assertEqual(self.score()["status"], "incomplete")

    def test_original_vote_tampering_and_source_session_reuse_fail_closed(self):
        source = gate.read_json(self.history / "wave31-retry/models.json")["grader_sessions"][0]
        path = self.supp / "models.json"
        models = gate.read_json(path)
        models["grader_sessions"][0]["session_id"] = source["session_id"]
        self.save(path, models)
        self.assertIn("reused", str(self.score()["problems"]))
        original = self.run / "graded/packet_1.g1.json"
        ballot = gate.read_json(original)
        ballot["links"][0]["reason"] = "Amended after the original gate."
        self.save(original, ballot)
        self.assertIn("original grader returns changed", str(self.score()["problems"]))


if __name__ == "__main__":
    unittest.main()
