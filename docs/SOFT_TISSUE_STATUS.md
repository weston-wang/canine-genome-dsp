# Soft tissue line: status

Branch `project/soft-tissue`. Started 2026-12-31 from `project/spleen`.

This file is an append-only dated record with the current answer kept at the top. The tables
between marker comments are computed: `PYTHONPATH=src python3 tools/soft_tissue_status.py` rewrites
them from the package and `tests/test_soft_tissue_enumeration.py` fails when they are stale.

## Current answer: read this first

> **BAR RESET BY WES, 2026-12-31 19:36. Read this before anything below it.** The test is no longer
> ten years alive. It is that **the disease is removed as a failure mode, permanently, with the dog
> surviving the treatment**. His reasoning: remove the disease as a failure mode and add anti-ageing
> work and 20+ years becomes possible, so the years the dog then lives belong to the anti-ageing side
> and not to this search. Three consequences here, and the first two are large.
>
> **1. HOLDING NOW EARNS NOTHING, so this line's headline count falls from 9 to 3.** The pair of
> readings below stops being a pair: the 9-of-12 holding count is worth nothing under the new bar and
> **the answer is 3 of 12 states clearing**. That is the honest figure and it is much worse than the
> one this file has been leading with. The six states that separate were separating for exactly this
> reason, and the record already said so in words; the bar has now made the distinction decide the
> verdict rather than qualify it.
>
> **2. THE ELEMENT I EXCLUDED TWICE TONIGHT NOW BUYS SIX OF THOSE NINE STATES, so the exclusion
> needs re-taking and it is not mine to re-take.** With the photodynamic element the clearing count
> goes from **3 of 12 to 9 of 12**. Both of my surviving reasons for leaving it out still hold -- it
> passes the toxicity budget by under a third of a percentage point, 0.327 against 0.330, dropping
> the in-budget share from 43 per cent to 33, and its severe-harm figure is the Jeffreys posterior
> of zero events in ten dogs. But what it buys has changed from two points of two-year survival to
> **tripling the number of states that clear at all**, and a trade weighed against the old bar
> cannot stand on the new one. It is one line of code either way.
>
> **2a. AND THE RE-TAKEN DECISION NOW HAS A COMPUTED ANSWER, under the project's own rule rather
> than a preference (added 19:42).** The whole question turns on how an UNMEASURED severe-harm rate is
> priced, and the standing instruction is explicit: never swept flat, derived from a measured
> full-dose rate where one exists, and otherwise **the drug class at its maximum tolerated dose,
> labelled a class assumption**. Priced all three defensible ways at the binding state:
>
> | basis for its severe wound rate | rate | worst organ | passes | inside budget |
> |---|---|---|---|---|
> | its own 0 of 10, Jeffreys (what the code uses) | 0.045 | 0.3272 | **yes** | 0.316 |
> | the comparable local method, 3 of 22 (the rule-15 bound) | 0.136 | 0.4035 | no | 0.096 |
> | **the class at its MTD, 1 of 6 (the standing rule)** | 0.167 | **0.4390** | **no** | 0.086 |
>
> **Two of the three reject it outright, and the only one that admits it is the one that reads zero
> observed events in ten dogs as near-safety** -- which is the reading the standing instruction
> warns against in those words. So the element stays out, and the recommendation is no longer a
> preference: it fails the gate under the project's own rule for an unmeasured rate. The judgement
> left is narrow and should be stated rather than hidden: a zero count is arguably a count, so
> whether the class anchor applies at all is the one thing a person has to decide, and the three
> readings above bracket it.
>
> **2b. WHAT THIS MAKES THE REAL OBSTACLE, which is the finding worth carrying.** Both agents that
> would take the clearing count from 3 of 12 to 9 of 12 are rejected by the SAME ORGAN, and neither
> is rejected for want of effect. The wound is spent 0.240 of its 0.33 budget by the operation and
> the bed reading before any adjuvant is considered, leaving 0.046 of headroom, and every local
> adjuvant in the catalogue costs more than that. **Under the new bar the thing standing between this
> line and nine of twelve is the wound's toxicity budget, not the catalogue.**
>
> **3. RETIRED AS SUPERSEDED: the ten-year area-between-curves item and the life table past age 15.**
> The bar does not ask how many years the dog gets, so neither is needed. The whole-class figure
> keeps its place and changes role: five-year survival at the hardest state going from 0.149 to 0.30
> to 0.35 if the whole class is closed is an argument about what the programme of lines is FOR, not a
> number any single line is scored against. The allowed-versus-barred distinction at
> `survival.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH` is unchanged, because the competing risk is still
> needed to avoid charging every cohort death to the tumour. What is dropped is any prize figure
> computed against a horizon. The toxicity budget and the treatment-death ledger STAY, because
> "with the dog surviving the treatment" is part of the bar.
>
> **WHY THIS LINE IS WELL PLACED FOR THE NEW BAR, stated once and not as comfort.** Its quantity was
> never a growth rate against a kill rate: it is the probability a compartment still holds live
> tumour after the programme, against a threshold taken from 0 recurrences in 49 dogs. That IS a
> clearing claim. The new bar does not require rebuilding the model here; it requires reading the
> clearing half of an answer this file already computes, and accepting a much lower number.

**As of 2026-12-31. Every earlier programme in this file is SUPERSEDED, and so are their figures.**
*(This line used to name its own position as an ordinal, the fifth, while the file holds 54 numbered
findings plus the two unnumbered sections above and below. A block that certifies its own currency by a count it does not
recompute drifts silently, and no test can fail on it; the count is gone rather than corrected, and a
test now checks that no self-description of position survives here.)* Two elements were found mispriced in opposite directions and the net-survival gate
then rejected a third, so the recommended programme has changed; and the headline is now a PAIR of
counts rather than one, because holding and clearing were scored separately for the first time.

**The programme.** The operation, or the whole muscle taken inside its fascia where no width of
margin is available, with the bed read during it; then full-course radiation, daily tablets, the
anthracycline, a vessel vaccine and killer cells. **No warming of the bed** (it changes no number in
any state and cost 0.044 on the organ that binds the budget) and **no checkpoint antibody** (the
net-survival gate rejected it on a measured fatal event, one grade 5 pneumonitis in 30 dogs, which
left the programme behind standard care at 30 days). Worst organ, skin and wound, **0.2977** of the 0.33
budget, read across all twelve states rather than at one; inside the budget in 43 per cent of the
swept space; 22 anaesthetic or sedation episodes;
treatment mortality 1.20 per cent, down from 2.64; ahead of standard care at every point of the
curve, by 0.015 at 30 days.

**What closes and what does not, on BOTH readings.** The local compartment closes in **9 of 12 states
on the holding reading and 3 of 12 on the clearing reading**. The six that separate are every state
entered after an earlier operation, at all three grades, and they separate because the only element
holding them below the threshold is the daily tablets, whose evidence is that failure came LATER and
not that it came less often: 0.031 holding against 0.039 clearing, on a threshold of 0.038. The three
that close on both are the cells where a width of margin is available and the operation alone carries
them. Spread closes at grades I and II and not at grade III. At the hardest state, grade III with the
mass in place and no room for a margin, local comes to 0.116 and spread to 0.101, so **neither
compartment closes there, and no combination in the search closes either one**.

**The gap this leaves, stated as what it is.** The catalogue is short of a local agent measured by a
reduced PROPORTION rather than a longer time, and not short of dose. The one it has, the
electric-pulse drug, takes the delay-dependent closures from six to none and cannot be paid for:
0.404 against the 0.33 budget beside the rest, 0.405 if it replaces the tablets (re-read at the scar
state on 2026-12-31; the earlier 0.407 and 0.406 were read at another state and are superseded).
**A THIRD READING DOES EXIST, and it is tabulated rather than recommended.** One local adjuvant in
the catalogue carries a proportion readout AND a wound charge small enough to fit: dye and light with
heat and a drug into the bed. Adding it takes the clearing closures from 3 of 12 to **9 of 12** and
the closures that rest on a delay from six to **none**. It is not recommended, and the reason is the
price: it passes the budget at 0.327 against 0.330, by under a third of a percentage point, and it
cuts the share of the swept space inside the budget from 43 per cent to 33. Its severe-harm rate has
ten dogs behind it. Wes's standing preference where margin trades against confidence is confidence,
so the programme above stands and this one sits beside it for him to overrule.

**AGE IS NOT A FACTOR IN THE SEARCH, and the line between the two uses of it is drawn in code at
`survival.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH`.** ALLOWED, because it is arithmetic on a measured
cohort: using age to work out which of that cohort's deaths were from something other than this
tumour, which is what the life table does and without which every death in the comparator series
would be charged to the tumour. BARRED: letting the resulting ceiling decide what is worth doing --
bounding a cure's value by how long the dog would otherwise live, ranking or deprioritising a state
because its dogs are old, or arguing that ten years from a dog of this presentation age exceeds a
natural lifespan. `what_a_cure_is_worth` computes a quantity of the barred kind and is kept for
reporting a CONSEQUENCE only; **the prize figures below may not be quoted as a reason to leave an
agent out or to work on one state before another.** Treatment mortality and the toxicity budget are
unaffected and still computed in the real animal, because the therapy cannot kill the patient.

**THE CEILING BELOW WAS CHALLENGED BY WES AND THE CHALLENGE POINTS THE OTHER WAY HERE.** He rejects a
population lifespan as the ceiling, because he believes these cancers are part of why dogs do not live
longer, so cancer deaths sit inside the figure and using it as the competing risk assumes the answer.
The life table here IS all-cause (Teng 2022), and `OTHER_CAUSE_MULTIPLIER` of 0.7 to 1.0 is the
correction for that overlap. Checked against sourced cause-of-death shares from the same
primary-care data, via PubMed: neoplasia is **33.0 per cent of deaths in Rottweilers, with a further
7.1 per cent mass-associated** (O'Neill 2017, PMID 29201384,
[doi](https://doi.org/10.1186/s40575-017-0051-7)) and **15.8 per cent of recorded-cause deaths in
Boxers** (O'Neill 2023, PMID 37259166, [doi](https://doi.org/10.1186/s40575-023-00129-w)).

**Two ceilings follow, and conflating them was the real error -- mine, and in the generous
direction.** Curing THIS tumour does not prevent the other cancers a dog can die of, so for scoring
competing risk must keep every other cancer in it: that is all-cause times about 0.985, and the
ceiling is **0.645 at two years and 0.149 at five**. The declared 0.7-to-1.0 range has a midpoint
near 0.85, which is almost exactly the Boxers' WHOLE-CLASS share, so the 0.688 and 0.205 quoted
below were already closer to a ceiling for closing the entire class of these diseases than for curing
this one. **So the ceiling was not contaminated against a cure; it was already crediting this
programme with preventing deaths it cannot prevent.** Stated plainly because the concern was
reasonable and the direction is the opposite of the one expected.

**And Wes's premise is now quantified rather than argued.** If the whole class were closed, five-year
survival at the hardest state goes from 0.149 to **0.301 at the Rottweiler neoplasia share and 0.348
counting mass-associated deaths** -- it roughly doubles. That is a large number and it supports the
premise. It is not what this one line's programme buys, and the record keeps the two apart.

**EVERYTHING FROM HERE TO THE END OF THIS BLOCK IS PHRASED IN TWO-YEAR AND FIVE-YEAR POINTS, AND THE
BAR NO LONGER ASKS THAT QUESTION (marked 2026-12-31 19:42).** The figures are correct as computed and
are kept because they are the evidence behind two decisions that were taken; none of them is a verdict
any more, and none may be quoted as a reason to include or exclude an agent. Read the bar-reset block
at the top first.

**WHAT A PERFECT CURE IS WORTH, which bounds every argument about an agent.** Priced before any
agent is adjudicated, by reading each state's survival with the cancer gone outright against its
survival under the programme. **The ceiling is 0.688 at two years and 0.205 at five, and it is the
SAME IN EVERY STATE**, because once the cancer is gone what remains is other-cause death and the
operation: the ceiling is the dog's age, not the tumour. Against that, the prize left to any further
treatment runs from **+0.082 at grade III with the mass in place and no width** down to **+0.011 at
grade II with room for a margin**, and the whole pot over standard care is at most +0.227 at two
years and +0.095 at five. Two consequences. The state with most to win is the hardest one, not the
middle one, which is the opposite of what a line graded by SPREAD finds, and the reason is that the
competing risk here is AGE rather than advanced disease. And **the four scar states at grades I and
II have under three points of two-year survival left to win**, which prices the decision below far
more tightly than a preference does.

**The shares and the counts are different kinds of statement, and they are never multiplied.**
Clearing is binary, so the two uncertainties decompose exactly: a parameter draw decides WHETHER A
WORLD CLOSES AT ALL, and the per-dog probability inside that world decides WHICH DOGS the operation
failed to cure. A third of the parameter space times a fifth of the dogs is not a fifteenth of
anything. Eight swept shares are reported here across THREE axes, tumour, toxicity and survival, and
a share on one axis is not the other half of a share on another: the 43 per cent inside the toxicity
budget and the closure shares are different gates. The twelve state counts are not a share at all;
they are discrete verdicts at the central parameter estimate, which is what was asked for in place of
odds, and inside a world that closes up to 3.8 per cent of dogs still hold tumour. Each share now
declares its axis in `closure.THE_SHARES_AND_THEIR_AXES` and a thirteenth guard fails when a new one
appears undeclared.

**AND THE MEASURED CURVE NOW BOUNDS IT, which the record could not say before.** Swept against the
41-dog curve the fit improves MONOTONICALLY as this bound falls: worst ratio 0.603 at 1.00, 0.641 at
the declared 0.90, 0.870 at 0.30. **So the declared range 0.90 to 1.00 is the worst-fitting end of
the whole plausible interval** -- which matters, because this is the bound that runs against the
comparator. It is still not changed, and now for a better reason than "no sourced replacement": the
fit NEVER CLOSES, even at 0.30, so a residual survives the whole sweep and something else in the
layer is also too harsh. Moving this one to fit would be tuning one parameter to absorb another's
error. The measurement bounds it and does not identify it.

**ONE CORRECTION TO THIS RECORD'S OWN WORDING, found by grading the bounds over the cells.** This
file has called `survival.DEATH_AFTER_SPREAD` the load-bearing bound, because it runs against the
comparator and neither end of it is anyone's measurement. Graded over all 31 verdict cells it flips
**none**, and not for want of trying: pinned to 0.50, far outside its declared range, the two-year
difference falls from +0.144 to +0.089 and the programme is still ahead at every point. The reason is
by construction -- `net_survival` draws both arms against the same stream of nuisance parameters, so a
parameter common to both cannot move a verdict that is a DIFFERENCE. **So it moves the LEVEL of both
curves a great deal and the VERDICT not at all.** Both statements are true of different things; the
record said the first and the gate consumes the second, and it now says which.

**The two numbers every verdict here turns on, on the face of the record.** The threshold for a
closed compartment is **0.038**, the 95th percentile of 0 recurrences in 49 dogs after a margin taken
on purpose. The toxicity limit is **0.33, one serious event in three per organ over the whole
course**, and there is **no second cap underneath it**: a load here is the raw probability of at
least one serious event, compared against 0.33 directly, not a measured rate divided by some rate at
which an organ counts as fully spent. A test asserts both, including that no load is divided by the
budget anywhere in the module. Taken route by site
no row is OPEN, and none is CLOSED at that state: every one of the 22 live rows has at least one
mechanism that leaves it above the threshold, and the same mechanism decides most of them, tumour
that has already travelled beyond the planned margin.

**Why the hardest state does not close, which is now a measured answer rather than a search that
came up empty.** The operative question was read as a width in centimetres, and it is not: a fascia,
a vessel sheath or an epineurium is a BARRIER, and taking an intact one is itself a margin, worth
about 2 cm of normal tissue against 3 to 5 cm for a joint capsule. That is measured, over 901
operations in the Japanese Orthopaedic Association's margin registry (Kawaguchi 2004, PMID 15021149,
[doi](https://doi.org/10.1097/00003086-200402000-00027), read through the Japanese-language reviews
from the same group). The same 901 operations say why the barrier does not rescue grade III: a
barrier is accepted in place of width only at LOW grade, a high-grade tumour needs more than 3 cm
when nothing effective preceded the operation, and 2 cm becomes permissible only when the
pre-operative treatment WORKS. Olimpo 2023 gives the mechanism, perforating vessels crossing the
fascia in high-grade and infiltrative tumours. So the grade III no-room cell is not open for want of
searching; it is shut by a property of the tissue. **Refined on 2026-12-31: that is not quite "no
agent changes it".** The registry's own wording is that more than 3 cm is required at high grade WHEN
NOTHING EFFECTIVE PRECEDED THE OPERATION, so an effective pre-operative treatment does change the
requirement. It was computed rather than argued: satisfying that condition takes the base at this
cell from 0.678 to 0.584 and the composed local figure from 0.384 to 0.312, against a threshold of
0.038. It cannot close the cell, and the ceiling is ANATOMY rather than the strength of the
neoadjuvant, because only about a third of tumours have a muscle compartment to take at all.

**The limb-sparing operation this turned up, and what it is worth.** Compartmental excision, taking
the whole muscle belly inside its own fascia with the limb kept, is in the catalogue as an
exists-today element: 16 dogs with the compartment taken and the limb kept, margins non-infiltrated
in the majority, median survival 1303 days against 487 where the margin was infiltrated, good to
excellent limb function in 14 of 16 (van Stee 2017, PMID 28911840,
[doi](https://doi.org/10.1016/j.tvjl.2017.07.002)); three more with one muscle belly taken whole,
margins free and the fascial plane intact on the slide in all three, full function inside a month
(Olimpo 2023, PMID 36670758, [doi](https://doi.org/10.3390/ani13020218)). **It does not add an
operation, it replaces one**, so the anaesthetic count is unchanged. At grades I and II with no room
for a width it takes local from 0.099 to 0.085. It does not close that state either, because only
about a quarter of tumours are eligible: one third of 143 human tumours could be taken this way and
the rest arose in the subcutis or had already crossed into the next compartment, and that third is a
CEILING for dogs, since more canine tumours of this group arise in the subcutis than in muscle.

**Found in the record, not in the literature.** Van Stee 2017 was ALREADY a source on this branch,
cited as evidence that a limb nerve can hold tumour. The paper's whole subject is the operation, and
the operation had never been read out of it. A source consulted for what it proves about a SITE and
never read for the INTERVENTION it reports is a new way to miss something, and it is cheaper to
check than a fresh search.

**The programme.** Of 192 combinations of the local adjuvants and the systemic agents, 108 pass the
whole-course toxicity budget and are not behind standard care at any point of the curve. The one
reported is the best of those against spread: an operation with the bed read during it, radiation
with the bed warmed during it, daily tablets, the anthracycline, a checkpoint antibody, a vessel
vaccine and killer cells. Worst organ 0.238 of a 0.33 budget, inside the budget in 58% of the swept
space, 22 anaesthetic or sedation episodes, 2.7% treatment mortality, ahead of standard care at
every point of the curve. The 22 episodes are one operation, EIGHTEEN radiation fractions and three
infusions: a canine radiation course is anaesthetised once per fraction and is charged that way, not
once for the course. Two alternatives are tabulated beside it: one halves the local figure to
0.050 and holds the budget in only 37% of the space, and one keeps 76% of the space and is the worst
of the three on local. **Heat and the electric-pulse drug cannot be stacked**: all 48 combinations
holding both fail the budget, so the gate, not a judgement, makes them exclusive.

**Which figures are calibration rather than evidence of closure.** No element takes its depth of
kill from a RESPONSE rate; every endpoint is a recurrence, a residual, a disease-free interval or a
survival figure, and the two local adjuvants whose endpoints could have been responses were checked
against their papers' own wording. But two agents against spread are OUTCOME-CALIBRATED, a single
measured arm against a stated baseline: the vessel vaccine and the killer cells. **They carry the
whole of the spread result and the local result does not depend on them at all.** Set them to no
effect and local moves from 0.070 to 0.071 while spread moves from 0.090 to 0.324 at grade III, and
at grade I it stops closing. So spread closing at grades I and II is a CALIBRATED result, not a
measured one.

**Where each agent's depth of kill was read, against where it is credited.** A blanket halving of
every element's credit at a distant site was run and is WITHDRAWN: where a kill is calibrated at the
WHOLE DOG against an arm whose failure mode IS distant disease, the discount is already inside the
calibration, and halving it again charges the same discount twice. Resolved one agent at a time
instead, four of the six need no discount and one does. The vessel vaccine reads out as one-year
survival, and in this group a dog dies of spread, so no cross-site step is taken. The killer cells
read out as freedom from metastasis, the site they are credited at. The macrophage activator and the
anthracycline likewise. The tablets carry a time ratio to LOCAL recurrence, which is why they carry
no effect on spread at all. **The checkpoint antibody is the mismatch**: a disease-free survival
hazard ratio counts a local recurrence and a distant deposit alike, so crediting the whole of it
against spread gave the distant compartment a benefit part of which was earned locally. It is now
discounted by the measured distant share of first failures at that grade, 0.64, 0.19 and 0.37 by
grade from two measured figures. That moved spread at grade III from 0.096 to 0.103, against the
programme.

**Two inputs were challenged because they ran in the programme's favour.** A bare literal gave the
oral alkylator up to a quarter less spread, with no source behind it: neither canine paper measures
a spread endpoint for that drug, one measures time to LOCAL recurrence and the other measures vessel
density and regulatory T cells, so it is now carried at no effect on spread. And its local ratio was
spanning the full proportional-hazard conversion of a TIME ratio; it now spans only the conservative
half, because a drug that delays failure buys less than a time ratio suggests over a long horizon.
Together those took local at the hardest state from 0.067 to 0.102. An input that only ever helps
has to be questioned exactly as hard as one that only ever hurts.

**What the answer rests on.** The ratio each systemic agent carries against spread, 45% of the
variance; then the spread rate at grade III, 39%; then how the elements add, 21%. Closure of the
local compartment DEPENDS on partial additivity.

What the measured figures already say about standard care, before any model:

- Where a wide margin can be taken and the first operation is planned, the local route is already
  nearly shut: 0 of 30 recurred after complete excision and 0 of 19 after a planned wide one.
- That is not the usual case. Three first operations in four are marginal, and then 7%, 34% and 75%
  recur by grade. Adding full-course radiation to an operation still leaves a fifth to a quarter
  progressing locally, at every grade alike.
- Spread is a grade III problem: lung nodules at presentation in 6%, 6% and 38% by grade, and no
  measured gain from the standard drug given after the operation.
- Most dogs with this disease die of something else (60% of deaths in first-opinion practice), so
  the horizon and competing mortality are part of the calculation, not a footnote.

**This line's verdict is a different quantity from the other lines'. The numbers must not be
compared.** The Lymph node, Spleen and Histiocyte lines answer "does the kill rate beat the growth
rate", because in those diseases the tumour is disseminated when it is found. This line answers
"what is the chance a compartment still holds live tumour once the programme has finished", because
here the bulk leaves with the operation and recurrence is what every series measures. A margin of
+0.149 per day on another line and a residual-tumour probability of 0.03 here are not better and
worse versions of one thing; they are answers to different questions. Nothing in this package
imports another line's module, and nothing in another line's record was used to set a number here.

No pull request exists for this branch, on purpose. The line branches stay independent of `main`
by a standing decision (pull requests 3, 4 and 5 were closed unmerged for that reason), so the
absence of one here is not an oversight.

---

## 2026-12-31. Scope, escape routes and site table

### Why this branch starts from the Spleen line, and what it does not take from it

The Spleen line is the nearest in shape: an operation comes first, the procedural risk is paid on
day zero, and the whole survival curve is scored rather than one late point. Its working rules,
its test patterns and its page pattern are taken. Its numbers are not, and cannot be by accident:
the older modules bind their disease constants at import, so this line lives in its own
subpackage, `src/canine_dsp/soft_tissue/`, which imports no module of another line. A test fails
if that changes.

One thing argues against a straight copy of the Spleen machinery and is worth stating. There the
closure quantity is a kill rate against a growth rate, because the disease is disseminated when
it is found. Here the bulk leaves with the operation and the question is whether what is left
gets sterilised, and the measured quantity in every series is recurrence. So this line's closure
quantity is the probability that a compartment still holds live tumour after the programme, in
the unit the literature measures, and its growth rate matters only for when a failure shows.

### The enumeration

<!-- enumeration:begin -->
Computed from the package: 21 routes, 26 sites, 546 route-by-site cells each written out, 118 sources, 119 figures.

#### Scope

- **What the line covers.** Tumours of the connective-tissue group arising in the skin, subcutis and underlying muscle or fascia of the trunk and limbs. This is the population the three-grade scheme was built for, and the population every group-level figure in evidence.py was measured in.
- **Can one ledger span it.** One ledger of ROUTES, yes: every tissue type in the group fails the same ways. One set of RATES, no. Rates are held per grade, two tissue types whose measured behaviour departs from the pooled rate are carried as their own departures, and evidence.consume() raises if a figure from one tissue type is used for the group without a declared transfer.
- **Grade is a stratum not a line.** A stratum. First, grade is not known before the first operation: biopsy grade matched the excision grade in 59% of dogs and underestimated it in 29%, so a separate line per grade would have to assign the dog by a test, which this project forbids. Second, the routes are identical in every grade and only the rates move.
- Figures behind that: recurrence after a marginal first operation 7%, 34%, 75% by grade (PMID 19429989, doi:10.1354/vp.08-VP-0277-M-FL); lung nodules at presentation 6%, 6%, 38% (PMID 33405989, doi:10.2460/javma.258.2.179); biopsy grade right in 59%, too low in 29% (PMID 22617002, doi:10.1111/j.1476-5829.2012.00333.x).

Tissue types carried as measured departures from the pooled rate:

- mucinous type: recurs in about four dogs in ten at a median of about four months, and spreads to node or lung in one in four, so the node row and the growth rate are its own (PMID 31248415, doi:10.1186/s12917-019-1956-z).
- vessel-wall type: recurs late and rarely spreads, and its behaviour is tied less to grade, so the horizon has to be long and the spread rows carry its own lower rate (PMID 22092634, doi:10.1111/j.1939-1676.2011.00822.x).
- Pooled at the grade rate: fibrous type, fat type, nerve-sheath type, limb or skin, undifferentiated type, smooth-muscle type of the skin. No type-specific rate that departs from the pooled figure was found for these, so they are scored at the grade rate. That is a pooling, stated as one, not a finding that they behave alike.

Presentations ruled out as different diseases (their own mark, OUT OF SCOPE):

| Presentation | Why it is a different disease | What excluding it leaves uncovered | Source |
|---|---|---|---|
| oral cavity | recurs in up to 57%, sits on bone, and its radiation harm is bone necrosis or fistula in 28% | a tumour of these tissue types in the mouth is not covered by any line | PMID 39478420, doi:10.1667/RADE-24-00079.1; PMID 30340654, doi:10.1016/j.tvjl.2018.09.005 |
| joint lining | has already spread in 22% at diagnosis and in 41% ultimately | not covered by any line | PMID 7698942 |
| abdominal viscera | has the opposite shape: local recurrence 5%, spread 40% | not covered by any line; the platform had filed one of its studies under this group | PMID 30666781, doi:10.1111/vco.12456 |
| retroperitoneum | three in four tumours here are the Spleen line's disease | the remaining quarter is not covered by any line | PMID 38382204 |
| bone-forming tumour outside the skeleton | median survival 26 days in its series, and it lands in the skeleton | not covered by any line | PMID 9507423 |
| nerve-sheath tumour of plexus, root or cranial nerve | recurs in 46% after amputation, two-year survival 22%, and reaches the canal or brainstem | not covered by any line; the in-scope limb tumour that grows toward a trunk IS covered, as a route | PMID 37727977, doi:10.1111/vco.12938 |
| skin and subcutis presentations of the Spleen and Histiocyte lines' diseases | they are owned by those lines and do not follow this group's grade scheme | none: covered elsewhere | none found |

#### Escape routes

| # | Route | Family | Evidence | What is known | Operates at | Source |
|---|---|---|---|---|---|---|
| 1 | cells left beyond the capsule at a cut-through or close margin | left at or near the primary site | measured in this group | after a marginal first operation 7%, 34% and 75% recur by grade; after a complete one, 0 of 30 | 11 sites | PMID 19429989, doi:10.1354/vp.08-VP-0277-M-FL; PMID 24724565, doi:10.1111/j.1532-950X.2014.12185.x; PMID 31044443, doi:10.1111/vsu.13225; PMID 42421602, doi:10.1111/vco.70088 |
| 2 | cells spread through wound, scar, tract and drain site by an unplanned operation | left at or near the primary site | measured in this group | tumour was found in 22% of scars at re-excision; first operations are rarely planned on a diagnosis | 8 sites | PMID 17302554, doi:10.2460/javma.230.4.548; PMID 24724565, doi:10.1111/j.1532-950X.2014.12185.x |
| 3 | deposits beyond any planned margin | left at or near the primary site | searched, thin | in-transit spread is one report; skin over the tumour is infiltrated in half; the margin shrinks a median 5 mm between the dog and the slide, so a clean report can overstate it | 10 sites | PMID 36584319, doi:10.5326/JAAHA-MS-7281; PMID 33423367, doi:10.1111/vco.12676; PMID 29064583, doi:10.1111/vsu.12731 |
| 4 | a wide margin cannot be taken without removing a limb or an organ | left at or near the primary site | measured in this group | low-grade tumours of the lower limb recur in 11% after marginal excision; higher grades have no such series | 9 sites | PMID 18986313, doi:10.1111/j.1532-950X.2008.00408.x; PMID 33386693, doi:10.1111/vco.12673; PMID 35420253, doi:10.1111/vco.12821 |
| 5 | poorly oxygenated or slowly cycling cells that survive fractionated radiation | left at or near the primary site | measured in this group | low oxygen is measured in these tumours; after operation and full-course radiation a fifth to a quarter still progress locally, at every grade alike; heat added to radiation lengthens control | 13 sites | PMID 10656391, doi:10.1016/s0360-3016(99)00362-4; PMID 39241800, doi:10.2460/javma.24.06.0363; PMID 16033838, doi:10.1158/1078-0432.CCR-05-0091; PMID 1607736, doi:10.3109/02656739209021786 |
| 6 | cells outside the volume a local treatment actually covers | left at or near the primary site | measured in this group | intensity-modulated planning was followed by less local progression than older planning | 13 sites | PMID 39241800, doi:10.2460/javma.24.06.0363; PMID 29064583, doi:10.1111/vsu.12731 |
| 7 | regrowth while local treatment is delayed or drawn out | left at or near the primary site | searched, evidence conflicts | a longer radiation course went with worse outcome in one series; starting radiation later than four weeks went with better outcome in another | 13 sites | PMID 32176583, doi:10.2460/javma.256.7.783; PMID 22931399, doi:10.1111/j.1748-5827.2011.01186.x |
| 8 | slow regrowth after the usual follow-up has ended | left at or near the primary site | measured in this group | recurrence keeps appearing for three years; after radiation the median time to it is about 700 days | 14 sites | PMID 22092634, doi:10.1111/j.1939-1676.2011.00822.x; PMID 36751015, doi:10.1111/avj.13232; PMID 10909459, doi:10.2460/javma.2000.217.205 |
| 9 | growth along a nerve toward plexus, root and canal | left at or near the primary site | searched, thin | with clean margins on the nerve survival was 2227 days against 487 with infiltrated ones; the tumour that starts in a plexus or root is a different disease and out of scope | 7 sites | PMID 28911840, doi:10.1016/j.tvjl.2017.07.002; PMID 32074518, doi:10.1292/jvms.19-0113; PMID 37727977, doi:10.1111/vco.12938 |
| 10 | micrometastasis already seeded at diagnosis | has left the primary site | measured in this group | lung nodules at presentation in 6%, 6% and 38% by grade | 6 sites | PMID 33405989, doi:10.2460/javma.258.2.179; PMID 30784158, doi:10.1111/vru.12723; PMID 9364229 |
| 11 | spread to the regional node and the lymphatics on the way | has left the primary site | searched, thin | more node involvement at grade III on imaging; one in four of the mucinous type spreads to node or lung | 2 sites | PMID 39681990, doi:10.1111/vru.13478; PMID 31248415, doi:10.1186/s12917-019-1956-z; PMID 26746803, doi:10.1016/j.trsl.2015.12.001; PMID 36584319, doi:10.5326/JAAHA-MS-7281 |
| 12 | spread seeded later by a local recurrence | has left the primary site | measured in this group | dogs whose tumour recurred went on to spread sooner | 7 sites | PMID 41375061, doi:10.3390/cancers17233860 |
| 13 | no measured gain from the standard anthracycline after operation | why a drug or the host fails to kill it | measured in this group | no survival gain from the anthracycline after operation in grade III, nor in high grade with radiation | 8 sites | PMID 16279389, doi:10.2460/javma.2005.227.1442; PMID 32176583, doi:10.2460/javma.256.7.783 |
| 14 | high vessel-growth signalling that feeds regrowth | why a drug or the host fails to kill it | measured in this group | high expression went with more recurrence and shorter survival in 100 tumours | 19 sites | PMID 37104411, doi:10.3390/vetsci10040256 |
| 15 | regulatory cells and checkpoint signalling hold the T cell off | why a drug or the host fails to kill it | measured in this group | regulatory cells went with a shorter disease-free time; an infiltrated but suppressed tumour recurred sooner; checkpoint transcripts rise with grade; the picture differs by tissue type | 19 sites | PMID 41375061, doi:10.3390/cancers17233860; PMID 42713725, doi:10.1111/vco.70111; PMID 37680007, doi:10.1111/vco.12934; PMID 39651618, doi:10.1177/03009858241300556; PMID 37014656, doi:10.1158/1078-0432.CCR-23-0006 |
| 16 | the tumour peptide is not shown on class I for a T cell to see | why a drug or the host fails to kill it | searched, thin | read in the dog but not in this tumour: the class I ligandome of a canine tumour line was sequenced and the tumour-restricted candidates it presented were also expressed in kidney, brain and marrow, and the breed carrying much of this tumour's risk has a RESTRICTED class Ia repertoire, so fewer peptides can be shown at all. Carried as a susceptibility to the route, not as a measured loss in this tumour. It does NOT defeat the killer-cell arm: a cell that stops showing class I is what that arm is built to kill | 19 sites | PMID 30854786, doi:10.1111/vco.12475; PMID 30239163, doi:10.1111/tan.13398 |
| 17 | the natural killer cell's activating ligand is shed as a decoy | why a drug or the host fails to kill it | searched, thin | measured in the dog in ANOTHER tumour, one that another line here owns: the activating ligands MIC-A and MIC-B were on the tumour cells of 26 and 74 per cent of 27 dogs, and the SOLUBLE forms, which block the synapse between the killer cell and the tumour, were raised in the blood of those dogs. Indirect for this group, and labelled so; the enzymes that shed the ligand are not peculiar to that tumour, so there is no reason to carry it as lower here | 19 sites | PMID 37672843, doi:10.1016/j.vetimm.2023.110647 |
| 18 | the macrophages present are switched to the tumour's side | why a drug or the host fails to kill it | measured in this group | measured IN this group: across 85 tumours the scavenger-receptor-positive macrophage score differed by tissue type, lowest in the vessel-wall type and highest in the fibrous, mucinous and smooth-muscle types, and total macrophages rose with grade. The same skew is measured in two other tumours of this kind in dogs. Held as a MEASURED route with its sign stated: in the bone tumour a HIGH score went with LONGER survival, so the label does not carry a fixed direction and this route is read as the macrophage arm being blunted, not as the tumour being worse | 19 sites | PMID 41520222, doi:10.1177/03009858251409221; PMID 37341055, doi:10.1177/03009858231179947; PMID 41474225, doi:10.1111/vco.70039 |
| 19 | no one growth signal is shared across the tissue types | why a drug or the host fails to kill it | measured in this group | different signals are reported in different series and types, and none in all, so an agent aimed at one of them cannot carry a closure that must hold across the group | 19 sites | PMID 41375061, doi:10.3390/cancers17233860; PMID 38936907, doi:10.21873/invivo.13620; PMID 36508875, doi:10.1016/j.neo.2022.100858 |
| 20 | cells living without oxidative metabolism, out of reach of the blood supply | why a drug or the host fails to kill it | searched, thin | oxidative metabolism is strongly lowered in the fibrous type and low oxygen is measured in the group; no agent that exploits it has a measured effect in the dog | 19 sites | PMID 36508875, doi:10.1016/j.neo.2022.100858; PMID 10656391, doi:10.1016/s0360-3016(99)00362-4 |
| 21 | grade read too low before the operation, so the plan is too small | the plan was made on the wrong facts | measured in this group | the biopsy matched the final grade in 59% and read it too low in 29% | 12 sites | PMID 22617002, doi:10.1111/j.1476-5829.2012.00333.x; PMID 43032204, doi:10.3389/fvets.2026.1948200 |

Ways a dog dies that are not a surviving tumour cell, each charged with its own denominator:

- anaesthetic death, per episode: 1 in 1849 in a healthy dog, 1 in 75 in a sick one; a fractionated course is that many episodes (PMID 18466167, doi:10.1111/j.1467-2995.2008.00397.x).
- operative complication: major complication in 5 of 39 large tumours; one in four in the ischiatic region (PMID 36751015, doi:10.1111/avj.13232).
- late radiation injury: includes a second tumour in the treated field and dead bone under it (PMID 10909459, doi:10.2460/javma.2000.217.205).
- drug toxicity over the whole course: charged per organ against one budget for the entire programme (PMID 18976288, doi:10.1111/j.1939-1676.2008.0179.x).
- dying of something else first: 60% of deaths in first-opinion dogs were unrelated to the tumour; median age is about ten (PMID 19814769, doi:10.1111/j.1748-5827.2009.00809.x).
- removal of a limb or an organ: the eye is never removed (standing rule); a limb is reported both ways (PMID 37727977, doi:10.1111/vco.12938).

#### Site table

| # | Site | Kind | Occupancy | Routes operating | Note | Source |
|---|---|---|---|---|---|---|
| 1 | trunk or upper limb, above the deep fascia | where the tumour sits | OCCUPIED | 15 | a wide margin and one fascial plane are anatomically available | PMID 9364229; PMID 43013973, doi:10.2460/javma.26.07.0608; PMID 31044443, doi:10.1111/vsu.13225 |
| 2 | trunk or upper limb, in or under muscle, or fixed to the body wall | where the tumour sits | OCCUPIED | 17 | depth and fixation shorten disease-free time; no group series gives a rate by depth | PMID 24048324, doi:10.1177/0300985813503565; PMID 19814769, doi:10.1111/j.1748-5827.2009.00809.x |
| 3 | limb at or below the elbow or stifle | where the tumour sits | OCCUPIED | 17 | no tissue for a wide margin; more than half of tumours are on a limb | PMID 18986313, doi:10.1111/j.1532-950X.2008.00408.x; PMID 33386693, doi:10.1111/vco.12673; PMID 43013973, doi:10.2460/javma.26.07.0608 |
| 4 | perineum and ischiatic region | where the tumour sits | OCCUPIED | 17 | margin limited by anus, urethra and sciatic nerve | PMID 35420253, doi:10.1111/vco.12821 |
| 5 | skin and subcutis of head and neck, including beside the eye | where the tumour sits | SEARCHED, THIN | 17 | no group series by head and neck site was found; beside the eye the organ may not be removed to gain a margin (standing rule), so this row must close by therapy | https://search.bvsalud.org/gim/resource/pt/wpr-65257 |
| 6 | scar, wound bed, tract and drain site of an earlier operation | what an operation leaves behind | OCCUPIED | 16 | the commonest state at referral: three in four first operations are marginal | PMID 17302554, doi:10.2460/javma.230.4.548; PMID 19429989, doi:10.1354/vp.08-VP-0277-M-FL; PMID 24724565, doi:10.1111/j.1532-950X.2014.12185.x |
| 7 | skin over the tumour | what an operation leaves behind | OCCUPIED | 14 |  | PMID 33423367, doi:10.1111/vco.12676 |
| 8 | subcutaneous lymphatics between the tumour and its node | regional spread | SEARCHED, THIN | 14 | one report, described by its authors as the first in the dog | PMID 36584319, doi:10.5326/JAAHA-MS-7281 |
| 9 | along a limb nerve, peripheral to the plexus | reached by growing into it | SEARCHED, THIN | 15 | reached by growth along the nerve, not by blood. A margin around the nerve inside the limb is anatomically available, at the cost of the nerve | PMID 28911840, doi:10.1016/j.tvjl.2017.07.002; PMID 32074518, doi:10.1292/jvms.19-0113 |
| 10 | plexus, nerve root and spinal canal reached by that growth | reached by growing into it | SEARCHED, THIN | 15 | SPLIT OUT of the limb-nerve row on 2026-12-31. The two were one label and they are two different access arguments: inside the limb the barrier is GEOMETRIC, and an operation or a radiation field can be put around the nerve; at the root and inside the canal the barrier is the body's own, the blood-nerve and blood-spinal-cord barrier, which a blood-delivered agent does not cross, and removing the limb does not remove the root. In 30 dogs with a nerve-sheath tumour of the plexus or root, taking the limb alone left the root behind and the operation had to be extended into the canal | PMID 37727977, doi:10.1111/vco.12938; PMID 28911840, doi:10.1016/j.tvjl.2017.07.002 |
| 11 | chest or abdomen, through the body wall | reached by growing into it | SEARCHED, THIN | 14 | one case; no body-wall resection series for this group was found in this pass | PMID 32074518, doi:10.1292/jvms.19-0113 |
| 12 | bone beneath the tumour, by direct invasion | reached by growing into it | NOT SHOWN OCCUPIED | 13 | no series read reports invasion of bone by a tumour of the group; bone injury here is a harm of radiation, charged in the toxicity ledger | none found |
| 13 | regional lymph node | regional spread | OCCUPIED | 15 | more often at grade III and in the mucinous type; no pooled rate for the group was found, so the group rate is a prior | PMID 39681990, doi:10.1111/vru.13478; PMID 31248415, doi:10.1186/s12917-019-1956-z; PMID 26746803, doi:10.1016/j.trsl.2015.12.001 |
| 14 | lung | distant spread | OCCUPIED | 12 |  | PMID 33405989, doi:10.2460/javma.258.2.179; PMID 30784158, doi:10.1111/vru.12723 |
| 15 | skin and subcutis elsewhere | distant spread | SEARCHED, THIN | 11 | widespread deposits in single reports | PMID 23782718 |
| 16 | liver, spleen and kidney, as landing sites | distant spread | SEARCHED, THIN | 11 | widespread deposits in single reports | PMID 23782718 |
| 17 | skeleton, as a landing site | distant spread | NOT SHOWN OCCUPIED | 11 | the only skeletal deposit found belongs to an entity that is out of scope | https://scholarworks.gnu.ac.kr/item/37a0906b-3a95-4047-8ebe-3fff798f1804 |
| 18 | brain and cerebrospinal fluid | distant spread | NOT SHOWN OCCUPIED | 11 | not a named category among 177 secondary brain tumours at necropsy | PMID 18289306, doi:10.1111/j.1939-1676.2007.0002.x |
| 19 | eye | distant spread | NOT SHOWN OCCUPIED | 11 | no report found; the standing rule that the eye is never removed applies to the head and neck row, where a tumour can sit beside it | none found |
| 20 | mouth | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 30340654, doi:10.1016/j.tvjl.2018.09.005; PMID 39478420, doi:10.1667/RADE-24-00079.1 |
| 21 | joint | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 7698942 |
| 22 | abdominal organ as the primary site | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 30666781, doi:10.1111/vco.12456; PMID 41139476, doi:10.1111/avj.70035 |
| 23 | retroperitoneum | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 38382204 |
| 24 | bone-forming tumour outside the skeleton | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 9507423; https://scholarworks.gnu.ac.kr/item/37a0906b-3a95-4047-8ebe-3fff798f1804 |
| 25 | plexus, nerve root or cranial nerve as the primary site | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 37727977, doi:10.1111/vco.12938; PMID 39315668, doi:10.1111/vsu.14166; PMID 28758278, doi:10.1111/vru.12535; PMID 27279132, doi:10.1111/jvim.13970 |
| 26 | skin presentations of the Spleen and Histiocyte lines' diseases | a presentation that is a different disease | OUT OF SCOPE | 0 |  | none found |

Row count by occupancy, checked to cover every row exactly once: occupied 8, searched, thin 7, not shown occupied 4, out of scope 7, not applicable 0; total 26.

#### Route-by-site grid

Y: the mechanism operates there. A dot: it does not. x: the site is a different disease. Columns are the sites in the order of the table above.

```
route                              12345678901234567890123456
margin_residual                    YYYYYYY.YYYY.......xxxxxxx
surgical_field_seeding             YYYYYYY...Y........xxxxxxx
skip_and_in_transit                YYYYYYYYYY.........xxxxxxx
no_room_for_a_margin               .YYYYY..YYYY.......xxxxxxx
radioresistant_survivors           YYYYYYYYYYYYY......xxxxxxx
geographic_miss                    YYYYYYYYYYYYY......xxxxxxx
regrowth_during_delay              YYYYYYYYYYYYY......xxxxxxx
late_regrowth                      YYYYYYYYYYYYYY.....xxxxxxx
nerve_tracking                     .YYYYY..YY.........xxxxxxx
blood_borne_before_treatment       .............YYYYYYxxxxxxx
lymphatic_spread                   .......Y....Y......xxxxxxx
seeded_from_recurrence             ............YYYYYYYxxxxxxx
anthracycline_insensitivity        .......Y....YYYYYYYxxxxxxx
angiogenic_drive                   YYYYYYYYYYYYYYYYYYYxxxxxxx
t_cell_suppression                 YYYYYYYYYYYYYYYYYYYxxxxxxx
antigen_presentation_loss          YYYYYYYYYYYYYYYYYYYxxxxxxx
activating_ligand_shedding         YYYYYYYYYYYYYYYYYYYxxxxxxx
macrophage_polarisation            YYYYYYYYYYYYYYYYYYYxxxxxxx
growth_signal_heterogeneity        YYYYYYYYYYYYYYYYYYYxxxxxxx
low_oxygen_metabolism              YYYYYYYYYYYYYYYYYYYxxxxxxx
grade_underestimated               YYYYY.......YYYYYYYxxxxxxx
```

#### Languages searched

- English: PubMed, about 95 records read.
- Japanese: web search in Japanese plus J-STAGE and university repositories; four usable sources (a limb radiation series in a Japanese-language journal, a light-and-heat adjuvant, a dye-and-light adjuvant in another tumour, an eye-harm series for head radiation).
- Korean: web search in Korean plus KoreaScience; node imaging by grade, a biopsy that read the grade too low, a skin nerve-sheath series, two cases of out-of-scope entities.
- Chinese: web search in Chinese; one case report with no rates, otherwise owner leaflets.
- German: dissertation repositories; no canine series for this group.
- French: one fluorescence-guided surgery study; thesis repositories refused automated access.
- Portuguese: one review thesis with no new primary data; the controlled electro-chemotherapy study was reached through PubMed.
- Italian: the Italian groups publish in English and were reached through PubMed.
<!-- enumeration:end -->

### Two defects found in the platform's row for this group

Recorded here because the platform is the breadth layer other threads read.

1. Its radiation arm for this group cites PMID 19429989. That paper is the pathology series on
   grade and marginal excision. It contains no radiation data. The pointer is wrong; whatever
   number the arm carries did not come from it.
2. It files PMID 41139476 under this group. That study is of stromal tumours of the spleen, which
   behave the opposite way (local recurrence 5%, spread 40%) and are out of scope here.

Neither was imported. Nothing numeric was taken from the platform; its entry was read for
orientation only.

### What is not yet known, stated rather than left blank

- No pooled rate of node involvement for the group was found. The node row is occupied, its rate
  is a prior.
- No series reports the group by head and neck site, or by depth, or by invasion of the body
  wall. Those rows exist and are marked thin.
- There is no randomised or controlled study of radiation after operation in the dog. Its effect
  size is derived between two measured baselines and is the first candidate for the dominant
  unknown.
- Complete-excision data at grade III are nearly absent (one dog in the prospective wide-margin
  series), so "a complete margin closes the local route" is measured for grades I and II and
  carried to grade III as a transfer whose direction is stated in the code.

---

## 2026-12-31. The branch now carries no other line's disease analysis

Branching from `project/spleen` brought the shared machinery and also that line's entire disease
analysis, and the chain beneath it brought the Histiocyte line's. The package boundary was already
proved by a test (nothing here imports another line's module), but the branch *contents* are a
separate claim, so they have been cleared. What was removed, and where each thing still lives:

| Removed from this branch | What it was | Where it lives |
|---|---|---|
| `src/canine_dsp/hsa_*.py` (45 modules), `tests/test_hsa_*.py` (45 tests) | the Spleen line's disease model, audits and ledgers | `project/spleen` |
| `docs/SPLEEN_STATUS.md`, `docs/SPLEEN_DURABLE_RESPONSE.md` | the Spleen line's settled-results record and report | `project/spleen` |
| `docs/platform_view/` | the Spleen line's dossier from the 22-cancer platform | `platform/spleen` |
| `tools/spleen_flow_page.py`, `tools/spleen_flow/`, `tests/test_spleen_flow_page.py` | the Spleen line's generated page | `project/spleen` |
| `src/canine_dsp/endurance_answer_cli.py` and its test | the Spleen line's durable-response demo | `project/spleen` |
| `histiocytic_origin.py`, `histiocytic_cli.py`, `mapk_resistance.py`, `mapk_scenarios.py`, `mapk_cli.py`, `antigen_convergence*.py`, `mutational_supply*.py`, `pharmacology*.py`, `single_patient*.py` and their tests | the Histiocyte line's driver hypothesis, resistance model, potency bridge and single-patient framing | `project/histiocyte` |
| one row of `data/sources.csv` | a cell-line dataset of the Histiocyte line's disease | `project/histiocyte` |

`src/canine_dsp/cli.py` and `README.md` were reset to their `main` versions, because both were
written around those modules. Nothing was deleted from any other branch, and nothing here was
edited to make the removal fit.

**Only machinery was kept**, and it is of two kinds. The base engine that is on `main` (signal and
spectral analysis, the melanoma and bone-tumour benchmarks, the control and policy work) is
untouched. Four species-level utilities added by the chain are kept because they are about the dog
and not about any disease: `alphafold.py`, `alphafold_cli.py`, `dla_binding.py` (canine MHC binding
through a public predictor) and `uniprot.py`, with their tests. The Spleen line's working rules,
test patterns and page pattern were carried as *patterns* and rewritten here; no file of its was
kept to carry them. After the removal the suite is 107 passed (the two base-engine tests that need
a deep-learning library are not installed in this container and were not run).

So a reader of this branch sees one disease analysed: this one.

---

## 2026-12-31. The closing work: the programme, the gates and the one open compartment

Everything in this section is computed by `canine_dsp.soft_tissue.report.blocks()` and rewritten by
`tools/soft_tissue_status.py`. Nothing in it is typed.

<!-- answer:begin -->
#### The quantity, and the threshold

Closure means the probability that a compartment still holds live tumour after the programme is at or below **0.038**. the measured closed case is 0 of 49 dogs after an operation that took a margin on purpose (0/30 complete, 0/19 planned wide). Its Jeffreys posterior puts 95% of the mass below 0.038, so 0.038 is the tightest figure the evidence can call closed. Anything stricter would call the measured closed case open.

#### What the recommended programme is

**a planned wide excision with the bed read during the operation, or the whole muscle taken inside its fascia where no width is available, then full-course radiation, daily tablets, the anthracycline, a vessel vaccine and killer cells.** best against spread of the 108 combinations that pass both gates, at a worst organ load that stays inside the budget in most of the swept space, 22 anaesthetic or sedation episodes (one operation, eighteen radiation fractions, three infusions) and under three per cent treatment mortality. The compartmental operation is not an addition: it REPLACES the planned wide excision in the one state where a width is not available, so there is still one operation. It does NOT close the local compartment where the mass is in place and no width can be taken, and neither does anything else in the search.

| Element | Tier | What it is for | What is known |
|---|---|---|---|
| an operation planned on a diagnosis, with a wide margin | exists today | the local compartment | 30 mm of lateral margin and one fascial plane: 0 of 19 recurred at two years, and 0 of 30 after a complete excision; the narrowest margin on the slide was still under 1 mm in 7 of 19 |
| taking the whole muscle belly inside its own fascia, with the limb kept | exists today | the local compartment | 16 dogs had the compartment taken with the LIMB KEPT: margins non-infiltrated in the majority, median survival 1303 days, 2227 with a clean margin against 487 without, and good to excellent limb function in 14 of 16. Three more had one muscle belly taken whole with both tendons: margins free and the fascial plane intact on the slide in all three, full function inside a month. The mechanism is Kawaguchi's, measured over 901 human operations: a fascia, a vessel sheath or an epineurium is a THIN BARRIER worth about 2 cm of normal tissue, and a joint capsule or cartilage a THICK one worth 3 to 5 cm, so taking an intact barrier IS taking a margin |
| reading the wound bed during the operation and taking more | exists today | the local compartment | residual was classified in 14 of 15 dogs; of the 10 with no signal none recurred beyond a year, and of the 5 with a signal 4 had tumour confirmed in the bed |
| full-course radiation after the operation | exists today | the local compartment | pooled over six series, 90 of 429 dogs still progressed locally; grade makes almost no difference to that figure (26.7%, 20.7%, 27.3% across 272 dogs at nine centres) |
| a low dose of an oral alkylator every day with an anti-inflammatory | exists today | the local compartment, cells seeded through the blood | time to local recurrence was prolonged against 55 matched controls, every one of whom recurred (p < .0001); at 28 days it measurably lowered regulatory T cells and the density of tumour vessels in 11 dogs of this group |
| the standard anthracycline after the operation | exists today | cells seeded through the blood | NO measured gain in this group: not in 39 grade III dogs, not in 16 of 41 high-grade dogs given it with radiation, and a review of advanced disease calls the benefit minimal |
| a vaccine against a protein on the tumour's own blood vessels | near-future | cells seeded through the blood | in 23 dogs with another tumour it raised one-year survival from 14% to 44% beside the anthracycline, with no systemic toxicity; its target is the vessel rather than the tumour type, and high vessel-growth signalling is measured in this group and goes with recurrence |
| the dog's own or a donor's killer cells, given after focal radiation | near-future | cells seeded through the blood | 5 of 10 dogs with another tumour were free of metastasis at six months after focal radiation with cells into the tumour, against the roughly nine in ten that fail in that disease; a donor product has been infused safely in dogs after lymphodepletion |

#### Both compartments, in every state

| State | Local | Mark | Held in | Spread | Mark | Held in |
|---|---|---|---|---|---|---|
| grade I, mass in place, room for a margin | 0.001 | CLOSED | 99.9% | 0.029 | CLOSED | 65.9% |
| grade I, mass in place, no room for a margin | 0.095 | PARTIALLY CLOSED | 7.8% | 0.028 | CLOSED | 65.8% |
| grade I, scar after an earlier operation, room for a margin | 0.030 | CLOSED | 63.4% | 0.029 | CLOSED | 65.6% |
| grade I, scar after an earlier operation, no room for a margin | 0.030 | CLOSED | 63.4% | 0.029 | CLOSED | 65.6% |
| grade II, mass in place, room for a margin | 0.001 | CLOSED | 99.9% | 0.017 | CLOSED | 85.5% |
| grade II, mass in place, no room for a margin | 0.095 | PARTIALLY CLOSED | 7.8% | 0.016 | CLOSED | 85.4% |
| grade II, scar after an earlier operation, room for a margin | 0.030 | CLOSED | 63.4% | 0.016 | CLOSED | 85.5% |
| grade II, scar after an earlier operation, no room for a margin | 0.030 | CLOSED | 63.4% | 0.016 | CLOSED | 85.5% |
| grade III, mass in place, room for a margin | 0.002 | CLOSED | 99.9% | 0.104 | PARTIALLY CLOSED | 6.7% |
| grade III, mass in place, no room for a margin | 0.115 | PARTIALLY CLOSED | 4.5% | 0.104 | PARTIALLY CLOSED | 6.6% |
| grade III, scar after an earlier operation, room for a margin | 0.032 | CLOSED | 60.0% | 0.104 | PARTIALLY CLOSED | 6.5% |
| grade III, scar after an earlier operation, no room for a margin | 0.032 | CLOSED | 60.0% | 0.104 | PARTIALLY CLOSED | 6.5% |

The last column of each pair is the share of the swept space in which that verdict holds. It is a statement about the inputs, not about a dog, and it is never the verdict.

#### The conjunction at the state that decides the answer

At **grade III, mass in place, no room for a margin**, over 546 route-by-site cells: 220 partially closed, 46 not shown occupied, 133 not applicable, 147 out of scope.

Row marks, each site exactly once: 15 partially closed, 4 not shown occupied, 7 out of scope.

At the other end, **grade I, mass in place, room for a margin**: 124 closed, 96 partially closed, 46 not shown occupied, 133 not applicable, 147 out of scope; by row, 15 partially closed, 4 not shown occupied, 7 out of scope.

Toxicity gate: the worst organ is **skin and wound** at 0.300 against a budget of 0.33, so the programme **passes**. It costs 22 anaesthetic or sedation episodes and its own treatment mortality is 1.2%.

Net survival against standard care, point by point (the share is where the programme is ahead):

| Day | Programme | Standard care | Difference | Ahead in |
|---|---|---|---|---|
| 30 | 0.970 | 0.957 | +0.013 | 93.3% |
| 90 | 0.938 | 0.897 | +0.039 | 95.6% |
| 180 | 0.887 | 0.814 | +0.072 | 96.4% |
| 365 | 0.784 | 0.666 | +0.116 | 97.3% |
| 730 | 0.605 | 0.459 | +0.145 | 98.5% |
| 1095 | 0.434 | 0.307 | +0.127 | 98.8% |
| 1825 | 0.166 | 0.109 | +0.057 | 98.9% |

Behind standard care at: no point of the curve.

#### The one thing that does not close

**cells already seeded through the blood when the tumour is found, at grade III.** It starts at 7 of 17 dogs, 41% and the programme takes it to 0.103, against a threshold of 0.038; it is closed in 6.5% of the swept space. no agent with a measured or derivable effect on microscopic spread of THIS disease in dogs takes four dogs in ten down past four in a hundred. The anthracycline is measured at no gain twice in this group; the human meta-analysis that does show a gain is contradicted by those canine measurements and cannot overrule them; and the three agents that do move the figure are all transfers from another tumour.

the route aimed at the lung, an inhaled cytokine, produced responses in visible lung deposits and was then randomised in dogs in exactly this adjuvant setting against a validated control: disease-free and overall survival came out statistically INFERIOR and the trial was halted for futility. That is a measurement against the axis, not an absence of one.

The answer rests most on **the ratio each agent against spread carries** (55.0% of the variance). how the elements add: 10.0%; the spread rate at this grade: 38.5%; the ratio each agent against spread carries: 55.0%.

Classes searched and left out, each for a stated scientific reason and none of them for lacking canine data:

- **inhaled cytokine for the lung.** CONTRADICTED. The modality produced responses in visible lung deposits (1 complete, 1 partial, 5 stable of 18 dogs), and was then randomised in the adjuvant micrometastatic setting against a validated control: disease-free and overall survival were statistically INFERIOR and the trial was halted for futility. The negative is in the setting this line would use it in. (PMID 41209004, doi:10.3389/fimmu.2025.1672790; PMID 35680383, doi:10.1136/jitc-2022-004493).
- **blocking the do-not-eat-me signal (CD47 and its receptor).** EVALUATED AND NOT PLACED IN THE PROGRAMME, for a stated reason that is NOT absent canine data. The dog's own CD47 axis is conserved in structure and in function, high-affinity receptor variants antagonise canine CD47 and make macrophages eat canine tumour cells, and in mice carrying canine tumour cells the agent worked alone and CURED 100 per cent when paired with an antibody against a surface marker of that tumour. Two things stop it being an element here, and neither is a missing dog trial. First, the cures needed that partner antibody, and this group has no shared surface marker for one to aim at, which is the same route (GROWTH_SIGNAL_HETEROGENEITY) that rules out single-signal drugs. Second, there is no outcome in any species in the ADJUVANT microscopic setting to calibrate an effect against, so an effect size here would be invented, and a new agent's assumed rate stays out of the catalogue. WHAT MAKES IT WORTH KEEPING ON THE RECORD: the macrophage arm of this programme is currently priced out by the budget, on systemic inflammation, and this agent's known limiting organ is the RED CELL, because red cells carry CD47 too. A second macrophage agent charging a different organ is exactly what that arm needs, so this is the most useful unworked candidate on this line rather than a rejected one. (PMID 27856424, doi:10.1158/2326-6066.CIR-16-0105).
- **oncolytic virus.** NO EFFECT SIZE IS DERIVABLE IN ANY SPECIES for this setting. Ten dogs of this group received it into the tumour or after the operation with no detrimental effect and no efficacy endpoint at all, and the only regression data are in mice carrying a canine cell line of this group. An outcome calibration needs an outcome; there is none to calibrate against, in the dog or in people. (PMID 30060548, doi:10.3390/v10080398; PMID 22615950, doi:10.1371/journal.pone.0037239).
- **a drug aimed at one growth signal.** DEFEATED BY A NAMED ESCAPE. Route GROWTH_SIGNAL_HETEROGENEITY: different signals are reported in different series and tissue types of this group and none in all of them, so an agent aimed at one cannot carry a closure that has to hold across the group. (PMID 41375061, doi:10.3390/cancers17233860; PMID 38936907, doi:10.21873/invivo.13620; PMID 36508875, doi:10.1016/j.neo.2022.100858).
- **cytokines injected into the tumour.** IN THE CATALOGUE IN SPIRIT BUT NOT AS A CLOSER: both canine studies in this group are dose-finding with no efficacy endpoint, and their own authors expect the effect to be transient because counter-regulatory genes rose in parallel. Carried as evidence for the immune route, not as an element. (PMID 37014656, doi:10.1158/1078-0432.CCR-23-0006; PMID 35315197, doi:10.1111/vco.12813).

#### Which figures are calibration, and what the answer does without them

No element here takes its depth of kill from a RESPONSE rate. Every endpoint in the catalogue is a recurrence, a residual, a disease-free interval or a survival figure, and the two local adjuvants whose endpoints could have been response rates were checked against their papers' own wording: the bead series says 15 of 51 tumours RECURRED, and the light-and-heat series says no recurrence in 7 of 10 dogs. A response is not a cleared site, and nothing is scored as though it were.

- **CONTROLLED: two measured arms, in this group, in dogs** - definitive radiation, electrochemotherapy, heat with radiation, hypofractionated radiation, intra operative bed reading, light heat and local drug, limb removal, macrophage activator, marginal excision, metronomic oral chemotherapy, planned wide excision, platinum beads, root resection with laminectomy, scar reexcision.
- **TRANSFER: measured outside this group, carried with a direction** - checkpoint antibody, compartmental excision.
- **MEASURED AT NO GAIN: the ratio is about 1, which is itself a result** - anthracycline.
- **OUTCOME-CALIBRATED: one measured arm against a stated baseline. This is calibration, not evidence of closure** - killer cell transfer, tumour vessel vaccine.

**The two single-arm calibrations carry the whole of the spread result, and the local result does not depend on them at all.** Setting the vessel vaccine and the killer cells to no effect, which is the correction a sibling line had to make when a response rate was found doing a kill rate's work:

| State | Local as reported | Local without them | Spread as reported | Spread without them |
|---|---|---|---|---|
| grade III, mass in place, no room for a margin | 0.115 | 0.116 | 0.103 | 0.381 |
| grade I, mass in place, room for a margin | 0.001 | 0.002 | 0.028 | 0.122 |

So the local compartment's verdict rests on arms that were measured against controls and survives the correction untouched, 0.069 against 0.070. The spread compartment's does not: it moves by a factor of three and a half at grade III, and at grade I it stops closing altogether. Spread closing at grades I and II is therefore a CALIBRATED result, not a measured one, and it is reported as such here and in the current answer at the top of this file.

#### Reported both ways: the grade, and the limb

the grade is read on the tumour the operation removes anyway, so nothing waits on a test being ordered. The biopsy taken BEFORE the operation is a different matter: it matched the excision grade in 59% of dogs and read it too low in 29%, so no element is gated on it. a dog whose grade is misread must still be covered, and route GRADE_UNDERESTIMATED deletes every element the conditioned programme added, which is what that row tests.

| State | Conditioned: local, spread | Uniform: local, spread |
|---|---|---|
| grade I, mass in place, room for a margin | 0.001, 0.135 | 0.001, 0.119 |
| grade I, mass in place, no room for a margin | 0.055, 0.135 | 0.049, 0.118 |
| grade I, scar after an earlier operation, room for a margin | 0.015, 0.135 | 0.013, 0.119 |
| grade I, scar after an earlier operation, no room for a margin | 0.015, 0.135 | 0.013, 0.119 |
| grade II, mass in place, room for a margin | 0.001, 0.011 | 0.001, 0.077 |
| grade II, mass in place, no room for a margin | 0.049, 0.012 | 0.049, 0.077 |
| grade II, scar after an earlier operation, room for a margin | 0.013, 0.012 | 0.013, 0.076 |
| grade II, scar after an earlier operation, no room for a margin | 0.013, 0.012 | 0.013, 0.076 |
| grade III, mass in place, room for a margin | 0.001, 0.072 | 0.001, 0.390 |
| grade III, mass in place, no room for a margin | 0.051, 0.073 | 0.051, 0.391 |
| grade III, scar after an earlier operation, room for a margin | 0.014, 0.073 | 0.014, 0.391 |
| grade III, scar after an earlier operation, no room for a margin | 0.014, 0.073 | 0.014, 0.391 |

the standing instruction rules out removing the eye, not a limb, and nobody has ruled on a limb, so both arms are scored and the choice is left where it belongs. removal takes the local compartment from 0.115 to 0.001, which is a real closure of the local routes, and moves survival at two years by +0.020. The reason the second number is small is that what is left at grade III is spread, which the limb does not carry: the same shape the bone line found, where the strongest possible local measure bought 134 days and the dogs died of spread.

| Arm | Local | Spread | Alive at 1 year | Alive at 2 years | Treatment mortality |
|---|---|---|---|---|---|
| limb kept | 0.115 | 0.104 | 0.785 | 0.605 | 1.2% |
| limb removed | 0.001 | 0.102 | 0.793 | 0.625 | 2.8% |

#### How much of this rests on how the elements add

one parameter. The 19 elements in this catalogue would need 171 pairwise interaction coefficients and not one of them is measured in this disease, so the whole question of how elements add is carried as a single exponent and swept end to end. One coefficient, swept end to end:

| Additivity | Local | Closed | Spread | Closed |
|---|---|---|---|---|
| 0.0 | 0.132 | no | 0.143 | no |
| 0.25 | 0.122 | no | 0.120 | no |
| 0.5 | 0.114 | no | 0.100 | no |
| 0.75 | 0.106 | no | 0.084 | no |
| 1.0 | 0.097 | no | 0.071 | no |

At the other thresholds: 0.020 local open, spread open; 0.038 local open, spread open; 0.050 local open, spread open; 0.100 local open, spread open.

#### The horizon

TEN YEARS IS A CONSERVATIVE TEST FOR CURE, NOT A PREDICTION OF TEN MORE YEARS OF LIFE. The reachable form of the goal is no recurrence for the rest of the dog's life, and ten years is the conservative test of it. A dog of this age has a published life expectancy of 3.28 years (95% CI 3.25-3.31), so a dog given ten more years would be twenty; the last point of this curve, 1825 days, is already past what the dog in the base case is expected to live. So this line reads THE SAME GOAL AT A REACHABLE HORIZON rather than holding itself to a different bar, which is what keeps it comparable with the other lines. What the horizon does NOT do is settle whether a closure survives it: see closure.HOW_LONG_THE_CLOSED_CASE_WAS_WATCHED and when_failure_shows(), which measure how much of the eventual failure has appeared by each point instead of asserting that the tail is small. The curve is read at 30, 90, 180, 365, 730, 1095, 1825 days.
<!-- answer:end -->

### Six things changed in the model while this was being computed, each because an audit said so

1. **The escape list was audited against the list of killing mechanisms, not against the literature
   it was built from.** One dependency tag, "needs a working anti-tumour immune response", had been
   standing for the T cell, the macrophage and the natural killer cell at once, with a single route
   against all three. Those escapes run in OPPOSITE directions: losing class I defeats the T-cell arm
   and is the very thing the killer cell kills for, while shedding the activating ligand defeats the
   killer cell and leaves the T cell untouched. One tag was therefore deleting an element that the
   route in fact helps. The tag is now four (T cell, killer cell, macrophage, host priming) and the
   one route is now four: regulatory cells and checkpoint signalling, antigen-presentation loss,
   activating-ligand shedding, and macrophage polarisation. `agents.effector_audit()` checks that
   every killing mechanism in the catalogue has at least one route against it, and the suite fails if
   one does not.

2. **A site label was holding two barrier classes.** "Along a limb nerve toward plexus, root and
   spinal canal" was one row covering a GEOMETRIC barrier inside the limb, where an operation or a
   radiation field can be put around the nerve, and the body's OWN barrier at the root and in the
   canal, which a blood-delivered agent does not cross. Scored as one row it took the canal's
   argument, so an operation, radiation, heat, electrodes, beads and light all read as not reaching a
   nerve inside the limb, which they do. Split into two rows, the limb half behaves and the root half
   came out **OPEN**: radiation was the only element reaching it, so any route defeating radiation
   left it bare. `sites.bundling_audit()` now declares every row single or bundled, with a reason for
   each bundle that is still one row, and the suite fails on a row that is neither.

3. **The open row closed to PARTIAL by looking up the proxy instead of the concept.** "Can a drug
   reach a tumour behind the blood-nerve barrier" has an operational definition: a lesion that takes
   up gadolinium is a lesion whose barrier is open, because gadolinium is a small water-soluble
   molecule that does not cross an intact one. In 18 dogs with a confirmed nerve-sheath tumour of the
   plexus, 9 of them reaching into the vertebral canal, EVERY tumour enhanced. So the oral alkylator
   reaches that compartment; 8 of the 18 enhanced only minimally, so the access is carried for a
   small molecule only and explicitly NOT for the checkpoint antibody, which is some 300 times the
   mass of the contrast agent. An operation at the root exists too, and is now in the catalogue with
   its measured 13 of 28 recurrence and the negative beside it: no variable in that series was
   associated with recurrence, the extent of the approach included.

4. **A figure from a human trial was graded as measured in dogs.** The grade string says "measured in
   this entity in dogs"; three figures carried it while their source was a human trial, the checkpoint
   antibody's own effect size among them, which is load-bearing. They are now TRANSFER with a stated
   direction (0.61 is a floor for the canine hazard ratio, because these tumours are described as
   immune deserts in the dog). `evidence.audit_grades()` raises on any cross-species figure graded as
   measured or carrying no direction.

5. **The audit was run in REVERSE as well, and found five routes set against no way of killing.**
   A route whose defeats list is empty either describes the state of the disease or is an escape that
   was filed and never set against any treatment. Five were undeclared: two that describe the state
   (how fast the tumour builds its blood supply, and where the disease already sits on the day it is
   found) and three that act through WHICH BASELINE a cell is scored against rather than by deleting
   an element (residual at the margin, which switches a dog from the 0-of-49 endpoint to the 15-of-22
   one and is the largest single difference any input makes; spread along the lymphatics, which moves
   the cell to the node baseline; and seeding from a recurrence, which compounds whatever the local
   compartment reached). All five are now declared with their mechanism, and `effector_audit()`
   raises on one that is not. The stratum check is separate: grade is a stratum on this line, and the
   route that tests a misread grade IS set against real elements, the ones the conditioned programme
   adds.

6. **A class the catalogue lacked was found and recorded, and it is the most useful unworked
   candidate on this line.** Blocking the do-not-eat-me signal, CD47 and its receptor: the dog's own
   axis is conserved in structure and function, high-affinity receptor variants antagonise canine
   CD47 and make macrophages eat canine tumour cells, and in mice carrying canine tumour cells the
   agent worked alone and cured 100 per cent of them when paired with an antibody against a surface
   marker of that tumour. It is NOT placed in the programme, and not for want of canine data: the
   cures needed that partner antibody and this group has no shared surface marker to aim one at,
   which is the same route that rules out single-signal drugs, and there is no outcome in any
   species in the adjuvant microscopic setting to calibrate an effect against. What makes it worth
   keeping: the macrophage arm of this programme is priced out by the budget on systemic
   inflammation, and this agent's limiting organ is the RED CELL, because red cells carry CD47 too.
   A second macrophage agent charging a different organ is exactly what that arm needs.

### What was searched, and in which languages

Languages: English, Japanese, Chinese, Korean, Italian, German and French. The Italian and Japanese
searches paid: the macrophage-phenotype series across 85 tumours of this group is Italian, and the
tissue-type immune work is Japanese and Italian.

Axes: drug class and mechanism, delivery (electric pulses into the bed, beads in the bed, light and
heat, inhaled into the lung, into the tumour, and the blood-nerve barrier), dose and schedule (192
combinations, a probit on log dose for every reduced dose, the thermal-dose comparison), and
engineered constructs (the vessel vaccine, the killer-cell product).

---

## 2026-12-31. Searching the margin literature, and five checks that each named their own answer

Six things were done after the third entry. Two changed a number, one changed the catalogue, and
three came back clean with the evidence that says so. Languages searched this pass: English and
Japanese; the decisive source is a Japanese registry published in English, found through
Japanese-language reviews from the same group (Matsumoto 2004, PMID 15446549; Ae 2014, PMID
24826389). Axes searched for the state that fails: margin and barrier anatomy, limb-sparing
operation technique, pre-operative treatment as a way of changing the margin requirement, and
compartmental resection as a class.

**1. THE AXIS WAS THE MARGIN, NOT THE DRUG.** The state that fails is "the mass is in place and the
anatomy allows no wide margin", and nine agents had been searched against it. The quantity in that
sentence is a width in centimetres, and the operative quantity is not a width: it is whether an
intact barrier bounds the tumour. Searching the barrier found the registry above, 901 operations,
which both justifies a limb-sparing operation at low and intermediate grade and rules it out at high
grade. The element is in the catalogue, capped at grades I and II by the same measurement, declared
in `closure.GRADE_CAP_ON_THE_BARRIER`, and a test fails if the cap stops being applied.

**2. THE COMPARTMENT FIGURE AND THE CELL TABLE MOVE INDEPENDENTLY.** The new operation improves 60
cells at grade I and crosses the threshold in NONE of them, so the closed-cell count over the twelve
states is 1002 before and 1002 after while the compartment figure moves from 0.099 to 0.085. Both
halves are the finding: the element is wired and reaches the four rows it claims, and a compartment
figure that improves is not a closure. The count is the headline; a test asserts both.

**3. WHICH HALF OF A BUNDLED ROW IS SPEAKING.** Sharing a label is not the whole fault; the question
is which of the two halves speaks for both. All three bundled rows are scored at the HARDER half
(`sites.which_half_speaks`, which `bundling_audit` now calls, so it cannot be written and left
unrun). One row was wrong and it was wrong because of this session's own new element: the
compartmental operation was given a 'Y' at the deep trunk row, which speaks with "fixation to the
body wall", a case it cannot take. Corrected the same hour. A second, older fault was found the same
way: **six blood-delivered elements claimed reach at the brain row**, which speaks with "tissue
behind an intact barrier" and not with "the fluid a spinal injection reaches". An antibody, a
vaccine, a cell product and a bacterial-wall agent now read '-' there; the two small molecules keep
their 'Y' on the contrast-uptake argument the nerve-root row already uses. That row carries no
verdict today because nothing was ever shown in it, so nothing downstream moved, which is exactly
what makes it the kind of defect that is load-bearing later rather than now.

**4. A DISCOUNT THAT WAS WRONG, AND THE ONE IT REPLACED IT WITH.** Halving every element's credit at
a distant site was implemented, run, and withdrawn, for the reason given in the current answer. The
per-agent resolution that replaced it is `closure.site_resolution`, and it found one real mismatch,
the checkpoint antibody's disease-free ratio credited whole to spread. A test asserts the blanket
function is gone and the reason is still on the record, because an attempt that was wrong is worth
more written down than deleted.

**5. THREE CHECKS THAT CAME BACK CLEAN, WITH WHAT WAS LOOKED AT.** The operation is not credited
twice: every local adjuvant's ratio is built by `_ratio_from_an_endpoint`, which divides the
adjuvant's endpoint by the operation-only arms and spans both of them, so what is applied to the
operation's base is the increment over an operation, by construction. The anaesthetic count is not
short: the radiation course charges 18 episodes, once per fraction, and the programme's 22 decompose
as 1 + 18 + 3. No whole-course rate is compounded over its own cycles: only two figures compound at
all, both belong to the tablets, and both are counted over 5400 dog-days, so the compounding is what
turns a rate into a probability rather than raising a probability to a power. Tests pin all three.

**6. A CORRECTION THAT RAN THE PROGRAMME'S WAY, STATED AS SUCH.** The new operation's complication
figure was first written as 1 of 3 dogs and **that failed the toxicity budget at 0.422 on skin and
wound**, rejecting the element outright. The 1 of 3 was a VCOG grade 2 lameness that resolved in two
months, and the module charges SERIOUS events only, so it was the wrong kind of event: Olimpo 2023
report NO major complication in their three dogs. Repooled over both canine series as 2 of 19, using
van Stee's 2 dogs without good limb function, the element passes at 0.221, below the 0.238 of the
operation it replaces. The correction helps the programme, which is why it is written here with the
figure it replaced: what is NOT corrected away is the denominator, since 19 dogs cannot resolve a
complication rate below about 0.1 whatever the operation does.

**7. EVERY ELEMENT NOW HAS ITS OWN WINDOW, AND THREE DID NOT.** An effect may not outlast the agent
that causes it. `toxicity.COURSE_DAYS` gives each element the days it is actually given for and the
chronic loads are charged over that, but the dictionary was consulted only where a harm is chronic,
so three elements sat in it with no entry at all and raised nothing: the two newest operations and
the heat. `toxicity.windows_are_declared()` now fails if any element is missing, and a test asserts
no element in this programme is given for longer than a year. The structural answer to the wider
question is that this line cannot convert a delay into a continuous kill, because its quantity is a
PROBABILITY that a compartment still holds tumour and not a rate against a horizon: each ratio is
applied once, and the survival module uses the median time to failure only to decide WHEN the fixed
probability shows, never to re-accrue it per year. That is also why the tablets' time ratio needed
its conversion narrowing rather than its window shortening.

**8. TREATMENT MORTALITY IS THE SAME IN ALL TWELVE STATES, AND THAT IS A FINDING ABOUT THE
EVIDENCE.** 2.6 per cent central, 5.1 at the 90th, in every state, and it is decomposed rather than
pooled: an anaesthetic risk charged once per episode against its own denominator, times each agent's
own fatal-event figure. Two conditionings are absent for stated reasons rather than by omission, and
`toxicity.WHY_MORTALITY_DOES_NOT_VARY_BY_STATE` carries both. Conditioning on how sick the dog is
would contradict this line's own assumption of an otherwise-healthy neutered dog. Conditioning on
WHICH operation is performed cannot be done at all from the evidence: not one of the canine series
behind these operations reports an operative death, 0 of 3, 0 of 16 and 0 of 30, so there is nothing
to charge beyond the per-episode figure, and those denominators cannot resolve a rate below a few
per cent whatever the operation does. A test fails if the figure ever does vary by state, so a
future conditioning cannot be pooled away silently.

**9. DOES THE MODEL REPRODUCE WHAT WAS MEASURED?** A model that cannot predict the measured result is
wrong whichever way it is wrong, and a correction that runs against the programme is in the direction
nobody checks: a flat worst case is not conservatism, it is a wrong number with a reassuring label.
Run against every anchor, each with the operation actually performed rather than against one pooled
figure, the model reproduces all of them to within sampling noise. Marginal excision by grade: 0.076,
0.342 and 0.731 against a measured 0.073, 0.341 and 0.750. Operation plus full-course radiation:
0.210 against a measured 0.210 over 429 dogs. Planned wide excision: 0.005 against 0 of 49, which is
the Jeffreys floor and not a claim of zero. Spread by grade under standard care: 0.133, 0.079 and
0.417 against a measured 0.129, 0.074 and 0.412. ONE DIVERGENCE, and it ran against nothing: a
marginal excision in a state that says no width was available was being read at the general
first-opinion rate, 14 of 41, instead of the cut-through arm the state describes, 15 of 22, a
two-fold understatement. It understated STANDARD CARE rather than the programme, so it flattered
nothing, and it is corrected anyway. The recommended programme is still ahead of standard care at
every point of the curve, worst margin 0.019 at thirty days. Tests pin every anchor, so a future
change that stops reproducing a measured endpoint fails the suite.

---

## 2026-12-31, later. Six more checks: two guards that were never called, and the follow-up behind the threshold

**10. A GUARD WRITTEN, TESTED, AND CALLED FROM NOWHERE.** `evidence.consume()` raises when a figure
measured in one entity is asked to stand for another, which is the guard against one tissue type's
number carrying a group-wide claim. It was called in two tests that prove it bites and in no
production path, so the `entity` field was read by nothing that scores anything. Run over the whole
catalogue by the new `evidence.entities_are_consumed()` it caught two things at once. The checkpoint
antibody's human hazard ratio stated its direction while keeping the source's entity, so it would
have raised; it is now converted so the entity IS the group, which is the form the guard expects. And
`root_resection_with_laminectomy` carries a figure from OUTSIDE the group graded MEASURED with no
direction, which would be wrong anywhere else: it is legitimate only because that element reaches
only the two nerve rows, where that entity is the subject, and nothing in the code tied those two
facts together until it was written into `SITE_SCOPED_EFFECT`. The audit now runs in the suite, so
the check does not depend on a call site remembering.

**11. NO AGENT IS EXEMPTED FROM EVERY ESCAPE THAT DISABLES ITS MECHANISM.** `counters` exists so that
an element whose whole mechanism reverses a route is not deleted by it, and the danger is that the
same field exempts an element from the one thing that really does switch it off. Three of the eight
exemptions touch the element's own dependency: the bed reading against field seeding, the heat
against radioresistance, and the checkpoint antibody against T-cell suppression. Each survives for
the same reason, that the route attacks the element's LIMITATION rather than its mechanism, or one
half of a two-part dependency whose other half has a route of its own: the antibody is still deleted
by loss of antigen presentation, the heat by a geographic miss, the bed reading by nerve tracking and
by a skip deposit. That is prose, so what `agents.counters_audit()` checks is the mechanical
consequence: after every exemption at least one route must still be able to delete the element. A
test breaks an element to prove the guard raises.

**12. THE CALIBRATION ARM IS NOW LOOKED UP, NOT CHOSEN.** A calibration check is a check only while
the arm matches, and the inverse of the error made here earlier is worse: two unrelated quantities
that happen to agree make a broken model look calibrated. `closure.calibration_arm()` declares which
figure each element set was measured in and RAISES on a set it does not recognise, so a future anchor
cannot pass by coincidence.

**13. WHAT EACH EFFECT IS READ FROM, AND WHETHER A CLOSURE RESTS ON A DELAY.** A time ratio says
failure came later, not less often, and converting one into a reduction in how often failure happens
needs an assumption about the hazard that no trial supplies. `closure.readout_audit()` records the
readout of all 19 elements: thirteen are a proportion that recurred, three a proportion free of
metastasis, one a hazard ratio, one a share alive, and ONE a time ratio, the daily tablets. Removing
them leaves all nine local closures standing, so no verdict here rests on a delay; that is asserted,
not observed once. Their spread effect is the other half of the point and is carried at NO effect,
because no canine paper measures a spread endpoint for that drug.

**14. NO ZERO STANDS IN FOR AN ESTIMATE THAT COULD NOT BE MADE.** Five endpoints have an observed
zero numerator and every one of them comes out of the Jeffreys posterior above zero: 0.016, 0.025,
0.010, 0.125 and 0.046. No figure in the package is pinned at exactly zero, and this line never fits
a curve to recover a cure fraction, so there is no failed fit for a zero to stand in for. A test
asserts both.

**15. HOW LONG THE CLOSED CASE WAS WATCHED, which had never been stated. SUPERSEDED BY ITEM 18: the
argument below was wrong and the corrected version is worse for the programme.** The threshold rests
on 0 of 49 dogs and the half that records its follow-up records 24 months. A zero at two years is not
a demonstration of clearance at ten, and this is the one place where a closure here could mean "not
yet come back" rather than "gone". The failure mode this caveat usually describes, a remission read
off an image standing in for clearance, is absent here and checked twice: no element takes its depth
from a response rate, and every readout is classified.

A note on what was NOT done, with the reason. A log-kill calculation against the burden at
presentation was considered and not built. It is the right instrument for a line whose quantity is a
kill rate against a growth rate, where a closed route means the treatment wins only while it is being
given. Here the quantity IS a measured recurrence proportion over years of follow-up, so the question
"what remains when the course stops" has an empirical answer in this disease rather than a modelled
one, and replacing it with a modelled log kill would trade a measurement for an assumption about
burden, doubling time and fractional kill that no series here supplies. What that instrument is
really guarding against is a remission readout standing in for clearance, and item 15 above answers
that directly, with the follow-up stated.

**16. THREE HARM SLOTS NAMED THE WRONG FIGURE, AND ONE OF THEM NAMED AN EFFICACY ENDPOINT.** The
macrophage activator's and the vaccine's systemic-inflammation harms both named
`macrophage_activator_metastasis_treated`, which is a metastasis-free EFFICACY figure, and the
anthracycline's marrow harm named the tablets' mild-event figure. All three were inert, because
`toxicity.py` overrides the name wherever the pair is a declared class assumption, which is why the
gate reads exactly the same before and after the fix: worst organ 0.238, inside the budget in 58 per
cent of the space, mortality 2.6 per cent. Inert is not absent. A class assumption that stops being
declared, or an organ renamed, and three harms begin drawing from unrelated figures with an efficacy
endpoint among them. They now name `charged_at_the_class_anchor`, a figure that exists to say exactly
that and is graded CLASS, and `toxicity.charges_are_declared()` raises if a harm ever names an effect
figure again.

**17. THE COMPOUNDING RULE AND THE CLASS ANCHORS ARE NOW ASSERTIONS, NOT INSPECTIONS.** A harm
compounds over the course if and only if its figure is counted over dog-days, checked per harm rather
than read off the table: two harms compound, both the tablets', both counted over 5400 dog-days. And
no agent may be charged a class figure on an organ where it has a measurement of its own. The
anthracycline appears in both lists and that is legitimate because the organs differ: a measured
heart-failure rate of its own, and the class anchor on the marrow where it has none. Radiation, which
has the largest measured base in this catalogue, is not charged a class assumption anywhere, and a
test asserts it.


---

## 2026-12-31, later still. The horizon, and a correction that cost the closed case its best argument

**18. THE 24-MONTH ARGUMENT WAS WRONG, IN THE SAME WAY TWO OTHER THINGS WERE WRONG TODAY.** Item 15
argued that a 24-month follow-up covers most of the hazard, because local failure in this disease is
early: all 55 contemporary control dogs with an incompletely resected tumour recurred at a median of
211 days, which makes two years about three and a half median times to failure. **That compares a
quantity from one arm with a window from another.** The 211 days belongs to the UNTREATED arm, and
pushing failure later is most of what the treatment does. Computed instead of argued about, the
model's own median time to local failure under the recommended programme is 778 days, and
`survival.when_failure_shows()` puts the share of the eventual local failure that has appeared at
2.6 per cent by 30 days, 27.8 by one year, **47.8 by two years** and 80.3 by five. So a zero at 24
months in a TREATED cohort is consistent with about half the eventual failures being still to come,
and the closed case is weaker evidence than the bare count 0 of 49 makes it look. What the 211 days
does establish is that failure is early WITHOUT treatment, which is a fact about the comparator. The
curve is now in the code and tested rather than asserted in a sentence, which is the only reason this
was found: the earlier wording sounded like evidence and was an argument.

**19. THE HORIZON, IN THE PROJECT'S WORDING RATHER THAN THIS LINE'S OWN.** Ten years is a
CONSERVATIVE TEST FOR CURE, not a prediction of ten more years of life. The reachable form of the
goal is no recurrence for the rest of the dog's life, with ten years as its conservative test; a dog
of this age given ten more years would be twenty. The published life expectancy at age 10 is 3.28
years, so the last point of this curve, 1825 days, is already past what the dog in the base case is
expected to live. This line therefore reads THE SAME GOAL AT A REACHABLE HORIZON, which is what keeps
it comparable with the other nine, rather than holding itself to a shorter bar of its own. The
previous wording said the ten-year point "would be reporting about a younger dog", which is true and
reads as a different standard; it is replaced.

**20. A MISPAIRING CANNOT BE FIXED AT ONE SITE HERE, BY CONSTRUCTION.** An exemption in `counters` is
a pair of a route and a reason with no site dimension, and `defeated_elements` tests it as
`route.name in {r for r, _ in a.counters}`, so an exemption holds at every row or at none and
`counters_audit()` iterates the catalogue rather than a site table. A test asserts the shape, so a
site-scoped exemption cannot be introduced without failing the suite.


---

## 2026-12-31, the guard pass. Two faults that moved the budget, and one that moved the record

**21. WARMING THE BED DURING RADIATION CHANGES NO NUMBER, AND WAS IN THE RECOMMENDED PROGRAMME.**
Found by a guard that computes rather than reads: each element is run alone against nothing, over
every state, beside whatever it must follow, and the figures are compared. Warming the bed moved
nothing anywhere. It was in the catalogue, in the search space and in the recommendation, costing
**0.044 on the organ that binds the budget** and buying nothing, which makes every programme holding
it strictly worse than the same programme without it, and means half the 192 candidates the search
reported were dominated by their own twins. The reason it credits nothing is right: its randomised
canine trial, 122 dogs of this group, compares a HIGH thermal dose against a LOW one and **every dog
in both arms was heated**, so nothing in it measures heat against no heat; the primary endpoint
missed at p=0.28 and the 2.3-fold comes from the multivariable model. Converting a dose-response
among heated dogs into what heat adds to radiation alone needs an assumed shape for that response.
So the element is kept in the catalogue for its evidence, declared in `agents.CHANGES_NO_NUMBER`, and
BARRED from every programme and from the search space. The recommendation is no longer "radiation
with the bed warmed".

**22. THE BED READING CARRIED A KILL AND NO HARM ENTRY AT ALL.** It was the only element in the
catalogue in that state, and an absent harm reads as a safe agent rather than as a missing number,
which is why no check caught it: nothing in the module was wrong, something was simply never
written. It costs no separate anaesthetic, because it happens inside the operation already charged,
but it prompts MORE TISSUE in the dog whose bed reads positive, 5 of 15 in the same series, and more
tissue is more wound. Charged by deriving it from figures already in the record, the operation's own
major-complication rate of 5 of 39 applied to that extended resection, as an UPPER BOUND because the
extension is smaller than the operation whose rate it borrows. **Charged alone it FAILS the gate at
0.3424 against the 0.33 budget.** The two corrections land on the same organ and in opposite
directions, so together the programme passes at **0.2991**, with the share of the swept space inside
the budget falling from 0.562 to **0.415**. The closure itself does not move.

**23. SIX OF NINE GUARDS HAD NO PRODUCTION CALLER, INCLUDING THE ONE WRITTEN THIS MORNING TO FIX
EXACTLY THAT.** A guard that is never called passes everything, which is indistinguishable from a
guard that works. `entities_are_consumed()` was written hours earlier because `evidence.consume()`
had no production caller, and it was called from no production path either. The repair is structural
rather than six wirings: `guards.every_guard()` runs all of them and is called by `report.headline()`,
the function that produces the answer, and a test DISCOVERS BY AST every function in the package that
raises and is named as an audit, failing if it is not in the registry. Two more faults of the family
came out of the same pass. `effector_audit` computed a mechanism with no route against it, named it
in its returned dictionary and in a reading that said it "is reported as a hole in the enumeration",
and **raised nothing** -- one arm of the guard refused faults and the other described them. And
`calibration_audit` decided by matching words against a figure's note, which fails in both
directions; it now keys on the element's declared readout kind, with an unrecognised kind raising,
and the word scan demoted to a reported cross-check that cannot raise. Every guard now ships with a
case that plants a fault and proves it bites. **Writing that case caught a crash**: the rewritten
calibration guard referenced a variable that no longer existed on the fault path, so it would have
raised `NameError` instead of refusing the fault, and only a test that plants one goes down that
path.

**24. A SWEEP OVER PART OF A RANGE IS A CLAIM, AND FOUR OF THEM WERE TYPED RATHER THAN DERIVED.** The
anthracycline's effect on spread read `rng.uniform(0.95, 1.05)` with the comment "measured: no gain
in this group" and no figure behind it, which asserts the effect is known to five per cent. The
evidence is two NULL results: 21 dogs against 18 (Selting 2005, PMID 16279389, DOI
[10.2460/javma.2005.227.1442](https://doi.org/10.2460/javma.2005.227.1442)) and 16 against 25
(Crownshaw 2020, PMID 32176583, DOI
[10.2460/javma.256.7.783](https://doi.org/10.2460/javma.256.7.783)), both via PubMed. Simulated
against the observed 10-of-41 metastasis rate in those arm sizes, **a true halving of metastasis
would have reached p<0.05 in 12 per cent of such trials and a true 40 per cent increase in 8 per
cent** -- a null there excludes almost nothing. So the honest statement is that the anthracycline's
effect on spread is UNMEASURED in this group rather than measured at one, and it is now carried as a
declared PRIOR over 0.5 to 1.5, centred on no effect, bounded not by those trials but by what the
much larger human literature would not have missed. The central estimates barely move, because the
prior is centred where the old band was; the swept band widens, and **at grade I the spread figure's
95th percentile now crosses the threshold** where before it did not. Three further widths were
chosen numbers presented as machinery and are now named constants with their derivations: the jitter
on a ratio transferred from people, the floor under any single element's ratio, and the baseline
metastasis-free share the killer cells are calibrated against, which is load-bearing because they
carry most of the spread result. `guards.sweep_bounds_are_declared()` parses every sweep in the
package and refuses a numeric literal as a bound, which is structural rather than textual on purpose,
since the thing being checked is whether a number was typed.

**25. WHERE THE COMPARATOR ARM'S OWN RATE GOES, asked of this line because it is the structure most
likely to have lost it.** Where kills are incremental over a backbone and the growth bar comes from
another arm, the backbone's own effect can be credited to neither side. Here it is credited exactly
once, IN THE BASE, and the reason is structural: this line's base IS the comparator arm's measured
rate rather than a bar from another cohort. Where a width of margin is available the operation alone
takes local failure from **0.6788 to 0.0044**; where the mass is in place and no width is possible it
leaves it at 0.6788 unchanged, which is correct, because an operation that cuts through the tumour is
what the cut-through arm measures. The comparator arms are 15 of 22 cut through and 0 of 49 with a
margin taken on purpose, and every adjuvant ratio divides its endpoint by those same arms and spans
both, so each adjuvant carries only its increment.


---

## 2026-12-31, the survival layer. The gate rejected an agent, and the recommendation changed

**26. THE SURVIVAL LAYER HAD NEVER BEEN CALIBRATED AGAINST A MEASURED CURVE, AND IT IS TOO HARSH ON
THE COMPARATOR, WHICH FLATTERS EVERY MARGIN.** Nine anchors calibrate the failure probabilities in
this line; all nine are PROPORTIONS. The layer that turns those into survival, which is where the
mortality constraint lives and where the net-survival gate reads, was checked against nothing. There
is one measured curve for an arm this line also scores: 41 high-grade dogs, incompletely excised,
definitive-intent radiation, with 1-, 3- and 5-year survival of **85, 43 and 18 per cent** (Crownshaw
2020, PMID 32176583, DOI [10.2460/javma.256.7.783](https://doi.org/10.2460/javma.256.7.783), via
PubMed) -- which is exactly this line's standard care at grade III where no width of margin is
available. Against it the model put **55, 28 and 11 per cent** alive. A comparator that dies too fast
inflates every margin the programme is credited with, and nothing in the record would have shown it,
because each input behind the curve is individually sourced.

**27. THE FAULT FOUND BY THAT CHECK: ONE TISSUE TYPE'S TIME TO SPREAD WAS THE GROUP'S.**
`TIME_TO_SPREAD` was 158.5 days, the median time to node or lung spread **in the one tissue type that
reports it**, which is the most aggressive type in the pool, used as the group value. The group's own
disease-free intervals are 724 days in 39 grade III dogs (Selting 2005) and a median not reached,
mean 1581 days, in the 41 irradiated dogs above. At 158 days, 79 per cent of all eventual spread has
shown inside the first year, which is what killed the comparator. It is now carried as a TRANSFER
with its direction, a FLOOR swept to the group's own interval. This is the third fault of the same
family tonight and the one that shows its limit: the guard that catches one entity's figure standing
for another **walks the figure catalogue, and this number was never made a figure** -- it was a module
constant in the survival layer. A guard keyed on declared fields cannot see what was never declared.
After the correction the comparator reads 66, 31 and 11 per cent against 85, 43 and 18. **Still too
harsh, and deliberately not tuned**: the one input read from the wrong arm was corrected and the
residual gap is recorded and now asserted within a stated band, because a test demanding agreement
would be a test inviting tuning.

**28. THE NET-SURVIVAL GATE THEN REJECTED THE CHECKPOINT ANTIBODY, AND IT IS OUT OF THE
RECOMMENDATION.** With the comparator no longer dying of spread in its first year, the programme came
out **behind standard care at 30 days by 0.0021**, identically across eight independent runs. The
cause is one number and it is measured in dogs: **one grade 5 pneumonitis in 30 dogs given an
anti-PD-1 antibody**, the only entry in this line's treatment-death ledger, which puts the programme's
treatment mortality at 2.64 per cent against standard care's 1.04. What it buys is 0.0014 on the
spread figure, which is inside the noise. So a measured fatal event is not covered by an unmeasurable
gain, and the gate said so. Of the 40 candidates that pass the toxicity gate, **20 are never behind
standard care at any point, and every one of them drops the checkpoint antibody.** The recommendation
is now the operation (or the whole muscle inside its fascia where no width is available), the bed read
during it, full-course radiation, daily tablets, the anthracycline, the vessel vaccine and killer
cells: **local 0.1151, spread 0.1040** at the hardest state, worst organ skin and wound 0.300 inside
the 0.33 budget, inside the budget in 41 per cent (SUPERSEDED: 43 after the later corrections) of the swept space, **treatment mortality 1.20 per
cent**, and ahead of standard care at every point of the curve, by 0.015 at 30 days.

**29. THE COST OF THAT, STATED RATHER THAN BURIED: SIX OF THE NINE LOCAL CLOSURES NOW REST ON A
DELAY.** The daily tablets are the only element in the catalogue whose readout is a TIME RATIO --
failure came later, not less often -- and with the checkpoint antibody gone they are what holds the
six "scar after an earlier operation" cells below the threshold, at 0.030 with them against 0.039
without, on a threshold of 0.038. Until tonight no closure rested on a delay and the test asserted
zero. The alternative was searched, not assumed: adding the electric-pulse drug takes the
delay-dependent closures from six to none and **fails the toxicity gate at 0.407** against the 0.33
budget, and swapping it for the tablets fails at 0.406. So within this catalogue no programme both
stays inside the budget and has no closure resting on a delay. The test now asserts the count is six
and that the record says so, because a test still demanding zero would have invited hiding it.

**30. WHAT DOES NOT APPLY HERE, checked rather than assumed.** An arrest multiplying a growth rate
against a kill subtracting from it cannot be mispriced in this line, and a kill drawn against the
wrong dog's growth cannot happen, because **there is no growth rate anywhere in it**: the quantity is
a probability of residual disease and every effect is a ratio applied once to a failure exponent. The
related fault that CAN happen here is the capped-evidence one, and the catalogue is already split by
how each number was measured: 13 elements read a proportion that recurred, 3 a proportion free of
metastasis, 1 a hazard ratio, 1 a share alive and 1 a time ratio. The hazard-ratio element was the
checkpoint antibody, and it has just left the programme for an unrelated and better reason.


**31. HOW RELIANCE IS DISTRIBUTED, WHICH IS A DIFFERENT QUESTION FROM HOW BIG THE MARGIN IS.**
Removing each element of the recommended programme one at a time, the spread result is carried by
**the killer cells at 66.3 per cent and the vessel vaccine at 33.5**, with every other element at
essentially zero, and both of those are the OUTCOME-CALIBRATED pair, single arms against a stated
baseline, which is the weakest evidential class in this catalogue. The local result leans the same
way on one element: removing the bed reading moves it by 0.269, and that rests on 15 dogs. So this
programme is the concentrated shape, not the flat one, and no amount of margin makes it robust.
A flatter one exists and was tested: adding the macrophage activator, whose evidence is two arms of
a randomised comparison, takes spread from 0.1046 to **0.0756** and the most-relied-on element from
66.3 to 40.7 per cent of the result -- better on both counts -- and **fails the toxicity gate at
0.369 on systemic inflammation** against the 0.33 budget. That rejection still rests on a class
assumption, because neither canine trial of that agent reports an adverse-event count beyond mild
fever, and it remains the input whose measurement would most change this programme.

**32. WHAT HOLDING VERSUS CLEARING MEANS HERE, since it is the question behind the whole project.**
A margin of kill per day against growth per day says only that the treatment beats the tumour while
it is being given, and a budget that forces dosing to stop turns a durability claim into arithmetic
about the cells left at the end. **This line has no kill rate and no growth rate at all.** Its
quantity is the measured probability that a compartment still holds live tumour, taken from series
that followed dogs for years AFTER treatment ended, so the figure is already a clearing figure
rather than a holding one: 0 of 49 dogs recurring after a margin was taken on purpose is clearance
observed once dosing had stopped. The honest limit of that is finding 18, and it is the same limit in
different words: the follow-up behind the threshold is 24 months, and under the programme's own
timing only 47.8 per cent of the eventual local failure has appeared by then. That is this line's
version of the holding-and-clearing gap, it is computed rather than asserted, and it is the reason
the threshold's evidence is weaker than the count 0 of 49 makes it look.


**33. BOTH READINGS, SCORED AND REPORTED SIDE BY SIDE: THE LOCAL COMPARTMENT CLOSES IN 9 OF 12
STATES ON THE HOLDING READING AND 3 OF 12 ON THE CLEARING READING.** Holding and clearing are not a
strong and a weak version of one verdict, and an agent whose evidence is that FAILURE CAME LATER
cannot carry a cure claim however long the delay. In this line the distinction turns on one element,
because the daily tablets are the only readout in the catalogue that is a time ratio. The holding
reading credits them the conservative half of the proportional-hazard conversion of that ratio; the
clearing reading credits them nothing toward the eventual proportion and lets them move only WHEN
failure shows. `closure.holding_and_clearing()` computes both for every cell. **The six that
separate are every "scar after an unplanned or incomplete excision" state, at all three grades: 0.031
holding against 0.039 clearing, on a threshold of 0.038.** The three that close on both readings are
the cells where a width of margin is available, carried by the operation alone on the 0-of-49 anchor,
and they are unaffected because no delay is doing any work in them. So the headline is now a pair,
and reporting only the holding figure would have stated a cure claim resting on a delay.

**34. WHAT THAT MAKES THE REAL GAP: THE CATALOGUE IS SHORT OF AN AGENT MEASURED BY A REDUCED
PROPORTION IN THIS COMPARTMENT, NOT SHORT OF DOSE.** The one agent it has whose local evidence is a
reduced proportion from a controlled comparison is the electric-pulse drug, 7 of 21 against 15 of 22
in the same cohort, and it takes the delay-dependent closures from six to none. It cannot be
afforded: 0.407 against the 0.33 budget beside the rest of the programme, and 0.406 if it replaces
(both figures SUPERSEDED later the same evening, when the load was re-read at the scar state the
sentence is about: 0.404 and 0.405. The conclusion is unchanged and the numbers are not)
the tablets. Searched across the axes rather than assumed. So the statement is not that more drug is
needed; it is that this catalogue has one shrinkage-measured local agent and cannot pay for it, and
the next thing that would move the clearing count is a local agent measured by proportion whose
limiting organ is not skin and wound.


---

## 2026-12-31, an oral agent with a measured shrinkage, chased to its ceiling

**35. THE CATALOGUE GAP NAMED IN 34 WAS SEARCHED AND THE BEST CANDIDATE DOES NOT CLOSE THE CELL,
FOR A REASON THAT MAKES ITS OWN STRENGTH IRRELEVANT.** An oral metabolic agent given for 15 days
before the operation to 19 bitches produced a volume reduction of 30 per cent or more in 9 of them,
30.8 to 90.5 per cent (Kluthcovsky 2024, PMID 38692860, DOI
[10.1292/jvms.23-0393](https://doi.org/10.1292/jvms.23-0393), via PubMed). It has the three
properties this line wants: swallowed, so it reaches a deposit nobody can find; metabolic, so the
treatment never has to arrive anywhere in particular; and tested in dogs that were not advanced
cases.

**The route into this line is NOT a kill, and that matters.** A tumour-volume response is a RESPONSE
readout, and `calibration_audit` forbids one from carrying an element's depth of kill, because a
response is not a cleared site; importing it that way would be the exact fault that guard exists for.
But there is one place where a response readout is the RIGHT readout: the margin registry this
line's barrier rule comes from requires more than 3 cm at high grade **when nothing effective
preceded the operation**, and permits 2 cm when the pre-operative treatment **works** -- and
pre-operative effectiveness is judged by volume response. So the question was asked in the right
order: **what is satisfying that condition worth, before anything is asked about the agent?**

**Computed: it takes the base at the grade III no-width cell from 0.678 to 0.584 and the composed
local figure from 0.384 to 0.312, against a threshold of 0.038. It cannot close it.** The ceiling is
ANATOMY, not the neoadjuvant's strength: only about a third of tumours have a muscle compartment to
take at all, 48 of 143 and itself an upper bound for dogs because more canine tumours of this group
arise in the subcutis than in muscle, so two thirds of dogs in that state stay on the cut-through
endpoint however well the operation is prepared. **The agent's own magnitude therefore never has to
be adjudicated for this purpose**, which is the cheapest possible resolution of the question.

**For the record, it would not have survived adjudication.** Read in full rather than from its
headline: the volumes were CALIPER measurements through the skin; the authors themselves warn that
oedema, inflammation and mastitis contribute to the measured volume of a solid tumour and report
reductions in erythema and swelling that they read as a possible anti-inflammatory effect; **five of
the nine responders had BENIGN tumours**, which the authors attribute to their lower malignancy;
there was no control arm and the window was 15 days. The tumour is epithelial and this group is
mesenchymal, and while the mechanism is not lineage-specific -- the one real argument for transfer --
a magnitude measured that way does not transfer. It is also not free: grade 1 anaemia in 5 of 19 with
a significant fall in mean haematocrit, so its limiting organ is one this line budgets. Recorded in
`report.SEARCHED_AND_LEFT_OUT` with that reasoning, which is an exclusion for a stated scientific
reason and not for want of canine data.


---

## 2026-12-31, the six delay-dependent closures: a third reading, and why the pulses cannot buy it

**36. THE BUDGET CAP WAS CHECKED AND THERE IS ONLY ONE NUMBER.** Another line found an organ axis
counted as fully spent at 50 per cent while the project's instruction says one serious event in
three, which puts the more generous of the two under every margin. **This line has no such divisor.**
`toxicity.whole_course_load` compounds each element's measured rate into the chance of at least one
serious event in that organ over the whole course, and `passes` compares that probability against
`BUDGET = 0.33` directly. There is nothing to divide by and nothing to rename. Now pinned by a test
that also asserts the budget is never used as a denominator.

**37. EVERY GATE RE-READ AGAINST THE PROGRAMME AS IT STANDS, not as it stood earlier in the build.**
The programme changed twice in one evening (the checkpoint antibody removed, the margin condition
priced in), so the budget was re-read across all twelve states rather than at the state last
reported. Worst load over all twelve is **0.2977 on skin and wound, at grade I with the mass in place
and room for a margin** -- not at the hardest state, which is worth knowing, because the organ that
binds is spent by the OPERATION and the operation is biggest where the tumour is still there. Passes.

**38. WHAT BREAKS THE LOCAL BUDGET IS NOT THE DRUG, so expressing a kill per unit exposure cannot
fix it.** The suggestion worth testing was to re-derive the electric-pulse agent from laboratory
potency against the free drug level achievable in a dog, the way a systemic agent is derived, on the
view that its budget problem might look different per unit exposure rather than per course. It does
not, and the reason is mechanical rather than numerical. Decomposed at a scar state:

| what spends the wound | serious rate | running total |
|---|---|---|
| the re-excision | 5/39 = 0.128 | 0.128 |
| reading the bed during it | 5/39 = 0.128 (derived) | 0.240 |
| full-course radiation | 3/56 = 0.054 | 0.281 |
| everything else | | 0.298 |

**The operation and the reading alone spend 0.240 of the 0.33 budget before any adjuvant is
considered**, and the headroom left for any further local element is **0.046**. The electric-pulse
agent's charge is a wound dehiscence of a fresh operative bed, 3 of 22 = 0.136, about **three times
that headroom**; and the model carries **no systemic charge for the drug at all**, so there is
nothing on the drug axis for a concentration-against-potency derivation to give back. Worse for the
proposal: the pulses are both the harm and the delivery, so turning them down turns the kill down in
step. The radiation half of the suggestion fails on the same table -- absorbed dose is indeed
measured by construction, but radiation's own serious local rate, 0.054, is already above the 0.046
of headroom, so a second course could not be added and an escalated one is charged on exactly the
organ that binds. Both tabulated as tested and left out, with the arithmetic, rather than as
untried.

**39. THE SEVERE AXIS OF ONE LOCAL AGENT WAS UNCHARGED, and the absence ran in its favour.** Looking
for a local adjuvant that fits under 0.046 turned up exactly one, and it fits because it carried **no
serious harm entry at all**: dye and light with heat and a drug into the bed. Its series reports no
severe burn, necrosis or dehiscence, which the model read as a zero. A zero count is not a zero rate,
and the direction is the familiar one: **the element resting on the fewest dogs of this group, ten
against more than a hundred for the electrical method, was the one charged nothing.** The transfer
from the comparable local method was being made on the MILD axis and not on the SEVERE one. Now
charged the Jeffreys posterior of its own 0 of 10 -- mean 0.045, 95th percentile 0.171 -- which is
the measurement in the compartment at issue and so is preferred to the transfer. Under rule 15 the
alternative is written out with its direction: the comparable method charges 0.136 and the two differ
BOTH ways (the electrical method adds muscle contraction under the pulses, this one adds 3 to 21
repeated sessions at the same wound, and repeated sessions push breakdown up), so neither is shown
milder and 0.136 BOUNDS this rate rather than replacing it. **Both readings are reported: at its own
rate the programme passes at 0.327; at the comparable method's rate it fails at 0.404 and is inside
the budget in 9.6 per cent of the space.**

**40. SO THE THIRD READING EXISTS AND IS TABULATED, NOT RECOMMENDED.** With that element added the
clearing closures go from **3 of 12 to 9 of 12** and the closures resting on a delay from **six to
none**; the holding count is unchanged at 9 of 12, so the two readings coincide for the first time.
The cost is the whole of the remaining wound budget: 0.327 against 0.330, and the share of the swept
space inside the budget falls from 43 per cent to 33. The deciding figure has ten dogs behind it.
**Wes has said that where margin trades against confidence he takes confidence, which is what this
is**, so the recommended programme is unchanged and this sits beside it as the alternative, with the
trade stated, for him to overrule. The judgement is mine and it is reversible in one line of code.
**SUPERSEDED, 2026-12-31 19:24, by Wes: age is not a factor in the search from the start.** What
stood here was the prize argument, which I had called the stronger of the two reasons: that the four
states this element closes at grades I and II are worth only +0.0195 of two-year survival (+0.0162 on
the corrected competing risk), against a ceiling set by how long the dog would otherwise live. **That
argument is struck, because bounding what a cure is worth by the dog's remaining lifespan is exactly
the barred form.** The decision stands on the two reasons that never mentioned age, which are the
reasons it was first taken on: the element passes the toxicity budget by under a third of a
percentage point, 0.327 against 0.330, and cuts the share of the swept space inside the budget from
43 per cent to 33; and its severe-harm figure is the Jeffreys posterior of ZERO events in TEN dogs,
the thinnest evidence behind any element here, charged in all twelve states to buy a closure in six. So the element costs wound harm in all twelve states, and a
third of the toxicity robustness, to buy at most two points in four of them and six points in the two
grade III scar states. That is an argument from the size of the prize rather than from a preference
about margins, and it points the same way.


---

## 2026-12-31, what a re-derivation may and may not be built from

**41. A GROWTH-INHIBITION ASSAY CANNOT CARRY A DEPTH OF KILL, and the vocabulary now refuses one.**
The route offered for putting an agent on an admissible footing was to derive it from a laboratory
potency against the free drug level reachable in a dog. Another line tried it and landed back at the
ceiling it started from, for a reason worth carrying: the assay measured the concentration that
halves PROLIFERATION, a cytostatic endpoint whose maximum effect is TOTAL ARREST. Pushed to its
ceiling such an agent holds the tumour still, which is exactly what this line's weakest readout, the
time ratio, already states, and no more. **So a growth-inhibition figure enters at the HOLDING
reading and never at the CLEARING one.** Only a cytotoxic laboratory endpoint escapes, clonogenic
survival or an LC50, because its maximum effect is a dead cell. Two laboratory readout kinds are now
declared, the cytostatic one FORBIDDEN beside the response rate, and `calibration_audit` refuses an
element wired to it. **No element in this line uses either today**: every one of the nineteen takes
its effect from a clinical endpoint in dogs, which is why this is a guard written before the fault
rather than after it.

Two consequences, both already decided elsewhere and stated here so they are not re-opened. A
RADIATION survival curve IS clonogenic, so absorbed dose against a dose-versus-kill relation would
qualify on readout grounds; **it is barred for a different reason, the budget** -- radiation's own
serious local rate of 0.054 already exceeds the 0.046 of headroom the wound has left once the
operation and the bed reading are paid, so neither a second course nor an escalated one can be
afforded, and that is arithmetic rather than a judgement. And the photodynamic option is admissible on
readout grounds for the opposite reason: seven of ten dogs with no recurrence is an OUTCOME, not a
growth-inhibition assay.

**42. EVERY SWEPT SHARE NOW NAMES THE AXIS IT SWEEPS, and the guard found four that did not.** The
two kinds of uncertainty in this line decompose exactly, and the defence against multiplying them is
structural rather than a note. Eight shares are reported across three axes. The guard was written
expecting to confirm four and it failed on first run, naming `share_below_threshold`,
`share_local_below`, `share_distant_below` and `share_of_the_space_closed` -- all four on the tumour
axis, all four undeclared. That is the whole argument for a guard over a comment: the list in hand
was wrong, and reading it again would not have shown that. One correction of my own while writing it:
the first version scanned its own module, so its explanatory prose matched as undeclared shares -- a
guard reading itself, which is the same fault as a guard deciding on wording.


---

## 2026-12-31, pricing the prize in each state before arguing about any agent

**43. WHAT A PERFECT CURE IS WORTH, PER STATE, COMPUTED BEFORE ANY AGENT IS ADJUDICATED.** The method
is to read each state's survival with the cancer gone outright against its survival under the
programme; the difference is the entire prize available to any further treatment there, because every
remaining death is from something else. `survival.what_a_cure_is_worth()`, with the cure keeping the
programme's own death ledger, because curing the cancer does not make the operation free.

| state | standard care | programme | cancer gone | prize left to any drug | whole pot |
|---|---|---|---|---|---|
| grade III, mass in place, no width | 0.460 | 0.605 | 0.687 | **+0.082** | +0.227 |
| grade III, scar, width available | 0.459 | 0.626 | 0.687 | +0.061 | +0.228 |
| grade III, scar, no width | 0.484 | 0.626 | 0.687 | +0.061 | +0.203 |
| grade III, mass in place, width available | 0.507 | 0.635 | 0.687 | +0.052 | +0.180 |
| grade II, mass in place, no width | 0.592 | 0.647 | 0.687 | +0.040 | +0.095 |
| grade I, mass in place, no width | 0.603 | 0.659 | 0.687 | +0.028 | +0.084 |
| the four scar states at grades I and II | 0.591-0.623 | 0.667 | 0.687 | **+0.020** | +0.064-0.097 |
| grade I, mass in place, width available | 0.630 | 0.671 | 0.687 | +0.016 | +0.057 |
| grade II, mass in place, width available | 0.651 | 0.676 | 0.687 | **+0.011** | +0.036 |

(at two years; the full curve is in the module. At five years every figure is about a third of this.)

**THE CEILING IS THE SAME IN EVERY STATE, 0.688 at two years and 0.205 at five.** With the cancer gone
what remains is other-cause death and the operation, so the ceiling is a property of the dog's AGE and
not of the tumour. That is the number that makes the rest of the table mean anything: the whole pot
over standard care is at most 22.7 points at two years and 9.5 at five, anywhere in the twelve.

**THE ASYMMETRY ANOTHER LINE FOUND DOES NOT REPRODUCE HERE, and the reason is structural.** There the
middle stratum had most to win, because the latest stage's patients die regardless and the earliest
stage's are already cured by surgery. **Here the prize falls monotonically with grade.** This line is
graded by HOW MUCH TUMOUR IS LEFT BEHIND rather than by how far it has spread, and its competing risk
is AGE rather than advanced disease, so there is no "dies regardless" stratum at the top end to bend
the curve back down. Worth saying plainly rather than reporting the pattern that was expected.

**WHAT IT SETTLES.** The state with most to win, +0.082, is **the same cell that does not close** --
grade III with the mass in place and no width. So the anatomy ceiling and the prize point at one cell
from opposite ends: it has the most to gain and it is shut by the tissue, and only about a third of
these tumours have a compartment to take. And the four scar states at grades I and II, which are four
of the six whose closure rests on a delay, have **+0.020 at two years**. The photodynamic element
stays out, now for a priced reason rather than a stated preference.

**44. TWO FAULT CLASSES SWEPT AFTER ANOTHER LINE HIT THEM, both clean here, one of them only because
of tonight's fix.** A harm figure sitting in the ledger attached to no agent, so the agent reads as
free of harm: structurally impossible here, since a `Harm` lives inside its `Agent`, and **no agent
now has zero serious harm rows** -- which was true only after the light-and-heat element was charged
earlier tonight, so the sweep confirms a fix rather than finding nothing. And a figure consumed by
nothing: 0 of 119. That second check is a SYNTAX search, which is exactly the weakness the other line
reported in its own orphan guard, so it is recorded as the weaker of the two and the consumer-style
checks (`elements_change_a_number`, `charges_are_declared`) are what actually carry the claim.


---

## 2026-12-31, pinning the prose to the code, and grading the bounds over the cells

**45. THREE NUMBERS IN THE CURRENT ANSWER HAD DRIFTED FROM THE CODE.** A correction travels to the
value the code consumes and not to the paragraph beside it. Checked against recomputed values rather
than against themselves: the worst organ load read **0.300** where the code produces **0.2977** across
all twelve states; the hardest state's spread figure read **0.104** against **0.101**; and the share
of the space inside the budget read **41 per cent in one sentence and 43 in another, in the same
block**. All three corrected. `report.numbers_the_record_asserts()` recomputes eleven load-bearing
prose claims and a test reads this file, finds each claim by a regex anchored on the sentence that
makes it, and fails both ways: if the code moves and the prose does not, and if the prose is edited
to a number the code does not produce.

One thing that fell out of writing it. The share of the space was being read as a MAXIMUM over the
twelve states, and a maximum over twelve noisy estimates is biased upward, which is the flattering
artefact this line keeps finding in its own inputs. It is now read **at the state that binds**, which
is also the state the record's sentence is about.

**46. EVERY SWEPT RANGE GRADED OVER ALL 31 VERDICT CELLS, not against whichever programme was
scored.** A programme is a SELECTION over the cells, so a range that flips no cell cannot change a
verdict under any selection: that is a proof over the space where "it did not change the programme I
scored" is one observation. The cells are 24 closure marks and 7 net-survival verdicts.

| swept range | cells flipped, low end | high end |
|---|---|---|
| how much the elements add up (THETA_RANGE) | **4** | 0 |
| the anthracycline's effect on spread | 0 | 0 |
| the killer-cell baseline | 0 | 0 |
| time to spread | 0 | 0 |
| death after spread | 0 | 0 |
| death after local recurrence | 0 | 0 |
| other-cause survival | 0 | 0 |

**Additivity is the only range that can flip a verdict**, it flips four, and it flips them at the LOW
end -- the direction that loses closures. That is the same statement this record already made in
words, "local closure depends on partial additivity", now with a count behind it and a direction.

**THE PROBE'S OWN HISTORY IS WORTH MORE THAN THE TABLE.** Its first version read the closure layer
alone and reported the four survival ranges as moving no cell. **That was a false negative produced
by the probe**, since those ranges act on the survival gate, which it never evaluated: the same
guard-shaped failure this family keeps generating, caught here only because the result looked too
clean. Both gates are in the cells now. The survival ranges still flip nothing, and the second time
the reason is real and is a property of the COMPARISON rather than of the ranges, which is the
correction recorded in the current answer above. Two limits stated rather than left implicit: this
probe reads the CENTRAL ESTIMATE, so a range that matters at the 95th percentile and not at the
median reads as flipping nothing -- which is exactly the case for the anthracycline prior, whose
widening was recorded for what it does to grade I spread's upper tail; and a range can carry a large
share of a figure's variance while flipping no mark, which is why the reliance distribution
(killer cells at 66.3 per cent of the spread result) is kept beside this and not replaced by it.

**47. THE REGISTRY ORDERING FAULT, now reported as itself.** Three guards in a row have been appended
below `GUARDS` while being added to it, and the module then fails to import on a NameError, so every
test errors at collection and none of them says "ordering". A test now asserts by AST that no guard
named in the registry is defined below it.


---

## 2026-12-31, a calibration target that only a test consulted, and three probes with controls

**48. THE ONE MEASURED CURVE WAS CONSUMED BY A TEST AND BY NO PATH THAT STATES AN ANSWER.** Checked
after another line found a correction written as a second function reporting beside the live one.
Nothing in this line is a parallel SCORER -- `holding_and_clearing` calls the same `local_failure` the
verdict reads, `headline()` computes every figure live and stores none, and the superseded blocks are
prose. **But `MEASURED_COMPARATOR_CURVE` was read by one test assertion and by nothing else**, which
is the same defect in a different place: the calibration target existed and no answer-producing path
consulted it. Now returned by `headline()` as `against_the_one_measured_curve`, so the gap travels
with the answer: 0.655 / 0.306 / 0.111 modelled against 0.85 / 0.43 / 0.18 measured, too harsh at
every point, and nothing tuned to close it. The arm check RAISES rather than quietly comparing two
cohorts. One stale number was also found in the package's own prose, where the record-pinning test
does not reach: `closure.py` said the electric-pulse agent fails at 0.407, which tonight's
recomputation superseded with 0.404.

**49. REPRODUCING A MEASUREMENT AS A CONSTRAINT ON AN INPUT, applied to all FOUR ranges with no
measured end -- not three.** The count was given to me as three and this line's own guard says four,
which the test caught. The answers differ and each is stated: **additivity CANNOT be bounded** by this
curve, for a structural reason worth keeping -- additivity needs two or more ratios to act on and the
comparator arm has one, the operation setting the base and radiation being the only ratio composed
onto it, so the curve is identical to three decimals from theta 0 to 1; **the anthracycline CANNOT**,
being absent from that arm, and is already bounded by a power calculation on its own trials rather
than by a sweep; **the killer-cell baseline CANNOT, and circularly** -- it IS the divisor of its own
outcome calibration, so asking the model to reproduce that arm asks it to reproduce the number it was
given; and **death-after-spread CAN, directionally**, which is the one that pays and is recorded in
the current answer above.

**50. WHICH ARM EACH INPUT MOVES, CLASSIFIED BEFORE THE CELL GRADE IS READ.** Six ranges flip no
verdict cell and that sentence means two different things. **Four move BOTH arms** (time to spread,
death after spread, death after local recurrence, other-cause survival), so flipping nothing is a
property of the construction -- both arms are drawn against one nuisance stream on purpose. **Three
move the programme arm alone** (additivity, the anthracycline prior, the killer-cell baseline), and
of those only additivity flips a cell, so for the other two "flips nothing" is a substantive statement
about their size rather than an artefact. None moves standard care alone and none moves neither.

**51. AND THE STRONG FORM OF HARMLESSNESS: POISON THE VALUE SO THAT READING IT RAISES.** A sweep
cannot distinguish "read and the answer does not depend on it" from "never read at all". Replacing
each range with an object that raises on use settles it as a fact about the code: **all five raise**,
so each is read and harmless rather than inert.

**EVERY ONE OF THE THREE PROBES WRITTEN TONIGHT WAS WRONG FIRST, in a different way, and each was
caught only by a control that had to come back the other way.** The cell grade read the closure layer
alone and called the four survival ranges inert. The share-axis guard scanned its own module and
matched its own prose. And this poison probe exercised only the Outcome builder, so it reported
death-after-spread as NOT READ **minutes after a sweep of that very range had visibly moved the
comparator curve** -- absence of RUNNING read as absence of READING. The fix is now in the shape of
the probes rather than in care: a positive control in EACH LAYER (the one-layer control is what
missed it), and a negative control, a name nothing reads, which must come back unread.

**52. DEFINITION OR SELECTION, asked of this line's maximum.** Two different things wear the word.
Inside one state the budget test is a DEFINITION and carries no bias: `passes` asks whether EVERY
organ is under budget in that draw, taking no maximum per draw. The upward bias found earlier was a
SELECTION one level up, across the twelve states, where the reported share was the most favourable
state's. That is why the fix was to read it at the state that BINDS and not to change the per-draw
test.


---

## 2026-12-31, Wes on the ceiling: the challenge is right in general and reversed here

**53. "THESE DISEASES ARE PART OF THE REASON WHY DOGS DON'T LIVE LONGER, SO 10 YEARS IS AN IMPORTANT
HOLD."** The objection is to using a population lifespan as the ceiling on what a cure is worth, since
cancer deaths sit inside that figure. It applies to this line: the life table is all-cause and the
correction for the overlap, `OTHER_CAUSE_MULTIPLIER`, was asserted at 0.7 to 1.0 rather than derived.
Derived now, from cause-of-death shares in the same primary-care data (via PubMed): neoplasia is 33.0
per cent of Rottweiler deaths plus 7.1 per cent mass-associated (PMID 29201384) and 15.8 per cent of
recorded-cause Boxer deaths (PMID 37259166). A neoplastic share of 16 to 40 per cent implies a
multiplier of 0.60 to 0.84, so **the top of the declared range, 1.0, is outside what the data
support** -- 1.0 charges the whole all-cause table to other causes, which is conservative about the
programme and assumes the answer about the value of a cure.

**But the direction of the error in this line is the opposite of the one feared, and that is the
finding.** Removing THIS tumour does not remove the rest of the class, so the competing risk must
retain every other cancer: all-cause times about 0.985, giving **0.645 at two years and 0.149 at
five**. The declared range's midpoint, near 0.85, is almost exactly the Boxers' whole-class share, so
**the 0.688 and 0.205 the record quoted were already a whole-class ceiling in a single-disease
calculation**, crediting this programme with deaths it cannot prevent. The correction owed therefore
makes the ceiling LOWER, not higher.

**WES'S PREMISE, QUANTIFIED.** If the whole class of these diseases were closed, five-year survival at
the hardest state goes from 0.149 to 0.301 at the Rottweiler neoplasia share and 0.348 counting
mass-associated deaths: it roughly doubles. That is the number behind his statement, and it is large.
It is also a statement about twenty-two lines and not about this one, which is why the record now
carries both ceilings with the assumption each makes written beside it.

**THE DECISION IT WAS SUPPOSED TO RE-OPEN SURVIVES.** The photodynamic element was left out because
the four scar states it closes at grades I and II are worth +0.0195 of two-year survival. On the
corrected risk they are worth +0.0162 and the biggest prize anywhere falls from +0.082 to +0.074, so
it buys less than before. A decision that survives a corrected input is worth more than one never
tested, and this one moved in the direction that confirms it.

**ALSO SETTLED FROM THE SAME MESSAGE, with nothing owed here.** Ten years means ten years ALIVE and
not eradication under another name: this line's quantity is already a residual probability read
through a survival curve with four competing risks, so the horizon is read in survival. Compartment
replacement and castration are out as closures everywhere: neither appears in this catalogue. The
mechanism point that removing a cause of death hands back an AREA BETWEEN CURVES rather than a share
of deaths is already how this layer reports -- every figure above is a survival probability at a named
day, never a count of deaths redistributed.

**54. AND A HOISTING CHECK, after another line found a term computed once per route while the filter
ran inside the loop.** Nothing here is hoisted: every element of the programme was dropped in every
state where it is given and the answer moved, with two declared exceptions that are the model being
right -- an intention to take a margin changes nothing where no width is available, because the base
is read from the cut-through arm whatever the plan says, and where the exact combination was MEASURED
the anchor outranks any composition, so an element outside the anchor cannot move it.


---

## ON HOLD from 2026-12-31 19:06 UTC, by Wes: "focus on the original 3 lines, put others on hold"

**STATE AT THE PAUSE: nothing is part-done.** 211 tests pass, the branch is pushed, and the three
figures at the top of this file (the twelve-state counts, the in-budget share and the worst organ
load) are produced by the verdict path and pinned to it by a test that fails both ways.

**ONE NAMED OPEN ITEM, with its method written down so it does not have to be rediscovered.**

**THE TEN-YEAR GAIN MUST BE THE AREA BETWEEN THE TWO SURVIVAL CURVES, NOT A PROBABILITY GAP AT A
POINT.** Everything in this file prices a cure as a difference in the share alive at two years and at
five. That is the wrong quantity for a ten-year question, and the reason is mechanical: **removing a
cause of death does not hand back its share of the deaths as extra years, because the dogs saved then
die of something else.** The gain in LIFE is the area between the curves, integrated to the horizon.
It matters here rather than being a technicality, because canine cancer mortality peaks where the
survival curve is steepest, around eight to eleven years, and the dogs in this line start at 10.6.

What to do when the hold lifts, in order:

1. Integrate `survival_curve` to 3,650 days for the programme, for standard care and for the
   cancer-gone arm, and report **dog-years gained** per state, beside the point figures rather than
   instead of them. The curve already runs to 1,825 days; extending it needs the life table past age
   15, which `LIFE_TABLE` does not have and which is the one input to source first.
2. **A CONSEQUENCE ONLY, never a bound on the goal (added 19:24).** Under the age ruling the
   dog-years figure may be reported and may not be used to rank states or to price an agent out,
   which demotes the life table past age 15 from the first input to source to a low-priority one.
   Expect the ranking of states to change nonetheless, which is worth knowing even though it may no
   longer be acted on: on another line this reversed the ranking of strata, and a wide two-year gap
   in the most advanced stratum bought under one extra year. In this line the states with the biggest
   two-year prize are the grade III ones, whose dogs are also the ones dying soonest, so the states
   that look best now are exactly the ones most likely to shrink.
3. Re-read the photodynamic decision against dog-years rather than points. It has now survived two
   pricings (+0.0195 then +0.0162 of two-year survival in the four states it closes) and this is the
   third and the most demanding.

**AND THE FIGURES THAT ARE ALREADY SUPERSEDED, so nobody quotes a contaminated ceiling.** The ceiling
of **0.688 at two years and 0.205 at five is a WHOLE-CLASS ceiling** reported in a single-disease
calculation, as the current-answer block above now records. For this programme alone the competing
risk retains every other cancer and the ceiling is **0.645 and 0.149**. Both are point figures and
both are superseded in kind by the area calculation above, not only in value.
