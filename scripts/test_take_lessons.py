"""Offline regression fixtures only. Run from the repository root with unittest."""
import unittest

from scripts.take_lessons import summarize


class LessonTests(unittest.TestCase):
    row = dict(scope="fiction seating", cue="D07", defect="floating",
               content="fixture", take="A", revision="v1", range="F20-32",
               evidence="fixture/A", condition="knees bend before seat contact",
               fix="keep weight on feet until contact", retest="feet stay planted")

    def test_duplicate_and_reexport(self):
        other = dict(self.row, revision="v2", range="F2-14")
        check = summarize([self.row, self.row, other])
        self.assertEqual(check, summarize([other, self.row]))
        self.assertEqual(check["groups"][0]["distinct_takes"], 1)
        self.assertEqual(check["groups"][0]["status"], "OBSERVED")

    def test_repeat_cannot_promote(self):
        check = summarize([self.row, dict(self.row, take="B", evidence="fixture/B")])
        self.assertEqual(check["groups"][0]["status"], "REVIEW_ONLY")
        self.assertFalse(check["release"] or check["promote"])

    def test_context_isolation(self):
        self.assertEqual(len(summarize([self.row, dict(self.row, scope="training")])["groups"]), 2)

    def test_uncertainty_and_conflict(self):
        for change in [dict(evidence=""), dict(fix="other"), dict(failed_approved_fix="prior")]:
            check = summarize([self.row, dict(self.row, **change)])
            self.assertEqual(check["groups"][0]["status"], "HOLD")
        self.assertTrue(check["counterevidence"])
        self.assertTrue(summarize([dict(self.row, cue="D99")])["unverified"])
