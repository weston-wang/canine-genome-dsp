# ROADMAP

Phase gates with **measurable** acceptance criteria. A phase advances only when
its criteria are met — not because code was written. Status is mirrored in
`RESEARCH_STATUS.json`.

## Phase 0 — Epidemiology, data discovery, architecture — ✅ completed
- [x] Multi-axis canine-cancer ranking; lymphoma chosen from evidence.
- [x] Public resources catalogued with honest access tiers (`DATA_CATALOG.json`).
- [x] Architecture recorded (`ARCHITECTURE.md`), report `reports/001`.

## Phase 1 — Lymphoma infrastructure + network — 🔶 in progress
- [x] Curated molecular knowledge with provenance (`canine_onc.lymphoma`).
- [x] Therapy catalog with real ChEMBL IDs/mechanisms/toxicity.
- [x] Combination engine; recovers CHOP pairs on Pareto frontier.
- [ ] STRING/Reactome interaction network mapped to canine via orthology.
- [ ] Ingest ≥1 verified canine lymphoma transcriptome **with checksum**.
- **Gate to Phase 2:** real dataset ingested + expression-informed targets.

## Phase 2 — Single-agent response modelling + retrospective validation — ⬜ proposed
- [ ] Fit monotherapy dose-response from ingested canine data.
- [ ] Patient-level train/test separation; leave-one-study-out.
- **Gate:** beat differential-expression / ssGSEA baselines on a held-out cohort.

## Phase 3 — Pairwise synergy benchmarking — 🔶 math complete, biology blocked
- [x] Bliss/HSA/Loewe/ZIP/Chou-Talalay implemented and software-validated.
- [ ] Benchmark against measured canine combination response.
- **Gate:** metrics computed on real canine dose matrices with CIs; honest
  report that clinical CHOP efficacy need not equal formal synergy.

## Phase 4 — DSP biological signal extraction — ⬜ proposed
- [ ] Apply SVD/NMF/ICA/graph-spectral methods to ingested lymphoma omics.
- **Gate:** beat PCA/plain-NMF/limma baselines on a defined task (BENCHMARKS B3).

## Phase 5 — AI-assisted prediction + uncertainty-aware optimization — ⬜ proposed
- [ ] GNN/knowledge-graph or GP models with calibrated uncertainty.
- [ ] Bayesian/active-learning search over the combinatorial space.
- **Gate:** beat mechanistic + simple-ML baselines; calibration verified; no
  leakage/memorisation; human→canine transfer confirmed on independent canine data.

## Phase 6 — Higher-order combinations + resistance — ⬜ proposed
- [ ] ≥3-agent combinations once pairwise methods are validated.
- [ ] Evolutionary resistance modelling; sequence-dependent effects.
- **Gate:** higher-order predictions outperform best pairwise on held-out data.

## Phase 7 — Next cancer(s) — 🔶 breadth scaffolded, depth proposed
- [x] **Breadth:** 22 common + uncommon canine cancers curated with provenance
      in `CANCER_CATALOG.json` (`canine-onc cancers`, `reports/003`); 100%
      therapy-coverage audit against `THERAPY_CATALOG.json`.
- [ ] **Depth:** promote each cancer from registry knowledge to a full engine
      run — build its interaction network (STRING/Reactome via orthology) and
      ingest a canine dataset. Priority order by data availability: mast cell
      tumour (KIT), urothelial (BRAF V595E), hemangiosarcoma; osteosarcoma &
      melanoma already scaffolded in `canine_dsp`.
- **Gate (per cancer):** Phase-1 criteria met without regressing lymphoma.

## Continuous (every cycle)
Review new literature/datasets; record negative results; challenge prior
assumptions; update catalogs, `RESEARCH_STATUS.json`, and these gates.
