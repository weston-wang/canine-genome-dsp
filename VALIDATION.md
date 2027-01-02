# VALIDATION

This document separates **what is validated** from **what is asserted**, and
defines the evidence hierarchy the platform uses. The governing rule: *clinical
or pharmacological effect is never claimed from computation alone.*

## Evidence hierarchy (strongest → weakest)

1. Canine clinical trial outcomes
2. Canine ex-vivo / primary-tumour response
3. Canine cell-line / organoid dose-response
4. Cross-species transfer **with independent canine confirmation**
5. Human/other-species data (transfer input only)
6. Mechanistic/network inference
7. Synthetic-data software verification (**not biological evidence**)

## What is validated in this repo (level 7 — software)

- **Synergy mathematics.** Analytical and synthetic-recovery tests in
  `tests/test_onc_synergy.py`:
  - Hill curve invertibility; median-effect fit exactly recovers a clean curve.
  - Bliss excess is exactly 0 on an exact-independence surface.
  - Loewe CI = 1 for a self-combination; Chou-Talalay CI agrees with Loewe on
    fitted curves to 1e-3.
  - ZIP δ-score is 0 on an exact Bliss surface and tracks injected interaction
    sign.
- **Orthology no-substitution guarantee** (`tests/test_onc_orthology.py`):
  missing canine genes are never back-filled from human data; ambiguous
  mappings are flagged and require an explicit policy.
- **Network propagation** well-posedness: RWR/heat kernels are L1-normalised and
  decay with graph distance (`tests/test_onc_propagation.py`).
- **Pareto ranking** correctness vs hand-computed dominance
  (`tests/test_onc_pareto.py`).
- **Catalog integrity**: validators reject non-open datasets that claim open
  licenses and invalid evidence tiers (`tests/test_onc_catalog.py`).

Full suite: 110 passed, 2 skipped. Reproduce: `PYTHONPATH=src pytest`.

## What is NOT validated

- **No combination ranking is biologically validated.** There is no public
  dose-resolved canine lymphoma combination-response dataset at useful scale
  (see `reports/001_phase0_epidemiology.md` §4). Every entry in
  `results/lymphoma/combination_ranking.json` is an unvalidated hypothesis.
- **Face validity ≠ validation.** The engine placing CHOP pairs on the Pareto
  frontier is a necessary sanity check, not evidence that novel pairs are
  synergistic. CHOP's clinical effectiveness does not establish formal
  pharmacological synergy (Loewe/Bliss), as the mission notes.
- **Target weights and the interaction network** are curated scaffolds, not
  measured affinities or a complete interactome.

## Planned validation protocol (per novel hypothesis)

1. Independent external datasets; leave-one-study-out where multiple canine
   cohorts exist.
2. Patient-level / tumour-subtype / drug-pair holdouts to prevent leakage.
3. Negative and randomized-label controls; ablation of each objective.
4. Bootstrap CIs and calibration of any probabilistic prediction.
5. Multiple-hypothesis correction across the combinatorial space.
6. Cross-species transfer validated by **independent canine** measurement, never
   by human benchmark performance.

Until a hypothesis clears levels 1–3 of the hierarchy it remains labelled
`computationally_predicted` in `RESEARCH_STATUS.json`.

## Escape-closure as a validation discipline

The escape-closure layer (`canine_onc.escape`, `docs/ESCAPE_METHODOLOGY.md`)
turns "does this program achieve durable response?" into a **decidable
conjunction** over a complete, externally-audited escape universe, rather than a
probability. Its validation guarantees are structural, not prose:

- **Decidability, not odds.** `ClosureLedger.is_closed()` ANDs the routes;
  `forbid_odds()` raises if a probability is passed as the verdict. A probability
  is legitimate only as a labelled sensitivity statement.
- **The bar is enforced in types.** `RouteClosure` raises if asked to grade a
  route `CLOSED` on `ASSUMED`/`CONTRADICTED` evidence. Closure requires a named
  mechanism with evidence that meets *real data OR a rigorous model*.
- **Completeness is audited from OUTSIDE the list.** `audit_universe()` rebuilds
  the universe from Hanahan-2022 hallmarks + Holohan-2013/Vasan-2019 resistance
  axes and reports NEW_GAPs; completeness is claimed only against that named
  taxonomy. A deliberately incomplete ledger is tested to confirm the audit bites
  (`tests/test_onc_escape.py::test_independent_audit_flags_a_missing_axis`).
- **The platform audits itself.** `methodological_ledger()` closes each
  spurious-success hatch with a passing in-repo control or records it OPEN. The
  platform is currently **methodologically OPEN** (leakage M1 and multiplicity
  M6 controls unmet; baseline M3 and selection M7 PARTIAL) and says so.
- **Negative result as first-class output.** The worked lymphoma case reports
  **OPEN** for both CHOP and the candidate program: with obtainable agents the
  CNS sanctuary is open at every evidence grade and the persister is not closed,
  so a decade-durable response is **not established**. This is reported as the
  result, not smoothed into a bet.
