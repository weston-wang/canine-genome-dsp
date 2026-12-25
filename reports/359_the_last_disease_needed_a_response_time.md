# Report 359 — The last disease needed a response time

Twenty-one diseases carry a median progression window. CTVT does not, and after roughly eight
distinct searches across five reports the reason is **mechanical, not bibliographic**.

## Why CTVT has no progression window

CTVT is an **allogeneic transmissible cell line**, not a host-derived tumour. It carries foreign MHC,
is controlled by MHC-restricted recognition, regresses spontaneously in immunocompetent dogs after a
progressive phase, and is exquisitely vincristine-sensitive. Complete remission is reached in
essentially every treated cohort in the literature:

| PMID | cohort | outcome |
|---|---|---|
| 16109105 | 38 dogs | complete regression in 31, no recurrences over 7–49 months |
| 2366223 | 20 dogs, weekly IV vincristine | **all 20** complete remission, 1 recurrence in 12 months |
| 32557494 | 12 dogs, nasal form | **all 12** complete remission |
| 9826280 | 29 cases | radiotherapy effective even in 4 **chemotherapy-resistant** cases |
| 38952767 | **1 dog** | vulvar tumour cleared, recurred at uterine stump after 6-month DFI |

The refractory population exists **only as individual case reports** — resistance is too rare for
anyone to have assembled a cohort of it. The missing median follows from the disease being curable,
not from the search.

## The instrument that fits: time to complete remission

PMID 32557494 (Ignatenko 2020) treated **12 dogs** with nasal TVT on weekly vincristine 0.7 mg/m²,
in courses of 4–9 cycles with a **median of 5**, reaching **complete remission in all twelve**, all
disease-free over a median 23.5 months.

Complete remission clears the detectable burden. Clearing it in *T* days requires

```
K − g ≥ L·ln(10)/T
```

| course | T | K − g | **K** |
|---|---|---|---|
| 4 cycles (fastest) | 28 d | 0.16 | **0.19** |
| **5 cycles (median)** | **35 d** | **0.13** | **0.16** |
| 9 cycles (slowest) | 63 d | 0.07 | **0.10** |

This is a **response-time instrument, not a progression window**, and it is reported as one. It
shares its logic with report 355's volumetric anchor: both measure a burden that *fell*, and both
therefore return a delivered rate rather than a bound on growth.

## The two measurements bracket the forward pricing

The program now holds two direct delivered-kill measurements, and they fall on **opposite sides** of
the forward-candidate band (0.08–0.13/day):

| disease | therapy | measured K | vs forward |
|---|---|---|---|
| cns_tumour | 10-fraction definitive RT | **0.04/day** | **2.5× below** the 0.10 CNS-penetrant arm |
| ctvt | weekly vincristine | **≥0.16/day** | **1.23× above** the 0.13 GPX4 arm, the fastest |

Together they say what neither says alone. **The forward band is not fantastical** — a drug licensed
since the 1990s already exceeds its top end in a real dog. **But whether that rate is deliverable
depends enormously on the disease and the compartment, and the brain is where it fails.** That is a
sharper statement about the forward layer than any inversion in reports 348–353 produced, and both
halves are measured.

**The caveat is large.** CTVT is the most favourable case imaginable for a cytotoxic: foreign MHC, a
single clonal lineage transmitted between hosts rather than a heterogeneous host-derived tumour, and
an immune system already primed against it. Its 0.16/day is an **upper envelope** on cytotoxic
delivery, not a typical value, and no other disease in this package should be priced from it.

## All twenty-two

| instrument | n |
|---|---|
| median progression window | **21** |
| time to complete remission | **1** (ctvt) |

## Limitations

Twelve dogs, all with the nasal form, retrospective. The cycle count is a median of a 4–9 range, so
the derived figure is representative rather than a distribution — the tests assert the 4-cycle and
9-cycle bounds (0.19 and 0.10) so the spread travels with the number. The derivation assumes complete
remission corresponds to clearing the lethal-burden span of report 348's scale, the same assumption
every burden-scale result here rests on; if remission is declared at a higher residual burden the
true delivered kill is lower. Abstracts were read, not full texts. Nothing here changes a closure
verdict or promotes an open route.

> **Corrected at report 360.** The ledger here reported 21 diseases on a median progression window.
> That count was wrong: it carried no evidence per disease, and reading the endpoints back shows four
> instrument classes counted as one. The honest figure is **17 of 22** on a strict
> median-progression-interval standard — histiocytic_sarcoma is an ineffective-therapy bar anchor, mct
> a responders-only median, hemangiosarcoma and oral_scc median survival, and ctvt a response time.
> All 22 do carry some quantitative anchor. The defect was in the aggregation, not in the individual
> reports, each of which described its endpoint correctly.

> **Closed at report 362.** The CTVT gap this report left as unfinished work is closed there on
> EVIDENCE OF ABSENCE: PMID 39805316, a systematic review screening 3633 studies, states that cohort
> studies in vincristine-resistant cases are *required*, meaning they do not exist. The remission-time
> anchor derived here from 12 dogs (>=0.16/day) is corroborated by that meta-analysis, which implies
> 0.14 to 0.19/day across 4 to 6 weekly sessions. The forward path is named and tested: toceranib is
> the only one of ten agents to synergise with vincristine against a CTVT line in vitro.

> **Corrected at report 363.** The mechanism narrative here -- that CTVT regresses spontaneously in
> immunocompetent dogs -- overstates the natural-history literature. PMID 35240476 studied 22 dogs with
> NATURALLY ACQUIRED CTVT and found no immunological evidence for immune-induced complete spontaneous
> regression. That pattern is an experimental observation after deliberate transplantation. The
> delivered-kill anchor of >=0.16/day is untouched: it rests on complete remission ON VINCRISTINE, a
> treatment effect rather than spontaneous regression.
