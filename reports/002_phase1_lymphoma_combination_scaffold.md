# Milestone 002 — Phase 1: Canine lymphoma combination-discovery scaffold

Status: **in progress** · Date: 2026-12-15

Phase 1 builds the data/knowledge infrastructure and the combination-discovery
engine for canine lymphoma, and establishes the synergy mathematics that Phase 3
depends on. All quantitative outputs here are **unvalidated computational
hypotheses**.

## 1. What was built (completed, tested)

| Component | Module | Tests |
|---|---|---|
| Reference synergy metrics + Hill/median-effect fit | `canine_onc.synergy` | `tests/test_onc_synergy.py` (11) |
| Canine–human orthology, no silent substitution | `canine_onc.orthology` | `tests/test_onc_orthology.py` (6) |
| Network propagation (RWR, heat diffusion, complementarity) | `canine_onc.propagation` | `tests/test_onc_propagation.py` (6) |
| Pareto ranking (NSGA-II) | `canine_onc.pareto` | `tests/test_onc_pareto.py` (4) |
| Combination engine (5 objectives, novelty flag) | `canine_onc.combination` | `tests/test_onc_combination.py` (5) |
| Curated lymphoma knowledge + network | `canine_onc.lymphoma` | `tests/test_onc_lymphoma.py` (6) |
| Catalog load/validate + profiles | `canine_onc.catalog` | `tests/test_onc_catalog.py` (6) |

Full suite: **110 passed, 2 skipped** (torch-only RNN tests skip on CPU-only envs).

## 2. Experiment A — synergy-metric software validation

`scripts/run_phase1_lymphoma.py` → `results/synergy_validation.json`. On a
**synthetic** dose matrix with a controlled injected interaction:

| Injected | ZIP δ-score | Bliss excess (interior) |
|---|---|---|
| synergy | **+1.58** → synergy | +0.037 |
| additive (exact Bliss) | **0.00** → additive | 0.000 |
| antagonism | **−1.58** → antagonism | −0.037 |

Every metric recovers the injected sign. **Sham self-combination** (a drug
combined with itself): **Loewe CI = 1.000** (correctly additive) while **Bliss
excess = +0.140** (apparent synergy). This is the textbook discriminator showing
the metrics encode different null models — by design, not by error. This is
software verification, not biological validation.

## 3. Experiment B — canine lymphoma combination ranking

`results/lymphoma/combination_ranking.json`. 11 therapies → **55 pairs**; Pareto
front 0 = **9 combinations**; **8 novel** (non-CHOP) front-0 hypotheses.

**Face-validity check (recovery of known biology):** the engine places
established CHOP pairs (doxorubicin+prednisolone, cyclophosphamide+doxorubicin,
cyclophosphamide+prednisolone) on the Pareto frontier and correctly flags them
as reproducing the CHOP standard — i.e. the platform independently rates known-
good pairs as non-dominated before any novel claim is trusted.

**Example novel front-0 hypotheses (unvalidated):**
- **bortezomib + verdinexor** — dual NF-κB suppression via *distinct* mechanisms
  (proteasome stabilisation of IκB + XPO1-mediated nuclear retention), consistent
  with canine DLBCL's constitutive NF-κB (PMID 23783577). High predictive
  uncertainty (bortezomib canine evidence is preclinical).
- **prednisolone + rabacfosadine** — two agents with strong canine evidence,
  low toxicity overlap, distinct mechanisms.

Each hypothesis carries its objective vector (complementarity, pathway coverage,
evidence quality, overlapping toxicity, uncertainty) so trade-offs are explicit.

## 4. Falsification plan for the top hypotheses

For each front-0 novel pair, the evidence that would confirm/refute it:
1. Canine lymphoma cell-line (or primary ex-vivo) dose-matrix with Bliss/Loewe/
   ZIP computed by this same code — tests whether predicted complementarity
   corresponds to measured synergy.
2. Overlapping-toxicity check against canine PK/tolerability (bortezomib canine
   PK is unestablished — a stated risk, not an assumption).
3. Negative control: pairs the engine rates antagonistic/redundant should NOT
   show synergy.

## 5. Outstanding (blocks Phase 2 acceptance)

- [ ] Replace the small curated interaction network with a STRING/Reactome
      network mapped to canine genes via `canine_onc.orthology`.
- [ ] Ingest a verified canine lymphoma transcriptome (e.g. GSE287971) with
      checksums into `DATA_CATALOG.json` and derive expression-informed target
      weights.
- [ ] Obtain or construct any dose-resolved canine combination response to move
      Phase 3 from "math validated" to "biology benchmarked".

## 6. Acceptance criteria status

- [x] Curated molecular knowledge with per-fact provenance.
- [x] Therapy catalog with real ChEMBL identifiers and mechanisms.
- [x] Combination engine recovers known pairs on the frontier.
- [ ] Real dataset ingestion with checksums (**outstanding**).
