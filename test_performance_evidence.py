import shutil
import wave
from struct import pack

import pytest

from scripts.performance_evidence import probe


@pytest.mark.skipif(not all(shutil.which(b) for b in ("ffmpeg", "ffprobe")), reason="local media tools absent")
@pytest.mark.parametrize("value,expected", [(0, "digital silence"), (9000, "present")])
def test_signal_is_not_performance_approval(tmp_path, value, expected):
    source = tmp_path / "sample.wav"
    with wave.open(str(source), "wb") as out:
        out.setparams((2, 2, 8000, 0, "NONE", ""))
        out.writeframes(pack("<hh", 0, value) * 8000)
    original = source.read_bytes()
    result = probe(source)
    assert source.read_bytes() == original
    track = result["streams"][0]
    assert track["signal"] == expected
    assert result["performance"] == "unverified"
    if not value:
        assert track["peak_dbfs"] == "-inf"
        assert track["quiet_intervals_s"] == [(0.0, 1.0)]
    else:
        assert not track["quiet_intervals_s"]
