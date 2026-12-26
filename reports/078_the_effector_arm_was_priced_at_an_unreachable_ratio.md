# 078 — The effector arm was priced at a ratio no dog can be given

**Status:** computationally_predicted. **This is a correction to how reports 072–077 priced
their added arm.** Ledger unchanged: 3 CLOSED / 6 PARTIAL / 1 OPEN → **NOT DURABLE**.

---

## 0. The assumption nobody in this repository had checked

Reports 072–077 all turn on one quantity: the rate an added antigen- and
resistance-independent arm must supply. Report 073 put it at 0.115967/day, report 077 at
0.101484/day, and report 074 asked whether a canine-measured effector could reach it. Every
one of those answers priced the arm as a **constant per-capita rate**, taken from canine
cytotoxicity assays run at effector-to-target ratios of 40:1, 20:1 and 10:1.

That pricing assumes the assay's ratio is deliverable in a dog. It is not.

According to PubMed, the measured 14-day autologous canine NK expansion yields
**258.9 ± 76.1 × 10⁶ cells** at a mean **19.0 ± 8.6-fold** expansion (Canter et al.,
*J Immunother Cancer* 2017, PMID 29254507, [DOI](https://doi.org/10.1186/s40425-017-0305-7)).
Against the presenting burden this package uses for canine multicentric lymphoma, 10¹¹ cells:

> achievable effector-to-target ratio = **0.00259 : 1** — about **3,862-fold below the
> lowest ratio any of the measurements was made at.**

A rate read off a 40:1 assay and applied at 0.0026:1 is not an extrapolation. The quantity
conserved between the two regimes is the kill **flux**, not the per-capita rate.

## 1. What replaces it, bounded by the same measurements at both ends

**Serial killing capacity** — targets killed per effector per day — comes from the same
assays: specific lysis divided by the ratio and the duration, `f/(R·t)`.

| product | lysis | ratio | capacity @ 1 d | capacity @ 1 h |
|---|---|---|---|---|
| NK 40:1 (PMID 41761154) | 0.980 | 40 | 0.0245 | 0.5880 |
| NK 20:1 (PMID 41761154) | 0.720 | 20 | 0.0360 | 0.8640 |
| CIK 10:1 (PMID 42526683) | 0.615 | 10 | 0.0615 | 1.4760 |

Capacity *rises* as the assay ratio falls, which is the signature of effector excess:
effectors with no target left to engage deflate the quotient. So these are **lower bounds**,
and the 10:1 figure is the most informative for the effector-scarce regime in vivo.

The rate law has two regimes and is bounded by a measurement in each:

* **Effector-limited** (presentation): flux = `capacity × E` cells/day, burden-independent,
  so the *per-capita* rate falls as 1/burden.
* **Target-limited** (minimal residual disease): per-capita rate saturates at the assay's
  own peak, `ln(1/(1−f))/t`.

Combined as `F = (cE)(pW)/(cE + pW)` — tends to `cE` for large accessible burden `W`, to
`pW` for small, bounded above by both, smooth.

## 2. The structural consequence: this is a consolidation arm

| capacity | dose | kill flux (cells/day) | crossover burden | logs of debulking first |
|---|---|---|---|---|
| 0.0245 | mean−2SD | 2.62e6 | 2.58e7 | **3.59** |
| 0.0245 | mean | 6.34e6 | 6.25e7 | 3.20 |
| 0.0245 | mean+2SD | 1.01e7 | 9.92e7 | 3.00 |
| 1.4760 | mean−2SD | 1.58e8 | 1.56e9 | 1.81 |
| 1.4760 | mean | 3.82e8 | 3.77e9 | 1.42 |
| 1.4760 | mean+2SD | 6.07e8 | 5.98e9 | **1.22** |

Between **1.22 and 3.59 logs of debulking must come from the other arms before the effector
can supply the required rate.** And the coupling runs the wrong way in exactly the corners
report 073 found failing: where the other arms are defeated by antigen loss the burden
*grows*, so the effector's per-capita rate *falls*. The constant-rate model could not
express that feedback at all.

## 3. The model, and that it is converged

`simulate_with_coupled_effector` keeps the nine priced arms in the linear generator exactly
as `simulate_with_flux` does (the generator and initial condition were factored out and are
shared, not duplicated). The effector is **not** an arm: its removal is a total flux spread
over the states it can reach in proportion to their abundance, so the per-capita rate it
imposes is an *output*. That makes the system nonlinear — no matrix exponential — and the
integration is explicit RK4.

Convergence, 9 arms + the CIK product at the 1-day capacity:

| step (days) | residual | integrated divisions |
|---|---|---|
| 0.10 | 6.396e−53 | 4.007972e10 |
| 0.05 | 6.406e−53 | 4.007957e10 |
| 0.02 | 6.431e−53 | 4.007966e10 |
| 0.01 | 6.421e−53 | 4.007962e10 |
| 0.005 | 6.423e−53 | 4.007961e10 |

Stable to three significant figures across a 20-fold step range. (The exact zeros seen at
coarse steps with the 1-hour capacity are denormal underflow, not instability.)

## 4. The result: the closure that was unanimous is no longer unanimous

Report 076's constant-rate arm closed **20,000/20,000**. Pricing the *same measured product*
by manufacture rather than by assay ratio, over 17 swept quantities (the twelve flux rates
plus dose, capacity, in-vivo half-life, per-dose engraftment and dose count):

| draws | closing | fraction | verdict |
|---|---|---|---|
| 400 | 375 | 0.93750 | PARAMETER_SENSITIVE |
| 2,000 | 1,881 | **0.94050** | **PARAMETER_SENSITIVE** |

Worst residual 9.34e5 cells in `systemic:chemo_resistant+antigen_negative+adherent`.

**This is the honest direction.** The earlier unanimity was partly an artefact of a pricing
that assumed an undeliverable ratio and continuous presence over the whole course.

## 5. What separates the failures — and it is not the dose

Medians over 700 draws, failing versus closing:

| quantity | closing | failing | ratio |
|---|---|---|---|
| **max_doses** | 13.59 | 3.69 | **0.272** |
| serial capacity (/day) | 0.1985 | 0.0578 | 0.291 |
| in-vivo half-life (d) | 5.72 | 1.84 | 0.322 |
| adherence_off (/day) | 0.0218 | 0.0078 | 0.356 |
| alpha_quiescence (/day) | 0.0095 | 0.0050 | 0.527 |
| resistant_fraction | 0.0302 | 0.0553 | 1.829 |
| mu_resistance | 9.63e−7 | 1.86e−6 | 1.936 |
| **dose_cells** | 2.566e8 | 2.518e8 | **0.981** |
| **per_dose_engraftment** | 0.750 | 0.760 | **1.013** |

> **The size of each dose is nearly irrelevant (ratio 0.98). Temporal coverage decides it.**

That is mechanistically forced, not a curiosity: in the saturated regime the rate is capped
by the assay peak, so a bigger dose buys nothing; in the effector-limited regime a four-fold
dose change does not bridge a 3-log gap. What a dose *does* buy is a window of time in which
the antigen-negative clone is opposed. Left unopposed it nets **+0.0597/day** against the
only two arms independent of both antigen loss and resistance (report 073), so a gap of 131
days — what 8 weekly doses leave of a 180-day course — is a 2,500-fold regrowth.

Directly:

| doses | half-life | engraftment | residual | closes |
|---|---|---|---|---|
| 4 | 1 d | 0.50 | 9.99 | **no** — `systemic:…+antigen_negative+adherent+plastic` |
| 8 | 1 d | 0.50 | 8.42 | **no** — same corner |
| 26 | 1 d | 0.50 | 4.02e−32 | yes |
| 4 | 7 d | 1.00 | 4.92e−51 | yes |

## 6. Nothing tested here closes at verified resolution

Conditioning on the complete 26-dose weekly course and sweeping the other sixteen:

| conditions | draws | closing | verdict | worst residual |
|---|---|---|---|---|
| 26 doses | 2,000 | 1,998 | PARAMETER_SENSITIVE | 228.7 |
| 26 doses, half-life 2 d | 2,000 | 1,993 | PARAMETER_SENSITIVE | 5,681 |
| 26 doses, half-life 3 d | 2,000 | 1,998 | PARAMETER_SENSITIVE | 3,636 |
| 26 doses, half-life 4 d | 2,000 | 1,998 | PARAMETER_SENSITIVE | 760 |
| 26 doses, half-life 5 d | 2,000 | 2,000 | *apparent* ROBUSTLY_CLOSED | 2.41e−17 |
| 26 doses, half-life 7 d | 2,000 | 2,000 | *apparent* ROBUSTLY_CLOSED | 1.47e−31 |
| **26 doses, half-life 7 d** | **20,000** | **19,997** | **PARAMETER_SENSITIVE** | **67,808** |

**The apparent unanimity was wrong.** At the resolution report 077 established as necessary,
the best case this module can construct — every dose given, weekly, for the full course, with
a 7-day in-vivo half-life — still fails 3 draws in 20,000, leaving 67,808 cells.

This is the rule-of-three failure reports 072–074 found three times and report 077 found in
its own first estimate, **caught here a fourth time, in a new module, by applying the
discipline built for it.** A 2,000-draw bound on the failure rate is 3/2,000 = 0.0015 and the
true rate is about 1.5e−4, so 2,000 draws cannot see it.

Note where the survivor sits: `CNS:chemo_resistant+adherent+plastic`, not the antigen-loss
corner. **Full temporal coverage converts an escape failure into a compartment failure**
— report 072's delivery problem — rather than removing it.

## 7. Where this leaves the ledger

**L4 was OPEN and stays OPEN.** Nothing here promotes any route. The effect of this report
is to make the closure *harder* and to name two gating quantities in place of one:

| | before (reports 074, 077) | after (this report) |
|---|---|---|
| gating quantity | per-cycle retention ≥ 0.978141 | dose count **and** in-vivo half-life |
| what it rests on | a constant rate from a 40:1 assay | capacity × effector number, two regimes |
| verdict of the sweep | ROBUSTLY_CLOSED (20,000/20,000) | PARAMETER_SENSITIVE (0.94050; best case 19,997/20,000) |
| arm's role | induction | **consolidation**, after 1.22–3.59 logs |

Neither gating quantity is measured in dogs. No canine study reports adoptive NK or CIK
in-vivo half-life or post-thaw recovery for a repeat-dosed product; PMID 29254507 reports
persistence of labelled cells qualitatively, without a decay constant.

## 8. Limitations

The serial capacity is **derived, not measured** — no canine study reports targets killed
per effector per day — and the derivation assumes effector excess, which makes it a lower
bound. The saturation form is a modelling choice, not a measured rate law. Effector
proliferation in the host is not modelled, only decay and re-dosing, so a product that
expands in vivo is under-priced here. **Per-encounter lethality is held at the assay's peak
for the whole 180-day course: effector exhaustion is not modelled, and that is the clearest
remaining optimism in this module.** Trafficking is a single access coefficient. The dose
count is capped and swept rather than derived, because no canine post-thaw recovery figure
exists to derive it from.

---

*According to PubMed.* Canter RJ, Grossenbacher SK, Foltz JA, et al. Radiotherapy enhances
natural killer cell cytotoxicity and localization in pre-clinical canine sarcomas and
first-in-dog clinical trial. *J Immunother Cancer* 2017;5(1):98. PMID 29254507.
[DOI](https://doi.org/10.1186/s40425-017-0305-7)
