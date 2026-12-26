# Report 356 — The median is undefined, not unfound

Report 355 claimed all twenty-two anchored by treating three instruments as one standard. That
overreached, and it carried a real defect. Both are fixed here, and the fix improves the result.

## The defect: the pheochromocytoma citation was not pheochromocytoma-specific

Report 355 anchored pheochromocytoma on PMID 37662979. That paper covers **70 dogs with adrenal
tumours, of which only eight were pheochromocytomas**; its 95/89/89% disease-specific survival
describes the whole cohort, dominated by 49 hypercortisolism cases. Citing it as a pheochromocytoma
anchor asserted something the paper does not support — **exactly the defect class report 350 was
built to catch, committed by the report that cited report 350.**

Replaced by **PMID 35141905** (Enright 2022, Vet Surg), which is pheochromocytoma-specific: **53
dogs, all with pheochromocytoma**, 44 to discharge, median survival **1169 days**, follow-up 6–1653
days, recurrence suspected in 3 and metastasis in 8. The superseded PMID is gone from the anchor set,
not merely annotated — asserted in the tests.

## A seventeenth window anchor: the brain

`cns_tumour` carries a genuine median progression-free interval after all. **PMID 30308086**
(Schwarz 2018): **56 dogs** with symptomatic primary intracranial neoplasia across two radiation
protocols, **overall progression-free interval 663 days** (95% CI 497–828), and 608 days (95% CI
437–779) in the 20 × 2.5 Gy arm. That is the instrument itself, not a substitute for it.

It was missed because my earlier queries said "glioma" and "stereotactic" where this literature says
"meningioma" and "intracranial neoplasia". **The search was wrong, not the literature** — the same
lesson report 354 drew, applying once more.

This gives one disease two instruments, and they agree:

| instrument | result |
|---|---|
| window (PMID 30308086, 663 d) | net ≤ 0.01/day → delivered floor **K ≥ 0.02** |
| volumetric (PMID 42043980, −83%) | measured **K = 0.04** |

The measurement sits **above** the window's floor — which is what report 353 proved must happen,
since a window's floor is strictly below the bar and a therapy that shrinks tumours is above it.

## Why five cannot carry a window — as arithmetic, not search

A Kaplan–Meier median exists only once the curve crosses one half. Below that it is **undefined**,
not unfound, and no search produces one from a curve that never reaches it.

| disease | PMID | progressed | fraction | median |
|---|---|---|---|---|
| ctvt | 16109105 | 7 / 38 | 18% | undefined |
| hepatocellular_carcinoma | 15521445 | 5 / 48 | 10% | undefined |
| soft_tissue_sarcoma | 24724565 | 73 / 350 | 21% | undefined |
| thyroid_carcinoma | 22720993 | 0 / 15 | 0% | undefined |
| pheochromocytoma | 35141905 | 11 / 44 | 25% | undefined |

Computed from the counts the papers report and asserted in the tests, with the boundary checked both
ways (51/100 admits a median; 50/100 does not). A different cohort with worse outcomes could carry
one — but that would be a different population, not a better search.

## What this report claims

**Seventeen of twenty-two carry a median progression-window anchor. Five do not, because fewer than
half of each published cohort progressed.** Those five keep report 355's control-duration anchors,
labelled as the different instrument they are. Report 355's framing of all three instruments as one
satisfied standard is withdrawn.

## Limitations

The progressed fractions are read from abstracts, and a fraction computed from reported counts is not
a Kaplan–Meier estimate with censoring handled properly; dogs lost to follow-up could in principle
push a cohort past half, which is why each count is recorded with its denominator. The CTVT 18%
counts response failures rather than progression after response. Control duration certifies `K ≥ g`
and no more. Nothing here changes a closure verdict or promotes an open route.

> **Withdrawn in part at report 357.** The argument below — that five diseases cannot carry a median
> because fewer than half of each cohort progressed — rests on CRUDE event counts, which this report
> recorded as a limitation. That limitation is the operative fact: PMID 10909459 reports about 17%
> events among 48 dogs and publishes a median disease-free interval of 1082 days, because censoring
> reweights the risk set and composite endpoints count more events. Searching the AGGRESSIVE
> subpopulation anchored soft_tissue_sarcoma (1082 d) and hepatocellular_carcinoma (971 d). The
> impossibility claim is withdrawn; the pheochromocytoma correction and the cns_tumour window stand.
