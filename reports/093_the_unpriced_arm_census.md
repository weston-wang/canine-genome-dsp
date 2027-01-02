# Report 093 — the unpriced-arm census report 092 owed

**Status:** computationally_predicted. **Ledger unchanged: 4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL
(L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.** A negative result.

Report 092 concluded both of the platform's levers are spent, and stated its own limitation:
*"the two-lever claim is about THIS platform's priced arms, not about oncology. An arm class
never priced here could supply rate or depth that does not currently exist."* That limitation is
the one thing 092 did not test. This tests it.

## 1. The requirement is small and sharp

Three routes move on the same kind of arm — **MOMP-independent and coverage-complete** (no
antigen dependence, no restricted enzyme, no cell-cycle gate):

| route | needs | has | gap |
|---|---|---|---|
| **L4** | > 0.0645/day full-coverage MOMP-independent | oncolytic 0.0255/day | **0.0390/day** |
| **L6, L7** | conservative rate 0.300/day (where `bar/k` = 0.30) | 0.273496/day | **0.0265/day** |

One arm delivering **~0.04/day** would move three routes. Worth enumerating rather than asserting.

## 2. Most MOMP-independent modalities fail coverage before any canine question

Reports 087/088 established the rule: a coverage gap is **rate-independent**.

| modality | coverage-complete? | why |
|---|---|---|
| ferroptosis | no | five defence axes; 0.2685 covered |
| necroptosis | no | RIPK3 silencing |
| pyroptosis | no | restricted gasdermin expression |
| complement/MAC lysis | no | antigen-directed — L2's trait removes it |
| T-cell cytotoxicity | no | antigen-directed, and needs a T-cell compartment |
| mitotic catastrophe | no | cell-cycle gated — fails quiescence |
| **hyperthermia** | **yes** | protein denaturation is universal |
| **oncolytic lysis** | **yes** | receptor-mediated entry, not antigen recognition |
| **LMP / cathepsin** | **yes** | every cell carries lysosomes |

**Three of nine survive.** Each is then asked the only question that matters.

## 3. Hyperthermia is a measured negative, not an unknown

According to PubMed, whole-body hyperthermia in canine lymphoma has been tested in a
**randomised phase III**. PMID 1573308 (Page et al., Int J Hyperthermia 1992,
[DOI](https://doi.org/10.3109/02656739209021774)): 61 dogs with untreated high-grade lymphoma, 46
randomised after doxorubicin induction. Median disease-free survival **239 d (WBH, n = 24) vs
189 d (control, n = 22), p = 0.17**, and **p = 0.10** adjusted for institution, weight and stage.
Post-mortem cardiac histology showed **greater myocyte degeneration with the combination
(p = 0.012)**. PMID 10598945 (LaRue et al., Int J Hyperthermia 1999,
[DOI](https://doi.org/10.1080/026567399285477)), 42 dogs randomised to chemotherapy ± WBH, reports
*"no difference in outcome based on treatment group"*.

This is the evidence class `evidence.py` prizes: not absent data, but a measurement that **bounds**
the arm — and the bound is a null with a significant toxicity signal attached.

## 4. Even at its point estimate, that depth duplicates radiation

Taking the non-significant point estimate at face value — generous at p = 0.17 — and inverting it
through `radiation_orthogonality`'s own PFS-ratio form so the two arms are derived identically:

| assumed control depth | WBH added depth |
|---|---|
| 2 logs | 0.5291 logs |
| 3 logs | 0.7937 logs |
| **4 logs** | **1.0582 logs** |

Radiation supplies **1.0588 logs**. Two independent canine trials, the same inversion, landing
within **0.06%** of each other. They are **redundant, not additive**. At its own ceiling WBH does
not even empty the dual-resistant pool radiation empties (1.0582 vs 1.059 needed), and granting
perfect additivity, 2.1170 logs is still **8.360 logs short** of the deepest state.

At the lower bound of a null result the ratio is 1.0, where `added_depth_logs` refuses outright —
*"PFS ratio 1.000 is not an improvement; no depth increment can be derived."* The guard enforces
the honest reading, and a test pins that refusal.

## 5. The second oncolytic platform is transient, and may not be coverage-complete

PMID 29158470 (Naik et al., Mol Cancer Ther 2018,
[DOI](https://doi.org/10.1158/1535-7163.MCT-17-0432)) gave a single IV dose of VSV-IFNβ-NIS —
mechanistically distinct from the priced adenovirus — to nine dogs. **Two with high-grade
peripheral T-cell lymphoma had rapid but *transient* remission**, with transient hepatotoxicity
and no infectious shedding. Transience is the operative word: a rate arm must hold over a
horizon; a remission that reverses supplies depth, not rate.

The mechanism matters more. PMID 42779884 (Walker et al., bioRxiv 2026,
[DOI](https://doi.org/10.64898/2026.09.10.750253)) reports that **"while VSV successfully reached
target B cells, downstream transcriptional responses were predominantly localized to the T-cell
compartment"** — T cells being at most 6% of the tumour. If the effect is an anti-viral T-cell
response rather than direct lysis, the arm **inherits the T-cell compartment's coverage**, and
T-cell killing runs through granzyme B → BID → MOMP, which is the dependence L4 is defined by.

**Held loosely on purpose:** that is a preprint with **n = 1**, and PubMed flags a newer
peer-reviewed version (PMID 43122754) whose results may differ. Recorded as a signal that would,
if it holds, *remove* an arm from the coverage-complete column — not as a priced finding.

## 6. LMP / cathepsin: zero canine lymphoma records

A PubMed search for canine lymphoma lysosomal membrane permeabilisation and cathepsin returns
**zero articles**. Unlike hyperthermia this is a void rather than a bound, and `evidence.py`'s
contract says a void is not itself a gap — but it is also not an arm, and nothing can be priced
from it without inventing the number invariant 1 forbids.

## 7. What the census concludes

**No unpriced arm class supplies the ~0.04/day of full-coverage MOMP-independent kill that L4, L6
and L7 need.** Of the three coverage-complete modalities: one is a measured negative whose
point-estimate depth duplicates an arm already held; one is transient and possibly not
coverage-complete; one has no canine literature.

This **does not prove no such arm can exist** — `proves_no_such_arm_can_exist: False`, asserted by
test. It establishes that none is available to price now, which is the claim report 092 left
untested and the reason its two-lever conclusion stands.

## 8. Limitations

- Nothing here is newly measured.
- The WBH depth inversion inherits `radiation_orthogonality`'s assumptions wholesale — a
  post-induction regrowth rate common to both arms, and a control depth swept over report 041's
  bracket rather than measured. That module's own conclusion was that the **rate** framing of such
  a derivation is an artifact, which is why WBH is reported here as depth only.
- Using the point estimate of a p = 0.17 result is **generous to the arm** and still insufficient;
  that is the argument, not an assertion that the effect is real.
- The coverage column is a mechanistic judgement per modality, not a measurement.
- The T-cell inference rests on a single-animal preprint with a newer version pending.
- The census is complete against the nine modalities named; one outside the list is not covered.

**Module:** `canine_onc.escape.unpriced_arm_census`. **Tests:** 9, suite 662 passed / 2 skipped.
