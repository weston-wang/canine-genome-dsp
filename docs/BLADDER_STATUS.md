# Bladder line: status

The disease is referred to by its organ label throughout this line, by the owner's standing rule.

## Current answer (read this first)

**THE BAR CHANGED ON 2026-12-31 AND THIS LINE'S ANSWER UNDER IT IS ZERO. See B.29 before reading
any count below.** The owner's bar is no longer ten years alive; it is that the disease is removed
as a failure mode, permanently, with the dog surviving the treatment. **Holding earns nothing.** On
that bar this programme closes **0 of 561**, because 346 of the 422 close only through an arrest
multiplier that never reaches zero, and all 76 of the rest are closed by a radiation kill read from
a three-day organoid viability assay, which this line's own endpoint table admits for holding only.
`clears_the_burden` returns **0 and 0** and would return 0 even with the endpoint rule switched off.
Every count below is a HOLDING count and is kept because it is what was computed, not because it
answers the question now being asked.

**THE COUNT IS 422 OF 561 WITH 32 OPEN** (winner-takes-all, the reported reading; 436 with 18 open if
the kills add). **438 and 450 are SUPERSEDED** and appear below only inside the dated items that
found them — item 7 took 438 to 450 by scoring a wrongly-declined escape, and item 8 took 450 to 422
by taking the arrest credit away from the two routes that defeat the arrest agent. Each item is left
as written, because it records what that pass found; the count above is the one in force, and the
code computes it.

**2026-12-31, fourth pass. The programme is unchanged and the count is 422 of 561 with 32 open; the items behind
them moved, three of them against the programme.** Newest first:

0. **83% of the closed cells are HOLDS, not clears — and that is the biggest qualification on this
   line's headline.** `how_many_cells_are_only_held` computes the split that B.12 described but never
   counted: of the 438 closed cells, **73 close on a kill** and **365 close only because the arrest
   agent lowered the bar by 8.3×**. A hold can never become a clear — multiplying a positive rate by
   a factor below one never drives it below zero, so no amount of arrest removes a single log. "438 of
   442 cells close" is true and reads far stronger than "73 close by killing and 365 more are held".
   The ten-year question is carried by the 73. See B.18.
1. **An absent target was being scored in the wrong place, and the arithmetic was backwards.** "Low
   HER2 at detection" was in the escape ledger as route A3 and nowhere else, so it removed the HER2
   agents from one row of thirty-two and left them scoring on the rest, while the state field
   carrying the same fact touched no rate. The dog **without** the target closed **455** cells
   against **438** for the dog with it. An absent target is now a STATE, removing its agents at every
   site; A3 is silenced in both states; the two now close the same count. See B.14.
2. **The HER2 agent is in the programme and decides nothing in it.** Swept from half its pooled rate
   to eight times it, it changes the closed count at no value tested, because the four cells that
   stay open are the two access rows at the two sites it cannot reach. Live on the clearance axis
   above about 0.015/day, and still short of the primary at eight times the pooled rate. See B.15.
3. **A beam was being aimed at deposits nobody can see.** The focal-beam channel's own reach note
   requires a VISIBLE deposit; the case is N0M0 and this line's distant burden is set at a sub-3 mm
   deposit precisely because that is where imaging stops. The instilled, arterial and excision
   channels were already right. Out of field the radiation clearance share is **zero, not 62%**. The
   conjunction count did not move, because the systemic agents were carrying those rows. See B.16.
4. **The comparator's survival curve was never checked against the arm it is a curve of, and it
   fails the check.** Median from the screened arm, shape from a different cohort. Its own first and
   last events imply a steeper curve, and the value in force is outside what they imply. Swept
   honestly the verdict's DIRECTION survives every shape; the MARGIN falls from ahead by 1.24 points
   at the worst curve point to **ahead by 0.09 of a point**. This is now the first item in
   `failing()`. See B.17.
5. **The organ gate reads an agent's declared organ list, not the harm table, and a declared organ
   with no count is charged the class at its maximum tolerated dose — 0.82 to 0.999 over a course,
   outside the budget at any dose.** Six agents are kept out of the search by that anchor rather than
   by evidence. None of them would change a verdict: four carry no kill, and the two that look like
   the catalogue's largest kills carry **negative** increments against the screened comparator. The
   count stays 438 of 561 with 4 open and clearance stays 0 of 442 with them added. Named in
   `wrongly_reported_as_gaps()`, not open. See B.20.
6. **The radiation kill is derived from a three-day organoid VIABILITY readout, not a clonogenic one,
   and all 73 of the cells closed on a kill alone rest on it.** A viability assay against a growing
   control cannot separate killing from stopped division. Under a clinical-only reading the kill-closed
   count falls from **73 to 0** — but the reported 438 of 561 with 4 open does **not** move, because the
   arrest term lowers the bar to 0.00116/day and the short course's own clinical rate clears it 4.2x
   over. Where it bites is the clearance share: "clears the primary in 53.5% of the measured range" is a
   viability-derived claim about killing every last cell. Now the first item in `failing()`. See B.21.

**2026-12-31, second verdict. This supersedes the first one, and two of its headline claims were
wrong.** Read this block before answering any "is it covered" question; run
`bladder_standard_audit.failing()` and `wrongly_reported_as_gaps()` first and quote them.

### The ten-year question has an answer, and it is not the closed-cell count

Closing a cell means some agent beats the tumour's growth rate while it is being given. Clearing
means the burden is gone before the course stops. The first verdict reported the closed-cell count
as the answer, and the two come apart as soon as a kill is bounded by the days its agent is actually
given — which the toxicity gate already forces, because no programme in this catalogue can run ten
years inside the budget.

* The screened cohort's tumour is **1.1 cm³ at detection**, which at 1e8–1e9 cells per cm³ is
  **8.0 to 9.0 log10 of cells**. That is what "assuming early detection" is worth, in cells.
* Across **4,500 programmes**, the most any of them removes, inside the days its agents can be
  given, is **1.8 log10** (2.3 with the arrest agent, 3.4 with a definitive radiation course).
  **684 pass both the coverage and the survivability gate.** None clears **when radiation's kill is
  read at the fifth percentile of the organoid sensitivity spread**, which is what that search does
  and which is a statement about the unfavourable tail. Read at the centre of the same measured
  spread, a definitive course removes 9.0 logs and **does** clear the primary. The two readings sat
  in adjacent sections of this document contradicting each other; see B.13, which reconciles them.
  **The verdict is the cut in the next section, not the tail.**
* **The model is calibrated by the same arithmetic.** A complete remission in this disease is about
  **1.4 log10**, because the smallest mass these trials measure is 0.04 cm³ — and 13 of 21 dogs on
  electrochemotherapy had one. So the model predicts the remissions the record actually reports,
  and the same arithmetic says they stop **6.6 logs short of the last cell**. The 175–304 day
  progression-free intervals in the ledger are the measurement of that gap.

A model that predicted none of those remissions would be contradicted by the record. This one
predicts them, and that is why its clearance verdict is worth something.

### What clears, stated as a condition on the dog and not as odds

Nothing with a drug-sized log kill clears 8 logs. Radiation-sized kills do, and the answer is a cut
on the dog's own radiosensitivity, measured in organoids grown from these tumours (the dose halving
viability runs 0.55 to 7.6 Gy, a more than tenfold spread):

| what delivers it | clears the burden in | the condition |
|---|---|---|
| short course, 27 Gy in 10 fractions | 28% of the measured spread | tumour halves at ≤ 1.24 Gy |
| **definitive course, 57 Gy in 20 fractions** | **53.5%** | tumour halves at ≤ 2.29 Gy |
| addressed alpha emitter, 20 Gy to the deposit | 48% | tumour halves at ≤ 2.49 Gy |
| **addressed alpha emitter, 58.2 Gy to the deposit** | **99.7%** | the whole measured spread |

The alpha emitter's figures are the **measured** lesion doses from human deposits of this size class,
8.3 to 58.2 Gy per cycle across 9 lesions. The share is a property of the measured spread, not a
probability about one dog: a dog is on one side of the threshold or the other.

### The programme, and the radiation exclusion that was an artefact

**410 of 442 scored cells close**, under five agents that **all exist today**: a COX inhibitor at
full dose, sorafenib, lapatinib and the anti-CCR4 antibody at 75%, and **a definitive radiation
course at 75%**. Worst organ load **0.146** against the 0.33 budget; **ahead of standard care at
every point** on the curve, worst margin +0.0073 at day 30.

The first verdict **excluded radiation**, reporting that it failed net survival by about 0.7 of a
point at day 180. That exclusion was an artefact of costing one agent four different ways:

1. The **anaesthetic count was 20** where the protocol being costed has **10** — a dog is
   anaesthetised once per fraction — and it did not fall when the dose was cut, so a half-dose
   course paid a full course's anaesthetic mortality.
2. The **late harm was read at the dose of a twelve-fraction course**: 0.271 at the 90th percentile
   against **0.049** for the course actually costed.
3. The **organ budget charged radiation the class assumption, 0.43**, while this agent has the
   best-measured harm in the whole budget — a dose-response fitted across **six canine series and
   126 dogs**.

Two of the three ran **against** the agent, which is the direction that goes unchallenged. Corrected,
the course is inside the budget and ahead on the curve. What still conditions it: a **full**
definitive course is 0.336 at the 90th percentile, just over the budget, so the dose cannot rise.

### What is still open, computed rather than stored

32 cells over **six** routes — not the two the first verdict stored, because a radiation course
brings its own escapes with it and a list written for a drug-only programme cannot see them
(`bladder_programme.the_routes_left_open()` computes it):

| route | | sites |
|---|---|---|
| A5 | blood supply that does not depend on the blocked signal | 7 |
| A6 | bypass through a sister receptor under the HER2 drug | 7 |
| B4 | radiation-tolerant clone | 2 |
| B5 | sleeping cells | 7 |
| B6 | change of cell type | 7 |
| B7 | blocked cell death | 2 |

### The distant-site discount is an argument about each agent

Restated per agent, which strengthens it: **5 of the 10 agents with a kill** have that kill measured
in the pelvis and credited beyond it, and **none** has a response measured at a distant deposit. Two
carry no transfer at all because their kill is computed from **dose** times a sensitivity measured in
these tumours' own organoids — the same dose kills the same share of cells wherever it lands — and
three never leave the pelvis. So:

* On the **drugs alone**, halving the distant credit takes 344 closed to **166**, and every distant
  site falls to **zero**. That half of the finding stands.
* With the **radiation course in**, 410 closed becomes **375** — 35 cells, not 178. The programme's
  distant closure stops being an eyelash once an agent is carrying it whose depth is physics.

The one step toward a distant claim in the whole record: the anti-CCR4 antibody is the only agent
with a response measured at a **second** organ (23 dogs with the prostatic presentation). That organ
is also pelvic, so it is a step toward the claim and not the claim.

### The two sites still open, and what each actually rests on

Occupancy stated beside access, because the two together are what the mark means. The necropsy
series of 137 dogs reports brain in **1.5%** and does **not report the coverings separately at all**,
and the eye row in this line rests on **one reported case**. So these are not merely sites whose
access is unmeasured; they are sites whose occupancy is a single case report or is not separately
counted. That is why they carry a mark which is neither closed nor open and are deliberately left
unscored, rather than closed on a favourable inference or opened on an unfavourable one.

The method for closing an eye row is known and was not applied here for that reason: inject into the
compartment, measure the concentration **in** it rather than inferring a ratio, compare with a
potency measured in your own cells, and charge the injections as repeated procedures on the eye's own
budget. Another line in this project closed its eye row exactly that way. The potency half does not
transfer -- what kills a lymphoid cell is not what kills one of these -- and building a closure for a
site occupied in one reported dog would be answering a question the record has barely asked.

### The per-dog cut is computed for radiation and not yet for the drugs

B.13 established that a verdict is read as a cut on the dog rather than at a tail, and the cut is
computed for radiation because these tumours' own organoid sensitivity spread is in the ledger. **The
drug analogue is measured to exist**: organoids grown from the urine of individual affected dogs
responded "markedly different in each" to cisplatin, vinblastine, gemcitabine and a COX inhibitor
(Elbadawy 2019, PMID 31254429). What is absent is not the measurement but its **extraction** into
this ledger as per-agent values.

The code path that would change is named rather than left implicit: `_kill_of` would draw each
agent's rate from a per-dog sensitivity distribution instead of the pooled response fit, and
`conjunction` would report the cut for drugs as `who_clears` already does for radiation. Direction
recorded: a central-estimate verdict is optimistic for some dogs and pessimistic for others, so this
is **not a one-way correction** and should not be assumed to help.

### The brain row, answered by its proxy rather than left as an absence

The one genuinely open gap on this line was drug access to the brain, its coverings and the eye, and
the entry said so honestly: the NOT REACHABLE mark rested on the **absence** of any concentration
measurement rather than on a measurement of exclusion. Rule 14 says name the proxy and search that.
"Can the drug reach the brain" has an operational form someone has already assayed -- a
concentration in **resected brain tumour tissue**, and a **target-engagement readout in the same
tissue**. Both exist, for an agent in the reported programme, and both run against it.

| what was measured | value | where |
|---|---|---|
| lapatinib in resected brain deposits | **1.0 to 6.5 µM**, tumour-to-serum 0.19 to 9.8 | 4 patients, prospective, dosed 2-5 days before surgery |
| lapatinib behind an **intact** barrier (primary CNS tumour, not a leaky metastasis) | **10 to 20% of plasma** | 8 patients |
| target pathway inhibited in fresh resected tumour | **0 of 8** | the same 8 |

So the answer is **reached but not engaged**, measured in the compartment at issue -- which is
stronger and worse than the absence it replaces. A negative in the compartment is evidence about that
compartment, not a missing number. Rule 15 direction: same compound, different species and tumour, so
what transfers is **exposure**; lapatinib is an efflux-pump substrate and the canine barrier has
functional pumps, so the human figures are a **ceiling** for the dog. And the row splits on barrier
state exactly as this line's site table already splits it -- a leaky deposit is not the same
compartment as tissue behind an intact barrier.

**`failing()` is now three, and the access entry covers two sites rather than three**: the fluid
around the brain, and the eye. Another line in this project closed its own eye row with an
**absolute** concentration measured in the vitreous after local injection, which is the shape of
measurement this row still needs.

### The arrest ceiling, and which lines the arrest fix applies to

A qualification worth recording beside B.12, because the fix is wrong on a differently-shaped model.
Where a line carries an **absolute** kill subtracted from growth, which is this one, a kill and an
arrest are different operations and the correction is real. Where the kill is already **normalised
by growth**, the two give the same number through the survival identity and there is nothing to
correct.

What holds on both shapes is the **ceiling**: an arrest cannot remove more than all of the growth,
so any effect whose evidence is a lengthened survival **time** is capped at 1.0 however much drug is
given, and no number of such agents sums past it. Only shrinkage-derived or concentration-derived
kills are uncapped. **This line is clear of the cap**, because every rate is fitted from CR/PR/SD/PD
counts and none from a survival time -- now asserted, because a ceiling of that kind bites silently.

### A sweep over part of a range is a claim, and an unsourced literal in the deciding input

Two checks on the sweeps, from another line that reversed a ranking this way.

**The killer-cell sweep started at 0.0029/day**, the best systemic immune kill measured in this
disease -- for a **different agent**. The stated reasoning was that starting at a measured value
cannot flatter the mechanism, and that reasoning is inverted: it asserts this agent is at least as
good as that one, which is the claim the sweep exists to avoid making. An agent with no measured
rate may do nothing. Floor set to zero, and **the share of the swept range that closes the corner
falls from 56% to 49%**. The old floor is recorded beside it as what it always was.

**The radiation alpha/beta ratio, swept over 5 to 15 Gy, is in neither the ledger nor the literal
register**, and it sits inside the input that decides the clearance verdict. Tested rather than
argued about: the share of the measured sensitivity spread that clears the primary moves from 0.532
to 0.538 as the range is shifted to 3-10 or to 10-20, and is 0.534 at a fixed 8. **Inert.** Under
rule 11 an input that exists and decides nothing is not a gap, but it is now named with those
numbers, so a change that makes it load-bearing fails the register's own test rather than being
inherited quietly.

**Per-cycle compounding is now the project's most common fault class**, found on four lines, and it
is the one error class that has consistently run *against* the programme when corrected. On this
line it affected 13 of 16 harm-bearing agents (B.8).

### B.13 One measured input, two code paths, two opposite verdicts

Another line asked for two independent derivations of one kill, cross-checked. Done on the radiation
course, and the check found a fault in this line rather than in the number.

**The two derivations.** From dose times an organoid-measured sensitivity, the definitive course
removes **1.97 log10 at the 5th percentile, 9.01 at the median, 34.0 at the 95th**. From the
radiation arm's own response counts, the net rate is **-0.0136/day**, about **0.17 log10** over the
delivery window. They disagree by a factor of fifty and **they cannot agree**: a volume response
bottoms out at the smallest mass a scan can see, so the response route is a **floor** and nothing
more. The organoid route's own 5th percentile clears that floor by five and a half times, which is
the agreement worth having.

**The fault is elsewhere and it is ours.** `clears_the_burden` reads the organoid spread at its
**fifth percentile** and reports that nothing clears. `who_clears` reads the **same measured spread**
and reports that a definitive course clears the primary in any dog whose tumour halves at or below
2.29 Gy -- **53.5% of the measured range**, and 62% at a distant deposit. One input, two code paths,
two opposite verdicts, and the headline was quoting the tail.

| | primary, 8.04 logs | distant deposit, 6.15 logs |
|---|---|---|
| definitive course at the 5th percentile | does not clear | does not clear |
| definitive course at the median | **clears** | **clears** |
| share of the measured spread | 53.5% | 61.9% |

**So the central finding is corrected, not withdrawn.** No drug-sized kill clears at any point of its
own spread -- that half stands and is unaffected. Radiation clears **conditionally**, and the
condition is a property of this dog's tumour that the measurement already brackets. Reporting
"nothing clears" states a one-in-twenty dog as the answer, which is the same error as stating the
best case would be, and the project's own rule 12 asks for the condition rather than either tail.

`bladder_closure.two_derivations_of_the_radiation_kill()`.

### The deposit's growth rate, which is not the primary's either

The same arm-matching argument applies to growth as to kill: the bar is fitted from volume change in
a roughly 1 cm3 bladder mass, and a deposit under 3 mm is far smaller. Under Gompertz growth the
specific rate falls with the log of volume, so **a deposit grows faster, not slower** -- between
**1.64x and 1.97x** the primary's rate, for plateau volumes of 1000 and 100 cm3. Derived, with the
direction recorded: charging the primary's rate at a deposit **understates** its growth, which runs
in the programme's favour.

Charged properly the distant gap widens from 2.73 to **2.83-2.88 log10**. The correction is real and
small, and the reason it is small is the arrest finding at work: an arrest term multiplies whatever
the growth rate is, so a higher bar is multiplied down with it.

### A caught exception may set a flag, never a parameter

Another line's root-finder needed its answer bracketed; where it was not, the handler caught the
exception and wrote "this stage admits no cured fraction", and the record then explained what that
meant biologically. It admits 36%. Every numerical failure handler on this line was checked: two
assign a value and both assign `None`, which the caller skips on. One was a bare `except Exception`,
the softer form of the same fault -- it would have swallowed a typo as a missing measurement and
dropped an agent from the table without saying so. Narrowed, and a test now walks every handler in
the bladder modules and fails on a bare catch-all or on any assignment of a substantive value.

### The clearance requirement, stated per arm

Charging the primary's burden at a distant deposit pairs a number from one arm with a number from
another, in the same way that crediting a post-operative kill against a presentation burden does.
The case is staged N0M0 -- 0 of 32 screened dogs had node or distant disease on imaging -- and a
canine CT study measured that nodule detection does not fall off between 3 mm and larger, so a
deposit that is **not** seen is under about 3 mm. That bounds the distant burden at the volume of a
3 mm sphere, 78 times smaller than the primary, and the bound is a measurement of where measurement
stops rather than an assumption about microscopic disease.

| site | logs needed | programme removes | short by | clears |
|---|---|---|---|---|
| the primary, 1.1 cm3 | 8.04 - 9.04 | 3.42 | 4.62 - 5.62 | no |
| a deposit invisible on staging CT | 6.15 - 7.15 | 3.42 | 2.73 - 3.73 | no |

**The finding survives, and the honest version is the per-arm one.** The distant gap is about 1.9
log10 narrower than the primary's, which matters because the distant deposits are what a ten-year
question turns on and the primary is the one site a local measure can reach. Cell density enters
both rows and is read at the same end of its range in both, so the two burdens move together rather
than independently: the shared unknown is used once, not twice.

### B.12 Differentiation, found through its proxy: the shape the model could not hold

Differentiation was the last unassessed kill mechanism, and searching the concept finds nothing --
no trial in this disease reports driving a tumour to differentiate. Rule 14 says name the measurable
proxy and search that. The proxy for differentiation, cells leaving the dividing pool without dying,
is **growth arrest without shrinkage**: stable disease in nearly every dog, with survival far longer
than that volume change would predict. **Two arms already in the catalogue have exactly that shape.**

| arm | counts | net rate | share of growth removed | read as a kill instead |
|---|---|---|---|---|
| multi-receptor inhibitor | 2 PR, 30 SD, 5 PD of 37 | +0.0011/day | **88%** | **-0.0097** |
| metronomic chlorambucil | 1 PR, 20 SD, 9 PD of 30 | +0.0046/day | 52% | -0.0132 |

So an agent that removes seven-eighths of the tumour's growth was credited **nothing**, and the
reason is representation rather than attribution: the kill is measured as a difference from a
comparator that **shrinks**, and an arrested arm minus a shrinking arm is negative, which the model
floors at zero. The agent was in the catalogue as an **arm only** -- its response fitted and then
discarded. It had no agent declaration and therefore no harm entry either, which is the same hole as
B.11 one scope wider: the right test is every agent **contributing to a verdict**, not every agent
with a kill.

**Kill subtracts from the rate; arrest multiplies it.** The two cannot be carried in one term, and
the consequences are opposite at the two questions this line asks:

- At the **conjunction**, arrest helps everywhere at once, because it lowers a bar that every route
  and every site share. Added at full dose (its own load is 0.056, on an organ nothing else in the
  programme touches) the verdict goes to **438 of 442 when the kills add, and 438 of 442 at
  winner-takes-all** -- against 236 without it. **The line's dependence on the kills adding is
  gone**, and condition C1 is answered: it was load-bearing only because an agent removing 88% of
  growth was being read as a negative kill.
- At the **horizon**, arrest does nothing and cannot, by mechanism: multiplying a rate never drives
  it below zero, however long the agent is given. Logs removed go from 2.30 to 3.42 against the
  8.04 the burden needs. **Nothing clears.** The strongest form of this line's central finding is
  now that even the agent which removes seven-eighths of growth leaves the burden four and a half
  logs short.

**Reported programme: COX inhibitor at full dose, sorafenib, lapatinib and anti-CCR4 at 75%,
definitive radiation at 75%, and the arrest agent at full dose.** 438 of 442 closed, worst organ
0.145 against the 0.33 budget, ahead of standard care at every curve point. The four open cells are
**two routes at two sites** -- a radiation-tolerant clone and blocked cell death, at the brain and
the eye -- which are the access rows already named in `failing()`, and the open-route list is
computed, so it was two by hand, then six once a radiation course brought its own escapes, and is
two again now.

One consequence recorded rather than smoothed over: with the arrest agent in, **all three backbone
attributions in B.10 give the same count**, and halving the distant credit moves the verdict by one
cell. Both of those findings stand as correctness fixes -- a measured effect credited to nobody is
wrong whatever it changes -- but on this programme neither is load-bearing any longer. Each test
keeps the assertion it used to make, against the five-agent programme.

**One unknown entering from both ends was checked and is not present here**, and the reason is
structural: the growth bar is derived from a **ratio**, the volume doubling implied by a 50% increase
over 42 days, so every volume and density term cancels out of it. A bar defined from an absolute
burden would not be immune. The only term shared with the clearance requirement is cell density, and
it cancels out of the gap between the burden and the smallest mass a scan can see, which is what the
remission calibration rests on.

### B.11 An agent charged nothing at all, because no harm figure was ever sought

Two mechanical checks run from the other lines, both of which found something.

**The addressed conjugate was free.** `folate_vinblastine` carried a kill of 0.0035/day, a third of
the best systemic rate in the catalogue, and **no harm entry at all** -- so every gate charged it
zero and it competed in the 4,500-programme search for nothing. The figure was never missing. It is
in the **same paper as the kill**, whose entire design is a dose escalation, and whose stated result
is that the maximum tolerated dose is 0.25 mg/kg weekly **with neutropenia above it**; the five
partial remissions were seen at that dose. Charged at the 1-of-6 its own 3+3 escalation implies, on
the organ the trial named, the agent's marrow load is **0.419 over its own 120-day course against a
0.33 budget**: it does not fit at full dose, and was affordable only while it was free.

The hole was visible only because the **sibling conjugate on the same address already carried
exactly this entry** -- same address, same dog-specific marrow cost (canine neutrophils carry the
folate receptor, which is why this address bites the marrow in the dog and not in the mouse), and
one of the two charged nothing.

This is the exact complement of B.8. There a well-measured agent was charged a **class assumption**
and wrongly excluded; here an unmeasured one was charged **nothing** and wrongly included. Both are
the harm side being filled in by default rather than by source, and the default runs in whichever
direction the gap happens to point. A test now walks every agent carrying a kill and fails where it
carries no harm, with radiation's dose-response path named explicitly rather than read as absent.

**Three tables held days per agent and disagreed by up to 2.09x** (sorafenib 365 against 175). They
are genuinely three quantities -- an intended course length, a trial's measured exposure, and an
outcome anchor -- so the disagreement is not itself the fault. The fault it could hide is charging
kill over one span and harm over another, so the test now asserts `course_days()` caps the intended
length at the measured anchor for every agent in the reported programme.

**The reported verdict is unchanged**, because this agent is not in it: 431 of 442 closed, worst
organ 0.1455, net +0.0078 at day 30, 2.30 logs removed against 8.04 needed.

### The halved-credit test, re-read after B.10

The distant discount was this line's biggest cross-line finding, and B.10 changes what it shows.
Halving the credit given to a kill measured at the primary now takes the verdict from **438 to 437**
of 442, and quarter credit to 437 as well (it was 431 to 423 to 393 before B.12). It used to take every distant site to **zero**.

The reason is the one B.10 names. The old split was total because the best systemic agent sat two
per cent above the growth bar, so any discount at all tipped it: the sum was balanced on one agent's
eyelash. With the backbone's own measured 0.0086/day in the sum, it is not. The finding that a
primary-measured kill credited at a distant deposit is load-bearing still stands and is still worth
running on every line, but on this line it is no longer the thing the verdict hangs on. The
superseded assertion is kept in the body of the test that used to make it.

### B.10 The growth bar's cohort, and the 0.0086 a day that was credited to nobody

The check asked for was whether screening-detected and symptomatic disease carry the same growth
rate, because the bar here (0.00965/day, from cisplatin alone in a clinical-sign cohort) is applied
to a screening-detected case and the best added systemic agent sits two per cent above it.

Holding the DRUG CLASS constant and fitting both cohorts from their own response counts:

| arm | cohort | net rate | progressed |
|---|---|---|---|
| deracoxib, the case's own arm | screening-detected | **-0.0086/day** (shrinking) | 0 of 24 |
| piroxicam, Tokyo | clinical signs | +0.0023/day | 10 of 42 |
| piroxicam, Purdue | clinical signs | -0.0005/day | 10 of 34 |

Same drug class, and the cohorts differ by about the whole width of the growth bar. But the fault
that finding exposes is not a mis-stratified growth rate. It is that **the backbone's measured
effect was credited to neither side**: the screened arm is the comparator every other kill is
subtracted from, so its own kill is zero by construction, and the bar the added agents must beat
was taken from a cohort the backbone was never measured in. The 0.0086/day is simply dropped.

There are two defensible attributions and the margin is invariant between them, which is what makes
the third state indefensible rather than arguable:

| the 0.0086/day read as | growth used | backbone kill | kills add | q=2 | winner-takes-all |
|---|---|---|---|---|---|
| nothing (what was in force) | 0.00965 | 0 | 410/442 | 236/442 | 236/442 |
| the drug's effect | 0.00965 | 0.0086 | 431/442 | 419/442 | 236/442 |
| the cohort's biology | 0.00103 | 0 | 438/442 | 438/442 | **438/442** |

They part company at exactly one place, and it is the place this line turns on. A drug effect was
measured on the primary by ultrasound, so it is discounted at a distant deposit; slower biology is a
property of the cells and travels with them. So the drug reading is the conservative one and is what
the verdict is reported at: **431 of 442 closed**, the four to eleven remaining being the brain and
eye access rows already in `failing()`.

The second row also answers a question this line had left to additivity. Condition C1 was that the
kills must add; under the cohort reading the programme closes 438 of 442 **even at
winner-takes-all**, so the dependence on additivity was partly an artefact of the discarded term,
not a property of the biology.

**The central finding is untouched, and that is the test that matters for a correction running in
the programme's favour.** Logs removed by the best cell go from 1.28 to 2.33, against the 8.04-9.04
the burden needs. Nothing clears under either attribution. A correction of this size that had moved
the horizon verdict would have needed far more scrutiny than this one does.

Mechanistically, two effects oppose each other in the cohort reading and both are real: a
screening programme preferentially catches slow tumours, because a fast one spends less time in the
detectable asymptomatic window, which makes screened disease grow more slowly; and a 1.1 cm3 tumour
sits higher on its own Gompertz curve than the masses in a clinical cohort, which makes it grow
faster. The measurement above is the net of the two, so neither has to be sized separately.

`bladder_kinetics.the_backbone_effect()`, `bladder_closure.where_the_backbone_effect_goes()`.

### The scope the clearance check applies in

Four lines in this project are now running this check, and it does not belong on all of them. It is
right where the quantity being compared is a **kill rate against growth**, which is this line's case:
every rate here is fitted from response counts and compared with a growth rate, so bounding it by the
days the agent is given, and integrating it against a burden, is the same arithmetic done properly.

It is **wrong** where the quantity is already a **measured outcome** proportion over years of
follow-up. Replacing a measurement of that kind with a log-kill computation trades it for assumptions
about burden, doubling time and fractional kill that no series supplies. Stated here so the check is
not applied by analogy.

### The horizon this verdict is read at, stated out loud

The owner's criterion is **ten or more years** and this line does not substitute a shorter one. But
the criterion has to be said plainly. The screened cohort's own entry rule is **dogs aged six or
more**, and the predisposed terrier breed's life expectancy at birth is **12.72 years** — the longest
of any breed across 30,563 dogs in UK life tables, against 11.23 for all breeds. **So a ten-year
durable response in this disease means a dog alive at sixteen.**

For most of these dogs the horizon is longer than the life they have left. That does not excuse the
eight-log clearance shortfall; it says what *else* stands between this dog and ten more years. The
figure that would refine it is the breed's **conditional** life expectancy at the age of diagnosis,
which the same life tables contain and this line has not yet read out of them; until it does, the
number above is the at-birth one and is labelled as such. Reported **beside** the verdict, never used
to lower the bar.

### The corner, still stated as a condition

The sleeping-cell route (B5) needs an agent that kills without requiring division and without
requiring an antigen. The condition is unchanged and is a dose, not odds: an addressed radionuclide
must deposit **1.9 Gy per course at typical canine radiosensitivity and 9.4 Gy at the worst end of
the measured spread** — against the **8.3 to 58.2 Gy measured lesion by lesion** in human deposits of
this size class from a single cycle. The address is confirmed in canine nodal and lung deposits by
scintigraphy, and folate conjugates have already been dosed to dogs with this disease. The rate is
**swept, never entered in the agent catalogue**. Marrow is the limiting organ and is **worse** in the
dog, because canine neutrophils carry the folate receptor.

### What `failing()` returns (four items)

1. Access to the brain, the coverings and the eye.
2. Differentiation — not yet assessed. (A metabolic dependency **was** on this list and is now
   assessed; see B.9. It is graded TRANSFERRED and may not be re-raised as open.)
3. No programme in the catalogue survives ten years inside the budget. *A result, not a gap.*
4. **No programme in the catalogue clears what early detection leaves.** *A result, not a gap, and
   it is the answer to the ten-year question.* What would move it is an agent with a radiation-sized
   log kill, and the table above says which ones and for which dog.
7. **An escape was declined at a site because of where its evidence was gathered, not because the
   site lacks the thing.** Every other per-site decline in this model is geometric — a cut edge, a
   barrier, a duct, a depth into one wall are properties of a SITE, so a deposit elsewhere genuinely
   does not have them. A4, growth that does not need prostaglandin, was declined outside the pelvis
   with the reason "the argument is made for the primary, where it was measured" — an evidence
   argument wearing a scope argument's clothes. Growth that does not need prostaglandin is a property
   of the CLONE and a distant deposit can have it. Scored at every site the count goes **438 to 450 of
   561 with the open set unchanged at 4**, because the route is carried at 14 cells by the
   vessel-directed inhibitor and at 3 by radiation and never by the COX inhibitor. A declined route
   sits in neither the closed nor the open count, so the old state **under-reported by twelve cells**
   rather than flattering. The hold/kill split moves with it: of **450** closed, **76** close on a
   kill and **374** are holds (83.1%). See B.24.
8. **THE BIGGEST CORRECTION OF THE PASS, and it runs against the programme. The arrest agent was
   lowering the growth bar at the two routes that disable it.** An escape takes an agent **off the
   board** and forces the route onto whatever else can cover it; that is a different thing from a
   duty number scaling how much the agent delivers. The arrest factor was computed **once for the
   whole table**, outside the route loop, while the per-route axis filter applied only to the kill
   sum — so at A5 (a blood supply not needing the blocked signal) and B5 (sleeping cells) the agent
   was dropped from the kills and its 8.3-fold bar reduction stayed. **B5 is the worse by some way: a
   cell that is not dividing cannot be arrested further, so the term there was not merely defeated
   but mechanistically vacuous.** Charged per route: **450 of 561 with 4 open becomes 422 with 32
   open** at winner-takes-all — A5 and B5 at 14 sites each, plus the two access rows — and 436 with
   18 open if the kills add. So **A5 closes only on the permissive reading; B5 is open under both**.
   These are the line's *first* verdict's open pair, which the arrest fix had appeared to close. Two
   further consequences: the line's dependence on the kills adding is **back** (422 against 436), so
   B.12's claim that it was gone was itself resting on the mis-credited factor; and the HER2 agent is
   **no longer inert** — it closes the A5 row, gaining 14 cells at 0.0146/day, which is exactly the
   per-dog cut's target-positive concentrated rate, so B.15's derivation has stopped being a number
   with nothing to decide. `failing()` is now **6**. See B.25.
9. **THE GATE WAS READING THE HOLDING FIGURE AT TEN YEARS, and the answer to the ten-year question
   changes.** The closure count says an agent beats growth *while it is being given*. That is the
   right figure at thirty days, where a dog whose tumour is held is alive, and the wrong one at ten
   years, because the toxicity budget forces every course to stop and a held tumour resumes when it
   does. `conjunction_over_time` already said so — **this programme closes NOTHING from day 149, the
   day the arrest agent stops** — and the survival gate went on passing the whole-course closure
   share flat to all seven curve points including day 3650. Corrected, the control holds to day 149,
   then decays over the **589 days** the tumour needs to regrow the 2.47 logs the course removed, and
   is **zero from day 1095**. Read through the live scoring path the net runs **+0.008, +0.027,
   +0.052, +0.084, +0.086, +0.095, +0.032** at 30, 90, 180, 365, 540, 1095 and 3650 days, against
   **+0.008, +0.028, +0.058, +0.141, +0.221, +0.373, +0.296** on the flat control it replaces — so
   the correction costs almost nothing in the first six months and removes **three quarters of the
   three-year figure**. **And the whole of what is left at ten years is the stent, not tumour
   control**: with the obstruction relief removed the ten-year net is **−0.00009**, and "ahead of
   standard care everywhere" becomes false. So the honest ten-year statement is that this programme does not deliver ten-year disease
   control — it buys one to two good years, and what remains at ten is a device preventing death by
   blockage while the tumour returns on schedule. See B.27.

## Record (append-only, newest at the end)

### B.1 (2026-12-31) Line started

**Request, in the owner's words.** "Ok then let's build the 6 open ones, one thread each." The
pattern for a new line: "Branch from which ever you think makes the most sense, but keep it uniform
with the other 3 lines we have, and again close all escapes." On branches: "Make sure all the new
ones have branches on git."

**Bar (CLAUDE.md, standing standards).** "make sure every mechanism and every escape is closed by
either real data or rigorous model, potency, toxicity etc all need to be considered"; "looking for
10+ years of durability"; "assuming early detection"; "I'm okay with no specific data but if
scientifically sound".

**Case under analysis (rule 10).** The invasive tumour of the bladder lining in the dog, found by
screening before urinary signs: muscle-invasive, no nodal or distant spread on imaging, in a
predisposed breed. Evidence from dogs diagnosed on clinical signs, from the prostatic presentation,
from other tumours and from the human disease is indirect and is labelled as such wherever it is used.

**Branch.** `project/bladder`, started from `project/spleen` at `e2f49a1`. The same commits are also
on `claude/project-thread-akpnzf`, the working branch of the session that built the line.

**Why the spleen line is the base and not the lymph node line.** The bladder problem is a solid
tumour with a dominant local death mode and procedures paid per episode, and the spleen line had
already paid for exactly those methods: a death mode scored inside net survival rather than as a kill
test, a per-episode mortality ledger with timing and a whole-curve gate against standard care, an
event-kind check on every harm count, a guard that raises when a site has no declared reach, a
chance-constrained optimiser with shadow prices that raises on an unknown budget name, and a page
generator with a byte-for-byte snapshot test. Those methods are rebuilt here against this disease's
own evidence; the donor's own modules are not on this branch (entry B.2). To read them, read them
where they live, on `project/spleen`. The lymph node line is built around two
lineages and a cell-therapy catalogue, which do not map onto this disease. Four of its methods are
carried as patterns: marks that cover every site row exactly once, a dose programme solved as a
constrained optimisation with duals, the one-parameter additivity sweep, and priors in place of test
gates.

**Machinery inherited, numbers not.** No bladder module imports from the `hsa_*` or `lymphoma_*`
modules, and a test enforces it. Every kill rate, harm rate, growth bar, access figure and escape
rate is entered in a bladder-only evidence ledger with its source, its denominator, its kind
(measured, derived, transferred, class assumption) and, for a transfer, the direction of the bias.
No figure reaches a bladder calculation from another line's file.

**No pull request exists, on purpose.** The owner decided on 2026-12-28 that the disease lines stay
independent of `main`, and pull requests 3, 4 and 5 were closed unmerged for that reason. The absence
of a pull request for this branch is that decision applied, not an oversight.

### B.2 (2026-12-31) The donor line's disease analysis removed from this branch

Because the branch was started from `project/spleen` to carry its methods, it also carried that
line's entire disease analysis. The owner's standing instruction is that the lines must not get
convoluted, so it was stripped before any bladder result was built on top of it.

**Removed: 98 files, 35,193 lines.** The 43 `hsa_*` modules and their 43 tests; the page generator
`tools/spleen_flow_page.py` with its assets and its snapshot test; `docs/SPLEEN_STATUS.md`,
`docs/SPLEEN_DURABLE_RESPONSE.md` and the platform dossier in `docs/platform_view/`; and the eight
donor subcommands wired into `src/canine_dsp/cli.py`, which was the only shared file importing them.

**Nothing was adapted from them, including the one harm entry that looked adaptable.** The donor
carries a bladder harm entry whose event kind is `anygrade_dog`, which counts cystitis of any grade
against a budget meant for serious events only. Importing it would have understated the dose a
bladder programme can afford and would have read as a measured harm rate for this disease. It is
gone rather than edited; this line derives its own harm loads from trial event counts, and the event
kind is required on every one of them.

**What was kept.** The base engine from `main` (the melanoma and osteosarcoma benchmarks, the
signal, control and simulation modules), which every line carries, and the generic tooling that is
not about any disease (structure fetching, canine MHC binding, UniProt resolution). Two stale prose
pointers to the donor's documents, in `endurance_answer_cli.py` and `mapk_scenarios.py`, now say
where those documents live instead of pointing at paths that are not on this branch.

**Still on this branch and not part of this line:** the histiocytic-sarcoma modules
(`mapk_resistance.py`, `mapk_scenarios.py`, `histiocytic_origin.py`, `single_patient.py`,
`pharmacology.py`, `mutational_supply.py`, `antigen_convergence.py` and their demo entry points),
which came from the shared history and sit on every branch of this repository, not just this one.
They are recorded here rather than deleted, because deleting them here alone would make this branch
differ from the other lines for no stated reason. No bladder module imports them, and a test
enforces that.

**So a later reader should not read the absence of that analysis as a deletion of work.** The
hemangiosarcoma line is intact on `project/spleen`; what was removed here is its copy.

### B.3 (2026-12-31) Escape enumeration, site table and death modes

Reported to the owner before any closing work, as asked.

**29 escape routes** in five families (`bladder_escapes.py`): seven on the target and the pathway,
eight on tolerance of drugs and radiation, seven on immune evasion, five on place, two on resupply.
Every rate in the ledger text is generated from a ledger key, not typed into prose. The list is
audited against **24 generic resistance classes** taken from the literature rather than from itself
(rule 9): every class maps to at least one route or carries a written reason why it does not apply,
and every route belongs to a class, both enforced in `validate()`.

Two classes carry a reason instead of a route, and both are stated rather than assumed. Low oxygen:
the one canine study that measured the marker found it not raised in these tumours against normal
bladder (ten against ten), so no route is charged and tolerance of radiation is carried under the
radiation-tolerant clone whatever its cause. A metabolic dependency: none has been measured in this
tumour in the dog, so it is carried as **not yet assessed** in the candidate universe, neither
charged as an escape nor credited as a target. The lactate export this tumour does show is scored as
an immune route, which is where its evidence points.

**19 site rows** (`bladder_sites.py`), audited against **27 body parts** rather than against the
site list. Every row carries exactly one mark, and the marks are checked to cover every row exactly
once, so an absent site cannot read as a closed one: 15 shown occupied, 2 shown in a single case
report each (eye, joint), 1 **not shown occupied** (testis, marrow, pleura, skeletal muscle, other
endocrine glands, spinal cord and meninges — absent from the necropsy table and from every series
read, carried as a row so the absence is a stated finding), and 1 out of scope (the non-invasive
form, a different disease course). Each row carries its end-of-life share, what the screening cohort
shows at detection, and the death modes that arise there. Occupancy at detection is derived as a
ceiling from the necropsy share scaled by the screened cohort's own distant-spread share at death.

**Reach is declared for every one of the 7 delivery channels at every one of the 19 sites**, and
asking for an undeclared pair raises rather than returning a default; 26 of the declarations carry a
ledger key behind the basis.

**Obstruction is a death mode, not an escape route** (`bladder_death_modes.py`), on four tests.
(1) It is not a property of a surviving cell: the same cells block or do not block depending on
which few millimetres of the outflow they occupy. (2) Killing more tumour does not reliably remove
it: 2 of 14 dogs on the highest-dose chemoradiation protocol were put down for a blocked urethra
with no regrowth, the treatment's own scarring. (3) It can be removed without killing a cell: a stent
reopened the urethra in 41 of 42 dogs, and a route ledger has nowhere to score a stent. (4) It kills
at a burden that would otherwise be survivable, and it is the largest single cause of death: 24 of
59 deaths under standard care, against 19 from distant spread.

So it is scored inside net survival, as two hazards: one from the tumour, falling as local control
rises, and one from the treatment, rising with radiation dose and with surgery at the bladder neck.
A programme that controls the tumour by scarring the urethra is charged for the scar. **9 death
modes** are declared (6 driven by the tumour, 3 by the treatment) with **6 relief measures**, each
carrying what it relieves, what it costs and which death mode it itself feeds. Two organs appear in a
death mode, a kill term and a harm budget at once — the kidney and the bladder-and-urethra — and are
drawn together once per sampled dog rather than scored three times side by side.

Permanent incontinence is recorded as **not a death mode**: a serious harm charged against the
bladder-and-urethra budget at full weight (31% after the highest-dose radiation protocol, 26% after a
urethral stent, 8 of 23 after removal of the whole prostate). Death from an unrelated cause is common
to every arm including standard care, so it cancels in the comparison and is not charged to the
programme.

**Ledger at this point: 135 figures from 107 sources**, 131 measured, 2 transferred with a written
direction, 0 assumed. Every PubMed identifier was re-fetched and matched against its source on DOI,
year and first author.

### B.4 (2026-12-31) Kill rates, growth bar, and both gates made to bite

**Nothing is typed in.** Every kill rate is fitted from a trial arm's own response counts through
one threshold rule (a partial response means the volume halved by the assessment time; progression
means it grew by half), with sampling error carried by a Dirichlet on the counts and the assessment
window read out of each trial's own text. The window is held **common** across any comparison,
because a window belongs to the schedule and not to the tumour; each arm's own-schedule rate is
reported beside it as a sensitivity. Twenty-six arms over 646 dogs.

**The growth bar is derived the same way**, from the cisplatin-alone arms (13 of 24 progressing by
day 42): median **0.00965 per day**, 5th to 95th percentile 0.0046 to 0.0202. Every margin in the
line is read against this bar at all three points.

**Derived kill table, per day, against that bar:** radiation course +0.106, arterial embolisation
+0.0612, electrical poration +0.0362, sorafenib +0.00954, lapatinib +0.00398, folate-vinblastine
+0.00348, anti-CCR4 +0.00289, the HER2 conjugate +0.00209 (transferred), instilled mitomycin
+0.0003, the COX inhibitor +0.00013. **Seventeen of the twenty-six arms are no better than the
comparator**, whose own arm shrinks at 0.0085 per day: the screened cohort on a COX inhibitor is a
harder comparator than the cohorts the published trials used, and using it is what makes most arms
score at or below zero.

**Gate 1, the whole-course organ budget.** Loads are derived from each trial's own event count per
dog-day, never swept flat. A zero-event count is charged by the rule of three, then by an any-grade
ceiling where a graded count exists, and only then by the drug class at its maximum tolerated dose,
labelled in code as a class assumption (nine agents). Verified to bite: five marrow-loading drugs
for eighteen months is rejected at p90 = 1.0. And it bites structurally — **every agent with
measurable exposure breaks 0.33 somewhere across ten years** (the COX inhibitor's kidney 0.462,
the anti-CCR4 antibody's immune axis 0.958, lapatinib's circulation 0.684), so a holding plan is
ruled out by the gate and the path has to clear and stop.

**Gate 2, net survival against standard care on the whole curve.** The comparator is the harder one:
the early-detection cohort on a COX inhibitor, median 615 days, not the clinical-sign 339. Verified
to bite: three operations with almost no tumour control is rejected at −0.295 on day 30. Obstruction
is inside this calculation rather than in the kill table, and it moves the answer — a stent that
kills nothing takes the three-year net from +0.177 to +0.236 and the ten-year from +0.053 to +0.105.

### B.5 (2026-12-31) The second audit: against the ways a tumour can be KILLED

The first audit checks the route list against 28 resistance classes — the ways a treatment fails.
That direction cannot find a missing route, because a resistance class is written from the point of
view of a drug that already exists, so a **killing mechanism nobody has tried in this disease has no
resistance class to be missing from**. Two other lines in this project each found the same hole this
way, independently, which says the omission follows from how an escape ledger gets built.

So the catalogue is now audited the other way as well, in `bladder_escapes.KILL_MECHANISM_AUDIT`:
sixteen ways a tumour cell can be killed, each required to have a route against it or a written
reason, with `validate_kill_mechanisms()` raising when a mechanism has an agent behind it and no
route — the dangerous shape, because the model then credits that mechanism with facing no
resistance at all.

**It found three holes, all in the same place: killing that needs neither an antigen nor a dividing
cell**, which is exactly the corner the catalogue could not reach.

* **C8, little for a natural killer cell to trigger on.** Measured in canine tumour tissue: low
  absolute expression of the activating receptor, so the killer arrives and is not switched on.
* **C9, the tumour tells macrophages not to eat it.** The canine CD47/SIRP-alpha axis is conserved
  biochemically and functionally, and the canine antagonist exists and makes canine cancer cells
  edible.
* **C10, the trigger flags are shed as soluble decoys.** Documented in human tumours and carried
  because it counts **against** the programme. Kept apart from C8 rather than bundled with it,
  because one is measured in canine tissue and the other is not.

Two agents follow from the same audit, and **neither carries a catalogued kill rate**, because an
assumed rate instantly becomes the best answer to every route and displaces the measured ones:

* **transfer of the dog's own expanded natural killer cells** — exists today, given to live dogs by
  two independent groups with no serious adverse event, 5 of 10 free of spread at six months with
  radiation in another canine tumour, one dog 17.9 months. Its rate here is **swept**: the swept
  range clears the growth bar in 56% of itself, which is reported as a sweep and not as a closure.
  The dominant unknown is named: the ratio of transferred killers to tumour cells inside a deposit.
* **blockade of the 'do not eat me' signal** — near future, with the canine molecule already made.

Two classes still carry a reason and no route, and both are recorded as **not yet assessed** rather
than excluded: a metabolic dependency (the one thing a cell cannot become independent of, and the
highest-value gap in either audit) and differentiation. A third, the tumour's complement brakes,
has no agent in this catalogue claimed to kill that way, so there is nothing here to resist; it is
listed so the absence is a stated finding, with no paper cited because none was read for it.

### B.6 (2026-12-31) A site label was hiding two barriers

A row is bundled when two **barrier or access arguments** share a label, not only when two organs
do. Two rows were, and in both the row was declaring the **more flattering** of the two arguments:

* **"brain"** covered a deposit in brain tissue, behind the blood-brain barrier, *and* the coverings
  and the fluid around them, behind a different barrier with a different route in. The declared
  reach said a focused beam reaches it — true of a nodule, false of a compartment.
* **"abdominal wall, instrument tracts and the lining of the abdomen"** covered a deposit at a
  findable place *and* a surface with no single target. The measured counts (18 of 177 after a
  cystotomy against 6 of 367 without) are of wall and tract deposits, not of surface spread.

Both are split. The new rows carry **no occupancy count of their own** — neither is reported
separately in any source read — and a focused beam is now declared as **not reaching** either the
surface or the coverings. The table is 21 rows over 28 body parts, with the marks still covering
every row exactly once and a test that fails if a split row inherits the other half's numbers.

### B.7 (2026-12-31) The closing combination, and what the gates cost

Three searches were run. The exhaustive one over three systemic and two local agents at full or half
dose tried **22,272 programmes and none passed both gates** — a result about the catalogue, not the
search. A greedy add-then-cut search **degenerated** to two drugs that close nothing and pass
because they do nothing, which is recorded in the code as the reason the search runs from maximum
coverage downwards instead. The curated enumeration found **36 programmes that pass both gates**.

**The reported programme** (`bladder_programme.REPORTED_PROGRAMME`, recomputed rather than stored):
COX inhibitor 75%, sorafenib 75%, lapatinib, anti-CCR4 antibody. 344 of 374 cells closed; worst organ
load 0.146; ahead of standard care at every point, worst +0.022 at day 30; four agents, all
exists-today.

**The verdict depends on the kills adding.** With the whole catalogue given at once: 8 cells open if
the kills add, 16 if they add in quadrature, **186 if only the strongest agent counts on each route**.
So this line is like the lymph node line and unlike the histiocyte line, and the dependence is
stated rather than assumed.

**Ledger at this point: 151 figures from 119 sources** — 136 measured, 13 transferred each with a
written direction, 2 project standards, **0 assumed**. The citation screen returns zero off-subject
pointers; sixteen sources have no cached payload and were verified by reading the abstract directly.

### B.8 — 2026-12-31. Three survival-gate faults, and the finding they uncovered

Raised from other lines in this project. Each was checked here and each was real.

**Fault 1, a whole-course count compounded over its own cycles.** A count of "k serious events in n
dogs" is a whole-course proportion. `daily_hazard` read it as a rate per 28-day cycle and
`whole_course_load` then compounded it over the programme's own cycles — on a 180-day course, about
6.4 times. 13 of the 16 harm-bearing agents took that path; only three carry an exposure in
dog-days. The anti-CCR4 antibody's immune load, which bound the first reported programme, fell from
**0.146 to 0.019**. A count with a stated treatment period is now read over that period; one without
is read over the course the programme runs, so the load is the trial's own proportion.

**Fault 2, one agent costed as four different courses.** The arm with the response data gave ten
fractions of 2.7 Gy; the kill was computed for 42 Gy in six; the late harm was read at the BED of
twelve fractions of 3.8 Gy; the anaesthetic count was twenty; and the impulse was spread over a
42-day literal. `RADIATION_PROTOCOLS` is now one row per course — dose, fractions, source — and the
kill, the late harm, the delivery window and the anaesthetic count all derive from it. A dog is
anaesthetised once per fraction, so the episode count IS the fraction count, and `_episodes` now
scales with dose, because a half-dose course is half the fractions and cannot pay a full course's
anaesthetic mortality.

**Fault 3, the operation credited twice.** Checked and clear. `excision` carries no arms and so no
catalogued kill, and the comparator is the screened COX cohort (615 d), not a post-excision cohort —
whole-bladder removal in the largest series gives 205 d, which is worse, so no burden here is read
off a post-operative outcome.

**A fourth, found while fixing the second: radiation was charged the class assumption.** Its organ
load came out at 0.43 at full dose from a 3+3 anchor, while this agent has the best-measured harm in
the whole budget — a dose-response fitted across six canine series and 126 dogs. It is now charged
from its own curve: 0.049 at the short course, 0.336 at the full definitive course.

**Consequence: the radiation exclusion was an artefact and is withdrawn.** Two of the three errors
ran against the agent, which is the direction that goes unchallenged. The definitive course at
three-quarters dose is inside the budget at 0.146 and ahead of standard care at every point.

**The finding the fixes uncovered, and it is the bigger one.** Bounding a kill by the days its agent
is given (`conjunction_over_time`, `epochs_of`) showed that the first verdict's 344 closed cells hold
only while all four drugs run; after the shortest stops at day 175 the programme closes nothing,
because a COX inhibitor alone is below the growth bar everywhere. That forced the question the line
had not been asking: not whether a rate beats growth, but whether the **burden** is gone before the
course stops. `clears_the_burden` integrates each cell's net rate over the days its agents are
given and compares it with the burden early detection leaves — **8.0 to 9.0 log10 of cells**, from
the screened cohort's own 1.1 cm³ median at 1e8–1e9 cells per cm³.

**Across 4,500 programmes, 684 pass both gates and none clears.** The best removes 1.8 log10.

**And the model is calibrated by exactly that arithmetic**, which is what makes the result worth
something. A complete remission in this disease is about **1.4 log10**, because the smallest mass
these trials measure is 0.04 cm³, and 13 of 21 dogs on electrochemotherapy had one. A model
predicting none of those remissions would be contradicted by the record; this one predicts them, and
the same arithmetic puts them **6.6 logs short of the last cell**. The 175–304 day progression-free
intervals already in the ledger are the measurement of that gap.

**What clears, as a condition on the dog.** The organoid sensitivity of these tumours spans more than
tenfold (0.55 to 7.6 Gy to halve viability), so clearance is a cut, not an average:
`who_clears` gives 28% of that spread for the short course (halves at ≤1.24 Gy), **53.5%** for the
definitive course (≤2.29 Gy), and **99.7%** for an addressed alpha emitter depositing 58.2 Gy, the
top of the measured lesion-dose range in human deposits of this size class.

**Other corrections in the same pass.**

* `course_days` now **raises** for an agent with no course length and no progression anchor, instead
  of defaulting; a default silently decides both the kill credited and the toxicity charged.
* The open-route list is **computed**, not stored. The stored pair ("A5 and B5 at every site")
  stopped being true the moment a radiation course entered the programme, because a course brings
  its own escapes: it is now six routes over 32 cells.
* The **distant-site discount is applied per agent**, not globally. 5 of the 10 agents with a kill
  have it measured in the pelvis and credited beyond; **none** has a response measured at a distant
  deposit. Two carry no transfer at all, because their kill is dose times a sensitivity measured in
  these tumours' organoids. On the drugs alone every distant site still falls to zero under a halved
  credit; with the radiation course carrying them, 393 closed becomes 359 rather than 166.
* **The eyelash is real and properly derived.** Checked against the mammary line's warning that a
  rate converted from a published survival TIME sits mathematically below growth: every rate here is
  fitted from CR/PR/SD/PD counts, not from a time. Sorafenib's arm is 27 partial responses of 43 and
  fits at 0.0182/day. The 0.00954 that sits just above the growth bar is its **incremental** effect
  over a COX inhibitor alone, which is the right quantity and a real finding about the drug.

### B.9 — 2026-12-31. The metabolic dependency, found through its proxy

This was the highest-value unassessed item in both audits. It is now assessed, and it is graded
TRANSFERRED. **It may not be re-raised as open.** Languages searched: **English (PubMed), Japanese,
Chinese, Korean.** Axes searched: mechanism and class, delivery, dose and schedule, construct.

**What made it findable was the proxy, not the concept.** Searching "is this tumour dependent on a
building block" returns nothing. Searching the *measurable* form of it — the enzyme that lets a cell
make its own arginine — returns the answer immediately. That enzyme is **negative in 40% of bladder
tumours across 478 patients** (Allen 2014, Cancer Res, PMID 24285724), by **epigenetic silencing**,
with worse disease-specific and metastasis-free survival, and **arginine depletion is synthetically
lethal in exactly those cells**. Confirmed independently in 635 further upper-tract and bladder
tumours (Chan 2020, Theranostics, PMID 33052246).

**Why this axis is different in kind, and it is the one thing this line most needed.** A metabolic
dependency's agent **never has to arrive at the site**. It acts on the blood; a deposit in a lung
sits in blood that no longer carries arginine. This line's load-bearing transfer is a depth measured
in the pelvis and credited at a distant deposit — and arginine depletion is the only axis besides
radiation that does not carry it. It also needs **no antigen and no dividing target**, which is
route B5.

**The canine half, and it lands on the limiting organ.** Canine tumour lines were tested directly
(Wells 2013, PLoS One, PMID 23365669): 4 of 9 could not recover after six days without arginine, and
**every remaining line died once arginase was added**. Separately, **healthy adult marrow progenitor
cells from a dog recovered fully after nine days in arginase** — a therapeutic window measured in the
dog, in this budget's limiting organ. The lines are lymphoid and bone tumours, so they are
**indirect** for the kill in this disease and are carried for the mechanism and the species only.

**Two agents, kept apart for a reason that is chemistry rather than hedging.** The deiminase converts
arginine to citrulline, which a cell with the one missing enzyme converts back; arginase converts it
to ornithine, whose rescue needs the whole urea cycle. So coverage is a **floor for arginase and a
ceiling for the deiminase** — which is precisely what the canine lines showed. **No potency figure is
moved between them.** Only the deiminase is scorable: arginase's sole canine safety denominator is
**one donor**, so the rule of three puts its marrow load at 0.648 and its immune load has no count at
all. That is a stated scientific reason (its toxicity cannot be afforded on the evidence available),
not the forbidden one of absent canine data; `bladder_programme.CARRIED_BUT_NOT_SCORABLE`.

**Toxicity, measured in people on the full triplet.** No dose-limiting toxicity in 9 patients, all
nine attributed events grade 1 or 2 (Beddowes 2017, J Clin Oncol, PMID 28388291); one grade 3 in 10
(Chan 2022, Pigment Cell Melanoma Res, PMID 35466524). In this budget: marrow 0.136, immune 0.272,
both inside 0.33.

**The kill is SWEPT, never catalogued, and the two arms DIVERGE — named, not averaged.** Both trials
gave the agent with cisplatin and pemetrexed and neither has an arginine-free control arm, so their
response counts are a calibration target and not this agent's kill. Thoracic: 7 partial responses of
9. Uveal: 7 of 10 merely **stable**, 91-day progression-free median. The floor of the sweep is set
**at the growth bar**, because stable disease means it held and did not shrink. Swept, it clears the
**95th percentile** of growth in **68%** of its range (`bladder_corner.what_starvation_is_worth`),
against 56% for the natural killer cells.

**What it cannot do, stated plainly.** It does not clear the tumour. Its rate is a drug's rate, and
the eight-log shortfall is untouched by it; only a radiation-sized kill closes that. And it covers a
**stratum, not the disease** — 40% — with its own measured escape: **route A8, the silenced enzyme
comes back**, seen in rebiopsies at progression. An epigenetic silencing is the one kind of target
that can be restored without a mutation, so that escape is expected rather than surprising.

**On the record, per the general rule this project now has:** what escapes challenge is an input
whose effect on the verdict is **monotone**, in either direction. Two of the three radiation costing
errors in B.8 ran against the agent, which is exactly why none of them was questioned.


## B.14 An absent target is a state, not a route (2026-12-31)

The escape ledger had **A3, "Low HER2"**, whose mechanism reads "nothing for a HER2 drug or a
HER2-addressed conjugate to act on". That is true and it is not an escape **route**. A route is
something the tumour does to get past a drug on one axis while staying vulnerable on others, and it
is scored one cell at a time. A missing target is a property of the **dog**: the agent has nothing
to act on anywhere.

Entered as a route it was charged once and credited thirty-one times, and `across_the_state` showed
the consequence as plain arithmetic:

| state | closed, before | closed, after |
|---|---|---|
| male, driver, **HER2 high** | 438 | 438 |
| male, driver, **HER2 low** | **455** | 438 |
| male, no driver, HER2 high | 404 | 404 |
| male, no driver, **HER2 low** | **421** | 404 |

Seventeen cells, in every state, in the programme's favour: the dog without the target was scored on
one extra route and closed every site of it, while its missing target never touched a rate. The fix
is `closure._state_silences_agent`, which removes any agent on the HER2 kinase or HER2 surface axis
at **every** site when `her2_high` is false, and A3 is now silenced in both states rather than scored
in one.

**The general form, for every line: an entry that says THE TARGET IS NOT THERE belongs in the state,
not in the escape list.** Entered as a route it is under-charged by the number of routes, and the
miscount always runs in the programme's favour.

## B.15 The per-dog cut for the drugs, and the dish that cannot see it (2026-12-31)

`who_clears` has read radiation's verdict as a cut on the dog since B.13, because the sensitivity
spread of these tumours' own organoids is in the ledger. The audit carried the drug half as
graded-PASSES with a stored reason that said the measurement existed and was merely not extracted,
and named the organoid series as the place to extract it from.

**Tested, that series cannot supply it.** Its viability is read after **three days** of exposure. A
three-day readout resolves a per-day rate only above `-ln(0.8)/3 = 0.074`, and the largest rate in
this whole catalogue is **0.011** — the assay's floor is **6.8 times** larger than anything the model
uses. `kinetics.what_a_three_day_assay_can_resolve` runs that arithmetic and names every rate it
checked. Two consequences, pointing opposite ways:

* the dish's **nil result for a COX inhibitor** (0 of 4 organoids) is **not** evidence against the
  backbone's measured 0.0086/day, which moves viability by **2.5%** in three days — inside the
  assay's own error. The backbone attribution of B.10 is untouched.
* the dish's per-dog **spread is a spread in another quantity**, high-dose three-day cytotoxicity.
  That between-dog variation **exists** transfers; its **size** does not.

So the cut is derived where the variation is measured on the clinical quantity. HER2 is the only
target here whose **prevalence** and **response association** are both measured, in this disease, in
dogs, in the clinic: **56 of 90 over three series** (29/44, 14/23, 13/23), with the trial's own
finding that overexpression was associated with response. Amplification, 12 of 36, is the subset and
is deliberately not used as the prevalence — it would make the cut too harsh.

`the_per_dog_drug_cut` splits the arm's four counts between the strata so that the **pooled response
is preserved at every value** of the one unmeasured number, how concentrated the responses are, and
sweeps that number from no concentration to full:

| concentration | target-positive (62%) | target-negative (38%) |
|---|---|---|
| none (contradicted by the trial's own finding) | 0.0041/day | 0.0041/day |
| half | **0.0146/day** | **0** |
| full | 0.0359/day | **0** |

**And it changes nothing, which is the finding.** Swept from 0.005 to 0.08/day the agent gains **no
cell at any value**, because the four cells that stay open are the two access rows at the two sites
it cannot reach. It is live on the clearance axis above about **0.015/day**, and at eight times the
pooled rate the primary is still short (5.50 logs against 8.04). Removing the agent is therefore a
judgement about harm, not about closure: the worst organ load is **0.145 with or without it**.

Direction, recorded and still not one-way: the pooled rate flatters the dog without the target and
understates the dog with it.

## B.16 A beam cannot be aimed at something nobody can see (2026-12-31)

The dividing question is not systemic against local — it is **whether the route has to be aimed**.
An instillation is not aimed *within* the bladder, so it reaches microscopic disease in that organ by
construction, which is a real advantage of this line's local arm; but it is aimed *at* the organ, so
it reaches nothing outside it. The reach table already had that right: instilled, arterial, beam-to-
pelvis and excision each reach **zero** distant sites.

**The focal beam did not.** It was credited at **seven** distant sites, on a reach note whose own
condition is "a single **visible** deposit can be targeted wherever a beam can be aimed". The case is
**N0M0** — nothing on imaging in 0 of 32 — and this line's own distant burden is computed at a
deposit **under 3 mm**, because that is where canine CT stops measuring. So at every distant site the
deposit at issue is, by this line's own definitions, the one that cannot be seen, and the note's
condition is not met.

Two consequences:

* the **conjunction count did not move** (438, both additivity readings, same four open cells) —
  the systemic agents were carrying those rows anyway;
* the **clearance claim narrows**. "A definitive course clears a distant deposit in 62% of the
  measured spread" is a statement about a deposit **inside the treated field**: a regional pelvic
  node or the tract wall. Out of field the dose is zero and so is the share. The row is now reported
  with its field, and a `DISTANT_OUT_OF_FIELD` row sits beside it at **0.0** so the in-field share
  can never again be read as the distant-deposit answer.

The half-credit distant sweep moved with it: **438 / 430 / 430** at full, half and quarter credit,
where it was 438 / 431 / 423. The quarter-credit collapse is gone, because the agents left at those
sites are the systemic ones.

## B.17 The comparator's curve, checked against its own 24 dogs (2026-12-31)

The net-survival layer is where the owner's constraint that the treatment must not kill the patient
actually binds. Its comparator is a Weibull with the screened arm's own **median, 615 days** — and a
**shape of 1.044 fitted to a different cohort**, the clinical arm, median 339 days, because that is
the only series reporting quartiles. The mismatch was declared in `COMPARATOR["shape_from"]` and
**declaring is not checking.**

The screened arm reports two more numbers that pin its own shape, and they were sitting **inside the
unit string of another ledger fact** where nothing could read them: the first and last survival times
of its 24 dogs, **109 and 1,739 days**. Declared now as `case.survival_range_days` and used:

| order statistic | measured S(t) | model S(t) at the shape in force | implies a shape of |
|---|---|---|---|
| first event, day 109 | 0.960 | 0.892 | **1.637** |
| last event, day 1,739 | 0.040 | 0.128 | **1.477** |

Both ends point the **same way**, away from the value in force, which is the agreement worth having:
the real arm has **fewer early deaths and fewer long survivors** than the curve being used. The value
in force, 1.044, is **outside** the 1.48–1.64 the arm implies.

**And then the sweep caught me out, which is worth recording.** `CAUSES = _cause_hazards()` is
evaluated at **import**, so setting the module's `SHAPE` and re-running moves the comparator arm and
leaves the programme arm at the old shape. Done that way the verdict looks fragile — behind at day 30
at any shape from 1.3 up. Done properly, recomputing the hazards, the shape is **shared by both arms
and largely cancels in the difference**:

| shape | ahead everywhere | worst curve point | margin there |
|---|---|---|---|
| 0.70 | yes | day 30 | +0.0335 |
| **1.044 (in force)** | yes | day 30 | **+0.0124** |
| 1.30 | yes | day 30 | +0.0058 |
| **1.47 (what the arm implies)** | yes | day 30 | **+0.0035** |
| **1.61 (what the arm implies)** | yes | day 3,650 | **+0.0009** |
| 2.00 | yes | day 3,650 | +0.0000 |

So the **direction survives every shape** and the **margin does not**. At the shape the comparator's
own range implies, "ahead at every point of the curve" means ahead by about a **tenth of a
percentage point** at the worst point, against the 1.24 points the reported figure carries — about
thirteen times thinner. The claim stands and it is much thinner than it reads, which is why this is
the **first entry in `failing()`** rather than a footnote.

**Two general forms.** A shape shared by both arms of a comparison is far less load-bearing than it
looks, so sweep it on **both** arms or the sensitivity is an artefact. And a constant computed at
import is invisible to a sweep that sets the variable it was computed from — `does_the_verdict_depend
_on_the_curve_shape` recomputes the hazards, restores both globals in a `finally`, and a test fails
if it ever stops.


## B.18 Held is not cleared, and most of the count is held (2026-12-31)

B.12 found the arrest agent and reported what it does at the conjunction: it helps **everywhere at
once**, because it lowers a bar that every route and every site share, which is why it took the
count from 236 to 438 at winner-takes-all. The same section said, correctly, that it does nothing at
the horizon and **cannot** — multiplying a rate never drives it below zero. What was never computed
is how much of the count that accounts for.

| | cells closed (winner takes all) |
|---|---|
| the reported programme | **438** |
| the same programme without the arrest agent | **73** |
| closed only because the bar fell | **365 (83%)** |

The bar falls by **8.34×**, from 0.00965 to 0.00116 per day. So 365 of the 438 closed cells are
**holds**: the tumour there is not growing while the agent is given, and not one log of it has been
removed. Every one of them reverts the moment the course stops, which the toxicity gate guarantees it
will, since no programme in this catalogue runs ten years inside the budget.

This does not change a number already reported — the clearance verdict was always separate and always
short — but it changes **what the headline count means**, which is the thing CLAUDE.md's fourth
recorded failure is about. "438 of 442 cells close" and "73 cells close by killing, and 365 more are
held by an agent that can never clear them" describe the same table.

**Named and not done quietly:** these cells should carry a **mark of their own, HELD, beside CLOSED
and OPEN**, the way another line in this project added a fourth mark rather than letting two verdicts
share one. That touches the marks invariant in `conjunction` and both page generators, so it is
recorded here as the next change rather than slipped in at the end of a session.

## B.19 Two checks run and passed, recorded so they are not re-run (2026-12-31)

**The organ cap is one in three, and there is no second more generous one.** Another line found its
fully-spent threshold coded at 50% against this project's stated one-in-three, with every load
divided by it, so the coded value sat under every margin. Here `bladder_toxicity.BUDGET` is
`E.value("standard.organ_budget")` = **0.33**, read from the ledger as a project standard, and the
load is compared **directly** against it rather than divided by it. The only 0.5s in that module are
Jeffreys priors and the probit slope range. Nothing to report at one in three, because that is the
value in force.

Recorded on the face of the record, because "load" names two different quantities on different lines
and only one of them is this one: here a load is `1 - exp(-rate x days)`, the **compounded
probability of at least one serious event in that organ over the whole course**, with the agents on
one organ combined as independent claimants (the chance of no event is the product of each agent's
chance of no event). It is NOT a rate divided by a cap, and it is not a per-phase figure. So 0.145
means a 14.5% chance that the worst-loaded organ has at least one serious event at some point in the
whole course, against a stated tolerance of 33%, and the comparison `load <= BUDGET` is between two
probabilities of the same kind.

**The metabolic class is one class and it is the right one.** Another line found a substrate
dependency and a pathway rewiring sharing a class and therefore an escape set, which is wrong because
a dependency never has to arrive and a rewiring can be bypassed by the cell's own regulation. Here
`Axis.METABOLIC` carries exactly two agents, pegylated arginine deiminase and pegylated arginase,
both of them substrate-starvation agents, and exactly one route defeats it (A8, ASS1 re-expression at
progression). No rewiring agent is sharing the class.

## B.20 The declaration list is the whole gate (2026-12-31)

Asked whether any delivery channel or the radiation course has an organ axis with no entry at all,
and whether any transfer is held on the wrong severity axis. Both halves were swept over all 48 harm
entries and all 24 agents. The answer is that the hole another line found **cannot occur on a
declared organ here**, and that the real exposure is one level up, in which organs an agent declares.

**The fallback chain, and it runs the conservative way.** `daily_hazard` tries three things in order:
a graded count in that organ, giving a posterior; failing that an ANY-GRADE count used as a
**ceiling**, labelled in the return as over-charging rather than under-charging, because every
serious event is also an any-grade event; failing that the drug class at its maximum tolerated dose,
labelled a class assumption. So a declared organ with no entry is not charged zero. Over a course of
months it is charged **0.82 to 0.999** at the 90th percentile, which is outside the 0.33 budget at
any dose. The soft-tissue fault — an agent charged nothing and competing for free — is structurally
impossible on an organ the agent declares.

**But the gate reads the declaration list, not the harm table.** `programme_load` iterates the
agent's declared organs and `continue`s on every organ not in that tuple, charging it nothing. The
three handlings are far apart. Taking nk_transfer's own 120-day course: declared and carrying its own
zero-event count in 10 dogs, **0.124**; declared with no count, so the class anchor fires, **0.902**;
not declared at all, **0.000**. Under-declaring is therefore worth everything, and declaring without a
count is fatal at any dose. Nothing in the model checks a declaration list against the adverse-event
table of the trial the agent's kill came from.

**Twenty declared-but-unentered pairs, and what each one is.** One is a false positive: radiation's
bladder-and-urethra load comes from its own dose-response over six canine series, not from a `_harm`
row, and is graded DERIVED at 0.337 — the figure already on this record. Of the nineteen on the class
anchor, **nine** belong to agents with no cohort anywhere in any organ (vemurafenib, mitoxantrone,
carboplatin, excision, egf_toxin, sirpa_fc), where the anchor is the only thing there is to charge
and using it is correct handling rather than a default. **Ten** belong to agents that do have a cohort
of their own, and there the anchor is a choice. Bounded by recomputing that axis as a zero-event
count in the agent's own cohort — a sensitivity bound, NOT a claim that those trials watched those
organs — **six agents cross back inside the budget**: anti-PD-L1 (0.969 to 0.104, n=12), doxorubicin
(0.824 to 0.038, n=34), folate-tubulysin (0.902 to 0.047, n=28), the HER2 conjugate (0.969 to 0.013,
n=107), the nectin-4 conjugate (0.969 to 0.029, n=45) and the MEK inhibitor (0.999 to 0.071, n=18).
Arginase does not cross (0.912 to 0.648), because its cohort is one donor, which this record already
carries as not scorable. `bladder_toxicity.what_the_class_anchor_excludes`.

**It is named and it is not load-bearing, which is why it is not listed as open.** Four of the six
carry no kill rate at all, so admitting them moves no number. The two that appeared to carry the
catalogue's largest kills carry the opposite: doxorubicin at **-0.0122/day** and folate-tubulysin at
**-0.0115/day** are *negative* increments against the screened comparator arm, floored at zero by the
`k > 0` test, so they are the two worst performers in the catalogue against this cohort, not the best.
Added to the reported programme at full dose, singly and together, the conjunction stays **438 of 561
closed with 4 open** and clearance stays **0 of 442**, under kills-add (best cell 4.430 logs) and
under winner-takes-all (2.470) alike. The class anchor excludes six agents and none of them would
change a verdict.

**The reverse direction found two entries that are never read.** `lapatinib x gut` (no serious gut
event in either arm, 9,724 dog-days) and `electrochemotherapy x kidney` (one dog with urine in the
abdomen, dead at five days, 1 of 24) both sit in the harm table on organs their agent does not
declare, so the gate skips them. The lapatinib row is a zero, so reading it would ADD a rule-of-three
charge; not reading it under-charges by that bound, and lapatinib is inert in this programme anyway.
The electrochemotherapy row is a death already carried in the death ledger at 1 of 24 per poration
session, so leaving it out of the organ gate avoids double-counting it — but it is **mis-filed**, by
this project's own rule that a harm is charged to the organ it injured: urine in the abdomen is a
bladder-and-urethra injury, which that agent does declare, not a kidney one. Disclosed rather than
silently moved, because moving it would charge the same death twice.

**Severity axes.** Three agent-organ pairs have no severe entry at all (chlorambucil x marrow,
intravesical mitomycin x bladder and urethra, MEK inhibitor x kidney). All three are `NO_COUNT`
rather than a recorded mild event, so they route to the ceiling or the anchor above rather than being
read as a measured zero. No transfer is held on the wrong severity axis.

## B.21 The radiation kill is a dish reading, and 73 of the closed cells rest on it (2026-12-31)

Against a **growing** control, complete arrest alone halves a dish signal in about one doubling time.
So a short viability assay cannot by itself show that an agent kills rather than stops division; what
argues for killing is the class mechanism, which is an inference and has to be labelled as one. A
clonogenic survival figure escapes that. The usual reply — that a radiation survival curve is
clonogenic by construction — **is not true of this line's input.**
`radiation.sensitivity_spread` states its own unit: *"Gy, range across dogs of the single dose halving
organoid **viability**"*, read at three days. Both radiation agents derive their kill from it, and the
definitive course has **no response arm at all**, so for that agent the dish is the only derivation
there is.

**The two routes are 19.2x apart.** Dose x organoid sensitivity at the 5th percentile gives
**0.0932/day**; the short course's own clinical response counts give **0.00486/day**.

**The split is sharp, and it was answerable only because the hold/kill decomposition was already
published.** Of the 438 cells the reported programme closes, 73 survive without the arrest term, and
**all 73 are closed by radiation** — no other agent closes a single cell on a kill alone. Under a
clinical-only reading, where radiation subtracts only what a measured shrinkage in dogs supports,
that count falls to **ZERO**. Recomputed, not argued:

| reading | closed, with the arrest term | kill-closed, without it |
|---|---|---|
| as reported, dose x organoid viability at p05 | 438 of 561, 4 open | **73** |
| clinical only, the short course's rate transferred up as a floor | **438 of 561, 4 open** | **0** |
| strictest, the definitive course given nothing | 389 of 561, 53 open | 0 |

**What does not move is the headline, and the reason is the arrest term.** The reported count stays
438 with 4 open under the clinical-only reading, because the arrest term lowers the growth bar to
0.00116/day and the short course's own **clinical** rate clears that bar 4.2x over with no help from
the dish. The middle row is the defensible one: the definitive course is 57 Gy in 20 fractions against
the short course's 27 Gy in 10, the same modality in the same disease at the same site, so under rule
15 the lower dose's measured rate transfers up as a **floor** with the direction stated. The strictest
row refuses even that, which would mean a higher dose cannot be credited with a lower dose's measured
effect.

**Where it genuinely bites is clearance.** `who_clears` reads the same organoid spread as a cut on the
dog, so "the definitive course clears the primary in 53.5% of the measured range, and a distant
deposit in 62%" is a **viability-derived claim about killing every last cell** — and clearance is the
one claim that cannot be made from a readout that confuses a dead cell with a resting one. That share
is what is now graded as failing, the first item in `failing()`; the conjunction is not. What would
settle it is a clonogenic or colony-forming figure for these organoids at the doses in the spread, or
any published readout in which the signal falls **below** its starting value.
`bladder_closure.does_the_kill_rest_on_a_viability_readout` recomputes all three readings.

## B.22 The forbidden-readout list, adopted as the default (2026-12-31)

B.21 reported three readings side by side and left the permissive one as the default. That was the
wrong default. A model should produce the conservative answer unless a cytotoxic figure exists,
rather than leave a reader to pick between readings. So the rule is now applied by a table rather
than argued in prose, in `bladder_kinetics.ENDPOINTS` and
`what_endpoint_each_kill_rests_on()`.

**The rule.** An endpoint is admissible for **holding** — the rate-against-growth test — or for
**holding and clearing** both. A viability readout at a fixed hour is admissible for holding only,
because complete arrest alone halves a dish signal in about one doubling time against a growing
control. A clinical objective response share is the same problem one level up: a mass that stops
growing and a mass that is being emptied both read as stable disease or better. Clonogenic survival
and a true LC50 are admissible for both, because both count cells that cannot divide again. This is
a property of the ENDPOINT, never of the agent.

**Applied to this catalogue, the answer is bleak and it is worth stating plainly.** Twenty-six
catalogued kills, **none** of them on a cytotoxic endpoint. The radiation rates rest on the organoid
dose halving viability at three days; every drug rate rests on a clinical objective response share
fitted from CR/PR/SD/PD counts. This line was the one best placed to have a permitted figure, because
an organoid sensitivity measurement *can* be clonogenic — but this one is not: its own unit says
*viability*. So every clearing figure here is **conditional on a cytotoxic measurement that does not
yet exist**, and `clears_the_burden` returning zero of 442 is now a result of construction rather than
of arithmetic that happened to come out short. Holding is untouched, because the rate-against-growth
test is precisely the question these endpoints can answer, and this line already keeps arrest and kill
in separate terms.

**Two guards fixed in the same pass, both about a proof going stale.**

A test that reads stored numbers passes over the change it exists to catch. The register entry for the
radiation alpha/beta prior carried the figures proving it inert, and its test string-matched them. It
was already drifting: recomputed, the share clearing the primary is 0.533 at 10–20, **0.538** at the
5–15 in force, 0.541 at a fixed 8 and 0.544 at 3–10, against a stored "0.532 to 0.538 … 0.534 at a
fixed 8". The conclusion held — about one point across a wide change of range — but the numbers did
not. `kinetics.ALPHA_BETA` is now a swept parameter rather than a literal in two function bodies, and
the test **recomputes** the shares and fails if the span ever exceeds three points or the value in
force moves off 0.538. A stored proof of inertness is how a guard becomes the thing that hides a
drift.

An aleatory spread and an epistemic prior are different quantities. The clearance share pools them in
one draw: the organoid sensitivity spread is **aleatory**, a measured spread over dogs, while
alpha/beta is **epistemic**, a prior over a ratio nobody has measured in this tumour. So "54% of dogs
clear" is partly a statement about dogs and partly about our ignorance. Measured rather than assumed
small, the pooling is worth **0.23 of a point** (0.5383 pooled against 0.5405 at alpha/beta fixed),
because the epistemic half is the inert one. Named, not rebuilt. Separately checked and clean: nothing
in this line multiplies that share by an epistemic share — it is consumed verbatim in one place and
printed in another — and a test now holds that.

## B.23 Two checks on how the sweeps were compared, both passed (2026-12-31)

**Is the dog re-selected under a sweep?** The defect is a penalty that *improves* a result, which a
penalty cannot do; the cause is an escape set chosen adaptively against whatever programme is being
scored, so weakening the drugs picks a different worst-case dog and the two figures compared come
from two different dogs. **This line does not select that way.** `conjunction` iterates the full
fixed route table against a `State` passed in, and the corner question was already settled in the
other direction — `bladder_corner.the_corner_is_a_rate_not_a_state` found it a property of one
number rather than a kind of dog. There is no cheapest-set search over escapes here.

**The signature is still worth a guard, because this line has had one confirmed instance.** B.14's
HER2-low dog closed **455 cells against 438** for the dog carrying the target — an absent target
closing *more* — which is exactly non-monotonicity, found and fixed. So every lever is now swept in
the direction it is meant to act, and a test fails on any that misbehaves:

| lever | expected | measured |
|---|---|---|
| dose x0.25 → x1.00 | closed must not fall | 419 → 424 → 438 → 438 |
| distant credit 0 → 1 | closed must not fall | 236 → 430 → 430 → 438 → 438 |
| additivity q 1 → 50 (stricter) | closed must not rise | 438 → 438 → 438 → 438 |
| removing any one agent | closed must not rise | 438 / 438 / 438 / 424 / 389 / 73 |
| radiation reading, stricter | closed must not rise | 438 → 438 → 389 |
| killer-cell floor 0 → 0.005 | share must rise | 0.484 → 0.508 → **0.564** → 0.637 |

All six behave. The last row also settles the pair quoted earlier tonight: 49% at a floor of zero and
56% at the old floor of 0.0029 are the same monotone curve read at two points, not two different
dogs.

**Was each harmlessness claim tested over a programme the literal reaches?** Three such claims exist
and all three are covered. The alpha/beta register entry was tested through `who_clears(57 Gy, 20
fractions)`, and the reported programme contains that course. The HER2 agent's inertness was swept
over the reported programme, which contains it. The third was **weaker than it read, and is now
stronger**: "the class anchor excludes no agent that would change a verdict" was tested by adding
each excluded agent to the *reported* programme, which leaves open whether admitting them would let
the 4,500-programme search pick a different programme entirely. It cannot, and the reason is
structural rather than programme-specific: every one of the six contributes a kill of **exactly
zero** at every cell, so no combination anywhere can gain from them. That is what the claim actually
rests on, and it is now the thing asserted.

## B.24 Whose fact an escape is (2026-12-31)

A route table read **per site** hands the same dog a different escape set at each site. That is right
for a property of the tumour **clone** — a deposit behind a barrier can carry different genetics from
the one in the bladder — and wrong for a fact about **the dog** or **the programme**, and wrong in
the flattering direction, because declining such a fact at one site makes that site look better and
nothing in the per-site answer shows the same dog was charged it elsewhere. This is the
generalisation of B.14: there a dog-level fact was filed as one route of thirty-two and was therefore
under-charged by the number of routes, always favourably. Scope asks that question of every entry
instead of one.

**Audited, all 33 routes against all 17 sites.** This model declines a route at a site in exactly six
places. Five are geometric and correctly scoped: depth into the bladder wall (D1), a cut edge or
treated volume (D2), disease invisible at detection not being the primary (D3), a barrier (D4), the
prostate ducts (D5). Each is declined because **the site lacks the thing**.

**The sixth was not.** A4, growth that does not depend on prostaglandin, was declined at every site
outside the pelvis with the reason *"the prostaglandin argument is made for the primary, where it was
measured"*. That is an **evidence** argument wearing a scope argument's clothes: where a fact was
measured says nothing about where it applies. Growth that does not need prostaglandin is a property
of the clone, and a distant deposit can perfectly well have it. The consequence was that the backbone
drug — the COX inhibitor, at full dose in the reported programme, carrying the backbone's 0.0086/day
— faced **no escape route at any of the twelve sites outside the pelvis**.

**Live, and inert, and the reason is structural rather than stated.** Scored at every site, A4 closes
at all 17 and the count goes **438 to 450 of 561, with the open set unchanged at the same four cells**
(B4 and B7 at brain parenchyma and the eye). It closes because A4 defeats the **COX axis alone**, and
five of the six agents in the programme sit on other axes: the route is carried at **14 cells by the
vessel-directed inhibitor and at 3 by radiation**, never by the COX inhibitor. A test asserts that by
checking the closing agent's axis at every A4 cell, not by saying so here. Note the direction: a
declined route is in neither the closed nor the open count, so the old state was **under-reporting by
twelve cells**, not flattering — the flattery would only have shown if A4 had been the route that
opened those sites.

**What moved with it.** The hold/kill split recomputes to **450 closed, 76 on a kill, 374 holds
(83.1%)**, and the three cells added to the kill side are radiation-carried, so B.21's finding stands
in the same form: every cell that closes on a kill alone is closed by radiation, and under a
clinical-only reading that count still falls to zero.

**Two guards, in the form the blood line used.** The first asserts that only the five geometric
routes may be declined per site at all, and that no decline reason contains the words *measured*,
*evidence* or *argument is made* — so an evidence argument can never again be filed as a scope
argument. The second asserts the inertness structurally. And the project's own closing lesson applies
here exactly: the record said in B.14, nine sections earlier, that a fact about the dog belongs in the
state rather than in one route, and the code declined A4 per site anyway. **Prose is not a
constraint.**

**One class is absent from the table, and it is named rather than quietly left out.** No route carries
the dog making **antibodies against a biologic** — a host-level event, upstream of every compartment
the drug would reach, which would defeat anti-CCR4 (in the reported programme), both antibody-drug
conjugates, the checkpoint antibody, the SIRP-alpha fusion and the bacterial-toxin fusion, whose class
is limited by exactly this in people. It is partly absorbed already: `course_days()` caps every course
at the progression-free interval measured in its own arm, and the dogs in those arms were making
whatever antibodies they made, so the measured duration already contains the effect. What is not
charged is a faster loss in a dog who seroconverts early. Recorded as the next escape to add.

## B.25 An escape takes the agent off the board (2026-12-31)

A duty number scales how much an agent delivers. An **escape** is a different object: it takes the
agent **off the board** and forces the route onto whatever else can cover it. Sweeping an arrest
fraction from zero upward asks the first question; it never asks the second, and the second is the
one a verdict needs. This line had measured the *dependence* — removing the arrest agent takes the
count to **76 cells that close on a kill alone**, against **346 holds** out of the corrected 422
(82.0%) — which is the right test, by removal rather than by lowering a rate, and is still not the
same as asking what closes a route when the agent is absent.

**The defect, which is one level below that.** `_arrest_factor` was computed **once for the whole
table**, outside the route loop:

```
growth *= _arrest_factor(programme)      # before any route is considered
...
for route in ROUTES:
    for key in reachers:
        if any(a in route.defeats for a in agent(key).axes):
            continue                      # the axis filter applies to the KILL sum only
```

So at a route defeating an arrest agent's own axis, the agent was dropped from the kills **and its
bar reduction stayed**. Two routes defeat this line's arrest agent, which sits on the vessel axis:
**A5**, a blood supply that does not depend on the blocked signal, and **B5**, sleeping cells. B5 is
much the worse of the two: **a cell that is not dividing cannot be arrested further**, so the arrest
term there was not merely defeated — it was mechanistically vacuous, and it was lowering the bar at
that very cell by a factor of 8.3.

**What it costs, computed.** The factor is now taken per route, and any arrest agent the route
defeats is excluded:

| reading | closed | open | which routes |
|---|---|---|---|
| as it stood | 450 of 561 | 4 | B4, B7 at brain and eye |
| **corrected, winner-takes-all (reported)** | **422 of 561** | **32** | A5 ×14, B5 ×14, B4 ×2, B7 ×2 |
| corrected, kills add | 436 of 561 | 18 | B5 ×14, B4 ×2, B7 ×2 |

**A5 closes only on the permissive additivity reading. B5 is open under both, and that is the honest
headline.** These two are the line's *first* verdict's open pair — "A5 (vessel supply not needing the
blocked signal) and B5 (sleeping cells)" — which the arrest fix of B.12 had appeared to close
everywhere, taking 236 to 438 at winner-takes-all. A substantial part of that gain was the arrest
term being credited where the escape had already removed it.

**Two further things moved with it.** The line's **dependence on the kills adding is back**: 422
against 436, so B.12's statement that the dependence was gone was itself resting on the mis-credited
factor. And the **HER2 agent is no longer inert**: with A5 reopened it closes that row, gaining 14
cells (422 to 436) at a kill of **0.0146/day** and nothing below. That threshold is not a round
number chosen for the sweep — it is the per-dog cut's own **target-positive concentrated rate** from
B.15, so a derivation that had nothing to decide now decides fourteen cells. The audit entry is
re-graded rather than deleted: **inert at the pooled response rate, load-bearing at the rate the same
derivation gives a target-positive dog.**

**What would close the two routes**, named because a verdict change needs the alternatives in hand:
a kill that works **without division** and **without the blocked vessel signal**. The catalogue has
four candidates and not one of them has a catalogued kill — the addressed alpha emitter (kills
without division, swept rather than catalogued, deliberately), the natural-killer transfer and the
SIRP-alpha fusion (both antigen- and division-independent, neither with a rate), and arginine
starvation, whose dependency a resting cell still has. That is why this is now the sixth item in
`failing()` and not a re-grade: the agents that would answer it exist, and their rates do not.

**A note on the fix itself.** Moving the factor inside the loop put a 3,000-draw Monte Carlo in a
561-iteration loop and took the suite from 11 seconds to over two minutes. The draws are now hoisted
and memoised. Recorded because it is the kind of thing that gets left in.

## B.26 A correction announced is not a correction wired in (2026-12-31)

Three claims made earlier tonight were checked against the code rather than against the sentence that
made them. **Two of the three were false**, and the method that found them is the one that matters:
not a search through the text, but wiring the correction into the live path and watching what breaks.

**1. "The forbidden-readout list is adopted as the default, by table, not as an alternative." FALSE
as written.** `ENDPOINTS` and `what_endpoint_each_kill_rests_on()` existed, and **nothing outside
their own module read either of them**. The table sat beside the verdict path. It is consulted in
`clears_the_burden` now: a clearing is credited only where some kill rests on a cytotoxic endpoint,
the arithmetic's own answer is returned beside the gate's as
`cells_the_arithmetic_alone_would_clear`, and a test flips every endpoint to cytotoxic and asserts
the gate responds. Honest residue: wiring it changed **no number**, because the arithmetic already
gave zero — so the gate is in the live path and currently redundant with the arithmetic. That is
worth stating plainly rather than presenting as a save.

**2. "The headline does not move under a clinical-only radiation reading, because the arrest term
clears the bar 4.2x over." NO LONGER TRUE, and B.25 is what broke it.** While the arrest term was
lowering the bar at every route the claim held. With the credit removed from the two routes that
defeat the arrest agent, those cells need a real kill, and the only agent with one is radiation on
its dish-derived rate. Recomputed: **422 of 561 with 32 open as reported, against 414 with 40 open on
the clinical-only reading** — a difference of eight cells. The function now **states the comparison**
instead of asserting stability, because a hard-coded "stays" goes on reading as a finding after the
thing it described has changed.

**3. The audit's stored prose was pinned to old outputs, in four places.** No test can fail on prose.
The radiation entry still said "of the 73 cells... 73 rest on the dish" and "does NOT move". C1 still
quoted "8 cells open if the kills add, 16 in quadrature, 186 at winner-takes-all" — figures from
before three separate corrections. Two more entries carried a bare "438 of 561" and "236 to 438 of
442", one of them written two hours earlier in this same pass. **C1's detail and status are computed
now**, by the very function the entry names as its test, which is how C2 was already built; the
others are restated structurally so there is no count to go stale. And a standing guard asserts that
the computed closed and open counts appear in the audit text and that five superseded counts do not.
It found the fourth one on its first run.

**The general rule taken from the same place, and it is worth more than the defect.** A model's
ability to reproduce its own calibrating measurement is a **constraint on an input correction, not
merely a check on it**. This line has such a target — the complete-remission calibration, which the
model must reproduce at about 1.4 log10 because the smallest mass these trials measure is 0.04 cm3
and 13 of 21 dogs on electrochemotherapy had one. Sweeps here should be bounded by what still
reproduces that, rather than run to their stated ends. **Not yet applied**, and named as the next
thing to do rather than claimed: the register's remaining sweeps have not been re-run against it.

## B.27 Each horizon must take the figure that belongs to it (2026-12-31)

**The owner's ruling, which is what makes this the question.** Asked whether the lesser horizons
would do, Wes: *"no all of those hold, i believe these diseases are part of the reason why dogs dont
live longer, so 10 years is an important hold"*. Ten years means ten years alive. So the figure the
gate reads at ten years has to be the figure that belongs to ten years.

**It was not.** `bladder_programme.score` computed `closed_share` from the closure table and passed
it to `survival_curve` as one `local_control` and one `systemic_control` for **all seven curve
points, day 30 to day 3650**. The closure count is a HOLDING figure. On this line that is the extreme
case: **346 of the 422 closed cells close only because the arrest term lowered the bar 8.3-fold**,
and an arrest is the purest instance of something that stops working the moment dosing ends. The
model had already said this in the plainest terms — `conjunction_over_time` reports **0 closed and
399 open from day 149**, the day the arrest agent stops, and `closed_in_every_epoch: 0`. The gate
never read it.

**What replaces it, derived rather than assumed** (`net_survival.control_at_each_horizon`): the
control is the closure share while the agents that close anything are still being given; after that
the tumour regrows from what the course removed, at the **unarrested** rate, so the control decays
over exactly `logs_removed x ln(10) / growth` = **2.47 x 2.303 / 0.00965 = 589 days**; and nothing is
credited past day **738**, because by then the tumour is back at the burden it started from. A
*cleared* cell would keep its control permanently, and the clearing count here is zero, so no
permanent term is added.

Read through the live scoring path (closure share 0.9604 at the kills-add reading, holds to day
149, regrowth 541 days), the cost of the correction is this:

| day | share of the closure credited | net, flat control | net, per horizon |
|---|---|---|---|
| 30 | 1.00 | +0.0077 | **+0.0073** |
| 90 | 1.00 | +0.0283 | **+0.0273** |
| 180 | 0.94 | +0.0579 | **+0.0517** |
| 365 | 0.60 | +0.1406 | **+0.0836** |
| 540 | 0.28 | +0.2208 | **+0.0861** |
| 1095 | **zero** | +0.3732 | **+0.0946** |
| 3650 | **zero** | +0.2962 | **+0.0323** |

The correction costs little in the first six months and takes **three quarters of the three-year
figure away** (+0.37 to +0.09). Every number in this table is recomputed by the test beside it; none
is stored.

**And the residue at ten years is not tumour control at all.** With the control at zero from day
1095, the programme is still ahead at 1095 and 3650 — because `obstruction_relief` was also being
passed flat, and a stent is credited with removing 80% of the death-by-blockage hazard for as long
as the curve runs. Separated, through the live path: **+0.0323 at ten years with the stent and
−0.00009 without it.** The stent carries **100%** of the ten-year advantage, and without it "ahead of
standard care everywhere" is false. `score()` now returns `net_at_ten_years_without_the_stent`
beside the headline, so the two can never again be reported as one number.

That flat credit is defensible in a way the arrest credit is not — a stent is a device that stays in
place, so unlike a drug course it does not stop when the budget runs out. But it must be named for
what it is. **The honest ten-year statement for this line: the programme does not deliver ten-year
disease control. It buys one to two good years — ahead by 17 points at one year and eighteen months
— and what is left at ten years is a device preventing one mode of death while the tumour returns on
schedule.** That is the answer to the owner's bar, and it is a no.

**Not yet done, and named rather than claimed:** the stent's own flat credit deserves the same
treatment this entry gave the arrest term, since a stent is replaced and re-placed at a procedural
risk the budget has already spent; and the comparator arm is all-cause survival, which the owner has
ruled must not be used to cap what a cure is worth, so the non-tumour hazard term wants re-reading
against disease-specific survival. Both are on the record for when the hold lifts.

## B.28 Does an age curve cap what a cure is worth? (2026-12-31)

**The owner's ruling:** *"dont look at age as part of this, im saying that shouldnt be a factor in
our search from the getgo"*. So the check is narrow and specific: anywhere an all-cause or age-based
curve acts as a **ceiling on the prize** rather than as a reported consequence. Treatment mortality
and the toxicity budget are untouched by this — they are computed in the real animal, because the
therapy cannot kill the patient.

**One figure is clean.** `horizon.breed_life_expectancy_years` (12.72 years, UK life tables over
30,563 dogs) and the 16-years-of-age restatement beside it have **no reader anywhere** — not in
`src/`, `tools/`, `tests/` or the generated pages. They are declared so that a clearance shortfall
is not mistaken for the only thing between this dog and ten more years, and the register entry says
so in writing. Declared, never used to lower the bar. That holds.

**One is NOT clean, and it is the quiet form exactly.** The survival curve charges the programme arm
a `"not the tumour"` hazard, fitted from the cohort's deaths that were not the tumour. Cumulatively
that term alone reaches **0.0045, 0.0141, 0.0289, 0.0595, 0.0882, 0.1756, 0.4928** at the seven
curve points. Its effect is best seen by scoring a **perfect cure** — control 1.0 at every horizon,
every episode and scar removed:

| day | a cured dog reads | standard care | the prize |
|---|---|---|---|
| 365 | 0.9405 | 0.6690 | +0.2715 |
| 1095 | 0.8244 | 0.2820 | +0.5424 |
| **3650** | **0.5072** | 0.0117 | **+0.4955** |

**A cure reads 50.7% alive at ten years, and the missing 49.3% is that term to four decimal places.**
So half of what a cure is worth at the owner's own horizon is removed by how long these dogs
otherwise live. That is the shape the ruling bars.

**Three things follow, and the second is why the ten-year verdict is not affected.**

1. It is **symmetric**: `comparator_alive` is a Weibull fitted to the screened cohort's **all-cause**
   survival, so non-tumour death is in both arms. It is not double-charged to the programme.
2. It runs **against** the programme, not for it. Removing it would raise the programme arm and
   raise the net. **B.27's "no" at ten years therefore does not come from it** — that verdict rests
   on the control being zero from day 1095, which is a statement about when the treatment stops
   working, not about when the dog runs out of years. A reader could easily mistake one for the
   other; they are different claims and only the first is being made.
3. It cannot bias the **search's ranking**, because it multiplies both arms at each horizon
   identically, so it compresses every margin rather than reordering programmes. Its only effect on
   the gate is to make a long horizon harder to pass, which is conservative.

**NAMED, NOT DONE** (the line is on hold; this is the finding, not the fix): the prize should be
reported on **disease-specific** survival, with the competing-risk figure beside it as a stated
consequence and never multiplied into it. Concretely, `survival_curve` would return the net both
ways and the gate would read the disease-specific one, with `other` reported rather than applied.
Nothing in the closure count, the toxicity budget or the mortality ledger changes; only what the
curve calls the prize. Until that is wired in, read every long-horizon net on this line as
**compressed by roughly the competing-risk share at that horizon** — about half at ten years.

## B.29 The bar is now removal of the disease, and this line answers zero (2026-12-31)

**The owner reset the premise** (*"you are thinking statistics, im thinking if you remove that as a
failure mode, and start introducing anti aging things, 20+ is probably much more possible right"*;
then *"ok so anchor everything on that"*). The bar is **not ten years alive**. It is that the
**disease is removed as a failure mode, permanently, with the dog surviving the treatment**. The
reasoning behind it is that removing the cancer and lowering the ageing rate **compound** rather than
add, so the years the dog then lives belong to the anti-ageing side and not to this search.

Three consequences, and all three cut against this line:

1. **Holding earns nothing.** Not less — nothing. A programme that holds a tumour indefinitely has
   not removed the failure mode; it has made the dog dependent on continued dosing, which the
   whole-course toxicity budget already forbids.
2. **Durability is judged by whether the tumour can come back**, not by how long the dog is
   observed. So the ten-year comparison is no longer the test, and B.27's finding is now
   disqualifying **on its own**: a programme that closes nothing from day 149 fails without any
   survival curve being consulted.
3. **The verdict is a date, not a share** — the day the last cell is gone, inside the documented
   dosing window.

**What this line reads under that bar, from functions already in the repo and not re-derived:**

| quantity | value |
|---|---|
| cells that clear at the low burden | **0** |
| cells that clear at the high burden | **0** |
| what the arithmetic alone would clear, endpoint rule off | **0** |
| logs removed by the best cell | 2.27 |
| logs needed | 8.04 – 9.04 |
| **shortfall** | **5.8 – 6.8 logs** |

So **0 of 561**. And the result does not depend on the endpoint rule: `clears_the_burden` returns
zero with the rule switched off too, because the arithmetic is short by nearly six orders of
magnitude. The two readouts in use are a clinical objective-response share and a three-day organoid
viability reading, and B.21/B.22 admit both for **holding only**, so even the arithmetic it does
produce could not support a clearing claim.

**Where the 422 went.** 346 of them closed only because the arrest term lowered the bar, and **a
multiplier never reaches zero** — that is not a near miss, it is a structural impossibility for this
bar. The other 76 are all closed by radiation, on the viability readout. Nothing in the catalogue
carries a cytotoxic endpoint: **26 catalogued kills, zero clonogenic**.

**The stent makes the point more sharply under this bar than the old one.** B.27 found the whole
ten-year advantage was the stent. A stent keeps a dog **alive with its disease**; it does not remove
the disease. Under the old bar that was an awkward footnote on a positive number. Under this one it
is the distinction the bar is made of.

**What would change the answer, stated so the next thread does not re-litigate it:** a kill on a
**clonogenic or true-LC50 endpoint** large enough to cover an 8-log burden inside a course the
toxicity budget permits. Not a better hold, not a longer hold, and not a bigger arrest factor — none
of those can reach zero cells. B.28's disease-specific-survival fix remains correct but is now a
**reporting** improvement rather than a blocking one, because the survival curve is no longer the
verdict.
