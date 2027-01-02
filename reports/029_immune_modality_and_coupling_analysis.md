# 029 — Immune/viral/cell-therapy modality added; per-disease coupling analysis

**Claim level: computationally_predicted.** Not clinical guidance.

Requested work: add immunotherapy, oncolytic virus and cell therapy to the therapy
catalogue, then re-run the coupling analysis across all 22 diseases.

## What was added

Six agents, each graded to the canine evidence that actually exists for it. All PMIDs
PubMed-verified.

| Agent | Class | Evidence grade | Canine basis |
|---|---|---|---|
| c4G12 / HFC-L1 | anti-PD-L1 mAb | investigational_canine | responses in 1/7 oral melanoma, 1/2 undifferentiated sarcoma; ORR 10–14% across histotypes (PMID:28827658, PMID:41083373) |
| gilvetmab | anti-canine-PD-1 mAb | investigational_canine | USDA conditional licence, melanoma + MCT (PMID:42710546, PMID:42247661) |
| dCelyvir (ICOCAV17) | oncolytic virotherapy in MSC carriers | investigational_canine | 10 glioma dogs: 2 PR (76%, 86% reduction), 3/7 SD, virus in intracranial tumour (PMID:36600663) |
| caninized anti-CD20 mAb | therapeutic antibody | investigational_canine | products established (PMID:38662527); CD20 loss is itself an escape (PMID:32002286) |
| Oncept | xenogeneic tyrosinase DNA vaccine | approved_canine | USDA-licensed, **benefit contested** (PMID:36356074) |
| anti-CD20 CAR-T | adoptive cell therapy | investigational_canine | **measured canine negative**: no persistence, drove CD20-negative antigen-loss outgrowth (PMID:41376156) |

The catalogue's `scope` was also corrected — it still claimed "Canine lymphoma (Phase 1)"
while already carrying agents for MCT, urothelial and osteosarcoma.

## What the coverage map now says

Catalogue 19 → **25 agents**; combination space 524,287 → **33,554,431** non-empty
subsets, still O(n) to decide by union-closure.

| Route | Before | After |
|---|---|---|
| **L9** immune evasion | INDIRECT | **DIRECT** (6 agents) |
| **L6** sanctuary | INDIRECT | **DIRECT** (dCelyvir) |
| L1 efflux | ABSENT | **ABSENT** |
| L5 persister | ABSENT | **ABSENT** |

L6 becoming DIRECT is a genuine gain: MSC carriers are literally a trafficking effector,
and systemic dosing put virus inside intracranial tumour tissue in 3/9 dogs — sanctuary
delivery by measurement, not by argument.

### I predicted L1 and L5 would stop being ABSENT. That was wrong.

Before running this I said adding immunotherapy would let the Monte Carlo decide the L1
and L5 cells "the same way it just decided L4". The coverage map says otherwise, and it
is right. **L1's axis is efflux-pump inhibition and L5's is persister-directed kill. An
antibody or a T cell performs neither.** What it does is *bypass* those mechanisms — its
kill path never traverses them. A bypass is not axis coverage, and conflating the two
would have overstated the catalogue by six agents. The distinction is now enforced in
`_ASSIGNMENT`, in `exhaustion_scope()` and by a test asserting L1 and L5 stay ABSENT.

## The coupling analysis, 22 diseases

`escape.immune_coupling` examines every (disease, route) cell for L1/L4/L5 not already
closed, checks the bypass is invariant in that route's unmeasured parameter by running an
actual sweep, and records disease-specific immune corroboration.

| | Cells |
|---|---|
| Examined (L1 17, L4 20, L5 24) | **61** |
| Couple to L9 | **53** |
| Disease-corroborated immune evidence | 13 |
| Agent obtainable, no data in that disease | 40 |
| Disease-**refuted** (lymphoma) | 8 |
| **Closed by this analysis** | **0** |

The 13 disease-corroborated cells are oral melanoma, CNS tumour, MCT, oral SCC and soft
tissue sarcoma — the only diseases where an immune agent has canine data *in that
disease*. An ORR in oral melanoma says nothing about insulinoma, so the remaining 40
cells are marked agent-obtainable-only and a test enforces that they do not inherit
another disease's response rate.

**Lymphoma is the refuted case**, and it is the most informative one: the first-in-canine
anti-CD20 CAR-T did not persist *and drove CD20-negative outgrowth*, so the immune
intervention actively selected for the L2 antigen-loss escape it was meant to bypass.

## Nothing closed, and why that is the right answer

**144 OPEN / 83 PARTIAL / 23 CLOSED — unchanged.**

Coupling to L9 only helps if L9 can be closed. On canine evidence it cannot: checkpoint
ORRs of 10–14%, a CAR-T that failed to persist, and a licensed vaccine whose survival
benefit is contested. An axis-directed agent now exists, which is a real change to the
platform's reach; its measured efficacy does not meet the closure bar, which is why no
verdict moves. **Licensure is not efficacy, and coverage is not closure.**

What the analysis does deliver is a sharper problem. 53 cells across three routes no
longer rest on three independent unmeasured parameters — they rest on one question:
*can immune control be achieved in this dog?* L9 was already load-bearing after report
028; this quantifies it at 53 cells and names, per disease, whether there is any canine
immune data at all.

## Next, if wanted

The highest-value follow-up is no longer catalogue work. It is L9 itself: the coupling
makes 53 cells contingent on a route whose canine response rates sit at 10–14%, and the
one disease with a *mechanistic* immune win (CNS tumour, 2 PR on systemic virotherapy)
is also the one where the trafficking effector solved the sanctuary problem. Whether
combining a trafficking effector with checkpoint blockade lifts L9 past the bar is a
question this platform can now pose precisely — and it is a trial design, not a
calculation.
