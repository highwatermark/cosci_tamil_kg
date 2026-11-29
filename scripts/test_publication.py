"""Publication regression using the archived Wave 31 evidence and isolated outputs."""
from collections import Counter
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merge_sangam_grades as merge
from verify_wave_release import check_wave32_controls


class PublicationTest(unittest.TestCase):
    def test_archived_wave31_and_legacy_counts(self):
        source = merge.GRADING
        sources = ["wave31-retry", "wave31-regrade"]
        votes = {}
        for run in sources:
            key, grades, problems = merge.score.load(source / run)
            for by_index in merge.score.match(key, grades, problems).values():
                for i, grade in by_index.items():
                    if key[i]["kind"] == "proposal":
                        votes.setdefault(merge.link_id(key[i]), []).append(grade["grade"])
            self.assertFalse(problems)
        ids = lambda rows: [dict(zip(("a", "b", "type"), key)) for key in rows]
        published = ids(k for k, g in votes.items() if g.count("sound") == 4)
        contested = ids(k for k, g in votes.items() if 0 < g.count("sound") < 4)
        manifest = dict(status="accepted", run=sources[-1], wave=31, grading_runs=sources,
                        proposals=47, published=published, contested=contested)
        with TemporaryDirectory() as directory:
            root = Path(directory)
            grading, out = root / "grading", root / "groups"
            grading.mkdir()
            for run in ["wave11", "wave30", *sources]:
                folder = grading / run
                folder.mkdir()
                for item in (source / run).iterdir():
                    if item.name != "publication.json":
                        (folder / item.name).symlink_to(item)
            for ignored in ["wave31", "wave32", "contested/batch1"]:
                folder = grading / ignored
                folder.mkdir(parents=True)
                (folder / "key.json").write_text("unaccepted evidence")
                (folder / "models.json").write_text("unaccepted provenance")
            (grading / sources[-1] / "publication.json").write_text(json.dumps(manifest))
            for cached in (merge.chapter_models, merge.releases, merge.run_models):
                cached.cache_clear()
                self.addCleanup(cached.cache_clear)
            load = merge.score.load
            def active_control_misses_teaching(path):
                key, returns, problems = load(path)
                if path.name == sources[-1]:
                    vote, = (v for v in returns["g1"][1][0] if v["a"] == "thirumurai11:1080")
                    vote["teaches_holds"] = False
                return key, returns, problems

            with (patch.multiple(merge, GRADING=grading, GROUPS_DIR=out, SANGAM_OUT=root / "sangam/audit.json"),
                  patch.object(merge.score, "load", side_effect=active_control_misses_teaching)):
                with redirect_stdout(io.StringIO()):
                    merge.main()
                    first = (out / "all_link_audit.json").read_bytes()
                    merge.main()
                self.assertEqual(first, (out / "all_link_audit.json").read_bytes())
                audit = json.loads(first)
                older_control, = (r for r in audit["links"] if
                                  (r["a"], r["b"]) == ("thirumurai11:1080", "purananuru:106"))
                self.assertTrue(older_control["teaches_holds"])
                self.assertTrue(any(g["role"] == "calibration" and g["teaches_holds"] is False
                                    for g in older_control["grades"]))
                current = [r for r in audit["links"] if r.get("publication")]
                self.assertEqual(Counter(r["grade"] for r in current), {"sound": 24, "weak": 23})
                self.assertEqual(Counter(r["publication"] for r in current),
                                 {"published": 24, "contested": 16, "rejected": 7})
                for row in current:
                    recorded = {(v["run"], v["grader"]) for v in row["grades"]
                                if v["reason"] and v["role"] == "proposal"}
                    self.assertEqual(recorded, {(s, g) for s in sources for g in ("g1", "g2")})
                    self.assertEqual(merge.graph_link(row, row["proposal"]), row["publication"] == "published")
                evidence = [r for r in audit["summary"]["runs"] if r.get("publication_run")]
                self.assertEqual(len(evidence), 2)
                self.assertTrue(all(r["calibration"][g]["n"] == 5 for r in evidence for g in ("g1", "g2")))
                older = [r for r in audit["links"] if r["proposed_in"] == "wave30"]
                self.assertTrue(any(r["grade"] == "weak" for r in older))
                self.assertTrue(all(merge.graph_link(r, {}) for r in older))

    def test_split_brief_source_uses_only_keyed_briefs_of_accepted_run(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for sub in ["wave35/song", "wave35/epic", "wave35/archive", "wave35-retry/song"]:
                folder = root / sub
                folder.mkdir(parents=True)
                (folder / "key.json").write_text("[]")
            release = {"status": "accepted", "wave": 35, "run": "wave35", "grading_runs": ["wave35"],
                       "proposals": 0, "published": [], "contested": []}
            (root / "wave35/publication.json").write_text(json.dumps(release))
            merge.releases.cache_clear()
            self.addCleanup(merge.releases.cache_clear)
            with patch.object(merge, "GRADING", root):
                self.assertEqual(set(merge.releases()), {"wave35/song", "wave35/epic"})

    def test_wave32_check_is_a_separate_control_source(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            original = root / "wave32"
            check = original / "calibration-check"
            check.mkdir(parents=True)
            for d in (original, check):
                (d / "key.json").write_text("[]")
            (check / "models.json").write_text('{"graders":{"g1":"fixture","g2":"fixture"}}')
            (original / "models.json").write_text('{"marker":{"bharathi":{"22":"fixture"}}}')
            manifest = {"status":"accepted", "wave":32, "run":"wave32","grading_runs":["wave32"]}
            release = original / "publication.json"
            release.write_text(json.dumps(manifest))
            for cached in (merge.releases, merge.run_models, merge.chapter_models):
                cached.cache_clear()
                self.addCleanup(cached.cache_clear)
            with patch.object(merge, "GRADING", root):
                with self.assertRaisesRegex(ValueError, "separate qualifying controls"):
                    merge.releases()
                manifest["supplementary_calibration"] = {"run":"wave32/calibration-check"}
                release.write_text(json.dumps(manifest))
                self.assertEqual(set(merge.releases()), {"wave32","wave32/calibration-check"})
                self.assertEqual(merge.chapter_models(), {("bharathi",22):"fixture"})

    def test_wave32_verifies_all_original_and_qualifying_control_records(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            run = root / "wave32"
            extra = "wave32/calibration-check"
            sources = {run.name: 9, extra: 12}
            retired = []
            audit = {"links": [], "summary": {"runs": []}}
            manifest = {"retired_controls": retired, "supplementary_calibration": {"run": extra}}
            for name, count in sources.items():
                source = root / name
                (source / "graded").mkdir(parents=True)
                keys, returns = [], {"g1": [], "g2": []}
                for i in range(1, count + 1):
                    ends = {"a": f"fixture:{name}:{i}", "b": "other:1", "type": "agrees"}
                    keys.append(dict(ends, part="A", kind="calibration", known="sound", packet=1, order=i))
                    held = name == run.name and i <= 2
                    if held:
                        retired.append(ends)
                    records = []
                    for g in returns:
                        vote = dict(ends, grade="weak" if held else "sound", reason=f"Fixture {g} {i}.",
                                    teaches_holds=True)
                        returns[g].append(vote)
                        records.append(dict(vote, run=name, order=i, packet=1, grader=g, role="calibration",
                                            retired_control=held))
                    audit["links"].append(dict(ends, grades=records))
                (source / "key.json").write_text(json.dumps(keys))
                for g, votes in returns.items():
                    (source / "graded" / f"packet_1.{g}.json").write_text(json.dumps({"links": votes, "poems": []}))
                active = count - 2 if name == run.name else count
                metrics = {g: {"n":active, "exact":active, "sound_agree":active} for g in returns}
                audit["summary"]["runs"].append(dict(run=name, calibration=metrics))
                field = "active_original_calibration" if name == run.name else "calibration"
                manifest["supplementary_calibration"][field] = metrics
            self.assertEqual(check_wave32_controls(run, manifest, audit),
                             dict(original_individual_votes=18, retired_individual_votes=4,
                                  supplementary_individual_votes=24))
            audit["links"][0]["grades"][1]["retired_control"] = False
            with self.assertRaisesRegex(ValueError, "original sealed ballots"):
                check_wave32_controls(run, manifest, audit)
            audit["links"][0]["grades"][1]["retired_control"] = True
            audit["links"][-1]["grades"][1]["reason"] = "Altered."
            with self.assertRaisesRegex(ValueError, "original sealed ballots"):
                check_wave32_controls(run, manifest, audit)

    def test_future_wave_and_missing_or_changed_claim(self):
        id1 = ("a:1", "b:2", "agrees")
        release = {"run": "wave32", "wave": 32, "proposals": 1, "published": [], "contested": []}
        merge.validate_publications({"wave32/song": release}, {"wave32": {
            "published": set(), "contested": set(), "rejected": {id1}}}, {"wave32/song": {id1}})
        with self.assertRaisesRegex(ValueError, "published list differs"):
            merge.validate_publications({"wave32/song": release}, {"wave32": {
                "published": {id1}, "contested": set(), "rejected": set()}}, {"wave32/song": {id1}})
        self.assertFalse(merge.graph_link({}, {}))
        self.assertFalse(merge.graph_link({"proposed_in": "wave32", "grade": "weak"}, {}))
        row = dict(proposed_in="wave32", publication="published", grade="sound",
                   a="a:1", b="b:2", type="agrees", book="a", proposal={"type": "agrees", "note": "original"})
        with self.assertRaisesRegex(ValueError, "differs from accepted claim"):
            merge.graph_link(row, {"type": "agrees", "note": "changed"})
        edge = dict(s="a:1", o="b:2", p="AGREES", audit="sound")
        merge.check_published_edges([row], ["a"], [edge])
        for invalid in ([], [edge, edge]):
            with self.assertRaisesRegex(ValueError, "exactly once"):
                merge.check_published_edges([row], ["a"], invalid)


if __name__ == "__main__":
    unittest.main()
