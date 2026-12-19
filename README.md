# night-shift-operator-patch-v2
[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/tungviperls-rgb/night-shift-operator-patch-v2/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/tungviperls-rgb/night-shift-operator-patch-v2/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

A retro-futuristic mission patch for the operator who keeps the station
running at 3 a.m. Inside a stitched circular emblem, a round-headed robot
fights sleep on duty: one eye wide open, the other drooping shut with
drifting Z's, mouth caught mid-yawn. One hand waves hello while the other
grips an oversized steaming coffee mug stamped with a crescent moon.

Around the operator the deep-navy field is packed with patch detail: a
ringed planet, a cratered crescent moon, a dashed orbit sweep, a small
satellite, a tiny rocket on a dotted trail, a constellation, halftone
dots and hundreds of stars. The chest carries a working-looking control
panel with a gauge, coloured buttons, toggle switches and a signal trace,
and a clock badge reading 03:00 sits on the ribbon banner that carries
the NIGHT SHIFT lettering.

The artwork is drawn entirely in code with the Python standard library —
no image assets, no third-party packages, no network. Shapes are rendered
on a 2048x2048 canvas with gradients, stitch rings and fabric grain, then
downsampled to a crisp 1024x1024 PNG. The output is deterministic: every
run produces a byte-identical `entry.png`.

## Run it

```sh
python3 main.py
```

This writes `entry.png` (1024x1024) into `$MAKEFUN_OUTPUT_DIR` when that
variable is set, otherwise into `./output/`. Python 3 with only the
standard library is all that is required.

---

Entered on [make.fun](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e) — Night Shift Operator: Retro-Futuristic Mission Patch.
