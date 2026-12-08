# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bal-mond/milo-formula-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bal-mond/milo-formula-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A production-ready prompt formula for AI animation video of **Milo the Orange Cat and the Rain Lantern** — one text (987 chars) that locks the character, the sound, and the look scene by scene, from the first rainy street to the lantern's glow.

## How it works

`main.py` (Python 3 stdlib only) writes the formula to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## Run

```sh
python3 main.py
```

## The formula at a glance

- **Character lock:** Milo — small orange tabby, round face, white chest, green eyes, three dark stripes on left ear, pink nose — plus the round brass Rain Lantern, described identically in every scene.
- **Scene-by-scene:** rainy street → lantern found → glow → ending at dawn.
- **Sound lock:** rain bed −18 dB, lantern hum 220 Hz sine, sparse piano 72 bpm.
- **Workflow:** Runway Gen-4 / Kling 2.1 image-to-video, seed 42 locked, 24 fps, 5 s clips, 30 steps, CFG 7, negative prompt, Topaz 4K upscale, DaVinci grade (teal shadows, amber highlights).
