import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import bindings as b
import estate
import review_policy


def request(jobs):
    return dict(release=False, plans=list(review_policy._plans(estate.batch(jobs))))


class BindingTest(unittest.TestCase):
    def setUp(self):
        self.rows = [
            dict(
                r,
                active=True,
                isArchived=False,
                activeVersionId="live",
                versionId="draft",
            )
            for r in json.loads((b.ROOT / "registry/automations.json").read_text())[
                "workflows"
            ]
        ]

    def test_inventory(self):
        rows = b.bind(self.rows, request)
        self.assertEqual(len(rows), 77)
        self.assertEqual(len({x["workflow"] for x in rows}), 77)
        for x in rows:
            self.assertEqual(x["published"], "live")
            for p in json.loads(x["reviews"]):
                self.assertIs(p["execute"], False)
                if p["unit"] == "tsws":
                    self.assertEqual(p["review"], {"disposition": "director_hold"})
                else:
                    self.assertIn("hook", p["review"])
        self.assertEqual(b.bind(self.rows[::-1], request), rows)

    def test_unknown(self):
        for delta in (
            dict(name="changed"),
            dict(active=False),
            dict(isArchived=True),
            dict(activeVersionId=None),
        ):
            with self.assertRaises(ValueError):
                b.bind([dict(self.rows[0], **delta)] + self.rows[1:], request)

    def test_dedupe(self):
        row = dict(workflow="abc", published="live", last_run="9")
        event = dict(
            workflow="abc", published="live", mode="trigger", id=10, status="success"
        )
        for change in (
            dict(published="draft"),
            dict(workflow="other"),
            dict(mode="manual"),
            dict(status="waiting"),
            dict(id=9),
            dict(id=8),
        ):
            self.assertIsNone(b.event_patch(row, dict(event, **change)))
        self.assertEqual(
            b.event_patch(row, event), dict(last_run="10", result="success")
        )

    def test_empty_review_never_requests_catalog(self):
        from unittest.mock import Mock, patch

        import observe

        client = Mock()
        with patch.dict(sys.modules, {"link": client}):
            with self.assertRaisesRegex(ValueError, "empty reviews"):
                observe.evaluate({"reviews": "[]"}, {"id": 1})
        client.request.assert_not_called()
