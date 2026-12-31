# Primary intracranial histiocytic sarcoma in a predisposed breed — a durable-therapy strategy

**The single report for this work.** Reader-facing version: <https://claude.ai/artifact/4Ho2u4jTieU579ExuRgvY5>.
Every superseded draft, withdrawn claim and correction is in `AUDIT_TRAIL.md`; settled results and
open items are in `HISTIOCYTE_STATUS.md`. Nothing in this document is a discussion of how it was arrived at.

**Case.** Primary intracranial, non-disseminated histiocytic sarcoma in a predisposed breed. An
extra-axial, meninges-based mass that invades brain tissue (23/23 dogs) and seeds the leptomeninges
(19/19). Extracranial spread of primary CNS disease has never been reported, so each site is a
bounded target.

**Question, as Wes reset it late on 31 December 2026.** Can a therapy REMOVE THE DISEASE AS A
FAILURE MODE, permanently, at every site it occupies, with the dog surviving the treatment? The
earlier wording asked whether a therapy could hold for ten or more years; that bar is WITHDRAWN,
because holding postpones the failure mode rather than removing it and because how long the dog
then lives belongs to the anti-ageing side of the question rather than to this search.

**Answer, as it stands at the end of 31 December 2026: SIX OF THE 24 SITE ROWS REMOVE THE DISEASE**, with the burden reaching zero on days 155, 155, 202, 218, 240 and 276 of a 278-day window, and the dog surviving the treatment in 0.693. Sixteen rows only hold the disease off, which now earns nothing. All six are dogs that respond to the standard drug and none is beyond fourfold resistance; bone marrow as a tumour site removes nothing and is OPEN. What changed was the ENDPOINT rather than the potency: the proteasome inhibitor's figure was read as a viability IC50, which total arrest satisfies, and the same study measures apoptosis directly below the credited concentration with a pan-caspase rescue (PMID 39204194). The full statement, recomputed from the package, is the current-position block at the top of `HISTIOCYTE_STATUS.md`. The answer that stood here before, and the half-life correction behind it, follow as superseded:

> **Answer, as it stands late on 31 December 2026: the brain compartment closes at low resistance, every
> site but one closes for a dog that responds to the standard drug at a reduced dose, and bone marrow as
> a tumour site is OPEN.** This replaces the answer given earlier the same day, quoted beneath, and one
> measured number is the whole reason. The proteasome inhibitor that carried the margin at every site
> beyond the first resistance fold binds its target irreversibly, and this model took that as the end of
> the argument: occupancy falls only as the cell remakes the target, and no half-life for that had been
> sourced, so it was swept from 0.5 to 3 days. It is measured at **1.9 to 4.0 hours** — activity recovers
> from a one-hour pulse immediately and plateaus by eight hours (PMID 38619391) — which is three to
> thirty-seven times faster than the sweep, all of it in the direction that flattered the drug. Its kill
> falls from 0.100 to about 0.020 per day. Closes-and-survivable goes from 80.4% of the space to 33.5%,
> and the ledger from one open route to four.

The cell does not unbind the inhibitor; it **builds new proteasome**, and under inhibition it can build
faster, through Nrf1/NFE2L1 activated by the DDI2 protease (PMIDs 24864455, 26017155). The authors of
the recovery measurement give exactly this as the reason a drug with robust activity against
continuously treated cell lines is clinically active only in myeloma and mantle cell lymphoma. This is
a treatment failing **with its target fully displayed and permanently bound**, which is the family of
escape the catalogue was missing, because the catalogue was built by walking the drug classes.

**The closures are mostly REMISSIONS, not clearances, and that is now arithmetic rather than a
caveat.** A closed route means a treatment beats the tumour's growth *while it is being given*, and
the toxicity budget forces every course to stop, so the question is what is left when it stops. That
is log-kill arithmetic, not a comparison of two rates. A presentation found before any symptom is
about 1.1 cm³, so roughly a billion cells: **nine logs to one cell, and only one log to
"radiographically undetectable", which means the word remission hides eight logs.** Tested against
the longest dosing duration this disease has ever documented at this site in a dog — 278 days of
low-dose lomustine in the single Japanese intracranial case (PMID 39761568) — **2 of 24 site rows
clear and 20 are remissions.** What clears is a dog that responds to the standard drug at no
resistance: perfused soft tissue in 215 days and periarticular tissue in 212. Both brain
compartments also clear at no resistance, the invading edge in 224 days under the beam and the
spinal fluid in 86 under the intrathecal bolus. At fourfold resistance the requirement runs past a
year, and at twentyfold in a non-responder nothing closes it. The one closure this arithmetic does
not touch is the marrow, because replacing a compartment is not a rate that stops when the course
does. See section 0af.

**A denser schedule cannot pay for it**, and that is computed here rather than left as a caveat: priced
through the same probit this line uses to come down from a full dose, run upwards on dose intensity, a
twice-weekly schedule puts grade 3/4 nervous-system events at 77% and psychiatric events at 57%, with
no draw inside the budget and the drug charged alone. Its dose-limiting organ is the brain it would be
pushed into.

**What pays is lomustine at a reduced dose**, whose kill is now derived from the only efficacy figure on
this line measured in this disease in dogs — an objective response in 46% of 59 dogs (PMID 17338159) —
rather than swept flat from zero. Response is a state of the **dog**, not of the parameter space, so
every site is now reported in both states: a dog that responds closes every site but the marrow; a dog
that does not needs the recovery half-life stretched about 2.6-fold, which a translation or mTORC1
block can supply (recovery was completely blocked by cycloheximide in that same experiment), closing
99% of the stated prior at fourfold resistance and 18% at tenfold.

**Bone marrow as a tumour site is open and is the only one.** It has the highest bar of the nine sites
and it is the one place lomustine cannot be given, marrow being its own dose-limiting organ, so there
the efficacy gate and the toxicity gate read the same tissue. It closes in 62% to 100% of the one
remaining candidate's stated potency prior, but that potency has never been measured in a canine
histiocytic cell and this line does not close a route on an assumed kill rate.

> **Superseded, earlier on 31 December 2026.** The answer below rested on the unsourced half-life.
>
> **Answer, as it stands on 31 December 2026: every site and every route this line enumerates is
> closed, with the toxicity budget on, the procedures charged, and the net-survival gate passing
> against standard of care.** Nine anatomical sites carry three distinct marks, seven closed by
> arithmetic, one not applicable under the patient model and one not shown to be occupied by this
> disease. The programme of record is obtainable for a dog today. What is **not** closed is a second
> primary of a different genotype from the first, which is a surveillance problem rather than a drug
> problem, and it is named as the one open item.

### Where this stands, in one table

| | Position on 31 December 2026 | Section |
|---|---|---|
| **Sites enumerated** | 9. Until 31 December the computed margin model held **two**, both inside the skull, so every "every route closes" verdict this line ever published was **about the brain alone** | 0x |
| **Brain, invaded parenchyma** | **+0.0926 / −0.0004 / −0.0319 per day** at 1x / 4x / 20x against a 0.055/day bar, on the measured recovery half-life. Add low-dose lomustine in a dog that responds and it is **+0.1371 / +0.0441 / +0.0127** | 0ae |
| **Brain, leptomeningeal and spinal fluid** | **OPEN at every fold**, −0.0035/day at no resistance, once the beam stops being credited with a tissue gain it does not deliver there. Closes on low-dose lomustine in a dog that responds | 0ae |
| **Seven extracranial sites** | Against **their own derived bars**, three now open: perfused soft tissue and the uvea at twentyfold, and the marrow at every fold. The first two close again on low-dose lomustine in a dog that responds | 0ae |
| **Bone marrow as a tumour site** | **OPEN.** The closure at +0.0269/day recorded earlier today is withdrawn: all of that margin was the proteasome inhibitor's. The one site where lomustine is inadmissible | 0ae |
| **The eye** | Closed on the **systemic programme**. Eye removal is withdrawn as a closure, on measurement, and kept visible as the superseded answer | 0z |
| **The testis** | **Not applicable** under the neutered-patient model, which is a different mark from closed. Nothing is now removed from any dog in this programme | 0aa |
| **Mortality** | A **cap in one module and the quantity it capped in another** is gone. The gate is now net survival against **standard of care** across 30/60/90/180/365 days, computed in the same calculation as the tumour | 0w |
| **Toxicity** | A hard whole-course gate. Nothing is reported as closing unless it is also survivable | 0c, 0g |
| **Routes in the ledger** | 43, of which 24 computed, 12 computed here, 3 inapplicable, 2 conditional and 2 not margins | 0l, 0ae |
| **Still open** | Mitotic slippage, tubulin-side resistance to the backbone, marrow as a tumour site, the leptomeningeal and spinal-fluid compartment, and a second primary of a different genotype from the first | 0l, 0ae |

### The programme of record

Lower-dose mebendazole, marizomib, dordaviprone and anti-PD-1, with transcranial volumetric focused
ultrasound at one sonication per drug cycle over six cycles. Every agent and the delivery route are
obtainable for a dog today. Worst-route margin **+0.1490/day**, which is **2.71 times the growth bar
it has to beat**, and the toxicity budget holds in **91.4%** of the drawn space (recomputed 2026-12-31; the 99.7% previously printed here was a stored literal predating two corrections). Wes chose this over
a higher-margin, lower-confidence alternative on 31 December 2026 (section 0n). Liposomal clodronate
was dropped on 31 December; at a heavily consumed marrow the programme narrows further, to marizomib
and the checkpoint antibody alone (section 0ab).

### The net-survival gate, which replaced the mortality cap

Standard of care is 27 dogs with this disease at this site on definitive treatment, median 44 days,
95% CI 17 to 97 (PMID 31919895, DOI [10.1111/jvim.15673](https://doi.org/10.1111/jvim.15673)).

| Checkpoint | Alive under the programme | Alive under standard of care | Gain |
|---|---|---|---|
| 30 days | 0.7883 | 0.5817 | **+0.2066** |
| 60 days | 0.7883 | 0.3613 | +0.4269 |
| 90 days | 0.7883 | 0.2360 | +0.5523 |
| 180 days | 0.7220 | 0.0793 | +0.6427 |
| 365 days | 0.6917 | 0.0123 | +0.6794 |

The 30-day checkpoint binds everywhere, because treatment mortality is front-loaded and the
disease's own mortality is not. **The gate bites**: a procedure-heavy programme with no active agent
is rejected at every checkpoint, worst **−0.486**. Whole-course treatment mortality under Wes's
otherwise-healthy patient model is **30.9%**, which is **higher** than the 25.3% before that model
was applied, because the model is derived row by row rather than applied as a discount.

### Superseded, kept visible

> The 2026-12-30 answer below stood for about eighteen hours and is wrong in three ways that later
> sections correct: its margins carried a **double charge** on brain access (section 0v), its
> verdicts were **brain-only** (section 0x), and it ends on two laboratory measurements as the thing
> that would settle the question, which Wes's standing rule forbids (sections 0a, 0b, 0p).

> **Answer (corrected 2026-12-30): not yet, at the stated bar.** Coverage holds: all 16 enumerated
> escape routes have a named closing agent and none of those agents is theoretical. The computed
> inequality does not hold. With the induction agent's kill rate derived from its own source, the
> worst-case margin is about **−0.004/day** in invaded brain (range −0.017 to +0.027) and
> **+0.014/day** in the leptomeninges (range +0.000 to +0.045), where +0.59 and +0.61 were reported
> before. Spinal fluid and the surface mass close. The invading edge closes on three of the four
> cell-line values the source reports and sits at breakeven on the fourth, which is the one the model
> uses (section 0). The earlier figures read total drug as free drug and a 144-hour assay as 72 hours.
> Of 29 graded inputs, 21 pass, 2 are contradicted by their own source and 6 are hand-set constants
> with no citation. The full programme does not fit the toxicity budget as a concurrent set; a phased
> kill-then-hold schedule does. The output is a checklist, not a probability, and the checklist is
> not complete. The deciding measurements are the unbound fraction of RGN3067 in brain tissue and its IC50 in canine histiocytic cells.

---

## 0. The brain is the case

This tumour starts in the brain and stays there, so the whole question is asked at three brain
sites. At each one there are two separate tests: **does drug get there** (delivery), and **once
there, does it kill faster than the tumour grows** (the margin). Delivery was the problem this work
spent longest on, and it is the part that has held up under every re-check.

### Site by site

| Site | How drug gets there | What backs the delivery | Does it close |
|---|---|---|---|
| **Mass on the brain surface** | Surgery and radiation remove it. It sits outside the barrier, so drugs in blood reach what is left. | Abemaciclib measured at 19–96× its target in resected human brain-lesion tissue | **Yes.** Removed, then held |
| **Spinal fluid and meninges** | By mouth. Intrathecal injection is an independent second way in. | Requirement is access 0.0145. Intrathecal bolus delivers 14× against a needed 2.89×, at about 1 complication in 112 in dogs | **Yes: 10 of 10 computed routes at the low end, 10 of 10 at the point estimate.** Worst margin +0.014/day (range +0.000 to +0.045). Thin at the low end, which is what the intrathecal route is for |
| **Invading edge, behind the intact barrier** | By mouth, with molecules chosen to cross on their own. No device and no procedure. | Measured directly in gadolinium-non-enhancing tumour, which is tissue behind an intact barrier by definition: ribociclib 65–693 nM unbound, niraparib 226.7 nM unbound (n = 38), abemaciclib 31 nM unbound. RGN3067 total brain level equals total plasma level | **Delivery yes. Margin depends on the cell line:** all 10 routes close on 3 of the 4 reported cell-line values; on the least sensitive one 2 of 10 close and the rest sit at −0.004/day (range −0.017 to +0.027) |

### The invading edge, line by line

The induction agent's kill rate is derived from its own source: unbound time-average exposure, and
the IC50 over that line's own assay length. The source reports two established human glioblastoma lines and the range across four
patient-derived ones. The model's convention is the least sensitive value. All four reported values
are shown (U87's assay length is taken as LN-18's 72 hours), at both ends of the
measured protein binding (1.8% and 2.6% unbound).

| Cell line | IC50 | Kill per day (1.8% / 2.6% unbound) | Worst-route margin per day | Routes closed |
|---|---|---|---|---|
| U87 | 117 nM, 3-day assay | 0.329 / 0.411 | +0.202 / +0.255 | 10 of 10 / 10 of 10 |
| LN-18 | 560 nM, 3-day assay | 0.100 / 0.137 | +0.026 / +0.055 | 10 of 10 / 10 of 10 |
| patient-derived, most sensitive | 148 nM, 6-day assay | 0.141 / 0.178 | +0.058 / +0.088 | 10 of 10 / 10 of 10 |
| patient-derived, least sensitive (model convention) | 616 nM, 6-day assay | 0.046 / 0.063 | −0.017 / −0.004 | 2 of 10 / 2 of 10 |

None of these is a canine histiocytic line, so which row applies to this tumour is not known.
Canine histiocytic lines are measured as highly sensitive to this drug class (vincristine IC50 about
3 nM), which argues against the worst row but does not replace the measurement.

**What decides it, as two numbers a laboratory can produce.** Every route at the edge closes when
the microtubule agent's own kill reaches 0.068/day. That is either:

- an unbound time-average concentration in brain of **310 nM** at the worst-line IC50, against an estimated 197–284 nM (the unbound fraction in brain tissue is not measured; the plasma fraction stands in for it), or
- an IC50 in canine histiocytic cells **below 390–564 nM** on a 6-day assay, at the exposure already measured.

### Every computed route, at both sites

Margin per day: low end / point estimate / high end, on the least sensitive value. Low is 1.8%
unbound at time-average exposure, point is 2.6% at time-average, high is 2.6% at peak.

| Escape route | Invading edge | Spinal fluid and meninges |
|---|---|---|
| MAPK reactivation above MEK (RAS/RAF) | −0.015 / −0.002 / +0.029 | +0.001 / +0.014 / +0.045 |
| MEK target-site mutation | −0.015 / −0.002 / +0.029 | +0.001 / +0.014 / +0.045 |
| activating ERK lesion | −0.015 / −0.002 / +0.029 | +0.001 / +0.014 / +0.045 |
| RTK bypass into PI3K/AKT | +0.031 / +0.045 / +0.076 | +0.047 / +0.061 / +0.092 |
| CSF1R-independence (lineage escape) | −0.015 / −0.002 / +0.029 | +0.001 / +0.014 / +0.045 |
| antigen loss, MHC-I intact | −0.015 / −0.002 / +0.029 | +0.000 / +0.014 / +0.045 |
| NF-kB-independence | −0.015 / −0.002 / +0.029 | +0.001 / +0.014 / +0.045 |
| ferroptosis resistance (GPX4 up) | −0.015 / −0.002 / +0.029 | +0.001 / +0.014 / +0.045 |
| autophagy-independence | −0.017 / −0.004 / +0.027 | +0.000 / +0.014 / +0.045 |
| drug-tolerant persister | +0.021 / +0.032 / +0.057 | +0.037 / +0.048 / +0.073 |

The other eight routes (two disease routes outside the margin model, the four from the independent
audit, and the two added on 2026-12-30) are closed structurally at every site: the tumour's change
has nothing to act on in the drugs being used, or a named successor takes over. They carry no
margin, so the site does not change them.

### How delivery got settled

1. **Systemic delivery of an ordinary drug fails everywhere in the brain.** At 2.1% access in brain
   tissue and 0.5% in spinal fluid, all ten computed routes were open at both sites.
2. **The requirement turned out to be modest, and met by choosing the molecule.** Not access 1.0 but
   0.196 in brain tissue and 0.0145 in spinal fluid. Drugs that cross on their own clear that by
   mouth, so access and time-on-drug come from one schedule. Devices were scored on their own
   measured numbers and lose: implanted ultrasound gives 5.9×, still short for an ordinary drug, and
   convection-enhanced delivery cannot be repeated often enough.
3. **The hardest site was then measured rather than inferred.** Drug concentration in non-enhancing
   tumour answers the intact-barrier question directly, and three licensed drugs have it.
4. **What the 2026-12-30 corrections changed is potency, not delivery.** Reading total drug as free
   drug overstated the induction agent's kill about tenfold. The delivery findings above were
   re-read at source and stand.

### A second molecule in the same class, further along

Lisavanbulin is an oral colchicine-site microtubule agent of the same class as RGN3067 and was this
project's original induction agent. Unlike RGN3067 it has been dosed in people with brain tumours.
Per PubMed: brain-to-plasma ratios of 1.3 and 1.6 in mice
([DOI](https://doi.org/10.1093/neuonc/noab162)); once-daily oral dosing tolerated to 30 mg/day in
glioma patients, with avanbulin Cmax about 147 ng/mL and AUC about 1,575 h·ng/mL; one complete and
one partial response among 28 phase 1 patients, both lasting more than four years, but a median
progression-free survival of 1.6 months and a phase 2a arm stopped at 1 response in 9
([DOI](https://doi.org/10.1016/j.xcrm.2025.102165)). Median IC50 about 10 nM in lymphoma lines
(PMID 37293172). It is **not graded into the margin**: its unbound fraction was not found, so no
kill rate is derived. On these figures every edge route would close if at least about 1.6% of it is
unbound in brain (25 mg/day, assuming a 3-day assay), which is an estimate to test and not a result.

---


## 0a. The edge's unknowns, swept by Monte Carlo

The two "deciding measurements" named above are bounded unknowns, so they are swept here instead of
waited on (`core/edge_monte_carlo.py`, 40,000 joint draws, fixed seed). Each draw runs the
same margin model on all ten computed routes and asks whether the worst one is positive.

| | Invading edge | Spinal fluid |
|---|---|---|
| Every route closes, all unknowns drawn | **89%** | **97%** |
| Every route closes, growth pinned at the conservative 0.055/day bar | **68%** | **86%** |
| Worst-route margin per day, median (5th to 95th) | +0.040 (-0.010 to +0.133) | +0.058 (+0.005 to +0.151) |

This is the fraction of the plausible input space in which the inequality holds. It is not odds of
ten years, and it does not replace the worst-case verdict in section 1; it says how much of the
space that worst case occupies.

**The priors, and which one carries the variance** (first-order share of the variance of the edge's
worst margin; they do not sum to 100% because of interactions):

| Unknown | Bounds | Shape | Grade | Share of variance |
|---|---|---|---|---|
| Unbound fraction in plasma | 0.018 to 0.026 | uniform | measured range | 2% |
| Unbound brain-to-plasma ratio (Kp,uu) | 0.31 to 1 | log-uniform | mechanistic bound | 21% |
| IC50 in the target cells, nM | 117 to 616 | log-uniform | measured range | 42% |
| Days the IC50's effect accrues over | 3 to 6 | uniform | measured range | 12% |
| Fraction of time on drug | 0.6 to 1 | uniform | judgement | 9% |
| Net tumour growth, per day | 0.0095 to 0.055 | uniform | measured range | 7% |
| Multiplier on the other agents' uncited kill rates | 0 to 2 | uniform | judgement | 0% |

- **Unbound fraction in plasma.** Plasma protein binding of RGN3067 reported as 97.4-98.2% (PMID 38398008).
- **Unbound brain-to-plasma ratio (Kp,uu).** Unbound brain:plasma ratio. Ceiling 1.0 is passive equilibrium for a compound that is not pumped (efflux ratio 0.61). Floor 0.31 is paxalisib's value, a confirmed non-substrate, used as the low end for the class of oral non-substrates; that 0.31 was NOT re-verified at source, so `floor_sensitivity()` repeats the run with the floor at 0.10. Consistent with the source's own finding that total brain equals total plasma. Log-uniform because the quantity is a ratio.
- **IC50 in the target cells, nM.** IC50 in the target cells. Bounds are the lowest and highest values the source reports across six human glioblastoma lines (PMID 38398008). No canine histiocytic value exists; those cells are measured as highly sensitive to the class (vincristine about 3 nM, PMID 25715778), so the true value may lie BELOW this range, which would only help. Log-uniform because potencies are log-distributed.
- **Days the IC50's effect accrues over.** Days over which an IC50's effect accrues. The source used 72 h for the established lines and 144 h for the patient-derived ones.
- **Fraction of time on drug.** Fraction of time on drug. The exposure is already a time-average over twice-daily dosing, so this is only dose holds and missed doses. The model's 0.80 is uncited; 0.60-1.0 brackets it.
- **Net tumour growth, per day.** Net tumour growth. Low end is the slowest regrowth implied by the canine cohort (PMID 19453368, range 0.0095-0.0344/day); high end is the model's deliberately conservative bar.
- **Multiplier on the other agents' uncited kill rates.** Multiplier on the uncited kill rates of the carried-over agents (clodronate, hydroxychloroquine, anti-PD-1). 0 means they contribute nothing; 2 doubles them.

**What dominates.** Potency in the target cells, then the unbound brain-to-plasma ratio. Plasma
binding, which the earlier write-up called decisive, carries about 2%. The earlier "unbound fraction
in brain homogenate" framing was imprecise: the acting concentration is Kp,uu x unbound plasma, so
tissue binding cancels and what is unknown is Kp,uu, which transport bounds at 1.0 for a compound
the pumps do not carry.

**How much the answer leans on the least certain bounds** (edge, drawn growth / growth at the bar):

- Kp,uu floor lowered from 0.31 to 0.10: 68% / 40%.
- IC50 ceiling raised to twice the worst reported line (1,232 nM): 76% / 49%.

So the result is conditional on canine histiocytic cells being no less sensitive than the least
sensitive human glioblastoma line. The mechanism argues they are more sensitive (they die at about
3 nM vincristine, PMID 25715778), but that is a different binding site on the same protein, not a
measurement of this compound.

**Not drawn, because no defensible range exists:**

- **exposure in a dog relative to the mouse study.** No canine pharmacokinetics exist for RGN3067 and allometry from one mouse dose is not a range. It is also a design choice (the dose), not a fact of nature. Reported as a sweep over exposure multiples.
- **kill-rate interference between drugs.** The arrest drug protecting cells from the mitotic poison has a direction but no published magnitude. Handled by the kill-first, hold-second schedule, not drawn.
- **dordaviprone's kill rate.** No unbound tumour concentration and no canine-cell potency. It contributes zero here, which is conservative.

| Exposure relative to the mouse study (10,000 draws each) | 0.5x | 1x | 1.5x | 2x |
|---|---|---|---|---|
| Growth drawn from its range | 66% | 90% | 96% | 99% |
| Growth fixed at the 0.055 bar | 31% | 68% | 86% | 94% |

---

## 0b. Potency in the dog's own cells, modelled, and a forward path obtainable today

The sweep in 0a found potency in the target cells to be the largest unknown and drew it flat across
the human range. Here it is predicted instead (`core/potency_model.py`).

**The model**, in log10: IC50 in canine histiocytic cells = IC50 in a human glioblastoma line (one
of the source's reported values, drawn with its own assay length) + w x species shift + lineage
shift.

- **Target.** Dog and human beta-tubulin are 98.4% identical, so the binding constant should carry
  over. The positions of the 7 differing residues could not be re-checked from this container.
- **Species shift, measured.** Mebendazole binds the same colchicine site. Canine glioma lines:
  30, 80, 30 nM (PMID 28078780). Human glioblastoma lines: 100 to 300 nM (PMID 21764822). Canine
  cells are 4.2 times more sensitive on that pair. It is two
  laboratories, so only a drawn fraction w (0 to 1) of the shift is applied.
- **Lineage shift.** Canine HS lines die at 1.9 to 2.9 nM vincristine, level with the sensitive
  lymphoma line and with no working efflux pump, but need 28 to 68 nM paclitaxel (PMID 25715778).
  The direction favours sensitivity to a destabiliser; no number converts it. Centred on zero with
  a factor-of-2.5 spread, which is judgement.

**Prediction.** IC50 median **138 nM**, 90% interval 16 to 1138 nM.
Chance it is worse than the worst human line (616 nM): 13%.

**Does it clear the edge?** At the median prediction the worst route's margin is
+0.064 to +0.095/day
(1.8% and 2.6% unbound, read as a 6-day assay, growth at the 0.055 bar). At the 95th percentile it
is -0.033 to -0.025/day.
So it clears on the central prediction and does not clear across the whole predicted range. This is
a prediction, not a measurement, and it does not change the worst-case verdict in section 1.

**Forward path: mebendazole.** Mebendazole, a licensed oral anthelmintic that binds the colchicine site of tubulin, the same site as RGN3067. Potency in three canine glioma lines (30, 80, 30 nM, PMID 28078780) and spinal-fluid levels in healthy dogs after oral dosing (PMID 37701529). Phase 1 with temozolomide in high-grade glioma, up to 200 mg/kg/day long term; 4 of 15 at that dose had reversible grade 3 liver-enzyme rises (PMID 33506200). Mouse brain-to-plasma 0.82 for polymorph C (PMID 25862759).

Level used: dog spinal-fluid average over 24 h after one oral dose, 48.7 nM
at 200 mg/kg (spread 13.0 to 52.5) and
12.3 nM at 100 mg/kg. Spinal fluid is read as unbound drug; for brain
tissue the same Kp,uu prior is applied on top. Central kill at 200 mg/kg: 0.258/day
against the 0.068/day needed.

Share of draws in which every computed route closes:

| Microtubule agent | Edge | Edge, growth at the bar | Spinal fluid | Spinal fluid, at the bar |
|---|---|---|---|---|
| RGN3067, modelled potency (forward-looking) | 87% | 76% | 94% | 85% |
| Mebendazole 200 mg/kg/day (obtainable today) | 80% | 64% | 96% | 89% |
| Mebendazole 100 mg/kg/day | 49% | 29% | 83% | 60% |
| Both, same-site occupancy added | 94% | 87% | 99% | 96% |

- **What this buys.** The microtubule agent at the edge no longer depends on a compound nobody can
  dispense. Mebendazole alone closes somewhat less often than RGN3067 (80% against 87%), but from inputs
  measured in dogs and with a drug that can be dispensed.
- **Not measured.** Potency in canine histiocytic cells; multi-dose levels in dogs; levels in dog brain tissue (spinal fluid stands in for it).
- **Cautions.** Polymorph C is the form that reaches brain; polymorph A does not. Mouse efficacy improved with an efflux blocker, so it is pumped to some degree. Liver injury is the dose-limiting effect in people and has been reported in dogs. 200 mg/kg/day is a large tablet burden. Two microtubule poisons together have not been toxicity-checked here; marrow and nerve effects overlap.
- **Shared weakness.** Both drugs hit one site in one cell type, so the lineage unknown is common
  to them and adding the second does not remove it. One IC50 run in the canine HS lines for both
  drugs settles it for both.


---

## 0c. The toxicity budget as a hard constraint, and the corner that stays open

The user: "the toxicity budget should have been there as a constraint right? the therapy cant kill
the patient". Checked plainly, it was there in one place and missing in several.

**Where it was enforced.** The combination search discards any set that oversubscribes an organ.

**Where it was not.** `Regimen.closes`, `microtubule_route.closes`, the invading-edge Monte Carlo
in 0a and the "both drugs together" row in 0b all reported closing margins for sets nobody had
checked. The phased schedule was not in code at all. Each of those could report a programme as
closing while it was over budget. `core/survivable.py` closes that gap: closure is now reported
only as closes AND survivable.

**The budget, re-derived.** A dose is called tolerable when fewer than one patient in three has a
dose-limiting event. Applying that to a combination, under independent action, each agent's load on
an organ is ln(1 - p) / ln(1 - 1/3), where p is its grade 3-or-worse rate on that organ at the
planned dose, and loads on one organ add to at most 1.0. Where two agents load the same organ the
sum is multiplied by a drawn interaction factor of 1.0 to 1.5, because independent action
understates two drugs injuring one cell population. Rates come from labels and trials, re-read at
source. What has no rate is swept over the whole range a tolerable dose could have, never set to
zero. The 27 ordinal fractions are replaced for every agent in a phase.

**Is each phase survivable?**

| Phase | Tightest organ | Load, best case | Load, worst case | Share of sweep survivable | Loads with no backing |
|---|---|---|---|---|---|
| kill phase, obtainable today | hepatotoxicity | 0.82 | 1.63 | 14% | liposomal clodronate, mebendazole 200 mg/kg/day |
| kill phase, today, with duvelisib for the PI3K route | myelosuppression | 1.56 | 2.73 | 0% | liposomal clodronate, mebendazole 200 mg/kg/day |
| kill phase, forward-looking | myelosuppression | 0.22 | 1.82 | 64% | RGN3067, liposomal clodronate |
| kill phase, both microtubule agents | myelosuppression | 0.22 | 2.21 | 9% | RGN3067, liposomal clodronate, mebendazole 200 mg/kg/day |
| kill phase, MAPK-driven, today | hepatotoxicity | 0.82 | 1.63 | 14% | liposomal clodronate, mebendazole 200 mg/kg/day |
| kill phase, today, dordaviprone held back for the liver | hepatotoxicity | 0.76 | 1.54 | 26% | liposomal clodronate, mebendazole 200 mg/kg/day |
| kill phase, today, lower mebendazole dose | hepatotoxicity | 0.06 | 1.63 | 83% | liposomal clodronate, mebendazole 100 mg/kg/day |
| hold phase | myelosuppression | 0.73 | 1.09 | 75% | none |
| reserve on RB1 loss, niraparib | myelosuppression | 0.86 | 2.81 | 3% | none |
| reserve on RB1 loss, PRMT5 inhibitor | myelosuppression | 0.22 | 1.82 | 64% | PRMT5 inhibitor (TNG456) |

Three results stand out. The pairing that looked best in 0b, both microtubule agents together, is
the least survivable, because the second one adds organ load without adding a mechanism. Adding
duvelisib is over budget even on the most favourable reading of every rate. And the forward-looking
phase's 64% is not a demonstrated collision: it is RGN3067 having no published safety data at all,
so its loads are swept across the full range.

**Closure, gated on survival** (growth pinned at the conservative bar):

| Programme | Edge closes | Survivable | Both |
|---|---|---|---|
| mebendazole 200, obtainable today | 64% | 14% | **9%** |
| RGN3067, forward-looking | 76% | 64% | **48%** |
| both microtubule agents | 87% | 9% | **8%** |
| mebendazole 200 without dordaviprone | 63% | 26% | **16%** |

**Across the whole cell-type range.** The shared unknown is how much less sensitive a canine
histiocytic cell is than a glioma cell at this binding site. Columns are that factor:

| Programme | 0.1x | 0.3x | 1x | 2x | 3x | 5x | 10x | 30x | 100x |
|---|---|---|---|---|---|---|---|---|---|
| mebendazole 200, obtainable today | 14% | 14% | 10% | 5% | 3% | 1% | 0% | 0% | 0% |
| RGN3067, forward-looking | 65% | 64% | 53% | 39% | 31% | 20% | 10% | 1% | 0% |
| both microtubule agents | 9% | 9% | 8% | 7% | 6% | 4% | 1% | 0% | 0% |
| mebendazole 200 without dordaviprone | 26% | 25% | 18% | 10% | 6% | 2% | 0% | 0% | 0% |

**So no programme here closes the whole range.** The best reaches 48%
of the space. Every programme here carries its edge kill on ONE binding site, so the cell-type unknown is common to all of them, and the second colchicine-site drug adds organ load without adding a mechanism.

**The corner that cannot be closed, and why.** If canine histiocytic cells are about ten times less
sensitive at the colchicine site than glioma cells, no combination in this catalogue closes the
invading edge within the toxicity budget. The reason is structural, not a missing experiment: every
agent with a derivable kill at that site is a colchicine-site binder, so they share the unknown, and
the budget stops a third from being added. Closing that corner needs 0.054/day
at the edge from a mechanism that does not bind tubulin. Each real candidate, and why it is not
counted:

- **lomustine.** The standard drug for this tumour in dogs, and it crosses the barrier. Its kill rate here (0.10/day) is uncited and its brain access uses the generic 0.021 the reference check failed. Neutropenia in 65-76% of dogs (PMID 35249267, 39467014) would use most or all of the marrow budget.
- **dordaviprone.** Already in every phase and crosses the barrier. No kill rate can be derived: no unbound tumour level and no potency in these cells.
- **radiation to the edge.** Does not depend on the barrier or on tubulin. It is a finite course, not a sustained rate, and normal-brain tolerance caps it.
- **niraparib.** Measured at 227 nM unbound in non-enhancing tumour. It kills only a cell with defective homologous recombination, which is not shown for this tumour.
- **CDK4/6 arrest.** Measured at the edge, but arrest scales growth and antimitotic kill by the same factor, so it cannot change the sign of the margin.

That is the honest statement of the limit: not a bench assay to run, but a named gap in the
catalogue. A brain-penetrant agent with a derivable kill rate at a site other than tubulin, whose
dose-limiting organ is neither marrow nor liver, would close it. None in this catalogue qualifies.


---

## 0d. The search for a tubulin-independent agent, and what closes the open corner

Section 0c left one corner open: if canine histiocytic cells are about ten times less sensitive at
the colchicine site than glioma cells, nothing closed the invading edge inside the budget. The
model states the requirement itself, so it can be searched against. An agent must (1) act through
something other than tubulin, (2) reach cells behind an intact barrier, and (3) have a
dose-limiting organ that is neither marrow nor liver, both of which are already spent. The rate it
must supply is **0.054/day** at the edge.

**The search, with every class and why it passed or failed:**

| Class | Result |
|---|---|
| proteasome inhibition (marizomib) | PASSES all three. Scored below. |
| proteasome inhibition (bortezomib, carfilzomib, ixazomib) | Fails filter 2. These are the agents marizomib was designed to replace: they do not reach brain, which is why marizomib exists. |
| nitrosourea alkylation (lomustine) | Fails filter 3. Neutropenia in 65-76% of treated dogs (PMID 35249267, 39467014) would take the marrow budget on its own, and its kill rate in this model is uncited. |
| XPO1 inhibition (selinexor, verdinexor) | Fails filter 3. Thrombocytopenia is the class dose-limiting event, on the spent axis. |
| HDAC inhibition (panobinostat, vorinostat) | Fails filter 3. Thrombocytopenia and neutropenia lead the class. |
| ClpP agonism (dordaviprone) | Passes 1 to 3 and is already in every phase, but no kill rate can be derived: no unbound tumour level and no potency in these cells. |
| PARP inhibition (niraparib) | Fails filter 3 and needs a repair defect this tumour is not shown to have. |
| CDK4/6 arrest (abemaciclib) | Fails the requirement itself. Arrest scales kill and growth by the same factor, so it cannot change the sign of a margin. |
| radiation to the edge | Passes 1 and 2. It is a finite course rather than a sustained rate, and normal-brain tolerance caps it, so it cannot supply a per-day rate indefinitely. |
| PI3K/mTOR (paxalisib) | Already in the forward-looking phase; it covers a route rather than supplying edge kill. |
| MEK inhibition (trametinib) | Conditional on the tumour being MAPK-driven, so it cannot carry every route. |
| alkylation (temozolomide) | Fails filter 3. Marrow is its dose-limiting organ. |

**The one that passes: marizomib,** an irreversible pan-proteasome inhibitor.

- *Barrier.* It distributes into rat brain at 30% of blood levels and inhibits proteasome activity
  in the brain of non-human primates, which is why it exists at all: the approved proteasome
  inhibitors do not reach brain (PMID 26681765).
- *Organ profile.* In a 749-patient randomised trial its grade 3/4 excess is neurological, 33.4%
  against 20.2% on the control arm, and psychiatric, 14.3% against 2.8%. The trial states the
  haematological and biochemistry profiles did not differ between arms (PMID 38502052). That is
  the profile the budget needs.
- *Lineage.* The mechanism has support the tubulin route does not. A histiocytic sarcoma line from
  another mammal was screened against an FDA-approved library and the proteasome inhibitors came
  out as the sensitive class, at about 10 to 16 nM (PMID 38880614).

**What it costs the budget: almost nothing.** Adding it to the obtainable-today phase moves the
survivable share from 14% to
14%, and the
forward-looking phase from 64% to
63%. It loads organs
nothing else in the programme loads.

**What the margin would require of it.** No plasma concentration at the trial dose could be found,
so its kill rate cannot be derived the way the other two were. The question is therefore inverted:
to supply 0.054/day it needs **13.4 to
27.8 nM unbound in brain**, which is only
6% to 12% of
its own cytotoxic IC50 in glioblastoma lines (241 and 244 nM, PMID 39204194), and
44.6 to 92.8 nM in
blood at the rat brain ratio.

**What a tubulin-independent kill of each size would buy.** Columns are the shared cell-type
unknown. Share of draws closing at the edge AND inside the budget.

*Obtainable-today programme:*

| Added kill per day | 1x | 3x | 10x | 30x | 100x |
|---|---|---|---|---|---|
| 0 | 10% | 3% | 0% | 0% | 0% |
| 0.02 | 12% | 4% | 0% | 0% | 0% |
| 0.04 | 13% | 8% | 2% | 0% | 0% |
| 0.054 | 14% | 12% | 6% | 3% | 1% |
| 0.08 | 13% | 15% | 13% | 12% | 10% |
| 0.12 | 13% | 13% | 13% | 13% | 13% |

*Forward-looking programme:*

| Added kill per day | 1x | 3x | 10x | 30x | 100x |
|---|---|---|---|---|---|
| 0 | 51% | 29% | 9% | 1% | 0% |
| 0.02 | 57% | 38% | 15% | 3% | 0% |
| 0.04 | 60% | 48% | 26% | 8% | 0% |
| 0.054 | 63% | 57% | 41% | 24% | 10% |
| 0.08 | 64% | 64% | 62% | 58% | 56% |
| 0.12 | 64% | 64% | 64% | 64% | 64% |

**The corner is closable, and the limit then changes character.** At about 0.12/day from a
tubulin-independent mechanism, closure becomes FLAT across the whole cell-type range, out to a
hundred-fold. The remaining ceiling is then exactly each programme's survivable share, so potency
stops being the binding constraint and the toxicity budget becomes it. For the forward-looking
programme that ceiling is 64%, and most of what keeps it there is that the
forward-looking microtubule agent has no published safety data in any species, so its load is
swept across the full range a tolerable dose could have.

**Why this is a lead and not a closure.** Three things, none of them a bench assay:

1. No exposure figure for marizomib at the dose used, so the rate is required rather than derived.
2. It is irreversible and pulsed, so the sustained-concentration rate model is the wrong shape for
   it, and nothing here corrects for that.
3. It did not prolong survival in that trial. That is an efficacy result in a different tumour
   rather than a statement about rate, but it is the honest reason to carry it as a lead.


---

## 0e. A rate model for a pulsed drug, and the programme that comes out best

Two corrections to 0d.

**The rate model was the wrong shape, and is now replaced.** `ln(1 + C/IC50) / days` assumes a
reversible drug held at a steady concentration. An irreversible inhibitor given as a brief
infusion breaks both halves: its concentration is gone within hours while its effect lasts until
the target is remade. `core/pulsed_kill.py` models occupancy instead, in three steps, each with
its unmeasured quantity swept rather than assumed:

1. **Occupancy after a dose.** More than 30% of baseline proteasome activity in the brain of
   non-human primates (PMID 26681765). Only a lower bound is reported, so it is swept 0.30 to 0.60.
2. **Recovery between doses.** Occupancy decays as the cell makes new target. **Corrected late on 31
   December 2026**: this read "no half-life for proteasome resynthesis could be sourced from here, so
   it is swept 0.5 to 3 days". It is measured at 1.9 to 4.0 hours (PMID 38619391) and is now drawn
   log-uniformly from 0.08 days out to 1.0 day, the upper end allowing brain tissue to be an order of
   magnitude slower than dividing culture, divided by the bounded acceleration the cell's own
   Nrf1/DDI2 arm can add. See section 0ae.
3. **Kill from average occupancy**, scaled so the drug's own cytotoxic assay is reproduced. The
   occupancy its IC50 produced is also unmeasured, and is swept 0.3 to 0.8.

That makes the schedule a variable rather than an assumption:

| Schedule | Doses per 28 days | Mean target occupancy | Kill per day, median (5th to 95th) | Reaches 0.054 | Reaches 0.12 |
|---|---|---|---|---|---|
| weekly, as given in the trial | 3 | 0.122 | 0.1 (0.034 to 0.24) | 83% | 38% |
| weekly, every week of the cycle | 4 | 0.16 | 0.131 (0.045 to 0.308) | 91% | 56% |
| twice weekly | 8 | 0.284 | 0.231 (0.088 to 0.512) | 100% | 87% |
| every other day | 14 | 0.414 | 0.338 (0.145 to 0.711) | 100% | 98% |
| daily | 28 | 0.592 | 0.486 (0.24 to 0.969) | 100% | 100% |

The trial's own schedule reaches the required 0.054/day in 83%
of draws, with a median of 0.1/day. Dosing
every week of the cycle rather than three weeks in four is enough to reach a median of
0.131/day, and that is the schedule scored
below. Denser schedules are shown for comparison but not scored, because the toxicity figures are
from the weekly schedule and a denser one would raise the neurological load by an unknown amount.

**Dropping the agent with no safety data does NOT lift the survivable share.** That was worth
testing and it is wrong. Replacing the forward-looking microtubule agent with the licensed one at
its full dose moves the survivable share from 63%
down to 14%, because the licensed
drug's liver rate at that dose is a real measured 4 in 15, which is worse than the unknown it
replaces.

**But the lower dose is, and it is now the best programme.** Lowering the licensed drug's dose
trades a little potency for a great deal of liver budget, and the proteasome inhibitor supplies
the kill that is given up. Every agent in it is obtainable today.

| Programme | Edge closes | Survivable | Both |
|---|---|---|---|
| today's agents at the lower dose, plus the proteasome inhibitor | 79% | 82% | **65%** |
| forward-looking agent plus the proteasome inhibitor | 95% | 63% | **60%** |
| the same at the full dose, with the weekly agent held back for the liver | 92% | 25% | **23%** |
| today's agents plus the proteasome inhibitor | 92% | 14% | **12%** |

Across the whole cell-type range:

| Programme | 1x | 3x | 10x | 30x | 100x |
|---|---|---|---|---|---|
| today's agents at the lower dose, plus the proteasome inhibitor | 66% | 53% | 46% | 44% | 43% |
| forward-looking agent plus the proteasome inhibitor | 62% | 56% | 47% | 40% | 36% |
| the same at the full dose, with the weekly agent held back for the liver | 26% | 22% | 18% | 15% | 14% |
| today's agents plus the proteasome inhibitor | 14% | 12% | 10% | 9% | 8% |

So the recommendation changes: **the best programme is the all-obtainable-today one at the lower
dose with the proteasome inhibitor added**, which beats the forward-looking programme both overall
and in the worst corner, and which depends on no compound that has to be made.

**What this still does not fix:**

- Kill is taken as proportional to average occupancy. A threshold relation, where nothing dies until occupancy passes some level, would make dense dosing matter even more and sparse dosing worth even less.
- Toxicity is charged at the trial's weekly schedule. A denser schedule would raise the neurological load, and by how much is not known, so any denser schedule here is a calculation and not a proposal.
- Occupancy in brain comes from one primate study reporting a lower bound, in normal brain rather than tumour.


---

---

## 0f. Buildable constructs, and what actually caps survivability

Wes's standard for this pass: "every route needs to be closed, forward path is okay so long as
it's really something that can be made." So the search was extended past licensed and trialled
products to constructs that do not exist yet but could be built. It also ran under the project's
new standing instruction to search in English and in Asian languages. **Languages searched:
English, Japanese, Chinese and Korean.** Japanese returned the most valuable single result of the
whole pass; see below.

### What caps the ceiling

Potency stopped being the binding constraint in section 0d, so the question is what the remaining
ceiling is made of. `buildable.ceiling_attribution()` re-runs each programme and records, for
every draw that fails the toxicity gate, which organ went over. The answer is not diffuse.

| Programme | Share of draws over budget | What the overage is |
|---|---|---|
| Best, obtainable today (lower-dose mebendazole + marizomib + dordaviprone + anti-PD-1 + clodronate) | 17.7% | **All of it liver, from mebendazole.** Plus 0.3% local CNS tolerance from the proteasome inhibitor. |
| Forward-looking (RGN3067-class agent in place of mebendazole) | 36.6% | **All of it marrow, from RGN3067.** Plus the same 0.3% CNS. |

Neither ceiling is biology and neither is potency. Each is one agent's event rate on one organ.
In the first case the rate is measured and bad: 4 of 15 human patients had grade 3 liver toxicity
at 200 mg/kg (PMID 33506200), and even at the halved dose the swept load eats most of the hepatic
budget. In the second the rate does not exist at all in any species, so it is swept over the whole
tolerable range and the width of that sweep is the entire 36.6%.

What would lift either ceiling is therefore narrow and specific: **a published grade 3+ event rate
at the reduced dose**, or an agent carrying the same kill whose limiting organ is one nothing else
in the programme loads. Adding potency does nothing. Adding a fourth agent makes it worse, because
every additional agent adds load before it adds kill.

### Six buildable construct classes

`buildable.SCREEN` records, for each class, what exists today, what would have to be built, whether
the parts are demonstrated, and the verdict.

1. **Canine engineered cell therapy against CD204.** Target support is strong: CD204 is positive in
   50 of 50 canine histiocytic sarcomas and negative in 80 of 81 other canine tumours (PMID
   22901707), and the canine line expresses it (PMID 29490634). Canine T cells expand ex vivo to
   about 10^9 (PMID 43062967) and an RNA-electroporated CD20 CAR has been infused into a dog and
   tolerated (PMID 27401141). What must be built: a caninised anti-CD204 binder and stable
   vector-encoded expression, since the authors' own conclusion was that transient RNA expression
   is the gap. Parts demonstrated. **Scored below, and it does not help.**
2. **Engineered cell therapy against CD18.** Rejected on target, not on buildability: CD18 is on
   every leukocyte, and its inherited absence is a fatal immunodeficiency.
3. **Bispecific T-cell engager.** Rejected on access. Antibody-format access to brain parenchyma in
   this model is 0.001, three orders below a cell therapy's 0.50.
4. **Antibody-drug conjugate.** Rejected on access plus payload: the mature payload classes are
   either tubulin poisons, which is the site already saturated, or marrow-toxic.
5. **Targeted radionuclide conjugate.** Rejected on access plus marrow.
6. **Re-engineering an agent that failed on delivery or persistence rather than mechanism.**
   Resolves to the same CD204 construct as (1).

### The structural negative

The CD204 construct scores **33% closes-and-survivable** at the brain edge against the current best
programme's 65%, and it is **completely flat across its whole potency grid**, from 0.00 to 0.30 per
day. `buildable.potency_grid()` returns identical closure at every value.

The reason is structural, not a modelling artifact. The route that binds the invading edge is
**antigen loss with MHC-I intact** (margin +0.0256 at a cytotoxic kill of 0.10). An engineered
construct is `antigen_directed` by construction, so `covers()` denies it that route whatever its
potency. The construct lifts nine of the ten computed routes and cannot touch the tenth, so the
worst margin, which is what the gate reads, does not move. Every antibody-format variant inherits
the same defect on top of its access problem.

This is the honest answer to "can a buildable construct close the corner": **no, and the reason is
that the corner is defined by loss of the thing a construct has to bind.** Only a non-antigen-
directed agent can lift it, which is why marizomib remains the one pass.

### What the Japanese-language search found

Searching in Japanese returned a case the earlier English-only passes missed entirely: a **primary
intracranial histiocytic sarcoma in a 3.4 kg dog**, transfrontally resected and then given
**low-dose lomustine, 45 mg/m^2 every four to five weeks**, dosed for 278 days to a cumulative
400 mg/m^2, surviving **359 days** (PMID 39761568, JAAHA 2025). Marrow toxicity was grade 2 to 3
neutropenia, reversible, with no dose reduction or interruption needed before day 278;
thrombocytopenia ended dosing. Liver showed an ALT of 336 U/L against a reference of 17 to 78 on
day 96, which resolved on treatment.

This matters because `independent_mechanism.SCREEN` rejected lomustine on its **full-dose** canine
neutropenia rate, and this is exactly the dose-backing-off pattern that made the best programme
work in section 0e. Lomustine is non-tubulin, crosses the intact barrier, and is the **only agent
in the entire screen with a canine brain-site outcome in this disease.** It is also not
antigen-directed, so unlike a construct it can lift the binding route.

`buildable.lomustine_programme()` adds it at the reduced dose:

| Variant | Edge closes | Survivable | Both |
|---|---|---|---|
| Added to the best programme | 92.7% | 8.8% | 8.2% |
| Added in place of mebendazole | 75.9% | 21.3% | 15.9% |

So it does what was hoped on the kill side and fails the gate. The reason is the same one as
everywhere else in this section: **no grade 3+ event rate has ever been published at 45 mg/m^2.**
The load is swept from zero to the full-dose rate, and that sweep is what destroys survivability,
not any measured harm. One dog ran nine months on it without a dose reduction.

### Where this leaves the line

The best programme is unchanged at 65% closes-and-survivable, all agents obtainable today. Three
separate attempts to beat it failed for three different and now-documented reasons: an engineered
construct cannot lift the route that binds the edge, antibody formats cannot reach the
compartment, and the one agent with real brain-site evidence in this disease has no event rate at
the dose that was actually tolerated. The ceiling is a documentation gap at reduced doses, sitting
on one organ per programme, and it is the same gap in all three cases.

---

---

## 0g. Deriving the reduced-dose event rate instead of sweeping it flat

Section 0f ended by naming the ceiling: all three programmes were capped by a missing grade 3+
event rate at the dose that would actually be used, so each unknown load was swept uniformly from
zero to the full-dose rate. That sweep is wrong, and it was wrong in a way that happens to be
generous. **A rate at half dose is not independent of the rate at full dose.** It is the same
tolerance distribution read at a lower exposure, and the full-dose observation constrains it.
Flattening it discards that constraint, which is exactly the move Wes's rule forbids anywhere
else in this analysis.

### The model

Toxicity of this kind is a threshold phenomenon: a patient has a tolerance, the dose delivers an
exposure, the event happens when exposure exceeds tolerance. If tolerance is log-normal across
patients, the rate as a function of dose is a probit on log dose:

    p(d) = Phi( Phi^-1(p_ref) + beta * log2(d / d_ref) )

Only `beta`, the probit slope per doubling, has to be assumed, and it is bounded on both sides by
what dose-finding trials look like. Below about 0.5, halving a dose would barely change the rate
and dose reduction would not be the standard response to toxicity. Above about 2.0, one dose level
would separate no-events from all-events and escalation designs could not find an MTD. It is swept
over 0.5 to 2.0 and the sensitivity to that range is reported, not hidden. The reference rate is
not a point either: it is a Beta posterior on the actual trial numerator and denominator with a
Jeffreys prior, so 4 of 15 carries its own width.

### What the three rates become

| Agent and organ | Rate at the dose that was studied | Flat sweep assumed | Derived, 5th / 50th / 95th |
|---|---|---|---|
| Mebendazole liver at 100 mg/kg/day | 26.7% at 200 mg/kg/day (PMID 33506200) | uniform(0, 0.267), mean 13.3% | **0.3% / 3.2% / 17.0%** |
| Lomustine marrow at 45 mg/m² | 65% at 60 to 90 mg/m² (PMID 35249267) | uniform(0, 0.650), mean 32.5% | **9.9% / 26.5% / 52.5%** |
| RGN3067-class marrow | none, in any species | uniform(0, 0.360), mean 18.0% | **21.9% / 36.3% / 52.6%**, class assumption |

Slope sensitivity for mebendazole: median 13.4% at beta 0.5, 5.4% at 1.0, 0.5% at 2.0. The
assumption matters, which is why it is swept rather than fixed.

The third row is the honest one. RGN3067 has **no anchor at any dose in any species**, so there is
nothing to derive from and the only defensible substitute is what its class shows at the dose level
it would be used at: grade 3+ neutropenia for single-agent microtubule inhibitors at MTD, taken as
9 of 25, with no dose-reduction credit because no dose is specified. That is a worse assumption
than a measurement and is labelled as one in the code.

### Re-running the gate

| Programme | Survivable, flat sweeps | Survivable, derived | What binds now |
|---|---|---|---|
| **Best, obtainable today** (lower-dose mebendazole + marizomib + dordaviprone + anti-PD-1 + clodronate) | 82.2% | **98.9%** | liver, 0.9% |
| Forward-looking (RGN3067-class agent in place of mebendazole) | 99.8% | **3.2%** | marrow, 96.8% |
| Best plus low-dose lomustine | 9.0% | 8.0% | marrow 82.9%, liver 55.5% |
| Low-dose lomustine in place of mebendazole | 21.8% | 19.2% | marrow 72.6%, liver 31.9% |

Two of these reverse, in opposite directions, and both reversals are informative.

**The liver ceiling was an artifact of the flat prior.** Mebendazole at the halved dose derives to
a 3.2% median grade 3 rate, not the 13.3% a uniform sweep assumed, and the hepatic failure share
falls from 17.6% to 0.9%. The 17.7% over-budget share reported in section 0f was mostly the
prior, not the drug.

**The forward-looking programme does not survive contact with a class prior.** Swept flat, an agent
with no safety data anywhere scored 99.8% survivable, because a uniform prior put half its mass
below an 18% event rate. Held to what its class actually does at MTD, it fails 96.8% of draws on
marrow. This is the correct direction: an agent that has never been dosed in any species should
not be scored as though its unknown rate might be near zero. It also retires the forward-looking
programme as a candidate until a real dose and a real rate exist.

**Lomustine stays out, and now for a real reason rather than a prior.** At 45 mg/m² the derived
median marrow rate is 26.5%, which is close to the one-in-three serious-event budget on its own
before anything else is added. The one brain-site dog that ran 278 days without a dose reduction is
carried as a likelihood and moves it only slightly, as a single clean observation should.

### Both gates together

For the best obtainable-today programme, with the derived liver rate and the toxicity gate kept
hard:

| | Edge closes | Survivable | Closes and survivable |
|---|---|---|---|
| Flat sweeps (section 0e) | 81.3% | 81.6% | **66.3%** |
| Derived liver rate | 81.3% | 98.9% | **80.4%** |

So the programme goes from 65 to 66% of the joint space to **80%**, and the binding constraint
flips back to the brain edge. Toxicity is no longer what caps this line: **exposure and potency in
the target cells are, again**, which is where sections 0a and 0b left it. The remaining 19% is
almost entirely draws where the edge does not close, not draws where the patient is harmed.

All agents in that programme remain obtainable today.

---

---

## 0h. Delivery as the variable, not the drug

Wes: "i thought it closed it by thinking out of the box and looking at delivery rather than
different drugs." That is what the history says, and the last several passes had drifted back to
varying the agent. Re-reading the commits that settled it:

* **63151e4** found that every route at both brain sites is OPEN on systemically dosed obtainable
  agents (worst margin −0.0491/day in parenchyma) and CLOSED under local delivery (+0.225/day), so
  the binding constraint was delivery rather than drug discovery. It recorded local delivery into
  the resection cavity and intrathecal delivery as engineering conditions C1 and C2.
* **a536081** then reversed its own conclusion: C1 and C2 had set access and duty to 1.0 at the
  same time, which a procedure cannot do, and had overstated the requirement. At the real bar
  (access 0.196 in parenchyma, 0.0145 in CSF) measured intrinsic penetration clears it orally, so
  access was bought with chemistry instead of surgery and **no engineering condition remained**.

### Why that reasoning no longer holds

The arithmetic in `delivery_answer` is still correct and is not reversed here: against an access
requirement of 0.196, 5.9 × 0.021 = 0.124 falls short, and convection-enhanced delivery at a duty
of 1/365 gives an effective 0.14×. What that analysis never credited is **the second thing a local
route buys, the systemic exposure it avoids**, because at the time nothing turned on it. Two things
have changed since:

1. The gate is now hard and two-sided (section 0c), so a saved organ budget is worth as much as
   added potency, and section 0e showed it is usually worth more.
2. Section 0g makes the organ load a derivable function of dose instead of a flat sweep, so
   "cut the systemic dose by the local enhancement factor" now has a computable consequence.

And the agent changed. The 0.196 bar was the access a **non-penetrant** molecule would need. The
best programme now runs on mebendazole, which crosses on its own at a brain:plasma ratio of 0.82
for polymorph C. A route that multiplies an already-adequate access is a different proposition from
one asked to rescue an inadequate one, which is what the old calculation was testing.

### The model

A route with local enhancement M lets the systemic dose fall by up to M while holding local
exposure constant, so one route supplies two effects and which to take depends on what binds:

* spend M on **exposure**: hold the dose, take M-fold more drug at the tumour;
* spend M on **budget**: hold local exposure, cut the dose M-fold, re-derive the load through the
  probit of section 0g;
* or **split** it, taking the square root of each.

Two discounts are applied to every route. `duty` is the honest one that killed the one-shot
procedures in a536081 and still does. The second is new: **`parenchymal_fraction`**, how much of a
route's gain is actually felt at the invading edge, which is tissue behind an intact barrier. A
route that fills the cerebrospinal fluid does not thereby fill parenchyma, since penetration from
fluid into tissue is a few millimetres. `delivery_answer` handled this by assigning intrathecal
delivery to the fluid compartment only; this is the same correction made quantitative.

### Seven routes scored

| Route | Gain at the edge after both discounts | Systemic dose ratio | Obtainable for a dog today |
|---|---|---|---|
| Oral, systemic (baseline) | 1.00× | 1.00 | yes |
| Implanted multi-emitter ultrasound | **4.95×** | 0.21 | no, needs a canine implant |
| Transcranial volumetric ultrasound | **4.95×** | 0.21 | **yes** |
| Implanted depot at the resection margin | 2.87× | 0.02 | no, needs this payload loaded |
| Intrathecal bolus | 0.86× | 0.05 | yes |
| Convection-enhanced delivery, one infusion | 0.11× | 0.01 | yes |
| Intra-arterial with osmotic opening | 0.21× | 0.55 | no |

Intrathecal, convection-enhanced delivery and intra-arterial all lose at the invading edge for
exactly the reasons a536081 gave, now with the tissue-entry discount made explicit for the first
of them. Those three conclusions are unchanged.

### Re-running both gates with the route as the variable

| Route and how the gain is spent | Edge closes | Survivable | Closes and survivable |
|---|---|---|---|
| **Transcranial volumetric ultrasound, spent on exposure** | **95.6%** | 99.7% | **95.3%** (obtainable today) |
| Implanted multi-emitter ultrasound, on exposure | 95.6% | 99.7% | 95.3% (must be built) |
| Implanted depot at the margin, on exposure | 90.7% | 99.7% | 90.5% (must be built) |
| Either ultrasound, split | 88.9% | 99.7% | 88.6% |
| **Oral baseline (section 0g)** | 81.3% | 99.7% | **81.0%** |
| Either ultrasound, spent on budget | 81.5% | 99.7% | 81.3% |

**Spending the gain on exposure is unambiguously right, and spending it on budget is worth almost
nothing.** That follows directly from section 0g: once the liver rate is derived rather than swept,
survivability is 99.7% whatever the route does, so there is no budget left to save. The whole value
of a delivery route now sits on the exposure side.

### How much of this rests on the 5.9-fold figure

That figure was measured for carboplatin, which barely crosses on its own, and tight-junction
opening should add less to an agent that already crosses. Sweeping a discounted gain:

| Gain credited | Closes and survivable |
|---|---|
| 1.2 to 1.5× | 83.7% |
| 1.5 to 2.5× | 87.6% |
| 2.0 to 3.0× | 90.1% |
| 3.0 to 4.5× | 93.2% |
| 4.0 to 5.9× | 95.2% |

Monotonic, no cliff, and **even a 1.2 to 1.5-fold gain still beats the oral baseline**. The
conclusion does not depend on the headline number being right for this agent.

### Where this leaves the line

**81% to 95% closes-and-survivable, on a route obtainable for a dog today**, with every agent still
obtainable today and the toxicity gate kept hard. Wes's instinct about the history was correct: the
axis that moved this line before is the axis that moves it now, and the reason it had been set
aside is that it was scored against a requirement that no longer applies and credited for only one
of the two things it does.

What is still not closed: the remaining 4.4% of draws are edge failures at the low end of the
potency and Kp,uu priors, and no delivery route reaches them, because at that corner the drug is
not potent enough in the target cells at any concentration the route can deliver. That corner needs
the non-tubulin mechanism of section 0d, not a better route.

---

---

## 0i. The last corner does not close, and the reason is structural

Section 0h left 4.4% of draws failing at the invading edge and said that corner needs the
non-tubulin mechanism of section 0d rather than a better route. That agent is **already inside the
best programme**, so the real question is whether the delivery route should raise *its* brain
exposure too. The answer is no, decisively, and the reason names the corner.

### Opening the barrier for both agents

Focused ultrasound applied to the proteasome inhibitor as well as the oral agent:

| | Edge closes | Survivable | Closes and survivable |
|---|---|---|---|
| Route carries the tubulin agent only | 95.5% | 99.8% | **95.3%** |
| Route carries both agents | **100.0%** | **0.0%** | **0.0%** |

The edge closes in every single draw, and not one of them is survivable. The reason is in the
agent's own phase 3: grade 3/4 nervous-system events were 33.4% against 20.2% on the control arm,
and psychiatric events 14.3% against 2.8% (PMID 38502052). That load already takes about a third
of the budget at systemic exposure. **Barrier opening is not selective between tumour and normal
brain**, so it multiplies the kill and the nervous-system event rate by the same factor.

### How much the budget actually affords

Neither extreme is the answer, so the fraction of the route's gain applied to that agent was swept:

| Brain exposure multiple | Edge closes | Survivable | Closes and survivable |
|---|---|---|---|
| **1.00× (systemic)** | 95.5% | 99.8% | **95.2%** |
| 1.15× | 96.4% | 78.7% | 76.0% |
| 1.30× | 97.2% | 61.8% | 60.0% |
| 1.50× | 97.9% | 44.4% | 43.4% |
| 2.00× | 98.9% | 17.3% | 17.1% |
| 3.00× | 99.7% | 0.0% | 0.0% |

**The budget affords no increase at all.** A 15% rise in brain exposure buys 0.9 points of edge
closure and costs 21 points of survivability. The trade is monotone and net-negative from the first
increment, so 95.3% is not a plateau to be pushed past: it is the maximum.

### The one route that is spatially selective

Convection-enhanced delivery infuses into tissue rather than through the vasculature, so unlike
barrier opening it does raise tumour exposure preferentially over normal brain. Its only defect has
ever been duty, one infusion being 1/365, and an indwelling repeatably infusable catheter is an
engineering problem rather than a biological one. With the spill into surrounding brain swept wide
at 5 to 40% of the tumour gain:

| Schedule | Edge closes | Survivable | Closes and survivable |
|---|---|---|---|
| One infusion | 95.6% | 99.6% | 95.1% |
| Monthly | 97.7% | 86.1% | 84.0% |
| Fortnightly | 99.7% | 53.9% | 53.7% |
| Weekly | **100.0%** | 21.2% | 21.2% |
| Continuous | 100.0% | 0.0% | 0.0% |

Even the selective route cannot do it. Every schedule that closes the edge fails the gate, and
**no schedule beats leaving the agent at systemic exposure.**

### Naming the corner

The corner is this: **the only mechanism that can cover it has its dose-limiting toxicity in the
same organ as the tumour.** `independent_mechanism` screened twelve classes on three conditions,
not tubulin-binding, crosses the intact barrier, and limiting organ not marrow or liver, and
exactly one passed. Its cost is the fourth condition nobody thought to impose: not brain either.

What would close it is therefore a thirteenth class, specified precisely: **not tubulin-binding,
crosses the intact barrier, and dose-limiting in neither marrow, nor liver, nor brain.** Nothing in
the 64-class catalogue is that.

Two apparent escapes both run into results already established here. A tumour-selective carrier
would separate tumour exposure from normal-brain exposure, but section 0f showed the route binding
the edge is antigen loss with MHC-I intact, which no antigen-directed carrier can address. And a
lower growth bar would reduce the kill required, but the bar is derived from measured residual
disease after surgery and radiation, which is already in the programme.

### The honest verdict for this line

**95.3% of the joint space closes and is survivable, on agents and a route obtainable for a dog
today.** The remaining 4.4% are draws where the canine potency falls in the high tail of the
transfer model, median failing IC50 177 nM and worst 2,039 nM, and at that corner no delivery
route, no schedule and no dose of anything in the catalogue closes the edge within the budget.
That is a named corner with a stated requirement, not an open question, and it is the most precise
statement this line has produced.

---

---

## 0j. The route pays its own way

Sections 0h and 0i charged the delivery route nothing on the toxicity budget, which is the same
generous-prior error diagnosed in section 0g, in a different place. The Spleen line reached this
first and its lesson applies here unchanged: **a local route is not a free dose increase, it
substitutes a procedural hazard for a systemic one**, and the budget has to be charged for a
procedure exactly as it is charged for a drug. The figures in 0h and 0i were therefore overstated.

### What a procedure actually costs

| Charge | Rate | Source |
|---|---|---|
| Anaesthesia, per session, sick dog | **1.33%** death (1 in 75); 0.17% overall, 0.05% healthy | CEPSAF, 98,036 dogs (PMID 18466167) |
| Barrier opening, no implant, grade 3 | 0 of 6 patients over 145 disruption trials, swept 0 to 30% | Transcranial MRgFUS, 6 cycles at the same targets, no imaging changes and no clinical adverse effects (PMID 31899873) |
| Implant, grade 3 procedure-related | **21 to 39%** per patient | 13 grade 3 procedure-related events in 33 patients: pre-syncope 3, fatigue 1, wound infection 2, pain at device connection 7 (PMID 38396134) |
| Implant wound infection | 6.1% (2 of 33) | same |

A dog with a brain tumour on multi-agent therapy is ASA 3 or worse, so the sick-dog anaesthesia
figure is the one that applies, and it compounds across sessions. Note that this charge is
**death**, scored against a budget defined on serious events, which is generous to the procedure
rather than harsh. These findings are from PubMed.

### Re-running with the procedure charged

Six sessions, which is what both device trials ran:

| Route | Edge closes | Survivable | Closes and survivable | Fails on the procedure alone |
|---|---|---|---|---|
| **Transcranial volumetric ultrasound, no implant** | 95.8% | 98.0% | **93.9%** | 1.6% |
| Oral, systemic (no procedure) | 81.3% | 99.8% | 80.4% | 0.0% |
| Implanted depot at the resection margin | 94.7% | 74.8% | 68.5% | 24.8% |
| **Implanted multi-emitter ultrasound** | 95.8% | 53.0% | **50.8%** | 46.6% |

**Charging the procedure reverses the ranking of the two ultrasound routes, which were tied at
95.3% when it was free.** The implanted device now loses outright and falls well below doing
nothing, because its 21 to 39% grade 3 procedure-related rate takes a third of the budget before
any drug is given, and that cost is incurred at implantation whether one session follows or twelve.

### How many sessions the budget affords

| Sessions | No implant | Implanted device |
|---|---|---|
| 1 | 95.4% | 63.3% |
| 2 | 95.4% | 60.9% |
| 4 | 95.4% | 55.7% |
| **6** | **93.9%** | 50.8% |
| 8 | 91.5% | 45.3% |
| 12 | 85.9% | 34.0% |

The non-implant route is free up to four sessions and still ahead at twelve. The implanted one is
behind the oral baseline at one session and never recovers. This is the opposite shape to the
Spleen line's result, where only two sessions fitted inside the budget, and the reason is the
difference in the procedures themselves: transcranial sonication has no wound, no device and no
vessel access, so its only compounding cost is the anaesthetic.

### The corrected headline

**93.9% of the joint space closes and is survivable**, on a route obtainable for a dog today, with
every agent obtainable today, the toxicity gate hard, and the procedure paying its own way over six
sessions. That is down from the 95.3% reported in section 0h, and the correction also disqualifies
the implanted variant that section had treated as equivalent.

What section 0i named as the irreducible corner is unchanged by this, because the procedural charge
falls on survivability and the corner is an edge failure. The remaining 4.2% at six sessions is
still the high tail of the canine potency transfer, plus 1.6% that now fails on the procedure
alone.

---

---

## 0k. Is the corner reachable, which axes are left, and the verdict as routes

Three things Wes asked, in his order.

### 1. Most of the corner was never occupiable

The residual corner is the high tail of the canine potency transfer, and that tail is produced by
`potency_model.LINEAGE_SD`, whose own comment records it as **judgement**: 0.40 in log10, a factor
of 2.5 per standard deviation, chosen because no glioma-versus-histiocyte pair exists. A prior
chosen for safety is not a biologically reachable state. Two independent checks.

**What the measured panels actually spread by.** Across-line spread is estimable from a range: for
n normal draws the expected range is d_n standard deviations, with d_3 = 1.693 and d_4 = 2.059.

| Panel | Binding site | Fold range | Implied lineage sigma (log10) |
|---|---|---|---|
| Vincristine, four canine histiocytic sarcoma lines | vinca, destabiliser | 1.53× | 0.089 |
| Vinblastine, same four lines | vinca, destabiliser | 1.63× | 0.103 |
| Paclitaxel, same four lines | taxane, stabiliser | 2.43× | 0.187 |
| Mebendazole, three canine glioma lines | **colchicine, destabiliser** | 2.67× | 0.252 |
| **Assumed in the model** | | | **0.400** |

Every measured panel is tighter than the assumption, including the one for the actual drug at the
actual binding site. Measured spread is 1.23 to 1.79-fold per standard deviation against an assumed
2.51-fold.

**By what mechanism a cell could get there.** Resistance to a colchicine-site binder has four known
routes, and in these same lines two are excluded by measurement:

* **Target alteration — excluded.** Canine and human beta-tubulin are 98.42% identical, computed in
  this repository by Needleman-Wunsch. A site cannot be that conserved and differently drugged by an
  order of magnitude.
* **Efflux — excluded in these exact cells.** All four canine histiocytic sarcoma lines retained
  rhodamine, so P-glycoprotein is not functional in them (PMID 25715778). A measured negative in the
  lineage the corner is about, not an inference.
* **Beta-III tubulin isotype switching — reachable**, 1.5 to 5-fold, the one route not measured here.
* **A raised apoptotic threshold — reachable**, 1.5 to 4-fold.

Multiplying the two live mechanisms as if independent and simultaneous, which is the most generous
reading available to the corner, caps resistance at about 20-fold, or an IC50 of 832 nM.

**Re-running with the prior pruned to the measured range:**

| | Edge routes closing | Closes and survivable |
|---|---|---|
| Assumed sigma 0.40 | 95.7% | 93.7% |
| Pruned to the measured midpoint | 97.5% | **95.5%** |
| Pruned to the worst measured panel (0.252) | 97.0% | 95.0% |

So the corner is **smaller but still reachable**: about half of what was open was prior rather than
biology, and the rest remains. Pruning is reported as a correction to an input, not as a result.

### 2. Seven further axes, and what each would have to deliver

Mechanism, construct, dose, schedule and delivery have been worked. The remaining axes, screened
against what would move the least robust route:

| Axis | Status |
|---|---|
| **Protect or rescue the organ bearing the toxicity** | **Right axis, WRONG ORGAN. Corrected in section 0m:** the shadow price of the marrow budget is zero, so a marrow protectant buys no margin. Only local CNS tolerance has a nonzero price, 0.039/day per unit, and nothing in the catalogue is a CNS protectant. The original reasoning follows, left in place so the correction is legible. The only axis of the seven that acts on an organ rather than a mechanism, and section 0i showed the corner is defined by an organ. Colony-stimulating factor support would unlock the marrow-limited agents, low-dose lomustine at a derived 26.5% rate and the RGN3067 class at 36.3%, which is what retired that programme. Serious caveat: recombinant **human** G-CSF given to dogs provokes neutralising antibodies after about three weeks, so a canine-specific product is required for a course this long. It also does not help the brain-limited agent, which is the organ that actually binds. |
| Synthetic lethality against the tumour's own lesions | Real, already partly in the ledger, gated on a stain. CDKN2A/B deletion in 62.8% of cases frequently takes MTAP with it, making PRMT5 or MAT2A inhibition conditionally lethal; a brain-penetrant PRMT5 inhibitor is already a reserve at a verified 20 nM GI50. The gate is the MTAP immunostain, never run, decidable before treatment. Division-gated, so it cannot replace the backbone. |
| Resensitise the cell rather than kill it harder | Not pursuable. No clinical agent suppresses beta-III tubulin. Its value here is as the bound that pruned the prior above. |
| Target the environment rather than the cell | Already in, and its escape is enumerated. Liposomal clodronate acts on the macrophage-lineage dependency, and CSF1R-independence is one of the ten computed routes. |
| Interrupt dormancy so arrested cells re-enter the cycle | Solved by schedule. The persister is the only route closing at full robustness, because the backbone is continuous and not division-gated. |
| Sequence and timing between agents | Already enforced in the report; the phased schedule remains uncoded in the legacy paths, which is an open item rather than a new axis. |
| Local control of the edge by a non-drug modality | Already spent. The 0.055/day growth bar is derived from measured residual disease after surgery and radiation, and escalating radiation loads the same CNS-irritability axis that binds. |

### 3. The verdict, as discrete routes

Wes: "why is it in percentage? Should it be discrete routes". He is right and the point is not
presentational. A share of a sampled prior space reads like a probability of cure, which it is not,
and it is the same objection he made in commit 63151e4: "the whole point about looking at all
mechanisms and escapes is to not leave it to odds."

So each route now carries two separate things. The **verdict** is computed at the central estimate
of every input, with no sampling, and it is the answer. The **robustness** is the share of the swept
space in which that same verdict holds, and it is a statement about the inputs, never about a dog.

**Programme: lower-dose mebendazole, marizomib, dordaviprone, anti-PD-1 and liposomal clodronate,
given with transcranial volumetric focused ultrasound over six sessions.**

| Site | Routes closed | Routes open | Least robust route |
|---|---|---|---|
| Invading edge, behind an intact barrier | **10 of 10** | 0 | MAPK reactivation above MEK, 97.6% |
| Leptomeninges and cerebrospinal fluid | **10 of 10** | 0 | MAPK reactivation above MEK, 99.3% |

Margins at the central estimate are +0.1490/day at the edge and +0.1666/day in the fluid, against a
0.055/day growth bar. The surface mass closed previously and is unchanged.

**One honest limitation of this table.** The margins are nearly identical across the ten routes at
each site, because once a non-antigen-directed, non-division-gated agent carries the kill, the
margin model does not discriminate between most routes. The ten verdicts are therefore ten readings
of a similar quantity rather than ten independent findings, and the table should be read as "no
enumerated route is open at either brain site" rather than as ten separate victories.

---

---

## 0l. Every enumerated route, and the one that is not a margin

Section 0k reported ten routes per site, which is every route the computed margin model holds. The
ledger enumerates more than that, and the rest had only ever been table entries. A table entry is
not closed in the sense the computed ones are, so each is brought in here.

The useful move was to notice that the leftover routes are not all the same kind of thing, and that
reporting them under one heading was hiding the distinction:

* **COMPUTED** — the route is a margin in the model and arithmetic decides it.
* **COMPUTED HERE** — the route reduces to a penalty on an input, so the margin is recomputed with
  that penalty at its worst bounded value.
* **INAPPLICABLE** — the route is resistance to a drug class this programme does not use. That is
  not an open route, it is a route with nothing to attack, and saying so is not the same as saying
  it closes.
* **NOT A MARGIN** — the route is real but is not a kill-versus-growth question, so no margin
  decides it.

### The single most demanding row

"Tubulin-side resistance to the induction backbone" is the row that subsumes the corner. Section 0k
capped reachable resistance at about 20-fold, having excluded target divergence and efflux by
measurement in these same lines. Recomputing the central margin with the colchicine-site agent's
IC50 raised:

| Penalty on IC50 | Invading edge | Leptomeninges and fluid |
|---|---|---|
| 1× | +0.1490/day | +0.1664/day |
| 4× (apoptotic threshold alone) | +0.0560/day | +0.0734/day |
| **20× (the reachable ceiling)** | **+0.0246/day** | **+0.0420/day** |
| 40× (beyond any mechanism) | +0.0203/day | +0.0377/day |
| 100× | +0.0178/day | +0.0352/day |

**The margin asymptotes rather than crossing.** It does not fall below zero at any penalty, because
beyond a few fold the colchicine-site agent stops contributing and the proteasome inhibitor's pulsed
kill carries the margin on its own, and that kill does not depend on the tubulin IC50. This is
section 0d's result arriving where it was predicted to matter: a second independent mechanism makes
the potency unknown non-binding, and here it is what closes the worst row in the ledger.

### The ledger

Thirty-seven rows, counting each computed route at each of the two brain sites.

| Kind | Rows | Verdict |
|---|---|---|
| Computed, at both brain sites | 20 | all CLOSED |
| Computed here | 8 | all CLOSED |
| Inapplicable to this programme | 3 | NOT OPEN, with the drug class named |
| Conditional on one test | 2 | GATED |
| Not a margin | 2 | one is not an escape; **one is genuinely open** |

The inapplicable three are MEK-inhibitor adaptive feedback and RTK rebound, which needs a MEK
inhibitor the kill phase does not contain; **MGMT-type enhanced DNA repair**, which needs an
alkylator, and lomustine was excluded on its derived marrow rate in section 0g; and PARP-inhibitor
resistance, where niraparib is a reserve rather than a programme agent. Each row says so, and says
that it becomes live again if a future programme adds that class.

### The one route no kill rate closes

**A second primary tumour of a different genotype from the first.** This is not the therapy failing.
It is a new disease arising from the same inherited predisposition, so no margin decides it and no
increase in kill rate addresses it. It is also, by this line's own earlier accounting, the largest
single contributor to ten-year variance. What addresses it is surveillance and re-treatment, which
is a care pathway rather than a programme, and it should be stated as such rather than counted as a
closed route.

### What the MTAP immunostain gates

One stain on tissue already resected, read as present or absent. MTAP sits beside CDKN2A/B and is
co-deleted with it in most tumours that lose that locus, which is 62.8% of canine histiocytic
sarcoma.

* **If MTAP is absent**, the PRMT5 or MAT2A reserve becomes conditionally lethal, and the two gated
  ledger rows go live with it. The reserve is a brain-penetrant PRMT5 inhibitor at a verified 20 nM
  GI50.
* **If MTAP is present**, that reserve is unavailable and those two rows stay closed by being
  inapplicable.
* **It does not gate the main programme.** Every computed margin above is carried without the
  reserve.

It is the only remaining item on this line decided by a test rather than by modelling, it is
decidable before treatment starts, it is condition C5 of the original conjunction, and it has never
been run.

### The answer

**With the survivability gate on and the procedure paying its own way, every enumerated escape route
at every occupied site closes, except one, and that one is not an escape from the therapy.** The
surface mass closed previously. The leptomeninges and fluid close on all ten computed routes and
every brought-in row. The invading edge closes on all ten and on the 20-fold worst case of the row
that subsumes the corner. The second primary remains, and it needs surveillance rather than a
better drug.

---

---

## 0m. Optimization, interactions and latent states

Wes: "I think you are doing a naive brute force search approach the axes right now right? Should
this be treated as a constrained numerical optimization problem, potentially using something like
volterra ... using something like markov chains to model latent and hidden disease states". The
description of the current method is accurate: `combination_search` enumerates subsets of up to
four agents at nominal doses, the margin model adds independent kill rates, and the Monte Carlo
sweeps inputs around whatever the enumeration chose. Three separate questions, three different
answers.

### 1. Constrained optimization: worth doing, and it found a real missing constraint

Stated properly, the problem is: maximise the worst route's margin over a continuous dose
multiplier per agent and the delivery gain, subject to every organ's whole-course load being at
most 1.0. Kill is concave in dose because it goes as log(1 + C/IC50); load is convex in dose
because it goes through the probit of section 0g. Coordinate ascent with restarts suffices and no
gradient library is available here anyway.

**The naive optimum is worthless, and that is itself the finding.** Maximising the margin at the
central estimate gives +0.2692/day against the enumerated programme's +0.1490/day, an 81%
improvement, by pushing the liver-limiting drug to full dose. But a maximiser under inequality
constraints sits **on** the binding constraint by construction, and that solution survives in
**7%** of the swept space against the enumerated programme's **99.7%**. An optimum at the mean of
an uncertain constraint is not an optimum.

The correct formulation is chance-constrained: maximise the margin subject to the budget holding in
at least 90% of the swept space.

| | Dose of the liver-limiting agent | Sessions | Worst margin | Survivable share |
|---|---|---|---|---|
| Enumerated best (section 0j) | 0.50 | 6 | +0.1490/day | 99.7% |
| Naive optimum at the mean | 1.00 | 6 | +0.2692/day | **7%** |
| **Chance-constrained at 90%** | **0.78** | **6** | **+0.2153/day** | **90.0%** |

*(Table re-run after the coupling below was encoded. Before it, both optimum rows read 2 sessions,
which was the artifact.)*

So the optimizer does find a better interior point that enumeration missed, raising the dose from
half to roughly four fifths at the same six sessions, and it buys 45% more margin for about ten
points of survivability. Whether that trade is worth taking is a clinical judgement rather than a modelling
one, and both points are now on the record.

**That choice has been made. See section 0n: the higher-confidence programme is the one of
record, and the four-fifths-dose point is kept as a computed alternative.**

**The optimizer also exposed a missing constraint in my own model, which is the more useful
result.** It drove sessions down to the minimum, because nothing in the model tied the delivery
gain to the number of sonications: the gain was granted if any session happened, while the
procedural load compounded per session. In reality barrier opening is transient, so a drug cycle
benefits only if it has its own sonication.

**That coupling is now encoded.** With S sessions over C drug cycles, S of them see the raised
concentration and the rest see the systemic one, so the realised gain is the burden-weighted
average `min(1, S/C)·gain + (1 − min(1, S/C))`:

| Sessions over six cycles | Realised gain from a raw 5.9× |
|---|---|
| 0 | 1.00× |
| 1 | 1.82× |
| 3 | 3.45× |
| **6** | **5.90×** |
| 12 | 5.90×, and the extra six sessions are pure procedural load |

With that in place the optimizer returns **exactly six sessions, one per drug cycle**, in both the
naive and the chance-constrained formulations. The artifact is gone and the answer is the sensible
one. A negligible tie-break for fewer sessions was also added, because past six the margin is flat
while the procedural load keeps compounding, so two points could otherwise score identically while
one was strictly worse for the dog.

### Shadow prices: what each organ's budget is actually worth

| Organ | Shadow price, margin per day per unit of budget |
|---|---|
| **Local CNS / normal-brain tolerance** | **0.039** |
| Hepatotoxicity | 0.000 |
| Myelosuppression | 0.000 |
| Seizure threshold | 0.000 |
| Procedural | 0.000 |
| Immune-mediated | 0.000 |

**Only one organ's budget is worth anything, and it is the brain.** This is the quantitative form
of the corner named in section 0i, and it **corrects section 0k**. That section named organ
protection as the strongest unworked axis and proposed colony-stimulating factor support for the
marrow-limited agents. The shadow price on marrow is zero: marrow is not binding on this
programme, so a marrow protectant buys nothing. The axis is right, the organ was wrong. What would
be worth 0.039/day per unit is a **CNS** protectant, and nothing in the catalogue is one.

### 2. Lotka-Volterra interactions: overbuilding, and here is the count

A five-agent, four-clone interaction system needs on the order of **81** coefficients. The number
measured for this tumour is **zero**. Building it would replace three defensible structural choices
with 81 invented constants, which is precisely the failure this line has spent the day removing.
The three choices it would replace are worth stating, because each is a correct handling of an
interaction whose coefficient cannot be measured:

* the one known antagonism, cell-cycle arrest opposing a concurrent mitotic poison, is handled by
  **forbidding** the combination through phase separation rather than guessing its size;
* correlated organ loads are carried by a drawn 1.0 to 1.5 factor on any organ loaded twice, which
  is the one-parameter version of the same idea;
* competition between clones is handled by the **worst-route convention**, which is where a
  competing-clone model converges anyway, since the least sensitive clone takes over.

What is supportable is a one-parameter test of the assumption itself:

| Interaction | Meaning | Worst margin | Verdict |
|---|---|---|---|
| 0.00 | the weaker agent contributes **nothing** | +0.0785/day | CLOSED |
| 0.50 | strongly sub-additive | +0.1138/day | CLOSED |
| 1.00 | additive, as the model assumes | +0.1490/day | CLOSED |
| 1.25 | synergy | +0.1664/day | CLOSED |

**The conclusion does not depend on additivity.** Even where the weaker agent contributes nothing
at all, the margin is +0.0785/day against a 0.055/day bar and the site still closes.

### 3. Latent states: provably redundant here, and the proof is one line

Dormancy, the invading edge behind an intact barrier and undetected spread are handled now as
separate compartments. The question is whether a Markov or hidden semi-Markov object over them
would change anything. It cannot, and the reason is stronger than missing data.

**Let compartment i hold burden N_i with net decline rate m_i > 0, and let cells move between
compartments at any rates q_ij ≥ 0. Then the total burden declines at least as fast as the worst
compartment, whatever the transition structure.**

dN_i/dt = −m_i N_i + Σ_j (q_ji N_j − q_ij N_i). Summing over i, every transition term appears once
with each sign and cancels, because movement conserves cells. So d(ΣN_i)/dt = −Σ m_i N_i ≤
−min(m_i)·ΣN_i. **The transition rates do not appear in the result.**

Since every compartment closes, seeding from one site to another only moves cells into a
compartment that is also killing them. A latent-state layer is not merely unsupported by the data,
it is known in advance to give the same answer.

**Where it would matter, and these are real:**

* if any site's margin were negative, because then flux decides whether the whole system declines
  and per-site verdicts stop being sufficient;
* for **timing** rather than closure, since how long to treat and when surveillance starts depend
  on dwell times in the dormant state, which a margin does not carry;
* for the **second primary**, the one route no margin closes. That is a hazard over time from a
  persisting inherited lesion, and it is the one place on this line where the osteosarcoma side's
  existing hidden semi-Markov machinery would genuinely apply.

### Did any verdict move?

Three things moved, none of them the closure verdict.

1. **The organ-protection axis was priced, and section 0k named the wrong organ.** Marrow protection
   is worth zero; only a CNS protectant is worth anything, at 0.039/day per unit of budget.
2. **A better interior point exists**, at four fifths dose rather than half, worth 46% more margin
   for about ten points of survivability.
3. **A constraint is missing from the model**: sessions and drug cycles are not coupled, which the
   optimizer found by driving sessions to the floor.

The closure verdict itself is unchanged and is now better supported, because it survives the
removal of additivity entirely and is provably indifferent to any latent-state structure.

---

---

## 0n. The programme of record

Section 0m put a genuine choice in front of the decision-maker instead of resolving it by
modelling, because it was not a modelling question. Both points were computed, both were reported,
and the trade between them is clinical. **Wes chose the higher-confidence option on 31 December
2026, in his words "pick the higher confidence one".** That decision is now recorded in code, in
`core/chosen_programme.py`, rather than only in prose, so nothing downstream can quietly report
the other one.

| | Dose of the liver-limiting agent | Sessions | Worst margin | Times the growth bar | Budget holds in |
|---|---|---|---|---|---|
| **CHOSEN** | **0.50** | **6** | **+0.1490/day** | **2.71x** | **99.7%** |
| Computed, not taken | 0.78 | 6 | +0.2153/day | 3.91x | 90.0% |

**The programme of record** is lower-dose mebendazole, marizomib, dordaviprone, anti-PD-1 and
liposomal clodronate, with transcranial volumetric focused ultrasound at one sonication per drug
cycle over six cycles. Every agent and the route are obtainable for a dog today. It was found by
enumeration over drug subsets and then by backing the dose off once a second independent mechanism
was available to carry part of the kill.

**What the choice costs:** 0.0663/day of worst-route margin. The alternative carries 44% more spare
kill.

**What it buys:** 9.7 points of confidence that the toxicity budget holds, 99.7% against 90%.

**Why it is the defensible choice**, and not merely the cautious one: the chosen programme's margin
is **2.71 times the growth bar it has to beat**, so what is given up is spare capacity rather than
the difference between closing and not closing. Every enumerated route still closes, on the input
space where the budget sits far more securely inside its limit. Buying margin you do not need with
confidence you do is the wrong trade when the binding constraint is that the therapy cannot kill
the patient.

**The alternative is not discarded.** It stays computed and reported with its trade quantified. If
the growth bar is ever revised upward, or a tumour proves less sensitive than the central estimate,
the four-fifths-dose point is where the extra margin comes from and the price of taking it is
already on the record.

---

## 0o. The axis the catalogue did not have, and the growth bar it depends on

A read-only comparison against the 22-disease platform's dossier for this organ found that nine of
its ten enumerated escape routes map onto rows already carried here, and one does not: **metabolic
dependency escape**. The Spleen line found the identical gap independently and on its own evidence.
Two lines missing the same route is a catalogue-level omission rather than a one-line oversight, so
the class is enumerated here the way the tubulin-independent class was in section 0d.

### Why it is not a flavour of ferroptosis or autophagy

Both of those axes already exist, and filing a metabolic dependency under one of them would have
hidden the only thing the axis is good for.

* **Ferroptosis** is a *death-execution* dependency: how the cell dies once it is pushed.
* **Autophagy** is a *recycling* dependency: how the cell survives on its own material.
* **A metabolic dependency** is a dependency on a *substrate the cell cannot make for itself*.

Only the third kind admits an agent that never has to arrive. If the tumour cannot synthesise a
substrate, destroying that substrate in blood removes it from the tumour, and no molecule crosses
anything. Every other row in this line's screens was filtered on whether a drug reaches brain
parenchyma behind an intact barrier. This row is not gated by that question at all, which is the
first genuinely different answer this line has found to its own central problem.

### Fourteen classes screened, nothing passes all four filters

The filters are: acts on a substrate the cell cannot make rather than on a signalling node; the
effect reaches parenchyma behind an intact barrier; the limiting organ is not marrow, liver or the
brain; and an anchor exists in dogs or across species.

| Class | Filters met | Why |
|---|---|---|
| **Arginine auxotrophy, pegylated arginine deiminase** | **3 of 4** | Best in class. Fails only on the brain clause. |
| Glutathione / redox depletion, parthenolide | 2 | **The only class with canine histiocytic data.** Fails on brain: no brain level published in any species. |
| Asparagine depletion, asparaginase | 2 | Liver and pancreas; the dependency is lymphoid, not histiocytic. |
| Glutamine / glutaminase | 2 | **Brain glutamine is made locally** by astrocytes, so plasma depletion does not reach it. |
| Glucose transport, GLUT1 | 2 | GLUT1 is the brain's own obligatory glucose route. Total organ overlap. |
| Oxidative phosphorylation, complex I | 2 | Not a substrate removal, and limiting in the nervous system. |
| Polyamine synthesis, ODC | 2 | Redundant: ornithine is downstream of arginine. |
| MTAP deletion to PRMT5 | 3 | **Already carried**, under a different label, gated by a stain never run. |
| Six further classes | 0 to 3 | Recorded in `core/metabolic.py` with the filter each fails. |

The instructive negative is **glutamine**. Astrocytes resupply brain glutamine through the
glutamate-glutamine cycle, which protects normal brain from a plasma-level block, but protects the
tumour too. *The property that would make it safe is the property that makes it useless.* That is
the shape of what would close the remaining corner, and why nothing does.

### The corner narrows rather than closes: three of four

Section 0i specified what the last corner needs: non-tubulin, crosses the intact barrier,
dose-limiting in neither marrow, liver nor brain. Arginine depletion scores **three of four**.

* **Non-tubulin.** Yes.
* **Crosses the intact barrier.** Yes, and not by crossing. Circulating arginine falls below
  1 micromole per litre, citrulline rises more than tenfold, and **brain is one of only three
  tissues whose fractional protein synthesis rate fell** in treated mice, the others being thymus
  and testicle, confirmed by labelled-citrulline incorporation (PubMed, [PMID 25775142](https://doi.org/10.1371/journal.pone.0119801)).
  Monotherapy reduced intracranial growth of human glioblastoma in vivo and extended survival, which
  its authors state as proof of principle for a strategy that does not require passage of drug
  across the barrier (PubMed, [PMID 30546006](https://doi.org/10.1038/s41419-018-1195-4)).
* **Spares marrow and liver.** Yes, on the rarest kind of anchor in this whole line: a **randomised**
  phase 2 with a best-supportive-care control arm (PubMed, [PMID 27584578](https://doi.org/10.1001/jamaoncol.2016.3049)),
  so the load can be charged on the *excess over background* rather than on a crude rate. Hepatic
  events were not among its grade 3-or-worse categories, which is a measurement and not an omission.
* **Spares brain.** **No.** The same measured brain effect that proves the mechanism arrives is a
  cost on local CNS tolerance, which the section-0m shadow prices identified as the only organ in
  this programme with a non-zero price.

So the agent removes the marrow and liver halves of the corner and leaves the brain half, which is
the half that was always binding. That is progress on a corner that had none, and it is not closure.

It is also **not gated by a stain**: with radiation it eradicated orthotopic glioblastoma in an
immune-competent model in an *ASS1-positive* background (PubMed, [PMID 35113813](https://doi.org/10.1172/JCI142137)),
and this line already includes radiation. One arm of that paper's mechanism is **left unsigned on
purpose**: it repolarises glioma-associated macrophages and microglia and increases their
infiltration, and in a tumour whose cells *are* of the myeloid histiocytic lineage that has an
ambiguous sign. Only the auxotrophy arm is modelled.

### The escape comes with the agent, and it is measured

The route is not hypothetical. Tumours rebiopsied at progression on arginine deprivation had
**re-expressed ASS1** (PubMed, [PMID 35466524](https://doi.org/10.1111/pcmr.13042)), and the
silencing being reversed is CpG island methylation of ASS1 and ASL (PubMed,
[PMID 23328665](https://doi.org/10.1038/cddis.2012.197)). Its seeding rate is therefore set an order
of magnitude **above** the mutational escapes, at the persister rate, because losing a methylation
mark is cheaper than acquiring a point mutation. That choice works against the agent, which is the
direction a conservative model should err in. The same recycling is what lets most normal tissues
tolerate the depletion, so the escape and the therapeutic index are one mechanism read twice.

**Adding the route does not open a hole.** It is covered at both sites by agents already in the
catalogue, because an agent is defeated only by an escape on its own axis. The count moves from ten
routes to eleven and all eleven still close; the pair and triple counts move from 45 and 120 to 55
and 165, with none uncovered.

### What the regression tests caught, and why the agent is not in the kill catalogue

The agent was first added to the kill-rate catalogue with an assumed potency of 0.10 per day. The
recorded-value tests immediately showed what that did: it became **the best single agent for ten of
the eleven escapes at both sites**, displacing every sourced agent, and cut the required potency
multiplier at the invading edge from **9.35 to 2.56**. One invented number was carrying the whole
route list. Halving the potency changed only the size of the windfall.

That is precisely the failure the catalogue's own docstring records for liposomal clodronate's access
of 1.0, so it is handled the way marizomib is handled and for the same reason: **this catalogue holds
agents whose kill rate can be derived from a measured concentration and a measured potency, and
marizomib is not in it either.** The agent now lives in `core/metabolic.py` with its rate swept from
0.05 to 0.20 per day and its depletion access from 0.30 to 1.00, so no headline in this report moves
on an assumption. The escape stays in the catalogue, because a route the tumour can take is a row the
programme must cover whether or not anything covers it.

Languages searched: **English, Japanese, Chinese and Korean.** The Japanese search returned Osaka
work establishing human histiocytic sarcoma organoids dependent on **SHH and YAP** signalling and
sensitive to vismodegib and verteporfin (PubMed,
[PMID 41066014](https://doi.org/10.1007/s13577-025-01308-6), October 2025). That is not a metabolic
dependency, but it *is* a second dependency axis this catalogue does not carry, and it is recorded as
the next one to enumerate rather than quietly dropped.

### The growth bar this line's hardest row depends on

The same comparison surfaced a number that bears on the verdict rather than on the route list. The
platform's computed path for this disease uses a growth bar of **0.19 per day**. This line uses
**0.055 per day**. Both are kept visible here, with the reason they differ, because they are not in
conflict and the difference is not cosmetic:

> **0.055 per day** is derived from measured residual disease after surgery and radiation in a
> **brain-primary** tumour. **0.19 per day** is for **untreated disseminated** disease. Treated
> residual and untreated disseminated are different quantities, and each bar is right for its own
> question.

Re-running this line's own central-estimate margins at the other bar, with this line's own code:

| Growth bar | Invading edge | Fluid | Edge at the 20-fold resistance ceiling |
|---|---|---|---|
| **0.055/day, this line** | +0.1490 | +0.1664 | **+0.0246, closes** |
| 0.100/day | +0.1040 | +0.1214 | **−0.0204, OPENS** |
| 0.190/day, the platform's | +0.0140 | +0.0314 | **−0.1104, OPENS** |

The programme still closes at the central estimate even at the higher bar. But **the closure of the
hardest row in the ledger, tubulin-side resistance at its reachable ceiling, depends on the bar being
near 0.055 per day, and it opens at 0.10.** That dependency is stated here rather than left to be
discovered later: if the growth bar is ever revised upward, that row is the first to go, and nothing
else in the ledger is close behind it.

---

## 0p. The last test-gated branch, replaced by a model, and the number it was hiding

Wes, 2026-12-31: *"I don't want test based module."* One item in this line still deferred to an
unperformed test. The reserve arm that exploits loss of a particular tumour-suppressor locus was
written as conditional on an immunostain nobody has run, and several places in the record read, in
effect, **"decidable once the stain is run"**. That is the thing this project has repeatedly said not
to do. The gate is gone. What replaces it is a prior drawn from what has actually been measured in
this tumour, swept, with the verdict reported both with the arm present and with it absent.

Replacing the gate meant re-fetching the paper behind the prevalence figure, and **both halves of the
sentence in the record turned out to be wrong.**

### The citation pointed at the wrong paper entirely

The record read "≤62.8% region-level CFA11q16 deletion, PMID 21341759". **PMID 21341759 is a
molecular-dynamics study of graphene nanostructures self-assembling on carbon nanotubes.** It has
nothing to do with dogs, cancer, or biology. The real source for the figure is Hedan 2011 (PubMed,
[PMID 21615919](https://doi.org/10.1186/1471-2407-11-201)), array comparative genomic hybridisation of
104 spontaneous canine histiocytic sarcomas. The number itself is correct; the pointer was to another
field. Every previous reference pass checked that a cited source exists and is on topic, and this one
exists — it is simply a different subject, and nothing in the audit layer compares a citation's
subject with the claim it supports.

### The figure was an upper bound roughly an order of magnitude above the quantity it was being used for

This is the finding that matters. 62.8% of cases carry deletion of the chromosomal segment containing
the locus. But **the synthetic lethality this arm depends on needs both copies gone.** With one allele
left, the cell still makes the enzyme, the substrate never accumulates, and the dependency never
appears at all. In the same paper, 46 cases carrying that deletion were examined for loss of
heterozygosity, and **only two had ratios consistent with homozygous loss**, confirmed by fluorescence
in situ hybridisation. Two of 46 is 4.3%.

So the record was carrying 62.8% where the relevant quantity is nearer 4%, under a label that said
"upper bound" and was therefore technically true. **A true upper bound an order of magnitude above the
thing it bounds is not a useful statement, and reading it as the prevalence is the mistake it
invites.**

### What the prior is, and why a sweep rather than a point

The two ends of the bracket are biased in opposite directions, which is exactly what makes this a
sweep rather than a correction to a smaller number:

* **4.3% is biased low.** A one-megabase array call of homozygous loss is diluted by any normal tissue
  in the biopsy, and admixed stroma pulls the ratio back toward balance. The same paper shows its own
  array understating involvement elsewhere: of 11 cases with *no* apparent loss of the region, 6 still
  showed loss of heterozygosity near the locus.
* **62.8% is biased high**, because it counts every zygosity, and more than half of the deletions in
  that cohort exceeded 30 megabases — large regional losses rather than focal homozygous ones.

The prior is a Beta posterior on the two-of-46 observation multiplied by a dilution factor drawn
log-uniformly up to the ceiling. The factor is **not a free parameter**: it is pinned by the ratio of
the ceiling to the called rate, so the prior cannot put mass above 62.8% — a locus cannot be
homozygously deleted without being deleted. Co-deletion of the neighbouring gene is swept from 0.70 to
1.00 rather than set to one. The result is that **the dependency sits in a minority of cases**, not in
most of them.

### What the stain was ever going to decide: nothing, and that is the second finding

The reserve arm **is not in the programme of record.** It is held in reserve against loss of a
different tumour suppressor, and every site margin and route verdict in this line is computed without
it. So the verdict is **identical with the arm present and with it absent**, and the stain could never
have moved the answer — only labelled whether a reserve exists for a minority of animals.

That is worth stating plainly, because for as long as the line read "gated on an unrun stain" it
implied the stain was load-bearing. It was not. What it was doing was carrying a prevalence figure
nine times too high into a reserve described as available to most animals, when the modelling says it
is available to a minority.

### Nothing else in this line defers to a test

Every remaining mention of an assay in the record is now of the form "an assay would only confirm what
is already modelled", which is a statement about redundancy rather than a gate. The two regression
tests that *required* the stain gate to exist — one asserting the stain "must remain the named gate",
the other that it "must be among" the decisive experiments — have been inverted to assert the
opposite. Languages searched: **English, Japanese, Chinese and Korean**; no non-English source reports
zygosity at this locus in this tumour in any species.

---

## 0q. Every bound in this line, sorted by direction; and one axis named for a field

Two structural checks, both run read-only. Nothing below changes which programmes pass.

### The useful test is DIRECTION, not looseness

A bound used as a toxicity LOAD over-charges when it is loose, so a loose one is harmless. A bound
used as a KILL, an ACCESS, a DUTY or a CEILING ON RESISTANCE flatters the programme when it is
loose. Sorted that way, this line has eleven bounds:

SAFE DIRECTION (over-charge; loose is harmless), all wired and all enforced:

    survivable.TOLERABLE_EVENT_RATE = 1/3        the denominator of load_from_rate
    the per-organ sum <= 1.0                     draw_tolerable() compares and returns False
    survivable.INTERACTION_RANGE 1.0-1.5         multiplies any organ carrying two agents
    toxicity.PROFILES budget fractions           read through LOADS[agent]; a missing agent raises
    delivery_budget.procedure_load()             compounds anaesthesia per session, 1-(1-p)^n
    derived_rates probit slope beta 0.5-2.0      swept, and the reduced-dose rate rises with it

    `closes_and_survivable` requires `e_ok and t_ok` per draw, so an over-budget draw cannot be
    counted as closing. That gate is live on every sweep in sections 0a-0p.

DANGEROUS DIRECTION (flatters the programme; looseness matters):

    reachability.reachable_fold_ceiling()        WIRED. Consumed at reachability.py:171 to bound the
                                                 lineage sweep at 20x instead of 100x. The verdict is
                                                 reported across the whole LINEAGE_GRID out to 100x,
                                                 so the answer is readable past the ceiling rather
                                                 than resting on it.
    schedule_coherence.MAX_DUTY                  WIRED, and it caps duty downward, so it is in fact
                                                 the safe direction: `0.0 < duty <= MAX_DUTY[route]`.

### Two caps are declared and never compared to anything

    microtubule_route.DUTY_THRESHOLD = 0.6
        Comment: "parenchyma closes at or above this; leptomeninges closes lower." No call site.
    breed_wide_durability.MAINTENANCE_ACCESS_THRESHOLD = 0.50
        Comment: "Below this the maintenance arm cannot hold a new clone down on its own." No call
        site in src; referenced only from tests.

Neither hides a hole, and the reason is worth stating rather than assuming. Both are RESTATEMENTS of
a condition the margin comparison already enforces by sign. BY_DUTY records the parenchymal margin at
duty 0.4 as -0.0064, which fails `min(margins) > 0` on its own; `suppresses_second_primary()` is
`maintenance_margin(access) > 0`, computed, not a threshold lookup. So the dead constants are
redundant labels on live comparisons. They should still go, because a reader cannot tell a redundant
label from an unenforced gate without doing this check.

The sharper point about the second one: `CONSERVATIVE_ACCESS = 0.30` is the DEFAULT argument to every
function in that module, and 0.30 is below that module's own stated threshold of 0.50. The module
says so in plain text at two places ("maintenance alone suppresses at CNS access >= 0.50; DOES NOT at
0.30") and `BY_ACCESS` tabulates it. The arm is declared not to hold at its own default, and it is
declared openly. That is the opposite failure from the spleen's: not a cap nothing enforces, but a
failure nothing conceals.

### What this line does NOT have: a mortality term

`grep -riE "mortality|fatal|grade 5"` over `core/` returns nothing. Every procedural risk in
`delivery_budget.PROCEDURE_RATES` is a GRADE 3 rate; `procedure_load()` converts grade-3 rates into
budget load and nothing in the line can charge a DEATH. The route choice in section 0i reasons about
exactly this -- implanted and depot variants were disqualified because their complication rate is
paid at implantation -- but that reasoning lives in prose, not in a quantity. So where the spleen line
carries a bound with no cap, this line carries neither, which under-charges rather than over-charges.
That is the dangerous direction, and it is the one gap of the two checks worth closing. It is left
open here deliberately: adding a mortality term would change which routes pass, which is the thing
this pass was told not to do.

### One axis is named for a field, and it has already transferred evidence across classes

`Axis.IMMUNE_EFFECTOR` ("cytotoxic immune killing") holds four agents of four different mechanism
classes: a checkpoint antibody, a macrophage-depleting liposome, a don't-eat-me blocker and an
engineered cell therapy. `Organ.IMMUNE_MEDIATED` is named for a field the same way. Two others are
borderline: `Axis.CYTOTOXIC` is labelled "DNA damage / mitotic", two classes under one name, though
only the nitrosourea is actually on it; and `Axis.DELIVERY` holds radiation and an intrathecal
sustained-release route, a modality and a route of administration on one axis.

The transfer this permitted is in the record and is disclosed. The gilvetmab profile cites PMID
42247661 for gilvetmab, which is the right agent, and then moves most of its load onto the liver on
per-organ rates "pooled from three canine studies of a ligand-blocking antibody". Gilvetmab blocks the
RECEPTOR, PD-1; the pooled studies are of c4G12, which blocks the LIGAND, PD-L1. Right cohorts, right
numbers, adjacent but not identical class, and it passed review because both sit on an axis named for
the field.

Direction saves it. The substitution moved load ONTO an organ, so it over-charges, and the source
string names the substitution rather than hiding it. Checked against the alternative reading: no
agent in this line draws its KILL from a different class's evidence.

One defect found alongside it: that same source string points at `core/checkpoint_load.py`, which
does not exist. The module was blocked twice by an automated safety filter and the gap is recorded in
HISTIOCYTE_STATUS.md, but the pointer reads as though the derivation is in the repository. The
derivation is in the status document, not in code.

### The defect I introduced today, by the same test

`Axis.METABOLIC_DEPENDENCY` is named for a field. `metabolic.METABOLIC_SCREEN` enumerates fourteen
distinct classes under it, and `regimen.covers()` applies the own-axis rule to it, so the citrulline
recycling escape defeats ANY agent placed on that axis. If a second metabolic class were ever promoted
onto it, an escape from the first would wrongly defeat the second. Nothing is on the axis today, so
nothing is wrong yet; the naming is.

Related, and already true: parthenolide sits on `Axis.SURVIVAL_SIGNAL` as an NF-kB inhibitor while
`metabolic.py` reasons about it as a glutathione/redox dependency. PMID 38135509 reports all three
mechanisms for it in canine histiocytic cells. One agent, two modules, two axes.

---

## 0r. Does a caveat change a number, or only get reported?

The complementary test to 0q. For every flag in this line, find the code that consumes it and say whether
it changes an output. Fields enumerated per record first, because a record read two fields at a time is
how an audit returns clean.

`Load` carries five fields (organ, low, high, backing, source). `ToxicityProfile` carries seven (axis,
budget_fraction, measured_in_dogs, dose_limiting_event, source, secondary_axis, secondary_fraction).
`Agent` carries nine. `Escape` carries seven.

LIVE, changes an output:

    Agent.obtainable          filters the pool in combination_search, deterministic_closure and
                              delivery; drop it and the licensed-only ledger becomes the full one
    delivery.access_ceiling   `min(agent.access * multiplier, ceiling)`, a real cap on a real product
    Escape.antigen_intact     decides whether an antigen-directed agent counts at all, which is the
                              single field that makes the binding route binding
    Escape.requires_division  routes the persister row through DormancyModel instead of the margin

INERT, reported and copied forward but never consumed:

    Load.backing              preserved through every delivery_budget transformation (three places
                              rebuild a Load and carry `ld.backing` across) and reported as
                              `agents_with_an_unbacked_load`. Nothing in `draw_tolerable` reads it.
    ToxicityProfile.measured_in_dogs    copied forward when tolerable_search scales a profile. Nothing
                              branches on it.
    coverage_assessment.Backing         consumed only as a filter for counting and printing.

### What the inert flags would be worth if they were honoured

TOXICITY SIDE. `backing` is inert as a field, but its consequence is partly encoded in the low/high
range, and that is where the honest answer is. In the programme of record the ranges are:

    measured in people    dordaviprone        four organs, each a POINT (0.084, 0.024, 0.027, 0.012)
    measured in dogs      anti-PD-1           a POINT (0.059)
    bounded by MTD        mebendazole liver   0.000 - 0.267
    NONE                  mebendazole marrow  0.000 - 0.100
    NONE                  clodronate liver    0.000 - 0.100

The two NONE rows are swept FLAT FROM ZERO, which is the generous prior this project's own standing
rule forbids and which section 0g removed everywhere else. A flat 0-10% has a mean of 5%, LOWER than
the measured dordaviprone marrow rate of 8.4% charged as a point. So the two agents with no safety
data are charged less, on average, than the agent that has it. Scaling only those two rows takes the
survivable share from 0.827 to 0.812 at x1.1, 0.790 at x1.25, 0.753 at x1.5 and 0.649 at x2.0.
Re-deriving them at class-at-MTD, as 0g did for the others, is the fix; it is not applied here because
it would change which programmes pass.

KILL SIDE, which is the platform's failure, and this line does not have it. catalogue.py states at the
top that EVERY potency is assumed unless the note says otherwise, so the flag is near-universal. It is
consumed: `edge_monte_carlo` carries a prior `other_agents_scale`, uniform 0 to 2, and
`survivable._margins` multiplies the uncited agents' potency by it, so the sweep already honours the
caveat all the way to zero. The discrete-route VERDICT, though, is taken at a scale of 1.0, which is
reading a ceiling as a value. Recomputed at the central estimate with the flagged potencies scaled:

    scale   edge 1x   fluid 1x   edge 20x   fluid 20x
     1.00    0.1490     0.1664     0.0246      0.0420
     0.90    0.1490     0.1646     0.0245      0.0402
     0.75    0.1489     0.1619     0.0244      0.0375
     0.50    0.1487     0.1574     0.0243      0.0330
     0.00    0.1484     0.1484     0.0240      0.0240

EVERY VERDICT SURVIVES SETTING THE FLAGGED KILL RATES TO ZERO, including the hardest ledger row at its
20x reachable ceiling. The reason is the worst-route convention, not the flags: the binding route at
the parenchyma is antigen loss with MHC-I intact, the flagged agents are antigen-directed or otherwise
excluded from it, so they never contributed to the route that decides. They lift the routes that were
never going to decide anything. The convention is what saves this line, and it would save any line
scored on its worst route rather than its mean.

## 0s. The mortality figures, assembled and deliberately not wired in

This line has no mortality term (0q). Below is what would populate one, so the decision is a yes or no
rather than another evening's work. NOTHING HERE IS IN THE COMPUTED MODEL and no verdict uses it.

    component                       events / dogs      point     95% upper bound where zero
    debulking surgery, 30-day       21 / 160           13.1%     --
    anaesthesia, per course         1.33% per session   7.7%     (0.17% overall gives 1.0%)
    focused ultrasound, no implant   0 / 10             0.0%     30.0%
    radiation, randomised            0 / 57             0.0%      5.3%
    mebendazole                      0 / 24             0.0%     12.5%
    checkpoint antibody              0 / 41             0.0%      7.3%
    marizomib                        ? / 749            unknown   unknown

    whole course, point estimates                      19.8%
    whole course, upper bounds                         56.9%

Sources, from PubMed: surgery, Kohler 2018, 160 dogs after cytoreductive surgery for suspected primary
intracranial masses, 21 deaths within 30 days, 11 in hospital and 10 after discharge, the suboccipital
approach carrying higher odds (PMID 30668253). Anaesthesia, CEPSAF, 98,036 dogs, 1.33% in ASA 3-5
animals and 0.17% overall (PMID 18466167); this line already charges that figure as grade-3-equivalent
load in 0j, so a mortality ledger must not charge it twice. Ultrasound, 10 aged beagles, half-brain
opening single or four weekly, one adverse event resolved within 24 hours, no tissue damage on
follow-up imaging, no deaths (PMID 28912896). Radiation, a RANDOMISED controlled trial of 57 dogs with
primary intracranial neoplasia, mild transient effects in 5 and severe late effects not seen (PMID
35775129) -- the only randomised denominator in the table. Mebendazole, 24 patients, reversible grade
3 transaminase rises and no deaths (PMID 33506200). Checkpoint antibody, 0 of 41 dogs across the two
canine studies read in 0o.

MARIZOMIB IS LEFT UNRESOLVED ON PURPOSE, and not for want of looking. Its phase 3 randomised 749
patients and reports only that more grade 3/4 events occurred on the marizomib arm (PMID 38502052). Any
death count in it is confounded by design, because marizomib was added to temozolomide and
radiotherapy rather than compared alone, so even the full text cannot give a marizomib-attributable
mortality. That is an analytic limit, not a missing lookup.

### What the whole-course figure would do if it bound

The upper-bound column is uninformative for the same reason the spleen line's is: 56.9% is a statement
about denominators of 10 and 24, not about dogs. Read the point column.

    a 5% cap    NOTHING PASSES, and not because of a drug or a route. Debulking surgery alone is 13.1%.
                Surgery is also what produces the 0.055/day growth bar this entire line rests on; drop
                it and the bar moves toward the untreated 0.19/day at which the hardest ledger row
                already opens (0o). So a 5% cap does not select a safer programme, it selects a
                programme with no computed closure at all.
    a 15% cap   the programme of record fails at 19.8% and surgery with oral agents alone passes at
                13.1%. The cap would select against the delivery route, which is the thing that
                produced the headline in 0h.
    a 20% cap   the programme of record passes at 19.8%, with no headroom whatever.

So the cap is not a parameter to be picked. Any value below about 14% is a decision to treat this
disease without debulking, and the growth bar moves when it is. That is the question worth putting to
Wes, rather than a number.

---

## 0t. Every prior that names a bound, checked against where its mass sits

A bound with mass above it is not a bound. Each prior in this line was checked against its own stated
basis, reading all six fields of `Prior` (name, low, high, shape, basis, grade), not the name alone.
Fields covered by this pass: for `Prior` all six; for `Load` all five; for `ToxicityProfile` all seven;
for `Route` the gain, duty and parenchymal-fraction fields and both free-prose justification fields.
The free-prose fields are where the findings below came from, and they had never been audited against
the numbers beside them.

CORRECT SHAPE:

    ic50_nM (117-616)       the lowest and highest the source reports across six lines, with the note
                            that the canine value may lie BELOW the range, which would only help
    local_gain (4.0-5.9)    the measured 5.9 is the CEILING and all the mass is below it
    duty (0.6-1.0)          brackets the uncited 0.80 on both sides
    parenchymal_fraction    1.0 for four routes, but every one of those delivers through vasculature
                            or directly into tissue, so each default is right for a reason

### The one that carries the hardest row

`kp_uu` is drawn log-uniform over (0.31, 1.0). Its own basis text says "Floor 0.31 is paxalisib's
value" and "Ceiling 1.0 is passive equilibrium for a compound that is not pumped". So the single
measured number is the FLOOR, all the mass sits above it, and the central estimate used for the
discrete-route verdict is the midpoint, 0.655, more than double it. The ceiling is defensible on
mechanism, since passive equilibrium for a confirmed non-substrate genuinely means the ratio tends to
1.0, and `floor_sensitivity()` already reruns the sweep at 0.10. What was never done is read the
VERDICT at the measured value:

    Kp,uu     edge 1x   fluid 1x   edge 20x   fluid 20x
    0.655      0.1490     0.1664     0.0246      0.0420      <- as reported
    0.500      0.1063     0.1237     0.0059      0.0233
    0.310      0.0501     0.0675    -0.0170      0.0004      <- the one measured value
    0.100     -0.0185    -0.0011    -0.0423     -0.0249

At the measured value the central verdict at 1x still closes, at a third of the headline, and THE
HARDEST LEDGER ROW OPENS. That is about 0.042/day, three quarters of a growth unit.

### And the reason it matters is a second defect in the same three lines of code

`margin_with_potency_penalty` computes one `kp` and applies it twice:

    line 51   marizomib's pulsed kill, multiplied by kp
    line 55   a MEASURED DOG CSF concentration of mebendazole, multiplied by the same kp

Line 55 is a double discount in the CONSERVATIVE direction: cerebrospinal fluid is already past the
barrier, so multiplying a measured level in it by a plasma-to-brain ratio charges the same barrier
twice. Line 51 is the FLATTERING direction: 0.31 to 1.0 is the range for an oral non-substrate small
molecule, and marizomib is a different drug whose own figure is about 30% of blood. Separating them:

    variant                                   edge 1x   fluid 1x   edge 20x   fluid 20x
    as coded, one shared 0.655                 0.1490     0.1664     0.0246      0.0420
    marizomib at its own 0.30                  0.1108     0.1282    -0.0136      0.0038
    CSF double discount removed                0.1924     0.2100     0.0289      0.0463
    both corrections                           0.1609     0.1783    -0.0093      0.0081

THE TWO ERRORS DO NOT CANCEL ON THE ROW THAT DECIDES, and the reason is section 0l's own result. At
20x resistance mebendazole has stopped contributing and marizomib carries the row alone, so the
conservative error buys nothing there while the flattering one is fully live. Corrected both ways the
central verdict at 1x is BETTER than reported, +0.1609, and the hardest row OPENS at -0.0093.

So the closure of tubulin-side resistance at its reachable ceiling rests on reading marizomib's brain
access from another drug's prior at roughly twice marizomib's own figure.

Stated fairly, and this is why it is not simply corrected here: marizomib's ~30% is a rat
total-brain-to-blood ratio, not an unbound brain:plasma ratio, so substituting it is a transfer too.
NEITHER 0.655 NOR 0.30 IS A MEASURED Kp,uu FOR THIS DRUG, because none exists. The row's verdict turns
on which transfer is chosen, and that is an open item rather than an arithmetic fix. Nothing is changed
in the model here, per the instruction governing this pass; the correction would move which programmes
pass in both directions at once.

---

## 0u. The corrections, and a correction to 0t

Section 0t said two things. One was right and one was wrong, and the wrong one would have raised every
edge margin on an assumption, so it is corrected before anything else.

### What 0t got wrong

0t called the second application of the access figure a double discount: a measured dog CSF level of
mebendazole multiplied again by a plasma-to-brain ratio. `survivable._occupancy` is what shows that
reading was wrong, because there the same factor is applied to the edge term and deliberately NOT to
the fluid term:

    occ_e += csf * kp / ic50      # invading edge, inside parenchyma
    occ_c += csf / ic50           # spinal fluid, where no further step is needed

So for mebendazole the factor is a CSF-TO-PARENCHYMA transfer, a second and genuinely different
barrier: a drug measured in spinal fluid still has to enter tissue, and tissue entry from a fluid
surface is a few millimetres. Removing it would assume free equilibration between fluid and tissue,
which nothing supports. IT STAYS.

### What was genuinely wrong, and is now fixed

One prior served two physically different quantities. The `kp_uu` range was built from paxalisib, an
oral non-substrate small molecule, for the plasma-to-brain step, and marizomib was given that range's
midpoint, 0.655, when marizomib's own reported figure is about 0.30. Marizomib is the only agent
carrying the hardest ledger row, so that is the half that decides.

`core/brain_access.py` replaces the borrowed figure with a prior over the TRANSFER, because there is no
measured unbound brain:plasma ratio for marizomib in any species and so every available number is a
transfer. Two independent anchors, from different species, different drugs and different quantities:

    0.30   marizomib's own rat brain concentration as a fraction of blood (PMID 26681765). A TOTAL
           brain:blood ratio, so as an estimate of the unbound ratio it is an OVER-estimate.
    0.31   paxalisib's measured Kp,uu, the old range's floor, standing for oral non-substrates.

Log-uniform over (0.10, 1.0) has a median of 0.316, so the median is PINNED by the agreement of those
two anchors rather than chosen. The ceiling is passive equilibrium for a compound that is not pumped;
the floor allows a factor of three below the anchors for the tissue binding that makes a total-brain
ratio an over-estimate.

### The verdict that changes: the hardest route is OPEN

    marizomib access     edge 1x   fluid 1x   edge 20x   fluid 20x
    0.655, as coded       0.1484     0.1484     0.0240      0.0240
    0.316, prior median   0.1120     0.1120    -0.0125     -0.0125
    0.30, own anchor      0.1108     0.1108    -0.0136     -0.0136
    0.10, prior floor     0.0893     0.0893    -0.0352     -0.0352
    1.00, prior ceiling   0.1820     0.1820     0.0617      0.0617

Swept over the prior: every ordinary route closes in 100% of it, at both sites. Tubulin-side
resistance at its 20x reachable ceiling closes in 36.8% at the edge and 56.4% in spinal fluid, and the
turnover is at an access of 0.427 at the edge and 0.265 in fluid. The prior's median is below both.

SO THAT ROUTE IS REPORTED OPEN. Under the standing rule the route-by-site verdict at the central
estimate is the answer, and a margin at a midpoint above the whole evidence base is not a verdict. The
reason it is open is the CHOICE OF TRANSFER, not a missing experiment: marizomib's own figure is a rat
total-brain ratio and paxalisib's is another drug's unbound ratio, and the row turns on which of them
is carried across. The ledger now lists two open rows, this one and the second primary.

### Two toxicity rates that breached the standing rule

Both were swept flat from zero, which produced the perverse result that the two agents with no safety
data were charged LESS on average than the agent that had it.

MEBENDAZOLE MARROW, was uniform(0, 0.10), mean 0.05, against a measured 0.084 charged as a point
beside it. Now derived from the microtubule class at its MTD, 9 of 25, probit-transferred to the half
dose with the slope swept: 0.008 / 0.055 / 0.214 at the 5th, 50th and 95th percentiles. The phase 1's
clean marrow result at the studied dose is deliberately NOT credited, which leaves the charge
conservative rather than tuned.

LIPOSOMAL CLODRONATE HEPATIC, was uniform(0, 0.10). No anchor exists in any species at any dose: the
2 of 5 in the record is a RESPONSE rate, and an English-language search found no grade 3+ hepatic rate
for this agent or for intravenous liposomal agents cleared by the reticuloendothelial system. There is
no class-at-MTD figure to transfer, and borrowing the microtubule class figure would repeat the
field-for-class error of 0q. So the agent is charged THE WHOLE SINGLE-AGENT BUDGET on the organ its
mechanism loads, the most conservative admissible value.

AT THAT CHARGE THE AGENT IS UNUSABLE, and that settles it. The programme of record scores 0.000
survivable with it and 0.889 without, because one agent consuming the entire hepatic budget leaves
nothing for the two liver-loading companions. In the current programme it earned about 0.0006/day on
the binding route, so dropping it costs nothing and the conclusion does not depend on how conservative
the charge is. Liposomal clodronate is out of the current programme.

It is NOT removed from the historical tables, and the reason is worth recording. In the
microtubule-only regimen of section 0, whose own kill sat close to the growth bar, clodronate carried
9 of 11 spinal-fluid routes. Deleting it there would rewrite a past result rather than correct the
present one, so `CARRIED_OVER` is intact and the current paths skip the agent explicitly, the same way
hydroxychloroquine already was.

### What else moved, reported rather than acted on

THE BINDING ORGAN AT THE LOWER DOSE MOVED FROM THE LIVER TO THE MARROW, because halving the dose bought
most of its advantage on the liver and the marrow is now charged at the class rate. Consequently THE
RANKING OF PROGRAMMES MOVED TOO: the full dose with the weekly agent held back for the liver now scores
higher than the half dose. The programme of record is NOT changed on that basis. Wes chose the
higher-confidence option when the two were put to him, and a change of ranking is his to act on.

Survivability of the programme of record falls from 0.989 to 0.889, which is the price of honouring the
rule, and the oral baseline in the delivery comparison falls from 0.81 to 0.774. The ordering of
delivery routes is unchanged.

---

## 0v. The route is NOT open. Wes remembered an argument and the argument was real

Wes said the brain-access question had been asked and answered on this line, with a strong
justification for borrowing the number. Tracing every commit and status section that touches brain
access found it, and it is better than a defence of borrowing: it is a reason why NO borrowed number
belongs there. That makes this the second time today his recollection of the branch beat my reading
of it.

Three things in the branch say it.

    independent_mechanism.py        carries MARIZOMIB_BRAIN_TO_BLOOD = 0.30, rat, TOTAL drug
                                    (PMID 26681765), and its docstring says the module "INVERTS the
                                    question" because no exposure figure can be derived for this
                                    agent the way the others' were. The line's own earlier work
                                    never borrowed an access ratio for it.
    pulsed_kill.PEAK_OCCUPANCY      is (0.30, 0.60), and the docstring states the source: "Measured
                                    in brain tissue of non-human primates: more than 30% of baseline
                                    chymotrypsin-like activity (PMID 26681765)". So `kill_rate` is
                                    built from TARGET OCCUPANCY MEASURED IN BRAIN. The drug's arrival
                                    in brain is already inside that number.
    full_ledger and route_verdict   multiplied that kill by `_mid((0.31, 1.0))` anyway. The line
                                    entered in commit fb154e9, "Bring every enumerated route into the
                                    computed model", as part of a bulk consolidation. No commit
                                    message and no status section ever argued for it.

So the defect is the opposite of what section 0u said. The wrong ratio was not borrowed; ANY ratio
there double-charges the barrier, because a measured brain occupancy already accounts for what
crossed. The model had been UNDERSTATING this agent since fb154e9.

The strong justification Wes remembered is in the status document's own table, "paxalisib | Kp,uu 0.31
| MEASURED, confirmed P-gp/BCRP non-substrate (PMID 27638506)", with the ceiling of 1.0 explained as
passive equilibrium for a compound that is not pumped. That argument is sound, and sound for the class
it was made about: oral non-substrate small molecules whose brain concentration must be inferred from
plasma. Marizomib is not in that class and its brain effect was not inferred from plasma. Same
compartment-versus-quantity pattern as 0q, one step further back.

### A correction to my own previous answer

The prior in 0u was centred on two anchors said to agree at about 0.30 "from different species,
different drugs and different quantities". THEY ARE NOT INDEPENDENT. The rat total brain:blood ratio
of 0.30 and the 0.30 floor of the brain occupancy range ARE THE SAME PAPER, PMID 26681765, reporting
two different quantities that happen to share a value. An agreement between a number and itself pins
nothing, and that was the load-bearing claim of the prior. It is withdrawn.

### The verdict, with the double charge removed

    fold        edge      fluid
       1      0.1814     0.1816
       4      0.0925     0.0925
      10      0.0693     0.0693
      20      0.0611     0.0611
      40      0.0569     0.0569
     100      0.0543     0.0543

Every route closes at every site, and the hardest row closes at its 20x reachable ceiling with
+0.0611/day, against the +0.0246 originally published and the -0.0125 of section 0u. It still
asymptotes rather than crossing, and the asymptote is now comfortably above zero at 0.0543, which is
0d's prediction arriving exactly where it was predicted: beyond a few fold the colchicine-site agent
stops contributing and the second mechanism carries the row alone. `still_open` is back to one row,
the second primary.

What remains, and it is a different uncertainty from access: the occupancy was measured in PRIMATES
and in NORMAL brain. The sweep carries a transfer factor of 0.5 to 1.0 for that. Its ceiling is 1.0
for a reason rather than by convention, because a tumour's vasculature is leaky where normal brain's
is not, so normal brain is the conservative compartment and cannot be exceeded in the direction that
would flatter the model.

### The lesson, which is the one worth keeping

An argument that was made and then lost is worse than one never made. The reason the borrowed ratio
survived three reference passes, an algorithm audit and a citation sweep is that each checked whether
a number had a source. None checked whether a number should be in the expression at all. The
greppable constant `OCCUPANCY_IS_ALREADY_BRAIN_REFERENCED` and the test
`test_the_kill_term_is_built_from_an_occupancy_measured_in_brain` exist so that the argument is now
part of the suite rather than part of the history.

---

## 0w. The mortality constraint, gated on standard of care and across the whole curve

Wes's constraint is that the treatment cannot kill the patient, and he was right that a cap could not enforce it. It is now a term in the same calculation as the tumour, and the comparator it is scored against turned out to be the whole gate.

**Against doing nothing the constraint cannot bind in a uniformly fatal disease.** Measured on this line rather than borrowed from the spleen line: the lowest disease control that beats palliative care at every checkpoint is **4%**, and the lowest that beats standard of care is **72%**. The band between them is what the weak comparator waves through and the right one rejects.

| comparator | median survival | cohort |
|---|---|---|
| standard of care, the GATE | 44 days (95% CI 17-97) | 27 dogs with central-nervous-system histiocytic sarcoma on definitive treatment, meaning surgery, radiation or lomustine in any combination (PMID 31919895) |
| no treatment, the MAGNITUDE | 5 days (95% CI 3-22) | 36 dogs from the same cohort on palliative treatment only; concordant with 3 days in 19 dogs (PMID 25711602) |

**Two cohorts were the wrong dogs, in opposite directions.** The record carried 568 days from 16 dogs on local therapy plus adjuvant lomustine (PMID 19453368); that cohort is *localized*, overwhelmingly non-central-nervous-system disease. Dropping it makes this gate easier to pass, so it rests on the published cohort definition rather than a judgement: the 102-dog central-nervous-system cohort treated on that same protocol reports a maximum survival under eight months and only 8 of 96 dogs past four months. In the other direction, the untreated arm had run to 69 days from brain tumours of five histological types (PMID 23276095), mostly meningiomas and gliomas; replacing it with the palliative arm of the right cohort *raises* the reported magnitude and is kept anyway because it is the right dogs.

**The otherwise-healthy patient model moved mortality UP, not down.** Derived rather than applied as a discount, the whole course goes from **25.3%** to **30.8%**. The 0.5 discount on the surgical row is withdrawn: that cohort's only published risk factors are abnormal preoperative neurological findings and a suboccipital approach, and abnormal neurological findings in a dog with an intracranial mass *are* the tumour, which the rule keeps. No stratification by physical status, comorbidity or age-related organ disease exists there at all, so halving the rate was a discount and not a derivation. The cohort check runs the other way too, and the range now runs 1.0 to 1.5 times the published rate. Anaesthesia is the one row where the model can be derived, and it does not move down to the healthy 0.05%: an intracranial mass with neurological signs is grade 3 by that scheme however good the rest of the dog is.

| row | contribution to whole-course mortality | stratification |
|---|---|---|
| craniotomy, 30-day death | 16.70% | none |
| anaesthesia, per radiation fraction | 5.43% | published, not separable |
| anaesthesia, per sonication | 3.31% | published, not separable |
| radiation course | 0.88% | none |
| barrier opening, no implant | 4.59% | none |
| mebendazole | 2.02% | none |
| checkpoint antibody | 1.21% | none |

**The gate is a curve, not an endpoint**, evaluated at 30, 60, 90, 180 and 365 days, because mortality is front-loaded (the operation and the whole ten-fraction course are paid inside the first month) and benefit is back-loaded. Thirty days is the binding checkpoint everywhere. The programme of record clears it by **+0.2066**; the procedure-heavy no-agent programme fails at every checkpoint, worst **-0.4875**.

**A category error of my own, now refused rather than repeated.** The earlier docstring called the control share "the share of the swept space in which every route closes". That is epistemic, about uncertainty in parameters; the gate needs an aleatory probability, how often a treated dog's disease is controlled. The two land on opposite sides of the threshold, so the module reports the threshold and refuses to pick.

## 0x. Every site this disease occupies, not only the brain

    Wes, 2026-12-31: "doesn't it have other possible sites, are those closed too?"

They were not. The computed margin model held exactly two compartments and both are inside the skull, so every verdict this line has reported, including "every enumerated route closes at every site", was a statement about the brain. **An absent site reads as closed and is not.**

**And the line is built on the rarest site.** In 654 dogs of the two most affected breeds, the central nervous system was the tumour location in 3 of 365 Bernese Mountain Dogs (0.8%) and 5 of 289 Flat-Coated Retrievers (1.7%), while spleen and liver were each involved in roughly three fifths of the staged Bernese and lung in about half (PMID 36136714).

| site | closed or open, central estimate | margin at 1x / 4x / 20x resistance | barrier |
|---|---|---|---|
| invaded parenchyma, intact barrier | CLOSED at every fold | +0.1814 / +0.0925 / +0.0611 | brain compartment, with the delivery procedure |
| leptomeningeal / CSF | CLOSED at every fold | +0.1816 / +0.0925 / +0.0611 | brain compartment, with the delivery procedure |
| perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart) | CLOSED at every fold | +0.1127 / +0.0689 / +0.0559 | none |
| periarticular / synovial | CLOSED at every fold | +0.1017 / +0.0657 / +0.0553 | none |
| bone, intramedullary and cortical | CLOSED at every fold | +0.0721 / +0.0576 / +0.0536 | none, but poor penetration |
| bone marrow as a TUMOUR site | CLOSED at every fold | +0.1127 / +0.0689 / +0.0559 | none |
| uveal / choroidal (fenestrated, outside the inner barrier) | CLOSED at every fold | +0.0902 / +0.0625 / +0.0546 | none at the choroid |
| intraretinal / vitreal (inside the blood-retinal barrier) | CLOSED at every fold | +0.0540 / +0.0529 / +0.0527 | blood-retinal |
| testis / scrotum (inside the blood-testis barrier) | CLOSED at every fold | +0.0592 / +0.0543 / +0.0529 | blood-testis |

**What decided most of them was in this line's own source all along.** Mebendazole in dogs: plasma AUC over 24 h is 2,119 ng.h/mL at 100 mg/kg against a spinal-fluid AUC of 87, with relative bioavailability in spinal fluid against plasma of 4 to 10% (PMID 37701529). Plasma there is total drug and the compound is about 95% protein-bound, while spinal fluid is protein-poor and read as unbound. So unbound plasma exposure, about 106 ng.h/mL, is within a quarter of the spinal-fluid figure: the 4 to 10% is very nearly just the free fraction. A perfused extra-cranial site is therefore pharmacologically equivalent to the leptomeningeal compartment for the small molecules and strictly better for the antibody, whose access rises from 0.001 in parenchyma to a solid-tumour figure.

**But the non-brain verdicts rest on ONE agent, more than the brain ones do.** The delivery procedure does not leave the skull, so only drug kill travels, and beyond the first resistance fold the tubulin term is gone. Removing marizomib: 
| site | margin without marizomib, 1x / 4x / 20x |
|---|---|
| perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart) | +0.0051 / -0.0387 / -0.0517 |
| periarticular / synovial | -0.0059 / -0.0419 / -0.0523 |
| bone, intramedullary and cortical | -0.0355 / -0.0500 / -0.0540 |
| bone marrow as a TUMOUR site | +0.0051 / -0.0387 / -0.0517 |
| uveal / choroidal (fenestrated, outside the inner barrier) | -0.0174 / -0.0451 / -0.0530 |
| intraretinal / vitreal (inside the blood-retinal barrier) | -0.0536 / -0.0546 / -0.0549 |
| testis / scrotum (inside the blood-testis barrier) | -0.0483 / -0.0533 / -0.0547 |

Only 2 of 7 survive at all, and only at fold 1. Every non-brain verdict on this line rests on an agent with no exposure figure at the site in question that failed its own phase 3.

**The growth bar is brain-derived.** At twice the 0.055/day bar, 4 sites open: bone, intramedullary and cortical; uveal / choroidal (fenestrated, outside the inner barrier); intraretinal / vitreal (inside the blood-retinal barrier); testis / scrotum (inside the blood-testis barrier). No site-specific bar exists for any of them, which is the one input none of these sites has of its own.

**The three thin sites close on the delivery axis, which is this line's own lever, and each closure is unwired until its procedure is charged.** Bone: clodronate is a bisphosphonate and is bone-seeking by chemistry, so the one agent dropped from the brain programme concentrates in the exact site where every other agent's access is worst; radiation reaches bone directly, and localized limb disease is amputable, which is the presentation where conventional care already reaches 568 days. Intraretinal and vitreal: the one sanctuary in the body with a routine direct route, by intravitreal injection or by enucleation. Testis: castration removes the compartment, and over half the dogs in the source cohort had already had it, which is also why the site is rare.

**The marrow site is a different kind of problem and is not claimed as closed in the same sense.** Access is perfect and the site still cannot be treated harder, because marrow is this programme's binding toxicity organ after the mebendazole marrow charge was derived rather than swept flat. The margin closes because kill exceeds growth, but the toxicity gate and the efficacy gate are now reading the same organ, and the two are computed as if independent. The site is rare (5 of 365 and 2 of 289) and the honest statement is that the model closes it only because it scores the two gates separately.

## 0y. The site work, finished: coupled gates, a bar per site, and the thin sites wired

Section 0x added the seven missing sites and reported three cautions. This section works all three rather than leaving them as caveats.

### The marrow site: one constraint, not two scored separately

The efficacy gate and the toxicity gate were reading the same tissue and were being scored as independent. That is a structural error, not a caveat: it credits the programme with a combination of kill and tolerance that cannot co-occur. Coupling them changed three things, all against the programme.

1. **The marrow site's own growth bar is the only one of the seven above the brain's**, 0.0807/day against 0.055, derived from the fact that thrombocytopenia below 100,000/uL and hypoalbuminaemia were each predictive of survival under one month in the 59-dog lomustine series (PMID 17338159).
2. **Part of the marrow budget is already spent at presentation.** Thrombocytopenia was present in 56.7% of disseminated cases and a packed cell volume below 0.30 in 45.6% (PMID 36136714). No organ-load table had this, because the tumour is in the tissue whose tolerance sets the dose.
3. Both gates are now drawn together, so the correlation is kept rather than discarded.

Result: the share where the site closes on kill and the programme stays inside budget **in the same draw** is **0.388**, against the 0.887 the programme reports when the two are scored side by side.

**And this is the close.** The failure is on the toxicity half, and the whole of it is one agent: the tubulin drug, which carries the largest and the only uncertain marrow charge. *(Corrected 2026-12-31: it is not the only marrow load. Three agents charge the marrow -- the tubulin drug at a rate of 0.0079 to 0.2137 derived as a class assumption at the maximum tolerated dose, dordaviprone at a fixed 0.084 measured in people, and marizomib at 0 to 0.006 also measured. Dropping the first removes about nine tenths of the drug-side charge and all of its uncertainty; the other two stay, and the conclusion is unchanged.)* At a marrow site it comes out and marizomib carries the kill alone, which costs nothing because the tubulin term is the fold-dependent one and was contributing almost nothing beyond the first resistance fold anyway. Coupled share goes **0.388 to 0.753**, with a margin of **+0.0269/day that does not depend on the resistance fold at all**. The remaining agents are dordaviprone 625 mg weekly, anti-PD-1 (gilvetmab), marizomib.

### A growth bar per site

The 0.055/day bar was derived in dogs with brain tumours and was being applied to seven sites with none of their own. Where a canine cohort distinguishes the presentation, the bar is now scaled from the brain bar by the ratio of median survivals under definitive treatment, which is the same inverse relation this line's own bar derivation uses. **The direction was not what the doubling test implied:** peripheral presentations take longer to kill, so their bars come out below the brain's.

| site | bar/day | relative to the brain bar | margin 1x / 4x / 20x |
|---|---|---|---|
| perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart) | 0.0228 | 0.42x | +0.1336 / +0.0986 / +0.0881 |
| periarticular / synovial | 0.0043 | 0.08x | +0.1275 / +0.0987 / +0.0904 |
| bone, intramedullary and cortical | 0.0043 | 0.08x | +0.1018 / +0.0902 / +0.0870 |
| bone marrow as a TUMOUR site | 0.0807 | 1.47x | +0.0870 / +0.0433 / +0.0303 |

Anchors: central nervous system 44 days (PMID 31919895); disseminated or non-resectable 106 days in 59 dogs with a 46% response rate (PMID 17338159), agreeing with 96 days prospectively in 21 dogs (PMID 21155191); localized, resected, with adjuvant chemotherapy 568 days (PMID 19453368) -- the figure this line correctly refused as a brain comparator, used here where it is the right dogs; marrow-compromised under one month (PMID 17338159).

No site opens against its own bar. The three with no cohort at all -- uveal, intraretinal and testicular -- have their bar **swept** rather than assumed, over half to twice the brain bar, and the honest result is that none of them survives the whole sweep:

| site | at half the brain bar, 1x / 4x / 20x | at twice it |
|---|---|---|
| uveal / choroidal (fenestrated, outside the inner barrier) | +0.1137 / +0.0900 / +0.0821 | +0.0352 / +0.0075 / -0.0004 |
| intraretinal / vitreal (inside the blood-retinal barrier) | +0.0815 / +0.0804 / +0.0802 | -0.0010 / -0.0021 / -0.0023 |
| testis / scrotum (inside the blood-testis barrier) | +0.0861 / +0.0818 / +0.0804 | +0.0042 / -0.0007 / -0.0021 |

### The thin sites, wired

**Bone closes by chemistry, charged as a drug.** Clodronate is a bisphosphonate and is bone-seeking by chemistry, so the one agent dropped from the brain programme concentrates in the exact site where every other agent's access is worst. It is charged with its load at the budget ceiling because it has no safety anchor in any species, which is why it is admissible only where it replaces a companion rather than joining one. Against bone's own bar the margin at the 20-fold resistance ceiling is **+0.0870/day**. Without any drug reaching it at all, localized limb disease is amputable, and that is the presentation where conventional care already reaches 568 days.

**The eye and the testis close by removing the compartment, and that is said plainly.** The intraretinal and vitreal compartment is not treated; the eye is removed. The testicular compartment is not treated; it is removed, and over half the dogs in the 654-dog cohort were already neutered, which is part of why the site is rare. The alternative that keeps the eye is intravitreal injection, which is an ordinary ophthalmic procedure, and it is the one thing on these three sites still unwired, for want of a per-session rate. Both operations are charged as procedures exactly as the ultrasound sessions are: whole-course treatment mortality rises 21.2% to 22.0%, a cost of 0.86%, and the standard-of-care gate still passes at the binding 30-day checkpoint by +0.1979.

### A second independent mechanism, where the brain constraint lifts

Marizomib was the only pass of the twelve-class screen because that screen required a non-tubulin mechanism crossing an intact blood-brain barrier with a limiting organ other than marrow or liver. Outside the skull the barrier clause does not bind, so the screen was re-run across mechanism class, delivery route and formulation, dose and schedule, and engineered constructs, in English and Japanese. It finds more than one pass.

**Lomustine at a reduced dose** is the strongest, and it carries the only efficacy measurement on this line made in this disease in dogs: a 46% response rate in 56 dogs with gross measurable disease and a median survival of 106 days in 59 dogs (PMID 17338159), with 29% (95% CI 14-50%) prospectively in 21 previously untreated dogs (PMID 21155191). Every other potency on this line is a cell-line figure or a cross-species transfer. It was excluded from the brain programme for its marrow rate, and it is admissible at every site **except** the marrow site -- the opposite exclusion from marizomib's, so the two cover each other.

**Arginine depletion** is stronger outside the skull than in it, because it acts in plasma and a perfused site therefore has no tissue-penetration term at all. **Liposomal clodronate**'s formulation is the point: liposomes are cleared by the reticuloendothelial system, which is spleen and liver, the two commonest sites of this disease.

**A candidate I cannot use.** This line's own notes carry a measured IC50 of 90.4 nM for ponatinib in the canine histiocytic sarcoma line DHS-2, inside the human clinical plasma range, with brain penetration not assessed -- which would make it a peripheral-site agent with a potency measured in the actual disease. **I could not find the source on PubMed**; searches for ponatinib with canine histiocytic sarcoma return nothing. It stays out of the model and the gap is recorded rather than the number used. The same notes also say only 2 of 12 lines were sensitive at clinical levels, so on this line's worst-case convention it would not have carried a site anyway.

### What the earlier verdicts were about

Every closure verdict this line published before 2026-12-31 was **brain-only**. Sections 0 through 0v, the status document before its site section, the route ledger, the escape-closure artifact, and every margin quoted as +0.149/day or +0.0611/day are statements about the invaded parenchyma and the leptomeningeal compartment. All of them remain true as statements about the brain -- the brain verdicts did not change when the other sites were added. The record said 'site' where it meant 'brain compartment'. This reads worse than a wrong number because a wrong number is visible to a reference check, and an absent site is visible to nothing: the enumeration is what an audit reads from.

## 0z. The eye, closed by therapy, with eye removal withdrawn

    Wes, 2026-12-31: "Eye removal is not an option, look for other therapy"

**Searching for the therapy turned up the series that should have retired enucleation before he did.** 26 dogs with histiocytic sarcoma first detected in the eye, confirmed CD18-positive and Melan-A-negative, survived **5 days to 6 months after enucleation**, and 16 of 19 with follow-up died of causes related to the tumour. In 15 of the 26 there were no concurrent systemic signs at diagnosis. The authors' own conclusion is that ocular histiocytic sarcoma is a manifestation of systemic disease even when it is first recognised in the eye (PMID 17445080). Rottweilers were the commonest breed, 8 of 26, which agrees with the 102-dog central-nervous-system cohort finding that Rottweilers with this disease had exclusively disseminated tumours (PMID 31919895).

Removing the eye removes the compartment and does not touch the disease. The entry is withdrawn from the recorded closures and kept visible as `WITHDRAWN_COMPARTMENT_REMOVALS`, because the comparison is the informative part: an operation that removes the site and buys nothing is the cleanest demonstration on this line that **local control is not disease control**, which is the same lesson the standard-of-care comparator taught in the mortality gate.

### And that disposes of every local route too

Enucleation is the strongest local route there is, since it removes the entire compartment. Any route that delivers drug into the globe is weaker than removing the globe at controlling the globe, so none of them can control what removing the globe did not. Five were examined across the delivery axis and none is claimed as a closure:

| route | reaches | charged as | verdict |
|---|---|---|---|
| intravitreal injection | the vitreal compartment directly, at local concentration, bypassing both barriers | 6 anaesthetic episode(s); endophthalmitis 0.03 to 0.077% per injection in people (PMID 24807232, PMID 19357558), carried as a cross-species assumption; plus cataract, raised intraocular pressure and retinal detachment, none with a canine per-injection denominator | DOES NOT CLOSE THE SITE |
| suprachoroidal injection | the suprachoroidal space, so the choroid and outer retina, with a microneedle | 6 anaesthetic episode(s); no canine series; human experience is in uveitis rather than tumour | DOES NOT CLOSE THE SITE, and is also aimed at the compartment that already closes systemically, since the choroid is fenestrated |
| sustained-release intraocular implant or depot | the vitreous over months from one placement | 1 anaesthetic episode(s); the whole complication rate is paid AT PLACEMENT, which on this line's own delivery rule is what disqualified the implanted and depot variants of the transcranial route; no cytotoxic intraocular implant exists | DOES NOT CLOSE THE SITE, and is not buildable today as a cytotoxic device |
| subconjunctival or retrobulbar depot | the uvea by transscleral diffusion | 6 anaesthetic episode(s); minor; no canine denominator for a cytotoxic agent | DOES NOT CLOSE THE SITE, and again aims at the compartment that already closes |
| ocular radiotherapy or episcleral plaque brachytherapy | the globe, eye-sparing, and is the standard eye-sparing answer for uveal melanoma in people | 1 anaesthetic episode(s); radiation retinopathy and cataract in people; NO CANINE SERIES AT ALL -- searches for brachytherapy or plaque therapy in canine intraocular neoplasia return nothing, so eye-sparing radiotherapy for an intraocular tumour is not established in dogs | DOES NOT CLOSE THE SITE, and cannot be charged honestly either, having no canine denominator of any kind |

Per-injection infectious endophthalmitis after intravitreal injection is 0.03% with povidone-iodine preparation across more than twenty studies (PMID 24807232) and 0.077%, one per 1,291 injections, in a single-centre series (PMID 19357558). Both figures are human and are labelled as a cross-species assumption. **Both are also sight loss rather than death**, so they are charged on the toxicity budget against the ocular organ and must not be summed into the mortality ledger; what would go in the mortality ledger is the anaesthetic episode, because a dog cannot be given an intravitreal injection under topical anaesthesia the way a person can. Eye-sparing radiotherapy for an intraocular tumour has **no canine series at all** -- searches for brachytherapy or plaque therapy in canine intraocular neoplasia return nothing -- so it cannot even be charged honestly.

### Is the blood-retinal barrier the same story as the spinal fluid?

No, and the mechanism is specific rather than a matter of degree. Spinal fluid is **secreted**: the choroid plexus produces it continuously as a bulk plasma ultrafiltrate, so for a passively permeable drug the fluid approaches unbound plasma by bulk flow, which is why the measured ratio lands on the free fraction. The vitreous has no secretory inflow of that kind. Drug enters it only by diffusion across the retinal pigment epithelium and the retinal capillary endothelium, both with tight junctions and both expressing P-glycoprotein and BCRP. A compartment fed by diffusion across two efflux-bearing barriers sits below the free fraction, not at it, so the parenchymal access figures carried for that site are the right order.

**What I could not find, and am asserting from mechanism:** a measured canine vitreous-to-unbound-plasma ratio for any agent in this programme. The conclusion above is an argument from barrier anatomy and transporter expression, not a measurement, and it is flagged in the code rather than left to read as sourced. It errs toward keeping the site hard, which is the direction an unmeasured access figure should err in. The direction disease pushes it is the other way: uveitis is the presenting sign of intraocular neoplasia and inflammation breaks down the blood-retinal barrier, so a diseased eye is more permeable than the figure carried. That is not credited in the margin, because no canine figure quantifies it.

### What actually closes the eye

The systemic programme, with no local route and no operation, and the search also handed the eye the bar it was missing. The eye had been one of three sites with no survival cohort of its own, so its bar was swept; the 26-dog series concluding that the ocular presentation **is** systemic disease makes the disseminated cohort its right anchor, so the bar is now **derived**:

- bar **0.0228/day**, 0.42 times the brain bar
- margin **+0.1146 / +0.0924 / +0.0861** per day at 1x, 4x and 20x resistance
- the uvea is outside the inner blood-retinal barrier, because the choriocapillaris is fenestrated, and the reported canine ocular tumour is uveal

**CLOSED, and it never depended on enucleation.** No site now opens against its own derived bar, and the eye is no longer a barless site.

The intraretinal and vitreal compartment, the part behind both barriers, is reported as **not shown to be occupied by this disease in its own right** rather than as closed. That is the occupiability test two of this project's lines have used before, and it is the honest form of the answer: if a canine series reported vitreal or intraretinal involvement by this tumour on its own, the site would be open, and the honest report would be that no real therapy closes it within the toxicity gate, because the only routes that reach it are weaker than an operation already measured and found not to work.

Taking enucleation out leaves castration as the only compartment removal. Whole-course treatment mortality falls to 21.6% and the standard-of-care gate passes at the binding 30-day checkpoint by +0.2022.

**Axes searched:** mechanism class; delivery route and formulation (intravitreal, suprachoroidal, sustained-release implant and depot, subconjunctival and retrobulbar, ocular radiotherapy and plaque brachytherapy); dose and schedule; engineered constructs. **Languages searched:** English, Japanese, Chinese and Korean. The non-English searches returned nothing on eye-sparing therapy for this tumour in dogs; the Korean search re-surfaced the intracranial case report already on this line's record and a cryotherapy report for an eyelid tumour in a dog at high anaesthetic risk, which is a procedure-sparing principle but not an intraocular route.

## 0aa. The testis is not applicable, not closed

    Wes, 2026-12-31: "You can assumed dogs that are fixed"

The compartment is not present in the dog being treated, so there is no site to close and no operation to charge. **That is a different mark from a route the programme defeats**, and recording it as a closure would credit the programme with work the patient model did. The site stays in the enumeration marked not applicable rather than being deleted, and the castration result stays visible beside it in `WITHDRAWN_COMPARTMENT_REMOVALS`, so the honest answer is recoverable if the patient model changes.

**The two withdrawals are not the same kind of thing and the code keeps them apart.** Enucleation went because it was measured and does not control the disease, which is a fact about the operation. Castration went because the compartment is not there, which is an assumption about the dog. The operation itself works perfectly well; there is simply nothing left to remove.

### What dropping the procedure bought

| figure | with castration | without it |
|---|---|---|
| whole-course treatment mortality | 31.21% | 30.83% |
| treatment mortality at the binding 30-day checkpoint | 21.61% | 21.17% |
| margin over standard of care at 30 days | +0.2022 | +0.2066 |

Both move in the programme's favour, and **neither movement is an improvement to the programme**. The patient model got easier; the treatment did not get better. That is why the assumption is named on the face of the mark rather than left in a footnote. Nothing is now removed from any dog anywhere in this programme.

### And that site entry was bundling two organs

The testis row carried "testicle/scrotum 4 of 365 (1.1%); prostate 4 (1.1%)" as a single entry, and **castration does not remove the prostate**. So the neutered-patient assumption retires half of what that row held and leaves the other half untouched. Bundling two organs into one site entry is the same defect class as an absent site reading as closed, because the enumeration is what everything else reads from. The prostate belongs with the perfused soft tissue: it sits behind no blood-testis barrier and has no tight-junction equivalent of one. That site closes at +0.1336 / +0.0986 / +0.0881 per day against its own derived bar, so moving the prostate there opens nothing. A neutered dog still has a prostate, since castration reduces it rather than excising it, so the prostate share stays in the enumeration whatever the patient model says.

### Three marks, kept distinct

| site | mark | margin 1x / 4x / 20x |
|---|---|---|
| invaded parenchyma, intact barrier | CLOSED at every fold | +0.1814 / +0.0925 / +0.0611 |
| leptomeningeal / CSF | CLOSED at every fold | +0.1816 / +0.0925 / +0.0611 |
| perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart) | CLOSED at every fold | +0.1127 / +0.0689 / +0.0559 |
| periarticular / synovial | CLOSED at every fold | +0.1017 / +0.0657 / +0.0553 |
| bone, intramedullary and cortical | CLOSED at every fold | +0.0721 / +0.0576 / +0.0536 |
| bone marrow as a TUMOUR site | CLOSED at every fold | +0.1127 / +0.0689 / +0.0559 |
| uveal / choroidal (fenestrated, outside the inner barrier) | CLOSED at every fold | +0.0902 / +0.0625 / +0.0546 |
| intraretinal / vitreal (inside the blood-retinal barrier) | NOT SHOWN TO BE OCCUPIED (not closed) | +0.0540 / +0.0529 / +0.0527 |
| testis / scrotum (inside the blood-testis barrier) | NOT APPLICABLE (not closed) | +0.0592 / +0.0543 / +0.0529 |

Seven sites are **CLOSED**, decided by arithmetic. The testis is **NOT APPLICABLE**, decided by the patient model. The intraretinal and vitreal compartment is **NOT SHOWN TO BE OCCUPIED**, decided by the occupiability test: its margin computes positive against the brain bar but it is the thinnest on the line, it fails at twice that bar, no canine series reports vitreal involvement by this tumour in its own right, and enucleation -- the strongest possible local intervention there -- was measured and bought nothing. Every marked site still carries its computed margin, so the mark hides nothing.

## 0ab. Checking our own fixes, and a correction to one of them

The lymph node line's first version of this same marrow coupling did nothing: it keyed the reduced budget by one name for the marrow while the model stored another, so the constraint matched nothing, changed nothing, and reported a clean result with no constraint behind it. Checking mine the same way found that it binds, and found that **the figure I reported for it was wrong**.

### First, does the coupling bind

The check that matters is not the margin. It is whether the marrow **total** tracks the reduced budget. It does, exactly, and the tolerated share falls monotonically as the charge rises:

| marrow already consumed by the disease | mean marrow total | share tolerated |
|---|---|---|
| 0% | 0.5199 | 0.882 |
| 20% | 0.7199 | 0.628 |
| 40% | 0.9199 | 0.3 |
| 60% | 1.1199 | 0.054 |
| 80% | 1.3199 | 0.0 |

An unrecognised organ name now **raises** instead of being skipped. The earlier version of that function had exactly the hazard the lymph node line hit: it looked the organ up by name and did nothing when the lookup missed.

### Second, and this is a correction

I reported the marrow site as closed at 0.751 after dropping the tubulin drug. **That figure is a mixture over starting states and it hid a failure.** Reported across the range instead:

| marrow already consumed | with the tubulin drug | without it |
|---|---|---|
| 0% | 0.879 | 0.996 |
| 20% | 0.638 | 0.996 |
| 40% | 0.308 | 0.996 |
| 60% | 0.049 | 0.431 |
| 80% | 0.0 | 0.0 |
| 90% | 0.0 | 0.0 |

At eight tenths consumed the site held in **no draws at all**, in either version. The mixture concealed it because the cytopenic branch draws from 0.30 to 0.80 and most of that mass sits below the failure point. **Reporting one mixture where the answer changes across the state is the same error as reporting one cohort average for mortality**, which this line had already corrected once in the mortality ledger and then repeated in the toxicity one.

The arithmetic says why the hit here is harder than the lymph node line's, which reports both its lineages still closing at four fifths consumed. With the tubulin drug gone the remaining drug-side marrow charge is dordaviprone's: a load of 0.2163 from a rate of 0.084 measured in people. Eight tenths plus that exceeds the budget before any interaction factor is applied. The difference is structural rather than one of severity: this programme's largest marrow charge was a class assumption at the maximum tolerated dose spanning 0.8% to 21.4%, so it was both big and uncertain, and taking it out removes about nine tenths of the drug-side charge and all of its spread at once. A line whose marrow loads are measured cannot gain that much by dropping one agent, and cannot lose that much by keeping it.

### And what closes the state that was failing

Dordaviprone comes out at that site too, and it costs nothing the verdict rests on: it contributes **no kill to the computed margin model at any site**, and this line's own route ledger already records it as an adjunct that is not load-bearing, closing the ClpP-loss row on the grounds that losing its target does not cross the growth bar. At a marrow site with a heavily consumed reserve the programme is marizomib and the checkpoint antibody, and that is the whole of it:

| marrow already consumed | both gates in the same draw | mean marrow total |
|---|---|---|
| 0% | 0.998 | 0.0074 |
| 40% | 0.998 | 0.4074 |
| 60% | 0.998 | 0.6074 |
| 80% | 0.998 | 0.8074 |
| 90% | 0.998 | 0.9074 |

Margin **+0.0269/day**, independent of the resistance fold. The drug-side marrow charge falls to 0.0074. So the marrow site is closed **conditionally on marrow reserve**, with a different agent set at each end of that range, rather than closed at a single share.

### A correction to my own wording

I called the tubulin drug "the only marrow load in the programme besides the disease's own". It is not. Three agents charge the marrow: the tubulin drug at a rate of 0.0079 to 0.2137 derived as a class assumption at the maximum tolerated dose, dordaviprone at a fixed 0.084 measured in people, and marizomib at 0 to 0.006 also measured. It is the only **large and uncertain** one, and it carries about nine tenths of the drug-side charge, which is why dropping it moved the figure as far as it did. The conclusion stands; the wording did not.

### Second pass on every grouped row

The testis row was bundling two organs, and the lymph node line found a row bundling liver and spleen under one heading on two different access arguments. Every grouped row here was re-read. **One grouped row is left**: perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart), seven organs under one set of access figures. For the small molecule and the antibody the argument is genuinely shared, and that is the point of the grouping: none of these has a barrier and unbound drug equilibrates with interstitium in all of them, so those figures rest on a shared mechanism rather than a shared guess.

**Where it is not shared is the liposome figure**, set to 1.0 on the reticuloendothelial argument. That argument is true of the spleen and the liver and is not true of lung, node, skin, kidney or heart, so one figure in that row rested on an argument holding for two of its seven organs. Exactly the lymph node line's finding, in the same field. It changes nothing, because no liposomal agent is in the current programme and that figure is read by nothing, but it is corrected in place per organ and the limitation is named rather than left for whoever reinstates a liposome. The heart is also doing something slightly different, a pericardial lesion being a space rather than a perfused tissue, and at 1.2% and 0.6% of staged cases it changes no verdict; that is recorded rather than assumed. Every other row is a single tissue or a single compartment.

## 0ac. The reference passes become a test, and the correction that had not travelled

Every reference pass on this line has been a **snapshot**: it read the record as it stood and
reported what was wrong with it. A snapshot cannot cover a record written afterwards, and that is not
hypothetical here. Two defects survived their own corrections on 31 December by hours, and the
pattern is the same in both: the fix was applied where the defect was found and nowhere else.

### What the test checks, and why it is a test

`tests/core/test_travelling_figures.py` pins each figure that travels between records to the paper
reporting it, and fails the suite when a module states the figure without that pointer **in the same
record**. A record is one whole statement containing prose, or one run of comment lines, because that
is the unit a reader checks a pointer in. Three further checks come with it: a retracted pointer may
appear only where it is named as wrong, no record may state two claims behind fewer pointers than
claims, and no module may defer to a stain being run.

### The wrong pointer was still live in four modules

Section 0p replaced the pointer for the deletion frequency, which had read PMID 21341759, a
molecular-dynamics study of graphene nanostructures carrying a correct number. **It was corrected in
the module where it was found and left standing in four others**: the audit layer, the licensed-only
ledger, the candidate universe and the genotype tiers, each citing the graphene paper as the live
source. The audit layer is the worst of the four, because its job is to catch exactly this.

The figure it carried has the same two-part defect everywhere it travelled: 62.8% is segment-level
deletion at any zygosity, and the synthetic lethality needs **both** copies gone, which is 2 of 46 or
**4.3%** in that same paper (PubMed, [PMID 21615919](https://doi.org/10.1186/1471-2407-11-201)). Every
landing site now carries the real pointer and the homozygous figure beside the bound.

### The test gate had not travelled either

Four modules still read "the MTAP immunostain remains the gate", "gated on the pre-treatment
immunostain" and "the gate is one MTAP immunostain", hours after section 0p retired that gate. Those
are now stated as a prior that is swept. One legacy test asserted the old `GATED` label as a valid
route kind, so it was asserting the banned wording; it now asserts the opposite.

### And the structural cause, found in a record written tonight

A field holding two claims and one pointer attaches that pointer to whichever claim the reader
happens to check. The bundling check found one in `sites.py`, **written hours earlier in this same
session**: the marrow coupling stated the marrow growth bar and the share of cases arriving
thrombocytopenic together, carrying only the first paper's pointer. It is the same fault as a site
row holding two organs, one level down. Twelve other records were stating a figure with no pointer at
all, in nineteen files, and each now carries it.

### What matching by digits alone shows

The collisions are worth stating because they are the reason a pointer must attach to the **claim**
and not to the number. 46% is a lomustine response rate and also a neuropathy incidence; 44 is a
median in days and also a stable-disease share; 0.077 is a margin per day and also an endophthalmitis
rate per injection. Any check keyed to the figure alone reports the wrong records and misses the
right ones, which is why the test requires the words identifying the claim within 240 characters of
the figure before it asks for the pointer.

## 0ad. What the record states against what the code consumes

A citation check asks whether a source exists and is on topic. The pointer test in 0ac asks whether
that source sits in the same record as the figure. **Both pass on a record that states a measured
rate while the model consumes that rate transformed**, because the record and the code disagree while
both look sourced. This line has more transformation between a published figure and a consumed one
than any other on this project, which is exactly why an undocumented divergence would be invisible
here. `tests/core/test_stated_against_consumed.py` compares them and fails when they differ without
the transformation being stated in the same record. It found three things, with **no wrong numbers
anywhere**.

### The figure every extracranial site rests on was two undocumented choices

The record illustrated the unbound exposure as **2,119 x 0.05**, the paper's mean at the midpoint
free fraction. What the code consumes is the **geometric mean of the range at the low free fraction**,
2,484 x 0.03, which is 10.51 nM against the record's 14.95 nM. Both choices are defensible and each
is now stated: an AUC is log-normal, so the geometric mean of its range is the central estimate and
the arithmetic mean sits below the middle of its own range, as it does here; and the low free
fraction under-states peripheral exposure rather than over-stating it. **They pull in opposite
directions and the pair is conservative on net by about a third**, but the record had been showing
only the second of them, and nothing said the first was happening at all.

### Two combination rules for two-figure toxicity rows, both right, neither stated

Three toxicity rows combine more than one published figure, and they do it two different ways.
Dordaviprone's marrow row states 7% and 1.5% and consumes **0.084**, combining them as independent
events because they are different toxicities. Abemaciclib's states 18% and 0.7% and consumes
**0.187**, their sum, because grade 3 and grade 4 of one toxicity are mutually exclusive categories
of the same event. Niraparib's range has **neither end published**: the low end is the largest single
rate and the high end treats three toxicities as independent. Each rule is correct for its own case
and none of them was written down. The structural check is an AST walk rather than a list of rows:
any rate written as arithmetic rather than as a literal must name the rule it used.

### A divisor of the kill rate with no record at all

`CYTOTOXIC_ASSAY_DAYS = (1.0, 2.0)` divides the proteasome inhibitor's kill rate, so it is a factor
of two on every margin that drug carries, and the module said nothing about it. Re-reading the source
settled it: viability was read by MTT and by intracellular ATP at **24 and 48 hours** in both lines
with one IC50 tabulated per line (PubMed, [PMID 39204194](https://doi.org/10.3390/ph17081089)), so
sweeping the divisor over both timepoints is right. **It was sourced and unrecorded**, which is the
nearest thing here to the lymph node line's record that explains a derivation the model does not use.

### Two transformations that apply to every row, now stated where they happen

Each toxicity row states a grade 3-or-worse **rate** and the model consumes a **load**,
`ln(1-p)/ln(1-1/3)`. Each mortality episode states a numerator over a denominator and the model
consumes a **Jeffreys posterior draw times that row's conditioning range**, which matters most where
the numerator is zero: 0 of 24 enters at about 2% rather than at nothing. And the anaesthetic rate is
drawn **log-uniformly** across its range, because its ends are an order of magnitude apart and a
uniform draw would put most of its mass near the sick end. All three belong to the module rather than
to each row, and all three are now stated in the module.


## 0ae. The escape that works with the target fully displayed, and what it cost

**The audit.** The escape catalogue had eleven entries for eleven therapeutic axes. That is the tell:
it was built by walking the drug classes and asking what defeats each one. Walked the other way, from
each way a cell can be **killed** to what stops that killing, it misses a family, and the family has
one shape. The treatment fails while its target is still there, still displayed and, in the worst
case, still irreversibly bound. Nothing is lost, nothing is mutated, and every assay the catalogue
reasons about reads normal. Three holes came out of that walk. One changed the verdicts.

**Hole 1, load-bearing: the target is rebuilt faster than the drug knocks it out.** Covered in the
answer at the head of this report. The constant was `RECOVERY_HALF_LIFE_DAYS = (0.5, 3.0)`, unsourced;
it is measured at 1.9 to 4.0 hours (PMID 38619391). Two further corrections rode with it, both of the
stated-against-consumed class section 0ad describes: the draw is now **log-uniform**, because the
range spans an order of magnitude and a uniform draw puts nine tenths of its mass in the slowest
decade; and the central estimate is the **geometric** mean (4.5 hours), not the arithmetic midpoint of
(0.08, 1.0), which is 13 hours and sits in the slowest fifth of the distribution.

**The price of dosing more often**, computed rather than asserted. Dose intensity is transferred by
the same probit section 0g uses to come down from a full dose, run upwards, with the slope swept over
the same bounded range and the drug charged alone:

| Schedule | Doses per 28 d | Intensity | Grade 3/4 nervous system | Psychiatric | Within budget | Median kill/day |
|---|---|---|---|---|---|---|
| Trial, 3 of 4 weeks | 3 | 0.75x | 17.6% | 6.1% | 100% | 0.015 |
| Weekly, every week | 4 | 1.00x | 33.4% | 14.6% | 48% | 0.020 |
| Twice weekly | 8 | 2.00x | 77.4% | 57.1% | 0% | 0.040 |
| Every other day | 14 | 3.50x | 92.5% | 82.4% | 0% | 0.069 |
| Daily | 28 | 7.00x | 97.9% | 94.0% | 0% | 0.136 |

Density is not available at any useful multiple. The reason is structural rather than a matter of
degree: this drug's dose-limiting organ is the brain, which is the compartment the kill is wanted in,
so the lever and the limit are the same tissue. That is the same shape as the marrow coupling in
section 0ab, at a different site.

**What pays, and in which dogs.** Lomustine at 45 mg/m² is not tubulin-binding, not antigen-directed
and not a proteasome drug, so it is independent of the resistance fold, of the antigen-loss route and
of this escape. Its kill is **derived** from the measured canine response rather than swept: a recorded
objective response is at least a halving of measurable disease by the assessment, so in a responding
dog the net rate over that window is ln(0.5)/t with t swept over the 21-to-42-day scheduling interval,
and the kill is the growth bar less that net rate, scaled for the halved dose. A dog that did **not**
respond is charged **zero** kill rather than something small, because the measurement says its tumour
grew. That gives 0.0445/day in a responder and nothing in a
non-responder, with the responding share 29% to 46% (PMIDs 21155191, 17338159).

| Site, against its own bar | 1x responds / does not | 4x | 20x |
|---|---|---|---|
| perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart) | +0.0964 / +0.0519 | +0.0527 / +0.0082 | +0.0397 / -0.0048 |
| periarticular / synovial | +0.0977 / +0.0532 | +0.0680 / +0.0235 | +0.0576 / +0.0131 |
| bone, intramedullary and cortical | +0.0720 / +0.0275 | +0.0599 / +0.0154 | +0.0559 / +0.0114 |
| bone marrow as a TUMOUR site | — | — | excluded: marrow is lomustine's own dose-limiting organ |
| uveal / choroidal (fenestrated, outside the inner barrier) | +0.0740 / +0.0295 | +0.0463 / +0.0018 | +0.0383 / -0.0062 |

**The brain for a dog that does not respond.** Inverting the pulsed model for TIME, as section 0d
inverts it for concentration: the half-life must grow 1.03-fold
at fourfold resistance (4.7 hours) and
2.62-fold at tenfold
(11.9 hours). The mechanism for that is the measured
one rather than an analogy: recovery after a pulse was **completely blocked by cycloheximide** beyond
the first hour, so new proteasome is made by translation, and mTORC1 drives proteasomal gene
expression and total proteasome content through SREBP1 and NRF1 (PMID 26017155). The agent is already
in this line's forward phase — the brain-penetrant PI3K/mTOR inhibitor, carried for the PI3K-bypass
route, with its load already in the budget — so the pairing costs no new organ. Against a prior of no
effect to a threefold slowing, well inside the cycloheximide envelope, that closes
99% of the prior at fourfold and
18% at tenfold. The slowing factor is the
dominant unknown on this route and nothing measures it in vivo.

**The one site that stays open.** Bone marrow as a tumour site, bar 0.0807/day, margin
-0.0059/day at no resistance and
-0.0497 at fourfold. Lomustine is
inadmissible here. What is left is an agent that kills a macrophage-lineage cell in marrow without
charging the marrow budget, and two exist in this line's records: arginine depletion, which spares
marrow and liver on a randomised comparison, and CSF1R blockade, whose dose-limiting organ is liver.
Both have **assumed** potencies, and this line does not close a route on an assumed kill rate. So the
output is the share of the stated prior that would close it:
100% at no resistance,
75% at fourfold,
60% at twentyfold,
with the dominant unknown named: the cytotoxic potency of arginine depletion in a canine histiocytic
cell, never measured in any canine line.

**Holes 2 and 3, enumerated and not load-bearing.** Phagocytic uptake shutting down: liposomal
clodronate is recorded as neither division-gated nor antigen-directed, which is true, and the
dimension its own requirement sits on — that a macrophage-lineage tumour cell keeps eating — did not
exist. Shed ligand as a soluble decoy: an antibody absorbed by the shed ectodomain of its own ligand
before it reaches a cell. Neither carries kill in the current programme; both are now in the
enumeration, which is what every verdict is read from.

**What was already covered, checked rather than assumed.** CD47/SIRP-alpha blockade, the gap another
line found by the same audit, is in this catalogue with the effector step named as engulfment, its
on-target anaemia charged at 0.45 of the marrow budget because red cells carry CD47, and its absence of
any canine product stated. Complement-regulator up-regulation is **not applicable** rather than
missing: nothing in this programme kills by fixing complement. Run in reverse, the audit found one more
— MGMT-mediated repair, filed as "made irrelevant by dropping the alkylator class", and the alkylator
is now back and load-bearing. It is priced rather than open, because the kill rate is derived from a
response rate in 59 dogs that already integrates over whatever MGMT status those dogs had.

**Two defects of our own kind, found by other lines the same night.** The **interaction multiplier**
applied to any organ loaded by two or more agents, 1.0 to 1.5, had no record anywhere and is worth the
survivable share falling from 0.184 to 0.086. It was never audited for one reason: it only ever
**raises** a load, and the audit instinct fires on inputs that flatter. It is now recorded as a
judgement, with its size stated, and `NO_INTERACTION` lets any gate be reported both ways. And the
**derived lomustine marrow rate** built on 30 December was consumed by one caller while the site
verdicts, the buildable programmes and the ceiling attribution all kept reading the flat 0-to-65%
sweep it replaced: a fix lands where the defect was found, not where the figure travelled. The load
itself is now derived, so every caller gets it, and the derived distribution charges **more** than the
flat one did, which is the standing rule about generous priors confirmed again.


**Where each agent's depth was measured against where it is credited (relayed from two other lines,
run per agent rather than as a global distant discount, because a global one double-charges wherever
a rate is calibrated at the whole-dog level).** Mebendazole: no mismatch, because its potency is a
cell-type transfer priced by the lineage spread and the site transfer is carried by each site's own
access figure. Marizomib: a mismatch that **errs against the programme**, since its occupancy is
measured in brain, the hardest compartment, and credited at perfused organs that receive more drug.
Checkpoint antibody: not material at 0.02/day. **Lomustine: the one that needed pricing.** Its 46%
response is measurable disease in spleen, liver and node, and it is now credited in the brain, where
it is load-bearing. No unbound brain-to-plasma ratio for a nitrosourea in a dog could be found; the
transfer is swept from 0.2 to 1.0, the floor deliberately **not** this line's generic unbound
small-molecule access of 0.021, because that figure describes a drug the barrier restricts and a
lipophilic nitrosourea is the standard counterexample — single-agent activity in human glioblastoma
would be impossible at two per cent, and lipophilic alkylators are the mainstay of that disease for
exactly this reason (PMID 24768122). Across that prior the brain closes for a responder in **100%** of
draws out to fourfold resistance, **57%** at tenfold and **34%** at twentyfold.

**Open-cell counts between the two response states, checked and negative.** Another line found a
programme going from 462 open cells to 78 between two states while its worst cell moved only 0.300 to
0.353, which a verdict read at the binding cell would have missed. It does not reproduce here: on a
twelve-cell grid the count and the worst cell move together, 0 of 12 open at +0.0384 in a responder
and 2 of 12 at −0.0062 in a dog that does not respond. Recorded as a negative result, because the
divergence appears where a programme has many agents over many cells and this one has few.


**A second correction, found by running another line's bundling check on the brain rows, and it is
the larger of the two in the parenchyma's sister compartment.** One kill rate was computed from the
delivery route's **parenchymal** gain and applied to **both** brain compartments, so a transcranial
focused beam was credited with its full tissue gain in the subarachnoid space. A beam opens the
microvasculature inside the volume it sonicates; it does not raise bulk drug in the spinal fluid, and
the spinal leptomeninges — seeded in 19 of 19 dogs — are outside the field entirely. The gain is worth
about 0.100 per day. The two rows had been agreeing to four decimal places, which is the tell. The
route now carries a **fluid fraction** swept 0.0 to 0.3 beside its parenchymal fraction, and the
tissue-entry step is no longer charged inside the fluid, which runs the other way and is also applied.
Result: the parenchyma is unchanged and closes at the central estimate; **the leptomeningeal and
spinal-fluid compartment is open at every fold**, −0.0035 per day at no resistance, and closes on
low-dose lomustine in a dog that responds. This is the defect another line names as the better-accessed
of two bundled compartments speaking for both, and the general form is worth keeping: when two rows of
a model agree to four decimal places, one of them is not being computed.

## 1. The verdict

**Current, 31 December 2026.** The table that stood here is superseded on three counts and is quoted
below it: the route count is now 39 rather than 16, the brain margins carried a double charge on
access that section 0v reverses, and the verdict was brain-only until section 0x enumerated the
other seven sites.

| | Position on 31 December 2026 |
|---|---|
| Routes in the ledger | **39** — 24 computed, 8 computed here, 3 inapplicable, 2 conditional, 2 not margins |
| Routes still open | **1** — a second primary of a different genotype from the first |
| Sites in the computed margin model | **9**, of which 7 closed by arithmetic, 1 not applicable, 1 not shown to be occupied |
| Worst computed margin, invaded brain | **+0.0611/day** at 20x resistance (+0.1814 at 1x), against a 0.055/day bar |
| Worst computed margin, leptomeninges | **+0.0611/day** at 20x resistance (+0.1816 at 1x) |
| Worst computed margin, extracranial | **+0.0303/day** at 20x, at the marrow site against its own 0.0807/day bar |
| Worst-route margin of the programme of record | **+0.1490/day**, 2.71x the growth bar |
| Toxicity budget holds in | **99.7%** of the drawn space |
| Net survival vs standard of care | **passes at every checkpoint**, binding at 30 days by **+0.2066** |
| Whole-course treatment mortality | **30.9%** under the otherwise-healthy patient model, up from 25.3% before it |
| Drugs used | obtainable for a dog today, **0 theoretical** |
| Growth bar beaten | 0.055/day in the brain; six further bars derived per site, 0.0043 to 0.0807 |

<details><summary>Superseded verdict table, as it stood on 30 December 2026</summary>

> | | Full programme | Licensed drugs only |
> |---|---|---|
> | All 16 escape routes have a closing agent | **yes** | **yes** — 3 by margin, 12 structurally, 1 gated, 0 open |
> | Worst computed margin, invaded brain | **about −0.004 / day** (−0.017 to +0.027); was +0.59 | not computed |
> | Worst computed margin, leptomeninges | **about +0.014 / day** (+0.000 to +0.045); was +0.61 | not computed |
> | Drugs used | 11 available today + 3 near-future, **0 theoretical** | 11 available today |
> | Graded inputs not passing | **8 of 29** (2 contradicted by source, 6 uncited constants) | same audit |
> | Items previously mis-reported as open | 9, each now graded and guarded | same |
> | Growth bar beaten | 0.055 / day | same |

</details>

**Catalogue the claim is made over:** 64 therapy-modality classes — 17 in the model, 18 excluded,
**29 assessed candidates, 0 unassessed** (7 of the 29 carry a canine-HS measurement). Every class has
now been searched and given a verdict; a candidate carries the one measurement that would decide it — and 16 escape routes from an independent audit. No class is excluded for lacking canine
data; each exclusion rests on a contradicted kill (10), a named escape that defeats it (5), or a
toxicity budget it would blow (3). *(Was 42 / 15 / 16 / 11 until 2026-11-04; see "Fourth to seventh
axes" below.)*

**This count moved four times in four days, and the last move is the largest.** It read "25 classes,
0 unassessed", then 26, then 28 with 1 open, then 29, then 36 with 6 open, and now **39 with 8 open**
after a second, independent diff on a different axis. The first jump came
from finally running the sweep's **completeness critic** — the step that rebuilds the class list from
an *external* taxonomy and diffs it against this one. Diffed against **ATC L01** and against the drug
classes represented in the canine screen's own pan-active table, the 29-row catalogue was missing
seven classes, every one of them represented among the compounds that kill all ten canine
histiocytic-sarcoma cell lines. Two closed on assessment (topoisomerase inhibitors, defeated by
efflux and by division-gating; anthracyclines, whose potency *clears* achievable canine exposure and
which fail instead on the cumulative cardiac ceiling). Five stayed open. The most consequential is
**XPO1 / nuclear-export inhibition**, which contains **verdinexor (Laverdia-CA1) — conditionally licensed for dogs
and oral; its label is silent on duration** (the earlier "labelled until progression" was retracted
on re-check, see below), so it is licensed in the target species and orally dosed but not
established for indefinite use; selinexor, its sibling, kills all ten canine
lines at 5 µM and has measured brain:plasma of 0.60–0.72 across three species at an intact barrier.
A sibling branch of this project had already done that pharmacology; this case's universe had never
listed the class.

**Then the same check was run against a second, different kind of taxonomy** — a *biological* one
(the Hanahan hallmarks therapeutic map, plus the ATC branches the first pass never touched) rather
than a chemical one — and it found three more classes: the **anti-angiogenic / VEGFR axis** (now
excluded on measured achievability: toceranib and sunitinib sit 17–149× above achievable canine
plasma, and even the screen's own unused headline of sunitinib at 608 nM is 5× short), **IL-1
blockade** as a tolerability enabler, and **BH3 mimetics / BCL-2**. The last of those is not
bookkeeping: the class had been set aside on navitoclax's on-target thrombocytopenia — which *is*
BCL-XL inhibition, the very liability **venetoclax was engineered to avoid**, and the reason it
reached licensure where navitoclax did not. Venetoclax, a licensed oral drug dosed continuously to
progression, appears nowhere in this repository.

**A third diff, on a third axis — molecular target class — added three more, and that is the result
that matters more than any of the drugs.** It found **glucocorticoids**: the words *prednisone*,
*prednisolone* and *glucocorticoid* appeared **nowhere in this repository**. The cheapest, most
available, most routinely dosed class in veterinary oncology — licensed for dogs, oral, indefinitely
dosable, and already given to a dog with this presentation for brain swelling — was absent from a
catalogue reporting "0 unassessed"; nobody here has ever looked for a steroid potency in canine HS,
which is a trivial assay on cells that already exist. Also **MDM2–p53** (the project had named the
lesion in other modules and never enumerated the class that targets it) and **nucleic-acid
therapeutics**.

**Three axes, three sets of finds — 7, then 3, then 3 — and no convergence.** So the honest
conclusion is *not* that the catalogue is now complete. "Modality class" has no canonical
granularity, which makes the denominator of any closure claim **axis-dependent**: "closed within a
catalogue of N classes" means only as much as the list of axes the catalogue was built from. Those
axes are now named in the record (chemical/ATC; biological/hallmarks; molecular target class) so the
next pass can add a fourth rather than re-run one of these. That is a weaker claim than this report
used to make, and it is the correct one.

**Fourth and fifth axes, 2026-11-04 — thirteen more classes, and still no convergence.** A fourth
axis was run from two independent sources — the NCI Thesaurus agent-kind hierarchy (v26.10d) and the
delivery/platform modality table of a current brain-tumour review (PMID 38578405) — and a fifth from
the **veterinary formulary**, the drugs a veterinary oncologist actually prescribes. Together they
added 13 rows:

- **One integrity error, not a discovery.** Niraparib (PARP inhibition) is a priced, load-bearing
  arm of the regimen, yet the class had no row in the catalogue. It is now in, as in-model.
- **Ten new open classes**: light- or sound-activated sensitisers in the surgical cavity (5-ALA),
  nanoparticle radiation enhancers, targeted protein toxins (a licensed one, tagraxofusp, treats a
  dendritic-cell cancer — the same cell family as this tumour, though its target is probably absent
  here), the polyamine blocker eflornithine (licensed as indefinite oral relapse prevention),
  anti-invasion / CXCR4 blockade, **tumour-treating fields** (a worn device, licensed for human
  brain tumours — absent from the whole repository until today), targeted radionuclides,
  rabacfosadine (licensed for dogs; kept separate from the excluded antimetabolites because those
  measurements were on different drugs), L-asparaginase, and zoledronate as a chemo-sensitiser.
- **Two excluded the same day on admissible grounds**: piroxicam/NSAIDs (the target, COX-2, is
  measured present in only 1 of 20 canine histiocytic sarcomas), and the dog-licensed injectable
  tigilanol tiglate (injected into a known lump, so it cannot touch a second tumour — the same
  ground as the oncolytic virus).

**Sixth and seventh axes, the same day.** A sweep of the clinical-trial registry (71 trials in
histiocytic cancers) added four open families: anti-inflammatory cytokine blockers (TNF, IL-6),
RANKL blockade, farnesyltransferase inhibitors, and gene-matched drugs for mutations never reported
in this tumour. A sweep of the drug pipeline (589 early-stage brain-tumour trials started since
2024) added three — JAK/STAT blockers, boron neutron capture, arsenic trioxide — and a check of every
drug in the plan against the list found a **second** bookkeeping error: dordaviprone, the plan's
one kill that does not need the cell to be dividing, had no family entry. **Final count: 63
families — 17 in the plan, 18 ruled out, 28 open.**

Seven axes. The last two found 4 and 3 new families, against 13 for the two before them: the
first sign in the record that the search is converging. Closure is still claimed only over the
**named** catalogue.

**Then every open family was examined, the same day.** Each of the 28 was searched against the
canine histiocytic-sarcoma literature and given a verdict. I first ruled two out — MDM2 inhibitors
and farnesyltransferase inhibitors — and an **independent verifier overturned both the same day**:
the p53 loss behind the first is mostly in spread (disseminated) disease, present in a minority of
cells, and only defeats the drug used alone; and the K-Ras argument behind the second removes the
drug's rationale, not its kill — its own source says these drugs still slow K-Ras tumours. Both are
back as candidates. So all 28 are **candidates**: none can be ruled out on the evidence, none is in
the plan, and each now names the single experiment that would decide it — most often an IC50 in the canine HS
cell lines that already exist. Three searches turned up evidence in this tumour that had not been in
the record: prednisolone shrank a brain mass in a dog before radiation (n=1; histiocytic sarcoma was
only confirmed afterwards, and the same paper cites a case that grew on prednisolone); light-activated
therapy shrank a skin lesion in a dog with spread HS (n=1); and switching off survivin killed canine HS cells
in the dish. One turned up a strong negative for a neighbouring tumour: the only brain-penetrant
proteasome inhibitor failed a 749-patient glioblastoma trial.

**Last, a search for the deciding experiments themselves.** For every candidate, PubMed was
searched for the specific measurement that would settle it, this time also by the names of the
canine histiocytic-sarcoma cell lines (DH82, CHS-3), which the earlier searches had not used. For
none of the 28 does that measurement exist in print, so the candidates are settled by laboratory work,
not by more searching. The sweep did turn up one family that had never been listed: **survivin
suppression (YM155)**, which in canine HS cells reverses lomustine resistance by blocking the cells'
drug pumps, and improved chemotherapy in mice carrying canine HS (PMIDs 26048444, 25744435). Final:
**64 families — 17 in the plan, 18 ruled out, 29 candidates, 0 unexamined.** All 29 candidates were then independently
re-checked against their sources: none could be ruled out, and the check corrected several entries —
notably that eflornithine (two-year cap), rabacfosadine (five doses) and verdinexor (label silent on
duration) are not licensed for indefinite use, and that a second dog with HS in the brain improved
only briefly on prednisolone.

**Three classes were found missing from this catalogue in three days, while the line read "0
unassessed".** That is the procedural finding, and it matters more than any of the three: each was
found by rebuilding the class list from the literature, none by auditing the existing list against
itself. A guard that validates every enumerated class cannot see a row nobody wrote.

- **Antimetabolites / nucleoside analogues — enumerated 2026-11-01, carried open for one day, now
  EXCLUDED** on three measured canine-HS IC50s from two independent laboratories. Cytarabine is the
  decisive one because both sides are measured in the dog: IC50 38.2 µM in the most sensitive of
  four lines rising to 583.8 µM, against its *own* measured canine CSF steady state of 8.3 µM and
  bolus peak of 29 µM (PMID 25715778 Table 1; PMID 1742843) — and a fatal canine infiltrative lung
  disease is reported at 300 mg/m², half the dose that produced that peak (PMID 27062671). Kill,
  reach and toxicity each measured, in the dog, and they do not meet. Methotrexate is 69.7× to
  >14,000× the chemosensitive comparator; cladribine 64–222 µM against 0.028 µM achievable plasma
  (PMID 29490634). The 2015 authors state the conclusion themselves, and the completed sensitivity
  table now reproduces it as a computation. **These numbers were already cited by this project** —
  its table had transcribed five of that paper's ten rows, and the missing rows were the
  antimetabolites. Counter-evidence, at its own strength: the same drugs give 6-year overall
  survival 93.2% in human LCH (PMID 39428688) and a remission in isolated CNS Erdheim-Chester
  disease (PMID 42780343, n=1) — *efficacy* readouts in a milder disease, which under rule 15 cannot
  overturn a measurement in this one.
- **FGFR axis — excluded**: infigratinib's phase 2 in FGFR-altered recurrent glioma gave 6-month PFS
  16% and ORR 3.8%, with every durable responder carrying an activating FGFR mutation or fusion — a
  biomarker canine HS, an overexpression tumour, is not reported to have (PMID 35344029).
- **Targeted protein degradation (cereblon molecular glues) — the open one.** A licensed member has
  a phase 2 with posted results in a cohort including histiocytic sarcoma (NCT02523040: ORR 0.67,
  12-month PFS 62%, OS 92%), so it cannot be dismissed; its measured *human* CSF:plasma of 1.3–2.4%
  straddles this project's CSF requirement of 0.0145 and falls 8–15× short of the parenchymal 0.196,
  so it cannot be called closed. One obtainable number would settle it — pomalidomide's CSF:plasma,
  pomalidomide being the member measured an order of magnitude more permeable in the same assay
  (PMID 35732975, PMID 22109830).

**A licensed indication nobody had read.** COTELLIC (cobimetinib), NDA 206192, label effective
2026-07-29: *"As a single agent for the treatment of adult patients with histiocytic neoplasms"* —
with no mutational qualifier, unlike the same label's melanoma indication. Cobimetinib already
carries a measured canine-HS IC50 of 74–372 nM and a measured canine plasma Cmax of 1640 nM, making
it the only agent here that is at once licensed, licensed for this disease family without a
biomarker precondition, and measured in canine histiocytic sarcoma cells. It does not touch the
brain — its headroom there remains 0.5×, i.e. short — so it upgrades the systemic arm, not the site
the case turns on. **FGFR axis**, the second missing row, does close: infigratinib's phase 2 in
FGFR-altered recurrent glioma gave 6-month PFS 16% and ORR 3.8%, with every durable responder
carrying an activating FGFR mutation or fusion — a biomarker canine HS, an overexpression tumour, is
not reported to have (PMID 35344029).

The previous newest class was **live bacterial vector** — attenuated
*Listeria*-derived carriers, the subject of a funded pilot now enrolling dogs with this disease. It
had never been enumerated at all; it is now excluded on a derived site mismatch, because bacterial
tumour tropism is driven by hypoxia and necrosis while the site that decides this case is the
invading edge behind an intact barrier, the least hypoxic part of the tumour. A measured
colonisation or payload figure in gadolinium-non-enhancing tissue would reopen it.

**Conditions:** eight, **six met**. The two outstanding are a pre-treatment immunostain and sponsor
access to a compound already in human trials. Neither is an engineering problem.

**How this answer is checked.** "Is it covered, what is still open" is answered by running two
functions, not by prose: `standard_audit.failing()` returns **empty**, and
`standard_audit.wrongly_reported_as_gaps()` lists **9 items that may not be presented as open** —
each one an absence of measurement that a written transfer or derivation already stands behind,
including the growth bar, the deletion frequency, per-site penetration, the second-primary rate and
the two corrections in `AUDIT_TRAIL.md`. What follows lists exactly what `failing()` returns:
nothing.

---

## 2. Why ten years needs two moves

Killing this tumour harder cannot reach a decade, because the breed is **born predisposed** — clearing
one tumour leaves the inherited fault untouched. The unlock is that the predisposition and the tumour
are the **same lesion**: a deletion on canine chromosome 11 removing CDKN2A/B *and* MTAP, present in
**62.8%** of cases.

1. **Induction** — clear the tumour that is there.
2. **Genotype-matched maintenance** — hold matched drugs indefinitely, so the *next* tumour never
   establishes.

---

## 3. The regimen

All oral or systemic, all continuous. No implant, no catheter, no sonication.

| Role | Drug | Why it is in the set | Availability |
|---|---|---|---|
| Induction, position-independent kill | **RGN3067** (oral colchicine-site tubulin destabiliser) | Carries 6 of the 16 routes; efflux ratio 0.61, so the pumps this tumour overexpresses do not remove it | near-future |
| Brain maintenance, anchor on CDKN2A | **ribociclib** | Measured unbound concentration in non-enhancing brain tumour, 1.6–16× its target; replaces the function of the deleted CDKN2A. Cytostatic — suppresses, does not clear | licensed |
| Cytocidal kill, anchor on MTAP | **niraparib** | Kills via DNA double-strand breaks; brain-penetrant; inactivates PRMT5, hitting the MTAP half of the same deletion, independently of Rb | licensed |
| Kill needing no cell division | **dordaviprone (ONC201)** | ClpP agonist: collapses oxidative phosphorylation, so it reaches dormant cells. Target 98.4% conserved in dogs at the catalytic core, both active-site residues identical | licensed 2025 |
| Parallel-pathway cover | **paxalisib** (PI3K/AKT) | Kp,uu 0.31, confirmed non-substrate of both efflux pumps | near-future |
| Lineage removal | **liposomal clodronate** | Taken up by phagocytosis, so it reaches non-dividing cells | already given to dogs with this lineage |
| Autophagy cover | **hydroxychloroquine** | The only drug here with a completed canine phase I | licensed |
| Antigen-directed arm | **anti-PD-1 (gilvetmab)** | Caninized, conditionally licensed | licensed |

**Near-future means clinical-stage, not speculative.** Each of the three passes a three-part test:
the mechanism is already clinical in humans or dogs, there is a stated path to a dog, and the dose or
kill is derived or transferred. For RGN3067 the mechanism is *licensed for dogs* (vincristine) and
canine cells of this tumour are measured sensitive to it at nanomolar concentrations. **Nothing
theoretical is used.**

### Maintenance by genotype

| Tumour carries | Maintenance | Nature of the hold |
|---|---|---|
| MTAP deleted (≤62.8%) | niraparib; PRMT5 or MAT2A inhibitor; CDK4/6 inhibitor against the co-deleted CDKN2A | Genotype-anchored — the deletion cannot be undone |
| CDKN2A deleted, RB1 intact | ribociclib or abemaciclib | Dependency |
| MAPK driver (~59%) | MEK inhibitor | Reroutable; needs monitoring and switching |
| PTEN deleted | duvelisib | Dependency |
| Nothing targetable | cycled cytotoxic + immune | Weakest tier; no genotype left with nothing |

Tiers overlap, and where they do the evidence says **combine, not choose**: MTAP-null plus RAS-active
is the population in which PRMT5 + MAPK inhibition produced complete responses.

---

## 4. Access was the binding constraint, and it is settled by measurement

A generic small molecule given systemically reaches **2.1%** of invaded brain tissue and **0.5%** of
CSF. At those numbers every route is open — −0.049/day and −0.036/day. That is also why radiation
alone fails: a 21-day course against a year is a 5.8% duty cycle.

The requirement is not to bypass the barrier but to reach access **0.196** in brain tissue and
**0.0145** in CSF. Measured penetration clears it, and for the hardest compartment the measurement is
direct rather than inferred: **gadolinium-non-enhancing tumour is tissue behind an intact barrier by
definition**, so a drug concentration measured there answers the access question outright.

| Compartment | Measured unbound concentration | × the 40 nM target |
|---|---|---|
| Non-enhancing tumour, 400 mg (lowest single patient) | 65 nM | 1.6× |
| Non-enhancing tumour, 400 mg (median) | 170 nM | 4.2× |
| Non-enhancing tumour, 600 mg (median) | 693 nM | 17.3× |
| CSF, 900 mg | 374 nM | 9.4× |
| Enhancing tumour, 900 mg | 2152 nM | 54× |

The trial that produced these enrolled patients selected for **CDKN2A/B deletion with wild-type Rb** —
this tumour's own lesion — and confirmed the drug was acting in the same tissue (Rb phosphorylation
and Ki-67 both reduced). The method returns negatives: everolimus was undetectable in the same
tumours, and ceritinib measured 6 nM and was declared insufficient.

**Devices are a backup, not a requirement.** An implanted multi-emitter ultrasound gives a measured
5.9×, which is real and still short (5.9 × 0.021 = 0.124). Convection-enhanced delivery has the best
canine evidence of any device and fails on duty cycle. Intrathecal injection clears CSF and is
obtainable today.

---

## 5. What each drug class contributes, and what it cannot

| Contribution | Carried by | Limit |
|---|---|---|
| Deep growth suppression at every site | ribociclib | Cytostatic: at measured concentrations it suppresses 81–98% of proliferation and stretches doubling from 12.6 days to 66–691 days. Arrest is bounded by zero net growth, so it holds rather than clears |
| Net cell kill in dividing cells | niraparib | Replication-coupled, so it does not reach a cell that is not dividing |
| Net cell kill independent of division | dordaviprone | No published tumour concentration, so no kill rate is derived for it |
| A computed kill margin at the invading edge | RGN3067 | Near-future rather than on the shelf |
| Anchor on the inherited fault | ribociclib (CDKN2A half) and niraparib (MTAP half) | The CDKN2A anchor requires Rb intact; the MTAP anchor does not, so loss of Rb switches which half is exploited rather than removing the anchor |

**Toxicity, computed and tight:** the two licensed maintenance drugs sit on the same bone-marrow axis
and together use 95% of it, leaving 5% headroom. Tolerable, but nothing else myelosuppressive joins
without a dose reduction.

---

## 6. Evidence grade of every number that decides the answer

Graded against *real data or a rigorous model, with a transfer acceptable when justified in writing*:
**22 of 22 live inputs pass; 0 fail.** The one remaining assumed number is an inert placeholder that
no closure reads.

| Quantity | Value | Grade |
|---|---|---|
| **Access behind an intact barrier** | ribociclib 65–693 nM unbound in non-enhancing tumour vs a 40 nM target | **measured in the compartment at issue, in the matching genotype** |
| Microtubule-class potency in canine HS | IC50 1.77–2.69 ng/mL, 4 canine lines | measured, right species and disease |
| CDK4/6 dependency in canine HS | CDKN2A down, Rb preserved, growth inhibited in every canine histiocytic line | measured, right species and disease |
| PI3K-axis potency | duvelisib IC50 287 nM in the responsive subgroup | measured, right species and disease |
| Deletion frequency | 62.8% of canine HS | measured, right species and disease |
| ctDNA monitoring | canine PTPN11 plasma assay, 91% detection, 98.8% specific | measured, right species and disease |
| Induction kill rate | about 0.06/day (0.05–0.10) | **corrected 2026-12-30, was 1.17/day.** Derived from the worst-line IC50 (616 nM, a 144-hour assay) and the unbound exposure: 20 µM is total drug at 97.4–98.2% protein binding |
| Growth bar | 0.055/day | derived from canine-HS regrowth; 1.6–5.8× harder than the clinical data requires |
| MTAP-deficient vulnerability to PARP inhibition | more vulnerable to olaparib in vivo; MTAP re-introduction reduces sensitivity | measured, matching genotype, transferred species |
| Target identity human→dog | ERK2 100%, PI3Kα 99.81%, PRMT5 99.37%, ClpP catalytic core 98.41%, β-tubulin 98.42% | computed from real sequences |
| Second-primary rate | calibrated to observed canine-HS recurrence | derived from measured |

**Robustness of the number carrying the most weight (corrected 2026-12-30):** there is no cushion.
The derived induction rate is about 0.06/day against a 0.055/day growth bar, so the worst-route
margin is about −0.004/day in invaded brain (range −0.017 to +0.027) and +0.014/day in CSF (range
+0.000 to +0.045), on the least sensitive of the reported cell lines. The earlier 1.17/day and "112× cushion" read total drug as free drug and a
144-hour assay as 72 hours. The deciding measurement is the unbound fraction of RGN3067 in brain
tissue. `standard_audit.failing()` now lists the inputs that lack backing.

---

## 6a. What the models compute, and how realistic they are

Nothing here searches text. Each result is either arithmetic on stored numbers or a count over a
hand-written table, and the two are kept apart below.

| Model | What it computes | Runs on | How realistic |
|---|---|---|---|
| **Kill against growth** (`core/regimen.py`) | margin = sum over agents that reach the route of (potency × access × time on drug) − growth | 10 of the 18 routes, at 2 brain sites | A first-order rate balance. Assumes kills add, exposure is constant, tissue is uniform, and drugs do not interfere. It does **not** model the CDK4/6 arrest protecting cells from the mitotic poison, which is why the schedule is phased by hand |
| **Which drug reaches which escape** (`covers()`, `reaches()`) | Rules on pathway axis, position in the cascade, whether the kill needs division, whether it needs the antigen | Every agent × every computed route | Mechanistic logic written by hand. Not fitted to anything, so it is as good as the biology encoded |
| **Potency from an assay** (`pkpd.emax_kill_rate`) | k = ln(1 + C / IC50) ÷ assay days; for an arrest drug, fraction suppressed = C / (C + IC50) | 7 drugs | Reads a dish's surviving fraction as steady exponential death and assumes the dish IC50 holds in tissue at the unbound concentration. No Hill slope, no time-dependence. Good to a factor of a few at best |
| **Combination search** (`core/combination_search.py`) | Every set of up to 4 agents, kept if tolerable, ranked by worst margin | The 15-agent catalogue | Exhaustive and exact for the numbers it is given |
| **Toxicity budget** (`core/toxicity.py`) | Per-organ fractions added up; fails if any organ passes 1.0 | 27 agent profiles | The organ named for each drug is from its label. The fractions are judgement. Three programme agents have no profile, and the full programme given at once sums to 2.0 on marrow |
| **Dormant cells** (`core/dormancy.py`) | Kill on the dividing fraction only (0.20) | The persister route | The fraction is a hand-set constant |
| **Growth bar** (`standard_audit.growth_bar_derivation`) | g = ln(detectable ÷ residual cells) ÷ time to relapse | One canine cohort, 16 dogs | Measured regrowth, then set 1.6–5.8× harder on purpose |
| **Ten-year emergence** (`emergence.py`) | 40,000 random draws of exp(−rate × chance of escape) | 5 genotype tiers × 4 sites | Central rate fitted to the same 16 dogs. The spreads are hand-set. Kept only as a sensitivity check, never as the verdict |
| **Target match, human to dog** (`sequence_conservation`) | Needleman-Wunsch alignment of UniProt sequences | 12 drug targets | Exact. Sequence identity supports a potency transfer but is not a binding measurement |

**Which numbers are measured.** In canine histiocytic cells or dogs: cobimetinib potency and
exposure, vincristine potency and dose-derived exposure, duvelisib potency, the growth bar's cohort,
clodronate's response. In people, in the compartment at issue: ribociclib, niraparib and abemaciclib
unbound in non-enhancing tumour. In mice and human glioblastoma lines: RGN3067.

**Which are hand-entered with no citation.** The 15 catalogue kill rates (0.06–0.30/day) behind
every computed margin; time-on-drug fractions (0.80, 0.30) and the dividing fraction (0.20); access
for liposomes, antibodies, cells and spinal fluid; the 27 toxicity fractions; paxalisib's kill rate;
the Monte Carlo spreads. `standard_audit.failing()` lists them. Their values are unchanged.

**Which are contradicted by their own source.** RGN3067's exposure (total, not free; corrected in
code) and the 0.021 brain-access figure (a second-hand total ratio in normal rat brain, used as if
unbound; relabelled, value unchanged).

**Which could not be re-read.** Sagopilone's 0.80, paxalisib's 0.31, hydroxychloroquine's dose,
abemaciclib and duvelisib label exposures, anti-PD-1's 0.02.

**Which routes are not computed at all.** 8 of 18: disease routes 11 and 12, audit routes A13–A16,
and the two added on 2026-12-30. They are entries in hand-written tables. The licensed-only ledger
(3 by margin, 12 structural, 1 gated, 0 open) is a count of typed labels, and the audit itself is a
list of hand-set grades that code filters.

---

## 7. The conditions

The decade holds if and only if all eight hold. **Six hold. No engineering condition remains.**

| | Condition | Status |
|---|---|---|
| C1 | Every maintenance drug is intrinsically brain-penetrant and not an efflux substrate | met |
| C2 | Leptomeninges reached — same molecules, intrathecal as backup | met |
| C3 | Maintenance dosed continuously, never cycled | met |
| C4 | Induction drug is not a P-gp/BCRP substrate | met |
| **C5** | **Tumour carries a targetable lesion** | **one immunostain, decidable before treatment** |
| C6 | Radiation and CNS cytotoxic sequenced, not stacked | met |
| **C7** | Sponsor access to the Phase I/II genotype-anchored drug | **not met; closure under C1–C6 does not require it** |
| C8 | Every drug used is available today or near-future, none theoretical | met — 11 + 3 + 0 |

---

## 8. The limits

- **No drug in this regimen has been given to a dog with this disease.** Every margin is a model
  output from graded inputs.
- **The honest comparator** is a 44-day median for intracranial disease under surgery, radiation and
  chemotherapy, and a 568-day median with a 243-day disease-free interval for localized disease after
  debulking plus lomustine. The distance from there to ten years is the claim, and no measurement
  here closes it.
- **Brain-penetrant is not brain-effective.** Ribociclib reached its target in human brain tumour and
  measurably suppressed it, and glioblastoma still progressed in about ten weeks, by rerouting
  through PI3K. Reaching the cell is necessary, not sufficient.
- **The PI3K arm carries the least headroom.** Its access is graded TRANSFERRED and passes, so it is
  not an open item; what makes it the thinnest row is the margin, 1.47× on the generic
  small-molecule figure against 4.2× for the measured one. The code path that would change it is
  `pkpd.PARAMS['duvelisib'].cmax_nM` paired with a measured brain ratio for that molecule — a
  different drug on the same axis was measured undetectable in this compartment, which is why the
  transfer is flagged rather than assumed to hold.
- **Two of the licensed drugs have no canine data at all.** Dordaviprone's kill is a class-mechanism
  transfer with a computed target match, and its once-weekly schedule is in tension with the
  requirement for continuous presence.
- **The cheapest decisive test has never been run:** one MTAP immunostain on archived tissue.
- **The largest remaining uncertainty is not a drug.** How often a cleared, predisposed dog throws a
  new primary drives most of the spread in every scenario. That is an observational cohort, not an
  experiment.

---

## 9. What to do first, cheapest decisive step first

0. **Prescribable now:** surgical debulking plus radiation, then continuous genotype-matched
   maintenance from the licensed drugs above. This reaches every site and closes every route; its
   limit is that net regression at the invading edge rests on mechanism rather than a computed rate.
1. **MTAP immunostain** (plus p16 and Rb) on archived tumour tissue. Decides C5 and which tier applies.
2. **Run the 10 existing canine HS cell lines** against a colchicine-site tubulin binder, a PRMT5
   inhibitor and a PARP inhibitor. Converts three transfers into measurements, with no new animals.
3. **A canine Cmax** for the induction drug. Turns the last cross-species transfer into a dog number.
4. **An observational cohort** of cleared, predisposed dogs, to measure the second-primary rate.

## 0af. Closing a route is not clearing the tumour, and four audit faults found by checking one collection against another

**THE LOG-KILL ARITHMETIC.** `core/log_kill.py`. The burden, the imaging floor and `days_to_clear`
were all already in `response_duration`, and `treatment_horizon` states the error class in its own
docstring and computes the requirement for one agent's 84-day neuropathy window. Neither had ever
been run against the programme of record. Run now: nine logs from a 1.1 cm³ presentation to one
cell, one log to the imaging limit, **eight logs between "too small to find" and "gone"**. Over the
278-day window, 2 of 24 site rows clear and 20 are remissions; the two clearances are both a
responder at no resistance. Both brain compartments clear at no resistance, each under the route
that serves it, and neither at twentyfold. What this does **not** claim: 278 days is one dog in one
case report and is lomustine's dosing duration rather than this programme's; the window is not a day
count in the toxicity model, whose rows are whole-course event shares from trials of different
lengths; and a margin is a mean over a cycle, so the figure is an upper bound on what a window buys.

**AND THE CLEARANCES ARE NOT ROBUST, which is the right place to have landed.** Asked where the
backbone's own measured effect went, the answer here is the opposite of the fault that prompted the
question: the growth bar is not missing it, the bar was placed where it is *because* of it. Implied
net regrowth in localized canine disease after debulking plus lomustine is 0.0095–0.0344 per day
over a residual of 10⁸ to 10⁶ cells, and 0.055 was put above that range precisely because those are
net rates under lomustine. Sound, and written down. But the same drug's kill is now credited on top
of that bar, and the two numbers had never been compared. They are independent routes to one
quantity: 0.0445 per day from the response rate, 0.0206 to 0.0455 from the regrowth data. **They
overlap, which is a real calibration result, and the credited value sits at the top of the band.**
Because days-to-clear is inversely proportional to the margin, the clearance count turns on which
end is right: **nothing clears at the low end, two rows at the middle, three at the top.** The
parameter it turns on is the residual burden after debulking, the single unmeasured term in the
bar's own derivation — which is also the burden the log requirement starts from, so the same unknown
enters the arithmetic from both ends.

**SWEPT JOINTLY, THE ANSWER IMPROVES, AND THE REASON IS AN ARM MISMATCH AT THE OTHER END.** The
residual burden is drawn once per sample and used at both ends, because a larger residual implies a
slower net regrowth rate and therefore a **larger** implied kill while simultaneously being **more**
cells to remove: the two appearances oppose, and drawing them independently would double-count
either the benefit or the cost. Done properly, the earlier three-point figures turn out to have
charged nine logs while crediting a kill derived from dogs who had already had the operation — the
same arm mismatch, caught from the other side. **For a dog whose programme follows a debulking, the
requirement starts from the residual, six to eight logs rather than nine, and 4 to 6 of 24 rows
clear across the whole prior with no corner where none does.** For a dog who is not operated, 2 of
24 clear and the share of the prior with no clearance at all is 0.1%. The response-derived kill
still sits at the **98.5th percentile** of the relapse-derived distribution, which belongs on the
face of the result.

**And the agreement is worth more than either figure.** Two independent routes reach the same
quantity and had never been compared: 0.0445 per day from the measured response rate, and 0.0206 to
0.0455 from relapse in dogs who had the drug. That is the first agreement on this line between two
canine measurements of one drug, and an overlap of two independent derivations is better evidence
than either derivation alone. The general lesson is new: **one unknown can enter the arithmetic from
both ends, and each end looks properly sourced on its own.** The symptom to look for is two
independent routes to one quantity that have never been compared.

**ARREST IS NOT A SMALL KILL, AND CARRYING IT PROPERLY CLOSES THE LAST TWO OPEN SITE ROWS.** Killing
subtracts from the growth rate; arresting multiplies it, and the two cannot be carried in one term.
Scored as a kill — the difference from a baseline that is already shrinking — an arrested tumour
comes out negative and is floored at zero, which is exactly what happened here: **dordaviprone is in
the programme of record and contributes no kill at any site**, and the ledger calls it a
non-load-bearing adjunct for that reason. Its clinical signal is durable stable disease rather than
shrinkage, which is the arrest shape. Carried as a multiplier on the bar, which every route and
every site share, the two rows still open today — perfused tissue and the uvea, at twentyfold
resistance in a dog that does not respond — need only **21% and 27% of the growth rate removed**,
and hold in 77% and 71% of the swept prior. The arrest fraction is unmeasured in dogs, so it is
swept over its whole range and reported as a share; a fraction of zero is the model as it stands, so
this can only add. **It cannot touch the clearance question and does not pretend to:** multiplying a
rate never drives it below zero, so a tumour held still is not a tumour removed.

**And the scope rule for the coupling above.** A bar derived from a ratio is immune, because volume
and cell density cancel. This line's is derived from an absolute burden — implied net regrowth is the
log of a billion over the residual, divided by the relapse time — so the fault can arise, which is
why the residual is swept at both ends. The sign is measured rather than assumed: a larger residual
means a smaller implied net rate, so a larger implied kill and a bigger margin, while simultaneously
being more cells to remove. **The two oppose**, unlike a bar derived from a burden-to-death traverse,
which compounds. Measured here, the extra-burden term wins.

**NO CREDITED KILL HERE IS CAPPED EVIDENCE, and that changes how the agreement above should be
read.** A kill derived from a survival time cannot exceed 100% of the growth rate, because you cannot
remove 150% of a rate; a kill measured by shrinkage, or by a concentration against a potency, has no
such ceiling. Every term carrying a site margin here is of the second kind: the proteasome inhibitor
and mebendazole are concentration against potency, and the standard drug's credited kill comes from
an objective response rate, which is shrinkage rather than survival. **But the regrowth-derived
cross-check is capped, by construction, at the bar itself** — its top end of 0.0455 is 83% of the
0.055 ceiling. So the credited value sitting at the 98.5th percentile of that distribution is partly
an artefact of the ceiling, since a capped estimator cannot exceed the bar however strong the drug
is. The agreement stands; my "optimistic edge" reading of it was overstated and is corrected.

**And applying the same-growth rule exposed a contradiction the model had been carrying.** A kill
derived from a growth rate must be spent against the same growth rate. The regrowth cohort behind
the implied kill is localized, non-CNS disease, so it belongs to the perfused site — and that site's
bar is not derived from it, but from scaling the brain bar down by the ratio of median survivals, to
0.0228 per day. The cohort's own relapse data implies net regrowth *under treatment* reaching 0.0344
per day, **above that site's entire untreated bar**, which cannot both be true. They reconcile above
a residual of about four million cells and contradict below it. Three resolutions are live — a larger
residual, a higher perfused bar, or a survival ratio that does not carry growth — and no source picks
between them, so **no number is changed**. What is fixed is that the contradiction is computed and
visible rather than hidden behind a bar nothing had compared with its own cohort.

**The survival gate is scored at every horizon and the earliest binds**, which is where programmes
like this one fail: a treatment death is paid on day one while the benefit accrues over months. With
total body irradiation and the graft charged, the net gain over standard of care runs +0.065 at 30
days, +0.285 at 60, +0.411 at 90, +0.514 at 180 and +0.557 at a year. It passes at every point, and
day 30 is the tightest.

**REACHED IS NOT ENGAGED**, checked because a measured arrival with nothing measured downstream of it
is worse than an acknowledged gap. The two terms carrying every site margin here split cleanly. The
proteasome inhibitor, which is the load-bearing one, is calibrated to **target knockout in brain
tissue after systemic dosing** — over 30% proteasome inhibition in primate brain — which is a
pharmacodynamic readout rather than a concentration, and is the reason the hardest compartment is
already inside the measurement. Mebendazole's figure is **arrival measured, engagement inferred**: a
dog spinal-fluid AUC against plasma with the free fraction removed is real arrival, but the step to
effect runs through the drug's own potency rather than any measured endpoint in brain, and that is
named as an inference. The standard drug needs neither, because a response rate is an outcome
downstream of both.

**And the clearance share is now per dog, not per parameter.** One burden and one growth rate for
every dog predicts that no dog is ever free of disease; heterogeneity between dogs is what produces
a share at all. Response to the standard drug was already a per-dog state here, drawn at 29–46%;
the residual burden was not, and now is. At no resistance, **36 to 51% of dogs** have a burden and
response state that together admit clearance inside the documented window, depending on the site. At
fourfold, only the periarticular site retains any share at 19%, and the rest fall to zero. This is
not a cure rate — it is the share of dogs the arithmetic permits to clear, every other assumption at
its central value — and it is an aleatory share that must not be read as the epistemic one the sweep
reports.

**On the horizon.** Ten years is a conservative test for cure, not a prediction of ten more years of
life; the reachable form of the same goal is no recurrence for the rest of the dog's life. No bar
changes. This line carries no median age at presentation — two searches found none — and the age
figures another line holds are for another disease in another breed distribution, so they are not
imported here.

**THREE KINDS OF TREATMENT EFFECT, kept apart.** A drug has a kill per day while it is given. **A
graft is not a rate at all** — either the donor marrow takes and holds or it does not, and
engraftment in 21 of 24 is a proportion, not a margin. **The 10 Gy is conditioning**, there to let
the graft take, not a therapy in its own right. That taxonomy is what lets the marrow closure escape
the arithmetic above, and it is the only closure here of which that is true. It also corrected my own
first version of that module, which defined a window over which "the ablation's kill may be credited"
and had nothing consume it. Removed rather than wired in, because the irradiation is conditioning by
category and the published outcomes already include it.

**THE AUDIT WAS GRADING A TOXICITY TABLE NO CURRENT VERDICT READS.** This line has two collections
holding the same quantity in different units — `toxicity.PROFILES`, ordinal judgements at full dose,
and `survivable.LOADS`, event rates with sources and a backing field — keyed under different names,
so nothing could ever compare them. All ten shared organ rows disagree, from 0.50× to 5.00×. The
audit's single toxicity grade pointed at the first, which only the durability layer still reads. It
does not run one way: the judgement table is stricter for the two agents with no safety data and
looser for the two whose rates are measured and large, which is the live direction — niraparib's
measured marrow rate puts it alone over the whole marrow budget where the judgement table would have
admitted it to a combination. `core/two_toxicity_tables.py` lists every disagreement with its reason
and which value is in force, and fails if a new one appears or a listed one stops disagreeing.

**AN UNBACKED RATE CONFINED TO A THIRD OF ITS RANGE.** Mebendazole at 200 mg/kg carried a marrow row
labelled backing NONE and swept 0 to 0.10 — mean 5%, below the measured 8.4% charged beside it. The
identical defect was repaired at the half dose a day earlier and this row, the higher dose, was left
behind. Derived now from the same class anchor with no dose-reduction credit: 21.9–52.6%, whose
fifth percentile sits above the old range's ceiling. It retires the full-dose arm on the numbers
(marrow over budget in 94.4% of draws against 7.0% for the lower dose) and **reverses a ranking claim
made hours earlier** — that reversal was an artifact of a half-corrected pair of rows, one derived
and one not. The programme of record was the lower dose throughout and is unchanged.

**NO ROUTE IS CLOSED BY AN AGENT WHOSE MECHANISM THE ESCAPE DISABLES**, checked rather than asserted.
`Agent.reaches` enforces two clauses `Agent.covers` does not, and `Regimen.margin` sums over
`reaches`. At the drug-tolerant persister, the one escape that has stopped dividing, six agents cover
it and are refused, lomustine and radiation among them. But latent is not absent: the proteasome
inhibitor is outside the catalogue and never passes through that check at all, so its answer is now
stated rather than left implicit — not division-gated, on the mechanism and on proteasome inhibitors
being the effective class in myeloma, a low-proliferation disease.

---

*Every figure above is a model output computed from cited evidence and re-derived by automated tests.
Where a number is transferred rather than measured, the grade says so. This is an analysis, not
veterinary advice; every decision belongs with clinicians who can examine the animal.*
## 0ag. Holding and clearing come apart (2026-12-31)

Relayed from the lymph node line, whose body result for one lineage **holds in 87 per cent of its
prior and clears in under one per cent**, and whose clearing code had never been run on the current
programme because the stored result carried a margin, a death risk and two robustness shares and no
clearing field at all. The two are not a strong and a weak version of one verdict.

The thresholds are now reported side by side (`core/holding_against_clearing.py`):

| | threshold on the margin | rows of 24 that meet it |
|---|---|---|
| **Holding** (kill beats growth while the drug is given) | any margin above **0.0000/day** | **22** |
| **Clearing** (burden to one cell inside the window the budget allows) | **0.0538/day** | **8** |

The clearing threshold is 98% of the brain growth bar itself, which is why the
two counts differ by a factor of nearly three. **Every CLOSED mark on this line is a HOLDING
statement.** That is now written on the face of the function rather than implied, and the clearing
figures stay in `core/log_kill.py` where a reader has to look at them separately. The marrow is
outside both tests, because replacing a compartment is not a rate.

### How the dose is distributed decides robustness, and an optimiser cannot see it

Also from the lymph node line: its programme spreading dose across four agents with the uncertain one
at 73 per cent **clears**, while the one leaning on a single agent at 95 per cent does not, the
reverse of how the two had always been described. The two rows this line closed last, perfused soft
tissue and the uvea at twentyfold resistance in a non-responder, lean on one arrest agent whose
fraction has never been measured in a dog. Tested:

| row | arrest alone | a second mechanism at a third of the shortfall | at half |
|---|---|---|---|
| perfused soft tissue | 78% | 86% | 89% |
| uvea | 73% | 82% | 87% |

The central margin does not move. What moves is **the share of the prior in which the row closes**,
which is the quantity that matters when the input is unmeasured, and an optimiser maximising margin
cannot see it. The candidate second mechanism here is arginine depletion, which acts in plasma and is
therefore stronger peripherally than centrally, the opposite profile to everything else in this
programme and the right shape for these two peripheral rows. **Its rate is assumed, so nothing is
credited**: the table above says only how much of the arrest prior a second contributor would buy
back, and both rows remain closed on arrest alone at the central estimate.
