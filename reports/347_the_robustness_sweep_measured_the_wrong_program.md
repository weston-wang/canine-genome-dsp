# 347 — The robustness sweep certified a program the verdict lacks

**Status:** completed, computationally_predicted. **Corrects reports 339–342's headline robustness
claim. The all-22 conjunction is unchanged; its stated margin is halved.**

## 1. The defect

Reports 339–342 built the package's broadest defence of its own conclusion: every per-day rate here
is modelled, no canine study reports a per-day log-kill, so the honest question is not whether the
rates are right but **whether the verdict turns on them**. The answer given was that closure survives
halving every rate.

That answer was measured on a different arm set from the one the verdict is about.

- The **verdict** program is each disease's own arms plus the six `FORWARD_CANDIDATE_ARMS`, assembled
  by `extend_with_forward_candidates`. That is what `every_disease_simulated_table` and
  `both_tiers_table` report, and what *"all 22 diseases close"* means.
- The **sweep** program was that **plus `ANTIGEN_INDEPENDENT_CANINE_ARMS`** — one further arm,
  `FORWARD radiotherapy-primed autologous NK transfer` at 0.095/day, belonging to **no** disease's
  program and never added by `extend_with_forward_candidates`.

`closure_under_global_rate_degradation` built `full = FORWARD_CANDIDATE_ARMS +
ANTIGEN_INDEPENDENT_CANINE_ARMS` and degraded that. One extra arm, and the headline flips:

| rate multiplier | verdict program | sweep program (+NK) |
|---|---|---|
| 1.00 | 0 | 0 |
| 0.75 | 0 | 0 |
| **0.50** | **21 — 3 diseases** | **0** |
| 0.33 | 70 — 10 diseases | 43 |
| 0.20 | 135 — 18 diseases | 123 |
| 0.10 | 168 — 22 diseases | 163 |

**"Closure survives halving every rate" is true of the swept program and false of the verdict
program.** The lowest multiplier at which the verdict program is still fully closed is **0.75, not
0.50** — the tolerance is a quarter, not a half.

This is not a claim that the NK arm is illegitimate; it has its own module and its own rate-covering
analysis, and `minimum_nk_rate_that_covers_the_gap` exists to price it. The defect is narrower and
worse: **a robustness result that certified the conclusion was computed with a proposal the
conclusion does not include.** `closure_robustness` now degrades the verdict program; the
side-by-side and the NK figures are retained in this report's module.

## 2. Why those three, and why it is not a seed artefact

The three that break at halving are **hemangiosarcoma, histiocytic sarcoma and lymphoma** — exactly
the three for which `per_disease_bars_19` derives no bar. They fall back to the global default of
0.090/day. Every other disease sits at 0.020–0.050 except leukemia at 0.120, which carries a 0.20/day
arm and so keeps headroom anyway.

Least headroom breaks first. **The breaking set is predicted by the bar table, not by the sweep** —
which is the cross-check that this is structural.

## 3. Why it matters rather than being a technicality

A tolerance of 0.75 only reassures if collective rate error is smaller than a quarter. Outside
lymphoma, nothing in the package bounds it.

`delivery_calibration` — the layer that resolves an in-vitro-derived rate into a delivered one, and
which report 346 showed had already resolved verdinexor — **covers lymphoma alone.** It imports from
`lymphoma_closure_program` and is parameterised by `CHOP_PFS_DAYS` and `LYMPHOMA_BAR_PER_DAY`. The
other 21 diseases' rates enter the simulation undiscounted.

Applying report 346's method to those arms' own cited anchors — at the end of a reported
time-to-progression the burden is back at presentation, so the time-averaged net rate over that
window is at most zero and the delivered kill is at most the bar:

| disease / arm | anchor | carried | implied bound | ratio |
|---|---|---|---|---|
| mct / toceranib | PMID 19470739 — median TTP 18.1 wk, ORR 42.8%, 145 dogs | 0.140 | 0.050 | **2.80×** |
| urothelial / mitoxantrone | PMID 12576466 — median TTF 194 d, 35.4% response, 48 dogs | 0.150 | 0.030 | **5.00×** |
| hemangiosarcoma / doxorubicin | PMID 17708397 — DOX disease-free interval 126 d | 0.150 | 0.090 | **1.67×** |
| hemangiosarcoma / metronomic | PMID 17708397 — LDC disease-free interval 178 d | 0.090 | 0.090 | **1.00×** |

**The last line is the control.** One arm in the package is already priced exactly at its
anchor-implied bound, so the arithmetic is the package's own and the other three are inconsistent
with it — not with an imported convention.

None of this says the carried rates are wrong. They are declared MODELLED, and a per-day kill
inferred from a median time-to-progression bounds a cohort median rather than measuring any dog;
responders plainly do better. What it says is that a **2–5× collective overstatement is a live
possibility on the package's own anchors, while the verdict tolerates only 0.75.** Those two numbers
do not sit together, and the honest report is that **the all-22 conjunction is rate-dependent at the
precision the package can currently justify.**

## 4. What is unchanged

All 22 diseases still close at the stated rates. Nothing here opens a route at η = 1.0. What changes
is the margin: the conjunction was presented as insensitive to a halving of every rate, and it is not.

## 5. Limitations

- Route counts are modelled, at `draws=48, seed=7`; a uniform multiplier explores one direction in a
  high-dimensional space, holding Bliss additivity, the mutation-supply model and the trait set fixed.
- The anchor-implied bound treats a median time-to-progression as a window over which the
  time-averaged net rate is at most zero. For a cohort median that is a statement about the median
  dog, not every dog.
- The NK arm is not removed and its figures are not discarded; both programs are reported.
- Only four arms have anchors reporting a progression window. The other 76 cannot be checked this
  way, so the 2–5× figure characterises those four, not the package mean.
