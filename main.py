"""Milo Animation Formula entry writer.

Writes the single formula text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3 stdlib only.
"""

import os

ENTRY = (
    'MILO FORMULA \u2014 paste per scene, changing only [SCENE]: "Small orange '
    "tabby Milo, same proportions every shot: round face, white chest, green "
    "eyes, three dark stripes on left ear, pink nose; beside him a round "
    "brass Rain Lantern, warm amber glass, identical every scene. [SCENE] "
    '16:9, cinematic, soft rain, teal-blue night, amber lantern light." '
    "SCENES: 1 Rainy street: Milo shelters under an awning, dolly-in, rain "
    "on cobbles. 2 Lantern found: Milo paws the glowing lantern in a puddle, "
    "close-up, hum begins. 3 Glow: light spreads, Milo follows it through "
    "the alley, tracking shot. 4 Ending: Milo curls beside the lantern at "
    "dawn, wide shot, hum fades. SOUND: rain bed -18dB constant; lantern hum "
    "220Hz sine; sparse piano 72bpm; no voice, only purrs. WORKFLOW: Runway "
    "Gen-4/Kling 2.1 image-to-video, seed 42 locked, 24fps, 5s clips, 30 "
    'steps, CFG 7, negative: "extra limbs, morphing, text, watermark"; '
    "upscale Topaz 4K; grade DaVinci: teal shadows, amber highlights. "
    "Re-render any drift."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 chars, got %d" % len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
