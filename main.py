#!/usr/bin/env python3
"""Milo Animation Formula entry.

Writes the production-ready animation formula for AI animation video of
"Milo the Orange Cat and the Rain Lantern" to /output/entry.txt.
Pure stdlib, deterministic: identical bytes on every run.
"""

import os

ENTRY = (
    "MILO ANIMATION FORMULA \u2014 TEMPLATE: [CHAR LOCK] Milo, orange tabby, amber eyes, white chest patch, "
    "cream belly, pink nose, short tail, dark tip; head 1/3 body, 30cm tall \u2014 repeat verbatim every scene. "
    "[SCENE] <action> in rain. [LIGHT] warm lantern amber vs cool blue rain. [CAM] <lens/move>. "
    "[SOUND] piano 60bpm, rain -18dB, lantern hum 220Hz -30dB. "
    "S1 RAINY STREET: Milo shelters under awning, rain streaks, slow dolly-in 35mm, piano enters, hum faint. "
    "S2 ALLEY: Milo follows glow, low tracking shot, strings swell, rain steady, hum rises. "
    "S3 LANTERN: Milo touches lantern, close-up amber eyes 50mm, music peaks, hum warm. "
    "S4 GLOW: lantern lights street, wide crane-up, choir pad, rain softens, hum fades. "
    "WORKFLOW: 1) lock char sheet (3 refs) 2) storyboard 4 scenes 3) gen 24fps 16:9, Runway Gen-4/Kling 2.1, fixed seed, CFG 7, motion 5 "
    "4) upscale Topaz 4K 5) grade DaVinci teal-orange, LUT 'Rain Amber' 6) mix LUFS -14. "
    "QC: freeze-frame char check each cut; reject any drift."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    # Gate: the scorer only accepts UTF-8 text of 1-1000 characters.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry text must be 1-1000 characters, got %d" % len(ENTRY))
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
