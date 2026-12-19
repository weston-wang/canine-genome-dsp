# BENCHMARKS

Measurable acceptance criteria and the baselines every method must beat. The
mission rule: a DSP/ML method is retained **only** if it beats an appropriate
conventional baseline on predictive performance, robustness, interpretability,
or compute — never because it is novel.

## B1. Synergy-metric software recovery (status: PASS)

Reproduce: `PYTHONPATH=src python3 scripts/run_phase1_lymphoma.py`.

| Check | Expectation | Result |
|---|---|---|
| ZIP on exact-Bliss surface | δ-score ≈ 0 | 0.00 |
| ZIP recovers injected synergy | δ-score > 0 | +1.58 |
| ZIP recovers injected antagonism | δ-score < 0 | −1.58 |
| Self-combination Loewe | CI ≈ 1 | 1.000 |
| Self-combination Bliss | excess > 0 (shape-blind) | +0.140 |
| Chou-Talalay vs Loewe (fitted) | agree ≤ 1e-3 | agree |

These validate the math, not biology (synthetic data).

## B2. Combination engine face validity (status: PASS)

| Check | Expectation | Result |
|---|---|---|
| CHOP pairs on Pareto front 0 | yes (known-good non-dominated) | yes (3 CHOP pairs on front) |
| CHOP pairs flagged as known | `reproduces_protocol` set | yes |
| Novel hypotheses separated | non-empty novel frontier | 8 novel front-0 pairs |

## B3. Baselines required before any method is "retained"

| Task | Conventional baseline the method must beat |
|---|---|
| Synergy prediction | Bliss/Loewe/HSA on measured monotherapies (this repo) |
| Pathway activation from expression | GSEA / ssGSEA, limma differential expression |
| Signature extraction (DSP: SVD/NMF/ICA) | PCA, standard NMF without the DSP step |
| Network propagation value-add | degree centrality, raw shortest-path, no propagation |
| ML combination prediction | logistic/GBM on target+pathway features; mechanistic null |
| Orthology projection | report coverage/one-to-one %, not accuracy on human proxy |

## B4. Outstanding benchmarks (blocked / proposed)

- **Biological synergy benchmark** — blocked: no public dose-resolved canine
  lymphoma combination data. Candidate bridge: human DrugComb/NCI-ALMANAC for
  method calibration (clearly labelled cross-species), then independent canine
  confirmation.
- **Retrospective CHOP benchmark** — compute Loewe/Bliss on canine lymphoma
  cell-line monotherapies for CHOP components once such data is ingested;
  expectation is *not* that CHOP is formally synergistic (clinical efficacy ≠
  synergy), which is itself the test of metric honesty.
- **DSP vs baseline** on an ingested canine lymphoma transcriptome (Phase 4).

Each row moves from "proposed" to PASS/FAIL only with the baseline column filled.
