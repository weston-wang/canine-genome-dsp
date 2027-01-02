# Milestone 001 — Phase 0: Epidemiology, data discovery, and starting-cancer selection

Status: **completed** · Date: 2026-12-15 · Reference species: dog (*Canis lupus familiaris*)

This report justifies the choice of **canine lymphoma** as the Phase-1 reference
cancer and records the data landscape that constrains it. It is a decision
record, not a review article; claims are at the level needed to rank cancers for
a computational discovery program, with sources named where load-bearing.

## 1. Ranking criteria

Per the mission, cancers were scored on six axes (not collapsed to one number):
incidence/prevalence, mortality contribution, treatment limitations, unmet need,
**molecular-dataset availability/quality**, and potential for meaningful
therapeutic improvement. For a *computational* program the fifth axis is a hard
gate: a high-need cancer with no public molecular data cannot anchor Phase 1.

## 2. Qualitative ranking of major canine cancers

| Cancer | Burden | Treatment gap | Public molecular data | Suitability as Phase-1 anchor |
|---|---|---|---|---|
| **Lymphoma** | Very high (most common hematopoietic malignancy) | CHOP effective but ~not curative; relapse w/ MDR | **Best** (exome drivers + multiple recent GEO transcriptomes) | **Chosen** |
| Mast cell tumour | Very high (most common cutaneous) | KIT-targeted (toceranib) helps subset | Moderate (KIT focus) | Strong second |
| Hemangiosarcoma | High mortality, rapid | Dismal outcomes; large unmet need | Moderate/improving | High-value, data-limited |
| Osteosarcoma | High (large breeds) | Amputation+carboplatin plateau | Good (COTC/ICDC, GEO) | Already scaffolded in `canine_dsp` |
| Melanoma (oral) | Moderate | Vaccine exists; variable | Moderate | Already scaffolded in `canine_dsp` |
| Mammary carcinoma | High (intact females) | Surgery-centric | Moderate | Later phase |
| Soft-tissue sarcoma | Moderate | Local control–centric | Sparse | Later phase |
| Urothelial carcinoma | Moderate | BRAF V595E; limited options | Improving | Later phase |

Ordering is evidence-weighted, not a fixed list. Osteosarcoma and melanoma are
*not* re-started here because prior work in this repo (`canine_dsp`) already
built cancer-specific infrastructure for them; Phase 1 targets the gap.

## 3. Why lymphoma anchors Phase 1

1. **Burden.** Canine lymphoma is the most common canine hematopoietic
   malignancy and a leading cause of cancer referral.
2. **A defined, improvable standard.** CHOP-based protocols give high response
   rates but median survival on the order of ~1 year in B-cell disease and are
   rarely curative; relapse with multidrug resistance is the norm. This is
   exactly the regime where *combination* optimisation is meaningful.
3. **Best molecular characterisation.** Recurrent somatic drivers are published
   at exome scale (Elvers et al. 2015, Genome Research, PMID 26377837: TRAF3,
   POT1, FBXW7, TP53, PTEN, SETD2, breed-dependent), and canine DLBCL shows
   constitutive NF-κB activation resembling human ABC-DLBCL (Richards et al.
   2013, Cancer Research, PMID 23783577). Multiple canine lymphoma
   transcriptomes are public and current (verified available on 2026-12-15):
   GSE314293, GSE287971, GSE302459, GSE343503, GSE285369.
4. **Subtype structure to respect.** B-cell (~60–70%) vs T-cell (~30–40%);
   DLBCL dominates; T-zone lymphoma is indolent and must not be modelled as
   aggressive disease. The platform encodes these subtypes explicitly
   (`canine_onc.lymphoma.SUBTYPES`).

## 4. Data landscape and its hard limits (gating Phase 2+)

* **Driver mutations:** available at the *aggregate* level (Elvers supplementary
  tables); raw reads may be controlled. Usable as a curated knowledge layer, not
  as a per-patient training matrix.
* **Transcriptomes:** several open GEO series exist but are heterogeneous
  (model systems, PBMC vs tumour, single-cell vs bulk) and small-n.
* **The decisive gap:** there is essentially **no public, dose-resolved canine
  lymphoma drug-combination response dataset** at useful scale. This is why
  Phase-3 synergy *benchmarking* against measured canine response is blocked and
  all combination rankings are labelled unvalidated (see VALIDATION.md). Human
  combination resources (DrugComb, NCI-ALMANAC, GDSC) exist for transfer, but
  the mission forbids claiming canine translation from human benchmarks alone.

## 5. Architecture decision

A new package `canine_onc` hosts the combination-discovery platform
(species-agnostic math + canine knowledge), sibling to the existing `canine_dsp`
(genomic signal processing). Catalogs (`DATA_CATALOG.json`,
`THERAPY_CATALOG.json`) are versioned JSON at the repo root. See ARCHITECTURE.md.

## 6. Acceptance criteria (met)

- [x] Multi-axis epidemiological ranking documented.
- [x] Starting cancer selected **from evidence** (lymphoma) with the data gate explicit.
- [x] Public data resources catalogued with honest access tiers (`DATA_CATALOG.json`).
- [x] Architecture recorded (`ARCHITECTURE.md`).

## 7. References

- Elvers I, et al. *Exome sequencing of lymphomas from three dog breeds reveals somatic mutation patterns reflecting genetic background.* Genome Research, 2015. PMID 26377837.
- Richards KL, et al. *Gene profiling of canine B-cell lymphoma reveals germinal center and post–germinal center subtypes with different survival times; NF-κB activation.* Cancer Research, 2013. PMID 23783577.
- Thamm DH, et al. *Rabacfosadine for relapsed canine B-cell lymphoma.* 2017. PMID 28370378.
- GEO accessions verified via NCBI E-utilities, 2026-12-15.
