import asyncio
import json
import os
import subprocess
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

from estate_comfy_dispatch import Hold, canonical, redeem, scoped

GRAPH = {"7": {"class_type": "TSWSSaveSequence", "inputs": {"filename_prefix": "SH070/front"}},
         "10": {"class_type": "LoadImage", "inputs": {"image": "SH070/frame.png"}}}
CAP = {"work_key": "tsws/sh070/test", "ticket": "a" * 64}


class DispatchTests(unittest.IsolatedAsyncioTestCase):
    async def test_only_verified_receipts_reach_queue(self):
        redeemed = False

        async def consume(wire):
            nonlocal redeemed
            if redeemed:
                raise Hold("redeemed")
            redeemed = True
            return {**wire, "consumed": True}

        runs = await asyncio.gather(*[redeem({"prompt":GRAPH}, CAP, True, consume) for _ in range(2)],
                                    return_exceptions=True)
        self.assertEqual(sum(result is None for result in runs), 1)
        self.assertIsInstance(next(result for result in runs if result is not None), Hold)
        for data, cap, broker in [
            ({"prompt": GRAPH}, None, consume),
            ({"prompt": GRAPH, "extra_data": {"x": 1}}, CAP, consume),
            ({"prompt": GRAPH}, CAP, AsyncMock(return_value={"consumed": True})),
            ({"prompt": GRAPH}, CAP, AsyncMock(side_effect=asyncio.TimeoutError)),
        ]:
            with self.assertRaises(Hold):
                await redeem(data, cap, True, broker)

    async def test_existing_non_tsws_path_and_protected_input_scope(self):
        generic = {"1": {"class_type": "LoadImage", "inputs": {"image":"TQO_FINISH/photo.png"}}}
        broker = AsyncMock(side_effect=AssertionError("unexpected call"))
        self.assertIsNone(await redeem({"prompt":generic}, None, False, broker))
        with patch.dict(os.environ, {"ESTATE_REQUIRE_ALL_PROMPT_GRANTS":"1"}):
            self.assertTrue(scoped(generic))
            with self.assertRaises(Hold):
                await redeem({"prompt": generic}, None, False, broker)
        self.assertTrue(scoped(GRAPH))
        self.assertTrue(scoped({"1":{"class_type":"LoadImage","inputs":{"image":"SH070_frame.png"}}}))
        with self.assertRaises(Hold):
            await redeem({"prompt":generic}, None, True, broker)

    def test_same_wire_form_as_n8n_for_numeric_ids_unicode_and_binary_floats(self):
        sample = {"graph":GRAPH, "nums":[-0.0, 1.23, 1e-7, 1e-6, 1e20, 1e21, -1e-8, 0.000123456], "枝😀":"\n"}
        native = Path(__file__).resolve().parents[1] / "estate-dispatch.js"
        js = "const fs=require('fs');process.stdout.write(require(process.argv[1]).canonical(JSON.parse(fs.readFileSync(0,'utf8'))))"
        expected = subprocess.check_output(["node", "-e", js, str(native)], input=json.dumps(sample), text=True)
        self.assertEqual(canonical(sample), expected)


if __name__ == "__main__":
    unittest.main()
