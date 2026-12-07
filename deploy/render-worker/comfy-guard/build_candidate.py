"""Emit a candidate from the pinned installed Comfy server. Never modify the input."""
import argparse
import ast
import hashlib
from pathlib import Path

BASELINE = "6e3614c753c95b037e57e25dfc2de979de70136baad2a3abb5d2d32aaf05281e"
READ = '            json_data =  await request.json()\n            json_data = self.trigger_on_prompt(json_data)'
ENQUEUE = '                if valid[0]:\n                    outputs_to_execute = valid[2]'


def build(source):
    if hashlib.sha256(source).hexdigest() != BASELINE:
        raise ValueError("ComfyUI source drift. Inspect the deployed version.")
    text = source.decode()
    if text.count(READ) != 1 or text.count(ENQUEUE) != 1:
        raise ValueError("ComfyUI submission boundary changed.")
    text = text.replace(READ, '''            from estate_comfy_dispatch import Hold, redeem, scoped
            json_data =  await request.json()
            cap = json_data.pop("estate_dispatch", None)
            was_scoped = scoped(json_data.get("prompt"))
            if was_scoped and cap is None:
                return web.json_response({"error": "Estate dispatch grant required."}, status=409)
            json_data = self.trigger_on_prompt(json_data)''')
    text = text.replace(ENQUEUE, '''                if valid[0]:
                    try:
                        await redeem(json_data, cap, was_scoped)
                    except Hold as exc:
                        return web.json_response({"error": str(exc)}, status=exc.status)
                    outputs_to_execute = valid[2]''')
    ast.parse(text)
    return text


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("installed_file", type=Path)
    parser.add_argument("candidate_file", type=Path)
    args = parser.parse_args()
    if args.candidate_file.resolve() == args.installed_file.resolve():
        parser.error("output must be a separate candidate")
    with args.candidate_file.open("x") as out:
        out.write(build(args.installed_file.read_bytes()))
