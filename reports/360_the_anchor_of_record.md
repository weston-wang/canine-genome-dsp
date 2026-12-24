# Report 360 — The anchor of record, and a recount that goes the wrong way

Report 359 ended with a function returning a tuple of twenty-one disease names under the heading
"median progression window". **That tuple was not auditable** — no PMID, no cohort size, no window, no
endpoint — so nothing in the package could check whether each named disease met the standard the
tuple claimed for it. This report replaces the assertion with one evidence-bearing row per disease.

**The recount is unfavourable to the earlier claim: 17, not 21.**

## What the recount found

Reading the twenty-two endpoints back, **four distinct instrument classes had been counted as one**:

| disease | PMID | window | why it is not a median progression interval |
|---|---|---|---|
| **histiocytic_sarcoma** | 30478839 | 24 d | 10 dogs on lomustine, **authors record no discernible clinical benefit** — an ineffective-therapy cohort bounds the **growth bar**, not the delivered kill (report 353's arithmetic) |
| **mct** | 19470739 | 126.7 d | median TTP 18.1 weeks **among the 62 responders of 145 treated dogs** — conditioned on response, so not a cohort median |
| **hemangiosarcoma** | 29210452 | 172 d | median **survival** on continuous thalidomide, not a progression interval |
| **oral_scc** | 29911943 | 181 d | median **survival** for incompletely excised disease — report 354 flagged this at the time |
| **ctvt** | 32557494 | 35 d | **time to complete remission** — report 359 labelled it correctly as such |

The seventeen that do meet the standard: agasaca, cns_tumour, gastric_intestinal_carcinoma,
hepatocellular_carcinoma, insulinoma, leukemia, lymphoma, mammary, melanoma, multiple_myeloma,
nasal_carcinoma, osteosarcoma, pheochromocytoma, pulmonary_carcinoma, soft_tissue_sarcoma,
thyroid_carcinoma, urothelial.

## Where the defect was

**In the summing, and it is mine.** Each individual report described its endpoint correctly in the
row it wrote — report 354 explicitly flagged oral_scc as a survival median standing in for a
progression interval, and report 359 explicitly labelled CTVT a response-time instrument. The error
was introduced when those rows were aggregated into a name list that dropped the distinctions. A
tuple of strings cannot be audited; a table of evidence can.

The counts are now **computed from the rows**, and two tests make the overcount hard to repeat: one
asserts the class membership and that every PMID is a committed fixture record, the other refuses an
unenumerated instrument class at construction, so an unclassifiable row cannot silently default into
either the strict set or out of it.

## Two of the five are different evidence, not weaker evidence

- **histiocytic_sarcoma's ineffective cohort is the strongest bar instrument in the package.** A
  cohort where K ≈ 0 bounds *g* directly; that is how report 348 found the 0.19/day bar, 2.11× the
  default. Reclassifying it loses nothing.
- **CTVT's remission time is the only direct delivered-kill measurement outside the brain** (report
  359, ≥0.16/day).

**mct, hemangiosarcoma and oral_scc are genuinely softer** than the seventeen, and that is now visible
in the data rather than buried in prose.

## What does not change

**No closure verdict.** Every arm in every program is priced from its own source, and the anchors were
never simulation inputs — they are the external check on its growth assumptions. What changes is the
claim this package makes about its own coverage:

| claim | count |
|---|---|
| carries a median progression-type interval on effective therapy | **17 of 22** |
| carries *some* quantitative anchor | **22 of 22** |

Both are now computed, and both are reported.

## Limitations

Rows carry the endpoint as the abstract states it; where a report read only an abstract, the row
inherits that limit. The classification turns on what the endpoint **measures**, not on cohort size or
study quality, so a large weak study and a small strong one sort the same way here — per-disease
limitations stay in their own reports. Seven diseases carry cohort sizes recorded in their originating
reports rather than re-read here, and are marked `n_dogs=0` where this module did not re-verify them;
that is a gap in this table, not in those reports.

> **Superseded in part at report 361.** The recount here to 17 of 22 was right about what the five
> cited papers measured, but wrong to treat that as settled rather than as a worklist. Four of the five
> had a cohort median nobody had searched for: mct on PMID 23721492 (21 dogs, median DFI 2120 d),
> hemangiosarcoma on PMID 26062540 (43 dogs, median DFI 138 d), histiocytic_sarcoma on PMID 30246460
> (37 dogs, median PFS 197 d) and oral_scc on PMID 39478420 (18 SCC dogs, local PFS 253 d). The strict
> count is **21 of 22**, with CTVT alone outside. The classification work in this report stands; only
> its coverage figure is superseded.
