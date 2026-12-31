# Mast cell line: status

Append-only record. **The current position is the block directly below; everything under "Dated record" is
history, oldest first.** An append-only file reads as its oldest entry unless the answer is kept at the top.

## CURRENT POSITION (2026-12-31, entry MC.1)

**Nothing is closed yet, and nothing here should be read as a verdict.** What exists is the list a closing
programme has to answer:

- **42 site rows**, each handled in exactly one way: 31 computed (17 local, 12 reached through the blood, 2 behind
  a barrier), 4 not shown to be occupied, 1 not applicable (testis, because the dog is assumed neutered), 3 out of
  scope (different diseases), 3 injured by the disease without being occupied.
- **46 escape routes** in nine families, 34 of them counted in dogs with this disease.
- **41 candidate treatments**, tiered exists-today / near-future / theoretical. Eight are marked "not yet searched".
- **116 registered figures**, every one with a source key, a grade and a kind. No figure is inherited from another line.

The generated table is `docs/MAST_CELL_ENUMERATION.md`. The closing work, the toxicity and net-survival gates, and
the sweep are not built.

Superseded headlines: none yet.

## What this line is

**Case under analysis.** A tumour of mast cells arising in the skin, or in the fat beneath it, of a neutered and
otherwise healthy dog, found as a skin mass, of any grade and any KIT status, at any stage reached from that
primary. Evidence from another presentation (a primary in gut, spleen, airway or heart; the cat; a cell line) is
indirect and is labelled wherever it is used.

**The bar, in the user's words** (standing standards, quoted from `CLAUDE.md` and from this project's record):

- "make sure every mechanism and every escape is closed by either real data or rigorous model, potency, toxicity
  etc all need to be considered"
- "looking for 10+ years of durability"; "assuming early detection"
- "I'm okay with no specific data but if scientifically sound"
- "the therapy cant kill the patient"
- "I don't want test based module"
- "why is it in percentage? Should it be discrete routes"
- "Eye removal is not an option, look for other therapy"
- "You can assumed dogs that are fixed"
- For the new lines: "Branch from which ever you think makes the most sense, but keep it uniform with the other 3
  lines we have, and again close all escapes."

## Branch, parent and pull request

- Branch `project/mast-cell`, forked from `project/lymph-node` at `db19ca0`.
- **Why the lymph node line and not the spleen line.** The lymph node line carries the machinery this disease needs
  most: typed evidence that refuses to be read for the wrong population (`core/evidence.py`), coverage derived from
  what an escape does rather than typed by hand, strata as first-class objects, a dose optimisation with shadow
  prices and disease-consumed organ budgets, and site marks that must cover every row exactly once. This disease
  turns on strata (grade, KIT) and on trials that disagree, which is what that machinery is for.
- **The trade-off, stated.** Branching there gives up the spleen line's operation-first pieces: charging a
  procedure on day zero, net survival over the whole curve, per-dog-day event-rate toxicity with a required
  kind-of-event field, and a route for harm the disease causes. This disease is treated by operation first and
  injures the dog by what its cells release, so those pieces are needed and are being ported as machinery.
- **Machinery is inherited; numbers are not.** The lymphoma, spleen and histiocyte files travel with the branch
  because the branch was forked from one of them. Nothing in `src/canine_dsp/mast_cell/` imports them.
  `tests/test_mast_cell_firewall.py` fails if a module imports another line's model or if a number is written
  anywhere outside `mast_cell/facts.py`.
- **No pull request exists for this branch, on purpose.** The user closed pull requests 3, 4 and 5 because the
  line branches stay independent of `main`, and that decision stands for every line. Its absence is not an oversight.
- `CLAUDE.md` is kept byte-identical on every branch, so its "Where things live" table does not list this branch.
  This file is the branch's own record.

### What was removed from the donor branch, and what was kept

Forking from `project/lymph-node` meant this branch arrived holding that line's entire disease analysis, and
through it the hemangiosarcoma and histiocytic-sarcoma work the lymph node line had itself inherited. **This
disease was not analysed and then deleted: none of the removed work is about mast cell disease.** The removal is
the first commit, so nothing lands on top of it.

Removed, 134 files and about 40,400 lines:

| Removed | Why |
|---|---|
| 25 `lymphoma_*.py` and 7 `core/lymphoma_*.py` modules | the lymph node line's own analysis |
| 6 `hsa_*.py` modules | hemangiosarcoma, inherited by the lymph node line from the spleen line |
| `histiocytic_origin.py`, `histiocytic_cli.py`, 3 `mapk_*.py` modules | histiocytic sarcoma; the MAPK engine is that line's driver model, and `mapk_scenarios.py` is its breed, drug and site presets |
| `antigen_convergence*.py`, `endurance_answer_cli.py`, `single_patient*.py`, `pharmacology*.py`, `mutational_supply*.py` | each was written to answer one question about those two diseases, and each carries their constants |
| `core/regimen.py` | **the judgement call, explained below** |
| 9 `LYMPH_NODE_*` and `HSA_DURABLE_RESPONSE.md` documents, 40 `docs/universe/SWEEP_*.md` files, `docs/reports/`, `docs/research_notes/`, `out/lymph_node_flow.html`, `tools/lymph_node_flow.py` | those lines' findings, sweeps, source notes and generated pages |
| 20 test files for all of the above | |
| the two disease narratives in `README.md` (about 2,050 lines) and one dataset row in `data/sources.csv` | the row indexed a histiocytic-sarcoma cell-line dataset used only by the removed MAPK work |

Kept:

- **`core/evidence.py`** — the one piece of genuinely shared machinery. A measurement carries its quantity, its
  population and its provenance, and raises rather than return a value for a population it was not measured in.
  It still names the other diseases in its `Disease` enum, and that is the point: the mast cell firewall test
  proves a figure registered here refuses to be read as a lymphoma figure, which needs both names to exist.
- **The base engine from `main`** — signal encoding, spectral estimators, wavelets, I/O, Volterra, the hybrid
  model, the melanoma and osteosarcoma benchmarks, the policy work, and the CLI, which was restored to `main`'s
  version plus the two AlphaFold subcommands whose module survives.
- **Generic bioinformatics clients** — `alphafold.py`, `uniprot.py`, `dla_binding.py`. None names a disease.

**The judgement call: `core/regimen.py` went, although it is the object model this line's escape ledger is
modelled on.** Its own docstring says it was "generalised for lymphoma with one added mechanic — DRUG EFFLUX —
because in lymphoma the dominant real resistance lesion is a pump", and `Agent.covers()` hardcodes B-cell
receptor signalling as the serial axis. A file whose axes name B-cell biology, sitting in a mast cell branch, is
the convolution this cleanup is for. Its design is ported, not imported: `mast_cell/escapes.py` carries the same
idea with this disease's own axes, and it needed the efflux mechanic too, because pumps are in 14 of 54 tumours
here. The original is untouched on `project/lymph-node`, which is where a reader should look for it.

**The rule applied**, stated so a later reader can check it: a module stays if the base engine on `main` holds
it, or if it is a generic utility that names no disease; a module goes if its subject is another disease's
answer. The remaining suite is 119 tests and runs in 32 seconds, against roughly 50 minutes before.

## Method inventory: what is taken from the reference lines

| Component | Reference | State here | Where |
|---|---|---|---|
| Typed measurement that refuses cross-population reads | lymph node `core/evidence.py` | reused directly; enum entries added for this disease | `core/evidence.py` |
| Registry of every figure with grade, count, kind and transfer direction | lymph node and histiocyte practice | adapted and tightened: a report cannot be graded measured, a transfer needs a direction, a count must match its percentage | `mast_cell/evidence.py`, `mast_cell/facts.py` |
| Site table with marks that partition the rows | lymph node `lymphoma_sites.py`, histiocyte `core/sites.py` | adapted: seven marks, undeclared site raises, verdicts must cover every computed row | `mast_cell/sites.py` |
| Escape ledger with what each route defeats | lymph node `core/regimen.py` | adapted: five levels, evidence strength kept apart, generic routes per class | `mast_cell/escapes.py` |
| Candidate universe recorded before any closure claim | `CLAUDE.md` rule 9 | ported | `mast_cell/universe.py` |
| Document generated from code, with a drift test | lymph node `tools/lymph_node_flow.py` | adapted for the enumeration; the flow page is owed | `mast_cell/enumeration.py`, `tools/mast_cell_enumeration.py` |
| Coverage derived from escape and agent properties | lymph node `core/regimen.py` | **owed** | |
| Dose optimisation, chance-constrained, with shadow prices | lymph node `lymphoma_optimization.py` | **owed** | |
| Whole-course toxicity gate from event counts, kind of event required | spleen `hsa_toxicity.py`, `hsa_horizon.py` | **owed** | |
| Net survival against standard care at every horizon | lymph node `lymphoma_mortality.py`, histiocyte `core/net_survival.py` | **owed** | |
| Priors and Monte Carlo sweep, dominant unknown named | all three lines | **owed** | |
| `failing()` and `wrongly_reported_as_gaps()` | all three lines | **owed** | |

Nothing above is skipped. A row marked owed is not yet built and no claim rests on it.

## Dated record

### MC.1 (2026-12-31): sites, escapes and candidates enumerated before any closing work

**Built.** `mast_cell/sources.py` (120 sources with how each was read), `mast_cell/evidence.py`, `mast_cell/facts.py`
(sections A to C), `mast_cell/sites.py`, `mast_cell/escapes.py`, `mast_cell/universe.py`, `mast_cell/enumeration.py`,
`tools/mast_cell_enumeration.py`, and 24 tests.

**What moved while enumerating, each against the convenient answer.**

1. *The eye and the heart are occupied.* Both were first marked "not shown to be occupied". A second search by
   organ name found tumour cells in the front chamber of the eye of a neutered dog with tumours under the skin, a
   tumour of the iris in a German report, and a necropsy with heart, pericardium and mediastinum seeded from a
   high-grade skin tumour. The front of the eye and the heart are now computed rows. Removing the eye is barred,
   so that row has to close by treatment. Lesson: search sites by organ name, not only by the staging series.
2. *The spinal row bundled two compartments.* An extradural mass is outside the barrier and the cord is inside
   it. They are now two rows, on opposite sides.
3. *Location is not an escape where two series say so.* Groin and perineal tumours did no worse than other skin
   in 124 dogs. The rows stay, because the margin is constrained there, but location is not carried as a route.
4. *Two trials of one drug disagree and both are stored.* Lomustine shrank 8 of 19 tumours in an open single-arm
   study and about 1 in 10 in a blinded randomised one. The injected local agent held 57 of 64 cleared sites at a
   year in its trial and 64% in everyday use. The checkpoint antibody's sponsor reported 12 of 26 responses and an
   independent group saw 13 of 18 progress. No single figure is the answer for any of them.
5. *Figures from the wrong dogs were regraded.* Plasma levels and dose-change rates for toceranib come from dogs
   with other tumours, and one immune mechanism comes from cell lines. All are now labelled transfers with a
   stated direction, and a test holds them there.
6. *Failure in the highest grade is regional before it is distant.* Of 31 such dogs irradiated to bed and nodes
   with no drug, 16 were put down with regional progression and 1 with distant spread.

**Structure the closing work has to respect.** Every systemic drug class with trial evidence has at least one
whole-tumour route against it (kinase inhibitors five, vinblastine three, steroid three, lomustine two, checkpoint
antibody two), so no single class can carry a closure at any dose. The classes with no whole-tumour route are the
physical ones, which are limited by anatomy instead.

**Weaknesses of this enumeration, named.**

- Eight candidate classes are marked "not yet searched" (surface radiation, steroid injection, freezing, other
  cytotoxics, next-generation KIT inhibitors, inhibitors below KIT, HDAC inhibitors, metabolic dependency).
- Several site rows rest on single case reports (heart, cavity fluid, cord, eye, bone). They are computed, not
  dismissed, because an absent site reads as closed.
- Three counts are reconstructed from a published percentage and say so in their notes (radiation series of 302
  tumours, the lomustine arm of the randomised trial, the injected agent's 61 of 81).
- One abstract contradicts itself on its high-grade count (5 of 12 printed as 45%, with a total that implies 4).
  The printed count is stored and the range is in the note.
- The strongest resistance evidence comes from two Japanese grant reports read through a machine summary. They
  set ranges and are refused as rates by the registry.
- French veterinary theses were located and could not be read.

**Languages searched.** English, Japanese, Chinese, Korean, German, French, Portuguese; work from Russian, Italian,
Czech, Slovenian and Chilean groups was found published in English. **Axes searched.** Drug class and mechanism,
delivery, dose and schedule, engineered constructs. Detail in section 5 of the enumeration.
