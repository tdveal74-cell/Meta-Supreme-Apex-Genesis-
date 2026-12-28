import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from estate_avatar_dispatch import approved_bytes, authorize, delivery_file, pin_clip
from estate_comfy_dispatch import canonical
from fastapi import HTTPException


class BridgeTests(unittest.TestCase):
    def test_raw_submit_rejects_and_one_exact_ticket_dispatches_once(self):
        body = {"brand": "tqo", "approved_voice_audio": True, "audio_base64": "MOCK"}
        used = set()

        def broker(wire):
            self.assertEqual(wire["route"], "avatar.submit")
            self.assertEqual(
                wire["body_sha256"], hashlib.sha256(canonical(body).encode()).hexdigest()
            )
            if wire["ticket"] in used:
                raise HTTPException(409)
            used.add(wire["ticket"])
            return {**wire, "consumed": True, "continuation": "e" * 64}

        with self.assertRaises(HTTPException):
            authorize((None, None, body), "avatar.submit", consume=broker)
        args = ("a" * 64, "tqo/row/1/presenter/1", body)
        authorize(args, "avatar.submit", consume=broker)
        with self.assertRaises(HTTPException):
            authorize(args, "avatar.submit", consume=broker)

    def test_raw_approval_booleans_are_insufficient_and_positive_is_bound_to_bytes(self):
        flags = {"visual_reviewed": True, "reviewed_by": "Tee"}
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "result.mp4"
            p.write_bytes(b"synthetic")
            digest = hashlib.sha256(b"synthetic").hexdigest()
            row = {
                "result": json.dumps(
                    {"bridge_verified": True, "size_bytes": 9, "output_sha256": digest}
                )
            }
            binding = {"job_id": "syntheticjob", "output_sha256": approved_bytes(row, p)}
            with self.assertRaises(HTTPException):
                authorize((None, None, flags), "avatar.approve", binding)

            def broker(wire):
                self.assertEqual(
                    wire["body_sha256"],
                    hashlib.sha256(canonical({**binding, "body": flags}).encode()).hexdigest(),
                )
                return {**wire, "consumed": True}

            authorize(("f" * 64, "tqo/row/1/presenter/1", flags), "avatar.approve", binding, broker)
            with self.assertRaises(HTTPException):
                authorize(
                    ("f" * 64, "tqo/row/1/presenter/1", flags),
                    "avatar.approve",
                    binding,
                    lambda w: {**w, "route": "avatar.submit", "consumed": True},
                )
            p.write_bytes(b"changed!!")
            with self.assertRaises(HTTPException):
                approved_bytes(row, p)

    def test_delivery_serves_only_verified_snapshot_after_working_file_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            original = folder / "result.mp4"
            original.write_bytes(b"accepted")
            sha = hashlib.sha256(b"accepted").hexdigest()
            row = {
                "result": json.dumps(
                    {"bridge_verified": True, "size_bytes": 8, "output_sha256": sha}
                )
            }

            def decision(version):
                self.assertEqual(version, sha)
                original.write_bytes(b"changed!")

            got = pin_clip(row, folder, decision)
            row["approval"] = json.dumps({"estate_result_sha256": got})
            self.assertEqual(delivery_file(row, folder).read_bytes(), b"accepted")
            self.assertEqual(original.read_bytes(), b"changed!")
            legacy = {**row, "approval": json.dumps({"reviewed_by": "historical"})}
            self.assertEqual(delivery_file(legacy, folder).read_bytes(), b"accepted")
            self.assertNotIn("estate_result_sha256", legacy["approval"])
            original.write_bytes(b"accepted")
            with self.assertRaises(HTTPException):
                pin_clip(row, folder, lambda _: (_ for _ in ()).throw(HTTPException(409)))
            self.assertEqual(
                [p.name for p in (folder / ".estate-approved").iterdir()], [sha + ".mp4"]
            )
