# 013 — Per-disease OPEN-route confirmation sweep (2026-12)

This report answers a specific question head-on: do the ~140 OPEN per-disease route
entries reflect the *current* literature, or are they stale? I re-ran a per-disease
2026 PubMed search across the diseases with the most active therapeutic pipelines and
checked each hit against what the ledger already encodes. The result is a demonstrated
(not asserted) terminus: the newest canine data is **either already encoded at the
correct grade, or below the eradication bar**. No OPEN route was found to be stale.

## 1. Method

For each disease below I searched PubMed (pub_date-sorted) for the therapy class most
likely to have produced closure-grade canine evidence since the last sweep, fetched
the newest hits, and compared them to the encoded ledger. A finding only moves a route
if it is a NAMED canine mechanism meeting the bar (real data OR a rigorous model);
in-vitro, xenograft, and single uncontrolled-vs-historical cohorts are PARTIAL/candidate
at most (invariant 7).

## 2. Results (According to PubMed)

| Disease | Newest relevant hit | Already encoded? | Route effect |
|---|---|---|---|
| Urothelial | sorafenib+piroxicam 43 dogs (PMID 42680778); CEP32496 (42775191); tariquidar in-vitro (37175843) | sorafenib/CEP32496 yes; **tariquidar NEW this campaign** | L1 probe added; L2 stays OPEN |
| Melanoma | cyclin D1→D2 / PI3K-mTOR MEK-i bypass (PMID 40723239) | **NEW this campaign** | L3 named + candidate combo; stays OPEN |
| Oral SCC | electrochemotherapy lingual ORR 85.7%, OS 270 d (PMID 42785358) | **yes** (`_OSCCECT`, with tonsillar-metastasis caveat) | L8 already PARTIAL; no change |
| AGASACA | dose-escalated RT 10×4.0 Gy, OS 1534 d (PMID 42754359); nodal SBRT | **yes** (`agasaca-local`, exact figures + SBRT) | L8 already PARTIAL; no change |
| Mast-cell tumour | KIT-inhibitor series (newest 2025, PMID 41059708) | yes (toceranib/KIT encoded) | no new closer |
| Histiocytic sarcoma | treatment series (newest 2024, PMID 38889903); trametinib phase-I | yes (trametinib below-bar candidate) | no new closer |
| Soft-tissue sarcoma | metastatic-treatment corpus (498 hits, no closure-grade systemic) | n/a | L2/L4 stay OPEN |
| Mammary | adjuvant-chemo corpus (17 hits) | yes (OHE RCTs MEASURED on L8) | no new closer |
| Insulinoma | toceranib+survival (newest 2022, PMID 35079406) | yes | no new closer |
| Thyroid carcinoma | toceranib+outcome (only 2020, PMID 32012432) | yes | no new closer |
| Nasal carcinoma | RT-outcome (newest 2025) — local modality, already standard | yes | no new closer |

## 3. Two genuine wirings this campaign

The sweep did surface two real, on-point findings, both wired at sub-closure grade:

1. **Urothelial L1** — tariquidar (MDR1 inhibitor) reverses doxorubicin-resistance in
   6 canine bladder/prostate cell-line sublines in vitro ([Packeiser 2023](https://doi.org/10.3390/ijms24098136),
   PMID 37175843). Named below-bar probe; L1 stays OPEN (in-vitro, 3/9 non-MDR1).
2. **Melanoma L3** — the MEK-inhibitor bypass is now a named node (cyclin D2 / PI3K-mTOR
   crosstalk) with a candidate vertical combination ([Wei 2025](https://doi.org/10.3390/cancers17142357),
   PMID 40723239). L3 stays OPEN (in-vitro).

## 4. Conclusion — the terminus is demonstrated, not asserted

Across the diseases with the most active 2026 pipelines, every newest datum is already
in the ledger at the correct grade or does not meet the bar. The OPEN per-disease
routes are OPEN because the canine biology has not closed them — a state now
re-verified disease-by-disease against current literature, not inferred. The recurring
shape of the newest data is telling: **local modalities** (ECT, dose-escalated RT, SBRT,
TACE) that measurably improve locoregional control but are defeated by distant
metastasis, and **preclinical/candidate** systemic agents (CEP32496, tariquidar, the
cyclin-D2 combination) that name a mechanism without an in-dog eradication endpoint.
That is precisely the decision-relevant output the escape-closure method is built to
produce: a faithful OPEN conjunction with each open route named and each candidate
given an explicit falsification target.

No ledger status changed in this sweep (the two wirings keep their routes OPEN). No new
platform-vs-branch discrepancy arose. With reports 008–013, every route axis L1–L10 and
every high-pipeline disease has had a dedicated 2026 drawing-board pass.
