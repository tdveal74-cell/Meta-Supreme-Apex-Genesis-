import tempfile
import unittest
from pathlib import Path

from estate_provider_dispatch import ProviderHold, provider_dispatch, run_with_grant


class ProviderTests(unittest.TestCase):
    def test_failed_grants_allocate_zero_and_one_matching_chain_runs_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            audio, ref = Path(tmp) / "fixture-audio", Path(tmp) / "fixture-reference"
            audio.write_bytes(b"synthetic fixture audio")
            ref.write_bytes(b"synthetic reference")
            args = (audio, ref, 0, 10, "jaw", 90, 90)
            key = "tqo/row/1/presenter/v1"
            continuation = "a" * 64
            child = "b" * 64
            delegated = set()
            consumed = set()
            calls = []

            def broker(w):
                ident = (w["work_key"], w["route"], w["body_sha256"])
                if w.get("op") == "delegate" and w["ticket"] == continuation and not delegated:
                    delegated.add(ident)
                    return {**w, "issued": True, "ticket": child}
                if (
                    "op" not in w
                    and w["ticket"] == child
                    and ident in delegated
                    and ident not in consumed
                ):
                    consumed.add(ident)
                    return {**w, "consumed": True}
                raise ProviderHold("rejected")

            def gpu(*a):
                calls.append(a)
                return "fixture-output"

            with self.assertRaises(ProviderHold):
                run_with_grant(key, "", args, gpu, broker=broker)
            with self.assertRaises(ProviderHold):
                run_with_grant(key, "c" * 64, args, gpu, broker=broker)
            ticket = provider_dispatch(key, continuation, args, delegate=True, broker=broker)
            ref.write_bytes(b"changed")
            with self.assertRaises(ProviderHold):
                run_with_grant(key, ticket, args, gpu, broker=broker)
            self.assertEqual(len(calls), 0)
            ref.write_bytes(b"synthetic reference")
            self.assertEqual(
                run_with_grant(key, ticket, args, gpu, broker=broker), "fixture-output"
            )
            with self.assertRaises(ProviderHold):
                run_with_grant(key, ticket, args, gpu, broker=broker)
            self.assertEqual(len(calls), 1)

    def test_replacement_during_receipt_cannot_change_gpu_input_and_private_files_expire(self):
        with tempfile.TemporaryDirectory() as tmp:
            audio, ref = Path(tmp) / "voice.wav", Path(tmp) / "look.png"
            audio.write_bytes(b"original voice")
            ref.write_bytes(b"original image")
            args = (audio, ref, 0, 10, "jaw", 90, 90)
            private_files = []

            def broker(w):
                replacement = ref.with_suffix(".new")
                replacement.write_bytes(b"replacement")
                replacement.replace(ref)
                return {**w, "consumed": True}

            def gpu(voice, image, *rest):
                private_files.extend([Path(voice), Path(image)])
                self.assertNotEqual(Path(image), ref)
                self.assertEqual(Path(image).suffix, ".png")
                self.assertEqual(Path(image).stat().st_mode & 0o777, 0o400)
                self.assertEqual(Path(image).read_bytes(), b"original image")
                self.assertEqual(Path(voice).read_bytes(), b"original voice")
                self.assertEqual(ref.read_bytes(), b"replacement")
                raise RuntimeError("synthetic delegate failure")

            with self.assertRaisesRegex(RuntimeError, "synthetic delegate failure"):
                run_with_grant("tqo/row1/work", "a" * 64, args, gpu, broker=broker)
            self.assertTrue(private_files)
            self.assertTrue(all(not path.exists() for path in private_files))
