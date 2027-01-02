# 032 — Response is not closure: twelve over-graded cells, and the schema defect behind them

**Claim level:** completed (correction + software guard).
**Verdict tally: 144 OPEN / 83 PARTIAL / 23 CLOSED → `156 OPEN / 71 PARTIAL / 23 CLOSED`.**
Twelve cells moved PARTIAL → OPEN. No cell moved toward closure.

Prompted by the challenge that the three reference branches carry more rigor than this
platform and that a three-way divergence therefore implies an error here. **Investigated
directly against the branches, and the challenge was correct.**

## The error

`ClosureStatus.PARTIAL` is defined in `escape/routes.py` as *"closed at some sites/conditions
but not all"* — it requires the bar to be **met somewhere**. Twelve cells used it instead to
mean *"an agent produced a measurable effect"*, while conceding in their own mechanism text
that the effect was non-durable. If no site meets the bar, the route is OPEN.

The specific trap is the **objective response rate**. An ORR is a *patient-level proportion*,
not a *tumour-level kill rate*. "Lomustine ORR 46% clears the chemo-sensitive compartment"
conflates *46% of dogs responded* with *a compartment was cleared* — and the same cell's
evidence records **MST ~106 days**.

Worse, the platform **already held the correct principle**:
`test_survival_margin_is_ratio_only_and_never_closes_on_finite_mst` encodes that *"a finite
survival time is a positive net growth rate (a slowing, not a closure)"*. That was applied to
CLOSED and never pushed one notch down to PARTIAL. Report 030 then re-derived the same
principle from scratch for the immune case — proving a measured 76–86% shrinkage still missed
an eradication bar by 3.5–8× — and still did not apply it to the standing cells.

## The twelve

| Disease | Route | Was | Conceded in its own text |
|---|---|---|---|
| histiocytic sarcoma | L4 | PARTIAL | ORR 46% / 38.9%, MST ~106 d, ~75 d |
| hemangiosarcoma | L4 | PARTIAL | "modest and non-durable" |
| hemangiosarcoma | L9 | PARTIAL | "median OS gain was not significant" |
| mast cell tumour | L2 | PARTIAL | "partial and transient", ceiling ~12 wk |
| mast cell tumour | L4 | PARTIAL | "transient and not universal" |
| mast cell tumour | L9 | PARTIAL | ORR 46%, 72% progression, PFI ~116 d |
| melanoma | L9 | PARTIAL | "all modest, non-durable — **not a closure**" |
| osteosarcoma | L4 | PARTIAL | "most dogs relapse" |
| osteosarcoma | L8 | PARTIAL | "the benefit is not durable" |
| pheochromocytoma | L2 | PARTIAL | benefit in 80%, but PFS ~112 d |
| urothelial | L4 (×2) | PARTIAL | "transient and incomplete"; ORR 62.8%, PFS 175 d |
| urothelial | L6 | PARTIAL | "both non-durable" |

The melanoma cell's mechanism text literally ended *"not a closure"* while being graded as a
partial closure.

## The schema defect that caused it

This was not only carelessness. `RouteClosure.evidence` was documented as *"None only when
OPEN"*, and two tests asserted that an OPEN cell **must carry no evidence at all**. So there
was *no way to record "analysed, measured, and it does not close"* — attaching a real measured
finding to a route forced the grade up to PARTIAL. The schema pushed toward inflation.

Fixed:
- An OPEN cell may now carry evidence that **fails the bar**, which is the difference between
  *not analysed* and *analysed and does not close*. All twelve keep their measured data.
- `RouteClosure.__post_init__` now **machine-checks** that an OPEN cell's mechanism begins
  with `none` and says what fails. 153 of 156 OPEN cells already followed this convention;
  the three that did not (`methodological.py` ×2, `margin.py`) were normalised.
- The route record gained **`evidence_meets_bar`**, and the disease explorer now renders
  sub-bar evidence as *"measured, but does not meet the bar"* so a reader cannot mistake a
  grade badge for support.

## What survived the sweep, and why

- **Construction/irrelevance PARTIALs (~35 cells) are untouched and correct.** A surgical
  field has no efflux because no drug is given there; the bar is met *inside the field* by a
  structural argument, with disease outside it named open. That is literally "closed at some
  sites but not all". A first pass of this audit wrongly flagged them because the
  construction boilerplate contains the phrase "PARTIAL, not a closure".
- **Multiple myeloma L4 stays PARTIAL.** The non-durability concession there describes the
  relapsed/refractory *salvage* fraction; the closed condition — front-line melphalan +
  prednisolone — carries a measured MST of 540 d with prognostically significant response.
- **Osteosarcoma L9 stays PARTIAL**, and this is the distinction the new guard actually
  draws. Its endpoint is a **~35% long-term-survivor tail** above two contemporary SoC
  cohorts in a biomarker-defined subset — a *durability* endpoint at a named condition, not a
  response proportion. Its text also called that benefit "non-durable", contradicting its own
  evidence; the **wording** was corrected, not the grade.

## Effect on the three-branch reconciliation

| Disease | Branch verdict | Before | After |
|---|---|---|---|
| **Histiocytic sarcoma** | all 10 routes OPEN (margin −0.049/day parenchyma, −0.036/day CSF) | 9 OPEN + L4 PARTIAL | **10 OPEN — now agrees** |
| **Hemangiosarcoma** | routes 1–3 CLOSED by construction | L4/L9 PARTIAL, rest OPEN | **10 OPEN** — still diverges, opposite direction |
| **Lymphoma** | all closed but apoptosis-evasion + late tail | 1C/4P/5O (best program) | unchanged |

The HS divergence — the one that was *not* reconciled in the last report — is now closed, and
closed in the branch's favour. The platform did not match it by adopting the branch's number;
it matched by applying the branch's **standard** (a kill margin against a growth bar) to a
cell that had been graded on a response rate.

Note the HSA divergence runs the other way: the branch is more generous there, and report 007
§5 already rejected its blanket construction closure. "The branches are more rigorous" is
true about the *standard of evidence*; it is not a uniform direction of verdict.

## Guards added

Three tests, so the defect class cannot recur:
1. No PARTIAL/CLOSED cell may concede its own effect is non-durable (one documented
   exception, multiple myeloma L4, with its reason).
2. An OPEN cell may keep measured sub-bar evidence, must state the failure, and must report
   `evidence_meets_bar is False` (exactly 12 such cells).
3. Histiocytic sarcoma is all-OPEN, matching the reference branch.

## Limits

- The sweep keyed on explicit non-durability concessions in mechanism text. A cell that
  overstates PARTIAL *without* conceding it would not be caught; the guard reduces but does
  not eliminate that.
- No kill margins were computed for the twelve. They are OPEN for want of bar-meeting
  evidence, which is weaker than the HS branch's positive demonstration of a negative margin.
- `canine_dsp` still carries 56 pre-existing lint errors, untouched here.

## Artifacts

`escape/routes.py` (schema + validation), 13 cell corrections across 6 disease modules,
`scripts/build_disease_explorer.py` (sub-bar rendering), 3 new guard tests + 5 updated.
257 passed / 2 skipped; ruff clean on `src/canine_onc`, `tests/`, `scripts/`.
