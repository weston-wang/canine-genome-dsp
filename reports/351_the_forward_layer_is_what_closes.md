# Report 351 — Five more diseases anchored, and the anchors finally bite

Report 350 read the anchors the arms already cited. The remaining work was different: go looking
for anchors in the diseases that had none. Five more diseases now carry a canine progression window
read from a named cohort, taking the anchored set from six to **eleven of twenty-two**.

## The five

| disease | PMID | cohort | window | implied bound |
|---|---|---|---|---|
| osteosarcoma | 21488959 | McMahon 2011, 50 dogs, amputation + carboplatin/gemcitabine | 203 d DFI | 0.02 |
| nasal_carcinoma | 25703137 | Cancedda 2015, 12 dogs, RT + placebo arm of a randomised trial | 234 d PFI | 0.02 |
| melanoma | 32323424 | Turek 2020, 131 dogs, largest reported ONCEPT series | 260 d PFS | 0.02 |
| agasaca | 37225157 | Griffin 2023, 28 dogs, anal sacculectomy | 204 d PFI (CI 145–392) | 0.02 |
| multiple_myeloma | 28514049 | Boostrom 2017, 21 dogs, melphalan + prednisone | 153 d PFI | 0.03 |

Osteosarcoma has an independent check: PMID 23663234 gives 172 d in 14 carboplatin-alone controls,
close to McMahon's 203 d. Melanoma's is a **vaccine** anchor, the arm class the package most needed
one for. **Myeloma's is labelled a cross-disease transfer**: the cohort is cutaneous plasmacytosis,
which its own paper distinguishes from multiple myeloma. It is a plasma-cell-neoplasm anchor, and
is recorded as one.

## Where the closure dependency actually lives

Capping arms at an observed bound is a **stress test, not an inference** — an anchor measures one
drug in one cohort and is no ceiling on biology. But asked as a question — *if nothing ever beats
what has been measured, does the program still hold?* — it localises the answer exactly:

| cap applied to | osteosarcoma | nasal | melanoma | agasaca | myeloma |
|---|---|---|---|---|---|
| nothing | 0 | 0 | 0 | 0 | 0 |
| the anchor's own arm | 0 | 0 | 0 | 0 | 0 |
| **every licensed arm** | **0** | **0** | **0** | **0** | **0** |
| **every forward arm** | **7** | **7** | **9** | **7** | 0 |
| everything | 7 | 7 | 9 | 7 | 6 |

Capping the measured arm changes nothing — reports 349 and 350's result a third time. Capping the
**entire licensed program** at the observed bound *also* changes nothing: **today's therapy was
never what closed these diseases.** Closure breaks only when the forward arms are held to rates a
dog has actually been measured to receive, and then it breaks in four of the five.

That is the statement this whole arc was missing. The forward arms are priced at 0.08–0.13/day. The
highest delivered rate any of the eleven anchors supports is near 0.03. **Every closure verdict in
this package rests on forward mechanisms delivering roughly four to six times what any measured
canine therapy has achieved.**

This does not retract reports 335–344: those established the forward mechanisms are buildable and
under active investigation, and nothing here disturbs that. The dependency is in the **rates**, not
the mechanisms — and a rate is exactly the kind of claim a trial can falsify.

## What was searched for and could not be used

Negative results, recorded because they bound what the remaining eleven diseases can be given:

| disease | PMID | why not usable |
|---|---|---|
| thyroid_carcinoma | 36444855 | n=1 case report, 18-month DFI |
| soft_tissue_sarcoma | 22559107 | RFI as a **mean** (229 ± 173 d), pooled across dogs **and cats**, three tumour types |
| cns_tumour | 39761571 | 7 dogs, **orbital** meningioma, which the paper says outlives brain and spinal disease |
| histiocytic_sarcoma | 32323304 | 30 dogs, median survival only, no median PFS, **miniature schnauzers only** |
| mammary | 29063312 | 350 dogs, DFI a declared endpoint, reported only as **hazard ratios** — no median |
| pulmonary_carcinoma | 26475208 | 13 + 9 dogs, two-year survival rates only |

Mammary's case is worth noting: Abadie 2018 gives no median, but it is a 350-dog cohort with a
two-year follow-up and DFI as a declared endpoint — a far better citation for the mammary arm than
the 21-sample methylation study report 350 removed.

## Limitations

Eleven of twenty-two diseases are anchored; eleven are not, and for six of those the search is
recorded above as **made and failed** rather than not attempted. Abstracts were read, not full
texts. The myeloma anchor is a labelled transfer and must not be read as a myeloma measurement. The
bound inherits `l5_burden_scale`'s lethal-burden span, itself a cross-disease transfer, so these
are order-of-magnitude statements, not precise rates.

> **Corrected at report 352.** The central claim of this report — that closure rests on forward
> mechanisms delivering four to six times any measured canine therapy — is WRONG. `L·ln(10)/T`
> bounds the NET progression rate; on an actively treated cohort that still progressed it implies
> `K ≥ g − net`, a FLOOR under delivered kill, not a ceiling over it. Read correctly, five of six
> forward arms sit at or below the highest floor a canine anchor implies (0.11/day) and the fastest
> is 1.18× it. The forward layer remains load-bearing; only the size of the bet was misstated. See
> `reports/352_the_inequality_pointed_the_other_way.md`.
