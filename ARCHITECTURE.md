# ARCHITECTURE

Two sibling Python packages under `src/`, plus versioned catalogs and reports at
the repository root.

```
canine-genome-dsp/
├── src/
│   ├── canine_dsp/        # genomic signal processing (prior work): DSP on
│   │                      # DNA/variant tracks, QSP/immunotherapy control,
│   │                      # osteosarcoma & melanoma benchmarks (torch optional)
│   └── canine_onc/        # therapeutic combination discovery (this work)
│       ├── synergy.py       # Bliss/HSA/Loewe/ZIP/Chou-Talalay + Hill fitting
│       ├── orthology.py     # canine↔human mapping, no silent substitution
│       ├── propagation.py   # RWR + Laplacian diffusion + complementarity
│       ├── pareto.py        # NSGA-II non-dominated sort + crowding
│       ├── combination.py   # pairwise engine: 5 objectives, novelty flag
│       ├── lymphoma.py      # curated molecular knowledge + networks + CHOP
│       ├── cancers.py       # registry loader/validator for CANCER_CATALOG
│       ├── catalog.py       # catalog load/validate, checksums, profiles
│       └── cli.py           # `canine-onc` CLI
├── DATA_CATALOG.json      # versioned datasets: accession/url/access/license/…
├── THERAPY_CATALOG.json   # versioned therapies: targets/mechanism/evidence/tox
├── CANCER_CATALOG.json    # 22 common+uncommon cancers: drivers/SOC/therapies
├── RESEARCH_STATUS.json   # capability ledger + phase acceptance criteria
├── reports/00N_*.md       # numbered milestone reports
├── scripts/run_phase1_lymphoma.py   # reproducible experiments → results/
└── results/               # generated artifacts (hypotheses, not evidence)
```

## Design principles

1. **Species-agnostic math, canine-specific knowledge.** `synergy`, `pareto`,
   `propagation`, `orthology` are domain-neutral and heavily unit-tested;
   `lymphoma` and the catalogs hold the canine biology with provenance.
2. **Catalogs are data, not code.** Datasets/therapies live as reviewable,
   diff-able JSON validated at load; licensing/evidence honesty is enforced by
   `catalog.validate_*` (a controlled dataset cannot claim an open license).
3. **Objectives are never collapsed.** The engine emits a vector per candidate
   and ranks by Pareto dominance (`pareto`), so efficacy is never silently
   traded against toxicity by a hidden weight.
4. **Honesty is structural.** Orthology projection returns explicit `missing`
   instead of back-filling; synthetic generators are named `synthetic_*`;
   `RESEARCH_STATUS.json` separates completed / predicted / proposed /
   validated.
5. **CPU-first.** `canine_onc` is linear-algebra-bound (numpy/scipy) and needs
   no GPU; torch is required only by `canine_dsp` RNN modules and is optional at
   test time (`pytest.importorskip`).

## Data flow (Phase 1)

```
THERAPY_CATALOG.json ─► catalog.therapy_catalog_to_profiles ─► DrugProfile[]
lymphoma.druggable_network() ──────────────────────────────┐
lymphoma.pathway_membership_with_drug_targets() ───────────┤
                                                            ▼
                               CombinationDiscoveryEngine (per-pair objectives)
                                     │ propagation.complementarity
                                     │ synergy (metrics available for dose data)
                                     ▼
                               pareto.pareto_rank ─► ranking + novel frontier
                                     ▼
                     results/lymphoma/combination_ranking.json  (hypotheses)
```

## Extension points

- Swap `lymphoma.druggable_network()` for a STRING/Reactome network mapped via
  `orthology` without touching the engine.
- Add a cancer by adding a `canine_onc.<cancer>` knowledge module + catalog
  entries; the math/engine are reused unchanged.
- Integrate `canine_dsp.qsp` exposure models as a quantitative PK objective.
