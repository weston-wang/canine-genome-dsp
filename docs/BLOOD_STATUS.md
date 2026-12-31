# Blood line: status

**This file is the entry point for the blood line.** Read it before anything else on this branch.
Latest state is in the block directly below; dated history follows it and is never the answer.

## CURRENT ANSWER

**None yet. No verdict has been computed on this branch.** The line was opened on 2026-12-31 and is
being built in two stages, in this order:

1. **Shape** (done, section B.1): the number ledger, the escape enumeration and the site table.
2. **Closing work** (in progress): the growth bar is derived (section B.3). Still to come: the
   agent catalogue, the route margins, the whole-course toxicity gate, the net-survival gate
   against standard care, the dose optimisation and the Monte Carlo sweeps.

Nothing on this branch may be read as "closed" until stage 2 has computed it. `blood_sites.verdict()`
raises for any row whose verdict has not been computed, so an unscored row cannot be read as closed.

The shape, in one table:

| | count | where |
|---|---|---|
| numbers, each with its population, source and direction | 110 | `src/canine_dsp/blood_ledger.py` |
| of which measured in dogs with this disease | 49 | |
| escapes, across 13 independent classes | 43 | `src/canine_dsp/blood_escapes.py` |
| of which measured in dogs with this disease (or its cells) | 2 | |
| clones a programme must kill, worst burden, per lineage | 20 | computed, not listed |
| sites, each carrying exactly one mark | 26 | `src/canine_dsp/blood_sites.py` |
| of which block any claim of closure until assessed | 0 | the nerve row was split and assigned |
| ways of killing, each with its escapes | 20 | `src/canine_dsp/blood_effectors.py` |
| agents, tiered and wired to the escapes that defeat them | 20 | `src/canine_dsp/blood_catalogue.py` |
| of which exist today / are near-future / are theoretical | 13 / 7 / 0 | |
| agent classes in the candidate universe | 30 | `docs/BLOOD_UNIVERSE.md` |
| growth per day a programme must beat, all four strata | 0.1645 | `src/canine_dsp/blood_growth.py` |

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


### B.3 — the growth bar, derived from this disease's own relapse kinetics (2026-12-31)

`src/canine_dsp/blood_growth.py`, tests in `tests/test_blood_growth.py`.

**The number: 0.1645 per day, in all four strata.** Every margin computed on this line is computed
against it. It is a floor rather than a point estimate, for a reason given below.

**Why it is derived and not typed.** A growth bar multiplies into every margin, so a bare literal
there is the highest-leverage defect available, and this project has already shipped one: an
uncited growth figure gating every margin on another line, found only when an audit graded each
live input. The bar here is computed from canine remission-and-relapse kinetics in this disease:

```
growth per day = ln(1 / remission depth) / regrowth interval
```

A clone the treatment did not control regrew from the burden a remission left it at to the burden
at which the disease becomes visible again. **Both ends are read by the same assay** — blasts on a
blood and marrow smear — so their ratio is exactly the number of doublings the relapse represents.
That is why the denominator of the depth is the detection threshold and not the burden at
diagnosis: remission and relapse are called by the same instrument, which is what makes the ratio
a clean count of doublings rather than a comparison of two different thresholds.

**The two inputs.**

| input | grade | value | source |
|---|---|---|---|
| regrowth interval, lymphoid strata | measured in dogs with this disease | 56 d median (9–218) | PMID 27402031 |
| regrowth interval, myeloid stratum | transferred, direction unsigned | 56–344 d | PMID 36153810, cross-read against PMID 39291964 |
| remission depth | stated prior, swept | 10⁻¹ to 10⁻⁴ of the threshold | no canine measurement exists; named as the dominant unknown |

**The finding in this section: the two kinds of range were sharing one pair of fields.** A range in
the ledger can mean two different things, and reading them the same way moves a verdict. The
lymphoid interval's 9-to-218-day spread is **variation between dogs** around a measured median —
a population a programme has to work across. The myeloid interval's 56-to-344-day range is
**uncertainty about where the central value is**, because its upper anchor comes from a cohort that
mixes the acute disease with the pre-malignant syndrome. The ledger now requires every range to
declare which it is (`Spread.BETWEEN_INDIVIDUALS` or `Spread.UNCERTAIN_CENTRE`), and
`LEDGER.for_a_verdict` reads the first at its measured centre and the second at its unflattering
end. **Read correctly the myeloid bar is the same 0.1645 as the lymphoid one; read at its own
cohort's central value it would have been 0.0664, two and a half times slower, and every myeloid
margin on this line would have been that much easier.** A test flips the field and fails if the
distinction stops changing the number.

**The fast corner is reported and not used.** Drawing the deepest remission together with the
shortest response in the cohort gives 1.02 per day. That corner requires the clone to double every
**16.3 hours**, faster than a mammalian cell divides, and a dog whose response failed in nine days
did not have a remission four orders of magnitude deep in the first place. The two inputs are
negatively coupled in reality and nothing measures the coupling, so the spread of each is reported
separately rather than compounded into one draw. This is the lymph node line's lesson — a corner
defined by a flat worst-case bound is not a state a dog can occupy — applied before it could bite.
`fast_corner_is_not_shown_to_be_occupiable()` reports it for every stratum and says whether there
is a corner to exclude at all (there is for the lymphoid strata; for the myeloid stratum the
shortest interval is already the value the verdict uses, so no corner arises).

**Why the bar is a floor.** The dogs in the lymphoid cohort were on treatment throughout the
interval, so any residual activity against the escaping clone lengthened the interval and lowered
the derived rate. The true growth of an uncontrolled clone is at least this fast.

**Cross-checks** (none of them is the source):

| check | value | what it shows |
|---|---|---|
| doublings while an untreated dog is dying | 1.1 | order one is the consistent answer: these dogs die of a failed marrow and of infection, not of bulk |
| rate implied by the one nervous-system relapse | 0.024 /day | a relapse starting from a few seeded cells needs more doublings, so the same rate gives a longer interval; a site sensitivity, never the systemic bar |
| days to rebuild the disease from one surviving cell | 165 | short enough to be consistent with dogs relapsing inside the measured interval |
| surviving cells a ten-year remission allows | below one | **the ten-year question on this line is a question about eradication, not about control** |

That last row is the structural consequence and it shapes everything in stage 2: at this growth
rate a single surviving cell ends the remission well inside the horizon, so a programme that
merely holds the disease down does not reach ten years on this line at any dose.

**Site bars.** Every compartment takes the systemic bar. No canine measurement of growth in any
other compartment exists, and a site-specific bar invented by multiplying the systemic one would be
a number with no basis — the only thing this line calls a genuine gap.


### B.4 — the escape list audited against the ways of killing, and the nerve row split (2026-12-31)

Two structural changes before any closing work, both prompted by what the other lines on this
project found when they ran the same checks.

**1. The escape list was audited against the KILLING MECHANISMS, not against the literature, and
three holes came out of it.** `src/canine_dsp/blood_effectors.py` enumerates every way anything in
the candidate universe actually ends a blast's life -- twenty of them -- and lists which escapes
blunt each. The escape list had been built from the literature on how this disease resists
treatment, and that literature is the drug-resistance literature: every drug axis was covered
thoroughly, and the killing CELLS were covered only where the blast loses the antigen an agent
binds. **An agent can fail with its antigen fully displayed, because the thing doing the killing is
held off separately.** Three mechanisms had no escape against them at all:

| escape added | mechanism it blunts | evidence | source |
|---|---|---|---|
| B41 the complement brake is turned up (CD55, CD59) | complement lysis, the antibody's complement arm | human, neighbouring blood cancers. The regulators rise in resistant cells by **selection of pre-existing clones, not induction**, which is why it is charged as standing rather than acquired | PMID 21252115, PMID 12710585 |
| B42 activating ligands shed as decoys (soluble NKG2D ligands) | natural killer and natural T-cell killing | human, the T-lineage form of this disease; mechanism worked out in the chronic form at about three times the healthy level with the receptor pulled off the patient's own killer T cells | PMID 37928520, PMID 22215138 |
| B43 the do-not-eat-me signal (CD47/SIRP-alpha) | phagocytosis, which a naked antibody and a radio-antibody both lean on | **dog, on the mechanism**: the canine CD47/SIRP-alpha axis is conserved biochemically and functionally, and blocking it stimulates phagocytosis of canine cancer cells | PMID 27856424 |

The killer cell needs two things at once -- the brake off AND the accelerator on -- and the list had
only the brake (B35). That is the shape of the hole: one requirement covered, the other invisible.

**The audit runs both ways, and the reverse direction found one too.** An escape that blunts nothing
is either idle or evidence of a missing mechanism. `escapes_against_no_mechanism()` returned the
lineage switch, which had been modelled as a change of stratum and so was never filed against a way
of killing. It defeats every antigen-dependent mechanism at once, because it removes the antigen
SET rather than one antigen, and it is now listed against all four.

**Two agent classes came out of the same pass** and are in `docs/BLOOD_UNIVERSE.md` as 29 and 30:
blocking CD47/SIRP-alpha, where **the canine molecule has been made and works** (canine SIRP-alpha
variants as Fc fusions, synergy with a canine anti-CD20 antibody, cures in all of the mice carrying
canine lymphoma), and blocking the complement regulators, which has no canine reagent and is graded
theoretical, so it may not count towards closure.

Both checks run in the test suite (`tests/test_blood_effectors.py`), so the next effector added to
the catalogue cannot arrive without a route against it.

**2. The nerve row was three barrier arguments under one anatomical name, and splitting it cleared
the only row blocking a closure claim.** The fix was not to look for a measurement of the bundle:

| row | mark | the one barrier argument |
|---|---|---|
| the nerve root inside the dural sac | computed, in the spinal-fluid compartment | bathed by spinal fluid, so it takes that compartment's access figure, the one barrier figure on this line measured in a dog. An intravenous tracer puts the nerve ROOTS at about brain level, which says the same thing from the blood side: what reaches the root is the fluid |
| the dorsal root ganglion | inside systemic | sits outside an effective barrier. Fenestrated endoneurial vessels with open junctions and less surface charge than the nerve trunk's, and an intravenous tracer accumulates there more than in any other nervous structure measured. A measurement of access in the compartment at issue, not an inference into it |
| the nerve beyond the sac | inside systemic, **the weakest assignment on this line** | the measurable proxy settles it: after sixteen weekly vincristine injections a dog developed denervation on electromyography, a depressed conduction velocity and **severe nerve fibre degeneration on biopsy of the common peroneal nerve**. A pharmacodynamic measurement in this compartment in this species |

The third row is marked as the weakest on the line and says why: what is measured is that a drug
reaches the nerve at a NEUROTOXIC concentration, which is not a cytotoxic one, and the rodent tracer
ordering puts the nerve trunk below the ganglion. What would move it is a measured drug
concentration in canine peripheral nerve; what would not move it is another argument from rodent
ratios.

`blocks_a_closure_claim()` now returns nothing, and it takes the row set as an argument so the
guard is tested against a row built for the purpose rather than against the row it was written for.

**Also recorded, from the same literature: a response is not a cleared site.** NKG2D-directed cells
in the T-lineage form of this disease controlled the burden and lengthened survival but **failed to
cure**, and the surviving cells came back with proliferation, survival and stemness genes
up-regulated and behaved as disease-initiating cells (PMID 37928520). That is a measured negative
against this line's quiescent-stem-cell escape, and it is why the response rates entered in the
ledger are a calibration target for the kill and never evidence of closure.


### B.5 — the agent catalogue (2026-12-31)

`src/canine_dsp/blood_catalogue.py`, tests in `tests/test_blood_catalogue.py`. Twenty agents,
thirteen that exist today and seven near-future, none theoretical. Seven classes are left out, each
with a scientific reason recorded in `EXCLUDED` and never for the absence of canine data.

**What a potency in the catalogue is.** Nobody has measured a per-drug kill per day in a dog with
this disease. What has been measured is which regimens clear it and in what share of dogs, so
potency is a **multiple of the growth bar drawn from a swept prior, and deliberately the same prior
for most agents.** That is the honest state of the evidence, and it moves the discriminating
information to where the evidence actually is: which strata an agent works in, which compartments it
reaches, which escapes take its kill away, and whether its own trial in this disease showed it
clearing. A test forbids any potency key from being graded as measured in a dog with this disease.

Three potencies differ from the shared prior, and each difference is a measurement:

| agent | potency | the measurement behind it |
|---|---|---|
| the glucocorticoid, the alkylator | bounded **below** the growth bar | each was given alone to dogs with this disease and produced no complete remission (PMID 6579048). Failing to clear is what killing less than the bar means |
| BCL2 blockade | its own key, **and no B-lineage entry at all** | canine neoplastic T cells of this disease were sensitive at 0.023 µM and canine B cells essentially insensitive (PMID 36433867). Not a low number for the B stratum: no number. Asking for it returns "no kill in this lineage" |

**The access figures, and the three findings that came out of requiring them.** An absent access
figure raises rather than defaulting to zero or to full access, so an agent is never quietly
credited with reaching somewhere nobody measured. Filling the table produced three results:

1. **Only whole-body irradiation reaches the brain parenchyma.** A photon has no barrier to cross;
   every drug in the catalogue either stops at one or has no measured figure. So the parenchyma
   closes with radiation or it does not close — and radiation is a one-time whole-body exposure,
   not something that can be repeated for ten years. That is a structural finding about this
   disease, not a hole in the catalogue.
2. **A graft replaces between a third and two thirds of the marrow, not all of it.** Over 95% donor
   chimerism is what full conditioning achieved; under the gentler radio-antibody conditioning this
   line would prefer on toxicity grounds, donor contribution settled at 30–70% past 27 weeks
   (PMID 12070043). A verdict reads 0.30. In a nodal disease that would be a detail; here what
   stays the dog's own is where the blast lives.
3. **The eye closes by therapy or stays open**, since removing it is off the table on every line in
   this project. The only agent with an eye figure is an antifolate injected into the vitreous, and
   its figure is the best kind on this line: an **absolute concentration measured in the compartment
   at issue**, 69.94–82.89 µM still present 24 hours after injection (PMID 20464643), so no
   partition ratio and no total-against-unbound question arises. Its duty cycle is derived from
   that concentration, the measured half-life and a class-assumed killing threshold — the first
   class assumption in this ledger — and is insensitive to the assumption, because the measured
   concentration is hundreds to thousands of times it.

**The eye also gives this line something it rarely gets: both ends of a dose-response, measured.**
Corneal damage ran at 86.4% on the intensive schedule against 25.0% when injections were cut back
after remission, with no ocular recurrence in the reduced group (PMID 32397978), while a separate
series found twice-weekly induction cleared 36 of 36 eyes against 16 of 22 on weekly or less
(PMID 36963600). The project's standing rule is to derive a reduced-dose harm rate from the
measured full-dose rate rather than sweep it flat; here both arms are measured in the same series,
so nothing has to be derived, and the schedule is a trade for the dose search to resolve rather
than a number for this record to pick.

**A measured canine antagonism is enforced, not noted.** The hypomethylating agent increased
resistance to the asparagine-depleting enzyme in canine lymphoid cells (PMID 24033105). A
combination search that can put two antagonists together will, because the model only sees two
kills adding, so `ANTAGONISM` rejects the pair outright: the direction is known and the size is not.

**What the effector audit changed in the catalogue.** Before it, the caninised anti-CD20 antibody
was vulnerable only to losing its antigen, which made it look stronger than the evidence supports.
It is now charged against both effector-side escapes, because a naked antibody kills by fixing
complement and by handing the cell to a macrophage and either arm can be shut off with CD20 fully
displayed. The infused killer cells are likewise charged for the accelerator as well as the brake.

**A machinery fix the audit caught in passing.** A threshold runs the other way from a kill: a kill
is better when bigger, a threshold better when smaller, because a smaller one is easier to stay
above. Entering the killing threshold as a kill made the conservative reading of the derived
intravitreal duty cycle come out *longer* than its central reading — a caveat that made the
programme look better, which is how the mapping was found to be wrong. `Role.THRESHOLD` now exists
with the opposite flattery direction.
