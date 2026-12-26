# 299 — The dosimetry model for the reservoir route

**Status:** completed (model built and run). Claim level: `computationally_predicted`.
Verdict: the ten `L6` reservoir routes stay **PARTIAL**. Nothing here is a clinical
recommendation.

## Why this report exists

Report 297 left the ten `L6` distant-reservoir routes open on a framing argument. Report 298
replaced that with two prospective canine failures, which was better. Neither did the thing
invariant 7 actually asks for: a route closes on *real data **or a rigorous model***, and all
302 existing atlas closures are of the second kind. **I rejected `L6` on trial evidence
without ever building the model.** This report builds it.

The measured failures are what made the model possible, because they say what it has to
explain.

## The question the model answers

Why does the same class of compartment-covering arm **clear macroscopic pulmonary metastases**
(Khanna 1997, 2/4 complete regressions, stable >12 and >20 months
— [DOI](https://doi.org/10.1002/(sici)1097-0142(19970401)79:7%3C1409::aid-cncr19%3E3.0.co;2-3))
and **fail against occult micrometastatic disease** (Rebhun 2025, halted for futility with
survival inferior to controls — [DOI](https://doi.org/10.3389/fimmu.2025.1672790); Gualtieri
2025, no measurable change across 100 dogs — [DOI](https://doi.org/10.1111/vco.70005))?

Report 298 answered immunologically: surgery and chemotherapy suppressed the host effector
compartment, which Rebhun measured (PBMC cytotoxicity −18.2 ± 16.1%, P < 0.001). That is real,
but it cannot be the whole story — **elective nodal irradiation is not primarily an immune
effector and it failed too.**

## The model

A particle emitted inside a deposit deposits its energy there only if its track stays inside.
The mean chord length of a sphere is `4V/S = 4r/3`, so for range `R`:

```
phi(d, R) = min(1, (4r/3) / R),   r = d/2
D [Gy]    = 0.5767 * Delta[MeV] * phi * A_tilde[MBq*h/g]
```

The dose constant collects 3.6 × 10¹² decays/kg per MBq·h/g and 1.602 × 10⁻¹³ J/MeV. **Checked
against the textbook Y-90 figure:** at `phi = 1` it returns 0.538 Gy per MBq·h/g, which is
independently derivable (1 GBq fully absorbed in 1 kg → 49.8 Gy over 92.5 MBq·h/g). A test
pins it.

## What it predicts

| absorbed fraction `phi` | 200 µm micrometastasis | 2 cm mass |
|---|---|---|
| Y-90 β (11 mm range) | **0.0121** | **1.000** |
| Ac-225 α (~70 µm range) | **1.000** | 1.000 |

A long-range emitter loses **82-fold** on a micrometastasis and nothing on a macroscopic mass.
That is the observed trial pattern, **derived from geometry with nothing fitted to the
trials** — and it covers nodal irradiation, which the immunological explanation does not.

> The compartment arms failed on occult disease because the emission range was mismatched to
> the target size, not only because the host was immunosuppressed.

The model discriminates rather than approving everything. Against a micrometastatic deposit,
**Y-90 and Lu-177 fail at every corner** of both swept brackets; only the range-matched alpha
emitters clear the sterilising dose anywhere. A model that closed the route for any emitter
would be worthless.

## Why the route still does not close

At the **pessimistic corner** — a 50 µm deposit at the bottom of the assumed uptake bracket —
even Ac-225 gives a margin of **−0.547**. Report 296's discipline requires a conclusion to
survive every corner of its swept brackets, so this is sub-bar, and invariant 7 refuses
sub-bar closure. **The ten `L6` routes stay `PARTIAL`.**

A test (`test_299_the_route_is_not_promoted_because_the_margin_goes_negative`) exists
specifically to stop a future edit from promoting the route by widening a bracket or lowering
the sterilising dose.

## What the model achieves instead

It replaces a qualitative objection with **one measurable number.** Cumulated activity
concentration required to reach 50 Gy-equivalent:

| nuclide | 50 µm deposit | 1000 µm deposit |
|---|---|---|
| **Ac-225 α** | **2.21 MBq·h/g** | **1.05 MBq·h/g** |
| At-211 α | 7.65 | 4.25 |
| Y-90 β | 30 643 | 1 532 |
| Lu-177 β | 35 070 | 1 753 |

Two things follow. First, long-range emitters are off by **four orders of magnitude** — they
are not a worse candidate, they are not a candidate. Second, the entire reservoir question now
reduces to: **does a targeted radioligand achieve ≥ ~2.2 MBq·h/g in a canine micrometastatic
deposit?** Above that threshold the routes close; below it nothing in this inventory closes
them. Nobody has measured it in dogs.

That is a better place to leave an open route than either of the two previous reports managed:
report 297 said delivery was hard, report 298 said the trials failed, and neither said what
would settle it.

## Limitations

- **The mean-chord absorbed fraction is an approximation.** It assumes a spherical deposit,
  uniform source distribution and a single particle range; it ignores cross-fire from
  neighbouring deposits (which helps) and the dose gradient inside the deposit (which hurts).
  A Monte Carlo transport calculation would supersede it.
- **Ac-225's 27.5 MeV is the summed chain energy and assumes the daughters decay at the
  target.** Recoil escape of free daughters is a real and well-known problem; if daughters
  redistribute, the effective energy is a fraction of this and the threshold rises. This is
  the model's largest biological risk and is not captured by the swept brackets.
- **Three free parameters are assumptions, not measurements**, and are labelled as such in
  code: achievable uptake (1–100 MBq·h/g), deposit diameter (50–1000 µm), and the sterilising
  dose (50 Gy-equivalent). The alpha RBE is set to 3, the low end of the conventional 3–7.
- **The model says nothing about whether a ligand exists** for each of these ten diseases. It
  says that *if* a deposit is targeted, a range-matched emitter sterilises it. Target
  identification belongs to axis `L2`, and the ligand requirement is the main practical
  obstacle to building this arm.
- This closure would be `CLOSED_BY_FORWARD_MODEL` if it cleared the bar, i.e. a prediction. Per
  report 298, no route in this platform is closed by canine measurement.

## Status of the eleven unclosed routes after this report

| route | status | what would settle it |
|---|---|---|
| 10 × `L6` distant reservoir | `PARTIAL` | cumulated activity concentration in a canine micrometastatic deposit, against a 2.21 MBq·h/g threshold |
| 1 × insulinoma `L10` paraneoplastic neuropathy | `OPEN` | a measurement discriminating metabolic from immune-mediated nerve injury; the two imply opposite interventions and no canine data separates them |

Eleven routes remain unclosed. After three reports attacking them, that number has not moved —
but the reasons have gone from a framing argument, to two failed trials, to a named physical
threshold with a named measurement. The insulinoma route is untouched by this model and stays
open for the same reason it always has.
