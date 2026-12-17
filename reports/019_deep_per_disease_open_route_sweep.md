# 019 — Deep per-disease OPEN-route literature sweep (multi-angle, 2025–2026)

**Status:** completed. No closure status changed. Verdict across all 22 cancers
remains a faithful **OPEN conjunction**.

## Why this sweep

Report 013 gave each of the 22 diseases a single currency-check query. This
sweep goes deeper: it enumerates the OPEN routes *per disease*, then runs
multiple mechanism-specific queries against the routes that are open, and grades
every hit against the closure bar (invariant 7: a route is CLOSED only by a named
mechanism whose evidence is *real data OR a rigorous model*; detection,
description, and in-vitro candidates do not close). Negatives are recorded as
first-class outputs (AGENTS.md).

## The OPEN-route map (24 program-ledgers over 22 cancers)

L5 (persister/dormancy/MRD) and L10 (metabolic) are OPEN in nearly every
disease; L2/L6/L9 OPEN in many. A closure-grade finding on a *universal* route
would move several diseases at once, so the sweep weighted those.

| Route | OPEN in (count of program-ledgers) |
|---|---|
| L5 persister/dormancy | ~all (23/24) |
| L10 metabolic | ~all (23/24) |
| L9 immune | ~13 |
| L2 driver-target | ~12 |
| L6 sanctuary | ~11 |
| L4 apoptosis | ~9 |

(CTVT is the lone near-closed universe — 0 OPEN, 3 PARTIAL — and stays so.)

## Findings — all PubMed-verified, all graded sub-closure

According to PubMed:

1. **Canine-lymphoma MRD lead-time (L5).** Kang et al., *J Vet Sci* 2026
   ([DOI](https://doi.org/10.4142/jvs.25370), PMID 42847792): ASO-PCR/NGS detects
   molecular relapse **42–168 days before** clinical manifestation; CANDiD ctDNA
   liquid biopsy 54.7% sensitivity / 98.5% specificity (stage I only 16.1%).
   A companion review (Horodyska et al., *Int J Mol Sci* 2026,
   [DOI](https://doi.org/10.3390/ijms27188183), PMID 42794612) surveys ctDNA/CTC/EV
   MRD assays across canine OSA/HSA/lymphoma/mammary/melanoma. **Detection, not
   eradication** → L5 stays OPEN; the 42–168 d window now *bounds the
   falsification target* of `canine_onc.escape.persister` (eradication rate ≥ β+kp).

2. **Canine CAR-T preconditioning (lymphoma L9).** Lenz et al., *J Vet Intern Med*
   2026 ([DOI](https://doi.org/10.1093/jvimsj/aalag283), PMID 42969556):
   prospective pilot, 11 dogs with relapsed lymphoma; bendamustine up to 90 mg/m²
   well tolerated, peripheral lymphodepletion (880→310 cells/µL), IL-6 drop,
   short-term nodal response 8/11 — **as preconditioning for autologous CAR-T**.
   The paper states canine CAR-T expansion/persistence remains **limited** → L9
   stays OPEN; a real step on the rational immune-effector path, not a closure.

3. **Histiocytic-sarcoma PI3K arm (L2/L3) — a different combination.** Sakuma
   et al., *Vet Comp Oncol* 2026 ([DOI](https://doi.org/10.1111/vco.70077),
   PMID 42129963): HTS of 1,824 compounds across 10 canine HS lines; **duvelisib**
   (PI3Kγ) selective for the Akt-addicted "Group A" subgroup (median IC50 287 nM,
   Akt dephosphorylation, cell-cycle arrest), minimal normal-cell toxicity; no
   compound effective for "Group B." **In-vitro cell-line only** → L2 stays OPEN
   (adds a mechanistically-distinct candidate beyond the trametinib MEK probe);
   the Group-B insensitivity is an in-vitro L3 bypass signal.

4. **OSA glycolytic flux readout (L10).** Martin & Griffin, *Vet Radiol Ultrasound*
   2024 ([DOI](https://doi.org/10.1111/vru.13361), PMID 38655687): serial ¹⁸F-FDG
   PET/CT in canine appendicular OSA; total-lesion-glycolysis and metabolic-tumour-
   volume fell ~99.8% after SBRT+carboplatin. **Imaging/monitoring, not a
   metabolic-targeting therapy** → L10 stays OPEN; a measured flux readout that can
   calibrate `canine_onc.escape.metabolic_dependency`.

5. **Mammary metabolic vulnerabilities (L10).** Tamarindo et al., *Animals* 2023
   ([DOI](https://doi.org/10.3390/ani13172757), PMID 37685021): review cataloguing
   glutaminase/glycolytic-enzyme up-regulation and increased fatty-acid oxidation
   in canine mammary carcinoma. **Named candidate targets, no canine-tested
   inhibitor** → L10 stays OPEN.

### Discarded (verification caught it)

- **PMID 42320588 (vodobatinib).** A rat/human ADME study that merely uses
  MDCK-MDR1 (canine kidney) cells as a permeability assay — **not** a canine-
  oncology result. Encoding it would have been a misattribution (invariant 1).
  Pulling metadata before encoding is what caught this.

### Representative negatives (first-class)

`canine osteosarcoma dormancy` (0), `canine hemangiosarcoma dormancy metastasis`
(0), `canine mast cell tumor microenvironment resistance` (0): no new
closure-grade canine evidence for those OPEN routes.

## The key scientific finding

The 2026 canine literature on these OPEN routes is dominated by **detection and
monitoring** (MRD, ctDNA, elastography, FDG-PET), **descriptive** metabolic
profiling, and **in-vitro / early-phase** candidates. It is *not* producing
bar-meeting *eradication / durability* mechanisms. Every new datum graded below
closure. This is positive evidence on two points:

1. The OPEN verdict is **current, not stale** — the field is actively studied and
   still has not closed these routes.
2. It names precisely the category of evidence that is missing: **in-vivo canine
   durability** of persister-, metabolic-, and driver-directed combinations. That
   is the falsifiable next experiment for each open route, now bounded by measured
   quantities (e.g. the 42–168 d MRD window, the FDG-PET flux drop).

## Round 2 — the diseases not covered in round 1

Round 1 searched the high-OPEN-count common/haematologic cancers. Round 2 covered
the remainder (agasaca, CNS, gastric/intestinal, hepatocellular, insulinoma, nasal,
oral SCC, pheochromocytoma, pulmonary, STS, thyroid) and the cross-cutting L6
sanctuary / blood–brain-barrier axis. According to PubMed:

- **Pulmonary L2 — ENCODED (grounded-OPEN).** Sakthikumar et al., *Vet Comp Oncol*
  2026 ([DOI](https://doi.org/10.1111/vco.70063), PMID 41914575): RNA-seq of 36
  canine pulmonary adenocarcinomas found **recurrent SDC4::NRG1 fusions** (mutually
  exclusive with HER2 alterations, converging on HER2) and PTEN-axis disruptions —
  newly-named candidate drivers implicating HER2/TKI inhibition. Genomic target
  identification only → L2 upgraded from "no known target" to "named candidates,
  untested in vivo," still OPEN.
- **Nasal L9/L2 — already encoded** (confirms currency). The anti-PD-1 (MP-001) +
  toceranib n=1 complete response, 638 d (Hu et al. 2026, PMID 41772973) was already
  in the nasal docstring from the prior sweep; routes already correctly OPEN.
- **OSA L9 — note only.** Jegatheeson et al., *Cancer Metastasis Rev* 2026
  ([DOI](https://doi.org/10.1007/s10555-026-10400-8), PMID 43106274): comparative-
  oncology CAR-T *review*. OSA L9 already grounded (eVim, inhaled IL-15); no new
  closure.
- **DISCARDED on verification:** PMID 42096576 (Zhou et al., *Science* 2026,
  STING-agonist "CRYSTAL" nanoparticle) — dogs appear only as a pharmacology/safety
  species (STING activation without cytokine-release syndrome); antitumor efficacy
  was in mice/rabbits and the translational biopsy was human HNSCC. Not canine-tumor
  efficacy, so it does not count as canine oral-SCC L9 evidence.
- **Representative negatives:** `canine glioma temozolomide immunotherapy` (0),
  `canine thyroid carcinoma tyrosine kinase inhibitor` (0) — no new closure-grade
  evidence for those OPEN routes.

Round 2 reinforces the same finding: new canine driver biology (NRG1 fusions) and
new combination case reports (anti-PD-1 + toceranib) appear, but as **target
identification and anecdote**, never bar-meeting durability — so every route stays
OPEN, and two "canine" hits (vodobatinib, CRYSTAL) were correctly rejected as not
canine-oncology efficacy.

## Round 3 — route-specific cells (L9/L10/L6) across the uncommon diseases

A further ~11 mechanism-specific queries targeted the specific OPEN route-types the
prior rounds had not individually probed (immune L9, metabolic L10, sanctuary L6) in
hepatocellular, gastric/intestinal, insulinoma, pheochromocytoma, melanoma, multiple
myeloma, CNS/glioma, soft-tissue sarcoma and urothelial. **Result: almost entirely
negative** — 0 hits for insulinoma-everolimus, pheochromocytoma-toceranib/MIBG,
multiple-myeloma-daratumumab, glioma-convection-enhanced-delivery, cancer-lactate/MCT1,
STS-eribulin, and urothelial-metabolic. This is a strong first-class negative: for the
uncommon diseases' metabolic/immune/sanctuary routes there is no new closure- or
sub-closure-grade canine literature in 2022–2026.

One encodable find:

- **Hepatocellular L2/L9 — ENCODED (grounded-OPEN).** Dan et al., *Front Vet Sci*
  2026 ([DOI](https://doi.org/10.3389/fvets.2026.1942682), PMID 42904074): a single
  unresectable-HCC case combined genomics-guided **olaparib (PARP) + cytoreductive
  surgery + canine IL-15**, reaching 10-month stability with a serum-AFP drop, then
  recurrence on cIL-15 withdrawal (died 20 mo). A named, genomics-guided candidate
  *combination* for the HCC driver (L2) and immune (L9) routes; n=1 and non-durable →
  both stay OPEN.

- **DISCARDED on verification:** PMID 40165710 — a Roux-en-Y upper-GI/biliary
  *reconstruction* case series (obstruction palliation), not a cancer-therapy or
  escape-route result.

## Round 4 — L9 immune cells (CAR-T / vaccine era)

Targeted the L9 immune cells not yet probed (MCT, mammary, urothelial, glioma,
thyroid, leukemia, gastric, MM). Most hits overlapped already-encoded papers
(gilvetmab, Yoshimoto PD-1/CD28 CAR-T, the bortezomib MM case). Two new encodings:

- **Mammary L9 — ENCODED (grounded-OPEN).** Lee et al., *Vaccine* 2026
  ([DOI](https://doi.org/10.1016/j.vaccine.2026.129347), PMID 43019901): an **mRNA-LNP
  vaccine against mutation-derived canine BRCA2/p53** raised antigen-specific IFN-γ
  T-cell responses in beagles with acceptable safety, but "anticancer efficacy was not
  assessed" (healthy dogs). Named, efficacy-untested effector → L9 stays OPEN.
- **Leukemia L9 — ENCODED (grounded-OPEN).** Goodman et al., *Mol Ther* 2026
  ([DOI](https://doi.org/10.1016/j.ymthe.2025.12.010), PMID 41376156): first-in-canine
  anti-CD20 CAR-T (canine 4-1BB-CD3ζ) **induced CD20-negative outgrowth and did not
  persist or deplete B cells**; a human-BBζ design was superior via an FcεRγI/Syk-NF-κB
  axis (xenograft). Mechanistic progress on the persistence gap, not a durable response
  → L9 stays OPEN. (A measured negative, in the spirit of recording first-class
  negatives.)
- **DISCARDED:** PMID 42856641 (bioRxiv preprint) — canine sarcomatoid-UC data is a
  transcriptomic comparator only; anti-PD1 efficacy was murine.

## Verification

- Closure counts unchanged pre/post edit (lymphoma-CHOP 7 OPEN/2 PARTIAL/1 CLOSED;
  HS 9/1/0; OSA 5/5/0; mammary 4/6/0).
- `pytest tests/test_onc_escape.py` → 61 passed; full suite → 184 passed, 2 skipped.
- `ruff check src/canine_onc tests/test_onc_escape.py` → clean.
