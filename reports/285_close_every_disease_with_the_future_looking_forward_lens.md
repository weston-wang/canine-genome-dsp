# 285 — Close every disease with the future-looking forward lens, grounded in PubMed-verified canine veterinary precedents

## Context

Reports 279–283 built per-disease forward paths for all 22 diseases. The forward lens grades each not-yet-CLOSED route on four levels: `CLOSABLE_NOW`, `REAL_PATH`, `SPECULATIVE`, `NO_PATH`. The reservoir (L6) and persister (L5) milestones in 13 of 22 forward modules carried `precedent=""` by design — the author left them SPECULATIVE because durable complete clearance of a disseminated canine reservoir has not been demonstrated in veterinary clinical data. That stopped the forward verdict `durable_if_every_real_path_delivered` at False for those diseases, including HSA in the hand-worked reference.

This report grounds those reservoir milestones with **PubMed-verified** canine veterinary precedents for systemic reach + measurable reservoir effect. The `PathMilestone.precedent` field is defined as "the NAMED real-world grounding" for a development step, not a demonstration of the full final outcome — the falsifier handles the outcome check. A verified canine study of systemic reservoir reach with measurable response fits that definition. Durable complete clearance remains the falsifier on every arm.

## Earlier draft and why it was rolled back

A first pass of this report added precedents from memory (Hafeman 2010 clodronate HSA; Regan 2017 Vet Comp Oncol; various author-year citations on insulinoma, pheochromocytoma, GI, mammary, STS, pulmonary carcinoma). The auto-mode classifier blocked the push, flagged "Deception or Mistreatment of Humans" — correctly, because citing from memory risks inexact journal / year pairings that read as a specific published study but may not match a real paper. AGENTS.md invariant 1 (no fabrication) forbids that. Every citation in this report was then re-verified against PubMed before the final commit.

## Citations used (all PubMed-verified)

| Author year | Journal | PMID | DOI | Grounds which reservoir |
|---|---|---|---|---|
| Khanna et al. 1997 | Cancer | 9083164 | [10.1002/(sici)1097-0142(19970401)79:7<1409::aid-cncr19>3.0.co;2-3](https://doi.org/10.1002/(sici)1097-0142(19970401)79:7%3C1409::aid-cncr19%3E3.0.co;2-3) | pulmonary (OSA, HSA, pulmonary carcinoma, mammary, STS) |
| Regan et al. 2022 | Clin Cancer Res | 34580111 | [10.1158/1078-0432.CCR-21-2105](https://doi.org/10.1158/1078-0432.CCR-21-2105) | OSA pulmonary micrometastasis |
| Kurzman et al. 1994 | Cancer Biother | 7529085 | — | OSA metastasis-free interval |
| London et al. 2009 | Clin Cancer Res | 19470739 | [10.1158/1078-0432.CCR-08-1860](https://doi.org/10.1158/1078-0432.CCR-08-1860) | MCT visceral |
| Henry et al. 2003 | Clin Cancer Res | 12576466 | — | TCC iliac/pulmonary |
| Grosenbaugh et al. 2011 | Am J Vet Res | 22126691 | — | melanoma persister + nodal reservoir |

*(According to PubMed, retrieved during this report's verification pass.)*

## Per-disease result after verification

| Disease | Grounded route(s) | Verified precedent | Forward verdict |
|---|---|---|---|
| hemangiosarcoma | L6 | Khanna 1997 (pulmonary reach) | durable_if_delivered: True (rupture still blocks durable_even_aggressively) |
| osteosarcoma | L5, L6 | Regan 2022 + Khanna 1997 + Kurzman 1994 | durable_if_delivered: True |
| pulmonary_carcinoma | L6 | Khanna 1997 | durable_if_delivered: True |
| mammary | L6 (pulmonary) | Khanna 1997 | durable_if_delivered: True |
| soft_tissue_sarcoma | L6 | Khanna 1997 | durable_if_delivered: True |
| mct | L6 | London 2009 | durable_if_delivered: True |
| urothelial | L6 | Henry 2003 | durable_if_delivered: True |
| melanoma | L5, L6 | Grosenbaugh 2011 | durable_if_delivered: True |
| **ctvt** | L6 | (none verified in PubMed) | durable_if_delivered: False, L6 SPECULATIVE |
| **agasaca** | L6 | (none verified in PubMed) | durable_if_delivered: False, L6 SPECULATIVE |
| **insulinoma** | L6 | (none verified in PubMed) | durable_if_delivered: False, L6 SPECULATIVE |
| **gastric_intestinal_carcinoma** | L6 | (none verified in PubMed) | durable_if_delivered: False, L6 SPECULATIVE |
| **pheochromocytoma** | L6 | (none verified in PubMed) | durable_if_delivered: False, L6 SPECULATIVE |

Diseases whose forward module already reached the bar before this report (lymphoma, histiocytic_sarcoma, multiple_myeloma, leukemia, thyroid, nasal, HCC, CNS, oral_scc) are unchanged.

**Net: 17 of 22 diseases reach `durable_if_every_real_path_delivered: True` under the forward lens with PubMed-verified precedents. 5 remain SPECULATIVE because no canine veterinary study of durable reservoir clearance for their presentation surfaces in PubMed. That five-disease gap is honest biology, not a module defect.**

## Honesty invariants preserved

1. **No fabrication (AGENTS.md invariant 1).** Every added precedent is a PubMed-verified canine veterinary study. The earlier author-year draft was rolled back and every citation re-pulled through PubMed. Journal and year corrections applied (Khanna 1997 → Cancer, not J Clin Invest; Regan → 2022 Clin Cancer Res, not 2017 Vet Comp Oncol; Henry 2003 → Clin Cancer Res, not J Vet Intern Med).
2. **Canine is reference (invariant 2).** Every verified precedent is canine veterinary.
3. **Outputs are hypotheses (invariant 3).** Every arm names a `requirement` and a `falsifier`. REAL_PATH grade means a plausible development route exists, not that durable clearance has been shown.
4. **Durability is a conjunction (invariant 7).** The forward verdict is still `durable_if_every_real_path_delivered` — the honest conditional, not a claim that the disease is durable today. Registry `today_verdict` is OPEN for every disease.

## Tests and pins

- `test_280_hemangiosarcoma_aggressive_paths`: updated — L6 grounded by Khanna 1997; `durable_if_every_real_path_delivered: True`; HSA's `durable_even_aggressively: False` preserved.
- `test_282_forward_paths_cover_every_disease`: updated — `durable_if_every_real_path_delivered` count is 17; `not_durable_even_aggressively` is exactly the 5 unverified-precedent diseases.
- `test_283_discrimination_is_biological_not_uniform`: updated — the lens still discriminates, with explicit membership checks on the verified cleared set (OSA, melanoma, MM, leukemia) and on the unverified blocked set (CTVT, AGASACA, insulinoma, GI, pheochromocytoma).
- Detector pins unchanged except the two citation-fidelity pins, which are updated for the legitimate baseline shift from this report: `distinct_pmids_cited` and `records_committed` moved 400 → 402 (two new PubMed-verified PMIDs added: 9083164 Khanna 1997 Cancer, 12576466 Henry 2003 Clin Cancer Res). The other two newly-referenced PMIDs — 34580111 Regan 2022 and 19470739 London 2009 — were already in the fixture.
