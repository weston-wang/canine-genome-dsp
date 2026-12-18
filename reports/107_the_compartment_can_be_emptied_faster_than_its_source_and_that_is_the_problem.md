# Report 107 — The compartment can be emptied faster than its source, and that is the problem

**Status:** computationally_predicted (CP-082). **No route status changed.** The lymphoma program
stands at **9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.**

## What this report does

Report 105 left L6 as the only non-closed lymphoma route and stated its requirement as
**0.020263/day of additional compartment kill, demonstrated with a censored distribution**. Report
106 priced radiotherapy and found it cannot bear on L6 at all — PMID 42525883 excluded dogs with
central nervous involvement by design. This report takes the second of report 105's three
barrier-independent classes: **intrathecal delivery**, which does not improve penetration but makes
penetration irrelevant, because the drug is placed in the compartment.

The result is not the one report 105 expected. **Report 105's requirement is mis-specified.**
Additional compartment kill does not close L6 at *any* magnitude, and the intrathecal arm proves it
by supplying the largest kill rate anywhere in this program and still not closing the route.

## What the canine record contains

According to PubMed, **seven dogs** with CNS lymphoma treated with intrathecal chemotherapy (ITC)
are on record — six reviewed in PMID 37732143 ([DOI](https://doi.org/10.3389/fvets.2023.1209935))
plus its own case:

| Case | Duration | Modalities | Inverts to |
|---|---|---|---|
| PMID 37732143 (cytarabine + methotrexate, cisterna magna) | 25 d to neurological relapse | ITC + systemic | **refused** |
| LaRue et al. (cited ref 12), cytarabine alone | 3 d, no response | ITC + systemic | **refused** |
| three cases (cited ref 13) | ≤ 10 d | ITC + CNS RT + systemic | **refused** |
| one case (cited ref 13) | 84 d | 6× ITC twice weekly + 6× CNS RT + systemic | 0.048751/day (54.2%) |
| one case (cited ref 13) | 286 d | ITC + 44 Gy + CHOP, rescue CCNU | 0.077885/day (86.5%) |

**Five of the seven dogs invert to a negative kill rate** and are refused outright by
`l6_measured_population.invert_median`'s guard: a course shorter than **38.5 days** cannot have
reached report 094's pinned lethal-burden depth at all. Only two price. Report 105's 18-dog
population median (171 d, 77.5%) sits between them, so **taken as a whole denominator the
intrathecal series is worse than that population.** Quoting the 286-day case alone would invert the
evidence, and the module says so in `the_series_is_worse_than_the_population()["finding"]`.

## Three quantities the record does yield

1. **The first measured canine CNS lymphoma compartment burden.** PMID 37732143 reports a CSF
   nucleated cell count of **1,900/µL against a 0–5/µL reference interval**, with cytology showing
   abundant atypical large lymphoid cells and frequent mitotic figures — **2.580 logs** above the
   reference ceiling.
2. **A measured compartment clearance time.** Five of the six reviewed cases — those that received
   CNS radiotherapy alongside ITC — cleared CSF lymphoid neoplastic cells **between 2 and 10
   days**, by cytology. Against the burden above that is **0.594–2.970/day, 6.6× to 33× the bar**,
   by a wide margin the largest rate in this program.
3. **A derived per-dose depth.** The one case with a clean interval relapsed neurologically **25
   days** after a single ITC. Regrowth from nadir to the symptomatic threshold at the bar makes
   that interval worth **0.977 logs per dose**, 64.9% of the pinned depth. A compartment of *N*
   cells therefore needs `log10(N)/0.977` doses — **6.14 for 10⁶ cells**, almost exactly the
   six-dose twice-weekly schedule the 84-day case received.

The clearance window is only a rate once the burden cleared is known, so
`minimum_count_for_clearance_to_meet_the_bar()` reports the adverse end: clearance in 10 days
implies the bar only above **12.3/µL**, and in 2 days only above **6.0/µL**. The one measured count
exceeds both by two orders of magnitude. The burden and the window come from *different* cases in
the same series, so pairing them is a **cross-case splice**, declared in the claim's provenance.

## Not toxicity-limited, unlike report 106's arm

PMID 37732143 reports that ITC **is not associated with myelotoxicity** — systemic chemotherapy
resumed three days later with a two-day delay — and cites **1 complication in 112** canine
intrathecal procedures across 3.5–53 kg and 7 months to 14 years with no dose adjustment. One of
the six reviewed CNS cases is believed to have died of tentorial herniation secondary to ITC, which
is the real hazard and is mitigated by glucocorticoid pre-treatment. **So nothing measured bounds
the dose count below the 6–11 doses the depth arithmetic asks for.** Report 106's radiotherapy arm
is ceilinged by marrow; this one is not.

## Why the route does not close anyway

The CNS compartment is not a closed system. It is refed from the systemic compartment, and **no
module in this package modelled that**: `program_simulation.simulate_program` partitions
`cns_seeding_fraction` **once at t = 0** and then evolves the two compartments independently. The
one-time partition is the wrong model, not the wrong number. Adding the exchange term gives

```
dC/dt = (g − k_cns)·C + σ·S
dS/dt = (g − k_sys)·S
```

which is **triangular**, so its eigenvalues are exactly `g − k_cns` and `g − k_sys`. Hence:

> **While σ > 0 the CNS compartment cannot decline faster than the systemic compartment.**

A large `k_cns` buys a lower *floor*, not a faster *decline*. In quasi-steady state the compartment
sits at `C* = σ·S/(k_cns − k_sys)`, proportional to the systemic burden, so emptying the compartment
requires emptying its source: `C* < 1` needs `S < (k_cns − g)/σ`.

At the guarded bar (`k_sys` = 0.099/day, the minimum the program's own margin guard demands) a
10¹¹-cell systemic burden declines at 0.009/day net and takes **2,814 days** to reach one cell. The
systemic depth that must be reached first, and the time it takes:

| σ /day | k_cns 0.594/day | k_cns 2.970/day |
|---|---|---|
| 10⁻⁸ | 3.30 logs, 844 d | 2.54 logs, 650 d |
| 10⁻⁶ | 5.30 logs, 1,355 d | 4.54 logs, 1,162 d |
| 10⁻⁴ | 7.30 logs, 1,867 d | 6.54 logs, 1,673 d |
| 10⁻² | 9.30 logs, 2,379 d | 8.54 logs, 2,185 d |

`sweep_seeding_rate()` sweeps σ over four decades and is **deliberately generous to the arm**: the
compartment is held at the *fast* end of the clearance window **indefinitely** rather than for the
six doses the record reports, and no back-seeding from compartment to reservoir is modelled. It
still comes back **ROBUSTLY_OPEN, 0/2002.** The time is set by the reservoir, not by the arm.

This is the same mathematics `l8_shielded_compartment` found across a *phenotype* boundary — "it
declines as a sum of two, and the slower term dominates" — now found across a *compartment*
boundary. Credit to that module for the form of the argument.

## What this corrects, and what it costs

Report 105 asked L6 for additional compartment kill. The intrathecal arm supplies 6.6–33× the bar
of exactly that and the route stays PARTIAL, so **the requirement was the wrong one**. The
corrected requirement, in `the_corrected_requirement()`:

> Either a **maintained** compartment arm carried until the systemic reservoir is itself below
> `(k_cns − g)/σ` — 650–2,379 days of systemic therapy depending on σ — **or** a measured canine
> systemic-to-CNS seeding rate low enough that the quasi-steady floor is already below one cell.
> Neither is a penetration question and neither is a dose question.

And the structural cost, recorded rather than resolved:

> **L6 is not an independent route.** Its closure is conditioned on the systemic program's depth,
> and the ten-cell ledger cannot express a conditional cell. This is the same class of defect
> report 104 recorded when nine cells came to share one mechanism — correlation the conjunction
> cannot represent — in a different place.

Both are now carried in `_decide_l6`'s own notes, so the cell states its own correction. The status
is unchanged, decided by the penetration sweep report 105 wired in; **no deciding sweep was added**
and `n_swept_parameters` stays at 8.

## Negative results recorded

1. The intrathecal arm **closes no route**, and not because its rate is small — it is the largest
   in the program.
2. **Five of seven reported dogs are structurally unpriceable**: their courses are shorter than the
   38.5 days the pinned depth requires.
3. The ITC series **as a whole denominator is worse than report 105's 18-dog population.**
4. `sweep_seeding_rate()` is **ROBUSTLY_OPEN at every seeding rate** under a test deliberately
   generous in three ways.
5. The burden and the clearance window are a **cross-case splice** within one series.
6. Report 105's L6 requirement is **withdrawn as mis-specified**. A requirement that cannot be met
   at any magnitude was not a requirement.

## What would move this

- A **measured canine systemic-to-CNS seeding rate** — the one assumed parameter here, and now the
  binding unknown for L6. Serial paired CSF and peripheral-blood clonality on a treated canine
  cohort would give it.
- A canine ITC series reporting **CSF cytology at the end of a multi-dose schedule** with a
  censored survival distribution, which is what report 105's censored-shape criterion actually
  needs from this modality.
- A canine **CSF volume**, which this module avoids needing by working entirely in logs. With one,
  the 1,900/µL burden becomes an absolute compartment count and the dose arithmetic becomes
  absolute rather than relative.
- A **ledger that can express a conditional cell**, which neither report 104's correlated cells nor
  this report's conditional one can be represented in.

## Code

`src/canine_onc/escape/l6_intrathecal_arm.py`; 14 tests in `tests/test_onc_escape.py`;
`_decide_l6` gains the corrected requirement as its first note, with no change to its sweep or
status.
