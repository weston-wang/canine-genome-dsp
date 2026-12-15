# Milestone 004 — Escape-closure: durability as a decidable conjunction

Status: **completed** (method layer) · Date: 2026-12-15

This milestone imports the escape-closure rigour from the repository's
durable-response branches (`canine-hs-analysis-graft`, the method reference;
`duplicate-codex-prefix-branch-lt1qh6`, the lymphoma enumeration) into the
`canine_onc` combination-discovery platform, combined with the platform mission.
It makes the durability question **decidable** — a boolean conjunction over a
complete, externally-audited escape universe — rather than a probability.

## 1. What was built (`canine_onc.escape`)

| Module | Role |
|---|---|
| `evidence.py` | Evidence grading against the bar *real data OR a rigorous model*: `Grade` (MEASURED/TRANSFERRED/DERIVED/ASSUMED/CONTRADICTED), `Provenance` (source required; transfers must state direction), `Claim`. |
| `routes.py` | `EscapeRoute`, `RouteClosure` (CLOSED is impossible on sub-bar evidence — it raises), `ClosureLedger` (`is_closed()` = AND over routes; `conjunction()` emits the verdict), `forbid_odds()` guard. |
| `audit.py` | Independent audit: rebuilds the universe from an EXTERNAL taxonomy (Hanahan-2022 hallmarks + Holohan-2013/Vasan-2019 resistance axes) and diffs by axis → ALREADY_IN_LIST / SUBSUMED / NEW_GAP. |
| `standard_audit.py` | Grades claims; separates genuine gaps (bare ASSUMED/CONTRADICTED) from "not demonstrated in dogs". |
| `methodological.py` | The platform audits its OWN spurious-success hatches (leakage, circularity, baseline, synthetic-as-biology, metric-gaming, multiplicity, selection, overstatement, provenance) as a conjunction, each closed by an executable control or recorded OPEN. |
| `lymphoma_escapes.py` | The worked canine B-cell multicentric lymphoma universe (10 routes, one per taxonomy axis), graded for CHOP and a candidate anchored program. |
| `margin.py` | Derived kill-vs-bar margins: `GrowthBar` (provenance-carrying), Emax/Hill `KillModel`, and `margin_closure()` that decides CLOSED/PARTIAL/OPEN by the arithmetic and **refuses CLOSED on a non-positive margin** — closure decided by a number, not asserted. |

## 2. Result — canine B-cell multicentric lymphoma

Run: `PYTHONPATH=src python -m canine_onc.cli escape --verbose`.

**CHOP** (cyclophosphamide, doxorubicin, vincristine, prednisolone): **OPEN**,
1/10 routes closed. Open: efflux (L1), NF-κB (L3), persister (L5), CNS (L6),
microenvironment (L8), immune (L9), metabolic (L10). Partial: TP53 (L4),
heterogeneity (L7).

**Candidate** (doxorubicin + caninized anti-CD20 + verdinexor): **OPEN**,
1/10 closed, but strictly fewer open routes than CHOP. Closes NF-κB (L3) via
XPO1 nuclear retention of IκB. Partials efflux (L1), TP53 (L4), heterogeneity
(L7), immune (L9, antibody Fc effector engagement). **Still open: CD20 antigen
loss (L2), persister (L5), CNS sanctuary (L6), microenvironment (L8), metabolic
(L10).**

**Honest headline (the negative result is the finding):** neither program closes
the conjunction. With obtainable agents the **CNS sanctuary is open at every
evidence grade** and the **drug-tolerant persister is not closed**, so a
decade-durable response is **not established** for an obtainable canine program.
The candidate is an improvement on CHOP, not a cure. This matches the lymphoma
branch's settled finding exactly; nothing was promoted.

## 3. Independent audit

The lymphoma universe is **complete against the named taxonomy** (all ten
Hallmarks/resistance axes covered) — stated with the explicit caveat that
completeness is only against *that* taxonomy, inviting a different one. A
deliberately incomplete single-axis ledger is tested to confirm the audit raises
the missing axes as NEW_GAPs, i.e. the audit can actually bite.

## 4. Methodological self-audit

The platform is itself **OPEN**: leakage (M1) and multiplicity (M6) controls are
named but unmet (no ML model and no emitted hypothesis tests in `canine_onc`
yet); baseline (M3) and selection (M7) are PARTIAL. Five hatches are closed by
passing in-repo controls (circularity, synthetic-naming, metric-gaming,
overstatement, provenance). The software does not claim to be clean.

## 5. Verification

- `tests/test_onc_escape.py`: 26 tests (incl. the kill-vs-bar margin decision and
  the "positive single-axis margin ≠ closed conjunction" check). Full suite
  **142 passed, 2 skipped**. CI-scoped `ruff check src/canine_onc tests/test_onc_*.py`:
  clean.
- No fabrication: every grounded number is ported from the credited branches
  with its PMID; see `docs/CANINE_ONC_ESCAPE_STATUS.md` for the per-rule
  inventory and the lymphoma-route→source mapping.

## 6. Limitations / next

- The derived kill-vs-bar margin is now ported (`margin.py`): verdinexor's margin
  is recomputed here (+0.180/day vs the 0.090/day bar), not cited. Still partial —
  only kill rates the branch actually derived are ported (others would be ASSUMED
  without grounded IC50/exposure, so they are omitted, not invented); the full
  population-PK/IC50 catalogue is not reproduced.
- L8 (microenvironment) is honestly thin — OPEN, backed only by a
  "no-canine-data" note.
- Only lymphoma is worked; the other 21 catalogued cancers need their own escape
  universes before any durability claim can be decided for them.
- Drug-universe-vs-ATC-L01 audit (M7) and the leakage/multiplicity controls
  (M1/M6) are the open methodological requirements.
