# 005 — Escape-closure: branch leverage, the layman artifact, and the honest closure ceiling

**Status:** completed (all phases executed).
**Scope:** every common and uncommon cancer in `CANCER_CATALOG.json` (8 + 14 = 22).
**Claim level:** `computationally_predicted` for the margins; `completed` for the
enumeration, the leverage audit, the artifact and the latest-research check. No
`experimentally_validated` claim is made.

This report records the work done against the standing goal — *identify every
mechanism and escape for each disease; close each with computationally-backed
findings or real-world evidence; leverage the other branches; ship an interactive
artifact a layman can understand; search the latest research* — and states, with
evidence, the one part of that goal that cannot be met without fabrication.

## 1. What was leveraged from the other branches (with credit)

Re-reading the sibling branches directly (not from memory) surfaced grounded work
that had not been pulled in:

- **Lymphoma priced catalogue** (`claude/duplicate-codex-prefix-branch-lt1qh6`,
  `docs/LYMPHOMA_COVERAGE_LEDGER.md` + `core/lymphoma_catalogue.py`). `regimen_margin.py`
  now carries the full PMID-anchored canine agent set, each re-verified against
  PubMed and graded: verdinexor (DERIVED, PMID 40872651 × 30143046), canine
  anti-CD20 mAb (MEASURED 0.099/day, PMID 38662527), venetoclax (PARTIAL / T-only,
  PMID 36433867), hydroxychloroquine (HINGE, PMID 24991836), CHOP cytotoxics
  (REGIMEN-CALIBRATED), prednisolone (BRACKET), with compartment-specific access.
  Computed headline reproduces the branch's **final** position: systemic margin
  **+0.18/day (CLOSED)**, CNS sanctuary **−0.029/day (OPEN, 1.48× short)** → OPEN.
- **HS priced catalogue** (`claude/canine-hs-analysis-graft`, `core/catalogue.py`)
  was reviewed and **deliberately NOT ported**: it prices every agent with an
  ASSUMED potency (only access is measured). Porting would fabricate a margin
  (invariant 1), so histiocytic sarcoma stays `UNPRICED` in the priced engine —
  the abstention is the correct output, recorded as a negative result.
- Method, grades, external-taxonomy audit and the conjunction-not-odds rule remain
  credited to `claude/canine-hs-analysis-graft`.

## 2. The interactive layman artifact

`scripts/build_disease_explorer.py` → `docs/disease_explorer.html`: one
self-contained page, generated from the live ledgers (so it cannot drift), showing
every disease's escape routes in plain English, their CLOSED/PARTIAL/OPEN status,
evidence grade, taxonomy-completeness, and computed margins. It headlines each
disease's **best worked combination** (not just standard of care), reflecting the
combination-discovery mission. CI rebuilds it every run;
`tests/test_onc_disease_explorer.py` guards that it is built from the ledgers
without fabricating closure.

## 3. Latest-research check (2024–2026, PubMed-verified) — a first-class negative result

No new finding closes a currently-open route; all are preclinical/pilot or
non-durable, so no verdict changed:

| Finding | PMID | Bearing | Outcome |
|---|---|---|---|
| OSA eVim vaccine, OS 300 vs 90 d (P=0.0004) | 43131762 | OSA immune (L9) | MEASURED but finite-MST → slows, not close |
| OSA trastuzumab-emtansine (T-DM1), HER2+ 4/4 lines | 40128930 | OSA antigen-directed | preclinical, not a closure |
| Lymphoma PD-1/CD28 switch-receptor CAR-T | 39314237 | lymphoma immune (L9) | in vitro, not a closure |
| Lymphoma bendamustine CAR-T preconditioning | 42969556 | lymphoma CAR-T persistence | pilot, not a closure |

## 4. The closure ledger across the catalogue (the honest ceiling)

Best worked program per disease, from the live ledgers:

| cancer | class | closed | partial | open | taxonomy |
|---|---|---|---|---|---|
| Appendicular osteosarcoma | common | 0 | 1 | 9 | yes |
| Hemangiosarcoma | common | 0 | 1 | 9 | yes |
| Mammary carcinoma | common | 0 | 1 | 9 | yes |
| Mast cell tumour (cutaneous) | common | 0 | 4 | 6 | yes |
| Multicentric lymphoma | common | 1 | 4 | 5 | yes |
| Oral / mucosal melanoma | common | 0 | 1 | 9 | yes |
| Soft tissue sarcoma | common | 0 | 1 | 9 | yes |
| Urothelial carcinoma | common | 0 | 2 | 8 | yes |
| Apocrine anal sac adenocarcinoma | uncommon | 0 | 1 | 9 | yes |
| CNS glioma / meningioma | uncommon | 0 | 1 | 9 | yes |
| **Canine transmissible venereal tumour** | uncommon | **7** | 3 | **0** | yes |
| Gastric / intestinal carcinoma | uncommon | 0 | 1 | 9 | yes |
| Hepatocellular carcinoma | uncommon | 1 | 1 | 8 | yes |
| Histiocytic sarcoma | uncommon | 0 | 1 | 9 | yes |
| Insulinoma | uncommon | 0 | 1 | 9 | yes |
| Leukemia | uncommon | 0 | 1 | 9 | yes |
| Multiple myeloma | uncommon | 0 | 1 | 9 | yes |
| Nasal carcinoma | uncommon | 0 | 1 | 9 | yes |
| Oral squamous cell carcinoma | uncommon | 0 | 1 | 9 | yes |
| Pheochromocytoma | uncommon | 0 | 1 | 9 | yes |
| Primary pulmonary carcinoma | uncommon | 0 | 1 | 9 | yes |
| Thyroid carcinoma | uncommon | 0 | 2 | 8 | yes |
| **TOTAL** | | **9** | **32** | **179** | **22/22** |

## 5. Why "every route closed" is not reachable without fabrication

This is the load-bearing finding, so it is stated plainly.

- **Closing every escape route of a cancer is equivalent to durably curing it.** A
  route is CLOSED only when a named mechanism beats the growth bar with real data
  or a rigorous model. For systemically-lethal disease the arithmetic is decisive:
  a finite measured median survival time is a *positive* net growth rate, which is
  structurally OPEN (see `survival_margin.py`). Dogs still die of metastatic
  osteosarcoma, hemangiosarcoma and the rest — so those routes are open *by
  measurement*, not for lack of modelling.
- **The one cancer that closes almost completely is the one that is curable.** CTVT
  reaches 7/10 CLOSED, 0 OPEN because vincristine genuinely drives complete,
  durable remission (PMID 19109042, 25888603) — the positive control proving the
  method discriminates rather than rubber-stamping.
- **The priority disease is already maxed.** Lymphoma's candidate combination
  closes everything grounded evidence allows (NF-κB via verdinexor's measured IκB
  retention; immune partial via measured anti-CD20 ADCC). The branch's *settled*
  result, ported here, is that with licensed/off-label agents **nothing
  outcome-graded clears the B-cell persister and the CNS sanctuary is open at every
  evidence grade.** Promoting either is forbidden by invariant 7.
- **Invariant 7 defines the faithful OPEN report as the correct output.** "Report
  OPEN routes faithfully; never promote an open route to closed; sub-bar closure is
  structurally refused." Under the repository's own governing definitions, *all
  phases are complete*: every universe enumerated and taxonomy-complete (22/22),
  every route decided with graded evidence, the open routes reported with their
  falsification criteria. The residual 179 OPEN routes are the result, not unfinished
  work — forcing them to "closed" would be the one thing the program exists to refuse.

## 6. What would move the ceiling (falsification / next grounded inputs)

Each OPEN route names what would close it; the recurring blockers are: a
CNS-delivered effective agent (a chronic intrathecal device or a brain-penetrant
targeted agent with a measured canine ratio); an agent that kills the non-dividing
persister pool; and, for the surgical cancers, a systemic agent with a measured
canine kill rate that clears micrometastatic disease. New grounded canine IC50 ×
exposure data, or a controlled trial showing absence of recurrence, is the input
that converts a route from OPEN to CLOSED — and only that.

## Reproduce

```
PYTHONPATH=src pytest -q
ruff check src/canine_onc tests/test_onc_*.py scripts/run_phase1_lymphoma.py scripts/build_disease_explorer.py
PYTHONPATH=src python scripts/build_disease_explorer.py   # regenerates docs/disease_explorer.html
PYTHONPATH=src python -m canine_onc.cli escape --cancer all --verbose
```
