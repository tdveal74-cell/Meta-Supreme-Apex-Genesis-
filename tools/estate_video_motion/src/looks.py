"""Offline OpenCV review treatments. Input is a BGR shot, without overlays."""

import json
from pathlib import Path

import cv2 as cv
import numpy as np

styles = json.loads((Path(__file__).resolve().parents[1] / "styles.json").read_text())


def treat(frame, number):
    if type(number) is not int or not 1 <= number <= 8:
        raise ValueError("invalid look")
    p = np.array([list(bytes.fromhex(x))[::-1] for x in styles[number - 1][1].split()], np.float32)
    h, w = frame.shape[:2]
    y, x = np.indices((h, w), dtype=np.int32)
    smooth = cv.bilateralFilter(frame, 7, 38, 4)
    luma = cv.cvtColor(smooth, cv.COLOR_BGR2GRAY)
    edge = cv.Canny(luma, 30, 78) > 0
    v = luma.astype(np.float32)

    def ramp(stops, colors):
        return np.stack(
            [np.interp(np.arange(256), stops, col) for col in np.array(colors).T], 1
        ).astype("float32")[luma]

    white = np.array([244, 248, 255], np.float32)
    if number == 1:
        a = p[np.digitize(luma, [48, 86, 175])]
        a[((x + y * 2) % 14 < 2) & (luma > 35) & (luma < 85)] = p[2]
        a[edge] = p[0]
    if number == 2:
        a = ramp([0, 60, 128, 208, 255], [p[0], p[1], p[2], p[3], white])
        a += cv.GaussianBlur(edge.astype("float32"), (0, 0), 3)[:, :, None] * p[3] * 1.6
        a[edge] = p[3]
    if number == 3:
        a = np.stack([p[0], p[1], p[2] * 0.78, p[2], white])[np.digitize(luma, [30, 61, 103, 171])]
        a = a * 0.67 + smooth * 0.33
        a[edge] = p[0]
    if number == 4:
        a = p[np.digitize(luma, [28, 66, 150])]
        a[np.roll(edge, 5, axis=1)] = p[3]
        a[edge] = p[0]
    if number == 5:
        a = np.stack([p[0], p[1], p[2], white])[np.digitize(luma, [32, 77, 159])]
        a[((x % 8 - 4) ** 2 + (y % 8 - 4) ** 2 < 14 - v / 8) & (luma > 28)] = p[0]
        a[np.roll(edge, -3, axis=1)] = p[3]
        a[edge] = p[0]
    if number == 6:
        a = ramp([0, 52, 93, 158, 255], [*p, white])
        disc = ((x - w * 0.21) ** 2 + (y - h * 0.32) ** 2 < (h * 0.21) ** 2) & (luma < 85)
        a[disc] = a[disc] * 0.36 + p[3] * 0.64
        a += (((x * 131 + y * 37 + x * y * 11) % 23) - 11)[:, :, None]
    if number == 7:
        a = ramp([0, 48, 104, 190, 255], [*p, white])
        a[((x + 2 * y) % 11 < 2) & (luma < 80)] = p[0]
        a[cv.dilate(edge.astype("uint8"), np.ones((2, 2), "uint8")) > 0] = p[0]
    if number == 8:
        a = ramp([0, 56, 105, 183, 255], [*p, white])
        b = cv.resize(
            cv.resize(a, (w // 6, h // 4), interpolation=cv.INTER_AREA),
            (w, h),
            interpolation=cv.INTER_NEAREST,
        )
        a = 0.52 * a + 0.48 * b
        a[edge] = a[edge] * 0.72
    return np.clip(a, 0, 255).astype("uint8")
