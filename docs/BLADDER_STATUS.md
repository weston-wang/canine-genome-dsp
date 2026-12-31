# Bladder line: status

The disease is referred to by its organ label throughout this line, by the owner's standing rule.

## Current answer (read this first)

**2026-12-31. First verdict, computed.** Of 374 scored route-by-site cells, **344 close and 30
stay open**, under a programme in which **every drug exists today**: a COX inhibitor at 75% of dose,
sorafenib at 75%, lapatinib and the anti-CCR4 antibody. It passes both hard gates — worst organ load
0.146 against the 0.33 whole-course budget, and ahead of standard care at **every** point on the
survival curve (worst margin +0.022 at day 30). The 30 open cells are **two routes at every site**:

* **A5, a blood supply that does not depend on the blocked signal.** Closed only by the local agents
  (radiation, arterial embolisation, electrical poration), which the gates exclude for this dog.
* **B5, cells that are not dividing.** The corner. It is stated as a condition with a number:
  an addressed radionuclide must deposit **1.9 Gy per course in a distant deposit at a typical
  canine radiation sensitivity, 9.4 Gy at the worst measured**, against **8.3 to 58.2 Gy measured
  lesion by lesion** in human deposits of this size class from one cycle.

**Radiation at half dose would close 14 of those 30 cells and is still inside the organ budget
(0.179).** It is left out because it fails the OTHER gate: behind standard care at day 180 by about
0.7 of a point, since the anaesthetics and the stricture risk are paid in the first months while the
local control accrues later. Scored only at a late time point it would have looked better than
standard care. For a dog already obstructing it is a real option, because there the early cost buys
relief; for the screened dog it is not in the programme.

**THE LOAD-BEARING TRANSFER, and the honest form of the verdict.** Every kill in this model was
measured where the trials measured it — the bladder, the urethra and the prostate. Applying it
unchanged at a lung, bone or liver deposit credits an agent with an effect on a compartment its own
sources never measured. The ACCESS half is measured (conjugate uptake in nodal and lung deposits on
scintigraphy; remission of both bladder and prostatic tumours on one antibody); the RESPONSE of a
distant deposit is reported by no trial in this disease. Recomputed with that credit **halved**, the
verdict goes from 344/30 to **166 closed and 208 open**, and the split is total:

| | routes closed at half credit |
|---|---|
| the seven pelvic sites | 23 to 25 of 27 |
| every distant site | **0** |

So the honest statement is **the pelvis closes robustly; the distant sites close only at full credit
for a kill measured in the pelvis**. The reason is visible in the kill table: the best systemic
agent gives 0.00954 per day against a growth bar of 0.00965, so the distant columns sit on a knife
edge and any discount tips them. This is reported rather than chosen, in
`bladder_closure.what_the_distant_transfer_is_worth`, with both numbers on the face of the verdict.

**What `standard_audit.failing()` returns** (run it before answering any "is it covered" question):
four items — access to the brain, its coverings and the eye (three sites marked NOT REACHABLE on the
absence of any concentration measurement); a metabolic dependency (not yet assessed); differentiation
(not yet assessed); and the finding that no programme in the catalogue can run ten years inside the
budget, which is why the path must clear and stop. Ten further items are graded PASSES and are
listed in `wrongly_reported_as_gaps()`; none of them may be presented as open.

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
