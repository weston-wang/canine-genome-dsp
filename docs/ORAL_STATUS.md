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
opened on 2026-12-31. The literature pass is done; the escape enumeration and the site table are
being written into code with their sources; the kill, growth, harm and survival model, the closing
search and the diagram do not exist yet. Until this block is replaced, the honest answer to "is every
escape closed at every site" on this line is: **not assessed**.

What is settled so far:

| item | state |
|---|---|
| Base branch | `project/spleen` at `b66d240` (see "Why this base" below) |
| Numbers inherited from another line | **none**, by rule; guarded by a test once the modules land |
| Pull request | **none, on purpose** (see below) |
| Literature languages searched | English, Japanese, Chinese, Korean, Italian, German, Spanish/Portuguese, French |
| Escape enumeration | in progress |
| Site table | in progress |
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

---

## Dated record

### 2026-12-31 — branch opened

Created from `project/spleen` at `b66d240`. First commit is this file. The record of what the
existing lines taught, which this line is built to carry from the first commit, is in `CLAUDE.md`
(failures 1 to 11, rules 1 to 15) and is not repeated here.
