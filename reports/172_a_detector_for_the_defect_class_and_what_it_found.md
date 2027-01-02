# Report 172 — A mechanical detector for report 171's defect class, and the five it found

**Status:** computationally_predicted (CP-148). Corrects CP-147 (report 171) and CP-143 (report 167).
**Route:** L6 (sanctuary), canine lymphoma. **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.**
**Module:** `canine_onc.escape.kind_agreement_audit` — 13 exports, 7 tests.

## Why this report exists

Report 171's LIMITATIONS item 2 said: *"A detector for grid-slot type agreement is the obvious next
piece of platform work and is not done."* Naming work instead of doing it is the pattern this chain
keeps being called out for. This report builds the detector — and the detector immediately showed that
**report 171's own fix was partial**.

## 1. What a "kind" is, and why dimensional analysis does not help

Every quantity in this package is a dimensionless float or a per-day rate. What distinguishes a stage
share from an axis ratio is not its unit but **what it is a fraction of**. So the detector assigns each
quantity a *kind* from the naming conventions this package already follows, and flags comparisons
between incompatible kinds:

| kind | what it is a fraction or multiple of |
|---|---|
| `STAGE_SHARE` | a stage's contribution to **one axis's** engulfment rate |
| `AXIS_RATIO` | a ratio of stage shares **between axes** (σ, shared fraction) |
| `FOLD` | a multiplicative factor or suppression |
| `TIME_DAYS` | a duration, half-life or half-time |
| `RATE_PER_DAY` | a growth or kill rate |
| `POPULATION_FRACTION` | a fraction of cells, regions or draws |

It parses every escape module, walks each function body tracking the kind of locally bound names
(seeing through `min`/`max`/`sorted` over generators, which is how report 167's `easiest` was bound),
then types both operands of every comparison.

## 2. The control: does it find the case we already know?

A detector that cannot reproduce the hand-found case is not evidence about the cases nobody found.

```
target   : l6_brake_relief_ceiling.py:the_ceiling_at_the_governing_corner:ceiling/easiest
reproduced: True   (STAGE_SHARE vs AXIS_RATIO)
```

## 3. What it found — report 171's fix was partial

**Six instances, all the same kind pair, all in one module.** Report 171 marked exactly one of them.
The other five were live and producing published numbers:

| line | function | comparison |
|---|---|---|
| 336 | `the_ceiling_at_the_governing_corner` | `ceiling` vs `easiest` ← *the one report 171 found* |
| 337 | `the_ceiling_at_the_governing_corner` | `favourable_ceiling` vs `easiest` |
| 481 | `sweep_residual_suppression` | `myosin_share_at_relief` vs `need` |
| 518 | `brake_relief_monte_carlo` | `share` vs `governing` |
| 520 | `brake_relief_monte_carlo` | `share` vs `permissive` |
| 522 | `brake_relief_monte_carlo` | `myosin_share_at_relief` vs `governing` |

All six are adjudicated **KNOWN DEFECT** — not `LATENT RISK`. They are the same error.

## 4. What does not survive

Report 167's **headline robustness verdict** was built on line 481:

| quantity | report 167 published | corrected ratio | survives |
|---|---|---|---|
| residual-suppression sweep | **ROBUSTLY_OPEN** at 0.0000 | **PARAMETER_SENSITIVE** at 0.3347 | **no** |
| Monte Carlo governing fraction | 0.0679 | 0.4089 | **no** |
| Monte Carlo permissive fraction | 0.9546 | 1.0000 | **no** |

Report 167 read its `ROBUSTLY_OPEN at 0.0` under report 150's rule in mirror image — *a sweep that
cannot accept over an intervention's complete physical range is a statement about capacity*. That
reading was applied to the wrong quantity. It does not hold: the corrected sweep both accepts and
refuses inside the declared range, which is the condition under which a sweep measures biology rather
than the choice of bracket.

Corrected companions now live in `l6_relief_axis_equaliser` as `corrected_relief_robustness()` and
`corrected_relief_monte_carlo()`. Report 167's functions are **preserved as it computed them**, each
carrying a withdrawal marker naming its replacement, so the record stays readable.

## 5. What this does and does not change

It does not move L6. Report 171 already established that the real ask is **relief depth** — residual
suppression ≤ 1.4475–1.7446 of 12.16, 77.7–85.2% of the log-range, which no single named arm delivers
— and nothing here touches that. The corrected numbers are more favourable than report 167's, and still
short: the corrected sweep is PARAMETER_SENSITIVE, not ROBUSTLY_CLOSED.

What it changes is the **audit surface**. A real defect went through every existing detector:
`defect_class_audit` types ownership, not comparisons; `bound_enforcement_audit` checks declared
bounds; `estimator_saturation_audit` checks estimators at limits. None types a comparison. That hole is
now covered, and the lesson generalises past this instance: **a hand fix to a defect found by reading
is partial by default**, because reading does not scale. Report 171 found one of six.

`program_closure_summary()` is unchanged: 9 closed / L6 partial / 0 open → **NOT DURABLE**.

## What this does not show

1. **It is not dimensional analysis.** Kinds are read off naming conventions. A badly named quantity is
   invisible, so a clean scan is not a proof of correctness.
2. **No interprocedural inference.** A kind entering as a parameter, or returned by a helper whose name
   carries no convention, is untyped and its comparisons go unchecked.
3. **It cannot type a comparison against a bare numeric literal.** A share compared against `0.6144`
   written as a literal is the report 167 defect with the name removed, and this detector passes it.
4. **The incompatible-pair table is a declared judgement**, asserted in `INCOMPATIBLE_KIND_PAIRS`, not
   derived. A pair left out is not checked.
5. **The triage is a declared judgement.** All six here are adjudicated; a future finding not
   individually adjudicated records as `LATENT RISK`, meaning *seen*, not *wrong*.
6. **It closes no escape route.** L6 stays PARTIAL; the programme stays NOT DURABLE.

## Falsification

- A comparison this detector flags that is in fact correct on inspection would show the
  incompatible-pair table is too coarse.
- A dimensionally wrong comparison found by hand in a module this detector reports clean would show
  the convention mapping has a gap.
- Extending the detector to literal-valued comparisons, by resolving module-level constants to their
  kinds, would test whether item 3 above hides further instances. That work is **not done here**.
