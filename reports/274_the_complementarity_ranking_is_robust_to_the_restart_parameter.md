# Report 274 — The complementarity ranking is robust to the RWR restart parameter (no-tuning control, M5)

**Claim level:** computationally_predicted (a no-tuning control hardening report 273; a measurement of the
platform's own objective across a parameter sweep — sets no clearance value, moves no escape route).
**Scope:** the Phase-1 lymphoma combination universe.
**Module:** `canine_onc.escape.the_complementarity_ranking_is_robust_to_the_restart_parameter`.

## The concern

Report 273 showed the combination engine's RWR `mechanistic_complementarity` objective is
decision-relevant. But RWR carries a **free parameter** — `restart`, the walker's teleport-to-seed
probability (default 0.3). A free parameter is a tuning degree of freedom, and methodological hatch **M5**
(metric gaming: cherry-picking the favourable metric) warns such a lever could be set to flatter the
result. The control: does the complementarity **ranking**, and the Pareto **novel frontier**, move with
the restart choice?

## Result (deterministic)

| restart | Spearman vs default (0.3) | front-0 size | frontier Jaccard vs 0.3 |
|---|---|---|---|
| 0.1 | 0.9995 | 8 | 1.00 |
| 0.2 | 0.9996 | 8 | 1.00 |
| 0.3 | 1.000 | 8 | 1.00 |
| 0.4 | 0.9998 | 10 | 0.80 |
| 0.5 | 0.9996 | 10 | 0.80 |

- **Ranking is essentially invariant** — Spearman ≥ 0.9995 vs the default across the whole range.
- **Frontier is identical across the low-restart regime containing the default** (restart ≤ 0.3 → 8 pairs,
  Jaccard 1.0); it admits only two more pairs at high restart (≥ 0.4), where the walker barely propagates.

## Interpretation

The restart parameter is **not a ranking-gaming lever**: the ordering does not move with it. The default
0.3 is **not cherry-picked** — it sits inside a flat region (0.1–0.3 give the identical 8-pair frontier),
not at a favourable peak. The mild frontier shift at high restart is small, monotone, and documented. This
is a specific no-tuning control supporting methodological route **M5** (already CLOSED); it changes no
grade and moves no route. The methodological ledger is unchanged: 6 CLOSED / 2 PARTIAL / 1 OPEN.

## Limitations

- Robustness to restart means the ranking is not a tuning artefact — **not** that the objective predicts
  anything (report 273: unvalidated).
- The frontier is default-regime stable, not restart-constant (two extra pairs at high restart).
- Extreme restarts near 0 (ignores seed) or 1 (no propagation) degenerate the walk and are outside the
  probed range.
- Does not change M5 or any grade.
- Full limits in `what_this_restart_control_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no escape route.**

## Reproduce

```python
from canine_onc.escape.the_complementarity_ranking_is_robust_to_the_restart_parameter import (
    restart_sensitivity)
r = restart_sensitivity()
assert r["ranking_is_robust"] and r["default_is_not_cherry_picked"]
```

Spearman is computed dependency-light in numpy (reused from report 273). No primary literature is cited.
