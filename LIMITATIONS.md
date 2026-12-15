# LIMITATIONS

Honest, standing list of what the platform cannot currently do and where it can
mislead. Updated as capabilities change.

## Data

- **No validated canine combination-response data.** The decisive limitation.
  All synergy *predictions* are unvalidated; the engine is benchmarked only on
  synthetic data and face validity.
- Canine driver mutations are known mostly at the aggregate level (small,
  breed-biased cohorts); frequencies in `canine_onc.lymphoma` are
  order-of-magnitude literature estimates, not cohort statistics.
- Public canine transcriptomes are heterogeneous (model vs patient, PBMC vs
  tumour, bulk vs single-cell) and not yet ingested with checksums.
- ChEMBL bioactivities are predominantly human/rodent; canine target affinities
  are sparse — identifiers/mechanisms are used, not canine potencies.

## Cancer registry (breadth layer)

- `CANCER_CATALOG.json` covers 22 cancers, but most **non-lymphoma drivers are
  `consensus`-level**, not canine-cohort statistics; only lymphoma, urothelial
  carcinoma, histiocytic sarcoma, and CTVT carry PMID-backed (`experimental`)
  drivers. The pheochromocytoma SDH driver is explicitly `inferred` from human
  orthology.
- Driver frequencies, where given, are order-of-magnitude literature estimates.
- The registry is curated knowledge only: a cancer there does **not** yet have
  an interaction network or ingested dataset, so the combination engine cannot
  be run on it until it is promoted to the depth layer (ROADMAP Phase 7).
- Candidate targeted therapies are mechanistic hypotheses; `toceranib` recurs
  across many entries because it is a broadly-used canine multi-RTK inhibitor,
  not because it is equally justified in each.

## Modelling

- The interaction network is a **small curated scaffold**, not a complete
  interactome; edges are unsigned and undirected, so propagation models
  influence magnitude, not activation vs inhibition.
- `"DNA"` is a lesion-level pseudo-node standing in for genotoxic agents with no
  single protein target; it is a modelling abstraction, flagged as such.
- Target weights in `THERAPY_CATALOG.json` are relative engagement estimates,
  not measured K_d/IC50.
- Complementarity and pathway-coverage are hypothesis-generating heuristics with
  no calibrated relationship to measured synergy.

## Synergy mathematics

- The median-effect fit fixes `emax = 1`; genuinely sub-maximal agents (true
  plateau < 1) violate this and need a bounded nonlinear fit (not yet wired in).
- Metrics are undefined/clipped at `fa` near 0 or 1; noisy extremes bias the
  logit-space OLS fit.
- Synergy metrics legitimately disagree (different nulls); the platform reports
  all rather than reconciling them — interpretation is the user's.

## Orthology

- Orthology ≠ interchangeability. Paralog switching, lineage-specific
  regulation, and antibody/assay cross-reactivity are not modelled; only mapping
  structure (one-to-one vs ambiguous) is tracked.

## Scope / engineering

- Only pairwise combinations are implemented; higher-order is Phase 6.
- PK/PD compatibility is captured coarsely (toxicity-class overlap + text notes),
  not as a quantitative exposure model (a QSP layer exists in `canine_dsp.qsp`
  but is not yet integrated with the combination engine).
- GPU paths and distributed compute are not required by the current `canine_onc`
  modules (they are small/linear-algebra-bound); torch is needed only by the
  `canine_dsp` RNN modules and is optional at test time.

## Escape-closure layer

- **Three of 22 cancers are worked** (lymphoma, mast cell tumour, urothelial
  carcinoma). The other 19 have no escape universe; `canine-onc escape --cancer X`
  returns an explicit "not enumerated" (never silent). No durability claim can be
  decided for them yet. MCT and UC carry no derived-margin layer (no canine growth
  bar / anchored kill rate ported), so their closures are the graded qualitative
  ledger only — the KIT closure in MCT is MEASURED-partial, and UC's BRAF driver is
  OPEN for want of an obtainable canine inhibitor.
- **No PK/PD clock in `canine_onc`.** The potency/exposure/margin arithmetic that
  justifies the lymphoma grades lives on the lymphoma durable-response branch and
  is *cited as provenance*, not recomputed here. The grades are therefore only as
  good as that branch's derivations; a derived-margin port is outstanding.
- **L8 (microenvironment/niche) is honestly thin** — OPEN in both ledgers,
  backed only by a "no canine mechanistic data found" note, not a mechanism.
- **Completeness is only against the named taxonomy** (Hanahan-2022 +
  Holohan-2013/Vasan-2019). A different taxonomy may demand axes this universe
  does not contain; the audit states this rather than claiming absolute coverage.
- **The platform's methodological self-audit is OPEN**, not closed: the leakage
  (M1) and multiplicity (M6) controls do not exist yet (no ML model, no emitted
  hypothesis tests in `canine_onc`), and baseline (M3) and selection (M7) are
  PARTIAL. A closed methodological ledger is a goal, not a current state.
- **"CLOSED" is a modelling verdict, not proof of cure.** A route graded CLOSED
  on `TRANSFERRED`/`DERIVED` evidence means the bar is met in the model's terms,
  not that durability was demonstrated in dogs.

## Interpretation guardrail

Nothing in this repository is a clinical recommendation. Outputs are research
hypotheses with explicit evidence of what would confirm or falsify them. An
escape-closure verdict of OPEN means the enumerated routes are not all closed
with obtainable, bar-meeting evidence; a verdict of CLOSED is a decidable
modelling statement, never a clinical claim of cure.
