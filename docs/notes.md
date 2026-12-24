# Notes

## Part 2: Baseline training

Command (change `S` for each seed):

```bash
S=0 && mkdir -p runs/baseline_s$S && uv run --no-sync --project ../mujoco_playground playground train rsl_rl --env=SO101PickCube --device=cpu --seed=$S --logdir=runs/baseline_s$S --overrides='{"nworld": 64}' > runs/baseline_s$S/train.log 2>&1
```

| Seed | Training time | Final mean reward | Ran alone? |
|---|---|---|---|
| 0 | 4:52 | 133.06 | yes |
| 1 | 4:41 | 111.71 | yes |
| 2 | 4:55 | 119.85 | yes |

Reproducibility: I trained seed 0 twice with the same settings.
All results matched exactly over 1000 iterations, except training time increased from 4:52 to 4:57.