"""Read-only local signal evidence. No speech inference, file updates or release verdict."""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path


def probe(path):
    path = Path(path).resolve(strict=True)
    if not path.is_file():
        raise ValueError("Expected a regular file")
    stamp = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            digest.update(block)
    args = ["-protocol_whitelist", "file", "-format_whitelist", "mov,matroska,webm,wav,mp3,flac"]
    metadata = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", *args, "-of", "json", "-show_entries",
        "stream=index,codec_type,codec_name,channels,sample_rate,start_time,duration", str(path)
    ]))
    audio = [x for x in metadata["streams"] if x["codec_type"] == "audio"]
    for stream in audio:
        result = subprocess.run([
            "ffmpeg", "-nostdin", "-nostats", "-hide_banner", "-xerror", *args,
            "-i", str(path), "-map", f"0:{stream['index']}", "-af",
            "asetpts=N/SR/TB,silencedetect=noise=-50dB:d=0.2,astats=metadata=0:reset=0",
            "-f", "null", "-"
        ], capture_output=True, check=True, text=True)
        log = result.stderr
        peak = re.search(r"Peak level dB: (-inf|-?[0-9]+(?:\.[0-9]+)?)(?=\s|$)", log.rsplit("Overall", 1)[-1])
        if not peak:
            raise ValueError("Audio peak unavailable")
        stream["peak_dbfs"] = peak[1]
        stream["signal"] = "digital silence" if peak[1] == "-inf" else "present"
        starts = re.findall(r"silence_start: ([0-9.e+-]+)", log)
        ends = re.findall(r"silence_end: ([0-9.e+-]+)", log)
        stream["quiet_intervals_s"] = list(zip(map(float, starts), map(float, ends), strict=True))
    after = path.stat()
    if (stamp.st_ino, stamp.st_size, stamp.st_mtime_ns) != (after.st_ino, after.st_size, after.st_mtime_ns):
        raise ValueError("Source changed during review")
    return {"file": path.name, "sha256": digest.hexdigest(), "streams": metadata["streams"],
            "audio_tracks": len(audio), "threshold_dbfs": -50, "minimum_quiet_s": 0.2,
            "time_origin": "first decoded sample of each stream",
            "performance": "unverified"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path, nargs="+")
    files = dict.fromkeys(p.resolve(strict=True) for p in parser.parse_args().media)
    print(json.dumps([probe(p) for p in files], indent=2))
