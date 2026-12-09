# Scene-Locked: The Milo Animation Formula

[![Bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/cloudberry08/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/cloudberry08/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked formula for AI animation video of **Milo the Orange Cat and the Rain Lantern**: one prompt template, one character lock, one sound lock, one look — applied scene by scene from the first rainy street to the lantern's glow.

## The idea

Every scene prompt is built the same way:

```
[LOCK] + [SCENE] + [AUDIO] + [LOOK]
```

Only `SCENE` changes. `LOCK` (the cat's design, verbatim), `AUDIO` (rain loop, lantern hum, score, voice direction) and `LOOK` (lighting, colour, camera) are pasted identically into every scene, so nothing drifts between shots. A 6-step workflow with concrete tool-chain settings (seed 42, 24fps, 1024x576, teal-orange LUT) makes the formula runnable by a stranger without asking a question.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes `entry.txt` (995 characters) to the output directory. Runs are byte-identical.
