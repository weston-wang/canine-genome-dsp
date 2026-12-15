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
