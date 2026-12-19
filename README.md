# Canine Genome DSP

A research starter for treating canine genomic data as discrete signals. It converts DNA into
indicator, GC, and electron-ion interaction potential (EIIP) signals; converts VCF records into
windowed variant-density signals; and applies Welch spectra, multitaper spectra, spectral entropy,
cross-spectral coherence, and continuous wavelets.

This is exploratory signal analysis, not a clinical genetics tool. Spectral peaks are hypotheses,
not evidence of function; population structure, assembly choice, mappability, coverage, and linkage
disequilibrium are major confounders.

## Public data sources

| Resource | Useful data | Notes |
|---|---|---|
| [NCBI Datasets / Genome](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002285.5/) | Dog10K Boxer Tasha reference, FASTA/GFF | Stable accession `GCF_000002285.5`; verify assembly compatibility. |
| [NCBI SRA](https://www.ncbi.nlm.nih.gov/sra/) / [ENA](https://www.ebi.ac.uk/ena/browser/home) | Public raw sequence reads | Search by BioProject/species; access can be large. |
| [Ensembl Canis lupus familiaris](https://www.ensembl.org/Canis_lupus_familiaris/Info/Index) | Genome, genes, comparative genomics, variation | Offers browser, REST, BioMart, and downloads. |
| [Dog10K database](https://dog10k.cn/) | SNVs, de novo mutations, expression, genome browsers | Check each release's metadata and terms before redistribution. |
| [Dog Biomedical Variant Database](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7315552/) | Annotated variants from 582 dogs and 8 wolves | Publication links the catalogue and methods. |
| [OMIA](https://omia.org/home/) | Curated inherited traits/disorders and causal variants | Publicly searchable; check reuse terms for bulk extraction. |
| [NHGRI Dog Genome Project](https://research.nhgri.nih.gov/dog_genome/) | Legacy breed, SNP, phenotype, and sequence releases | Valuable historical cohorts; liftover may be required. |

Commercial test-company reference panels are generally not public. Do not upload identifiable
owner/pet data without consent and an appropriate governance plan.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
canine-dsp demo --out results/demo
pytest
```

Analyze a FASTA region (the first record) and, optionally, a VCF on the same assembly:

```bash
canine-dsp analyze --fasta data/raw/region.fa --vcf data/raw/region.vcf \
  --window 1000 --out results/region
```

The command writes `summary.json`, numeric CSV tracks, and PNG plots. Large inputs remain ignored.
For a whole genome, split work by chromosome/contig and compare only like-for-like windows.

## Canine oncology: therapeutic combination discovery (`canine_onc`)

A sibling package to `canine_dsp` implementing the mission's combination-
discovery platform. It generates **unvalidated research hypotheses** for canine
cancer therapeutic combinations — not clinical recommendations. Phase 1 targets
canine lymphoma (rationale in [`reports/001_phase0_epidemiology.md`](reports/001_phase0_epidemiology.md)).

What it does:

- **Synergy metrics** (`canine_onc.synergy`): Bliss, HSA, Loewe, Chou–Talalay CI,
  and ZIP, with median-effect Hill fitting. Their differing null models are
  explicit and tested (a self-combination is Loewe-additive but Bliss-apparent-
  synergistic — the textbook discriminator).
- **Combination engine** (`canine_onc.combination`): ranks pairwise combinations
  on five **non-collapsed** objectives (mechanistic complementarity, pathway
  coverage, canine-evidence quality, overlapping toxicity, uncertainty) by
  Pareto dominance (`canine_onc.pareto`), and flags pairs that merely reproduce
  a known protocol (e.g. CHOP) vs novel hypotheses.
- **Network propagation** (`canine_onc.propagation`): RWR + Laplacian heat
  diffusion for complementary-pathway reasoning.
- **Orthology** (`canine_onc.orthology`): canine↔human mapping that never
  silently substitutes human data for missing canine measurements.
- **Versioned catalogs**: [`DATA_CATALOG.json`](DATA_CATALOG.json) (real
  accessions, access tiers, licenses) and [`THERAPY_CATALOG.json`](THERAPY_CATALOG.json)
  (real ChEMBL IDs, mechanisms, toxicity), with validators that refuse to label
  controlled data as open.

- **Cancer registry** (`canine_onc.cancers`, [`CANCER_CATALOG.json`](CANCER_CATALOG.json)):
  22 curated **common and uncommon** canine cancers (lymphoma, mast cell tumour,
  hemangiosarcoma, osteosarcoma, mammary, melanoma, soft-tissue sarcoma,
  urothelial carcinoma — plus histiocytic sarcoma, multiple myeloma, leukemia,
  anal-sac adenocarcinoma, insulinoma, thyroid carcinoma, CTVT, nasal/pulmonary/
  hepatocellular/GI carcinomas, pheochromocytoma, CNS tumours, oral SCC). Each
  carries subtypes, recurrent drivers with per-fact provenance (PMIDs where
  experimental), standard of care, and candidate therapies. Canine-specific
  drivers are captured faithfully (e.g. urothelial **BRAF V595E**, histiocytic
  **PTPN11**, CTVT **LINE-1/MYC**, and the *rarity* of BRAF in canine melanoma).
- **Escape-closure** (`canine_onc.escape`, [`docs/ESCAPE_METHODOLOGY.md`](docs/ESCAPE_METHODOLOGY.md)):
  turns "does this program achieve durable response?" into a **decidable boolean
  conjunction** over a complete, externally-audited escape universe — *never
  odds*. Evidence is graded to a "real data OR rigorous model" bar; a route
  cannot be graded CLOSED on sub-bar evidence (it raises). An independent audit
  rebuilds the universe from an EXTERNAL taxonomy (Hanahan-2022 hallmarks +
  Holohan-2013/Vasan-2019 resistance axes), and a methodological self-audit holds
  the platform's own spurious-success hatches to the same standard. Worked across
  the **entire `CANCER_CATALOG` (22/22 cancers)** via `canine_onc.escape.registry`
  — ten in dedicated modules (spanning both tiers, including a **positive
  control**) and the twelve uncommon cancers in `uncommon_escapes.py`, every one
  honestly OPEN and complete against the named taxonomy, with closures either
  PMID-verified or labelled consensus (never fabricated). The six
  systemically-aggressive **common** cancers are all honestly **OPEN** and
  PMID-grounded: **lymphoma** (CNS sanctuary open at every grade, persister
  unclosed), **mast cell tumour** (canine-registered KIT inhibitors give only a
  MEASURED *partial, transient* closure), **urothelial carcinoma** (signature BRAF
  V595E driver OPEN for want of an obtainable canine inhibitor), **osteosarcoma**
  (carboplatin delays but the pulmonary micrometastatic reservoir is OPEN), **oral
  melanoma** (the Oncept vaccine's immune route is PARTIAL and *contested*, not
  promoted to closed), and **hemangiosarcoma** (doxorubicin only modestly
  life-extending; early metastasis OPEN). The two surgical **common** cancers —
  **mammary carcinoma** and **soft-tissue sarcoma** — are OPEN with a single
  consensus-grounded local-control PARTIAL (surgery ± radiotherapy controls the
  local disease; systemic/high-grade metastasis stays open). **Histiocytic
  sarcoma**, the escape-method-reference cancer, is OPEN with lomustine the only
  MEASURED partial. And **CTVT is the positive control**: because vincristine
  cures it (complete remission in ~100% of immunocompetent dogs, PMID 19109042),
  the method **closes 7/10 routes on MEASURED remission data** — the verdict stays
  honestly OPEN on three documented rare-failure routes, but the 7/10 vs 0–1/10
  closure gap proves the method is *not* rigged to always return OPEN; it closes
  routes when the measured biology supports it. The twelve **uncommon** cancers
  (multiple myeloma, leukaemia, AGASACA, insulinoma, thyroid, nasal, pulmonary,
  hepatocellular, gastric/intestinal, pheochromocytoma, CNS, oral SCC) complete
  the catalogue, all OPEN, with PMID-verified MEASURED closures for myeloma, nasal
  carcinoma and hepatocellular carcinoma (where liver lobectomy *closes* the local
  route — a surgical near-cure) and consensus-graded local-control partials for the
  rest. A durable **systemic** response is **not established** in any disease target
  (every non-CTVT verdict is OPEN) — the honest negative result, with the open
  routes as the testable next targets.
  Method ported and credited from the repository's durable-response branches; see
  [`docs/CANINE_ONC_ESCAPE_STATUS.md`](docs/CANINE_ONC_ESCAPE_STATUS.md).

```bash
pip install -e '.[dev]'            # or: pip install numpy scipy scikit-learn pytest
canine-onc catalog                 # validate DATA + THERAPY catalogs
canine-onc cancers                 # list common+uncommon cancers; therapy-coverage audit
canine-onc synergy-demo            # synthetic synergy-metric recovery
canine-onc combos --top 15         # Pareto-rank lymphoma combinations
canine-onc escape --cancer all     # escape-closure conjunction (never odds) for every worked cancer
PYTHONPATH=src python3 scripts/run_phase1_lymphoma.py   # reproducible experiments → results/
```

Program governance: [`RESEARCH_STATUS.json`](RESEARCH_STATUS.json),
[`ROADMAP.md`](ROADMAP.md), [`BENCHMARKS.md`](BENCHMARKS.md),
[`VALIDATION.md`](VALIDATION.md), [`LIMITATIONS.md`](LIMITATIONS.md),
[`ARCHITECTURE.md`](ARCHITECTURE.md), [`AGENTS.md`](AGENTS.md).

## Nonlinear Volterra modeling

Fit a basis-reduced causal spatial Volterra model to a CSV of aligned genomic windows. The example
below models variant counts, uses callable bases as a Poisson exposure, and holds out each chromosome
in turn. Rows belonging to a chromosome must be contiguous and in genomic order.

```bash
canine-dsp volterra-fit --table data/processed/genome_tracks.csv \
  --inputs gc_fraction repeat_fraction gene_density conservation mappability \
  --target variant_count --exposure callable_bases --group chromosome \
  --memory 11 --basis 4 --order 2 --family poisson --alpha 0.01 \
  --out results/volterra
```

Run a complete synthetic example with a known GC-by-repeat interaction:

```bash
canine-dsp volterra-demo --out results/volterra-demo
```

The reduced model filters each input with a low-frequency orthonormal DCT lag basis and builds all
unique quadratic products of the filtered channels. Outputs include held-out chromosome metrics,
predictions, standardized-back-transformed coefficients, reconstructed first- and second-order
kernels, and a kernel plot. The Poisson model uses exposure weighting; the Gaussian option uses an
elastic-net penalty and is appropriate for transformed continuous targets.

Treat the operator as a spatial association model. It does not by itself identify temporal dynamics
or prove that mutation, selection, or another biological mechanism caused a learned interaction.

## Evolutionary vaccine inverse problem

The project also contains a hybrid tumor-evolution and immune-response model. Clone states undergo
density-dependent growth, immune killing, and mutation/phenotypic transition. Multichannel vaccine
histories drive antigen-specific immunity through first- and second-order Volterra kernels. A robust
inverse solver chooses bounded doses at fixed administration times against an ensemble of uncertain
models.

```bash
canine-dsp inverse-demo --scenarios 8 --out results/inverse-demo
```

The demonstration is deliberately labeled synthetic and uncalibrated. It produces the optimized
schedule, immune response, all uncertainty-scenario trajectories, an objective comparison, and a
plot. See `docs/HYBRID_VACCINE_MODEL.md` for assumptions and translational requirements.

### Combination immunotherapy inverse problem

The combination workflow treats vaccine, checkpoint blockade, and radiation as bounded inputs to a
three-output Volterra operator: cytotoxic activity, immune exhaustion, and inflammation. Its
second-order vaccine × checkpoint kernel is exported as a timing-synergy surface. Sensitive and
weakly immune-visible tumor states are propagated through an uncertainty ensemble, and the inverse
solver penalizes terminal burden, escape composition, inflammation-bound violations, and dose.

```bash
canine-dsp immunotherapy-demo --scenarios 12 --out results/immunotherapy-demo
```

Outputs include CSVs, a clinical dashboard, machine-readable summary, and a plain-language
`clinical_interpretation.md`. The bundled parameters are synthetic: normalized doses are not drug
doses, tumor state is not RECIST response, and inflammation is not an adverse-event probability.
The workflow becomes evaluative only after its kernels and clinical mappings are fitted and locked
using longitudinal combination-therapy data, then tested on untouched patients and external cohorts.

The stochastic extension adds patient random effects, uncertain kernel gains, correlated immune
process variation, birth/death/escape events, modality-specific observations, bootstrap particle
filtering, and tail-risk-aware inverse control:

```bash
canine-dsp stochastic-immunotherapy-demo \
  --draws 256 --particles 384 --maxiter 24 \
  --out results/stochastic-immunotherapy-demo
```

It reports conditional probabilities of modeled response, escape dominance, and inflammation-bound
crossing; terminal-burden uncertainty and CVaR; filtered state intervals; simulated assay data; and a
six-panel clinical dashboard. See `docs/STOCHASTIC_IMMUNOTHERAPY_MODEL.md` for the statistical
assumptions, identifiability limits, validation sequence, and clinical guardrails.

### Locked treatment-policy comparison

The policy benchmark adds reduced plasma/tumor PK, target engagement, protocol and exposure bounds,
a first-order PK/PD virtual-population optimizer, a fixed-protocol proxy, and a QSP–Volterra
candidate. Locked policies are evaluated on untouched PK, tumor, escape, and interaction shifts with
prespecified benefit, safety, evolutionary-risk, feasibility, and replication gates.

```bash
canine-dsp immunotherapy-policy-benchmark \
  --draws 96 --scenarios 12 --maxiter 18 \
  --out results/immunotherapy-policy-benchmark
```

The output distinguishes `IN_SILICO_ADVANTAGE` from clinical superiority and fails closed when any
gate is missed. The built-in comparator is a research proxy—not a disease-specific standard of care.
See `docs/POLICY_SUPERIORITY_BENCHMARK.md` for the locked estimand, claim limits, and evidence ladder.

For a target-trial-aligned logged longitudinal dataset with externally cross-fitted behavior-policy
and value-model nuisance estimates, run:

```bash
canine-dsp evaluate-logged-policy --table logged_decisions.csv --cross-fitted \
  --out results/logged-policy-evaluation
```

This triangulates importance-weighted and sequential doubly robust estimates and returns
`NOT_EVALUABLE_*` when overlap, effective sample size, weights, cross-fitting, or estimator agreement
is inadequate. Even a passing result is labeled a retrospective causal estimate, not clinical
superiority.

### Disease-specific melanoma benchmark

The first disease-specific target is macroscopic resectable stage III melanoma treated with
neoadjuvant ipilimumab plus nivolumab before week-six surgery. It was selected because two distinct
checkpoint inputs, serial immune sampling, randomized dose/timing variation, an early pathology
endpoint, and a phase-3 care benchmark all exist in the same biological setting.

The model combines Hammerstein antibody exposure/occupancy, bilinear progenitor-exhausted-to-
effector T-cell dynamics, a bounded low-rank second-order Volterra interaction, stochastic tumor
birth/death and immune-escape events, and constrained risk-aware search. It is tested against
published GSE272993 immune-wave directions, leave-one-arm-out OpACIN-neo response/toxicity, and the
NADINA regimen and outcomes.

```bash
python scripts/fetch_public_data.py gse272993_metadata
canine-dsp melanoma-neoadjuvant-benchmark \
  --anchors data/clinical/melanoma_clinical_anchors.csv \
  --draws 192 --candidates 96 \
  --out results/melanoma-neoadjuvant-benchmark
```

Outputs include real-arm held-out predictions, method ablations, directional GSE checks, paired
virtual-population draws, candidate and NADINA schedules, a clinical dashboard, and a plain-language
interpretation. A candidate is always labeled a research hypothesis. Aggregate public data cannot
show that its timing is clinically superior; that requires patient-level calibration followed by a
prospective randomized comparison. See `docs/MELANOMA_DSP_BENCHMARK.md` and
`docs/MELANOMA_DATA.md`.

### Comparative osteosarcoma RNA-vaccine design

The next disease program targets canine appendicular osteosarcoma after surgery, when occult
pulmonary disease may remain. It combines a species-aware explicit-duration hidden semi-Markov
model with bounded low-rank second-order Volterra terms in the state-transition logits. A separate
robust inverse-design layer selects multivalent DLA/HLA cargo under clonality, presentation,
subclone-coverage, normal-proteome safety, escape, and manufacturing constraints.

Fetch the small real GSE76127 canine tumor/DFI cohort and run the complete benchmark:

```bash
python scripts/fetch_public_data.py gse76127
canine-dsp osteosarcoma-rna-design \
  --gse76127-matrix data/raw/gse76127/GSE76127_series_matrix.txt.gz \
  --gse76127-supplements data/raw/gse76127/PMC4759767_SupplementaryFiles.zip \
  --out results/osteosarcoma-rna-design
```

The default candidate-antigen panel is deliberately synthetic and exercises the constraints and
visualizations. A real tumor-derived panel requires both a deidentified upstream candidate-feature
CSV (`--candidates`) and a schema-v1 patient/cohort constraint manifest (`--design-spec`) containing
the actual DLA and clone labels. The benchmark never substitutes its demo labels, and it still does
not construct a manufacturing-ready nucleotide sequence or a patient treatment plan.

Outputs include cargo and schedule rankings, exact fixed-prior state probabilities, schedule
evidence flags, scenario-long escape stress tests with near-equivalence labels, state-conditioned
Volterra memory plots, model ablations, a real held-out-dog static prognostic sensitivity analysis,
separate dog/human clinical comparators, an identifiability audit, an atomically published
checksum/size manifest, a prospective validation protocol, and a plain-language clinical
interpretation. The clinical-superiority gate always fails closed because no completed randomized
osteosarcoma RNA-vaccine dataset currently identifies the policy effect. See
`docs/OSTEOSARCOMA_RNA_DESIGN.md` and
`docs/OSTEOSARCOMA_DATA.md`.

## Real RNA data

Fetch and prepare the small public canine tachypacing time course:

```bash
python scripts/fetch_public_data.py gse9794
canine-dsp prepare-gse9794 \
  --matrix data/raw/gse9794/GSE9794_series_matrix.txt.gz \
  --out data/processed/gse9794
```

This collapses 45 technical profiles into 15 biological samples at five measured time points and
exports sample-level expression components plus probe loadings. It is a real-data adapter and a
low-resolution methods dataset, not enough by itself to calibrate a vaccine-control policy.

Prepare the public Dog10K whole-blood aging matrix in the same module-oriented format:

```bash
python scripts/fetch_public_data.py dog10k_aging
canine-dsp prepare-dog10k-aging \
  --expression data/raw/dog10k_aging/dog_expression_cpm.txt \
  --information data/raw/dog10k_aging/dog_information.txt \
  --out data/processed/dog10k-aging
```

`data/sources.csv` registers open canine and human datasets, including Dog10K aging RNA, canine
osteosarcoma PBMC scRNA-seq, human pancreatic mRNA-vaccine scRNA/TCR data, human vaccine plus
pembrolizumab scRNA-seq, longitudinal melanoma checkpoint scRNA/TCR/ADT, and a controlled-access
longitudinal melanoma vaccine study.

### Real prime–boost Volterra evaluation

GSE190001 contains dense daily RNA-seq after prime and booster mRNA vaccination. The evaluation uses
curated interferon, inflammation, and plasmablast modules; leave-one-subject-out prediction; linear,
quadratic, and immune-state-aware models; published peak-timing checks; residual analysis; and
sampling-schedule ablation.

```bash
python scripts/fetch_public_data.py gse190001
canine-dsp evaluate-gse190001 \
  --prime data/raw/gse190001/GSE190001_COVAX_raw_count_PRIME.txt.gz \
  --boost data/raw/gse190001/GSE190001_COVAX_raw_count_BOOST.txt.gz \
  --soft data/raw/gse190001/GSE190001_family.soft.gz \
  --out results/gse190001
```

Reusable visual functions export observed-versus-held-out trajectories, model comparison, residual
heatmap, and sampling-ablation plots. Fixed-dose data can validate response prediction and expose
model gaps, but cannot validate an optimized alternative dosing schedule outside observed support.

The expanded benchmark adds nested subject-aware regularization, observed pre-boost latent-state
interactions, separate prime/boost regimes, and hierarchical third-order challengers. Replicate the
comparison on the independent two-dose M72/AS01 study:

```bash
python scripts/fetch_public_data.py gse102459
canine-dsp evaluate-gse102459 \
  --matrix data/raw/gse102459/GSE102459_series_matrix.txt.gz \
  --out results/gse102459
```

A tiny GRU can also learn only the cross-fitted second-order Volterra residual. It is trained with
complete subject holdouts, masked irregular sequences, three random seeds, weight decay, and shared
multi-module outputs. Reports include its parameter count, seed variability, and performance on both
GSE190001 and the external GSE102459 study. The inverse controller continues to use the interpretable
model until a neural residual demonstrates stable external improvement.

## Research path

1. Pin an assembly and record accessions/checksums in `data/README.md`.
2. Start with matched regions, then build chromosome-level GC and variant-density tracks.
3. Test peaks against GC-, length-, and mappability-matched null sequences.
4. Use breed-aware train/test splits and permutation tests; never split related animals randomly.
5. Validate candidates against annotations and an independent cohort.

## Layout

`src/canine_dsp/` contains signal encoding, spectral estimators, wavelets, I/O, and the CLI.
`tests/` contains deterministic unit tests. `data/` stores only provenance documentation in Git.
