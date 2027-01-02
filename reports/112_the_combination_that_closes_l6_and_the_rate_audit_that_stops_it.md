# Report 112 — The combination that closes L6, and the rate audit that stops it

**Status:** computationally_predicted. **Route status changed: none.** Lymphoma remains
9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → **NOT DURABLE**.

## Two paths that were never crossed

Reports 107–111 worked L6 down two separate paths and never ran them together.

Report 107 priced the **intrathecal arm**, found it refed from the systemic reservoir, recorded the
route as *"not an independent route"* and moved on. It even derived the threshold systemic rate
`k_sys* = 0.1046–0.1438/day` — which the backbone's 0.250/day clears comfortably — and did not take
the last step. Reports 109–111 went down the **steroid path** and never came back.

**The combination the route's own evidence describes is the intrathecal arm on the compartment and
the nitrosourea-and-steroid backbone on the reservoir.** This report runs it.

## It closes, and it closes robustly

| k_cns (/day) | σ (/day) | days to <1 cell | ITC procedures |
|---|---|---|---|
| 0.5940 | 1e-8 | 50.0 | 15 |
| 0.5940 | 1e-6 | 79.0 | 23 |
| **0.5940** | **1e-4** | **107.5** | **31** |
| 2.9701 | 1e-8 | 37.0 | 11 |
| 2.9701 | 1e-6 | 66.0 | 19 |
| 2.9701 | 1e-4 | 94.5 | 27 |

Every corner — slowest intrathecal rate crossed with the top of the declared seeding sweep
included — finishes in **37 to 108 days, inside the reservoir's own 158.3 days**. By report 111's
criterion the compartment arm therefore **adds no treatment duration whatsoever**, and does so
across the whole swept space:

- `sweep_itc_rate_with_backbone` → **ROBUSTLY_CLOSED, 2002/2002**
- `sweep_seeding_with_backbone` → **ROBUSTLY_CLOSED, 2002/2002**

Against report 111's steroid route, which managed **1.62%** of its joint space. This is the first
complete, schedule-compatible L6 combination in the programme.

It is still not a closure, and the reason has nothing to do with arithmetic.

## Why the rate cannot carry it

`CYTOLOGIC_CLEARANCE_DAYS = (2.0, 10.0)` is the sole source of the 0.5940–2.9701/day bracket:
report 107 inverted 2.580 measured logs of CSF nucleated cells over that window. Audited against
the series the same module tabulates, three defects, in rising order of seriousness.

**1. Confounded with concurrent radiotherapy.** The constant's own annotation reads *"CSF
neoplastic-cell clearance window after ITC **+ CNS RT**"*, and **5 of the 7 dogs** carry
`had_radiotherapy = True`. Report 106 priced a radiotherapy arm at 0.0030–0.0085/day, which would
bound the confound at ~1.4% of the observed rate — but that arm is **6 Gy half-body LDR priced from
a trial that excluded CNS involvement**, against a confound of CNS-directed therapy at up to 44 Gy.
Using it because it happens to be small would be borrowing a number from the wrong target volume.
**Nothing in this repository bounds it.**

**2. No tabulated case reports clearance as an endpoint.** The five entries report time to
neurological relapse (25 d), survival with *no response reported* (3 d), survival to euthanasia for
neurological deterioration or systemic toxicity (10 d), and survival (84 d, 286 d).
`no_case_reports_cytologic_clearance` checks this programmatically and returns `True`. The quantity
the largest rate in the programme rests on **is not an endpoint of any case in the series that
justifies it.**

**3. The slow end coincides with a euthanasia interval.** The window's slow end is 10 days. So is
the survival of the **three dogs euthanised for neurological deterioration or systemic toxicity**.
Whether those are the same dogs is not recoverable from the review, and this report does not assert
that they are — but a clearance measured at the moment of euthanasia for neurological deterioration
would describe a compartment emptying **because its host was dying**, which is not a therapeutic
rate. A 2.580-log clearance and a death at the same ten days is a coincidence that must be excluded
before the number is used. Report 107 used it without excluding it.

The claim is graded **CONTRADICTED** — the input the closure depends on is contradicted by the
series that supplies it — and `Grade.CONTRADICTED` does not close, structurally.

## Correction owed to report 107

Report 107 called this bracket *"the largest rate in the program"* and carried it forward without
flagging either the confound's unboundedness or the euthanasia coincidence.

**Report 107's arithmetic is untouched.** The triangular-system result, the exact integrator and the
threshold systemic rate all stand, and `cns_nadir_cells` is what this report integrates with — a
test pins that agreement. What is qualified is the **provenance of the one input**, which report 107
graded as derived from measurement without auditing the measurement's endpoint.

## The one study that would close it

**Serial CSF cytology through a multi-dose canine intrathecal schedule, without concurrent CNS
radiotherapy, with the dogs alive at the end of the window.**

Every quantity the combination needs is in it, and nothing in the programme substitutes for it.
The route needs no further agent, sweep or model — it needs the rate it already uses to come from
a series that measured clearance in dogs that survived.

Procedural burden at the worst corner: **31 intrathecal procedures** over 107.5 days at report
108's 3.5-day spacing, giving **0.277 expected complications** against a measured canine rate of
1 in 112. One tentorial herniation death also occurred among the six reviewed CNS-lymphoma cases.
Those denominators differ and are **not reconciled here**; both are reported.

## Where L6's blocker has been

| Report | Blocker |
|---|---|
| 068 | the parameter cannot be priced |
| 109 | the priced parameter's drift straddles the tolerance |
| 110 | the rate closes; one arm's canine persistence sets the schedule |
| 111 | the rate closure was a bracket midpoint; 1.62% of the space closes |
| **112** | **a complete combination closes 100% of the space, on a rate whose provenance is contradicted** |

For the first time in this line the blocker is **provenance, not magnitude and not a missing
number.**

## Limitations

The reservoir-window criterion is report 111's stated convention. Report 094's pinned depth and
report 107's one-time CNS partition of 1e-4 are carried unchanged. That the backbone's systemic
rate is unaffected by adding an intrathecal arm is stipulated and tested by no canine combination
measurement here. Nothing is a clinical recommendation.

## Artifacts

- `src/canine_onc/escape/l6_combined_arm_audit.py` — new.
- 12 tests in `tests/test_onc_escape.py`.
- Export gap fixed: `ITC_SPACING_DAYS` was defined in `l6_deliverability` but never exported;
  found by lint when this module briefly redefined it, which is the exact defect report 111
  flagged as undetected.
