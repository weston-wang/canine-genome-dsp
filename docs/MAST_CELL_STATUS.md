# Mast cell line: status

Append-only record. **The current position is the block directly below; everything under "Dated record" is
history, oldest first.** An append-only file reads as its oldest entry unless the answer is kept at the top.

## CURRENT POSITION (2026-12-31, entries MC.16 to MC.30; the line is PARKED)

**Wes put this line on hold at 19:06 to re-solve the original three. It is parked clean, 233 tests passing,
everything pushed. Nothing below is part-done.**

**THE BAR CHANGED AFTER THIS LINE WAS PARKED, at 19:36, and the entries below were written against the old one.**
It is no longer "ten years alive". It is that **the disease is removed as a failure mode, permanently, with the dog
surviving the treatment** -- how many years the dog then lives belongs to the anti-ageing side and not to this
search. Holding earns nothing at all rather than earning a short horizon. Wes also confirmed at 19:33 that the
whole question is posed **after debulking**.

**What that does to this line: the verdict is unchanged and was already in the right currency.** This line's cell
test is `exp(-N*S)`, the chance that no founder survives, which is a clearance statement and always was, and every
founder count is read off failures *after a complete excision*, so the after-debulking entry condition is the one
the model already has. Nothing here ever credited holding, so nothing is withdrawn by the new bar. The reported
programme fails it for the same reason it failed the old one: the blood-borne compartment is 0.417 logs short.

**And the second half of the new bar is where this line's verdict is now decided.** "With the dog surviving the
treatment" is not a gate the programme clears on the way to a horizon; it is half of what is being asked. On this
line that half is already the binding one, and the line's own findings are what show it: every row of kind `death`
belongs to treatment or procedure (MC.26), so the dog's survival is a statement about the treatment rather than
about the tumour, and **the organ budget fails independently of any mortality quantile** -- immune 0.5835 and skin
0.4957 against 0.33, with no reading of the death charges touching either. So the search target has two halves of
equal standing, not one: 0.417 logs in the blood-borne compartment, **and** those two axes back inside budget. An
agent that supplies the logs and spends immune or skin does not move this line.

**What the new bar adds, and it is owed rather than done:** its evidence form is the **extinction day** -- the
tumour reaching zero before the last dose, inside each agent's documented dosing window, with the day recorded.
This line reports a chance that no founder survives and **does not compute a day**. Two sibling lines do. Under the
old bar that was a presentational difference; under this one it is the form the answer has to take, so wherever
MC.29 and the ten-year column are read below, read them as a superseded framing of a conclusion that stands.

**The reported programme fails its own gates, and has since MC.16.** Excision, bed radiation at half dose, basin
radiation at a quarter, transferred natural killer cells, anti-PD-1 and the anti-KIT antibody. Treatment mortality
21.45%; the net-survival gate fails at every horizon inside the climb (day 30 -0.1721, day 60 -0.1898, day 90
-0.1779, day 180 -0.1444, day 365 -0.0839, ten years +0.2142); the organ budget fails on immune (0.5835) and skin
(0.4957) against 0.33; the worst cell is 0.6715 against a 0.90 bar with 396 of 957 kill-test cells open. **The
earlier 0.80%-mortality answer is withdrawn** -- it was produced by charging two of six agents nothing.

**Every open cell is one fact repeated.** The route axis is flat: all 396 sit in `blood_borne` and `spinal_bed`,
twelve per route across 33 routes, and both compartments are open *with no escape route operating at all*, short by
0.417 logs (the programme has 0.641 where the bar needs 1.058). So the search target is quantified and single: a
systemic agent supplying 0.417 logs in the blood-borne compartment at a harm cost the remaining budget can afford.
Counting closed cells cannot show progress here; the binding cell's own value can, being denominator-free.

**All eight unassessed candidate classes are now searched** (MC.18-MC.23), by trial signature rather than by
concept. 42 candidates: 24 with evidence in hand, 4 evaluated and excluded, 4 leads only, 8 not found, 2
supportive, **none left unsearched**. The strongest evidence found -- a licensed drug with 36% complete remission
and molecular clearance of the driver, in the one compartment this line has open -- **was already in the catalogue**,
which is why `universe.classes_whose_evidence_is_already_held()` now exists and runs.

**The largest unresolved thing is internal, not missing data** (MC.25). The binding comparator's measured one-year
survival puts 20.7% of dogs dead of the tumour inside a year, while this model's own growth arithmetic says a
distant tumour needs 679.5 days from the bed residual, or 951.3 from one cell, to reach a lethal burden. The model
therefore forbids every death the comparator measures. Three resolutions are recorded and **none is chosen**:
faster growth is ruled out by the line's own second anchor (closing the gap needs 0.047-0.066/day against a bar of
0.025415 that is already the faster of two derivations); occult metastasis at surgery is measured (Tamlin 2022,
HR 3.55 at six months); and a mediator death below lethal burden has an existence proof in the same paper. The test
bounds the *inputs* from above only, so the gap may close but never silently widen.

**The disease owns no death** (MC.26). Its four harm rows are all graded severe clinical events and every row of
kind `death` belongs to treatment or procedure, so the only way the model can kill a dog with the disease is the
closure arithmetic: **a bulk death by construction**. A programme clearing cells slowly can still fail a dog that
dies of what those cells release, and the net-survival gate sees it on neither side. Stated with the wiring it
would need; the model is deliberately unchanged, because it is a judgement about the disease.

**The ten-year column was checked against Wes's ruling that ten years means ten years alive** (MC.29). Our side
passes and always did -- the share carried to every horizon is `exp(-N*S)`, the chance no founder survives, which
is a clearing figure, so a held tumour resuming when the course stops is not a failure mode this can have. The
comparator's side does not: its cured share is a share of *known causes of death* used as a share of the *cohort*.
Swept over its admissible range the ten-year verdict survives but is not robust in the upper half. **No population
lifespan is used as a ceiling anywhere on this line**, and under Wes's 19:24 ruling that age is not a factor in the
search, the line was re-checked and is clean: no lifespan, all-cause or age term in any module, no prize
calculation, and strata are KIT genotype and grade, which are properties of the tumour.

**Corrections this line made against itself, all running FOR the programme and therefore the least likely to be
challenged:** the quantile gap was stated to a tenth of a percentile off one seed and is really "about three
points" (MC.30); eighteen cultured-cell concentrations were registered as MEASURED and are now graded as transfers
with both directions named (MC.21); a local radiation field over one vertebra was credited at spleen, liver and
marrow (MC.23); and the kinase inhibitor was charged on paper and cost the budget nothing (MC.28).

## SUPERSEDED POSITION (2026-12-31, entries MC.14 and MC.15)

*Superseded by the block above. Its harm-pricing findings stand; its verdict figures are the
MC.14 ones and are not current.*

**Five of the catalogue's agents carried a kill and were charged NO harm at all**, two of them in the reported
programme, and every missing figure was already inside a source this catalogue cites. MC.13 found the first
(the transferred cells); MC.14 found the other four and repaired them. An absent harm reads as a SAFE AGENT
rather than as a missing number, which is why no reference check caught it: each citation existed, was on topic,
and only half of it was read.

**The anti-KIT antibody's harm was in Tables 2a and 2b of the same paper as its kill, and reading that half moved
four things, not one.** The maximum tolerated dose is 10 mg/kg given ONCE -- anti-drug antibodies in 11 of 12 dogs
within three weeks, serum below detection after a second infusion, hypersensitivity the dose-limiting toxicity of
both two-dose arms -- while the catalogue ran it for six cycles over 168 days. Its response rate pooled an arm
above the tolerated dose with arms whose second dose was neutralised, over the toxicity denominator rather than the
efficacy one. Its histology figure was two measurements in one field over two denominators. And its harm is 2 of 7
grade 3 marrow, 2 of 7 grade 3 liver, 0 of 13 deaths. **A harm table is where a schedule gets checked, so skipping
it leaves the schedule unchecked too**: imatinib had the same fault, 180 days against a trial that dosed for one to
nine weeks.

**Where the verdict stands.** Treatment mortality 21.45%, the net-survival gate fails, the organ budget fails on
immune (0.5835) and skin (0.4957), and the escape table is unmoved: the worst cell is 0.6715 against a 0.90 bar
with 396 of 957 kill-test cells open, every one of them in the blood-borne compartment.

**Two readings of the mortality figure, and both belong on the face of it.** Two agents with no death between them,
over ten dogs and thirteen, produce 21.45%. That is a statement about denominators. `sweep_the_dominant_unknown`
now draws every zero-count death rate jointly: the median of the joint space is 6.58% and the reported figure sits
at its 93rd percentile, which is what a chance constraint at the 90th percentile of each charge means when a
programme carries several.

**THE DECIDING RANGE WAS NOBODY'S MEASUREMENT AT EITHER END, and widening it cost 2.6x.** Asked whose measurement
each bound of the killer-cell comparator is, the answer was: neither. The only observed quantity in the whole
argument is amputation alone as sole treatment, 134-day median in 162 dogs, which leaves about 39% alive at six
months. The ceiling was 0.15. Widened to the measured 0.39, the cells' depth falls from 0.5616 to 0.1330 logs and
the worst cell from 0.6715 to 0.4122. **The narrow range passed every test in the suite**, which is why only an
explicit check finds this. Across the honest range the body is OPEN at every value (worst cell 0.437 to 0.721), so
the verdict is a property of the range and not a point inside it.

**ARREST WAS CREDITED WITH NOTHING, TWICE OVER (MC.15).** A kill subtracts from the burden; an arrest multiplies
the growth rate; they cannot share a term, and this catalogue made them share one. The prior is bounded near zero
by design, AND the share it multiplies (`Agent.stable_fact`) is set on no agent, so arrest contributed literally
zero to every depth. Read through its measurable proxy -- stable disease means under a 20% rise in diameter, so a
tumour stable for N days grows at most ln(1.728)/N per day -- three canine measurements in this disease agree that
72.8% to 83.1% of the growth rate is removed while it holds. **That bears on the premise, not the margin**: a
survivor lands outside the ten-year goal at 73.94% of growth removed, and the three derivations STRADDLE that
threshold (9.56 years at the conservative end, 11.6 and 15.4 at the others). Read at the conservative end, as used,
the founding step stands. **What fails is the duration, and it is measured**: every figure bounding the rate is a
time to PROGRESSION, longest median 127 days against 3,650, and what ends it is secondary KIT mutations -- a route
already in this line's escape table. So arrest changes the escape table and cannot change the clearance arithmetic.

**Two checks that came back clean, recorded so they are not re-raised.** (1) CAPPED EVIDENCE: an agent whose only
evidence is a longer median cannot be credited with more than removing all of the growth rate. On this line that
count is ZERO of 24 -- 13 shrinkage, 5 recurrence, 1 freedom from disease, 5 contributing no depth -- keyed on the
same declared field `closure._log_kill` branches on, with a test asserting the two agree branch for branch. (2)
HOLDING VERSUS CLEARING: this line's cell test is `exp(-N*S)`, the chance no founder cell survives, so it is a
CLEARANCE test and was from the start; that is why the founding step reads the goal as no survivor. A margin of
kill per day against growth per day is not what the closed-cell count means here.

**Still owed:** the eight unassessed candidate classes, to be searched by TRIAL SIGNATURE rather than by concept,
with the catalogue already held re-read against each signature first; and per-dog or per-tumour sensitivity panels
in the Japanese canine literature rather than pooled potencies, since those turn a sweep into a cut on the dog.
The target is quantified: a systemic agent supplying the shortfall in the blood-borne compartment at a harm cost
the remaining budget can afford.

## SUPERSEDED POSITION (2026-12-31, entry MC.13)

**The programme changed completely when treatment mortality entered the same calculation as the tumour.** Every
cytotoxic and both kinase inhibitors left it, because their depth of kill is derived from response rates and is cut
by the outcome calibration, while their harm is measured at full strength. What is left is the operation, two
reduced radiation fields, and three immune agents.

**THE REPORTED PROGRAMME NO LONGER PASSES ITS OWN GATES, and the reason is MC.13.** The agent the whole verdict
rested on was charged nothing at all -- in the organ budget and in the mortality ledger alike -- because no harm
figure had ever been sought for it. The figures were in the paper already cited for its kill: toxicity was that
trial's primary endpoint. Charged at last, whole-course treatment mortality goes from 0.80% to 13.0% and the
programme is 10.7 points behind standard care at 60 days. The table below describes the superseded answer; read
MC.13 first.

**Superseded programme** (`audit.REPORTED_PROGRAMME`): complete excision; radiation to the bed at half dose;
radiation to the basin at a quarter; transferred natural killer cells; the anti-PD-1 antibody; the anti-KIT
antibody. Whole-course treatment mortality 0.80%, 16 anaesthetics, organ budget passed -- all three figures
produced by charging two of the six agents nothing.

| what | where it stands |
|---|---|
| Net survival against standard care | **AHEAD AT EVERY HORIZON AGAINST EVERY PUBLISHED COMPARATOR.** Against the hardest one (complete excision alone, high grade, no spread found, median 1046 days): +0.3 points at 30 days, +1.3 at 60, +2.3 at 90, +5.1 at 180, +10.1 at a year, +35.1 at ten years |
| The primary, its bed, the in-transit skin, the sentinel node and the basin | **CLOSED** |
| Every blood-borne site | **OPEN**. The binding cell reads 0.6671 against a bar of 0.90 |
| Inside the covering of the cord, and the front of the eye | **NO AGENT IN THIS PROGRAMME ARRIVES THERE.** Corrected at MC.11: these 28 cells read as route defeats, which said the route shut the door when in fact the programme never had a key |
| The toxicity gate | **PASSES** |
| The mortality gate | **PASSES**, and it bites: `mortality.a_programme_that_should_fail()` is refused, with a regression test that fails if the ledger stops being read |
| What the verdict rests on | ONE agent. Remove the natural killer cells and the worst cell falls 0.6671 to 0.3265 and the gate fails again |

**The disease still does not close, and MC.11 says what that means.** All 396 open cells are in ONE compartment,
the blood-borne one, and every kill-test route has exactly 12 of them, one per blood-borne site. The route axis
carries no information in the open set. Scored with no route operating at all the compartment is still open
(0.7547 against the 0.90 bar), so **no amount of escape-closing closes the body: the shortfall is depth, and it is
0.427 logs.** That number is what a search for a further agent can be aimed at. `closure.the_open_set()`.

**Counts.** 42 site rows, 54 escape routes, 24 agents (21 in the catalogue), 204 registered figures.

### MC.13 (2026-12-31): the agent the verdict rested on was charged nothing, and charging it reverses the answer

**A missing charge is a charge of zero, which is the most flattering value available.** Eight catalogue agents had
no harm row, two of them in the reported programme, including the transferred natural killer cells that supply
0.56 of its 0.63 logs in the body. The function that the project's own instructions prescribe for this case,
`harm.class_assumption_rate_per_cycle`, existed, was documented, and **had no caller anywhere** -- writing the
remedy is not running it.

No class assumption was needed in the end, because the figures were in the paper already cited for the kill.
Toxicity was that trial's **primary endpoint**, graded prospectively on VCOG-CTCAE v1 and reported dog by dog
(Canter 2017, doi 10.1186/s40425-017-0305-7): injection-site infection in 3 of 10 dogs and **surgical debridement
in 2 of 10**, a grade 3 fever-chills-dehydration reaction in 1 of 10 attributed to the interleukin-2 given with
the cells, and **no death attributed to the transfer in 10 dogs**. The injections were into irradiated appendicular
osteosarcoma, a lytic lesion with thin soft-tissue cover, so these are ceilings for a skin bed; they are charged
in full anyway.

**What it does to the answer.** Every programme with a systemic arm now fails a gate
(`audit.what_charging_the_innate_arm_changed`):

| added to the operation and the two fields | worst cell | open | cells nothing reaches | mortality | over budget |
|---|---|---|---|---|---|
| nothing | 0.8163 | 42 | **565** | 0.75% | passes both |
| natural killer cells | 0.6335 | 396 | 66 | 13.0% | skin 0.496 |
| anti-PD-1 | 0.3238 | 489 | 118 | 0.75% | immune 0.426 |
| anti-KIT | 0.3198 | 476 | 131 | 0.75% | passes budget |
| all three (the superseded programme) | 0.6671 | 396 | 66 | 13.0% | skin 0.496, immune 0.583 |

**The only programme that passes both gates passes by not treating the body**: it reaches 565 cells not at all.
That reading depends on MC.11 having split the two kinds of empty cell -- with one mark for both, that row shows
42 open against 396 and looks like the best answer in the table.

**Not an artefact of the quantile.** A zero count in ten dogs read at the chance-constrained 90th percentile is
12.4%, which would be rejecting an agent for the size of its trial. At the median of each posterior the charge is
2.2% and the programme still fails, 1.2 points behind at 30 days. The gate holds only below about 0.5%, the 25th
percentile. **The dominant unknown on this line is now the innate arm's treatment-death rate**, bounded by ten dogs.

**Two more corrections in the same pass, both against the programme.**

- **A combination row that nothing could select.** The anti-PD-1 antibody's severe-event rate is 3 of 51 given
  alone and **5 of 18 given with radiation**. The reported programme gives it with two radiation fields and was
  charged the solo figure, because the combination row's agent string was one no catalogue agent carried. New
  `Harm.with_class` field; the immune load goes from 0.14 to 0.426 and breaks the budget on its own.
- **Three rows charged a per-dog count per session** (the injected agent's wound, its serious event, and
  electrochemotherapy's). All three were inert because those agents run one cycle, so the per-session reading
  equalled the per-dog figure -- but a wrong shape on a one-cycle agent bites the moment the schedule changes.

**One correction ran the programme's way and is stated for that reason**: every comparator cohort is dogs whose
tumour was excised, and a published curve begins after that operation, so its perioperative deaths sit outside the
curve while this programme's were charged. One operation's anaesthetic is netted out of the comparison, 16
episodes to 15, mortality 0.00797 to 0.00747. It changes no verdict.

### MC.12 (2026-12-31): no route may be closed by an agent whose mechanism the route itself disables

A cell can be closed by an agent whose citation is right, whose depth is right and whose harm is priced, and the
pairing still be wrong, because the escape removes the very thing the agent works through. Nothing in this package
could see that, because the only record of it is `defeats` and `defeats` is what would be wrong. So the requirement
each class works THROUGH and the thing each route REMOVES are now declared separately, from mechanism, and crossed
(`escapes.check_no_route_is_closed_by_what_it_disables`). A class explicitly spared counts as an answer only if
evidence stands behind it.

**Nineteen pairings were wrong, and the verdict did not move**: 561 closed, 396 open, worst cell 0.6671 before and
after. Every gap concerned a class that is not in the reported programme. What the exercise bought is that each
pairing is now stated at mechanism level rather than assumed.

- **One constant caused seven gaps.** `_ALL_LOCAL`, the list of local classes that every "the cells are somewhere
  else" route defeats, was written before the oncolytic virus and the injected cytokine entered the catalogue, so
  both silently survived every geometry route. A test now requires every mass-directed class to be placed on the
  gradient the three geometry routes form: immediately past the cut edge, where a wider local field covers it; in
  the surrounding skin and lymph channels, where only a bed field reaches; and between the primary and its node.
- **One field was doing three jobs.** "The cells being inside the field" conflated the primary's field, the
  regional field and anywhere at all, so a route about strands past the primary margin read as disabling the node
  operation. Split.
- **One requirement was inverted.** The do-not-eat-me route was written as removing the effector cell, which made
  the phagocyte-checkpoint blocker -- the agent whose entire purpose is to remove that signal -- read as defeated
  by it.
- **Half a citation was unused.** The efflux route spares the kinase class, and the reason was in its note but the
  paper was not in its sources: the C2 mastocytoma line and all three of its toceranib-resistant sublines show
  minimal P-glycoprotein activity and no functional pump (Halsey 2014, doi 10.1186/1746-6148-10-105), so in this
  disease's own line resistance to the kinase inhibitor arose without the pump. That measured negative is why the
  check's twelfth candidate gap was rejected rather than added.
- **Three bad insertions hid inside one record** while I was making these changes, because nothing forbade a class
  being named twice or being both defeated and spared. Both are now tests.

### MC.11 (2026-12-31): escapes that weaken rather than cancel, and two facts that were sharing one mark

Four changes, three of them corrections of this line's own wiring rather than new evidence.

1. **A route now may WEAKEN an agent instead of removing it.** The table's default was to strike out every agent of
   every class a route defeats. That is right for a spatial mechanism, since a cell outside the field is not partly
   irradiated, and wrong for a quantitative one: a pump lowers the concentration inside the cell and leaves the
   target in place. It also manufactures this line's own structural claim, because one whole-tumour route is then
   enough to empty a single-class programme whatever the dose. `Escape.leaves_behind` carries the share of a class's
   kill a route leaves behind, defaulting to none, and `closure.ATTENUATION_OFF` reproduces the old reading.
   **Five of 62 class-route pairs carry an attenuation and 57 still strike out whole**, each named in
   `audit.routes_that_only_weaken()`. A prevalence may not be used as one, and a test enforces that: 14 of 54
   tumours carrying a pump says how many dogs the route applies to, not how much drug the pump removes from a cell
   that has one.
2. **The barrier was being charged at sites that have no barrier.** `barrier_sanctuary` removed the two antibodies
   at the marrow, the blood and the bone, because the dog was taken to have a lesion behind a barrier somewhere.
   An antibody still works in the blood whatever is happening in the eye. Behind the barrier itself the figure was
   also applied twice, once in the measured reach fraction and once by striking the class out. Leaving the kill at
   the reach fraction fixes both: blood-borne margins rise 0.7186 to 0.7547 and no cell changes status.
3. **Two different facts were sharing one mark, and the one they hid is the worse of the two.** "Every agent that
   reaches this site is defeated by this route" is a result about the route; "no agent in the programme reaches this
   site at all" is a result about the programme, holds for every route equally, and is not fixed by beating the
   route. 28 cells at the eye and the cord were reading as route defeats. New mark `NOTHING_REACHES`.
4. **A flat attenuation shadowed a conditional credit that was already in the model, and a test caught it.** The
   first version gave the natural killer cells back whole on `innate_effectors_depleted`, on the argument that the
   kill was measured in dogs who carried the depletion. That silently replaced the radiation credit, which is
   conditional on radiation being in the programme and swept at three quarters. The conditional form is both more
   accurate and stricter, so it stands and the attenuation was withdrawn; a route may now carry one mechanism or
   the other for a class and not both, and scoring raises if it carries two.

### Four faults the gate exposed, none of them found by reading the record (`audit.what_the_net_survival_gate_changed`)

1. **The operation was credited twice, in the dog's favour.** Every founder count in `BURDEN_FROM_OUTCOMES` is read
   off what happened AFTER a complete excision (9 of 49 beds regrew, 6 of 49 nodes relapsed, 14 of 20 dogs died of
   the tumour), and the excision's six logs were then applied on top of them. The bed closed on the operation alone,
   which made the radiation read inert although the measured recurrence rate falls from 9 of 49 to 3 of 45 when a
   bed is irradiated. The operation now contributes no kill, and `closure.score` REFUSES a programme that lacks it
   rather than reading a post-excision burden for a dog that never had the operation.
2. **One anaesthetic was charged for thirty-one.** A canine radiation course is given under general anaesthesia once
   per fraction, and the cohort this line's radiation kill is derived from used fifteen of them
   ([Poirier 2006](https://doi.org/10.5326/0420430), 15 fractions of 3.2 Gy to 48 Gy). A bed field and a basin field
   are ONE plan, because the 24 dogs in that cohort given prophylactic nodal irradiation had it inside the same
   course. The count is now derived from the programme's own procedures.
3. **A whole-course death was compounded over its own cycles** — 3.9% became 22.4% and every programme failed every
   horizon, which looks like a finding and was a bug. That is the shape to watch: an input running AGAINST the
   programme does not get questioned. The rule now lives in one place, `harm.charge_over_episodes`, read by the
   organ budget and the mortality ledger alike.
4. **A cut dose bought organ tolerance and no mortality relief.** Lomustine at a quarter dose carried its full-dose
   death rate, because the organ budget read a reduced dose through a probit and the mortality ledger did not.

### How the gate is built

- **Net survival, not a cap.** A cap scores a treatment death against zero and rejects a treatment for the size of
  its trial. The gate is: alive under the programme against alive under standard care.
- **Standard care is not one curve.** Four published cohorts are carried (`mortality.COMPARATORS`), each with its
  own median AND its own cured share, and the BINDING one is named rather than chosen. A programme that fails one
  and passes three has not half-passed: it has said which dogs it is for.
- **The comparator is read, not fitted.** Its cohort publishes a one-year share, a two-year share and a median, and
  an exponential through the median alone matches the first point and then understates the next two. Standard care
  is a cured share (0.30, from the share of known deaths that were not the tumour) plus a failing arm, the same
  shape as the programme's arm, so a dog the programme fails is given the comparator's FAILING arm and not its
  mixture.
- **Every horizon, because mortality is front-loaded and benefit is not.** 30, 60, 90, 180, 365 and 3650 days.
  A charge is paid when it falls: an operation on day zero, a radiation plan's anaesthetics across three weeks, an
  oral drug's liver failure across the months the drug runs.

### What was taken out of the programme, and why (`audit.CARRIED_BUT_NOT_REPORTED`)

| agent | why it is not in the reported programme |
|---|---|
| lomustine | NO kill in the computed model at any dose, and the largest single mortality charge on the line (7 of 179 put down for liver failure). Dropping it took the gate from failing three comparators to failing one |
| vinblastine, masitinib, toceranib | Response-derived depth, cut by the calibration; harm measured at full strength. They cannot pay for themselves once mortality is in the same calculation |
| the injected virus | The search adds it while 42 cells are open and never revisits it; with the innate arm in place it changes no cell and no horizon. Its 5 of 6 complete responses are the strongest-looking number in the catalogue and the weakest-supported |

**The radiation is KEPT although the model reads it as inert.** Its depth is derived from recurrence measured in
this disease in dogs; the agent that makes it look inert carries a transfer from another tumour against a
comparator that is a stated prior. Rule 14 prefers the measurement in the compartment at issue, so dropping the
measured agent because a transferred one reads deeper is backwards. This is a choice against the line's own
optimiser and it is recorded as one.

### And for WHICH dog: the verdict splits, and the cost is the anaesthetics

`mortality.by_dog_state` runs the gate for the patient this project assumes and for a dog that arrives
systemically ill. The anaesthetic cohort stratifies by physical status and the two bands differ by a factor of 27,
and the programme needs 16 anaesthetics, so the choice between them decides the verdict rather than rounding it.

| the dog | per anaesthetic | treatment deaths | at 30 days | at 10 years | verdict |
|---|---|---|---|---|---|
| otherwise healthy, the assumed patient | 0.0005 | 0.8% | +0.0025 | +0.3507 | **ahead everywhere** |
| systemically ill by the time of treatment | 0.0133 | **19.3%** | **−0.1806** | +0.2255 | **behind all four comparators** |

Using the healthy band is a DERIVATION from the published stratification, which is Wes's own instruction, not a
discount on an average. The other band is carried so the assumption is a visible choice between two measured
numbers, and so a programme that works for one kind of dog cannot be reported as working.

For the systemically ill dog the cost is almost entirely the anaesthetics and not the drugs. Dropping the
radiation leaves one anaesthetic and takes treatment deaths to 1.3%, but the worst cell falls from 0.6671 to
0.3585, so there the two fields are a real trade rather than a free saving.

### A correction to this line's own audit: one-at-a-time removal called a class inert

`agents_that_are_not_load_bearing` tested each agent alone, and the bed field and the basin field each read as
INERT, because `surviving_fraction` takes the deepest kill within a treatment class rather than the sum. Removing
the class as a whole takes the worst cell from 0.6671 to **0.3585**. Individually redundant and jointly essential
is not inert, and a report saying inert invites dropping both. Every class is now removed as a unit as well, and
the function reports three lists: inert one at a time, inert as a whole class (empty), and redundant within a
class but jointly needed.

### The agent the result rests on was measured at six months

Freedom from metastasis at six months counts a dog whose metastasis arrives in month seven as metastasis-free, so
reading that share as founder-cell clearance credits a DELAY as a KILL. That is the oral line's defect in
different clothes, and it is recorded here before the number is leaned on rather than after. The endpoint's length
is therefore a CEILING on the durable depth, running opposite to the comparator choice, which is a FLOOR: searched
again, no cohort reports freedom from metastasis at six months on palliative radiation alone in canine appendicular
osteosarcoma, but amputation as sole treatment gave a median of 134 days in 162 dogs and those dogs died of
metastasis ([Barnard 2007](https://doi.org/10.2460/javma.230.12.1877) cites it as the comparator for its own
93-day palliative arm). An exponential through that median leaves about 39% alive at six months, and metastasis
precedes death, so the true comparator is below that and lower again after palliative radiation. So the direction
is settled even though the number is not: the derived depth is bounded below by the comparator and above by the
endpoint, and the sweep spans both.

### Whether the dog responds is a state of the dog, not a parameter of the drug

`closure.by_response_state` reports every programme in three readings instead of one: the mixture, the dog whose
tumour responds, and the dog whose tumour does not. The two states are weighted by each agent's own measured
response rate, so the mixture is exactly their average and splitting it adds nothing.

| programme | mixture | responds | does not respond |
|---|---|---|---|
| reported (operation, beam, immune) | 396 open, worst 0.6671 | 396 open, worst 0.7092 | 396 open, worst 0.6335 |
| MC.5 (drug-heavy) | 462 open, worst 0.3437 | **78 open**, worst 0.3533 | 462 open, worst 0.3000 |

Two things follow. The reported programme barely moves between the states, by design: its kill sits on the
operation, the beam and the innate arm, whose depths come from recurrence and from freedom from metastasis rather
than from a response rate. The drug-heavy programme moves from 462 open cells to 78 — and the mixture hid that,
because it hid it in the OPEN-CELL COUNT rather than in the worst cell, which is where anyone would look.

**That does not make the drug-heavy programme the answer for a responding dog**, because choosing it would require
knowing which state the dog is in, and Wes has ruled out gating anything on a test being run. A programme has to be
chosen without that knowledge, which is exactly why the one that holds up in the NON-responding dog is the one
reported.

### The dominant unknown, swept

The verdict rests on the innate arm, whose depth is derived against a comparator carried as a PRIOR of 2-15%: no
matched arm for metastasis-free survival on palliative radiation alone in canine appendicular osteosarcoma was
findable. That range moves the innate kill from 0.44 to 0.75 logs. Swept over the whole range
(`mortality.sweep_the_dominant_unknown`): the gate passes in **every draw**, with the worst cell between 0.611 and
0.740. So the net-survival result does not turn on where in that range the truth sits. Sourcing that comparator is
still owed, because it sets the worst cell and therefore the distance to closure.

Superseded headlines, none of which is current: "820 of 832 cells close" (MC.2, before the calibration); the MC.5
programme carrying lomustine, vinblastine and both kinase inhibitors (it fails the mortality gate against three of
the four comparators); "the binding cell reads 0.8012" (MC.5, computed with the operation credited twice).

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

**Structure the closing work has to respect.** *Superseded at MC.11 by `closure.the_structural_claim()`, which
computes it. The sentence below counted routes per class and explained the claim by escape alone; the computation
says escape is the smallest of its three parts.* Carrying a closure alone takes three things: arriving in every
compartment the disease occupies, closing every cell it arrives at with no route operating, and having no
whole-tumour route left that removes it. No class has all three, but they fail differently. Five classes reach all
seven compartments and close almost nothing at their ceiling (kinase inhibitors 56 of 868, vinblastine 58 of 899,
lomustine, the oral alkylator and the steroid none at all). Two classes close everything they reach and reach two
compartments of seven (electrochemotherapy, the virus). **Four classes have no whole-tumour route left against them
at all and still cannot carry a closure** -- which the old sentence's logic cannot account for. And three classes'
route column came out of the all-or-nothing wiring rather than their depth: the innate cells, the kinase inhibitors
and vinblastine.

*The superseded sentence, kept because it was reported:* "Every systemic drug class with trial evidence has at
least one whole-tumour route against it (kinase inhibitors five, vinblastine three, steroid three, lomustine two,
checkpoint antibody two), so no single class can carry a closure at any dose. The classes with no whole-tumour
route are the physical ones, which are limited by anatomy instead." 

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


### MC.2 (2026-12-31) -- the computed model, and the correction that a response is not a cleared site

Growth derived twice. Forward from the mitotic count through the length of mitosis: 0.0254/day at the diagnostic
threshold, doubling 27 days. Backward from survival in six cohorts. The first backward pass read every cohort as
regrowing from a surgical residual, which asked one tumour to cross seven logs in two months; each anchor now
declares whether the tumour was left in place, and the two derivations then agree inside a factor of 2.4. The one
anchor that still implies 0.283/day is kept and flagged, reading "this cohort did not die of regrowth from the
burden assumed for it".

Three harm faults, all found by running the gate rather than by reading it. Summing entries inside an organ put
the gut at 1.9, which is not a probability: entries now combine as a union. Three cohorts reading vinblastine
marrow suppression were being added, tripling one risk for a course whose own trial reports one severe event in
seventeen: entries sharing an agent, an organ and an `estimate_of` group now take the maximum. A symptomless
endoscopic ulcer in four of six healthy dogs on a steroid was spending the gut budget before any drug acted: the
budget counts serious kinds only. Two organs added with measured figures of their own, eye and nerve.

**The conjunction is not a ledger of log-cells.** A residual burden is only a prior here, and the outcomes
contradict it. Each compartment's burden is read off its own failure rate in ONE cohort of 49 high-grade dogs cut
out completely with no drug after: bed 0.203 founder cells from 9 of 49, node 0.131 from 6 of 49, body 1.204 from
14 of 20. A compartment is closed when exp(-N*S) clears the bar. That the bar means ten years is computed, not
asserted: one survivor reaches a lethal burden in 2.6 years.

**The calibration.** Tested against the cohort the founder counts were not built from, the model over-predicted
clearance by 44 points. Scale 0.179; a complete response is worth 0.36 logs, not 2. Closed cells 820 -> 433.

Two sites came off the unreachable list by searching their measurable proxy. All four reported canine spinal
tumours of this kind are extradural, and the dog with a primary low-grade one was clinically normal four years
after surgery with lomustine. The front of the eye sits behind a barrier that passes a small unbound molecule at
roughly its free fraction, measured in dogs with voriconazole, carried as a ceiling and not applied to antibodies.

A lapse caught by the test harness: the extradural and intradural rows were ALREADY separate, with a note saying
why, and this session added a duplicate instead of searching the record first. Removed, and the new count folded
into the row that existed.

### MC.3 (2026-12-31) -- the killing mechanism the escape ledger had no route against

The escape list was audited against the list of killing mechanisms rather than against the literature it was built
from. All five immune routes were about T cells or about an antibody's target; the innate arm had no route at
all. The same search produced the only agent here with a clearance readout: natural killer cells grown from the
dog and given with radiation, five of ten dogs free of metastasis at six months in osteosarcoma, worth 0.562 logs
against a swept comparator -- more than four times the whole calibrated drug catalogue.

The sweep: the body closed in 0.03% of 6,000 draws and no single input moved it, every correlation under 0.05.
The bed closed in 100% and the node in 96.6%. The failure is structural, not an information gap about any number.

### MC.4 (2026-12-31) -- a treatment failing with its target fully displayed

The sharper form of the same audit. Four routes added where the target is perfectly displayed and nothing kills
it: a shed copy of the receptor mopping the antibody up in the blood, the do-not-eat-me signal, complement
regulators turned up, activating ligands shed. Run in reverse, the audit found ten routes that defeat no treatment
class; seven are consumed elsewhere and **three are inert** and now sit in `failing()`. It also caught two
treatment classes with no route against them, which is how a class closes for free.

Two candidates for the two binding routes, both with their kill ASSUMED and therefore out of the catalogue: a
canine SIRP-alpha fusion against the do-not-eat-me route, and a pan-Bcl-2 blocker against raised survival
proteins, which halved growth of the canine mastocytoma line C2 at 0.74 micromolar with apoptosis confirmed and
on-target resistance when the proteins were forced back up.

### MC.5 (2026-12-31) -- the kinase depth is a blend over a stratum

Avapritinib in advanced systemic mastocytosis cleared the driver mutation in a third of patients, which is a
clearance readout. Its POTENCY does not transfer: it is selective for the human activation-loop lesion and canine
tumours carry a juxtamembrane duplication, a different conformation. What transfers is that an inhibitor matched
to the actual lesion clears the driver. The canine drugs are matched to the canine lesion, and their response
rates were measured in unselected dogs, only about a quarter of whose tumours carry it.

The stratified rate is not in the pivotal trial's abstract -- searched, not found -- so it is not written. What is
written is the identity that the blend equals the prevalence-weighted mix, which leaves one degree of freedom.
Sweeping it gives a verdict at each end and no new number anywhere:

| kind of dog | kinase depth, as a multiple of the blend | the binding cell at a blood-borne site | open cells |
|---|---|---|---|
| the blended reading, every dog alike | 1.00 | 0.8012 | 462 |
| carrying the lesion, most favourable split allowed | 2.69 | **0.8932** | 138 |
| not carrying it, at that same split | 0.40 | 0.7547 | 462 |

So the body misses closing by less than one point in the mutation-bearing dog at the best split the trial's own
total allows, and is comfortably open otherwise. Nothing here is a test: the measured prevalence, 50 of 191, is
the prior over which kind of dog is in front of you, and the verdict is given for both.

### MC.6 to MC.12 (2026-12-31) -- the gate, the dog's state, and three faults in this line's own checks

**MC.6** put treatment mortality in the same calculation as the tumour: net survival against standard care, four
published comparators each with its own median and cured share, six horizons, per-episode denominators, charges
paid when they fall, and a regression test that the gate rejects a programme built to fail. Four faults fell out of
it, each a reusable check. The operation was credited twice, every founder count being read off failures *after* a
complete excision, which had made radiation read inert although recurrence falls 9/49 to 3/45 when a bed is
irradiated -- so ask of any model at what point in the course each burden was measured. One anaesthetic was charged
for thirty-one. A whole-course death was compounded over its own cycles, 3.9% to 22.4%, which looked like a finding
and was a bug: an input running against the programme does not get questioned. And a cut dose bought organ
tolerance with no mortality relief, because only the organ budget read the probit.

**MC.7**: whether the dog responds is a *state*, not a parameter. The payoff was in the cell count (462 open to 78)
rather than the worst cell (0.3000 to 0.3533), which is the check worth handing to other lines.

**MC.8** added a treatment class the enumeration never had. **MC.9** generated the flow page by importing the
package. **MC.10** corrected which dog the line is about. **MC.11**: a route may weaken an agent instead of removing
it, and two facts stopped sharing one mark. **MC.12**: no route may be closed by an agent whose mechanism that
route itself disables.

### MC.13 to MC.15 (2026-12-31) -- see the superseded blocks above

Harm pricing, the five agents charged nothing, and arrest as a multiplier rather than a kill. Their findings stand;
their verdict figures do not.

### MC.16 (2026-12-31) -- the deciding range was nobody's measurement at either end

Ask whose measurement each bound is, not whether the range is sourced. The killer-cell comparator ran 0.02-0.15 and
argued its case in prose with an empty sources tuple, so any check iterating sources saw nothing behind the input
the line rests on. The one observed quantity is amputation as sole treatment (134-day median, 162 dogs, about 39%
alive at six months), so 0.39 is the only measured end. Widened to it, the cells' depth falls 0.5616 to 0.1330 logs
and the worst cell 0.6715 to 0.4122: the old ceiling flattered this input 2.6-fold. **The narrow range passed every
test in the suite.** Over the honest range the body is open at every value.

### MC.17 to MC.23 (2026-12-31) -- every dosing schedule cited, and all eight candidate classes searched

**MC.17** made every schedule cite the protocol it came from. **MC.18** worked the pathway below KIT: pSTAT5 is
confirmed in 9 of 9 canine tumours at every grade, but of six agents only two reach their canine IC50 at a clinical
dose, every synergy pair the paper reports contains an unreachable one, and the reach check inverts the paper's own
ordering. **MC.19** worked the deacetylase class and found the best-placed agent of the search -- AR-42 removes KIT
by blocking its transcription, so it has no binding site on the kinase to lose. The same entry corrected a worse
error of mine: I had read a truncated listing of the escape table, seen the KIT-named routes and left ten
unaccounted for. **Eighteen routes, not eight**, and the unexplained bucket must come out empty.

**MC.20**: the stratum check was answering a question nobody had asked it. `by_kit_stratum` has the right shape --
a missing target is a fact about the dog and must remove the agent everywhere -- but the reported programme holds
no kinase inhibitor, so it returned three identical rows while reading like a tested stratum, a 6.7-fold depth
swing moving not one cell of 957. Asked properly, with masitinib in: at the blended rate it closes nothing and
opens 58 routes; in a dog carrying the activating lesion it closes 288 cells and takes the blood-borne cell 0.7593
to 0.9101. Not reported as a closure, the margin being +0.0101 at the most favourable split the trial's own total
allows.

**MC.21**: a growth assay cannot license a kill, and eighteen cultured-cell concentrations had been registered at
the grade this line reserves for counts in dogs with this disease. Re-graded as transfers with both pulls named --
the assay figure is an upper bound on the IC50 while culture medium holds far less protein than plasma -- so
"either way" rather than a bound. **MC.22** recorded three corrections that run for the programme, verdict
unchanged. **MC.23** searched the last five classes and found a local radiation field over one vertebra credited at
spleen, liver, marrow, lung, heart, bone and blood, because `extradural_spinal_space` sat inside the seventeen-site
blood-borne compartment. Split into a `spinal_bed` compartment that borrows the blood-borne burden and keeps the
distant discount, so the split re-prices the agent and not the site. **The fix moved the open count 396 to 394,
which read as a gain and was a deterioration**: the innate cells carried a hand-written reach tuple, lost the site,
and two cells went from OPEN to NOT REACHABLE BY ANY AGENT, which is a harder position. The open count alone cannot
tell a closure from a collapse.

### MC.24 (2026-12-31) -- do any two agents state one measurement twice

Kills add, so a shared derivation would add a measurement to itself. **The check must run on the code path, not the
declared fields**: `_log_kill` branches on treatment class before reading any outcome fact, so auditing the three
fact fields reports four of six reported agents as carrying no provenance at all. Result clean. Both radiation
fields read one derivation (0.586 logs, from 3 of 45 irradiated beds against 7 of 30 on steroid alone) but they are
one class, the model takes one kill per class as the maximum, and here they share no compartment. A false positive
was caught before shipping: the first version grouped by code path and accused two antibodies that share a function
and read different trials. Verified to bite, not merely to return False. Recorded and not corrected: a depth derived
on a bed is applied at the node with no written comparison, understating radiation there.

### MC.25 and MC.26 (2026-12-31) -- see the current position above

The comparator-versus-growth contradiction with its three resolutions, and the finding that the disease owns no
death. Both are stated and neither is resolved; the model is unchanged in both cases.

### MC.27 (2026-12-31) -- two test-design repairs worth copying

My own MC.25 test asserted that the contradiction was **present**, so it would have failed the day anyone fixed
either side. A test that forbids progress is worse than none. Replaced by an assertion on the inputs, bounded from
above only, and verified to bite both ways: halving the growth bar gives 3.723 and fails, tripling it gives 0.621
and passes with the contradiction resolved. One-sided in the direction a tune moves, which a recomputed bound is
not. Second repair: selection over noisy estimates biases an extreme away from the middle, and whether that
flatters or penalises depends on whether the quantity is a harm or a benefit. Maximum over harms over-charges;
minimum over benefits under-credits; both are safe, and the unsafe shapes are maximum over a benefit and minimum
over a harm. Four selections here, all safe, now by design and keyed on each quantity's kind in a test.

### MC.28 (2026-12-31) -- the kinase inhibitor was charged on paper and free on the budget

Masitinib carried two harm rows, both graded reversible laboratory changes, so it cost the organ budget nothing
while reading as priced. Its own trial reports vomiting in 6 of 39 dogs in a note that no harm row read. Charged
whole as a **ceiling**, the grade not being reported, the gut axis moves 0.0654 to 0.2895 of 0.33. The verdict is
unchanged, immune and skin already failing. `harm.agents_charged_but_costing_the_budget_nothing()` now reports the
count and was verified to return this agent the moment the new row is removed.

### MC.29 and MC.30 (2026-12-31) -- the ten-year column, and a figure of mine that was noise

MC.29 is in the current position above. **MC.30** re-ran the quantile gap before parking and corrected a figure I
had passed to the other lines. It was stated to a tenth of a percentile off one seed: across three seeds at 2,000
draws and one run at 8,000, the gate's own position sits at the 92.6th, 92.9th, 94.1st and 93.6th percentile and
the difference runs 0.0237-0.0310, against a per-charge 0.2145 that does not move at all, being arithmetic rather
than sampled. The "3.3 points" I relayed also conflated percentile points with percentage points of dogs, two
quantities that happen to land near the same number here and of which only the second can matter to a gate. **What
survived the spread was the shape, not any value** -- direction, a positive difference, and the difference being
smaller than the shortfall it would have to cover -- and a test now asserts those three at three seeds and fails if
the seed moves nothing, since a seed that changes no output means the draws are unused.

### Still owed

Nothing below is part-done; the line is parked and these are named rather than started.

- **Resolve the MC.25 fork** -- the growth bar against occult metastasis against a mediator death. This is the
  line's largest open question and it gates every margin. All three resolutions are recorded with their evidence;
  the record cannot say which of the comparator's deaths are bulk deaths.
- **Wire a disease-owned death**, if the judgement in MC.26 is accepted: a row of kind `death` with its own
  denominator, charged when the programme leaves cells alive. The direction is against the programme.
- **A systemic agent for the blood-borne shortfall**: 0.417 logs, at a harm cost the immune and skin axes can no
  longer afford. This is the whole of what the line is short of.
- **A second independent derivation of the 5.6-fold response calibration.**
- **Whether low and high grade carry their own growth rates**, the single bar being read off a mixed cohort.
- **Per-dog or per-tumour sensitivity panels in the Japanese canine literature** rather than pooled potencies,
  which would turn a sweep into a cut on the dog.
- **Mark each programme element by kind on the face of the verdict** (one-off clearance, rate, arrest, procedure).
- **The extinction day, under the bar Wes set at 19:36**: the day the tumour reaches zero against each agent's
  documented dosing window, rather than a chance that no founder survives. The conclusion does not change -- the
  compartment is 0.417 logs short either way -- but the evidence form does.
- **A guard on this document's own prose**, which two sibling lines have and this one does not. The fault is not
  hypothetical here: before MC.30 this file's current-position block was fifteen entries stale and its dated record
  stopped at MC.5, so a fresh session reading the top of it would have been given the MC.14 answer and missed the
  MC.16 withdrawal entirely. The durable form is a function recomputing each live claim, a test finding each by a
  regex anchored on the sentence making it and failing both ways, and a forbidden list of superseded figures.
- ~~Net survival against standard care at every horizon~~ **DONE, MC.6.**
- ~~A harm figure and a scheduling constraint for the anti-KIT antibody~~ **DONE, MC.14.** Both were in the same
  paper as its kill.
- ~~The comparator behind the innate transfer~~ **DONE, MC.16**, and it moved the verdict: widened to the only
  measured end it cost a factor of 2.6.
- ~~The eight candidate classes marked "not yet searched"~~ **DONE, MC.18 to MC.23.** None remains.
- ~~The flow page generated from the code~~ **DONE, MC.9.** `tools/mast_cell_flow.py` imports the package and
  calls its own functions for every figure; `--check` reproduces `out/mast_cell_flow.html` byte for byte and a
  test runs it. Artifact: https://claude.ai/artifact/5m8VPsN45ULchMfVqMFmeE (republish that page, never a
  second one).

### Superseded "still owed" items, kept so they are not re-raised

The items below were on this list and are closed; do not re-raise them as gaps. Shared-measurement double counting
(MC.24, clean and tested to bite). The three local candidate classes (MC.23, excluded on a computed reach argument,
not for absent canine data). The per-charge versus joint quantile (audited; the gate is stricter than its own
convention by about 0.03 and the verdict is unchanged either way).
