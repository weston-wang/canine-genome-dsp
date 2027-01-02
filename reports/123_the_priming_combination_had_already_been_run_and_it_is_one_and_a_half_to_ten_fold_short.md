# 123 — The priming combination had already been run, and it is 1.5–10× short

**Status:** computationally_predicted (negative result). No route promoted, no route demoted.
Lymphoma stays 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN; the programme stays **NOT DURABLE**.

## What report 122 left, and why it was worth finishing

Report 122 converted L6's coupling from a vague gap into a specific, finite one. The CD47/SIRPα
arm **does** operate inside the CNS compartment — resident microglia are a measured, sufficient
effector — but its in-compartment monotherapy rate is sub-bar, and the authors of that work
named the mechanism themselves: *"the blockade of CD47 is only effective in combination with the
presence of prophagocytic signals such as calreticulin and phosphatidylserine."* Blockade
releases a brake; it does not supply an accelerator.

Report 122 named low-dose neuraxis radiation as the first candidate partner, left it unpriced,
and observed that report 118's radiotherapy refusal is about radiation **as a kill arm** and
does not reach a priming use, because calreticulin translocation requires neither MOMP nor
division.

**That experiment already exists.** According to PubMed, Lakshmanachetty *et al.*, *J Immunother
Cancer* 13(9), 2025 (PMID 40912739, [DOI](https://doi.org/10.1136/jitc-2025-012211)) ran exactly
it. This report prices it.

## What was measured

* Fractionated RT induced immunogenic cell death in patient-derived DMG and murine GBM lines,
  with **dose-dependent increases in surface phosphatidylserine, calreticulin, HSP70/90 and
  HMGB1** — the first two being precisely the signals report 122 identified as the missing
  factor. Radiation IC₅₀ 10–12 Gy for the human lines, 9.3 Gy (CT-2A) and 14.2 Gy (SB28).
* RT and anti-CD47 each promoted macrophage phagocytosis in vitro at 2:1 target:macrophage,
  **synergistically when combined**.
* In vivo, orthotopic, treatment from **day 18** to end of study: anti-CD47 16 mg/kg IP
  (anti-human, NSG) or 32 mg/kg IP (clone MIAP410, C57BL/6); RT 1 Gy × 3 over two weeks (6 Gy,
  NSG) or 3.3 Gy × 3 (10 Gy, C57BL/6); ~1×10⁵ cells implanted stereotactically.

| model | control | combination | monotherapies |
|---|---|---|---|
| BT245 (DMG PDX, pons) | 46 d | 58 d | **no effect on tumour growth** |
| SU-DIPGXVII (DMG PDX, pons) | 170 d | 210 d | **no effect on tumour growth** |
| CT-2A (murine GBM, syngeneic) | 36 d | 72 d | RT 58 d, anti-CD47 57 d, both significant |

**Every arm has a finite median.** The paper's own methods compare "number of days taken to
reach 50 % morbidity." Report 034's rule — a finite median refutes, only censored survival
closes — therefore already refuses, as it did in report 122. But a median extension is
*quantitative*, and that is the useful part.

## Turning a median extension into a rate

Death at a fixed lethal burden reached by exponential net growth from the implant. Treatment
starts at `t0`, so a treated animal grows at the control rate `g` for `t0` days and at `g − k`
after:

```
g·T_c = g·t0 + (g − k)(T_t − t0)   ⇒   k = g·[1 − (T_c − t0)/(T_t − t0)],   g = L·ln10 / T_c
```

Crediting the treatment only from day 18 **raises** the implied kill against the naive
`L·ln10·(1/T_c − 1/T_t)`, so the correction runs in the arm's favour and the refusals survive it
(pinned both ways by test).

`L`, the log-distance from implant to lethal burden, is the one unmeasured input and is **not
invented**: it is this platform's own `LETHAL_BURDEN_SWEEP` (2.5 × 10⁸–2.5 × 10⁹) over
`CD47_ENGRAFTED_CELLS` (1 × 10⁵) — **exactly the implant count this paper used** — giving
3.398–4.398 logs. That bracket is a *disseminated* lymphoma burden; an intracranial tumour kills
by mass effect at a lower burden, so using it over-states `L` and over-states every kill below.
Generous to the arm in all three models.

## The result

Against the guarded bar of **0.0990/day**:

| model | derived kill (/day) | verdict | logs needed to clear | implied burden |
|---|---|---|---|---|
| BT245 | 0.05103 – 0.06604 | **1.50–1.94× short**, ROBUSTLY_OPEN | 6.59 | 3.9 × 10¹¹ cells |
| SU-DIPGXVII | 0.00959 – 0.01241 | **7.98–10.33× short**, ROBUSTLY_OPEN | 35.08 | 1.2 × 10⁴⁰ cells |
| CT-2A | 0.14489 – 0.18753 | clears by 1.46–1.89×, ROBUSTLY_CLOSED | 2.32 | 2.1 × 10⁷ cells |

**Both patient-derived models refuse, and the refusal does not depend on the unmeasured
parameter.** Clearing would require 3.9 × 10¹¹ tumour cells inside a mouse brain for BT245, and
1.2 × 10⁴⁰ for SU-DIPGXVII. No physical lethal burden rescues either. That is the strongest form
of refusal this platform can produce from a survival curve: the conclusion is invariant over the
whole range of the only quantity that was not measured.

## The one model that clears is the one where the effect is least attributable to this arm

CT-2A differs from the two refusing models on three axes simultaneously — immunocompetent
C57BL/6 host rather than NSG, 10 Gy rather than 6 Gy, and the *weaker* antibody (PMID 30602457
records the anti-human mAb binding ~100-fold tighter, with NOD-SIRPα polymorphism further
favouring the xenograft setting).

The decisive tell is the monotherapy pattern. **In both NSG models neither monotherapy affected
tumour growth at all. In CT-2A both monotherapies extended median survival on their own** (58 d
and 57 d from 36 d). An effect that appears only once an adaptive immune system is present is
most plausibly carried by adaptive immunity — which this ledger **already prices under L9**, and
which cannot be spent twice. Strip that contribution and what remains are the two models where
the CD47 axis is isolated, both of which refuse.

This is not a quibble about one model. It is the difference between pricing *the arm* and
pricing *the host*.

## What this changes

Report 122 predicted the mechanism and named the partner. **The mechanism held**: the signals
are confirmed induced, dose-dependently, and the phagocytic synergy is confirmed in vitro. What
failed is the magnitude in vivo. Report 118 is further vindicated in both directions —
radiation did the priming job its kill-arm refusal left open, and still could not supply the
rate.

Two consecutive reports have now refused L6 on **experiments that were run** rather than on the
absence of data. Across reports 111–123 that is the material change in L6's standing:

| | basis of the L6 shortfall |
|---|---|
| 111–121 | a canine number nobody had measured |
| 122 | a measured sub-bar monotherapy rate in the compartment |
| **123** | **a measured 1.5–10× rate gap in the named priming combination, in the compartment** |

The deficit is no longer unlocated and no longer unmeasured. It is a 1.5–10× rate gap in a
specified two-agent combination, in the right compartment, robust over the one unmeasured input.

## What this does not establish

* It does not close L6, L5 × L6 or L7 × L6. The combination is decided **OPEN**.
* It does not transfer a glioma kill rate into canine lymphoma as a closure. The disease is
  glioma; this prices **the arm in the compartment**, not the disease. `primed_combination_claim()`
  is graded DERIVED, `load_bearing=False`, with the transfer direction declared.
* It does not assert an intracranial lethal burden. It states what the measured extension would
  require and lets that be judged.
* It does not use SB28. Its monotherapies did not significantly extend median survival and no
  control-versus-combination median pair is quoted for it, so there is nothing to invert — a
  `CombinationModel` refuses to be built from a non-extension, and the omission is recorded in
  the module rather than left silent.
* It does not claim the CT-2A margin for L6. Under the attribution above it belongs to L9.

## Verification

* `PYTHONPATH=src pytest` — 988 passed, 2 skipped (9 new tests).
* `ruff check src/canine_onc tests/test_onc_*.py scripts/run_phase1_lymphoma.py
  scripts/build_disease_explorer.py` — all checks passed. Wider `ruff check src tests`: 56
  errors, all pre-existing in `canine_dsp`, none in any file this report touched.
* `program_closure_summary()` — 9 CLOSED, `('L6',)` PARTIAL, `()` OPEN, **NOT DURABLE**.
* `audit_route_sweeps(grid_points=401)['n_swept_parameters']` — 8, unchanged.
* `audit_closure_guards()` and `guard_consistency_audit()` — both hold.
* `defect_class_audit` — 18 findings, unchanged: the new module introduces none.
* `canine_onc.escape.__all__` — 1406 names, zero duplicates, zero unresolved.

## The binding measurements, updated

1. **A censored-survival result** — survivors, not a longer finite median — for the primed
   combination in a model where the CD47 axis is isolated from adaptive immunity. This is now
   the single thing that would move L6, and a larger median extension is explicitly not it.
2. **A radiation dose-response for the priming effect**, separated from the kill effect. The two
   refusing models received 6 Gy and the clearing model 10 Gy; whether the dose or the host
   explains the difference is not resolvable from three models that differ on three axes.
3. **A phagocytic cycle time** (carried over from report 122), still the deciding parameter for
   the independent `(E:T)·Δf/τ` route to the same rate.
