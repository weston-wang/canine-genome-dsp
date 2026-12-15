# AGENTS

Operating contract for any agent (human or AI) extending this repository. The
program is an ongoing research effort, not a one-shot task.

## Non-negotiable invariants

1. **No fabrication.** Never invent biological measurements, accession numbers,
   benchmark scores, or citations. If a fact is uncertain, label it or leave it
   out. Synthetic data is allowed only for software verification and must be
   named `synthetic_*` and never presented as biological evidence.
2. **Canine is the reference.** Human/other-species data is transfer input only.
   Never silently substitute human values for missing canine data
   (`canine_onc.orthology` enforces this — use it).
3. **Outputs are hypotheses.** Nothing here is a clinical recommendation. Every
   prediction must state what evidence would confirm or falsify it.
4. **Separate claim levels.** Keep `RESEARCH_STATUS.json` truthful:
   completed / computationally_predicted / proposed / experimentally_validated.
5. **Licensing honesty.** Controlled/aggregate datasets are never labelled
   `open`. The catalog validators will reject violations; do not bypass them.
6. **Beat a baseline or drop it.** A DSP/ML method is retained only if it beats
   a conventional baseline (BENCHMARKS.md), not because it is novel.
7. **Durability is a conjunction, never odds.** A durable-response / "will this
   program hold" question is answered by enumerating a complete escape universe
   and closing each route with bar-meeting evidence (`canine_onc.escape`),
   reported as a boolean conjunction — never a probability. A route is CLOSED
   only by a named mechanism whose evidence meets *real data OR a rigorous model*;
   "not demonstrated in dogs" is not itself a gap; sub-bar closure is structurally
   refused. Completeness is claimed only against a NAMED external taxonomy. Report
   OPEN routes faithfully; never promote an open route to closed. See
   `docs/ESCAPE_METHODOLOGY.md` and `docs/CANINE_ONC_ESCAPE_STATUS.md`.

## Workflow

- Add functionality only after checking existing modules (`canine_dsp` already
  provides DSP primitives, QSP, osteosarcoma/melanoma scaffolds). Reuse before
  rebuilding.
- Every new module ships with: tests, documented mathematical assumptions, a
  reproducible example, and a limitations note.
- Run `PYTHONPATH=src pytest` and `ruff check src tests` before committing.
- Record milestones as numbered `reports/00N_*.md`; update catalogs,
  `RESEARCH_STATUS.json`, `ROADMAP.md`, and `LIMITATIONS.md`.
- Record negative results — they are first-class outputs.

## Repo conventions

- Python ≥ 3.10, `src/` layout, two packages (`canine_dsp`, `canine_onc`).
- Prefer frozen dataclasses with validation in `__post_init__`; keep docstrings
  honest about assumptions and limits (match existing style).
- Catalogs are JSON at the repo root and are loaded/validated via
  `canine_onc.catalog`, never parsed ad hoc.
- torch is optional at test time; keep `canine_onc` CPU-only and dependency-light.
- Escape universes live in `canine_onc.escape`; grade evidence via `Grade`/
  `Provenance`/`Claim` and decide with `ClosureLedger`, never ad hoc. When you
  port enumeration or numbers from another branch, credit the source in the
  module docstring and in `docs/CANINE_ONC_ESCAPE_STATUS.md` (inventory it).

## Git / CI

- Develop on the designated branch; open a draft PR.
- CI runs lint + the CPU test suite (torch tests skip automatically).
