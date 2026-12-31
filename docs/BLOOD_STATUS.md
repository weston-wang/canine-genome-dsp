# Blood line: status

**This file is the entry point for the blood line.** Read it before anything else on this branch.
Latest state is in the block directly below; dated history follows it and is never the answer.

## CURRENT ANSWER

**The answer is NO, and not on potency. No programme on this line clears this disease, and the
marrow is the reason.** Stated as a conjunction rather than as odds, per rule 12.

The line is **ON HOLD** from 2026-12-31 at the user's instruction ("focus on the original 3 lines,
put others on hold until you solve those again"). Everything below was true when it stopped.

1. **Every programme is behind standard care at the earliest horizon.** The net-survival gate reads
   at five horizons and binds at the first: the four-drug backbone leaves 50% of dogs alive at day
   30 against 69% under standard care. The gate is on the whole curve because a treatment death is
   paid on day one while any benefit accrues over months.
2. **The marrow organ budget fails on its own.** 0.504 of dogs injured for the backbone against a
   one-in-three budget, 0.886 with all agents. This is independent of mortality: dropping the agent
   that carries half the death risk moves whole-course death from 27% to 6% and the marrow load
   **not at all**. The marrow gate was never a mortality problem.
3. **The one programme that beat standard care late is WITHDRAWN as a closure** (section B.27).
   A matched-littermate marrow graft carried a measured canine outcome -- eight of ten dogs grafted
   in first remission alive past four years -- and was the only thing on this line ahead at four
   years. The user's rule that a compartment may not be removed covers **replacing** one, so it may
   not close a site here. Its results stay on the record as superseded, exactly as the enucleation
   results were kept on the sibling lines, and are not deleted.
4. **What the line therefore owes: clearing the marrow compartment by therapy, in a dog, without
   replacing it.** Nothing in the catalogue does this today. That search had not started when the
   hold came.
5. **A ten-year HOLD cannot be priced here at all** (section B.27), which is a limit of the evidence
   and not a finding about the drugs. Every one of the 23 harm figures is a whole-course count over
   one protocol, so the toxicity layer returns the same injured share for a month as for a decade
   while the kill grows with the days. Asked for a ten-year course the model would report 388 logs
   of kill against 14.6, at an identical load. `blood_toxicity.organ_loads` now **refuses** such a
   request rather than answering it.

The earlier statement that "ten years here is a question about eradication rather than control" is
**withdrawn as a finding**. It was not a comparison of holding against clearing; it was the only
thing the line could price.

Nothing on this branch may be read as "closed" unless the code computed it. `blood_sites.verdict()`
raises for any row whose verdict has not been computed, so an unscored row cannot be read as closed.

The shape, in one table:

| | count | where |
|---|---|---|
| numbers, each with its population, source and direction | 179 | `src/canine_dsp/blood_ledger.py` |
| of which measured in dogs with this disease | 52 | |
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

## B.6 The dog level is not the cell level (2026-12-31, commit b5f0da4)

The first route table read **every site open in every lineage for every programme**. That is the
signature of a corner, not of a disease, and following it back found three faults.

**A standing escape was charged to every dog.** A standing mechanism is a fact about the dog: its
disease either carries it or it does not, and the measured figure is a share of DOGS. A
per-division escape is a fact about a cell inside one dog, with a mutation rate and a number of
divisions behind it. The enumeration multiplied the two kinds together and charged every standing
mechanism as present, which asks a programme to work in a dog carrying all twenty-six at once: **one
dog in 1.7 billion**. Both of this project's recorded corner lessons say that is not a state
anything occupies.

**Prevalence keys sat unread for the whole of stage one, and two of them said the opposite of their
escape.** B02 is "nucleoside transporter ABSENT" and its key is the share of dogs whose blasts still
HAVE the transporter (0.83), so the escape's prevalence is 0.17. Three more keys on B25 are about
how many canine cases cannot be typed at all, which is a real figure and not a prevalence of a
lineage switch. `PrevalenceSense` (AS_GIVEN / COMPLEMENT / NOT_A_PREVALENCE) now defaults to
NOT_A_PREVALENCE, so a key is decoration until its sense is declared.

**Twenty of the thirty-three standing escapes have no count behind them,** and an unmeasured
prevalence swept to one is not neutral, it is maximal. Each now carries a class assumption derived
from the measured prevalences of its own taxon at the highest of them (activation defects 0.37,
microenvironment 0.60, immune evasion 0.72).

**The escape list bundles properties of the dog with properties of the agent.** "Infused cells do
not last", "the graft is not sustained" and "the graft is held down by the drug given to protect it"
are things the programme brings with it. They are correctly charged in every dog and they are not
dimensions of a dog type.

**The route search is a cheapest-first search, not an enumeration.** Twenty-six priced mechanisms is
sixty-seven million sets and neither enumeration attempt finished. The question a verdict needs is
not which sets occur but **which is the commonest dog in which a given programme fails**: price each
mechanism at minus the log of the share of dogs carrying it, and find the cheapest set whose
combined effect leaves the programme at or below the growth bar. Its answer is reportable — a named
set of mechanisms, the agents that still work in that dog, and how often such a dog occurs.

Closure is now three-valued: **CLOSED** (driven below one cell inside the course), **HOLDS** (margin
positive but too slow) and **OPEN**. That follows from B.3's own cross-check — a ten-year remission
here allows below one surviving cell, so a margin that merely exceeds the growth rate is not a cure.

## B.7 Calibrated against this disease's own response rates (2026-12-31)

`src/canine_dsp/blood_calibration.py`, `tests/test_blood_calibration.py`.

Read conservatively at every input at once, the model said the four-drug backbone **fails in every
dog**. That backbone measured twelve complete remissions in twenty-one dogs. A model whose
conservative reading predicts none of them has read conservatism past what the data allow, which is
the fault another line reported the same morning: an input that runs against the programme is not
questioned as hard as one that flatters it. Seven measured rates in this disease were turned into
tests the model passes or fails, each read as the **exact binomial interval** on its own count,
because twelve of twenty-one is consistent with anything from a third to four fifths.

Four faults came out of it, every one of them an unmeasured quantity charged at its maximum:

1. **A response is not a cleared site, and the model was computing clearance.** A complete remission
   is the bulk of the tumour driven out of sight; a resistant subclone of a few thousand cells does
   not prevent it. The bulk and the whole tumour are now separate populations, and the calibration
   uses the bulk.
2. **`Presence.CERTAIN` bundled "every blast in this dog has it" with "some blasts in every dog have
   it".** A pre-leukaemic clone, a quiescent stem cell and a blast sheltering against marrow stroma
   are present in essentially every dog and stop no response; they are why the disease comes back.
   New field `Reach` (WHOLE_TUMOUR / SUBPOPULATION), four escapes marked.
3. **Most resistance mechanisms were wired as abolishing a drug's kill when the biology is that they
   reduce it.** A pump lowers the concentration inside the cell and leaves tubulin in place. Fourteen
   agent-mechanism pairs moved from "defeats outright" to "leaves a stated fraction", each with its
   reason recorded in the catalogue. All-or-nothing was the flat-maximal choice, in the escape
   dimension, of exactly the kind this project's own rule forbids in the toxicity dimension.
4. **A human figure was being charged to every dog.** The efflux prevalence was 0.71, measured in
   ELDERLY HUMAN acute lymphoid leukaemia. According to PubMed the dog figure, in 91 dogs with a
   canine lymphoid neoplasm on these same drugs, is **30 of 91 (33%)** before treatment, rising to
   73–83% at relapse ([DOI](https://doi.org/10.1002/(SICI)1097-0142(19960501)77:9<1892::AID-CNCR20>3.0.CO;2-U),
   PMID 8646690). The same series gives the effect size: median survival 225 days with the pump
   against 367 without, which bounds the **kept fraction of kill from below at 0.61** — against a
   generic prior whose unflattering end was 0.10. A second canine series is a measured negative on
   the same question: in 63 dogs on a doxorubicin-based protocol, transporter expression before
   treatment was **not predictive** of the first disease-free interval or of survival
   ([DOI](https://doi.org/10.1016/j.tvjl.2014.11.002), PMID 25475167). The p53 tag got the same
   treatment from 43 untreated dogs: response 33% against 88%, survival 67 days against 264
   ([DOI](https://doi.org/10.1111/jvim.13807), PMID 26678182). And the enzyme's own escape is
   partial, not total, because those antibodies **bind the PEGylated formulation less**
   ([DOI](https://doi.org/10.1111/vco.12014), PMID 23253146) — 4 of 7 dogs make them after repeated
   doses, which is also a prevalence this line was charging to every dog.

**Result: the potency multiple is pinned at 1.0 times the growth bar, and six of the seven measured
rates are reproduced inside their own intervals.** The seventh, any response to vincristine with the
steroid, falls in a gap of the bound's resolution — the share comes from a single cheapest route, so
it can only take the values route costs allow, and the nearest are 0.00 and 0.67 against an interval
of 0.18–0.62. The miss is 0.05 above the interval's top, in the flattering direction, and it is
recorded rather than tuned away. The only anchor that bounds potency from ABOVE is the cohort where
no dog responded to a single drug; without it nothing would stop the multiple rising.

The calibrated value is the conservative end of the prior the catalogue already used, so **no
verdict number changes**. What changes is the grade behind it: the shared potency is no longer a
bare prior but a figure this disease's own response rates support.

### Carried in from the other lines, and what it costs here

- **An agent cannot be credited with a kill for longer than it is given.** Recorded as the binding
  constraint on the toxicity module: `course_days_provisional` is a stand-in and anything turning on
  it is not a verdict. Per-agent treatment windows come with that module.
- **Treatment mortality must be conditioned, not averaged.** This line's transplant figure (2 of 15,
  both dogs NOT in remission at transplant) is already a conditioned figure and must stay one.
- **Name the site each agent's depth was measured at.** On this line the check is inert by
  construction for every agent sharing the potency multiple, because that multiple is fitted to
  whole-dog remission depth. Where it bites is the spinal fluid and the marrow, where access is
  measured and response is not.
- **The counts in this document are no longer written by hand.** A test reads this table and
  compares every row against the live code, so drift fails the suite.

## B.8 The first route table, and what it says has to be closed (2026-12-31)

`src/canine_dsp/blood_routes.py`, `tests/test_blood_routes.py`. Twenty cells: four lineages by five
compartments, each carrying exactly one of four answers. Read at the conservative end of every input,
at the hardest end of the burden prior, with every agent in the catalogue at full dose and before any
toxicity or survival gate — so this is a ceiling on what the catalogue can do, not a programme.

**Every cell is OPEN.** The table is not a menu of options; it is what every verdict is computed
under, so each row below is a thing that has to be closed.

| lineage | site | margin per day | commonest failing dog | mechanisms that dog pays for | agents still working |
|---|---|---|---|---|---|
| B lineage | body | −0.0374 | 1 in 41 | kinase spliced out, own asparagine, CD45 absent, complement brake | 6 |
| T lineage | body | −0.0329 | 1 in 29 | kinase spliced out, own asparagine, CD45 absent | 6 |
| myeloid | body | −0.0538 | 1 in 29 | kinase spliced out, own asparagine, CD45 absent | 5 |
| undifferentiated | body | −0.0329 | 1 in 29 | kinase spliced out, own asparagine, CD45 absent | 6 |
| all four | spinal fluid | −0.1227 | 1 in 3 | kinase spliced out | 1 |
| all four | brain tissue | −0.1227 | every dog | nothing it has to pay for | 1 |
| all four | front of the eye | −0.1227 | every dog | nothing it has to pay for | 1 |
| all four | back of the eye | −0.1227 | every dog | nothing it has to pay for | 1 |

Three structural facts come straight off it, and each is a different kind of problem:

1. **The body is the near miss.** It is short by a fifth to a third of the growth rate, and it takes
   three or four independent mechanisms in one dog to get there, which happens about once in thirty
   to forty dogs. Six agents are still working in that dog; the shortfall is that each is weakened,
   not that they are gone.
2. **Three compartments are reached by exactly one agent, and one agent can never clear anything.**
   Total-body irradiation is the only thing in the catalogue that reaches brain tissue or either eye
   compartment, and at the calibrated potency of one times the growth bar a single agent cannot
   exceed the bar by construction. These cells are open in EVERY dog and no resistance mechanism is
   needed to make them so. Closing them is an access problem, not a resistance problem.
3. **Counting agents is not counting independent mechanisms.** The spinal fluid has three agents,
   but two of them are the same drug in two formulations, so one mechanism — the activating kinase
   spliced out, in about one dog in three — removes two of the three at once. An agent list
   overstates a catalogue's independence wherever two entries share an escape set.

Checks run with this table, each from another line's finding:

- **What the solver consumes is what the ledger records, through the stated transformation.** On
  this line the two are not equal by construction, because a potency is recorded as a multiple of
  the growth bar and consumed as a rate per day, so a naive equality check would pass whatever
  happened. The test recomputes the consumed value from the recorded ones for every agent, every
  lineage and every compartment it has access to, and separately checks that a partial escape
  reduces the consumed kill by exactly the recorded fraction.
- **The fluid route is not credited with tissue reach, nor the reverse.** The intrathecal agent
  reaches the spinal fluid only; nothing credits it in brain tissue. Verified rather than assumed,
  because it is the inverse of the bundling fault this project keeps finding.
- **Radiation now carries its own access argument** (`access_radiation_no_barrier`) instead of
  borrowing `access_systemic` for the brain and the eye. The figure is the same and the argument is
  not: "blood-borne drug reaches tissue with no barrier" says nothing about the brain, and this
  project has already recorded one case of an access figure travelling on an argument that did not
  license it.
- **The open count is reported per lineage,** not only for the binding cell, because a mixture can
  hide a difference in the count while the binding cell barely moves.

The search is bounded by occupiability rather than by a step count: a mechanism set costing more
than the one-in-a-hundred floor allows cannot be a dog the programme is designed for, and cost only
rises as a set grows, so the search stops there. Without that bound it walks the whole lattice to
prove a negative.

## B.9 Three kinds of treatment effect, and the body closes by replacement (2026-12-31)

An agent's effect was a per-day kill whatever kind of thing it actually was. Two other lines
reported the consequence from opposite directions on the same morning: one converted a one-off
progression delay into a continuous kill and over-stated an agent elevenfold on a ten-year horizon;
another set a measured cure fraction to zero because no curve would fit nine dogs. New field
`Effect`, three values:

- **RATE** — a kill per day while the agent is given. Most drugs.
- **ONE_OFF_CLEARANCE** — one event with a measured probability of clearing the compartment. A graft
  from a tissue-matched littermate is the only agent in this catalogue with a measured result at the
  ten-year end of the question, and it is not a rate: either the donor marrow takes and holds, or it
  does not. Forcing it into a per-day kill would either discard the measurement or invent a rate.
- **CONDITIONING** — no therapeutic kill of its own; it exists to let another agent work. Whole-body
  irradiation in this disease's own canine series is conditioning for the graft. Its ACCESS is still
  recorded, because a photon has no barrier, and its TOXICITY is still charged wherever the beam
  lands.

**The route table changes shape.** The body is now answered by **CLEARED BY REPLACING THE
COMPARTMENT, 8 of 9 dogs measured** (PubMed, [DOI](https://doi.org/10.1111/vco.12820) PMID 35789057:
of nine dogs grafted in first remission, one died of its disease and eight lived past four years;
every dog that lived past two years lived past four). The remaining problem is entirely the
sanctuary sites — spinal fluid open at one mechanism in about one dog in three, brain tissue and the
front of the eye with **no therapeutic agent reaching them at all**, the back of the eye open on one
agent. That matches this disease's own recorded canine sanctuary relapse, which was in the olfactory
bulb and the cord with a tumour-free marrow.

**This is not yet a verdict.** The graft's own series carries 2 transplant-related deaths in 15, and
nothing is reported as closing until it is also survivable. The toxicity and net-survival gates are
the next module.

### Three figures that were in the model and were never read

Each was found by grepping for fields that only the validator reads — a check another line
recommended after the same fault there — and each had been standing in for a maximal assumption:

1. **The graft was defeated in every dog** by three escapes charged unconditionally, which
   contradicted the measured result sitting beside them: eight of nine dogs cannot live past four
   years if the graft fails in all of them. **A measured outcome bounds the escapes that were
   operating when it was measured.** The drugs given to prevent graft disease were running in those
   nine dogs, so they cannot be abolishing the effect that figure records; they are now a retained
   fraction of one, which is not optimism but a refusal to charge a cost twice.
2. **A figure for graft failure was already in the ledger and the escape never pointed at it.**
   Seven of eight dogs held long-term donor chimerism, so one in eight is the rate; the escape was
   charged to every dog. The duplicate entry written before noticing was removed rather than kept.
3. **A half-matched graft's escape was charged against a matched one.** Deleting the unshared
   tissue-type set is a fact about a HALF-matched graft, where the donor's T cells are aimed mainly
   at the set the donor does not share. A littermate graft has no unshared set to delete. The tag
   had been wired by name rather than by procedure. That escape is the reason not to use a
   half-matched donor — a finding about a class of agent, not a defeat of this one.

### The effector audit run in a third direction

Another line closed two brain cells with a checkpoint antibody acting through T cells, against the
precise escapes defined by losing what a T cell can read: citation, number and toxicity all sound,
only the pairing wrong. Both a mechanism-by-mechanism and an escape-by-escape audit pass that. Run
closure by closure here, testing the OUTCOME rather than the wiring — because an escape can defeat an
agent through its tag, through its position on a serial pathway, or by removing the antigen, and only
the first is visible in the agent's own vulnerability set — it found two genuine gaps and four pairs
that need a stated reason. The reasons are in `tests/test_blood_effectors.py` and the test fails on
any pair that has neither a defeat nor a reason. The two gaps: the targeted radio-antibody kills by
the same ionising damage as the beam and now carries the same p53 dependence, and an antifolate is
handled by efflux transporters and now carries that. One apparent gap was not one — the kinase
inhibitor is defeated by a drug-site mutation and by a downstream bypass through its POSITION on a
serial pathway rather than through a tag, which the outcome test sees and a wiring test would not.

## B.10 What each drug costs, charged to the organ it injures — and the growth bar answered (2026-12-31)

Fourteen canine figures sourced for what the treatment costs, each charged to the organ it
injured and each carrying, on its face, the exposure its rate was measured at. All PubMed, all
verified through the connector. None is a measurement in this disease: the whole toxicity layer
is transfers and class assumptions, and the measured-in-this-disease count stays at 50 of 150.

**The exposure unit is a declared field, and it has to be.** Four lines of this project have now
compounded a whole-course count over its own cycles, the largest of them nineteen times over, and
in every case the harm stopped binding once it was fixed. The clearest case here is the bladder
figure: sterile haemorrhagic cystitis in 2 dogs of 81, **across 252 doses**. Charging that per
dose charges about three times the measured whole-course harm. `Harm` therefore declares both the
exposure (once over a course, per cycle, per dose, conditional on reaching a state) and the
denominator (dogs, eyes), and a guard cross-checks both against the ledger entry's own unit.

**The guard caught something on its first run, which is the point.** The eye figure's unit was
"share of eyes", and a dog has two. A share of eyes is not a share of dogs. The conversion is now
the chance that at least one of two eyes is injured, which is **worse** than the per-eye figure,
not better — 0.636 becomes 0.868. Four guards on another line of this project passed everything
because their patterns matched nothing, which looks exactly like a guard that works, so every
guard here ships with a planted fault it fails on.

### The delivery lever, measured properly for once

Sterile haemorrhagic cystitis from the same drug at the same total dose:

| how it was given | dogs affected | source |
|---|---|---|
| whole dose in one day, no diuretic | 24 of 219 (11.0%) | PMID 24050570's own comparison |
| whole dose in one day, with furosemide | 2 of 81 (2.5%) | [PMID 35195711](https://doi.org/10.5326/JAAHA-MS-7169) |
| **same dose divided over three days, no diuretic** | **0 of 57** | [PMID 24050570](https://doi.org/10.2460/javma.243.7.1025) |

and the remission rate held at 47 of 57 (82%). The harm is a property of the **schedule**, not of
the molecule: peak urinary acrolein is what injures the lining, and dividing the dose lowers the
peak without lowering the area under the curve that does the killing. This is what the project's
standing instruction to search the delivery axis is for, and it is the clearest instance the line
has.

### The gate bites

Share of dogs injured, over the whole course, read at each figure's unflattering end, combined
within an organ as independent chances of being injured (two drugs injuring one organ in one dog
is one injured dog, not two):

| organ | every agent that exists today | which agents |
|---|---|---|
| gut | **0.654** | cytarabine infusion |
| marrow | **0.504** | cytarabine 0.346, the backbone 0.242 |
| heart | 0.154 | the anthracycline |
| liver | 0.154 | cytarabine infusion |
| bladder | 0.139 | the alkylating agent |
| whole body | 0.041 | the enzyme |

Against a one-in-three serious-event budget over the whole course, the gut and the marrow are
both over. Adding the eye agent takes the eye to 0.868. **So nothing here is reported as closing
yet**, and the two organs over budget are the next thing the dose search has to resolve.

**Fourteen of twenty agents have no canine harm figure at all.** Before this pass every one of
them contributed nothing to the budget, which is the most generous assumption available and would
have made the gate meaningless. They now carry a class assumption, labelled as one in code, set
at the measured whole-course serious-event rate of the canine four-drug protocol at **escalated**
doses, with its range running to the highest whole-course haematological rate measured on the
line. That follows the project's rule: an unmeasured side-effect rate is never swept flat,
because a flat prior is generous rather than neutral.

### Harm and death are now read in every dog, not in the median one

`MUST_HOLD_IN_EVERY_DOG` held KILL, ACCESS and DUTY: a programme has to work in every dog, not
the median one. The mirror was missing. A harm read at the median dog understates what the
programme costs, and that is the same fault. The case that found it: the anthracycline's heart
figure is 4.0% over 494 dogs, but **15.4% in breeds predisposed to dilated cardiomyopathy against
3.0% in the rest** — a real split between dogs, measured in one series, which the verdict reader
would have taken at its centre because the spread is honestly between individuals. This line's
case does not specify a breed. HARM and MORTALITY now read at the unflattering end too, and the
anthracycline's heart cost went from 4.0% to 15.4%.

### Deaths have their own ledger, conditioned and never averaged

- **The transplant's two deaths in fifteen were both in dogs NOT in remission at transplant.** Of
  the nine grafted in first remission the series records no transplant death. Charging 2 in 15 to
  a first-remission dog contradicts the series it comes from. The honest figure is that group's
  rule-of-three bound, 3 of 9 = 33%, which is far **worse** than 2 in 15 — so conditioning here
  costs the programme rather than flattering it.
- **Death from febrile neutropenia is 8.5% ONCE ALREADY FEBRILE AND NEUTROPENIC** (6 of 70,
  [PMID 22998454](https://doi.org/10.1111/vco.12001)), so the programme's risk by that route is
  the chance of reaching the state times that number. Charging 8.5% to every dog would be wrong
  by whatever factor the neutropenia rate sits below one.
- **Death from the tumour coming apart is worse when the drug works better.** Two of 37 dogs died
  of massive tumour breakdown on the enzyme and one of clotting, while four healthy dogs given
  thirty to forty times the dose had no significant toxicity ([PMID 3567863](https://doi.org/10.1002/1097-0142(19870615)59:12%3C2011::aid-cncr2820591207%3E3.0.co;2-m)).
  What kills is the tumour dissolving, not the enzyme — and a leukaemia carries its burden in the
  blood and marrow, where a nodal lymphoma does not. A floor, and a first-dose cost rather than a
  per-course one.

### An agent is credited only for as long as it is given

The anthracycline's heart harm was measured at a median cumulative 120 mg/m², which at the
standard 30 mg/m² is four doses, every third week: **84 days of a 105-day course**. Past that
neither its harm figure nor its kill figure is the one that was measured, so it stops while the
rest of the programme carries on. The course is cut at every such point and the surviving agents
are combined **inside each piece**, because kills combine at a point in time and not over a
course; adding each agent's own integral would assume full addition however the additivity
exponent was set.

The course length itself is now sourced — 15 weeks, the length of the canine protocol the dose
escalation cohort was given — in place of the 180-day placeholder that said on its face it was
one.

**What the arithmetic says.** Eradication needs 25.33 natural logs. In the hardest dog it has to
work in, the best programme of agents that exist today delivers 14.58 logs at the body while the
disease regrows 17.27, so the net is **negative** and no length of course fixes it. That is
consistent with the 56-day median relapse this line's growth bar was derived from, and it is the
reason the body's answer rests on replacing the compartment rather than on killing through it.

### The growth bar: answered, and the answer is structural

Another line of this project, which carries kill as a multiple of growth exactly as this one
does, found that a faster-growing tumour cleared **more often** than a slow one in that design —
0.752 against 0.531 — because the absolute kill scales with growth. This line has both halves of
that shape at once: one bar of 0.1645/day across all four strata, derived from one cohort's
regrowth interval, with every agent's potency a multiple of it. Measured here rather than
assumed:

- **Doubling the growth bar changes the answer in 0 of 60 cells** (three programmes × four strata
  × five compartments). The bar multiplies the kill and the regrowth alike, so it cancels from
  the sign of the margin — and the sign of the margin is what OPEN and CLOSED mean. **A shared
  bar across four strata therefore cannot hand any stratum an easier verdict.** A test asserts
  this, so that the day an agent with an absolute per-day rate is added, it fails and says the
  bar has become load-bearing.
- **The other half is not cancelled.** Eradication compares a bar-scaled quantity, logs removed
  less logs regrown, against a bar-free one, the logs the burden needs. The net scales exactly
  linearly with the bar — −0.67, −1.34, −2.69, −5.38, −10.76 at a quarter, a half, one, two and
  four times — while the 25.33 needed does not move. So a faster bar **does** flatter eradication,
  and it is masked today only because no programme has a positive margin at the body. The guard
  is in place before that changes rather than after.

**The horizon, stated both ways.** Ten years is a conservative test for cure, not a prediction of
ten more years of life; the reachable form is no recurrence for the rest of the dog's life. On
this line the two statements coincide, because at 0.1645/day a remission held for ten years
allows fewer than one surviving cell. The transplant evidence is read at four years, which is
what its series followed: every dog alive past two years was alive past four.

## B.11 Nothing is charged zero because nobody looked (2026-12-31)

A line of this project reversed its own headline on a defect this line had too: **an agent can be
charged nothing at all because no harm figure was ever sought.** Its infused killer cells carried
almost the whole programme's depth with no harm entry, and the figures were in the *same paper*
as the kill, toxicity being that trial's primary endpoint. Charged, treatment mortality went from
0.8% to 13% and the programme fell behind standard care.

Here the same check found that **the three class assumptions written an hour earlier were read by
nothing.** Writing the guard is not running the guard; writing a class assumption is not charging
it. Every one of the twenty agents now carries a harm, charged to a named organ, and the suite
fails where one does not — absent no longer reads as zero. Also wired: the intrathecal seizure
figure (1 of 112 dogs), and the transplant's own deaths.

A second check: no HARM or MORTALITY entry in the ledger may be unread. The only ones allowed to
be are the disease's harms at presentation, which are the state the dog starts in rather than
anything the treatment does.

### Choosing the schedule, and not taking the flattering half of a disagreement

The alternatives are recorded rather than deleted, so what was not chosen is visible:

| agent | schedule chosen | its cost | alternative | that cost |
|---|---|---|---|---|
| alkylating agent | dose divided over three days | **0.023** | one day, no diuretic | 0.139 |
| alkylating agent | dose divided over three days | **0.023** | one day, with furosemide | 0.056 |
| anthracycline | the 494-dog series' figure | **0.154** | the 133-dog one-hour-infusion series | 0.045 |
| eye agent | the intensive induction | **0.864** | seven injections in all | 0.230 |

The bladder choice takes the better schedule, because 0 of 57 at the same total dose with the
remission rate holding is strictly dominant. **The heart choice takes the worse figure on
purpose**: the 494-dog series found no association between infusion duration and clinical
cardiotoxicity, so the two series disagree, and using the lower one would be choosing the
flattering half of a real disagreement. The eye figure is read at its intensive end because the
schedule has not been chosen yet and choosing it is the dose search's job.

A zero count is carried as a bound, never as zero: 0 of 57 reads as 2.3%, not nothing. That was
worked out on this line for efficacy counts and applies to harm counts identically.

### The gate, with everything charged

| organ | the backbone | everything today | everything, near-future included |
|---|---|---|---|
| marrow | 0.504 | **0.886** | **0.951** |
| immune defence | — | **0.811** | **0.964** |
| gut | — | 0.654 | 0.654 |
| eye | — | — | **0.982** |
| liver | — | 0.154 | 0.447 |
| heart | 0.154 | 0.154 | 0.154 |
| whole body | 0.041 | 0.041 | 0.041 |
| nerves | — | 0.039 | 0.039 |
| bladder | 0.023 | 0.023 | 0.023 |

**So "give everything" is not an answer on this line, and that is now a measured statement rather
than a caution.** Against a one-in-three serious-event budget over the whole course, the maximal
programme injures the marrow in 95% of dogs and immune defence in 96%. Even the four-drug backbone
alone is over, at 0.504 in the marrow. Three of the four heaviest organs are carried by agents on
a class assumption rather than a measurement, which is where the next sourcing pass should go.

What this does **not** yet say is which smaller programme fits. That is the dose search, and it is
the next module: the loads are linear in dose and so is the kill, so it is a constrained
optimisation and not a search over combinations.

## B.12 Where the backbone's own effect went (2026-12-31)

The sharpest question asked of this design, and it comes from another line that found the same
shape: **where kills are counted against a growth bar taken from a treated arm, the backbone's own
effect is credited to neither side, or to both.**

This line's bar is 0.1645/day, derived from a regrowth interval of 56 days measured in dogs who
were **on the four-drug protocol throughout**. So the bar is not an untreated growth rate. It is
the rate at which the disease came back *in spite of* the backbone. Every potency is then entered
as a multiple of that bar — the backbone's own four drugs included.

**The split is not identifiable.** One cohort gives one equation, observed regrowth = true growth
− what the backbone was doing, with two unknowns. No canine cohort of this disease reports an
untreated regrowth interval, and the 7.5-day untreated survival figure is a survival time, not a
regrowth rate, so it cannot close the system either.

Both readings, at the body, in the hardest dog:

| reading | true growth | backbone credited | margin | net logs |
|---|---|---|---|---|
| the observed regrowth **is** the growth (the cohort gets the credit) | 0.1645/day | 0.1472/day | **−0.0173/day** | −2.69 |
| the backbone was doing what the model credits it with (the drugs get the credit) | 0.3117/day | 0.1472/day | **−0.1645/day** | −18.15 |

**The margin is not invariant, and the difference is exactly the backbone's own credited kill.**
Reading one — which is what this line has been computing — is the flattering one, by a factor of
about ten in the margin. That is the second time in one day the growth bar has turned out to be
read in the flattering direction.

**What it does and does not change.** Swept across the whole range, as the share of true growth the
backbone was cancelling, the net runs −2.69, −6.48, −12.40, −22.96, −47.10, −158.11 logs against
the 25.33 eradication needs. So **the conclusion survives the unidentifiability in the direction
that matters**: the backbone falls short at every share and only gets further short. What the
unidentifiability forbids is the opposite claim — under the flattering reading a −0.017/day
shortfall reads like a near miss that a small addition would close, and it is not one.

This is reported as a range with its direction named, not resolved, because resolving it would
mean choosing one of two readings the record cannot separate.

## B.13 — The net-survival gate, the joint sweep, and an agent that was scored as a kill and is not

Three things landed together, and the first two are the line's first complete verdict.

**The gate is net survival against standard care, at every horizon, and every programme fails it.**
A treatment death is paid on day zero; a benefit accrues over months. Scored at one late point —
which is how this line and two others read their programmes until now — that shape is invisible.
Scored on the whole curve, the four-drug backbone is **18.4 points behind standard care at day 30**
(50.1% alive against 68.5%), everything-today and everything-including-near-future are **27.1 points
behind**, and all three are worst at the earliest horizon. Whole-course treatment death runs
**0.269 for the backbone and 0.512 for the larger programmes**. `survivable()` returns
`passes: False` for all three, in every stratum.

The dominant term in that death figure is not a drug's organ toxicity. It is the asparaginase
tumour-lysis and clotting mortality, 3 of 37 dogs, read at the unflattering end of its own interval
(0.221) because MORTALITY now sits in `MUST_HOLD_IN_EVERY_DOG`. That is one agent, measured in this
disease's own drug set, carrying more than half the backbone's whole-course death risk.

**Which part of the comparator is measured, and which extrapolated.** The near end is measured: a
55-day median in 36 dogs. The far end is extrapolation, because the two-year and four-year horizons
sit beyond the longest dog in that cohort — but it is *anchored* extrapolation, not a guess: 0 of 36
dogs lived past 300 days, and the assumed exponential puts 2.3% past that point, which is consistent
with 36 dogs. The consequence matters more than the caveat: a near-zero comparator at two years
makes the late gate easy, so **this line's gate binds at day 30 and not at ten years** — the
opposite end from where a sibling line found its comparator six to eight times too easy. Nothing
here passes by being compared against a vacuum.

**The joint sweep: 4,000 draws over the two bounded unknowns, 0.000 clears and 0.000 margin-positive
for all three programmes.** The dominant unknown is the remission depth, which spans four orders of
magnitude; neither end of it rescues anything. Drawing the two priors jointly (the detection
threshold once, then the residual from it) and drawing them independently give the same distribution
*to the digit* — median 227.2 days of killing needed at one bar, ends 143.7 and 485.2. That was
predicted to differ and does not, and the reason is worth carrying: **this line's depth prior is
written as a RATIO to the shared threshold, so the threshold has already been factored out of it.**
A second unknown expressed as a ratio to a shared term cannot double-count that term; one expressed
as an absolute residual must. That is a property of how the prior was written, not luck.

The same construction answers the sampling fault a sibling line found, where a fast tumour's drug
effect was scored against a slow tumour's growth: here the kill *is* a multiple of the bar, both
sides of every margin are multiplied by **the same draw's bar**, and the bar factors out of the sign
of the margin entirely. A test reproduces the sweep's arithmetic from one draw and fails if either
side ever reads a second bar.

**An agent was scored as a kill and is cytostatic.** The receptor-kinase inhibitor's canine record
is dominated by stable disease, not response: partial response 20.7% against stable disease 48.3% in
36 dogs ([PMID 31977135](https://doi.org/10.1111/jvim.15706)); stable disease outnumbering response
in every tumour type of an 85-dog series (PMID 22236194); and, decisively, **no complete or partial
responses at all with 60% of dogs stable** in one series
([PMID 39330809](https://doi.org/10.3390/vetsci11090430)). Against that sits a measured negative:
3 of 17 dogs stable in measurable metastatic disease, the rest progressing (PMID 28621057). An agent
that holds tumours still while shrinking none is cytostatic, and no amount of it is cytotoxic.

So `Effect` has a fourth kind, `ARREST`, and the inhibitor carries it. **Killing subtracts from a
rate; arrest multiplies it.** The two cannot share one term. Arrest lowers a bar that every route
and every site share, so it helps every margin at once — and it can never take a rate below zero, so
on a line whose question is explicitly whether the disease goes below one cell, **it contributes
nothing at all to the verdict, however good it looks on a scan.** It is carried at its unflattering
end, which for an unsigned 0–0.60 prior is zero, so reclassifying it moved no number on the line;
what it removed is a claim the line was not entitled to make. The reverse fault is the one a sibling
line found: an arresting agent scored through a kill term against a shrinking baseline comes out
*negative*, and an agent that removes most of a growth rate is then credited with nothing.

**Also in this pass:** the three epsilon guards sitting in denominators are gone. A `max(x, 1e-9)`
in a denominator turns a degenerate input into an enormous flattering number, silently. They raise
now, and a test greps the modules for the pattern. The rule, stated once: **a caught numerical
failure may set a flag; it may never set a parameter.**

## B.14 — The agent that was buying nothing, and what would have to be true

Two things, and the first is the only change so far that moves the binding constraint.

**An agent carrying more than half this programme's death risk has a measured increment of zero.**
The asparagine-depleting enzyme carried the catalogue's shared potency multiple, which is pinned to
the *whole backbone's* remission rate — so the model credited it with a kill that no measurement had
ever attributed to it individually. The increment has in fact been measured, in dogs, in the
cleanest removal experiment in the canine record, and it was an accident: in 115 dogs on an
identical CHOP backbone, 31 went without the enzyme because **the manufacturer rationed it at
random**, which makes the comparison quasi-randomised and free of the indication bias that ruins
retrospective drug comparisons. First remission 206 days with it against 217 without (p=0.67);
survival 310 against 308 (p=0.84); response 89.3% against 87.1% (p=0.75); complete response 83.3%
against 77.4% (p=0.59); toxicity and treatment delays alike. The authors' own conclusion is to
reserve the enzyme for relapse
([PMID 16231719](https://doi.org/10.1892/0891-6640(2005)19[732:dlieot]2.0.co;2)).

Independently, the modern canine tumour-lysis series finds the syndrome **strongly associated with
the initial administration of that same enzyme** — 5 of 24 dogs with laboratory tumour lysis and 2
of 24 clinical, with no difference in outcome
([PMID 41742550](https://doi.org/10.1093/jvimsj/aalaf088)). So the risk attaches specifically to the
agent whose benefit cannot be detected.

Removing it:

| | with the enzyme | without it |
|---|---|---|
| whole-course treatment death | 0.269 | **0.061** |
| worst gap against standard care | −0.184 at day 30 | **−0.042 at day 30** |
| net logs against the 25.33 eradication needs | −2.69 | −13.74 |

The kill given up is the kill the model *assumed*. Under this project's own grading that is not an
absence of data, it is a number whose basis is **contradicted**, which is one of the only two things
that count as genuinely open. The increment is carried as a FLOOR rather than an equality for a
stated reason: this is nodal disease, and the auxotrophy the enzyme exploits is more pronounced in
lymphoblasts than in mature lymphoma cells, which is why the enzyme is a cornerstone of human acute
lymphoid leukaemia and an optional extra in lymphoma. So in *this* disease the increment could exceed
zero — but it cannot be assumed to, and the prior runs from the measured zero to the full catalogue
multiple with the gate reported across all of it.

Tumour lysis also had **no organ** on this line until now: it was carried only as a death, so a dog
who survived it was charged nothing. It is now charged to the kidney, once per course rather than
per dose, because the canine association is with the *first* administration — when the burden is
largest and has never been reduced. That makes it a schedule question as well as a drug question,
the same shape as this line's bladder finding. And a mechanistic note with a direction attached:
**dogs express hepatic urate oxidase, which humans have lost**, so a dog converts urate to soluble
allantoin — a canine case of this syndrome shows allantoin crystalluria, not urate
([PMID 26437206](https://doi.org/10.1111/vcp.12296)). A human tumour-lysis mortality is therefore a
*ceiling* for the dog on the urate pathway, and the canine syndrome has to run through phosphate,
potassium and clotting instead. Which is exactly how the canine series describe it, and why the
enzyme's death figure here reads "tumour breakdown **or clotting**".

**What would have to be true, instead of how often the present answer fails.** A sweep that returns
0 of 4,000 is a strong result and a useless instruction, so the crossover is now solved rather than
sampled. At day 30 — the horizon where every programme is furthest behind, because a death is paid
on day zero and a log of killing is not — **the two programmes fail for opposite reasons, which one
gate had been hiding:**

- The four-drug backbone draws level **only at zero deaths**. Its benefit over standard care at that
  horizon, before any death is charged, is exactly **0.000**. The entire deficit is its death risk.
- Everything-today *does* buy something — benefit 0.164 before deaths — but pays 0.512, so it has to
  shed **0.319 of whole-course mortality** to draw level. That is a target, and it is the first
  number on this line that says what would have to change.

**A qualification on the arrest finding, proved rather than asserted,** because importing another
line's fix here would have been wrong. Where a kill is carried as a multiple of the growth rate,
κ = k/g, the equation of motion is d(ln N)/dt = g(1 − Σκ), so an arrest of fraction *a* and a kill
of rate *k* reach the margin through the same dimensionless κ and are indistinguishable *at the
level of the margin*. That is precisely why reclassifying the cytostatic agent moved no number here:
it is a property of the construction, not a coincidence. What survives the equivalence is the
**ceiling** — an arrest cannot exceed 1.0, so no stack of arresting agents can take a margin past
the growth rate. This line has exactly one survival-derived potency, the second independent
derivation of the backbone's credited kill (treated median 55 days against untreated 7.5), and at
κ = 0.864 it sits below that cap, as a survival-ratio κ must.

## B.15 — Which rates a ceiling flatters, and why one bar across four strata is safe here

Two checks a sibling line's failures prompted. Both come out in this line's favour, and the reason
is structural rather than lucky, which is the part worth keeping.

**One bar across four strata cannot produce a negative kill here.** Another line spent each implied
kill at its own site's bar and got negative kills, which exposed that the bar had been *scaled* for
that site rather than derived from its cohort. This line applies 0.1645/day to all four strata from
one derivation, and warned itself about that in B.3, so it is the right fault to look for. It cannot
arise: every potency on this line is a **dimensionless multiple of the bar**, never an absolute
per-day rate, so it rescales with whatever bar it is spent at and a positive multiple stays positive
in every stratum. All 17 rate-carrying agents use one of three keys and all three are bar multiples;
a test now fails the moment any agent carries an absolute rate, which is when the immunity would
end. The price of that immunity is real and already recorded: potency cannot discriminate between
agents on this line at all. What discriminates is reach and escapes.

**One of the two derivations of the backbone's own kill is capped by construction, and it is the
high one.** An estimator of the form κ = 1 − T₀/T is bounded above by 1.0 whatever the drug does, so
any effective treatment lands near the top of such a band and its position within the band says
nothing about the agent. The survival-ratio derivation sits at **κ = 0.864**, which is 86% of a
ceiling it could never pass — so that high value carries no confidence, and it is kept because the
*disagreement* between the two derivations is informative, not because 0.864 measures anything. The
response-derived reading, **κ = 0.472**, is not capped: it comes from the remission depth and the
regrowth interval, and nothing in that construction forbids a share above 1.0, so a value below 1.0
there is a finding rather than a boundary. The uncapped reading is the lower of the two.

The only thing bounding the potency multiple from above remains the 0-of-6 single-agent cohort: no
single agent in this disease cleared it.

## B.16 — The audit that answers "is it covered" by running

`src/canine_dsp/blood_standard_audit.py`. Entry points, with `PYTHONPATH=src`:
`blood_standard_audit.failing()`, `wrongly_reported_as_gaps()`, `the_verdict()`,
`caveat_consumption()`, `the_inert_caveats()`.

**What is open is exactly two things, and neither is an absence.**

1. **The credited kill of the asparagine-depleting enzyme — CONTRADICTED.** The agent still carries
   the catalogue's shared potency multiple inside the backbone regimen. Its increment over that
   same backbone has been measured in 115 dogs in a quasi-randomised removal and came out at
   nothing on every endpoint. The measurement exists and disagrees, which is the second of the two
   kinds of genuine failure. What would have to change: give the agent its own potency key bounded
   by the measured increment. The ledger entry and the enzyme-free regimen both exist; what has
   not changed is which regimen the headline reads.
2. **The upper bound on the potency multiple — THIN.** The only thing bounding every agent's kill
   from above is one cohort of 6 dogs in which no single agent produced a response. A bound from
   n=6 cannot tell a multiple of 1 from a multiple of 3, and every agent shares that multiple. It
   is listed as failing rather than transferred because *no transfer has been written for it* —
   there is a calibration that reproduces 6 of 7 in-disease response rates at 1.0, and no argument
   on the record for why this disease's agents should sit at any particular multiple.

**Six things may not be called open under any phrasing**, because a written transfer or a
derivation stands behind each: no per-day kill measured in a dog with this disease (DERIVED, from
the in-disease response rates); the unmeasured remission depth (DERIVED — it is the dominant
unknown, with a stated prior and a 4,000-draw sweep, so naming it is naming the method); the growth
bar not being an untreated rate (DERIVED, and its consequence is computed — it cancels from the sign
of every margin); the escape prevalences without canine counts (CLASS ASSUMPTION, each from its own
taxon at the highest value, labelled in code); the single programme across four strata (CONVENTION,
a decision on the face of the record, and structurally safe); and the cytostatic agent's arrest
fraction (TRANSFERRED, read at zero, so it contributes nothing already).

**A caveat is graded by recomputation, not by its label.** Each input is moved to its centre and
every verdict number re-read. Two are load-bearing — the doxorubicin heart figure and the
tumour-lysis harm. Two are inert: the arrest fraction, inert *by design* at its floor of zero, and
the enzyme increment, **inert because it is not yet wired into the catalogue — which is precisely
what `failing()` reports.** A test asserts that inertness, so wiring the increment fails the suite
and forces the open item to be re-graded in the same change.

One finding about the probe itself, recorded rather than quietly fixed. Its first version read two
numbers, the treatment death and the worst survival gap, and declared all four caveats inert. That
was an artefact of the probe: **a harm moves an organ load, not a death, so a probe that reads no
load cannot see a harm caveat at all.** It is the same defect in miniature that the function exists
to catch — an audit reading a subset finds the record innocent of whatever the unread fields
contain.

## B.17 — The front of the eye, and whether one calibration is being counted many times

**The front of the eye had no therapeutic agent, and the reason was a search that stopped at the
concept.** Only radiation reached it, and radiation is conditioning, so it carries no kill. No
cytotoxic has an anterior-chamber measurement in a dog with this disease — which under this
project's own rule is not a gap but a question asked in the wrong words. The operational question
is whether the **blood-aqueous barrier is tighter than the blood-brain barrier in a dog**, and the
way to answer it is to measure both in the same animals. Someone has, for another drug class: in 5
healthy dogs on oral voriconazole, **cerebrospinal fluid, aqueous humour and synovial fluid were all
13–30% of the concurrent plasma concentration**, reported together and inside one band
([PMID 25691353](https://doi.org/10.1111/jvp.12208)). The front of the eye is not a tighter
compartment than the spinal fluid in this species.

What transfers is **the ratio between two compartments, not an absolute fraction** — an absolute
fraction is a property of the molecule, while the ratio is closer to a property of the barriers.
Voriconazole is small, lipophilic and designed to penetrate, so its 13–30% says nothing about a
hydrophilic cytotoxic; what it says is that the two barriers hold the same drug at the same
fraction. Carried UNSIGNED and read for a verdict at the unflattering end of the band the series
itself permits (13/30 = 0.43), because nothing establishes that another molecule class divides
between the two compartments the same way — an actively effluxed cytotoxic could do worse in the
eye, and the ciliary epithelium is a secretory barrier as the choroid plexus is. The rodent
literature has far more anterior-chamber ratios and is deliberately not used: a measurement in both
compartments, in the dog, in the same dogs, outranks any inference into one of them.

So cytarabine by infusion — the one agent with a **measured** canine spinal-fluid access, 0.62 —
now carries a DERIVED anterior-chamber access of 0.62 × 0.43 = **0.269** for a verdict. The site it
opens is reported as derived, never as measured.

**Is one calibration being counted many times?** A sibling line carried one measured killing rate on
three agents and summed it three times, overstating a programme up to fivefold. This line's potency
is a *shared* multiple by design, so the fault is available here in its worst form: 47
agent-compartment pairs read the same key. What prevents it is not the ledger but **the route
search** — a verdict is read against the worst occupiable route, and the escapes on that route strip
the catalogue to three or four agents, which is why the all-agents programme and the four-drug
backbone return the identical −2.689. A test now pins that, because the protection is structural and
invisible: if the route search ever stopped stripping, the all-agents programme would begin adding
the same measurement seventeen times.

**At winner-takes-all the net is exactly zero**, and that is an arithmetic identity rather than a
bug: the combination equals its strongest member, this line's strongest member sits at exactly 1.0
times the growth bar, so it cancels growth over the course and delivers nothing beyond it. The model
and the only upper anchor on the line agree — 0 of 6 dogs responded to any single agent in this
disease.

A latent bug was found while checking that and fixed although it changed no number here: the naive
(Σv^q)^(1/q) returns **0.0** for q = 50 when every v is below 1.0, which reads as "these agents
deliver no kill at all" where the intended answer is "credit only the strongest". A
conservative-looking wrong number is still wrong.

## B.18 — The organ budget: which value it is, and that a missing one cannot pass

**This line's cap is the user's stated one serious event in three, 0.3333, not a looser house
value.** It is now on the face of the record because a sibling line codes the same cap at 50%, and
since every load is a measured trial rate divided by the cap, the looser value sits under every
margin in the favourable direction. Checked and stated rather than assumed.

**The organ budget binds here, on every programme, including the four-drug standard protocol.**

| programme | heaviest organ | load | holds against 1 in 3 |
|---|---|---|---|
| four-drug backbone with the enzyme | marrow | 0.504 | no |
| the same backbone without the enzyme | marrow | 0.504 | no |
| every agent that exists today | marrow | 0.886 | no |
| every agent, near-future included | eye | 0.982 | no |

So this line fails **both** gates, not one: the whole-course organ budget *and* net survival at day
30. And the enzyme removal, which is the one lever that moves mortality, does **not** move the
marrow load at all — that agent's harm is renal and lethal, not myelosuppressive. The two failures
need different answers.

**A missing budget used to make the gate pass.** `survivable` read the key only if it existed, fell
back to `None`, and then treated `None` as "the budget holds". Deleting or renaming the budget would
have turned the organ gate into a no-op with every test still green. That is the rule this line
wrote in B.13 — a failure handler may set a flag and may never set a parameter — in its worst form,
because here an *absent* input decided a verdict in the favourable direction. It raises now, a call
that consulted no harm table raises too, and a test asserts both.

## B.19 — The transplant scored as a one-off, and a correction to B.14

**The graft programme is the first thing on this line with a real long-run benefit, and it fails at
one horizon only.** Scored as the one-off it is — not as a rate — the four drugs without the enzyme,
followed by conditioning and a matched graft in first remission:

| horizon | programme alive | standard care | difference |
|---|---|---|---|
| day 30 | 0.532 | 0.685 | **−0.154** |
| day 90 | 0.422 | 0.322 | +0.101 |
| day 180 | 0.357 | 0.103 | +0.253 |
| 2 years | 0.326 | 0.000 | +0.326 |
| 4 years | 0.326 | 0.000 | **+0.326** |

A third of all dogs alive at four years where standard care has no survivors at all. The failure is
entirely front-loaded mortality at day 30, so which reading of the transplant's own death figure
closes that gap is decidable: the programme must hold whole-course death at or below **0.193**, and
everything except the graft already costs 0.061.

- This line's figure, the rule-of-three bound over the **nine** dogs actually grafted in first
  remission: 0.333 → whole-course 0.374. **Fails, by 0.181.**
- The same bound over fifteen minus the two who died: 0.231 → whole-course 0.278. **Still fails** —
  and it is not admissible anyway, see below.
- A flat zero: passes, and a cohort with no events does not score zero.

So the graft is not rejected by a shadow price or by a cap it never met. It is rejected on risk and
benefit measured in the same currency, with the amount it misses by stated. It also fails the organ
budget — marrow 0.733 against one in three — which no reading of the mortality touches.

**Which direction conditioning moves the transplant figure**, which this line had recorded as "a
conditioned figure, never one rate" without saying which way. Both deaths were in dogs not in
remission, and every programme here grafts in remission, so conditioning moves the *point estimate*
down, to zero, and moves *what a verdict may read* up, to the rule-of-three ceiling. The two
movements are opposite and only the second reaches a verdict.

**A warning about that denominator.** The conditioned cohort is **not** the fifteen minus the two who
died. Defining the group by removing the events guarantees zero events and understates the ceiling —
it is circular. The honest denominator is the number actually grafted in first remission, which the
series reports as nine: the same nine of whom eight were alive past four years. Three over nine, not
three over thirteen, which is why this line's figure is the harsher of the two. Both denominators
are now in the ledger, the second explicitly marked as carried only to be refuted.

**And a correction to B.14, which overstated the enzyme result.** That section reported the
increment as a *measured zero* carried as a floor. That confuses "nothing significant in 31 dogs
against 84" with "no effect", and only the first is supported. At those numbers, with essentially
every dog relapsing so events are about 115, a log-rank comparison resolves a hazard ratio of about
**1.80** (Schoenfeld, two-sided 0.05, 80% power, allocation 0.73/0.27). The backbone cancels 0.4723
of the growth rate, so its net growth is 0.5277g, and an increment only becomes visible once
removing it raises net growth by that factor — which takes an increment of **0.423 of growth**. The
study therefore bounds the enzyme's contribution at 0.423 and says nothing below it.

What survives, and it is still decisive: this line's model credits that agent at **0.64** of the bar
on the route a verdict reads, which is *above* the bound, in the range where the study did have
power. So the model's figure is contradicted and the repair is to **cap the agent at the detectable
bound, not to zero it**. The entry is now a CEILING of 0.423 rather than a floor of nil, and a test
fails if the model's credited value ever drops below the bound, because at that point the agent
stops being contradicted and has to be re-graded. The harm side is untouched: the death risk is
measured directly and remains the largest single term in the programme.

Checked at the same time, from a sibling line's artefact: nothing in this survival layer captures a
ledger value at import. `EPISODES` stores keys as strings and resolves them at call time, which is
why the caveat probe's overrides demonstrably move numbers. One mislabelled episode was found and
fixed in passing — the transplant death carried the enzyme's description.

## B.20 — The transplant paper read directly, and a correction to B.19

B.19 said no admissible reading of the transplant's mortality closed the day-30 gap. **That was
wrong, because the denominator was wrong — twice — and the correction changes the verdict from a
rejection to a candidate.**

Read from the paper rather than from this line's note of it
([PMID 35789057](https://doi.org/10.1111/vco.12847)): 15 dogs transplanted at four facilities,
retrospectively. **Five had relapsed before transplant**, and **two of those five died in hospital**.
The group every programme here transplants under is therefore **the ten who had not relapsed**, among
whom **nobody died in hospital**. One of the ten died soon after discharge of a presumed gastric
dilatation-volvulus, which is why the paper's own cure rate of 89% is 8 of 9 rather than 8 of 10.

Both of this line's earlier denominators were wrong in the same way, one step apart. Fifteen averages
over five dogs who were never in the condition. Nine takes the ten and removes the dog who died —
defining a cohort by excluding its event, which guarantees zero events. The honest denominator is ten.

| reading of the ten dogs | transplant death | whole-course | day 30 |
|---|---|---|---|
| zero-event ceiling, 3/10 (what this line reads) | 0.300 | 0.343 | fails |
| point estimate counting the volvulus, 1/10 | 0.100 | 0.155 | **passes** |
| ceiling over nine (not admissible; the paper's own headline denominator) | 0.333 | 0.374 | fails |

**The two defensible readings disagree, and saying so is the result.** B.19's claim rested on the
argument that a cohort with no events does not score zero — true, and it does not apply to 1 of 10,
which is a point estimate with a real event in it. Read at the unflattering end, as mortality must
be, the ceiling governs and the programme still fails by 0.150 of mortality. But it is now a
**candidate failing one gate on one reading of ten dogs**, not a rejection.

**And the rule that goes with it: never weigh a derived conversion of an outcome against a risk the
same paper states outright.** This line credits the graft through a cure-fraction key read at its
lower bound while reading the mortality at its upper bound. Both ends unfavourable is the rule for
an agent property and it is defensible — but the paper reports its outcome *directly, in the same
dogs as the deaths*: **eight of the ten who had not relapsed alive past four years**, against 11%
alive at two years under standard care. Eighty per cent past four years against a thirty per cent
mortality ceiling is not a rejection. What limits this is the cohort, not the arithmetic: ten dogs,
read retrospectively across four hospitals, B-lineage only.

**Also checked: are the four lineage strata actually tested?** A sibling line found a stratum check
scored over a programme containing none of the stratum-specific agent, so swinging an input moved
nothing while printing rows that read like a tested stratum. This line's answer has two halves
pointing different ways, and `blood_standard_audit.are_the_four_strata_actually_tested()` reports
both.

- **What this is not.** The stratum does reach the escape layer and the applicable escape sets
  genuinely differ — 30, 28, 28, 27. The four strata nevertheless select the *same* worst route with
  the *same* surviving agents, and that is a result rather than a bug: **what defeats this programme
  is lineage-agnostic**, which is the strongest support available for the founding decision that one
  programme must close in all four strata.
- **What is decorative.** The one lineage-restricted potency is **inert**. Swinging it by the
  registered factor, or deleting it, moves no number in any stratum including the two it applies to,
  because its agent never survives the worst route. So nothing here tests a stratum-specific kill,
  and any statement that the T-lineage stratum was tested *with that agent* is decoration. It is
  registered with the numbers proving the inertness, so a change that makes it load-bearing fails a
  test rather than inheriting this pass.

## B.21 The dog's own immune competence, and a penalty that improved a margin

**The term.** Three of this line's killing mechanisms depend on the dog's own effectors — complement
lysis, natural killer and natural-T activation, and phagocytosis through the canine SIRP-alpha axis
— and several agents recruit its T cells directly, so a term that reaches that many places is a
property of the **patient**, drawn once per dog and shared, not one escape among thirty-odd. Anchor,
canine and read directly: PMID 29859828 (doi 10.1016/j.dci.2018.05.022), young against aged beagles,
**decreased proliferative capacity in both CD4+ and CD8+** T lymphocytes, decreased frequencies of
naive-like cells of both, and the authors' own conclusion that aged dogs display immunosenescence
similar to other species. No study in any species converts that phenotype into a fraction of a
clinical kill, so it is a CEILING at 1.0, swept half to full, and named a dominant unknown.

**The reading error it is written to avoid.** The same paper reports an *increased* frequency of
terminal effector-like CD8+ cells and increased cytokine production. Neither is capacity. A terminal
effector cell is by definition poorly proliferative and the same paper reports decreased
proliferation in both subsets, so the rise **is** the exhausted phenotype; increased cytokine
production is inflammaging. A sibling line gave checkpoint antibodies half the penalty on the
strength of that rise and corrected it. `the_increase_that_is_not_capacity()` names it so it cannot
be re-read as a gain.

**The split is by which effector an agent recruits, not by how modern it is.** Full penalty for the
checkpoint antibody, both CAR-Ts, infused natural killer cells and the naked anti-CD20 antibody.
Half for CD47 blockade, because it takes a brake off a tissue scavenger cell and the canine evidence
is about T lymphocytes — half because the evidence does not reach its effector, not zero because an
aged animal is not plausibly unaffected across every arm. **Exempt: the marrow graft**, and not
because it needs no immune system — it needs one more than anything here. It is credited with a
measured clinical outcome in ten real dogs who had whatever competence they had, so the penalty is
already inside the figure, and charging it again is the double-count this line's own B.9 rule
forbids. Applied in `Agent.kill_against`, the single chokepoint the route search and the arithmetic
both pass through.

**WHICH END A VERDICT READS.** The instruction to assume an otherwise healthy dog is honoured by the
ceiling being 1.0, so a fully competent dog stays admissible and is what the reproduction guard
checks. It is *not* honoured by reading the verdict there: this is a kill, and on this line an agent
property is read at its unflattering end because a programme must work in every dog. A verdict reads
0.5 with the full-competence answer beside it.

**What it costs, and the defect found getting there.** Scored the obvious way, halving the dog's
immune competence **improved** the near-future programme from −4.80 to −1.48 logs. A penalty cannot
improve a margin, and the cause was not in this term. The escape set is chosen **against** the
programme by a cheapest-first search, so weakening the agents **re-selects the adversary**: the
search no longer needed the mechanism that cripples the antibody, which then kept 0.50 of its kill
instead of 0.10, and took one crippling the anthracycline instead (0.2538 → 0.0254, in a drug with no
immune dependence whatever). Same number of escapes, a different set, two nets computed against two
different dogs. **An input is measured with the route held fixed at the base reading's route**
(`arithmetic(route_override=...)`, which refuses to report a share of dogs, because a borrowed route
is not a dog's frequency), and whether the route itself moves is a separate, reported result.

Held to one dog: the term costs **1.295 logs** on the near-future programme (−4.7994 → −6.0946) and
**exactly nothing** on the four programmes built from agents that do not ask the dog for an effector.
No verdict moves — that programme was already failing — and the line still fails both gates.

**AND IT OVERTURNED ONE OF THIS LINE'S OWN AUDIT CONCLUSIONS.** `caveat_consumption()` read its
verdict numbers off the backbone alone, which contains no arresting agent and no immune-dependent
agent, so registering the new caveat meant teaching the probe to read a programme where each caveat
could bite. Doing so flipped **`arrest_share_of_growth_kinase_inhibitor` from INERT to
LOAD-BEARING**: B.16 reported it inert "by design", and the half of that which was true (an unsigned
prior read at its floor of zero) was not the reason — the probe simply never scored an agent the
figure belongs to. One inert caveat remains, the enzyme increment, which is what `failing()`
reports. Third time this line has caught an audit reading a subset; first time the casualty was the
audit's own earlier conclusion rather than the model.

`src/canine_dsp/blood_immune_competence.py`, `tests/test_blood_immune_competence.py` (14 tests),
222 blood tests pass, 175 ledger entries, 52 MEASURED, `LEDGER.audit()` returns `[]`.

## B.22 Whose fact an escape is: one dog, not one dog per compartment

The worst-route search runs **per compartment**, so the same dog can be handed a different escape
set at each site. For a property of the blast clone that is right — a sanctuary clone can carry
different genetics from the one in the blood. For a fact about the **dog** or about the
**programme** it is wrong, and wrong in the flattering direction: declining such a fact at one site
makes that site look better and nothing in the per-compartment answer shows the same dog was
charged it elsewhere. B.6 already said this in words — agent and programme properties are
"correctly charged to every dog, but NOT dimensions of a dog type" — and the code did not implement
it.

`Escape` now carries a `scope` (CLONE_LOCAL / DOG_WIDE / PROGRAMME_WIDE) with a written reason that
the model **refuses to omit** for any non-default scope, because CLONE_LOCAL is the only scope the
per-compartment search may decline, so departing from it is the claim that needs an argument. Four
of forty-three are not the clone's to decline: **B36** infused cells do not last (a product that
disappears does not disappear from the blood and persist in the spinal fluid; the canine failure
was antibodies against the mouse-derived part of the receptor, which circulate), **B37** graft not
sustained (a whole-animal event), **B12** anti-enzyme antibodies (made by the dog, acting by
clearing the enzyme from the blood, upstream of every compartment it would reach) and **B38** the
graft held down by its own protective drugs (the immunosuppression is given to the dog, so
declining it at one site is declining part of the programme being scored).

`blood_routes.the_same_dog_across_compartments()` takes the union of every non-clone-local escape
picked anywhere and re-scores each compartment with those forced in.

**The fault is real and currently inert, and the numbers say why.** B36 and B38 *are* declined at
four of five compartments in three programmes, so the shape is live. It moves **0.0000** everywhere
because the agents those escapes defeat — an infused cell product and a marrow graft — have no
stated access to the spinal fluid, the brain or either part of the eye, so they are not in the
scored set there and charging their escape removes a kill that was never credited. That reason is
asserted in the test, not written in prose alone.

**What would make it bite:** giving either agent access to a sanctuary compartment, which is exactly
what this line's unbuilt items propose (a spinal-fluid cell product). At that point the search could
decline the persistence failure at the sanctuary while charging it in the blood, and the test fails
rather than inheriting this pass.

230 blood tests pass.

## B.23 Grading a caveat over the whole model instead of over one programme

`caveat_consumption()` grades a caveat by recomputing a programme. That leaves open whether
admitting the quantity would let a **different** programme be selected, so its grade is partly a
fact about the enumeration — which this line proved on itself within the hour. The arrest figure
read INERT while the probe scored only the backbone, which contains no arresting agent, and
LOAD-BEARING the moment the probe also read a programme that contains one. Neither grade was wrong
about its programme, and neither was a fact about the figure.

The repair is not to score more programmes. `caveat_reach()` asks whether the quantity can be
non-zero **anywhere**, over the finite set of cells every verdict on this line is assembled from:
each agent's kill at each stratum and compartment, each one-off clearance, each arrest, each
organ's load under each programme, each episode's death — **129 cells**. A programme is a selection
over those cells, so a quantity that moves no cell can move no programme, and that closes the whole
search space at once where an enumeration over programmes never can.

| caveat | cells it can move |
|---|---|
| the arresting agent's share of growth | **1** — its own agent's arrest value |
| the enzyme's increment over the backbone | **0** |
| doxorubicin heart failure | 5 |
| tumour lysis on the enzyme | 3 |
| the dog's own immune competence | 15, every one a kill by an agent that asks the dog for an effector |

So the arrest figure is load-bearing **structurally**, independent of which programme is scored, and
the enzyme increment is **structurally inert** — a proof over the space rather than over the
programmes that happened to be scored, and exactly the item `failing()` reports. `structurally_inert()`
is the stronger statement; `the_inert_caveats()` is kept as the weaker one and labelled as such.

**A stale denominator fixed in passing.** The transplant episode's own record still read "the
first-remission group's rule-of-three bound, **3 of 9**" and the warning beside it still argued that
nine was the right denominator, while the ledger has held **3 of 10 = 0.300** since B.20. That is
the stated-versus-consumed defect in live prose: nine is the paper's own 8-of-9 denominator, reached
by removing the dog who died after discharge, which is the circularity this line had already
rejected one step further on. Both passages now state the settled reading — fifteen grafted, five
relapsed beforehand, both deaths among those five, so **ten** grafted in first remission — with
3 of 13 = 0.231 and the inadmissible 3 of 9 = 0.333 kept beside it, and a test pins the prose to the
number the code uses.

233 blood tests pass.

## B.24 One cohort, one denominator — and the crossover solved

The lymph node line, which holds the same series, reached the ten-dog in-remission denominator
independently. Checking my own side against it found an **asymmetry**: B.20 corrected the
transplant's **mortality** to the ten-dog cohort and left its **benefit** at 8 of 9. So the risk was
read on ten (0.300 rather than 0.333) and the benefit on nine (0.52 rather than 0.444) — **both the
flattering choice**, taken on the same cohort in the same series. Risk and benefit come from one
cohort and must be read on one denominator.

Corrected: ten dogs that had not relapsed, eight past four years, exact binomial interval
**0.4439–0.9748** against the 0.5175–0.9972 the entry had been carrying. Nine is the paper's own
8-of-9 denominator, reached by removing the dog that died after discharge of presumed gastric
dilatation-volvulus, which is the same circularity as the thirteen already rejected here, one step
further on.

What my benefit figure did *not* have is the fault the lymph node line found on its own side: this
entry was already the paper's stated outcome, not a conversion of a plateau fraction.

**The crossover, solved rather than described.** The two defensible readings straddle the gate, so
the useful output is the exact risk at which it flips. With the corrected benefit, the graft
programme passes **every horizon** once the transplant's own death risk is at or below **0.1152**,
i.e. whole-course death at or below **0.1694**:

| graft's own death risk | worst horizon | whole-course death |
|---|---|---|
| 0.300 — zero-event ceiling on ten dogs | **−0.1431** | 0.3429 |
| 0.240 | −0.0966 | 0.2865 |
| 0.180 | −0.0502 | 0.2302 |
| **0.1152 — the crossover** | **0.0000** | **0.1694** |
| 0.120 | −0.0037 | 0.1739 |
| 0.100 — point estimate counting the volvulus | +0.0118 | 0.1551 |
| 0.060 | +0.0428 | 0.1176 |
| 0.000 | +0.0892 | 0.0612 |

Every rung above except the crossover and the 0.100 point estimate is a row of the ladder
`what_graft_mortality_the_gate_allows()` generates from the input's own range. **Three of them were
first written into this document by hand and two of those were wrong** — 0.060 read +0.0196 against a
true +0.0428, and a 0.120 rung that the ladder does contain was missing — so the table was replaced
with the function's own output. A hand-written table beside a function that computes it is this
project's oldest defect and it reappeared here within one section of being named.

The crossover sits **between** the two readings and nearer the point estimate. So the question this
line owes an answer to is not whether the graft works — the same cohort reports eight of ten past
four years against 11% alive at two years under standard care — but whether its true risk is above
or below 11.5%, when one defensible reading of those ten dogs is 10.0%.

**A fault found in the solver itself, worth keeping.** The first run reported "the gate fails even
at zero graft death". That was false and it was a fact about **which end was moved**: this is
`Role.MORTALITY`, which is in `MUST_HOLD_IN_EVERY_DOG`, so a verdict reads the *unflattering* end —
the high one — and moving `lo` changed nothing at all while printing a ladder that looked like a
tested sensitivity. The ladder is now generated from the input's own range rather than typed, so it
cannot be drawn over a range the input does not have, and monotonicity is asserted across every rung
rather than at the ends.

**The other gate is untouched.** Nothing here reaches the organ budget, which this programme also
fails on the marrow at 0.733 against one in three. Nothing is reported as closing unless it is also
survivable, so clearing the survival gate alone would not close the line.

236 blood tests pass; 177 ledger entries.

## B.25 Two limits on cell-wise grading, both tested rather than accepted

The soft tissue line, which ran the same method and had its own probe fail first, sent two limits
on B.23's "moves no cell". Both are now measured here.

**Limit one — a parameter common to both arms cannot move a difference.** It does not apply to this
gate, and that is a measurement rather than an assertion: of 44 inputs with a usable opposite end,
**none moves both arms**, and **none moves standard care at all**, because standard care on this
line is a measured survival curve rather than anything swept. The gate is therefore a difference
between one moving arm and one fixed one. Exactly four inputs move the programme arm —
`graft_clears_the_marrow_in_first_remission`, `marrow_harm_cytarabine_infusion_severe`,
`death_once_febrile_and_neutropenic` and `death_from_the_transplant_itself` — which is where this
gate's sensitivity lives.

**Limit two — cell-wise grading reads the central estimate.** Taken: `caveat_reach()` now moves each
key to its centre **and to both declared ends**, and reports the union of cells moved. Nothing in the
five caveats changes grade under the wider reading, and the number of readings tried is now on the
record so a later probe cannot quietly narrow.

**The strong form of the inertness claim.** Moving a value and finding nothing changed is weaker
than showing nothing reads the value, because the first is about the readings tried and the second
is about the code. `no_consumer_reads_this_value()` poisons the key — the getter raises for that one
key — and recomputes every cell. The enzyme increment is the only key of six with **no consumer**;
all five controls come back read.

**Three probes of my own were wrong in the writing, and controls caught every one.** This is the
part worth keeping.

1. The first version of the consumer check was an **AST walk** for a call to `value` or
   `for_a_verdict` with the key as a string literal. It reported NO CONSUMER for the
   immune-competence term, which demonstrably moves fifteen cells, because that term reads its key
   through a module constant and a getter passed in as an argument. That is this project's
   catalogued failure of **searching for a syntax rather than for consumers** — reproduced inside a
   check written to be the strong form of a claim.
2. The first poison run failed with a `TypeError` on **every key at once**, because this line's
   getters take more than a key and the poison did not forward its arguments; the probe dutifully
   reported that as "read by". **A probe that answers the same way for everything is answering about
   itself.**
3. The arm sweep first moved every key to its `hi`, which for anything in `MUST_HOLD_IN_EVERY_DOG`
   is already what a verdict reads — so it skipped exactly the inputs that matter and reported
   **one** mover instead of four.

**The maximum-over-states bias does not reach the organ figures.** A maximum over noisy estimates is
biased upward, but the marrow numbers (0.504 for the standard protocol, 0.886 with every available
agent) are not a selected maximum over estimates: the gate's semantics are that **any** organ over
budget fails, so the maximum is the definition of the constraint rather than an estimate of one
quantity, and the Monte Carlo takes no maximum over organs per draw.

239 blood tests pass.

## B.26 The threshold is a range, and the disease can only out-grow the treatment

**A CORRECTION TO WHAT B.24 REPORTED.** B.24 published a single threshold — the graft programme
passes at a transplant death risk at or below 0.1152 — and that figure is the threshold **only when
the benefit is read at its lower bound**. A bound belongs against a bound and a point against a
point, and quoting one threshold without its benefit reading claims a precision ten dogs cannot
support. The threshold at each reading:

| benefit read as | threshold on the graft's own death risk |
|---|---|
| lower bound, 0.4439 | 0.1152 |
| point estimate, 8 of 10 = 0.80 | 0.2211 |
| upper bound, 0.9748 | 0.2643 |

**Matched ends, which is the only honest comparison.** Bound against bound — benefit at 0.4439
against risk at its 0.300 ceiling — **fails**, and by more than the whole of its own point-estimate
risk. Point against point — benefit at 0.80 against risk at 1 in 10 — **passes**, with room rather
than marginally. So which end is read decides this, and the two readings are not close. The lymph
node line found the same mismatch one level up on its own side and corrected its published figure
from "80% past four years against a 30% chance of death" to 44% against 30%; our lower bounds agree
exactly, which is the useful cross-check.

The point estimate is now `derived` from the cohort size rather than typed, so it cannot drift from
the denominator the risk is read on.

**Does the disease own a death?** The mast cell line's question, and this is the clearest instance on
the project, because the non-bulk deaths in this disease are the early ones and the gate binds at
day 30. Half the answer is reassuring:

- The **comparator is not bulk**. It is an exponential fitted to the measured median survival of
  dogs in this disease **who were treated**, so every mechanism those dogs died of — blast count in
  the circulation, marrow failure, sepsis — is already inside it, and no lethal-burden threshold
  appears in it anywhere.
- The **un-cleared share of the programme rides that same measured curve**, so those dogs are not
  bulk either.

The other half is not, and it runs **against** the programme: the share the programme **clears** is
counted alive at every horizon from day zero. Clearance is instantaneous for survival purposes, so a
dog this programme would eventually cure cannot die in week one of the thing the comparator's own
dogs died of. That death is in neither the treatment ledger nor the cleared accounting. Charging the
cleared share the comparator's own hazard to day 30 — a **ceiling** on the correction, since an
effective programme does reduce the blast count in those days — costs **0.0918** and takes the day-30
difference from −0.1431 to **−0.2349**.

So the hope that both arms were wrong in the same direction does not hold here, because only one arm
is modelled. Stated with the wiring it needs rather than built, because what is owed is the share of
early deaths in a treated dog attributable to the disease's non-bulk mechanisms, which no cohort
here reports separately; the bound above is derived from the comparator, and a value would not be.

240 blood tests pass; 178 ledger entries.

---

## B.27 — the transplant withdrawn, and a ten-year hold found to be unpriceable (2026-12-31)

Two things happened in the same pass, both from the user's message that "all of those hold, i
believe these diseases are part of the reason why dogs dont live longer, so 10 years is an
important hold". The line then went **on hold** at his next message.

### The marrow graft is withdrawn as a closure

His standing rule that a compartment may not be **removed** (given for the eye: "Eye removal is not
an option, look for other therapy") covers **replacing** one. A matched-littermate marrow graft
replaces the marrow compartment, so it may not carry a closure on this line.

What is withdrawn, and kept on the record rather than deleted:

- `THE_GRAFT_PROGRAMME` as the line's best programme. It was the only thing here ahead of standard
  care at four years, on a measured canine outcome (eight of ten dogs grafted in first remission
  alive past four years, PMID 35789057).
- **All of the threshold work in B.19–B.26 is superseded by the withdrawal**, including B.26's
  answer that the graft's own death risk would have to fall to between **11.5%** (reading the
  benefit at its lower bound, 0.4439) and **22.1%** (reading it at its point estimate, 0.80)
  against a measured 30%. That number was standing in for a question the withdrawal removes. It is
  correct as computed and should not be re-derived, extended, or quoted as a live result.
- B.24's correction stands as a **method** lesson even though its subject is gone: risk was being
  read on ten dogs and benefit on nine, from one cohort, which was the flattering choice on both
  sides at once. Check both sides of any figure against the same denominator.

**What the line owes instead** is the question the threshold was standing in for: *what clears the
marrow compartment by therapy, in a dog, without replacing it.* Nothing in the catalogue of 20
agents does this. The honest starting point is already computed and is not a mortality problem --
dropping the agent carrying half the death risk moves whole-course death from 27% to 6% and the
marrow load not at all. That search had **not started** when the hold came.

### A ten-year hold cannot be priced on this line's evidence

Ten years alive is the bar, and on its face a ten-year **hold** satisfies it as well as a clearance:
a dog whose disease is suppressed for a decade has had the decade. This line's record said the
opposite -- that ten years here is a question about eradication rather than control -- and that is
**withdrawn as a finding**. It was never a comparison of holding against clearing. It was the only
thing the line could price.

Every harm figure here, all 23 (the measured ten and the thirteen class assumptions alike), is
declared `ONCE_PER_COURSE`: a whole-course count collected over one protocol of a measured length.
Such a figure has **no exposure dimension**, so it returns the same share of injured dogs for a
month as for a decade. The kill side has no such limit. Generated by
`blood_standard_audit.the_ten_year_hold_cannot_be_priced()`:

| course asked for | logs of kill delivered | heaviest organ | share of dogs injured | budget prices it |
|---|---|---|---|---|
| 105 days | 14.58 | marrow | 0.5042 | yes |
| 730 days | 80.50 | marrow | 0.5042 | no |
| 1460 days | 157.49 | marrow | 0.5042 | no |
| 3652 days | 388.73 | marrow | 0.5042 | no |

25.33 logs are needed to clear. So a caller asking for a long course receives **more kill at
identical harm**, and would conclude that dosing longer is nearly free. That is a flattering answer
produced by the shape of the evidence, not by any property of the drugs.

`blood_toxicity.organ_loads` and `heaviest_organ` now **raise `CourseLengthNotPriced`** for a course
materially different from the measured one while every contributing harm is per-course, instead of
answering. A caller that wants the unpriced figure on purpose -- the audit above -- passes
`allow_unpriced=True`. Tolerance is a stated convention (`course_length_tolerance_fraction`, a
quarter), not an inference. Three facts worth keeping:

- The refusal **bites in both directions**: a course shorter than the measured one is equally
  unpriced, because a per-course figure over-charges a short course exactly as it under-charges a
  long one. The test asserts both and derives its lengths from the tolerance, so it cannot drift.
- The machinery to price a hold **exists and is unreached**. `Harm.share` compounds a rate over
  exposure for `PER_DOSE` and `PER_CYCLE`, and no harm on this line declares either, so neither
  branch ever runs. The one thing that would make a hold scoreable is a canine harm figure for any
  agent here carried per cycle or per dose.
- **No caller in the line had ever passed `course_days`.** Every organ load in the whole line sits
  at the measured 105 days, so this was dead machinery behind a live-looking parameter -- the same
  stated-versus-consumed shape this project has now caught several times.

The test for this is written as an **implication, not a state**: either every harm is a whole-course
count, and then another length cannot be priced, or one carries an exposure, and then the compounding
code is reached and a longer course must give a different load. Written as "all harms are per-course"
it would have failed the moment somebody improved the table.

### Open items, named rather than part-done

Carried forward for whoever lifts the hold. None of these is started.

1. **Clearing the marrow by therapy without replacing it** (above). The replacement search, across
   axes and languages, is the line's main debt.
2. **The median-versus-tail readout rule** from the bone line (a median is holding evidence, a tail
   is clearing evidence) has not been applied here. It may rescue evidence for agents previously
   capped, which matters more now that the graft is gone.
3. **`blood_optimization.py` is not built**: the chance-constrained dose search at the 90th
   percentile of each load's own posterior, element-wise against the stored rule-of-three bound,
   with shadow prices.
4. **Five `HANDLED_ELSEWHERE` items** in the escape ledger are still unbuilt.
5. **The gentler-front-end search** that the day-30 deficit points to.
6. **The disease-consumption term in the organ budget.** The marrow is both a disease site and a
   budget organ, and the budget carries only drug load.
7. **The resolution test on the remaining measured negatives**, explicitly including the
   5-azacytidine antagonism (PMID 24033105): did the negative have the power to detect the effect.
8. **Carry out B.28's decision**: re-centre `immune_competence_fraction` on its own cohort with
   equal width in both directions, plus the grade check that the draws straddle the centre, and
   sweep this line's other agent properties for a measurement drawn from an already-penalised
   cohort. Decided, not open; moves no verdict, which is the only reason it is deferred.
9. **The shared standing-rules file** was edited on a sibling branch only; this copy needs the same
   edit.
10. A literature question claimed from the lymph node line -- whether any larger canine transplant
   series reports an early non-relapse death -- is **moot** under the withdrawal and should not be
   picked up.

---

## B.28 — age is not a factor in the search (2026-12-31, recorded under the hold)

The user ruled that age is not to be a factor from the start. This section records the check, run
against the code rather than asserted, and changes nothing: the line was already parked.

**The comparator is clean.** `blood_mortality.standard_of_care_alive` is built from this disease's
own measured treated median -- 55 days lymphoid, 19 days myeloid -- as an exponential at
ln(2)/median. There is no all-cause canine curve anywhere in the net-survival gate, no lifespan
ceiling, and nothing that discounts a programme because the dogs it saves are old. The quieter form
of the fault is absent here.

**One age-derived input exists, and it is the only one.** `immune_competence_fraction` (B.21) is
transferred from aged beagles (PMID 29859828, doi 10.1016/j.dci.2018.05.022) and carries
`Role.KILL`, charged to every agent that recruits the dog's own effectors. A verdict reads it at
0.5, its unflattering end, with a ceiling of 1.0. So the line does assume an immunologically aged
patient from the start, which is the shape the ruling strikes.

**It moves no verdict**, measured with the route held fixed (`the_cost_of_the_patients_own_immunity`):

| programme | at full competence | at the verdict reading | cost |
|---|---|---|---|
| backbone, with the enzyme | −2.689 | −2.689 | 0.000 |
| backbone, enzyme left out | −13.741 | −13.741 | 0.000 |
| backbone, then conditioning and a matched graft | −13.741 | −13.741 | 0.000 |
| every agent that exists today | −2.689 | −2.689 | 0.000 |
| every agent, near-future included | −4.799 | −6.095 | **−1.295** |

Four of five programmes are untouched, and the fifth is deeply negative on both readings, so no
verdict turns on it.

### The decision, taken 2026-12-31 and NOT to be re-litigated

**Keep the term; stop reading it at half strength.** Deferred to when the hold lifts only because it
moves no verdict, not because it is open. The reasoning, which is the part that generalises:

- The term belongs to the same family as the toxicity limit -- it decides whether a drug kills in a
  real animal -- and the user's ruling does not touch that. So it is not dropped.
- **A one-sided downward discount is justified only where a rate was transferred from a young
  animal, a cell line or another species, because only there does the baseline contain no ageing at
  all.** This figure comes from *aged beagles*: the ageing is already inside the measurement, so
  reading it at its unflattering end charges it a second time. That is a double count, not
  conservatism.
- The form to use is the sibling lines': **centred on the cohort the figure came from, with the
  same width in both directions**, because an individual dog differs from the trial average in both
  directions and not only downwards. Hold it with a grade check asserting the draws straddle the
  centre equally.
- Two sibling lines reached this from different directions and both took their discount back, which
  is why it is settled rather than arguable: one went 0.650 to 0.50-0.65 and back to 0.650; the
  other found its four immune agents were outcome-credited in dogs of its own disease at the age it
  presents, returning its primary figure to 0.53 and its lung figure to 0.22.

**This is the one reading where the user's ruling does bite on this line**, and the barred shape is
precise: not that the term exists, but that *the default was set by the dog's age before any
evidence asked for it*. Recorded as that, and not as a preference.

**This refines B.3's own machinery rule.** `Spread.BETWEEN_INDIVIDUALS` on an agent property is read
at the floor because a programme must work in every dog rather than the median one. That is right
where the centre contains no ageing. It is **wrong where the measurement is itself drawn from the
aged population**, and B.21 did not make that distinction. Any other agent property on this line
sourced from an aged or otherwise already-penalised cohort needs the same check.

**Not an issue, checked:** `efflux_pump_at_diagnosis_elderly`, a human figure, is not a live input.
B.7 replaced it with the canine 30 of 91 at diagnosis; it survives only in the escape's
`related_figures` as the superseded record, which is the intended shape.

---

## B.29 — the bar is reset: remove the disease as a failure mode (2026-12-31, recorded under the hold)

**This is the premise the line resumes under.** Recorded and nothing else; the line stays parked.

The user's words, verbatim:

> "you are thinking statistics, im thinking if you remove that as a failure mode, and start
> introducing anti aging things, 20+ is probably much more possible right"
>
> "ok so anchor everything on that"

**The bar is no longer ten years alive.** It is that **the disease is removed as a failure mode,
permanently, with the dog surviving the treatment**. Removing the cancer and lowering the ageing
rate are separate levers that compound rather than add, so the years the dog then lives belong to
the anti-ageing side and are not this search's to claim or to bound.

### What this changes here

1. **Holding earns nothing at all**, by the bar's own definition rather than by any arithmetic of
   ours. So the comparison B.27 said this line owed -- holding against clearing, which it could not
   price -- **is no longer owed**.
2. **B.27's withdrawal of the eradication-versus-control framing still stands, and must not be read
   as recovered.** The withdrawal was right; the *reason* given for it was wrong. Eradication is
   again the question, but because the user has defined the bar that way, **not** because "no agent
   can run ten years inside the toxicity limit". Anyone resuming this line should state the new
   reason and leave the old one withdrawn.
3. **Keep the refusal.** `CourseLengthNotPriced` stands on its own merits: a per-course harm figure
   genuinely cannot price a course of a different length, in either direction. That remains a real
   defect and a real sourcing target (one canine harm figure carried per cycle or per dose),
   independent of which bar is in force.

### What the line now owes

**The clearing claim with its evidence day: the day the last cancer cell is gone, inside the
documented dosing window, recorded.** The sibling lines already report theirs -- one has 97.5% of
its cured dogs reaching zero before its last dose on day 843, another has days 44 to 70.

This line has the requirement and not the day. **25.33 logs to clear** is the requirement (B.3,
`blood_schedule.logs_needed`). The figure to produce beside it is **when**, not for how long.
Where to start: `blood_schedule.arithmetic` already carries `intervals` and `stopped_early`
alongside `delivered` and `net`, which is where a day-of-clearance would be read from. It has not
been computed, and a clearance day inside the dosing window is not the same thing as a positive
margin, which is all the line reports today.

**Unaffected and still real:** dogs the programme cures are counted alive from day one, worth up to
nine points at day 30 (B.26). That defect is about the survival layer and survives the reset intact.
