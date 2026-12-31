# Oral status — current answer, settled results, and the dated record

Branch-specific state for `project/oral`. Working agreements live in `CLAUDE.md`. This file exists so
the next thread does not re-derive or re-litigate what is already decided (`CLAUDE.md` rule 7). It is
append-only below the first block: later sections correct earlier ones, nothing is deleted, and the
**"Current answer"** block at the top is rewritten each time so the file never reads as its oldest
entry.

**Case under analysis** (rule 10): the malignant melanocytic tumour of the canine mouth and other
mucosal surfaces, in the dog, treated with curative intent, ten-year horizon, assuming early
detection, patient model a neutered dog. Evidence from another presentation (skin, digit or eye
primaries, the well-differentiated mucosal lesion, the human mucosal or cutaneous disease, cell
lines, mice) is indirect and is labelled as such wherever it is used.

**Naming.** The organ label "Oral" is used in the branch name, in document and tool names and on
anything published. The disease name is kept out of those. It appears in this repository only where
it cannot be avoided: the case statement above and the titles of cited papers.

---

## Current answer — read this first (2026-12-31, opening entry)

**Nothing is computed yet, so nothing is closed and nothing may be quoted as closed.** The branch was
opened on 2026-12-31. The literature pass, the site table and the escape enumeration are done and
committed; the kill, growth, harm and survival model, the closing search and the diagram do not exist
yet. Until this block is replaced, the honest answer to "is every escape closed at every site" on
this line is: **not assessed**. The enumeration is the candidate universe, recorded before the
closing work as rule 9 requires; it contains no verdict, and the ledger's 849 cells are all unmarked.

What is settled so far:

| item | state |
|---|---|
| Base branch | `project/spleen` at `b66d240` (see "Why this base" below) |
| Other lines' disease analyses | **removed from this branch** (see "What was removed" below); only machinery kept |
| Numbers inherited from another line | **none**, by rule; guarded by a test once the modules land |
| Pull request | **none, on purpose** (see below) |
| Literature languages searched | English, Japanese, Chinese, Korean, Italian, German, Spanish/Portuguese, French |
| Escape enumeration | **done**: 36 routes and 8 host death or serious-harm modes, each sourced |
| Site table | **done**: 47 rows, 36 occupied, one organ each |
| Ledger size | 849 (route, site) cells awaiting a computed verdict |
| Sources / graded inputs | 171 verified sources, 30 graded inputs |
| Computed verdict | does not exist yet |

### No pull request exists for this branch, and that is deliberate

The line branches (`project/histiocyte`, `project/lymph-node`, `project/spleen`, and the lines opened
on 2026-12-31) are kept as independent lines of work and are **not** merged into `main`. Pull requests
3, 4 and 5 were closed unmerged for exactly that reason, and the same decision stands for every line.
So the absence of a pull request for `project/oral` is the intended state, not an oversight. Do not
open one unless the owner of the repository asks for it.

### Why this base

`project/spleen` is the nearest line in shape: an operation-first disease in which a procedural risk
is paid on day zero and the whole survival curve has to be scored, not one endpoint. Reading the
branches did not argue for a different base, with three findings that the next thread should know:

1. **The spleen "machinery" is not an importable engine.** Every `hsa_*` module interleaves its
   functions with module-level constants for that disease. So this line re-implements the methods in
   its own `oral_*` modules and imports nothing from `hsa_*`, `histiocytic_*`, `mapk_*` or
   `melanoma_*`. That is what "inherit the machinery, never the numbers" has to mean in practice.
2. **The benchmark data on `main` are not a head start for this disease.** `docs/MELANOMA_DATA.md`,
   `docs/MELANOMA_DSP_BENCHMARK.md` and `data/clinical/melanoma_clinical_anchors.csv` describe the
   human skin disease at stages III and IV: another species and another subtype (sun-driven, many
   mutations, a different driver gene). Any figure taken from there is a ceiling in the flattering
   direction, never a rate for this tumour. None is used.
3. **The brain is a real site for this tumour.** It was found at necropsy in about a third of dogs
   whose brain was examined, so a sanctuary row is needed from the start.

### What was removed from this branch, and what was kept

Branching from `project/spleen` carried that line's whole disease analysis, and (because that branch
had itself been merged with the histiocyte work) a second line's as well. **Neither disease was ever
analysed on this branch.** The files were inherited by the branch operation and removed on the day the
branch was opened, before any modelling work landed on top of them. Nothing was analysed here and then
deleted, and no result was discarded: both analyses are live on their own branches, listed in
`CLAUDE.md` under "Where things live".

**Removed** — 154 files, the two other lines' disease-specific content:

| what | files |
|---|---|
| The spleen line's analysis | `src/canine_dsp/hsa_*.py` (49 modules) and `tests/test_hsa_*.py` (49 tests) |
| Its documents | `docs/SPLEEN_STATUS.md`, `docs/SPLEEN_DURABLE_RESPONSE.md`, `docs/platform_view/` |
| Its diagram | `tools/spleen_flow_page.py`, `tools/spleen_flow/` (4 assets), `tests/test_spleen_flow_page.py` |
| The histiocyte line's analysis | `histiocytic_origin.py`, `histiocytic_cli.py`, `mapk_resistance.py`, `mapk_scenarios.py`, `mapk_cli.py` |
| Arguments built on that engine | `antigen_convergence*.py`, `mutational_supply*.py`, `pharmacology*.py`, `single_patient*.py`, `endurance_answer_cli.py` |
| Its data | the `canine_histiocytic_sarcoma_cell_lines` row of `data/sources.csv` |
| Their prose | `README.md` sections "MAPK inhibitor resistance in histiocytic sarcoma" and "PI3K/mTOR-inhibitor resistance in canine hemangiosarcoma" (1,528 lines), replaced by a pointer |
| Their command-line wiring | the subcommands for all of the above in `src/canine_dsp/cli.py`, which was rebuilt from `main`'s copy plus the AlphaFold commands |

**Kept, because it is genuinely shared and carries no disease content** (checked, not assumed: none of
these imports any disease module, and none holds a disease constant):

- `alphafold.py`, `alphafold_cli.py` — AlphaFold DB client and confidence-track analysis.
- `uniprot.py` — gene symbol to accession resolution.
- `dla_binding.py` — canine MHC class I (DLA) peptide-binding prediction via IEDB. This line needs it:
  the vaccine question here turns on which antigens a dog's own MHC can present.
- `spectral.bicoherence()` — a generic third-order estimator added on the donor branch.
- `CLAUDE.md` — the working agreements, byte-identical on every branch by design.
- Everything already on `main`: the DSP engine, the two benchmarks, their tests and documents. These
  are not the donor's; they predate every line. **Caution for this line specifically:** `main`'s
  benchmark is named for *melanoma*, so its numbers are one import away from reading as this disease's
  own. They are the human skin disease at stages III-IV (see finding 2 above). The import guard
  fences them off along with the removed modules.

**What could not be kept as files, and is therefore being re-implemented:** the toxicity gate, the
net-survival gate, the chance-constrained optimiser, the site/mark machinery and the generated-diagram
harness. The instruction was to keep these, and the honest report is that they do not exist in a
portable form. Checked module by module rather than assumed:

- `hsa_toxicity.py` — `BUDGET = 0.33` and `phase_load()` are disease-neutral, but `LOADS`, `EFFECTS`,
  `PROGRAMMES` and the phase definitions are that disease's drug table, and the gate functions read
  them from module scope.
- `hsa_net_survival.py` — `DEATH_RISKS`, `DISEASE_BASELINE`, `COMPARATORS` and the published
  stratification are that disease's cohorts; `net_survival()` defaults to that line's programme.
- `hsa_optimize.py` — every coefficient is that disease's effect size, and its organ axes are
  marrow / inflammation / immune / bladder, which are not this disease's limiting organs (jaw bone is).
- `hsa_site_enumeration.py` — imports `hsa_deterministic_closure` and enumerates that disease's sites.

So the method is separable and the code is not. Keeping any of those files would leave another
disease's drug table and cohorts one import away from this line's model, which is the defect class
this project cares most about. They are carried as **method**, re-implemented in `oral_*` against this
disease's own sources, and the rule-3 inventory of each component as ported, adapted or skipped is
written as the modules land. Two arguments are worth re-deriving rather than re-importing, and are
recorded here so they are not lost with the files: that a vaccine covers resistance routes a drug does
not (`antigen_convergence`), and that a low point-mutation burden should make escape rarer
(`mutational_supply`). Both need this disease's own mutation data, which it has.

---

## Dated record

### 2026-12-31 — branch opened

Created from `project/spleen` at `b66d240`. First commit is this file. The record of what the
existing lines taught, which this line is built to carry from the first commit, is in `CLAUDE.md`
(failures 1 to 11, rules 1 to 15) and is not repeated here.

### 2026-12-31 — the escape enumeration and the site table

`oral_sources.py` (171 verified sources), `oral_evidence.py` (the graded-input layer),
`oral_sites.py` (47 rows) and `oral_escapes.py` (36 routes, 8 host harm modes) are in, with 41 tests
in `tests/test_oral_enumeration.py`. The report is generated from the package by
`tools/oral_enumeration_report.py`, so it cannot drift from the code.

**Three things the enumeration itself produced, which are results and not plumbing:**

1. **The ledger had no route against the natural killer cell at all** until the independent audit
   (rule 9) was run against the effector list rather than against the T-cell literature the immune
   side had been built from. The same pass added two more: the macrophage effector's burden limit,
   and the gap between a complete response and a cleared lesion. Three of fourteen killing
   mechanisms — natural killer, anti-angiogenic, metabolic — still have no route that defeats them
   OUTRIGHT, only routes that weaken them. That is a lead for the closing search, not a result.
2. **A second-hand table invited a wrong reading of the only randomised macrophage-activator trial
   in this disease.** The review's by-stage medians read as an overall benefit (disease-free 346 d
   against 174 d). The original report of those two trials, 98 dogs, randomised and double-blind,
   states that with all stages combined there was NO difference in disease-free or overall survival;
   the significant gain was within stage I, with none within stage II or stage III, and the second
   trial found no difference anywhere. The route is graded on the randomised comparison. Consequence:
   that effector may be credited only against a microscopic burden.
3. **A complete response is not a cleared lesion, and this disease has the randomised measurement
   that proves it.** 43 dogs randomised to radiotherapy with or without hyperthermia: complete
   response 76% against 21% (p = 0.001), one-year disease-free survival 23.8% against 7.7% (not
   significant), local failure 70% even in the better arm, no difference in distant metastasis. The
   closure model therefore asks whether a site CLEARS, never whether it responds.

**Corrections made against earlier working notes in this session**, recorded so they are not
re-introduced: the contralateral-dissemination figure (8 of 13) is for node-positive dogs with a
*lateralised* head malignancy of any type, not for this tumour alone (4 of 13 dogs of this line in
that series had all four lymph centres involved); the CSPG4-negative share now rests on the primary
immunohistochemistry series (28 of 65) rather than on a second-hand figure, and is labelled indirect
because that series' subsite mix is not stated in the abstract read; a claimed "6 of 73 local
recurrence after complete wide excision" could not be confirmed in the paper it was attributed to and
is not used anywhere.

### 2026-12-31 — the other lines' disease analyses stripped

154 files removed, listed in "What was removed" above. The remaining suite is green: 95 tests pass
(`PYTHONPATH=src python3 -m pytest tests/`, 47 s). `canine-dsp --help` was rebuilt from `main`'s
command set plus the two AlphaFold commands, so no removed module is reachable from the command line.
Dependencies this branch's suite needs, beyond numpy/scipy/pytest: scikit-learn, pandas, matplotlib,
PyWavelets, xlrd, torch (plain PyPI; `download.pytorch.org` is blocked from this container).
