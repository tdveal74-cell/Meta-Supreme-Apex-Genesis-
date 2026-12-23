"""Contract tests for the offline motion selector. No render or live tool call."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bridge import Hold, plan, registry


class MotionBridgeTests(unittest.TestCase):
    def test_five_sources_pinned(self):
        sources = registry()["sources"]
        self.assertEqual(len(sources), 5)
        self.assertTrue(all(len(source["sha"]) == 40 for source in sources.values()))

    def test_both_shows_preserve_draft_only(self):
        for brand in ("tqo", "nco-forge"):
            result = plan(brand, "video-shotcraft", "PROOF-001")
            self.assertEqual(result["brand"], brand)
            self.assertEqual(result["status"], "DRAFT_ONLY")
            self.assertFalse(result["rendered"])
            self.assertFalse(result["deployed"])

    def test_unlicensed_motion_lab_refused(self):
        with self.assertRaises(Hold):
            plan("tqo", "motion-lab", "PROOF-001")

    def test_other_show_not_accidentally_routed(self):
        with self.assertRaises(Hold):
            plan("tsws", "video-shotcraft", "PROOF-001")

    def test_unknown_tool_refused(self):
        with self.assertRaises(Hold):
            plan("tqo", "unknown-tool", "PROOF-001")

    def test_finish_requires_local_source(self):
        for media in (None, "https://example.com/a.mp4", "../outside.mp4"):
            with self.assertRaises(Hold):
                plan("tqo", "video-motion-craft", "PROOF-001", media)

    def test_finish_only_draft(self):
        result = plan("tqo", "video-motion-craft", "PROOF-001", "/approved/example.mp4")
        self.assertEqual(result["role"], "existing_media_edit")
        self.assertIn("owner release approval", result["requires"])

    def test_content_id_not_path(self):
        for candidate in ("", "../../etc", "has spaces", ";rm"):
            with self.assertRaises(Hold):
                plan("nco-forge", "cinecode", candidate)

    def test_no_publication_or_spend_for_all_allowed(self):
        for tool in ("video-shotcraft", "every-frame-is-code", "cinecode"):
            result = plan("nco-forge", tool, "PROOF-001")
            self.assertIn("no automated publishing", result["restrictions"])
            self.assertIn("no new AI credits", result["restrictions"])


if __name__ == "__main__":
    unittest.main()
