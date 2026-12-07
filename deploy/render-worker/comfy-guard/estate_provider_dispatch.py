"""Private avatar Space dispatch. This module does not import any GPU runtime."""
import hashlib
import json
import os
import re
import shutil
import tempfile
from http.client import HTTPException as HttpClientError
from http.client import HTTPSConnection
from pathlib import Path


class ProviderHold(Exception):
    pass


def post_broker(wire):
    connection = HTTPSConnection("n8n.editforge.online", timeout=8)
    try:
        connection.request("POST", "/webhook/estate-worker-redeem-v1", json.dumps(wire),
                           {"content-type":"application/json"})
        r = connection.getresponse()
        data = r.read(4097)
        if r.status != 200 or len(data) > 4096:
            raise ProviderHold("Provider dispatch is on hold. Reconcile the owning run.")
        return json.loads(data)
    except (OSError, ValueError, HttpClientError) as exc:
        raise ProviderHold("Provider dispatch receipt unavailable. Inspect the owning run.") from exc
    finally:
        connection.close()


def file_digest(filename):
    with Path(filename).open("rb") as f:
        before = os.fstat(f.fileno())
        digest = hashlib.sha256()
        for chunk in iter(lambda:f.read(1024*1024),b""):
            digest.update(chunk)
        after = os.stat(filename)
        if not before.st_size or any(getattr(before,k)!=getattr(after,k)
                                     for k in ("st_dev","st_ino","st_size","st_ctime_ns","st_mtime_ns")):
            raise ProviderHold("Provider input changed during verification.")
        return digest.hexdigest()


def body_identity(audio, reference, shift, margin, mode, left, right):
    numbers = [shift,margin,left,right]
    if mode not in ("jaw","raw") or any(isinstance(x,bool) or not isinstance(x,(int,float)) or not float(x).is_integer() for x in numbers):
        raise ProviderHold("Unexpected provider settings.")
    values = dict(audio_sha256=file_digest(audio),reference_sha256=file_digest(reference),
                  bbox_shift=int(shift),extra_margin=int(margin),parsing_mode=mode,
                  left_cheek_width=int(left),right_cheek_width=int(right))
    # This body carries ASCII keys, hex and integer values; compact sorted JSON
    # is byte identical to the native gate's canonical representation.
    return hashlib.sha256(json.dumps(values,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def require_capability(key, ticket):
    if not isinstance(key,str) or not 1 <= len(key) <= 128 or not re.fullmatch("[0-9a-f]{64}",ticket or ""):
        raise ProviderHold("A current presenter dispatch is required.")


def provider_dispatch(key, ticket, args, *, delegate=False, broker=post_broker):
    require_capability(key, ticket)
    wire = {"ticket":ticket,"work_key":key,"route":"avatar.generate","body_sha256":body_identity(*args)}
    if delegate:
        wire["op"] = "delegate"
    receipt = broker(wire)
    if not isinstance(receipt,dict) or receipt.get("issued" if delegate else "consumed") is not True or any(
            receipt.get(k)!=wire[k] for k in ("work_key","route","body_sha256")):
        raise ProviderHold("The provider dispatch receipt did not match.")
    if delegate:
        if not re.fullmatch("[0-9a-f]{64}",receipt.get("ticket") or ""):
            raise ProviderHold("A provider ticket was not issued.")
        return receipt["ticket"]


def run_with_grant(key, ticket, args, gpu, *, broker=post_broker):
    require_capability(key,ticket)
    with tempfile.TemporaryDirectory(prefix="estate-presenter-") as private:
        paths = []
        for label, source in zip(("voice","reference"),args[:2], strict=True):
            suffix = Path(source).suffix.lower()
            if suffix and not re.fullmatch(r"\.[a-z0-9]{1,10}", suffix):
                raise ProviderHold("Unrecognized media extension.")
            target = Path(private)/(label + suffix)
            with Path(source).open("rb") as reader, target.open("xb") as writer:
                shutil.copyfileobj(reader,writer,1024*1024)
            target.chmod(0o400)
            paths.append(str(target))
        # The caller's file may change while the broker responds. Both the
        # broker digest and the GPU now use the private copies until return.
        submitted=(*paths,*args[2:])
        provider_dispatch(key,ticket,submitted,broker=broker)
        return gpu(*submitted)
