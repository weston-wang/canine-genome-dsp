# 344 — The forward layer carries 119 routes and not one watt of extra potency

**Status:** completed, computationally_predicted. **Generalises report 343's baseline test to all
nine forward arms. Contains a correction to this report's own first method.**

## 1. Why

Report 343 found a trap: an arm priced straight from a paper's own framing inherits that framing and
enters unchallenged, because it was never measured against the best thing already in the box. One
arm was caught and refused. The question that follows is whether the trap caught anything else — so
this puts AGENTS.md invariant 6 to **every** forward arm at once, in the package's own units rather
than in survival medians.

It finds no second refusal. It finds something more useful about what the forward layer is *for*.

## 2. The verdict does rest on the forward layer

Remove every forward arm and **119 routes open; 16 of 22 diseases stop closing.**

| | |
|---|---|
| open on licensed arms alone | **119** |
| open with the forward layer | **0** |
| diseases that depend on it | **16 / 22** |
| close on licensed arms alone *(as tiered)* | cns_tumour, ctvt, ~~leukemia~~, pheochromocytoma, pulmonary_carcinoma, thyroid_carcinoma |

Saying the forward layer is decoration would be false. For sixteen diseases the all-22 conjunction
is carried by it.

> **Corrected at report 345.** Leukemia appears on that list only because two of its three arms are
> priced from the canine *allogeneic transplant model* (PMID 12774055 — sustained engraftment in
> experimental dogs) rather than from treatment of dogs with leukemia, and are tiered as licensed.
> Exclude them and leukemia opens **nine** routes — the worst in the package. It closes again with
> the forward layer, so it belongs with the sixteen dependent diseases. **The provenance-filtered
> count is five, not six.**

## 3. And it contributes no potency at all

| | per-day log-kill |
|---|---|
| all nine forward arms | **0.05 – 0.13** |
| every disease's best licensed arm | **0.15 – 0.27** |

In the strongest form: **the weakest per-disease licensed maximum anywhere (0.15) still exceeds the
strongest forward arm (0.13).** No forward arm out-kills the licensed arms in any disease.

The entire forward layer is **less potent than therapy dogs already receive**, and it closes 119
routes regardless. That is the answer to whether these paths are vaporware, and it is the opposite of
what one would expect. A forward agent is not being asked to be a breakthrough. It is being asked to
**keep working where the potent arms stop** — to not be an efflux substrate, to not need a dividing
cell, to reach a compartment. What the licensed catalogue lacks is **coverage, not power.**

## 4. What the 119 routes are

From the simulation's own route tags, not from prose:

| route | open | mechanism |
|---|---|---|
| **L1/L3/L7** | **48 (40%)** | **efflux, bypass, clonal — chemo-resistance** |
| L5 | 16 | persister (quiescence) |
| L8 | 16 | niche / CAM-DR (adhesion) |
| L10 | 16 | metabolic plasticity |
| L6 | 15 | sanctuary / CNS |
| L2/L9 | 8 | antigen loss, immune evasion |

Chemo-resistance is two fifths of the whole dependence and **three times the next block**. The single
most valuable forward agent this package could acquire is therefore a systemic cytotoxic the
cross-resistant tail does not defeat — which is exactly what `FORWARD non-substrate cytotoxic` is,
and report 335 measured it closing 18 routes alone. **The forward layer is aimed at the right axis.**

## 5. A correction to this report's own first method

My first pass asked the question statically: per disease, which minimal trait conjunctions have a
deterministic state-kill below the bar at `momp_retention = 1.0`. It reported `in_cns` in nearly every
failing conjunction and concluded CNS access was the dominant gap. **That is wrong**, and the reason
is worth recording.

The static check multiplies each arm's kill by its CNS access *before* comparing to the bar, so a
compartment penalty contaminates every conjunction containing it. The simulation treats the sanctuary
as **one route of ten** and samples trait acquisition and MOMP blockade rather than fixing them.
Against the simulation, **L6 is 15 of 119, not the majority.** The static probe also returned the
*empty set* for multiple_myeloma and urothelial while the simulation opens seven routes in each —
which is how the bias was caught.

The static probe is a lower bound on failing conjunctions and a **biased estimator of which axis
dominates.** It is kept only as the negative result it is. The simulation decides.

## 6. Limitations

- Modelled routes in a modelled lattice at `draws=48, seed=7`; counts move with the seed and are
  bracketed, not exact.
- "Less potent than licensed therapy" compares per-day log-kill **within this package's own pricing**.
  It is not a clinical comparison, and the licensed rates are themselves modelled.
- Six diseases closing on licensed arms alone is not a claim that those six are solved — it is a
  claim about this lattice, with these arms, at these bars.
- This report measures the forward arms' **contribution**, not their provenance. Their evidence
  grades are unchanged.
