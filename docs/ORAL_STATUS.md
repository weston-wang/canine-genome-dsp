# Oral line — status

**Read the current position first.** Everything below it is a dated record, oldest last. An
append-only record whose latest entry is at the end reads as its oldest entry, which is a mistake
another line of this project made and corrected.

Branch `project/oral`. **No pull request exists, on purpose:** the line branches stay independent of
`main`, which is the standing decision behind PRs 3, 4 and 5 being closed unmerged. Do not open one.

---

## CURRENT POSITION (2026-12-31, latest — supersedes the block below it)

### THE BAR WAS RESET (Wes, 2026-12-31) — read this before any figure on this line

*"you are thinking statistics, im thinking if you remove that as a failure mode, and start introducing
anti aging things, 20+ is probably much more possible right"*, then *"ok so anchor everything on that"*.

**The bar is no longer ten years alive. It is that the disease is removed as a failure mode,
permanently, with the dog surviving the treatment.** Recorded in `CLAUDE.md` under "THE BAR, RESET".

- **Holding earns nothing at all**, rather than earning a short horizon.
- **Durability is judged by whether the tumour can come back**, not by how long a dog is observed.
- **The years the dog then lives belong to the anti-ageing side**, not to this search.

**WHAT THIS MEANS FOR THIS LINE.** The bar is now the **clearing claim and the toxicity gate, and
nothing else**: the primary at **53 per cent** of draws and a lung deposit at **22 per cent**, against
the **8.20 log10** needed, with the whole-course gate passing and binding on the jaw at 0.749. The
**prize table at two, five and ten years is no longer answering the bar** and is withdrawn as a
headline — including the extrapolated ten-year row. What it is still good for is the question Wes asked
about canine lifespan, which the cause-deleted life table answers.

**HIS PREMISE IS CORRECT AND IS CHECKED RATHER THAN ASSUMED.** Survival is the exponential of minus the
cumulative hazard, so anything that scales the hazard enters multiplicatively. Removing this class of
disease is worth **+1.47 years** at today's ageing rate and **+2.12 years** if the rest of the hazard
were cut to a third, where mean age at death reaches **19.0 years**. The gains **compound rather than
add**, which is exactly his argument, and 20+ stops being out of range. The anti-ageing factors in that
check are **illustrative and ungraded**: no canine anti-ageing hazard ratio is cited anywhere here, so
what is demonstrated is the shape of the interaction and not any dog's lifespan.
`oral_net_survival.do_cancer_removal_and_slower_ageing_compound`.

**WHAT THIS LINE NOW OWES WHEN THE HOLD LIFTS: the day the last cancer cell is gone, inside the
documented dosing window, per closing route.** Spleen reports 97.5 per cent of cured dogs reaching zero
before its last dose on day 843; lymph node reports days 44 to 70. Only the three agents here whose
endpoints show cells were **lost** — wide excision and both caninised checkpoint antibodies — can
support such a figure, and the 0.89 log10 that a shrinkage endpoint licenses is 11 per cent of the
distance needed, so the figure will rest on the operation plus a rate extrapolated past its measurement
window. That has to be said on its face. `docs/ENDPOINT_PERMISSION.md`.

---


### AGE IS NOT A FACTOR IN THE SEARCH (Wes, 2026-12-31) — read this before the prize table

*"dont look at age as part of this, im saying that shouldnt be a factor in our search from the
getgo."* Barred on this line and every other, as **rule 16** in `CLAUDE.md`:

- bounding what a cure is worth by how long the dog would otherwise have lived;
- deprioritising a stage, stratum or site because its dogs are old;
- any argument that a ten-year horizon exceeds the natural lifespan of a dog that presents late.

**The ten-year bar stands as stated and the search is run as if the dog has the time.** So the prize
table below is **withdrawn as a ceiling** and kept only as a measurement; its `alive_if_cured_today`
multiplier and the stage prize-ceiling column may not be quoted as bounds on anything. The ten-year
caveat keeps the half that is a statement about the fitted range of the curve, which is a fact about
the data, and drops the half that compared 21.4 years against the oldest dog on record, which is the
barred form. Marked in code with `WITHDRAWN UNDER RULE 16` rather than deleted, and pinned by two
tests so neither half can drift back.

**ONE NUMBER, TWO USES, AND ONLY ONE IS BARRED.** Measuring what removing this class of disease
*returns* — mean age at death 11.73 to 13.00 years, about **1.27 years** — answers Wes's own question
and stands. Using it as a *ceiling* on what a cure may be worth is withdrawn.

**WHAT IS UNTOUCHED:** treatment mortality and the whole-course toxicity budget, computed in the real
animal, because the therapy cannot kill the patient. Those are facts about what the treatment does to
the dog, not about what the dog had left. The log-kill arithmetic is untouched too.

---


**ON HOLD at Wes's instruction** ("focus on the original 3 lines, put others on hold until you solve
those again"). Stopped at a clean point: everything below is computed, tested and pushed.

**THE ANSWER AS IT STANDS.** Seven agents that **all exist today for a dog** eradicate the primary in
**53 per cent of draws at stage II** — fewer than one tumour cell left inside the dosing window — and
the programme is **survivable**, binding on the jaw at 0.749 of a budget of 1.0. A lung deposit is a
different answer at about **22 per cent**, and that asymmetry is the line's result: four of the seven
cannot act outside the primary at all, and fifteen of nineteen dogs treated by surgery alone develop
lung metastasis. `oral_closure.CLOSING_PROGRAMME`.

**ERADICATION AND TEN-YEAR SURVIVAL ARE REPORTED AS TWO CLAIMS, NOT ONE.** Ten years means ten years
alive. Eradication means fewer than one cell left. The log-kill arithmetic behind the second is
untouched by anything in this block.

**THE CIRCULAR COMPARATOR, AND THIS IS THE CORRECTION THAT MATTERS MOST.** Wes, 2026-12-31: *"no all
of those hold, i believe these diseases are part of the reason why dogs dont live longer, so 10 years
is an important hold."* He is right and the earlier ceiling assumed its own conclusion. The prize had
been priced against an **all-cause** canine lifespan of 11.23 years, and cancer deaths are **inside**
that figure — 27 to 33 per cent of canine deaths and about **a third of the hazard at the ages that
decide life expectancy**. Replaced by a **cause-deleted life table**: a Weibull fitted to the published
quartiles and median of age at death (8.9 / 12.0 / 14.2 years, 5,095 deaths among 102,609 owned dogs,
PMID 24206631), with cancer's hazard removed above a swept onset age at a swept share (27.0 per cent of
15,881 deaths, PMID 21029096; 28.2 per cent in a 2,771-dog breed cohort, PMID 39682384; the age
structure from 74,556 deaths, PMID 21352376). Age at presentation 11.4 years, measured in 338 cases
(PMID 11105949), in breeds that are mid-sized and long-lived rather than giant.

**HIS CLAIM, TESTED RATHER THAN ASSUMED: SUPPORTED, AND SIZED.** Deleting cancer moves mean age at
death from **11.73 to 13.00 years**, so this class of disease costs the canine population about
**1.27 years** (5–95 per cent: 1.10 to 1.43). The qualification belongs on the same line and is not a
hedge: a dog saved from cancer at eleven dies of something else at twelve or thirteen, so the gain is
the **area between the two survival curves** and is far smaller than the share of deaths. Quoting
27 per cent as though it were 27 per cent of lifespan would overstate the prize several times over.
`oral_net_survival.is_this_cancer_part_of_why_dogs_do_not_live_longer`.

**THE CORRECTED PRIZE.** Per-dog remaining life at presentation, drawn from the cancer-free curve:
median **3.84 years**, 5–95 per cent **0.39 to 9.96**. Standard care against an outright cure:

| horizon | standard care | cured | prize | superseded figure |
|---|---|---|---|---|
| 2 years | 0.069 | 0.735 | **+66.6 points** | +76.4 |
| 5 years | 0.000 | 0.370 | **+37.0 points** | 0 |
| 10 years | 0.000 | 0.050 | **+5.0 points** | 0 |

**TWO ERRORS WERE COMPOUNDING AND BOTH ARE FIXED.** The five- and ten-year rows read zero because of
the circular ceiling **and** because this line had fed an **epistemic** band (how uncertain the *mean*
residual life is, 4.17 to 4.52 years) in as if it were **aleatory** variation (how long *this* dog
has, which spans years). That made every dog identical and turned a share of dogs into a step
function. The per-dog draw is now an inverse transform on the cause-deleted curve.
`oral_net_survival.draw_cancer_free_remaining_years` says why mixing them is the same mistake as
reading a Monte Carlo sweep share as a per-dog cure probability.

**THE TEN-YEAR ROW IS AN EXTRAPOLATION AND IS LABELLED ONE.** It is no longer zero, which is a real
change, but it is the tail of a fitted curve and not a count of dogs. The fit was set by quantiles
spanning 8.9 to 14.2 years, so anything past about 15 years is beyond the data that set it, and a
Weibull's right tail is fatter than canine mortality at extreme age. Ten more years from a
presentation at 11.4 means reaching 21.4, against a maximum age at death of 23 years 5 months observed
once in 15,881 deaths. Reported rather than tuned away, because tuning a fitted input until an
unwelcome number disappears is the move this project forbids. **The two- and five-year rows sit inside
the fitted range and are the sound ones.**

**THE IMMUNE-AGEING PENALTY WAS A DOUBLE COUNT AND HAS BEEN TAKEN BACK.** All four immune agents here
are credited from outcomes **measured in dogs of this disease**, so whatever immune ageing those dogs
had is already inside their survival figures; charging a shortfall on top counted it twice. The test
is whether the trial cohort is the same breed and age as the dog modelled, and here it is so **by
construction**: enrolment required naturally occurring disease of this kind, and this disease presents
in a dog's eleventh year, so the cohort **is** the patient population. What survives is real but
**symmetric** — an individual dog differs from the cohort mean in both directions — and is carried as
a centred multiplier of the same width. The one-sided ceiling is kept for the eight agents whose rates
come from a young animal, a cell line or another species. A grade check refused the first version of
the direction label, correctly. `oral_agents.CREDITED_FROM_A_CANINE_CLINICAL_OUTCOME`.

**SIX ESCAPES WERE SCOPED TO WHERE THEY WERE MEASURED RATHER THAN TO WHAT THEY ARE ABOUT.** A property
of the tumour cell travels with the tumour cell; a property of the organ does not. Three were scoped
to the standard radiation field, which is a property of the **treatment plan**; one had the inverse
omission, scoped to distant sites as though a primary contained no quiescent cells. Rescored at every
occupied site: **957 cells with 848 closed and 109 open became 1,094 cells with 985 closed and the
same 109 open.** A skipped cell is neither closed nor open, so the old count was **short, not
flattering** — the opposite direction from most corrections here. `oral_escapes.PLACE_OR_CELL`.

**DO NOT QUOTE, superseded:** 19%, 3%, 57.4%, 52.6%, **35%** (which charged the immune double count),
the 76.4-point two-year prize, the 11.23-year all-cause ceiling, and any statement that the five- and
ten-year rows are zero.

**STILL OPEN:** the plain-language report; harm entries for the ten agents charged nothing and the nine
charged by proxy (none in the reported programme); a rule-3 ported/adapted/skipped inventory; the
12-state sweep comparing open-cell counts. Endpoint screen written up portably in
`docs/ENDPOINT_PERMISSION.md` for the other lines.

---

## CURRENT POSITION (2026-12-31, late)

**THE ANSWER AS IT STANDS.** A programme of **seven agents that all exist today for a dog** clears the
primary in **35 per cent of draws at stage II** and is **survivable**, binding on the jaw at 0.749 of a
budget of 1.0, inside budget on every organ in 68 per cent of the space. The agents: wide excision,
radiotherapy 6 Gy x 6, microwave hyperthermia as a radiation adjunct, the CSPG4 DNA vaccine by
electroporation, the licensed tyrosinase DNA vaccine, caninised anti-PD-1 and caninised anti-CTLA-4.
`oral_closure.CLOSING_PROGRAMME`.

**A lung deposit is a different answer: about 10 per cent at stage II.** Four of
the seven agents cannot act outside the primary at all, and fifteen of nineteen dogs treated by surgery
alone develop lung metastasis. The compartment the dog is lost from is the one this programme is
weakest in. That asymmetry, not the headline, is the line's result.

**EVERY AGENT IN IT IS PRICED WITH ITS OWN MEASURED HARM FIGURE** — no proxy, no class assumption,
nothing unpriced. Two were charged nothing until asked, and both figures were in papers this line
already cited. The caninised anti-CTLA-4 antibody now carries **liver 2 of 12 and kidney 1 of 12** from
a trial of this exact combination (PMID 40463388); the licensed tyrosinase vaccine carries **0 of 58
systemic reactions** (PMID 22126691), entering at 0.85 per cent rather than zero because a zero
numerator over a finite denominator is not zero risk. Pricing them cost the programme 0.777 to **0.682**
of the space inside budget and added two organs the line had never charged an immune agent for. It still
passes, which is a different statement from not having checked.

**WHY IT FELL FROM 52.6 TO 35.** The dog's own immune competence is now a property of the PATIENT
rather than one escape route among thirty-nine, and all four immune agents in this programme need the
dog's own T cells. At full competence, which is the model as it stood, the primary clears in 52.7 per
cent; swept over a competence of 0.50 to 1.00 it clears in 35.1, and at 0.50 in 17.1. The lung moves
21.5 to 10.4. This is the largest single correction on this line and it is the honest headline, because
**this is a disease of a dog's eleventh year, so the patient is old by definition rather than by
chance.** Named as a dominant unknown and swept, not chosen.

**SUPERSEDED, and listed so that nothing below reads as current:** the 3 per cent clearance figure, the
19 per cent figure before it, the 57.4 per cent figure that double-counted one kill measurement, the
52.6 per cent figure that assumed a fully competent immune system, and any statement that the
programme's strength can be raised by adding vaccine or oral chemotherapy. The
last of those is settled: every time-derived agent on this line is capped at stopping growth, at the
ceiling of its own ratio, so the growth-rate deficit cannot be bought from any of them at any dose.

**THE CEILING IS THE DOG, NOT THE TUMOUR, and this reframes the whole line.** This disease presents in
a dog's eleventh year, and life expectancy at age 0 in 30,563 UK companion dogs is **11.23 years**. So a
dog at diagnosis is at or past the population mean lifespan, and **a ten-year durability test asks for
more life than the dog has, whatever the tumour does.** Priced
(`oral_net_survival.what_a_cure_is_worth`), with remaining natural life swept 1.5 to 4.5 years:

| | alive under standard care | alive if the tumour were gone outright | the most any treatment can win |
|---|---|---|---|
| 2 years | 6.9% | 83.3% | **+76.4 points** |
| 5 years | 0% | 0% | 0 |
| 10 years | 0% | 0% | 0 |

**So on this line a cure and a ten-year survival are different claims, and the clearing figures answer
the first: fewer than one tumour cell left inside the dosing window.** This is not a licence to soften
anything — the log-kill arithmetic for getting below one cell is untouched by it, and the conservative
ten-year test was chosen precisely so that it could not be gamed. It is the reason the reachable
statement here has always been written as *no recurrence for the rest of the dog's life*. Read the five-
and ten-year rows carefully: the cured arm is zero **by construction of the prior**, whose upper bound
is 4.5 years, rather than by measurement. What is a finding is the **two-year row, where the prize is
large**, and the ordering: the dog's lifespan binds before the tumour does. Still owed: a
**stage-stratified** survival cohort, without which the prize cannot be split by stage — and the split
is what would say whether the stage III rows are worth the effort they get.

**WHAT THE 35 PER CENT RESTS ON, stated precisely.** Three of the seven agents have endpoints that show
cells were **lost** rather than merely stopped, which four other lines of this project cannot establish
for any agent: the operation, because the cells leave the dog, and both checkpoint antibodies, because a
measured reduction in tumour volume cannot be produced by an arrest. **But a shrinkage endpoint licenses
a FLOOR on the depth and never a value**, because a volume response bottoms out at the imaging floor: on
this line the deepest kill such an endpoint can witness is **0.89 log10**, from a presenting 0.99 cm
lesion down to the smallest detectable 0.5 cm, which is **11 per cent of the 8.20 log10 needed to
clear**. Everything above that floor is a rate extrapolated past the window it was measured in —
defensible as a derivation, graded DERIVED and not MEASURED, and not witnessed by the endpoint. What
survives as a real distinction is **direction**, not depth.

See the final dated sections for the corrections behind these numbers and the axes they rest on.

---

## POSITION AS OF EARLIER THE SAME DAY (superseded in the figures above)

**The case under analysis** is primary oral and mucosal malignant melanoma of the dog, staged I–IV,
in a patient assumed to be found early. Site, escape and agent tables are all scoped to it.

**The goal, in the only form that is reachable.** Ten years is a *conservative test for cure*, not a
prediction of ten more years of life. The reachable statement is **no recurrence for the rest of the
dog's life**. This matters more here than on most lines, because the disease arrives in a dog's
eleventh year, so a ten-year horizon measured from diagnosis asks for more life than the dog has
whatever the tumour does.

**The verdict is a conjunction, never a probability.** `oral_closure.conjunction(state)` returns
every site row's mark, the open-cell count, and a finite list of conditions each with a computed
status and the function that computes it. No probability of reaching any horizon is computed on this
line at all. Shares that appear beside a condition are *robustness* of that condition — statements
about the inputs, never about a dog.

**One comparison decides this line.** Everything else is downstream of it:

| quantity | value |
|---|---|
| growth bar, stage II | **0.0417 / day** |
| continuous kill the whole exists-today programme supplies | **0.0210 / day** |
| the deficit | **0.0206 / day** — almost exactly half the bar |

**Holding and clearing are different verdicts and only one of them is available.** Nothing holds:
no programme out-kills the tumour's growth as a rate, at any site. So the question is whether the
cells run out inside the roughly two years the agents are actually given — a log-kill subtraction,
not a rate comparison. At the primary, stage II:

| programme | net per day | logs needed | logs delivered | clears |
|---|---|---|---|---|
| wide excision + radiation | −0.0421 | 8.22 | −4.32 | **0.001** |
| + CSPG4 electrovaccination | −0.0207 | 8.23 | +2.44 | **0.019** |
| + microwave hyperthermia | −0.0206 | 8.22 | +2.72 | **0.029** |

The programme delivers about **nine logs of kill and loses about six and a half to regrowth**,
because its continuous kill is half the bar. That is the whole of the problem, stated as one number.

**What closing the deficit is worth** (`oral_search.what_the_deficit_buys`, a sensitivity):

| extra continuous kill | clears |
|---|---|
| none | 0.030 |
| 0.005 / day | 0.135 |
| 0.010 / day | 0.289 |
| 0.015 / day | 0.448 |
| **0.021 / day (the deficit)** | **0.578** |
| 0.030 / day | 0.730 |

Smooth and steep rather than a cliff, so a partial answer is worth having. Note that closing the
deficit **does not clear every dog**: the requirement was computed at the median of two quantities
that both vary between dogs, so the dogs whose growth is fast *and* whose burden is large still lose.

**The first thing to try costs nothing and needs nothing built.** Drop carboplatin. It already fails
this line's marrow budget at full dose (load 2.047, passing only at the trial's own 0.67), its
contribution is a pulse rather than a rate, and it is the only marrow-spending agent in the
programme. Dropping it converts the whole marrow budget into room for something continuous, which is
what the deficit is made of. The organs the programme has already spent are computed, not listed:
**JAW 0.751, CIRCULATION 0.576, MUCOSA 0.549** — the marrow is free.

**What is genuinely open** — run `oral_audit.failing()`; this list is exactly what it returns:

1. Ten near-future agents carry a kill and are charged **no harm at all**. The gate
   `no_reported_programme_rests_on_an_unpriced_agent` refuses any verdict resting on one, so the debt
   is visible and cannot be spent — but it is a debt.
2. Eleven agents' harm is charged under **another agent's entry**, so the two cannot be priced
   independently. Two borrow in the flattering direction.
3. `ANTIGEN_PRESENT` has **no supplier and can have none**, because expressing an antigen is a
   property of the tumour. An agent that *induces* expression would fill it; hypomethylating and
   histone-deacetylase agents are documented to, and are unassessed here.
4. **NKG2D ligand shedding** can never be seen to bind, because every natural-killer agent in the
   catalogue also acts through T cells. A catalogue gap, not a disease finding.
5. **Naked antibody and sanctuary delivery** are absent from the model with no reason recorded.
   Neither is excluded; both are unscreened.
6. Four inputs have **no basis in any species**, declared and swept. The attenuation factor is the
   load-bearing one.

**What may not be reported as open again** — run `oral_audit.wrongly_reported_as_gaps()`. Seven items,
each graded with its reason: the growth rate (DERIVED), immune access to bone (TRANSFERRED), the
vaccine's contested benefit (a finding, not a gap), hyperthermia's radiosensitisation (TRANSFERRED,
and worth a quarter of a log), the vaccine's toxicity (DERIVED from zero events in 94 dogs), the four
levers never having been trialled together (a re-grade against demonstration), and the absence of a
clearance-depth measurement. If one of these looks open, the move is to say **which code path would
have to change**, not to re-list it.

**Why no published outcome in this disease can test clearance depth.** Of four measured anchors, two
are circular by construction, the third named a term that turned out to be worth 0.25 log, and the
fourth asks the survival module's question. Every endpoint in this literature is read off an
examination or an image, and the smallest findable lesion holds about ten million cells, so
"disease-free" means *too small to find*. Adding depth until the anchors move would be tuning an
input to force a closure. Recorded at
`oral_closure.EVERY_MEASURED_OUTCOME_IN_THIS_DISEASE_IS_DETECTION_LIMITED`.

**Scale.** 47 site rows (36 occupied), 39 escape routes, 957 route-by-site cells, 29 agents across 23
modality classes, 191 sources, 213 tests.

---

## Record

### 2026-12-31 — the line was opened, and what was removed from it

Branched from `project/spleen`, which carried that line's whole analysis and, because that branch had
been merged with the histiocyte work, a second line's. **154 files of two other diseases were removed
before any modelling landed on top.** Kept only what imports no disease module and holds no disease
constant. An AST import fence on every `oral_*` module enforces it and a planted import proves the
fence fires.

The useful half of that: the gates, the optimiser and the site machinery **could not be kept as
files**, because each is fused to its disease's drug table, cohorts and organ axes. "Inherit the
machinery, never the numbers" is a re-implementation instruction, not a file-copy one.

### 2026-12-31 — enumeration

47 site rows and 39 escape routes, built independently rather than from the literature the immune side
had been written from. That audit is what found the ledger had **no route against the natural killer
cell** at all, and added the macrophage burden limit and the response-versus-clearance gap.

### 2026-12-31 — the dosing window

Of 29 agents exactly **one** is still being given at ten years, and it carries no kill. Converting a
published time ratio into a continuous kill assumes the agent never stops; read as a postponement it
is eleven times smaller for the vaccine at ten years. Neither reading is uniformly conservative — they
cross at H = T × t_observed — so the minimum is taken draw by draw. This is why the question became
extinction inside a two-year window rather than depth.

### 2026-12-31 — net survival

Scored against **standard care** (594 days after curative-intent excision), not the untreated floor
(93 days), because a programme scored against no treatment passes on a sixth of the benefit. Weibull
shape fitted at 4.21 from the only two-point anchor in this disease; swept to 1.0 as a named
divergence. The constraint that fell out: **25 electroporation anaesthetics are 1.4% treatment
mortality in a physical-status 1–2 dog and 28.5% in a compromised one** — the same schedule, twenty
times apart. So the vaccine supplying most of the continuous kill is inadmissible in exactly the
late-stage dogs who need it most, and a non-anaesthetised route for the same antigen is a search
question rather than a reason to drop the class.

### 2026-12-31 — the closure engine, and the three faults it found in the ledger

A closure may not rest on a mechanism its own escape removes. The check is computed independently of
the filter it checks, and it found: presentation loss scored against the **T-cell effector** rather
than the **MHC class I link**, which deleted the engager and the CAR — the two agents whose purpose is
MHC-independent recognition; two antigen routes breaking the **generic** antigen link, which this
disease's own data deny and which deleted every polyclonal agent; and interferon dependence, which
belongs to **PD-1 blockade alone** and not to T cells generally, so not to CTLA-4, the vaccines or the
engager. The general form: **a route must name the narrowest thing it removes.** Named too broadly it
denies closures the biology permits; too narrowly it credits closures the biology forbids. Both halves
were live in one ledger.

### 2026-12-31 — the agent that carried a kill and was charged nothing

A check that every kill-carrying agent also carries a sourced harm entry found the **CSPG4 vaccine**
charged nothing — the one agent producing a clearing result. **Its safety figures were in the same two
papers as its benefit**, and in the 80-dog trial safety was the *primary* objective. Charged as a
Jeffreys posterior on zero events in 94 dogs, per course. **The headline survived the check**, which
is a different statement from never having made it.

### 2026-12-31 — the paired growth draw, which cut clearing sixfold

Clearing fell from 0.186 to 0.029 on two corrections. One growth rate for every dog predicts that no
dog is ever free of disease, because a share of dogs clearing can only come from dogs differing. And a
kill derived as k = g(1 − 1/T) is subtracted from a bar that *is* g, so drawn independently a fast
tumour's drug was scored against a slow tumour's growth and part of the space had tumours shrinking
when they cannot. One growth draw now feeds both. A test asserts the net can never be positive, and
another asserts that unpaired draws *do* make some tumours shrink, so the fix cannot be quietly
reverted.

## 2026-12-31, late: the programme that clears and survives, and two corrections that made it honest

**THE CURRENT ANSWER, which supersedes the 3 per cent clearance figure above.** A programme of SEVEN
AGENTS THAT ALL EXIST TODAY FOR A DOG clears the primary in **52.6 per cent of draws at stage II** and
passes the whole-course toxicity gate, binding on the JAW at 0.751 of a budget of 1.0, with every organ
inside budget in 77.7 per cent of the space. The agents are wide excision, radiotherapy at 6 Gy x 6,
microwave hyperthermia as a radiation adjunct, the CSPG4 DNA vaccine by electroporation, the licensed
tyrosinase DNA vaccine, and caninised anti-PD-1 and anti-CTLA-4 antibodies. No near-future agent and no
theoretical agent is in it. It is recorded as `oral_closure.CLOSING_PROGRAMME`, and the form it is
actually given in, which is what the gate prices, as `CLOSING_PROGRAMME_AS_GIVEN`.

By stage and site, which is the result rather than the headline:

| | primary (mandibular gingiva) | a lung deposit |
|---|---|---|
| stage I | clears 78.4% | clears 38.1% |
| stage II | clears 52.6% | clears 24.1% |
| stage III and IV | clears 31.2% | clears 10.3% |

**THE ASYMMETRY IS THE FINDING.** The primary is reachable by four agents that cannot act anywhere else
(the operation, the radiation, the heat and the electroporation), and the lung is reachable by none of
them. Fifteen of nineteen dogs treated by surgery alone develop lung metastasis, so the compartment the
dog is lost from is the one where this programme is weakest, and no amount of local intensification
moves it.

**CORRECTION 1: ONE KILL MEASUREMENT WAS BEING CHARGED UP TO FIVE TIMES.** Five agents share two kill
inputs. A single T-cell rate of 0.0512 per day in a responding dog is carried by the interleukin-12
electrotransfer, the PD-1 antibody AND the CTLA-4 antibody, and one engager rate is carried by both the
engager and the CAR. Summing the agents added the same measurement again for each one. The programme
first read as clearing 57.4 per cent, and it got there by adding 0.0512 to 0.0512 for two antibodies
whose rate is one number. Corrected, the rate enters ONCE per measurement and the responder fractions
compose as independent chances of responding, which is mechanistically right: both antibodies relieve a
brake on the same effector, and a second checkpoint agent does not make a T cell kill twice as fast, it
makes more dogs respond. The second antibody still earns its place (0.275 to 0.473 at stage II) but on
the responder fraction, not on a doubled rate. `_one_rate_per_measurement`, guarded by
`test_one_measurement_is_charged_once_however_many_agents_carry_it`.

**CORRECTION 2: AN ARREST CANNOT REVERSE GROWTH, AND ON THIS LINE THE CAP IS MEASURED RATHER THAN
ASSUMED.** An agent whose only evidence is a time ratio T removes the fraction (1 - 1/T) of growth. For
one such agent the rate and arrest readings coincide; for two they do not, and adding them let four
arrest-only agents shrink the tumour in 58 per cent of draws, which is physically impossible. Arrests
now compose multiplicatively and are floored at zero growth. The question the ceiling raises is whether
the evidence forces it, and `oral_agents.every_time_derived_agent_is_capped` answers it from the trials:

| agent | ceiling of its ratio | control interval | largest gain the trial supports | dosing period | verdict |
|---|---|---|---|---|---|
| carboplatin | 1.35 | 180 d | 63 d | 105 d | capped |
| temozolomide | 1.86 | 110 d | 95 d | 140 d | capped |
| CSPG4 vaccine | 2.65 | 180 d | 297 d | 730 d | capped |
| tyrosinase vaccine | 1.25 | 180 d | 45 d | 730 d | capped |

A treatment that merely stops growth postpones the endpoint by at most the time it is given. Every one
of these four gains LESS than its own dosing period, at the CEILING of its ratio rather than at its
median, so a stall explains all of them and none can carry an uncapped kill at any dose. That is why
the reported programme is built on the checkpoint antibodies rather than on more vaccine: the missing
0.021 per day of growth-rate deficit cannot be bought from any time-derived agent, and the five agents
whose kill is measured another way are the only ones that can buy it.

**THE AXES THE CLEARING FIGURE RESTS ON, enumerated from what is SWEPT rather than from what this
record lists** (`oral_closure.axes_the_clearing_figure_rests_on`). Of 90 swept inputs, 8 move the figure
and 80 are inert in it. Ranked by how far the answer moves when each is pinned at its median:
residual cells after clearance 0.038 (ASSUMED), the T-cell kill rate 0.031 (DERIVED), the detectable
diameter 0.018 (DERIVED), cell density 0.017 (TRANSFERRED), radiation log kill 0.013 (DERIVED),
hyperthermia's increment 0.010 (TRANSFERRED), the checkpoint responder fraction 0.009 (MEASURED) and
surgery's log kill 0.008 (DERIVED). **No single axis carries the answer**, and the largest is the one
input in the list with no anchor in any species.

**AN UNSOURCED LITERAL IS SETTLED MORE CHEAPLY BY TESTING IT THAN BY SOURCING IT.** The audit called the
attenuation factor the load-bearing one of the four inputs with no basis. Measured
(`where_the_attenuation_factor_binds`), it is load-bearing in the ROUTE LEDGER and inert in the CLEARING
FIGURE: held at the weak end of its sweep the ledger reads 283 open cells of 957 against 108 at the
strong end, while the clearing share is 0.526 at both ends and as swept. Sourcing it would change which
routes read open and would not move the headline. The numbers are recorded and tested so that a later
change making it load-bearing in the clearing figure fails rather than inheriting this pass.

**A FAULT IN THE CALLER, NOT THE GATE.** The first version of the programme-as-given passed counts of 6
and 8 to charges that are priced PER COURSE, charging the whole radiation course six times and putting
mucosa at 3.305 against a budget of 1.0. The `repetitions` function exists to stop exactly that
compounding inside the gate; the mistake was made in the caller instead. Every count in a programme is
now 1 unless a genuinely separate course is given, and the repetition that is real, the anaesthetic
count, is charged as its own per-episode term.

**Tests:** 53 agent tests, 41 closure tests, 182 in the fast suite, all passing. The closure suite takes
about six and a half minutes.

### Addendum, same day: the two agents in the reported programme that were charged nothing

The programme above first rested on a **proxy charge**. Three immune agents resolved to one entry, the
caninised anti-PD-1 antibody's, and because the gate deduplicates charges by entry name, the CTLA-4
antibody and the licensed tyrosinase vaccine were **free in every programme holding all three**. That is
the defect the mast cell line found five instances of, and the rule it produced holds here too: the
missing harm figure is usually in a paper the line already cites, sometimes in the same table as the
kill.

**The CTLA-4 antibody.** According to PubMed, Maekawa and colleagues (2025, PMID 40463388,
[DOI](https://doi.org/10.3389/fimmu.2025.1570717)) developed the caninised anti-CTLA-4 antibody ca1C5
and ran it as salvage therapy **with** the anti-PD-L1 antibody c4G12 in 12 dogs with advanced tumours,
one of this line. Treatment-related adverse events were 4 of 12 any grade and **3 of 12 grade 3**, all
three leading to discontinuation: **two dogs with grade 3 rises in both ALT and alkaline phosphatase**
after the sixth and seventh combination doses, which the authors attribute to CTLA-4 blockade rather
than to the PD-L1 antibody, and **one dog with a grade 3 creatinine rise** after only the second dose.
Charged to LIVER (2 of 12) and KIDNEY (1 of 12) as separate events on separate axes, never combined.
**Rule 15 direction:** these dogs had advanced disease and had already failed checkpoint monotherapy, so
the rate is a **ceiling** for the early-stage adjuvant use modelled here, not a central estimate. It is
used at the ceiling anyway, because the alternative was charging the agent nothing.

**The licensed vaccine.** According to PubMed, Grosenbaugh and colleagues (2011, PMID 22126691,
[DOI](https://doi.org/10.2460/ajvr.72.12.1631)) gave 58 dogs of this line four transdermal injections
and six-monthly boosters: **no systemic reaction required veterinary intervention**, with local
reactions only (wheal or haematoma, mild injection-site pain, bruising). None of those is a serious
event, so none is charged on that axis, and the zero numerator enters as a Jeffreys posterior at about
0.85 per cent. Worth noting for the anaesthetic term: this vaccine is **transdermal by a needle-free
device**, so unlike the electroporated vaccine it adds no anaesthetic episode, and the count of 21 is
right to exclude it.

**What it cost.** The share of the space with every organ inside budget falls from 0.777 to 0.682. The
jaw still binds at 0.749. Liver enters at 0.484 with a 95th percentile of 1.244 and is inside budget in
89.2 per cent of draws; kidney at 0.254, inside in 97.6 per cent. Both are organs this line had never
charged an immune agent for.

**A guard fired on the fix itself.** Giving each agent its own entry while leaving its `charged_as`
pointer at the PD-1 entry would have charged both twice wherever the proxy resolved.
`no_agent_is_charged_twice` raised, and the pointers were removed. Nine agents still charge by proxy and
ten still charge nothing; none of them is in the reported programme, and
`no_agent_in_the_reported_programme_borrows_another_agent_s_harm` now fails if that changes.

### Addendum 2, same day: an aimed treatment is credited only inside the volume it was aimed at

**The dividing question is not systemic against local, which is too coarse.** It is whether the route
must be **aimed**. An antibody in the blood and a vaccine draining to every node reach invisible disease
by construction; a blade, a beam, a heating applicator and a pair of electrodes treat a **planned
volume**, and crediting them outside it credits a treatment that was not given. Four of the seven agents
in the reported programme are aimed.

**The measurement that answers it was already in this line's source list and nothing consumed it.**
According to PubMed, Gualtieri and colleagues (2025, PMID 40677085,
[DOI](https://doi.org/10.1111/vco.70005)) compared hypofractionated radiotherapy with and without
**elective nodal irradiation** in 100 dogs of this line across four institutions, 80 with and 20
without, all non-metastatic at entry. There was **no significant difference in the one-year nodal
progression-free interval (p = 0.174) or the distant one (p = 0.563)**; the only variable significant on
multivariable analysis was T-stage; the authors conclude that elective nodal irradiation did not
measurably alter the oncologic outcomes. So widening the plan to a clinically uninvolved node now
carries `RADIATION_NODAL_LOG_KILL`, a prior **floored at zero** — which is what the trial's own primary
comparison found — with a **ceiling of 0.84 log10** from the crude count difference taken at face value
(nodal metastasis 4 of 80 against 6 of 20, nodal control 0.95 against 0.70, on `control = exp(−N)`).
Confounded by the 80/20 split, by institution and by unstandardised staging, all of which the authors
flag.

**What the correction cost, and it is the largest tightening of the night:**

| site | clears, before | clears, after |
|---|---|---|
| primary (inside the planned volume) | 52.7% | **52.7%**, unchanged |
| tumour bed (inside it) | 81.4% | **81.4%**, unchanged |
| a regional node | 46.9% | **23.9%** |
| an intubation-site implant | 81.4% | **21.5%** |

The node rows lose half their clearing share and the iatrogenic row loses three quarters. The trachea
result is the one worth stating plainly: **an intubation-site deposit is not in an oral radiation port
and is not inside the excision volume**, so no aimed agent touches it, and it was reading as the
second-easiest row in the table because it has a small burden and the beam was being credited there.

**Two faults the guard found when first run.** A node dissection was reaching the PRIMARY, which it does
not touch; and every local agent was reaching the iatrogenic compartment. Also recorded: two agents are
aimed somewhere **other** than the primary — the node dissection at the regional nodes, and inhaled
interleukin-15 at the **lung**, which a local-or-systemic flag resolving to the primary would have
pointed at the wrong organ entirely. It is the only agent here aimed at the compartment the dog is lost
from.

**A latent raise, found by a change rather than by a test.** `extinction_share` used a lesion diameter
it never computed, so its complete-response path would have raised a `NameError` the moment it was
reached. It could not fire while every agent reaching a site also carried a total log kill, and fired as
soon as the aimed-volume rule started returning nothing. Fixed by taking all three values from
`burden_and_threshold`, and the path now has a test.

**A note on what the rule does NOT distinguish.** Ipsilateral and contralateral nodes receive the same
widening credit, because the trial irradiated the uninvolved regional nodes as a group rather than per
lymph centre. That is the evidence's granularity, not a modelling choice, and it is stated rather than
papered over.

**Checked and clean, so that it is not re-raised:** this line's toxicity cap is **0.33, one serious
event in three**, as the project's standing instruction requires, and it is now pinned by a test because
every load is a measured rate divided by it. The gate has **no default-to-pass path**: it reads the
budget unconditionally, uses no `.get(` fallback, and both an unrecognised organ name and an
unrecognised agent entry raise. The gate was re-read against the **exact seven-agent set being
reported**, not against an earlier one.

### Addendum 3, same day: is the clearing a kill, or a falling bar?

The question decides the ten-year claim, because **an arrest multiplies the growth rate and can at best
take it to zero**, so a site that closes only because the bar fell is held rather than cleared. The
bladder line found a programme where this reversed the answer: of 438 closed cells only 73 closed
because something was killing. This line has two arrest-only agents and two kill agents in the reported
programme, so the split is computed rather than assumed
(`oral_closure.is_the_clearing_a_kill_or_a_falling_bar`).

| programme | clears at the primary, stage II |
|---|---|
| as reported, all seven agents | **52.7%** |
| with both vaccines removed, leaving the kill | 18.6% |
| with both checkpoint antibodies removed, leaving the arrest | **4.1%** |

**The kill carries it.** The two antibodies are worth +48.6 points and the two vaccines +34.0, and
without the antibodies the programme clears in four per cent of draws. That is the opposite of the
bladder line's position and it is the reason this result can be stated against a ten-year test at all:
the clearing is not an artefact of a lowered bar. The three one-off agents — the operation, the
radiation and the heat — sit in neither column, because each delivers a fixed log kill rather than a
rate.

**And the lung figure, stated against the same question.** Neither the radiation nor the microwave
heating is credited at a lung deposit: `aimed_kill_at` returns nothing for both at a distant
compartment, which is the aimed-volume rule of Addendum 2. A beam cannot be aimed at a deposit nobody
can see. The lung's 21.5 per cent at stage II therefore rests on the systemic agents alone — the two
vaccines and the two antibodies — and the operation, the radiation and the heat contribute exactly zero
there.

### Addendum 4, same day: the dog's own immune system is a property of the patient, not one escape of many

**The fault class.** An escape is a property of the **tumour** and is charged at the cells it occupies,
so filing a property of the **patient** as one route of thirty-nine divides it by thirty-nine, always in
the programme's favour. Immune ageing was not even that here: it was **absent from the escape list
entirely**, so it was charged nothing at all. It belongs in the patient model, applied wherever an
immune mechanism is credited, which on this line means inside the clearing layer and not only in the
margin layer.

**The canine anchor.** According to PubMed, Withers and colleagues (2018, PMID 29859828,
[DOI](https://doi.org/10.1016/j.dci.2018.05.022)) measured memory lymphocyte subsets in young against
aged beagles: aged dogs had **decreased proliferative capacity** in both CD4+ and CD8+ T cells,
decreased frequencies of naïve-like cells of both kinds, an increased frequency of terminal
effector-like CD8+ cells, and raised cytokine production; the authors conclude that aged dogs show
immunosenescence like other species. **No study in any species converts that into a fraction of a
clinical kill**, so the fraction is swept 0.50 to 1.00 as a CEILING — 1.00 reproduces the model as it
stood, so the sweep cannot flatter it — and named as a dominant unknown.

| immune competence | primary clears | lung clears |
|---|---|---|
| 1.00, the model as it stood | 52.7% | 21.5% |
| 0.75 | 35.0% | 10.6% |
| 0.50 | 17.1% | 2.7% |
| **swept 0.50 to 1.00** | **35.1%** | **10.4%** |

**A correction inside the correction, and the first version was the flattering reading of this line's
own source.** Checkpoint antibodies were put at half the penalty on the argument that aged dogs have
*more* terminal effector CD8+ cells, so there is more for a checkpoint antibody to release. That reads
the increase as capacity. A terminal effector cell is by definition poorly proliferative, and the same
measurement reports decreased proliferative capacity in both subsets — so the rise in terminal effectors
is the exhausted phenotype counted as a gain, and releasing a brake on a cell that cannot divide does
not produce a kill. **Both vaccines and both antibodies now take the full penalty.** What genuinely
takes less is a product supplied from outside: an adoptive cell therapy brings its own effectors and
takes none, a bispecific supplies the specificity while the dog's own T cells still do the killing and
takes half.

**One dog, one immune system.** The competence is drawn **once per dog** and shared by every immune
agent, in all three layers that credit one. Drawing it per agent would average the shortfall away, and
it compounds with the shared-measurement fix of Addendum 1: agents working through the same effector
share the dog's competence in that effector, so two immune agents are **less independent than the
catalogue makes them look**.
