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
            for run in ["wave30", *sources]:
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
            with patch.multiple(merge, GRADING=grading, GROUPS_DIR=out, SANGAM_OUT=root / "sangam/audit.json"):
                with redirect_stdout(io.StringIO()):
                    merge.main()
                    first = (out / "all_link_audit.json").read_bytes()
                    merge.main()
                self.assertEqual(first, (out / "all_link_audit.json").read_bytes())
                audit = json.loads(first)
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
            for sub in ["wave32/song", "wave32/epic", "wave32/archive", "wave32-retry/song"]:
                folder = root / sub
                folder.mkdir(parents=True)
                (folder / "key.json").write_text("[]")
            release = {"status": "accepted", "wave": 32, "run": "wave32", "grading_runs": ["wave32"],
                       "proposals": 0, "published": [], "contested": []}
            (root / "wave32/publication.json").write_text(json.dumps(release))
            merge.releases.cache_clear()
            self.addCleanup(merge.releases.cache_clear)
            with patch.object(merge, "GRADING", root):
                self.assertEqual(set(merge.releases()), {"wave32/song", "wave32/epic"})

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
