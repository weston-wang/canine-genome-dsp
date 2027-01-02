# Working agreements for canine-genome-dsp

**This file is byte-identical on every branch, on purpose.** That keeps merges conflict-free and means a
thread on any branch reads the same rules. Branch-specific state goes in `docs/*_STATUS.md`, not here.
If you change this file, apply the same change to every branch listed under "Where things live".

## Why this exists

The user has flagged the same failure repeatedly, across threads and branches: context that was already
settled gets dropped or re-litigated. Each thread starts with no memory of any other thread. Only two
things cross threads: files in git, and account or environment settings. So state must live in git.

Concrete failures (so the rules have a reason):
1. **Re-raising settled work as a new gap.** Asked "did we cover everything?", gaps were listed that were
   already in the reports or in earlier answers, without checking.
2. **Grading against a bar the user never set.** The user's bar is "real data **or a rigorous model**."
   It was graded against "demonstrated in dogs," which the user said they already know is unmet.
3. **Replicating half of a referenced method and calling it the method.** Told to "do what the HSA
   branch did," only its object model was ported; its potency derivation (`pkpd.py`), toxicity budgets
   (`core/toxicity.py`, `core/tolerable_search.py`) and provenance rules (`core/evidence.py`) were dropped.
4. **Overstating closure.** "Every escape is closed" was said when the accurate claim was "the model
   contains an agent that covers it."
5. **Declaring a search complete over a candidate list that was never enumerated.** The lymphoma
   closing-combination was reported as "found" when the catalogue had no vaccine and no separate
   stem-cell/transplant mechanism, and the user had to point that out ("even I know vaccine should be part of
   the equation, and maybe even stem cell. Go back and be thorough"). A result is only as complete as the
   candidate universe it searched.
6. **Scoping a finding to the wrong case, and calling settled findings new.** The HS case is primary
   intracranial (non-disseminated) disease, but a disseminated-HS paper was headlined as the key finding
   (the user: "I thought we were focused on the non-dessimated case"). In the same report, items labelled
   new were already in `docs/CONSOLIDATED_REPORT.md`; the record had been searched by keyword, and the
   report cites them by DOI.
7. **Listing "unmeasured in the dog" as the open gaps, after the user ruled that bar out.** A
   gap-closure summary ended with "what remains open": no canine MTAP measurement, no canine CNS
   access, no canine ctDNA validation, unmeasured fluid-to-cell fraction. Every one of those has a
   written transfer or a derivation behind it, so under the stated bar none is a gap — the user had
   said, twice, that absence of demonstration is not the test ("I'm not asking if it's been
   demonstrated, I know it's not"; "I'm okay with no specific data but if scientifically sound").
   The genuinely failing input, a growth-rate bar that was a bare uncited literal gating every
   margin in the project, was buried in the same list as the non-gaps. `standard_audit.py` now
   grades every live input against the stated bar and names what actually fails.

8. **Dismissing candidate classes for lacking canine data, and building the answer on agents that do not exist.**
   The lymphoma closing programs rested on a CAR-T for dogs, a spinal-fluid CAR-T and a spinal pump, all "to build",
   while vaccines, bispecific T-cell engagers / armed T cells, inhibitors and stem-cell transplant were set aside as
   "no canine kill rate" or "cannot be modelled". The user: "I needed scientifically sound, not totally theoretical. And I
   think you are dismissing vaccines, ebats, inhibitors, stem cells too easily." Under the stated bar a human-data transfer
   or an outcome calibration is a sound input, so absence of canine data is not a reason to exclude a class.

9. **Stopping the search at a conceptual label instead of its measurable proxy.** The HS analysis reported the
   invading edge as unreachable by any obtainable drug and stopped there, concluding "the biology closes, the
   pharmacy doesn't". The quantity was in fact measured, in two human trials, under a different name: "access
   behind an intact barrier" is "drug concentration in gadolinium-NON-ENHANCING tumour", because non-enhancement
   is what an intact barrier means. Searching the concept found nothing; searching the proxy found a LICENSED drug
   (ribociclib) with 65-634 nM unbound in that compartment against a 40 nM target, in patients enrolled on this
   tumour's own lesion, with the pharmacodynamics confirmed in the same tissue. The site had been "open" only
   because it was being inferred from rodent ratios instead of looked up.

10. **Re-raising the increment as an open gap for the third time, with the function that forbids it sitting
   unrun in the repo.** Asked whether the ten-year goal was covered, the answer listed "the vaccine has to be
   ~1.4x stronger than any real trial has produced, and what the four levers add together has never been
   measured" as one of three failing items. That item is graded **PASSES / TRANSFERRED** in
   `hsa_standard_audit.wrongly_reported_as_gaps()`, whose stored reason already says "This analysis listed it as
   an open gap as recently as this session; under rule 11 that was grading against demonstration." The stacking
   half was also already tested and closed (`DOES_THE_PLAN_DEPEND_ON_THE_LEVERS_STACKING`, grade TRANSFERRED:
   winner-takes-all needs 25% transfer against 10% for full addition, both inside what the anchors support --
   "the plan does NOT depend on the four levers stacking"). The user: *"I don't mind 1 and 3 being open but 2 is
   something we went over and over again."* The machinery to prevent this existed and was not executed; writing
   the guard is not running the guard.

11. **Moving a number from one drug to another on the word "sister compound".** A human spinal-fluid level of
   selinexor was applied to verdinexor at face value, with selinexor's protein binding attached, and the earlier figure
   was graded "contradicted". The user: *"I don't really buy the sister drug story. Did you even look at what the actual
   composition differences are and see if the efficacy can be taken at face value like that."* The comparison already sat
   in the record (one ring atom differs; verdinexor less polar, more lipophilic, not a canine P-gp substrate) and was not
   consulted. Done properly, the measurement is a FLOOR for verdinexor, the old figure is unsupported rather than
   contradicted, and the case turns on one measurement in a dog.

## Rules

1. **Search the record before answering any "what did we cover / what's missing / did we discuss X"
   question.** The record is: this file; `docs/`; `git log --all`; **other branches** via
   `git fetch origin` then `git show origin/<branch>:<path>`; and this session's transcript
   (`/root/.claude/projects/*/*.jsonl`, which covers only the current session). Label every item
   "already covered (where)" or "not covered". Only items that survive that check may be presented as
   gaps. Never write "supposedly" or guess at what was discussed; check.
2. **Quote the user's success criteria verbatim at the start of a task and grade against exactly
   those.** Do not substitute a stricter or looser bar. If the user says they already know something is
   unmet, do not report it back as a finding.
3. **When told to replicate a method, branch or approach, inventory every component of the reference
   first.** List each as ported, adapted, or skipped with a reason, and get agreement to any skip. Never
   call a partial port the method.
4. **Do not present a settled conclusion as news.** Check the `docs/*_STATUS.md` files first.
5. **Report results at the strength shown.** Keep "the model has an agent covering this" separate from
   "real data supports this" and from "assumed".
6. **A new or reset session rebuilds context before acting.** Read this file and the relevant
   `docs/*_STATUS.md`, run `git fetch origin`, and compare with `git log HEAD..origin/<branch>`. A fresh
   container can hold a stale checkout (this has happened: a local branch reset to `main`, hiding all
   the work on the remote branch).
7. **Record state in git before finishing.** When the user states a standard or a decision, or a
   meaningful result is reached, write it into this file (standards) or a `docs/*_STATUS.md` (settled
   results and known gaps), commit and push. The next thread cannot see this one.
8. **When the user corrects a lapse, add the lesson here in the same session** and propagate it to every
   branch. **TAKE THE NEXT NUMBER FROM EVERY BRANCH, NOT FROM YOUR OWN COPY, AND NEVER PROPAGATE THIS FILE BY
   COPYING YOURS OVER THE OTHERS.** Two sessions numbered a rule 19 within hours on 2027-01-02, and the Lymph
   node line then pushed its own copy byte-identically to all eleven branches, DELETING the other (restored as
   rule 20 at M.151). Byte-identical is the goal, but `cp` is the wrong instrument for reaching it: read
   `git show origin/<branch>:CLAUDE.md` for every branch first, take `max(rule number) + 1`, and merge rather
   than overwrite. A propagation that silently drops another line's rule is worse than drift, because drift is
   visible and a deletion is not.
9. **Before any "closed / found / complete" claim, enumerate the candidate universe and record it.** List every
   modality class that could plausibly matter (for cancer work at least: cytotoxics, targeted drugs,
   antibodies and ADCs, bispecifics, cell therapies, stem-cell and marrow transplant, vaccines and other active
   immunotherapy, checkpoint and cytokine agents, radiation, sanctuary-site delivery), from the literature,
   not from memory. For each, record in git whether it is in the model, evaluated and excluded with a reason,
   or not yet assessed. State the claim as "closed within this catalogue of N agents and M escapes", and list
   what is outside it. Do the same for the escape list (independent audit, not the list already in hand).
10. **State the case under analysis and scope every finding to it.** For HS that is primary intracranial
   (non-disseminated) histiocytic sarcoma in a predisposed breed. Label evidence from another presentation
   (disseminated disease, another tumour, another species) as indirect. When checking whether a finding is
   already in the record, search by its DOI or PMID as well as by keyword.
11. **Never report "no measurement exists" as an open gap. Run the audit functions before answering, and
   quote them.** Any question of the form "is it covered / what is still open / is the goal met" is answered by
   executing `standard_audit.failing()` **and** `standard_audit.wrongly_reported_as_gaps()` first, and the answer
   lists exactly what `failing()` returns. An item appearing in `wrongly_reported_as_gaps()` may not be presented
   as open under any phrasing -- including softened ones like "has never been measured in this tumour", "rests on
   an unmeasured combination", or "is a requirement derived from the model rather than an effect size from data".
   Those are re-grades against demonstration wearing different words. If a graded-PASSES item seems open, the
   move is to say which code path would have to change and why, not to re-list it.
   The bar is real data **or** a rigorous
   model, with a cross-species/disease/class transfer acceptable when justified in writing. So before
   calling anything open, ask: does a written transfer or a derivation stand behind this number? If
   yes it is CLOSED (graded TRANSFERRED or DERIVED) and saying otherwise re-grades against a bar the
   user disclaimed. Only two things are genuinely open: a number with **no** basis at all, and a
   number whose basis is circular, tuned, or contradicted. Run `standard_audit.failing()` rather than
   listing absences. A number that exists but is never used to assert a closure (an inert
   placeholder) is also not a gap — say which code path uses it.

12. **Report closure as a decidable conjunction, never as odds.** The user: *"I don't want odds of
   achieving 10 years, the whole point about looking at all mechanisms and escapes is to not leave
   it to odds."* A probability is the right output only when failure modes are unenumerated;
   enumerating them is what makes the question decidable. So the headline is
   `deterministic_closure.conjunction()` — every route CLOSED or OPEN at each site, plus the finite
   list of conditions and each one's status. `emergence.py`'s P(10-year) is a SENSITIVITY statement
   and must never be quoted as the verdict (`deterministic_closure.emergence_is_secondary()` says
   why: it charges a reroute as terminal although the ledger names a successor for every reroute,
   and it converts "every route open, margin −0.049/day" into a number that reads like a good bet).

13. **A closure program is built from agents that exist, and a class may be excluded only for a stated scientific
   reason.** Tier every agent as exists-today (licensed, off-label, or in dog trials) or to-build. Search for the program
   from exists-today agents first; a program that needs a to-build agent is reported separately and as such. A class (vaccine,
   engager, inhibitor, transplant, cell therapy) is excluded only because its kill is contradicted, it is defeated by a
   named escape, or its toxicity cannot be afforded, never because canine data are absent; when canine data are absent,
   derive a graded TRANSFER or OUTCOME-calibrated input and test with it.
   **Near-future agents count.** The user (2026-10-02): "I don't mean you can only use therapies that exist today, I meant to
   include near future ones that are scientifically sound. Just nothing that's pure theoretical." So the tiers are:
   exists-today, NEAR-FUTURE (clinical-stage evidence of the modality in humans or dogs, a stated path to the dog, a derived or
   transferred dose/kill) and THEORETICAL (no clinical evidence of the mechanism anywhere). Closure may use the first two; a
   program is reported with its tier mix; a theoretical agent never counts. Do not retreat to "only what exists today".

14. **Before calling a quantity unmeasured, name its measurable proxy and search for THAT.** A compartment, an
   access figure or a mechanism usually has an operational definition that someone has already assayed under a
   different name -- "behind an intact barrier" is "Gd-non-enhancing tumour"; "reaches the cell" is a resected-tissue
   concentration; "engages the target" is a phosphorylation or Ki-67 readout. Write the proxy down, search it, and
   prefer a MEASUREMENT IN THE COMPARTMENT AT ISSUE over any inference into it -- a rodent Kp, a generic
   compartment access, or a concentration from a site where the barrier is already broken. Two consequences:
   a measured value in the right compartment outranks a more flattering inferred one (use the agent's own numbers
   even when they are worse), and a trial that reports a NEGATIVE for one arm (everolimus undetectable) is
   evidence about that arm, not a missing number.

15. **A cross-compound transfer needs a written comparison and a direction, before it is used.** Name what differs
   (structure, polarity/lipophilicity, efflux-transporter status, protein binding, species) and say which way each
   difference pushes the transferred quantity. Transfer only the property the comparison supports (for brain reach, the
   unbound ratio, not a total ratio that depends on the other drug's binding), and transfer it as a floor or ceiling unless
   the property is shown equal. Never attach one compound's binding, clearance or potency to another. A transfer from
   another compound cannot "contradict" a number for this one; at most it bounds it. Keep "efficacy" (kill) and
   "exposure/reach" separate and state which one is being transferred.

16. **Never let the patient's age bound the prize, and never qualify a horizon by a lifespan.** The
   Oral line priced what a cure is worth against how long the dog had left, found the ten-year row
   empty, and reported that "a ten-year test asks for more life than the dog has". The user: *"dont
   look at age as part of this, im saying that shouldnt be a factor in our search from the getgo."*
   Two distinct faults sat inside it. The first was CIRCULARITY, caught by the user one message
   earlier: the ceiling was an ALL-CAUSE lifespan, and the deaths a cancer cure removes are inside
   that figure, so it assumed its own conclusion. The second is the one this rule bars outright --
   even a correctly de-contaminated lifespan may not bound the prize, because the search is for a
   treatment and the dog's age is not a property of the treatment. A qualification that reads "the
   dog could not live that long anyway" is the barred form however well sourced; a qualification that
   reads "this figure is beyond the range the curve was fitted to" is a statement about the data and
   is required. Keep the second, delete the first. The toxicity and mortality gates are untouched:
   they are about what the treatment does to the animal, not about what the animal had left.
   NOT THE SAME THING, and not barred: using age to work out which of a measured cohort's deaths were
   from something other than the tumour. That is arithmetic on that cohort, and stripping it charges
   every death in a comparator series to the cancer, which flatters doing nothing.

17. **The bar is the disease removed as a failure mode, permanently, with the dog surviving the treatment. Years lived
   afterwards are not this search's to count.** The user (2026-12-31), after being given a ten-year horizon table: *"you are
   thinking statistics, im thinking if you remove that as a failure mode, and start introducing anti aging things, 20+ is
   probably much more possible right"*, then *"ok so anchor everything on that"*. So a horizon column is no longer the
   verdict. CLEARING is: burden below one cell inside every agent's documented dosing window, which is the decidable form of
   "removed as a failure mode", and it is what rule 12's conjunction now resolves to. Three consequences, and the second is
   the one that changes answers. (a) HOLDING EARNS NOTHING. A programme that beats the tumour while being given has not
   removed the failure mode, it has deferred it; it is reported as holding and never scored as a partial success toward the
   bar. (b) A PROBABILITY OF BEING ALIVE AT A DATE IS NOT THE ANSWER AND NEVER WAS -- it mixes the disease with everything
   else that kills a dog, which is exactly the statistics the user is telling us not to think in. Report the day the burden
   reaches zero and the window it has to happen inside. (c) WHAT A PERSISTENCE OR DURABILITY REQUIREMENT ASKS FOR GETS
   SHORTER, not longer: an agent must last long enough to FINISH THE CLEARING, not long enough to hold a result. The
   survival gate is untouched -- the dog must survive the treatment, scored on the whole course, because a cure that kills
   the patient removes nothing.

18. **A result is not reported until it passes the four-part gate. Wes, 2027-01-02: *"Look at your own chat
   history, there way too much back and forth where you report something and then withdraw. Fix it"*.** This is a
   gate on REPORTING, not a new rule on the work, and it exists because the cost is asymmetric: a provisional
   finding reported as provisional costs nothing, while a closure reported and withdrawn costs confidence in every
   other row that was not withdrawn. EIGHT withdrawals happened on the lymph node line in one evening and every
   one traces to four causes the rules already forbade, so the repair is a checklist executed before the message,
   not another principle. Nothing may be sent as a result, a closure or a number unless ALL FOUR hold:
   (a) **READ IN FULL.** Every load-bearing figure comes from the body of its paper, not an abstract. An abstract
       states an ASSOCIATION; only the body carries the dates and denominators that can refute one. Two of the
       eight died exactly here -- "CAMA was associated with CAR T cell loss" (the antibody appeared ten days
       AFTER the cells were gone) and the mRNA-transience story (that trial used lentivectors; the mRNA study was
       a different paper).
   (b) **WHICH END, AND WHICH STATE.** Each figure states which end of its range it is read at and which species,
       dose, compartment and construct it was measured in. The T CNS closure was reported at a window of 270 days
       that is a HUMAN MAXIMUM read at its maximum; a per-agent load was quoted at 0.011 when that was its
       TOKEN-dose figure and 0.271 at the dose actually given.
   (c) **COMPUTED FROM THE STORE.** The figure is read from the store by the function that computes the verdict,
       with a test that fails if the reported number differs from the computed one. A figure worked out in a
       scratch script and written up is a computation, not a verdict.
   (d) **THE CONTRADICTING GUARDS HAVE RUN.** Not the guards thought to be affected -- the ones that could
       contradict it. Where the full suite has not finished, say so and name what did not execute.
   WHERE ANY OF THE FOUR IS MISSING, THE FINDING IS REPORTED AS PROVISIONAL AND THE MISSING ONE IS NAMED IN THE
   SAME MESSAGE. Not in a footnote, not in the next message.
   TWO COROLLARIES, both from the same evening. A SATURATION OR INERTNESS CLAIM IS TESTED IN BOTH DIRECTIONS
   before it is reported: raising an agent's dose and finding no gain says nothing about removing it (the
   intrathecal pump was saturated upward AND load-bearing downward, 0.13 against 0.32). And NOTHING IS REPORTED
   AS PUSHED until `git rev-parse HEAD @{u}` agree -- a push to the wrong branch answers "Everything up-to-date".

19. **A row's state is reported ONCE, when it is settled. Every intermediate state stays on the branch.** Wes,
   2027-01-02, after rule 18 was already in force: *"didnt i just tell you to stop giving me back and forth
   messages? you said it closed previously now it's open, now it's closed again, then open, then. closed"*. RULE 18
   DID NOT FIX THIS AND COULD NOT, and understanding why is the whole point. Rule 18 grades whether each FIGURE is
   solid; this failure is that a figure which is perfectly solid AT THAT MOMENT is reported at all while the row is
   still being worked. Every one of the oscillating messages passed rule 18 on its own terms. A correct
   intermediate state is still noise, and six correct messages that alternate read exactly like six errors --
   worse, because the reader cannot tell which they are getting. The cost is the same as rule 18's: confidence in
   every row that was not revised.
   THE GATE IS ON THE ROW, NOT THE FIGURE. Nothing about a row reaches the user until ALL of: its figures are read
   in full, it is recomputed from the store, the guards that could contradict it have run, and the suite is green
   OVER THE FINAL STATE. Until then the work goes in the status document and the commits, where it belongs, and the
   checklist carries the fact that the row is being worked.
   THREE CONSEQUENCES, and the second is the one that catches the wording dodge. (a) WHERE A ROW'S STATE HAS NOT
   CHANGED, SAY THAT AND NOTHING MORE -- "open then, open now" is the whole report, even when the number behind it
   moved a long way, because the user tracks states and not figures. (b) A HEDGE IS NOT A LICENCE. "Provisionally",
   "preliminary", "still checking" and "this may move" do not convert an intermediate state into something
   reportable; rule 18's PROVISIONAL label is for a finding that is FINAL FOR THIS SESSION and missing one of its
   four parts, never for a row mid-re-score. (c) A SEARCH THAT CHANGES A ROW'S NUMBER WITHOUT CHANGING ITS VERDICT
   IS NOT NEWS. Report the verdict; keep the number in the record.
   WHAT DOES STILL GO UP IMMEDIATELY, because it is not an intermediate state: a question only the user can answer,
   a step that cannot be undone, and a correction to something ALREADY REPORTED that changes what they would do.

20. **Rule 18's gate needs two more conditions, and the gate must be ENFORCED rather than named.**
   *(Numbered 20 at M.151. This was written as a second rule 19 on project/spleen and the Lymph node
   line then propagated its own rule 19 byte-identically to all eleven branches, overwriting it. Two
   sessions numbered a 19 within hours of each other; that is the collision, and the content below is
   restored verbatim. The settled-reporting rule keeps 19.)*
   The Spleen line censused its own withdrawals the same evening: eight in three days, six of them real
   defects (the other two being a figure correctly graded at the time and a sound bound retired by a better
   measurement -- counting those teaches "report less" rather than "grade what you report"). The causes do
   not match rule 18's four. **ONLY ONE CAME FROM A SOURCE NOT BEING READ. The rest were figures the code
   had ALREADY GRADED -- as a class assumption, a borrowed bound, or in one case an outright definition --
   and that were reported WITHOUT THE GRADE.** So on that line the defect was not in the evidence: the
   grading vocabulary lives in the store and the report flattens it. Carry the grade in the same sentence
   as the figure, to the coordinator and to the user both.
   (e) **INPUTS AUDITED BEFORE THE CONCLUSION IS RE-GRADED, AND NO PER-FIGURE CHECK CAN HOLD THIS.** Three
       of the eight were conclusions computed correctly from an input nobody had opened; every figure in
       them passed rule 18 (a) to (d) on its own terms. It is a property of the ORDER OF WORK. Before
       re-grading any conclusion, list the inputs it is computed from and confirm each has been read at
       its source IN THIS PASS; otherwise the output is provisional even where every figure is sound. The
       worked instance: a brain-corner correction made within the hour was overturned the next day because
       the quantity two levels beneath it was a median taken from the WRONG COLUMN of a deposited dataset
       (an optical-grid count, range 5.5-148, read as a percentage) and carried as separate literals in
       four modules. A CONFIDENT CORRECTION THAT HAS TO BE CORRECTED AGAIN IS WORSE THAN THE ORIGINAL
       ERROR, BECAUSE IT SPENDS THE USER'S TRUST TWICE.
   (f) **SWEPT FOR PUBLISHED CORRECTIONS, AND A CHECK THAT CANNOT FAIL IS NOT A CHECK.** A retracted or
       corrected source passes every other condition. But the sweep was relayed as reading a field the
       literature tool returns on every lookup, and that tool returns no such field here, so a clean sweep
       would have been vacuous. The route that exists -- each first author's surname against Published
       Erratum[Publication Type], then reading each hit to see which paper it corrects -- has DEMONSTRATED
       false positives (a surname-and-initial match to a different person in another field) and obvious
       false negatives (a correction indexed without the original author, a retraction typed otherwise, an
       expression of concern). A null result from it is graded SWEPT, NOT CLEARED. Before recording any
       sweep as done, state what it would look like if it failed. Related: a figure quoted THROUGH a review
       is invisible to a citation sweep, because the sweep reads the PMID the record holds and that is the
       review's -- grade every figure by how far its source was read, with SECOND_HAND below ABSTRACT_ONLY.
   **AND THE GATE MUST FAIL LOUDLY, OR IT IS THE DEFECT IT EXISTS TO STOP.** Hold it as a function the
   suite runs, in which an ungraded figure RAISES rather than passing, with a test that plants a violation
   of EVERY condition in turn and asserts the figure stops passing. Two instances from writing it, both
   this same defect one level up: the first version listed the order condition in prose and CHECKED ONLY
   THE PER-FIGURE ONES; and the finished gate was written, tested, and CALLED BY NOTHING in the
   computation path until the uncalled-function guard caught it. Wire it into the verdict; never declare
   it uncalled. `hsa_report_gate.py` is the reference implementation, and the verdict carries
   `what_may_be_reported_as_a_result` beside `what_must_be_labelled_provisional` WITH THE CONDITION EACH
   FAILING FIGURE FAILS, because an omitted item reads as a passing one.

21. **A DERIVED QUANTITY INHERITS THE WORST GRADE *AND* THE SHALLOWEST READING AMONG ITS INPUTS, AND A QUANTITY BUILT
   BY MULTIPLICATION IS ALSO CHECKED FOR WHAT IT ALREADY EMBEDS.** Reached independently on three lines in one
   evening, which is why it is a rule and not a line note. Rule 20 established that the grading vocabulary lives in
   the store and the report flattens it; this is the same defect one level down, inside the arithmetic, where no
   per-figure check can see it. THE TWO HALVES ARE SEPARATE AND BOTH ARE REQUIRED.
   (a) **THE GRADE.** A quantity computed from others is graded at the worst of them, never at its own best half.
   (b) **THE READING DEPTH, WHICH IS THE HALF THAT GETS DROPPED.** It also inherits the SHALLOWEST reading --
       FULL_TEXT over ABSTRACT_ONLY is ABSTRACT_ONLY, and anything over SECOND_HAND is SECOND_HAND. Grade and depth
       are different axes: a MEASURED figure read only in an abstract is still abstract-read, and averaging the two
       axes into one word is how a closure gets reported on half a reading.
   THE WORKED CASE, AND IT IS WHY THIS EARNS A NUMBER. The Lymph node line's last open row reduces to a single
   quotient -- an access fraction that is (brain:plasma)/(tumour:plasma) -- whose NUMERATOR is now measured in the
   right compound in a primate and read in full, and whose DENOMINATOR is a round "100-fold" from an abstract whose
   body no repository will serve. The numerator alone closes the row. Graded by its better half it would have been
   reported as a closure; graded by this rule it is ABSTRACT_ONLY and stays unreported. A quotient is the dangerous
   shape because each half looks like a finished figure on its own.
   (c) **WHAT A PRODUCT ALREADY CONTAINS.** Before multiplying two figures, ask whether either is an OUTCOME rather
       than a free parameter, because an outcome already embeds the other factor and the product double-counts. The
       Histiocyte line's headline figure died here: it divided a capacity floor by a stored effector-to-target ratio
       and multiplied by a separately measured per-cell killing rate, but the stored ratio was THE RATIO AT WHICH
       DEEP LYSIS WAS MEASURED and already contained the killing; redone from one assay carrying ratio, share killed
       and assay length together, the capacity fell from ten-to-forty-fold to 6-16 and the failure boundary from
       187-fold to 25-fold. The Spleen line holds the MIRROR, a trap set rather than sprung: its mechanism ratio
       passes BECAUSE the sensitiser figure is graded a swept class assumption, and a measured sensitiser-enhancement
       ratio comes from a clonogenic assay on exponentially growing cells, so it ALREADY contains the proliferative
       discount and multiplying it by a Ki-67 share would double-discount about 3.5x. SO AN "UPGRADE" FROM AN
       ASSUMPTION TO A SOURCED FIGURE CAN INTRODUCE AN ERROR THAT THE ASSUMPTION DID NOT HAVE: before substituting a
       measured value, divide by the assay's own proliferative fraction, and check every figure queued for
       upgrading for the same shape. The defect hides behind the phrase "this bound needs no measurement".
   (d) **AND WHAT AN EXTRAPOLATION ASSUMES, WHICH IS THE SAME DEFECT IN A THIRD PLACE.** A figure rescaled from the
       units it was measured in to the units a requirement is written in carries an assumption about the variable it
       was rescaled across, and that assumption is usually linearity. Ask what the relationship actually is in that
       variable before multiplying by the ratio of units. The Histiocyte line's repaired figure died here a second
       time: the single-source rate it had just been rebuilt from was a share of targets killed in FOUR HOURS, and
       multiplying by six to get a daily rate assumes contact killing is linear in time, which it is not -- targets
       deplete, effectors need time between engagements, and the endpoint sits where the signal is read rather than
       where killing stops. THE HONEST FORM IS A BRACKET AND NOT A POINT: no killing after the assay's end at one
       end, linear continuation at the other, truth between, reported as the bracket because picking an end is how
       the figure had already gone wrong twice. Its bracket contains one, which is the result -- the route clears by
       1.04-fold at the short persistence with the field kept and 0.71-fold with no field, so a claim that held on
       the linear reading alone was withdrawn as unconditional. THE SAME SHAPE REACHES ANY POTENCY RESCALED BY AN
       ACCESS RATIO, since kill is not linear in concentration where the relationship is an IC50.
   (d) **A FRACTION OF DNA IS NOT A FRACTION OF CELLS**, found by the Spleen line against its own favourable
       reading. An aneuploid tumour with gains carries more DNA per cell than a stromal or blood cell, so a
       DNA-derived fraction OVERSTATES the cell fraction by order 10-25%. Check every burden, residual or fraction
       on every line for that substitution; it is invisible to any check that reads only the number.
   WHAT THE SAVING CONVENTION IS, BECAUSE NAMING IT IS CHEAPER THAN RE-DERIVING ANYTHING. An outcome-calibrated rate
   is safe exactly when its entry WRITES DOWN THE COMPARTMENT IT WAS READ IN -- the Lymph node construct's potency
   survives this census only because its entry says "at CSF access 1.0", which is what makes a later access
   multiplier a transfer rather than a second discount. An outcome rate with no compartment stated is the dangerous
   form. Hold all of it as a function the suite runs, in which a derived figure carrying a better grade or depth than
   its inputs RAISES rather than passing.

## Standing standards for the cancer durable-response work (the user's words)

- "make sure every mechanism and every escape is closed by either real data or rigorous model, potency,
  toxicity etc all need to be considered"
- "looking for 10+ years of durability"; and whether 2+ years disease-free is a reasonable inference
  for 10+
- "assuming early detection"
- Reports "in layman's terms"
- "I'm not asking if it's been demonstrated, I know it's not."
- "I'm okay with no specific data but if scientifically sound" (2026-09-30). So a potency, exposure or
  access figure transferred from another species, disease or a class-level mechanism is acceptable **if the
  transfer is justified in writing** and the number is graded TRANSFERRED (never MEASURED). A number with no
  basis at all stays ASSUMED and does not count as closure. Do not tune any input to force a closure.
- **AGE IS NOT A FACTOR IN THE SEARCH** (2026-12-31): "dont look at age as part of this, im saying that
  shouldnt be a factor in our search from the getgo", after "no all of those hold, i believe these
  diseases are part of the reason why dogs dont live longer, so 10 years is an important hold." So the
  following are BARRED on every line: bounding what a cure is worth by how long the dog would otherwise
  have lived; deprioritising a stratum, a stage or a site because its dogs are old; and any argument that
  a ten-year horizon exceeds the natural lifespan of a dog that presents late. The ten-year bar stands as
  stated and the search is run as if the dog has the time.
  WHAT STAYS, because it is a different thing: treatment mortality and the whole-course toxicity budget,
  computed in the real animal, since the therapy cannot kill the patient. And MEASURING WHAT REMOVING THE
  DISEASE RETURNS is an answer to his question, not a ceiling -- the Oral line's cause-deleted life table
  (mean age at death 11.73 to 13.00 years, so this class of disease costs the population about 1.27 years)
  stands as that measurement. ONE NUMBER, TWO USES, AND ONLY THE SECOND IS BARRED: as an answer to "do
  these cancers hold canine lifespan down", it stands; as a CEILING on what a cure may be worth or a
  reason a stratum deserves less work, it is withdrawn.
- **THE BAR, AS THE USER SET IT** (2026-12-31): "you are thinking statistics, im thinking if you remove that as a failure
  mode, and start introducing anti aging things, 20+ is probably much more possible right" and "ok so anchor everything on
  that". The disease removed as a failure mode, permanently, with the dog surviving the treatment. How long the dog then
  lives is the anti-ageing question and not this one. This SUPERSEDES "10+ years of durability" as the thing to grade
  against: ten years was a proxy for permanence, and the user has now named permanence itself. The ten-year framing stays
  on the record as the superseded bar, not deleted, and the figures computed under it stay valid as what they are.
- Method reference: "Look at how we went and found all possible mechanisms and routes of escapes, then
  searched and found combined approaches for closing each" -- the user calls this "the HSA branch";
  its content is histiocytic sarcoma (see terminology).

## Where things live

Verify with `git branch -r`; this list can drift. **The table below was badly stale until 2027-01-02: it named
`claude/canine-hs-analysis-graft`, `claude/codex-branch-audit-clfeiz` and
`claude/duplicate-codex-prefix-branch-lt1qh6`, NONE of which exist on the remote any more.** Rule 1 sends every
session to read other branches, so a wrong table silently turns "I searched the record" into "I searched
nothing". Re-verify before relying on it.

| branch | what it holds |
|---|---|
| `main` | base DSP engine, melanoma and osteosarcoma benchmarks. No durable-response work. |
| `project/histiocyte` | **Histiocytic sarcoma** (HS). Historically the method reference: regimen object model, catalogue, combination search, `tolerable_search`, `toxicity`, `evidence`, `pkpd.py`. |
| `project/spleen` | **Hemangiosarcoma** (HSA) durable-response analysis. |
| `project/lymph-node` | **Lymphoma**, B and T lineage, systemic and CNS. `docs/LYMPH_NODE_STATUS.md`, `src/canine_dsp/lymphoma_*.py`, `src/canine_dsp/core/lymphoma_*.py`. |
| `project/blood`, `project/bone`, `project/mammary`, `project/mast-cell`, `project/oral`, `project/bladder`, `project/soft-tissue` | the other disease lines, each with its own escape ledger and status document. |
| `platform/lymph-node` | the 22-disease breadth layer with the lymphoma dossier. Read-only; nothing merged either way. |

PRs 3, 4, 5 and 11-13 were CLOSED UNMERGED on purpose: the disease branches stay INDEPENDENT by the user's
standing decision. Do not open a PR to merge one line into another.

Read another line's state without switching branches:
`git show origin/project/<line>:docs/<LINE>_STATUS.md`

## Terminology

- **HS** = histiocytic sarcoma (branch `claude/canine-hs-analysis-graft`).
- **HSA** = hemangiosarcoma (branch `claude/codex-branch-audit-clfeiz`).
- The user has referred to the HS branch as "the HSA branch". If the difference matters to the task,
  confirm which is meant before building on it.
