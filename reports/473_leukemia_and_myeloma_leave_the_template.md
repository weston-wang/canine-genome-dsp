# Report 473 — Leukaemia and multiple myeloma leave the template

Report 472 measured that twelve escape universes were one shared ten-axis template: 120
routes carrying ten distinct route names and ten distinct mechanism strings, none naming a
gene or citing a canine paper. This report replaces the first two from canine literature.
Ten remain.

## The count is no longer ten, and that is the result

| | routes | axes | distinct names | with a canine PMID |
| --- | ---: | ---: | ---: | ---: |
| leukaemia (was template) | **11** | 10 | 11 | 8 of 11 |
| multiple myeloma (was template) | **12** | **11** | 12 | 9 of 12 |

Canine leukaemia carries **two routes on the target axis** because it escapes a targeted
agent two different ways: a driver most cases do not carry, and blasts carrying no lineage
antigen at all. One-route-per-axis had been collapsing those into a single "driver-target
escape", which is bookkeeping, not biology.

Canine myeloma carries **a new axis**. Nothing in a taxonomy of *tumour* escape describes a
tumour whose secreted product kills the patient while the clone is in biochemical
response. `paraneoplastic` holds two routes — hyperviscosity and renal failure — and both
are grounded in canine data. This is the same move report 471 made for procedural
mortality: a completeness claim is only as wide as the taxonomy it names, and this one was
too narrow for this disease.

Across the package: 220 routes → **223**, 11 signatures → **13**, 54 distinct route names →
**75**, 102 distinct mechanisms → **125**.

## What the canine literature actually supports

**Leukaemia.** Bennett 2017 (PMID 27402031), 50 dogs across three academic hospitals:
median survival 55 days treated against 7.5 days untreated, responses lasting a median of
56 days, and the authors' own words — *most dogs developed chemoresistance within weeks of
initiating treatment*. That is a measured **rate** for the persister route, not an
assertion that persisters exist. Suter 2011 (PMID 21272320) found FLT3-ITD with FLT3
up-regulation in 2 of 7 dogs with ALL and in GL-1, with lestaurtinib inhibiting the mutant
line and not two wild-type canine lines, and STAT5/ERK confirmed downstream by Western
blot: the selectivity is the finding and the prevalence is the limit. Gelain 2014 (PMID
24629892) phenotyped 20 acute leukaemias of which **4 were acute undifferentiated**, and
measured CD44 significantly above control and higher in acute leukaemia than CLL. Conway
2020 (PMID 32215932) recovered a **clonally identical TCR rearrangement from blood, lymph
node and CSF** in one dog transforming to Richter syndrome — sanctuary and transformation
documented together, clonally linked — and Dappiano 2022 (PMID 35383032) found
intraparenchymal spinal cord infiltration at postmortem. Novacco 2016 (PMID 25623886)
found a normal neutrophil count at presentation significantly prolonged survival
(P = 0.027), which is what a shared-compartment dose ceiling predicts.

**Myeloma.** Fernández & Chon 2018 (PMID 29566439), 38 dogs: overall median survival **930
days**, and the discriminating result — **renal disease and neutrophil-to-lymphocyte ratio
were negative prognostic factors; hypercalcaemia and osteolytic lesions were not.** The two
findings that look like myeloma on a radiograph did not predict outcome and a kidney did,
which is why the renal route is enumerated and the bone route is enumerated with that
negative attached. Teddy 2023 (PMID 37277928), 17 dogs: response 76%, median survival 512
days, the lower response rate attributed by the authors to **lower dosing intensity** — a
measured exposure-response trade. Jang 2025 (PMID 40867733) took one refractory dog through
nine agents: bortezomib worked at ≥1.45 mg/m² until cumulative toxicity, then **carfilzomib
and ixazomib showed limited efficacy**, so escape is from the class; the dog died of
hyperviscosity and the authors record that **absence of plasmapheresis contributed**.
Fukumoto 2012 (PMID 21873808) showed skin and marrow cells **share a common original
precursor** by rearrangement analysis.

## Nine routes are OPEN with no evidence attached, deliberately

No canine measurement of apoptotic threshold, immune evasion or metabolic dependency was
found for either disease. Those six routes are named for their disease and carry the
literal source `no canine datum`. Per AGENTS.md invariant 1 that is the correct outcome:
a named route with no canine number beats a borrowed human one. A test enforces it — every
route must carry a PMID or say it has none.

## Neither disease closes, and the only closures are derivational

Both conjunctions are **OPEN**: leukaemia 1 closed / 10 open, myeloma 1 closed / 2 partial
/ 9 open. In each the single closure is the antigen axis, closed *derivationally* — the
standard programme administers no antigen-directed agent, so antigen loss has nothing to
act on — and each says in its own provenance note that it **reopens the moment such an arm
is added**. A test asserts there is exactly one closure per disease, that it is graded
DERIVED, and that its note contains that admission. Hand-building an enumeration must not
quietly manufacture a closure, and these did not.

## Registration

Both are registered **unwrapped**, following the lymphoma / hemangiosarcoma / histiocytic
sarcoma convention: a hand-worked universe states its own closures rather than receiving
report 284's derivational augmentation. The one closure the augmentation used to supply
for each disease was restated explicitly against the named route, so nothing was lost.

## The pin failed, as designed

`test_report_472_the_templated_universes_are_exactly_the_twelve` broke the moment these two
left the template, which is exactly what report 472 said should happen, and it was updated
deliberately in this commit: twelve → ten, with an assertion that leukaemia and myeloma are
no longer members. `the_uniform_ten_still_holds` is now **False** and a test asserts it
stays False — a uniform count returning would mean the enumeration had gone back to being
bookkeeping.

## Limitations

Canine leukaemia is at least four diseases with survival differing by more than an order of
magnitude; this universe prices the acute presentation. Several anchors are **single case
reports** (Conway, Dappiano, Fukumoto, Jang): they establish a route is taken in dogs, never
how often. The myeloma extramedullary route leans partly on cutaneous plasmacytosis (PMID
28514049), a related syndrome whose series explicitly excluded myeloma; only the
shared-clone finding is load-bearing. No growth bar changed: the 930-day and 512-day medians
are survival under treatment, not growth rates.
