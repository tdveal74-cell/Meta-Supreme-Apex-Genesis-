import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import estate as e


class TestEstate(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(
            (len(e.WORK), len(set(r["group"] for r in e.WORK.values())), len(e.LOOK)), (121, 16, 8)
        )
        for unit in e.UNITS:
            for slug in e.WORK:
                r = e.route(unit, slug, "item", "v1")
                self.assertFalse(r["execute"])
                self.assertTrue(r["source"].endswith(slug))

    def test_reuse(self):
        a = dict(unit="tqo", slug="collect-and-schedule-team-requests", item="00A", version="v1")
        self.assertEqual(
            [p["status"] for p in e.batch([a, a, dict(a, version="v2")])],
            ["draft", "reuse", "draft"],
        )

    def test_constraints(self):
        for n in [0, 9, True, -1]:
            with self.assertRaises(ValueError):
                e.route("tqo", "project-teammate", "A", "1", n)
        self.assertEqual(
            e.route("tsws", "project-teammate", "A", "1", 1)["status"], "director_hold"
        )
        with self.assertRaises(ValueError):
            e.route("tsws", "project-teammate", "A", "1", 1, "clip.mp4")
        with self.assertRaises(ValueError):
            e.route("tqo", "deep-security-scan", "A", "1", 1)
        with self.assertRaises(ValueError):
            e.route("other", "project-teammate", "A", "1")

    def test_identity(self):
        import hashlib
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "TQO_00A_After.mp4"
            path.write_bytes(b"fixture")
            v = hashlib.sha256(path.read_bytes()).hexdigest()
            args = ["tqo", "project-teammate", "TQO_00A", v, 1]
            r = e.route(*args, media=str(path))
            self.assertNotEqual(e.route(*args)["key"], r["key"])
            with self.assertRaises(ValueError):
                e.route("nco-forge", *args[1:], media=str(path))
            with self.assertRaises(ValueError):
                e.route("tqo", args[1], "TQO_00B", v, 1, str(path))
            path.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                e.route(*args, media=str(path), known=[r["key"]])
