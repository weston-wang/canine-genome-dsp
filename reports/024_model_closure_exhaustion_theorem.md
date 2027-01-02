# 024 — Model-closure exhaustion theorem: the OPEN set is data-gated, not model-gated

## Question

Under the relaxed directive "model-based closure is acceptable so long as the
model is high-fidelity and trustworthy — close the open ones", can any of the
140 OPEN routes be moved to CLOSED by a model? This report converts the prior
answer ("no, without a measured canine input") from an assertion into a
machine-checked theorem over the live ledgers, so the claim does not rest on
narrative judgement.

Test: `tests/test_onc_escape.py::test_no_open_cell_is_closable_by_model_without_a_canine_measurement`.

## The three-part proof

**Part A — no OPEN cell has a measured canine value for its closing parameter.**
The calibration map (`canine_onc.escape.calibration`) covers exactly the live
OPEN set (140 cells), and `calibration_summary()` reports
`CALIBRATED: 0, BOUNDED: 3, UNCALIBRATED: 137`. Zero CALIBRATED cells means no
route can be graded CLOSED on real canine data: the measured input a bar-meeting
real-data closure would require does not exist for any OPEN route.

**Part B — the one rigorous-model closure mechanism is exhausted and PARTIAL-capped.**
The platform's only `Grade.DERIVED` (rigorous-model, non-fabricated) closure is
construction closure (`construction_closure.py`, the orthogonal-effector
argument). The test confirms, per disease, that `construction_promotions_for()`
leaves **zero** construction-eligible routes still OPEN — every route the model
can close already is — and that `promote_by_construction()` yields only
`PARTIAL`, never `CLOSED`. The model only reaches the treated field, so distant/
micrometastatic/unresectable disease keeps every such route PARTIAL by
construction.

**Part C — the type system refuses a model-only (sub-bar) closure.**
A `RouteClosure` built `CLOSED` on a model output carrying no canine measurement
(`Grade.ASSUMED`, which fails the bar) raises `ValueError`. The refusal is
structural (AGENTS.md invariant 7), not a reviewer's discretion.

**Part D — TRANSFERRED cannot supply any of the ten closing parameters.**
Orthology transfer is valid for *molecular-identity* facts — whether a drug target
exists in the dog and is structurally conserved; `canine_onc.orthology` projects
gene-level quantities and exposes no closing-parameter accessor. All ten closing
parameters are instead quantitative, context-dependent quantities: canine drug PK,
canine tumour-microenvironment kinetics, canine anatomy, canine immune repertoire.
Conservation of *ABCB1* does not give the efflux ratio in a canine lymphoma — that
is a measurement. Carrying a rate constant or delivered fraction across species is
precisely the silent substitution invariant 2 forbids. The test carries a per-route
justification table, asserted complete over `ROUTE_CLOSING_PARAMETER`.

**Part E — `DERIVED` is parasitic on measured/transferred inputs, by definition.**
`Grade.DERIVED` is *"derived from measured/transferred inputs, non-circular"*. With
no measured canine value (Part A) and no admissible transfer (Part D), a model's
output for one of these parameters has no bar-meeting input — so it cannot be
DERIVED; it is ASSUMED wearing a model's clothes, and is refused (Part C).
Confirmed empirically over the live ledgers: all 52 DERIVED closures cite a
structural, consensus, PMID or credited-branch basis
(`consensus:construction` ×41, `consensus:ACVIM-*`, `PMID:*`, `derivation:*`);
**not one manufactures a numeric closing-parameter value.** That is the line a
"high-fidelity model" may not cross, and the platform has never crossed it.

Parts A–E together close the argument over the *entire* grade lattice:
MEASURED (A), TRANSFERRED (D), DERIVED (B for the one valid model, E in general),
ASSUMED (C).

## Conclusion

Moving any OPEN cell to CLOSED requires either:

1. a new **CALIBRATED canine measurement** — data, not a model — which Part A
   shows is absent for all 140; or
2. a new **`Grade.DERIVED` model that reaches the route's full scope** — the only
   such model (construction closure) is exhausted (Part B) and cannot, by its own
   physics, reach distant disease.

A sub-bar shortcut is refused (Part C). Therefore "close every OPEN route by a
model" is **unsatisfiable without fabrication**, which AGENTS.md invariant 1
forbids. This is a property of the available evidence and the platform's own
gates, proven over the live ledgers — not a decision to stop early.

The empirical companion to this theorem is reports/020 rounds 11–12: the two
strongest full-scope model-closure candidates (pulmonary L8, thyroid L8) were
tested against real canine data and, respectively, refuted and held subset-
limited — the predicted outcome of the scope-gap in Part B.

## What would change the verdict

A specific disease+route paired with a measured canine value for its closing
parameter (the exact missing measurement for each OPEN cell is tabulated in
reports/023), or a named disease with uniformly favourable whole-disease biology
(the CTVT / massive-HCC pattern). Neither is a modelling task; both are data.

## Verification

`PYTHONPATH=src pytest tests/test_onc_escape.py` → 81 passed.
`ruff check src/canine_onc tests/test_onc_escape.py` → clean.
Live verdict unchanged: 140 OPEN / 90 PARTIAL / 10 CLOSED.
