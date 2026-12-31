# Bone line: status

Branch `project/bone`. Started 2026-12-31 from `project/spleen` at commit `e2f49a1`.

This file is an append-only dated record with the current answer kept at the top. The tables
between marker comments are computed: `PYTHONPATH=src python3 tools/bone_status.py` rewrites them
from the package `src/canine_dsp/bone`, and `tests/test_bone_status.py` fails when they are stale.

In this record the disease is called "this tumour" or "this disease". Papers are cited by first
author, year and PubMed ID or DOI, and every ID is a link. The literature figures were retrieved
from PubMed unless a line says otherwise.

No pull request exists for this branch, on purpose: the line branches stay independent of `main`
by a standing decision (pull requests 3, 4 and 5 were closed unmerged for that reason), so the
absence of one here is not an oversight.

## Current answer: read this first

**As of 2026-12-31.** The line is paused at the user's request while the first three lines are
re-solved. What follows is the state it is paused in, and it is a withdrawal followed by one
finding worth more than the withdrawal.

<!-- the-current-answer:begin -->
**NOTHING ON THIS LINE CLOSES, AND AN EARLIER CLAIM THAT 308 OF 625 CELLS CLOSED IS WITHDRAWN.** It rested on reading each drug's strength off how long dogs LIVED, which includes the months a dog lives after the disease has already come back. Two cohorts here report both that figure and the time to relapse IN THE SAME DOGS, and the survival reading overstates the kill fivefold. Corrected, the best programme built from measured agents closes 0 cells, leaves 550 short, and leaves 75 open. **The open cells are a DELIVERY problem rather than a mechanism problem**, at three places: the distant skeleton, the vertebrae and the brain. Nothing in the catalogue arrives at the brain at all, now that a beam is no longer credited where nothing can be aimed.

**And the programme never holds the tumour down on any day.** While the chemotherapy runs, the agents being given remove about 52% of the growth rate between them; after about day 126 they remove none, because the course has ended. A HOLDING MARGIN IS A STATEMENT ABOUT A DAY, NOT ABOUT A PROGRAMME. It says the treatment beats the tumour while the treatment is going in, which is the right answer at thirty days and the wrong one at ten years, because the toxicity budget forces the course to stop and a held tumour resumes the day it does. Worse, SUMMING RATES ACROSS AGENTS ASSERTS THEY ARE ALL RUNNING AT ONCE: six doses of chemotherapy end at about day 126, so a sum that includes it is a claim about the first four months and nothing later. So the holding verdict is reported per horizon, with only the agents actually running on that day in the sum, and the ten-year answer is whatever is still being given at day 3,650 -- which on this line is one agent given as maintenance, and its measured effect is 8% of the growth rate.

---

## A median is holding evidence. A tail is clearing evidence.

**This is the finding worth taking from this line, and it needs no new measurement.** A treatment that merely stops cells dividing produces, against a growing control, every one of the usual readouts: longer survival, longer time to progression, responders, tumours that shrink, a lower cell count at a fixed hour. None of them distinguishes a cell that died from a cell that stopped, so none may stand behind a claim that a tumour was CLEARED. On that reasoning no clinical trial can ever support a cure, which would leave the whole question to laboratory assays nobody has run in this tumour.

**The way out is the shape of the curve rather than its middle.** The median of a survival curve says how long the tumour was held down, which is exactly what an arrest buys and exactly what it stops buying when the drug stops. The TAIL says something an arrest cannot produce. A DOG STILL FREE OF DISEASE LONG AFTER THE LAST DOSE. The adjuvant course here runs 105 to 126 days. The measured share free of disease at 730 days therefore sits about five course lengths past the end of treatment, with nothing being given. An arrest that ends when the drug ends cannot put a dog there; only a burden actually removed can. This is why the clearing claim on this line is derived from the TAIL of the measured curve and not from any median, and why the derivation is stronger rather than weaker for being clinical: it is measured in the animal, over the right duration, with the treatment withdrawn, which is the one condition a dish cannot reproduce.

The worked example is this disease's own largest trial: 14.3% of 157 dogs free of disease at day 730, which is 5.8 course lengths after the last dose. The same arm's relapse hazard FALLS with time (0.667 to 0.880) while the operation-alone arm's does not (1.021 to 1.136), and a falling hazard is the signature of a mixture containing dogs who are simply cured. Two readings of one curve, agreeing, in the right control.

**So the arithmetic is run backwards.** THE QUANTITY THAT IS CLEARING EVIDENCE IS THE OUTPUT OF EVERY OTHER DERIVATION HERE AND THE INPUT OF NONE. A delay-derived kill predicts a cured share, and the cured share is then used to check it -- but the delay is holding evidence, so that chain asserts clearance from a median. Inverting it uses the cured share as the input, where it is the only measured thing on this line an arrest cannot imitate, and the delays become a cross-check instead of a foundation. The burden spread is still needed and still comes from the SHAPE of a relapse curve rather than from any median, so the inversion does not smuggle a delay back in.

| | logs |
|---|---|
| required of the adjuvant course | 6.00 |
| supported by clearing evidence | 2.55 (1.73 to 3.42) |
| the gap | 3.45, about 2801-fold |
| the gap at the generous end | 2.58 |

THE ONE CLEARING NUMBER ON THIS LINE CANNOT BE ATTRIBUTED TO A DRUG. The dogs free of disease at two years had the limb removed AND six doses of carboplatin, and no arm separates them, so the 2.55 logs the tail implies belong to the whole course. Splitting it between the operation and the drug would be an assumption dressed as an allocation. This matters for the grid: a cell may be marked closed by the COURSE, and no single agent in the catalogue carries clearing evidence of its own, so every per-agent closure on this line is a holding statement until a kill assay in this tumour exists or another cohort separates the arms.

**One agent now pays into that gap with evidence of the permitted kind.** A clonogenic colony-forming curve exists for four canine cell lines of this tumour, and the treatment it licenses is not a beam but a bone-seeking radionuclide, which is carried to mineralising bone by its own chemistry and so arrives at a deposit nobody can see. Under three stated conditions it is worth 1.67 logs, 49% of the shortfall, leaving 1.78 logs missing at the bone sites and the brain untouched. It changes the kind of problem at those sites rather than closing them.

**What would settle the rest.** The clearing figure belongs to the course, not to a drug, because every dog in it had the limb removed AND six doses of chemotherapy and no arm separates them. An arm that did would have to report the disease-free share at two years after the operation ALONE, in a cohort large enough for an interval narrower than the 10 to 21 per cent the present one supports. Short of that, every per-agent closure on this line is a holding statement, and the record says so rather than implying it.<!-- the-current-answer:end -->

---

## The bar: the disease removed as a failure mode

<!-- the-bar-is-removal-not-time:begin -->
**Reset on 2026-12-31, in the user's own words: 'you are thinking statistics, im thinking if you remove that as a failure mode, and start introducing anti aging things, 20+ is probably much more possible right', and then 'ok so anchor everything on that'. **

The standard is no longer ten years alive. It is that the disease is removed as a failure mode, permanently, with the dog surviving the treatment. The years the dog then lives belong to the ageing side of the problem rather than to this search, because removing a cause of death and lowering the rate of ageing compound rather than add. Two consequences bite here. HOLDING EARNS NOTHING AT ALL: a programme that beats the tumour while it is being given scores zero under this bar, so this line's per-horizon holding result stops being a shortfall and becomes irrelevant. And DURABILITY IS JUDGED BY WHETHER THE TUMOUR CAN COME BACK rather than by how long a dog was watched, which is what the tail readout measures and what a median cannot.

Two things, and this line has one of them. GONE BY A RECORDED DAY: the burden driven below one cell at a stated day inside the dosing window. STILL GONE LONG AFTER THE DOSING STOPPED: a share free of disease many course lengths after the last dose. The second is this line's tail readout and it is measured. The first this line CANNOT show, and the reason is the arithmetic rather than a missing measurement: the credited clearing kill leaves a residual above one cell in the median dog, so no extinction day exists for that dog at all. It exists only in the share of dogs the measured tail counts.

**So the question that replaces the holding question has a computed answer, and it is no.** The credited clearing kill leaves 2,801 cells in the median dog at the end of the course, so there is no day on which that dog's last cell is gone. A day exists only in the 14.3% of dogs the measured tail counts, and for them it is evidenced rather than computed.

**And the residual makes a prediction that holds, which is the strongest thing to come out of this correction.** 2,801 cells regrowing at this tumour's measured rate reach a size a scan can see about 69 days after the last dose. The largest trial in this disease puts its median relapse 54 to 75 days after the last dose. The small kill therefore PREDICTS the relapse time that is actually observed, while the large kill it replaced does not. PARTIALLY. The 2.55 logs come from the cured share at 730 days and from the burden SPREAD, and the spread was derived from the shape of one relapse curve, so a relapse curve is upstream of the prediction. What is NOT upstream is the 180-day median of the other trial's standard arm, which is the figure the prediction is tested against. So this is a check across cohorts with one shared class of input, not an independent derivation, and it is reported at that strength. What would falsify it: a treated cohort whose median relapse falls much later than about ten weeks after its last dose without a larger cured share to go with it, which would mean the residual is smaller than 3.45 logs and the kill larger than the tail supports.<!-- the-bar-is-removal-not-time:end -->

---

## Age is not a factor in this search

<!-- age-is-not-a-factor:begin -->
**Ruled on 2026-12-31, in the user's own words: 'no all of those hold, i believe these diseases are part of the reason why dogs dont live longer, so 10 years is an important hold', and then 'dont look at age as part of this, im saying that shouldnt be a factor in our search from the getgo'.**

The reasoning is a statistical point and it is correct. A population lifespan figure is built from dogs who died, and the dogs who died of this disease are inside it, so using that figure as a ceiling on what curing the disease is worth assumes the answer: remove the cancer deaths and the figure itself moves. This line is where that argument is strongest, because this tumour kills dogs that are young by the standards of their own breeds. So ten years means ten years ALIVE, no stratum is deprioritised for the age of its dogs, and no all-cause or age-based curve may bound the prize. What stays is treatment mortality and the toxicity budget, computed in the real animal, because the therapy cannot kill the patient.

Three places treated the dog's remaining years as a ceiling and now report them as a consequence instead: this horizon note, which argued that ten years is longer than the dog will live; the escape route named for natural lifespan, which is kept as a route the programme must survive rather than a bound on what it can win; and the site table's note that the ceiling is stated for all dogs. The arithmetic does not move, because nothing on this line ever multiplied a kill by a lifespan: the log requirement is a property of the burden and the growth rate, and the tail readout is a property of the course. That is why this line was the least exposed of the ten, and the exposure it did have was in the prose.

**And the tail readout is the reason this line survived both of the night's horizon faults.** Two other lines had a ten-year figure collapse because a quantity measured WHILE THE TREATMENT WAS BEING GIVEN was read past the end of the course. A share still free of disease many course-lengths after the last dose cannot fail that way, because the treatment is already withdrawn at the moment the quantity is read. It is the one readout on this project whose validity does not depend on when it is quoted, and it is worth more to a later reader than any closure count on this line.<!-- age-is-not-a-factor:end -->


## Current answer: read this first

No pull request exists for this branch, on purpose: the line branches stay independent of `main`
by a standing decision (pull requests 3, 4 and 5 were closed unmerged for that reason), so the
absence of one here is not an oversight.

**As of 2026-12-31.** The case is fixed, every site and every escape is enumerated and written
out cell by cell, the three gates every verdict will be measured against are fixed, and no
treatment has been scored. Nothing below is a verdict on a treatment. The closing work, meaning
the combination that closes each cell and that the dog survives, is the next entry.

**The first number that bears on the ten-year question is now computed, and it is not
encouraging.** Not one treatment on record in this disease reaches this tumour's growth rate. The
strongest single agent is 65% of it, standard chemotherapy is 52%, and the figures are derived
from measured medians rather than assumed. Every treatment that has been tried slows this tumour;
none of them, alone, shrinks it. So a programme has to add effects, and the same table holds the
measurement that says adding is not safe to assume: a second cytotoxic made the result worse, not
better. That is the problem the closing work has to solve, stated in the units it will be solved
in.

Three things were added after the first enumeration. **The gates came first, on purpose**, because
a gate written after the programme can be tuned to admit it: how fast this disease grows (derived
from its own measured intervals, 0.085 per day, a doubling every eight days), what is paid on day
zero (per anaesthetic episode, compounded, not averaged over a cohort), and what standard care
already achieves (the whole survival curve, on which ten years is effectively zero). Then **a
fifth enumeration pass** asked of each way of killing a cell not whether the ledger holds any
route against it, but whether it holds one that beats it with the target fully displayed. It
found three that nothing in the ledger covered, and one of them was named in the text of the
table that was supposed to audit it. Then **the kill rates were derived**, each from a published
outcome by arithmetic written in the open, with four conversions the module refuses to make
silently: a response rate may not stand as a kill, a delay may not stand as a cure, an agent may
not be credited in a compartment its own endpoint never looked at, and a distantly-measured effect
may not be credited away from the lung at full strength.

The branch was cut from the Spleen line for its method, which also brought that line's whole
disease analysis along as files. That is off the branch: 103 files, listed with a reason each
under "What was taken off the branch". Only machinery was kept, and no module of this line can
read another line's numbers in any case.

<!-- summary:begin -->
Computed from the package. **Verdict: NOT CLOSED: nothing has been scored yet.**

- Site table: 37 rows. 30 occupied and not yet scored, 2 not shown occupied, 1 not applicable, 4 out of scope, 0 closed.
- Escape ledger: 38 entries. 25 cell routes, 2 new-tumour entries, 11 death modes.
- Route-by-site grid: 575 cells, 0 closed, 575 not yet scored.
- Treatment candidates: 57 in 20 classes (42 exist today, 13 near-future, 2 theoretical and therefore never counted). 11 already carry a negative result. 0 scored.
- Numbers carried over from another disease line: 0.
<!-- summary:end -->

What the measured figures already say, before any model:

- **Local control is not the kill problem.** With amputation and nothing else, median survival
  was 19.2 weeks in 162 dogs, and 72.5% died of spread that was already under way.
- **Standard care buys months, and its variations buy nothing more.** Amputation with carboplatin
  puts median survival at about nine to eleven months. No chemotherapy protocol beat another in
  470 dogs, and ten controlled additions or variations have come back without benefit. Each of
  the ten is recorded with the escape it is evidence for.
- **Chemotherapy changes where the disease comes back.** Under cisplatin more dogs were lost to
  deposits in bone (9 of 19) than in lung (5 of 19), and bone is the second most common site at
  necropsy. So the grid has to be scored under each programme, not once.
- **Keeping the limb is a real option and is not free.** It adds a row that amputation does not
  have: regrowth in up to a quarter of dogs, a broken bone in 41% after focused radiation, and
  infection in 68% to 78% after an implant.
- **The immune system can hold this disease, and that is measured.** Two randomised trials of a
  scavenger-cell activator lengthened survival, and the same drug did nothing when it was given
  during chemotherapy instead of after it. Immune treatment is not a speculative class here, and
  its timing is a constraint.
- **Ten years is longer than the natural life left to the dog.** Median age at diagnosis is 8.3
  years and life expectancy at birth is 11.5 years for large dogs. As on the other lines, a
  programme will be scored against natural lifespan, with ten years kept as the conservative
  stand-in for cure.

Three things in the enumeration that a reader might not expect:

- Two rows of the site table exist under only one way of treating the limb: the amputation bed,
  and the kept limb.
- Ten of the thirty occupied rows are occupied "by bundling". The source recorded two compartments
  as one category (heart muscle with the heart sac, brain with its coverings, skin with the tissue
  under it), and both rows are carried rather than one being dropped.
- One cell route, the tumour hiding its flags from T cells, rests only on human figures, and the
  two human series disagree (6% against 52% to 88%). It is carried as a bounded unknown to be
  swept, not as a number.

What could not be read is listed at the end of the entry. The one that matters is the per-dog
site table of the 83-dog necropsy series.

---

## 2026-12-31. The case, the escape routes and the site table

### The standard this entry is graded against

The standing standards, in the user's words as the working agreements record them:

- "make sure every mechanism and every escape is closed by either real data or rigorous model,
  potency, toxicity etc all need to be considered"
- "looking for 10+ years of durability"
- "assuming early detection"
- "I'm okay with no specific data but if scientifically sound"
- "include near future ones that are scientifically sound. Just nothing that's pure theoretical"

And for the new lines: "keep it uniform with the other 3 lines we have, and again close all
escapes".

Standing rules added since, all applied here: nothing is gated on a test being run; the harm
limit is a hard gate over the whole course; removing the eye is not an accepted closure; a bounded
unknown gets a stated prior and a sweep; the literature is searched in Asian languages as well as
English; a route that does not close is searched across axes, not only across drugs.

This entry answers only the first half of that standard: is every mechanism, every escape and
every site written down. It makes no claim about closure, and the code says so
(`bone.escapes.conjunction()` returns "NOT CLOSED: nothing has been scored yet").

### Why this branch starts from the Spleen line, and what it does not take from it

The Spleen line is the nearest in shape. An operation comes first, its risk is paid on day zero,
the whole survival curve is scored rather than one late point, and a programme has to clear the
disease and stop because no drug can run for ten years inside the harm limit. Its working rules,
its test patterns and its page pattern are taken.

Its numbers are not, and cannot be by accident. The older modules bind their disease constants
when they are imported, so this line lives in its own subpackage, `src/canine_dsp/bone/`, which
imports no module of another line and opens no file. `bone.inheritance.source_audit()` raises if
that changes, and a test proves the guard fires.

One figure the Spleen line uses about this disease was re-read at its source instead of being
carried: amputation alone, 134 days in 162 dogs. The number is right. The Spleen line cites it
through a later paper that quotes it; the primary source is Spodnick 1992, which is what this
line cites.

Two things argue against a straight copy of the Spleen machinery. There the diseased organ leaves
at the first operation in every arm. Here the local treatment is itself a choice, amputation or
one of several ways of keeping the limb, and the choice changes which rows exist. And there one
site table could be scored once. Here chemotherapy moves the failure from lung towards bone, so
the grid has to be scored under each programme.

### What was taken off the branch, and what only machinery means here

A branch carries files, so cutting this one from the Spleen line brought that line's entire
disease analysis with it: 45 modules, 44 tests, a 63 KB ledger, a 167 KB report, a diagram, and
about 2,100 lines of narrative in the README. None of it was ever reachable from this line's
code, but a reader of this branch could have taken a figure from it, or believed that disease had
been analysed here. It is gone, 103 files, listed below with a reason each.

Two things in that list are worth saying out loud. The first is that **removing it removed no
machinery that this line uses.** On the older lines the machinery and the disease live in the
same file: the harm limit, the optimiser and the site table are inside modules that also hold one
tumour's kill rates. So the machinery could not be imported here, and it was not; it was carried
as a method, re-implemented inside `src/canine_dsp/bone/`, and every component of the reference
is inventoried above as ported, adapted, new, or waiting for the closing work. The table of
removals is a statement about files, not about capability.

The second is where the line between shared and donor-specific actually falls, because it is a
judgement and not a rule that reads itself. What stays is the base engine from `main`, plus
tooling that is generic (a structure reader, a gene-symbol resolver) or species-level rather than
disease-level (the dog MHC binding predictor). What goes is anything whose subject is one
tumour's analysis. The awkward cases are modules that are generic engines carrying another
tumour as their worked example, and a preset table that five tests of kept engines import. Those
stay, and the reason is recorded against each one rather than left for a reader to reconstruct.

One thing the shared base already holds is worth flagging rather than hiding: `main` carries two
benchmark documents and two trial cohorts for **this** line's disease, a 152-dog and a 157-dog
cohort. They are not the donor's, and they are not inherited here either. They are a source to
re-read at origin, like any other.

<!-- inheritance:begin -->
Branched from `project/spleen at commit e2f49a1`. Numbers carried from another line: 0. The 16 modules of the subpackage import only `__future__`, `ast`, `dataclasses`, `enum`, `math`, `pathlib`, `random`, `re` and each other.

14 ported, 8 adapted, 13 new on this line, 7 not yet: belongs to the closing work, 1 not applicable yet.

| Component of the reference method | Status here | Where it lives, or why it waits |
| --- | --- | --- |
| measured outcomes held as TESTS the model must pass, each read as the interval its own denominator supports | new on this line | bone.calibration: ten measured survival shares across five arms, arm-matched, which identified the comparator's shape and refuted the single-burden model outright |
| the log-kill arithmetic that a stopped course forces, against a derived starting burden | new on this line | bone.clearance: closing a route is not clearing the tumour. The burden is derived twice and the two agree, and the arm-matched prediction lands inside the measured interval |
| one place a route may be marked closed, with the guards in front of the scoring | new on this line | bone.closure: the agent's mechanism may not be what the escape removes (111 of 525 pairings refused), the reading is declared, and the operation decides which sites exist |
| every route scored at every site under a named programme, counted rather than read off the binding cell | new on this line | bone.scoring: 625 cells a programme, open split into nothing-arrives and nothing-that-arrives-kills, both the holding and the clearing verdict on each cell, and robustness read off how the dose is distributed rather than off the margin |
| how often a site is involved at all, graded before any plan is built for it | new on this line | bone.scoring.HOW_OFTEN: a site resting on one dog or on a bundled count is left deliberately unscored rather than closed on a flattering guess or opened on an unflattering one (the eye and the meninges, 50 cells) |
| which question each measured delay answered, because two of them shared one label | new on this line | bone.readout: survival and time-to-relapse were one constant in the effect table, so a kill could be read off days a dog lived AFTER the disease came back; the two cohorts reporting both readouts show the survival reading overstating the kill fivefold |
| what a piece of evidence licenses, separately from how strong it is | new on this line | bone.readout.what_each_kill_may_be_used_for: a median delay is holding evidence whatever its cohort size, and the share still free of disease many course-lengths after the last dose is the one quantity here an arrest cannot imitate |
| a growth rate per prognostic stratum rather than one rate for every dog | new on this line | bone.gates.growth_bar_per_stratum: the two blocks the largest trial randomised on differ 1.60-fold, measured inside one arm, and the ratio is a ceiling because the intervals are measured under treatment |
| a kill measured by cells failing to form colonies, which is the only readout here entitled to assert clearance from a dish | new on this line | bone.cytotoxic: four canine cell lines of this tumour, a clonogenic colony-forming assay and a linear-quadratic fit, turned into a log kill for a bone-seeking radionuclide that needs no aiming; 1.67 logs credited against a 3.45-log shortfall |
| an aimed route reaches only what can be seen AND only where it is put | new on this line | bone.reach.AIMED: the previous label restricted nothing and a beam was credited at 31 of 37 sites including the brain; it reaches four, and a lung probe reaches none |
| one compartment per row in the site table | ported | bone.sites.Site, 37 rows |
| marks cover every row exactly once, so an absent row cannot read as closed | adapted | bone.sites.marks_cover_every_row_exactly_once. Tightened: the marks are declared twice, on the row and in MARK_SETS, and the two are compared |
| OUT OF SCOPE as its own mark, separate from N/A | ported | bone.sites, four rows |
| a reach table that must declare every row, each 'reaches' with a written basis | ported | bone.sites.validate_reach_is_explicit. The table is EMPTY: the guard is in place before the first treatment is typed |
| every site the literature names must have a row | new on this line | bone.sites.every_documented_site_is_enumerated |
| the case stated and every finding scoped to it | ported | bone.sites.CASE |
| patient taken as neutered and otherwise healthy | ported | bone.sites, row GONADS marked N/A with the measured neuter rate |
| removing the eye is not an accepted closure | ported | bone.sites row EYE and bone.escapes entry painful_eye |
| organs that are both a tumour site and a harm budget, to be drawn together | adapted | bone.sites.COUPLED_ORGANS declares them; the joint draw itself is closing work |
| harms charged to the organ injured, not to the mechanism | ported | bone.sites.COUPLED_ORGANS names organs only |
| independent audit of the escape list | adapted | bone.escapes: three passes, each with a guard that raises (by class, by site, by what each failed trial teaches). The second and third are new |
| strength of evidence kept separate: measured, transferred, derived, assumed | adapted | bone.escapes.strength computes it from what each figure was measured in, instead of a typed grade |
| the headline is a decidable conjunction, never odds | ported | bone.escapes.conjunction. It decides nothing yet: every cell is NOT YET SCORED |
| candidate universe listed class by class before any search for a programme | ported | bone.candidates, 19 classes |
| tiers: exists today, near-future, theoretical | adapted | bone.candidates.closure_eligible reads the tier. On the reference line no function did |
| measured negatives kept so they are not re-proposed | new on this line | bone.candidates.measured_negatives, tied to the escapes they point at |
| nothing gated on a test being run | ported | bone.escapes.MAY_NOT_BECOME_A_GATE lists the splits that must be swept, with what is known of each spread |
| natural lifespan as the ceiling, ten years as a conservative stand-in for cure | ported | bone.escapes entry natural_lifespan, on life-table figures sourced for this population |
| every new constraint verified to bind, and an unrecognised name raising | ported | tests/test_bone_*.py break each table on purpose and expect the guard to raise |
| current answer at the top of an append-only record | ported | docs/BONE_STATUS.md |
| tables generated from code, with the generator committed | ported | bone.report and tools/bone_status.py; a test fails when the document is stale |
| citation-subject check: the paper cited is about the thing claimed | adapted | run by hand this pass and recorded in docs/BONE_STATUS.md. It is not a committed test because it reads the abstracts, which are not this project's to republish |
| sourced kill rates, growth rate and access figures | adapted | bone.gates for the growth rate and bone.kill for the effects: eleven agents with an effect derived from a published outcome, three with a cleared readout, six held as a response ceiling only. No rate is typed anywhere and no source string is retyped either -- each row reads its source from the candidate entry, after nine of fifteen PubMed IDs typed from memory in the first draft turned out wrong. Access figures are still NOT YET: the reach table is empty by design |
| a response rate may not stand as a kill; a delay may not stand as a cure; an agent may not be credited where its endpoint never looked | new on this line | bone.kill, three guards that raise. The first two came from sibling lines that had each reversed a result on them; the third is the compartment rule, and bone.kill.credit() is what the scoring will have to call |
| whole-course harm limit as a hard gate, loads derived from trial event counts | not yet: belongs to the closing work | the organs are declared; no load is typed |
| treatment mortality per episode, and net survival over the whole curve against standard care | not yet: belongs to the closing work | the comparator figures are recorded; the curve is not built |
| a procedure charged once, a drug charged per session | adapted | bone.gates.day_zero_charge counts ANAESTHETIC EPISODES rather than procedures, which is the form that fits this line: the charge is per episode and compounded, so a construct with revisions and a course of radiation are charged for what they really repeat. The drug half is still to come with the kill rates |
| chance-constrained optimisation and shadow prices | not yet: belongs to the closing work | needs doses and loads, which do not exist yet. The lesson carried with it: a shadow price prices the margin, not the verdict |
| one-parameter sweep of how treatments add | not yet: belongs to the closing work | needs two scored treatments to add. The lesson carried with it: state whether the closure depends on them adding, because on two older lines it does |
| stated prior and Monte Carlo sweep over each bounded unknown, dominant unknown named | not yet: belongs to the closing work | the unknowns are listed in bone.escapes.MAY_NOT_BECOME_A_GATE |
| verdicts reported across a state rather than at one mixture | not yet: belongs to the closing work | no verdict exists |
| route-to-closure diagram generated from code | not yet: belongs to the closing work | there is no closure to draw; the generator will be committed with it |
| disclosure of a stale layer | not applicable yet | nothing has been superseded yet |

Figures held on the main branch for this disease, re-read at source and not loaded:

- standard care: relapse at a median of 180 days, death at 282 days: matches the abstract (LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>))
- standard care with sirolimus: 204 and 280 days: matches the abstract (LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>))

The branch arrived holding the donor line's whole disease analysis, because a branch carries files. 103 files were removed. The rule: a file goes if its subject is one tumour's analysis, and stays if it is generic machinery or species-level tooling. Nothing removed was ever a dependency here, because no module of this subpackage may import from outside it.

| Removed | Files | Why |
| --- | --- | --- |
| the donor line's own modules, src/canine_dsp/hsa_*.py | 45 | its disease analysis: kill rates, toxicity loads, conditions, optimiser runs and audits, all for another tumour |
| their tests, tests/test_hsa_*.py | 44 | they test the removed modules. They also took about half an hour to run, which is why a suite on this branch is now the Bone tests plus the shared ones |
| the donor line's records, docs/SPLEEN_STATUS.md and docs/SPLEEN_DURABLE_RESPONSE.md | 2 | its settled-results ledger and its full report, 63 KB and 167 KB of another tumour |
| its cross-reading of the 22-disease platform, docs/platform_view/ | 1 | written about that tumour, from a branch that is not this one |
| its diagram, the generator that drew it and its test, tools/spleen_flow* | 6 | the picture is of that tumour's routes. This line will generate its own from its own code |
| a third line's disease modules, histiocytic_origin.py and histiocytic_cli.py | 3 | they came with the branch from an older lineage. Same reason: a driver landscape and a command line for another tumour, with its test |
| the older lineage's answer assembler, endurance_answer_cli.py | 2 | it answers 'is a durable response achievable' for that tumour by assembling its constants. An answer, not machinery, with its test |
| EDITED, NOT REMOVED: the donor narrative in README.md, 2,398 lines down to main's 295 | 0 | roughly 2,100 lines of conclusions about two other tumours. Restored from main rather than edited, so what is left is the shared base's own description |
| EDITED, NOT REMOVED: the subcommands that ran the removed code, src/canine_dsp/cli.py | 0 | eight of the donor's and two of the older lineage's, with their dispatch. The rest of the shared command line is untouched |

Kept on purpose. These are the calls that could be argued the other way, so they are stated rather than left to a reader to infer.

| Kept | Why it counts as shared, not donor-specific |
| --- | --- |
| the generic clonal-escape engine, mapk_resistance.py, and its preset table, mapk_scenarios.py | the engine is machinery and the presets are what five tests of KEPT engines exercise it with. The presets name other tumours; they are illustrations, and no Bone module may read them. Removing them would have meant rewriting five shared modules to strip a figure this line cannot reach |
| pharmacology.py, single_patient.py, antigen_convergence.py, mutational_supply.py | each is a generic argument or bridge that cites a tumour as its worked example. One carries a lomustine constant for another line's disease. They stay as machinery, and this line sources its own numbers |
| alphafold.py, dla_binding.py, uniprot.py and their command lines | species-level or database tooling with no disease in them at all |
| comments in five kept modules that name a removed file | they record a method lesson, for instance that a constant in the removed module had been recentred against a real outcome. They assert no figure. Editing them would add drift to files this branch shares with the others, which is the cost the naming rule exists to avoid |
| the osteo benchmark documents and data rows that main already carries | main's base holds two documents and two trial cohorts for THIS line's disease, including a 152-dog and a 157-dog cohort. They are not the donor's, they are the shared base's, and they are a source this line checks rather than inherits |
| one data row for another line's cell lines in data/sources.csv | an index row pointing at a public dataset, cited by a kept module's context. A pointer, not a result |
<!-- inheritance:end -->

### The case

<!-- scope:begin -->
The case every finding is scoped to:

- **The tumour:** a single high-grade primary tumour of a limb bone.
- **Spread:** none visible on staging, which is the standing assumption of early detection.
- **The patient:** an otherwise healthy, neutered, large or giant breed dog.
- **Age:** median 8.3 years, range 1.4 to 15.6 (Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>)).
- **The limb:** treated either by amputation or by a limb-sparing method; both are carried, because they leave different rows behind.

Presentations ruled out as different problems (their own mark, OUT OF SCOPE), kept in the table so the exclusion is a decision on the page:

- A primary in the skull, jaw, spine, ribs or pelvis: a tumour starting in the trunk is more often already spread at diagnosis than one in a forelimb (odds ratio 3.28) (Diessner 2019, [PMID 31006987](https://pubmed.ncbi.nlm.nih.gov/31006987/), [doi 10.1002/cam4.2177](<https://doi.org/10.1002/cam4.2177>)).
- A primary outside the skeleton: case reports only (for example a primary in the liver, or in a great vein) (Tremolada 2023, [PMID 37808103](https://pubmed.ncbi.nlm.nih.gov/37808103/); Kim 2026, [PMID 42522410](https://pubmed.ncbi.nlm.nih.gov/42522410/)).
- The surface variants of this tumour: rare and slower: one reported dog lived 849 days from first presentation with lung spread (Samuels 2021, [PMID 34504888](https://pubmed.ncbi.nlm.nih.gov/34504888/), [doi 10.3389/fvets.2021.715908](<https://doi.org/10.3389/fvets.2021.715908>)).
- Visible spread, or more than one bone, at diagnosis: excluded by the standing assumption of early detection. Lung spread was definite on CT in 2 of 39 dogs at staging; nodes were positive in 4.4%; such dogs lived a median of 76 days (Talbott 2017, [PMID 27906470](https://pubmed.ncbi.nlm.nih.gov/27906470/), [doi 10.1111/vsu.12579](<https://doi.org/10.1111/vsu.12579>); Hillers 2005, [PMID 15844430](https://pubmed.ncbi.nlm.nih.gov/15844430/); Boston 2006, [PMID 16784383](https://pubmed.ncbi.nlm.nih.gov/16784383/), [doi 10.2460/javma.228.12.1905](<https://doi.org/10.2460/javma.228.12.1905>)).
<!-- scope:end -->

### Escape routes

Three kinds of entry are kept apart because different things close them. A cell route is closed
by killing or removing the cell wherever it sits. A new tumour is not touched by clearing the
first one. A death mode is the damage done by a deposit where it sits, by the treatment, or by
time.

<!-- escapes:begin -->
**Cell routes: a cell of this tumour survives what was done to it**

| No. | Escape | Class of failure | Strongest evidence | Where it operates | What it gets past |
| --- | --- | --- | --- | --- | --- |
| R1 | It has already spread when the limb is treated | already spread | measured in dogs with this disease | every occupied site outside the limb | every treatment aimed at the limb alone: amputation, limb-sparing surgery, radiation. |
| R2 | Tumour cells keep circulating through treatment | already spread | measured in dogs with this disease | blood (tumour cells in circulation) | removing the primary, and a fixed course of chemotherapy. |
| R3 | Cells the standard drugs never kill | not killed | measured in dogs with this disease | every occupied site | platinum and anthracycline chemotherapy, however it is scheduled or combined. |
| R4 | Cells that become resistant under treatment | learns | measured in dog tumour cells in the laboratory | every occupied site | a drug that worked at first, and other drugs expelled by the same pump. |
| R5 | A stem-like fraction that chemotherapy spares | not killed | measured in dog tumour cells in the laboratory | every occupied site | chemotherapy, which shrinks the bulk and leaves the cells that can regrow it. |
| R6 | Cells that sit quiet and wake after treatment has stopped | waits | measured in dogs with this disease | every occupied site outside the limb | any course of treatment that ends. On this project the whole-course harm limit forces every course to end, so this route and that limit pull against each other. |
| R7 | Deposits in bone outlast deposits in lung | protected by its surroundings | measured in dogs with this disease | other bones (ribs, pelvis, long bones); vertebra and the space around the spinal cord; bone marrow away from the primary | chemotherapy that holds the lung disease back, and bone-protecting drugs on their own. |
| R8 | Regrowth in the limb when the limb is kept | out of reach | measured in dogs with this disease | the primary tumour inside the limb bone; soft tissue around the primary; marrow cavity of the same bone beyond the visible tumour; across the hip joint into the pelvis; the kept limb after limb-sparing surgery or radiation | limb-sparing surgery, focused radiation and heating in place of amputation. |
| R9 | Deposits behind the brain and eye barriers | out of reach | measured in dogs with this disease | brain tissue; coverings of the brain (meninges); eye | drugs that do not cross from blood into the brain or the eye. Removing the eye is not an accepted answer on this project. |
| R10 | Spread through the lymph nodes | already spread | measured in dogs with this disease | regional lymph node; distant lymph nodes | an operation that leaves the node behind, and staging that reads the dog as clear. |
| R11 | Many different clones in one dog | differs | measured in dogs with this disease | every occupied site | any treatment that depends on one feature being present in every cell. |
| R12 | The target is missing on some of the cells | differs | measured in dogs with this disease | every occupied site | antibodies, engineered cells and vaccines aimed at a single target. |
| R13 | A blocked growth signal has a spare | spare pathway | measured in dogs with this disease | every occupied site | a drug that blocks one growth pathway. |
| R14 | No immune cells inside the tumour | unseen by immunity | measured in dogs with this disease | every occupied site | checkpoint antibodies and vaccines, which need T cells to be in the tumour already. |
| R15 | Brakes on the immune cells that are there | unseen by immunity | measured in dogs with this disease | every occupied site | vaccines and cell therapies given without releasing the brakes. |
| R16 | The tumour stops showing its flags to T cells | unseen by immunity | measured in people with the same tumour | every occupied site | everything that works through T cells recognising the tumour: vaccines, checkpoint antibodies, T cells grown from the tumour. It does not defeat natural killer cells, engineered receptors, antibodies or scavenger-cell activators. |
| R17 | The tumour does not give the natural killer cell its trigger | unseen by immunity | measured in dogs with this disease | every occupied site | killer cells given as a treatment, and anything that relies on them, including the natural killer arm of an antibody. It is NOT defeated by the loss of the flag that T cells read: losing that flag should make the cell MORE visible to a killer cell, which is why the two are separate rows and why neither alone closes immunity. |
| R18 | The cell shows the signal that stops a scavenger cell eating it | the kill itself fails | measured in people with the same tumour | every occupied site | every treatment whose kill runs through a scavenger cell eating the cell: the macrophage activator in this line's own catalogue, the eating arm of any antibody, and the scavenger-cell half of a vaccine response. It does NOT defeat a T cell, a killer cell or any drug. It is separate from the row above it because the marking is intact: nothing has to be hidden for this to work. |
| R19 | The cell turns up the proteins that switch complement off | the kill itself fails | measured in people with the same tumour | every occupied site | the complement arm of every antibody, which is one of the two ways an antibody kills; the other arm, calling in killer cells, is blunted by a different row. An antibody can therefore have its target fully displayed and still fail by both arms for two unrelated reasons, which is why the ledger needs both rows. |
| R20 | The cell sheds its own stress trigger as a soluble decoy | the kill itself fails | measured in dogs in general | every occupied site | killer cells and the killer-cell arm of an antibody, and any construct built to be read by that receptor. It is NOT the same as the row that says the trigger is missing: there the cell shows no trigger, here it shows one and ALSO puts a soluble copy into the blood, which blunts the receptor away from the cell. A treatment that raises the trigger therefore does not necessarily close this row, and may feed it. |
| R21 | The dog's own scavenger cells are recruited to help the tumour | unseen by immunity | measured in dogs with this disease | every occupied site | immune treatments, by preparing the lung before the tumour cells arrive. |
| R22 | Surgery and chemotherapy blunt the immune attack | unseen by immunity | measured in dogs with this disease | every occupied site | an immune treatment given at the wrong moment, and a gap left open after surgery. |
| R23 | Machinery for surviving arrival in the lung | protected by its surroundings | measured in dogs with this disease | lung tissue | the lung's own clearing of arriving tumour cells. |
| R24 | Low oxygen and new blood vessels | protected by its surroundings | measured in dogs with this disease | every occupied site | radiation, which needs oxygen to work, and any drug that has to arrive by blood. |
| R25 | The cell changes what it feeds on | fuel | measured in dogs with this disease | every occupied site | a treatment that starves the tumour of one fuel. |

**New tumours: a tumour that was not there when treatment stopped**

| No. | Escape | Class of failure | Strongest evidence | Where it operates | What it gets past |
| --- | --- | --- | --- | --- | --- |
| N1 | A new primary tumour in another bone | a new tumour | measured in dogs with this disease | other bones (ribs, pelvis, long bones); vertebra and the space around the spinal cord | any programme that clears the first tumour and then stops. |
| N2 | A different cancer | a new tumour | measured in dogs with this disease | not tied to a site | nothing aimed at this tumour touches it. It counts against the horizon all the same. |

**Death modes: the dog is harmed or lost without a surviving cell being the whole story**

| No. | Escape | Class of failure | Strongest evidence | Where it operates | What it gets past |
| --- | --- | --- | --- | --- | --- |
| D1 | Pain and fracture at the primary | harm from the disease | measured in dogs with this disease | the primary tumour inside the limb bone; the kept limb after limb-sparing surgery or radiation | every plan that keeps the limb: the bone can fail even where the tumour is dead. |
| D2 | Breathing failure from deposits in the lung | harm from the disease | measured in dogs with this disease | lung tissue; lining of the chest (pleura) | it is the usual way the disease kills. |
| D3 | Fracture and spinal cord pressure from deposits in other bones | harm from the disease | measured in dogs with this disease | other bones (ribs, pelvis, long bones); vertebra and the space around the spinal cord | a dog that has already lost a limb cannot spare another. |
| D4 | Rhythm failure and fluid around the heart | harm from the disease | measured in dogs with this disease | heart muscle; heart sac (pericardium) | sudden death from a small deposit in the wrong place. |
| D5 | Failure or bleeding of an abdominal organ | harm from the disease | measured in dogs with this disease | kidney; liver; spleen; wall of the intestine | fast once found, and easy to miss if only the chest is followed. |
| D6 | Seizures and loss of function from deposits in the brain | harm from the disease | measured in dogs with this disease | brain tissue; coverings of the brain (meninges) | rare, breed-linked, and behind a barrier. |
| D7 | A painful, blind eye | harm from the disease | measured in dogs with this disease | eye | removing the eye is not accepted, so the deposit has to be treated in place. |
| D8 | Painful swelling of the legs driven by lung deposits | harm from the disease | measured in dogs with this disease | lung tissue | pain that drug treatment of the lung disease does not quickly relieve. |
| D9 | Harm from the drugs and the radiation | harm from the treatment | measured in dogs with this disease | not tied to a site | a programme that controls the tumour and injures the dog. Charged over the whole course, organ by organ, in the closing work. |
| D10 | Harm from the operation, and a dog that cannot manage on three legs | harm from the treatment | measured in dogs with this disease | not tied to a site | the day-zero cost of local control, which differs between amputation and each limb-sparing method and has to be charged to the arm that pays it. |
| D11 | The dog's natural lifespan | the clock | measured in dogs with this disease | not tied to a site | a ten-year horizon. Ten years from a diagnosis at 8.3 is 18.3 years of age, which very few large dogs reach with no cancer at all. As on the other lines, ten years is kept as the horizon the user asked for, meaning ten years ALIVE. The dog's natural lifespan is NOT a ceiling on what this programme can win -- see bone.clearance.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH, since a population lifespan figure contains this disease's own deaths and so assumes the answer. It is kept here as a route the programme must survive, which is what a programme is scored against. The life-table figures below are kept as a reported CONSEQUENCE and enter no gate. |
<!-- escapes:end -->

#### How the escape list was audited

<!-- audit:begin -->
Five passes that do not depend on each other. Each has a guard in the code that raises if the pass finds something the ledger does not hold.

**Pass 1, by class of mechanism.** 15 classes written down before the disease literature was read; every one has at least one entry.

| Class of failure | What it means | Entries | Which |
| --- | --- | --- | --- |
| already spread | the disease is somewhere else before treatment starts | 3 | R1, R2, R10 |
| out of reach | the cell sits where the treatment does not go | 2 | R8, R9 |
| not killed | the treatment arrives and the cell survives it from the start | 2 | R3, R5 |
| learns | the cell becomes resistant while it is being treated | 1 | R4 |
| waits | the cell is not dividing when the treatment is given and wakes later | 1 | R6 |
| differs | the cells in one dog are not all alike | 2 | R11, R12 |
| spare pathway | the signal that was blocked has a second route | 1 | R13 |
| unseen by immunity | the immune system does not see the cell, or is absent or switched off where the cell sits | 6 | R14, R15, R16, R17, R21, R22 |
| the kill itself fails | the killer arrives, the target is displayed, and the cell survives the killing step | 3 | R18, R19, R20 |
| protected by its surroundings | the tissue around the cell protects it | 3 | R7, R23, R24 |
| fuel | the cell changes what it feeds on | 1 | R25 |
| a new tumour | a tumour that was not there before | 2 | N1, N2 |
| harm from the disease | damage done by a deposit where it sits | 8 | D1, D2, D3, D4, D5, D6, D7, D8 |
| harm from the treatment | damage done by the operation, the drugs or the radiation | 2 | D9, D10 |
| the clock | the dog's natural lifespan | 1 | D11 |

**Pass 2, by where the disease was found.** Each of the 30 occupied sites is reached by between 18 and 20 cell routes; none is reached by none.

**Pass 3, by what each failed trial teaches.** 11 negative results on record, each pointing at the escape it is evidence for:

| Treatment that did not work | Escape it points at |
| --- | --- |
| carboplatin alternating with doxorubicin | R3 Cells the standard drugs never kill |
| carboplatin with gemcitabine | R3 Cells the standard drugs never kill |
| carboplatin as one infusion under the skin | R3 Cells the standard drugs never kill |
| daily low-dose cyclophosphamide after carboplatin | R6 Cells that sit quiet and wake after treatment has stopped; R24 Low oxygen and new blood vessels; D9 Harm from the drugs and the radiation |
| sirolimus added to standard care | R13 A blocked growth signal has a spare |
| toceranib | R13 A blocked growth signal has a spare; R24 Low oxygen and new blood vessels |
| live bacterial vaccine carrying HER2 | R12 The target is missing on some of the cells; R16 The tumour stops showing its flags to T cells |
| inhaled interleukin-15, added to amputation and chemotherapy | R22 Surgery and chemotherapy blunt the immune attack; R14 No immune cells inside the tumour; R17 The tumour does not give the natural killer cell its trigger |
| dog adenovirus built to multiply in bone-forming cells | R12 The target is missing on some of the cells; R1 It has already spread when the limb is treated |
| pamidronate | R7 Deposits in bone outlast deposits in lung |
| radiation before limb-sparing surgery | R1 It has already spread when the limb is treated; D9 Harm from the drugs and the radiation |

**Looked at and not given an entry of their own:**

- How the tumour keeps its chromosome ends long: measured (enzyme-based in 73% of 67 tumours, the other mechanism in 10 of 50) and carried as evidence under 'the target is missing on some of the cells'. It becomes a route of its own only if a treatment aimed at one mechanism is proposed.
- How well the cell repairs damage to its DNA: not searched as a separate item; it is one of the mechanisms inside 'cells the standard drugs never kill' and will be sourced with the kill rates.
- Seeding of tumour along a biopsy track or a surgical wound: not searched this pass. It matters only when the limb is kept and belongs with the limb-sparing axis of the closing work.

**Searched in dogs with this case, nothing found:**

- Tumour cells in the marrow of dogs with this case (the route is carried on human figures).
- Loss of the flag-showing molecule in dogs with this tumour (carried on human figures).
- Regrowth in the amputation bed after the whole limb is removed.

**Pass 4, by the way a treatment kills a cell.** 19 distinct ways of killing a cell, each audited against the ledger. This pass starts from the treatment rather than from the disease, and on this line it found a route that the other three had missed: nothing in the ledger stood against a natural killer cell, because the row above it was built from what is known about T cells. The row that closes it is measured in dogs with this tumour. Ways of killing with no route against them: none. Routes no way of killing reaches: none. What this pass does NOT answer is whether a route defeats a way of killing outright or only blunts it; that is a kill rate, and it belongs to the closing work.

| Way of killing a cell | How it kills | Routes that blunt it |
| --- | --- | --- |
| T cell reading a flag | kills a cell that shows a tumour fragment on the molecule T cells read | R16, R14, R15, R22, R21, R11 |
| natural killer cell | kills a cell that shows stress triggers, or that has LOST that molecule | R17, R20, R14, R15, R22 |
| scavenger cell eating the cell | engulfs a cell that is marked, unless the cell says do not eat me | R18, R21, R14 |
| antibody calling in killer cells | an antibody on the surface recruits the dog's own killers | R12, R17, R20, R11 |
| complement | an antibody on the surface punches holes in the membrane | R19, R12, R11 |
| cytokine waking the lymphocytes | a signalling protein raises the activity of whatever killers are present | R14, R15, R22, R17 |
| breaking both strands of DNA | platinum, radiation and radionuclides damage DNA past repair | R3, R4, R5, R6, R24, R7, R9, R11 |
| poisoning the enzyme that unwinds DNA | anthracyclines trap the enzyme and break the strand | R3, R4, R6, R7 |
| blocking the machinery of division | spindle and division-checkpoint drugs kill a cell as it divides | R6, R5, R3 |
| blocking a signal the cell depends on | a kinase inhibitor removes a growth or survival signal | R12, R13, R11, R4 |
| forcing the cell to kill itself | a drug releases the cell's own death programme directly | R4, R11 |
| blocking the export of the cell's own brakes | traps tumour-suppressor proteins in the nucleus | R4, R9 |
| starving a dependency the cell cannot make | removes a building block the cell cannot synthesise | R25 |
| taking away the bone the tumour feeds on | blocks the bone-dissolving cells the tumour recruits | R7, R23 |
| cutting the cell out | the operation removes the tissue the cells are in | R1, R8, R10, R2 |
| heating or freezing the cell | ablation destroys the tissue in a defined volume | R1, R8 |
| a virus multiplying inside the cell | an engineered virus bursts the cell and shows it to immunity | R12, R1, R22 |
| stopping the cell dividing without killing it | differentiation and arrest agents hold rather than clear | R6, R5 |
| cutting off the blood supply | removes oxygen and nutrients from the tissue | R24, R1 |

**Pass 5, by WHERE IN THE KILL the route acts.** The pass above asks whether a way of killing has any route against it, and every one of the nineteen does. That is a weaker question than it looks, because a route can defeat a treatment in three different places and only one of them is hard to find: the target is not there, the killer is not there, or the target is displayed and the killer is engaged AND THE CELL SURVIVES THE STEP ANYWAY. A catalogue assembled from the literature fills the first two and misses the third, because a paper about a treatment reports whether it worked, not which step of it the cell survived. 4 routes where the target is not there; 11 routes where the killer is not there; 10 routes where the kill itself fails.

Run on this line it found three, none of them in the ledger, and each is now a row with its own evidence: R18 the cell shows the signal that stops a scavenger cell eating it, R19 the cell turns up the proteins that switch complement off, R20 the cell sheds its own stress trigger as a soluble decoy. The first was named in the text of this very table -- a scavenger cell engulfs a cell that is marked, "unless the cell says do not eat me" -- and filed as no row, which is the bundling fault one level up: a label that carries two arguments hides whichever one has no row of its own.

**Ways of killing with no displayed-target failure on record:** T cell reading a flag, a virus multiplying inside the cell, cytokine waking the lymphocytes. These are leads for the closing search rather than errors, because it may be true that nothing on record survives that kind of killing with its target displayed. Not counted among them, because they read no target at all and so cannot fail that way: cutting the cell out, heating or freezing the cell, cutting off the blood supply. That distinction is kept because a sibling line of this project found two different verdicts sharing one mark, where "not applicable" was being used for both an absent compartment and a different disease.

**Entries that rest only on a transfer from another species:** R16 The tumour stops showing its flags to T cells (measured in people with the same tumour); R18 The cell shows the signal that stops a scavenger cell eating it (measured in people with the same tumour); R19 The cell turns up the proteins that switch complement off (measured in people with the same tumour).
<!-- audit:end -->

#### Evidence for each entry

Each line says what was measured and in what: dogs with this disease, dog tumour cells in a dish,
people with the same tumour, or mice. An entry's strength is the strongest of those, computed.

<!-- escape-evidence:begin -->
**R1. It has already spread when the limb is treated.** Status: NOT YET SCORED.

- With amputation and nothing else, 72.5% of 162 dogs died of spread; median survival 19.2 weeks; 11.5% alive at one year and 2.0% at two. *measured in dogs with this disease.* Spodnick 1992, [PMID 1577656](https://pubmed.ncbi.nlm.nih.gov/1577656/)
- Deposits too small to see were found in the lungs of 2 of 10 dogs that had no visible spread. The authors expected more than 90% and found 20%. *measured in dogs with this disease.* Kerboeuf 2021, [PMID 34732227](https://pubmed.ncbi.nlm.nih.gov/34732227/), [doi 10.1186/s13028-021-00608-9](<https://doi.org/10.1186/s13028-021-00608-9>)
- At staging, whole-body CT showed definite lung spread in 2 of 39 dogs, and a scan that reads metabolism found bone lesions that CT had missed in 10 of 66. *measured in dogs with this disease.* Talbott 2017, [PMID 27906470](https://pubmed.ncbi.nlm.nih.gov/27906470/), [doi 10.1111/vsu.12579](<https://doi.org/10.1111/vsu.12579>); Brody 2022, [PMID 35166445](https://pubmed.ncbi.nlm.nih.gov/35166445/), [doi 10.1111/vco.12805](<https://doi.org/10.1111/vco.12805>)
- To be tested against it in the closing work: chemotherapy, targeted drugs, vaccines, cell therapies, checkpoint antibodies and immune signalling proteins, activators of the body's scavenger cells, viruses that infect tumour cells, radioactive drugs, drugs aimed at the dog's own cells that help the tumour, putting a drug where the disease is.

**R2. Tumour cells keep circulating through treatment.** Status: NOT YET SCORED.

- In 3 of 3 dogs followed, tumour cells were counted in the blood before amputation (more than 100 per million white cells), were still found during chemotherapy, and rose to as many as 4,000 per million within 4 weeks of relapse or death. *measured in dogs with this disease.* Wright 2019, [PMID 31282052](https://pubmed.ncbi.nlm.nih.gov/31282052/), [doi 10.1002/cyto.a.23847](<https://doi.org/10.1002/cyto.a.23847>)
- In people, tumour cells were found in the blood of 4 of 49 and in the marrow of 31 of 49. *measured in people with the same tumour.* Bruland 2005, [PMID 16000559](https://pubmed.ncbi.nlm.nih.gov/16000559/), [doi 10.1158/1078-0432.CCR-05-0165](<https://doi.org/10.1158/1078-0432.CCR-05-0165>)
- To be tested against it in the closing work: chemotherapy, cell therapies, activators of the body's scavenger cells, drugs aimed at the dog's own cells that help the tumour, antibodies and antibody-drug conjugates.

**R3. Cells the standard drugs never kill.** Status: NOT YET SCORED.

- With amputation and carboplatin, the largest randomised trial still saw relapse at a median of 180 days and death at 282 days. *measured in dogs with this disease.* LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>)
- In 470 dogs no carboplatin or doxorubicin protocol lowered the risk of spread or death compared with the others. *measured in dogs with this disease.* Selmic 2014, [PMID 24512451](https://pubmed.ncbi.nlm.nih.gov/24512451/), [doi 10.1111/jvim.12313](<https://doi.org/10.1111/jvim.12313>)
- A gene-expression test meant to predict which dogs would respond to carboplatin or doxorubicin did not predict relapse or survival when tested prospectively. *measured in dogs with this disease.* Gustafson 2021, [PMID 34263337](https://pubmed.ncbi.nlm.nih.gov/34263337/), [doi 10.1007/s00280-021-04325-y](<https://doi.org/10.1007/s00280-021-04325-y>)
- In visible spread, a different chemotherapy drug shrank the disease in 2 of 17 dogs. *measured in dogs with this disease.* Batschinski 2014, [PMID 22985083](https://pubmed.ncbi.nlm.nih.gov/22985083/), [doi 10.1111/j.1476-5829.2012.00355.x](<https://doi.org/10.1111/j.1476-5829.2012.00355.x>)
- To be tested against it in the closing work: chemotherapy, targeted drugs, antibodies and antibody-drug conjugates, cell therapies, vaccines, activators of the body's scavenger cells, viruses that infect tumour cells, radioactive drugs, starving the tumour of a fuel, drugs aimed at how genes are switched on and off.

**R4. Cells that become resistant under treatment.** Status: NOT YET SCORED.

- Exposing dog tumour cells to doxorubicin switched on the pump that expels the drug; the cells then held less doxorubicin and were less sensitive to a second drug. *measured in dog tumour cells in the laboratory.* Mealey 1998, [PMID 9585065](https://pubmed.ncbi.nlm.nih.gov/9585065/), [doi 10.1016/s0304-3835(98)00004-4](<https://doi.org/10.1016/s0304-3835(98)00004-4>)
- Small particles shed by carboplatin-resistant dog tumour cells passed the resistance to sensitive cells. *measured in dog tumour cells in the laboratory.* Weinman 2021, [PMID 33933069](https://pubmed.ncbi.nlm.nih.gov/33933069/), [doi 10.1186/s12935-021-01943-7](<https://doi.org/10.1186/s12935-021-01943-7>)
- Repeated carboplatin exposure drove dog tumour cells into a more mobile, invasive state as resistance rose. *measured in dog tumour cells in the laboratory.* Hodge 2023, [PMID 36980828](https://pubmed.ncbi.nlm.nih.gov/36980828/), [doi 10.3390/genes14030558](<https://doi.org/10.3390/genes14030558>)
- Dog tumour cells resisted a class of cell-division inhibitors; drug pumps explained only a small part of it. *measured in dog tumour cells in the laboratory.* Cannon 2015, [PMID 23410058](https://pubmed.ncbi.nlm.nih.gov/23410058/), [doi 10.1111/vco.12018](<https://doi.org/10.1111/vco.12018>)
- To be tested against it in the closing work: chemotherapy, targeted drugs, cell therapies, vaccines, activators of the body's scavenger cells, putting a drug where the disease is.

**R5. A stem-like fraction that chemotherapy spares.** Status: NOT YET SCORED.

- Dog tumour cell lines contain cells that form free-floating colonies and carry embryonic stem-cell markers. *measured in dog tumour cells in the laboratory.* Wilson 2008, [PMID 17851099](https://pubmed.ncbi.nlm.nih.gov/17851099/), [doi 10.1016/j.tvjl.2007.07.025](<https://doi.org/10.1016/j.tvjl.2007.07.025>)
- Stem-like cells were grown from primary dog tumours; a diabetes drug slowed them. *measured in dog tumour cells in the laboratory.* Gatti 2016, [PMID 27506084](https://pubmed.ncbi.nlm.nih.gov/27506084/)
- High sugar levels pushed dog tumour stem-like cells to maintain themselves through a sugar-tagging pathway; silencing its enzyme slowed tumours in mice. *measured in dog tumour cells in the laboratory.* Wang 2026, [PMID 42587769](https://pubmed.ncbi.nlm.nih.gov/42587769/), [doi 10.3390/cells15151359](<https://doi.org/10.3390/cells15151359>)
- To be tested against it in the closing work: starving the tumour of a fuel, drugs aimed at how genes are switched on and off, cell therapies, vaccines, targeted drugs.

**R6. Cells that sit quiet and wake after treatment has stopped.** Status: NOT YET SCORED.

- Of 90 dogs still alive a year after diagnosis, 49 (54%) went on to develop spread; median survival beyond the year was 243 days, range 1 to 1,899. *measured in dogs with this disease.* Culp 2014, [PMID 25356715](https://pubmed.ncbi.nlm.nih.gov/25356715/), [doi 10.2460/javma.245.10.1141](<https://doi.org/10.2460/javma.245.10.1141>)
- In people with no visible spread, tumour cells were already in the marrow of 15 of 28 at diagnosis; 4 of those relapsed against none of 10 without them. *measured in people with the same tumour.* Bruland 2005, [PMID 16000559](https://pubmed.ncbi.nlm.nih.gov/16000559/), [doi 10.1158/1078-0432.CCR-05-0165](<https://doi.org/10.1158/1078-0432.CCR-05-0165>)
- To be tested against it in the closing work: vaccines, cell therapies, activators of the body's scavenger cells, checkpoint antibodies and immune signalling proteins, drugs aimed at the dog's own cells that help the tumour, starving the tumour of a fuel.

**R7. Deposits in bone outlast deposits in lung.** Status: NOT YET SCORED.

- Under cisplatin after surgery, 9 of 19 dogs were put to sleep for deposits in bone and 5 for deposits in lung; the share lost to bone was significantly higher than in dogs given no chemotherapy. *measured in dogs with this disease.* Berg 1992, [PMID 1639715](https://pubmed.ncbi.nlm.nih.gov/1639715/)
- At necropsy bone was the second most common site, in about 40% of dogs with spread, and 13 of 71 had spread mainly to bone. *measured in dogs with this disease.* Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>)
- Adding a bone-protecting drug to carboplatin changed neither relapse nor survival. *measured in dogs with this disease.* Kozicki 2015, [PMID 23663234](https://pubmed.ncbi.nlm.nih.gov/23663234/), [doi 10.1111/vco.12040](<https://doi.org/10.1111/vco.12040>)
- To be tested against it in the closing work: radioactive drugs, radiation from outside the body, drugs that act on bone, cell therapies, activators of the body's scavenger cells, destroying a deposit in place.

**R8. Regrowth in the limb when the limb is kept.** Status: NOT YET SCORED.

- Regrowth in the kept limb in 24% of 45 dogs with a metal implant, in 2 of 27 limbs and 4 of 18 limbs with two bone-transfer techniques. *measured in dogs with this disease.* Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/), [doi 10.1111/vsu.12423](<https://doi.org/10.1111/vsu.12423>); Seguin 2017, [PMID 28792618](https://pubmed.ncbi.nlm.nih.gov/28792618/), [doi 10.1111/vsu.12698](<https://doi.org/10.1111/vsu.12698>); Seguin 2019, [PMID 30467870](https://pubmed.ncbi.nlm.nih.gov/30467870/), [doi 10.1111/vsu.13132](<https://doi.org/10.1111/vsu.13132>)
- Whether the surgeon got all of it decided regrowth, spread and survival in 17 dogs with upper-arm tumours. *measured in dogs with this disease.* Kuntz 1998, [PMID 9749511](https://pubmed.ncbi.nlm.nih.gov/9749511/), [doi 10.1111/j.1532-950x.1998.tb00150.x](<https://doi.org/10.1111/j.1532-950x.1998.tb00150.x>)
- Imaging read the tumour as shorter than it was in some limbs. *measured in dogs with this disease.* Davis 2002, [PMID 11990963](https://pubmed.ncbi.nlm.nih.gov/11990963/), [doi 10.2460/javma.2002.220.1171](<https://doi.org/10.2460/javma.2002.220.1171>)
- Microwave heating killed between 30% and 90% of the primary, never all of it. *measured in dogs with this disease.* Salyer 2020, [PMID 32697356](https://pubmed.ncbi.nlm.nih.gov/32697356/), [doi 10.1111/vsu.13491](<https://doi.org/10.1111/vsu.13491>)
- To be tested against it in the closing work: surgery on the primary and on deposits, radiation from outside the body, putting a drug where the disease is, destroying a deposit in place, drugs that act on bone.

**R9. Deposits behind the brain and eye barriers.** Status: NOT YET SCORED.

- Brain deposits in 7% of Rottweilers against 0% of other breeds. *measured in dogs with this disease.* McNeill 2007, [PMID 19754792](https://pubmed.ncbi.nlm.nih.gov/19754792/), [doi 10.1111/j.1476-5829.2006.00116.x](<https://doi.org/10.1111/j.1476-5829.2006.00116.x>)
- One dog's deposit in the eye appeared months before spread anywhere else. *measured in dogs with this disease.* Yoshikawa 2008, [PMID 18772558](https://pubmed.ncbi.nlm.nih.gov/18772558/), [doi 10.1292/jvms.70.825](<https://doi.org/10.1292/jvms.70.825>)
- To be tested against it in the closing work: putting a drug where the disease is, radiation from outside the body, chemotherapy, targeted drugs, cell therapies.

**R10. Spread through the lymph nodes.** Status: NOT YET SCORED.

- The regional node held tumour in 10 of 228 dogs at amputation; those dogs relapsed at a median of 48 days against 238, and died at 59 days against 318. *measured in dogs with this disease.* Hillers 2005, [PMID 15844430](https://pubmed.ncbi.nlm.nih.gov/15844430/), [doi 10.2460/javma.2005.226.1364](<https://doi.org/10.2460/javma.2005.226.1364>)
- To be tested against it in the closing work: surgery on the primary and on deposits, radiation from outside the body, chemotherapy, vaccines, cell therapies.

**R11. Many different clones in one dog.** Status: NOT YET SCORED.

- Dog tumours have few single-letter mutations (median 1.98 per million letters, with a trend to more in deposits than in the primary) and heavily rearranged chromosomes; the main guardian gene is altered in 71%. *measured in dogs with this disease.* Gardner 2019, [PMID 31341965](https://pubmed.ncbi.nlm.nih.gov/31341965/), [doi 10.1038/s42003-019-0487-2](<https://doi.org/10.1038/s42003-019-0487-2>)
- Somatic variants per tumour ranged from 145 to 2,697 across 26 samples. *measured in dogs with this disease.* Das 2021, [PMID 34635775](https://pubmed.ncbi.nlm.nih.gov/34635775/), [doi 10.1038/s42003-021-02683-0](<https://doi.org/10.1038/s42003-021-02683-0>)
- All eight dog tumour cell lines showed fused chromosome ends, a sign of ongoing chromosome instability. *measured in dog tumour cells in the laboratory.* Maeda 2012, [PMID 22916246](https://pubmed.ncbi.nlm.nih.gov/22916246/), [doi 10.1371/journal.pone.0043355](<https://doi.org/10.1371/journal.pone.0043355>)
- To be tested against it in the closing work: chemotherapy, radioactive drugs, activators of the body's scavenger cells, viruses that infect tumour cells, cell therapies, vaccines.

**R12. The target is missing on some of the cells.** Status: NOT YET SCORED.

- A vaccine against one surface protein looked promising in 18 dogs and gave no significant gain in the larger follow-up. *measured in dogs with this disease.* Mason 2016, [PMID 26994144](https://pubmed.ncbi.nlm.nih.gov/26994144/), [doi 10.1158/1078-0432.CCR-16-0088](<https://doi.org/10.1158/1078-0432.CCR-16-0088>); Mason 2025, [PMID 39955616](https://pubmed.ncbi.nlm.nih.gov/39955616/), [doi 10.1016/j.ymthe.2025.02.023](<https://doi.org/10.1016/j.ymthe.2025.02.023>)
- A homing receptor was present in 8 of 11 primaries and only 2 of 8 lung deposits, so a deposit need not carry what its primary carries. *measured in dogs with this disease.* Fan 2008, [PMID 18466248](https://pubmed.ncbi.nlm.nih.gov/18466248/), [doi 10.1111/j.1939-1676.2008.0089.x](<https://doi.org/10.1111/j.1939-1676.2008.0089.x>)
- Two different ways of keeping chromosome ends long are in use: one enzyme-based in 73% of 67 tumours, the other in 10 of 50. *measured in dogs with this disease.* Kow 2008, [PMID 18761602](https://pubmed.ncbi.nlm.nih.gov/18761602/), [doi 10.1111/j.1939-1676.2008.0175.x](<https://doi.org/10.1111/j.1939-1676.2008.0175.x>); Bicanova 2021, [PMID 33211388](https://pubmed.ncbi.nlm.nih.gov/33211388/), [doi 10.1111/vco.12665](<https://doi.org/10.1111/vco.12665>)
- A surface protein used as a cell-therapy target is on most dog tumours, not all. *measured in dogs with this disease.* Cao 2024, [PMID 38554158](https://pubmed.ncbi.nlm.nih.gov/38554158/), [doi 10.1007/s00262-024-03642-4](<https://doi.org/10.1007/s00262-024-03642-4>)
- To be tested against it in the closing work: cell therapies, antibodies and antibody-drug conjugates, antibodies that bring T cells to the tumour, vaccines, activators of the body's scavenger cells, chemotherapy.

**R13. A blocked growth signal has a spare.** Status: NOT YET SCORED.

- Blocking one growth-control pathway added nothing to standard care in 324 dogs. *measured in dogs with this disease.* LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>)
- A multi-kinase inhibitor given as maintenance added nothing in 126 dogs. *measured in dogs with this disease.* London 2015, [PMID 25923466](https://pubmed.ncbi.nlm.nih.gov/25923466/), [doi 10.1371/journal.pone.0124889](<https://doi.org/10.1371/journal.pone.0124889>)
- Two separate growth pathways carry mutations, one in 37% of tumours and the other in 17%. *measured in dogs with this disease.* Gardner 2019, [PMID 31341965](https://pubmed.ncbi.nlm.nih.gov/31341965/), [doi 10.1038/s42003-019-0487-2](<https://doi.org/10.1038/s42003-019-0487-2>)
- To be tested against it in the closing work: targeted drugs, chemotherapy, drugs aimed at how genes are switched on and off, starving the tumour of a fuel.

**R14. No immune cells inside the tumour.** Status: NOT YET SCORED.

- Dog tumours fall into three types by their surroundings, one of them an immune desert; the same three types are found in people and predict their outcome. *measured in dogs with this disease.* Patkar 2024, [PMID 39412757](https://pubmed.ncbi.nlm.nih.gov/39412757/), [doi 10.1158/1078-0432.CCR-24-1854](<https://doi.org/10.1158/1078-0432.CCR-24-1854>)
- T cells were plentiful around dog tumours and rare inside them. *measured in dogs with this disease.* Cascio 2021, [PMID 33387703](https://pubmed.ncbi.nlm.nih.gov/33387703/), [doi 10.1016/j.vetimm.2020.110169](<https://doi.org/10.1016/j.vetimm.2020.110169>)
- Immune-related genes are expressed at low levels in dog tumours. *measured in dogs with this disease.* Gardner 2019, [PMID 31341965](https://pubmed.ncbi.nlm.nih.gov/31341965/), [doi 10.1038/s42003-019-0487-2](<https://doi.org/10.1038/s42003-019-0487-2>)
- To be tested against it in the closing work: cell therapies, viruses that infect tumour cells, activators of the body's scavenger cells, radiation from outside the body, checkpoint antibodies and immune signalling proteins, antibodies that bring T cells to the tumour.

**R15. Brakes on the immune cells that are there.** Status: NOT YET SCORED.

- Dogs with this disease had fewer killer T cells and more regulatory T cells in the blood than healthy dogs, and a low ratio of the two went with shorter survival. *measured in dogs with this disease.* Biller 2010, [PMID 20666983](https://pubmed.ncbi.nlm.nih.gov/20666983/), [doi 10.1111/j.1939-1676.2010.0557.x](<https://doi.org/10.1111/j.1939-1676.2010.0557.x>)
- Three brake signals are displayed by dog tumours, at higher levels in deposits than in primaries. *measured in dogs with this disease.* Cascio 2021, [PMID 33387703](https://pubmed.ncbi.nlm.nih.gov/33387703/), [doi 10.1016/j.vetimm.2020.110169](<https://doi.org/10.1016/j.vetimm.2020.110169>)
- To be tested against it in the closing work: checkpoint antibodies and immune signalling proteins, cell therapies, chemotherapy.

**R16. The tumour stops showing its flags to T cells.** Status: NOT YET SCORED.

- In people, the molecule that shows tumour fragments to T cells was lost or reduced in 13 of 25 primaries and 7 of 8 deposits. *measured in people with the same tumour.* Tsukahara 2006, [PMID 16995877](https://pubmed.ncbi.nlm.nih.gov/16995877/), [doi 10.1111/j.1349-7006.2006.00317.x](<https://doi.org/10.1111/j.1349-7006.2006.00317.x>)
- A second human series found it negative or weak in only 6% and patchy in 38%, with no difference between stages. The two series disagree, so the share is a bounded unknown to be swept, not a number. *measured in people with the same tumour.* Sundara 2017, [PMID 27853827](https://pubmed.ncbi.nlm.nih.gov/27853827/), [doi 10.1007/s00262-016-1925-3](<https://doi.org/10.1007/s00262-016-1925-3>)
- Not measured in dogs with this tumour (searched). In the dog, T cells grown from tumours do depend on that molecule to recognise their target. *context only, measured in dog tumour cells in the laboratory.* Foos 2026, [PMID 42212155](https://pubmed.ncbi.nlm.nih.gov/42212155/), [doi 10.3389/fimmu.2026.1810955](<https://doi.org/10.3389/fimmu.2026.1810955>)
- To be tested against it in the closing work: cell therapies, activators of the body's scavenger cells, antibodies and antibody-drug conjugates, drugs aimed at how genes are switched on and off, radiation from outside the body.

**R17. The tumour does not give the natural killer cell its trigger.** Status: NOT YET SCORED.

- In untreated tumours of this type in dogs, the gene for the natural killer cell's main activating receptor was expressed at low absolute level, alongside low CD3 and CD8. In the same programme, radiation of the tumour sensitised it to killer cells given into the lesion, which is the other side of the same finding: the trigger can be restored. *measured in dogs with this disease.* Judge 2020, [PMID 32084139](https://pubmed.ncbi.nlm.nih.gov/32084139/), [doi 10.1371/journal.pone.0224775](<https://doi.org/10.1371/journal.pone.0224775>)
- To be tested against it in the closing work: cell therapies, activators of the body's scavenger cells, radiation from outside the body, checkpoint antibodies and immune signalling proteins.

**R18. The cell shows the signal that stops a scavenger cell eating it.** Status: NOT YET SCORED.

- In 24 biopsies of this tumour the do-not-eat-me protein was present in 20.8%, and being present went with spread already at diagnosis. Blocking it did not kill the cells or make them die on their own -- viability and death were unchanged -- but scavenger cells pre-treated with the blocking antibody ate significantly more of them. So the signal defeats the eating, not the marking. *measured in people with the same tumour.* Ko 2024, [PMID 39594611](https://pubmed.ncbi.nlm.nih.gov/39594611/), [doi 10.3390/cells13221862](<https://doi.org/10.3390/cells13221862>)
- In the same tumour, the protein was higher in tumour than in the patient's own adjacent tissue and than in normal bone-forming cells, 80% to 99% of the stem-like fraction carried it, a higher level went with shorter time to progression and shorter survival, and blocking it cut spontaneous lung spread in mice and raised eating. *measured in people with the same tumour.* Xu 2015, [PMID 26093091](https://pubmed.ncbi.nlm.nih.gov/26093091/), [doi 10.18632/oncotarget.4282](<https://doi.org/10.18632/oncotarget.4282>)
- CHEMOTHERAPY RAISES IT. In this tumour, chemotherapy markedly increased the signal; the chain was measured -- scavenger cells reply to chemotherapy with interleukin-18, the tumour cell raises an amino-acid transporter, takes up more leucine and glutamine, and switches the signal on through mTORC1 and c-Myc. Removing the transporter, or inhibiting it with a drug, lowered the signal, drew in more scavenger cells, raised eating and made the tumour more sensitive to doxorubicin in mice. *measured in people with the same tumour.* Wang 2022, [PMID 36274066](https://pubmed.ncbi.nlm.nih.gov/36274066/), [doi 10.1038/s41467-022-34064-4](<https://doi.org/10.1038/s41467-022-34064-4>)
- In the dog the same axis is conserved, biochemically and functionally, and a canine-blocking molecule has been made: high-affinity variants of the scavenger cell's receptor, as antibody fusions, which raised eating of canine cancer cells and worked alone in mice carrying canine tumour. This is the species bridge, measured in another canine tumour. *context only, measured in dog tumour cells in the laboratory.* Weiskopf 2016, [PMID 27856424](https://pubmed.ncbi.nlm.nih.gov/27856424/), [doi 10.1158/2326-6066.CIR-16-0105](<https://doi.org/10.1158/2326-6066.CIR-16-0105>)
- To be tested against it in the closing work: activators of the body's scavenger cells, antibodies and antibody-drug conjugates, starving the tumour of a fuel, drugs that remove a brake on the dog's own scavenger cells.

**R19. The cell turns up the proteins that switch complement off.** Status: NOT YET SCORED.

- The three membrane proteins that protect a cell from its own complement are deregulated in cancer, tumours losing one and strongly overexpressing others, which the authors give as a MAJOR LIMITATION on using antibodies as single agents; sensitivity is restored by antibodies against the functional domains of those proteins. *read in a secondary source.* Durrant 2001, [PMID 11757799](https://pubmed.ncbi.nlm.nih.gov/11757799/) (review, no DOI)
- One of the three is overexpressed on this tumour specifically, and was targeted in patients with it: 28 young patients vaccinated with an antibody that mimics it, within one to six months of marrow-suppressing chemotherapy. 20 of 28 (71%, 95% CI 51-87) made a T-cell response to the vaccine and not to plain antibody, 13 of 22 (59%) made antigen-specific interferon, 9 of 28 (32%) made weak antibody against the protein itself, and there was no clinically significant toxicity. *measured in people with the same tumour.* Pritchard-Jones 2005, [PMID 15798769](https://pubmed.ncbi.nlm.nih.gov/15798769/), [doi 10.1038/sj.bjc.6602500](<https://doi.org/10.1038/sj.bjc.6602500>)
- Replicated in the same tumour with a wider panel: 7 of 21 made an interferon response to the vaccine, and 5 of 14 (36%) made responses to the NATIVE protein, which the less sensitive assays missed. Immunogenicity is shown; a survival effect is not. *measured in people with the same tumour.* Ullenhag 2008, [PMID 18508409](https://pubmed.ncbi.nlm.nih.gov/18508409/), [doi 10.1016/j.clim.2008.03.512](<https://doi.org/10.1016/j.clim.2008.03.512>)
- To be tested against it in the closing work: antibodies and antibody-drug conjugates, vaccines, cell therapies.

**R20. The cell sheds its own stress trigger as a soluble decoy.** Status: NOT YET SCORED.

- Dogs with lymphoma had higher blood levels of the soluble forms of both stress triggers than eight healthy dogs, while the triggers themselves were present on the tumour (one in 26% of 27 cases, the other in 74%). Measured in dogs, in another tumour. *measured in dogs in general.* Lopez-Montano 2023, [PMID 37672843](https://pubmed.ncbi.nlm.nih.gov/37672843/), [doi 10.1016/j.vetimm.2023.110647](<https://doi.org/10.1016/j.vetimm.2023.110647>)
- In this tumour the shedding mechanism was identified: the trigger is cut off its outer domain by a matrix-degrading enzyme, and an inhibitor of that enzyme stopped the soluble form being released. Human cell lines. *measured in human tumour cells in the laboratory.* Sun 2011, [PMID 21143201](https://pubmed.ncbi.nlm.nih.gov/21143201/), [doi 10.1042/CBI20100431](<https://doi.org/10.1042/CBI20100431>)
- To be tested against it in the closing work: cell therapies, drugs aimed at how genes are switched on and off, activators of the body's scavenger cells, targeted drugs.

**R21. The dog's own scavenger cells are recruited to help the tumour.** Status: NOT YET SCORED.

- Dog tumour cells release a signal that draws in circulating scavenger cells; a blood-pressure drug blocked it at ten times its usual dose. *measured in dogs with this disease.* Regan 2022, [PMID 34580111](https://pubmed.ncbi.nlm.nih.gov/34580111/), [doi 10.1158/1078-0432.CCR-21-2105](<https://doi.org/10.1158/1078-0432.CCR-21-2105>)
- Before any deposit forms, the lungs of dogs with this disease already hold more scavenger and marrow-derived cells than healthy lungs. *measured in dogs with this disease.* Kerboeuf 2025, [PMID 39526499](https://pubmed.ncbi.nlm.nih.gov/39526499/), [doi 10.1111/vco.13026](<https://doi.org/10.1111/vco.13026>)
- A low count of circulating scavenger cells before treatment went with later relapse. *measured in dogs with this disease.* Das 2021, [PMID 34635775](https://pubmed.ncbi.nlm.nih.gov/34635775/), [doi 10.1038/s42003-021-02683-0](<https://doi.org/10.1038/s42003-021-02683-0>)
- DIRECTION WARNING. Inside the primary the opposite holds: more scavenger cells went with LONGER time to relapse and longer survival in two series. A drug that simply removes these cells could do harm. *measured in dogs with this disease.* Withers 2019, [PMID 30156029](https://pubmed.ncbi.nlm.nih.gov/30156029/), [doi 10.1111/vco.12444](<https://doi.org/10.1111/vco.12444>); Chamel 2026, [PMID 41474225](https://pubmed.ncbi.nlm.nih.gov/41474225/), [doi 10.1111/vco.70039](<https://doi.org/10.1111/vco.70039>)
- To be tested against it in the closing work: drugs aimed at the dog's own cells that help the tumour, activators of the body's scavenger cells, checkpoint antibodies and immune signalling proteins.

**R22. Surgery and chemotherapy blunt the immune attack.** Status: NOT YET SCORED.

- The killing power of blood immune cells fell after surgery and again after chemotherapy, by 18.2 points (plus or minus 16.1) from start to end of treatment; the dogs in which it rose lived longer. *measured in dogs with this disease.* Rebhun 2025, [PMID 41209004](https://pubmed.ncbi.nlm.nih.gov/41209004/), [doi 10.3389/fimmu.2025.1672790](<https://doi.org/10.3389/fimmu.2025.1672790>)
- A scavenger-cell activator lengthened survival when given after chemotherapy (14.4 against 9.8 months) and did nothing when given during it (64 dogs). *measured in dogs with this disease.* Kurzman 1995, [PMID 9815961](https://pubmed.ncbi.nlm.nih.gov/9815961/)
- Starting chemotherapy within 5 days of amputation went with later progression (375 against 202 days) and longer survival (445 against 239 days). *measured in dogs with this disease.* Marconato 2021, [PMID 34516257](https://pubmed.ncbi.nlm.nih.gov/34516257/), [doi 10.2460/javma.259.7.749](<https://doi.org/10.2460/javma.259.7.749>)
- To be tested against it in the closing work: activators of the body's scavenger cells, vaccines, cell therapies, checkpoint antibodies and immune signalling proteins, chemotherapy.

**R23. Machinery for surviving arrival in the lung.** Status: NOT YET SCORED.

- A death signal the lung uses against arriving cells was lower in lung deposits than in the primary; inhaled chemotherapy brought it back. *measured in dogs with this disease.* Rodriguez 2010, [PMID 19803732](https://pubmed.ncbi.nlm.nih.gov/19803732/), [doi 10.1089/jamp.2009.0773](<https://doi.org/10.1089/jamp.2009.0773>)
- A protein linking the cell's surface to its skeleton gave tumour cells an early survival advantage on reaching the lung in mice, and high levels in dog tumours went with early spread. *measured in dogs with this disease.* Khanna 2004, [PMID 14704791](https://pubmed.ncbi.nlm.nih.gov/14704791/), [doi 10.1038/nm982](<https://doi.org/10.1038/nm982>)
- To be tested against it in the closing work: putting a drug where the disease is, drugs aimed at the dog's own cells that help the tumour, checkpoint antibodies and immune signalling proteins, activators of the body's scavenger cells.

**R24. Low oxygen and new blood vessels.** Status: NOT YET SCORED.

- Low oxygen was found in one of two dog tumours of this type that were scanned. *measured in dogs with this disease.* Bruehlmeier 2005, [PMID 16229439](https://pubmed.ncbi.nlm.nih.gov/16229439/), [doi 10.1111/j.1740-8261.2005.00065.x](<https://doi.org/10.1111/j.1740-8261.2005.00065.x>)
- High levels of the signal that grows new vessels went with earlier relapse. *measured in dogs with this disease.* Gola 2024, [PMID 39595235](https://pubmed.ncbi.nlm.nih.gov/39595235/), [doi 10.3390/ani14223181](<https://doi.org/10.3390/ani14223181>)
- A drug that blocks that signal's receptor added nothing as maintenance. *measured in dogs with this disease.* London 2015, [PMID 25923466](https://pubmed.ncbi.nlm.nih.gov/25923466/), [doi 10.1371/journal.pone.0124889](<https://doi.org/10.1371/journal.pone.0124889>)
- To be tested against it in the closing work: radiation from outside the body, targeted drugs, drugs aimed at the dog's own cells that help the tumour, destroying a deposit in place.

**R25. The cell changes what it feeds on.** Status: NOT YET SCORED.

- The main sugar transporter was present in 27 of 44 dog tumours and did not track with outcome. *measured in dogs with this disease.* Petty 2008, [PMID 19178673](https://pubmed.ncbi.nlm.nih.gov/19178673/), [doi 10.1111/j.1476-5829.2007.00155.x](<https://doi.org/10.1111/j.1476-5829.2007.00155.x>)
- Dog tumour cells that were better at re-forming colonies had switched on fat-making genes; others had switched on fat-burning genes. *measured in dog tumour cells in the laboratory.* Kim 2018, [PMID 29152836](https://pubmed.ncbi.nlm.nih.gov/29152836/), [doi 10.1111/vco.12368](<https://doi.org/10.1111/vco.12368>)
- High sugar levels supported the stem-like cells of dog tumours. *measured in dog tumour cells in the laboratory.* Wang 2026, [PMID 42587769](https://pubmed.ncbi.nlm.nih.gov/42587769/), [doi 10.3390/cells15151359](<https://doi.org/10.3390/cells15151359>)
- To be tested against it in the closing work: starving the tumour of a fuel.

**N1. A new primary tumour in another bone.** Status: NOT YET SCORED.

- X-ray surveys of the whole skeleton found another unsuspected tumour site in 7.1% of 42 dogs with primary bone tumours, and tumours in several bones at once made up 9.5% of cases. *measured in dogs with this disease.* LaRue 1986, [PMID 3457000](https://pubmed.ncbi.nlm.nih.gov/3457000/)
- In one large breed, bone sarcoma was diagnosed in 12.6% of 683 dogs during follow-up. Those neutered before one year of age had about a one in four lifetime risk and were 3.8 times (males) and 3.1 times (females) as likely to develop it as dogs left entire. *measured in dogs with this disease.* Cooley 2002, [PMID 12433723](https://pubmed.ncbi.nlm.nih.gov/12433723/)
- A new bone lesion cannot be told apart from a deposit on the necropsy data: an older series records them together as 'skeletal sites or second primary bone lesions'. *read in a secondary source.* Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), as quoted in Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/)
- To be tested against it in the closing work: vaccines, drugs that act on bone, surgery on the primary and on deposits, radiation from outside the body.

**N2. A different cancer.** Status: NOT YET SCORED.

- A second, unrelated cancer was found at necropsy in 10 of 83 dogs (12%). *measured in dogs with this disease.* Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>)
- At staging, 12 of 71 dogs had findings highly suspicious for or confirmed as a second malignancy. *measured in dogs with this disease.* Crooks 2021, [PMID 33629412](https://pubmed.ncbi.nlm.nih.gov/33629412/), [doi 10.1111/vru.12959](<https://doi.org/10.1111/vru.12959>)

**D1. Pain and fracture at the primary.** Status: NOT YET SCORED.

- After focused radiation instead of surgery the bone broke in 41% of 123 dogs, and in 23%, 35% and 57% by how much bone the scan showed destroyed. *measured in dogs with this disease.* Martin 2021, [PMID 33403752](https://pubmed.ncbi.nlm.nih.gov/33403752/), [doi 10.1111/vco.12674](<https://doi.org/10.1111/vco.12674>); Martin 2022, [PMID 34672060](https://pubmed.ncbi.nlm.nih.gov/34672060/), [doi 10.1111/vru.13033](<https://doi.org/10.1111/vru.13033>)
- With palliative radiation alone, median survival was 109 to 119 days in 165 dogs. *measured in dogs with this disease.* Ringdahl-Mayland 2022, [PMID 35619604](https://pubmed.ncbi.nlm.nih.gov/35619604/), [doi 10.3389/fvets.2022.892297](<https://doi.org/10.3389/fvets.2022.892297>)
- To be tested against it in the closing work: surgery on the primary and on deposits, drugs that act on bone, radiation from outside the body, destroying a deposit in place.

**D2. Breathing failure from deposits in the lung.** Status: NOT YET SCORED.

- The lungs were the first site of visible spread in 60.8% of 162 dogs treated by amputation alone, and 54 of the 71 dogs with spread at necropsy had lung deposits. *measured in dogs with this disease.* Spodnick 1992, [PMID 1577656](https://pubmed.ncbi.nlm.nih.gov/1577656/); Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>)
- Dogs already showing spread at diagnosis lived a median of 76 days. *measured in dogs with this disease.* Boston 2006, [PMID 16784383](https://pubmed.ncbi.nlm.nih.gov/16784383/), [doi 10.2460/javma.228.12.1905](<https://doi.org/10.2460/javma.228.12.1905>)
- To be tested against it in the closing work: surgery on the primary and on deposits, destroying a deposit in place, putting a drug where the disease is, checkpoint antibodies and immune signalling proteins.

**D3. Fracture and spinal cord pressure from deposits in other bones.** Status: NOT YET SCORED.

- 9 of 19 dogs on chemotherapy were put to sleep for deposits in bone. *measured in dogs with this disease.* Berg 1992, [PMID 1639715](https://pubmed.ncbi.nlm.nih.gov/1639715/)
- Radiation to a deposit in a vertebra gave pain control for a median of 77 days and survival of 139 days in 9 dogs. *measured in dogs with this disease.* Swift 2018, [PMID 29181871](https://pubmed.ncbi.nlm.nih.gov/29181871/), [doi 10.1111/vco.12362](<https://doi.org/10.1111/vco.12362>)
- To be tested against it in the closing work: radiation from outside the body, drugs that act on bone, radioactive drugs, surgery on the primary and on deposits.

**D4. Rhythm failure and fluid around the heart.** Status: NOT YET SCORED.

- The heart was the fifth most common site at necropsy, and 3 of 26 dogs with spread in a second series had heart deposits. *measured in dogs with this disease.* Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>)

**D5. Failure or bleeding of an abdominal organ.** Status: NOT YET SCORED.

- Kidney and liver were the third and fourth most common sites at necropsy. *measured in dogs with this disease.* Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>)
- Six dogs with liver deposits lived a mean of 35 days after they were found; three had no lung deposits. *measured in dogs with this disease.* Cesario 2016, [PMID 27113987](https://pubmed.ncbi.nlm.nih.gov/27113987/), [doi 10.1111/avj.12435](<https://doi.org/10.1111/avj.12435>)

**D6. Seizures and loss of function from deposits in the brain.** Status: NOT YET SCORED.

- Brain deposits in 7% of Rottweilers against 0% of other breeds. *measured in dogs with this disease.* McNeill 2007, [PMID 19754792](https://pubmed.ncbi.nlm.nih.gov/19754792/), [doi 10.1111/j.1476-5829.2006.00116.x](<https://doi.org/10.1111/j.1476-5829.2006.00116.x>)
- To be tested against it in the closing work: radiation from outside the body, putting a drug where the disease is.

**D7. A painful, blind eye.** Status: NOT YET SCORED.

- One reported dog. *measured in dogs with this disease.* Yoshikawa 2008, [PMID 18772558](https://pubmed.ncbi.nlm.nih.gov/18772558/), [doi 10.1292/jvms.70.825](<https://doi.org/10.1292/jvms.70.825>)
- To be tested against it in the closing work: radiation from outside the body, putting a drug where the disease is.

**D8. Painful swelling of the legs driven by lung deposits.** Status: NOT YET SCORED.

- Seen in 2 of 54 dogs with lung deposits; in one reported dog it resolved after the lung deposit was destroyed. *measured in dogs with this disease.* Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>); Mazzaccari 2017, [PMID 28940654](https://pubmed.ncbi.nlm.nih.gov/28940654/), [doi 10.1111/vsu.12723](<https://doi.org/10.1111/vsu.12723>)
- To be tested against it in the closing work: destroying a deposit in place, surgery on the primary and on deposits.

**D9. Harm from the drugs and the radiation.** Status: NOT YET SCORED.

- Low white cell counts limited the dose of carboplatin. *measured in dogs with this disease.* Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), [doi 10.1111/j.1939-1676.1996.tb02031.x](<https://doi.org/10.1111/j.1939-1676.1996.tb02031.x>)
- Side effects of any grade in 48.4% of dogs on six doses of carboplatin and 60.8% to 75.8% on the other protocols. *measured in dogs with this disease.* Selmic 2014, [PMID 24512451](https://pubmed.ncbi.nlm.nih.gov/24512451/), [doi 10.1111/jvim.12313](<https://doi.org/10.1111/jvim.12313>)
- 3 of 45 dogs admitted to hospital for gut signs; no deaths from chemotherapy. *measured in dogs with this disease.* Santamaria 2019, [PMID 31298641](https://pubmed.ncbi.nlm.nih.gov/31298641/), [doi 10.2460/javma.255.3.345](<https://doi.org/10.2460/javma.255.3.345>)
- A checkpoint antibody: grade 4 fall in platelets in 1 of 12 dogs. *measured in dogs with this disease.* Maekawa 2023, [PMID 37792729](https://pubmed.ncbi.nlm.nih.gov/37792729/), [doi 10.1371/journal.pone.0291727](<https://doi.org/10.1371/journal.pone.0291727>)
- A live bacterial vaccine: the vaccine strain was grown from 4 of 49 dogs. *measured in dogs with this disease.* Musser 2021, [PMID 32729979](https://pubmed.ncbi.nlm.nih.gov/32729979/), [doi 10.1111/vco.12642](<https://doi.org/10.1111/vco.12642>)
- Daily low-dose cyclophosphamide: stopped for bladder inflammation in 11 of 19 dogs. *measured in dogs with this disease.* Matsuyama 2018, [PMID 29772973](https://pubmed.ncbi.nlm.nih.gov/29772973/), [doi 10.2460/javma.252.11.1377](<https://doi.org/10.2460/javma.252.11.1377>)

**D10. Harm from the operation, and a dog that cannot manage on three legs.** Status: NOT YET SCORED.

- Limb-sparing with a metal implant: infection in 78% of 45 dogs and in 68% of 47; implant problems in 36%. *measured in dogs with this disease.* Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/), [doi 10.1111/vsu.12423](<https://doi.org/10.1111/vsu.12423>); Lascelles 2005, [PMID 16252138](https://pubmed.ncbi.nlm.nih.gov/16252138/), [doi 10.1245/ASO.2005.01.011](<https://doi.org/10.1245/ASO.2005.01.011>)
- 31 dogs needed the limb removed after a limb-sparing operation, most often for regrowth or infection. *measured in dogs with this disease.* Wustefeld-Janssens 2020, [PMID 31177624](https://pubmed.ncbi.nlm.nih.gov/31177624/), [doi 10.1111/vco.12513](<https://doi.org/10.1111/vco.12513>)
- Amputation is advised against in dogs whose other limbs have a nerve disorder that affects walking or a significant orthopaedic problem; the same guideline reports good mobility after amputation even in large and giant dogs. The death rate of the amputation itself was NOT read this pass. *read in a secondary source.* 2025 consensus guideline, [PMID 41059462](https://pubmed.ncbi.nlm.nih.gov/41059462/), [doi 10.3389/fvets.2025.1633593](<https://doi.org/10.3389/fvets.2025.1633593>)

**D11. The dog's natural lifespan.** Status: NOT YET SCORED.

- Median age at diagnosis 8.3 years (83 dogs) and 8.2 years (90 dogs). *measured in dogs with this disease.* Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>); Culp 2014, [PMID 25356715](https://pubmed.ncbi.nlm.nih.gov/25356715/), [doi 10.2460/javma.245.10.1141](<https://doi.org/10.2460/javma.245.10.1141>)
- Life expectancy at birth is 11.51 years for large dogs and 9.51 for giant dogs; a dog of any size alive at 8 has 5.94 more years on average. *measured in dogs in general.* Montoya 2023, [PMID 36896289](https://pubmed.ncbi.nlm.nih.gov/36896289/), [doi 10.3389/fvets.2023.1082102](<https://doi.org/10.3389/fvets.2023.1082102>)
- From the same life table, 15.1% of ALL dogs alive at 8 reach 17 (13,204 of 87,205). Large and giant dogs do worse than that, so 15.1% is a ceiling for them. *derived from measured figures.* derived from Montoya 2023, [PMID 36896289](https://pubmed.ncbi.nlm.nih.gov/36896289/), [doi 10.3389/fvets.2023.1082102](<https://doi.org/10.3389/fvets.2023.1082102>)
<!-- escape-evidence:end -->

### Site table

One compartment per row. Every row carries exactly one mark, and the code raises if a row has two
or none, so an absent site cannot read as closed. The marks before scoring are: NOT YET SCORED
(the tumour gets there and no closing work has been done), NOT SHOWN OCCUPIED (searched, and
nothing puts this disease there in its own right), N/A (the patient does not have the
compartment) and OUT OF SCOPE (a different presentation with its own course).

"Bundled in the source" means the source recorded two compartments as one category. Both rows are
then carried as occupied, because the mistake in the other direction deletes a row.

<!-- sites:begin -->
**The limb**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| the primary tumour inside the limb bone | NOT YET SCORED | measured | every dog in the case. In 83 dogs examined after death the primary was in the lower forearm bone in 32, upper arm 20, lower shin 14, lower thigh 7, ulna 3, upper shin 2, other 5. *Exists only if the limb is kept.* | pain, then a break through the weakened bone. Removing it does not by itself prolong life: see the structural facts in bone.escapes. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>) (necropsy of 83 dogs from two multi-centre trials). |
| soft tissue around the primary | NOT YET SCORED | measured, read in a secondary source | a usual feature on X-ray (new bone and swelling pushing into the soft tissue beside the bone); no count read. *Exists only if the limb is kept.* | pain and swelling; it is the tissue a limb-sparing operation has to cut around. | 2025 consensus guideline, [PMID 41059462](https://pubmed.ncbi.nlm.nih.gov/41059462/), [doi 10.3389/fvets.2025.1633593](<https://doi.org/10.3389/fvets.2025.1633593>) (secondary); one dog, with tumours in several bones, whose X-rays showed new bone forming in the soft tissue beside the bone: Aguado 2014, [PMID 24993506](https://pubmed.ncbi.nlm.nih.gov/24993506/), [doi 10.1016/j.morpho.2014.05.002](<https://doi.org/10.1016/j.morpho.2014.05.002>). |
| marrow cavity of the same bone beyond the visible tumour | NOT YET SCORED | measured | imaging read the tumour as shorter than it was in some limbs: X-ray underestimated the length substantially in 1 limb and slightly in another, and CT in 1. *Exists only if the limb is kept.* | tumour left in the bone when the limb is kept; the authors tie underestimated length to incomplete removal and regrowth. | Davis 2002, [PMID 11990963](https://pubmed.ncbi.nlm.nih.gov/11990963/), [doi 10.2460/javma.2002.220.1171](<https://doi.org/10.2460/javma.2002.220.1171>). |
| across the hip joint into the pelvis | NOT YET SCORED | measured, read in a secondary source | the one stated exception to the rule that this tumour does not cross joints: from the head of the thigh bone into the hip socket. No count read. *Exists only if the limb is kept.* | tumour left in the pelvis after a standard amputation; the guideline calls for part of the pelvis to be removed when this is present. | 2025 consensus guideline, [PMID 41059462](https://pubmed.ncbi.nlm.nih.gov/41059462/), [doi 10.3389/fvets.2025.1633593](<https://doi.org/10.3389/fvets.2025.1633593>) (secondary). |
| the amputation bed | NOT SHOWN OCCUPIED | not applicable | no report found. Searched PubMed for regrowth in the amputation bed after the whole limb is removed: no series and no case. *Exists only if the limb is amputated.* | none shown. | search recorded in docs/BONE_STATUS.md. The whole tumour-bearing bone leaves with the limb: the guideline places the cut at or above the shoulder for a forelimb, at the hip for a thigh-bone tumour, and in the upper thigh or at the hip for a tumour below the knee (2025 consensus guideline, [PMID 41059462](https://pubmed.ncbi.nlm.nih.gov/41059462/), [doi 10.3389/fvets.2025.1633593](<https://doi.org/10.3389/fvets.2025.1633593>)). |
| the kept limb after limb-sparing surgery or radiation | NOT YET SCORED | measured | regrowth in the kept limb in 24% of 45 dogs with a metal implant; up to 28% in earlier series; 2 of 27 limbs and 4 of 18 limbs with two bone-transfer techniques. After focused radiation instead of surgery the bone broke in 41% of 123 dogs. *Exists only if the limb is kept.* | pain, fracture, infection of the implant, and a second operation to remove the limb. | Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/), [doi 10.1111/vsu.12423](<https://doi.org/10.1111/vsu.12423>); Withrow 2004, [PMID 15231525](https://pubmed.ncbi.nlm.nih.gov/15231525/), [doi 10.1245/ASO.2004.10.008](<https://doi.org/10.1245/ASO.2004.10.008>); Seguin 2017, [PMID 28792618](https://pubmed.ncbi.nlm.nih.gov/28792618/), [doi 10.1111/vsu.12698](<https://doi.org/10.1111/vsu.12698>); Seguin 2019, [PMID 30467870](https://pubmed.ncbi.nlm.nih.gov/30467870/), [doi 10.1111/vsu.13132](<https://doi.org/10.1111/vsu.13132>); Martin 2021, [PMID 33403752](https://pubmed.ncbi.nlm.nih.gov/33403752/), [doi 10.1111/vco.12674](<https://doi.org/10.1111/vco.12674>). |

**Regional and blood**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| regional lymph node | NOT YET SCORED | measured | 10 of 228 dogs (4.4%) at amputation; 7 of the 26 dogs with spread in a Brazilian necropsy series. | a marker of fast disease: time to relapse 48 days against 238 without it. | Hillers 2005, [PMID 15844430](https://pubmed.ncbi.nlm.nih.gov/15844430/), [doi 10.2460/javma.2005.226.1364](<https://doi.org/10.2460/javma.2005.226.1364>); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>). |
| blood (tumour cells in circulation) | NOT YET SCORED | measured | tumour cells counted in the blood of 3 of 3 dogs before amputation, still present during chemotherapy, and rising in the 4 weeks before visible relapse or death. | it is the road to every other row, not a place the dog dies from. | Wright 2019, [PMID 31282052](https://pubmed.ncbi.nlm.nih.gov/31282052/), [doi 10.1002/cyto.a.23847](<https://doi.org/10.1002/cyto.a.23847>) (three dogs). |

**Chest**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| lung tissue | NOT YET SCORED | measured | 54 of the 71 dogs that had spread at necropsy; the first site of relapse in 60.8% of 162 dogs treated by amputation alone; 24 of 26 in the Brazilian series. | breathing failure. This is the usual way the disease kills. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>); Spodnick 1992, [PMID 1577656](https://pubmed.ncbi.nlm.nih.gov/1577656/); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>). |
| lining of the chest (pleura) | NOT YET SCORED | bundled in the source | recorded as one category with the mediastinum in the 83-dog necropsy series (count not read); one dog with tumour cells in chest fluid and nodules on the lining. | fluid around the lungs. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Mesquita 2017, [PMID 28370186](https://pubmed.ncbi.nlm.nih.gov/28370186/), [doi 10.1111/vcp.12474](<https://doi.org/10.1111/vcp.12474>) (primary in the shoulder blade). |
| mediastinum (the space between the lungs) | NOT YET SCORED | bundled in the source | recorded as one category with the chest lining in the 83-dog necropsy series; count not read. | pressure on the airways and great vessels. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>). |
| heart muscle | NOT YET SCORED | bundled in the source | the heart is the fifth most common site in the 83-dog necropsy series, recorded together with the heart sac; 3 of 26 dogs with spread in the Brazilian series. | rhythm failure. One dog (primary not shown to be in a limb) presented in complete heart block from a deposit in the conducting tissue: Moy-Trigilio 2026, [PMID 41720066](https://pubmed.ncbi.nlm.nih.gov/41720066/). | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>). |
| heart sac (pericardium) | NOT YET SCORED | bundled in the source | recorded together with heart muscle in the 83-dog necropsy series; no separate count. | fluid squeezing the heart. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>). |
| diaphragm | NOT YET SCORED | measured | its own category in the 83-dog necropsy series (count not read); 1 of 26 in the Brazilian series. | not usually the cause of death; a sign of wide spread. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>). |

**Abdomen**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| kidney | NOT YET SCORED | measured | third most common site in the 83-dog necropsy series; 3 of 5 necropsied dogs with skin deposits; 2 of 26 in the Brazilian series. | kidney failure, and it is the organ several of the candidate drugs injure. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Parachini-Winter 2019, [PMID 31294875](https://pubmed.ncbi.nlm.nih.gov/31294875/), [doi 10.1111/jvim.15557](<https://doi.org/10.1111/jvim.15557>); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>). |
| liver | NOT YET SCORED | measured | fourth most common site in the 83-dog necropsy series; in a 6-dog series, 3 had liver deposits with no lung deposits, and death followed a mean of 35 days after they were found. | liver failure or bleeding; fast once it is found. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Cesario 2016, [PMID 27113987](https://pubmed.ncbi.nlm.nih.gov/27113987/), [doi 10.1111/avj.12435](<https://doi.org/10.1111/avj.12435>). |
| spleen | NOT YET SCORED | measured | one necropsied dog with a forearm primary; also named among abdominal sites in an older 48-dog series as quoted by the 83-dog paper. | bleeding into the abdomen. | Gorman 2006, [PMID 16967427](https://pubmed.ncbi.nlm.nih.gov/16967427/), [doi 10.1111/j.1939-165x.2006.tb00149.x](<https://doi.org/10.1111/j.1939-165x.2006.tb00149.x>); Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), as quoted in Silver 2023 (secondary). |
| adrenal gland | NOT YET SCORED | measured | 1 of 26 dogs with spread in the Brazilian series, which pools limb and non-limb primaries about five to one. | none specific shown. | Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>) (found only by the Portuguese search). |
| omentum and mesentery | NOT YET SCORED | bundled in the source | inside the 'abdominal cavity' category of the 83-dog necropsy series (count not read); mesentery in 1 of 26 in the Brazilian series. | none specific shown. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>). |
| wall of the intestine | NOT YET SCORED | bundled in the source | inside the 'abdominal cavity' category of the 83-dog necropsy series (count not read); one reported dog with a deposit in the small intestine and peritonitis. | perforation of the bowel. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Collicutt 2015, [PMID 25932932](https://pubmed.ncbi.nlm.nih.gov/25932932/), [doi 10.2460/javma.246.10.1071](<https://doi.org/10.2460/javma.246.10.1071>) (title only: the record has no abstract). |
| pancreas | NOT SHOWN OCCUPIED | not applicable | one dog only, and indirect: the tumour was 'suggestive' of this type and no limb primary was shown. | none shown for this case. | Moy-Trigilio 2026, [PMID 41720066](https://pubmed.ncbi.nlm.nih.gov/41720066/), [doi 10.1016/j.jvc.2026.01.008](<https://doi.org/10.1016/j.jvc.2026.01.008>). |
| distant lymph nodes | NOT YET SCORED | bundled in the source | lymph nodes are one category in the 83-dog necropsy series, not split into regional and distant; 1 of 5 necropsied dogs with skin deposits. | none specific shown. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Parachini-Winter 2019, [PMID 31294875](https://pubmed.ncbi.nlm.nih.gov/31294875/). |

**Skeleton**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| other bones (ribs, pelvis, long bones) | NOT YET SCORED | measured | second most common site: about 40% of the dogs with spread had new bone sites, and 13 of 71 had spread mainly to bone. A scan that reads metabolism found bone lesions suspicious for spread in 10 of 66 dogs at staging that whole-body CT did not show. | pain and fracture in a dog that has already lost a limb. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>); Brody 2022, [PMID 35166445](https://pubmed.ncbi.nlm.nih.gov/35166445/), [doi 10.1111/vco.12805](<https://doi.org/10.1111/vco.12805>). A new bone lesion cannot be told apart from a second primary on these data. |
| vertebra and the space around the spinal cord | NOT YET SCORED | measured | named among the bone sites in the 83-dog necropsy series; 3 dogs with spread to a vertebra in a 9-dog radiation series; one dog left unable to walk, weak in all four legs, by a deposit in a neck vertebra. | pressure on the spinal cord: pain, then paralysis. The cord beside it limits the radiation dose. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Swift 2018, [PMID 29181871](https://pubmed.ncbi.nlm.nih.gov/29181871/), [doi 10.1111/vco.12362](<https://doi.org/10.1111/vco.12362>); Selmic 2017, [PMID 27841678](https://pubmed.ncbi.nlm.nih.gov/27841678/), [doi 10.5326/JAAHA-MS-6359](<https://doi.org/10.5326/JAAHA-MS-6359>). |
| bone marrow away from the primary | NOT YET SCORED | transferred from another population | not looked for in dogs with this case (searched, nothing found). In people with the same tumour and no visible spread, tumour cells were in the marrow of 15 of 28 (54%) at diagnosis. One dog with disease in many bones at once had marrow masses. | a reservoir for late relapse; and the organ that limits the dose of most chemotherapy. | Bruland 2005, [PMID 16000559](https://pubmed.ncbi.nlm.nih.gov/16000559/), [doi 10.1158/1078-0432.CCR-05-0165](<https://doi.org/10.1158/1078-0432.CCR-05-0165>) (people); Lee 2017, Korean J Vet Res 57(1):59-61 (one dog, many bones at once, so indirect). DIRECTION of the transfer: the dog's disease spreads earlier and faster than the human one and its blood carries more tumour cells, so the human figure is carried as a floor. |

**Nervous system and eye**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| brain tissue | NOT YET SCORED | measured | 7% of Rottweilers against 0% of other breeds in a 258-dog review; 1 of 26 in the Brazilian series; 1 of 5 necropsied dogs with skin deposits. | seizures and loss of function. | McNeill 2007, [PMID 19754792](https://pubmed.ncbi.nlm.nih.gov/19754792/), [doi 10.1111/j.1476-5829.2006.00116.x](<https://doi.org/10.1111/j.1476-5829.2006.00116.x>); Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>); Parachini-Winter 2019, [PMID 31294875](https://pubmed.ncbi.nlm.nih.gov/31294875/). |
| coverings of the brain (meninges) | NOT YET SCORED | bundled in the source | recorded together with brain tissue in the 83-dog necropsy series; no separate count. | as for the brain. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>). |
| eye | NOT YET SCORED | measured | one dog: a deposit in the front of the eye appeared months before spread anywhere else and was first read as a different tumour. | a painful blind eye. Removing the eye is not an accepted closure on this project, so this row has to close by treatment. | Yoshikawa 2008, [PMID 18772558](https://pubmed.ncbi.nlm.nih.gov/18772558/), [doi 10.1292/jvms.70.825](<https://doi.org/10.1292/jvms.70.825>). |

**Skin, muscle and mouth**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| skin | NOT YET SCORED | bundled in the source | 20 dogs reported with deposits in or under the skin, recorded as one group. Median survival after they appeared was 55 days: 94 with surgery and chemotherapy, 64 with chemotherapy alone, 11 with neither. 17 of the 20 also developed lung spread. | a sign of wide spread; ulceration. | Parachini-Winter 2019, [PMID 31294875](https://pubmed.ncbi.nlm.nih.gov/31294875/), [doi 10.1111/jvim.15557](<https://doi.org/10.1111/jvim.15557>). |
| tissue under the skin | NOT YET SCORED | bundled in the source | recorded with skin in the 20-dog series and in the 83-dog necropsy series; 6.5% of dogs in an older series as quoted by the 83-dog paper. | as for skin. | Parachini-Winter 2019, [PMID 31294875](https://pubmed.ncbi.nlm.nih.gov/31294875/); Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), as quoted in Silver 2023 (secondary). |
| muscle and body wall | NOT YET SCORED | measured | body wall inside the 'abdominal cavity' category of the 83-dog necropsy series; one necropsied dog with deposits in thigh and shoulder soft tissue; 36 dogs with soft-tissue spread outside the lung, who lived as long as dogs with lung or bone spread (250 against 270 days). | none specific shown. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Gorman 2006, [PMID 16967427](https://pubmed.ncbi.nlm.nih.gov/16967427/); Fontes 2024, [PMCID PMC11411482](https://pmc.ncbi.nlm.nih.gov/articles/PMC11411482/) ([PMID 39355701](https://pubmed.ncbi.nlm.nih.gov/39355701/)). |
| mouth | NOT YET SCORED | measured | its own category in the 83-dog necropsy series; count not read. | pain and difficulty eating. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>). |

**Not a site of this case**

| Site | Mark | Evidence that the tumour gets there | How often | What it does there | Source |
| --- | --- | --- | --- | --- | --- |
| testis or ovary | N/A | not applicable | the patient is neutered by the project's own patient model; 82 of 83 necropsied dogs and 80.9% of 744 dogs with this disease were neutered. | not applicable. | Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/); Tuohy 2019, [PMID 31887114](https://pubmed.ncbi.nlm.nih.gov/31887114/), [doi 10.1371/journal.pone.0223243](<https://doi.org/10.1371/journal.pone.0223243>). |
| a primary in the skull, jaw, spine, ribs or pelvis | OUT OF SCOPE | not applicable | a tumour starting in the trunk is more often already spread at diagnosis than one in a forelimb (odds ratio 3.28). | its own course; not modelled here. | Diessner 2019, [PMID 31006987](https://pubmed.ncbi.nlm.nih.gov/31006987/), [doi 10.1002/cam4.2177](<https://doi.org/10.1002/cam4.2177>). |
| a primary outside the skeleton | OUT OF SCOPE | not applicable | case reports only (for example a primary in the liver, or in a great vein). | its own course; not modelled here. | Tremolada 2023, [PMID 37808103](https://pubmed.ncbi.nlm.nih.gov/37808103/); Kim 2026, [PMID 42522410](https://pubmed.ncbi.nlm.nih.gov/42522410/). |
| the surface variants of this tumour | OUT OF SCOPE | not applicable | rare and slower: one reported dog lived 849 days from first presentation with lung spread. | its own course; not modelled here. | Samuels 2021, [PMID 34504888](https://pubmed.ncbi.nlm.nih.gov/34504888/), [doi 10.3389/fvets.2021.715908](<https://doi.org/10.3389/fvets.2021.715908>). |
| visible spread, or more than one bone, at diagnosis | OUT OF SCOPE | not applicable | excluded by the standing assumption of early detection. Lung spread was definite on CT in 2 of 39 dogs at staging; nodes were positive in 4.4%; such dogs lived a median of 76 days. | its own course; not modelled here. | Talbott 2017, [PMID 27906470](https://pubmed.ncbi.nlm.nih.gov/27906470/), [doi 10.1111/vsu.12579](<https://doi.org/10.1111/vsu.12579>); Hillers 2005, [PMID 15844430](https://pubmed.ncbi.nlm.nih.gov/15844430/); Boston 2006, [PMID 16784383](https://pubmed.ncbi.nlm.nih.gov/16784383/), [doi 10.2460/javma.228.12.1905](<https://doi.org/10.2460/javma.228.12.1905>). |
<!-- sites:end -->

#### Site names as the sources record them

A site that a necropsy series or a case report names, and that has no row, raises in the code.

<!-- literature-map:begin -->
46 site names as the sources record them, mapped to 30 rows. 15 of the names cover more than one row, which is where a source recorded two compartments together.

| Source | Site as the source names it | Row or rows it maps to |
| --- | --- | --- |
| Silver 2023 | lung parenchyma | lung tissue |
| Silver 2023 | thoracic cavity (pleura, mediastinum) | lining of the chest (pleura); mediastinum (the space between the lungs) |
| Silver 2023 | abdominal cavity (abdominal wall, omentum, mesentery, intestinal serosa) | muscle and body wall; omentum and mesentery; wall of the intestine |
| Silver 2023 | diaphragm | diaphragm |
| Silver 2023 | lymph nodes | regional lymph node; distant lymph nodes |
| Silver 2023 | skin / subcutis | skin; tissue under the skin |
| Silver 2023 | oral cavity | mouth |
| Silver 2023 | heart (pericardium and cardiac structures) | heart muscle; heart sac (pericardium) |
| Silver 2023 | brain (meninges and parenchyma) | brain tissue; coverings of the brain (meninges) |
| Silver 2023 | bone (ribs, vertebrae, pelvis, long bones) | other bones (ribs, pelvis, long bones); vertebra and the space around the spinal cord |
| Silver 2023 | kidney | kidney |
| Silver 2023 | liver | liver |
| Trost 2012 | lung | lung tissue |
| Trost 2012 | regional lymph nodes | regional lymph node |
| Trost 2012 | heart | heart muscle; heart sac (pericardium) |
| Trost 2012 | bone | other bones (ribs, pelvis, long bones) |
| Trost 2012 | liver | liver |
| Trost 2012 | kidney | kidney |
| Trost 2012 | adrenal gland | adrenal gland |
| Trost 2012 | mesentery | omentum and mesentery |
| Trost 2012 | diaphragm | diaphragm |
| Trost 2012 | brain | brain tissue; coverings of the brain (meninges) |
| Bergman 1996 via Silver 2023 | liver, spleen, kidney, lymph nodes (intra-abdominal) | liver; spleen; kidney; distant lymph nodes |
| Bergman 1996 via Silver 2023 | subcutaneous | tissue under the skin |
| Bergman 1996 via Silver 2023 | skeletal sites or second primary bone lesions | other bones (ribs, pelvis, long bones) |
| Spodnick 1992 | lungs | lung tissue |
| Spodnick 1992 | skeleton | other bones (ribs, pelvis, long bones) |
| Hillers 2005 | regional lymph node | regional lymph node |
| Cesario 2016 | liver | liver |
| Parachini-Winter 2019 | cutaneous or subcutaneous | skin; tissue under the skin |
| Parachini-Winter 2019 | lung, kidney, skin, liver, brain, lymph node (necropsy) | lung tissue; kidney; skin; liver; brain tissue; distant lymph nodes |
| Gorman 2006 | lungs, spleen, ribs, thigh soft tissue, interscapular region | lung tissue; spleen; other bones (ribs, pelvis, long bones); muscle and body wall |
| Yoshikawa 2008 | anterior chamber of the eye | eye |
| Swift 2018 | vertebra | vertebra and the space around the spinal cord |
| Selmic 2017 | C7 vertebra, ischium, liver | vertebra and the space around the spinal cord; other bones (ribs, pelvis, long bones); liver |
| Mesquita 2017 | pleural fluid and pleural nodules | lining of the chest (pleura) |
| Collicutt 2015 | jejunum | wall of the intestine |
| McNeill 2007 | brain (Rottweilers) | brain tissue |
| Wright 2019 | circulating tumour cells | blood (tumour cells in circulation) |
| Mitchell 2016 | kept limb: local recurrence | the kept limb after limb-sparing surgery or radiation |
| Davis 2002 | tumour length beyond the imaged margin | marrow cavity of the same bone beyond the visible tumour |
| 2025 consensus guideline | acetabulum via the round ligament | across the hip joint into the pelvis |
| 2025 consensus guideline | sunburst pattern into local soft tissues | soft tissue around the primary |
| Lee 2017 | bone marrow of the limbs (disease in many bones at once) | bone marrow away from the primary |
| Bruland 2005 | bone marrow (people, no visible spread) | bone marrow away from the primary |
| Moy-Trigilio 2026 | pericardium, myocardium, rib, kidneys, pancreas, mesentery (primary not shown in a limb) | heart sac (pericardium); heart muscle; other bones (ribs, pelvis, long bones); kidney; pancreas; omentum and mesentery |

Considered and not given a row:

- spinal cord tissue itself: no report found; the cord is injured by pressure from the vertebra row, not by a deposit inside it.
- fluid around the brain and cord: no report found in the dog for this case.
- free surface of the abdominal cavity: no report found for a limb primary; the abdominal deposits recorded are solid ones on the omentum, mesentery, bowel and body wall, which have rows.
- thyroid, bladder, prostate, mammary tissue: no report found.
<!-- literature-map:end -->

#### Organs that are both a tumour site and a harm budget

<!-- coupled-organs:begin -->
Organs that are both a place the tumour sits and an organ the treatment injures. 8 of the 9 are both, and for those the kill and the harm must be drawn together in any sweep.

| Organ | Tumour rows it holds | What injures it, with the measured rate | Source |
| --- | --- | --- | --- |
| bone marrow | bone marrow away from the primary; marrow cavity of the same bone beyond the visible tumour | platinum chemotherapy (low white cells were the dose-limiting harm in two studies); a checkpoint antibody (1 of 12 dogs with a grade 4 fall in platelets); bone-seeking and targeted radioactive agents. | Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/); Wouda 2018, [PMID 28799187](https://pubmed.ncbi.nlm.nih.gov/28799187/), [doi 10.1111/vco.12332](<https://doi.org/10.1111/vco.12332>); Maekawa 2023, [PMID 37792729](https://pubmed.ncbi.nlm.nih.gov/37792729/), [doi 10.1371/journal.pone.0291727](<https://doi.org/10.1371/journal.pone.0291727>); Magee 2021, [PMID 34383787](https://pubmed.ncbi.nlm.nih.gov/34383787/). |
| kidney | kidney | a bone-protecting drug (8 episodes of raised kidney values in 95 dogs given 166 doses; the drug was not confirmed as the cause in any); cisplatin, whose kidney harm rate was NOT read this pass. | Brewer 2022, [PMID 34859920](https://pubmed.ncbi.nlm.nih.gov/34859920/), [doi 10.1111/jvim.16335](<https://doi.org/10.1111/jvim.16335>). |
| heart | heart muscle; heart sac (pericardium) | doxorubicin. Its heart harm rate in these breeds was NOT read this pass. | to be sourced in the closing work; no figure is carried. |
| lung | lung tissue; lining of the chest (pleura) | inhaled doxorubicin (inflammation and scarring of the lung in some dogs); radiation to the chest. | Hershey 1999, [PMID 10499645](https://pubmed.ncbi.nlm.nih.gov/10499645/). |
| the bone of the kept limb | the kept limb after limb-sparing surgery or radiation | focused radiation (fracture in 41% of 123 dogs; 37% in a second series, 83% with small daily doses against 30% with large spaced doses); implants (infection in 78% of 45 and 68% of 47). | Martin 2021, [PMID 33403752](https://pubmed.ncbi.nlm.nih.gov/33403752/); Norquest 2022, [PMID 35263506](https://pubmed.ncbi.nlm.nih.gov/35263506/), [doi 10.1002/vms3.782](<https://doi.org/10.1002/vms3.782>); Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/); Lascelles 2005, [PMID 16252138](https://pubmed.ncbi.nlm.nih.gov/16252138/), [doi 10.1245/ASO.2005.01.011](<https://doi.org/10.1245/ASO.2005.01.011>). |
| spinal cord | vertebra and the space around the spinal cord | radiation to a vertebra: the cord beside it is the structure that limits the dose. | Swift 2018, [PMID 29181871](https://pubmed.ncbi.nlm.nih.gov/29181871/), [doi 10.1111/vco.12362](<https://doi.org/10.1111/vco.12362>). |
| gut | wall of the intestine | chemotherapy (3 of 45 dogs admitted to hospital for gut signs after carboplatin); a kinase inhibitor (more diarrhoea than control; 8 dogs withdrawn for side effects against 1). | Santamaria 2019, [PMID 31298641](https://pubmed.ncbi.nlm.nih.gov/31298641/), [doi 10.2460/javma.255.3.345](<https://doi.org/10.2460/javma.255.3.345>); London 2015, [PMID 25923466](https://pubmed.ncbi.nlm.nih.gov/25923466/), [doi 10.1371/journal.pone.0124889](<https://doi.org/10.1371/journal.pone.0124889>). |
| liver | liver | a checkpoint antibody (1 of 12 dogs with a grade 3 rise in a liver enzyme). | Maekawa 2023, [PMID 37792729](https://pubmed.ncbi.nlm.nih.gov/37792729/). |
| bladder | none: injured, never occupied | daily low-dose cyclophosphamide: stopped for bladder inflammation in 11 of 19 dogs (58%). Injured, never occupied. | Matsuyama 2018, [PMID 29772973](https://pubmed.ncbi.nlm.nih.gov/29772973/), [doi 10.2460/javma.252.11.1377](<https://doi.org/10.2460/javma.252.11.1377>). |
<!-- coupled-organs:end -->

#### Two access arguments under one name

<!-- access-arguments:begin -->
A row is bundled when two access arguments share a label, not only when two organs do. The guard raises on a row whose barrier LABEL joins two arguments with "or" and that is not resolved below; it raised three times while this table was written, and each time the row it named was really carrying two arguments. 9 rows audited, 0 split into separate rows, 9 resolved another way. This is an audit of the rows where two arguments were visible on a second reading, not a proof that no other row bundles: that needs a measured access figure per row, which is the closing work.

| Row | The two arguments under its name | How it is resolved |
| --- | --- | --- |
| KEPT_LIMB | a surgical bed, where the vessels were cut and the implant sits; an irradiated field, where the vessels are still there but the bone is dying | NOT SPLIT, resolved by the programme axis. These are two programmes, not two places: the same limb is left behind by an operation or by radiation, and this line already scores the grid under each programme. So a verdict for this row is only readable with the programme named, and a verdict that does not name one is not a verdict. The failure modes differ in kind, which is the evidence that the arguments are two: regrowth 24% of 45 dogs and implant infection after surgery, against the bone breaking in 41% of 123 dogs after radiation. |
| AMPUTATION_BED | a surgical bed at the stump, where the vessels were cut; an irradiated field, which this row would have only if a programme irradiated the stump | NOT SPLIT: only the first argument applies as the case is stated. The row shares its barrier label with the kept limb, which is how the audit found it, and the row is not shown occupied in any series read. If a programme irradiates the stump, this row is re-read, because then the second argument applies and its evidence is the kept limb's. |
| EYE | the front of the eye, behind the barrier between blood and the fluid in it; the back of the eye, behind the barrier between blood and the retina | NOT SPLIT, and this is the weakest of the resolutions. The two barriers are different tissues with different leakiness, and the row carries one of them. It is kept as one row because the recorded disease in this site is a deposit in the vascular coat rather than in the fluid, so the retinal argument is the binding one; the row is scored on that argument and the other is not available to flatter it. Removing the eye is not an option on this project, so the row has to close on access. |
| PLEURA | a deposit sitting on the lining, which a drug reaches through the blood; cells free in the fluid of the cavity, which a drug reaches only if it crosses into the fluid, or if it is put there | NOT SPLIT, and the distinction is kept as a condition on the verdict instead: a closure for this row has to say which of the two it covers, because a treatment given into a cavity controls a surface without clearing what is behind it. The same label is carried by the sac around the heart and by the abdominal lining, for the same reason, and the resolution is the same for all three. |
| PERICARDIUM | a deposit on the sac around the heart, reached through the blood; cells free in the fluid inside the sac | NOT SPLIT: as for the chest lining. This row is also one of the coupled organs, so the harm of treating it is charged to the same organ as the deposit. |
| OMENTUM_MESENTERY | a deposit on the abdominal lining, reached through the blood; cells free in abdominal fluid | NOT SPLIT: as for the chest lining. The evidence for occupancy here is bundled in its source with other abdominal sites, which is a separate weakness recorded in the row. |
| PRIMARY | a viable rim with its own blood supply, where the tumour is growing; a poorly perfused centre, mineralised and under pressure, where a drug arrives last | NOT SPLIT, and it is the row most likely to need splitting in the closing work. One access figure for this row would be an average over both, and the centre is where a surviving cell would sit. The reach table is empty on purpose, so nothing has been claimed over the average yet; when a reach figure is entered for this row it has to say which part it was measured in. |
| MARROW | the marrow sinusoids, which are open and where a drug arrives easily; the bone-lining niche, where a resting cell can sit against mineral | NOT SPLIT. The two arguments point opposite ways, so the row cannot be closed on the open one: this row is also the organ with the tightest harm budget, and the only row in the table whose occupancy is transferred rather than measured in this disease. |
| LUNG | a deposit large enough to have its own blood supply; a single cell in a capillary, before it has one | NOT SPLIT. Both are reached by the same two routes, blood and airway, so the arguments do not disagree about access. They disagree about what a treatment has to do, which is a kill-rate question and belongs to the closing work. |
<!-- access-arguments:end -->

### Route-by-site grid

Every cell route at every site where it operates. This is the list the closing work has to
answer, cell by cell. Routes that operate everywhere add cells automatically when a site is added.

<!-- grid:begin -->
575 cells. `?` not yet scored, `C` closed, `P` partially closed, `O` open, `.` the route does not operate at that site. Counts today: NOT YET SCORED 575, CLOSED 0, PARTIALLY CLOSED 0, OPEN 0.

| Site | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R12 | R13 | R14 | R15 | R16 | R17 | R18 | R19 | R20 | R21 | R22 | R23 | R24 | R25 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| the primary tumour inside the limb bone | . | . | ? | ? | ? | . | . | ? | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| soft tissue around the primary | . | . | ? | ? | ? | . | . | ? | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| marrow cavity of the same bone beyond the visible tumour | . | . | ? | ? | ? | . | . | ? | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| across the hip joint into the pelvis | . | . | ? | ? | ? | . | . | ? | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| the kept limb after limb-sparing surgery or radiation | . | . | ? | ? | ? | . | . | ? | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| regional lymph node | ? | . | ? | ? | ? | ? | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| blood (tumour cells in circulation) | ? | ? | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| lung tissue | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| lining of the chest (pleura) | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| mediastinum (the space between the lungs) | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| heart muscle | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| heart sac (pericardium) | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| diaphragm | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| kidney | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| liver | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| spleen | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| adrenal gland | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| omentum and mesentery | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| wall of the intestine | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| distant lymph nodes | ? | . | ? | ? | ? | ? | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| other bones (ribs, pelvis, long bones) | ? | . | ? | ? | ? | ? | ? | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| vertebra and the space around the spinal cord | ? | . | ? | ? | ? | ? | ? | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| bone marrow away from the primary | ? | . | ? | ? | ? | ? | ? | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| brain tissue | ? | . | ? | ? | ? | ? | . | . | ? | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| coverings of the brain (meninges) | ? | . | ? | ? | ? | ? | . | . | ? | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| eye | ? | . | ? | ? | ? | ? | . | . | ? | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| skin | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| tissue under the skin | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| muscle and body wall | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |
| mouth | ? | . | ? | ? | ? | ? | . | . | . | . | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? | . | ? | ? |

Routes:

- R1: It has already spread when the limb is treated
- R2: Tumour cells keep circulating through treatment
- R3: Cells the standard drugs never kill
- R4: Cells that become resistant under treatment
- R5: A stem-like fraction that chemotherapy spares
- R6: Cells that sit quiet and wake after treatment has stopped
- R7: Deposits in bone outlast deposits in lung
- R8: Regrowth in the limb when the limb is kept
- R9: Deposits behind the brain and eye barriers
- R10: Spread through the lymph nodes
- R11: Many different clones in one dog
- R12: The target is missing on some of the cells
- R13: A blocked growth signal has a spare
- R14: No immune cells inside the tumour
- R15: Brakes on the immune cells that are there
- R16: The tumour stops showing its flags to T cells
- R17: The tumour does not give the natural killer cell its trigger
- R18: The cell shows the signal that stops a scavenger cell eating it
- R19: The cell turns up the proteins that switch complement off
- R20: The cell sheds its own stress trigger as a soluble decoy
- R21: The dog's own scavenger cells are recruited to help the tumour
- R22: Surgery and chemotherapy blunt the immune attack
- R23: Machinery for surviving arrival in the lung
- R24: Low oxygen and new blood vessels
- R25: The cell changes what it feeds on
<!-- grid:end -->

### The gates every verdict is measured against

<!-- the-gates:begin -->
Fixed before any treatment is entered, so that no gate can be tuned to admit a programme that was already chosen. Every figure below is computed by the module.

**How fast the disease grows.** Derived, not carried from another line: **0.085 per day** (5th to 95th: 0.065 to 0.114), a doubling every 8.1 days. A canine line grown in mice gives 0.099 per day as an upper bound, which lands inside that range; it is a check, not an input, because the host has no immune control and the line was selected for lung spread (Barroga 1999, [PMID 10342286](https://pubmed.ncbi.nlm.nih.gov/10342286/), [doi 10.1292/jvms.61.361](<https://doi.org/10.1292/jvms.61.361>)).

| Input | Range | Grade | Source | Which way an error points |
| --- | --- | --- | --- | --- |
| days from the deposits becoming visible to death | 64 to 102 | measured in dogs with this disease | Difference between relapse and death in cohorts reporting both: 180 and 282 days in the standard arm of the 324-dog randomised trial (LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>)) and 257 and 321 days in 48 dogs (Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), [doi 10.1111/j.1939-1676.1996.tb02031.x](<https://doi.org/10.1111/j.1939-1676.1996.tb02031.x>)). | a shorter interval means faster growth, so the low end is the demanding one |
| log10 of the number of cells in the smallest deposit a chest radiograph shows | 8.26 to 8.58 | derived from measured figures | A nodule of 7 to 9 mm, measured as the threshold for reliable detection on a radiograph in 18 dogs with confirmed lung deposits, at one gram per cubic centimetre and a thousand million cells per gram: 1.8e8 to 3.8e8 cells (Nemanic 2006, [PMID 16734082](https://pubmed.ncbi.nlm.nih.gov/16734082/), [doi 10.1892/0891-6640(2006)20[508:cotras]2.0.co;2](<https://doi.org/10.1892/0891-6640(2006)20[508:cotras]2.0.co;2>)). In 33 dogs, the four whose radiographs were negative while CT was positive were ALL large or giant-breed dogs with this tumour (Armbrust 2012, [PMID 22515629](https://pubmed.ncbi.nlm.nih.gov/22515629/), [doi 10.2460/javma.240.9.1088](<https://doi.org/10.2460/javma.240.9.1088>)), so in this line's own population a radiograph is read LATE rather than early. | reading the radiograph late means the true burden at relapse is higher, which makes the derived growth SLOWER; so this quantity is biased against the programme, in the safe direction, and the low end is the demanding one |
| log10 of the number of cells at death | 11 to 12 | derived from measured figures | At a thousand million cells per gram, 1e11 to 1e12 cells is 100 g to 1 kg of tumour. In a dog of median weight 38 kg, measured in 90 dogs with this disease (Culp 2014, [PMID 25356715](https://pubmed.ncbi.nlm.nih.gov/25356715/), [doi 10.2460/javma.245.10.1141](<https://doi.org/10.2460/javma.245.10.1141>)), that is 0.3% to 2.6% of body mass. The upper end is about the mass of both lungs, so it is a PHYSICAL CEILING rather than a biological estimate: a dog cannot carry more lung deposit than it has lung. The lower end is where breathing fails rather than where tissue runs out, and no canine series in this disease weighs the deposits at death (searched). | a higher lethal burden means more doublings in the same interval, so faster growth; the upper end is a ceiling on anatomy, so the derived growth cannot be faster than it allows |
| log10 of the number of cells in the smallest deposit CT shows | 5.7 to 6.3 | derived from measured figures | About 1 mm on CT in the same 18-dog comparison (Nemanic 2006, [PMID 16734082](https://pubmed.ncbi.nlm.nih.gov/16734082/), [doi 10.1892/0891-6640(2006)20[508:cotras]2.0.co;2](<https://doi.org/10.1892/0891-6640(2006)20[508:cotras]2.0.co;2>)); 5.2e5 to 2.0e6 cells. Microscopic deposits sit below this: 2 of 10 dogs with no visible spread had them (Kerboeuf 2021, [PMID 33947432](https://pubmed.ncbi.nlm.nih.gov/33947432/), [doi 10.1186/s13028-021-00608-9](<https://doi.org/10.1186/s13028-021-00608-9>)), so CT is a floor on what is found, not a floor on what is there. | a treatment has to clear what is BELOW this too, so using it as the burden to clear flatters any programme; the microscopic finding is why the closing work sweeps below it |

Share of the spread each input carries: days from the deposits becoming visible to death, 64%; log10 of the number of cells at death, 32%; log10 of the number of cells in the smallest deposit a chest radiograph shows, 3%. The dominant one is the only one measured in this disease, which is the right way round.

**What is paid on day zero.** Per anaesthetic episode and compounded, never as one cohort average: 1 episode 1.6% (0.3% to 3.0%); 6 episodes 2.1% (0.8% to 3.5%); 10 episodes 2.6% (1.1% to 4.1%). The figure barely moves with the number of procedures, and that is the finding rather than a rounding: it is dominated by the unmeasured surgical death, whose bound is set by cohort size, so almost all of it would be there for a single operation.

| Input | Range | Grade | Source | Which way an error points |
| --- | --- | --- | --- | --- |
| chance of an anaesthetic or sedation-related death, per episode | 0.0005 to 0.0017 | measured in dogs in general | 98,036 dogs, prospective: 0.05% in healthy dogs (ASA 1-2, 95% CI 0.04-0.07), 0.17% overall (95% CI 0.14-0.19), 1.33% in sick dogs (ASA 3-5). 47% of the deaths happened after the procedure rather than during it (Brodbelt 2008, [PMID 18466167](https://pubmed.ncbi.nlm.nih.gov/18466167/), [doi 10.1111/j.1467-2995.2008.00397.x](<https://doi.org/10.1111/j.1467-2995.2008.00397.x>)). | the healthy-dog figure flatters a programme with several procedures, so it is the floor and the whole-cohort figure the ceiling; the sick-dog figure is NOT used, because this disease does not make a dog systemically ill |
| chance of a death caused by the operation itself, as an upper bound | 0 to 0.03 | derived from measured figures | No death reported among about 100 limbs in the series that report complications in detail: 45 dogs with a metal implant (Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/), [doi 10.1111/vsu.12423](<https://doi.org/10.1111/vsu.12423>)), 27 limbs (Seguin 2017, [PMID 28792618](https://pubmed.ncbi.nlm.nih.gov/28792618/), [doi 10.1111/vsu.12698](<https://doi.org/10.1111/vsu.12698>)), 20 dogs randomised between two techniques (Liptak 2006, [PMID 16911152](https://pubmed.ncbi.nlm.nih.gov/16911152/), [doi 10.1111/j.1532-950X.2006.00185.x](<https://doi.org/10.1111/j.1532-950X.2006.00185.x>)) and 8 dogs (Hodge 2011, [PMID 21311080](https://pubmed.ncbi.nlm.nih.gov/21311080/), [doi 10.5326/JAAHA-MS-5504](<https://doi.org/10.5326/JAAHA-MS-5504>)). Rule of three on 100 with no event gives 3%. | this is a bound set by the SIZE of the published series, not a measurement of the operation; it cannot fall below about 3% whatever the surgery does, so a gate that rejects a programme on this number alone is rejecting it for the size of its evidence |

Harms of keeping the limb that are not deaths:

| Complication | How often | Source |
| --- | --- | --- |
| infection of the implant or graft | 12 of 27 limbs; 62.5% of 8 dogs | Seguin 2017, [PMID 28792618](https://pubmed.ncbi.nlm.nih.gov/28792618/), [doi 10.1111/vsu.12698](<https://doi.org/10.1111/vsu.12698>); Hodge 2011, [PMID 21311080](https://pubmed.ncbi.nlm.nih.gov/21311080/), [doi 10.5326/JAAHA-MS-5504](<https://doi.org/10.5326/JAAHA-MS-5504>) |
| mechanical failure of the construct | 15 of 27 limbs; implant loosening in 3 of 8 | Seguin 2017, [PMID 28792618](https://pubmed.ncbi.nlm.nih.gov/28792618/); Hodge 2011, [PMID 21311080](https://pubmed.ncbi.nlm.nih.gov/21311080/) |
| regrowth in the field | 2 of 27 limbs; 2 of 8 dogs; 24% of 45; up to 28% in earlier series | Seguin 2017, [PMID 28792618](https://pubmed.ncbi.nlm.nih.gov/28792618/); Hodge 2011, [PMID 21311080](https://pubmed.ncbi.nlm.nih.gov/21311080/); Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/); Withrow 2004, [PMID 15231525](https://pubmed.ncbi.nlm.nih.gov/15231525/), [doi 10.1245/ASO.2004.10.008](<https://doi.org/10.1245/ASO.2004.10.008>) |
| the bone breaking after focused radiation instead of surgery | 41% of 123 dogs | Martin 2021, [PMID 33403752](https://pubmed.ncbi.nlm.nih.gov/33403752/), [doi 10.1111/vco.12674](<https://doi.org/10.1111/vco.12674>) |

**One of them points the other way.** In 20 dogs randomised between two limb-sparing techniques, median survival was 685 days in the dogs that developed a post-operative infection against 289 days in those that did not (p = 0.034), and the same direction held for construct failure (685 against 322 days, p = 0.042). Liptak 2006, [PMID 16911152](https://pubmed.ncbi.nlm.nih.gov/16911152/), [doi 10.1111/j.1532-950X.2006.00185.x](<https://doi.org/10.1111/j.1532-950X.2006.00185.x>) So a complication of the limb-sparing arm is also an innate-immune activation, which is a treatment class in this line's own catalogue. It is NOT scored as a benefit here: 20 dogs, not randomised ON infection, and the effect could be confounded by how long a dog has to live to develop one. It is carried because any honest charge for this complication has to state that the evidence on its sign is mixed.

**What standard care already achieves.** The comparator is this curve, not a median, and the amputation is netted out of both sides because every arm pays for it:

| Day | Share of dogs alive under standard care |
| --- | --- |
| 30 | 85.6% to 91.8% |
| 90 | 72.4% to 79.7% |
| 180 | 59.8% to 65.9% |
| 365 | 41.9% to 47.0% |
| 730 | 20.2% to 30.1% |
| 1095 | 10.2% to 20.8% |
| 3650 | 0.1% to 3.0% |

| Arm | Median survival, days | Dogs | Source |
| --- | --- | --- | --- |
| nothing beyond pain relief | 134 | 162 | Amputation alone, median 19.2 weeks in 162 dogs, 72.5% dead of spread already under way (Spodnick 1992, [PMID 1577656](https://pubmed.ncbi.nlm.nih.gov/1577656/)). This is the floor, and it is the same operation the other arms pay for, which is why it is netted out of both sides. |
| amputation and carboplatin | 282 | 324 | Standard arm of the 324-dog randomised trial: relapse at 180 days, death at 282 (LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>)). |
| amputation and chemotherapy, pooled | 284 | 470 | 470 dogs across protocols: relapse 291 days, death 284; no protocol beat another (Selmic 2014, [PMID 24512451](https://pubmed.ncbi.nlm.nih.gov/24512451/), [doi 10.1111/jvim.12313](<https://doi.org/10.1111/jvim.12313>)). |
| amputation and cisplatin, single centre | 321 | 48 | 48 dogs: relapse 257 days, death 321 (Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), [doi 10.1111/j.1939-1676.1996.tb02031.x](<https://doi.org/10.1111/j.1939-1676.1996.tb02031.x>)). |

The ten-year figure is the point of the whole line: under standard care it is effectively zero, at most 3.00% on the most generous of the four curves and 20.8% even at three years.

**Each gate was handed a case it must reject, and rejected it:** a programme ahead only at the end is rejected; a programme ahead at every point passes; ten procedures cost more than one; the growth bar responds to its dominant input.
<!-- the-gates:end -->

### How deeply each treatment kills

<!-- how-deeply-each-treatment-kills:begin -->
Every figure here is DERIVED from a published outcome and this line's own growth rate, by arithmetic stated in the module. Nothing is typed in as a kill rate. No source is retyped either: each row reads its source from the catalogue entry, because the first draft of that table retyped fifteen PubMed IDs from memory and nine were wrong -- wrong author, wrong trial, in one case a different drug's paper -- while every number beside them was right.

**A measured delay can be read two ways, and over ten years they diverge by almost everything.** The proportional reading says the treatment lowers the growth rate while it runs, so a longer horizon buys proportionally more. The delay reading says it removes a fixed number of doublings once and the tumour then grows as before, so the whole benefit is the days measured, whatever the horizon. For macrophage activator in liposomes (L-MTP-PE), the proportional reading buys 6873 days over a ten-year horizon and the delay reading buys 145. The two differ by a factor of 47, which is the whole of the claim, and nothing measured in this disease distinguishes them, because no trial ran long enough to see a curve flatten. No verdict on this line may rest on the proportional reading alone.

| Treatment | Share of the growth rate | Proportional, per day | Delay reading, log10 cells once | Days bought | Dogs | Compared with |
| --- | --- | --- | --- | --- | --- | --- |
| macrophage activator in liposomes (L-MTP-PE) -- randomised after amputation alone: placebo 77 days against 222. | +65% | +0.0557 | +5.37 | +145 | 27 | the trial's own control arm |
| focused radiation to the primary instead of surgery | +58% | +0.0494 | +7.51 | +203 | 288 | another trial's cohort |
| peptide vaccine made from bacteria-infected tumour cells | +55% | +0.0471 | +12.69 | +343 | 54 | dogs treated earlier at the same centres |
| cisplatin, four doses, after amputation | +55% | +0.0469 | +6.07 | +164 | 187 | another trial's cohort |
| carboplatin, six doses, after amputation | +52% | +0.0447 | +5.48 | +148 | 486 | another trial's cohort |
| macrophage activator in liposomes (L-MTP-PE) -- randomised, given AFTER cisplatin: 9.8 against 14.4 months at 30.44 days a month. | +32% | +0.0272 | +5.18 | +140 | 50 | the trial's own control arm |
| auranofin added to standard care | +32% | +0.0270 | +4.85 | +131 | 66 | dogs treated earlier at the same centres |
| toceranib | +8% | +0.0066 | +0.67 | +18 | 126 | the trial's own control arm |
| pamidronate | +1% | +0.0011 | +0.04 | +1 | 50 | the trial's own control arm |
| sirolimus added to standard care | -1% | -0.0006 | -0.07 | -2 | 324 | the trial's own control arm |
| carboplatin alternating with doxorubicin | -215% | -0.1831 | -10.73 | -290 | 50 | the trial's own control arm |

**Not one agent on record reaches the growth rate.** The strongest is 65% of it. That is the central quantitative fact of this line and it falls out of measured medians: every treatment that has been tried in this disease slows the tumour and none of them, alone, shrinks it. A programme therefore has to add effects, and the table above contains the measurement that says adding is not safe to assume.

**One row fails an impossibility check.** The gates put the burden that kills at 11 to 12 log10 cells. The peptide vaccine made from bacteria-infected tumour cells implies a one-off kill of 12.69 logs, which is more cells than the dog ever had, so the comparison is not measuring the treatment alone. Where the endpoint is tumour-specific survival, dogs that died of something else are set aside from the treated arm and not from the control, which inflates the ratio without anyone writing a wrong number.

**Three readouts count dogs free of disease rather than dogs alive**, and for a ten-year question they are the only rows that speak to it:

| Treatment | Share of dogs with no measurable disease | Dogs | What was measured |
| --- | --- | --- | --- |
| auranofin added to standard care | 25% | 40 | 10 of 40 dogs alive with no measurable disease at 806 to 1,525 days, which is 2.2 to 4.2 years. All of the survival benefit was in male dogs, which the authors state and cannot explain, so a programme using this agent in a bitch is using it outside the result. |
| vaccine from the dog's own tumour, then its own activated T cells, then interleukin-2 | 20% | 25 | 5 dogs alive past 730 days, given WITHOUT chemotherapy after amputation. Time to relapse 213 days and survival 415 days in the same cohort. |
| virus carrying interferon, by vein before surgery | 35% | 21 | about 35% long-term survivors, a larger share than in two comparison groups. The weakest of the three, because the share is reported without the denominator this table needs and 21 is this line's reading of the cohort size. |

**Six agents have only a shrinkage to show.** A response is not a kill and not a cleared site; it is a CEILING on the share of dogs a programme built on that agent could clear, and the realised share is swept from nothing up to it. A depth of kill, and not a share of dogs cleared either. It is the largest share that could be cleared IF every dog that responded went on to be cleared, which is the assumption that put a sibling line five and a half times too deep.

| Treatment | Ceiling on the share cleared | 95% interval on the ceiling | Swept share, median | Dogs |
| --- | --- | --- | --- | --- |
| inhaled interleukin-15, for visible lung spread | 11% | 3% to 33% | 7% | 18 |
| inhaled interleukin-2 in liposomes | 50% | 15% to 85% | 21% | 4 |
| antibody against PD-L1 | 50% | 9% to 91% | 20% | 2 |
| ifosfamide for visible spread | 12% | 3% to 34% | 7% | 17 |
| inhaled doxorubicin or paclitaxel | 22% | 9% to 45% | 11% | 18 |
| microwave heating of the primary | 55% | 19% to 81% | 21% | 6 |

**An agent cannot be credited with a kill for longer than it is given**, and on this line that check overturns the generous reading outright. Within the window an agent is actually given, a lowered growth rate can only buy a delay of its own size times that window. EVERY AGENT WITH A KNOWN WINDOW BUYS MORE DELAY THAN ITS WINDOW CAN ACCOUNT FOR: carboplatin, six doses, after amputation measured +148 days against at most 66 from a window of 105 to 126 days; cisplatin, four doses, after amputation measured +164 days against at most 46 from a window of 63 to 84 days; focused radiation to the primary instead of surgery measured +203 days against at most 12 from a window of 1 to 21 days. So the proportional reading cannot reproduce what the trials measured inside the time the drugs were given. Either the effect persists after the drug stops, which for a cytotoxic is the one-off reading in the column beside it, or the comparison is flattered. For the radiation row persistence is the obvious answer, because removing the source of the disease is permanent. For the two chemotherapy rows the comparison is also across trials. Neither reading survives as a continuous kill over ten years.

Windows not retrieved at source this pass, where the arithmetic refuses to run rather than guess: auranofin added to standard care; macrophage activator in liposomes (L-MTP-PE); pamidronate; peptide vaccine made from bacteria-infected tumour cells; sirolimus added to standard care. Two of those matter: the strongest effect in the table is one of them, and so is the agent whose quarter of dogs free of disease past two years is the only multi-year figure this line has.

**Killing subtracts from the growth rate; arresting multiplies it, and they cannot share a term.** This table shows the signature of the confusion: sirolimus added to standard care at -0.7% of the growth rate; pamidronate at +1.3% of the growth rate; toceranib at +7.7% of the growth rate. A negative or near-zero incremental figure, a long survival and a high share of dogs whose disease merely stopped growing. They are kept OUT of the log-kill arithmetic entirely and carried as a multiplier on the growth rate, which is where an arrest belongs. Nothing is floored at zero, because flooring a negative kill at zero is what hides an arrest agent inside a kill table. An arrest helps at the route and site table, because it lowers the bar every route has to clear, and does nothing at the ten-year question, because the budget stops the drug and the burden is still there. Two of this line's eleven effect sources are arrest agents and a third acts on the bone rather than the cell, so the kill table is really eight agents deep, not eleven.

**Where a distant effect may be credited, and how much of it.** A sibling line found this quantity inherited as an assumption and load-bearing: halving the credit it gave distant sites took its verdict from 344 cells closed and 30 open to 166 and 208, with every distant site falling to zero. The diagnosis worth keeping is that distant credit has two halves which were treated alike -- whether the drug GETS there, which is measured, and whether a cell there DIES as readily, which is not.

The discount is applied PER AGENT, never as a blanket halving. On this disease a blanket halving would charge the same discount twice: where a depth is calibrated against an arm whose failure mode already IS the distant disease -- which is every adjuvant trial here, all of them after amputation and all failing in the lung -- the discount is already inside the calibration. So each row names the site its depth was measured at, and the credit is cut only where that differs from the site it is being used at. The depths on this line are calibrated at KEPT_LIMB, LUNG, PRIMARY.

On this line the direction is reversed too, and it is worth saying plainly because copying the other line's fix would get it backwards. In this disease the limb comes off in both arms of almost every trial, so a survival ratio measured after amputation is a measurement of the DISTANT disease: there is no primary left for it to be about. Nine of the twelve rows above are therefore barred from speaking for a limb that is still there, which is exactly what a limb-sparing programme leaves in place. And because the great majority of measured spread is in the lung, the lung is the site that carries the measurement; every other distant site is credited by inference, swept between 50% and 100% and graded a stated prior. The low end is a half rather than something closer to one because this line's own catalogue holds a measurement against the inference: under cisplatin more dogs were lost to deposits in bone than in lung, so the drug that holds the lung does not hold bone to the same degree.

| Treatment | Depth calibrated at | There, per day | Elsewhere, discounted | Elsewhere, whole credit |
| --- | --- | --- | --- | --- |
| macrophage activator in liposomes (L-MTP-PE) | LUNG | +0.0557 | +0.0278 | +0.0557 |
| focused radiation to the primary instead of surgery | PRIMARY | +0.0494 | +0.0247 | +0.0494 |
| peptide vaccine made from bacteria-infected tumour cells | LUNG | +0.0471 | +0.0235 | +0.0471 |
| cisplatin, four doses, after amputation | LUNG | +0.0469 | +0.0234 | +0.0469 |
| carboplatin, six doses, after amputation | LUNG | +0.0447 | +0.0224 | +0.0447 |
| macrophage activator in liposomes (L-MTP-PE) | LUNG | +0.0272 | +0.0136 | +0.0272 |
| auranofin added to standard care | LUNG | +0.0270 | +0.0135 | +0.0270 |
| toceranib | LUNG | +0.0066 | +0.0033 | +0.0066 |
| pamidronate | PRIMARY | +0.0011 | +0.0006 | +0.0011 |
| sirolimus added to standard care | LUNG | -0.0006 | -0.0003 | -0.0006 |
| carboplatin alternating with doxorubicin | LUNG | -0.1831 | -0.0915 | -0.1831 |

**What this table cannot say**, stated here because each one has been assumed somewhere before:

- TWO EFFECTS DO NOT ADD. Every figure comes from a trial where the agent was given with whatever else that trial gave, so adding two of them assumes an independence that one row measures to be FALSE: a second cytotoxic made the result worse, not better.
- A NET EFFECT IS NOT A SHARE OF DOGS CLEARED. These are rates on a growing burden; the share cleared also depends on where the burden starts, which is the detection question and sits in the gates.
- AN EFFECT DERIVED FROM A MEDIAN IS AN EFFECT ON THE MEDIAN DOG. It says nothing about the tail, and a ten-year question is entirely a question about the tail. The three cleared readouts are the only rows that speak to it at all.
- A NEGATIVE EFFECT IS AS REAL AS A POSITIVE ONE and is carried with its sign.
- A DEPTH IS CALIBRATED AT ONE SITE and credited at others. On this line almost every depth is calibrated at the lung, because the arms are post-amputation and their failure mode is lung metastasis; crediting the same depth at bone or brain is an inference, and the catalogue holds one measurement against it. The discount is applied where the two sites differ, per agent, and never as a blanket halving, which would charge it twice.
- NOTHING HERE IS A VERDICT. An effect without the organ it injures is half a verdict, and the half that flatters.
<!-- how-deeply-each-treatment-kills:end -->

### What each treatment costs, charged to the organ injured

<!-- what-each-treatment-costs:begin -->
Charged to the ORGAN INJURED and counted over the whole course. 22 harms across 11 organs, 16 of them measured in dogs with this disease. The budget is 33% per organ for the entire course, which is the project's standing standard and a stated prior rather than a measurement.

**No axis here is named after a mechanism.** A sibling line charged a checkpoint antibody's grade 4 platelet fall to an axis called "immune" and a macrophage activator's events to one called "inflammation", which spread the load across axes no organ owns and left the binding organ looking free. A platelet is made in the marrow, so that row is charged to the marrow.

| Organ | Treatment | Serious events | Per | Dogs | This disease | What was counted |
| --- | --- | --- | --- | --- | --- | --- |
| bladder | daily low-dose cyclophosphamide after carboplatin | 58% | whole course as given in the trial | 19 | yes | treatment stopped for bladder inflammation in 11 of 19 dogs. |
| the limb and its skin | focused radiation to the primary instead of surgery | 41% | whole course as given in the trial | 123 | yes | the treated bone broke in 41% of 123 dogs. |
| lung tissue | inhaled doxorubicin or paclitaxel | 20% | whole course as given in the trial | 18 | no | lung scarring with the doxorubicin arm. The share is this line's reading of 'several of 18' and is the weakest number in this table. |
| liver | JPH203, a blocker of the amino-acid transporter the cell uses to raise that signal | 17% | whole course as given in the trial | 6 | no | grade 3 liver dysfunction in 1 of 6 people at 60 mg/m2, which set the maximum tolerated dose, and in the first person dosed at 85. |
| red cells | JPH203, a blocker of the amino-acid transporter the cell uses to raise that signal | 17% | whole course as given in the trial | 6 | no | the same rate moved to the organ the species difference points at, rather than removed from the ledger. |
| gut | carboplatin alternating with doxorubicin | 16% | whole course as given in the trial | 33 | yes | grade 3 to 4 gastrointestinal events in 5 of 33 dogs over the same course, with grade 1 to 2 the highest in a further 47%. |
| the limb and its skin | bone-seeking samarium-153 | 12% | whole course as given in the trial | 32 | yes | worsening lameness two weeks after the first dose in 4 of 32 dogs with a primary limb tumour, against improvement in 20 and no change in 8. |
| gut | toceranib | 11% | whole course as given in the trial | 63 | yes | withdrawal for treatment-related adverse events in 8 of 63 dogs on toceranib against 1 of 63 controls on the same backbone, an increment of 7 of 63; the events named are diarrhoea, neutropenia and weight loss. |
| marrow | carboplatin alternating with doxorubicin | 9% | whole course as given in the trial | 33 | yes | grade 3 to 4 neutropenia in 9% of 33 dogs over a course of two doxorubicin doses followed by four carboplatin doses, ALL of it after the doxorubicin. Grade 1 to 2 was the highest in a further 56%. |
| marrow | antibody against PD-L1 | 8% | whole course as given in the trial | 12 | no | a grade 4 fall in platelets in 1 of 12 dogs. CHARGED TO THE MARROW, because a platelet is made in the marrow. |
| liver | antibody against PD-L1 | 8% | whole course as given in the trial | 12 | no | a grade 3 rise in a liver enzyme in 1 of 12 dogs. |
| the dog, as a death | live bacterial vaccine carrying HER2 | 8% | whole course as given in the trial | 49 | yes | 4 of 49 dogs were infected by the vaccine strain itself. |
| kidney | zoledronate | 8% | whole course as given in the trial | 95 | yes | raised kidney values on 8 occasions in 95 dogs. The denominator is occasions and not dogs, so this is an upper bound on the share of dogs affected. |
| marrow | bone-seeking samarium-153 | 8% | whole course as given in the trial | 40 | yes | no dose-limiting marrow failure in 40 dogs given one or two doses at 37 MBq/kg, so this is the bound 40 dogs support (3/40) and not a count. What the trial DID measure is a depression of platelets and white cells below baseline for up to four weeks in the cohort as a whole, significant at p < 0.05 and transient in every dog. |
| marrow | carboplatin, six doses, after amputation | 4% | whole course as given in the trial | 25 | yes | grade 3 to 4 neutropenia in 1 of 25 dogs in the carboplatin-alone arm (one grade 4, no grade 3), with grade 2 in a further 6 and one grade 2 thrombocytopenia. |
| gut | sirolimus added to standard care | 3% | whole course as given in the trial | 92 | yes | grade 3 or 4 events in 3 of the 92 dogs that started it, two fevers and one nausea, with no fatal event; 17 of 92 had any event at all, most commonly lethargy in 7, diarrhoea in 6, anorexia in 5 and nausea in 4. |
| kidney | pamidronate | 3% | whole course as given in the trial | 33 | yes | clinically relevant rises in creatinine and urea in 1 of 33 tumour-bearing dogs given 1.0 mg/kg every 28 days, with kidney function tested before every dose |
| heart | carboplatin alternating with doxorubicin | 2% | whole course as given in the trial | 133 | no | congestive heart failure in 3 of 133 dogs at a median cumulative dose of 120 mg/m2, with electrocardiographic changes in 16 (12%) against a historical 17.7% of 175, the lower rate being attributed to giving the drug over an hour rather than as a push. |
| gut | carboplatin, six doses, after amputation | 0% | whole course as given in the trial | 25 | yes | no grade 3 or 4 vomiting, diarrhoea or anorexia in 25 dogs; one grade 1 vomiting was the highest recorded. |
| the immune system, as inflammation or autoimmunity | peptide vaccine made from bacteria-infected tumour cells | 0% | whole course as given in the trial | 20 | yes | no vaccine-associated toxicity recorded in 20 vaccinated dogs given six monthly doses alongside amputation and adjuvant carboplatin. |
| lung tissue | inhaled interleukin-15, for visible lung spread | 0% | whole course as given in the trial | 6 | yes | no dose-limiting toxicity in the 50 ug twice-daily cohort, which is the dose this trial declared tolerated; the two dose-limiting events that set the ceiling were soft-tissue necrosis at 70 ug, and of 19 grade 3 to 4 events across all 21 dogs only 5 were judged possibly treatment-related, the rest being attributed to the disease. |
| marrow | macrophage activator in liposomes (L-MTP-PE) | 0% | whole course as given in the trial | 14 | yes | a randomised double-blind trial reporting NO significant toxic effect beyond a rise in body temperature of 1 to 2 C for a few hours after each injection |

**A whole-course rate may not be compounded over its own cycles.** A sibling line turned 3.9% into 22.4% that way and failed every programme it had. Each rate above declares what it is a rate per, and asking the arithmetic to compound one that already covers the course raises instead of returning a number.

**An anaesthetic episode is counted per fraction, not per course of radiation.** The same line charged one episode where its programme needed thirty-one, because a dog is anaesthetised for every fraction. The counts here are measured in this disease where they could be: two fractions for the hypofractionated palliative protocol the 165-dog cohort used, four for the four-fraction protocol, one to five for stereotactic. Every treatment with a count, taken together, is 10 to 27 episodes, which the day-zero charge prices at 2.6% to 4.4%.

| Treatment | Episodes, fewest | Episodes, most | Why |
| --- | --- | --- | --- |
| amputation of the limb | 1 | 1 | one operation, one anaesthetic. |
| limb-sparing surgery with an implant or graft | 1 | 3 | one for the operation, and up to two more for the revisions that 31 of 192 dogs needed. |
| palliative radiation to the primary | 2 | 4 | the 165-dog cohort this line cites was given 8 Gy twice, so two fractions and two anaesthetics; the four-fraction protocol in 24 dogs is four, on days 0, 7, 14 and 21. |
| focused radiation to the primary instead of surgery | 1 | 5 | stereotactic protocols in this disease ran from one to five fractions. The protocol of the 123-dog cohort itself was not retrieved this pass, so the range is taken from the 9-dog stereotactic series and marked as a transfer within the same disease and modality. |
| focused radiation to a deposit in a vertebra | 1 | 5 | the same series, which is the source for this row rather than a transfer. |
| removal of lung deposits | 1 | 2 | one for each thoracotomy; two where both sides are done. |
| microwave heating of the primary | 1 | 1 | one procedure. |
| cisplatin into the limb artery, with radiation, before limb-sparing surgery | 2 | 6 | one for each arterial infusion plus the radiation fractions and the operation. |

**A reduced dose gets a derived rate, never a flat one.** A flat prior over an unmeasured side-effect rate is generous rather than neutral: it puts as much weight on the same rate at a quarter dose as on no events at all. The rate at a fraction of the dose comes from a dose-response through the measured full-dose rate, with only the steepness swept, between 0.5 and 2.0 standard deviations per halving and graded a stated prior. Worked on the worst row in the table: daily low-dose cyclophosphamide after carboplatin injures the bladder in 58% of dogs at full dose, and fits the budget at a median 70% of full dose (46% to 79%).

**The day-zero charge is conditioned on the dog, not averaged over a cohort.** A sibling line found one schedule of twenty-five anaesthetics giving 1.4% mortality in an early-stage dog and 28.5% in a late-stage one, where a single cohort figure of about 4% hid both conclusions. The same twenty-five episodes here cost 4.2% for the dog this line treats, which is early-detected and systemically well apart from a lame leg, and 29.5% for a dog that is already ill, a factor of 7.1. The two are different dogs, not two draws from one population. The case under analysis is an early-detected dog, well apart from a lame leg, so the healthy bracket is the condition and the ill bracket is shown beside it. A cohort average would be a statement about neither.

**An agent with a kill and no harm entry is charged nothing at all**, which is how a sibling line credited almost all of its programme's depth to an agent whose harm figures sat in the same paper as the kill, toxicity being that trial's primary endpoint. Charged, its treatment mortality went from 0.8% to 13% and the programme fell behind standard care. Of the 11 agents carrying a kill here, 12 now carry a harm. The other 11 are declared rather than silently zero: a blocker of the do-not-eat-me signal, built for the dog (a near-future agent with no dog exposure at all. Under the project's rule its load must be derived from the class at its maximum tolerated dose and labelled a class assumption; this line has no class assumption yet and adding one is the next step here, because the class's known harm in people is destruction of red cells.); amputation of the limb (CHARGED ELSEWHERE, in bone.gates: an operation's hazard is a death per anaesthetic episode and a bound on surgical death, paid once rather than over a course, and it is deliberately not an organ load. The limb-sparing complications are in gates too.); auranofin added to standard care (no canine figure retrieved this pass); cisplatin into the limb artery, with radiation, before limb-sparing surgery (filed as conditioning for another step rather than therapy, so it carries no kill of its own to charge against; its procedural hazard belongs with the operation); cisplatin, four doses, after amputation (the kidney is its limiting organ in this species and the review that says so gives no rate for this schedule); focused ultrasound that breaks the tumour up (histotripsy) (no harm figure retrieved: the only canine report in this disease is a first use); inhaled interleukin-2 in liposomes (no harm figure retrieved this pass); limb-sparing surgery with an implant or graft (CHARGED ELSEWHERE, in bone.gates, and the six reconstructions have separately measured infection and failure rates in bone.candidates.RECONSTRUCTIONS, which the bundled row cannot represent); microwave heating of a lung deposit (no canine harm figure retrieved this pass); microwave heating of the primary (no canine harm figure retrieved this pass); removal of lung deposits (CHARGED ELSEWHERE, in bone.gates, as anaesthetic episodes; a thoracotomy's own complication rate in this disease was not retrieved this pass). An absent harm always favours the agent, so charging these is a correction that runs against every programme that would use one, and a newly added kill without a harm fails the suite rather than passing quietly.

**A trial that reported no harm at all is charged a bound, not a zero.** The randomised trial of carboplatin, six doses, after amputation reported no significant toxic effect in 25 dogs beyond a few hours of raised temperature. With that denominator the rule of three puts the upper bound at 12.0%, so the agent is carried at a serious-event rate bounded by that figure rather than known to be nil.

**The gate was handed cases it must reject, and rejected them:** the worst single agent fails; two agents on one organ compound; a course rate cannot be compounded; radiation costs more than one anaesthetic; a lower dose lowers the rate.
<!-- what-each-treatment-costs:end -->

### Calibrated against the measured outcomes, which are tests and not inputs

<!-- calibrated-against-the-measured-outcomes:begin -->
Every other input on this line is a rate or a ratio, and a rate can only be checked against another rate. A share of dogs still alive on a stated day can be checked against the model, and this disease has 12 of them, 6 at two years, plus one share free of disease. No input on this line was derived from any of them, which is what makes them tests rather than inputs, and a model that cannot reproduce them is wrong whatever its route table says. Two faults fell out, both running in the direction that flatters whatever is being proposed.

**The comparator's tail was six to eight times too thin.** The shape of the standard-care curve was swept between a constant hazard and one rising with time, and the demanding end was treated as the one that bites. Solved on each cohort's own median, the three measured two-year shares land between 0.73 and 1.10, which is a constant hazard. The superseded demanding end puts 2.8% of standard-care dogs alive at two years, where 18% of 32 and 22% of 13 were measured. The swept range is wrong at the end a durability question is read from, and wrong in the direction that flatters a programme, because a comparator with almost nobody alive at two years is easy to beat. The one-year shares cannot settle it either way, and two cohorts with almost the same median disagree wildly there (0.44 against 3.15), because at one year those cohorts are AT their median and every shape passes through a median.

Corrected, the comparator at the demanding end reads: 90 days 72.4% (was 80.2%); 365 days 41.9% (was 31.3%); 730 days 20.2% (was 1.0%); 1095 days 10.2% (was 0.0%). The correction barely moves the first three months and transforms the tail. At two years the demanding end of the comparator goes from under 3% alive to about 14%, and at three years from effectively nobody to a few per cent, so a programme is now judged against a standard arm that still has dogs alive where the old sweep said it had none.

**And the model predicts that no dog is ever free of disease.** One burden, one growth rate and one kill rate give every dog the same relapse day, so the share free of disease is 1 before day 313 and 0 after it. Measured: half free of disease at 257 days, 31.2% at 365, in 48 dogs. No step fits those two numbers at any relapse day and any cured share, and the refutation needs nothing beyond the cohort's own figures: a step after the first point says every dog is still free on the day half of them had relapsed, and a step before it says the same share at both days. What the data require is a spread, with the middle half of dogs relapsing between 142 and 411 days, which at this net growth rate is 4.7 orders of magnitude of residual disease across the middle half of a cohort. That quantity is held as one number today. Note what this does NOT show: the spread alone fits both points, so this line may not claim from them that any dog is cured.

The anchors are consulted rather than recorded: 8 of 8 checks confirm they reject what they should, including the superseded shape at two years, and the stored shape in the gates is tested against them so the two cannot drift apart again.
<!-- calibrated-against-the-measured-outcomes:end -->

### What this line's own citations already held

<!-- what-our-own-citations-already-held:begin -->
A source cited for one fact can carry an option nobody read out of it, so this line's 150 citations were read a second time for what each paper DID rather than for the number it was taken for. Nothing was added to the classes, which were already searched; what came out was two defects inside entries this line already had, and they are mirror images of each other.

**One row is six operations.** The entry that keeps the limb covers cortical bone allograft (10 dogs), metal endoprosthesis, two generations (45 dogs), vascularised or roll-in ulnar bone graft (8 dogs), ulnar rollover transposition (26 dogs), lateral translation of the paw (18 dogs), the tumour's own bone, heat treated at 65 C and put back (13 dogs). The harm ledger charges one infection rate to one row. Across these six it runs from 4 of 13 to 5 of 8, and the bundled entry carries 78%. A programme that keeps the limb is therefore priced on whichever reconstruction the row happened to be written from. The eight-dog vascularised graft is the sharpest case: its mean survival of 29.3 months is the longest figure in this line's whole record, and the row it sits inside reads 'survival like amputation with chemotherapy'. Eight dogs, retrospective, a mean rather than a median, and half of them still developed spread, so it is not a result to build on. It is a reason the six cannot share one row.

**One cost is also an effect, and this line already knew it.** 47 dogs after limb-sparing surgery and platinum chemotherapy, 32 (68%) developed a wound infection; hazard ratio for death WITH infection 0.446, dog weight 3.37 and the share of the radius involved 3.66. In a second cohort, 21 dogs after radiation and a cortical allograft: median survival 5 months uninfected against 11 months infected (logrank p = 0.029), and ALL FOUR local failures were in dogs that did not develop an infection. The authors' own reading is that infection acted as an immunostimulant. 17 dogs after amputation OR limb sparing with one carboplatin infusion: no survival difference by postoperative infection (Simcock 2012, [PMID 22916858](https://pubmed.ncbi.nlm.nih.gov/22916858/), [doi 10.2460/javma.241.5.608](<https://doi.org/10.2460/javma.241.5.608>)). Consistent rather than contradictory: that cohort is mostly amputations, where there is no retained graft for an infection to persist at. OBSERVATIONAL within each cohort, so a dog has to live long enough for an infection to be diagnosed, and the dogs whose grafts become infected may differ in other ways. Both biases run TOWARDS the finding, so 0.446 is a CEILING on what a deliberate immune stimulus at the site could buy, not an effect size to credit. This catalogue already holds the engineered descendants of this observation (a live bacterial vaccine, and a vaccine made from bacteria-infected tumour cells). (Lascelles 2005, [PMID 16252138](https://pubmed.ncbi.nlm.nih.gov/16252138/), [doi 10.1245/ASO.2005.01.011](<https://doi.org/10.1245/ASO.2005.01.011>); Thrall 1990, [PMID 2370184](https://pubmed.ncbi.nlm.nih.gov/2370184/), [doi 10.1016/0360-3016(90)90308-7](<https://doi.org/10.1016/0360-3016(90)90308-7>).) The second thing the mining pass got wrong about itself. The finding is in bone.gates as INFECTION_IS_NOT_ONLY_A_COST, from the RANDOMISED 20-dog limb-sparing trial (685 days against 289, p = 0.034, Liptak 2006, [PMID 16911152](https://pubmed.ncbi.nlm.nih.gov/16911152/)), which is better evidence than either cohort added here. The pass reported it as missing because it searched the catalogue and the escape ledger and not the whole package. What these two cohorts genuinely add is a second and third independent replication, an effect size as a hazard ratio, and the negative control. What they do not add is the finding.

**And two things the pass got wrong about itself**, which are worth more than what it got right. The first is above. The second: it reported continuous low-dose chemotherapy after the platinum as missing from the catalogue. It was already here, from the same paper, as 'daily low-dose cyclophosphamide after carboplatin', filed against three escapes. The catalogue names the thing and the paper names the habit, so a search for the label found nothing while the entry sat a few rows away. The mining pass hit the defect it exists to catch: a search for a word rather than for the thing the word means. What the pass did add to that entry is kept: The figures the pass did add to that entry -- the 39-dog denominator, the dose, the meloxicam, and a median of 94 days on treatment before bladder inflammation stopped it in 58% of dogs, which says the regimen was barely given as well as being without effect. The regimen matters beyond this line, because a sibling line of this project builds its forward path on it, and here it is measured and negative in this disease. One genuine negative did come out of the pass: Radiation before limb-sparing surgery, 21 dogs, now filed against spread before treatment and against harm.

The general form, for the next pass: Re-read a citation for what it DID, not only for the number it was taken for. The two defects this found are mirror images: a row that bundles six interventions reports whichever one it was written from, and a quantity that runs against an option gets no more scrutiny than one that favours it.
<!-- what-our-own-citations-already-held:end -->

### Closing a route is not clearing the tumour

<!-- closing-a-route-is-not-clearing-the-tumour:begin -->
A closed route means a treatment beats the growth rate WHILE IT IS BEING GIVEN. The toxicity budget stops every course, so a ten-year answer does not turn on a rate comparison at all. It turns on how many cells are left when the last dose is given, which is arithmetic in logs.

This disease puts that question in its sharpest form, because the operation removes the primary outright. There is nothing left to clear where the tumour started; what has to be cleared is the disease already elsewhere on the day of diagnosis, in nearly every dog, at a size no instrument can see. So the burden is DERIVED, twice and independently, and the two agree: 5.7 to 6.3 logs running forwards from the size of a deposit when it first becomes visible, and 4.4 to 8.2 logs running backwards from how long a dog survives the operation alone. The tighter of the two is used.

**Holding the disease is not an option, and the arithmetic says so rather than an opinion.** Over ten years the tumour regrows about 104 logs at the SLOW end of the growth bar, against a headroom of 6.3 logs between what the operation leaves and what kills. A burden merely reduced passes through the lethal burden many times inside the horizon. A ten-year answer needs the last cell.

**And read in logs, the shortfall is quantitative rather than hopeless.** Read as rates, nothing on this line reaches the growth bar and the picture looks closed. The same measurements read over the window each agent is actually given deliver: focused radiation to the primary instead of surgery 7.51 logs (119% of the requirement, 123 dogs); cisplatin, four doses, after amputation 6.07 logs (96% of the requirement, 25 dogs); carboplatin, six doses, after amputation 5.48 logs (87% of the requirement, 324 dogs); macrophage activator in liposomes (L-MTP-PE) 5.37 logs (85% of the requirement, 14 dogs). Read as rates, nothing on this line reaches the growth bar and the picture is hopeless. Read in logs over the window each agent is actually given, the strongest single agents deliver most of what is required. The shortfall is quantitative, and two agents that do not share a mechanism would exceed it on paper, which is what makes the search worth running at all. Adding logs assumes the second agent kills independently of the first, which is the additivity question, and it assumes every cell is reachable by both, which is what the site table is for. Neither is granted here.

**The one check on this line that is not circular, and it now FAILS on the figure it was written to confirm.** Three quantities, each from a different cohort, meet in one prediction: the starting burden from 162 dogs amputated and given nothing else, the spread of that burden across dogs from the SHAPE of a relapse curve, and the log kill the chemotherapy delivers. Reading that kill off the SURVIVAL difference (5.48 logs) predicts 40.8% of dogs cleared, against 14.3% measured free of disease at day 730 in 157 dogs, whose interval is 9.7% to 20.6%. That is not a disagreement about a prior: a dog this model calls cleared is free of disease on every later day, so the predicted share cannot exceed a measured one. Reading the same agent off its cohort's RELAPSE interval (1.70 logs) predicts 9.5% and sits at the bottom of that interval. THE RELAPSE READING. The survival reading predicts that this programme clears almost three times as many dogs as the largest cohort in the disease measured free of disease at two years, which breaks an inequality rather than a prior. The relapse reading lands inside that cohort's own interval. Neither reading was derived using the share it is tested against, so this is still the one check on this line that is not circular -- it has simply stopped passing the figure it was written to confirm.

**Three kinds of effect, which behave differently when the course stops.** 11 agents here are a rate, which holds only while the agent is given; 7 are all-or-nothing, a compartment removed or replaced, which does not stop; and cisplatin into the limb artery, with radiation, before limb-sparing surgery and radiation before limb-sparing surgery are conditioning for another step and carry no kill of their own. The toxicity budget stops every rate, so whatever a rate achieved is spent by the time the horizon starts; an all-or-nothing effect is still in place at ten years. On this line the primary is dealt with by an all-or-nothing effect and the disease that kills is dealt with by rates, which is precisely the wrong way round for a durability question and is the reason the clearance arithmetic above is the one that matters.

**The horizon, and the dog's own life is NOT a bound on it.** It fixes what the arithmetic is asked to deliver. It is NOT a licence to bound the prize by how long the dog would otherwise live: RULED BY THE USER ON 2026-12-31, IN HIS OWN WORDS: 'no all of those hold, i believe these diseases are part of the reason why dogs dont live longer, so 10 years is an important hold', and then 'dont look at age as part of this, im saying that shouldnt be a factor in our search from the getgo'. THE REASONING IS A STATISTICAL POINT AND IT IS CORRECT. A population lifespan figure is built from dogs who died, and the dogs who died of this disease are inside it, so using that figure as a ceiling on what curing the disease is worth assumes the answer: remove the cancer deaths and the figure itself moves. This line is where that argument is strongest, because this tumour kills dogs that are young by the standards of their own breeds. So ten years means ten years ALIVE, no stratum is deprioritised for the age of its dogs, and no all-cause or age-based curve may bound the prize. What stays is treatment mortality and the toxicity budget, computed in the real animal, because the therapy cannot kill the patient. The arithmetic runs to ten years because that is what was asked for, and the share still alive is reported at 1, 2, 3, 5 and 10 years as a CONSEQUENCE of the programme, never as a ceiling on it. The dog's age enters no gate, no stratum weighting and no prize calculation on this line Three places treated the dog's remaining years as a ceiling and now report them as a consequence instead: this horizon note, which argued that ten years is longer than the dog will live; the escape route named for natural lifespan, which is kept as a route the programme must survive rather than a bound on what it can win; and the site table's note that the ceiling is stated for all dogs. The arithmetic does not move, because nothing on this line ever multiplied a kill by a lifespan: the log requirement is a property of the burden and the growth rate, and the tail readout is a property of the course. That is why this line was the least exposed of the ten, and the exposure it did have was in the prose.
<!-- closing-a-route-is-not-clearing-the-tumour:end -->

### How a closure will be recorded, with the guards in front of the scoring

<!-- how-a-closure-will-be-recorded:begin -->
Nothing on this line is scored yet, which is the cheapest moment to put the guards in front of the scoring rather than behind it. A route may be marked closed in exactly one place, and four things are checked there before a potency, a dose or a toxicity is looked at.

**The agent's mechanism may not be the thing the escape removes.** A sibling line closed two of its brain cells with an antibody that works through T cells, against the two escapes defined precisely by losing what a T cell can read. The citation, the number and the toxicity were all right; only the pairing was wrong, and no audit in this project catches it, because every audit checks the agent and the escape separately. This line already held the data that makes it mechanical: the fourth enumeration pass lists, for each of nineteen ways of killing a cell, which routes blunt that way of killing. Of the 525 agent-and-route pairings a search would otherwise consider, 111 are refused outright, 21% of them, before any scoring. The most constrained agents are the ones that kill by breaking DNA, each blocked on eight routes.

**A closure states which reading of its evidence it rests on, and this line has declared one.** Every agent on this line with a retrievable schedule buys MORE delay than its own treatment window can account for under the proportional reading: radiation was measured at +203 days against at most 12 from its window, cisplatin +164 against 46, carboplatin +148 against 66 (bone.kill.effects_that_outlast_their_window). The proportional reading therefore requires each drug to go on lowering the growth rate after it has stopped being given, which for a platinum is not a mechanism anyone claims. The one-off reading needs no such thing. The one-off reading is far less generous: for the strongest agent on this line the two differ by a factor of 47 in the delay they imply (6,873 days against 145), and the one-off reading is the smaller one. As a sensitivity statement, and for an agent that is genuinely given continuously, where the window and the follow-up coincide. It may not be the basis of a closure. The declaration comes before any margin is computed, because a sibling line's entire open corner turned out to be the share of the space where those two readings disagree.

**An escape may not be charged at a site the chosen operation does not create.** A dog whose limb is off has no kept limb to lose and a dog whose limb was spared has no amputation bed, so the operation is an argument and the two conditional sites are checked against it.

**And a theoretical agent cannot enter the arithmetic**, which is checked here as well as in the catalogue.

All 8 of the guards have a case in the suite that must be refused, so none of them is decoration.
<!-- how-a-closure-will-be-recorded:end -->

### Does the treatment get there

<!-- does-the-treatment-get-there:begin -->
The site table has carried an EMPTY reach table since the first commit, with its guard in place, because granting reach is how an absent site quietly becomes a closed one. It is now filled, and the argument is made once per BARRIER rather than once per drug, because that is where the physics sits: a drug in the blood reaches a deposit with its own blood supply whatever the drug is. Agents are grouped by how they are delivered, which is what decides which barriers they meet. All 259 cells are declared across 7 ways of delivering a treatment, and every granted cell carries a written basis naming that row.

**A barrier is not enough on its own, and the first version of this table was wrong because of it.** A drug infused into the limb's artery meets the barrier 'open blood supply' at the kidney exactly as it does at the limb, so granting it on the barrier alone gave that infusion reach to twenty-three sites including the whole abdomen. A reach needs both a barrier the treatment can cross AND a territory the delivery goes to; with the territory in place the infusion reaches seven. A barrier says what a treatment can cross; a territory says where it is put. The limb infusion crosses mineral, which almost nothing else here does, and it crosses it in ONE LIMB. Without the territory it read as reaching the kidney, the liver and the spleen, because those share a barrier with the limb's soft tissue. That is how an absent site becomes a closed one, which is the thing the reach guard exists to stop.

**What each way of delivering reaches**: given by vein or by mouth, and carried in the blood, 25 sites; infused into the artery that feeds the limb, 7 sites; breathed in, 3 sites; given by vein and taken up by mineralising bone, 9 sites; applied to one field: irradiated, heated or broken up, 4 sites; cut out with a knife, in the territory the operation opens, 0 sites; put into a body cavity, 3 sites.

**And where the choice of delivery, not the choice of drug, decides the answer.** Every occupied site is reached by something, but the inside of the brain and the inside of the eye are reached ONLY by a beam, and a deposit inside mineralised bone is reached by a drug only if that drug is carried there by mineral uptake. Those three are where a programme's choice of delivery, rather than its choice of drug, decides the answer. A beam covers one site at a time, so crediting it at a site charges an application of its own, with its own anaesthetic and its own harm.

Two entries are measurements in the compartment at issue rather than inferences into it, which is what rule 14 asks for: the necrosis read in the resected bone itself after cisplatin into the limb artery, and the assay of an inhaled agent in the lung. One absence is recorded as an absence rather than as a verdict: no agent on this line has a measured concentration behind an intact blood-brain barrier in this species, which is not the same as a claim that nothing crosses.
<!-- does-the-treatment-get-there:end -->

### Where the operation's own effect is credited

<!-- where-the-operations-own-effect-is-credited:begin -->
**The operation's own effect is credited to the cohort, not to a drug, and that is a choice worth stating.** The amputation. Every effect size in this line's kill table is measured as amputation PLUS an agent against amputation ALONE, so the comparator arm is what every kill is subtracted from. The backbone's own effect is then credited to neither side. Its kill is zero by construction, because it is the baseline; and the growth bar comes from a different cohort, the time from deposits becoming visible to death, in which the amputation was never the variable. A sibling line found that attributing that effect to the drug rather than to the cohort moved its closed count and changed how far its result depended on kills adding up.

This line credits the amputation's effect to the COHORT, not to any drug: the 134-day median survival of 162 dogs amputated and given nothing else is used to DERIVE the starting burden, and the amputation is then carried as an all-or-nothing removal of one compartment with no kill rate at all. The operation removes the primary outright and does not touch the disease elsewhere, which is what kills. Giving it a kill rate would credit it with an effect on compartments it never reached, and this line's credit rules already forbid that.

The other reading would credit the amputation with the difference between an untreated dog and an amputated one. This line does NOT use it, and cannot: no untreated cohort exists, because a dog with this tumour is euthanised for the limb long before the disease kills it, so the comparison has no arm. The starting burden would no longer be derived from the amputation-alone arm, and the growth bar would have to come from the same cohort as the kills, which it does not. Every figure in bone.clearance would move.

**Early detection is already inside every figure above and is worth about 2.4 logs.** A sibling line derived the same figure independently from its own imaging floor and put screening at about two logs. Two lines, two derivations, the same answer, which is worth more than either alone. About two logs is not nothing and it is not a closure either. The requirement here is five to six logs, so earlier detection moves roughly a third of the way and the rest has to come from treatment. Early detection is the user's standing assumption on this line and is already inside every figure above; it is not an additional lever to be counted twice.
<!-- where-the-operations-own-effect-is-credited:end -->

### Facts that shape the closing work

These are not escapes. They are constraints on how any answer has to be built.

<!-- structural-facts:begin -->
**A site that responds is not a site that is clear, and in bone it is hardest to tell.** Where the limb is kept, the local treatment succeeds by every measure a clinician can see and the tumour still comes back in the field: regrowth in up to 28% of dogs across the earlier series, 24% of 45 dogs with a metal implant, and 2 of 8 dogs in a small graft series. In the 80-dog randomised trial of a drug-releasing implant at the site, the only thing that predicted local failure once the other factors were weighed was whether the removal had been complete. Disease-free limb salvage in a prospective comparison of two techniques was 70%, against 85% of limbs kept. After focused radiation rather than surgery the bone broke in 41% of 123 dogs, which is a treated lesion that cannot be read on an image. *Consequence:* Every verdict on this line asks whether a site CLEARS, never whether it responds. For the limb that means the question is completeness of removal, not shrinkage, and an image of a treated bone lesion is the weakest evidence in the table: mineral that is dying and mineral that holds tumour look alike. A sibling line measured the same thing in another disease with a randomised comparison, 76% against 21% complete response and one-year disease-free 23.8% against 7.7%, with local failure 70% in the better arm. Source: Withrow 2004, [PMID 15231525](https://pubmed.ncbi.nlm.nih.gov/15231525/), [doi 10.1245/ASO.2004.10.008](<https://doi.org/10.1245/ASO.2004.10.008>); Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/), [doi 10.1111/vsu.12423](<https://doi.org/10.1111/vsu.12423>); Hodge 2011, [PMID 21311080](https://pubmed.ncbi.nlm.nih.gov/21311080/), [doi 10.5326/JAAHA-MS-5504](<https://doi.org/10.5326/JAAHA-MS-5504>); Liptak 2006, [PMID 16911152](https://pubmed.ncbi.nlm.nih.gov/16911152/), [doi 10.1111/j.1532-950X.2006.00185.x](<https://doi.org/10.1111/j.1532-950X.2006.00185.x>); Martin 2021, [PMID 33403752](https://pubmed.ncbi.nlm.nih.gov/33403752/), [doi 10.1111/vco.12674](<https://doi.org/10.1111/vco.12674>).

**Removing the primary does not by itself lengthen life.** With amputation and nothing else, median survival was 19.2 weeks (134 days) in 162 dogs, and 72.5% died of spread that was already under way. *Consequence:* Local control is a comfort and fracture problem. The kill problem is everywhere else. Source: Spodnick 1992, [PMID 1577656](https://pubmed.ncbi.nlm.nih.gov/1577656/). Another line of this project cites the same figure through a later paper that quotes it (Barnard 2007, [PMID 17571994](https://pubmed.ncbi.nlm.nih.gov/17571994/)); the primary source is the one given here.

**What standard care achieves.** Amputation with carboplatin: relapse at a median of 180 days and death at 282 days in the standard arm of the 324-dog randomised trial; 291 and 284 days across 470 dogs; 257 and 321 days in 48 dogs; relapse at 425 days in one arm of a 50-dog randomised trial. *Consequence:* The comparator is a whole survival curve, not one median, and it is fixed in the closing work. The series disagree by more than a factor of two on time to relapse. Source: LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>); Selmic 2014, [PMID 24512451](https://pubmed.ncbi.nlm.nih.gov/24512451/), [doi 10.1111/jvim.12313](<https://doi.org/10.1111/jvim.12313>); Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), [doi 10.1111/j.1939-1676.1996.tb02031.x](<https://doi.org/10.1111/j.1939-1676.1996.tb02031.x>); Skorupski 2016, [PMID 24118677](https://pubmed.ncbi.nlm.nih.gov/24118677/), [doi 10.1111/vco.12069](<https://doi.org/10.1111/vco.12069>).

**The two ways of treating the limb give two different site tables.** Amputation removes the whole bone and leaves an amputation bed in which no regrowth has been reported. Keeping the limb leaves a row that regrows in up to a quarter of dogs, breaks in 41% after focused radiation, and is infected in 68% to 78% after an implant. *Consequence:* Limb-sparing is a real axis and is not free: it adds rows and day-zero costs that amputation does not have, and amputation has costs limb-sparing does not. Source: bone.sites, rows AMPUTATION_BED and KEPT_LIMB, with the sources given there.

**The immune system can hold this disease, and this is measured.** A scavenger-cell activator lengthened survival in two randomised trials (222 against 77 days; 14.4 against 9.8 months). Dogs whose limb-sparing implant became infected were less than half as likely to die (hazard ratio 0.446), and lived 685 against 289 days in a second series. Without any chemotherapy, a vaccine-and-T-cell programme left 5 dogs alive past 730 days. *Consequence:* Immune treatments are not a speculative class here. Their timing against chemotherapy is itself measured and has to be respected. Source: MacEwen 1989, [PMID 2733037](https://pubmed.ncbi.nlm.nih.gov/2733037/), [doi 10.1093/jnci/81.12.935](<https://doi.org/10.1093/jnci/81.12.935>); Kurzman 1995, [PMID 9815961](https://pubmed.ncbi.nlm.nih.gov/9815961/); Lascelles 2005, [PMID 16252138](https://pubmed.ncbi.nlm.nih.gov/16252138/), [doi 10.1245/ASO.2005.01.011](<https://doi.org/10.1245/ASO.2005.01.011>); Liptak 2006, [PMID 16911152](https://pubmed.ncbi.nlm.nih.gov/16911152/), [doi 10.1111/j.1532-950X.2006.00185.x](<https://doi.org/10.1111/j.1532-950X.2006.00185.x>); Flesner 2020, [PMID 32649801](https://pubmed.ncbi.nlm.nih.gov/32649801/), [doi 10.1111/jvim.15852](<https://doi.org/10.1111/jvim.15852>).

**Ten years is longer than the natural life left to the dog.** Median age at diagnosis is 8.3 years; life expectancy at birth is 11.51 years for large dogs and 9.51 for giant dogs. *Consequence:* A programme is scored against the dog's natural lifespan, with ten years kept as the conservative stand-in for cure. Source: Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/), [doi 10.1111/vco.12927](<https://doi.org/10.1111/vco.12927>); Montoya 2023, [PMID 36896289](https://pubmed.ncbi.nlm.nih.gov/36896289/), [doi 10.3389/fvets.2023.1082102](<https://doi.org/10.3389/fvets.2023.1082102>).
<!-- structural-facts:end -->

#### Splits that may not become test-gated branches

<!-- gates:begin -->
None of these may become a branch that waits for a test. Each is carried as a spread to be swept in the closing work.

| The split | What is known of its spread |
| --- | --- |
| whether the regional lymph node holds tumour | 10 of 228 dogs (Hillers 2005, [PMID 15844430](https://pubmed.ncbi.nlm.nih.gov/15844430/)) |
| whether a given surface target is on the tumour | 'most' tumours for one target (Cao 2024, [PMID 38554158](https://pubmed.ncbi.nlm.nih.gov/38554158/)); 8 of 11 primaries and 2 of 8 lung deposits for another (Fan 2008, [PMID 18466248](https://pubmed.ncbi.nlm.nih.gov/18466248/)) |
| which of the three immune types the tumour is | three types (Patkar 2024, [PMID 39412757](https://pubmed.ncbi.nlm.nih.gov/39412757/)); shares not read this pass |
| whether the tumour still shows its flags to T cells | between 6% and 88% affected in two human series that disagree (Sundara 2017, [PMID 27853827](https://pubmed.ncbi.nlm.nih.gov/27853827/); Tsukahara 2006, [PMID 16995877](https://pubmed.ncbi.nlm.nih.gov/16995877/)) |
| whether the tumour will respond to chemotherapy | a predictor built for this failed prospectively (Gustafson 2021, [PMID 34263337](https://pubmed.ncbi.nlm.nih.gov/34263337/)) |
| which way the tumour keeps its chromosome ends long | 73% of 67 one way (Kow 2008, [PMID 18761602](https://pubmed.ncbi.nlm.nih.gov/18761602/)); 10 of 50 the other (Bicanova 2021, [PMID 33211388](https://pubmed.ncbi.nlm.nih.gov/33211388/)) |
<!-- gates:end -->

### Treatment candidates, listed before any is scored

The list a search for a programme will draw on, class by class, so that the result can be stated
as "within this catalogue". A class with no member is still a class: it stays in the list with
what was searched.

<!-- candidates:begin -->
Every entry is NOT YET SCORED. "Negative on record" means a controlled result in dogs with this disease has already come back without benefit, and says how that comparison was made.

**Surgery on the primary and on deposits**

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| amputation of the limb | exists today | alone, median survival 19.2 weeks in 162 dogs; 72.5% died of spread; 11.5% alive at one year and 2.0% at two. | no | Spodnick 1992, [PMID 1577656](https://pubmed.ncbi.nlm.nih.gov/1577656/). |
| limb-sparing surgery with an implant or graft | exists today | survival like amputation with chemotherapy (median 289 days in 45 dogs); regrowth in the limb 24%, infection 78%, implant problems 36%. 31 of 192 dogs later needed the limb removed. | no | Mitchell 2016, [PMID 26731595](https://pubmed.ncbi.nlm.nih.gov/26731595/), [doi 10.1111/vsu.12423](<https://doi.org/10.1111/vsu.12423>); Wustefeld-Janssens 2020, [PMID 31177624](https://pubmed.ncbi.nlm.nih.gov/31177624/), [doi 10.1111/vco.12513](<https://doi.org/10.1111/vco.12513>). |
| removal of lung deposits | exists today | 36 dogs: relapse-free for a median 128 days afterwards when the first relapse came 300 days or more after diagnosis, 58 days when it came sooner; 95 days with one or two nodules, 53 with three or more. | no | O'Brien 1993, [PMID 8511842](https://pubmed.ncbi.nlm.nih.gov/8511842/), [doi 10.1111/j.1532-950x.1993.tb01682.x](<https://doi.org/10.1111/j.1532-950x.1993.tb01682.x>). |

**Chemotherapy** (answers the standing list's "cytotoxics")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| carboplatin, six doses, after amputation | exists today | time to relapse 425 days in one arm of a 50-dog randomised trial; 180 days, with survival 282 days, in the standard arm of the largest randomised trial. | no | Skorupski 2016, [PMID 24118677](https://pubmed.ncbi.nlm.nih.gov/24118677/), [doi 10.1111/vco.12069](<https://doi.org/10.1111/vco.12069>); LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>). |
| carboplatin alternating with doxorubicin | exists today | WORSE than carboplatin alone: time to relapse 135 against 425 days (P = 0.04). | randomised trial | Skorupski 2016, [PMID 24118677](https://pubmed.ncbi.nlm.nih.gov/24118677/), [doi 10.1111/vco.12069](<https://doi.org/10.1111/vco.12069>). |
| carboplatin with gemcitabine | exists today | time to relapse 203 days, survival 279 days; the authors judge it no better than carboplatin alone. | single group, no control | McMahon 2011, [PMID 21488959](https://pubmed.ncbi.nlm.nih.gov/21488959/), [doi 10.1111/j.1939-1676.2011.0697.x](<https://doi.org/10.1111/j.1939-1676.2011.0697.x>). |
| carboplatin as one infusion under the skin | exists today | survival 196 days in 45 dogs, which the authors call similar to amputation alone. | single group, no control | Santamaria 2019, [PMID 31298641](https://pubmed.ncbi.nlm.nih.gov/31298641/), [doi 10.2460/javma.255.3.345](<https://doi.org/10.2460/javma.255.3.345>). |
| cisplatin, four doses, after amputation | exists today | survival 9.8 months in the placebo arm of a randomised trial; 13 of 14 died of spread. | no | Kurzman 1995, [PMID 9815961](https://pubmed.ncbi.nlm.nih.gov/9815961/). |
| ifosfamide for visible spread | exists today | 2 of 17 dogs responded; survival 95 days from the first dose. | no | Batschinski 2014, [PMID 22985083](https://pubmed.ncbi.nlm.nih.gov/22985083/), [doi 10.1111/j.1476-5829.2012.00355.x](<https://doi.org/10.1111/j.1476-5829.2012.00355.x>). |
| daily low-dose cyclophosphamide after carboplatin | exists today | 39 dogs after amputation and completed carboplatin, 19 of them continuing on 15 mg/m2 daily by mouth with meloxicam: no gain in time to progression or in survival. Stopped for bladder inflammation in 11 of 19 (58%), after a median of only 94 days on it, so the regimen was barely given as well as being without effect. | compared with dogs treated at the same centres | Matsuyama 2018, [PMID 29772973](https://pubmed.ncbi.nlm.nih.gov/29772973/), [doi 10.2460/javma.252.11.1377](<https://doi.org/10.2460/javma.252.11.1377>). |
| trabectedin | near-future | a licensed human sarcoma drug; cells of this tumour from dogs were more sensitive to it in the laboratory than human ones. Not given to dogs with this disease. | no | Kono 2026, [PMID 42725488](https://pubmed.ncbi.nlm.nih.gov/42725488/), [doi 10.1111/cas.70524](<https://doi.org/10.1111/cas.70524>). |

**Targeted drugs** (answers the standing list's "targeted drugs")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| sirolimus added to standard care | exists today | no gain: time to relapse 204 against 180 days, survival 280 against 282. | randomised trial | LeBlanc 2021, [PMID 33753454](https://pubmed.ncbi.nlm.nih.gov/33753454/), [doi 10.1158/1078-0432.CCR-21-0315](<https://doi.org/10.1158/1078-0432.CCR-21-0315>). |
| toceranib | exists today | no gain as maintenance in 126 dogs (time to relapse 233 against 215 days); in visible lung spread it shrank nothing and held 3 of 17. | randomised trial | London 2015, [PMID 25923466](https://pubmed.ncbi.nlm.nih.gov/25923466/), [doi 10.1371/journal.pone.0124889](<https://doi.org/10.1371/journal.pone.0124889>); Laver 2018, [PMID 28621057](https://pubmed.ncbi.nlm.nih.gov/28621057/), [doi 10.1111/vco.12328](<https://doi.org/10.1111/vco.12328>). |
| auranofin added to standard care | exists today | 40 dogs against 26 earlier controls: longer survival (P = 0.036), all of it in male dogs; 10 dogs (25%) alive without measurable disease at 806 to 1,525 days. | no | Endo-Munoz 2020, [PMID 31441983](https://pubmed.ncbi.nlm.nih.gov/31441983/), [doi 10.1111/vco.12533](<https://doi.org/10.1111/vco.12533>). |
| dasatinib | exists today | a licensed human drug; it reduced survival and invasion of dog tumour cells in the laboratory. No outcome in dogs read. | no | Marley 2015, [PMID 26310368](https://pubmed.ncbi.nlm.nih.gov/26310368/), [doi 10.1016/j.tranon.2015.03.006](<https://doi.org/10.1016/j.tranon.2015.03.006>). |

**Antibodies and antibody-drug conjugates** (answers the standing list's "antibodies and ADCs")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| trastuzumab emtansine (an antibody carrying a toxin, aimed at HER2) | near-future | slowed dog tumours growing in mice; the plain antibody without the toxin did not. A licensed human drug, not given to dogs with this disease. | no | Sakai 2025, [PMID 40128930](https://pubmed.ncbi.nlm.nih.gov/40128930/), [doi 10.1292/jvms.24-0201](<https://doi.org/10.1292/jvms.24-0201>). |

**Antibodies that bring T cells to the tumour** (answers the standing list's "bispecifics")

No member. Searched PubMed for bispecific antibodies in this tumour in the dog: nothing. To be assessed by transfer from the human work on the same targets.

**Cell therapies** (answers the standing list's "cell therapies")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| vaccine from the dog's own tumour, then its own activated T cells, then interleukin-2 | exists today | given WITHOUT chemotherapy after amputation: time to relapse 213 days, survival 415 days, 5 dogs alive past 730 days. | no | Flesner 2020, [PMID 32649801](https://pubmed.ncbi.nlm.nih.gov/32649801/), [doi 10.1111/jvim.15852](<https://doi.org/10.1111/jvim.15852>). |
| engineered T cells aimed at B7-H3, carrying a homing receptor | near-future | cleared dog tumours in most mice; the same cells without the homing receptor did little. Most dog tumours carry the target and normal dog tissues tested did not. | no | Cao 2024, [PMID 38554158](https://pubmed.ncbi.nlm.nih.gov/38554158/), [doi 10.1007/s00262-024-03642-4](<https://doi.org/10.1007/s00262-024-03642-4>). |
| donor engineered killer cells aimed at B7-H3 | near-future | a trial in dogs with lung spread is open at a veterinary school; no result has been posted. Laboratory killing shown for a related product. | no | University of Pennsylvania trial page, read 2026-12-31; De Maria 2025, [PMID 40944715](https://pubmed.ncbi.nlm.nih.gov/40944715/), [doi 10.1007/s00262-025-04163-4](<https://doi.org/10.1007/s00262-025-04163-4>). |
| engineered T cells aimed at HER2 | near-future | dog T cells carrying the receptor killed dog tumour cells in the laboratory. | no | Mata 2014, [PMID 25198528](https://pubmed.ncbi.nlm.nih.gov/25198528/), [doi 10.1097/CJI.0000000000000052](<https://doi.org/10.1097/CJI.0000000000000052>). |
| T cells grown from the dog's own tumour | near-future | grown from dog tumours of this type although few T cells were in them; some of the products recognised the dog's own tumour cells. The approach is effective in people with one skin cancer. Not yet given to dogs. | no | Foos 2026, [PMID 42212155](https://pubmed.ncbi.nlm.nih.gov/42212155/), [doi 10.3389/fimmu.2026.1810955](<https://doi.org/10.3389/fimmu.2026.1810955>). |
| natural killer cells | exists today | the dog's own cells injected into the tumour after radiation: 5 of 10 dogs free of spread at six months. Donor cells by vein were tolerated by 3 dogs with advanced solid tumours. | no | Canter 2017, [PMID 29254507](https://pubmed.ncbi.nlm.nih.gov/29254507/), [doi 10.1186/s40425-017-0305-7](<https://doi.org/10.1186/s40425-017-0305-7>); Weisnicht 2026, [PMID 42461253](https://pubmed.ncbi.nlm.nih.gov/42461253/), [doi 10.1111/vco.70091](<https://doi.org/10.1111/vco.70091>). |

**Marrow or stem-cell transplant** (answers the standing list's "stem-cell and marrow transplant")

No member. Searched PubMed for marrow or stem-cell transplant and for high-dose chemotherapy with rescue in this tumour in the dog: nothing.

**Vaccines** (answers the standing list's "vaccines and other active immunotherapy")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| live bacterial vaccine carrying HER2 | exists today | promising in 18 dogs against earlier controls, then NO significant gain in the larger follow-up; 4 of 49 dogs were infected by the vaccine strain. | compared with a historical control | Mason 2016, [PMID 26994144](https://pubmed.ncbi.nlm.nih.gov/26994144/), [doi 10.1158/1078-0432.CCR-16-0088](<https://doi.org/10.1158/1078-0432.CCR-16-0088>); Mason 2025, [PMID 39955616](https://pubmed.ncbi.nlm.nih.gov/39955616/), [doi 10.1016/j.ymthe.2025.02.023](<https://doi.org/10.1016/j.ymthe.2025.02.023>); Musser 2021, [PMID 32729979](https://pubmed.ncbi.nlm.nih.gov/32729979/), [doi 10.1111/vco.12642](<https://doi.org/10.1111/vco.12642>). |
| peptide vaccine made from bacteria-infected tumour cells | exists today | 20 vaccinated dogs against 34 earlier ones on standard care: time to spread 308 against 240 days, tumour-specific survival 621 against 278 days. Not randomised. | no | Marconato 2022, [PMID 35267655](https://pubmed.ncbi.nlm.nih.gov/35267655/), [doi 10.3390/cancers14051347](<https://doi.org/10.3390/cancers14051347>). |
| peptide vaccine against EGFR and HER2 | exists today | dogs made antibodies that bound both targets, and shrinkage at sites of spread is shown; no count was read. | no | Doyle 2021, [PMID 34419682](https://pubmed.ncbi.nlm.nih.gov/34419682/), [doi 10.1016/j.tranon.2021.101205](<https://doi.org/10.1016/j.tranon.2021.101205>). |
| a vaccine against the proteins that switch complement off | near-future | clinical stage in people WITH THIS TUMOUR: 28 young patients vaccinated 1 to 6 months after marrow-suppressing chemotherapy, 71% made a T-cell response, 59% made interferon, 32% made antibody against the protein itself, no clinically significant toxicity; replicated in 21 more, with 36% responding to the native protein. Two patients continued quarterly for two years and were alive and free of disease at 5.8 and 6.5 years, which is the only figure in this catalogue measured in YEARS, and it is two patients given it on compassionate grounds. NO KILL RATE CAN BE DERIVED from any of this: the endpoints are immune responses. The dog construct does not exist; the parts do, since a canine antibody was built from scratch for the same purpose in the paper above. | no | Pritchard-Jones 2005, [PMID 15798769](https://pubmed.ncbi.nlm.nih.gov/15798769/), [doi 10.1038/sj.bjc.6602500](<https://doi.org/10.1038/sj.bjc.6602500>); Ullenhag 2008, [PMID 18508409](https://pubmed.ncbi.nlm.nih.gov/18508409/), [doi 10.1016/j.clim.2008.03.512](<https://doi.org/10.1016/j.clim.2008.03.512>); Durrant 2001, [PMID 11757799](https://pubmed.ncbi.nlm.nih.gov/11757799/). |

**Checkpoint antibodies and immune signalling proteins** (answers the standing list's "checkpoint and cytokine agents")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| antibody against PD-L1 | exists today | a partial response in 1 of the 2 dogs with this tumour among 12 treated; 1 of 12 had a grade 4 fall in platelets and 1 a grade 3 rise in a liver enzyme. | no | Maekawa 2023, [PMID 37792729](https://pubmed.ncbi.nlm.nih.gov/37792729/), [doi 10.1371/journal.pone.0291727](<https://doi.org/10.1371/journal.pone.0291727>). |
| inhaled interleukin-15, for visible lung spread | exists today | of 18 dogs, one complete response lasting over a year, one partial, five stable. | no | Rebhun 2022, [PMID 35680383](https://pubmed.ncbi.nlm.nih.gov/35680383/), [doi 10.1136/jitc-2022-004493](<https://doi.org/10.1136/jitc-2022-004493>). |
| inhaled interleukin-15, added to amputation and chemotherapy | exists today | WORSE than the historical control for both relapse-free and overall survival; the trial was stopped. | compared with a historical control | Rebhun 2025, [PMID 41209004](https://pubmed.ncbi.nlm.nih.gov/41209004/), [doi 10.3389/fimmu.2025.1672790](<https://doi.org/10.3389/fimmu.2025.1672790>). |
| inhaled interleukin-2 in liposomes | near-future | complete disappearance of lung deposits in 2 of 4 dogs with this tumour, lasting more than 12 and more than 20 months. | no | Khanna 1997, [PMID 9083164](https://pubmed.ncbi.nlm.nih.gov/9083164/). |
| interleukin-2 gene in liposomes, by vein | near-future | 3 of 20 dogs with chemotherapy-resistant lung spread had partial or complete regression. | no | Dow 2005, [PMID 16076252](https://pubmed.ncbi.nlm.nih.gov/16076252/), [doi 10.1089/hum.2005.16.937](<https://doi.org/10.1089/hum.2005.16.937>). |

**Activators of the body's scavenger cells** (answers the standing list's "vaccines and other active immunotherapy")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| macrophage activator in liposomes (L-MTP-PE) | exists today | three randomised trials. After amputation alone: 222 against 77 days (14 and 13 dogs). After cisplatin: 14.4 against 9.8 months (25 dogs). Given DURING cisplatin: no gain (64 dogs). | no | MacEwen 1989, [PMID 2733037](https://pubmed.ncbi.nlm.nih.gov/2733037/), [doi 10.1093/jnci/81.12.935](<https://doi.org/10.1093/jnci/81.12.935>); Kurzman 1995, [PMID 9815961](https://pubmed.ncbi.nlm.nih.gov/9815961/). |
| a deliberate immune stimulus at the surgical site | near-future | not given as a therapy to any dog: the evidence is the natural experiment in INFECTION_AT_THE_GRAFT, 68 dogs across two cohorts in this disease, hazard ratio 0.446 and 11 against 5 months. The buildable forms are the two bacterial vaccines already in this catalogue and an implanted immune stimulus at the margin, so this entry exists to keep the measured effect from being carried as a pure cost. | no | Lascelles 2005, [PMID 16252138](https://pubmed.ncbi.nlm.nih.gov/16252138/), [doi 10.1245/ASO.2005.01.011](<https://doi.org/10.1245/ASO.2005.01.011>); Thrall 1990, [PMID 2370184](https://pubmed.ncbi.nlm.nih.gov/2370184/), [doi 10.1016/0360-3016(90)90308-7](<https://doi.org/10.1016/0360-3016(90)90308-7>). |

**Viruses that infect tumour cells**

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| virus carrying interferon, by vein before surgery | exists today | about 35% long-term survivors, a larger share than in two comparison groups. | no | Makielski 2023, [PMID 37965295](https://pubmed.ncbi.nlm.nih.gov/37965295/), [doi 10.1016/j.omto.2023.100736](<https://doi.org/10.1016/j.omto.2023.100736>). |
| dog adenovirus built to multiply in bone-forming cells | exists today | 11 dogs; no apparent gain in survival. | single group, no control | Agarwal 2021, [PMID 33615011](https://pubmed.ncbi.nlm.nih.gov/33615011/), [doi 10.1016/j.heliyon.2021.e06210](<https://doi.org/10.1016/j.heliyon.2021.e06210>). |

**Radiation from outside the body** (answers the standing list's "radiation")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| focused radiation to the primary instead of surgery | exists today | survival 233 days in 123 dogs, with fracture in 41%; with chemotherapy 350 days against 147 for ordinary palliative radiation with chemotherapy. | no | Martin 2021, [PMID 33403752](https://pubmed.ncbi.nlm.nih.gov/33403752/), [doi 10.1111/vco.12674](<https://doi.org/10.1111/vco.12674>); Nolan 2020, [PMID 32048435](https://pubmed.ncbi.nlm.nih.gov/32048435/), [doi 10.1111/vco.12576](<https://doi.org/10.1111/vco.12576>). |
| palliative radiation to the primary | exists today | survival 119 days with a bone-protecting drug and 109 without, in 165 dogs. | no | Ringdahl-Mayland 2022, [PMID 35619604](https://pubmed.ncbi.nlm.nih.gov/35619604/), [doi 10.3389/fvets.2022.892297](<https://doi.org/10.3389/fvets.2022.892297>). |
| focused radiation to a deposit in a vertebra | exists today | 9 dogs: survival 139 days, pain control 77 days. | no | Swift 2018, [PMID 29181871](https://pubmed.ncbi.nlm.nih.gov/29181871/), [doi 10.1111/vco.12362](<https://doi.org/10.1111/vco.12362>). |
| radiation before limb-sparing surgery | exists today | 21 dogs, 36 to 52 Gy in ten fractions before a cortical allograft: fixation failed in 9 of 17, dead host bone rose with dose (p = 0.005), and every one of the 21 dogs developed spread. The authors' conclusion is that it cannot be recommended. | single group, no control | Thrall 1990, [PMID 2370184](https://pubmed.ncbi.nlm.nih.gov/2370184/), [doi 10.1016/0360-3016(90)90308-7](<https://doi.org/10.1016/0360-3016(90)90308-7>). |

**Radioactive drugs** (answers the standing list's "radiation")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| bone-seeking samarium-153 | exists today | survival 100 days in 35 dogs; 150 days in 15 dogs, none cured. | no | Barnard 2007, [PMID 17571994](https://pubmed.ncbi.nlm.nih.gov/17571994/), [doi 10.2460/javma.230.12.1877](<https://doi.org/10.2460/javma.230.12.1877>); Aas 1999, [PMID 10541356](https://pubmed.ncbi.nlm.nih.gov/10541356/). |
| targeted radioactive drug with radiation and an immune protein in the tumour | near-future | tolerated in dogs with only mild side effects; the tumour took up at least twice the marrow dose in 4 of 5. No outcome measured. | no | Magee 2021, [PMID 34383787](https://pubmed.ncbi.nlm.nih.gov/34383787/), [doi 10.1371/journal.pone.0255798](<https://doi.org/10.1371/journal.pone.0255798>). |

**Drugs that act on bone**

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| pamidronate | exists today | pain relief past four months in 12 of 43 dogs. Added to palliative care it did not lengthen pain relief (76 against 75 days, 50 dogs); added to carboplatin it changed neither relapse nor survival. | randomised trial | Fan 2007, [PMID 17552447](https://pubmed.ncbi.nlm.nih.gov/17552447/); Fan 2009, [PMID 19175734](https://pubmed.ncbi.nlm.nih.gov/19175734/), [doi 10.1111/j.1939-1676.2008.0221.x](<https://doi.org/10.1111/j.1939-1676.2008.0221.x>); Kozicki 2015, [PMID 23663234](https://pubmed.ncbi.nlm.nih.gov/23663234/), [doi 10.1111/vco.12040](<https://doi.org/10.1111/vco.12040>). |
| zoledronate | exists today | with radiation, no fracture in 7 dogs against 37% overall in that series; raised kidney values on 8 occasions in 95 dogs. | no | Norquest 2022, [PMID 35263506](https://pubmed.ncbi.nlm.nih.gov/35263506/), [doi 10.1002/vms3.782](<https://doi.org/10.1002/vms3.782>); Brewer 2022, [PMID 34859920](https://pubmed.ncbi.nlm.nih.gov/34859920/), [doi 10.1111/jvim.16335](<https://doi.org/10.1111/jvim.16335>). |

**Destroying a deposit in place**

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| focused ultrasound that breaks the tumour up (histotripsy) | exists today | 9 dogs treated with the limb kept; pain fell in 4 of the 6 followed. | no | Vickers 2026, [PMID 41872305](https://pubmed.ncbi.nlm.nih.gov/41872305/), [doi 10.1038/s41598-026-42319-z](<https://doi.org/10.1038/s41598-026-42319-z>). |
| microwave heating of the primary | exists today | 6 dogs: between 30% and 90% of the tumour killed (median 55%). | no | Salyer 2020, [PMID 32697356](https://pubmed.ncbi.nlm.nih.gov/32697356/), [doi 10.1111/vsu.13491](<https://doi.org/10.1111/vsu.13491>). |
| microwave heating of a lung deposit | exists today | feasible in 3 reported dogs; they died 19, 82 and 136 days later. | no | Dornbusch 2020, [PMID 32521058](https://pubmed.ncbi.nlm.nih.gov/32521058/), [doi 10.1111/vsu.13469](<https://doi.org/10.1111/vsu.13469>); Mazzaccari 2017, [PMID 28940654](https://pubmed.ncbi.nlm.nih.gov/28940654/), [doi 10.1111/vsu.12723](<https://doi.org/10.1111/vsu.12723>). |

**Putting a drug where the disease is** (answers the standing list's "sanctuary-site delivery")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| inhaled gemcitabine | exists today | 20 dogs: dead tissue in the lung deposits and return of a death signal the deposits had lost. No survival figure. | no | Rodriguez 2010, [PMID 19803732](https://pubmed.ncbi.nlm.nih.gov/19803732/), [doi 10.1089/jamp.2009.0773](<https://doi.org/10.1089/jamp.2009.0773>). |
| inhaled doxorubicin or paclitaxel | exists today | responses in 4 of 18 and 2 of 15 dogs with lung tumours, including three with this tumour that had failed chemotherapy by vein; lung scarring with doxorubicin. | no | Hershey 1999, [PMID 10499645](https://pubmed.ncbi.nlm.nih.gov/10499645/). |
| cisplatin into the limb artery, with radiation, before limb-sparing surgery | exists today | regrowth in the limb within a year in about 8% at 32 Gy or more against 50% at 28 Gy or less. | no | Withrow 1993, [PMID 8453572](https://pubmed.ncbi.nlm.nih.gov/8453572/). |
| cisplatin-releasing implant left in the surgical bed | exists today | 80 dogs, randomised: regrowth 53.5% less likely, which did not reach significance (P = 0.071). | no | Withrow 2004, [PMID 15231525](https://pubmed.ncbi.nlm.nih.gov/15231525/), [doi 10.1245/ASO.2004.10.008](<https://doi.org/10.1245/ASO.2004.10.008>). |

**Drugs aimed at the dog's own cells that help the tumour**

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| losartan at ten times the blood-pressure dose, with toceranib | exists today | benefit (shrinkage or stable disease) in 50% of 28 dogs with visible lung spread. | no | Regan 2022, [PMID 34580111](https://pubmed.ncbi.nlm.nih.gov/34580111/), [doi 10.1158/1078-0432.CCR-21-2105](<https://doi.org/10.1158/1078-0432.CCR-21-2105>). |
| blockers of ezrin, a protein the cells need to survive on arrival in the lung | theoretical | mouse work only. | no | Khanna 2004, [PMID 14704791](https://pubmed.ncbi.nlm.nih.gov/14704791/), [doi 10.1038/nm982](<https://doi.org/10.1038/nm982>); Celik 2016, [PMID 27137931](https://pubmed.ncbi.nlm.nih.gov/27137931/), [doi 10.1074/jbc.M116.718189](<https://doi.org/10.1074/jbc.M116.718189>). |

**Starving the tumour of a fuel**

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| JPH203, a blocker of the amino-acid transporter the cell uses to raise that signal | near-future | in THIS tumour, chemotherapy raises the do-not-eat-me signal through this transporter, and blocking the transporter lowered the signal, drew in more scavenger cells, raised eating and made the tumour more sensitive to doxorubicin in mice. Clinical stage in people: 17 patients, 12 to 85 mg/m2 daily for 7 days in a 28-day cycle, maximum tolerated dose 60 mg/m2, recommended dose 25 mg/m2, grade 3 LIVER dysfunction at 60 and 85. THE DOG IS NOT THE SAME PATIENT: the liver events clustered in the rapid-acetylator phenotype, and the dog is acetylation DEFICIENT as a species, which for a drug of this chemistry points the harm away from the liver and towards the red cell. That is a derived direction, not a measurement, and it is the organ the budget must charge until a dog is dosed. | no | Wang 2022, [PMID 36274066](https://pubmed.ncbi.nlm.nih.gov/36274066/), [doi 10.1038/s41467-022-34064-4](<https://doi.org/10.1038/s41467-022-34064-4>); Okano 2020, [PMID 32198649](https://pubmed.ncbi.nlm.nih.gov/32198649/), [doi 10.1007/s10637-020-00924-3](<https://doi.org/10.1007/s10637-020-00924-3>); McConkey 2009, [PMID 20444014](https://pubmed.ncbi.nlm.nih.gov/20444014/), [doi 10.1111/j.1365-2885.2009.01080.x](<https://doi.org/10.1111/j.1365-2885.2009.01080.x>). |
| metformin | exists today | slowed the stem-like cells of dog tumours in the laboratory. Nothing in dogs. | no | Gatti 2016, [PMID 27506084](https://pubmed.ncbi.nlm.nih.gov/27506084/). |
| blocking the sugar-tagging enzyme the stem-like cells rely on | theoretical | silencing the enzyme slowed tumours in mice. No drug. | no | Wang 2026, [PMID 42587769](https://pubmed.ncbi.nlm.nih.gov/42587769/), [doi 10.3390/cells15151359](<https://doi.org/10.3390/cells15151359>). |

**Drugs aimed at how genes are switched on and off**

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| vorinostat, to raise the trigger a killer cell reads | exists today | in canine tumour cell lines it raised the gene for the killer cell's trigger, and two of three lines were then killed significantly more by activated blood cells. THE SAME EXPERIMENT MEASURED THE COST: the drug also significantly blunted the killing by the blood cells themselves, against all three lines, so the two effects run in opposite directions and the authors' own conclusion is that the inhibitory action has to be avoided for the drug to help. A licensed human drug; nothing in dogs with this disease. | no | Oyamada 2021, [PMID 33847090](https://pubmed.ncbi.nlm.nih.gov/33847090/), [doi 10.24425/pjvs.2021.136790](<https://doi.org/10.24425/pjvs.2021.136790>). |

**Drugs that remove a brake on the dog's own scavenger cells** (answers the standing list's "antibodies and ADCs")

| Candidate | Tier | What has been measured | Negative on record | Source |
| --- | --- | --- | --- | --- |
| a blocker of the do-not-eat-me signal, built for the dog | near-future | the axis is conserved in the dog biochemically and functionally, and the molecule EXISTS: high-affinity variants of the scavenger cell's own receptor, made as antibody fusions, which raise eating of canine cancer cells in the dish and worked ALONE in mice carrying canine tumour. With a canine antibody against a lineage marker they cured 100% of those mice. TWO LIMITS ON READING THAT ACROSS: the tumour was canine lymphoma, not this one, and the cure figure belongs to a COMBINATION whose partner -- an antibody against a marker every tumour cell carries -- does not exist for this disease. What transfers is the single-agent effect and the fact that a dog-reactive molecule has been built. | no | Weiskopf 2016, [PMID 27856424](https://pubmed.ncbi.nlm.nih.gov/27856424/), [doi 10.1158/2326-6066.CIR-16-0105](<https://doi.org/10.1158/2326-6066.CIR-16-0105>). |

Named in the 2025 consensus guideline and not read at a primary source this pass: a DNA vaccine against CSPG4; a licensed dog antibody against PD-1; OX40 activators; an antibody against nerve growth factor, for bone pain; radiation with carboplatin.

Delivery routes searched once with nothing found in dogs with this disease: isolated perfusion of the limb; electric pulses with chemotherapy (one modelling paper); heat, light-activated drugs, neutron capture.

Coverage of the standing minimum list of treatment classes:

- cytotoxics: 8 candidates
- targeted drugs: 4 candidates
- antibodies and ADCs: 2 candidates
- bispecifics: 0 candidates (class searched and empty)
- cell therapies: 6 candidates
- stem-cell and marrow transplant: 0 candidates (class searched and empty)
- vaccines and other active immunotherapy: 6 candidates
- checkpoint and cytokine agents: 5 candidates
- radiation: 6 candidates
- sanctuary-site delivery: 4 candidates
<!-- candidates:end -->

### Languages searched

Eight. English (PubMed and the web). Japanese, Chinese and Korean, two web queries each, on sites
and limb-sparing and on immune treatment and lung spread. German, French, Italian and Portuguese,
one web query each. Spanish was not searched separately. One Russian-language paper turned up in
PubMed with no abstract and was not read.

What each added beyond the English record:

- Portuguese: the Brazilian necropsy series, which is the only source for the adrenal gland as a
  site and gives counts for ten sites; and a second Brazilian series of 50 dogs that adds none.
- Korean: the one dog with marrow deposits. It was found through the Chinese-language search.
- Japanese: the laboratory work on an antibody carrying a toxin; an owner information sheet from
  a veterinary school that restates the standard-care figures and was not used as a source; and
  a grant report on a checkpoint antibody whose clinical data turned out to be for a different
  tumour and were not used.
- German: one literature dissertation, no new site.
- French and Italian: nothing beyond the English record. Chinese: reviews of the English
  literature, nothing beyond it.

### Axes searched

Sites and how often each is occupied. Standard care and its variations. Local control: amputation,
four limb-sparing methods, focused radiation, palliative radiation, radioactive drugs, heat and
ultrasound ablation. Mechanism classes: genetic, immune, resistance, the lung and bone
surroundings, stem-like cells, low oxygen, fuel. Delivery: inhaled chemotherapy and inhaled immune
proteins, drug into the limb artery, a drug-releasing implant in the surgical bed; isolated
perfusion of the limb was searched and nothing was found. Engineered constructs: engineered T
cells and killer cells, T cells grown from the tumour, an antibody carrying a toxin, vaccines,
viruses. Transplant: searched, nothing found. Dose and schedule were searched only as far as the
timing facts recorded above. The deeper work on each axis belongs to the closing entry.

### How the figures were checked

Every PubMed ID cited in the package was resolved to its record, and the first author and year
were compared with the citation typed here. None pointed at a different paper.

Every number typed beside a citation was then compared with the abstract of the paper cited.
Those not in the abstract were traced to the full text of the same paper, listed under "What
could not be read" below, or are sums of figures that are in the abstract.

That check corrected five statements before they were committed: a claim about skin deposits not
responding to treatment that the abstract does not support, a lifetime risk that was really a
share diagnosed during follow-up, a cell-therapy safety figure that was for dogs with other
tumours, a skeletal survey described more narrowly than the paper describes it, and one escape
whose strength was being read off a context line instead of off the evidence that it exists. A
second read of the qualitative claims corrected three wordings.

The check is not a committed test, because it reads the abstracts, and those are not this
project's to republish.

### What could not be read

<!-- unread:begin -->
| What could not be read | Why | Consequence |
| --- | --- | --- |
| Supplemental Table 1 of Silver 2023 ([PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/)), the per-dog list of sites | the fetch service refused the file twice on a rate limit of its own; not a refusal by the publisher | counts for every site other than lung are missing from that series, and a site named ONLY in that table would not be in this enumeration. The paper's abstract says 20 sites and its results say 18. |
| three Japanese-language database records on this disease | the pages came back empty to the fetch tool | unknown; the Japanese evidence used here comes from other sources |
| Mitin 1998, [PMID 9825148](https://pubmed.ncbi.nlm.nih.gov/9825148/) (Russian), on preventing lung spread | the record has no abstract | not used |
| size-specific rows of the life table in Montoya 2023 ([PMID 36896289](https://pubmed.ncbi.nlm.nih.gov/36896289/)) | they are in a supplement; the main text and its all-dog table were read | the natural-lifespan ceiling is stated for all dogs and labelled as a ceiling for large breeds |

Figures that are not in the abstract of the paper cited and were read in its full text:

- Silver 2023, [PMID 37592810](https://pubmed.ncbi.nlm.nih.gov/37592810/): the counts for lung, the share with new bone sites, the bone-predominant group, the categories recorded together, the primary sites, the age, the neuter status, the two dogs with limb swelling.
- Trost 2012, [doi 10.1590/S0100-736X2012001200018](<https://doi.org/10.1590/S0100-736X2012001200018>): every site count (the paper is not indexed in PubMed).
- Parachini-Winter 2019, [PMID 31294875](https://pubmed.ncbi.nlm.nih.gov/31294875/): the sites found in the 5 necropsied dogs; read through a summarising fetch of the full text, so these five counts are the least directly checked figures in the table.
- Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/): the necropsy sites, read as quoted in Silver 2023, not in the original.
- Montoya 2023, [PMID 36896289](https://pubmed.ncbi.nlm.nih.gov/36896289/): the life-table figures.
- 2025 consensus guideline, [PMID 41059462](https://pubmed.ncbi.nlm.nih.gov/41059462/): the statements on joints, the acetabulum, amputation level and contraindications.
- Lee 2017, Korean J Vet Res 57(1):59-61: the marrow finding (not indexed in PubMed).
<!-- unread:end -->

### Checks brought in from the other lines, and what each one found here

These came from sibling lines of this project while this line was still enumerating, which is the
cheapest moment to apply them. Each is now a guard in the code rather than a habit, so it holds
for the closing work too.

**The escapes were audited against the ways of killing a cell, not only against the literature.**
The first three passes all start from the disease. A fourth, starting from the treatment, asks of
each distinct way of killing a cell which recorded route blunts it. It found a hole the other
three could not: nothing in the ledger stood against a natural killer cell, because the row next
to it had been built from what is known about T cells, and that row says in its own text that it
does not defeat a killer cell. The route that closes the hole is measured in dogs with this
tumour, and it is the cleaner kind of finding because it cuts both ways: in untreated tumours the
gene for the killer cell's main activating receptor sits at low absolute level, and in the same
programme radiating the lesion sensitised it to killer cells given into it. Nineteen ways of
killing are now audited, none without a route against it and no route unreached. What the pass
does not settle is whether a route defeats a way of killing outright or merely blunts it; that is
a kill rate and it belongs to the closing work.

**The site rows were checked for two access arguments hiding under one name.** A row is bundled
when two barrier classes or two access arguments share a label, not only when two organs do, and
an anatomical name is where it hides. The guard raises on a row whose barrier label joins two
arguments with "or" and that is not resolved in writing. It raised three times, and each time the
row it named really was carrying two arguments: the kept limb, which is a surgical bed in one
programme and a dying irradiated field in the other; the amputation bed, which shares that label
and for which only the surgical argument applies as the case is stated; and the three linings,
where a deposit on the surface and cells free in the fluid are reached in different ways. Nine
rows are resolved in writing and none was split, because in each case the two arguments are
separated by something the line already has, the programme axis or a condition on the verdict.
Two of the resolutions are weak and say so: the eye carries one of its two barriers, and the
primary is an average over a viable rim and a poorly perfused centre, which is why the reach
table stays empty until a figure can name which part it was measured in.

**The same audit, run again and harder: where in the kill does the route act?** The fourth pass
asks whether each way of killing has any route against it, and after the killer-cell row was
added every one of the nineteen did. That turns out to be a weaker question than it looks. A route
can defeat a treatment in three different places, and only one of them is hard to find: the target
is not there, the killer is not there, or the target is displayed and the killer is engaged and
the cell survives the step anyway. A catalogue assembled from the literature fills the first two
and misses the third, because a paper about a treatment reports whether it worked, not which step
of it the cell survived.

Run that way, three failures came out that nothing in the ledger covered, and the first one was
sitting in the text of the table that was supposed to audit it. The table's own description of
what a scavenger cell does reads "engulfs a cell that is marked, unless the cell says do not eat
me", and the do-not-eat-me signal had no row. In this tumour it is measured: present in 20.8% of
24 biopsies and associated with spread already at diagnosis, higher in tumour than in the
patient's own adjacent tissue, on 80% to 99% of the stem-like fraction, and associated with
shorter time to progression. Blocking it does not kill the cell, which is the point: viability and
death were unchanged while eating by scavenger cells went up significantly. The second is the set
of membrane proteins that switch complement off, which a review calls a major limitation on using
antibodies as single agents, and one of them is overexpressed on this tumour specifically and has
been vaccinated against in patients with it. The third is the stress trigger that a killer cell
reads being shed into the blood as a soluble decoy: measured in dogs, in another tumour, where
the soluble forms of both triggers were raised against healthy controls while the triggers
themselves were still on the tumour.

Two of those three matter more than a new row usually does. The do-not-eat-me row is the first
escape on this line that **our own first drug turns up**: in this tumour chemotherapy markedly
increased the signal, and the chain was measured end to end, from the scavenger cell's reply to
chemotherapy through an amino-acid transporter to the switch on the tumour cell. So the standard
first move of every programme in this line's catalogue strengthens an escape that was not in the
ledger at all, which is a sequencing question and not only a coverage one. And the decoy row
cannot be closed by the obvious lever, because a drug that raises the trigger may feed the decoy:
one canine experiment measured both halves at once and they point in opposite directions.

Three ways of killing still have no displayed-target failure recorded against them, and they are
carried as leads for the closing search rather than as errors, because it may be true that
nothing on record survives that kind of killing with its target displayed. Three more read no
target at all, an operation, an ablation and cutting off the blood supply, and they are kept
separate from the leads: a sibling line found two different verdicts sharing one mark, where "not
applicable" stood for both an absent compartment and a different disease.

**A site that responds is not a site that is clear.** This is on the record as a structural fact
now, and for a bone line it bites harder than most, because the place where clearance is hardest
to read is a treated bone lesion on an image. Where the limb is kept, local treatment succeeds by
everything a clinician can see and the tumour still returns in the field in up to 28% of dogs,
and the only thing that predicted local failure in the 80-dog randomised trial, once the other
factors were weighed, was whether the removal had been complete. So the question this line asks of
every row is whether it clears, and for the limb that means completeness, not shrinkage.

The quantitative half of that rule arrived from the Mast cell line while the gates were being
written, and it is a constraint on the scoring that has not started yet rather than a finding
about this tumour. Where a drug's depth of kill was taken from a published RESPONSE rate, that
line's model predicted about 90% of high-grade dogs cleared against 46% of the real twelve merely
alive at one year, roughly five and a half times too deep, and correcting it moved closed cells
from 820 of 832 to 467. So on this line a response rate is a calibration target for a kill and
never evidence that a site is closed, and a source with a clearance or disease-free readout is
preferred over one with a response readout even when the response figure looks stronger. That is
the next thing to be built, before any kill rate is entered, and it is why the two agents added
below that carry only response or immune-response endpoints are entered with no kill rate at all.

### Not yet sourced

These are inputs the closing work needs and this entry did not read. They are work to do, not
findings.

- The death rate of amputation itself, and of each limb-sparing operation.
- The kidney harm rate of cisplatin and the heart harm rate of doxorubicin in these breeds.
- A growth rate for this tumour.
- The shares of the three immune types.
- The one- and two-year survival rates of the standard arm of the largest randomised trial, which
  are in its full text and not its abstract.

## Every route at every site (2026-12-31)

<!-- every-route-at-every-site:begin -->
Every escape route is scored at every site it can occupy, under each programme, and what is reported is the COUNT of cells in each state. A verdict read off the single cell that happens to bind misses most of what a programme did: a mixture can move the number of open cells a long way while the cell that happens to bind barely changes, so a verdict read off the binding cell alone misses most of what a programme did.

At the central dog of this line (growth 0.1006 a day, 6.18 logs of burden left after the operation):

| programme | cells | closed | short | nothing arrives | arrives, no kill |
|---|---|---|---|---|---|
| the operation alone | 625 | 0 | 0 | 604 | 21 |
| standard care | 625 | 0 | 374 | 243 | 8 |
| standard care with the macrophage activator | 625 | 0 | 550 | 75 | 0 |
| standard care, the activator and an inhaled cytokine | 625 | 0 | 550 | 75 | 0 |
| standard care, the activator and a scavenger-cell release | 625 | 0 | 550 | 75 | 0 |
| the activator, a bone-seeker and a beam | 625 | 0 | 550 | 41 | 34 |
| the limb kept, with the artery infusion | 725 | 0 | 408 | 235 | 82 |

HOLDING IS ASKED FIRST AND CLEARING SECOND, because how far short of curing a programme falls is a second question that only arises once the tumour stops growing. On this line the first question has a known answer and it is no: NO AGENT HERE HOLDS, at any dose, and that is a theorem rather than a finding, since a kill read off a survival difference is g*(1 - T0/T1) and so below g for any finite delay. Summing all of them, which assumes they act independently on the same cells, reaches 0.1004 a day against a growth bar of 0.0852: above it, but only by taking the most generous reading of every agent at once. So every closed cell below is a CLEARING verdict, about how many cells are left when dosing stops, and none of them is a claim that the tumour is being held.

AN OPEN CELL IS TWO DIFFERENT PROBLEMS AND THEY ARE COUNTED SEPARATELY. An open cell has two quite different causes and one word for them hides which. Nothing REACHING the site is a delivery problem, answered by a route or a beam. Something reaching but carrying no kill is an evidence problem, answered by a measurement or another agent. The first version of this table marked both OPEN, and the count then said nothing about what would close them.

Under the best programme built only from agents with a measured effect, every open cell is a delivery problem and none is a mechanism problem: 0 cells have something arriving that cannot kill, against 75 where nothing arrives at all. The sites are BRAIN, DISTANT_BONE, VERTEBRA. Adding the one agent a mineralised deposit takes up and the one thing that reaches behind an intact barrier cuts the unreached count by two thirds and closes nothing: the same cells stay open with a different reason written against them, which is what tells the next search to look for a kill rather than for a route.

HOW OFTEN EACH OF THOSE SITES IS INVOLVED AT ALL, graded before any plan was built for it: DISTANT_BONE is a substantial share of the dogs that spread (about 40% of the dogs with spread had new bone sites, and 13 of 71 had spread mainly to bone; a metabolic scan found suspicious bone lesions in 10 of 66 dogs at staging that whole-body CT missed); VERTEBRA is named in more than one series, in small numbers (named among the bone sites in the 83-dog necropsy series, 3 dogs in a 9-dog radiation series, one dog paralysed by a neck deposit); BRAIN is shown in one breed and not in the others (7% of Rottweilers against 0% of every other breed in a 258-dog review, and 1 of 26 in the Brazilian series); MENINGES is no count of its own; bundled with another site in the source (recorded together with brain tissue in the 83-dog necropsy series); EYE is one reported dog (one dog, whose deposit in the front of the eye appeared months before spread anywhere else and was first read as a different tumour).

A SITE RESTING ON ONE DOG IS NOT SCORED EITHER WAY. Marking it closed needs a flattering guess and marking it open needs an unflattering one, and the honest reading of one case is that the rate is unknown rather than high or low. The same goes for a site with no count of its own: the meninges are recorded together with brain tissue in the only necropsy series that counts them, so a meningeal rate here would be the brain's rate wearing another label, which is this project's bundling fault one level down. On this line the rule takes the eye and the meninges out of the open column, 50 of the 125 cells, and it does NOT take out the brain: a 7% rate in Rottweilers against 0% in every other breed of a 258-dog review is a measured rate conditioned on breed, not a thin one, and this tumour's breeds are exactly where the predisposition sits. What is left genuinely open is bone: the distant skeleton at about 40% of the dogs that spread, and the vertebrae.

HOLDING AND CLEARING ARE ANSWERED SEPARATELY ON EVERY CELL. HOLDING AND CLEARING ARE NOT A STRONG AND A WEAK VERSION OF ONE VERDICT, and on this line they come out opposite ways round, which is why both are on every cell. HOLDING asks whether the kill per day beats the growth per day while the drug is being given: no agent here does, and that is a theorem rather than a finding, because a kill read off a survival difference satisfies k = g(1 - T0/T1), which is below g for any finite delay. CLEARING asks how many cells are left when dosing stops: in logs over the window each agent is actually given, the strongest deliver 85-96% of the 5.7-6.3 logs the burden requires, so clearing is nearly reached and is what every closed cell on this line rests on. A sibling line found the reverse, holding in 87% of its prior and clearing in under 1%, and the reason the two lines differ is the course: this disease is treated by taking the limb off and giving a short adjuvant course, so the dosing stops by design and a holding verdict would describe a state no dog is left in. The toxicity budget makes that structural rather than conventional.

For the recorded programme, clearing closes 0 cells with 550 short of the 6.18 logs required.

ROBUSTNESS IS A PROPERTY OF HOW THE DOSE IS SPREAD, not of the margin. Standard care rests every log it delivers on one drug; the recorded programme splits them 51/49 between two. If the larger contributor is the uncertain one, the programme's verdict is that agent's verdict however good the total looks, and a margin cannot tell the two apart.<!-- every-route-at-every-site:end -->

## What the evidence can and cannot say (2026-12-31)

<!-- what-the-evidence-can-and-cannot-say:begin -->
EVERY KILL IS CLASSIFIED BY HOW ITS NUMBER WAS MEASURED before any cell is scored on it: 10 from a longer survival or disease-free interval; 1 from a measured drug concentration in the tissue. 10 of 11 rest on a longer survival or a longer disease-free interval, and A kill read off a longer survival cannot exceed the growth rate, because a rate cannot be more than wholly removed. Ten of this line's eleven effect sources are of that kind, so the ceiling is a property of the EVIDENCE and not of the drugs, and the one uncapped entry is a concentration measured in resected bone.

A KILL READ OFF A SURVIVAL DIFFERENCE IS A MEASUREMENT IN THE COMPARTMENT THAT SETS SURVIVAL, which in this disease is the lung, and nowhere else. The consequence falls on LOCAL agents and it is not a discount, it is a disqualification: focused radiation to the primary was carried with its 203-day survival difference credited AT THE PRIMARY, which is the one place that number is not about. Survival here is not decided at the primary, so a survival difference measured there is not a kill there; and the beam does not reach the lung, so it cannot be moved to where the number belongs either. It fails both halves and carries no kill at any site. That removes the second-largest entry from this line's kill table, which goes from eight contributing agents to seven. The primary is dealt with by the operation, which removes it rather than killing it, and that is already how this line carries it. The systemic agents are unaffected because their effect sources were already recorded at the lung.

AN EARLIER VERSION OF THIS FUNCTION CAPPED EVERY DELAY-DERIVED KILL at what a whole growth rate removes over the agent's own treatment window, and that was the two readings being mixed. Under the ONE-OFF reading, which this line has declared, a measured delay fixes the kill exactly: a one-off removal of X logs delays a tumour growing at g by X*ln(10)/g days, so a measured delay gives X = g*dt/ln(10) with nothing left to bound. The window ceiling belongs to the PROPORTIONAL reading, where the drug lowers the growth rate only while it is given, so its logs cannot exceed g*W/ln(10). Applying it to a one-off number cut radiation from 7.51 logs to 0.89 for a reason that was not about radiation. The ceiling is reported where it belongs, in bone.kill.what_the_window_can_buy, and a sibling line's cap of one whole growth rate is the same statement in the normalised form: both are ceilings on the PROPORTIONAL reading, and neither bounds a one-off kill. Radiation leaves this table anyway, for a reason that IS about radiation.

A DRUG'S LOG KILL IS DERIVED AT THE GROWTH RATE OF THE COHORT THAT MEASURED IT, not at the growth rate of the dog being scored, and this reverses what this module did first. A sibling line warned that a kill derived from a growth rate must be drawn against the same dog's growth, which is right wherever the derivation happens inside the draw; here the derivation happens once, in another cohort, so reading the dog's own growth into it is the mirror of that same mistake. Taking g from the draw made carboplatin deliver 6.47 logs in a fast dog and 5.48 in an average one off ONE measured interval, which asserts that the same drug given to a faster tumour removes more cells. It does not: what the trial fixes is a DELAY, and a faster tumour would have shown a shorter one. The quantity that travels between dogs is the KILL, so the kill is computed once at the cohort's own rate and the dog's growth enters where it belongs, in the regrowth between and after treatment. The test that holds this in place asserts the kill does NOT move with the dog.

AN ARREST DOES NOT MOVE A CELL ON THIS LINE, and the reason is worth more than the sweep. A cell here is closed by removing a burden, so what an agent has to beat is a NUMBER OF CELLS and not a rate; an arrest removes no cells, so it cannot close a cell however strong it is. On a sibling line the same correction moved 202 cells, because there the bar was a RATE COMPARISON, and against a rate an arrest is worth exactly as much as a kill of the same size. So the correction is right on both lines and its consequence is opposite, which means the thing to check is never the arrest itself but WHAT THE BAR IS MADE OF. Where it does enter here: the ten-year regrowth, which a 30% arrest cuts from 104 logs to 73, both of them far above the 6.3 logs of headroom, so holding stays ruled out either way; and the time an unfinished cell buys for the agent that follows it, which this table does not model.<!-- what-the-evidence-can-and-cannot-say:end -->

## What the agents' own papers already held (2026-12-31)

<!-- what-the-agents-own-papers-already-held:begin -->
FIVE AGENTS WERE DECLARED UNCHARGED FOR WANT OF A HARM FIGURE AND EVERY FIGURE WAS INSIDE A PAPER THIS LINE ALREADY CITED, in one case in the same table as the kill. The declaration was honest and the reasons were written down, which is exactly why nothing in the record showed the gap: a reason for an absence reads like a finding about the drug. The charged count went from 6 of 23 contributors to 11 of 23 without a single new search, and the agent it mattered most for is the one carrying the largest kill in the table. The lesson is procedural: before an agent is declared uncharged, the paper its kill came from is re-read for an adverse-event table, and the declaration records that this was done.

- **carboplatin, six doses, after amputation**: grade 3 to 4 neutropenia 1 of 25, and no grade 3 or 4 gut event in 25, both in the same table as the 425-day disease-free interval this line reads off that arm
- **peptide vaccine made from bacteria-infected tumour cells**: no vaccine-associated toxicity in 20 dogs, one sentence in the trial that supplied the kill; charged as a 15.0% bound by the rule of three
- **toceranib**: the withdrawal count names no organ, but the next sentence names diarrhoea, neutropenia and weight loss, and the control arm gives the increment, 7 of 63
- **bone-seeking samarium-153**: worsening lameness in 4 of 32, in the same series as its survival figure
- **sirolimus added to standard care**: grade 3 or 4 in 3 of the 92 dogs that started it, in the same 309-dog trial that supplied its kill and found it had none
- **inhaled interleukin-15, for visible lung spread**: the dose-finding trial's own table, with the recommended dose's cohort carrying no dose-limiting event and the two that set the ceiling given at a higher dose

The audit now reads 23 agents that could contribute to a verdict, of which 12 carry a harm entry and the rest are declared with a reason. Four rows are zero-event counts and every one is charged as the rule-of-three bound its cohort supports, from 12.0% in 25 dogs to 50.0% in 6.<!-- what-the-agents-own-papers-already-held:end -->

## Carrying a strength between strata (2026-12-31)

<!-- carrying-a-strength-between-strata:begin -->
EVERY DELAY ON THIS LINE WAS MEASURED IN A COHORT, AND EVERY CELL IS SCORED IN A MICROMETASTATIC STATE, so each transfer has to be checked in the direction it is being made. The test is exact rather than a judgement: a delay-derived strength is a RATIO, T1/T0, so applying it to another stratum means multiplying that stratum's own comparator by the same ratio and asking whether the implied absolute survival is possible. A ratio read off dogs with gross disease and applied where the comparator is already long implies an absolute survival nobody has seen, and the error always runs the generous way.

Carried into the stratum every cell here is scored in, amputation with carboplatin, all 10 of this line's delay-derived strengths pass: the largest implies 764 days against a longest survival ever reported here of 1899. Carried into a dog already in the long tail, 8 of 10 fail, which is the test working: a ratio cannot be applied again to a dog that is already an outlier.

THE INVERSION TEST FOUND A LIVE CASE ON THIS LINE AND IT IS THE STRONGEST AGENT IN THE TABLE. The macrophage activator has two randomised sources with two control arms: one whose placebo dogs ran 77 days and one whose placebo dogs ran 298. The first gives a ratio of 2.88 and the second 1.47, from the same agent in the same disease. Seventy-seven days is SHORTER THAN AMPUTATION ALONE in this line's own 162-dog cohort, so that trial's control arm was doing worse than taking the limb off and nothing else, and its ratio is a statement about a sicker group of dogs. Taking the larger of two ratios is how a strength measured in advanced disease walks into a better-prognosis stratum, and this module did exactly that until the test was run. The source is now chosen by whose comparator is nearest the stratum being scored, and the generous reading is reported beside it rather than deleted, because which of the two is right is a question about those two cohorts and not about this code.

APPLYING IT MOVED THE ACTIVATOR FROM 5.37 LOGS TO 5.18 AND NOT ONE CELL CHANGED STATE, which is the most useful thing the inversion test produced on this line, because it says why. A RATIO is cohort-sensitive and a DIFFERENCE is not. The activator's two randomised arms disagree about the ratio two-fold, 2.88 against 1.47, and agree about the difference to within 4%: 77 against 222 days is 145 days, and 298 against 438 is 140. Under the one-off reading a kill is g*dt/ln(10), so it reads the difference; under the proportional reading it is g*(1 - T0/T1), so it reads the ratio. This line declared the one-off reading for reasons that had nothing to do with strata, so the whole class of fault about carrying a strength between prognostic groups is largely inert here. It would not be inert on a line using the proportional reading, where the same two cohorts differ by a factor of two. The correction is kept because the next agent's two cohorts may not agree, and the test now runs on every one of them.<!-- carrying-a-strength-between-strata:end -->

## A tested and failed agent in a programme (2026-12-31)

<!-- a-tested-and-failed-agent-in-a-programme:begin -->
THE INHALED CYTOKINE IS IN THIS CATALOGUE TWICE and the two entries point opposite ways. Given to dogs with visible lung deposits it produced one complete response lasting over a year, one partial and five stable of 18, which is the only SHRINKAGE-measured result anywhere in this line's record at the site that kills these dogs. Added to amputation and chemotherapy, in the adjuvant setting every cell here is scored in, it was WORSE than the historical control for both relapse-free and overall survival and the trial was stopped. The programme built to test a delivery route used the adjuvant name, so it carried a tested-and-failed agent, and the scorer could not see it: an agent with no retrievable kill and an agent with a measured negative both deliver zero logs and both change no cell. That is how a failed agent survives in a programme, and it is why the check is a guard rather than a note.

The guard runs over all 7 programmes and catches 1: **standard care, the activator and an inhaled cytokine**.

ONE RESULT IN THIS LINE'S WHOLE RECORD IS MEASURED AS SHRINKAGE RATHER THAN AS A LONGER SURVIVAL, and it is at the site that kills these dogs: inhaled interleukin-15 in dogs with VISIBLE lung deposits, one complete response lasting over a year, one partial and five stable of 18 evaluable. That matters out of proportion to its size, because a shrinkage readout is not capped by the growth rate the way a survival readout is, so it is the only evidence here that could carry a holding claim rather than a clearing one. Two things keep it from doing so. The cohort mixed this tumour with oral melanoma, so the responses are not all this disease; and a response is not a clearance, which is a guard this line already runs. The same drug in the adjuvant setting did worse than the historical control.

THE METABOLIC AXIS WAS SEARCHED FOR THIS DISEASE on the reasoning that a metabolic dependency is the one class whose treatment never has to arrive anywhere in particular, which is the shape of what is still open here. High glucose drives stemness in cell lines of this tumour, in this species, through the hexosamine pathway and O-GlcNAcylation, and knocking down the transferase markedly suppressed tumour growth in vivo; the modified proteins sit in the Wnt and Notch pathways (Wang 2026, [PMID 42587769](https://pubmed.ncbi.nlm.nih.gov/42587769/), [doi 10.3390/cells15151359](<https://doi.org/10.3390/cells15151359>), Northeast Agricultural University, Harbin). THEORETICAL as an agent and so it may not count: the target is validated by knockdown and by a xenograft, inhibitors of the transferase exist as laboratory tools, and there is no dose, no schedule and no exposure in a dog. It is recorded as an assessed class with a named target rather than as a candidate, which is this project's own rule about an assumed kill becoming the best answer to every route. Sodium dichloroacetate has one in-vivo canine trial, in mammary tumours rather than this disease: 19 bitches, 10 mg/kg twice daily for 15 days before surgery, 9 with reduced tumour volume, 9 stable, 1 progressive, with two vomiting, one diarrhoea and significant falls in haematocrit and white cells (Kluthcovsky 2024, [PMID 38692860](https://pubmed.ncbi.nlm.nih.gov/38692860/), [doi 10.1292/jvms.23-0393](<https://doi.org/10.1292/jvms.23-0393>)). THAT FIGURE MAY NOT BE USED AS A SHRINKAGE READOUT and the reasons are in the paper's own body rather than its abstract: the tumours were measured with CALIPERS THROUGH THE SKIN, the authors warn that swelling contributes to the measurement, and FIVE OF THE NINE THAT SHRANK WERE BENIGN. A benign tumour shrinking says nothing about a malignant one, and a caliper reading through skin is not a tumour volume. The authors' own conclusion is safety and POTENTIAL cytoreduction in some cases. In this disease there is nothing in vivo: the only canine work is in prostate and bladder cell lines ([PMID 27748833](https://pubmed.ncbi.nlm.nih.gov/27748833/), [PMID 34570803](https://pubmed.ncbi.nlm.nih.gov/34570803/)). So the class is live, the agent is not, and the lesson is the general one about reading an abstract for a number and the body for whether the number means what it says. Languages: English, and the finding that matters came from a Chinese group publishing in English; Japanese and Korean searched for the same axis in this disease and empty..<!-- a-tested-and-failed-agent-in-a-programme:end -->

## What the published condition is worth (2026-12-31)

<!-- what-the-published-condition-is-worth:begin -->
EVERY TRIAL THIS LINE READS ENROLLS DOGS 'FREE OF GROSS METASTATIC DISEASE', and that phrase is the condition governing every number in the record. It is worth pricing before any agent is judged, because a condition satisfied by a detection threshold rather than by a treatment costs nothing to satisfy and may be worth more than the drug. On this line the compartment question that governs a soft-tissue sarcoma is answered in our favour by construction: an amputation takes the primary whole, so there is no margin to argue about and no fraction of tumours sitting where a surgeon cannot reach. What is left for the condition to decide is WHICH DOGS ARE ACTUALLY FREE OF SPREAD when it is satisfied.

The condition is worth 2.42 logs of a 8.42 log problem, so 29% of it is solved before a drug is given, and the adjuvant course has to find the remaining 6.00 logs. Carboplatin delivers 5.48 of them. That is the whole arithmetic of this disease in one line, and it says why the gap is small and why it has not closed: the easy logs were taken by detection and by the knife, and what is left is the part no drug in this catalogue quite reaches.

AND THE CONDITION LEAKS, measured rather than assumed: 10 of 66 dogs called clear are not (15.2%), because whole-body CT missed bone lesions that a metabolic scan found suspicious for spread in 10 of 66 dogs at staging. BONE, which is where the cells this programme leaves open sit. The leak and the open cells are the same dogs: a dog with an unseen bone deposit is enrolled as clear, carries a burden above the derived one, and is at the site nothing in the blood reaches.<!-- what-the-published-condition-is-worth:end -->

## A growth rate for each kind of dog (2026-12-31)

<!-- a-growth-rate-for-each-kind-of-dog:begin -->
THE GROWTH RATE IS THE DENOMINATOR OF EVERY CLEARANCE REQUIREMENT ON THIS LINE, so one rate across strata hands the worst stratum the easiest target and the best stratum a bar it does not need. The prognostic groups in this disease are not a modelling convenience: they are stratification factors that the trials themselves randomised on, so each has its own measured disease-free interval in the same cohort, under the same protocol, read by the same radiologists. That makes the ratio between strata a measurement rather than a transfer.

| stratum | disease-free interval | growth rate a day | doubling time |
|---|---|---|---|
| no proximal humerus, normal alkaline phosphatase | 210 days | 0.0692 | 10 days |
| proximal humerus, raised alkaline phosphatase | 131 days | 0.1109 | 6 days |
| every dog, as this line carried it until now | | 0.0852 | 8 days |

The spread between the best and worst stratum is 1.60-fold. THE INTERVALS ARE MEASURED UNDER TREATMENT, so the 1.60-fold ratio between the best and worst block is a composite of how fast each stratum grows and how well each responds, and attributing all of it to growth is the generous reading of a difference in growth. The trial's own subgroup analysis says the response differs too: within the arm that received the extra agent the blocks separated, and within the arm that did not they did not, which is itself a statement that the strata respond differently rather than only growing differently. So the per-stratum rates here are CEILINGS on the spread, and a cohort reporting each block's interval WITHOUT adjuvant treatment would be what separates the two halves. None exists: the 162-dog amputation-alone cohort is not stratified on either axis.

AND THE CONSEQUENCE RUNS THE OTHER WAY FROM THE INTUITION. The clearance requirement is a BURDEN in logs and does not move with the growth rate, but what each agent DELIVERS does, because a one-off kill read off a measured delay is g*dt/ln(10). So the worst stratum is credited with MORE logs from the same drug, not fewer, and the stratum that needs the most help is the one the arithmetic flatters. That is the opposite of the intuition and it is why the per-stratum rate has to be carried rather than noted: the correct comparison is per stratum, with each stratum's delay measured in that stratum, and no cohort on this line reports a per-stratum delay for any agent except the one that supplied these intervals.

A third axis exists and is deliberately not combined with these two: dogs under 40 kg lived significantly longer, p = 0.007 in 48 dogs (Bergman 1996, [PMID 8683484](https://pubmed.ncbi.nlm.nih.gov/8683484/), [doi 10.1111/j.1939-1676.1996.tb02031.x](<https://doi.org/10.1111/j.1939-1676.1996.tb02031.x>)). A third axis, and not one this line can combine with the other two, because no cohort reports the cross.<!-- a-growth-rate-for-each-kind-of-dog:end -->

## What proves a cell was lost, and what only proves it stopped (2026-12-31)

<!-- what-proves-a-cell-was-lost:begin -->
A KILL IS DERIVED FROM A DELAY, SO THE DELAY HAS TO BE A DELAY IN THE DISEASE. Days before relapse are days the treatment held the burden below detection, and converting them into cell divisions is the whole basis of this line's potency table. Days after relapse are days a dog lived WITH the disease, bought by whatever was done next. Crediting them to the adjuvant drug asserts that a cell was killed by a treatment that had already stopped, in a dog whose tumour was already visible again. The two quantities also move in opposite directions for the same reason: a cohort with good salvage care has a LONGER survival and an UNCHANGED relapse time, so the better the follow-up care, the larger the kill the survival reading invents.

The size of the error is measured rather than argued, because two cohorts here report both readouts in the same dogs.

| cohort | days to relapse | days to death | days lived with the disease back |
|---|---|---|---|
| carboplatin, six doses, after amputation | 180 | 282 | 102 (36%) |
| peptide vaccine made from bacteria-infected tumour cells | 308 | 621 | 313 (50%) |

| agent | logs as carried | logs its own relapse reading supports |
|---|---|---|
| peptide vaccine made from bacteria-infected tumour cells | 12.69 | 2.52 |

THE CLOSURE DID NOT SURVIVE THIS. The cells that close are carried by one agent whose trial reports only a survival difference, so the correction cannot reach it directly. It is reached by transfer instead, and what transfers is not a kill but the share of a survival difference that falls before relapse. A FLOOR, because the 1989 trial's control arm received empty liposomes and no salvage treatment, so less of its survival difference can be post-relapse life than in a cohort followed thirty years later. A floor on the share is a floor on the kill.

| share of a survival difference read as cell killing | cells closed | cells short |
|---|---|---|
| as carried, the whole survival difference (1.000) | 308 | 242 |
| measured (0.198) | 0 | 550 |
| bounded_below (0.311) | 0 | 550 |

A DOG STILL FREE OF DISEASE LONG AFTER THE LAST DOSE. The adjuvant course here runs 105 to 126 days. The measured share free of disease at 730 days therefore sits about five course lengths past the end of treatment, with nothing being given. An arrest that ends when the drug ends cannot put a dog there; only a burden actually removed can. This is why the clearing claim on this line is derived from the TAIL of the measured curve and not from any median, and why the derivation is stronger rather than weaker for being clinical: it is measured in the animal, over the right duration, with the treatment withdrawn, which is the one condition a dish cannot reproduce.

So the clearing claim is derived from the tail instead of from any median: 14.3% of 157 dogs free of disease at day 730, which is 5.8 course lengths after the last dose, implies 2.55 logs (1.73 to 3.42). THE QUANTITY THAT IS CLEARING EVIDENCE IS THE OUTPUT OF EVERY OTHER DERIVATION HERE AND THE INPUT OF NONE. A delay-derived kill predicts a cured share, and the cured share is then used to check it -- but the delay is holding evidence, so that chain asserts clearance from a median. Inverting it uses the cured share as the input, where it is the only measured thing on this line an arrest cannot imitate, and the delays become a cross-check instead of a foundation. The burden spread is still needed and still comes from the SHAPE of a relapse curve rather than from any median, so the inversion does not smuggle a delay back in.

| the ledger | logs |
|---|---|
| required of the adjuvant course | 6.00 |
| supported by clearing evidence | 2.55 |
| the gap | 3.45 (2801-fold) |
| the gap at the generous end | 2.58 |

THE REQUIREMENT IS STATED IN LOGS AND ONLY ONE MEASURED QUANTITY ON THIS LINE IS ENTITLED TO PRODUCE A LOG. Every per-agent figure in the catalogue derives from a median delay, which an arrest produces as readily as a kill, so none of them may stand behind a clearing claim. The single quantity that may -- the share of dogs free of disease nearly six course-lengths after the last dose -- implies about 2.6 logs for the whole course, against a requirement of about 6. The shortfall is not a cell that is hard to reach; it is roughly a thousandfold of burden for which no clearing evidence exists in this disease at all.

THE ONE CLEARING NUMBER ON THIS LINE CANNOT BE ATTRIBUTED TO A DRUG. The dogs free of disease at two years had the limb removed AND six doses of carboplatin, and no arm separates them, so the 2.55 logs the tail implies belong to the whole course. Splitting it between the operation and the drug would be an assumption dressed as an allocation. This matters for the grid: a cell may be marked closed by the COURSE, and no single agent in the catalogue carries clearing evidence of its own, so every per-agent closure on this line is a holding statement until a kill assay in this tumour exists or another cohort separates the arms.<!-- what-proves-a-cell-was-lost:end -->

## An aimed route needs something to aim at (2026-12-31)

<!-- an-aimed-route-needs-something-to-aim-at:begin -->
A BEAM CANNOT BE POINTED AT A DEPOSIT NOBODY CAN SEE, and every dog in every cohort on this line was enrolled as free of gross metastatic disease, so outside the limb there is nothing to point it at. The sites this leaves to an aimed route are the primary, the soft tissue around it, the bed it leaves behind and a limb that is kept: all of them visible, all of them in the one place the operation already works. Before this gate the beam was credited at 31 of 37 sites and it was the thing moving cells out of 'nothing arrives' at the distant skeleton, the vertebrae and the brain -- the three sites still open. The gate does not take a kill away from the beam; it says where the beam exists, and a radionuclide that bone takes up by chemistry keeps every bone site because nothing has to be pointed at it.

| treatment | sites it is credited at now |
|---|---|
| focused radiation to the primary instead of surgery | the primary tumour inside the limb bone, soft tissue around the primary, the amputation bed, the kept limb after limb-sparing surgery or radiation |
| focused ultrasound that breaks the tumour up (histotripsy) | the primary tumour inside the limb bone, soft tissue around the primary, the kept limb after limb-sparing surgery or radiation |
| microwave heating of a lung deposit | nothing, in this case |
| microwave heating of the primary | the primary tumour inside the limb bone, soft tissue around the primary, the kept limb after limb-sparing surgery or radiation |

THE LUNG PROBE IS THE CASE THAT SHOWS THE GATE IS NOT A CONVENIENCE. It is placed in the lung and the lung holds nothing visible in a dog enrolled free of gross metastatic disease, so it reaches NO SITE AT ALL in the case under analysis. Without the placement half of the gate it would have inherited the primary and the limb, which is to say a treatment aimed at the chest would have been credited in the leg because the leg is where the visible tumour is. Both halves are needed and neither is the whole rule.<!-- an-aimed-route-needs-something-to-aim-at:end -->

## The first kill here measured by colonies that never formed (2026-12-31)

<!-- the-first-kill-measured-by-colonies:begin -->
Every other figure in this line's catalogue comes from a clinical time-to-event readout, so none of them may stand behind a clearing claim on its own. This is the exception, and it was found by searching for the measurable form of the question rather than for the question. That these lines are FAIRLY RADIORESISTANT, with a ratio like late-responding normal tissue. That is a finding against the agent, not for it, and it is the reason the numbers below are modest: a surviving fraction of 0.62 at 2 Gy is high.

Four canine cell lines of this tumour, a colony-forming assay, six radiation doses, a curve fitted to them: a surviving fraction of 0.62 at 2 Gy and a ratio of 3.47 give 0.1516 per gray and 0.0437 per gray squared, with nothing chosen. A colony that never forms is a cell that cannot divide again, which is why this readout is permitted where a survival time is not.

AND THE AGENT IT LICENSES IS NOT THE BEAM. THE AGENT IS BEST EXACTLY WHERE THIS PROGRAMME IS WORST, AND WORST WHERE THE PROGRAMME IS ALREADY FINE. Its poor responders are large primary lesions, and the primary leaves with the limb. Its good responders are small deposits, deposits away from the primary, and lesions of the spine and trunk -- which is a description of the three sites this line leaves open. That is not a coincidence to be grateful for: it follows from the delivery. The agent goes where bone is being laid down, and a small deposit in the skeleton is almost all growing surface, while a large primary is mostly bulk the chemistry never reaches.

| in the dogs' own trials | what happened |
|---|---|
| small lesions with little bone destruction | responded well |
| deposits away from the primary | responded well |
| lesions of the spine and trunk | responded well |
| large primary lesions making little bone | responded poorly |
| primary lesions making a lot of bone | a transient response only |

| doses | dose to the bone surface | dose to the marrow | log kill |
|---|---|---|---|
| 1 | 11.5 Gy | 2.1 Gy | 0.84 (0.34 to 1.41) |
| 2 | 23.0 Gy | 4.2 Gy | 1.67 (0.69 to 2.83) |
| 5 | 57.5 Gy | 10.5 Gy | 4.18 (1.72 to 7.07) |

HUMAN TO DOG, AND WHAT TRANSFERS IS A PHYSICAL QUANTITY AT AN IDENTICAL DOSE PER KILOGRAM. The canine trials and this dosimetry both give 37 MBq/kg, so no scaling of activity is involved; what could differ between the species is the fraction of that activity the skeleton takes up and how much of the skeleton is marrow. DIRECTION, and it runs in this agent's favour for once: the dog's own biodistribution work reports more than half the administered dose localising in bone, which matches or exceeds the human figure; a dog's skeleton is a larger share of its body mass than an elderly cancer patient's; and the same dosimetry found uptake significantly HIGHER where the lesion is bone-forming than where it is bone-dissolving, while a bone-forming lesion is the defining feature of this tumour. So 11.5 Gy is carried as a FLOOR on the dose to a deposit of this tumour, not as a ceiling, and the kill derived from it is a floor on the kill.

**The figure to quote is 1.67 logs**, from 2 doses, which pays 49% of the 3.45-log shortfall and leaves 1.78 logs missing at those sites. One dose or two a week apart, at 37 MBq/kg (Lattimer 1990, [PMID 2384798](https://pubmed.ncbi.nlm.nih.gov/2384798/), 40 dogs). No canine series retrieved gave more. The marrow budget allows five, but five is an EXTRAPOLATION BEYOND THE EXPOSURE THE HARM FIGURE COVERS, and a bound earned on a course of one or two doses may not be compounded as though each of five were the same event. So the credited number is two and five is reported beside it as what the budget would allow if the harm held, which nothing has shown.

THE FIGURE IS A BONE-SURFACE DOSE, AND THAT IS A GEOMETRIC CONDITION RATHER THAN A UNIT. The radiopharmaceutical fixes to the mineral where bone is being laid down, so the dose is delivered at the growing surface and the beta particle carries it only a millimetre or so further; the dosimetry that reports lesion doses models exactly this, an active shell a few millimetres thick rather than a uniformly loaded sphere. FOR A MICROSCOPIC DEPOSIT THAT IS THE WHOLE DEPOSIT, which is why this derivation is admissible in the adjuvant setting and why the canine trials found small lesions responding and large primaries not. It is NOT admissible for a deposit large enough to have an inside, and the arithmetic above may not be carried to one.

EVERY OTHER CORRECTION ON THIS LINE TONIGHT COST THE PROGRAMME SOMETHING AND THIS ONE PAYS IT, so the three conditions above are stated before the number rather than after it. What survives all three is modest and real: two doses, the dose given to a deposit small enough to be all surface, the quadratic term charged in full for repair, and a dose transferred from human dosimetry at an identical activity per kilogram with the direction argued. That is 1.7 logs, against a shortfall of 3.45. It is the first clearing kill on this line that rests on cells failing to form colonies, and it closes half of what is missing.

A scapular tumour underwent COMPLETE INVOLUTION after a single dose and the dog was free of disease at twenty months (Milner 1998, [PMID 9646255](https://pubmed.ncbi.nlm.nih.gov/9646255/), [doi 10.4102/jsava.v69i1.802](<https://doi.org/10.4102/jsava.v69i1.802>), 9 dogs). Eight of the nine progressed, so this is not a rate and may not be used as one. What it is is an existence proof in the right direction: a tumour that measurably went to nothing lost cells, since no multiplier on a growth rate yields a smaller tumour than you started with. It corroborates the derivation above without being allowed to replace it.

WHAT STOPS THIS AGENT IS NOT ITS KILL BUT HOW OFTEN IT MAY BE GIVEN, and the carrier rather than the isotope decides that. At an EQUIVALENT SKELETAL DOSE, lutetium-177 on a different phosphonate produced no significant change in white cells or platelets in four dogs followed for 84 days, with no microscopic toxicity at necropsy (Bryan 2009, [PMID 19223431](https://pubmed.ncbi.nlm.nih.gov/19223431/), [doi 10.2967/jnmt.108.054700](<https://doi.org/10.2967/jnmt.108.054700>)). Four normal dogs is an existence proof rather than a rate, so no dose count is credited from it; what it establishes is that the marrow ceiling here is a property of the carrier and is therefore movable, which is the difference between an agent that may be given once and one that may be given until the logs are paid for.

Tier: exists-today for the samarium agent, which is licensed and has been given to at least 69 dogs with this tumour across the retrieved trials; NEAR-FUTURE for the lutetium carrier, which has canine safety data and no efficacy data in this tumour. And a bone-seeker does nothing outside bone, so the brain stays open.<!-- the-first-kill-measured-by-colonies:end -->
