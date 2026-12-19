# Robot Arm Simulation (SO-101)

Training an SO-101 robot arm in simulation with reinforcement learning, and building tools to measure how well and how reliably it works.

Built on [MuJoCo Playground](https://github.com/google-deepmind/mujoco_playground)
(commit `ed49b25`). Everything here runs in simulation.

## What I built

- Work in progress.

## Setup

This repo uses the Python environment of MuJoCo Playground,
so the two repos sit side by side:

```
any-folder/
├── mujoco_playground/   # official repo, commit ed49b25
└── robot_arm_sim/       # this repo
```

1. Install [uv](https://docs.astral.sh/uv/).
2. Clone MuJoCo Playground and check out the tested commit:

       git clone https://github.com/google-deepmind/mujoco_playground.git
       cd mujoco_playground
       git checkout ed49b25

3. Create its environment (CPU only):

       UV_PYTHON=3.13 make sync-cpu

4. Clone this repo next to it:

       cd ..
       git clone https://github.com/fyz007/robot_arm_sim.git

Tested on macOS (Apple Silicon, CPU only) with Python 3.13.

## Run tests

Run these from the `robot_arm_sim` folder.

All tests:

    uv run --no-sync --project ../mujoco_playground pytest -q

Fast tests only (no simulation, no rendering):

    uv run --no-sync --project ../mujoco_playground pytest -q -m "not slow and not render"

Tests marked `slow` build the simulation; tests marked `render` need offscreen rendering.