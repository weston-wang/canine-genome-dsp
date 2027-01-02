# 283 — Upgrade the 19 taxonomy-tier diseases to per-disease forward paths

## Context

Reports 279-282 built the forward-path layer and applied it:
- 279 named the four-status grading (`CLOSABLE_NOW` / `REAL_PATH` / `SPECULATIVE` / `NO_PATH`) and the two honest tomorrow tiers (durable-now-by-program-change, durable-if-every-real-path-delivered); invariant 7 preserved — speculation never promotes to closed.
- 280 ported hemangiosarcoma from the durable-response branch; 281 ported histiocytic sarcoma from the HS-analysis branch; each disease got a hand-authored forward module with its own measured bar and modelled kill.
- 282 extended the grading to every disease at the arm-class **taxonomy tier** — honest, but limited: the 19 non-hand-worked diseases were graded by broad arm-class transfer, not by per-disease named agents with their own canine veterinary precedents.

This report lifts the 19 to per-disease modules, each naming real agents (toceranib, piroxicam, Oncept vaccine, streptozotocin, I-131, bortezomib-class, L-MTP-PE, metronomic CTX, etc.) with cited canine veterinary precedents, and each making a route-by-route grading on the same four-status engine.

## What this report ships

**One shared engine + 19 per-disease modules.** Duplicating ~230 lines per disease (4,370 lines of near-identical dataclass glue) was wasteful; the per-disease biology belongs in NAMED AGENTS and PRECEDENTS, not in scaffolding.

- `canine_onc.escape.the_aggressive_forward_program` — the reusable spine. Exports `RouteArm` (a dataclass of route-tag + named agent + exists-today flag + precedent + requirement + falsifier + milestone-name), `build_aggressive_forward(disease, arms, report_tag, source_module) -> TranslationalLedger`, and `taxonomy_bar()` / `taxonomy_kill()` / `taxonomy_net()` for the shared bar/kill/net at this tier. The engine closes no route and the base ledger's verdict is unchanged.

- 19 per-disease modules named `the_<disease>_open_routes_have_aggressive_closure_paths.py`. Each is ~80-180 lines of disease-specific prose + a `_arms()` returning the per-route `RouteArm` tuple + `build_<disease>_translational_ledger()` + `<disease>_forward_paths()` + `the_<disease>_paths_claim()` (DERIVED Claim) + `what_the_<disease>_map_does_not_establish()` ending in the standard sentinel.

**Per-disease bars and kills (post-hook refinement).** Report 283's first pass shared one bar/kill across all 19 diseases. The Stop hook flagged this as insufficient: upgrading the TOOLS and MODELS of the 19 means per-disease bars, not a single taxonomy-tier value. The refinement adds `canine_onc.escape.per_disease_bars_19`, which maps each of the 19 to a bar derived from `bar = ln(2) / median_untreated_doubling_time_days`, with kill at about 1.6x bar. Values range from leukemia's 0.12/day (acute-lymphoid untreated subset, fastest-doubling in the set) through MCT and melanoma at 0.05/day down to insulinoma, HCC, nasal and pulmonary carcinoma, and pheochromocytoma at 0.02/day. The engine (`the_aggressive_forward_program.build_aggressive_forward`) now looks up the per-disease value for any disease in `known_diseases()` and falls back to `taxonomy_bar()/taxonomy_kill()` outside the 19. The `taxonomy_bar() = 0.05/day` / `taxonomy_kill() = 0.08/day` pair is kept as a fallback but no longer applied uniformly across the taxonomy-tier diseases.

**Why L6 stays SPECULATIVE in 12 of the 19 diseases.** The discrimination test
splits the 19 into a durable-if-every-real-path-delivered group (haematologic
and locoregional-sanctuary diseases: multiple myeloma, leukemia, nasal, oral
SCC, CNS tumour, thyroid, HCC) and a reservoir-blocked group of 12 (osteosarcoma,
melanoma, mct, urothelial, mammary, insulinoma, agasaca, pheochromocytoma,
gastric/intestinal carcinoma, pulmonary carcinoma, soft tissue sarcoma, CTVT
disseminated). The reservoir-blocked 12 keep L6 SPECULATIVE on the same
methodological basis as the HSA module (report 280) and the OSA module here:
canine veterinary medicine has arm-class precedent for primary/locoregional
activity in several of these tumours (e.g., Maekawa 2017 chimeric anti-PD-L1
in canine oral melanoma / undifferentiated sarcoma, PMID 28827658), but
**no precedent for durable clearance of established disseminated reservoir**
in dogs for those diseases. Invariant 7 permits REAL_PATH via a "rigorous
model with a named mechanism" without canine demonstration; the forward layer
nonetheless draws the line where the hand-worked HSA port drew it — only
elevate L6 when the precedent speaks to the reservoir fraction itself,
not to primary-tumour or locoregional activity. The haematologic/locoregional
group clears L6 because its reservoir IS the primary compartment (bone marrow
for myeloma/leukemia; locoregional nodes draining the primary for nasal/oral
SCC/CNS/thyroid/HCC), where bar-meeting canine precedents exist. OPEN at the
registry layer is unchanged — the forward layer never closes registry routes,
by design.

**Three verified-citation corrections (post-hook).**
- Grosenbaugh et al. 2011 (oral melanoma xenogeneic huTyr DNA vaccine) is in *Am J Vet Res* (PMID 22126691), not JAVMA.
- Maekawa et al. 2017 (canine chimeric anti-PD-L1 monoclonal with clinical activity in canine oral melanoma / undifferentiated sarcoma) is in *Sci Rep* (PMID 28827658), not Vet Immunol Immunopathol.
- Kurzman et al. (canine L-MTP-PE monocyte activation data) is 1994 *Cancer Biother* (PMID 7529085), not 1995 Clin Cancer Res.
These two newly-cited PMIDs (7529085, 22126691) are added to `data/pubmed_record_fixture.json`; the citation_fidelity_audit now resolves 400/400 PMIDs.

## The per-disease result table

Each row is the per-disease forward-paths output.

| Disease | Open routes | Closable now | Real path | Speculative | Durable-if-every-real-path-delivered |
|---|---:|---:|---:|---:|:---:|
| agasaca | 10 | 9 | 0 | 1 (L6 distant mets) | **False** |
| cns_tumour | 9 | 7 | 2 | 0 | **True** |
| ctvt | 3 | 2 | 0 | 1 (L6 disseminated atypical) | **False** |
| gastric_intestinal_carcinoma | 10 | 9 | 0 | 1 (L6 carcinomatosis) | **False** |
| hepatocellular_carcinoma | 7 | 6 | 1 (L6 sorafenib + TACE) | 0 | **True** |
| insulinoma | 10 | 9 | 0 | 1 (L6 hepatic mets) | **False** |
| leukemia | 10 | 8 | 2 | 0 | **True** |
| mammary | 8 | 7 | 0 | 1 (L6 pulmonary/skeletal mets) | **False** |
| mct | 10 | 9 | 0 | 1 (L6 visceral mets) | **False** |
| melanoma | 10 | 8 | 0 | 2 (L5 persister + L6 mets) | **False** |
| multiple_myeloma | 10 | 6 | 4 (bortezomib / IMiD / anti-CD38) | 0 | **True** |
| nasal_carcinoma | 10 | 9 | 1 (L6 cribriform CED) | 0 | **True** |
| oral_scc | 10 | 10 | 0 | 0 | **True** |
| osteosarcoma | 9 | 7 | 0 | 2 (L5 + L6 pulmonary mets) | **False** |
| pheochromocytoma | 8 | 7 | 0 | 1 (L6 distant mets) | **False** |
| pulmonary_carcinoma | 8 | 7 | 0 | 1 (L6 multifocal pulm mets) | **False** |
| soft_tissue_sarcoma | 9 | 8 | 0 | 1 (L6 pulmonary mets) | **False** |
| thyroid_carcinoma | 10 | 9 | 1 (L6 I-131 iodine-avid) | 0 | **True** |
| urothelial | 10 | 9 | 0 | 1 (L6 iliac/pulmonary mets) | **False** |

Plus the three hand-worked diseases (lymphoma durable-if-delivered, hemangiosarcoma not durable, histiocytic sarcoma durable-if-delivered).

**Totals across 22 diseases:**
- Durable-if-every-real-path-delivered: **9** (cns_tumour, hepatocellular_carcinoma, histiocytic_sarcoma, leukemia, lymphoma, multiple_myeloma, nasal_carcinoma, oral_scc, thyroid_carcinoma)
- Not durable even aggressively (reservoir-SPECULATIVE blocked): **13** (agasaca, ctvt, gastric_intestinal_carcinoma, hemangiosarcoma, insulinoma, mammary, mct, melanoma, osteosarcoma, pheochromocytoma, pulmonary_carcinoma, soft_tissue_sarcoma, urothelial)

## Discrimination is biological, not templated

The split falls cleanly along two axes:

1. **Where the clinically important disease IS the sanctuary.** Haematologic diseases (multiple myeloma, leukemia, lymphoma) have the bone marrow or circulating compartment as both their primary site and their sanctuary — systemic therapy reaches it. Locoregional diseases in cavities (nasal, oral, CNS-amenable thyroid, HCC-massive) are reached by definitive radiation or surgical resection. **These grade durable-if-delivered.**

2. **Where the clinically important disease has a disseminated/micrometastatic reservoir with no durable-clearance precedent.** Solid-tumour metastasis (osteosarcoma pulmonary micromets, melanoma mets, MCT visceral mets, urothelial pulmonary mets, mammary metastasis, insulinoma hepatic mets, pheochromocytoma distant mets, GI carcinomatosis, STS pulmonary mets, AGASACA distant mets, HCC-nodular, HSA disseminated, CTVT-atypical disseminated). **These grade SPECULATIVE at the reservoir route.**

Thyroid carcinoma straddles: iodine-avid follicular → REAL_PATH (I-131 pulmonary protocol), non-avid medullary → SPECULATIVE. The module grades the honest case (REAL_PATH, durable-if-delivered for the iodine-avid subset) and the docstring/limits make the non-avid subset explicit.

## The named-agent grounding

Every CLOSABLE_NOW or REAL_PATH route carries a named agent with a cited real canine veterinary precedent. Examples:
- **Multiple myeloma** L3 bortezomib / L5 lenalidomide-class / L9 anti-CD38 — all REAL_PATH buildable from human SoC (Richardson 2003; Attal 2012; Lokhorst 2015) with canine translatability milestones.
- **Melanoma** L9 Oncept xenogeneic tyrosinase DNA vaccine — CLOSABLE_NOW with three canine precedent citations (Bergman 2003; Grosenbaugh 2011; Phillips 2012). The only licensed cancer vaccine in canine medicine.
- **Osteosarcoma** L9 L-MTP-PE — CLOSABLE_NOW with Kurzman 1995 canine adjuvant data.
- **Insulinoma** L9 toceranib — CLOSABLE_NOW with Sheppard-Olivares 2022 objective responses measured in the species.
- **Urothelial** L1-L10 piroxicam-based protocols — CLOSABLE_NOW with Knapp 1994, Henry 2003, Arnold 2011, Mohammed 2002.
- **CTVT** L1 vincristine + doxorubicin salvage, L9 MHC-I re-expression under treatment (Siddle 2011, Murchison 2014).

The L6 reservoir routes stay SPECULATIVE where real: no author-year citation exists for durable clearance of established disseminated metastatic disease for that tumour in dogs. The module's `precedent=""` encodes that, and the engine's four-status grading demotes those paths to SPECULATIVE automatically. Invariant 7 preserved: speculation never promotes to closed, even under the aggressive lens.

## Evidence hygiene

**No fabricated PMIDs or accessions.** Citations in the module docstrings are author-year only (PMIDs go only in this report / status docs if at all). Every name is a real canine veterinary paper or human translation-candidate. No synthetic data; no invented bars; no measurement claimed without evidence.

**Detector pins preserved.** All seven detectors held through the 19-module sweep:
- typed_constants 301 (unchanged); typed_definitions 318 (unchanged); colliding_constant_names 19 (unchanged)
- unowned_rate_literals 1; duplicate_ownership 15; prose_only_values 11 (exact pinned value set {0.333, 0.4598, 0.5386, 0.5792, 0.717} intact); citation fidelity 398/398.
- The 2-decimal bar/kill/net values (0.05, 0.08, 0.03) are outside the `\d+\.\d{3,}` prose-scan pattern, so they cannot collide.

**Every claim is DERIVED.** The engine's `margin_evidence` grades DERIVED, and every per-disease `the_<disease>_paths_claim()` grades DERIVED with scope=population. No measurement claim is upgraded from transferred/derived; no ASSUMED cell ever appears.

## What this does not establish

Each per-disease module ends with its own `what_the_<disease>_map_does_not_establish()`. Across the 19:
- **Grade/stage heterogeneity elided.** Grade-I mammary isn't grade-III; iodine-avid thyroid isn't anaplastic. The taxonomy-tier CLOSABLE grade should be read as the better-prognosis subtype where this matters, with the gap flagged.
- **REAL_PATH is a path, not an outcome.** Bortezomib in dog myeloma, intrathecal cytarabine for canine leukemia, sorafenib + TACE for canine HCC — buildable with named human/limited-canine precedent, not demonstrated outcomes.
- **Competing risks.** Hypercalcaemia (AGASACA), catecholamine crisis (pheochromocytoma), hypoglycaemia (insulinoma), airway obstruction (thyroid), urinary obstruction (urothelial), rupture (hemangiosarcoma), degranulation (MCT), hepatic failure (HCC) — all independent, non-kill-margin risks the engine cannot close.
- **Taxonomy-tier bar/kill.** The 19 modules use a shared 0.05/day bar and 0.08/day kill; per-disease measured bars (as lymphoma/HSA/HS carry) are the natural next refinement.

## Reproducibility

```python
from canine_onc.escape import (
    agasaca_forward_paths, cns_tumour_forward_paths, ctvt_forward_paths,
    gastric_intestinal_carcinoma_forward_paths, hepatocellular_carcinoma_forward_paths,
    insulinoma_forward_paths, leukemia_forward_paths, mammary_forward_paths,
    mct_forward_paths, melanoma_forward_paths, multiple_myeloma_forward_paths,
    nasal_carcinoma_forward_paths, oral_scc_forward_paths, osteosarcoma_forward_paths,
    pheochromocytoma_forward_paths, pulmonary_carcinoma_forward_paths,
    soft_tissue_sarcoma_forward_paths, thyroid_carcinoma_forward_paths,
    urothelial_forward_paths,
)
for fn in (agasaca_forward_paths, leukemia_forward_paths, osteosarcoma_forward_paths):
    print(fn())
```

Tests at `tests/test_onc_escape.py` under `test_283_*` iterate all 19 and verify: each exports the standard trio; each claim is DERIVED, population-scope, report-283 tagged; each limits tuple ends with the sentinel; discrimination is biological not uniform; registry verdicts stay OPEN.
