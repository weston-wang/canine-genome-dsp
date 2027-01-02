# 021 — Per-disease route-model calibration map (fidelity without fabrication)

This is the honest form of the "per-disease re-modelling / higher fidelity"
objective. The ten route models each *derive* the condition to close a route and
name the single kinetic parameter a therapy must beat. This pass asks, for every
OPEN (disease, route) cell, whether a **canine measurement exists to calibrate that
parameter for that disease** — and records the answer in code
(`canine_onc.escape.calibration`), never inventing a value.

## Why this is modelling, not fabrication

Populating 140 per-disease kinetic models with made-up parameters would violate
invariant 1. The legitimate per-disease model operation is instead to *calibrate
from measured data where it exists and abstain, explicitly, where it does not*.
Each cell gets one of three states:

- **CALIBRATED** — a measured canine value for the closing parameter exists.
- **BOUNDED** — a measured canine quantity constrains the timescale/ordering but
  does not determine the closing parameter (route still OPEN; value + PMID recorded).
- **UNCALIBRATED** — no canine measurement; the model abstains and the cell names
  the exact measurement that would raise fidelity (the falsifying experiment).

## Result (computed from the live ledgers)

`calibration_summary()` → **CALIBRATED 0 · BOUNDED 3 · UNCALIBRATED 137** across the
140 OPEN model-cells (24 program-ledgers).

- **0 CALIBRATED.** No OPEN route has a measured canine value for its closing
  parameter. This is *why* the conjunction is OPEN — stated now per cell, in code.
- **3 BOUNDED** (each cites a PubMed-verified, already-ledgered PMID):
  - lymphoma L5 (both programs) — persister reversion/eradication rate `kp`: the
    measured MRD molecular-relapse window 42–168 d (PMID 42847792) bounds the
    timescale but does not measure `kp`.
  - osteosarcoma L10 — metabolic plasticity `phi`: the ¹⁸F-FDG PET/CT TLG/MTV flux
    readout (PMID 38655687) quantifies flux but not `phi`.
- **137 UNCALIBRATED.** Each names the specific missing number — e.g. "oncogene-
  addiction depth δ" (L2), "delivered fraction φ at the sanctuary site" (L6),
  "saturating immune-kill ceiling kmax" (L9) — as the falsifying experiment for that
  disease·route.

## What this delivers

- The per-disease fidelity question is now answered **per cell, in code and tests**
  (`disease_calibration(disease)`), kept in sync with the ledgers (OPEN routes read
  live), not asserted in prose.
- It is the **experiment roadmap**: for any OPEN cell, it names the one measurement
  whose absence keeps the route open. That is the maximal honest "upgrade in
  fidelity" — it converts 137 "OPEN, no data" cells into 137 specific, falsifiable
  canine-measurement proposals.
- It changes **no verdict**: closure still happens only in a ledger on bar-meeting
  evidence. The calibration map cannot close anything; it documents the gap.

## Decision-boundary accessors complete the model suite

Eight of the ten route models already exposed the critical value their closing
parameter must beat (`min_efflux_inhibition`, `min_dependence_for_closure`,
`min_bypass_suppression`, `min_added_neutralisation`, `min_persister_kill`/
`eradication_rate_cap`, `min_niche_disruption`, `min_checkpoint_relief`,
`min_compensatory_inhibition`). The sanctuary (L6) and clonal-heterogeneity (L7)
models did not — they decided closure without naming the boundary. This round
closes that gap, derived from each model's existing arithmetic (no new biology):

- **L6 `sanctuary.min_penetration(systemic_kill, bar)`** → critical delivered
  fraction `phi = bar / systemic_kill`. `> 1` means no penetration-limited agent
  suffices at that systemic kill and only a trafficking effector (`phi = 1` by
  construction) can close the compartment.
- **L7 `clonal_coverage.coverage_shortfall(subclones, bar)`** → `population_rate +
  bar`, the extra per-day kill the *worst* subclone still needs. `> 0` = OPEN; the
  majority's suppression depth is irrelevant (a margin on the named worst clone,
  never odds — invariant 7).

All ten models now answer "closes iff [parameter] beats [boundary]" in a uniform
form. This sharpens every OPEN route from "parameter unknown" to a quantitative,
falsifiable threshold, and still closes nothing on its own.

**Wired into the map.** `ROUTE_BOUNDARY_ACCESSOR` maps each route tag to its
boundary function, and every calibration cell's note now cites it: an UNCALIBRATED
cell reads "no canine measurement of X; closing condition computed by
`module.fn()`; falsifying experiment: measure X and compare to that boundary." A
test asserts every accessor resolves to a real callable and every emitted cell
cites the one for its route — so the 137 UNCALIBRATED cells are a concrete,
runnable per-route experiment roadmap, not prose.

## Candidate interventions (the honest "different combo per open route")

Each OPEN cell now also carries a `candidate`: the mechanistic intervention *class*
that would beat its decision boundary, taken from the route model's own derivation
(e.g. L5 → add a persister-directed agent to lift the kc→∞ cap; L6 → a trafficking
effector to raise φ→1; L1 → an MDR1 inhibitor; L9 → checkpoint relief). These are
**PROPOSED hypotheses** (invariant 3), never evidence — `ROUTE_CANDIDATE_INTERVENTION`
is a resistance-reversal class to add to the active program, to be confirmed or
falsified by the experiment the cell names. Naming a candidate closes nothing: a
test asserts the CLOSED count stays 10 whether or not candidates are read. The cell
is now a complete per-route research object: **unknown parameter → runnable boundary
→ candidate combination → falsifying experiment.**

## Verification

- `pytest tests/test_onc_escape.py` → 66 passed (2 calibration tests + 2 boundary-
  accessor tests for L6/L7; full suite 188 passed / 2 skipped). The 2 calibration
  tests: the
  summary-honesty invariant — 0 CALIBRATED, >100 UNCALIBRATED — and the
  per-cell parameter-naming + BOUNDED-needs-a-source constructor guard).
- `ruff check src/canine_onc tests/test_onc_escape.py` → clean.
- Full suite unaffected (closure statuses unchanged).
