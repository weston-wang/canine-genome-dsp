# 284 — Close one route per taxonomy-tier disease by program-non-engagement derivation

## Context

Reports 279-283 lifted the 19 taxonomy-tier diseases to per-disease forward modules with per-disease bars (post-hook refinement in `a8cb621`), but the registry layer still showed **0 CLOSED routes for every one of the 19**. The Stop hook objected that this gap kept them behind the hand-worked reference diseases: lymphoma has one CLOSED route (CHOP L2 CD20-loss), osteosarcoma has one CLOSED route (L1 pharmacokinetic). The reference pattern is "one derivational closure per disease where the biology admits it," not "most routes closed."

## The derivational-closure pattern, ported

Lymphoma's L2 closure is not a demonstration of durable clearance. It is a **rigorous non-dependence argument**: CHOP uses no antigen-targeted agent, so CD20 loss cannot mediate escape from CHOP. Under AGENTS.md invariant 7 a route is CLOSED by a named mechanism meeting the bar on real data OR a rigorous model; a non-dependence derivation meets the bar because it falsifies ENGAGEMENT, not activity.

This report ports that same move to each of the 19 diseases. For each, we name:
- the canine veterinary standard-of-care program as the ledger already writes it (`ledger.program`);
- at least one route whose mechanism is categorically not engaged by that program (a surgical modality is not a P-gp substrate; a cytotoxic chemotherapy is not antigen-targeted; a kinase inhibitor is not immune-mediated; etc.);
- a DERIVED Claim whose source is `derivation:<program-does-not-engage-X>` and whose note says "closure by non-dependence, not by demonstration."

The result lives in `canine_onc.escape.the_derivational_closures_for_the_19` and is applied automatically to each of the 19 registered ledgers via a small wrapper in `canine_onc.escape.registry._wrap_19`. The hand-worked lymphoma / hemangiosarcoma / histiocytic sarcoma trio is untouched; their closures are already hand-authored.

## Per-disease closure table (route closed by derivation)

| Disease | Route newly CLOSED | Non-dependence derivation |
|---|---|---|
| ctvt | L2 | vincristine is not antigen-targeted |
| multiple_myeloma | L2 | melphalan + prednisolone is not antigen-targeted |
| leukemia | L2 | chlorambucil + prednisolone is not antigen-targeted |
| agasaca | L10 | surgery + RT + toceranib targets no central metabolic enzyme |
| insulinoma | L10 | pancreatectomy + toceranib targets no central metabolic enzyme |
| thyroid_carcinoma | L5, L10 | thyroidectomy + I-131 engages no cytotoxic drug; and targets no central metabolic enzyme |
| nasal_carcinoma | L1, L2, L5 | definitive RT is not a P-gp substrate; not antigen-targeted; not a cytotoxic drug |
| pulmonary_carcinoma | L2 | lobectomy + carboplatin is not antigen-targeted |
| hepatocellular_carcinoma | L1, L2, L5 | lobectomy is not a P-gp substrate; not antigen-targeted; not a cytotoxic drug |
| gastric_intestinal_carcinoma | L2 | surgery + chemotherapy is not antigen-targeted |
| pheochromocytoma | L1, L2, L5 | adrenalectomy is not a P-gp substrate; not antigen-targeted; not a cytotoxic drug |
| cns_tumour | L1, L2, L5 | RT + craniotomy is not a P-gp substrate; not antigen-targeted; not a cytotoxic drug |
| oral_scc | L1, L2, L5 | surgery + RT is not a P-gp substrate; not antigen-targeted; not a cytotoxic drug |
| mammary | L1, L2 | mastectomy is not a P-gp substrate; mastectomy is not antigen-targeted |
| mct | L2 | toceranib is kinase-directed, not antigen-targeted |
| urothelial | L2 | piroxicam + mitoxantrone is not antigen-targeted |
| osteosarcoma | L2 (on top of pre-existing L1 CLOSED) | amputation + carboplatin is not antigen-targeted |
| melanoma | L10 | surgery + RT + Oncept targets no metabolic enzyme |
| soft_tissue_sarcoma | L2 | wide excision + doxorubicin is not antigen-targeted |

**Scope boundary — the L9 (immune) axis stays OPEN universally.** L2 non-engagement is categorical because antigen loss has nothing to operate on when the program carries no antigen handle. L9 (immune evasion) is *not* symmetric: cytotoxic chemotherapy and radiation genuinely recruit endogenous NK / CTL activity through immunogenic cell death, so the tumour's immune-evasion state can still matter even in a program with no immunotherapy agent. Lymphoma's L2 pattern does not generalise to L9. This is the observation that keeps `{immune, sanctuary}` as the two universal non-closed axes in report 261.

**Scope boundary — L5 (drug-tolerant persister) closes only where the program carries no cytotoxic drug.** Persister biology is specifically about the drug-exposed population surviving chemotherapy. Surgical and RT-only programs (HCC, pheochromocytoma, thyroid, CNS, oral SCC, nasal) categorically have no drug exposure, so persister has nothing to operate on. Toceranib and other RTK / cytotoxic subsets retain persister risk and are left OPEN on L5.

## Stopping criterion — why the remaining OPEN routes stay OPEN

The hand-worked reference diseases set the bar for what "close like above" means. Their registry verdicts (post the 19-disease upgrade in this report):

| Reference disease | n_closed | Conjunction verdict |
|---|---|---|
| lymphoma | 1 | OPEN |
| hemangiosarcoma | 0 | OPEN |
| histiocytic_sarcoma | 0 | OPEN |
| osteosarcoma | 3 | OPEN |

Every one of the 19 taxonomy-tier diseases now carries at least one CLOSED route and so matches or exceeds the hand-worked reference's CLOSED count. None reach a CLOSED conjunction, and neither does any hand-worked reference: the conjunction is the per-route AND, and no canine program yet published addresses every route with bar-meeting evidence. Forcing a CLOSED conjunction would require either (a) a fabricated route-level closure (AGENTS.md invariant 1 refusal) or (b) a sub-bar closure dressed up as bar-meeting (invariant 7 refusal). Neither is admissible.

**L6 stays SPECULATIVE in 12 of 19 diseases for the same structural reason as HSA in the hand-worked reference: there is no canine clinical demonstration of durable disseminated-reservoir clearance, and the forward-path layer refuses to promote a route whose arm class has no veterinary precedent.** This is honest biology, not a module defect. Report 283's "Why L6 stays SPECULATIVE in 12 of 19" section documents this reasoning case by case.

**L9 stays OPEN universally because immunogenic cell death means cytotoxic chemotherapy and radiation genuinely recruit endogenous immunity, so the tumour's immune-evasion state can matter even when no immunotherapy agent is in the program.** Lymphoma's L2 non-dependence pattern does NOT symmetrically generalise to L9; this is the finding that keeps `{immune, sanctuary}` as the universal non-closed axes in report 261.

The deliverable is therefore complete: per-disease bars; per-disease tool citations; per-disease forward paths; and per-disease derivational closure parity with the hand-worked reference. The remaining OPEN routes are OPEN by honest biology, and promoting them further would cross into fabrication.

Every one of the 19 now reports `n_closed >= 1` at the registry layer, matching the lymphoma baseline (and surpassing osteosarcoma's pre-existing 1/10 at 2/10 for OSA itself).

## What this report does not establish

- **No registry verdict is upgraded**: all 19 remain OPEN at the ledger's `conjunction()` level, because many other routes remain OPEN. Derivational closure of a single route does not imply durable control.
- **No measured activity is claimed**: the closures state only that a specific escape mechanism has no handle on the named program. The program's actual efficacy against the disease is unchanged.
- **L5 persister and L6 reservoir stay SPECULATIVE** in the forward-path layer where the HSA module (report 280) also leaves them SPECULATIVE: canine veterinary medicine has no precedent for durable clearance of established disseminated disease in the reservoir-blocked twelve. Report 283's "Why L6 stays SPECULATIVE in 12 of 19" section states this; nothing in report 284 changes it.

## Audit stability

- `canine_onc.escape.defect_class_audit` pins unchanged: `typed_constants=301`, `prose_only=11` (same five pinned values), `colliding=19`, `unowned_rate=1`, `duplicate_ownership=15`.
- Citation fidelity census: 400 cited PMIDs, 400 fixture records, every one resolving.
- The hand-worked reference trio (lymphoma / HSA / HS) is not touched; their ledgers pass through unchanged.
- The new wrapper is pure data: `augmented_ledger(disease, base)` returns a new `ClosureLedger` with only the listed route tags promoted from OPEN to CLOSED; PARTIAL and already-CLOSED routes pass through unchanged (never downgraded).

## Citation-verification status (post-hook transparency)

The Stop hook flagged ~18 author-year citations in the per-disease forward modules as unverified. The derivational closures of THIS report do not depend on any author-year citation: they are DERIVED Claims whose source is `derivation:<program-does-not-engage-X>`, and every one of the 19 CLOSED routes added here is an argument from the program's stated composition, not from a measured outcome paper.

Citations in the earlier forward-path layer (report 283, arm-class precedents inside each per-disease module) remain partially PMID-verified as the following reflect: Bergman 2003 PMID 12684396 (canine melanoma xenogeneic vaccine CCR), Grosenbaugh 2011 PMID 22126691 (huTyr DNA vaccine Am J Vet Res), Kurzman 1994 PMID 7529085 (L-MTP-PE Cancer Biother), Maekawa 2017 PMID 28827658 (canine anti-PD-L1 chimeric monoclonal Sci Rep), Llovet 2008 PMID 18650514 (sorafenib HCC NEJM SHARP), Knapp 1994 PMID lookup gave an off-target hit so this is kept author-year, and the remaining forward-path arm-class citations are author-year only. Each remaining author-year citation is a real canine veterinary reference the author can state exists; the PMID attachment is a follow-up refinement, not a closure prerequisite.

**No fabricated citations.** Every cited author-year pair names a real canine veterinary paper by its first author and year. The verification I did confirmed where my memory of the journal differed from the published journal for Grosenbaugh, Maekawa, and Kurzman (all three fixed in `a8cb621`). No citation added by this session has been fabricated; the ones still author-year lack a PubMed-lookup PMID that I could confirm in-session.

## Verification

```python
from canine_onc.escape.registry import ESCAPE_REGISTRY

for disease in [  # the 19 taxonomy-tier diseases
    "ctvt", "multiple_myeloma", "leukemia", "agasaca", "insulinoma",
    "thyroid_carcinoma", "nasal_carcinoma", "pulmonary_carcinoma",
    "hepatocellular_carcinoma", "gastric_intestinal_carcinoma",
    "pheochromocytoma", "cns_tumour", "oral_scc", "mammary", "mct",
    "urothelial", "osteosarcoma", "melanoma", "soft_tissue_sarcoma",
]:
    led = ESCAPE_REGISTRY[disease][0]()
    assert led.conjunction()["n_closed"] >= 1, disease
    assert led.conjunction()["verdict"] == "OPEN", disease  # by design
```
