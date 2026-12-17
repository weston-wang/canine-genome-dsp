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

## Verification

- `pytest tests/test_onc_escape.py` → 63 passed (2 new calibration tests: the
  summary-honesty invariant — 0 CALIBRATED, >100 UNCALIBRATED — and the
  per-cell parameter-naming + BOUNDED-needs-a-source constructor guard).
- `ruff check src/canine_onc tests/test_onc_escape.py` → clean.
- Full suite unaffected (closure statuses unchanged).
