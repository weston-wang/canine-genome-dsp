# Blood line: status

**This file is the entry point for the blood line.** Read it before anything else on this branch.
Latest state is in the block directly below; dated history follows it and is never the answer.

## CURRENT ANSWER

**None yet. No verdict has been computed on this branch.** The line was opened on 2026-12-31 and is
being built in two stages, in this order:

1. **Shape** (done, section B.1): the number ledger, the escape enumeration and the site table.
2. **Closing work** (not started): the agent catalogue, growth bar, route margins, the whole-course
   toxicity gate, the net-survival gate against standard care, the dose optimisation and the Monte
   Carlo sweeps.

Nothing on this branch may be read as "closed" until stage 2 has computed it. `blood_sites.verdict()`
raises for any row whose verdict has not been computed, so an unscored row cannot be read as closed.

The shape, in one table:

| | count | where |
|---|---|---|
| numbers, each with its population, source and direction | 79 | `src/canine_dsp/blood_ledger.py` |
| of which measured in dogs with this disease | 40 | |
| escapes, across 13 independent classes | 40 | `src/canine_dsp/blood_escapes.py` |
| of which measured in dogs with this disease (or its cells) | 2 | |
| clones a programme must kill, worst burden, per lineage | 20 | computed, not listed |
| sites, each carrying exactly one mark | 24 | `src/canine_dsp/blood_sites.py` |
| of which block any claim of closure until assessed | 1 | the nerve roots row |
| agent classes in the candidate universe | 28 | `docs/BLOOD_UNIVERSE.md` |

## What this line covers (scope, stated on the face of the record)

The blood line covers the **acute** form of the marrow-and-blood blast disease in the dog, in four
strata that are kept separate everywhere and never stand in for one another:

| stratum | what it is |
|---|---|
| `B_ALL` | acute lymphoid, B lineage |
| `T_ALL` | acute lymphoid, T lineage |
| `AML` | acute myeloid, all subtypes |
| `AUL` | acute undifferentiated or lineage-ambiguous |

Out of scope, as **different diseases** rather than as easier or harder versions of this one:

- the **chronic** forms (lymphoid and myeloid). Different growth rate, different standard of care,
  different escape biology. A figure from a chronic cohort is never used here as acute evidence.
- the **leukaemic phase of a nodal disease** (stage V of the lymph node line).
- a **solid myeloid mass without marrow or blood disease**.

Why four strata and one programme: lineage assignment in dogs is unreliable and the published
cohorts disagree sharply on the split, so the line does not gate anything on a lineage test. One
programme has to close in all four strata; a lineage-specific agent counts only inside its stratum.

Patient assumptions carried from the other lines: neutered (gonads are marked *not applicable*,
which is not the same as closed), otherwise healthy (derived, not discounted), early detection
(reported across a range of starting burdens rather than at one), eye removal is not an option.

## How this branch relates to the others

- **Base:** `project/lymph-node` at `db19ca0`, the nearest neighbour in biology and the most recent
  statement of the shared method.
- **What was inherited: the machinery, never the numbers.** Every kill rate, harm rate, growth bar,
  access figure and escape rate on this line is sourced for this disease, or carried as a labelled
  transfer with its direction stated. `tests/test_blood_firewall.py` enforces that: no `blood_*`
  module imports another line's module, and every numeric value shared with an ancestor file is
  listed and justified.
- **The other lines' disease analyses have been removed from this branch** (section B.2). What
  remains of the inheritance is machinery: the provenance structure, the canine tissue-type binding
  tool, the structure and sequence lookups, and the signal-processing engine and benchmarks that
  came from `main`. Each of the other three lines keeps its own analysis on its own branch.
- **There is no pull request for this branch, on purpose.** The line branches stay independent of
  `main`; pull requests 3, 4 and 5 for the other three lines were closed unmerged for that reason
  (2026-12-28). The absence of a pull request here is the same decision, not an oversight.

## Naming

The organ label is used in every name: the branch (`project/blood`), the modules (`blood_*`), the
documents (`BLOOD_*`). The clinical terms appear only where the scope has to be stated exactly.

## History

- **2026-12-31, B.0.** Branch opened from `project/lymph-node`. Scope fixed as above. Literature
  pass completed in English, Japanese, Chinese, Korean, German and French, with a language-tag
  sweep over Italian, Spanish, Portuguese, Polish, Russian and Dutch; the searched axes and what
  each returned are in `docs/BLOOD_LITERATURE_SEARCH.md`.

- **2026-12-31, B.1. The shape: numbers, escapes and sites.** Four modules and two test files.

  **`blood_ledger.py` — the only place a number lives.** 79 entries: 40 measured in dogs with this
  disease, 24 transfers, 6 stated priors, 2 derived, 7 conventions. The grading is checked rather
  than trusted: `MEASURED` is refused unless the population is a dog with a disease this line
  covers, so a figure from healthy dogs, from dogs with another cancer, or from people cannot wear
  that label. A transfer must state its direction and why, and where its face value would flatter
  the programme it must carry a range, whose unflattering end `conservative()` returns — which is
  how a caveat reaches the arithmetic instead of sitting beside it. Three entries are graded
  flattering by that rule and are read at their worst end. A counted proportion stores its count
  and denominator, so the fraction cannot drift from the count. Looking up a key that does not
  exist raises; nothing defaults.

  **`core/blood_regimen.py` — the object model, PORTED from the donor's `core/regimen.py`.** The
  port inventory is in that file's docstring: eight components ported unchanged, six adapted with
  the reason, one component added (delivery route, so delivery can be an axis the search uses).
  Three adaptations matter. Coverage is evaluated over a whole ROUTE rather than one lesion, so two
  lesions that each remove one target of a two-target construct defeat it together. An escape that
  confers nothing now RAISES, where the reference silently read it as defeating its whole axis.
  And potency is per lineage, access is per compartment, both are ledger keys, and a compartment an
  agent has no stated access to raises rather than defaulting to zero or to full access.

  **`blood_escapes.py` — 40 escapes.** 28 are charged as present in every patient (a state any
  blast can enter, or a trait already present at diagnosis in a meaningful share of cases), 10
  arise by mutation and carry a derived rate, 2 are properties of the patient. Evidence grade is on
  every row: 1 measured in dogs with this disease (RAS-pathway activation, 14 of 36 dogs), 1 in
  canine cells of it, 6 in dogs with another disease, 23 in people with this disease, 8 carried at
  class level. The list is audited against an independent taxonomy of 13 classes so that no class
  is empty by omission; the one class with no escape of its own, sanctuary sites, points at the
  site table. No rate is typed: a mutational rate is built from the somatic mutation rate per
  division, the number of positions that abolish a gene, and the divisions the clone has been
  through, and a route containing loss of mismatch repair is scored at the raised rate. Two
  refinements the model forced: escapes that cannot share a cell are declared with the mechanism
  that forbids it (losing class I tissue type leaves nothing to hold a natural killer cell off),
  and the pre-leukaemic clone is scored as its OWN population with the traits it actually carries,
  because folding it into a blast route would credit the programme with killing it using agents
  aimed at the blast. At the worst burden a programme must kill **20 distinct clones per lineage**.

  **`blood_sites.py` — 24 rows, each with exactly one mark.** 7 computed as their own compartment
  (blood, marrow, spinal fluid, brain, spinal cord, front of the eye, back of the eye), 12 scored
  inside the systemic compartment, 2 not applicable in a neutered dog, 2 out of scope as different
  diseases, 1 enumerated with no scoring assignment yet. The partition is enforced by code, so a
  row with two marks or none fails the suite instead of moving a headline. Three splits were made
  on purpose: the spine is two rows, because outside the dura there is no barrier and inside it
  there is; the eye is two rows, because the front and the back have barriers different in kind;
  and blood and marrow are separate rows because the marrow sits in a kill term and a budget term
  at once. Eight rows name their own weakest point rather than arguing it away — the weakest in the
  table is body-cavity effusion, scored systemically for want of any measurement of drug entry into
  a third space.

  **The one row that blocks a closure claim** is the nerve roots, spinal nerves and ganglia. The
  evidence that the disease occupies it is direct and canine (marked infiltration of the cranial
  and lumbar nerves and their ganglia at autopsy; nerve changes on MRI in 2 of 4 dogs imaged), but
  three different access arguments live under that one anatomical name — the root inside the dural
  sac is bathed by spinal fluid, the nerve beyond it sits behind a blood-nerve barrier, and the
  ganglion sits outside that barrier — with no canine measurement for any of them. Assigning it to
  either compartment would credit a route that does not reach part of it, so it is marked
  unassessed, which is neither open nor closed, and the suite reports that it forbids any claim of
  closure.

  Also unbuilt and recorded as such: 5 of the 6 items the escape list hands to other parts of the
  model (regrowth in the gaps a damaged marrow forces, death before the disease is cleared,
  mutations caused by the treatment, a second cancer caused by it, and kinase drivers feeding the
  growth bar). Those are stage-2 work and the line may not claim closure while they stand.

  **References.** The 83 PubMed identifiers these modules cite were re-fetched as a block and every
  title checked against the claim it carries. One check changed a row: the first-in-dog CAR T-cell
  paper supports the persistence failure more directly than expected, stating that the cells
  "did not persist or deplete B cells" and that CD20-negative disease grew out.

- **2026-12-31, B.2. The other three diseases' analyses were removed from this branch.** The branch
  was forked from `project/lymph-node` to inherit the method, which also brought that line's whole
  disease analysis and, through it, the two older lines'. Carrying three other diseases' numbers
  beside this one is the condition in which an inherited figure gets reused, so they are gone now
  rather than after work lands on top.

  **Removed** (135 files): the nodal-disease modules and `core/` support (29 files), the
  spleen-line modules (5), the histiocyte-line modules (2), the earlier pathway-resistance work
  those two rest on (11 modules covering the resistance engine and its scenarios, the vaccine
  convergence argument, the single-patient analysis, the second-drug pharmacology bridge and the
  mutational-supply model), their documents (`LYMPH_NODE_*`, `HSA_DURABLE_RESPONSE.md`, 41 sweep
  records, the research notes and report), the generated flow page and its generator, and 23 test
  files. `README.md` and `cli.py` were restored to the versions on `main`, because every section
  and subcommand the lineage added to them drives one of those analyses.

  **Kept, and why each is machinery rather than this disease's content:** `core/evidence.py`, the
  provenance structure that makes a measurement carry the population that produced it;
  `dla_binding.py`, canine tissue-type binding prediction, which is general machinery and directly
  relevant here because a matched donor is the thing being searched for; `alphafold.py` and
  `uniprot.py`, structure and sequence lookup; and everything that came from `main` — the
  signal-processing engine, the two benchmark analyses and their data. The judgement calls were
  the eleven pathway-resistance modules: they read as general tools from their names, and their own
  docstrings tie each one to a specific disease's analysis, so they went.

  **The donor's object model went with it.** `core/regimen.py` is the nodal line's model — its
  axes and signalling layers are that disease's — and it is replaced here by the port described in
  B.1, which keeps the method and shares no number with it.

  **What this branch shares with the donor is declared, one key at a time.** Three ledger entries
  are deliberately the same on both lines: the somatic mutation rate per division, the number of
  positions in a gene that abolish its function, and the posterior quantile at which a counted
  proportion enters a verdict. The first two are properties of DNA and of coding sequence rather
  than of a disease; the third is a method parameter, shared so that the two lines' verdicts are
  comparable. A test asserts that nothing else is shared and that none of the three may be graded
  as one of this disease's measurements.

  **No disease was analysed and then deleted here.** The blood line has never had a verdict, and
  the material removed belonged to three other lines, each of which keeps it on its own branch.

  Suite after the strip: 139 passed. Two of `main`'s test files cannot be collected in this
  container because `torch` is not installed, which is a dependency of the engine on `main` and
  unrelated to the removal.
