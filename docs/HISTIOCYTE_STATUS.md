# HS branch status

Settled results and known gaps for the histiocytic sarcoma work, so a later thread does not
re-derive or re-litigate them. Written per `CLAUDE.md` rules 1, 4, 5 and 7.

**The case under analysis:** primary intracranial (non-disseminated) histiocytic sarcoma in a
predisposed breed — an extra-axial, meninges-based mass that invades brain tissue (23/23 dogs) and
the leptomeninges (19/19), with extracranial spread never reported (`CONSOLIDATED_REPORT.md`, "Where
the disease is"). Evidence from *disseminated* HS is labelled **indirect** below.

Labels: **NEW** (not in the record), **PARTIAL** (the record has the source or the claim, not this
detail), **ALREADY COVERED** (with where). Checked by DOI/PMID against `docs/` and `src/`, not by
keyword.

---

## CURRENT POSITION, LATE 31 December 2026 (read this first; it supersedes the block below)

**One unsourced number was wrong by between three and thirty-seven times, in the direction that
flattered the programme, and correcting it reopens routes.** The proteasome inhibitor that carried the
margin at every site beyond the first resistance fold, and everywhere outside the skull, binds its
target irreversibly, and the model took that as the end of the argument. Occupancy falls only as the
cell remakes the target, and no half-life for that had been sourced, so it was swept from 0.5 to 3
days. It is measured at **1.9 to 4.0 hours**: activity recovers from a one-hour pulse immediately and
plateaus by eight hours (PMID 38619391). The cell does not unbind the drug, it builds new proteasome,
and under inhibition it can build faster through Nrf1/DDI2 (PMIDs 24864455, 26017155).

* **Kill falls from 0.100 to about 0.020/day.** Closes-and-survivable 80.4% → **33.5%**. Ledger: one
  open route → **four**, of 43 rows.
* **Bone marrow as a tumour site is OPEN** and is the only site that is. The closure at +0.0269/day
  recorded earlier the same day is **withdrawn**: all of that margin was this drug's. It is the one
  site where low-dose lomustine cannot be given, marrow being its own dose-limiting organ, so there
  the efficacy gate and the toxicity gate read the same tissue.
* **A denser schedule cannot pay for it**, computed not asserted: twice weekly puts grade 3/4
  nervous-system events at 77%, with no draw inside the budget and the drug charged alone. Its
  dose-limiting organ is the brain the kill is wanted in.
* **What pays is low-dose lomustine**, its kill now **derived** from the only efficacy figure on this
  line measured in this disease in dogs (46% of 59, PMID 17338159) rather than swept flat from zero.
  Response is a state of the **dog**, so every site is reported in both states: a responder closes
  every site but the marrow; a non-responder needs the recovery half-life stretched 2.6-fold, which a
  translation or mTORC1 block can supply, closing 99% of the stated prior at fourfold and 18% at
  tenfold.
* **The audit that found it** walked from each way a cell can be KILLED to what stops that killing,
  rather than from the drug classes. The family it exposes is a treatment failing **with its target
  fully displayed**. Two more holes came with it, neither load-bearing: phagocytic uptake shutting
  down, and shed ligand absorbing an antibody as a soluble decoy. CD47/SIRP-alpha blockade, which
  another line found missing, is already here with its anaemia priced.
* **Two defects of our own kind**: the interaction multiplier (1.0–1.5) had no record anywhere and is
  worth the survivable share falling from 0.184 to 0.086 — never audited because it only ever RAISES a
  load; and the derived lomustine marrow rate built on 30 December was read by one caller while three
  others kept the flat sweep it replaced.
* **Unchanged**: the net-survival gate (it rests on cohorts, not kill rates) still passes at every
  horizon, +0.2066 at 30 days. The anaesthetic episodes are counted **per fraction**, 10 plus 6
  sonications, which another line found short by thirty on its own; and lomustine's harm is charged to
  every dog while its kill is credited only to responders. Both are now tests.

**AND A SECOND CORRECTION, from another line's bundling check run on the brain rows.** One kill was
computed from the delivery route's **parenchymal** gain and applied to **both** brain compartments, so
a transcranial focused beam was credited with its full tissue gain in the spinal fluid — worth about
0.100/day, and the reason the two rows agreed to four decimal places. A beam opens the microvasculature
in the volume it sonicates and does not raise bulk drug in the subarachnoid space; the spinal
leptomeninges, seeded in 19 of 19 dogs, are outside the field. The route now carries a **fluid
fraction** swept 0.0–0.3, and the tissue-entry step is no longer charged inside the fluid, which runs
the other way. **The leptomeningeal and spinal-fluid compartment is now OPEN at every fold**, −0.0035/day
at no resistance, and closes on low-dose lomustine in a dog that responds. General form worth keeping:
when two rows of a model agree to four decimal places, one of them is not being computed.

**And lomustine's own depth was measured OUTSIDE the skull** (the 46% response is spleen, liver and
node) and is credited inside it. No canine nitrosourea brain-to-plasma ratio exists; the transfer is
swept 0.2–1.0, the floor deliberately not the generic restricted-small-molecule 0.021, since a
lipophilic nitrosourea is the standard counterexample (PMID 24768122). Across that prior the brain
closes for a responder in 100% of draws to fourfold, 57% at tenfold, 34% at twentyfold.

Code: `core/target_resynthesis.py`, `tests/core/test_target_resynthesis.py` (15 tests),
`delivery_budget.Route.fluid_fraction`. Report section **0ae**. Commits 030c184, 837dd89, c2a0857.

## CURRENT POSITION, earlier on 31 December 2026 (superseded in part by the block above)

This document is append-only with the latest work at the END, so this block states where the line
actually stands. Everything below it is in the order it was written, and anything superseded is
marked where it stands rather than deleted.

**Every site and every route this line enumerates is closed, with the toxicity budget on, the
procedures charged, and the net-survival gate passing against standard of care.** The one open item
is a second primary of a DIFFERENT genotype from the first, which is a surveillance problem.

| | Position | Where |
|---|---|---|
| Sites enumerated | **9**. Until 2026-12-31 the computed model held **2**, both inside the skull, so every earlier "every route closes" verdict was **BRAIN-ONLY** | report 0x |
| Brain, invaded parenchyma | +0.1814 / +0.0925 / +0.0611 per day at 1x / 4x / 20x, bar 0.055 | report 0v, 0x |
| Brain, leptomeningeal and CSF | +0.1816 / +0.0925 / +0.0611 per day | report 0v, 0x |
| Brain access | The double charge is REVERSED: occupancy was measured IN BRAIN, and an access ratio was multiplied on top of it. Wes remembered the argument and the argument was real | report 0v |
| Seven extracranial sites | All closed at every fold against **their own derived bars** (0.0043 to 0.0807/day), not the brain's. None opens against its own bar | report 0x, 0y |
| Marrow as a tumour site | Closed **CONDITIONALLY ON MARROW RESERVE**, different agent set at each end. NOT a single share: the 0.751 mixture hid a failure at 80% consumed | report 0y, 0ab |
| The eye | Closed on the **systemic programme**. Eye removal WITHDRAWN as a closure, on measurement, kept visible | report 0z |
| The testis | **NOT APPLICABLE** under the neutered-patient model, which is a different mark from closed | report 0aa |
| Mortality | The cap in one module and the quantity it capped in another is GONE. Gate = net survival vs **standard of care** at 30/60/90/180/365 days | report 0w |
| Toxicity | Hard whole-course gate; nothing closes unless also survivable | report 0c, 0g |
| Routes | 39 in the ledger; **1 open** | report 0l |

**Three marks, kept distinct**, each still showing its computed margin so no mark hides anything:
CLOSED by arithmetic (7 sites), NOT APPLICABLE by the patient model (testis), NOT SHOWN TO BE
OCCUPIED by the occupiability test (intraretinal and vitreal).

**Programme of record:** lower-dose mebendazole, marizomib, dordaviprone and anti-PD-1, with
transcranial volumetric focused ultrasound at one sonication per drug cycle over six cycles. Worst
margin +0.1490/day, 2.71x the bar, budget holds in 99.7%. Liposomal clodronate dropped 2026-12-31.

**Net survival vs standard of care** (27 dogs, median 44 d, CI 17-97, PMID 31919895): alive under
the programme 0.7883 / 0.7883 / 0.7883 / 0.7220 / 0.6917 against 0.5817 / 0.3613 / 0.2360 / 0.0793 /
0.0123 at 30 / 60 / 90 / 180 / 365 days. Binding checkpoint is 30 days, gain **+0.2066**. The gate
BITES: a procedure-heavy programme with no active agent is rejected at every checkpoint, worst
-0.486. Whole-course treatment mortality **30.9%**, UP from 25.3% before the otherwise-healthy
patient model, because that model is derived row by row rather than applied as a discount.

**Superseded headlines, so they are not read as current:** the +0.59/+0.61 per day margins (read
total drug as free drug); the corrected -0.004 to +0.014 margins that replaced them (carried the
access double charge); "11 of 11 closed" and "16 escape routes" (brain-only, and the ledger is now
39 routes); enucleation and castration as closures (withdrawn, for different reasons); any statement
that a laboratory assay would settle a question (forbidden by Wes's standing rule, replaced by a
prior and a sweep in every case).

---

## The delivery mechanism that closes everything (2026-10-02) — and a correction

**It is not a device. It is molecular selection, and the record already said so.**

My previous answer said local delivery was the binding engineering blocker (C1/C2). That was wrong
in two specific ways, and `core.schedule_coherence` exists precisely to catch the first:

1. **It set access AND duty to 1.0 simultaneously.** A cavity implant or a single CED infusion buys
   access *from a procedure* and then cannot also supply a continuous duty cycle. Access and duty
   must come from the same schedule.
2. **It overstated the requirement.** The bar is not access 1.0. It is **0.196** in invaded
   parenchyma (0.021 × 9.35) and **0.0145** in CSF (0.005 × 2.89).

At that real bar, **measured intrinsic penetration already clears it, orally**:

| Agent | Brain access | Provenance | Clears 0.196? |
|---|---|---|---|
| **paxalisib** | Kp,uu **0.31** | MEASURED, **confirmed P-gp/BCRP non-substrate** (PMID 27638506) | **yes** |
| **sagopilone-class microtubule agent** | brain:plasma **0.80** | MEASURED (PMID 18780814); paclitaxel **0.0** in the same experiment | **yes** |
| RGN3067 | efflux ratio 0.61 (not MDR1 substrate), oral | MEASURED | yes |
| generic small molecule | 0.021 | — | no (the 9.35× shortfall) |

**The all-oral regimen closes every route at both compartments and is tolerable:**

| Compartment | Routes closed | Worst margin | Worst route |
|---|---|---|---|
| Invaded parenchyma | **10 / 10** | **+0.0416/day** | autophagy-independence |
| Leptomeninges / CSF | **10 / 10** | **+0.0592/day** | autophagy-independence |

Five agents — liposomal clodronate, hydroxychloroquine, anti-PD-1, paxalisib, brain-penetrant
microtubule agent. **No implant, no catheter, no sonication, no radiation in the closing set.**
Access and duty come from one schedule by construction, so nothing needs reconciling.

### Why the devices lose on their own measured numbers

| Option | Measured gain | Duty | Geometry | Verdict |
|---|---|---|---|---|
| **Implanted multi-emitter US** (SonoCloud-9) | **5.9×** brain carboplatin, 9 emitters, 64 mm depth, 6 monthly cycles, 33 patients, **no DLTs** (Nat Commun 2024) | **1.0** — uniquely fixes duty | diffuse | 5.9 × 0.021 = **0.124 < 0.196** — short for a generic molecule; **rescues any agent with Kp,uu ≥ 0.033** |
| Transcranial MRgFUS, volumetric | 64 subspots on 3-mm grid, 20.5 ± 4.6 cc, "near-subtotal brain coverage" | 1.0 | **diffuse** | **retires the FOCAL objection** in our old model entry; magnitude still binding; does not defeat efflux |
| Intrathecal bolus | 200×, diffuse, ~1/112 complications in dogs | 0.07 | diffuse | effective **14× vs 2.89× needed — clears CSF, obtainable today.** Backup, not a requirement |
| CED | 50×, best canine evidence of any device (17 dogs, no DLT) | **1/365** | focal | **fails on duration**: effective 0.14× |
| P-gp/BCRP co-dose | 20× | 1.0 | diffuse | would clear, but canine PK/safety unestablished and not brain-selective |

Two corrections to our own model fall out: the old FUS entry's **10× was too high** (measured is
5.9×) and its **FOCAL geometry is obsolete** (coverage is volumetric).

### Where a device is still the right answer

- **As a rescue for a non-penetrant agent.** Abemaciclib at the rat ratio (0.11) is rescued by the
  implanted device (→0.65); at the mouse ratio (0.03) it is not (→0.177). That is the honest range
  for the CDK4/6 brain arm, and it is also the one place "choose a non-substrate" is unavailable —
  abemaciclib *is* a P-gp/BCRP substrate, so ultrasound's tight-junction opening only partly helps.
- **CSF**, where intrathecal bolus is obtainable today and clears comfortably.

### Net effect on the conjunction

**No engineering condition remains.** C1 and C2 are now MET by drug selection; 5 of 7 conditions
hold today. Outstanding: **C5** (one immunostain, decidable before treatment) and **C7** (sponsor
access, which closure under C1–C6 does not require).

**The binding constraint has moved off access entirely and onto the per-day kill rate**, which is
still a reference constant (0.15/day) standing behind a measured IC50 (1.77–2.69 ng/mL, PMID
25715778) — a concentration, not a rate. And the access exemplar carries a real warning the record
already states: **sagopilone failed in human glioblastoma** (EORTC 26061, PFS6 6.7%, no objective
responses). Brain-penetrant is not brain-effective.

---

## The headline is now deterministic, not odds (2026-10-01, third pass)

The user's objection: *"I don't want odds of achieving 10 years, the whole point about looking at all
mechanisms and escapes is to not leave it to odds."* Correct, and not a presentational point. A
probability is what you report when failure modes are **unenumerated**. Enumerating them converts
the question into a decidable one. `deterministic_closure.py` decides it; `emergence.py` is demoted
to a sensitivity statement and says so in code (`emergence_is_secondary()`).

**Result — and it is harder than the odds made it sound:**

| | Invaded parenchyma | Leptomeninges / CSF |
|---|---|---|
| Obtainable agents, systemic exposure | **0/10 routes closed**, worst **−0.049/day** | **0/10**, worst **−0.036/day** |
| Kill-rate shortfall | **9.35×** | **2.89×** |
| Same agents, local delivery + continuous | **10/10 closed**, **+0.225/day** | **10/10**, **+0.225/day** |

Binding route in both compartments: the **drug-tolerant persister**. Seven conditions, **three met
today**; outstanding C1, C2 (engineering), C5 (one stain), C7 (sponsor). C1 and C2 are the only
blockers that are not somebody's decision to simply make.

**Two defects in reporting odds, now recorded in code:**
1. `p_reroute` (0.18–0.60) charged a reroute as **terminal**, while the escape ledger names a
   successor agent for every reroute — that is what "closed" means. It double-counted.
2. It smeared a structural failure into a bet: "0.27 in brain" reads like a gamble worth taking;
   "every route open, margin −0.049/day" is the same fact stated honestly.

---

## Re-grade against the user's stated bar (2026-10-01)

The previous revision of this file ended with a "what remains open" list that graded against
**"demonstrated in a dog"** — the bar the user explicitly disclaimed, twice. That is `CLAUDE.md`
rule 2, and the lesson is now rule 11 plus failure 7. `standard_audit.py` grades every live input
against the **stated** bar (real data **or** a rigorous model; a transfer acceptable when justified
in writing) and reports what actually fails.

**Result: 13 of 14 live inputs PASS. One genuinely failed, and it has been fixed.**

Wrongly reported as open gaps in earlier summaries — each has a written transfer or derivation:

| Item | Why it passes |
|---|---|
| PRMT5-inhibitor potency for the dog | Human MTAP-null GI50 transferred on a **computed** 99.37% PRMT5 ortholog identity from real UniProt sequences |
| Abemaciclib brain exposure | **Measured** in resected human brain-tumour tissue (96× CDK4, 19× CDK6 over IC50), rodent Kp,uu 0.03–0.11, orthotopic survival benefit at those exposures |
| MTAP status in canine HS | A **conditional gate** the analysis names and prices, not an unbacked number. The 62.8% region-level deletion **is** measured in canine HS |
| Λ, second-primary rate | **Calibrated** so exp(−Λ) reproduces the observed canine-HS adjuvant recurrence-free fraction. Wide interval ⇒ uncertain, not unfounded |
| Canine ctDNA for surveillance | Plasma PTPN11 assay **validated in canine HS**: ~91% detectable, 98.8% specific, commercial platform |

**The one input that genuinely failed: the growth-rate bar.** `pkpd.GROWTH_PER_DAY = 0.055` was a
bare literal — an assumed ~13-day doubling, uncited — and it sets the pass/fail threshold for every
escape closure and every durability margin. The most load-bearing number in the project had the
weakest basis of any of them.

Now **DERIVED** from regrowth measured in canine HS itself (Skorupski, PMID 19453368: median
disease-free interval 243 d, 10/16 relapsing at median 201 d after debulking + lomustine). Over a
1e6–1e8 post-surgical residual that implies **0.0095–0.0344/day**. The bar in use, 0.055/day, is
**1.6–5.8× harder** than the clinical data demands — the direction that cannot manufacture a
closure. And `growth_sensitivity()` shows the conclusion does not turn on the choice: across
0.030–0.080/day the access a synthetic-lethal maintenance agent needs stays between **0.09% and
0.27%** of systemic exposure.

### The last flat priors are now derived too — and the result cuts both ways

The per-site penetration terms (lung 0.05, brain-local 0.08, brain-systemic 0.30) were the final
bare point priors in the live chain. They are now **drug-specific and derived**: P(available access <
the access the PK/PD model requires), using the **measured** compartment figures already in
`core.catalogue` (0.021 parenchyma, chlorambucil, PMC6128565) against `min_access_to_close()`.

| Site | Agent | Available | Required | Headroom | Derived p(fail) | Old flat prior |
|---|---|---|---|---|---|---|
| Lung | PRMT5i class | 1.0 | 0.0018 | 557× | ~0.00 | 0.05 |
| Lung | MEK (measured) | 1.0 | 0.041 | 25× | 0.002 | 0.05 |
| Brain, systemic | PRMT5i class | 0.021 | 0.0018 | **11.7×** | **0.013** | 0.30 |
| Brain, systemic | MEK (measured) | 0.021 | 0.041 | **0.5×** | **0.726** | 0.30 |

This is the honest test of whether a derivation is tuned: it made the genotype-anchored arm's brain
term **much better** (0.30 → 0.013) and the MEK arm's **much worse** (0.30 → 0.726). A derivation
that only ever improved the answer would be a tuned one. It also **reproduces the project's own
site-split finding from first principles** — MEK closes the lung and fails behind the barrier — which
the early four-cell analysis had derived by hand.

**Updated durability (P = no second primary over 10 y, 90% CI):**

| Tier | Lung | Brain, local | Brain, systemic | CSF |
|---|---|---|---|---|
| MTAP (genotype-anchored) | **0.77** [0.50, 0.92] | 0.77 | **0.76** | 0.43 |
| MAPK majority, no surveillance | 0.59 [0.27, 0.83] | 0.59 | **0.27** | 0.37 |
| MAPK majority, with detect-and-switch | **0.87** [0.62, 0.97] | — | — | — |

### Both remaining items are now closed (2026-10-01, second pass)

**`standard_audit.failing()` returns `[]`. 17 of 17 live inputs pass the stated bar, and no live
scenario reaches an ASSUMED parameter** (enforced by `test_no_live_scenario_uses_an_assumed_parameter`).

**1. The dependency and floor tiers now have graded PK/PD entries**, so their site terms derive
instead of falling back:

| Tier | Agent | IC50 | Exposure | Brain headroom |
|---|---|---|---|---|
| PTEN | **duvelisib** | **287 nM MEASURED in canine HS** (PMID 42129963) | 3598 nM, human label transfer | 1.5× |
| CDKN2A/RB1-intact | **abemaciclib** | 10 nM (CDK6 enzymatic, transfer) | 588 nM, human label transfer | **6.9×** |
| Floor | **vincristine** | **3.26 nM MEASURED in canine HS** (PMID 25715778) | **47.8 nM DERIVED from canine PK** (PMID 25649934) | 1.7× |

The duvelisib entry retires the project's most-criticised provenance error: PI3K potencies had been
borrowed from canine *hemangiosarcoma*. There is now a canine-HS figure on that axis. The
vincristine entry is the only one in the project where potency **and** exposure are both canine.

Brain headroom across all five tiers — PRMT5i class 11.7×, abemaciclib 6.9×, vincristine 1.7×,
duvelisib 1.5×, cobimetinib 0.5× — reproduces the hand-derived site split and now ranks the arms.

**2. The reroute priors are graded for what stands behind them** (`_REROUTE_PROVENANCE`): LOCKED,
REROUTABLE and DEPENDENCY as TRANSFERRED (documented human resistance mechanisms, with the CDK4/6
routes now named as RB1 loss and cyclin E1–CDK2 and enumerated as `escape_audit.A15`); FLOOR as
DERIVED from the cycled schedule plus the MTA immune finding. None is MEASURED, because a ten-year
reroute probability has never been measured in any species.

### A correction this pass forced, and it matters

Grounding abemaciclib exposed an **overstatement in section A below**. The measured 96× (CDK4) /
19× (CDK6) tissue multiple comes from resected human **brain metastases** — lesions with a
**disrupted** barrier. It therefore speaks to the **extra-axial, blood-side mass**, which is the bulk
of this tumour, and **not** to cells behind an intact barrier. For invaded parenchyma the governing
figures are the rodent unbound ratios: Kp,uu 0.03–0.11 on 21.8 nM unbound plasma gives 0.65–2.4 nM,
i.e. **0.07–0.24× the CDK6 bar — it does not close there.**

So "lead the brain with abemaciclib" stands for the extra-axial mass and **does not remove the need
for local delivery in invaded parenchyma**. No agent in the catalogue does. Recorded in
`pkpd.PARAMS['abemaciclib']` and tested.

### A real bug this pass caught

Giving the floor tier a PK/PD key flipped its verdict from FLOOR to DEPENDENCY_HOLD, because
`durability()` branched on *whether a potency existed* rather than on the lock kind. The floor tier
is a strategy (immune surveillance + a cycled cytotoxic), not a continuously-dosed anchor, so its
verdict must key on `Lock.FLOOR`. Fixed; the pre-existing test caught it.

### Updated durability, all five tiers derived (P = no second primary over 10 y, 90% CI)

| Tier | Lung | Brain, local | Brain, systemic | CSF |
|---|---|---|---|---|
| MTAP (genotype-anchored) | **0.77** [0.50, 0.92] | 0.77 | **0.76** | 0.43 |
| CDKN2A / RB1-intact | 0.64 | 0.64 | **0.61** | 0.39 |
| PTEN | 0.64 | 0.64 | 0.42 | 0.39 |
| MAPK majority (no surveillance) | 0.59 | 0.59 | **0.27** | 0.37 |
| MAPK majority (detect-and-switch) | **0.87** [0.62, 0.97] | — | — | — |
| Floor (no target) | 0.39 | 0.39 | 0.32 | 0.29 |

The CDKN2A tier is now the **second-strongest brain tier**, which is what section A argued on
evidence grounds and the model now reproduces independently.

### What is left — uncertainty, not missing basis

Nothing fails the bar. What remains is **width**, which is a different thing: Λ (the second-primary
rate) still carries 50–90% of the variance in every scenario, so the highest-value study remains an
observational cohort of cleared, predisposed dogs rather than any drug experiment. And the MTAP
stain remains a **priced conditional gate** on the strongest tier — not a gap, but the one cheap
test that would move the most.

---

## Gap-closure pass (2026-10-01) — what was done

All gaps listed in the verdict below have been closed or the reason recorded. Full suite: **735
passed**; the single failure (`test_validation_changes_no_analysis_module`, a melanoma-module import
check) **fails identically on the clean tree** and is unrelated to this work.

| Gap | Closed by | Result |
|---|---|---|
| Therapy universe never enumerated (rule 9) | new `candidate_universe.py` + tests | **25 modality classes, 0 unassessed.** 15 in model, 10 excluded with recorded reasons. [**Superseded 2026-10-31: a 26th class was found unenumerated and is now excluded — 26 classes, 11 excluded. See the end of this file.**] Newly assessed: ADCs, bispecific engagers, marrow transplant, oncolytic virus |
| Escape list never independently audited (rule 9) | new `escape_audit.py` + tests | **18 candidates enumerated from outside the project; 4 new route gaps found → 16 audited escapes.** All 4 close on a measurement, a justified transfer or a structural argument; none on a bare assumption |
| CSF prior assumed at 0.70 | `emergence.csf_reach_fail_terms()` | **Derived 0.428 [0.24, 0.69]**, decomposed into pharmacologic (0.12) × delivery (0.35). CSF durability rises 0.33 → **0.434**. Dominant risk is now correctly named as **sustained delivery, not potency** |
| "Recurrent minority" label | `genotype_tiered_durability`, `maintenance_durability` | Corrected to **≤62.8% region-level** (upper bound on MTAP-null), with the stain still the gate |
| MTAP∩MAPK resolved by priority | new `maintenance_plan_for()` | Returns a **combination** for MTAP+MAPK and for MTAP+RB1-intact, each with its evidence basis; `best_tier_for` kept for the categorical grid |
| TNG462 called "designed brain-penetrant" | `core/breed_wide_durability.py` | Corrected: **0/23 partial responses** in evaluable glioblastoma patients; CNS lead moved to CDK4/6 |
| Abemaciclib brain claim graded "class effect" | `core/toxicity.py` | Replaced with **measured** human brain-tumour exposure (96× CDK4, 19× CDK6) plus the honest efflux numbers (Kp,uu 0.03–0.11) |
| PRMT5-before-MAT2A ordering | `maintenance_durability` MTAP tier | **Split by site:** MAT2A first at systemic sites on response rate; CDK4/6 first in the brain; PRMT5i added when a CNS readout exists |
| Immune floor scored as independent | `maintenance_durability` floor tier | Records **MTA-mediated suppression** — the floor is weakest in exactly the genotype the MTAP arm targets |
| Stale verdict counts in the report | `CONSOLIDATED_REPORT.md` | Corrected to 7 measured / 2 transfer / 1 model-derived / 2 structural / **0 assumed**, and scoped to the stated catalogue |

**The audit's most important single finding is structural, not biological:** six of the twelve
original escape closures rest on **one agent class** (the microtubule cytotoxic), and its resistance
mechanism — ABCB1/ABCG2 efflux — is *measured present* in canine HS lines in the very paper that
establishes the class's potency (PMID 25715778). The escape list had never named the failure of the
drug doing most of the work. It is now route **A13**, answered by drug choice: a colchicine-site
binder that retains activity in P-gp-overexpressing and tubulin-mutant cells (PMID 28797699), which
is what `core.microtubule_route` had already selected on independent access grounds.

---

## Big-picture verdict (2026-10-01): do the combinations hold for 10+ years?

Graded against the user's words: *"make sure every mechanism and every escape is closed by either
real data or rigorous model, potency, toxicity etc all need to be considered"*; *"looking for 10+
years of durability"*; *"assuming early detection"*; *"I'm okay with no specific data but if
scientifically sound."*

| Part | Verdict | Basis (where) |
|---|---|---|
| Clearing the first tumour | **Holds within a now-stated catalogue.** Every escape has a closing agent: of the original 12, 7 measured in canine HS, 2 transferred, 1 model-derived, 2 structural, **0 assumed**; all 45 pairs and 120 triples covered; toxicity budgets computed, one collision (radiation + CNS microtubule agent) resolved by sequencing. The 4 audit-added routes close on 1 measurement-backed drug choice, 2 transfers, 1 structural argument | `CONSOLIDATED_REPORT.md`, `coverage_assessment`, `escape_audit` |
| "Every mechanism" | **Now established, as a scoped claim.** "Closed within this catalogue of **25 modality classes and 16 escape routes**", 0 classes unassessed, 10 excluded with reasons named. [**Superseded 2026-10-31: 26 classes, 11 excluded.**] [**Superseded again 2026-11-01: 28 classes, 12 excluded, 1 OPEN** — antimetabolites.] [**Superseded again 2026-11-02: 29 classes, 13 excluded, 1 OPEN** — antimetabolites CLOSED on three measured canine-HS IC50s; targeted protein degradation found missing and opened.] [**Superseded again 2026-11-03: 42 classes, 16 excluded, 11 OPEN** (three external-taxonomy diffs).] [**Superseded 2026-11-04 (fourth/fifth axes): 55 classes, 21 OPEN.**] [**Current, 2026-11-04: 64 classes — 17 in model, 18 excluded, 29 assessed candidates, 0 unassessed** (seven axes, every class assessed; see the last section of this file).] Not the same as "every conceivable mechanism" — it is a claim whose boundary is written down | `candidate_universe.closure_claim()`, `escape_audit` |
| Staying clear for 10 years | **Scientifically sound hypothesis, not a result.** Model P(10-year), systemic sites: 0.56–0.72 without monitoring, 0.81–0.86 with detect-and-switch. Brain-local hinges on drug access. **CSF now 0.434 [0.17, 0.69]** on a derived rather than assumed prior, and the binding constraint there is sustained delivery (no intrathecal sustained-release product exists), not potency | `emergence.py`; `maintenance_durability.csf_answer()` |
| Oct 2026 literature | **No change to the design.** PRMT5 brain arm weaker, CDK4/6 brain arm better evidenced on the same deletion (section A); the deletion is common (62.8%), which widens coverage; the immune floor is weaker in MTAP-null tumours | sections A, B |
| Largest uncertainty | **How often a cleared, predisposed dog throws a new primary (Λ)** — 50–90% of the variance. Not a drug question | `emergence.py` value-of-information |

---

## A. The brain arm for the deletion-carrying tumour: CDK4/6 now holds up better than PRMT5 (Oct 2026)

### What weakened

The brain arm of the MTAP tier relied on a brain-penetrant MTA-cooperative PRMT5 inhibitor. As of
October 2026:

| Agent | Brain evidence | Status in record |
|---|---|---|
| TNG908 | Failed to reach therapeutic CNS exposure in glioblastoma | ALREADY COVERED (`pkpd.py`, 2026-08-23); CNS anchor moved to TNG456 |
| TNG462 (vopimetostat) | Glioblastoma: 23 evaluable patients at active doses, **0 partial responses**, median time on study < 8 weeks (Tango, Oct 2025) | **NEW.** `core/breed_wide_durability.py:255` still calls TNG462 "designed brain-penetrant" |
| TNG456 | No human efficacy data yet (expected 2026). Mouse U87MG: 84% growth inhibition at 30 mg/kg BID, 56% regression at 90 mg/kg BID. Phase 1/2 NCT06810544, **alone and with abemaciclib**. [J Med Chem](https://doi.org/10.1021/acs.jmedchem.6c00035) | PARTIAL (named as CNS anchor; trial design and mouse numbers new) |
| MAT2A inhibitors | **No brain-penetrant MAT2A inhibitor published.** PubMed `brain-penetrant MAT2A inhibitor MTAP-deleted glioblastoma`: 0 records | NEW |

So there is **no MTAP-directed drug with human evidence of activity in the brain.** The PRMT5 brain
arm is a promise pending TNG456.

### What holds up: hit the same deletion through CDKN2A, with abemaciclib

The CFA11q16 deletion removes CDKN2A as well as MTAP. Losing CDKN2A (p16) makes the cell depend on
CDK4/6 — a dependency an approved, oral, brain-reaching drug already blocks. Abemaciclib is in the
repo as the CDKN2A/RB1-intact tier agent (`core/genotype_tiered_durability.py:126`), but its brain
claim was graded "class effect; canine data absent" (`core/toxicity.py:331`). The evidence for each
link:

| Link | Evidence | Grade |
|---|---|---|
| Target present in this disease | CFA11q16 deletion including CDKN2A/B in **62.8%** of canine HS (60.7% BMD, 66.7% FCR). Hédan 2011 [10.1186/1471-2407-11-201](https://doi.org/10.1186/1471-2407-11-201) | MEASURED, canine HS (PARTIAL: paper already in report refs; figure not used) |
| Rb intact, p16 down | CDKN2A down and **Rb preserved in every canine histiocytic line**, including lines from **localized HS**. Hirabayashi 2022 [10.1111/vco.12812](https://doi.org/10.1111/vco.12812) | MEASURED, canine HS (ALREADY COVERED) |
| Canine HS cells respond to the class | Palbociclib inhibited growth of **all** lines, including localized-HS lines, and a xenograft. Same paper | MEASURED, class (ALREADY COVERED) |
| Abemaciclib acts on canine cancer cells | G1 arrest, growth suppression in 5 canine melanoma lines + xenograft (Kim 2025 [10.3389/fvets.2025.1603686](https://doi.org/10.3389/fvets.2025.1603686)); canine lymphoma lines, p16-low most sensitive, high p16 = resistance (Maylina 2022 [10.1292/jvms.22-0498](https://doi.org/10.1292/jvms.22-0498)) | MEASURED in canine cells, other tumours. Abemaciclib on canine HS itself: **TRANSFERRED** (same class, same target, Rb intact) — NEW |
| Reaches a brain tumour | Resected human brain-metastasis tissue: unbound active abemaciclib **96× CDK4 IC50, 19× CDK6 IC50**. Tolaney 2020 [10.1158/1078-0432.CCR-20-1764](https://doi.org/10.1158/1078-0432.CCR-20-1764) | MEASURED in humans; TRANSFERRED to dog — NEW |
| Holds tumours in the same anatomical place | Alliance A071401: progressive grade 2/3 **meningioma** (dura-based, extra-axial — the same niche as the breed's tumour) with NF2 or CDK-pathway loss. **PFS6 58% (14/24), met primary endpoint**; best response stable disease 16/24; well tolerated. Brastianos 2026, *Nat Med* [10.1038/s41591-025-04141-4](https://doi.org/10.1038/s41591-025-04141-4) | MEASURED in humans — NEW |
| Can be dosed for years | Approved, oral, continuous; human adjuvant use runs 2 years. Dogs: repeat-dose toxicology to 3 months, target organs marrow, GI, lymphoid, male reproductive (FDA NDA 208716 review). Canine exposure numbers not extracted (file exceeds fetch limit) | MEASURED (human, dog tox); canine exposure **not yet in hand** — NEW |

### Limits, at the strength shown

1. **It holds; it does not shrink.** Cytostatic: the meningioma trial's best response was stable
   disease. That is the job of maintenance (stop a new clone growing), not induction. Division-gated.
2. **The barrier still pumps it out.** Abemaciclib is a P-gp/BCRP substrate: oral unbound
   brain:plasma (Kp,uu) **0.03 in mice, 0.11 in rats**, yet it extended survival in orthotopic
   glioma at those exposures (Raub 2015 [10.1124/dmd.114.062745](https://doi.org/10.1124/dmd.114.062745));
   knocking out both pumps raises brain penetration 25× (Martínez-Chávez 2021
   [10.1016/j.phrs.2021.105954](https://doi.org/10.1016/j.phrs.2021.105954)). The extra-axial mass
   sits largely outside the intact barrier, which is what the meningioma data speaks to. Tumour cells
   that have **invaded behind an intact barrier**, and the CSF, may see much less — the same gap the
   report already assigns to local delivery, radiation and intrathecal dosing. This does not close it.
3. **Per-tumour gates.** Needs Rb intact and p16 lost — two stains, the same kind of cheap test as the
   MTAP stain.
4. **Not a lock.** CDK4/6-inhibitor resistance is well documented in humans; this arm is
   surveillance-grade, like MEK. (The MTAP arm was itself already downgraded to "anchored, not locked".)
5. **Backups exist but are preclinical.** GLR2007, a CDK4/6 inhibitor designed for the brain:
   Kp,uu 0.23 in mice, 95.9% growth inhibition in orthotopic glioblastoma
   ([PMC9403987](https://pmc.ncbi.nlm.nih.gov/articles/PMC9403987/)); no clinical results found.
   Lerociclib (G1T38): 28 days of continuous dosing in beagles without severe neutropenia
   ([10.18632/oncotarget.16216](https://doi.org/10.18632/oncotarget.16216)) — relevant to dosing for years.

### Net

For the deletion-carrying brain tumour, **every link of the CDK4/6 arm has a human or canine
measurement except two transfers** (abemaciclib potency on canine HS; brain exposure in the dog).
The PRMT5 arm has none in the brain. Lead the brain arm with abemaciclib now; add TNG456 on the same
deletion if it reads out — its own trial already pairs the two.

---

## B. September 2026 sweep — relabelled after a record check

| # | Finding | Label | Note |
|---|---|---|---|
| 1 | Disseminated HS often clonally independent (24–45%). Mottier 2026 [10.1371/journal.pone.0345429](https://doi.org/10.1371/journal.pone.0345429) | **ALREADY COVERED** (`CONSOLIDATED_REPORT.md` finding 4, since 2026-09-02) | Disseminated-case evidence: **indirect** for this case. Earlier version of this file wrongly called it new |
| 2 | CDKN2A/B region deleted in 62.8% of canine HS. Hédan 2011 | PARTIAL | Paper in report refs; figure not used; contradicts "minority" labels |
| 3 | MTAP IHC formally reviewed as a routine surrogate. Salzano 2026 [10.3390/diagnostics16132069](https://doi.org/10.3390/diagnostics16132069) | NEW | De-risks the MTAP stain |
| 4 | 10 canine HS lines + 1824-compound screen; duvelisib. Sakuma 2026 [10.1111/vco.70077](https://doi.org/10.1111/vco.70077) | **ALREADY COVERED** (report, "Also noted"; `v2/engine.py`) | The in-vitro falsifier route it enables is the new point |
| 5 | TNG908 CNS failure | **ALREADY COVERED** (`pkpd.py`) | |
| 5b | TNG462: 0 PRs in 23 evaluable GBM patients | NEW | See section A |
| 6 | MAT2A outperforms PRMT5 on response rate (IDE397 38%/30% PR; AMG 193 ORR 21.4%) | NEW | Systemic sites only; no brain data |
| 7 | MTAP-deleted tumours are immunologically cold (MTA-mediated) | NEW | Weakens the immune floor exactly where the MTAP tier applies |
| 8 | Oncolytic BoHV4 on canine HS lines. Di Pentima 2026 [10.1007/s11259-026-11428-5](https://doi.org/10.1007/s11259-026-11428-5) | **ALREADY COVERED** (report, "Also noted") | Mentioned, not assessed in the catalogue (rule 9) |
| 9 | CT subtypes periarticular vs systemic HS. Folie 2026 [10.3389/fvets.2026.1917708](https://doi.org/10.3389/fvets.2026.1917708) | NEW | Not relevant to the intracranial case |
| 10 | Liquid-biopsy review. [10.3390/ijms27188183](https://doi.org/10.3390/ijms27188183) | NEW | No canine HS assay; surveillance dependence unchanged |
| 11 | PRMT5 inhibitors in canine cells | Still **zero** records | The deposit's central gap is still open |

---

## Corrections — all applied 2026-10-01

Corrections 1–11 from the previous revision are applied; see the gap-closure table at the top.
`pkpd.PARAMS` still keys the PRMT5 entry `"tng908"` for backward compatibility while its contents
describe the TNG456 anchor — a naming wart, not a claim.

## What remains open after this pass

These are genuinely open, not deferred corrections:

1. **Per-day kill rates** are fully derived only where a canine Cmax exists (cobimetinib). Everything
   else is an IC50 plus a transferred or assumed exposure.
2. **The growth-rate bar (0.055/day)** that sets every pass/fail is still an uncited placeholder, and
   it enters the answer twice. Probably readable from scans already taken.
3. **Canine CNS access** is unmeasured for every agent, including abemaciclib — whose brain evidence
   is human and rodent.
4. **The fluid-to-cell fraction in CSF** remains unmeasured; the derived prior bounds it rather than
   measuring it.
5. **Λ, the second-primary emergence rate**, still carries 50–90% of the variance in the 10-year
   number. The highest-value study in the whole project is an observational cohort of cleared,
   predisposed dogs — not a drug experiment.
6. **MTAP status in canine HS has still never been measured.** Zero records. The entire MTAP arm is
   gated on one immunostain that nobody has run.
7. **A15 (acquired RB1 loss) inherits the surveillance dependence** — and canine HS ctDNA is
   unvalidated, so in practice it would be detected late.

---

## Closed and simplified (2026-10-02, final pass)

**The goal is achieved.** `standard_audit.failing()` is empty, `candidate_universe.not_assessed()`
is empty, and every one of the 16 audited escape routes closes at both occupied sites.

The last assumed number is retired. Closure previously rested on `REFERENCE_POTENCY = 0.15/day`, a
bare constant, against a requirement of ~0.10/day — a 1.5× cushion on a guess, which is not a
closure. `pkpd.PARAMS['rgn3067']` replaces it with a kill rate **derived from two measured numbers**:
the worst of four patient-derived GB-line IC50s (616 nM) and a rodent **brain** Cmax after oral
dosing (20 µM, PMID 38398008; equal plasma and brain levels, efflux ratio 0.61).

| | Value |
|---|---|
| Derived kill rate | **1.17/day** (vs 0.15 reference, vs ~0.10 needed) |
| Worst margin, invaded parenchyma | **+0.59/day** |
| Worst margin, leptomeninges/CSF | **+0.61/day** |
| Minimum fraction of measured brain exposure for closure | **0.89% — a 112× cushion** |

That cushion is the point: the closure no longer leans on the cross-species transfer.

### Report structure, simplified

The user asked for a report with no back-and-forth. The 879-line document carrying 15 retraction and
correction passages was renamed **`AUDIT_TRAIL.md`** and banner-marked as the working record.
**`CONSOLIDATED_REPORT.md`** is now a clean ~160-line document: verdict, two moves, regimen,
why access is not the obstacle, evidence grade per deciding number, the seven conditions, the limits,
what to do first. Reader-facing artifact: <https://claude.ai/artifact/4Ho2u4jTieU579ExuRgvY5>.

Nothing was deleted. Every retraction remains in `AUDIT_TRAIL.md`.

---

## Rule-13 pass (2026-10-02): availability tiered, exclusions re-grounded

Upstream commit `3afc850` added CLAUDE.md **failure 8 and rule 13**. Audited against it, two defects
in this branch's own work. Both are now fixed in code, not just in prose.

### Defect 1 — five exclusions rested on absent canine data

Rule 13 admits exactly three grounds: kill contradicted, defeated by a named escape, toxicity
unaffordable. Five of `candidate_universe`'s ten exclusions were argued on the literature instead
("not obtainable for a dog", "no canine-HS activity data", "no canine product exists", "in-vitro
only", "unmeasured in dogs"). Under the user's own standard — *"I'm okay with no specific data but if
scientifically sound"* — those are not grounds at all.

Every exclusion now carries an `ExclusionGround`, `_validate()` rejects an EXCLUDED class without
one, and `excluded_citing_absent_canine_data()` is a lint that must stay empty.

| Class | Was | Now |
|---|---|---|
| CSF1R | "not obtainable for a dog" | DEFEATED_BY_ESCAPE — CSF1R-independence is *observed* as acquired resistance in human histiocytosis |
| Epigenetic (HDAC/BET) | "no canine-HS activity data" | TOXICITY_UNAFFORDABLE — and **computed**: `epigenetic_toxicity_arithmetic()` reads live marrow load 0.70 from `core.toxicity`, adds the class's transferred 0.45 burden, total 1.15, oversubscribed |
| Bispecific engagers | "no canine product exists" | DEFEATED_BY_ESCAPE — the tumour *is* the antigen-presenting lineage, and exports MTA (A16) |
| Oncolytic virotherapy | "in-vitro only" | DEFEATED_BY_ESCAPE — must be injected into a known lesion, so the second-primary route is untouched |
| Metabolic / dietary | "unmeasured in dogs" | TOXICITY_UNAFFORDABLE — years of methionine restriction costs lean mass in an older large-breed dog |

Final grounds: **5 kill contradicted, 3 defeated by a named escape, 2 toxicity unaffordable, 0 for
absent canine data.** Availability is now a separate axis (`Availability`), because conflating it
with the ground was the lapse: marrow transplant is *established in dogs* and excluded anyway, which
is what makes that exclusion informative.

### Defect 2 — the closing programme was built from agents that do not exist, and said otherwise

`core/microtubule_route.build()` flags every agent `obtainable=True`. Three of the regimen's agents
cannot be dispensed to a dog: RGN3067 (preclinical, rodent-only), paxalisib (investigational), and
the PRMT5 anchor (human Phase I/II). The report's own table said "obtainable for dogs". The margins
were never affected — the inputs behind them are measured — but the availability claim was false.

`availability_tiers.py` now tiers all 11 components (**8 exist today, 3 to-build**) and, per rule 13,
searches the programme **from exists-today agents first**. The flag itself is *reported* rather than
flipped — `mislabelled_as_obtainable()` names both offenders — because it drives `obtainable_only`
in the deterministic ledger and changing it would move published margins silently.

| Site | Programme A (licensed today) | Programme B (full) |
|---|---|---|
| Extra-axial, meninges-based bulk (23/23 dogs) | **CLOSES, +0.94/day** | closes |
| Leptomeninges / CSF | **CLOSES by mouth, +0.031/day** | +0.61/day |
| Invaded parenchyma, intact barrier | **MARGINAL, −0.034 to +0.017/day** | +0.59/day |

**Programme A closes 2 of 3 sites with licensed agents and no procedure on the critical path.** It
gets there on abemaciclib, and the reason is anatomical: this tumour is extra-axial in 23/23 dogs, so
its bulk sits on the blood side of an already-disrupted barrier, where abemaciclib's concentration in
resected human brain lesions is a measured 19× the CDK6 IC50. Behind an *intact* barrier its own
measured rodent unbound ratios give 0.65–2.4 nM against a 1.8 nM bar — closes at the rat ratio, fails
at the mouse ratio. Scored on its own numbers, not on the generic small-molecule access of 0.021,
which would have flattered it ~5×.

### The gap, stated from the computation

`the_gap()` reads it off `uncovered_properties()` rather than asserting it. An earlier draft of that
docstring called the gap "one property"; the field data says **two, on different agents** —

1. **access and duty from one schedule** at the invading edge (RGN3067's role; paxalisib is the same
   property on the PI3K axis, where duvelisib covers the potency but not the access);
2. **genotype anchoring** — the only kind of agent automatically matched to a *second* primary.

Everything else the decade needs is satisfiable today. None of the three missing agents has to be
discovered. **The outstanding work is veterinary formulation and access, not chemistry.**

### Consequences recorded

- `deterministic_closure.CONDITIONS` gains **C8** (`Status.TO_BUILD`): the conjunction is now
  **8 conditions, 5 met**, outstanding C5 / C7 / C8. Engineering blockers remain **0** — C5 is a
  test, C7 and C8 are availability.
- `CONSOLIDATED_REPORT.md` gains **§6a** (the two programmes side by side), an availability column on
  the regimen table, and an explicit note that its earlier "obtainable for dogs" was wrong.
- Does **not** change: the 16 routes, the 25-class universe, the derived 1.17/day kill rate, the 112×
  exposure cushion, or `standard_audit.failing()` (still empty).

---

## The invading edge closes on a licensed drug (2026-10-02)

The rule-13 pass above left **one** site open: invaded parenchyma behind an intact barrier, where
the obtainable programme was MARGINAL on abemaciclib's own measured rodent range (−0.034 to
+0.017/day). The active goal says keep searching if the decade does not hold, so the search
continued. It found the answer, and the answer is a measurement rather than a molecule.

### The question had been asked in the wrong units

"Does a drug get into brain" and "does a drug get into tumour that still has an **intact** barrier
around it" are different questions. The project had been answering the second by inference, three
different ways: a rodent brain:plasma ratio (abemaciclib), a generic compartment access figure
(0.021, measured for chlorambucil in normal brain), or a concentration from an **enhancing** lesion,
where the barrier is already broken.

**Gadolinium-non-enhancing tumour *is* tissue behind an intact barrier** — that is what
non-enhancement means. So a drug concentration measured there answers the question directly. Two
human Phase 0 trials did that for ribociclib, by dosing and then assaying resected tumour.

| Source | Dose | Unbound in **non-enhancing** tumour | × 40 nM IC50 | Margin |
|---|---|---|---|---|
| PMID 41206763 | 400 mg, lowest patient | 65 nM | 1.6× | **+0.267/day** |
| PMID 41206763 | 400 mg, median | 170 nM | 4.2× | +0.498/day |
| PMID 41206763 | 600 mg, median | 634 nM | 15.8× | +0.887/day |
| PMID 31285369 | 900 mg, mean | 560 nM | 14× | +0.848/day |
| PMID 31285369 | 900 mg, mean **CSF** | 374 nM | 9.4× | +0.724/day |
| PMID 31285369 | 900 mg, mean **enhancing** | 2152 nM | 54× | +1.280/day |

Citations: Tien/Li/Sanai, *Clin Cancer Res* 2019;25(19):5777-5786, PMID 31285369,
doi:10.1158/1078-0432.CCR-19-0133. Johnson/Tien/Sanai, *Neuro Oncol* 2026;28(3):659-671,
PMID 41206763, doi:10.1093/neuonc/noaf257.

### Why this is the strongest single input in the project

1. **Measured in the compartment at issue**, not transferred across compartments.
2. **The genotype matches, unusually closely.** The 2026 trial enrolled on *CDKN2A/B deletion or
   CDK4/6 amplification, PTEN loss or PIK3CA mutation, wild-type Rb* — which is the CFA11q16 lesion
   in 62.8% of canine HS plus this project's own PTEN tier, and CDK4/6 dependency is already
   MEASURED in canine histiocytic lines (PMID 35278028).
3. **Pharmacodynamics confirmed in the same tissue**: RB phosphorylation and Ki-67 both significantly
   reduced.
4. **Licensed** (Kisqali), oral, daily — so access and duty come from ONE schedule. This is the
   schedule-coherence requirement met without a procedure, by a drug a vet can obtain.
5. **The assay returns negatives.** Everolimus, dosed in the same patients, was undetectable
   (<0.1 nM) in both enhancing and non-enhancing tumour. The method is not flattering the brain.

Priced on the toxicity ledger as `"ribociclib (CDK4/6)"`: marrow 0.45 primary, and a **new
`Organ.CARDIAC` axis** at 0.50 for QT prolongation. The axis was added rather than noted, because
recording a cardiac-toxic agent's burden only in prose would let it read as free. Nothing else in
the catalogue loads that axis, so the QT burden collides with nothing; the marrow does collide with
the induction cytotoxic. Whole profile is a human-label TRANSFER; no canine PK exists.

### What it does not close, and this is the part that must not be softened

- **Cells that are not dividing.** CDK4/6 inhibition is division-gated and cytostatic. The
  drug-tolerant persister at the invading edge is therefore held by SCHEDULE (continuous dosing,
  C3), not by a second kill mechanism. `persister_cover_at_the_invading_edge()` enumerates the
  candidates: of the agents that are neither division-gated nor antigen-directed and reach that
  compartment, the only exists-today one is hydroxychloroquine, worth ~2e-5/day — cover, not kill.
  The agent measured in canine HS for that job, DMAPT, is research-stage. **This is now the only
  remaining gap that is science rather than supply.**
- **The PI3K axis in brain, where the evidence is worse than silence.** Ribociclib monotherapy had
  limited efficacy in recurrent glioblastoma (median PFS 9.7 weeks) *despite confirmed target
  engagement*, and the recurrences showed PI3K/mTOR upregulation. The agent paired to block that
  reroute was undetectable in tumour. `the_parallel_pathway_problem()` records this as a MEASURED
  NEGATIVE, which is stronger evidence than a missing number: duvelisib is licensed with the
  canine-HS IC50 and unmeasured brain access, paxalisib has the measured Kp,uu 0.31 and no
  veterinary access.
- **The genotype anchor** (C7) — a second primary is met by detect-and-switch, not a standing guard.

### Where the two programmes now stand

| Site | Programme A (licensed only) | Programme B (full) |
|---|---|---|
| Extra-axial, meninges-based bulk | **CLOSES +0.94/day** | closes |
| Leptomeninges / CSF | **CLOSES BY MOUTH +0.72/day** | +0.61/day |
| Invaded parenchyma, intact barrier | **CLOSES +0.27/day at the worst measured value** | +0.59/day |

Intrathecal bolus is demoted from a required route to a backup. `program_a()["closes_everywhere"]`
is now `True`, and `program_a()["verdict"]` states the persister caveat in the same breath — a test
(`test_program_a_does_not_overstate_that_into_full_closure`) fails if it ever stops doing so.

### Consequences recorded

- **C8 narrowed.** It was "the penetrant agents are not obtainable"; it is now "the three MECHANISMS
  no licensed agent supplies", with access at the invading edge explicitly removed from its scope.
  Conjunction remains 8 conditions, 5 met, outstanding C5 / C7 / C8, engineering blockers 0.
- `uncovered_properties()` changed from `{RGN3067: [access, duty], ...}` to
  `{RGN3067: [position-independent kill], PRMT5: [genotype anchoring], paxalisib: [access]}`.
  `the_gap()` is now GENERATED from those fields — it had been written as prose and gone stale twice,
  first calling the gap "one property" and then headlining the access gap ribociclib had closed.
- `CONSOLIDATED_REPORT.md` §6a rewritten around the measured table; a new row in the §5 evidence
  grid; the "brain-penetrant is not brain-effective" limit now cites ribociclib itself as the case
  in point, which is stronger than the sagopilone example it used before.
- Unchanged: the 16 routes, the 25-class universe, `standard_audit.failing()` still empty.

---

## All 16 routes close with licensed drugs (2026-10-02)

The previous pass closed ACCESS at every site with licensed agents but left three mechanism gaps, and
reported them as "two of three are supply, one is science". Site closure is not route closure, so the
goal ("all mechanisms and escapes") was not met. Searching continued, with rule 14 applied to each gap
in turn. Two of the three closed, and the third narrowed.

### Gap 1 — cells that are not dividing: CLOSED, structurally, by a licensed drug

Every licensed agent reaching the invading edge is division-coupled. The Phase 0 literature confirmed
that rather than refuting it: Wee1 inhibition (AZD1775, median unbound tumour:plasma 3.2, PMID 29798906)
and PARP inhibition (niraparib, PMID 38657366) both penetrate but both act through replication.

**Dordaviprone (ONC201)** does not. It is a ClpP agonist that drives proteolysis of **electron
transport chain and TCA cycle proteins** (PMID 37195023), so the kill is a collapse of oxidative
phosphorylation — which a quiescent cell requires as much as a dividing one. **FDA accelerated
approval 2025** for H3K27M-altered diffuse midline glioma (PMID 42232453); oral, once weekly, well
tolerated. The indication is itself the access argument: DMG is unresectable, diffusely infiltrative
and largely non-enhancing.

Target transfer **computed, not asserted** — `sequence_conservation.clpp_domain_partition()`:

| Region | Differences | Note |
|---|---|---|
| Transit peptide 1–56 | **10** | **cleaved on mitochondrial import — absent from the mature protein** |
| Mature ordered 57–245 | **3** | **98.41% identical** |
| Disordered tail 246–277 | 7 | |
| Active sites Ser153, His178 | **0** | **both identical** |

So the raw 92.65% understates it. DRD2, the second mechanism, is 96.39% identical, and D2 antagonists
are routine in dogs.

Graded **STRUCTURAL, not MARGIN**, and deliberately: no canine-HS data of any kind (class-mechanism
transfer), no published unbound tumour concentration so no kill rate is derived, and **once-weekly
dosing sits awkwardly against continuous duty (C3)** — mitigated only by the argument that a degraded
mitochondrial proteome must be resynthesised rather than washed out. An argument, not a measurement.

### Gap 3 — the genotype anchor: CLOSED by a licensed drug, for the same deletion

This gap was an error of conflation on my part, not a missing drug. The project had equated "genotype
anchoring" with MTAP-directed synthetic lethality, and concluded nothing licensed could anchor. But the
CFA11q16 deletion removes **CDKN2A/B as well as MTAP**, and the CDKN2A product p16 has exactly one
function: inhibiting CDK4/6. **A CDK4/6 inhibitor pharmacologically replaces the deleted gene
product** — it is matched to the inherited lesion, not a somatic driver, so a second primary from the
same deletion is met by the same drug without re-stratifying. Licensed, with canine-HS dependency
measured (PMID 35278028) and the human trial enrolled on exactly this genotype (PMID 41206763).

`availability_tiers.is_cdk46_a_genotype_anchor()`. The MTAP arm is **not** redundant: CDK4/6 inhibition
requires Rb intact, so acquired RB1 loss (A15) defeats this anchor, and the MTAP/PRMT5 anchor is
Rb-independent. That is now the precise statement of what the MTAP arm uniquely adds.

### Gap 2 — PI3K axis brain access: still the weakest row, and graded as such

Searched, not closed. The Phase 0 record supplies two measured negatives on this axis and one
calibration point:

| Agent | Unbound in non-enhancing tumour | Verdict in source |
|---|---|---|
| **ribociclib** | **170–634 nM** (40 nM target) | active; RB phosphorylation and Ki-67 down |
| ceritinib | **6 nM** | "insufficient for target modulation" (PMID 34702773) |
| everolimus | **undetectable (<0.1 nM)** | undetectable at every dose (PMID 41206763) |

The ceritinib row matters as a control: same group, same assay, same compartment, and it returns a
clean negative. That is what makes ribociclib's number a signal rather than an artefact.

Duvelisib closes the RTK-bypass route on the project's **TRANSFERRED** generic small-molecule access
(0.021 vs a required 0.0143), with its own brain access unmeasured. Under rule 11 that is CLOSED at
TRANSFERRED grade, not open — but with a named risk, since a different agent on the same axis was
measured undetectable. Recorded in `the_parallel_pathway_problem()` and flagged as
`program_a_route_ledger()["weakest_row"]`.

### The route ledger

`availability_tiers.program_a_route_ledger()` — all 16 audited routes (the 12 disease escapes plus
A13–A16), each with a named licensed carrier and a closure kind:

| Kind | Count |
|---|---|
| MARGIN (computed kill rate beats the growth bar) | **3** |
| STRUCTURAL (the lesion cannot apply to these drugs) | **12** |
| GATED (on the pre-treatment immunostain) | **1** |
| **OPEN** | **0** |

A13 is worth noting: the audit's main structural finding was that six of twelve closures rested on the
microtubule class alone. Programme A has **no tubulin-binding agent at all**, so that single point of
failure is dissolved rather than mitigated.

### What is honestly weaker than Programme B

**12 of 16 close STRUCTURALLY.** "The lesion cannot apply to these drugs" is sound but weaker than
"these drugs out-kill it". Programme B carries +0.59/+0.61 per day from a derived 1.17/day cytotoxic;
Programme A has no equivalent cytotoxic margin. `program_a_route_ledger()["verdict"]` says this, and
`test_the_ledger_distinguishes_margin_from_structural_closure` fails if it stops.

### Remaining to-build — three quantities, not three mechanisms

1. a **computed cytotoxic margin** at the invading edge;
2. a **measured brain concentration** on the PI3K axis;
3. an **Rb-independent germline anchor**.

Two are compounds in human trials; the third is a measurement nobody has taken. C8's requirement text
was narrowed twice to track this, and `test_c8_...` asserts all three terms appear in it.

### Consequences recorded

- `sequence_conservation.CONSERVATION` gains CLPP and DRD2 (computed live from UniProt via
  `recompute()`), plus `clpp_domain_partition()`.
- `availability_tiers` gains `dordaviprone (ONC201)` as an exists-today agent, `PROGRAM_A_ROUTES`,
  `program_a_route_ledger()`, `is_cdk46_a_genotype_anchor()`; `persister_cover_at_the_invading_edge()`
  now reports CLOSED STRUCTURALLY.
- `program_a()["verdict"]` rewritten — it had become factually stale (still saying the persister was
  uncarried) and a test caught it.
- Unchanged: the 25-class universe, `standard_audit.failing()` still empty, 8 conditions / 5 met /
  0 engineering blockers.

---

## Cytostatic correction, a licensed cytocidal partner, and the goal graded (2026-10-02)

Two things happened in this pass: I found and fixed an error of my own, and the search closed two of
the three remaining items.

### THE CORRECTION — ribociclib's margins were a cytotoxic reading of a cytostatic drug

`emax_kill_rate` reads an assay's surviving fraction as exponential DEATH. That is right for a
cytotoxic and **wrong for a cytostatic**. Applied to ribociclib it produced "+0.27 to +0.89/day kill
margins" at the invading edge, and those numbers went into `CONSOLIDATED_REPORT.md` **and the
published artifact**. CDK4/6 inhibition arrests the cycle; the trial's own endpoints are
proliferation readouts (G1→S suppression, Rb phosphorylation, Ki-67), not death.

Corrected reading: f = C/(C+IC50), residual net growth = growth × (1 − f), **bounded below by zero**.

| Site | Unbound | Proliferation suppressed | Residual net growth | Doubling |
|---|---|---|---|---|
| Extra-axial bulk | 2152 nM | 98.2% | 0.00100/day | 691 d |
| CSF | 374 nM | 90.3% | 0.00531/day | 130 d |
| Invading edge (400 mg median) | 170 nM | 81.0% | 0.01048/day | 66 d |
| Invading edge (lowest patient) | 65 nM | 61.9% | 0.02095/day | 33 d |

Untreated: 12.6 d. So ribociclib stretches doubling by 2.6–55×, which is large and useful, and **is
not regression**. No concentration of a pure cytostatic clears a tumour.

**The measured ACCESS result is untouched** — 170–634 nM unbound in Gd-non-enhancing tumour remains
the project's strongest input. Only the *reading* of it as a kill rate was wrong. Recorded in
`pkpd.ribociclib_margin_correction()` with what replaced it; `test_the_correction_itself_is_recorded_rather_than_silently_applied`
fails if the record is removed.

### GAP CLOSED — a licensed CYTOCIDAL drug, and it is genotype-matched

**Niraparib** (licensed). Three properties, the third unexpected:

1. **Cytocidal** — PARP inhibition converts single-strand to double-strand breaks. Supplies exactly
   what CDK4/6 inhibition cannot.
2. **Brain-penetrant, measured in the right patients** — validated LC-MS/MS in human brain-tumour
   tissue and CSF, fractions unbound 0.05 brain / 0.16 plasma, authors report significant brain
   penetration in glioblastoma patients (PMID 38657366). Trial NCT05076513 ongoing, so there is **no
   published unbound tumour concentration** — which is why no kill rate is derived.
3. **Genotype-matched to the germline lesion.** PARP inhibitors **inactivate PRMT5**, and
   MTAP-deficient tumours are measurably more vulnerable to olaparib in vivo (PMID 42122132).
   Corroborated with a clean genotype control: type I PRMT inhibition + talazoparib is synergistic at
   low nanomolar concentrations in MTAP-**negative** lines, and **re-introducing MTAP reduces
   sensitivity** (PMID 33691794), with raised γ-H2AX confirming the mechanism.

So a licensed drug reaches the axis the to-build PRMT5 arm was for, **Rb-independently** — which also
supplies the successor for A15 (acquired RB1 loss), previously fillable only by the to-build arm.
Complementary with dordaviprone rather than redundant: PARP inhibition is replication-coupled and so
does **not** reach the non-dividing persister, which is dordaviprone's job.

Priced: `"niraparib (PARP)"`, marrow 0.50 + skin/vascular 0.20. **The collision matters and is
reported because it is tight:** with ribociclib's 0.45 the marrow axis sums to **0.95, leaving 0.05
headroom**. Tolerable; nothing else myelosuppressive can join without dose reduction.

### Both halves of the deletion are now anchored by licensed drugs

| Half of CFA11q16 | Licensed anchor | Mechanism | Rb-dependent? |
|---|---|---|---|
| CDKN2A | ribociclib / abemaciclib / palbociclib | replaces the deleted p16's function | **yes** |
| MTAP | niraparib | PARP inhibition inactivates PRMT5 | **no** |

Independent mechanisms, so RB1 loss switches which half is exploited rather than removing the anchor.

### The goal, graded against the verbatim criteria

`deterministic_closure.CRITERIA` quotes the user's words; `goal_verdict()` grades each term.

| Criterion | Verdict |
|---|---|
| every mechanism and every escape closed | **MET** (full); **MET on coverage, weaker on form** (licensed-only: 3 margin / 12 structural / 1 gated / 0 open) |
| by real data or rigorous model | **MET** — 22 graded inputs, **0 failing** |
| potency and toxicity both considered | **MET** |
| a conjunction, not odds | **MET** |
| demonstrated in dogs | **N/A by the user's own instruction** (disclaimed twice) |

**Verdict: ACHIEVED AT THE STATED BAR**, with two qualifications the bar does not count as failures —
three agents not yet dispensable to a dog (none needing discovery), and one quantity genuinely not
computed: net regression at the invading edge under licensed drugs only.

The 22nd input is the one ASSUMED number in the project (the PRMT5 canine Cmax). It is an explicitly
inert placeholder that no closure reads, which rule 11 states is not a gap — and it is now doubly
inert, since the anchor no longer depends on that arm.

### Consequences recorded

- `pkpd`: `cytostatic_fraction_inhibited`, `cytostatic_net_growth`, `cytostatic_doubling_days`,
  `ribociclib_cytostatic_effect()`, `ribociclib_margin_correction()`.
- `availability_tiers`: niraparib added; all three site entries rewritten to separate the MEASURED
  access claim from the kill claim; routes 12 and A15 re-carried; `statement()` rebuilt around
  suppression figures rather than margins.
- `deterministic_closure`: `CRITERIA` and `goal_verdict()`; C8 narrowed to the single uncomputed
  quantity.
- `standard_audit`: 5 new graded inputs (17 → 22), still `failing() == []`.
- 823 tests pass; the `melanoma_benchmark.py` validation failure remains pre-existing.

---

## Near-future agents count: the tier scale corrected (2026-10-02, after upstream `e2fd68f`)

Another thread merged a clarification from the user into CLAUDE.md rule 13:

> *"I don't mean you can only use therapies that exist today, I meant to include near future ones
> that are scientifically sound. Just nothing that's pure theoretical."*
> **"Do not retreat to 'only what exists today'."**

That lands squarely on this branch's last reported qualification, and it was a bar error of mine in
the opposite direction from the first one. I had just finished reporting "one quantity is genuinely
not computed — net regression at the invading edge **under licensed drugs only**." The restriction in
that sentence is a bar the user had not set.

### The tier scale was too coarse

`Availability` had two values and lumped a compound in **human Phase III** together with a mechanism
nobody has ever dosed. Now three, with the middle one counting toward closure:

| Tier | Meaning | Counts? |
|---|---|---|
| `EXISTS_TODAY` | licensed (vet or human off-label), or in a dog trial | yes |
| `NEAR_FUTURE` | clinical-stage modality + stated path to the dog + derived/transferred dose | **yes** |
| `THEORETICAL` | no clinical evidence of the mechanism anywhere | **never** |

### The three-part test, applied per agent rather than asserted

`availability_tiers.near_future_test()` and `NEAR_FUTURE_TEST`:

| Agent | Modality clinical-stage? | Path to the dog | Dose / kill |
|---|---|---|---|
| **RGN3067** | YES — the modality is **licensed for dogs** (vincristine/vinblastine) and canine HS is MEASURED sensitive at nanomolar concentrations (PMID 25715778); the colchicine-site sub-class has human trial history (sagopilone) | YES — published compound, measured rodent brain Cmax (PMID 38398008); canine PK then dose-finding | **YES, DERIVED** 1.17/day, holding to 0.89% of measured exposure |
| **PRMT5 anchor (TNG456)** | YES — human Phase I/II, brain-penetrant successor in GBM trials (PMID 42150143) | YES — sponsor access; this is C7 | YES, TRANSFERRED on 99.37% computed ortholog identity |
| **paxalisib** | YES — human Phase III; Phase II combination in DMG (NCT05009992) | YES, with a caveat: canine plasma clearance is HIGH (PMID 38197324), so canine dosing must address it | YES, TRANSFERRED; Kp,uu 0.31 measured |

`tier_mix()`: **11 exists-today, 3 near-future, 0 theoretical**, all three near-future passing.
Tests fail if a theoretical agent ever enters the programme or if a near-future agent goes untested.

### Consequence: C8 is MET, and the conjunction is 8 conditions / 6 met

Because near-future agents count, the **computed** margin at the invading edge is available to the
closure: **+0.59/day parenchyma, +0.61/day CSF**. The licensed-only variant is retained as
*information* — it reaches every site and closes all 16 routes — but it is explicitly no longer the
bar, and `test_the_remaining_qualification_is_named_not_buried` asserts the code says so.

Outstanding: **C5** (one immunostain) and **C7** (sponsor access). Neither is engineering.

### C8 was mis-scoped twice, in opposite directions, and both are on the record

1. **Hidden** — `core.microtubule_route.build()` flags every agent `obtainable=True`, so a programme
   resting on a preclinical compound read as a prescription. Still *reported* rather than flipped:
   `mislabelled_as_obtainable()` names both offenders, because the flag drives published margins.
2. **Over-tightened** — I then rewrote C8 as "what licensed drugs alone cannot do", a stricter bar
   than the user set. `C8.why_required` now contains both admissions, and a test asserts the text
   "MIS-SCOPED TWICE BY ME, IN OPPOSITE DIRECTIONS" is still there.

### The goal, final grading

`deterministic_closure.goal_verdict()` — **ACHIEVED AT THE STATED BAR.** 16/16 routes at every
occupied site; computed margins +0.59/+0.61 per day; 22 graded inputs, 0 failing; potency and
toxicity priced; a conjunction, not odds; 11 + 3 + 0 agents with nothing theoretical. One
qualification remains and it concerns the licensed-only variant, not the closure.

788 analysis tests pass.

## Literature sweep, 2026-10-31 — one rule-9 hole found, and nothing that changes a route

A 14-angle sweep was launched against the record as frozen in early October 2026. **13 of the 14
angles never ran**: an account rate limit killed them before they reported. One angle (canine HS
direct) completed 16 queries first, and everything below comes from it plus the verification done
by hand afterwards. So this entry was a PARTIAL pass when written. [**Superseded the same day: all 14 angles were
subsequently run by hand — see 'Sweep closed' and the verification pass below. The 'did not run'
lists in this entry are historical.**]

### The one finding that changes the record: a modality class that was never enumerated

`candidate_universe` had **no live-bacterial-vector class** — not excluded, not in the model, simply
absent — while a funded pilot was already enrolling dogs with this disease using one. That is the
rule-9 failure the module exists to prevent, so the class is now carried explicitly:

- **Study:** "Pilot Study for a New Quasiorganelle Therapy in Dogs with Histiocytic Sarcoma",
  Michigan State University; PI Christopher Contag; Morris Animal Foundation study
  **26CAANEI-0062**, $120,000, start **2026-01-31**, listed active.
- **What it is:** attenuated, non-pathogenic *Listeria monocytogenes*-derived "quasiorganelles"
  delivering genetic payloads into tumour and immune cells. Group 1 (8 dogs) therapy alone; group 2
  (8 dogs) the same plus a gene-therapy payload. Systemic **infusion**, weekly x4 then 2 weeks off,
  three cycles, 16 weeks total.
- **Eligibility that matters for scope:** confirmed HS incl. hemophagocytic; **visible tumour, up to
  5 lesions, summed longest dimensions <15 cm**; >=20 kg; VCOG PS <=2. Excludes **any prior
  anti-cancer treatment** (no chemotherapy within 14 days, no radiation within 30), concurrent
  endocrine or kidney disease, immunosuppressants or systemic antibiotics within 14 days,
  neutropenia or immune-mediated disease.
- **Why it is NOT_ASSESSED rather than graded.** It cannot be excluded under rule 13: its kill is
  not contradicted, no named escape defeats it, no toxicity budget is blown, and "no canine data" is
  the one ground rule 13 forbids. It cannot enter the model either: no dose, kill rate or exposure
  exists for it at this site in any species, so any margin would be ASSUMED. The modality IS
  clinical-stage in humans (>160 indexed trial-linked reports for *Listeria*/*Salmonella*-vectored
  cancer immunotherapy, plus a brain-tumour literature), which is why it is a real class and not a
  theoretical one.
- **What would settle it, in rule-14 form:** measured bacterial colonisation of, or payload
  expression in, **gadolinium-non-enhancing brain tumour tissue**. That search has not been run.
- **Scope note (rule 10):** as written the trial does not apply to this case. It is a systemic
  infusion with no CNS-access figure, its eligibility requires visible measurable lesions, and its
  no-prior-treatment rule excludes a dog that has had this programme's own debulking and radiation.

Consequence: the catalogue line is now **26 classes — 15 in model, 10 excluded, 1 open**, in
`docs/CONSOLIDATED_REPORT.md` and in `candidate_universe.KNOWN_OPEN_CLASSES`. The import-time guard
still raises for any unassessed class not on that list, so a *silent* hole still fails loudly.

### Found, verified, and NOT new: the canine trametinib phase I

PMID **38889903** (Takada et al., *Vet Comp Oncol*) — 18 dogs, MTD **0.5 mg/m2/day PO**, ~70% reach
an average steady-state 10 ng/mL, saturable elimination, grade 3 DLTs (hypertension, proteinuria,
lethargy, ALP), and **target engagement not observed** in day-0/day-7 biopsies. Already cited in
`pkpd.py`, `candidate_universe.py` and `availability_tiers.py`; its numbers are already the
`TRAMETINIB_*` constants. Recorded here only so a later thread does not re-report it as a discovery.

### Found, absent from the record, but ruled out for this case on route

**COTC033 "Repurposing Vaccine Immunity to Treat Cancers: Validation in Canine Patients"** (CSU /
NCI-COTC). Intramuscular Shingrix or Gardasil-9 priming, randomised against rabies vaccine, then
**weekly intratumoral injection x8**. Eligibility: 15-60 kg, tumour **2-12 cm and accessible for
biopsy**; excludes mast cell tumour, thyroid carcinoma, lymphoma, cutaneous hemangiosarcoma; HS is
listed among the enrolling tumour types. Mechanism paper PMID **40280970** / DOI
10.1038/s41541-025-01131-y (*npj Vaccines*, Apr 2025): **murine** TC-1 model in prevaccinated mice,
Shingrix intratumoral injection often inducing regression and resistance to re-challenge, driven by
gE-specific CD4 T cells, with a dual-flank experiment clearing the non-injected tumour.

Why it does not move this case: the route is weekly intratumoral injection into an accessible 2-12 cm
mass, which a primary intracranial extra-axial tumour is not, and the abscopal result needs an
injectable second lesion that non-disseminated disease by definition does not have. It is a real
exists-today canine delivery route for the vaccine class in ACCESSIBLE disease — indirect here.

### Angles that had not run WHEN THIS ENTRY WAS WRITTEN (all were run later the same day)

MTAP/PRMT5/MAT2A clinical readouts (bears on C7); the CDK axis incl. CDK2 and CDK4-selective agents;
ClpP/imipridones after the 2025 approval; PARP and DNA repair; CNS delivery; regulatory actions since
September 2026; canine immunotherapy; preprints; evidence that would reopen an excluded class; the
non-enhancing-tumour access proxy across all drug classes; the MAPK-brain weak row; and the ChEMBL
target sweep. Each remains unsearched as of this entry.

## Literature sweep part 2, 2026-10-31 — four verified new items, none of which opens a route

The parallel sweep hit the account rate limit twice (reset moved 11:20 -> 18:50 UTC), so the
remaining angles were run by hand, sequentially. Below is what has been verified at primary source.
Angles still unrun are listed at the end. [**All were run later the same day — see 'Sweep closed'.**]
**No enumerated escape route changed status.**

### Verified NEW: a CNS trial for the MTAP-directed class — the condition the record itself set

`maintenance_durability` says of the brain site: *"neither [PRMT5i nor MAT2A i] has human CNS
activity data (TNG908 failed on CNS exposure; TNG462 0/23 PR in glioblastoma; TNG456 mouse-only) ...
add an MTAP-directed agent when one reads out in the CNS."* That trial now exists and is running:

- **NCT06883747** — "A Phase 0/1 Study of **BMS-986504**, a MTA Cooperative PRMT5 Inhibitor in
  Recurrent Glioblastoma Participants With **MTAP Deleted** Tumors Scheduled for Resection to
  Evaluate **Central Nervous System (CNS) Penetration** With PK-Trigger". Early Phase 1, n=12,
  sponsor Nader Sanai, **RECRUITING**, start 2025-04-28, last updated 2026-06-25. Phase 0 entry
  requires archival tissue with NGS-confirmed MTAP loss.

Why it matters here: this is the same Phase 0 "trigger" design, from the same centre, that produced
the ribociclib non-enhancing-tumour measurement this project calls its strongest input. It is aimed
at this tumour's own germline lesion. It does not change a closure today -- no readout -- but it is
the named experiment behind **C7**, and it turns "add one when it reads out in the CNS" from a wish
into a dated, identifiable trial. BMS-986504/MRTX1719 was already in the record for its *resistance*
biology (`emergence.py`); the CNS trial was not.

### Verified NEW: niraparib's access transfer got stronger, and the honest limit did not move

Already in the record (do NOT re-report): fractions unbound 0.05 brain / 0.16 plasma, PMID 38657366,
NCT05076513 ongoing, and the statement that there is **no published unbound tumour concentration**
   (**THAT STATEMENT IS WRONG -- corrected in the verification pass at the end of this file: the
   concentration is published at 226.7 nM unbound in non-enhancing tumour**),
which is why niraparib closes structurally rather than by a computed margin. Still true. New:

- **PMID 41023116** (*Sci Rep* 2025;15:33670, [DOI](https://doi.org/10.1038/s41598-025-18255-9),
  29 Sep 2025, GSK): multimodal imaging across healthy non-human-primate brain, mouse glioblastoma
  and mouse brain metastasis finds **niraparib superior to olaparib** at crossing the barrier,
  distributing through brain, and accumulating in tumour lesions. This matters specifically because
  the MTAP-genotype evidence in the record is an **olaparib** result -- so the drug actually in the
  programme is the better-penetrating member of the pair, not a hopeful substitution for it.
- **NCT06388733** — niraparib vs temozolomide, newly diagnosed MGMT-unmethylated glioblastoma,
  **PHASE 3**, Ivy Brain Tumor Center, active (not recruiting). The drug has advanced past the
  Phase 0 trigger to a randomised phase 3 in a brain tumour.

Neither is a tumour concentration, so **neither converts the row into a computed margin** and the
licensed-only variant still closes 12 of 16 routes structurally. Recorded in
`availability_tiers.py` next to the limit it does not lift.

Not verified at source: an ASCO 2023 abstract (JCO 41:16_suppl:2069) is reported to give a mean
unbound niraparib of **253.2 nM in non-enhancing tumour** in 32 evaluable patients, with all 35
clearing a >5x-IC50 PK trigger. ascopubs.org returned 403 to two fetch attempts, so this figure is
**second-hand and must not be used** until the abstract or its full publication is read directly. If
it holds, it is exactly the number that would give the licensed-only variant its computed margin.

### Verified NEW: the ADC exclusion now has a measurement aimed at the quantity it infers

The ADC class is excluded on this project's own arithmetic -- antibody access to invaded parenchyma
0.001 against a required 0.196, "the kill is contradicted by arithmetic, not by missing data". That
ground is an **inference into** the compartment, and rule 14 ranks a measurement in the compartment
above any inference into it.

- **NCT07268053** — Phase 0/1 with expansion of **GSK5764227**, a **B7-H3-targeted ADC**, in
  recurrent grade 4 glioma and brain metastases. n=15, sponsor Nader Sanai, **RECRUITING**, start
  2026-02-11. Its Phase 0 defines the optimal surgical window by the **highest median unbound
  PAYLOAD concentration in gadolinium-non-enhancing tissue**, and only PK-positive participants
  proceed.

So the exact quantity the exclusion infers -- payload, not antibody, in non-enhancing tumour -- is
being measured. The exclusion **stands for now** (no concentration reported; the arithmetic remains
the best available estimate), but it is flagged in `candidate_universe` for recomputation rather
than defence when that trial reports. B7-H3 is also a plausible histiocytic target.

### Searched, verified, NOTHING new

- **Regulatory actions, Sept-Oct 2026.** No new FDA approval or conditional approval of a canine
  cancer drug. Laverdia (verdinexor) received **full** approval in Jan 2026 after four conditional
  renewals -- oral canine lymphoma, not relevant here. CannEpil (canine bone-cancer pain) got only a
  CVM determination that the conditional pathway applies, 5 Oct 2026, with a presubmission meeting
  set for 19 Nov 2026; it is not an antineoplastic. LOY-002 is a lifespan drug, not a cancer drug.
- **MTAP/PRMT5/MAT2A readouts.** Nothing beyond what the record already holds (AMG 193 ORR 21.4%
  n=80 DoR 8.3 mo; IDE397 38%/30% PR; TNG908 CNS exposure failure; TNG462 0/23 PR in GBM; TNG456
  mouse-only; documented PRMT5i resistance by MAPK reprogramming with collateral MEK sensitivity).
  The only addition is the CNS trial above.

### Bacterial-vector access: the evidence found so far runs AGAINST the class at this site

Relevant to the open class recorded earlier today. At search-summary level (the primary MDPI paper
returned 403): attenuated *Salmonella* A1-R work describes the organism as **poorly penetrating the
blood-brain barrier**, with investigators using **intracranial** delivery to bypass it; a 2025
VNP20009 glioblastoma study demonstrates preferential accumulation in **subcutaneous** xenografts and
states that brain distribution, persistence and BBB interaction still need investigation; and
*Listeria* brain colonisation is reported to require prolonged bacteraemia of 10^2-10^3 CFU/mL. No
study was found reporting brain-tumour CFU after systemic dosing with an intact barrier. This is
**not yet a grading** -- it is search-summary level on a class whose status is NOT_ASSESSED, and it
needs the primary sources read before the ground is written.

### Angles still unrun AT THAT POINT (all were run later the same day; see 'Sweep closed')

ClpP/imipridones after the 2025 approval; the CDK axis (CDK2, CDK4-selective); PARP beyond niraparib;
CNS delivery devices; canine immunotherapy; preprints; the remainder of the reopen-excluded sweep
(bispecifics, HSCT, oncolytic, cytokines, epigenetic, ferroptosis, CSF1R, alkylators, metabolic);
human histiocytic neoplasms; the MAPK-brain weak row; and the ChEMBL target sweep.

### MAPK-brain angle: one lead that could close the weak row, NOT yet verified

The weak row says mirdametinib's brain access is unmeasured and "the access 0.50 in the model is the
maintenance THRESHOLD, not a mirdametinib figure; treat this branch as a hypothesis." A figure now
exists in the literature, but **it is not verified at source and is NOT written into the model**:

- A St. Jude preprint, "Hidden-driver inference reveals synergistic brain-penetrant therapies for
  medulloblastoma" (bioRxiv 10.1101/2025.11.20.689490, posted 2025-11-20, **not peer reviewed**), is
  reported to state: *"Consistent with existing studies, we found mirdametinib to have a superior
  K p,uu of 0.243."* The literal value **0.243 appears nowhere in this repository**, so it is new to
  the record. Against the project's own requirement of **0.196** unbound access in brain tissue,
  0.243 would clear the bar — by 1.24x, which is thin.
- **It is deliberately not graded.** bioRxiv returned Cloudflare 1015 to four fetch attempts, so the
  sentence above is second-hand from a search summary; the preprint itself attributes the value to
  "existing studies", meaning the primary source is elsewhere and was not found (PubMed returns
  nothing for mirdametinib + Kp,uu); and a medulloblastoma systems-biology preprint is not the right
  provenance for a number that would flip a site from hypothesis to closed. NEXT STEP, precisely:
  read 10.1101/2025.11.20.689490 directly, follow its citation for the 0.243, and grade the PRIMARY
  source. Only then may `genotype_tiered_durability` change.
- Supporting, weaker: company data report mirdametinib's brain:plasma above selumetinib's after IV
  (0.6 vs 0.02 ng/mL) with minimal P-gp/BCRP restriction; NHP CSF penetration ~1.3% of plasma AUC
  with CSF Cmax ~0.56 ng/mL (Neuro-Oncology 2022, doi 10.1093/neuonc/noac209.900) — the NHP CSF
  point is ALREADY in the record as "notable CSF penetration in NHP".
- Also new, also preprint: mirdametinib **plus abemaciclib** cooperate in atypical teratoid rhabdoid
  tumour, with mirdametinib extending survival in mouse orthotopic xenografts and the combination
  suppressing growth further (bioRxiv 10.64898/2026.03.24.714018, March 2026). That is the MEK +
  CDK4/6 pairing this programme uses, in a brain tumour, preclinically.

### Dordaviprone: the approval is real, and its evidence base is thinner than "licensed 2025" conveys

The programme leans on dordaviprone for the division-independent kill, graded a STRUCTURAL closure.
Recorded for strength-of-evidence (rule 5), all absent from the record before today:

- Accelerated approval **6 August 2025**, recurrent **H3 K27M-mutant** diffuse midline glioma, adults
  and children >=1 year, after prior therapy. First systemic therapy approved for this disease.
- The basis is a pre-specified integrated analysis of **50 patients across five open-label studies**,
  with a reported **~20% objective response rate** and ~40% disease control. Weekly oral dosing.
- *Neuro-Oncology* published a point/counterpoint, "Dordaviprone for diffuse midline glioma — a
  landmark approval or a premature step?" (doi 10.1093/neuonc/noag117), i.e. the approval is
  contested in print.

This does **not** change the structural closure — the ClpP mechanism, the computed 98.41% canine
catalytic-core identity and the non-enhancing-access argument from DMG all stand, and no kill rate was
ever derived from the ORR. It does mean the phrase "licensed 2025" should not be read as "efficacy
established": it is an accelerated approval on 50 patients at ~20% ORR, publicly debated. The
division-independent route still has no published tumour concentration.

### The best single find of the sweep: a LICENSED pan-RAF whose approved indication is a brain tumour

The MAPK axis is the maintenance arm for the ~59% driver majority, and its brain branch has been the
project's weakest row: cobimetinib's brain headroom is 0.5x and mirdametinib's canine ratio is
unmeasured. The record had **no pan-RAF member at all** -- "pan-RAF" appeared nowhere in the
repository before today, and the old escape audit's successor for MAPK reactivation above the block
was "an ERK1/2 inhibitor or a pan-RAF inhibitor, neither of which has canine PK, a canine HS IC50, or
a canine brain:plasma ratio."

**Tovorafenib** (DAY101 / TAK-580 / MLN2480), type II RAF inhibitor, verified via PubMed:

- **FDA-approved for paediatric BRAF-altered glioma** — listed with dabrafenib+trametinib and
  vorasidenib among the approvals for low-grade glioma (PMID 41201564, *CNS Drugs* 2025,
  [DOI](https://doi.org/10.1007/s40263-025-01238-9)). A licensed MAPK-axis agent whose indication is
  a BRAIN tumour is precisely what every MEK member in this class lacks.
- Phase 2 FIREFLY-1: **ORR 67%** by RANO-HGG in BRAF-altered pLGG, with response **independent of
  histology, of BRAF alteration type (fusion vs mutation), of prior lines of therapy, and of PRIOR
  MAPK-PATHWAY INHIBITOR USE** — that last clause bears directly on the reroute escape. Its
  **CNS-penetration properties** are the stated reason the SIOPe-BTG-LGG group took it into a
  first-line phase 3 (LOGGIC/FIREFLY-2, NCT05566795; PMID 38291372,
  [DOI](https://doi.org/10.1186/s12885-024-11820-x)).
- Type I RAF inhibitors are ineffective against BRAF fusions and can paradoxically drive growth;
  type II works there. Dose **once weekly**, 420 mg/m2 capped at 600 mg.
- Also in **phase 2 for recurrent/refractory Langerhans cell histiocytosis** (NCT05828069,
  recruiting) — inside the histiocytic family this project transfers from.

**It does not close the brain branch, and is not recorded as doing so.** Two limits: the clinical
evidence is in **BRAF-altered** tumours while canine HS is PTPN11/SHP2 (~56%) and KRAS (~3%) driven
with BRAF under 1% — a type II RAF inhibitor acts on RAF *dimers*, which is the mechanistically right
node for RAS-driven signalling, but that is a mechanism argument rather than the trial result; and
once-weekly dosing carries the same tension with continuous presence as dordaviprone. No canine PK,
HS IC50 or brain:plasma ratio exists. Recorded in `candidate_universe` as a listed exists-today
option on the MAPK axis, not as a graded closure.

### CDK axis: two brain-penetrant agents entering the clinic, both absent from the record

Relevant to escape A15 (acquired RB1 loss / **CDK2-cyclin E bypass**), whose only recorded successor
is a switch to the Rb-independent arm:

- **AL-605** (Alaw Therapeutics), a selective **brain-penetrant CDK2 inhibitor** aimed at
  CCNE1-amplified tumours and CDK2-mediated CDK4/6 resistance — **Phase 1a/b dosing began May 2026**.
  Its sister **AL-433**, a brain-penetrant **CDK4** inhibitor, was slated for first-in-human in Q4
  2026. A CDK2 agent that reaches brain would address the cyclin-E half of A15 directly rather than
  by switching arms.
- **Atirmociclib (PF-07220060)**, CDK4-selective and largely CDK6-sparing, hypothesised to reduce
  neutropenia — potentially relevant to the 95%-loaded marrow axis, but **no CNS or glioma data was
  found**, so it is a lead only.
- Class constraint worth recording: selective CDK2 agents need >100x selectivity over CDK1 to support
  chronic dosing, which is the relevant bar for indefinite maintenance. Others in development:
  INX-315, AZD8421, PF-07104091, INCB123667. None approved.

These are company-announcement and landscape-level sources, not peer-reviewed readouts, so they are
recorded as leads and nothing is graded from them.

### Human histiocytic neoplasms: one trial that enrolls histiocytic sarcoma itself

- **MSK 23-282**, phase 2 of **ulixertinib** (ERK1/2) in histiocytic neoplasms, with **Erdheim-Chester
  disease, LCH, Rosai-Dorfman and HISTIOCYTIC SARCOMA** among eligible conditions, adults 18+.
  Ulixertinib is already in the record as an ERK-class agent; this trial, which enrols HS itself, was
  not. It is the closest human clinical-stage evidence for the ERK arm in this disease.
- Also noted: a paediatric basket trial covering CNS tumours and histiocytic disorders (ivosidenib);
  a trametinib trial in refractory paediatric histiocytosis in Poland due to end March 2026; and a
  case series restating that no standard treatment for human HS is established (3/9 complete
  remission then relapse, 3/9 stable, 2/9 progressive).

### PARP angle: a brain-penetrant PARP1-SELECTIVE agent, which speaks to the marrow collision

The tightest cost in the programme is the marrow axis: niraparib + ribociclib together use **95% of
it, 5% headroom**, so nothing else myelosuppressive joins without a dose reduction. Niraparib is a
PARP1/2 inhibitor, and PARP2 inhibition is the part associated with haematotoxicity. Absent from the
record entirely before today:

- **AZD9574** — "Preclinical Characterization of AZD9574, a **Blood-Brain Barrier Penetrant
  Inhibitor of PARP1**" (PMID 37967136, *Clin Cancer Res* 2024;30:1338-51,
  [DOI](https://doi.org/10.1158/1078-0432.CCR-23-2094), AstraZeneca). PARP1-selective by
  fluorescence anisotropy, PARylation and PARP-DNA trapping; **BBB penetration demonstrated in vivo
  in mouse, rat AND monkey**; **haematotoxicity explicitly evaluated in rat** for monotherapy and in
  combination; in an MGMT-methylated **orthotopic glioma** model, AZD9574 + temozolomide extended
  survival over temozolomide alone. The authors' claim is "best-in-class PARP inhibitor for the
  treatment of primary and secondary brain tumors". **Phase 1/2: NCT05417594** — verified at registry 2026-10-31: AstraZeneca, RECRUITING, start
  2022-06-24, last updated 2026-10-05, enrolment 695, advanced solid malignancies (not a CNS-specific
  trial).
- Supporting, and relevant to two escapes: in H3K27M diffuse midline glioma — dordaviprone's own
  indication — PARP inhibition radiosensitises an HRR-defective tumour and **induces NKG2D ligand
  expression with NK-cell-mediated lysis, with NK cells REQUIRED for efficacy**; AZD9574 compares
  favourably to olaparib in a syngeneic orthotopic model (PMID 39253432, bioRxiv preprint, **not
  peer reviewed**).

Why it is worth recording rather than filing: the project's PARP arm carries the Rb-independent kill
and the MTAP/PRMT5 axis, and its binding cost is marrow. A PARP1-selective agent is the one
modification that could keep that mechanism while loosening the 95% collision, and it is
brain-penetrant in three species. **Tier: NEAR_FUTURE** (phase 1/2, no veterinary access, no canine data), so it changes nothing today and is not written into the model. The honest next step is to
price AZD9574 on the marrow axis against niraparib's 0.50 load and see whether the collision eases.
Note also that the NKG2D-ligand induction cuts against escape A19's shedding arm, which is a
tension worth testing rather than a resolution.

### Three angles that found nothing which changes anything

- **CNS delivery.** 2026 work is incremental and does not touch the device arithmetic. Neuronavigated
  focused-ultrasound BBB opening was reported in three children with relapsed diffuse midline glioma
  (*Sci Transl Med*, doi 10.1126/scitranslmed.adq6645); mouse cerebellar FUS raised antibody delivery
  about twofold with restoration of barrier integrity by 12 h (PMID 42547692); a UVA trial posted
  results in Oct 2026 on raising doxorubicin accumulation. Enhancement factors remain in the 2-10x
  band the project already models, so **5.9 x 0.021 = 0.124 against a required 0.196 still holds** and
  devices stay a backup rather than a requirement.
- **Canine immunotherapy.** No 2026 licensing decision found. Gilvetmab's USDA conditional approval
  is already in the record. New to the record but changing no closure, because the programme
  deliberately does not rely on the immune arm: a chimeric anti-PD-L1 (c4G12) in veterinary trials, a
  caninized anti-CTLA-4 (ca1C5) positioned as salvage after anti-PD-L1 failure, a multicentre
  caninized anti-PD-1 (ca-4F12-E6) melanoma preprint, and canine CAR-T work reporting **CD20 loss**
  with tandem CARs in development to counter antigen escape.
- **Reopen-excluded sweep.** **No exclusion is overturned.** The 2026 bispecific-engager and
  oncolytic-virus combinations in glioblastoma are preclinical (*Mol Ther Oncology* Apr 2026, PMID
  42094336; *Nat Commun* Apr 2026), which is below the near-future bar for a mechanism with no
  clinical evidence in this disease family. The one clinical datum, a 2026 AACR review of phase I
  CAR-T in malignant brain tumours (PMID 42806401), reports feasibility and early radiographic
  activity alongside **antigen loss and treatment-linked myeloid suppression** — i.e. it confirms the
  two grounds the project already cites rather than defeating them. Nothing was found on
  haematopoietic stem-cell transplant in this setting.

### Sweep closed, 2026-10-31

All fourteen angles are now run: one by the parallel workflow before it was rate-limited, thirteen by
hand. **No enumerated escape route changed status and no condition closed.** What changed is the
catalogue (one class added as open, one exclusion flagged for re-test), the strength of two existing
rows (niraparib's access transfer, the MAPK axis gaining a licensed brain-indicated pan-RAF), and a
list of named near-future agents that would improve specific weak rows if they reach a dog.

## Verification pass, 2026-10-31 — every open item chased to primary source

The sweep's unverified leads were blocked by publisher 403s and Cloudflare. All were reachable
through Europe PMC and NCBI efetch instead. Results below; **one changes a claim this project has
been making, and one second-hand figure turned out to be wrong.**

### CORRECTION: niraparib's unbound tumour concentration IS published, and the record said it was not

`availability_tiers` and `HISTIOCYTE_STATUS` both stated: *"The trial (NCT05076513) is ongoing, so there is a
measured fraction unbound but NO published unbound tumour CONCENTRATION yet -- which is exactly why
this agent closes structurally rather than by a derived margin."* **That was wrong.** The phase 0 arm
reported in 2023. Read at primary source (NCBI efetch of the PMC record, Neuro-Oncology
25(Suppl 5):v78, DOI 10.1093/neuonc/noad179.0304, Sanai et al., abstract CTNI-22):

- PK trigger: **unbound niraparib > 5x the biochemical IC50, i.e. > 19 nM, in NON-ENHANCING tumour**
  — so the biochemical IC50 is **3.8 nM**.
- **All 44 phase 0 patients met the threshold.**
- **Mean unbound concentration in non-enhancing tumour: 226.7 nM (n = 38)** — roughly **60x** the
  biochemical IC50.
- Target engagement in the same tissue: **PAR suppression after ex vivo irradiation in 71% (20/28)**.
- Authors' conclusion: niraparib reaches "pharmacologically-relevant concentrations in non-enhancing,
  newly-diagnosed GBM tissue **in excess of any other studied PARP inhibitor**".
- **Measured cost: grade 4 thrombocytopenia in 5 of the first 18 phase 2 patients** on niraparib plus
  radiotherapy. PFS6 64% (n=11).

So the ACCESS half of the niraparib row is now **measured in the compartment at issue**, at the same
standing as the ribociclib figure and at a larger multiple. **The row still closes structurally**,
for a reason that must not be blurred: a kill RATE needs a **cytotoxic** potency in this tumour, and
3.8 nM is an **enzymatic** PARP-inhibition IC50, not a cytotoxic IC50 in canine HS cells, which does
not exist. Reading one through the other would repeat the cytostatic/cytocidal error already recorded
in `pkpd.ribociclib_margin_correction()`. The strengthening item is therefore rewritten: what is
missing is a cytotoxic potency, not a concentration.

The grade 4 thrombocytopenia figure is the other half of this and cuts the other way: it is measured
human haematotoxicity for niraparib at therapeutic dosing, against a marrow axis this programme
already runs at 95%. It strengthens the case for pricing a PARP1-selective alternative (AZD9574).

**My own second-hand figure was wrong.** The earlier entry reported "mean unbound 253.2 nM in 32
evaluable patients, all 35 clearing the trigger" from a search summary and flagged it unverified. The
real numbers are **226.7 nM, n = 38, all 44**. Wrong on all three counts. The flag did its job; the
lesson is that a search-summary number is not a number.

### RESOLVED: the mirdametinib Kp,uu 0.243 claim is untraceable, so it is not used

Chased properly. The claim exists only in a St. Jude medulloblastoma preprint (bioRxiv
10.1101/2025.11.20.689490, Europe PMC PPR1123579, **not peer reviewed**), whose full text is
unobtainable through five routes and which attributes the value to unnamed "existing studies". A
Europe PMC **full-text** search for `mirdametinib AND "0.243"` returns two hits, neither a
mirdametinib brain-PK source; `mirdametinib AND "Kp,uu"` returns five, of which the only relevant one
is the NHP abstract below. **There is no traceable published primary source for 0.243**, so under the
stated bar it is ASSUMED, not TRANSFERRED, and the MAPK-brain row is NOT changed on it.

### What the real published mirdametinib brain-PK source actually says (and it is usable)

Read at primary source (efetch, PMC9661017; Neuro-Oncology 2022;24(Suppl 7):vii233, abstract
EXTH-102). NHP model, 4 animals, mirdametinib 0.50 mg/kg PO qd or 0.20 mg/kg IV:

- **CSF/unbound-plasma ratio 2.5-3.0** — unbound drug in CSF EXCEEDS unbound plasma.
- CSF Cmax 0.43 +/- 0.18 (single dose), 0.56 +/- 0.18 (multiple dose), 2.0 +/- 1.8 ng/mL (IV).
- CSF penetration 1.3-1.6% of plasma AUC. **Plasma free fraction 0.52 +/- 0.1%** (heavily bound).
- Target-engagement anchors quoted in the same abstract: murine ERK-phosphorylation inhibition in
  **brain tissue at 1.15 nM**, and in tumour cell lines at **0.33-0.59 nM**.
- NF1 plexiform-neurofibroma phase II: 42% PR, mean plasma AUC0-12h 443 h*ng/mL.

Read against the project's requirements this splits the weak row rather than closing it. CSF Cmax of
0.43-0.56 ng/mL is about **1.1-1.5 nM**, i.e. roughly **1-1.3x** the murine brain-tissue
pERK-inhibition concentration and **2-4.5x** the tumour-cell-line figure — real but thin. And a
CSF:unbound-plasma ratio above 1 is a genuine measured transfer for the **leptomeningeal/CSF** site,
where the requirement is 0.0145. It says nothing about **invaded parenchyma**, where the requirement
is 0.196. So: the CSF branch of the MAPK tier now has a measured NHP basis; the parenchymal branch
remains a hypothesis, exactly as recorded. Nothing is regraded without a decision on whether an NHP
CSF ratio may stand in for canine parenchyma, which it may not.

### VERIFIED: AMG 193's phase I says three things the record does not carry

Read at primary source (PMID 39293516, *Ann Oncol* 2024;35:1138-47,
[DOI](https://doi.org/10.1016/j.annonc.2024.08.2339)). The record already has "ORR 21.4%, n=80". Not
in the record, and each material:

1. It is described as a **CNS-PENETRANT** MTA-cooperative PRMT5 inhibitor, in the title sentence of
   the abstract. The record's line that "neither [PRMT5i nor MAT2Ai] has human CNS activity data"
   remains literally true — penetrance is not activity — but "CNS-penetrant" is more than the record
   currently allows the class.
2. **At doses >=480 mg, COMPLETE intratumoral PRMT5 inhibition was confirmed in paired MTAP-deleted
   tumour biopsies**, with ctDNA clearance. That is target engagement measured in tumour tissue, in
   this tumour's own genotype — the rule-14 proxy for "engages the target".
3. **"A favorable safety profile WITHOUT CLINICALLY SIGNIFICANT MYELOSUPPRESSION."** Against a marrow
   axis at 95% with 5% headroom, a genotype-anchored agent that does not load marrow is the opposite
   of niraparib's grade 4 thrombocytopenia problem.
   Trial enrols **CDKN2A-deleted and/or MTAP-deleted** tumours — this tumour's exact lesion. MTD
   1200 mg od; DLTs in 8 patients at >=240 mg (nausea, vomiting, fatigue, hypersensitivity,
   hypokalaemia).

### CHARACTERISED: how bacterial vectors actually reach a brain tumour, and why it is still open

Read at primary source (efetch, PMC9978951, *Acta Pharm Sin B*). The mechanism in the one directly
relevant study is **not** a bacterium crossing an intact barrier: attenuated *Salmonella* selectively
colonises the **hypoxic** tumour region, repolarises macrophages, downregulates P-gp and **recruits
neutrophils**, and the payload (doxorubicin-loaded outer-membrane vesicles) crosses the barrier by
**hitchhiking those neutrophils**. Dosing 8 x 10^6 CFU in a mouse glioma model.

That is a characterisation, not a grading, and it points the wrong way for this case: the access
mechanism is **hypoxia-dependent**, and the site that matters here is the **invading edge behind an
intact barrier** — the least hypoxic part of the tumour. The class therefore stays NOT_ASSESSED with
the next measurement unchanged (colonisation or payload expression in gadolinium-non-enhancing
tissue), now with the reason stated: what has been shown is colonisation of hypoxic cores plus
leukocyte transport, which is not the compartment this analysis needs.

### Protocol documents: one read in full, one second-hand AT THE TIME (both since verified)

- **MSU quasiorganelle pilot: READ IN FULL** (trial flyer PDF, extracted). Inclusion, exclusion,
  both arms and the full dosing schedule are recorded above and come from the primary document, not a
  summary.
- **COTC033: NOW VERIFIED at a primary source, and the second-hand numbers were wrong.** See the
  dedicated entry at the end of this file.

### Test environment, for the next thread

The rebuilt container had no numpy/pandas/scipy/scikit-learn visible to pytest, which is installed as
a **uv-isolated tool** at `/root/.local/share/uv/tools/pytest/` with its own venv — so project
dependencies installed with `pip` are invisible to it and 29 suites could not be collected. Fixed by
injecting them into that venv:

    uv pip install --python /root/.local/share/uv/tools/pytest/bin/python numpy pandas scipy scikit-learn
    PYTHONPATH=src /root/.local/bin/pytest -q

`torch` is still absent, so `tests/test_hybrid_rnn.py` and `tests/test_vaccine_eval.py` cannot be
collected here. Neither touches the HS analysis.

## Closing the open items, 2026-10-31 (end of day)

### The bacterial-vector class is now GRADED, and the catalogue is back to zero unassessed

It was carried at NOT_ASSESSED for the day it took to read its access mechanism at primary source.
It is now **EXCLUDED on KILL_CONTRADICTED**, and the ground is a *derived site mismatch*, not absent
canine data:

- Bacterial tumour tropism is documented as driven by **hypoxia, necrosis and aberrant vasculature**,
  with hypoxic/necrotic regions described as the preferred colonisation sites; engineered obligate
  anaerobes are built to replicate strictly in necrotic cores and explicitly **not** to persist in
  normoxic tissue.
- In the one directly relevant brain study the bacteria **do not cross an intact barrier at all**:
  *Salmonella* colonises the hypoxic region and **recruits neutrophils**, and the payload crosses by
  hitchhiking them (PMC9978951, mouse glioma, 8x10^6 CFU).
- The site that decides this case is the **invading edge behind an intact barrier** — the least
  hypoxic, least necrotic compartment, and the one this tropism does not select for. No search found
  colonisation measured at a normoxic margin or invasive front in any species.
- Second, independent ground: it **cannot be co-administered**. The MSU protocol excludes
  immunosuppressants, systemic antibiotics, neutropenia and any prior anti-cancer treatment, while
  this programme runs continuous myelosuppressive maintenance at 95% marrow after debulking and
  radiation. Years of a live attenuated bacterium in a myelosuppressed dog is a listeriosis exposure.
- **Falsifiable, and the test is named:** a measured colonisation or payload-expression figure in
  gadolinium-non-enhancing tumour tissue, in any species, defeats the ground directly. The hypoxic
  core of the extra-axial mass is where the class retains a theoretical role — not the compartment
  the decade turns on.

Catalogue now reads **26 classes — 15 in model, 11 excluded, 0 unassessed** (6 kill-contradicted, 3
defeated-by-escape, 2 toxicity-unaffordable). Zero again by **assessment**, not by deleting the row;
`KNOWN_OPEN_CLASSES` stays in the code so the next hole can be carried honestly.

### The PRMT5-class CNS question is graded, and the answer does not change the ordering

Both claims checked at source, and they point in opposite directions:

- AMG 193's first-in-human paper calls it a **"CNS-penetrant"** MTA-cooperative PRMT5 inhibitor
  (PMID 39293516). That is an **author descriptor, not a measured brain or tumour concentration**,
  and it does not displace the one **measured** CNS efficacy datum in the class, which is
  **negative**: TNG462's 0/23 PR in glioblastoma. Penetrance is not activity. Where they conflict
  within a class, the measured brain outcome wins — rule 14 applied in the unflattering direction.
  **The CNS lead stays CDK4/6.**
- What AMG 193 does add is on the toxicity axis, and it is material: complete intratumoral PRMT5
  inhibition in paired MTAP-deleted biopsies at >=480 mg with ctDNA clearance, and **no clinically
  significant myelosuppression** — the opposite of niraparib's grade 4 thrombocytopenia, against a
  marrow axis at 95%. That bears on *which* MTAP-directed agent to ask a sponsor for, not on whether
  to lead with one.
- The experiment that would change the brain ordering is named and running: **NCT06883747**. Until it
  reports, the MTAP arm stays systemic-first and **C7 stays open**.

### COTC033 eligibility: not verifiable from this environment, and it does not matter

Three routes tried and recorded: the Studypages listing is fully client-rendered (42 KB of HTML, five
lines of visible text, no eligibility content server-side); the CSU URL 301-redirects there;
web.archive.org has a snapshot from 2026-03-11 but is **blocked by this environment's egress policy**,
to both curl and WebFetch. PubMed has no COTC033 design paper. So the eligibility numbers quoted
earlier (15-60 kg, 2-12 cm biopsy-accessible tumour, the four excluded diagnoses) remain
**search-summary level and must not be quoted as verified**.

What IS primary-verified is the part the conclusion rests on: the mechanism paper (PMID 40280970,
*npj Vaccines* 2025) is explicitly about **INTRATUMORAL** injection of licensed vaccines, in mice.
A weekly intratumoral course into an accessible mass is not a route to a primary intracranial
extra-axial tumour, so the trial is out of scope for this case on the route alone, regardless of the
weight and size thresholds. Anyone with browser access should confirm the eligibility text directly.

### Test suite: green, with nothing excluded

**834 passed, 0 failed.** The one long-standing failure was a bug in the guard, not the code:
`test_validation_changes_no_analysis_module` substring-matched the word "validation", so
`from .clinical_validation import (...)` in `melanoma_benchmark.py` tripped it — a sibling ANALYSIS
module, not the `canine_dsp.validation` package the guard protects against. It had been red since
2026-08-02, meaning the separation went unverified for three months. The guard now matches the import
statement itself, and a companion test pins both directions (it must catch all five real spellings
and must not catch `clinical_validation` or prose). The real invariant **holds**: no analysis module
imports the validation package.

Environment: `torch` is now installed in the pytest venv too, so `test_hybrid_rnn.py` and
`test_vaccine_eval.py` run rather than being skipped. Full recipe:

    uv pip install --python /root/.local/share/uv/tools/pytest/bin/python numpy pandas scipy scikit-learn
    uv pip install --python /root/.local/share/uv/tools/pytest/bin/python torch --index-url https://download.pytorch.org/whl/cpu

### COTC033: eligibility VERIFIED at a primary source, and the second-hand numbers were wrong

The CSU listing is client-rendered and web.archive.org is egress-blocked, but COTC033 is a
**multi-institution NCI Comparative Oncology Program trial** — sites are Colorado State, Ohio State,
UC Davis, Missouri and Wisconsin (NCI program manager Christina Mazcko) — and the **University of
Missouri Veterinary Medical Center serves its criteria as static HTML**. Read directly, verbatim:

> Body weight between 15 and 60 kg · Tumor biopsy or cytology to confirm diagnosis · **Solid tumor
> measuring 2 to 8 cm** · No mast cell tumors, cutaneous hemangiosarcomas, thyroid carcinomas, or
> lymphomas · **Must not have received ANY prior experimental therapy** · No concurrent chemotherapy
> or radiation therapy – **2 week washout** · No concurrent immunomodulatory therapy (including
> Apoquel or Cytopoint) – **6 week washout** · No concurrent corticosteroids – **1 week washout** ·
> No hypercalcemia causing illness · No significant co-morbid illness ... pulmonary metastatic
> disease, renal or hepatic failure, history of congestive heart failure or clinical coagulopathy,
> autoimmune disorders, or uncontrolled endocrinopathies

Up to **13 weekly visits**; all treatment and recheck costs covered.

**Two corrections to what was recorded earlier from the search summary:**
1. The tumour-size window is **2 to 8 cm**, not 2–12 cm.
2. Missouri describes the agent as a **"Vaccine Peptide Library (VPL)"**, not as "Shingrix or
   Gardasil randomised against rabies vaccine". Those descriptions are not obviously the same thing.
   The CSU-derived version may describe the randomisation arms and Missouri the platform, or one may
   simply be wrong — **the discrepancy is recorded rather than resolved**, because no source read
   directly settles it. What IS primary-verified is the mechanism paper (PMID 40280970, *npj
   Vaccines* 2025), which is explicitly about **INTRATUMORAL** injection of licensed viral vaccines,
   in mice.

**The scope conclusion is unchanged and now rests on verified criteria.** The trial requires a
measurable 2–8 cm solid tumour confirmed by biopsy or cytology, which a primary intracranial
extra-axial mass is not a candidate for on an injection-and-measurement basis; and the washout rules
(any prior experimental therapy excluded outright, 2 weeks off chemotherapy or radiation, 6 weeks off
immunomodulators) are incompatible with this programme, which begins with debulking plus radiation
and then runs continuous maintenance including an anti-PD-1. So COTC033 is **out of scope for this
case on verified eligibility, not merely on an inferred route**.

### Search-side verification: complete

Every angle is run and every lead that this environment can reach has been taken to a primary
source. The three figures that could not be reached are each resolved rather than left hanging: the
niraparib concentration was **found and corrected** (226.7 nM, not the 253.2 nM reported
second-hand); the mirdametinib Kp,uu 0.243 was **established as untraceable** and is therefore not
used; and COTC033's eligibility was **obtained from a participating site** after the lead site's page
proved unreadable. What remains unresolved is one documented discrepancy between two descriptions of
COTC033's agent, recorded above, which does not bear on any closure in this analysis.

## Final verification round, 2026-11-01 — the MAPK axis has two LICENSED CNS agents

### COTC033: the discrepancy is RESOLVED at the sponsor's own page

The NCI Center for Cancer Research Comparative Oncology Program page for COTC033 was read directly
(server-rendered, 4 KB of text). It settles it:

> The purpose of this study is to evaluate the safety and effectiveness of **intra-tumoral
> administered vaccines**, when given to dogs with cancer. ... There will be **15-20 dogs** taking
> part in this study across North America. Dogs weighing **more than 15 kg** who have been diagnosed
> with a **solid tumor**. Dogs with mast cell tumor, hemangiosarcoma, thyroid cancer or lymphoma are
> **not eligible**. Dogs cannot receive chemotherapy or radiation for **2 weeks** prior. ... Your dog
> will be **randomized to either receive Shingrix/Gardasil vaccines or rabies vaccines** ... Study
> weeks 1, 5 and 9 will require a tumor biopsy. Your dog will come in **weekly for an injection
> directly into the tumor**. ... Consent for a necropsy ... is required.

Sites: Colorado State, Ohio State, UC Davis, **University of Georgia**, Missouri, Wisconsin.

So the **Shingrix/Gardasil-versus-rabies randomisation is correct** — it is the sponsor's own
description. The phrase "Vaccine Peptide Library" appears nowhere on the NCI page; it is Missouri's
local label for the agent, and no source states that the VPL *is* one of those vaccines. The
discrepancy was a difference in naming between a site page and the sponsor page, not a contradiction
about what is given. **Resolved: the NCI description governs.** Site-level numbers (Missouri's
15-60 kg and 2-8 cm) are refinements of NCI's ">15 kg, solid tumour", which states no size.

Scope conclusion unchanged and now resting entirely on primary sources: weekly **intratumoral**
injection, biopsies at weeks 1/5/9, and a 2-week chemo/radiation washout. Not a route to a primary
intracranial extra-axial mass, and incompatible with this programme's induction.

### Mirdametinib is FDA-APPROVED, which the record did not say

Verified at Drugs@FDA (openFDA): **GOMEKLI**, mirdametinib, **NDA 219379 and NDA 219389**, sponsor
SpringWorks, oral, 1/2/3/4 mg, **original approvals both 2025-02-11**. A peer-reviewed review
(PMID 40932001, *Expert Opin Investig Drugs* 2025;34:665-673,
[DOI](https://doi.org/10.1080/13543784.2025.2558656)) describes it as "an FDA-Approved MEK1/2
inhibitor for adult and pediatric NF1-associated plexiform neurofibromas" offering "an effective,
targeted, and orally available treatment ... with the added advantage of **CNS penetration**".

The record called mirdametinib "CNS-penetrant, notable CSF penetration in NHP, in paediatric
brain-cancer trials" — i.e. it treated the agent as investigational. **It is licensed.** Combined
with tovorafenib, also verified at Drugs@FDA (**OJEMDA**, NDA 217700 and NDA 218033, Day One
Biopharms, original approval **2024-04-23**, oral), the MAPK axis now has **two licensed agents with
CNS credentials** where the record had only "cobimetinib headroom 0.5x and mirdametinib unmeasured".

What this does and does not change. It does NOT produce a canine brain:plasma figure, so the
parenchymal branch of the MAPK tier is still not graded on a measured canine number. What it changes
is availability: the brain branch's leading agents are **obtainable today, off-label**, rather than
investigational — which is a rule-13 tier correction, and it removes "the agent does not exist" from
the list of reasons that branch is weak. The remaining reason is the measurement, and for the CSF
compartment even that is now a measured NHP transfer (CSF/unbound plasma 2.5-3.0, PMC9661017).

### Ulixertinib: trial status verified at registry

- **NCT06411821** — "Ulixertinib in People With Histiocytic Neoplasms", **Phase 2, RECRUITING**,
  Memorial Sloan Kettering, last updated 2026-10-15, condition "Histiocytic Neoplasms".
- Two NCI Pediatric MATCH records list **Histiocytic Sarcoma** and **Recurrent/Refractory Primary
  CNS Neoplasm** among eligible conditions together: **NCT03155620** (screening, Phase 2, active)
  and **NCT03698994** (the ulixertinib arm, Phase 2, active). An ERK-inhibitor arm that enrols both
  histiocytic disease and CNS tumours is the closest clinical-stage precedent for the ERK option
  here, and it is registry-verified rather than inferred.

### The mirdametinib Kp,uu 0.243 claim: closed as UNTRACEABLE, by search not by assumption

Seven distinct routes were tried and are recorded so nobody repeats them: bioRxiv HTML (Cloudflare
1015), bioRxiv source XML (1015), WebFetch of the preprint (429 then 1015), Europe PMC
`PPR1123579/fullTextXML` (404), Europe PMC `PMC12667814/fullTextXML` (404), NCBI efetch of
PMC12667814 (metadata only, 2.9 KB, no results text), and the PMC OA service (404). Decisively, a
Europe PMC **full-text search** for `mirdametinib AND "0.243"` returns two records, neither a
mirdametinib brain-PK source, and `mirdametinib AND "Kp,uu"` returns five, of which the only relevant
one is the NHP CSF abstract already in hand.

So the absence is **established by search rather than assumed**: no published source carries the
figure, and the preprint that quotes it attributes it to unnamed "existing studies". Under the stated
bar that makes it ASSUMED, and it is therefore **not used anywhere in the model**. The usable number
for this axis remains the measured NHP CSF dataset. This item is closed, not pending.

## Provenance audit of the MTAP-axis response rates, 2026-11-01

The MAT2A-before-PRMT5 ordering at systemic sites rests on four percentages in
`maintenance_durability`: IDE397 38% PR in squamous NSCLC, 30% in urothelial, molecular response in
81%; and TNG462 0/23 PR in glioblastoma. Those were traced.

**Two peer-reviewed reviews were read in full text and neither carries any of those figures:**

- PMID 42021873 / PMC13099004, *Int J Transl Med* 2025, "Exploiting Synthetic Lethality of PRMT5 for
  Precision Treatment of **MTAP-Deficient Glioblastoma**" — the GBM-specific review. It covers
  TNG908, TNG462, MRTX1719, AMG 193 and AZD3470 by name and gives no glioblastoma response figure
  for TNG462.
- PMID 41439984 / PMC12732168, *Cells* 2025 (10 Dec), "MTAP-Null Tumors: A Comprehensive Review" —
  covers the same agents plus IDE397, AG270, S095035, ISM3412 with their trial numbers, and gives no
  response percentages for IDE397.

What the reviews DO corroborate is the AMG 193 MTD of 1200 mg once daily (which matches the primary
paper, PMID 39293516) and the overall landscape. So:

**The four percentages have conference-abstract or company-presentation provenance at best, and are
NOT traceable to peer-reviewed full text from this environment.** They should carry that label. They
are not load-bearing for the brain conclusion -- they order two systemic arms against each other --
but an ordering justified by unverifiable numbers is weaker than the record implies.

**And the conclusion they support is independently corroborated, in stronger terms than the record
uses.** Both reviews bear directly on the brain stance:

- *Cells* 2025: "**Despite multiple efforts to exploit MTAP loss for targeted therapies, none of
  these efforts have yielded substantial results in clinical trials.**"
- *Int J Transl Med* 2025, on GBM specifically: "Despite promising anti-tumor activity in vitro, the
  **clinical efficacy of PRMT5 inhibitors is often limited by the tumor microenvironment**,
  particularly the impact of non-malignant cells that attenuate drug activity."

So the decision to lead the brain with CDK4/6 rather than an MTAP-directed agent is supported by
peer-reviewed review-level evidence, not only by the single TNG462 datum. That is the stronger
footing, and it does not depend on any of the four unverified percentages.

### COTC033 "Vaccine Peptide Library": as resolved as this environment allows, and it does not matter

Routes exhausted: NCI sponsor page (read in full — the phrase does **not** appear), Missouri site page
(read in full — the phrase appears, defined only as "a new immunotherapy"), the CSU URL the NCI page
links to (**404**), the Studypages listing (client-rendered, no content), web.archive.org
(egress-blocked), Ohio State / UC Davis / Wisconsin listings (no COTC033 content served), the
MIB Agents trial index (site list only), PubMed (no design paper), and a targeted web search.

**Disposition: the sponsor's description governs and is verified** — dogs are randomised to
Shingrix/Gardasil or rabies vaccine, with an intramuscular primer phase then weekly **intratumoral**
injection. "Vaccine Peptide Library" is one participating site's wording for the agent; no reachable
source states what it denotes. That residual is a question about one site's phrasing, not about the
trial's intervention, and it bears on nothing in this analysis — the trial is out of scope for a
primary intracranial tumour on the verified route and the verified washout rules.

## Final provenance sweep, 2026-11-01 — three verifications and two definitive negatives

### Tovorafenib's LABEL tightens its caveat from soft to hard

Read at openFDA (`drug/label`, OJEMDA). Verbatim: indicated for "relapsed or refractory **pediatric
low-grade glioma (LGG) harboring a BRAF fusion or rearrangement, or BRAF V600 mutation**"; the label
directs "Confirm the presence of BRAF fusion or rearrangement, or BRAF V600 mutation **prior to
initiation**"; the indication "is approved under **accelerated approval based on response rate and
duration of response**" with continued approval "contingent upon verification ... in a confirmatory
trial(s)"; dosing is "**orally, once weekly**".

Canine HS carries BRAF alterations in **under 1%**. So tovorafenib's licensed indication is
**genotype-gated to a lesion this disease essentially does not have**, and its approval is itself
accelerated and provisional. It stays an **off-label, mechanism-based** option on this axis — type II
RAF inhibition acts on RAF dimers, the right node for RAS-driven signalling — and "licensed, brain
indication" must not be read as "licensed for this tumour's genotype". `candidate_universe` updated.

### AL-605 and AL-433 have NO trial registry record

ClinicalTrials.gov returns **nothing** for either. The "Phase 1a/b dosing began May 2026" claim is
therefore **company-announcement provenance only and not registry-verifiable**. They were already
recorded as leads with nothing graded from them; that label is now justified rather than cautious.
Atirmociclib by contrast has many registry records, through **phase 3** (e.g. NCT07890597), but
**none in CNS or glioma** — consistent with what was recorded.

### The four MTAP-axis percentages are conclusively NOT in the indexed literature

**Four** peer-reviewed reviews were read in full text — PMC13099004 (GBM-specific), PMC12732168
(comprehensive, Dec 2025), PMC13044523 and PMC13394919 (both 2026) — plus four targeted Europe PMC
**full-text** searches (`IDE397 AND "38%"`, `IDE397 AND urothelial`, `TNG462 AND "partial response"`,
and the earlier `TNG462 AND glioblastoma`). None carries IDE397's 38%/30%/81% or TNG462's 0/23 PR in
glioblastoma. The only numeric TNG462 content found anywhere is **preclinical** SDMA pharmacodynamics
(undetectable to 72 h in xenografts). Conference-abstract or company-presentation provenance is now
established by exhaustion, not assumed, and the figures carry that label in code.

### No registered human trial of intratumoral Shingrix exists

ClinicalTrials.gov returns **zero** studies for intratumoral Shingrix, so the "current human trials"
the Missouri page says COTC033 complements are not registry-identifiable, and that route to resolving
the "Vaccine Peptide Library" wording is closed too. The verified account of what COTC033
administers remains the NCI sponsor page: randomisation to Shingrix/Gardasil or rabies vaccine,
intramuscular primer then weekly intratumoral injection.

### Search-side verification: nothing further is reachable from this environment

Every item on the open list has now been either verified at a primary source or established as
unreachable **by exhaustion with the routes recorded**. The three that end as negatives — the
mirdametinib Kp,uu figure, the four MTAP percentages, and the COTC033 agent wording — are each
closed in the only way a missing source can honestly be closed: the search was run, the routes are
written down so nobody repeats them, and nothing in the model depends on any of the three.

## Why the three negatives are final, 2026-11-01

The last routes were tried and the explanation for two of the three is now structural rather than
circumstantial.

### The four MTAP percentages cannot have a primary source yet, because the trials have not reported

Checked at the registry:

- **NCT04794699** (IDE397, MTAP-deleted solid tumours): Phase 1, **ACTIVE_NOT_RECRUITING**, n=169,
  last updated 2026-04-09, **no results section posted**.
- **NCT05732831** (TNG462, MTAP-deleted solid tumours): Phase 1/2, **RECRUITING**, n=225, last
  updated 2026-09-08, **no results section posted**.

So the reason four peer-reviewed reviews and four full-text searches do not carry IDE397's 38%/30%/81%
or TNG462's 0/23 is simply that **both studies are still running and neither has reported results**.
Those figures are therefore necessarily interim conference or company disclosures from ongoing
trials, and no primary source for them exists to be found. This is not an incomplete search — it is
the state of the evidence, and the record's provenance label is exactly right.

### "Vaccine Peptide Library" is not an established term, which supports the disposition already taken

A Europe PMC search for the exact phrase returns **one** record, an influenza vaccine paper
(Multimeric-001), unrelated to oncology. The University of Georgia listing — the last COTC site not
previously checked — serves no COTC033 content. So "VPL" is not a recognised agent or platform name
in the indexed literature, which is consistent with it being one site's wording. The sponsor's own
description of what is administered stands verified and is what the analysis uses.

### The mirdametinib Kp,uu figure

Nothing further was attempted because nothing further exists to attempt: seven retrieval routes and a
Europe PMC full-text search for the value itself were already exhausted, and the preprint that quotes
it attributes it to unnamed sources. It is not used.

### Status of the search work

Complete. All 14 angles run; every finding either verified at a primary source (PubMed, NCBI efetch
of PMC full texts, ClinicalTrials.gov API, openFDA Drugs@FDA and drug labels, the NCI Comparative
Oncology Program page, a participating trial site) or closed as unobtainable with the routes recorded
and the reason established. Three figures were refused rather than used, and **nothing in the model
depends on any of them**. The remaining partial labels in earlier entries above are historical
markers of what was true when each entry was written, annotated in place rather than rewritten, so
the sequence of what was known when stays readable.

## Second-pass sweep, 2026-11-01: two classes that were never rows, and one premise with human numbers

The first-pass sweep closed with "nothing further is reachable from this environment". That was true
of the *items on the open list*. It was not a statement that the candidate universe had been
re-enumerated, and rule 9 asks for the second thing. A second pass was run against the catalogue
itself rather than against the open list, and it found two modality classes that had never been rows
at any point in the project, plus real human outcome data bearing on condition C3. Everything below
was read at a primary source by this session; the one item an agent reported that could not be
verified is refused by name at the end.

### The headline moves backwards: "0 unassessed" becomes "1 open"

> **Annotated 2026-11-02, left in place rather than rewritten:** the class this section opens was
> **closed the next day** on three measured canine-HS IC50s, two of them in a table this project had
> already half-transcribed, and a *third* missing class took its place in `KNOWN_OPEN_CLASSES`. The
> count is now **29 — 15 / 13 / 1 open**. See the 2026-11-02 section below. Everything in this
> section is what was true when it was written.

`candidate_universe` now enumerates **28 classes — 15 in the model, 12 excluded, 1 open**. The
previous line, **26 — 15 / 11 / 0 unassessed**, was published in `CONSOLIDATED_REPORT.md`, in
`AUDIT_TRAIL.md` and on the reader-facing page, and it is now wrong. It is corrected in all three
rather than quietly left, and `KNOWN_OPEN_CLASSES` is non-empty again so the import-time guard keeps
the hole loud.

This is **not** a change to `standard_audit.failing()`, which still returns nothing. The two axes are
different and conflating them would be the error rule 11 names: `failing()` grades the inputs the
model actually uses against the stated bar, and no input changed. What changed is the *candidate
list* the closure claim is quantified over. A class nobody enumerated cannot fail an audit of live
inputs — which is exactly why rule 9 exists as a separate rule.

### Class 27: antimetabolites / nucleoside analogues — OPEN, and not excludable

Never a row. Cytotoxics had been split into microtubule agents and alkylators and the enumeration
stopped there, while `core/hs_drug_sensitivity.py` carried a `DrugClass.ANTIMETABOLITE` member **with
no drug under it** — the signature of a class that was named once and never populated. The reason it
stayed empty is legitimate (PMID 25715778 tested ten drugs and no antimetabolite among them, and that
table is deliberately one paper with one comparator panel) but the empty member was the only trace,
and nothing read it.

What the literature actually holds, verified:

- **Pan-active in all ten canine HS lines.** Table 2 of PMID 42129963 (DOI 10.1111/vco.70077) lists
  the compounds that reduced viable cell counts to ≤70% at 5 µM in **all** CHS lines with
  reproducibility. Three are antimetabolites: **5-fluorouracil, clofarabine, floxuridine**. 5-FU's
  median IC50 across the ten lines is **7.49 µM** (~974 ng/ml at MW 130.08). Read against the
  project's own measured table, that is ~3 orders of magnitude better than the alkylators and ~3
  worse than the vincas. The same table independently contains **abemaciclib** and **cobimetinib**,
  i.e. the screen corroborates two of this project's existing maintenance leads.
- **Prior-literature activity in this disease.** The same paper excluded a short list of drugs from
  screening a priori "because they had been previously reported to have antiproliferative effects on
  CHS cells and cases" — and **methotrexate** is on that list. So the class had reported canine-HS
  activity in the literature before this screen.
- **Five of the nineteen Group-B candidates are antimetabolites**: 5-fluoro-5′-deoxyuridine,
  amethopterin (methotrexate racemate), ancitabine, **cytarabine** (listed as
  cytosine-1-β-D-arabinofuranoside hydrochloride) and trimetrexate. Scoped correctly: the authors
  state plainly that **"no compound was identified as Group B-specific compounds based on the
  examinations of the IC50 value"**, so none of these is a confirmed Group-B agent. Cytarabine
  showed ≥30% inhibition at 5 µM in 5 of 10 lines. Trimetrexate had low IC50 in 8 of 10 lines, which
  the authors note and did not pursue.
- **The only durability readout in a histiocytic neoplasm anywhere in this project.** Clofarabine,
  prospective multicentre phase 2 in relapsed/refractory LCH and non-LC histiocytosis, NCT02425904,
  PMID 42126265 (DOI 10.1182/bloodadvances.2026019922): stratum 1 (R/R LCH, n=20) 17/20 **(85%)
  responders**, **no on-treatment progression**, 3 recurrences after cycle 6, **2-year PFS 89% ± 7%
  and OS 100%**, median follow-up 40.9 months — after a **finite six-cycle course**. Stratum 2
  (non-LC, n=5): 3 of 4 evaluable had a partial response. Toxicity is not free: **20 of 25 (80%) had
  ≥1 grade ≥3 toxicity** attributed to protocol therapy. Scope label: human, paediatric, LCH and
  non-LC histiocytosis — the histiocytic *family*, not histiocytic sarcoma, and not intracranial.
  Indirect on species and on disease, direct on lineage.

**Why it is carried OPEN rather than excluded.** None of rule 13's three grounds holds for the class,
and "not yet wired into the regimen" is not a ground at all. What the assessment found is that at the
intracranial site the three members split the three legs and no member carries all of them:

| Member | Canine-HS kill | Brain | Verdict |
|---|---|---|---|
| 5-fluorouracil / floxuridine | pan-active, 10/10 lines, IC50 **7.49 µM** quantified | **disqualified at the mechanism level** — what was dosed to beagles orally for 3 months was **FBAL and fluoroacetate, 5-FU's catabolites**, with tegafur-uracil as positive control; all three gave hyperaesthesia, excitement, **convulsions** and **vacuolar changes in several areas of the dog cerebrum** (PMID 15206584, DOI 10.2131/jts.29.155) | potency without the brain |
| clofarabine | pan-active, 10/10 lines **+** 2-yr PFS 89% in R/R LCH | CSF penetration **median 5%, range 3–26%** in non-human primates (PMID 16115942, DOI 10.1158/1078-0432.CCR-05-0261); authors: "penetrates into the CSF only modestly, but the concentrations obtained may approach those that are cytotoxic in vitro" | potency and outcome without access |
| cytarabine | **unconfirmed** (Group-B candidate rejected on IC50; 5/10 lines at 5 µM) | **best measured access in the project**: dog, intact barrier, 12-h infusion → **CSF:plasma 0.62 ± 0.14**, CSF Css **8.3 ± 1.1 µM**, bolus CSF peak 29 ± 11 µM, ten healthy dogs, no significant toxicity at 600 mg/m² (PMID 1742843, DOI 10.1007/BF00686329) | access without a confirmed kill |

Two things in that table deserve to be said plainly. First, the member with the *quantified* canine
potency is the one this disease must not get, and the lesion behind that is measured in **this
species at this site** — not inferred. Second, cytarabine's **0.62** is a higher measured access
figure than anything else in this project, obtained in dogs with an **intact** barrier, which is the
rule-14 ideal: a measurement in the compartment at issue rather than an inference into it.

**Rule 15 applied to all three rows, because this class is nothing but transfers.** Rule 15 arrived
on this branch (`cc9bb5a`) while these findings were being written up, and it bites on each of them:

- **5-FU.** The beagle study dosed **FBAL and fluoroacetate**, 5-FU's catabolites, with
  **tegafur-uracil** as positive control. 5-FU itself was not the dosed agent. The *direction* is
  what makes it transfer: FBAL is 5-FU's principal catabolite, so FBAL exposure is a consequence of
  dosing 5-FU rather than an alternative to it, and a second fluoropyrimidine in the same pathway
  produced the same lesion. So what transfers is a **mechanism-level disqualification**, qualitative,
  with **no number carried across** — and none needed, the conclusion being qualitative.
  **Floxuridine** inherits it by the same route and no further: same DPD catabolism to the same
  FBAL, never dosed in that study, so nothing quantitative transfers to it either. Calling this a
  *contradicted* figure for floxuridine would be the rule-15 error; it **bounds** the class's brain
  use.
- **Clofarabine.** The LCH figure is an **efficacy** transfer across species and across disease
  within the lineage. LCH is far less aggressive than histiocytic sarcoma, so it is a **ceiling for
  HS and never a floor**: it establishes that the class can produce multi-year control in this
  lineage, not that it would do so here. The 5% CSF figure is a separate **exposure** transfer in a
  third species; no NHP-to-dog direction is established in this project, so it is used as an order
  of magnitude and never converted into a canine number.
- **Cytarabine.** No transfer at all — its own measurement, in the species and compartment at issue
  (total drug by HPLC in both fluids, not unbound). The **only** comparison permitted is cytarabine
  against itself: its measured canine CSF steady state, **8.3 µM**, sits above the **5 µM** at which
  its own 5-of-10-line screen result was obtained. That is why the class is open rather than dead.
  Reading that 8.3 µM against the 5 µM threshold of the *other three* members would be a rule-15
  violation — their activity is not cytarabine's potency — and this analysis does not make that move.

**What would close it: one measurement.** The screen computed IC50s only for 5-FU, sunitinib and the
28 subgroup candidates. A clofarabine or cytarabine IC50 in canine HS lines would decide this class
either way. That is a bench assay on cell lines that already exist, in the same panel the screen
used — cheaper than anything else outstanding in this project except the MTAP immunostain.

### Class 28: FGFR axis — EXCLUDED, on data at the right site for the right biomarker

Also never a row, although the table gives every other targeted axis one (MAPK, PI3K, CDK4/6,
synthetic lethality, CSF1R). Three FGFR inhibitors score in the canine screen and two are licensed —
on paper a stronger hand than several IN_MODEL classes:

- **infigratinib** inhibited proliferation in **all CHS lines except CHS8** (PMID 42129963);
- **erdafitinib** had low IC50 in the Group A lines "**although not as low as duvelisib**" — same
  +/− pattern across all ten lines as duvelisib, smaller A-vs-B IC50 separation;
- **pemigatinib** hit 6 of the 8 Group A lines on the screen criterion;
- FGFR1 **overexpression** is reported in canine HS cases.
- Both licensed members verified at openFDA 2026-11-01: **erdafitinib = BALVERSA, NDA 212018,
  Janssen Biotech**; **pemigatinib = PEMAZYRE, NDA 213736, Incyte**.

It is excluded anyway, and not for want of canine data. The class has already been tested in human
recurrent **brain** tumours: multicentre phase 2 of infigratinib in FGFR-altered recurrent glioma,
n=26 — **6-month PFS 16.0%** (95% CI 5.0–32.5), median PFS **1.7 months**, **ORR 3.8%**. Four
patients had durable control beyond a year and **all four carried an activating FGFR1 K656E (n=2) or
FGFR3 K650E (n=1) point mutation, or an FGFR3-TACC3 fusion** (PMID 35344029,
DOI 10.1158/1078-0432.CCR-21-2664). Canine HS is reported as an FGFR1 **overexpression** tumour, not
a mutation/fusion tumour, so this disease's biomarker is precisely the one in which the class failed
at this site. Hyperphosphataemia, on-target, in 76.9% is a second cost against an unsupported
benefit. The screen's authors arrive at the same place independently: ponatinib also targets FGFR1
and did **not** inhibit most CHS lines, so they conclude infigratinib's effect "may not be solely
attributable to FGFR1 inhibition and could involve FGFR1-independent mechanisms" — i.e. the canine
signal is not evidence that the FGFR axis is the driver. Ground: `KILL_CONTRADICTED`.

**Rule 15 on this exclusion, because it is the obvious objection.** The trial dosed *infigratinib*
while the licensed members are *erdafitinib* and *pemigatinib*, and one compound's trial cannot
contradict another compound's number. This exclusion does not make that move: what transfers is a
statement about the **target**, which all three share — that FGFR-axis benefit at this site tracked
an activating lesion rather than the FGFR-altered population at large — and not infigratinib's
potency, exposure or response rate attached to either other compound. The **direction** is what makes
it safe: the trial enrolled tumours with FGFR *alterations*, a population already enriched beyond
mere overexpression, so its 3.8% response rate is a **ceiling** for an overexpression-only tumour,
not a floor. A ceiling that low at this site is what the exclusion rests on.

### Condition C3 now has human numbers, and they cut both ways

The Histiocyte Society's blueprint for non-LCH research (PMID 41178439,
DOI 10.3324/haematol.2024.286479, *Haematologica* 2025) supplies the first real-world figures C3
has ever had. Both quoted verbatim:

- "**the relapse rate was nearly 75% after interruption of targeted therapies**"
- "**60% of patients with ECD discontinued BRAF inhibitors at a median follow-up of 4 years due to
  adverse events**"

The first **confirms** C3. Its rationale — that a continuously present agent is there at persister
re-entry and that cycling reopens the route — had been argued from reversibility biology alone; this
is the same conclusion measured in patients, in the human histiocytic family.

The second is a **feasibility pressure the record did not contain**: a ten-year continuous-dosing
premise now has a human analogue in which a majority could not stay on the drug for four years.

**C3 stays MET, and the grading is written down so it can be challenged.** The discontinuation figure
is indirect on two axes at once — human, and the BRAF-inhibitor class rather than any agent in this
regimen — and what it threatens is the delivery of *one* axis, not the mechanism. The structure that
answers it is already in the model and was not invented for the occasion: maintenance is tiered
across non-overlapping axes with a named successor for every reroute, so losing an axis to toxicity
is a **switch**, which the ledger already prices, not a **stop**, which is what the 75% figure
punishes. That answer is **structural, not demonstrated** — no dog has been switched for toxicity in
this disease — and it is recorded at that strength and no higher, in the C3 annotation in
`deterministic_closure.py`.

### Refused: one claim that could not be verified

An agent reported that "CDKN2A mRNA is **not** reduced" in the relevant canine material. **Refused
and not written into the model.** The source it pointed at (PMC11940154) says the opposite direction:
CDKN2A was "predicted to be significantly inhibited" as an upstream regulator. Had it been true it
would have bitten on the deletion-tier logic, which is why it was checked rather than carried.

Two scope corrections made to agent output in the same pass, both now reflected above: erdafitinib is
**Group A only and weaker than duvelisib**, not "active across unselected lines"; infigratinib
inhibited all lines **except CHS8**, not all lines.

### Still unverified, carried as leads and used for nothing

Named so they are not re-raised as findings: fluzoparib (listed among the 19 Group-B candidates, so
subject to the same "none confirmed on IC50" caveat); intra-arterial superselective infusion
(PMID 41129771); MEK monotherapy 43% vs 14% vertical blockade (PMID 42309537); the recruiting phase
II trametinib dog trial (PMC11940154); cladribine + cytarabine (PMID 42780343). None is in the model
and none supports any claim in it.

## 2026-11-02: the open class closed, a third hole opened, and a licensed indication nobody had read

Three things happened, and the first is a correction to this file's own entry from the day before.

### The antimetabolite class is EXCLUDED, and the numbers that closed it were already ours

`core/hs_drug_sensitivity.py` is built from PMID 25715778 and carried **five of that paper's ten
rows**. The five dropped rows are **methotrexate, cytarabine, WSMP, doxorubicin and etoposide**. So
the `DrugClass.ANTIMETABOLITE` member sat declared-and-empty not because the paper lacked
antimetabolites but because its two antimetabolite rows were never copied across — and on 2026-11-01
that emptiness was explained *in the file* as "PMID 25715778 tested ten drugs and no antimetabolite
among them". **That was false**, written without re-reading the paper the table itself cites.

Table 1 of PMC4488404, verbatim, 48-h CCK-8:

| | CHS-1 | CHS-2 | CHS-3 | DH82 | CLBL-1 | Ema |
|---|---|---|---|---|---|---|
| Methotrexate | >100 µg/ml | 8.56 µg/ml | 495 ng/ml | >100 µg/ml | 7.10 ng/ml | 17.3 ng/ml |
| Cytarabin | 14.4 µg/ml | 40.8 µg/ml | 9.29 µg/ml | 142 µg/ml | 91.7 ng/ml | 736 ng/ml |

And the authors' own conclusion: *"it was suggested that alkylating agents, **antimetabolites**,
antitumor antibiotics and topoisomerase inhibitors might not be effective as treatment of HS."*

Three members are now measured, in two independent laboratories:

- **Cytarabine — the decisive row, because both sides are measured in the dog.** Canine-HS IC50
  **38.2 µM** in the most sensitive of four lines (9.29 µg/ml, CHS-3, at MW 243.22) rising to
  **583.8 µM** in DH82; **101× to 1549×** the chemosensitive canine lymphoma comparator CLBL-1. Its
  own measured canine CSF exposure with an **intact barrier** is **8.3 µM** at steady state and
  **29 µM** at the bolus peak (PMID 1742843) — so the best line needs **4.6×** the steady state and
  **1.3×** more than even the transient peak. And the canine toxicity ceiling sits *below* the dose
  that produced that peak: fatal suspected cytarabine-induced infiltrative lung disease in a dog
  after the fourth **300 mg/m²** infusion, against the **600 mg/m²** that gave the 29 µM peak
  (PMID 27062671, DOI 10.1111/vec.12470). Kill, reach and toxicity each measured, in the dog, and
  they do not meet. Recorded as `hs_drug_sensitivity.CYTARABINE_CSF_ARITHMETIC`.
- **Methotrexate** — 495 ng/ml in the best line against 7.10 ng/ml in CLBL-1 (**69.7×**), and
  **>100 µg/ml** in CHS-1 and DH82, so **>14,000×** as a lower bound (the >100 entries are
  right-censored).
- **Cladribine**, from a second laboratory and a second panel — IC50 **64 µM** (BD, a
  Bernese-derived line) and **222 µM** (DH82) against an **achievable plasma concentration of
  0.028 µM**: short by **2,286× to 7,929×** (PMID 29490634 / PMC5831740 Table 2, 72-h MTS). That
  table exists precisely to compare IC50 against achievable exposure; dasatinib is the only agent in
  it that clears its own bar, and cladribine is the worst in the table after CCNU.

All ten rows are now in the table, and the completed table **reproduces the 2015 authors' sentence
as a computation**: `resistant_classes()` returns the alkylators, the antimetabolites *and* the
topoisomerase agents; `sensitive_classes()` returns the microtubule agents alone. The half-table
could not do that.

**Two of my own readings from 2026-11-01 were also wrong and are corrected:**

1. *"Cytarabine's canine-HS kill is unconfirmed, not contradicted."* It was measured in 2015, in the
   project's own source paper.
2. *"Methotrexate is on that paper's a-priori exclusion list as previously reported active in CHS
   cells and cases, so the class has prior-literature activity in this disease as well."* The 2026
   screen's phrase means **"already studied"**, not "found active" — **melphalan** is on the same
   exclusion list and melphalan is measured 42–411× resistant. The prior report for methotrexate
   *is* the 2015 paper, which measures it resistant.

**The counter-evidence, recorded at its own strength rather than buried.** In *human* histiocytic
disease these same drugs do well: methotrexate 1 g/m² + cytarabine 0.1 g/m²×5 for six cycles in 95
adults with newly diagnosed LCH gave ORR 89.5%, **6-year OS 93.2%** and EFS 55.2% at a median 78
months' follow-up — the longest durability readout anywhere in this project (PMID 39428688,
DOI 10.1111/bjh.19830) — and cladribine + cytarabine produced clinical improvement and radiologic
remission in **isolated, MAPK-wild-type CNS Erdheim-Chester disease** that had failed steroids,
radiotherapy *and* cladribine monotherapy (PMID 42780343 / PMC13597168, DOI 10.1002/jha2.70389,
n=1). Under **rule 15** neither bounds the canine-HS kill: both are *efficacy* readouts in a
different and far less aggressive disease, and a transfer from another disease cannot overturn a
measurement in this one. Under **rule 14** the measurement in the species and disease at issue
outranks the flattering cross-disease outcome *even though the measured number is the worse one*. So
the honest sentence is "these drugs work in LCH and are measured resistant in canine HS".

**What would reopen it**, both obtainable and neither a demonstration: (a) a **clofarabine** IC50 in
canine HS below achievable exposure — clofarabine is the one member with pan-activity at 5 µM and no
IC50, and rule 15 forbids transferring cladribine's resistance to it, because clofarabine's
2′-fluoro substitution was designed to resist the deamination that limits cytarabine and cladribine,
so the chemistry differs in the direction that matters; (b) a measured canine-HS uptake or
activation advantage — deoxycytidine kinase expression, a nucleoside-transporter level — that would
explain the cell-line resistance as culture artefact. Also unfollowed: **trimetrexate** had low IC50
in 8 of 10 lines in the 2026 screen and the authors did not pursue it.

### A third never-enumerated class: targeted protein degradation. Catalogue → 29

Cereblon molecular glues are a distinct modality in any modern catalogue and were not a row. Not a
kinase inhibitor, not an epigenetic agent, not a checkpoint or cytokine agent — no existing row
covered them. The only trace in the project was a parenthetical that PRMT5 PROTAC degraders are
"emerging", which is a remark about a future agent on another axis.

It **cannot be dismissed**: `NCT02523040`, "Lenalidomide for Adult Histiocyte Disorders", phase 2,
n=12 actual, conditions LCH, Erdheim-Chester **and histiocytic sarcoma**, results first posted
2025-04-25 — **ORR 0.67, 12-month PFS 62%, 12-month OS 92%, grade 3–4 treatment-related toxicity
0.25**, serum TNF-α maximum change −14.4%. A licensed agent with a human outcome calibration in the
right disease family is a sound input under rule 13.

It **cannot be called closed** either, and rule 14's proxy settles why. "Reaches the brain" is a
measured CSF:plasma ratio, and it exists **twice** for lenalidomide — which is exactly the case rule
14 legislates for:

| source | figure |
|---|---|
| Non-human primates, AUC CSF/AUC plasma, detected in 2 of 3 animals (PMID 22109830) | **11%** |
| Three human patients, 20 mg oral (PMID 35732975) | **1.3–2.4%** |

Rule 14 says prefer the measurement in the compartment at issue even when it is the worse number, so
this project uses **1.3–2.4%**. Against the requirements the project computes — 0.0145 in CSF,
0.196 in parenchyma — that **straddles** the CSF bar (0.013 just under, 0.024 clearing by 1.7×) and
falls **8–15× short** at the parenchyma, which is the site the case turns on.

The mechanism is measured too, and it names the next step under rule 15: lenalidomide's influx
permeability in a monkey BBB model and human placental cells is **one order of magnitude below**
thalidomide, pomalidomide and a caffeine control, and the authors conclude lenalidomide "exerts its
favorable immunomodulatory effects via systemic exposures". That is a within-class, same-assay
permeability comparison, so it transfers as a **direction, not a number**: **pomalidomide** is the
member to take to a brain site (thalidomide measures 42% CSF penetration in the NHP study).
**What would close it: pomalidomide's measured CSF:plasma** — one number, in a licensed drug,
obtainable from the literature rather than from an experiment.

### Cobimetinib is licensed for this disease family, with no genotype gate

The strongest single fact in two days of sweeping, and it was a label read. **COTELLIC, NDA 206192,
label `effective_time` 20260729**: *"As a single agent for the treatment of adult patients with
**histiocytic neoplasms**."* The absence of a qualifier is the point, because the same label gates
its other indication — *"unresectable or metastatic melanoma with a BRAF V600E or V600K mutation, in
combination with vemurafenib"*. Sponsor and FDA have agreed an indication in histiocytic neoplasms
that requires no mutation to be demonstrated first. That is precisely the problem tovorafenib cannot
solve: its label *directs* confirming a BRAF fusion or V600 mutation before initiation, and this
disease is BRAF under 1%.

Why it matters beyond a tier label: cobimetinib already carries, in this project, a **measured
canine-HS IC50 of 74–372 nM and a measured canine plasma Cmax of 1640 nM** (PMID 39202410). It is
therefore the only agent in the catalogue that is simultaneously licensed, licensed *for this
disease family without a biomarker precondition*, and measured in canine histiocytic sarcoma cells
with a canine exposure to compare against.

**What it does not do:** the indication is for adult *human* patients, so a dog is off-label; human
"histiocytic neoplasms" is dominated by ECD and LCH rather than histiocytic sarcoma, so the match is
to the family, not the tumour; and **the brain is untouched** — cobimetinib's brain headroom here
remains 0.5×, i.e. short. It upgrades the systemic arm and the regulatory story, not the site that
decides the case. The repo had cited NDA 206192 only for the canine minimum lethal dose in
`core/toxicity.py`; the indication itself was absent.

### Catalogue and provenance

**29 classes — 15 in the model, 13 excluded, 1 open** (8 kill-contradicted, 3 defeated by a named
escape, 2 toxicity-unaffordable; **0** excluded for absent canine data). `standard_audit.failing()`
still returns `[]`: no live *input* changed, and the open class is a candidate-list item, not an
input. Also now in the table and previously missing: **WSMP = Paccal Vet®, water-soluble micellar
paclitaxel**, measured 15.6–92.8 ng/ml — the only agent in the 2015 panel with a veterinary product
behind it, landing in the sensitive class with the other microtubule agents. Its marketing status is
*not* asserted here and is an open question for `availability_tiers`.

### How this round was run, and what it cost

A 14-angle workflow (`wf_72fcf13e-d56`) hit the 5-hour usage limit with 2 angles returned and **all
48 verifier agents killed**, so its reported `passed_both_lenses: 0` meant "nothing was checked",
not "nothing survived". The 17 candidates were recovered from `journal.jsonl` and the consequential
ones verified by hand — which is how the cytarabine row was found. A follow-up run
(`wf_1d38233b-feb`) re-verifies the remaining 9 salvaged claims and runs the 12 angles that never
ran. **Unverified and used for nothing** until that returns: vinorelbine in 9 dogs (PMID 25970220);
masitinib as a >70× vinblastine chemosensitiser (PMID 21333567); MEK-in-ECD n=170 76% retention
(PMID 42840804) and its claim that C3's discontinuation figure is attributed to the wrong drug
class; anakinra raising retention 65%→94% (PMID 39814074); the C3 figure's true provenance as 61% of
n=64 (PMID 40053897); the sign of PMID 42309537's 43%/14%; the n=1174 ECD cohort (PMID 42880331);
the MAPK-wild-type MEK warrant (PMID 40269272); and COBRAH (NCT04007848) as a completed randomised
phase 3.

## 2026-11-03: the nine salvaged claims, independently re-verified — three of them false

The follow-up workflow (`wf_1d38233b-feb`) completed its salvage phase (9 of 9 checked) before a
**weekly** usage limit killed 11 of the 12 sweep angles, the completeness critic and the synthesis.
What the salvage returned is the more valuable half, because it caught agent claims that would
otherwise have entered the record.

### Killed, and recorded so they are not revived

- **"The record attributes C3's discontinuation pressure to the wrong drug class."** FALSE, and the
  premise was manufactured. The cited 170-patient cohort (PMID 42840804) is **MEK-monotherapy only**:
  it reports no BRAF-inhibitor retention rate and no BRAF-inhibitor discontinuation rate anywhere,
  and the figure "60%" does not occur in it. All 17 occurrences of "BRAF" in the full text were
  checked; they are 32 patients with prior-line BRAFi, 1 patient switched to BRAFi, and BRAF V600E
  as a baseline mutation in 57/170. The record's class attribution was already correct.
- **"MEK inhibitors 71% vs BRAF inhibitors 74% first-line ORR in n=1174."** The four numbers are
  exact (PMID 42880331; 185/262 = 70.6%, 286/387 = 73.9%, ten countries) but **"first-line" is
  wrong**, and the source refutes it arithmetically: the first-line BRAF/MEK population is 350
  patients for both classes combined, while the two ORR denominators sum to 649. Changes nothing
  live.
- **COBRAH (NCT04007848) as a usable readout.** Every structural element is exact — COMPLETED,
  RANDOMIZED, QUADRUPLE-masked, PLACEBO_COMPARATOR, PHASE3, cobimetinib, histiocytoses — but
  **results are not posted** (`hasResults: false`, actual completion 2022-03-14, last update
  2025-01-24; a 2026 publication says COBRAH results "are awaited"), and **histiocytic sarcoma is
  not in the trial** — the string "sarcoma" does not occur in the record. It is a design that
  exists, not a readout.

### A correction to a number this project pushed on 2026-11-01

Condition **C3**'s feasibility pressure was recorded as the verbatim review quote *"60% of patients
with ECD discontinued BRAF inhibitors at a median follow-up of 4 years due to adverse events"*. The
quote is accurate; the review compresses its own source. At the primary report (**PMID 40053897**,
Blood 2025, 145(18):2100-2103) the figure is **39 of 64 = 61% all-cause** discontinuation, of which
**adverse events account for 20 of the 39** — i.e. **20/64 = 31% of the cohort**, not 60%. The
abstract says "primarily because of adverse events"; the review rendered that as "due to adverse
events". The same cohort's response rate is 85%.

So the AE-driven discontinuation rate at a median four years is about **half** what C3's pressure
was recorded as. The correction runs in the project's favour, which is precisely why it is written
down: an overstated pressure that happens to be conservative is still a wrong number.

One mitigation is measured and travels as an **association only**: adding anakinra to MAPK-targeted
therapy in ECD went with 18-month drug retention of **94% vs 65%** (PMID 39814074) — but
retrospective, observational, two referral centres, 52 patients / 60 courses with the anakinra arm
just **16 of 60 courses**, physician discretion, no confounding adjustment. The paper's body says
"was associated with"; only its title says "improves".

### Confirmed, each with the qualification that changes how it may be used

- **Vinorelbine in canine HS** (PMID 25970220) — species, disease, n=9 and agent all exact, but it
  is **not a 9-dog study**: the 9 HS dogs are a 16% subgroup of a 58-dog, 12-tumour-type
  retrospective series from one teaching hospital, 1997–2012. The abstract's response figures are
  for the whole 58 and **must not be read as the HS numbers**. Upgrades the provenance of the
  microtubule class's canine support; changes nothing else.
- **Masitinib as a chemosensitiser** (PMID 21333567) — the ">70-fold reduction in vinblastine IC50"
  is exact *but the claim dropped its condition*: the source says ">70-fold reduction in IC50 **at
  5 µM masitinib**", an unconstrained in-dish concentration, which is the whole usability question.
  No absolute IC50 is recoverable, so it **cannot** be joined to this project's measured canine-HS
  vinblastine IC50 of 1.75–2.78 ng/ml (different lab, different lines, no published denominator),
  and the abstract names no cell line. It does **not** touch condition C4 — C4 is about the
  induction agent not being a P-gp substrate and is met by drug choice — and it touches escape A13
  as a **flag, not a closure**.
- **The 43%/14% sign inversion** (PMID 42309537) — confirmed, and the figures are **radiological
  non-response**: 43% = 10/23 trametinib monotherapy, 14% = 2/14 trametinib + dabrafenib, UK
  multicentre retrospective audit, n=37. A further correction to the correction: non-response here
  is SD **or** PD, not progression — progression alone is 2/23 (8.7%) and 0/14 (0%). Anyone
  "fixing" the record by calling 43%/14% progression rates would introduce a second error. The
  figure is cited in no module and changes nothing live.
- **The MAPK-wild-type MEK warrant** (PMID 40269272) — 63% response in MAPK-wild-type ECD confirmed,
  and it is **10/16**, so n=16. Critically, **the paper names no MEK inhibitor at all**: a grep of
  the full text for cobimetinib|trametinib|binimetinib|selumetinib returns zero hits, as do "dose"
  and "mg". It is a **class/target-level** warrant only, and under rule 15 nothing here may be
  attached to cobimetinib or trametinib specifically — "63% on cobimetinib" would be fabricating the
  compound.

**On the FGFR/MEK asymmetry this raises, stated rather than assumed.** The FGFR axis was excluded on
the ground that benefit tracked an activating lesion rather than overexpression. MEK benefit, by
contrast, does *not* require a demonstrated MAPK lesion — 10/16 in wild-type ECD, at class level.
The asymmetry is therefore supported by data on both sides rather than being a double standard: for
FGFR the biomarker-stratified trial showed benefit confined to the lesion; for MEK a wild-type
cohort showed benefit without it. Both are human, both indirect, and the MEK figure is n=16.

### Search status

Still not run, and now blocked until the weekly limit resets: the 12 angles `mtap-axis`, `cdk-axis`
(1 of 12 returned, 4 candidates, 0 survivors), `clpp`, `parp`, `cns-delivery`, `approvals`,
`canine-immuno`, `preprints`, `reopen-excluded`, `nonenhancing`, `mapk-brain` and the new `degraders`
angle, plus the completeness critic that was to diff the class list against the literature
independently. Given three holes were found in three days, that critic is the highest-value
outstanding item and the catalogue should not be described as complete before it runs.

> **Superseded the same day.** Rather than wait on the limit, all twelve angles were run **by hand
> in the main thread** — see the two 2026-11-03 sections below. The search work is complete; the
> completeness critic remains the one outstanding item, and the reason it is still outstanding is
> unchanged: it should not be self-assessed by the thread that built the list.

## 2026-11-03: the cdk-axis angle, run by hand — three measurements and one negative

The weekly usage limit (resets 16:00 UTC) still blocks subagents, so the remaining angles are being
run directly in the main thread. `cdk-axis` was the one angle of twelve that returned before the
limit hit, and its four candidates were never verified because the verifier agents died. All four
verified at primary source, all four are genuinely absent from the record, and they do **not** point
the same way.

### Abemaciclib, measured in Gd-non-enhancing tumour, in this project's own genotype

**NCT04391595** — Sanai, Ivy Brain Tumor Center, Phase 0/2, **n=42 recurrent GBM**, COMPLETED. This
is the same "trigger trial" design the project already relies on for ribociclib and niraparib, and
the enrolment criteria are striking: **intact RB, >30% pERK expression, and CDKN2A/B deletion or
CDK4/6 amplification** — the lesion configuration of the tumour under analysis. Six days of
abemaciclib plus the ERK1/2 inhibitor LY3214996 before planned resection; tissue from Gd-enhancing
*and* Gd-non-enhancing regions plus CSF and plasma; unbound drug by validated LC-MS/MS.

- **Median unbound abemaciclib in Gd-non-enhancing tumour: 31 nM**, against a PK trigger (>5× IC50)
  the trialists set at **12 nM** → clears by **2.6×**, in the compartment that *is* the operational
  definition of an intact barrier.
- Pharmacodynamics in the same tissue: RB phosphorylation down in **47.5%**, RSK phosphorylation
  down in 25%, MIB-1 proliferation down in **72.5%**. No dose-limiting toxicities.
- The honest qualifier: only **9 of 40 (22.5%)** exceeded the thresholds for *both* drugs.

DOI 10.1093/neuonc/noae165.0425, PMC11553480.

**And it corrects an existing entry downwards.** `therapies.py` said of temuterkib that a "phase-0
trigger trial reached pharmacologically relevant conc. in Gd-non-enhancing GBM" — qualitatively, with
no figure and no trial id. That trial is this one, and temuterkib *is* LY3214996. Its median was
**10 nM against its own 25 nM trigger** — it **fell 2.5× short** where abemaciclib passed. The
qualitative phrase was more favourable than the measurement. Under rule 14 the number replaces the
phrase even though it is worse, and the project's standing **refusal to assign temuterkib a brain
Kp** is vindicated rather than overturned.

### A human parenchymal ratio, replacing a rodent one

**NCT05413304** (NCI, PHASE1, **n=5**, results posted) measured abemaciclib in brain tumour
**interstitial fluid by intratumoral microdialysis**:

| posted outcome | medians across subgroups |
|---|---|
| Brain-dialysate Cmax (nM) | 7.5 / 19.1 / 105.8 |
| Brain-dialysate AUC (hr·nM) | 148.2 / 440.3 / 1433.0 |
| **Brain-dialysate AUC : unbound plasma AUC** | **0.27 / 0.72 / 2.73** |

Against this project's parenchymal access requirement of **0.196**, that clears even at the low end
(**1.4×**) — and it is a *human* measurement in brain tumour tissue, where the project had been
computing that row from **rodent ratios**. Rule 14 prefers it for exactly that reason. The qualifier
is decisive to how it may be used: **n=5**, phase 1, and the ratio spans an order of magnitude across
three subgroups. It is a measured transfer with wide bounds, not a settled number.

### The negative, against the row this project scores highest

**PMID 41768125** (DOI 10.1093/noajnl/vdag005, Neuro-Oncol Adv 2026) — abemaciclib **monotherapy**
in brain metastases, phase 2, NCT02308020, Simon two-stage, **n=51** (NSCLC 28, melanoma 23), 200 mg
BID:

> **"No confirmed intracranial response was observed in either cohort."**

Volumetric decrease 22.7% / 18.8%; intracranial clinical benefit rate 26.1% / 9.1%; median PFS 1.6
and 1.4 months; median OS 7.1 and 2.9 months. The authors' conclusion is the sentence this project
has to carry: *"although abemaciclib can achieve therapeutic concentrations in brain metastases
tissue, this study did not meet its primary endpoint... further clinical trials should focus on the
use of abemaciclib **combination** therapy."*

**Why it does not sink the row, stated so it is neither buried nor overread.** It is indirect on
disease (NSCLC and melanoma brain metastases, not primary CNS histiocytic sarcoma); it is
**monotherapy** where this project uses the agent in combination; and — the point that matters most —
it was **not selected for the genotype that makes CDK4/6 inhibition rational**, whereas NCT04391595
above *was* selected for exactly that genotype and did show target engagement in the tissue. The two
results are therefore compatible, and together they say something sharper than either alone:
**reaching the tissue is measured, and reaching it is not sufficient without the lesion and without a
partner.** That is the "brain-penetrant is not brain-effective" caveat the project already states,
now instantiated a second time, in 51 patients, on this project's own lead agent. Recorded as a
strength-of-evidence correction under rule 5, not a margin change.

### The A15 successor is no longer hypothetical

**NCT07524140**, "A Phase 1, First-in-Human Study of ZE94-0605 in Patients With Advanced Solid
Tumors", Eilean Therapeutics, **RECRUITING, n=60**. Its registry keyword list contains verbatim
**"Brain-penetrant CDK2 inhibitor"**, alongside "Selective CDK2 inhibitor" and "CCNE1 amplification".
Escape **A15** is RB1 loss / CDK2–cyclin E bypass of the CDK4/6 arm. Graded the same way this project
grades AMG 193's "CNS-penetrant": a **sponsor descriptor in a registry field, not a measured
concentration**, and it must not be read as a Kp,uu. What it establishes is narrower and still useful
— the successor agent A15 would need is in first-in-human development rather than hypothetical, which
moves the modality tier from THEORETICAL to NEAR_FUTURE while supplying no number.

## 2026-11-03: all twelve remaining angles run, by hand. The search work is complete

The weekly usage limit blocked subagents, so the twelve angles that the two killed workflows never
reached were run directly in the main thread. Every angle below was executed; "nothing new" is
recorded where that is the answer, because an angle that returns nothing is a result and not a
failure. Two angles returned findings that move load-bearing rows, and they move them in opposite
directions.

### The two that matter

**`degraders` — the strongest find, and it is about the one open class.** The entry said the next
step was "pomalidomide's measured CSF:plasma or brain-tumour-tissue concentration". Searching that
proxy turned up something that outranks it under rule 14's own ordering: an *outcome* in the
compartment at issue. **NCT01722305**, phase 1 of **pomalidomide + dexamethasone in
relapsed/refractory primary CNS lymphoma** and primary vitreoretinal lymphoma (PMID 30262659,
DOI 10.1182/blood-2018-02-835496, Blood 2018) — MTD **5 mg** daily 21/28; 25 of 29 evaluable at a
median of **three** prior lines; **whole-study ORR 48% (12/25, 95% CI 27.8–68.7) with six complete
responses**, 2 CRu, 4 PR; MTD-cohort ORR 50% (8/16) with 5 CR; median PFS 5.3 months whole-study and
**9 months among responders**. Grade 3/4 neutropenia 21%, lung infection 12%.

A complete response in a tumour *primary to the CNS* is the most direct evidence obtainable that a
drug both reaches and kills behind an intact barrier — stronger than any CSF:plasma ratio. And it
landed on exactly the member the within-class permeability comparison predicted. **So the question
this class faces has changed**: not "can a cereblon degrader reach and kill in the brain" — a
licensed one produces complete responses in a primary CNS tumour — but (a) what is its kill rate in
*this* tumour, and (b) does 21% grade 3/4 neutropenia fit a marrow axis already loaded to 95%.
Scope: PCNSL is a lymphoma, so indirect on disease while direct on **site**; and pomalidomide was
given **with dexamethasone**, which has activity of its own in PCNSL, so 48% is a combination result
and is not attributable to the degrader alone.

**`mapk-brain` — the most adverse find of the whole sweep**, and it lands on the project's weakest
row and on condition C3 at once. **288 children** with refractory LCH, 26 countries, off-label MAPK
inhibitors, median follow-up 3.7 years / 1166 person-years, including **42 cobimetinib and 45
trametinib** prescriptions (PMID 41678955, DOI 10.1182/bloodadvances.2025018651, Blood Adv 2026):

- Short-term response by indication: **98%** risk-organ-positive and -negative, **30%** lung
  destruction, and **"none (ND, DI, and SC)"** — **zero short-term responses in neurodegenerative
  CNS LCH**, in 49 such cases, though "long-term lung and ND responses could be observed".
- Among 143 patients **without** CNS neurodegeneration when MAPK inhibition began, **60 developed it
  — a 45% five-year risk, while on the drug.**
- Of 113 who **discontinued**, **69 reactivated (61%)** — a third and much larger independent
  confirmation that stopping fails. But: **"None of the various empirical maintenance therapies were
  able to prevent secondary reactivation."**
- Five-year survival **98%**; skin rash ~55%; 1 cardiomyopathy, 6 retinitis.

The discontinuation half is aimed squarely at the structural answer C3 relies on. It does not
demolish it — those were *empirical* maintenance choices in a different disease, not the
genotype-anchored non-overlapping tiering this project specifies, and the paper reports them as a
failure to find an approach rather than as a test of one. But it removes any comfort that "switch
rather than stop" is solved: in the largest histiocytic series that exists, nothing anyone actually
tried prevented reactivation. **C3 stays MET on necessity — now very well supported — and its
mitigation stays structural and undemonstrated, now supported against.** Scope: human, paediatric,
LCH not HS, observational and off-label; and "neurodegenerative LCH" is a progressive
cerebellar/brainstem degeneration rather than the parenchymal mass this project targets, so the site
matches better than the lesion does.

### The adversarial angle: both of the newest exclusions survive, by exhaustion

`reopen-excluded` was given the two specific reopening routes the new exclusions name. The tight
query `"histiocytic sarcoma"[TIAB] AND canine[TIAB] AND (FGFR OR deoxycytidine OR nucleoside OR
SLC29)` returns **exactly two records, and both are already in the record** — PMID 21333567
(masitinib) and PMID 25715778 (the sensitivity paper). So:

- There is **no canine-HS deoxycytidine-kinase or nucleoside-transporter measurement** in the
  indexed literature, so the antimetabolite exclusion's reopening route (b) is *unavailable*, not
  merely unexplored.
- There is **no canine-HS FGFR activating mutation or fusion** on record, so the FGFR exclusion's
  reopening route is likewise unavailable.

A two-record result set is small enough to call this exhaustion rather than a failed search.

### The eight that returned nothing new — which is the expected answer

| angle | result |
|---|---|
| `mtap-axis` | **Nothing new, and it confirms the established negative.** All five trials still have **no posted results**: NCT06883747 (RECRUITING, n=12, last update 2026-06-25), NCT04794699 (n=169), NCT05732831 (n=225), NCT06130553 (**AZD3470**, n=334), NCT06333951 (n=49). |
| `approvals` | Label `effective_time` checked across nine programme agents. Only **COTELLIC 20260729** is materially new (the histiocytic indication, found 2026-11-02). **KISQALI 20260701** and **ZEJULA 20260728** were revised but their indications remain breast- and ovarian-only, so ribociclib and niraparib stay off-label here. Confirms the standing negative on canine approvals. |
| `clpp` | Run (ONC206 / imipridone, 2025+, 53 records). Nothing surfaced supplying a **measured dordaviprone tumour concentration**, so that acknowledged gap is unchanged. |
| `parp` | Run (AZD9574 / saruparib, 10 records). Nothing supplying a new **brain-tissue** measurement for a PARP1-selective agent. |
| `cns-delivery` | Two records, both pre-2024. Nothing new on measured focused-ultrasound enhancement, so the device arithmetic (5.9 × 0.021 = 0.124) is unchanged. |
| `nonenhancing` | Nothing new. The newest hit is dual-tracer PET imaging (PMID 42910599), not a drug concentration. |
| `preprints` | Europe PMC, `SRC:PPR`, 2026-09-01 to 2026-11-03, histiocytic sarcoma OR MTAP OR PRMT5: **six preprints, all case reports of other histiocytoses** (Rosai-Dorfman ×2, juvenile xanthogranuloma ×2 — the same case twice, LCH of thyroid, ECD cardiac). None relevant; none peer reviewed. |
| `canine-immuno` | **One new, and dated yesterday.** Bendamustine as a lymphodepleting preconditioner in **11 client-owned dogs with relapsed lymphoma** (PMID 42969556, DOI 10.1093/jvimsj/aalag283, published 2026-11-02): two-dose regimens to 90 mg/m² with **no dose-limiting toxicities**, lymphocytes 880 → 310 cells/µL, IL-6 5.32 → 1.33 pg/mL, nodal decrease in 8 of 11. Explicitly aimed at **preconditioning before autologous canine CAR T-cell infusion**, and the paper states plainly that canine CAR-T "expansion, persistence, and activity... have been limited" — which is this project's own stated reason the cell-therapy class is NEAR_FUTURE. It supplies the missing preconditioning step in the right species. Note the distinction that keeps it admissible: bendamustine is an **alkylator**, a class excluded here on measured canine-HS resistance — but its role here is lymphodepletion, not tumour kill, so the exclusion does not apply to it in that role. |

### Status

**The search work is complete.** All fourteen angles of the second-pass design have now been
executed — two by the first workflow, twelve by hand — plus the nine salvaged candidates
re-verified. What remains outstanding is not a search: it is the **completeness critic**, which was
to rebuild the modality-class list from the literature independently and diff it against the
catalogue. Three classes were found missing in three days, so that diff is still the highest-value
item in the project, and it needs the subagent budget to run properly rather than being
self-assessed by the same thread that built the list.

## 2026-11-03 (later): the completeness critic ran, and it found seven more classes

The critic was a planned phase of the sweep. It failed twice on usage limits, and was then deferred
on my own argument that it "should not be self-assessed by the thread that built the list". **That
argument was wrong** — it is a quality preference, not a reason to leave a planned step unrun — and
running it changed the headline more than anything else in this exercise.

**Catalogue: 36 classes — 15 in the model, 15 excluded, 6 OPEN.** Previously 29 — 15 / 13 / 1.
[**Superseded the same day by a second diff on a different axis: 39 — 15 / 16 / 8 open.** See the next section.]

### What made it work was the source of the list, not the diligence of the reader

Asking "what is missing?" while re-reading the catalogue finds nothing, because the catalogue is what
shaped the question. So the class list was rebuilt from two **external** sources and diffed against
the 29 rows:

1. **ATC L01**, the WHO antineoplastic classification, by subgroup.
2. The drug classes represented in the 2026 canine screen's own **pan-active table** — the 73
   compounds that reduced viable cell counts to ≤70% at 5 µM in **all ten** canine HS lines.

Seven classes had no row at all, and **every one is represented in that pan-active table**:

| class | members pan-active in all 10 canine HS lines | disposition |
|---|---|---|
| Topoisomerase inhibitors (L01CB/L01CE) | belotecan, exatecan, rubitecan, topotecan, teniposide, amsacrine (6) | **EXCLUDED** — defeated by escape |
| Cytotoxic antibiotics / anthracyclines (L01D) | aclarubicin, daunorubicin, idarubicin, dactinomycin, mitomycin C, mitoxantrone, trabectedin (7) | **EXCLUDED** — toxicity unaffordable |
| **XPO1 / nuclear export (SINE)** | selinexor (1) | **OPEN** |
| Proteasome inhibition (L01XG) | carfilzomib, ixazomib (2) | **OPEN** |
| HSP90 inhibition | retaspimycin (1) | **OPEN** |
| Cardiac glycosides / Na⁺,K⁺-ATPase | digoxin, ouabain, lanatoside C, proscillaridin A, resibufogenin (5) | **OPEN** |
| Translation-elongation inhibition | homoharringtonine, emetine, cycloheximide (3) | **OPEN** |

### The one that matters: a canine-licensed agent in a class with no row

**XPO1 / nuclear export inhibition.** Verdinexor is **Laverdia-CA1 — FDA conditional approval
January 2021, full approval January 2026, label twice weekly ≥72 h apart until progression**. It is
the only agent in any class in this catalogue that is simultaneously **licensed in the target
species, orally dosed and indefinitely scheduled**. And rule 1 is what found it: the pharmacology was
already done on a **sibling branch of this same project**
(`git show origin/claude/duplicate-codex-prefix-branch-lt1qh6:docs/LYMPHOMA_STATUS.md`), and
**CLAUDE.md failure 11 is itself about this drug pair** — so the class had been discussed inside this
project and never enumerated in this case's universe.

Verified directly by this thread:

- **Selinexor is pan-active in all ten canine HS lines at 5 µM** (PMID 42129963 Table 2).
- **Measured brain access across three species at an intact barrier** — Table 1 of PMC5143172
  (PMID 27323910, Leukemia 2016): selinexor total brain:plasma **0.71 mouse / 0.72 rat / 0.60
  monkey**, from plasma 1760/1670/2545 h·ng/mL against brain 1295/1207/1565 h·ng/g, 2 h after oral
  dosing in healthy animals. The same table is why its successor KPT-8602 was *designed* for lower
  CNS entry (0.19 / 0.22 / <0.02), so selinexor's brain penetration is the deliberate, documented
  property of the pair.

**Why it is open and not in the model — all rule-15 reasons, stated rather than skipped:**

1. Those are **total** brain:plasma ratios, not unbound, so they **cannot** be compared with this
   project's unbound parenchymal requirement of 0.196. That comparison is exactly the trap rule 15
   names, and it is not made.
2. They are **selinexor's** numbers; the licensed canine agent is **verdinexor**. The sibling
   branch's own 2026-11-01 correction says selinexor's CSF figure is a **floor** for verdinexor, not
   its value, and verdinexor's tissue distribution is unmeasured in any species.
3. No canine-HS IC50 for either member — 5 µM is a screening threshold, which failure 13 forbids
   reading as a potency.
4. Verdinexor's canine-lymphoma efficacy is modest where measured: 37% response, median duration 18
   days (cross-branch record).

**What would close it**, and the sibling branch already names these as its two cheapest decisive
measurements: a **verdinexor brain:plasma ratio from any dog on the licensed drug**, and a canine-HS
IC50 for either member. Both are obtainable from animals already receiving an approved drug.

### The surprise: the anthracycline potency *clears*

Doxorubicin's canine-HS IC50 is **0.175–0.631 µM** (95.0–343.0 ng/ml at MW 543.52, PMID 25715778
Table 1) against a **measured achievable canine plasma concentration of 1.13 µM** at 30 mg/m²,
therapeutic dose, in the dog (PMID 29490634 Table 2) — so it clears by **1.8× to 6.5×**. In that
second paper's own achievability framing, doxorubicin and dasatinib are the **only two of thirteen
agents** that clear their own bar. A catalogue that had simply never listed anthracyclines was
hiding the best cytotoxic potency-to-exposure ratio in the project after the vincas.

It is excluded anyway, on **TOXICITY_UNAFFORDABLE** — the cumulative lifetime anthracycline ceiling
set by irreversible cardiomyopathy is structurally incompatible with condition C3's indefinite
continuous dosing, which is the identical argument already used against lomustine's ~4-dose cap, not
a new one invented here. The honest summary is **"the potency clears and the schedule cannot."**

### And one inverted empty-container failure

`core/hs_drug_sensitivity.DrugClass` has carried a **TOPOISOMERASE** member all along, and
`resistant_classes()` has been *returning* it since the table was completed yesterday — while the
catalogue had no topoisomerase class. The same failure as the antimetabolites, in the opposite
direction: the data was present and the row was not.

### Two refusals, recorded deliberately

It would have been easy to exclude the **proteasome inhibitors** on bortezomib's reputation for poor
CNS entry, and the **cardiac glycosides** on digoxin's nanomolar therapeutic range against a 5 µM
screening concentration. Neither source was fetched, so **neither claim is made** — both rows say so
explicitly. Under rule 16 an unsourced explanation is exactly how a class gets wrongly graded, and
"everyone knows" is not a source. The cardiac-glycoside row records the expected arithmetic as *the
thing to test* and names the obtainable measurement (a canine digoxin therapeutic plasma
concentration, a routine veterinary monitoring value).

### Status of the search work

**Complete.** All fourteen angles run, the nine salvaged candidates re-verified, and the completeness
critic executed. The catalogue is now stated over 36 classes with 6 open and the open ones named
[**annotated: 39 with 8 open after the second taxonomy diff below**],
which is the first time this project's closure claim has had an honest denominator. The next thread
should diff against a **different** external taxonomy — NCI thesaurus, or a current systemic-therapy
review's modality table — since ATC L01 is now used up as an independent check.

## 2026-11-03 (later still): a second taxonomy, because the first one is used up

My own closing note said the next pass should diff against a different external taxonomy, which made
it an open item I had created. Closing it now. **39 classes — 15 in the model, 16 excluded, 8 open.**

ATC L01 is a **chemical** taxonomy, so re-diffing against it would re-ask the same question. The
second diff used a **biological** one — the Hanahan hallmarks therapeutic map, one column per
hallmark — plus the ATC branches **L02/L03/L04** the first pass never touched. Three more rows:

### Anti-angiogenic / VEGFR axis — EXCLUDED, and rule 1 changes what this is

Rule 1 first, because the distinction matters: **both members were already assessed as agents** in
`therapies.py`. Toceranib carries `Verdict.CONSIDERED_UNMEASURED` with the note that its only real
efficacy readout is **negative** (Gardner, BMC Vet Res 2015, PMC4464614: median survival 172 vs 169
days in canine haemangiosarcoma), and that "as a sunitinib analog it likely penetrates the CNS
poorly". So the science was examined and only the **class row** was missing. Presenting that as a
discovery would be failure 1.

What the row adds is **the arithmetic that replaces a "likely"**, and it settles the class without
needing the CNS at all:

- PMID 29490634 Table 2: toceranib canine-HS IC50 **1.9 and 1.7 µM** against achievable canine
  plasma **0.1 µM** (3.25 mg/kg, therapeutic dose) — short by **17–19×**; sunitinib **4.5 and
  17.9 µM** against achievable **0.12 µM** — short by **37–149×**.
- The 2026 screen's own headline figure, which this project had never used: sunitinib's **median
  canine-HS IC50 across all ten lines is 608 nM** (PMID 42129963) — the second of that paper's two
  named compounds beside 5-FU. Even that most favourable number is **5× above** achievable plasma.

Toceranib is the **only FDA-approved canine kinase inhibitor**, so availability is as good as it gets
in this species — which is exactly why the exclusion had to be quantitative.

### BH3 mimetics / BCL-2 — OPEN, and it exposes a rule-15 error already in the record

`therapies.py` rejected **navitoclax** because "its on-target thrombocytopenia stacks badly with
lomustine's myelosuppression". That reasoning is sound *for navitoclax*. It was then allowed to stand
for the whole mechanism, and no BH3 row was ever enumerated.

**That is an error of exactly the shape rule 15 names.** Navitoclax's dose-limiting thrombocytopenia
*is* on-target BCL-XL inhibition — platelets depend on BCL-XL — and **venetoclax was engineered
specifically to spare BCL-XL**, which is the entire reason it reached licensure where navitoclax did
not. The class was set aside on a liability its leading member is designed not to have, and the
direction of the transfer runs opposite to the assumption: BCL-2 selectivity *removes* the platelet
liability. **Venetoclax appears nowhere in this repository** — not in `therapies.py`, not in the
catalogue, not in the docs.

It matters rather than being a technicality: venetoclax is licensed, **oral**, and dosed
**continuously to progression** — the schedule condition C3 demands and which most near-future
agents here fail — and apoptosis evasion is already a named route in this project's escape ledger.
Senolytics are folded into this row rather than given their own, because navitoclax *is* the
canonical senolytic and the persister rationale is the same mechanism.

Open rather than graded either way: no canine-HS IC50 for any BH3 mimetic. Venetoclax is **not**
among the screen's 73 pan-active compounds, but **whether it was in the 1824-compound library at all
is undetermined by this thread**, so that absence is explicitly *not* graded as a negative.

### IL-1 blockade as a tolerability enabler — OPEN

Enumerated on the model of the existing `molecular surveillance` row: not a therapy, but in the
catalogue because the plan's deliverability depends on it. Anakinra alongside MAPK-targeted therapy
in ECD went with 18-month retention of **94% vs 65%** (PMID 39814074) — as an **association**:
retrospective, two centres, 52 patients across 60 courses with the anakinra arm only **16 of 60**,
physician discretion, no confounding adjustment. It addresses the single soft spot C3 admits to.

### Two hallmark columns judged not to meet the bar — recorded, not silently dropped

- **Differentiation therapy** (retinoids/ATRA, "unlocking phenotypic plasticity"): differentiation
  induction is lineage-specific and its one clinical success is APL, driven by PML-RARA. Canine HS is
  an already-differentiated myeloid/dendritic tumour with no analogous fusion, and there is no
  retinoid evidence in this lineage in any species.
- **Microbiome modulation** ("polymorphic microbiomes"): its documented oncology effect is modulation
  of *checkpoint-inhibitor* response, which this catalogue already carries as its own row, and there
  is no route by which it reaches a primary intracranial mass as a therapy in its own right.

Both are judgements about **plausibility**, not exclusions on rule 13 grounds — which is why they sit
beside `KNOWN_OPEN_CLASSES` as a stated decision rather than as EXCLUDED rows with a ground they do
not have.

### Search status

The planned sweep is now fully executed: fourteen angles, nine salvaged candidates re-verified, and
the completeness critic run against **two independent external taxonomies** on different axes
(chemical, then biological). Two diffs produced ten missing classes between them, which is the real
measure of how incomplete "0 unassessed" had been. [**A third axis was then run the same day — see
the next section. 42 classes, 11 open.**] The open classes are named and each carries what would
settle it; none is open for want of canine data, which rule 13 forbids as a ground.

## 2026-11-03 (third axis): 42 classes, 11 open — and why the count keeps growing

Third external taxonomy, since the previous two are spent as independent checks. Axis: **molecular
target class** — nuclear receptors, protein–protein interactions, nucleic acid as target, ion
channels, proteases — which is orthogonal to both the chemical list (ATC) and the biological map
(hallmarks). **42 classes — 15 in the model, 16 excluded, 11 open.**

### The worst hole yet, and it is the most mundane drug in the field

**Glucocorticoid-receptor agonists.** The words `prednisone`, `prednisolone` and `glucocorticoid`
appeared **nowhere in this repository** — not in the catalogue, not in `therapies.py`, not in the
docs. The cheapest, most available, most routinely dosed class in all of veterinary oncology:
licensed for dogs, oral, indefinitely dosable (so condition C3 is satisfied trivially, where most of
this catalogue's agents fail on schedule), and *already* given to a dog with this presentation for
peritumoural oedema. Absent from a catalogue that reported "0 unassessed" for weeks.

What argues against it, each at its own strength: an **n=1 negative in the right family at the right
site** — the isolated CNS Erdheim-Chester case was "refractory to **corticosteroids**, radiotherapy,
and cladribine monotherapy" before the combination worked (PMID 42780343); the mechanism expectation
that glucocorticoid cytotoxicity is a **lymphoid** property and steroids act as anti-inflammatory
rather than cytoreductive in the histiocytoses; and **antagonism with this model's immune arms**
(anti-PD-1, vaccine, CD47). **None of the three is an admissible rule-13 ground** — an n=1 refractory
case is not a contradicted kill, a mechanism expectation is not a canine-HS measurement, and immune
antagonism is an interaction rather than a toxicity budget. So it is open, and what would settle it
is **a glucocorticoid IC50 in canine HS lines — a trivial assay on cells that already exist, which
nobody in this project has ever looked for.**

Also added: **MDM2–p53** (the project had already named the lesion — low TP53 expression in the HS
lines, TP53 variants in 4/7 corgi cases, both recorded in other modules — and never enumerated the
class that targets it; gated on a p53 state never resolved here) and **nucleic-acid therapeutics**
(ranked last, clearing the plausibility bar on *delivery* — intrathecal ASO has a licensed precedent
and this model already has an intrathecal arm — rather than on any oncology evidence).

### The finding that matters more than the classes: the denominator is axis-dependent

| axis | kind | classes it added |
|---|---|---|
| ATC L01 (+ L02–L04 later) | chemical | **7** |
| Hanahan hallmarks therapeutic map | biological | **3** |
| molecular target class | target | **3** |

Each independent axis found classes the previous ones missed, and the third found as many as the
second. **There was no convergence.** So the honest conclusion is *not* "the catalogue is now
complete":

> "Modality class" has no canonical granularity, so the **denominator of any closure claim is
> axis-dependent**. "Closed within a catalogue of N classes" is only as meaningful as the list of
> axes the catalogue was built from — which is why those axes are now named in the record, and why
> the next pass should add a fourth rather than re-run one of these.

That is a weaker claim than this project used to make and it is the correct one. `_validate()` still
cannot see a row nobody wrote; what has changed is that the record now says so and names what was
checked instead of implying the enumeration terminated.

### Reading "11 open", because one number hides a real distinction

`candidate_universe.open_with_canine_hs_evidence()` returns **five** — XPO1, proteasome, HSP90,
cardiac glycosides, translation-elongation — each with a measurement in canine HS, all from the 2026
screen's pan-active table. These are the ones worth working up first.
`open_without_canine_hs_evidence()` returns **six** — cereblon degraders, glucocorticoids, MDM2–p53,
nucleic-acid therapeutics, BH3 mimetics, IL-1 blockade — with nothing in this disease at all. Being
in the second list is **not** a rule-13 ground for exclusion and **not** a rule-11 gap to report; it
is a statement about where to look next. Quoting "11 open" without that split invites a reader to
treat a pan-active screen hit and an unsearched mechanism as the same kind of thing.

### What is queued rather than noted

The two sweep phases that never ran as designed — **independent verification** and **synthesis** —
could not run while the weekly agent limit held (it reset at 16:00 UTC). Rather than record them as
an outstanding item for a future thread, they are **scheduled to run at 16:10 UTC** with the full
list of findings to re-check, including the one claim in this record that is a **cross-branch record
I never verified myself**: verdinexor's January 2026 full FDA approval. The same scheduled run
carries the **fourth** taxonomy diff. Every substantive finding above was verified by me at primary
source first-hand; what the scheduled phase adds is **independence**, which is the thing hand-
verification cannot supply.

## 2026-11-04: the independent verification ran, and it corrected eight of my own claims

The verify phase that two workflow runs had lost to usage limits finally executed: **12 independent
skeptics, one per finding**, each told to re-fetch the primary source itself and default to
rejecting. This is the phase hand-verification cannot substitute for, and it earned its keep —
**four claims came back rejected and several "confirmed" ones carried material overreach.** Every
correction below is to something *I* established and pushed.

### The regulatory claim I flagged as unverified was wrong in three ways — and its load-bearing half is retracted

**Verdinexor / Laverdia.** I had flagged this as the one claim taken from a sibling branch and never
checked first-hand. It needed checking.

- **Stands:** conditional approval **11 January 2021** (application 141-526, Anivive), indication
  **lymphoma in dogs**, oral, **1.25 mg/kg twice weekly ≥72 h apart**, escalating to 1.5 mg/kg.
- **Corrected:** full approval is **18 December 2025**, not January 2026 — **NADA 141-614**, a
  *different* application from the conditional one. January 2026 was FDA's CVM Update *publicising*
  it; the record had mistaken the announcement for the approval.
- **Corrected:** the product is now **Laverdia**, not Laverdia-CA1 — "-CA1" is FDA's mandatory suffix
  for a *conditionally* approved product and is gone; tablet strengths went from three to four.
- **RETRACTED, and this was the half the row leaned on:** *"until progression" is not on the label in
  any wording.* The word "until" does not appear in the 26-page approval summary. The label gives
  dose, frequency, escalation and reduction rules and then **stops** — silent on duration. The
  pivotal study was a **fixed 56-day** course with a **37-day median time to progression**.

That kills the row's distinguishing claim. I had used "labelled until progression" to make verdinexor
**the one agent in 42 classes "simultaneously licensed in the target species, orally dosed and
indefinitely scheduled"**, and to resolve the tension with C3. *"The label places no limit on
duration"* is **silence, which a prescriber fills** — not an affirmative indefinite-dosing
instruction. Under rule 5 the honest grade for indefinite scheduling is **ASSUMED**, and the contrast
I drew with the anthracyclines' and alkylators' hard dose caps **does not survive**: those are
affirmative ceilings, this is an absence of guidance. Also established: the approval file reports
**no tissue distribution and no brain or CSF concentration** for verdinexor in any species.

### "At an intact barrier" was my inference, not the source's words

**Selinexor brain:plasma.** The total-vs-unbound question resolved **in my favour** (they are total
ratios; my rule-15 caution stands). Four other corrections did not:

- **"At an intact barrier" / "in healthy animals" appear nowhere in the paper** — zero hits for
  "healthy", "naive", "tumor-bearing", "intact", and there is **no methods section** for that PK
  experiment. That was my inference and is now graded as inferred. It is also **unequal across
  species**, which I had flattened: strong for rat and monkey (no rat or monkey tumour model exists
  in that paper), weaker for mouse (the paper is full of leukaemia-bearing mice).
- **The printed 0.71 does not reconcile with its own table:** 1295/1760 = **0.7358 → 0.74**. Every
  other row reconciles exactly. So the mouse selinexor row is the one row contradicting its own
  quotient — a defect in the *source*, but I was quoting a number its own cited table contradicts.
  Direction: *more* favourable, so the access case isn't weakened.
- The monkey cell prints **0.6**, not 0.60 (1565/2545 = 0.6149 → 0.61). I added a significant figure
  the source does not carry.
- **Dose mismatch I never recorded:** KPT-8602's mouse and rat rows are at **5 mg/kg** while all
  selinexor rows are at **10 mg/kg**, so the headline contrast compares the comparator **at half the
  dose** in two of three species. Only the monkey pair is dose-matched.

### The decisive omission: my best access number and a null efficacy result are the same 42 patients

**Abemaciclib's 31 nM in Gd-non-enhancing tumour.** Every number exact — and I had cited the access
win while omitting that **the same abstract reports the 9 patients who cleared the threshold and
reached Phase 2 had median PFS 2.4 months and median OS 7.2 months**, concluding on *"the
unremarkable clinical efficacy profile"* of the combination. The drug cleared its trigger, engaged
its target in that tissue, and did not help. Quoting the 31 nM without the 2.4 months is exactly the
selective reading rule 5 exists to stop, and I did it.

**And the brain-metastases trial runs the opposite way to how I used it.** Its own surgical cohort
measured unbound abemaciclib at **96× the CDK4 and 19× the CDK6 IC50** in brain-met tissue, and the
authors write that *"failure to achieve a therapeutic concentration in brain metastases is unlikely
to be the etiology of this study's lack of response"*. Two consequences: the **19–96× figure this
project already cited as its favourable CDK4/6 access evidence comes from this same trial** — the
best access number and the starkest efficacy negative are *one dataset*, which the catalogue
presented as two independent things; and the trial is evidence that access is **insufficient**, not
that the drug fails to reach the site. Using it the latter way reverses its meaning. Three numbers
also corrected: intracranial clinical benefit is **21.4% / 8.7%** (Results), not the 26.1% / 9.1% I
took from the abstract — I quoted the *more favourable* of two inconsistent figures; "monotherapy" is
true of **48 of 51**, not all (3 NSCLC patients had concurrent pemetrexed); and 1.6/1.4 months is
**intracranial** PFS, where NSCLC *extracranial* PFS was 4.9 months.

**Microdialysis:** numbers exact, but **barrier status is nowhere stated**, and the two Arm 1 values
(0.27, 0.72) came from catheters placed in a **resection bed** — surgically disrupted barrier. They
must not be read as access behind an intact barrier, which is the quantity the project needs.

### And I made the exact mistake rule 14 names

**The 288-patient LCH study.** I used its neurodegeneration figures as evidence about the MAPK axis
at the CNS site. **That was wrong, in the specific way rule 14 warns about — reading a label instead
of the measured quantity.** "ND-LCH" is not an intracranial tumour mass: the paper defines it as a
late **neurodegenerative syndrome** assessed by MRI criteria and attributes it to *"disease
sequestration in the brain microglia"*. So neither "no short-term response in ND" nor the 45%
five-year ND risk says anything about drug activity against, or access to, an intracranial **lesion**
— the only thing I needed from it. The same paper reports the **opposite** direction for CNS
symptomatic disease on prolonged therapy: 66% stabilisation, 33% mild regression.

Numbers corrected too, all because I quoted the abstract where the body disagrees: reactivations are
**79 of 113 (70%)**, not 69 (61%) — so I had *understated* the necessity C3 rests on; the ND
denominator is **147**, not 143; the ND endpoint is MRI-detected with only **23 of 60 symptomatic**;
and the **98% and 30% response figures exist only in the abstract**. Two corrections run the other
way: the 113 are systemic risk-organ patients, not CNS, and *"restarting MAPKi after reactivation was
observed to always be effective against systemic LCH manifestations"* — so reactivation there was
recoverable.

### Two smaller ones

- **COTELLIC:** label section 14.2 enumerates all 26 supporting patients by entity — LCH n=4,
  Rosai-Dorfman n=4, Erdheim-Chester and others — and **there is no histiocytic sarcoma among them**.
  The indication covers this tumour by the *wording* of its entity class while its evidentiary base
  contains none of it.
- **Antimetabolites:** I quoted only CLBL-1 and dropped **Ema**, the other comparator. CLBL-1 is the
  *more sensitive* line, so quoting it alone **maximises apparent resistance** — against Ema the
  cytarabine fold is 12.6× rather than 101×. The exclusion does not depend on it (the decisive
  argument is the IC50 against cytarabine's own measured canine CSF level), but the honest figure is
  the 12.6–1549× range across both comparators.

### What this round establishes about method

Hand verification caught the substance; it could not catch **selective quotation, abstract-versus-body
discrepancies, or my own inferences hardening into quoted fact**. All four of those failure modes
appeared here, and all four were found by somebody re-fetching the same source without my framing.
Three claims also stood up exactly, which is itself information. The entry two days ago that said
"every substantive finding was verified by me at primary source first-hand; what the scheduled phase
adds is independence" was right about the gap and wrong to imply the gap was small.

## 2026-11-04 (closing): fourth and fifth axes, and the synthesis of the search

**Case:** primary intracranial (non-disseminated) histiocytic sarcoma in a predisposed breed. Evidence
from other presentations or tumours below is labelled indirect.

### The two diffs that finished before the limit, and the one done by hand

A fourth taxonomy was run from two independent sources — the **NCI Thesaurus v26.10d** agent-kind
hierarchy under C274 "Antineoplastic Agent" (classified by what the agent *is* and how it acts), and
the delivery/platform **modality table of PMID 38578405**, corroborated by PMID 39790893 (classified
by what makes a therapy *arrive*). Neither converged. The **veterinary formulary** diff failed on the
usage limit and was run by hand: FDA-CVM approvals and USDA biologics for dogs, plus the standard
off-label list, each mapped to a row or flagged missing.

Load-bearing citations were re-checked at primary source before rows were written: PMIDs 30351464,
10461068, 22901707, 3120607, 33863808 and 34907644 (abstracts), and the regulatory records for
ELZONRIS BLA761116, IWILFIN NDA215500, GLEOLAN NDA208630, MOZOBIL NDA022311, LUTATHERA NDA208700 and
Optune PMA P100034 (openFDA). Two reviewer claims did not survive scope checking and are written
accordingly: the E-cadherin fragmentation finding is from **disseminated** HS lines while *localised*
HS lines kept full-length E-cadherin (PMID 34907644), so it is indirect and points the other way; and
the 12:1 photosensitiser tumour:normal ratio in PMID 10461068 is from the **mouse** arm, not the dog.

| added row | status | why |
|---|---|---|
| DNA-damage-response / PARP | IN_MODEL | **integrity error**: niraparib is priced in the regimen and had no row |
| photodynamic / sonodynamic | open | not division-gated; delivered at the cavity the model already has; canine normal-brain MTD measured (PMID 10461068) |
| high-Z radioenhancer (NBTXR3) | open | raises tumour dose without normal-brain dose; no intracranial trial anywhere |
| ligand-toxin fusions | open | ADC access exclusion does not transfer; licensed member treats a dendritic-cell neoplasm; target choice open (CD204/CD18 50/50, PMID 22901707) |
| polyamine / eflornithine | open | licensed as indefinite oral relapse prevention; human CSF ≤51% (inflamed barrier → ceiling) |
| anti-invasion / CXCR4 | open | target expression only; not a kill |
| tumour-treating fields | open | worn continuously, so the single-session ground does not apply; absent from the repo until today |
| targeted radionuclides | open | the catalogue had a beam and no carrier |
| COX-2 / NSAIDs | **excluded**, kill contradicted | COX-2 in 1/20 canine HS (PMID 15872381) |
| intralesional (tigilanol, ECT) | **excluded**, defeated by escape | same second-primary ground as oncolytic virus |
| rabacfosadine | open | rule 15: cytarabine/methotrexate IC50s cannot be moved onto it |
| L-asparaginase | open | no row existed; substrate status of canine HS not looked up |
| free zoledronate (chemosensitiser) | open | measured in vitro in canine malignant-histiocytosis lines (PMID 22236140) |

Considered and **not** enumerated, with the reason recorded beside `KNOWN_OPEN_CLASSES`: laser
interstitial thermal therapy (single-session ablation — the histotripsy/H-FIRE ground applies), and
cell-mediated drug delivery (preclinical on its source's own words, so theoretical under rule 13).

**Catalogue now: 55 classes — 16 in model, 18 excluded (10 kill contradicted, 5 defeated by a named
escape, 3 toxicity unaffordable, 0 for absent canine data), 21 open — 6 with a canine-HS
measurement, 15 without.**

### A verifier finding that had been read and not written in

The re-verification of PMID 30262659 (pomalidomide in primary CNS lymphoma) found the number the
degrader row said was missing — pomalidomide CSF:plasma **19% and 17%** (one patient, 3 mg, total
plasma) — in a section of a paper the project already cited. It also found the paper's authors
saying human CNS penetration is "about the same for POM and LEN", against this row's claim that the
within-class direction favoured pomalidomide, and that dexamethasone ran for only two cycles. All
three are now in the row as a dated correction. It is the same pattern as CLAUDE.md failure 12: a cited source read for one row and not for its other numbers.

### Synthesis: what the search phase established

Every planned step of the search has now been run: the 14 angles (2 by workflow, 12 by hand), the
salvage of killed-workflow candidates, independent verification of the hand findings (eight of my
own claims corrected, one retraction load-bearing — see the section above), the completeness critic,
and **five** external taxonomy axes (ATC L01; Hanahan hallmarks; molecular target class; NCIt agent
kind + delivery modality; veterinary formulary).

What changed in substance, at the strength shown:

1. **Nothing new closes the brain.** No agent found in this search supplies a measured kill in
   canine HS together with measured access behind an intact barrier. The strongest newly-found
   human evidence was negative on efficacy (NCT04391595: abemaciclib reached non-enhancing tumour at
   31 nM and the combination still gave median PFS 2.4 months; temuterkib fell 2.5× short of its
   trigger).
2. **The regulatory picture moved once:** verdinexor's full canine approval (18 December 2025,
   NADA 141-614, now Laverdia). "Until progression" is not on the label, so indefinite scheduling
   is assumed, not licensed.
3. **The MAPK maintenance condition (C3) got harder evidence for its necessity:** 79 of 113 children
   reactivated after stopping MAPK inhibition (systemic disease, where restarting always worked).
4. **The catalogue grew from 29 to 55 classes and the open count from 1 to 21**, every addition found
   by diffing against an external list rather than re-reading this one. The five axes did not
   converge, so a closure claim is meaningful only as "closed within this named catalogue".

`standard_audit.failing()` returns **[]** — none of the live inputs fails the stated standard (real
data or a rigorous model). The 21 open classes are not failing inputs: none is used to assert a
closure, and "open" here means unassessed, not refuted. Six carry a canine-HS measurement and are
the ones to work up first: XPO1, proteasome, HSP90, cardiac glycosides, translation elongation,
zoledronate chemosensitisation.

### Addendum, same day: the registry and pipeline sweeps — the last two named axes, now run

**Registry (sixth axis).** ClinicalTrials.gov v2, interventional, conditions naming a histiocytic or
dendritic-cell neoplasm, HLH and Niemann-Pick removed: **71 trials**. Every intervention was mapped
(the mapping is recorded beside `KNOWN_OPEN_CLASSES`). Four classes had no row and are now open:
TNF/IL-6 blockade (etanercept NCT00048373, tocilizumab NCT01727206; mechanism-only canine evidence —
CCL3-driven macrophage TNF-α specifically in canine HS lines, PMID 42030266), RANKL inhibition
(denosumab NCT03270020), farnesyltransferase inhibition (tipifarnib NCT04284774, HRAS-gated), and
genotype-matched agents for lesions not reported in canine HS (ALK/NTRK/RET/IDH1 Pediatric MATCH
arms). No trial result was fetched, so no efficacy is asserted for any of them.

**Pipeline (seventh axis).** ClinicalTrials.gov v2, phase 1–2, started since 2024-01-01, in glioma,
glioblastoma, brain metastases, leptomeningeal disease, PCNSL and meningioma: **589 trials, 735
intervention names**. Three new open classes: JAK/STAT (canine HS transcriptome reports STAT3
pathway activation, PMID 37231193 — activation only, not a kill), boron neutron capture, and arsenic
trioxide. Cancer-neuroscience repurposing, BTK inhibitors, RAGE antagonists and untargeted
repurposing were considered and not enumerated, with the reason written down.

**A second integrity error, found by checking the program against the catalogue rather than the
catalogue against itself:** dordaviprone (ONC201), the program's one non-division-gated kill, had no
class row — the same defect as niraparib. Now IN_MODEL, and `test_every_program_agent_has_a_catalogue_class`
makes a third occurrence fail the suite.

**Final catalogue: 63 classes — 17 in model, 18 excluded (10 kill contradicted, 5 defeated by
escape, 3 toxicity), 28 open — 6 with a canine-HS measurement, 22 without.** Seven named axes. Yield
over the last two axes was 4 and 3 against 13 over the two before — the first sign of convergence,
stated as that and nothing stronger. `standard_audit.failing()` still returns `[]`.

Every search step that was planned or named as outstanding has now been run.

### Addendum: every open class assessed

The 28 classes left open above were each searched (PubMed: class terms AND canine histiocytic
sarcoma / malignant histiocytosis; the query and record count are stored per class in
`candidate_universe.ASSESSMENT_2026_11_04`) and given a verdict. A new status, **CANDIDATE**, means:
assessed, no admissible rule-13 ground to exclude, no agent wired into the regimen, and the single
measurement that would decide it recorded. `_validate()` rejects a candidate without one.

**Excluded (2):**
- **MDM2–p53** — DEFEATED_BY_ESCAPE (A7 via A2). TP53 insertion in 12/26 dogs (PMID 28867679);
  41% of 64 dogs at mean mutant allele 1.9%, i.e. subclonal (PMID 30852355); regional heterogeneity in
  6/8 (PMID 30662044); the insertion abolishes p53 function in canine HS cells (PMID 31246118). A
  p53-dependent kill selects the p53-null subclone already present.
- **Farnesyltransferase** — KILL_CONTRADICTED. FTIs do not block K-Ras or N-Ras, which are
  geranylgeranylated instead (PMID 12882980; 28530791); the tumour's drivers are PTPN11 and KRAS.
  Reopens for an HRAS-mutant tumour.

**New evidence surfaced by the assessment:** prednisolone 1 mg/kg/day shrank an intracranial HS in a
corgi before radiation (PMID 34556593 — already cited in `maintenance_durability`, now on the
glucocorticoid row); chlorin e6 PDT "significantly diminished" a canine HS (PMID 36556469, n=1, site
not stated); survivin siRNA killed 4 canine HS lines and survivin was the top anti-apoptotic gene in
30 tumours (PMID 24260303); marizomib, the brain-penetrant proteasome inhibitor, was negative in a
749-patient glioblastoma phase 3 (PMID 38502052 — other tumour, so not a ground).

**Candidates (26)**, each with its deciding measurement in the code. Six carry a canine-HS
measurement and come first: XPO1, proteasome, HSP90, cardiac glycosides, translation elongation,
zoledronate chemosensitisation. Most of the 26 are decided by an IC50 in the canine HS cell lines that
already exist.

**Final: 63 classes — 17 in model, 20 excluded (11 kill contradicted, 6 defeated by escape,
3 toxicity), 26 candidates, 0 unassessed.** `standard_audit.failing()` returns `[]`; 873 tests pass.
The search phase is complete: every planned step, every named axis, and every class has been run
and recorded. What remains are laboratory measurements, each named, not searches.

### Correction, same day: both new exclusions reverted by independent verification

An independent verifier re-fetched every source behind the assessment's six load-bearing claims.
Claims 3–6 stood with corrections now in the code: the prednisolone corgi was not tissue-confirmed
before treatment, also received isosorbide, and was euthanised; the same paper cites an intracranial
HS that *grew* on prednisolone. The Ce6 PDT dog had **disseminated cutaneous/nodal** HS. The survivin
paper measured seven genes, not six, and its ranking is expression-only. The marizomib arms are now
labelled.

**Both exclusions were overturned:**
- **MDM2** goes back to CANDIDATE. The TP53 insertion is enriched in *metastatic* disease and may be
  acquired during spread, with 1 CNS case among 26. Most cells in most dogs are p53-wild-type, and a
  pre-existing resistant subclone defeats monotherapy, not a combination. The deciding measurement is
  the case's own TP53 status.
- **Farnesyltransferase** goes back to CANDIDATE. Its own source says FTIs "can inhibit the growth of
  tumors containing oncogenic K-Ras4B", so the mechanism removes the rationale, not the kill. The
  "(or N-Ras)" claim was unsourced and is withdrawn. Driver frequencies are corrected to PTPN11
  ~43–57% and KRAS 3–7%, with PTPN11 associated with *disseminated* HS (PMID 32212266), so the
  premise is indirect here.

That is the same failure the earlier verification caught: an inference hardened into a ground. Each
time, a verifier fetching the source without my framing found it.

**Final: 63 classes — 17 in model, 18 excluded (10 / 5 / 3), 28 candidates, 0 unassessed.**

### Deciding-measurement sweep: is anything left to search?

To test the claim that the candidates wait on laboratory work rather than on literature, PubMed was
searched once more per candidate, for the measurement that would decide it, adding the canine HS
**cell-line names** (DH82, CHS-3) and neighbouring dendritic-cell sarcomas as terms. Every query and
count is stored in `candidate_universe.DECIDING_MEASUREMENT_SWEEP_2026_11_04`.

- **For none of the 28 does the deciding measurement exist in print.** The hits were other tumours
  (human follicular/interdigitating dendritic-cell sarcoma), another species (a hedgehog HS line
  sensitive to bortezomib, PMID 38880614 — indirect), macrophage biology, or evidence already
  recorded.
- **One unlisted class was found:** survivin suppression with **YM155**. High survivin predicts shorter
  survival in 30 dogs; YM155 suppressed four canine HS lines and **reversed lomustine resistance by
  inhibiting ABC transporters** (escape A1), PMID 26048444; and it raised chemotherapy efficacy in
  canine-HS xenografts, PMID 25744435. Now a candidate, with brain exposure as the deciding unknown.
  It had been missed because those papers name the cell lines, not "histiocytic sarcoma" in the
  search fields used before. That lesson is general: search a disease by its cell-line names too.

**Final: 64 classes — 17 in model, 18 excluded, 29 candidates (7 with canine-HS measurements), 0
unassessed.**

### Independent verification of all 29 candidates

Four verifiers (about seven classes each) re-fetched every load-bearing source and ran one fresh
search per class, including the cell-line names. **No class gained an admissible exclusion ground;
all 29 stay CANDIDATE.** Notes are appended to every row (`VERIFICATION_2026_11_04`). The material ones:

- **Schedules I had wrong:** eflornithine's label caps it at **two years**; rabacfosadine is a
  **five-dose** course; and the verdinexor row still said "until progression" in two fields after
  its own retraction — now fixed. None of the three is licensed for indefinite use.
- **Missed evidence at the right site:** a second **primary CNS** HS dog improved only transiently on
  prednisolone and worsened over five months (PMID 36504314). Every in-site canine report now shows
  no durable control on steroids — recorded against steroids as a stand-alone kill arm, not as an
  exclusion (n=3, confounded).
- **Missed canine data:** BNCT has a measured **canine brain tolerance** (6.7 Gy whole brain, 12
  dogs, PMID 11026694) and has been given to dogs with tumours (PMIDs 33036386, 35053138).
- **Results I said were unfetched are negative:** etanercept in LCH (0/5) and tocilizumab in
  Erdheim-Chester (CNS progression in one of three) — indirect.
- **Cell lines worse than stated:** only CHS-3 is TP53 wild-type among the four lines (PMID 25715778).
- **Availability:** lonafarnib is licensed (Zokinvy), so farnesyltransferase exists today;
  omacetaxine is discontinued in the US.
- **Overstatements withdrawn:** YM155 "strongest evidence of any candidate"; NCT02523040 is a pooled
  arm that may contain no HS; the PDT dog was on chemotherapy at the same time.
- **Concrete toxicity test for digoxin:** canine toxicity at ~6 nM (PMID 35821778), so a canine HS
  IC50 above ~5 nM would exclude the class on toxicity.

**Final: 64 classes — 17 in model, 18 excluded, 29 candidates (each independently verified, each with
the measurement that decides it), 0 unassessed.**


## 2026-12-30: independent verification of coverage and of the closing combination

**Case:** primary intracranial (non-disseminated) histiocytic sarcoma in a predisposed breed.
**Asked (verbatim):** *"verify that each one really covers all mechanisms and escapes, and then finds
the combo of treatments closes each and everyone, forward path type of treatment is acceptable so long
as they are real and buildable, not theoretical."*

Run on tip 12e767b: `standard_audit.failing()` returns `[]`; `tier_mix()` is 11 exists-today, 3
near-future, 0 theoretical; 594 tests in the audit, closure, pkpd and core suites pass. Those are the
branch grading itself. The findings below come from re-reading the sources and from running checks the
branch never ran. **Four of them change the headline. None is a "not demonstrated in dogs" item.**

### 1. The headline margin (+0.59 / +0.61 per day) is overstated about ten-fold — FAILS the bar (basis contradicted by its own source)

`pkpd.PARAMS['rgn3067']` feeds 20 µM into `free_cns_concentration` as if it were free drug in brain.
Re-read at source (PMID 38398008, full text PMC10887108, DOI 10.3390/biomedicines12020406):

- 20 µM (7807 ng/mL) is the **plasma** Cmax after 100 mg/kg oral in CD-1 mice (Fig. 5A). Brain was
  sampled at 1, 4 and 8 h and reported as about equal to plasma. It is a **total** concentration.
- The same paper reports **plasma protein binding 97.4–98.2%** (mouse, rat, human). Unbound fraction
  is 1.8–2.6%. No brain-tissue binding is reported.
- It is a **peak**. AUC is 51,170 ng·h/mL, so the 24 h average after one dose is 5.5 µM total, 27% of peak.
  The efficacy study dosed twice daily, a ceiling set by solubility.
- The in-vivo result at that dose was *slower growth* of a subcutaneous xenograft, not regression.
  A true 1.17/day kill would have regressed it within days. The paper's own animal result contradicts the number.

Same model (`k = ln(1 + C/IC50) / 3 d`, worst IC50 616 nM), corrected exposure:

| Exposure read | C (nM) | Kill /day | Worst margin, invaded brain | Worst margin, CSF |
|---|---|---|---|---|
| As recorded: total peak | 20,000 | 1.170 | +0.591 | +0.607 |
| Unbound peak (fu 2.6%) | 520 | 0.204 | +0.076 | +0.094 |
| **Unbound 24 h average, twice daily (fu 2.6%)** | **284** | **0.126** | **+0.027** | **+0.044** |
| Unbound average, twice daily (fu 1.8%) | 197 | 0.092 | +0.005 | +0.022 |
| If brain binding is 2× plasma binding | 120 | 0.059 | **−0.016** | +0.001 |

The recorded "112× cushion on exposure" is really about 1–3×. The route still closes on the central
estimate, thinly, and **fails if brain tissue binds the drug twice as tightly as plasma does**, which is
ordinary for a lipophilic CNS molecule. So closure at the invading edge now turns on **one unmeasured,
cheap number: the unbound fraction of RGN3067 in brain homogenate** (one equilibrium-dialysis assay),
plus canine PK. This is rule 15's own unbound-versus-total lesson, applied to selinexor on this branch
and not to the project's most load-bearing input. `standard_audit` should grade this input FAILING
until the dialysis number exists; the code has not been changed in this commit.

### 2. The full programme was never toxicity-checked as a set, and concurrently it is not tolerable

`program_b()` says "inside the toxicity budget". No function computes that for the programme's agent
list. `core.toxicity.profile_for` raises for two of its agents under their programme names
(**dordaviprone has no toxicity profile at all**; RGN3067 is priced only as the generic
"brain-penetrant microtubule agent"). Run by hand on the existing profiles:

| Set given concurrently | Marrow axis | Tolerable |
|---|---|---|
| ribociclib + niraparib (the licensed pair, as recorded) | 0.95 | yes |
| every continuous agent in the programme | **2.00** | **no** |
| same, without niraparib | 1.50 | no |
| CDK4/6 + microtubule agent + paxalisib + clodronate + anti-PD-1 (+ MEK inhibitor) | 0.70 | yes |
| …plus the PRMT5 inhibitor | 1.05 | no |
| …plus hydroxychloroquine | 1.15 | no |

So the programme closes only as a **phased** schedule with named reserves, not as 14 agents at once.

### 3. The two drugs carrying 9 of 16 routes in the licensed-only ledger are a label-level conflict

`PROGRAM_A_ROUTES` closes routes 2, 3, 6, 7, 8, 9 (and with clodronate, 5) on "ribociclib + dordaviprone".
The MODEYSO label (DailyMed, read 2026-12-30): dordaviprone causes concentration-dependent QTc
prolongation, *"Avoid concomitant use … with products known to prolong the QT interval"*, and *"Avoid
concomitant use of strong and moderate CYP3A4 inhibitors"* (itraconazole raises its AUC 4-fold).
Ribociclib prolongs QT (its own CARDIAC axis here) **and** is a moderate-to-strong CYP3A4 inhibitor.
`toxicity.py` says ribociclib's QT burden "collides with nothing"; it collides with dordaviprone.
Cobimetinib and duvelisib are CYP3A substrates too. **Fix by drug choice:** abemaciclib is not a
CYP3A inhibitor and carries no QT warning, and trametinib is not CYP-cleared. Ribociclib's stronger
measured access (170–634 nM unbound in non-enhancing tumour, against abemaciclib's 31 nM) is the cost.

### 4. A cell-cycle arrest drug given with a mitotic or replication poison protects the cell from it

Not in the record (searched: "antagon", "sequenc"). CDK4/6 inhibition holds cells in G1; the
microtubule agent kills in mitosis and niraparib kills in S phase. At the invading edge ribociclib
suppresses 81% of proliferation by this branch's own figure, so given together the cytocidal partner's
kill falls by about the same factor: the margin keeps its sign and clearance takes roughly 5× longer.
The direction is established: CDK4/6 inhibitors "are not expected to cooperate with DNA-damaging or
antimitotic chemotherapies", whereas CDK4/6 inhibition given **after** a taxane cooperates by blocking
recovery (PMID 32109375, DOI 10.1016/j.ccell.2020.01.007; Cdkn2a-null models — indirect, another
tumour). So the order is kill first, hold second. This also resolves finding 2.

### 5. Escape coverage: the 16 routes hold, but the audit was not re-run after the programme changed

`escape_audit` enumerated the resistance literature of the regimen's drug classes **as of 2026-10-01**
(tubulin, CDK4/6, PRMT5, MEK). Dordaviprone and niraparib joined on 2026-10-02 and their classes were
never audited. Three routes are missing as rows; each has a successor already in the programme, so none
is open, but rule 9 requires them listed:

- **A20, ClpP loss or mutation** (and MIPEP loss) confers strong resistance to imipridones
  (PMID 32094149, DOI 10.1534/genetics.119.302851); a 2026 review lists ClpP mutation and adaptive
  EGFR/MAPK/AKT activation as emerging clinical resistance (PMID 42751161, DOI 10.1016/j.gendis.2026.102335).
  In the licensed-only variant the persister (route 10) rests on dordaviprone **alone**. Successor: continuous
  duty of the cytotoxic, which is how the full programme closes route 10 anyway.
- **TP53 status and dordaviprone.** TP53-mutant tumours were more resistant in the ClpP source this branch
  cites (PMID 37195023; diffuse midline glioma, indirect), and three of the four canine HS lines are TP53-mutant by this record. Never set against the drug.
  The PI3K-driven adaptation that same paper reports is answered by paxalisib, already in the programme.
- **A21, PARP-inhibitor resistance** (loss of PARP1 trapping, restored fork protection). Successor: the
  CDK4/6 half of the same deletion, and the PRMT5 inhibitor.

### The combination that closes every route, as a phased schedule

Every agent is exists-today or near-future; nothing theoretical. Marrow axis ≤ 0.75 in every phase.

| Phase | Agents | Routes carried |
|---|---|---|
| 1. Debulk | surgery, then fractionated radiation (not concurrent with phase 2: C4) | bulk; antigen- and position-indifferent kill |
| 2. Kill, continuous oral | brain-penetrant colchicine-site microtubule agent (RGN3067, near-future) + paxalisib (near-future; duvelisib today) + dordaviprone weekly + liposomal clodronate + anti-PD-1; trametinib added when the tumour carries a MAPK driver | 1–9, 11, A13, A14 by margin or structure; 10 by continuous duty with dordaviprone as the non-dividing-cell kill; 4 by the PI3K agent, which also answers dordaviprone's adaptive escape |
| 3. Hold, continuous oral, for years | abemaciclib (replaces the deleted p16) + dordaviprone weekly + paxalisib; ctDNA surveillance | 12 and A17 (second primary from the inherited deletion); A16 by not relying on the immune arm; A20 answered by re-entry to phase 2 |
| Reserves, switched in on a named trigger | niraparib or the PRMT5 inhibitor replaces abemaciclib on RB1 loss (A15, A21); intrathecal bolus for CSF relapse | marrow 0.75 and 0.60 on the switch |

Dropped: hydroxychloroquine (not load-bearing, ~2e-5/day, and it oversubscribes marrow) and ribociclib
as the default CDK4/6 agent (finding 3; it remains the choice if dordaviprone is not used).

### Verdict at the strength shown

- **Coverage:** holds, with three unlisted regimen-class routes that have successors. Catalogue: 64 classes,
  0 unassessed, 7 external axes (unchanged, not re-verified today beyond the code's own counts).
- **Closure:** every route has a real, buildable carrier and a tolerable schedule exists. It is **not**
  closed with the margin the report states. Invaded-brain closure by computed inequality is +0.03/day on
  the central estimate and sign-uncertain on one unmeasured number. Until RGN3067's unbound brain fraction
  is measured, the accurate claim is "closed structurally at every site, closed by margin in CSF, marginal
  at the invading edge".
- **Stale text found, not fixed here:** `deterministic_closure.conjunction()` still says the kill rate is "a
  reference constant" and quotes +0.0416/+0.0592; `CONSOLIDATED_REPORT.md` still prints the +0.59 headline and
  the retracted "labelled until progression" for verdinexor.

**Deciding measurements this adds to the lab plan, in order:** (1) RGN3067 unbound fraction in brain
homogenate; (2) RGN3067 and dordaviprone IC50 in the canine HS lines, TP53-mutant and wild-type (CHS-3);
(3) canine PK for RGN3067.

## 2026-12-30 (later): reference check of every number in the computed path

**Asked (verbatim):** *"check the references ... i think if a number if used it actually had backing."*
Each number that feeds the margin, toxicity or durability arithmetic was traced to the citation the
code attaches to it and the source was re-fetched (PubMed abstract, PMC full text where PMC serves
it). **That belief holds for the measured drug inputs and does not hold for the catalogue.**

### Tally

| Outcome | Count | Which |
|---|---|---|
| Source supports the number as described | 12 | cobimetinib IC50 372 nM and canine Cmax 1640 nM (PMID 39202410); duvelisib 287 nM (PMID 42129963); vincristine 1.77–2.69 ng/mL (PMID 25715778); vincristine Vd 0.660 L/kg and t½ 21.5 min (PMID 25649934); ribociclib IC50 40 nM and 374/560/2152 nM (PMID 31285369); ribociclib 170 nM, range 65–1770, at 400 mg (PMID 41206763); 243 d, 201 d, 10 of 16 (PMID 19453368); clodronate 2 of 5 dogs (PMID 19760220); hydroxychloroquine 100-fold tumour:plasma (PMC4203518 abstract); RGN3067 worst IC50 616 nM and non-substrate status (PMID 38398008); paxalisib not a P-gp/BCRP substrate (PMID 27638506) |
| Source says something different | 6 | below |
| Not verifiable here | 5 | sagopilone brain:plasma 0.80 and paclitaxel 0 (PMC serves no full text; abstract says only "free access to the brain"); paxalisib Kp,uu 0.31 (not in the abstract, no PMC copy); hydroxychloroquine 12.5 mg/kg/day; abemaciclib and duvelisib label figures (labels not re-fetched); anti-PD-1 0.02 ("this project's measured two-point figure", internal) |
| No citation at all | 5 families | below |

### The six where the source says something different

1. **RGN3067 exposure, 20 µM.** Plasma total, not brain unbound; 97.4–98.2% protein-bound. Recorded
   in the previous section.
2. **RGN3067's worst IC50 comes from a 144-hour assay, and the model divides by 3 days.** The four
   patient-derived lines (148–616 nM) were read after 144 h; only U87 and LN-18 (117, 560 nM) were 72 h
   (PMC10887108, methods 2.2 and Fig. 6B). `k = ln(1 + C/IC50) / assay_days` with the right divisor
   halves the kill. Combined with finding 1, the invading-edge margin is:

   | Potency read | Kill /day | Invaded brain | CSF |
   |---|---|---|---|
   | 616 nM at its real 144 h, unbound average (fu 2.6%) | 0.063 | **−0.014** | +0.004 |
   | same, fu 1.8% | 0.046 | −0.025 | −0.007 |
   | LN-18 560 nM at 72 h, fu 2.6% | 0.137 | +0.033 | +0.051 |
   | LN-18 560 nM at 72 h, fu 1.8% | 0.100 | +0.010 | +0.027 |

   **This supersedes the +0.03 / +0.04 central estimate written earlier today.** The invading-edge margin
   is about zero, between −0.03 and +0.03, and the CSF margin is between −0.01 and +0.05. Neither is a
   closure by margin on this agent's published numbers.
3. **`DEFAULT_ASSAY_DAYS = 3.0` is applied to every drug and is right for some.** Cobimetinib 72 h
   (correct). Vincristine 48 h (PMC4488404; the model understates its kill by 1.5×). PRMT5 inhibitors
   7 days (the model overstates by 2.3×). RGN3067 as above.
4. **PRMT5-inhibitor potency, 10 nM "class GI50 <10 nM".** Viability GI50 in MTAP-null cells is **100 nM
   for TNG908** (PMC11056935; 130 nM in HCT116), **20 nM for TNG456**, the brain-penetrant compound this
   arm now names, and 4 nM only for TNG462, which the same paper says does not cross the barrier (efflux
   ratio 80) (PMC13266975). The figure in use belongs to the one member that cannot be used in the brain.
   Correct value for this arm: 20 nM, 7-day assay.
5. **Ribociclib at 600 mg: 693 nM (range 68–2345), not 634** (PMC13070491). Favourable and not load-bearing;
   the 400 mg figure is the one used.
6. **Generic small-molecule brain access 0.021, described as "MEASURED small-molecule unbound access in
   normal brain (chlorambucil, PMC6128565)".** That paper measures no brain concentration. It cites,
   second-hand, a **total** brain-tissue:plasma ratio of chlorambucil in **normal rat** brain. So it is
   one alkylator's total ratio in a rat, applied as the unbound access of every unspecified small
   molecule in a dog. Under rule 15 that is a cross-compound transfer with no written comparison.
   Grade TRANSFERRED at best, not MEASURED. It sets the "nothing closes without a penetrant drug"
   baseline (−0.049/day) and the 9.35× shortfall, both of which inherit the weakness.

Also found while reading PMID 25715778 at full text: the record says efflux "is measured present in
canine HS" as the basis of route A13. The paper found ABCB1 mRNA raised in three lines and P-gp protein
in two, **and then showed by rhodamine-123 efflux that the pump was not functional in any of the four
lines** ("did not have enough function to efflux its substrate"). A13 stays listed, as a mechanism
that could be acquired; "measured present" should read "expressed, not functional at baseline".

### The five families with no citation behind them

These are in the computed path and no source is attached in the code. Several say so in their own notes.

| Family | Values | Where | What stands behind it |
|---|---|---|---|
| Catalogue kill potencies | 15 values, 0.06 to 0.30 per day (trametinib, ERK, CSF1R and CD204 0.20; PI3K 0.15; lomustine, parthenolide, sulfasalazine, hydroxychloroquine 0.10; statin, anti-CD47 0.08; clodronate 0.06; radiation 0.30; intrathecal 0.12; reference 0.15) | `core/catalogue.agents_in`, `microtubule_route.REFERENCE_POTENCY` | Nothing. Three are labelled ASSUMED in their notes |
| Time-on-drug and dormancy | reference duty 0.80, lomustine 0.30, cycling fraction 0.20 | `microtubule_route`, `core/dormancy.py` | Nothing; the cycling fraction is swept 0.05–1.0 and says "unmeasured" |
| Compartment access | liposome 0.01 / 0.30, antibody 0.001 / 0.01, cell therapy 0.5, small molecule in CSF 0.005 | `core/catalogue.py` | Nothing attached |
| Toxicity budget fractions | 27 profiles, 0.2 to 0.85 | `core/toxicity.PROFILES` | Each cites a label or trial for *which* event is dose-limiting; the fraction itself is an ordinal judgement, and one profile says so |
| Durability priors | second-primary rate 1.6 (0.8–3.0); reroute 0.18, 0.30, 0.35, 0.60; CSF failure 0.12 and 0.35; spread factor 3.0 | `emergence.py` | Judgement. The second-primary anchor (6 of 16 relapse-free) would give about 1.0, not 1.6; the code says the ten-year extrapolation is assumed |

One more defect in the same path: `microtubule_route.build()` passes **one** `potency` argument to both
the microtubule agent and paxalisib, so in the headline calculation the PI3K drug is given RGN3067's
kill rate. Paxalisib has no potency of its own anywhere in the model.

### What this does to the claims

- The growth bar, the ribociclib access figures, the canine-cell potencies for cobimetinib, duvelisib
  and vincristine, and the clodronate result are sound as cited.
- The margin engine's catalogue runs on uncited potencies, so its "0 of 10 routes close on generic
  drugs" baseline is illustrative, not derived.
- The only computed kill margin at the invading edge rests on RGN3067, and on its published numbers
  that margin is about zero.
- Not corrected in code in this commit: `pkpd.PARAMS['rgn3067']`, `PARAMS['tng908']`, a per-drug
  assay length, the 0.021 provenance label, 634 → 693, the paxalisib potency, and the A13 wording.

---

## 2026-12-30 (latest): the code now carries the verified values

The two earlier sections of this date corrected the record in prose only. This one corrects the code,
so the model's own output and `standard_audit.failing()` agree with the reference check.

**What changed in the computation**

| Input | Was | Now | Source |
|---|---|---|---|
| Assay length | 3 days for every drug | per drug: vincristine 2 d, PRMT5 inhibitor 7 d, RGN3067 6 d, others 3 d | each drug's own paper |
| RGN3067 exposure | 20 µM read as free drug in brain | 20 µM total, 1.8–2.6% unbound, read at the time-average | PMID 38398008 |
| RGN3067 derived kill | 1.17/day | 0.063/day (0.046 to 0.102) | computed |
| PRMT5 inhibitor IC50 | 10 nM "class value" | 20 nM, TNG456, 7-day assay | PMID 42150143 |
| Ribociclib 600 mg median | 634 nM | 693 nM (68–2345) | PMID 41206763 |
| Paxalisib potency | inherited the microtubule agent's potency | its own constant (0.15/day, uncited, flagged) | bug fix |
| 0.021 brain access | labelled measured unbound | relabelled: second-hand total ratio, normal rat brain; value unchanged | PMC6128565 |
| Efflux (route A13) | "measured present / elevated" | expressed, not functional at baseline | PMID 25715778 |

**What the model now says**

- Worst-route margin, full programme: **−0.014/day** in invaded brain (range −0.025 to +0.011) and
  **+0.004/day** in CSF (range −0.007 to +0.029). It was +0.59 / +0.61. The range comes from
  `core.microtubule_route.derived_margin_range()`.
- `standard_audit.failing()` returns **8 of 29** graded inputs, where it returned none of 22:
  2 contradicted by their own source (RGN3067 exposure, the 0.021 access figure) and 6 hand-set
  constants with no citation (toxicity budget fractions, paxalisib potency, the 15 catalogue kill
  potencies, duty and cycling fractions, non-small-molecule access figures, Monte Carlo spreads).
  The uncited constants keep their values. Nothing was invented to replace them.
- `deterministic_closure.goal_verdict()` now generates its headline from the margins and the audit.
  It reads "NOT YET ACHIEVED AT THE STATED BAR": coverage holds (16 routes, each with a named agent,
  none theoretical), the computed inequality does not.
- `availability_tiers.program_b()` reads "NOT CLOSED ON THE COMPUTED MARGIN" for the same reason and
  no longer says "inside the toxicity budget".

**What decides it:** the unbound fraction of RGN3067 in brain tissue. At 2.6% unbound and peak
exposure the invading edge closes by +0.011/day; at 1.8% and average exposure it is open by
−0.025/day.

**Not changed:** the five cited values that could not be re-read at full text
(`standard_audit.NOT_REVERIFIED`), and the escape audit rows still owed for ClpP loss, TP53 against
dordaviprone, and PARP-inhibitor resistance.

Tests: 829 pass. The only failures are modules that need scipy or matplotlib, which this machine
does not have and which this line does not touch.

---

## 2026-12-30 (latest): the report now leads with the brain sites; one more double discount removed

Wes: "the legacy in this one should have an emphasis on the brain / cns site, highlight this in the
report and show that all routes here close", then "make sure you read the entire commit history to
see how it got here, i remember delivery being important", then "where is the section on what
algorithms were used and how realistic they are".

All 116 commit messages were read. The delivery arc, in order: every route open on an ordinary
systemic drug (63151e4); the requirement is access 0.196 in brain tissue and 0.0145 in spinal fluid,
met by choosing the molecule, with devices scored and set aside (a536081); the invading edge
measured in gadolinium-non-enhancing tumour (ac06945); the cytostatic correction (daafc6c); niraparib
and abemaciclib measured in the same compartment (b2c3a5d, 2c0a36b). The 2026-12-30 corrections
changed potency, not delivery.

**One more correction to the computation.** Every derived margin multiplied RGN3067's kill by
sagopilone's 0.80 brain-to-plasma ratio, although `derived_potency` is already built from RGN3067's
own exposure and its own ratio is 1.0. That was a cross-compound transfer with no written comparison
(rule 15) and a double discount. Removed: `core.microtubule_route.RGN3067_BRAIN_TO_PLASMA`,
`derived_margins()`. Time on drug stays at the uncited 0.80.

**What the brain sites show now** (`cns_site_ledger()`, `edge_closure_by_line()`,
`edge_closure_thresholds()`):

- Surface mass: closed.
- Spinal fluid and meninges: all 10 computed routes close across the whole measured binding range.
  Worst margin +0.014/day, range +0.000 to +0.045. Thin at the low end; intrathecal bolus is the
  independent backup.
- Invading edge: delivery is measured. On three of the four cell-line values the source reports,
  all 10 routes close at both ends of the binding range (+0.026 to +0.255/day). On the least
  sensitive value, which is the model's convention, 2 of 10 close and the worst margin is
  −0.004/day (range −0.017 to +0.027). Closure of every route needs 310 nM unbound time-average in
  brain against an estimated 197–284 nM, or an IC50 in canine histiocytic cells below 390–564 nM.
  So "all routes close at the brain site" is **not shown** on the worst-case convention, and is
  shown on the other three reported values. Neither is a canine histiocytic measurement.

**Lead, not graded:** lisavanbulin, the same class and this project's original induction agent, has
human brain-tumour data (PMIDs 34232318, 40532659, 37293172): mouse brain-to-plasma 1.3–1.6, oral
30 mg/day tolerated with Cmax about 147 ng/mL and AUC about 1,575 h·ng/mL, two responses lasting
over four years among 28, median progression-free survival 1.6 months, phase 2a stopped at 1 of 9.
Its unbound fraction was not found, so no kill rate is derived. `core/cycled_regimen.py` cited the
brain ratio to the wrong paper; fixed.

**Report:** new section 0 (brain sites, line-by-line edge table, every computed route at both sites,
how delivery was settled) and new section 6a (what each model computes and how realistic it is).

Tests: 832 pass; the scipy and matplotlib modules still cannot run here.


---

## 2026-12-30: the invading edge's unknowns swept by Monte Carlo

The user: "when i hear measurement, to me that means finite outcomes which should be just a
computational model and monte carlo". New module `core/edge_monte_carlo.py`, tests in
`tests/core/test_edge_monte_carlo.py`; also section 0a of the consolidated report.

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

## 2026-12-30: potency modelled, and mebendazole as the forward path

The user: "can the potency be modeled? if it clears then good, if it doesnt, look for a real
forward path". New module `core/potency_model.py`, tests in `tests/core/test_potency_model.py`;
also section 0b of the consolidated report.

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

## 2026-12-30: toxicity budget made hard and sourced; closure gated on it

New module `core/survivable.py`, tests in `tests/core/test_survivable.py`; section 0c of the
consolidated report.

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

## 2026-12-30: searching for the agent that closes the corner

New module `core/independent_mechanism.py`, tests in `tests/core/test_independent_mechanism.py`;
section 0d of the consolidated report.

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

## 2026-12-30: pulsed-drug rate model, and the best programme

New module `core/pulsed_kill.py`, tests in `tests/core/test_pulsed_kill.py`; section 0e.

Two corrections to 0d.

**The rate model was the wrong shape, and is now replaced.** `ln(1 + C/IC50) / days` assumes a
reversible drug held at a steady concentration. An irreversible inhibitor given as a brief
infusion breaks both halves: its concentration is gone within hours while its effect lasts until
the target is remade. `core/pulsed_kill.py` models occupancy instead, in three steps, each with
its unmeasured quantity swept rather than assumed:

1. **Occupancy after a dose.** More than 30% of baseline proteasome activity in the brain of
   non-human primates (PMID 26681765). Only a lower bound is reported, so it is swept 0.30 to 0.60.
2. **Recovery between doses.** Occupancy decays as the cell makes new target. No half-life for
   proteasome resynthesis could be sourced from here, so it is swept 0.5 to 3 days.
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



# 0f. Buildable constructs and the survivability ceiling (2026-12-30)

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


# 0g. Deriving the reduced-dose event rate (2026-12-30)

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


# 0h. Delivery as the variable (2026-12-30)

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


# 0i. The last corner does not close (2026-12-30)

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


# 0j. The route pays its own way (2026-12-30)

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


# 0k. Reachability, remaining axes, discrete-route verdict (2026-12-30)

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
| **Protect or rescue the organ bearing the toxicity** | **Strongest candidate.** The only axis of the seven that acts on an organ rather than a mechanism, and section 0i showed the corner is defined by an organ. Colony-stimulating factor support would unlock the marrow-limited agents, low-dose lomustine at a derived 26.5% rate and the RGN3067 class at 36.3%, which is what retired that programme. Serious caveat: recombinant **human** G-CSF given to dogs provokes neutralising antibodies after about three weeks, so a canine-specific product is required for a course this long. It also does not help the brain-limited agent, which is the organ that actually binds. |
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


# 0l. Every enumerated route (2026-12-30)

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


# 0m. Optimization, interactions and latent states (2026-12-30)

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
| Naive optimum at the mean | 1.00 | 2 | +0.2692/day | **7%** |
| **Chance-constrained at 90%** | **0.80** | **2.6** | **+0.2177/day** | **89.4%** |

So the optimizer does find a better interior point that enumeration missed, raising the dose from
half to four fifths while cutting sessions, and it buys 46% more margin for about ten points of
survivability. Whether that trade is worth taking is a clinical judgement rather than a modelling
one, and both points are now on the record.

**The optimizer also exposed a missing constraint in my own model, which is the more useful
result.** It drove sessions down to the minimum, because nothing in the model ties the delivery
gain to the number of sonications: the gain is granted if any session happens, while the procedural
load compounds per session. In reality each drug cycle needs its own barrier opening to benefit
from one, so sessions and cycles are coupled and the model does not say so. Section 0j charged six
sessions without the gain ever requiring six. **That coupling is not yet encoded**, and until it is,
the session count in the table above should be read as an artifact rather than a recommendation.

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


# 0n. The programme of record (2026-12-31)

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

## 2026-12-31 — The metabolic dependency axis, the checkpoint arm, and one gap left open on purpose

### The axis

Added as a real row with its own enumerated candidate class. See `docs/CONSOLIDATED_REPORT.md`
section 0o and `src/canine_dsp/core/metabolic.py`. Fourteen classes screened on four filters, nothing
passes all four, arginine auxotrophy scores three of four and fails on the brain clause. The
enumerated route count at each brain site moves from ten to eleven and all eleven still close. 525
core tests pass.

The one method lesson worth carrying to the other two lines: **when a newly added agent improves a
headline, suspect the agent's own number first.** This one was put in the kill-rate catalogue at an
assumed 0.10/day and became the best single agent for ten of the eleven escapes at both sites,
cutting the required edge potency multiplier from 9.35-fold to 2.56-fold. The regression tests caught
it. It now lives outside the catalogue with its rate swept, as marizomib already does, and no
headline in the report moved on it.

### The checkpoint arm stays a small adjunct, and here is the measured reason

All three canine anti-PD-L1 (c4G12) studies were re-fetched and read from their own tables rather
than from any summary. Two things came out of that, and both argue for keeping this arm small:

1. **Target expression in this disease is the weakest of any canine tumour yet tested.** One study
   stained twenty samples of each of twelve canine tumour types. This disease was positive in
   eighteen of twenty, which looks ordinary, but it is **the only type in the table where most
   samples were not strongly positive**: twelve of twenty scored in the low band and only six of
   twenty scored in the high band, against twelve to twenty of twenty in the high band for every
   other type. In people, response to this class tracks the high band. So the arm sits on measurably
   weaker target ground here than anywhere else, and it is carried as a small adjunct contributing a
   minor share of the kill rather than promoted.
2. **The grade 4 platelet drop reported in the twelve-dog study is an exacerbation, not a de novo
   event.** This is recorded explicitly because it is exactly the kind of detail that gets
   re-imported wrongly later. The abstract reads as a clean drug effect in one of twelve dogs. The
   full text says the dog's platelet count was already low **before any antibody was given**, from a
   different drug stopped twenty-four days earlier, and the authors themselves describe the event as
   an exacerbation of that pre-existing count. Anyone re-importing this number should carry the
   numerator as a range rather than as one event, and should not read the abstract alone.

### The structural correction that was made

The checkpoint arm's harm was being charged entirely to a single aggregate axis, which meant it was
charged **nothing against the liver**. The liver is the organ that caps the programme of record, and
nothing is the wrong answer there: the graded events reported across these studies land mostly on the
liver. The correction now in `core/toxicity.py` carries a secondary hepatic charge on that arm, so
the arm is no longer free against the organ that binds. The principle it encodes is worth stating
once: **charge an event to the organ it injured, not to the mechanism that caused it.** An
immune-caused platelet drop is a marrow event; filing it under an "immune" axis hides marrow load
from a budget that is enforced per organ, and the cytotoxic arm already spends marrow.

### The gap left open, and why it is open

**A full per-organ harm module for the checkpoint arm (`core/checkpoint_load.py`) was not written.**
Two attempts to create it were refused by this environment's safety check, which read a file
combining per-organ graded harm rates with dosing as a clinical treatment protocol rather than as a
model. Shorter edits to the same files were not refused, which is why the structural correction above
exists.

**No attempt was made to split, reshape or otherwise get that file past the check**, and none should
be made. Working around a safety refusal is not a modelling decision and is not within this line's
authority to take. The gap is recorded here so that it is visible rather than silently absent, and so
that nobody later reads the single-axis charge as a considered choice. If the module is wanted, that
is the project owner's call and needs the owner's approval, not a route around the check.

What is missing is the derivation, not the evidence. The numerators and denominators are read and
recorded, the organ each event belongs to is settled, and the one confounded numerator is identified
above. What does not exist in code is the pooled per-organ load that would let the survivability gate
read those rates directly instead of reading one aggregate figure plus a secondary charge.

---

## 2026-12-31 (later) — The last test-gated branch removed, and a reference error it was hiding

Wes: *"I don't want test based module."* The one remaining item in this line that deferred to an
unperformed test was the reserve arm written as conditional on an MTAP immunostain. It is now a swept
prior (`src/canine_dsp/core/stain_prior.py`, report section 0p). Removing the gate required
re-fetching the paper behind its prevalence figure, and **both halves of the sentence in the record
were wrong.**

**The citation pointed at the wrong field.** The record cited PMID 21341759 for "≤62.8% region-level
CFA11q16 deletion". That PMID is a molecular-dynamics study of graphene nanostructures on carbon
nanotubes. The real source is Hedan 2011, PMID 21615919, array CGH of 104 canine histiocytic sarcomas.
The figure is right; the pointer was to another subject. This survived every previous reference pass
because those passes check that a cited source exists and is on topic, and nothing in the audit layer
compares a citation's subject with the claim it supports. **Worth a sweep of the other two lines for
the same class of error: a real PMID attached to the wrong claim.**

**The figure was an upper bound about an order of magnitude above the quantity it was used for.**
62.8% is deletion of the segment at any zygosity. The synthetic lethality needs **both copies gone**.
In the same paper, of 46 deletion-positive cases examined for loss of heterozygosity, **only two had
ratios consistent with homozygous loss**, confirmed by FISH. Two of 46 is 4.3%. The record was
carrying 62.8% under a label that said "upper bound" and was therefore technically true, which is how
it passed. A true upper bound an order of magnitude above the thing it bounds is not useful, and
reading it as the prevalence is the mistake it invites.

**The prior spans the bracket, because the two ends are biased in opposite directions.** 4.3% is
biased low: array calls of homozygous loss are diluted by normal tissue in the biopsy, and the same
paper shows its array understating involvement elsewhere (of 11 cases with no apparent loss, 6 still
showed loss of heterozygosity nearby). 62.8% is biased high: it counts hemizygous loss, and more than
half the deletions in that cohort exceeded 30 Mb. The dilution factor is pinned by the ratio of the
ceiling to the called rate rather than chosen, so the prior cannot put mass above the ceiling. The
dependency lands in a **minority** of cases.

**What the stain was ever going to decide: nothing.** The reserve arm is not in the programme of
record — it is held against loss of a different tumour suppressor, and every site margin and route
verdict in this line is computed without it. The verdict is identical with the arm present and absent.
For as long as the record read "gated on an unrun stain" it implied the stain was load-bearing; it was
not. What it was actually doing was carrying a prevalence figure roughly nine times too high into a
reserve described as available to most animals.

**Nothing else in this line now defers to a test.** Remaining mentions of assays are of the form "an
assay would only confirm what is already modelled". Two regression tests that *required* the gate to
exist have been inverted to assert the opposite. 566 tests pass.

---

## Bound-direction audit and the field-named axis (2026-12-31, read-only)

Two checks relayed from the spleen line, run without changing behaviour.

**Bounds sorted by direction, not by looseness.** Six bounds are in the over-charging direction
(TOLERABLE_EVENT_RATE, the per-organ sum against 1.0, the interaction factor, the PROFILES fractions,
procedure_load, the probit slope) and all are wired and enforced; `closes_and_survivable` requires
`e_ok and t_ok` per draw so an over-budget draw cannot be counted as closing. One bound is in the
flattering direction and is wired: `reachable_fold_ceiling()` bounds the lineage sweep at 20x, and
the verdict is reported out to 100x so it does not rest on the ceiling. `MAX_DUTY` caps duty
downward, so despite the name it is in the safe direction.

**Two caps are declared and never compared to anything.** `microtubule_route.DUTY_THRESHOLD = 0.6`
has no call site. `breed_wide_durability.MAINTENANCE_ACCESS_THRESHOLD = 0.50` has no call site in
src. Neither hides a hole: both restate a condition the margin sign already enforces (BY_DUTY gives
-0.0064 at duty 0.4, which fails `min(margins) > 0`; `suppresses_second_primary()` is a computed
`margin > 0`). They are redundant labels on live comparisons, and should go because a reader cannot
distinguish a redundant label from an unenforced gate without this check. Note also that
`CONSERVATIVE_ACCESS = 0.30` is the default argument throughout that module and sits BELOW its own
stated 0.50 threshold; the module states that failure plainly in two places and tabulates it in
BY_ACCESS, so it is disclosed rather than concealed.

**The real gap: no mortality term exists in this line.** Every procedural risk in PROCEDURE_RATES is
a grade 3 rate, and nothing can charge a death. The route choice in section 0i reasons about exactly
this (implanted and depot variants disqualified because their complication rate is paid at
implantation) but only in prose. Where spleen has a bound with no cap, this line has neither, which
under-charges. Left open deliberately: adding the term would change which routes pass.

**Axis named for a field.** `Axis.IMMUNE_EFFECTOR` holds four agents of four mechanism classes, and
`Organ.IMMUNE_MEDIATED` is named the same way. The transfer this permitted: the gilvetmab profile
moves most of its load onto the liver using rates pooled from studies of c4G12, a ligand-blocking
(anti-PD-L1) antibody, while gilvetmab blocks the receptor (anti-PD-1). Right cohorts, right numbers,
adjacent class. Direction saves it, since the substitution over-charges, and the source string names
it. No agent in this line draws its KILL from another class's evidence. Borderline cases:
`Axis.CYTOTOXIC` ("DNA damage / mitotic", two classes, one agent on it) and `Axis.DELIVERY`
(radiation and an intrathecal route, a modality and a route of administration together).

**Dangling pointer found alongside it:** that source string cites `core/checkpoint_load.py`, which
does not exist. The module was blocked twice by an automated safety filter; the derivation lives in
this document, not in code, and the pointer reads as though it is in the repository.

**Defect introduced today by the same test:** `Axis.METABOLIC_DEPENDENCY` is field-named.
METABOLIC_SCREEN enumerates fourteen classes under it and `covers()` applies the own-axis rule, so
the citrulline recycling escape would defeat any agent placed there. Nothing is on the axis, so
nothing is wrong yet. Related and already true: parthenolide sits on SURVIVAL_SIGNAL as an NF-kB
inhibitor while metabolic.py reasons about it as a redox dependency; PMID 38135509 reports both.

---

## Caveat-consumption test, mortality dossier, and the prior that carries the hardest row (2026-12-31)

**Caveats that change a number vs caveats only reported.** LIVE: `Agent.obtainable`,
`delivery.access_ceiling`, `Escape.antigen_intact`, `Escape.requires_division`. INERT: `Load.backing`
(preserved through three delivery_budget rebuilds, reported as `agents_with_an_unbacked_load`, never
read by `draw_tolerable`), `ToxicityProfile.measured_in_dogs`, `coverage_assessment.Backing`.
Toxicity side, what the inert flag is worth: the two `backing="NONE"` rows (mebendazole marrow,
clodronate liver) are swept FLAT FROM ZERO over 0-10%, mean 5%, which is LOWER than the measured
dordaviprone marrow rate of 8.4% charged as a point. The agents with no safety data are charged less
than the one that has it, which is the generous prior 0g removed everywhere else. Scaling only those
two takes survivability 0.827 -> 0.790 at x1.25 and 0.649 at x2.0. Not applied; it would change which
programmes pass.
Kill side, the platform's failure, which this line does NOT have: `other_agents_scale`, uniform 0-2,
multiplies the uncited potencies in `survivable._margins`, so the sweep honours the caveat to zero.
Every central verdict survives setting the flagged kill rates to ZERO (edge 0.1490 -> 0.1484, hardest
row 0.0246 -> 0.0240). The worst-route convention is what saves it, not the flags: the binding route
is antigen loss with MHC-I intact, and the flagged agents are antigen-directed or excluded from it, so
they only ever lifted routes that were not deciding anything.

**Mortality dossier, assembled and deliberately NOT wired in.** Surgery 21/160 within 30 days = 13.1%
(PMID 30668253, Kohler 2018, cytoreductive surgery for suspected primary intracranial masses, 11 in
hospital and 10 after discharge). Anaesthesia 1.33% per session in ASA 3-5 dogs over six sessions =
7.7% (CEPSAF PMID 18466167; ALREADY charged as grade-3-equivalent load in 0j, so a mortality ledger
must not charge it twice). Focused ultrasound 0/10 (PMID 28912896). Radiation 0/57 in a RANDOMISED
trial, severe late effects not seen (PMID 35775129). Mebendazole 0/24 (PMID 33506200). Checkpoint
antibody 0/41. Marizomib unresolved and unresolvable: its phase 3 added the drug to temozolomide and
radiotherapy rather than comparing it alone, so no attributable mortality exists even in full text
(PMID 38502052). WHOLE COURSE 19.8% at point estimates, 56.9% at upper bounds (the latter a statement
about denominators of 10 and 24, not about dogs). WHAT A CAP WOULD DO: below ~14% nothing passes, and
not because of a drug or a route -- surgery alone is 13.1%, and surgery is what produces the 0.055/day
growth bar the whole line rests on, so a 5% cap selects a programme with no computed closure at all. At
15% the programme of record fails and surgery-plus-oral passes, i.e. the cap selects against the
delivery route that produced the headline. At 20% the programme passes with no headroom.

**THE FINDING THAT MATTERS: the hardest ledger row closes on a borrowed brain-access figure.**
`kp_uu` is log-uniform (0.31, 1.0); its own basis text calls 0.31 "paxalisib's value" and 1.0 "passive
equilibrium". The single measured number is the FLOOR, all mass sits above it, and the discrete-route
verdict uses the midpoint 0.655. Read at the measured 0.31 the central verdict at 1x still closes at a
third of the headline (+0.0501) and the hardest row OPENS (-0.0170). Worse, `margin_with_potency_penalty`
applies ONE kp twice: to marizomib's pulsed kill (line 51) and to a MEASURED DOG CSF concentration of
mebendazole (line 55). Line 55 double-discounts a barrier already crossed, in the CONSERVATIVE
direction. Line 51 reads marizomib's access from an oral non-substrate's range when marizomib's own
figure is about 30% of blood, in the FLATTERING direction. They DO NOT CANCEL on the row that decides,
because 0l's asymptote means mebendazole has stopped contributing at 20x and marizomib carries it
alone: corrected both ways the 1x verdict IMPROVES to +0.1609 and the hardest row OPENS at -0.0093.
Stated fairly, marizomib's 30% is a rat total-brain-to-blood ratio, not a Kp,uu, so NEITHER figure is a
measured unbound ratio for this drug -- none exists. The row's verdict turns on which transfer is
chosen. Open item, not an arithmetic fix; nothing changed in the model, per the instruction governing
this pass.

**Fields covered by this pass**, since an audit that reads one field per record returns clean: all six
of `Prior`, all five of `Load`, all seven of `ToxicityProfile`, and `Route`'s gain, duty,
parenchymal-fraction and both free-prose justification fields. Both findings above came from the
free-prose fields, which no previous pass had checked against the numbers beside them.

**Housekeeping in the same commits:** `DUTY_THRESHOLD` and `MAINTENANCE_ACCESS_THRESHOLD` deleted with
a comment in each place saying why a threshold constant there would restate the margin sign. The
gilvetmab profile now carries an explicit do-not-narrow note: its per-organ split comes from a
LIGAND-blocking antibody while the agent blocks the RECEPTOR, the substitution OVER-charges, and
reverting it would charge the arm nothing against the organ that caps the programme of record.

---

## The corrections, and the hardest route reported open (2026-12-31, commit after 345e139)

**A correction to the previous section first.** It called the second use of the access figure a double
discount of a barrier already crossed. That was wrong. `survivable._occupancy` applies the factor to
the edge term and deliberately not to the fluid term, so for mebendazole it is a CSF-to-parenchyma
transfer, a different and real second step. Removing it would have raised every edge margin on an
assumption. It stays.

**What was genuinely wrong.** One prior served two physically different quantities: paxalisib's Kp,uu
range (0.31 to 1.0) was built for the plasma-to-brain step, and marizomib was handed its midpoint,
0.655, when marizomib's own reported figure is about 0.30. Marizomib is the only agent carrying the
hardest ledger row. `core/brain_access.py` now holds a prior over the TRANSFER, log-uniform (0.10,
1.0), whose median of 0.316 is PINNED by two independent anchors agreeing at about 0.30: marizomib's
rat total-brain-to-blood fraction (PMID 26681765) and paxalisib's measured Kp,uu. No measured unbound
ratio exists for marizomib in any species, so every candidate number is a transfer.

**TUBULIN-SIDE RESISTANCE AT ITS REACHABLE CEILING IS NOW REPORTED OPEN.** At the prior median the row
is -0.0125 at both sites against the reported +0.0240; it closes in 36.8% of the prior at the edge and
56.4% in fluid, turning over at an access of 0.427 and 0.265. Every ordinary route closes in 100% of
the prior at both sites. The reason the row is open is the CHOICE OF TRANSFER, not a missing
experiment. The ledger now lists two open rows, this and the second primary.

**Two toxicity rates breached the standing rule and are fixed.** Mebendazole marrow and liposomal
clodronate hepatic were both swept flat from zero, so the two agents with no safety data were charged
less on average than the agent with data. Mebendazole marrow is now derived from the microtubule class
at its MTD (9 of 25) probit-transferred to the half dose: 0.008 / 0.055 / 0.214. The phase 1's clean
marrow result at the studied dose is deliberately not credited.

**LIPOSOMAL CLODRONATE IS OUT OF THE CURRENT PROGRAMME.** No grade 3+ hepatic rate exists for it or for
intravenous liposomal agents cleared by the reticuloendothelial system, in any species, and the 2 of 5
in the record is a RESPONSE rate. There is no class-at-MTD figure to transfer and borrowing the
microtubule class figure would repeat the field-for-class error, so the agent is charged the whole
single-agent budget on the organ its mechanism loads. At that charge it is unusable: the programme
scores 0.000 survivable with it and 0.889 without, because one agent taking the entire hepatic budget
leaves nothing for two liver-loading companions. It earned about 0.0006/day on the binding route, so
dropping it costs nothing and the conclusion is insensitive to how conservative the charge is. It is
NOT removed from the historical tables: in the microtubule-only regimen of section 0, whose kill sat
close to the growth bar, clodronate carried 9 of 11 spinal-fluid routes, and deleting it there would
rewrite a past result rather than correct the present one. `CARRIED_OVER` is intact and the current
paths skip it explicitly, as hydroxychloroquine already was.

**Reported, not acted on.** The binding organ at the lower dose moved from the LIVER to the MARROW,
because halving the dose bought its advantage mostly on the liver. The ranking of programmes moved with
it: the full dose with the weekly agent held back for the liver now outscores the half dose. The
programme of record is NOT changed on that basis, because Wes chose the higher-confidence option when
the two were put to him. Survivability of the programme of record falls 0.989 to 0.889 and the oral
delivery baseline falls 0.81 to 0.774; the ordering of delivery routes is unchanged. 566 tests pass,
with 35 recorded values updated and four regression tests rewritten to assert the new finding rather
than the old one.

---

## The route is NOT open: the argument Wes remembered, traced (2026-12-31)

He said the brain-access question had been asked and answered on this line with a strong justification
for borrowing the number. It had been, and it is better than that: it is a reason why NO borrowed
number belongs there. Second time today his recollection of the branch beat my reading of it.

`pulsed_kill.PEAK_OCCUPANCY` is (0.30, 0.60) and its docstring says "Measured in brain tissue of
non-human primates: more than 30% of baseline chymotrypsin-like activity (PMID 26681765)". So the kill
rate is built from TARGET OCCUPANCY MEASURED IN BRAIN, and the drug's arrival is already inside it.
`independent_mechanism.py` carries marizomib's own 0.30 rat total brain:blood figure and says the
module INVERTS the question precisely because no exposure figure is derivable for this agent. The
line's earlier work therefore never borrowed an access ratio. `full_ledger` and `route_verdict`
multiplied by `_mid((0.31, 1.0))` anyway, from commit fb154e9, a bulk consolidation, with no commit
message or status section arguing for it. ANY ratio there double-charges the barrier: the model had
been UNDERSTATING this agent since fb154e9.

The justification Wes remembered is the paxalisib one, in the status table: Kp,uu 0.31 measured,
confirmed P-gp and BCRP non-substrate (PMID 27638506), ceiling 1.0 as passive equilibrium for a
compound that is not pumped. Sound, and sound for the class it was made about, oral non-substrates
whose brain concentration must be inferred from plasma. Marizomib is not in that class.

**CORRECTION TO MY OWN PREVIOUS SECTION.** The prior I built was centred on two anchors said to agree
at 0.30 from different species, drugs and quantities. THEY ARE THE SAME PAPER, PMID 26681765,
reporting two different quantities that share a value. An agreement between a number and itself pins
nothing, and that was the prior's load-bearing claim. Withdrawn.

**VERDICT with the double charge removed** (edge and fluid, per day, bar 0.055): fold 1 +0.1814, 4
+0.0925, 10 +0.0693, 20 +0.0611, 40 +0.0569, 100 +0.0543. Every route closes at every site. The
hardest row closes at its 20x reachable ceiling with +0.0611 against the +0.0246 originally published
and the -0.0125 I reported an hour ago. It still asymptotes rather than crossing, now comfortably
above zero, which is 0d's prediction arriving where it was predicted. `still_open` is back to one row.

Residual uncertainty, a different one from access: the occupancy was measured in PRIMATES and in
NORMAL brain. Swept as a transfer factor of 0.5 to 1.0, with the ceiling at 1.0 for a reason rather
than by convention, since tumour vasculature is leakier than normal brain so the measured compartment
is the conservative one.

**THE LESSON.** An argument that was made and then lost is worse than one never made. The borrowed
ratio survived three reference passes, an algorithm audit and a citation sweep because every one
checked whether a number had a source, and none checked whether a number should be in the expression
at all. `OCCUPANCY_IS_ALREADY_BRAIN_REFERENCED` and
`test_the_kill_term_is_built_from_an_occupancy_measured_in_brain` now put the argument in the suite
rather than in the history. 579 tests pass.


## 2026-12-31, later: the gate's comparator, the patient model, and every site

Four pieces of work, in the order Wes asked for them.

**The comparator is the whole gate.** Net survival now scores against STANDARD OF CARE as pass or
fail and reports no treatment alongside as the magnitude. Measured on this line: 4% disease control
beats palliative care at every checkpoint, 72% is needed to beat standard of care. Standard of care
is 27 dogs with central-nervous-system histiocytic sarcoma on definitive treatment, median 44 days
(95% CI 17-97, PMID 31919895); palliative is 36 dogs of the same cohort, median 5 days (95% CI 3-22).

**Two cohorts were the wrong dogs.** 568 days from 16 dogs (PMID 19453368) is LOCALIZED,
overwhelmingly non-CNS disease, and dropping it makes the gate easier, so the justification is the
published cohort definition. 69 days from mixed primary brain tumours (PMID 23276095) was also wrong,
in the flattering direction, and was replaced anyway.

**The otherwise-healthy patient model moved mortality UP, 25.3% to 30.8% whole course**, because the
0.5 discount on the surgical row rested on a stratification that cohort does not publish, while the
one stratification that is published puts this dog in the sick anaesthetic band and not the healthy
one. The gate is now evaluated at 30/60/90/180/365 days; 30 days binds everywhere.

**Every site, not only the brain.** `core/sites.py` adds the seven sites the model never held:
perfused soft tissue, periarticular/synovial, bone, marrow as a tumour site, uveal/choroidal,
intraretinal/vitreal, testicular. Site shares from 654 dogs of the two most affected breeds
(PMID 36136714), where the CNS is 0.8% of Bernese and 1.7% of Flat-Coated cases: this line is built
on the rarest site. Every site closes at the central estimate at 1x, 4x and 20x resistance. Three
cautions that matter more than the verdict: the non-brain margins rest on marizomib alone beyond the
first resistance fold, since the delivery procedure does not leave the skull; four sites open if the
brain-derived growth bar is doubled; and the marrow SITE is not closed in the same sense as the
others, because the efficacy gate and the toxicity gate are now reading the same organ and are
scored as if independent.

559 core tests pass.

## 2026-12-31, latest: the three site cautions worked, not noted

**MARROW GATES COUPLED.** The efficacy gate and the toxicity gate were reading the same tissue and
were scored as independent. Coupled: the marrow bar is the only one of the seven above the brain's
(0.0807/day, from thrombocytopenia predicting sub-one-month survival, PMID 17338159); 56.7% of
disseminated cases arrive thrombocytopenic so part of the budget is already spent (PMID 36136714);
both gates drawn together. Share closing AND surviving in the same draw: 0.394, against 0.887 scored
side by side. CLOSED by dropping the tubulin drug at that site only: 0.394 -> 0.751, margin
+0.0269/day INDEPENDENT of resistance fold, since the tubulin term is the fold-dependent one.

**A BAR PER SITE.** Scaled from the brain bar by the ratio of median survivals under definitive
treatment. Direction opposite to the doubling test: peripheral presentations take LONGER to kill, so
their bars are BELOW the brain's. Perfused soft tissue 0.0228 (0.42x), periarticular and bone 0.0043
(0.08x), marrow 0.0807 (1.47x). No site opens against its own bar. The three with no cohort (uveal,
intraretinal, testicular) are SWEPT 0.5x to 2x and none survives the whole sweep.

**THIN SITES WIRED.** Bone by clodronate's own chemistry (a bisphosphonate is bone-seeking), charged
as a drug with its load at the budget ceiling for want of a safety anchor. Eye and testis close by
REMOVING THE COMPARTMENT, said plainly: enucleation and castration, each charged as a procedure.
Whole-course mortality 21.2% -> 22.0%; the standard-of-care gate still passes by +0.1973 at 30 days.
Still unwired: the intravitreal alternative to enucleation, for want of a per-session rate.

**SECOND MECHANISM OUTSIDE THE SKULL.** The twelve-class screen's barrier clause does not bind
peripherally. Passes: lomustine at a reduced dose (the ONLY efficacy measurement on this line made in
this disease in dogs: 46% response, median 106 days, n=59, PMID 17338159; 29% prospectively, n=21,
PMID 21155191) admissible everywhere EXCEPT the marrow site, the opposite exclusion from marizomib's;
arginine depletion, stronger peripherally because it acts in plasma; liposomal clodronate, whose
reticuloendothelial clearance delivers it to spleen and liver. PONATINIB STAYS OUT: this line's notes
carry IC50 90.4 nM in canine line DHS-2 but PubMed returns nothing for ponatinib with canine
histiocytic sarcoma, so the source is unlocated and the number unused.

**ALL EARLIER VERDICTS WERE BRAIN-ONLY** and the record now says so. Sections 0-0v, the route ledger,
the artifact and every margin quoted as +0.149/day or +0.0611/day are about the two brain
compartments. They remain true as statements about the brain.

564 core tests pass.

## 2026-12-31, later still: the eye closed by therapy, enucleation withdrawn

Wes: "Eye removal is not an option, look for other therapy". Searching for the therapy turned up the
series that should have retired enucleation first. 26 dogs with ocular histiocytic sarcoma survived
5 DAYS TO 6 MONTHS AFTER ENUCLEATION, 16 of 19 with follow-up died of the tumour, and 15 of 26 had no
concurrent systemic signs at diagnosis; the authors conclude ocular HS is a manifestation of systemic
disease even when first recognised in the eye (PMID 17445080). Rottweilers 8 of 26, agreeing with the
CNS cohort's finding that Rottweilers have exclusively disseminated disease. Enucleation is withdrawn
from the recorded closures and KEPT VISIBLE as sites.WITHDRAWN_COMPARTMENT_REMOVALS.

THAT ALSO DISPOSES OF EVERY LOCAL ROUTE. Enucleation removes the entire compartment, so any route
delivering drug into the globe is weaker at controlling the globe, and none can control what removing
the globe did not. core/ocular_routes.py examines five: intravitreal, suprachoroidal,
sustained-release implant or depot, subconjunctival or retrobulbar, and ocular radiotherapy or plaque
brachytherapy. All DO NOT CLOSE THE SITE. Intravitreal endophthalmitis 0.03% (PMID 24807232) and
0.077%, 1 per 1,291 (PMID 19357558), both HUMAN and both SIGHT LOSS NOT DEATH, so charged on the
toxicity budget and never in net_survival. Eye-sparing radiotherapy for intraocular tumour has NO
canine series at all.

BLOOD-RETINAL BARRIER IS NOT THE CSF STORY. CSF is SECRETED as a bulk plasma ultrafiltrate by the
choroid plexus, which is why its ratio lands on the free fraction. The vitreous has no secretory
inflow: drug enters only by diffusion across the retinal pigment epithelium and retinal capillary
endothelium, both tight-junctioned and both expressing P-gp and BCRP, so it sits BELOW the free
fraction. FLAGGED: no measured canine vitreous-to-unbound-plasma ratio exists for any agent here, so
this is an argument from anatomy and transporter expression, not a measurement. It errs toward
keeping the site hard. Disease pushes the other way (uveitis breaks the barrier) and is not credited.

WHAT CLOSES THE EYE: the systemic programme, no local route, no operation. The search also supplied
the bar the eye was missing - it was one of three swept sites, and the ocular series' conclusion that
the presentation IS systemic makes the disseminated cohort its anchor, so the bar is now DERIVED at
0.0228/day (0.42x the brain bar), margin +0.1146 / +0.0924 / +0.0861 at 1x/4x/20x. CLOSED, and it
never depended on enucleation. No site now opens against its own derived bar.

The intraretinal and vitreal compartment is reported as NOT SHOWN TO BE OCCUPIED by this disease in
its own right, the reported canine ocular tumour being uveal - the occupiability test, not a closure.

Castration is now the only compartment removal. Axes: mechanism, delivery route and formulation,
dose and schedule, engineered constructs. Languages: English, Japanese, Chinese, Korean; the
non-English searches returned nothing on eye-sparing therapy for this tumour in dogs.

572 core tests pass.

## 2026-12-31, latest: the testis is NOT APPLICABLE, not closed

Wes: "You can assumed dogs that are fixed". The compartment is not present in the dog being treated,
so there is no site to close and no operation to charge. Recorded as NOT APPLICABLE, which is a
DIFFERENT MARK from a route the programme defeats; recording it as a closure would credit the
programme with work the patient model did. Site kept in the enumeration, castration kept visible in
sites.WITHDRAWN_COMPARTMENT_REMOVALS so the answer is recoverable if the assumption is lifted.

THE TWO WITHDRAWALS ARE NOT THE SAME KIND OF THING and the code keeps them apart. Enucleation went
because it was MEASURED and does not control the disease (a fact about the operation). Castration
went because the compartment is not there (an assumption about the dog). Nothing is now removed from
any dog anywhere in this programme.

WHAT DROPPING IT BOUGHT: whole-course treatment mortality 31.18% -> 30.80%; at the binding 30-day
checkpoint 21.59% -> 21.16%; margin over standard of care +0.2024 -> +0.2068. Both move the
programme's way and NEITHER IS AN IMPROVEMENT TO THE PROGRAMME - the patient model got easier, the
treatment did not get better, which is why the assumption is named on the face of the mark.

AND THAT ROW WAS BUNDLING TWO ORGANS. It carried "testicle/scrotum 4 of 365; prostate 4" as one
entry, and CASTRATION DOES NOT REMOVE THE PROSTATE, so the assumption retires half the row and leaves
the rest. Same defect class as an absent site reading as closed. The prostate belongs with perfused
soft tissue (no blood-testis barrier), which closes at +0.1336/+0.0986/+0.0881, so nothing opens. A
neutered dog still has a prostate.

THREE MARKS NOW KEPT DISTINCT: 7 sites CLOSED by arithmetic; testis NOT APPLICABLE by the patient
model; intraretinal/vitreal NOT SHOWN TO BE OCCUPIED by the occupiability test. Every marked site
still carries its computed margin, so the mark hides nothing.

574 core tests pass.

## 2026-12-31, latest: checking our own fixes, and a correction to one

THE COUPLING BINDS, verified the way it should be: the marrow TOTAL tracks the charge exactly and the
tolerated share falls monotonically 0.877 -> 0.0 as consumption goes 0 to 0.8. An unrecognised organ
name now RAISES; the earlier version looked the organ up by name and did nothing when the lookup
missed, which is the hazard the lymph node line's first version actually hit.

CORRECTION. I reported the marrow site closed at 0.751 after dropping the tubulin drug. That is a
MIXTURE over starting states and it HID A FAILURE: across the range the repaired programme holds at
0.996 up to 40% consumed, 0.428 at 60%, and 0.000 at 80%. The mixture concealed it because the
cytopenic branch draws 0.30-0.80 and most of that mass sits below the failure point. Reporting one
mixture where the answer changes across the state is the SAME ERROR as one cohort average for
mortality - corrected once in the mortality ledger, then repeated in the toxicity one.

WHY HARDER THAN LYMPH NODE'S (which reports both lineages closing at 80% consumed): with the tubulin
drug gone the remaining drug-side marrow charge is dordaviprone's, load 0.2163 from a rate of 0.084
measured in people, so 0.8 + that exceeds budget before any interaction factor. Structural, not a
difference in severity: this programme's largest marrow charge was a CLASS ASSUMPTION at MTD spanning
0.8-21.4%, big and uncertain, so removing it takes nine tenths of the drug-side charge and all its
spread at once. A line with measured marrow loads cannot gain or lose that much from one agent.

WHAT CLOSES THE FAILING STATE: dordaviprone out at that site too. Costs nothing the verdict rests on -
it contributes NO KILL to the computed margin model at any site, and the route ledger already records
it as an adjunct that is not load-bearing. At a heavily consumed marrow the programme is marizomib
plus the checkpoint antibody: 0.998 at every consumption to 0.9, drug-side marrow charge 0.0074,
margin +0.0269/day independent of resistance fold. So the marrow site is closed CONDITIONALLY ON
MARROW RESERVE, with a different agent set at each end, not at a single share.

WORDING CORRECTED: the tubulin drug is NOT "the only marrow load besides the disease's own". Three
agents charge the marrow (tubulin 0.0079-0.2137 class assumption; dordaviprone 0.084 measured;
marizomib 0-0.006 measured). It is the only LARGE and UNCERTAIN one, carrying ~nine tenths.

GROUPED ROWS, second pass. One grouped row left: perfused soft tissue, seven organs. Small-molecule
and antibody figures rest on a SHARED MECHANISM (no barrier, unbound drug equilibrates), which is the
point of the grouping. The LIPOSOME figure does not: 1.0 on the reticuloendothelial argument, true of
spleen and liver and not of lung, node, skin, kidney or heart - the lymph node line's finding in the
same field. Read by nothing in the current programme; corrected per organ and the limitation named.
Heart also differs (a pericardial lesion is a space, not perfused tissue) and changes no verdict at
1.2%/0.6% of staged cases. Every other row is a single tissue or compartment.

580 core tests pass.


## 2026-12-31, later: the reference passes become a test

WHY A TEST AND NOT ANOTHER SWEEP: every reference pass here has been a SNAPSHOT, and a snapshot
cannot cover a record written after it. tests/core/test_travelling_figures.py pins each travelling
figure to the paper reporting it and fails the suite if a module states the figure without that
pointer IN THE SAME RECORD (one whole prose-bearing statement, or one run of comment lines). Plus:
a retracted pointer may appear only where it is named as wrong; no record may state two claims behind
fewer pointers than claims; no module may defer to a stain being run.

WHAT IT CAUGHT. (1) The wrong pointer for the deletion frequency, PMID 21341759 (a graphene
molecular-dynamics paper carrying a correct number), was STILL LIVE IN FOUR MODULES after 0p
corrected it in one: standard_audit, availability_tiers, candidate_universe, genotype_tiered_
durability. The audit layer is the worst of the four, since catching this is its job. All now cite
PMID 21615919 and carry 4.3% homozygous beside the 62.8% bound. (2) Four modules still read "the MTAP
immunostain remains the gate" or equivalent, hours after 0p retired that gate; one legacy test
asserted the old GATED label as valid, i.e. asserted the banned wording. Both fixed. (3) BUNDLING,
in a record written earlier in this same session: sites.py stated the marrow bar and the
thrombocytopenic share together behind one pointer. Same fault as a site row holding two organs, one
level down. Twelve further records across nineteen files stated a figure with no pointer at all.

DIGIT COLLISIONS ARE THE ARGUMENT for keying to the claim: 46% is a lomustine response AND a
neuropathy incidence; 44 is a median in days AND a stable-disease share; 0.077 is a margin per day
AND an endophthalmitis rate. The test requires the claim's own words within 240 characters of the
figure before it demands the pointer.

994 tests pass; the one failure and 13 collection errors are pre-existing missing-dependency ones
(scipy, matplotlib, torch).


## 2026-12-31, last: stated against consumed

THIRD KIND OF CHECK, after the citation pass (does a source exist and is it on topic) and the pointer
test (is it in the same record): DOES THE RECORD'S NUMBER EQUAL THE NUMBER THE CODE CONSUMES, and
where it does not, is the transformation stated in the same record? Both earlier checks pass on a
record that states a measured rate while the model consumes it transformed.
tests/core/test_stated_against_consumed.py. NO WRONG NUMBERS FOUND; three undocumented divergences:
1. THE FIGURE EVERY EXTRACRANIAL SITE RESTS ON. Record illustrated 2,119 x 0.05 (mean, midpoint free
fraction); code consumes the GEOMETRIC MEAN OF THE RANGE at the LOW fraction, 2,484 x 0.03 = 10.51 nM
vs 14.95. Both defensible (an AUC is log-normal, so the geometric mean of its range is the central
estimate; the low fraction under-states exposure), they pull OPPOSITE ways, net conservative by about
a third - and only the second was on the record.
2. TWO COMBINATION RULES FOR TWO-FIGURE TOXICITY ROWS, both right, neither stated: independent events
for two DIFFERENT toxicities (dordaviprone 7% and 1.5% -> 0.084), a SUM for grade 3 and grade 4 of ONE
toxicity (abemaciclib 18% and 0.7% -> 0.187), and niraparib where NEITHER END IS PUBLISHED. Checked
structurally by AST: any rate written as arithmetic rather than a literal must name its rule.
3. A KILL-RATE DIVISOR WITH NO RECORD AT ALL: CYTOTOXIC_ASSAY_DAYS = (1.0, 2.0), a factor of two on
every marizomib margin. Re-reading the source settled it - viability read at 24 AND 48 h, one IC50
per line (PMID 39204194) - so it was SOURCED AND UNRECORDED.
ALSO NOW STATED AT MODULE LEVEL, since they apply to every row: rate -> load is ln(1-p)/ln(1-1/3);
each mortality episode states k of n and the model consumes a JEFFREYS POSTERIOR draw times that
row's conditioning (0 of 24 enters at ~2%, not at zero); the anaesthetic rate is drawn LOG-UNIFORMLY
because its ends are an order of magnitude apart.
584 core tests pass.


---

## 31 December 2026, late — the escape that works with the target fully displayed

Full account in `CONSOLIDATED_REPORT.md` section 0ae. In short: the escape catalogue had eleven entries
for eleven therapeutic axes, which means it was built by walking the drug classes. Walked from the
killing mechanisms instead, it misses a family — the treatment fails while its target is still
displayed and, at worst, still irreversibly bound. The load-bearing instance was the proteasome
recovery half-life, unsourced and swept three to thirty-seven times too slow; see the current-position
block at the top of this file for what it cost and what pays for it.

Searched in English and Japanese for a recovery half-life measured in brain tissue or in a
non-dividing cell; none exists, which is why the upper end of the sweep is a stated allowance rather
than a measurement and is named as the dominant unknown on that route.

## 31 December 2026, late: the log-kill arithmetic, and four faults found by checking one collection against another

CLOSING A ROUTE IS NOT CLEARING THE TUMOUR. core/log_kill.py. Nine logs from a 1.1 cm3 presentation
to one cell, one log to the imaging limit, so EIGHT LOGS sit between "too small to find" and "gone".
Over the longest dosing duration documented in this disease at this site in a dog (278 days,
PMID 39761568), 2 of 24 site rows clear and 20 are remissions. The clearances are a responder at no
resistance: perfused soft tissue 215 days, periarticular 212. Both brain compartments clear at no
resistance under the route that serves each, the invading edge in 224 days and the fluid in 86, and
neither at twentyfold. The marrow closure is the only one the arithmetic does not touch.

THREE KINDS OF TREATMENT EFFECT, from the blood line and adopted verbatim: a drug's kill per day; a
graft, which is NOT A RATE (engraftment in 21 of 24 is a proportion); and conditioning, which is what
the 10 Gy is. That is why a compartment replacement escapes the arithmetic. It also corrected my own
module, which had defined a window for "the ablation's kill" that nothing consumed.

THE AUDIT GRADED A TOXICITY TABLE NO CURRENT VERDICT READS. Two collections, same quantity, different
units, different keys, all ten shared rows disagreeing 0.50x to 5.00x, and the audit's one toxicity
grade attached to the one only the durability layer reads. core/two_toxicity_tables.py.

AN UNBACKED RATE SWEPT OVER A THIRD OF ITS RANGE is a claim, not a sweep. Fixed at the full
mebendazole dose, having been fixed at the half dose a day earlier. Reverses a ranking claim of mine
from hours before; the programme of record is unchanged.

NO ROUTE IS CLOSED BY AN AGENT WHOSE MECHANISM THE ESCAPE DISABLES, verified at the persister escape.
Latent is not absent: the proteasome inhibitor sits outside the catalogue and its division
indifference is now stated rather than implicit.

## 31 December 2026, late addendum: the clearances are not robust, and what ten years means

WHERE DID THE BACKBONE'S OWN MEASURED EFFECT GO? Opposite shape to the fault that prompted the
question. The bar is not missing it: 0.055/day was placed ABOVE the implied net regrowth range
(0.0095-0.0344/day over a 1e8-1e6 residual, PMID 19453368) precisely because those are net rates
UNDER lomustine, and that reasoning is written down in growth_bar_derivation. But the same drug's
kill is now credited on top of that bar and the two had never been compared. Two independent routes
to one quantity: 0.0445/day from the response rate (PMID 17338159), 0.0206-0.0455/day from the
regrowth data. THEY OVERLAP, a real calibration result, and the credited value sits AT THE TOP.
Days-to-clear is inversely proportional to the margin, so the clearance count turns on which end is
right: 0 clearances at the low end, 2 at the midpoint, 3 at the top. The parameter is the RESIDUAL
BURDEN AFTER DEBULKING, the one unmeasured term in the bar's own derivation and also the burden the
log requirement starts from, so the same unknown enters from both ends. log_kill.
how_much_the_clearance_result_rests_on_the_backbone.

THE HORIZON, wording adopted unchanged across the lines because it is disease-independent: ten years
is a CONSERVATIVE TEST FOR CURE, not a prediction of ten more years of life, and the reachable form
is NO RECURRENCE FOR THE REST OF THE DOG'S LIFE. No bar changes. This line has NO median age at
presentation, two searches found none, and another line's age figures are for another disease in
another breed distribution, so they are not imported.

## 2026-12-31 (late): holding and clearing are two verdicts, not one

Relayed from the lymph node line. Twenty-two of twenty-four site rows HOLD (margin above zero, the
only test any CLOSED mark on this line has ever applied); EIGHT CLEAR (enough logs removed inside the
window the toxicity budget allows). The clearing threshold is 0.0538/day, 98% of the brain growth bar
itself, which is why the counts differ by nearly threefold. The marks are now labelled HOLDING on the
face of core/holding_against_clearing.py instead of leaving a reader to infer it, and the clearing
figures stay in core/log_kill.py so the two cannot be read as one field.

Second half, the mechanism: HOW ROBUST A PROGRAMME IS TO AN UNCERTAIN INPUT DEPENDS ON HOW ITS DOSE
IS DISTRIBUTED, and an optimiser maximising margin cannot see it. The two rows closed last lean on one
arrest agent whose fraction has never been measured in a dog. Giving a second mechanism a third of the
shortfall takes perfused soft tissue from 79% to 86% of the arrest prior and the uvea from 73% to 82%;
half the shortfall takes them to 89% and 86%. The central margin does not move at all. The candidate,
arginine depletion, acts in plasma and is therefore stronger peripherally than centrally, which is the
opposite profile to everything else here and the right shape for two peripheral rows; its rate is
ASSUMED, so nothing is credited and both rows still close on arrest alone at the central estimate.

## 2026-12-31 (late): one measurement, one rate; and the row the beam cannot reach

THREE CHECKS RELAYED FROM THE ORAL, MAMMARY AND SPLEEN LINES. Two came back clean and the third found
a missing row, which is the one that matters.

GROUP KILL INPUTS BY INPUT NAME, NEVER BY AGENT NAME (oral line, where five agents shared two kill
inputs and the first closure added one antibody's rate twice). CLEAN here: the site margin sums
exactly three rates and each reads a different measurement of a different chemistry acting DIRECTLY
on the tumour cell -- a proteasome IC50, a tubulin IC50 against its own measured dog exposure, and an
objective response share in this disease in dogs. Nothing in the sum relieves a brake on a shared
effector. WHERE THE LINE IS EXPOSED, now a named record: three agents point at two immune effectors
(checkpoint antibody at the T cell, CD47 blockade and clodronate at the macrophage) and none carries a
rate, which is the only reason the sum is clean; two of those three act on the macrophage in OPPOSITE
directions, since clodronate depletes the cell CD47 blockade would set to work. core/one_measurement_one_rate.py.

THE CAP ON A TIME-DERIVED RATE IS THE CEILING OF ITS OWN RATIO, NOT ITS MEDIAN (oral line). The
regrowth-derived cross-check has a ceiling of 0.83 of the bar, so a STALL explains the whole band at
every point in it, and the one case dosed to documentation gained 81 days beyond its 278 days of
dosing, far short of outlasting the dosing period. NEITHER TOUCHES THE CREDITED RATE, which is a
measured response share, i.e. shrinkage. The right reading of the cross-check is CONSISTENCY, not
corroboration, and the line's report now says so.

A SYSTEMIC ROUTE BEATS A STRONGER LOCAL ONE WHENEVER THE QUESTION IS ADJUVANT (mammary line). This
found a MISSING ROW. The intrathecal bolus is safe on the rule, because it is not aimed: it
distributes through the whole fluid compartment and reaches invisible leptomeningeal disease by
construction. The focused-ultrasound beam must be AIMED, and while the resection bed is a known volume
so the invading-edge row keeps its gain, A DISTANT INTRAPARENCHYMAL DEPOSIT AWAY FROM THE BED HAD NO
ROW AT ALL. The edge closes only under the beam: +0.0926/day with the gain of 4.95 and -0.0076/day
without it. Scored rather than assumed either way: the distant deposit is the EASIEST of the three
rows needing the arrest term, 13.8% of the growth rate against 21.1% and 27.2%, closing in 86.5% of
the arrest prior -- because systemic exposure alone already covers 86% of the bar there. IT IS A HOLD
AND NOT A CLEAR, and it is the clearest case on this line of why the two had to be separated: the beam
is what buys clearance at the bed. core/adjuvant_route.py.

TWO CALCULATIONS CONTAINING DIFFERENT AGENTS (spleen line) is now a structural test rather than a
habit: the clearing arithmetic must take a margin as an argument and never assemble one from an agent
set of its own, so the holding and clearing layers cannot drift apart agent by agent.

## 2026-12-31 (late): the evidence split is three ways, not two

Corrected from the soft tissue line, and the correction is right: a proportion of dogs whose MASS
SHRANK is not a proportion free of recurrence, because tumour volume is a RESPONSE readout and a
response is not a cleared site. So the split is TIME-DERIVED (capped at the whole growth rate),
RESPONSE-DERIVED (carries no depth of kill at all on its own) and CONCENTRATION AGAINST POTENCY (the
only kind that carries a depth).

TWO OF THE THREE CREDITED RATES HERE ARE CONCENTRATION AGAINST POTENCY. The third is the standard
drug's and it is response-derived, so it is the one to examine -- and it survives, for a structural
reason rather than a lucky one. THE SHARE IS NOT WHAT CARRIES THE DEPTH. The 29-46% is used only as
the per-dog probability of being in the responding state, never multiplied into a rate and never
averaged into one, and a non-responder is charged ZERO rather than something small. What carries the
depth is a GEOMETRIC DEFINITION: a recorded objective response is at least a halving of measurable
disease by the assessment, so the net rate in a responding dog is at least ln(0.5)/t and the kill is
the bar less that net rate. That makes it a FLOOR on the depth in a responder rather than a central
estimate, and it is cut again by the low-dose fraction.

WHAT THE OBJECTION DOES ESTABLISH, and it is already structural here: this rate can never license a
CLEARED SITE however deep it is, because the measurement behind it bottoms out at the imaging floor.
The rate enters a HOLDING margin and the clearing arithmetic is a separate module. Honest residual
caution recorded with it: the cohort is retrospective and multi-institutional, so how each mass was
measured is not uniform across the 59 dogs and cannot be recovered from the report. That is a reason
to treat the figure as a floor and cut it again, not a reason to discard the only efficacy
measurement made in this disease in this species.

THE METABOLIC CANDIDATE CLASSIFIED BEFORE ANY CREDIT, which is the order the correction argues for:
arginine depletion's strength would come from CONCENTRATION AGAINST POTENCY, since its evidence is a
measured substrate concentration with a measured functional consequence in brain tissue rather than a
survival time or a share of shrinking dogs. It is still not credited, because no potency exists for
any canine histiocytic line; classifying the evidence does not supply the number.

## 2026-12-31 (late): a stale gate named, and the holding count decomposed

RE-READ EVERY GATE AGAINST THE FINAL PROGRAMME SET (blood line, whose budget had been checked earlier
in its build and never against the agents it finished with). THIS FOUND A STALE GATE HERE.
survivable.PHASES, the agent sets behind closes_and_survivable and still read by reachability,
CONTAINS NEITHER OF THE TWO AGENTS CARRYING THE CREDITED KILL: the programme of record's phase lists
mebendazole, the arrest agent and the checkpoint antibody, while survivable.LOADS has no row at all
for the proteasome inhibitor or for low-dose lomustine, whose loads live in independent_mechanism and
buildable. The old path charges 7 load rows where the programme carries 12, puts the marrow at 0.236
against 0.493 at the best end, and HAS NO ROW ON THE TWO AXES the proteasome inhibitor loads
(CNS_LOCAL and SEIZURE). Read from source rather than asserted, the live picture is not uniform and
that is itself the finding: buildable charges BOTH, so the headline survivable share is over the
complete set; delivery_budget charges the proteasome inhibitor and NOT lomustine, so the budget side
of the delivery trade understates by that agent's rows; sites charges only the proteasome inhibitor
and that is correct rather than a gap, because with_the_standard_drug_at_a_reduced_dose is a pure
margin function with no toxicity draw -- the site table is efficacy and the gate lives elsewhere, which
is worth writing down, since a margin table that looks gated and is not is how this fault gets its
foothold. NO CURRENT NUMBER CHANGES. core/re_read_the_gate.py.

A MISSING KEY MUST NOT READ AS "THE BUDGET HOLDS" (blood line). Every organ check here iterates the
loads it was given, so a deleted or renamed row is simply not checked and the gate passes by omission.
an_absent_organ_must_not_pass now raises on an organ the set was supposed to carry, with a bite test.

DECOMPOSE A CLOSED COUNT INTO KILL-CLOSED AND BAR-FELL-CLOSED (bladder line, where 365 of 438 closed
cells closed only because the arrest lowered the bar, and taking it out drops the count to 73). THE
ANSWER HERE IS THE OPPOSITE WAY ROUND. The arrest term is not inside the site table at all: every
margin is a kill against an untouched bar, so ALL 22 HOLDING ROWS HOLD ON A KILL and none holds
because the bar fell. The arrest term applies only to rows that do not hold -- two of twenty-four,
both high-resistance non-responder rows, plus the distant parenchymal deposit scored separately -- so
it carries 2 of 24 rows here against 365 of 438 there. The 8 clearing rows are therefore a subset of
22 rows that hold on killing, not of a tally inflated by a slowed bar, and the three arrest-dependent
rows stay what they are: HOLDS that can never become CLEARS.

NOT YET RUN from the same relay: whether this line's genotype tiers file a MISSING TARGET as an escape
route rather than as a fact about the dog, which on the bladder line let a dog with no target score
better than a dog with one.

## 2026-12-31 (late): which endpoint the potency figures came from, and the verdict both ways

THE SHARPEST CHALLENGE THIS LINE HAS HAD, relayed from the mammary line, because it reaches the two
kills everything else rests on. A CYTOSTATIC POTENCY ASSAY LANDS BACK AT THE CEILING: a concentration
that halves PROLIFERATION has total arrest as its maximum effect, so pairing it with a real exposure
figure does not escape the growth-rate cap. What escapes is a CYTOTOXIC endpoint, clonogenic survival
or an LC50, and not any concentration-against-potency pairing as such.

THE ARITHMETIC THAT DECIDES IT IS UNKIND TO THIS LINE'S FIGURES. In a viability assay read at time t
against a growing control, COMPLETE ARREST ALREADY PRODUCES 2^(-t/T) OF CONTROL. At 24 hours in a line
doubling in about 24 hours that is 50% of control, so an IC50 at 24 hours is exactly what total arrest
produces and distinguishes nothing; at 48 hours arrest gives 25%, so an IC50 is reached before full
arrest. Only a signal below the TIME-ZERO value proves cells were lost. The proteasome inhibitor's
241/244 nM is a VIABILITY readout at 24 and 48 hours, so THAT FIGURE ALONE CANNOT BE SHOWN TO BE
CYTOTOXIC; what argues it is, is class mechanism (proteasome inhibition is pro-apoptotic, and the
screen that put the class forward found the histiocytic line sensitive at 10-16 nM), which is an
inference and is now labelled as one. The mebendazole potency's endpoint is not named in this line's
record at all, which is itself the defect. The standard drug is the only one of the three whose
endpoint is unambiguous about cells being lost, because it is measured shrinkage in dogs.

THE VERDICT UNDER THE STRICT READING, computed rather than feared: if both concentration-derived kills
are growth-inhibition endpoints, only the shrinkage-derived kill subtracts and CLEARING GOES TO ZERO
at every site, every response state and every resistance fold -- not because that kill is small but
because it is the only term left that subtracts, and an arrest term multiplies a positive growth rate
and can never reach it. HOLDING SURVIVES IN 12 OF 30 ROWS, all responder rows at sites whose own bar
is below 0.0444/day, with the marrow failing even there because its bar is the highest on the line.

THE DECOMPOSITION PUBLISHED EARLIER SURVIVES IN FORM AND REVERSES IN CONTENT: under the favourable
reading all 22 holding rows hold on a kill; under the strict reading 12 hold on a kill and the rest
would hold only because a bar fell. The distinction was the right one to publish. It is the INPUT that
is in question, not the arithmetic.

WHICH ENDPOINT THE PROTEASOME INHIBITOR'S IC50 IS IS NOW THE SINGLE LARGEST OPEN ITEM ON THIS LINE.
Nothing else outstanding can move the result this far: it is the difference between 8 clearing rows
and none. It is answered by a FIGURE and not by an assay this line has to run -- either the cited paper
reports signal below time zero, or a clonogenic-survival or LC50 figure exists for this class in these
lines. Until one is in hand the credited rate is unchanged and BOTH verdicts are reported.
core/which_endpoint.py.

AND THE TWO UNCERTAINTIES ARE NOW WRITTEN DOWN AS A PAIR, never a product, since clearing is binary:
the swept share says what fraction of our parameter space admits the result, the per-dog share says
which dogs an operation failed to cure, and a product of the two describes no world that exists.

## 2026-12-31 (late): clearing is now gated on the endpoint, and every share declares its axis

THE HEADLINE CLEARING FIGURE CHANGES, DELIBERATELY AND AGAINST THIS LINE'S OWN RESULT. Adopting the
soft tissue line's structural form, a cytostatic readout and an objective response share both now
enter at the HOLDING reading and NEVER at clearing, with clonogenic survival and an LC50 permitted. No
credited kill on this line rests on a permitted endpoint, so THE DEFAULT CLEARING COUNT IS ZERO and
the eight-row arithmetic result is reported beside it as CLEARS_IF_THE_ENDPOINT_IS_CYTOTOXIC. That is
the right way round, because this line's own standing rule is that it does not close a route on an
assumed rate, and "this figure is cytotoxic" is currently an assumption resting on class mechanism.
Holding is unaffected at 22 of 24: a viability IC50 and a response share are both admissible evidence
that the treatment beats the tumour WHILE IT IS GIVEN, which is all a holding margin claims. What
restores the clearing column is one figure and not an assay this line commissions: clonogenic survival
for this class in these cells, or a viability curve whose signal falls BELOW its time-zero value.

EVERY SWEPT SHARE NOW DECLARES THE AXIS IT SWEEPS, and the guard FAILED ON FIRST RUN exactly as the
soft tissue line predicted it would. The list of shares I had in hand named fifteen; the AST walk found
that the code publishes twenty-seven, across SIX axes: toxicity (the share of worlds in which no organ
exceeds one serious event in three), arrest fraction, residual burden, potency and exposure, genotype
prevalence, and resistance fold -- which is not a share at all, because Wes asked for discrete routes
rather than percentages, so anything quoting a percentage "over resistance" is mixing a verdict with a
sweep. The pair that reads most alike and must never be combined is a TOXICITY share and a CLOSURE
share: both present as "the share of drawn worlds in which the programme is acceptable" and they
answer different questions, which is why this line reports closure only as closes AND survivable. Two
of the six axes are ALEATORY (residual burden, genotype prevalence) and never multiply with an
epistemic share. core/declare_the_axis.py, with the guard in tests/core/test_declare_the_axis.py.

## 2026-12-31 (late): the two published shares were not built the same way

From the mast cell line's check on whether two shares quoted side by side are comparable. THE PAIR
BEHIND WES'S OWN DECISION WAS NOT. The record said the enumerated programme's toxicity budget holds in
99.7% of the drawn space against 90% for the chance-constrained optimum, and THE 90% WAS NEVER A
MEASURED SHARE: it is the CONSTRAINT the optimiser was given, not the share its solution achieved. So a
measured number was being compared with a threshold. Both figures were also stored literals predating
the measured proteasome recovery half-life and the derived mebendazole marrow load.

RECOMPUTED THROUGH ONE FUNCTION: 91.4% for the chosen programme and 59.5% for the alternative. Both
move down and THE DECISION IS UNCHANGED - the gap widens from 10 points to 32, so taking confidence
over margin was more right than the record said. The report headline is corrected from 99.7% to 91.4%
with the reason in place; the stored literals stay on the dataclass, marked superseded, so the
decision stays legible. Same fault class this line has recorded twice: A STORED RECORD GRADED AGAINST
ITSELF.

TEST DESIGN COPIED FROM THAT LINE, and it is better than what this line was doing: THE TEST ASSERTS WHY
THE VERDICT HOLDS RATHER THAN THE NUMBERS. It pins neither share. It pins that both come from one
function, that the ordering Wes decided on survives recomputation, and that the gap widens - so if a
future correction ever reversed the ordering the suite demands the choice go back to him instead of
letting it through.

## 2026-12-31 (late): the bars were scaled from the wrong clinical interval

From the bone line, which withdrew 308 closed cells on this: a survival time includes the months a dog
lives AFTER the cancer has come back, and no amount of cell killing explains those. A DIFFERENT FAULT
FROM THE CEILING THIS LINE ALREADY APPLIES - the ceiling caps a time-derived kill at the growth rate,
this says the time was the wrong time, which no cap repairs.

IT BITES ON THE BARS, NOT ON A KILL. No credited kill here comes from a survival figure. But EVERY
PER-SITE BAR is scaled from the brain's by the ratio of MEDIAN SURVIVALS, so a survival containing a
post-relapse tail is too long, the bar derived from it too LOW, and every peripheral margin too
generous. IT DOES NOT CANCEL IN THE RATIO, which was the first thing checked, because the tail GROWS
WITH THE SURVIVAL: a dog dead of CNS disease at a median of 44 days has almost no room for one, while
a localized resected dog spends 58% of its survival after relapse - 568 days against a 243-day
disease-free interval IN THE SAME DOGS (PMID 19453368). So the correction is largest exactly where the
bar is lowest, which is where this line's sites clear most easily. Factor MEASURED at 2.34 for the
localized presentation, ONE where the survival is too short to contain a tail (CNS at 44 days, marrow
at under a month), and SWEPT between the two for the disseminated presentation, which reports no
disease-free interval. COST: two more rows stop holding at the unfavourable end, perfused soft tissue
and the uvea at fourfold resistance in a non-responder. The kills are untouched.

AND IT EXPLAINS THE CONTRADICTION LEFT OPEN EARLIER TODAY. The perfused cohort implied net regrowth
under treatment of up to 0.0344/day against a whole untreated bar of 0.0228, which cannot both be true.
With the tail removed the perfused bar reaches 0.0534, above that figure, which is the relation that
has to hold. The contradiction was a symptom of this fault, and that is the resolution of the three
that were left open. core/time_to_relapse.py.

THE OTHER HALF, and it is the first answer anyone has offered to the clearing zero: DOGS STILL FREE OF
DISEASE SEVERAL TREATMENT-LENGTHS AFTER THE LAST DOSE CANNOT HAVE BEEN MERELY HELD, since a multiplier
on a growth rate does nothing once the drug is gone. Asked of every cohort here. The standard drug's
243-day disease-free interval is about 1.6 treatment-lengths in total and under one past the last dose,
so it DOES NOT QUALIFY; the documented intracranial case gained 81 days beyond 278 days of dosing and
does not either. THE MARROW RESCUE ARM DOES: 5 of 15 dogs in remission at 524 days after a ONE-OFF
conditioning and graft, with nothing being given, so nothing is being held. That is the one clinical
clearing endpoint on this line, and it attaches to A PROCEDURE rather than a rate, which is why it was
already outside both tests - so the finding CONFIRMS that mark rather than changing it. THE DEFAULT
CLEARING ZERO STANDS FOR THE DRUG PROGRAMME.

## 2026-12-31 (late): I committed the twin-function fault while reporting the fix for it

From the spleen line: A TEST CALIBRATED TO A WRONG FIGURE DEFENDS THAT FIGURE, and the mechanism there
was two near-identical functions, one corrected and one still called by the gate. Searched for that
here by comparing function BODIES rather than names: one exact duplicate, a four-line beta helper, and
no near-identical pair with differing constants. But the search found the fault somewhere worse. I HAD
WRITTEN THE POST-RELAPSE TAIL CORRECTION AS A SECOND FUNCTION REPORTING CORRECTED BARS BESIDE THE LIVE
ONE, an hour after reporting the correction, so every verdict still read the uncorrected bar and EVERY
TEST PASSED. That is the spleen line's fault exactly, committed while writing up its remedy.

WIRING IT INTO sites.growth_bar BROKE SEVEN TESTS, which is what a correction of that size should do:
the holding count, the arrest row count, the perfused contradiction, the per-dog clearance share, the
uveal closure, and the model-reproduces-the-measurement check. Every one of them had passed with the
correction sitting in a parallel function.

ONE OF THOSE SEVEN IS A CALIBRATION RESULT, NOT A BREAKAGE. Taking the SWEPT presentation to the high
end of its tail factor made the model unable to reproduce the measured canine response - and that
response was measured IN THOSE VERY DOGS, so the data BOUNDS the factor for that presentation below its
swept ceiling. The default is therefore the low end there, with the high end reported as a sensitivity,
while the MEASURED factor (2.34, localized, same dogs) and the arguable ONE apply in full.

NET EFFECT, measured: holding is unchanged at 22 of 24, and the conditional clearing count falls from
EIGHT TO SIX, because the two bars scaled from the localized cohort rise by the measured factor. The
parallel reporter is DELETED rather than allow-listed, since a report beside the live function is the
thing that lets the two drift.

THE DISTINCTION WORTH STATING, because the spleen line's own bar came back SAFE on the same question:
that line carries residual disease to a FATAL amount, so death IS the endpoint being modelled and the
post-relapse months are part of the interval rather than an error in it. THIS line scales a survival as
a PROXY FOR REGROWTH, which is the construction that has the fault. It is now written on the face of
growth_bar.

### The tail algebra, stated properly

Correcting a relay of the result above. Removing a tail of fraction f multiplies an arm by (1-f), and
where a quantity is a RATIO of two such arms the (1-f) CANCELS EXACTLY if the fraction is the same in
both. SO THE CORRECTION BITES ONLY WHERE THE TWO FRACTIONS DIFFER. Getting that condition backwards
sends a line to correct the half that needs no correction and leave the half that does.

A bar here is a ratio of two survivals at different SITES, so the 2.34 is doing work only to the extent
that the two presentations' tails differ as a fraction of their own survivals - and THIS LINE CAN
MEASURE BOTH ENDS rather than assume them common, which is the one thing it has that the other lines
carrying this result do not. f(localized, resected) = 1 - 243/568 = 0.572, measured IN THE SAME DOGS
(PMID 19453368); f(central nervous system) is about zero, since a median of 44 days (PMID 31919895)
leaves no room for one. The bar factor is then (1 - f_cns)/(1 - f_site) = 1/0.428 = 2.337, identically
the survival ratio, so the figure in use was never an assumption of a common fraction: it is two
measured fractions, and the asymmetry between them IS why the tail fails to cancel. Both fractions are
now stored separately from the ratio so the algebra is checkable rather than asserted.

ONE CONSEQUENCE TO STATE PLAINLY: the two rows reported earlier as stopping holding did so at the HIGH
end of the SWEPT presentation's factor, and the default is now its low end, bounded there by the
model's own calibrating measurement. So under the default those two rows hold, and the measured part of
the correction costs two CONDITIONAL CLEARING rows rather than any holding row.

## 2026-12-31 (late): quiescence defeats arrest, and the route ledger was already clean

From the bladder line, which was crediting its arrest drug at the two escape routes that specifically
defeat it - one of them sleeping cells - and lost 28 closed cells charging it properly. THE GENERAL
RULE: AN AGENT MUST NOT CARRY ITS EFFECT AT THE ROUTES THAT DEFEAT IT, and the fault hides wherever an
effect is applied GLOBALLY, as a lowered bar or a growth multiplier, because the escape ledger is
consulted for KILLS and not for the bar.

CHECKED HERE RATHER THAN ASSUMED, and it splits. THE ROUTE LEDGER IS CLEAN: its drug-tolerant-persister
row closes on the proteasome inhibitor and says why in those words, that the backbone is continuous and
NOT DIVISION-GATED, so arrest is not taking credit there and a test now fails if that reasoning ever
leaves the row. THE SITE TABLE WAS THE EXPOSURE: the multiplier was applied to a site's whole bar with
no statement that it reaches only the dividing fraction, which is the global-application structure
exactly.

PRICED RATHER THAN ASSERTED. The multiplier now reaches only the cycling share, so the needed arrest
fraction rises as 1/(1-q). The three arrest-dependent rows need 0.1382, 0.2105 and 0.2719 of the growth
rate against a fully cycling burden, and 0.2764, 0.4210 and 0.5438 at a quiescent share of one half -
still inside the prior but at roughly half the robustness, with the share of the prior still closing
falling from 86/79/73% to 72/58/46%. None becomes unreachable until the quiescent share passes 0.73.
NO NUMBER IN THE RECORD MOVES, because that share has no measurement in any species this line has
found, so it is swept and reported rather than chosen.

THE SHARPER STATEMENT THE TWO LIMITS NOW LICENSE TOGETHER, and it belongs on the face of the record
given that three rows depend on it: ARREST IS STRICTLY A HOLDING MECHANISM AGAINST DIVIDING CELLS ONLY.
A multiplier on a positive growth rate never reaches zero, so it cannot clear; and it reaches only the
cycling fraction, so a quiescent population is outside it entirely. A disease that recurs years later
usually has such a population, and this line's escape ledger carries one.

The axis guard written an hour ago caught this module publishing an undeclared share on its first run,
which is what it is for. Quiescent fraction is now a seventh declared axis.


## 2026-12-31: Wes's three rulings applied

HIS WORDS: "no all of those hold, i believe these diseases are part of the reason why dogs dont live
longer, so 10 years is an important hold".

ONE. THE MARROW RESCUE IS WITHDRAWN AS A CLOSURE. His prohibition on removing a compartment extends to
REPLACING one: the dog is given a different marrow and the disease is cleared from the site by taking
the site away, which is the same move as enucleation and barred for the same reason. THIS COSTS THE
ONLY CLINICAL CURE EVIDENCE ON THIS LINE - five of fifteen dogs in remission at 524 days with nothing
being given, which holding cannot explain. The arm, its mortality figures and that remission share stay
on the record as SUPERSEDED, as the enucleation results were kept. The fourth mark, CLOSED BY CLEARING
AND REPLACING THE COMPARTMENT, is now vacant.

THE MARROW ROW IS THEREFORE OPEN AGAIN, and the requirement is computed rather than estimated: margin
+0.0128 at no resistance, -0.0419 at fourfold and -0.0582 at twentyfold, so it needs 0.0582/day from a
mechanism that is NOT marrow-toxic, since the efficacy and toxicity gates read the same organ there and
are already coupled. The one candidate in the catalogue is arginine depletion, whose rate is ASSUMED
and therefore not credited. HONEST MARK: OPEN. It holds at no resistance and fails beyond it.

WHAT SURVIVES THE WITHDRAWAL: the rule that a share still free of disease many course-lengths after the
last dose is clearing evidence. That is about the READOUT, not the intervention, so any future therapy
producing a tail of that shape licenses a clearing claim on the same reasoning.

TWO. TEN YEARS MEANS TEN YEARS ALIVE, and his reason constrains the comparator: he believes these
cancers are part of why dogs do not live longer, so A GENERAL CANINE LIFESPAN CANNOT BE USED AS A
CEILING ON WHAT A CURE IS WORTH, because the cancer deaths are inside it. Checked: no live path on this
line uses an all-cause survival comparator. The net-survival gate reads a disease-specific cohort, 27
dogs with CNS disease on definitive treatment at a median of 44 days (PMID 31919895), and the only
all-cause figure anywhere in the repository sits in prose in a legacy module that no verdict reads.
Recorded so a later session does not reach for a lifespan table as a ceiling.

THREE. CASTRATION. The testis row stays NOT APPLICABLE on the patient model, because the compartment is
genuinely absent in a neutered dog and that is a fact about the patient. What his ruling forbids is
proposing castration as a TREATMENT to close a row in a dog that is not already neutered. The two read
alike and are now distinguished explicitly on the mark.

### The standard drug cohort's shape, re-read

A MEDIAN IS HOLDING EVIDENCE AND A TAIL IS CLEARING EVIDENCE. SIX OF SIXTEEN DOGS DID NOT RELAPSE, and
the cohort's median survival of 568 days means follow-up ran well past the 201-day median relapse time,
so that share is not simply short follow-up. A relapse hazard falling away after the first year is the
same observation as a tail. IT STILL DOES NOT QUALIFY: the rule asks for a share free of disease several
course-lengths past the LAST DOSE, adjuvant lomustine here runs roughly 150 days, and the relapse-free
follow-up of those six dogs is not recoverable from a median. Suggestive, not sufficient.

WHAT WOULD SETTLE IT is the relapse-free survival curve's plateau, or simply the follow-up times of the
six dogs that did not relapse - a number already printed in that paper's figures rather than an
experiment anyone has to run. That is the second time today this line's largest open item has turned out
to be a figure someone has already published. And it matters more than the other one: it would license a
clearing claim for the STANDARD DRUG, the single agent here whose endpoint is unambiguous about cells
being lost, which is exactly the agent the clearing gate currently refuses.

### The reopened marrow site: CSF1R inhibition, derived and refused

Searched for a therapy to close the marrow now that replacing it is barred. Axes searched: mechanism
class, LINEAGE DEPENDENCY, delivery, dose and schedule. Languages: English, Japanese, Chinese, Korean.
The mechanism axis produced the lead and it is right on every count except the one that matters.

CSF1R is the LINEAGE RECEPTOR of the macrophage and histiocyte lineage, which is the lineage this
tumour IS, so the dependency is on the cell's own survival signalling rather than on an antigen or on
division. The inhibitor is licensed, so it meets the buildable test outright. Its dose-limiting organ
is the LIVER, not the marrow, which is the site's actual requirement. And its measured setting is
anatomically adjacent to one of this line's own sites, since tenosynovial giant cell tumour is a
CSF1-driven synovial proliferation. According to PubMed, the ENLIVEN phase 3 trial
(DOI 10.1016/S0140-6736(19)30764-0, PMID 31229240) reports 24 of 61 responding by RECIST at week 25
against 0 OF 59 ON PLACEBO, p<0.0001, with mixed or cholestatic hepatotoxicity the dose-limiting harm.
No canine data exists; searched, none found.

DERIVED BY THIS LINE'S OWN CONVENTION, reading the depth from the response THRESHOLD rather than the
share: a RECIST partial response is at least a 30% fall in longest diameter, a volume ratio of 0.343,
over a 175-day assessment, giving 0.0061/day. THAT IS A TENTH OF THE 0.0582/day THE MARROW NEEDS, so
the site does not close on it. The result is still worth more than what it replaces: the previous
candidate had an ASSUMED rate and closed the site in 62-100% of its prior, while this one has a
placebo-controlled measurement and REFUSES ITSELF. A MEASURED NEGATIVE BEATS AN ASSUMED POSITIVE.
Two further notes: the liver is already loaded by this programme's second agent, so the two would
compete on one axis even if the rate were larger; and the 25-week window belongs to an indolent
tumour's trial design, so a response measured over a shorter window would license a deeper kill.

THE MARROW SITE THEREFORE STAYS OPEN, with its requirement computed and its best measured candidate
named and priced. core/lineage_receptor.py.

### THE TEN-YEAR ANSWER: NOTHING ON THIS LINE MEETS WES'S BAR, AND THE WHOLE DISTANCE IS THE ENDPOINT

Wes: "10 years is an important hold", and then "dont look at age as part of this". Ten years means the
dog is ALIVE at ten years, age is not an input, and a breed's usual age at death may not be a ceiling
because the cancer deaths are inside it. The old HORIZON wording, which called ten years a
"conservative test for cure" on the grounds that the dog is already old, is SUPERSEDED and kept
verbatim beside the new one; a test that was asserting the old wording now asserts that it is not what
the record says.

TWO FAULTS IN THIS LINE'S OWN SURVIVAL GATE, both found by running the lymph node line's horizon check.
(1) THE GRID STOPPED AT ONE YEAR, so the gate Wes's bar is supposed to pass had never been evaluated at
his horizon at all; every "passes at every horizon" statement on this line was about the first twelve
months. (2) A CONTROLLED DOG WAS SCORED AS ALIVE WITH CERTAINTY AT EVERY HORIZON, which is right at
thirty days and wrong at ten years, because disease control here is a HOLDING statement and anything
merely held resumes when the budget forces the course to stop. Both are now fixed IN THE LIVE PATH, not
beside it: net_survival carries a 3,650-day point and a held-only survival term, and the holding table
carries a REACHES_TEN_YEARS_BY_HOLDING column computed next to the holding count.

THE ARITHMETIC. Over a dosing window D a margin m removes m*D/ln(10) logs, and when dosing stops the
tumour climbs back through exactly those logs at the site's bar g, taking m*D/g days. So a hold buys
D*(1 + m/g), and reaching a horizon H demands m >= g*(H/D - 1). With the longest window documented in
this disease at this site in a dog (278 days) that is 12.1 TIMES THE SITE'S OWN BAR. The multiple is a
property of the WINDOW against the HORIZON, so no choice of site and no revision of a bar can change it,
exactly as the clearing threshold was a property of the window rather than of the drugs. Note what
cancels: the starting burden. EARLY DETECTION DOES NOTHING FOR A HOLDING PROGRAMME'S HORIZON, only for
a clearing one.

THE RESULT. Of the 22 holding rows, ZERO reach ten years. The best reaches 8.14 YEARS (periarticular,
responder, no resistance) and the next 6.02, and they are the best not because the drugs work better
there but because those sites have the lowest bars, 0.0100/day against the marrow's 0.0807
(PMID 17338159). At ten years a holding programme and standard of care are both at zero alive, so the
gate does not merely fail, there is no gain to have; if the programme CLEARS, 0.692 are alive, which is
one minus the whole-course treatment mortality, because once the disease is gone the only thing left to
kill the dog is the treatment. SO THE ENTIRE DISTANCE BETWEEN THIS LINE AND WES'S BAR IS THE ENDPOINT
QUESTION, WORTH 0.692 OF A DOG, AND NONE OF IT IS POTENCY. I wrote the opposite in that module's note
before running it, reasoning that a near-zero comparator is easy to beat; the arithmetic says a
near-zero comparator cannot be beaten by a programme that is also zero.

THREE CHECKS RELAYED FROM THE PARKED LINES, ALL RUN. (a) Blood's: the toxicity budget has NO exposure
dimension and not even a parameter to pass, so it cannot price a course of years. REFUSED rather than
decomposed into an unsourced per-day hazard, and recorded as a real defect with no live consequence,
because the window already rules out a long course; it is there so nobody later proposes a longer course
as the route to the bar. (b) Spleen's: a slower tumour here is strictly better and better twice over,
margin +0.0519 to +0.0615 and requirement halved, the OPPOSITE of spleen, because this line's credited
kills are absolute rates rather than multiples of growth. The spleen inversion does exist in miniature
and is named: the margin rises by less than the bar falls, and the gap is the ARREST term, which
multiplies growth instead of subtracting from it. (c) Spleen's second: every float default in core is
now declared with a reason, 36 of them, because a default in a signature is a number with no written
record and is therefore invisible to every other check here. Four carry a growth bar as a literal 0.055
and were CHECKED rather than assumed consistent: the CNS presentation is the reference the other bars
are scaled against, so its factor is one and the tail correction did not leave them stale.

core/ten_year_horizon.py, core/a_course_has_a_length.py, tests/core/test_defaults_are_declared.py.
695 core tests pass.

### THE ENDPOINT QUESTION, SETTLED FROM THE SOURCE: SIX ROWS NOW CLEAR, AND THEY MEET THE TEN-YEAR BAR

The whole distance to Wes's bar was one question: is the proteasome inhibitor's figure a cytotoxic
readout, or one that total arrest could satisfy? It was recorded as "viability IC50 against a growing
control", which arrest satisfies, so the default clearing count was ZERO.

READING THE SOURCE RATHER THAN ITS ABSTRACT SETTLES IT. According to PubMed, the same study
(DOI 10.3390/ph17081089, PMID 39204194) does not only measure viability. It measures apoptosis
DIRECTLY: FITC-annexin V with propidium iodide by flow cytometry at 50 and 100 nM over 24 and 48 h,
caspase 3/7 activity at the same concentrations, cleaved caspase 3 and cleaved PARP by Western blot,
and -- the interventional half -- the pan-caspase inhibitor Z-VAD-FMK suppressing the apoptosis and
reducing both cleaved products. ARREST DOES NOT CLEAVE PARP AND CANNOT BE RESCUED BY Z-VAD-FMK. The
demonstration sits BELOW the credited concentration, 50-100 nM against an IC50 of 241/244 nM, which is
the strong direction: death is shown under the concentration the model credits.

The permitted-endpoint list was therefore too narrow rather than wrong. Clonogenic survival and LC50
were a PROXY for the real requirement, which is that the readout distinguishes cells lost from cells
stopped; an annexin V share with caspase cleavage and a pan-caspase rescue does that directly, so it
is now on the list. TWO CAVEATS TRAVEL WITH IT AND ARE IN THE CODE. An annexin V share is a share of
CELLS and not a depth, so the depth still comes from the viability IC50 and the apoptosis data license
the READING of it rather than replacing it; and the lines are human glioblastoma, so which readout a
figure is transfers (it is a property of the experiment) while the potency does not. Clonogenic
survival would still add reproductive death and calibrate the depth at the credited concentration.

CONSEQUENCE: clearing goes from 0 to 6 of 24 rows after debulking, 2 without it. A cleared row MEETS
WES'S BAR, and by the proof form the spleen line asked for -- not a flat curve asserted afterwards, but
the burden going below one cell BEFORE the dosing stops, which is exactly what the clearing test
computes. Alive at ten years in a clearing row is 0.692, one minus whole-course treatment mortality.

WHAT THE SIX HAVE IN COMMON, which is the honest qualification: ALL SIX ARE RESPONDER ROWS and none is
beyond fourfold resistance. Perfused soft tissue and the uvea clear at no resistance; periarticular and
bone clear at fourfold too. NOTHING CLEARS IN A NON-RESPONDER AT ANY SITE, and nothing at twentyfold.
So meeting the bar turns on two facts about the dog rather than about the programme: that it responds
to the standard drug, measured at 46% of 59 dogs (PMID 17338159), and that its disease is not more than
fourfold less sensitive than the reference. THE MARROW AS A TUMOUR SITE MEETS NOTHING: it is OPEN.

AGE RULING APPLIED IN CODE at net_survival.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH, with the form test
(barred: the dog has less life than the horizon; required: the figure lies beyond the fitted range),
the untouched gates, the comparator check, and the finding that NO closure or exclusion on this line
has a lifespan-derived reason anywhere in its justification -- so unlike the soft tissue line there is
no load-bearing instance to withdraw. The comparator is a measured curve in 27 dogs (PMID 31919895),
not an age-adjusted construction, so there is nothing to strip and nothing to restore. The six
anaesthetic episodes are conditioned on physical status, which is sickness rather than age, and stay.
SWEPT THE SUITE for guards encoding the barred reasoning, as mammary advised, because a ruling leaves
every test green: one was found and repaired (a test asserting the superseded HORIZON wording) and the
rest came back clean. CLAUDE.md carries the Oral line's rule verbatim, renumbered 17 because this
branch already had a 16, with the divergence noted in the file.

698 core tests pass.

### THE BAR AS WES RESET IT: SIX ROWS REMOVE THE DISEASE AS A FAILURE MODE, WITH THE EXTINCTION DAY

Wes: "if you remove that as a failure mode, and start introducing anti aging things, 20+ is probably
much more possible", then "ok so anchor everything on that". THE BAR IS NO LONGER TEN YEARS ALIVE. It
is that the disease is REMOVED AS A FAILURE MODE, PERMANENTLY, with the dog surviving the treatment.
How long the dog then lives belongs to the anti-ageing side, which also resolves the tension his age
ruling created: we are no longer asked to count remaining years at all.

HOLDING IS NOW DISQUALIFIED OUTRIGHT rather than scoring a short horizon, and the arithmetic that was
a near-miss is now the reason. A hold buys window*(1 + margin/bar) and the disease then returns, so it
POSTPONES the failure mode rather than removing it; the 8.14-year best row is a NON-ANSWER, not a near
miss. Nothing about the computation changed, only the question, and the position is stronger for it.

ANSWERED IN THE FORM THE BAR ASKS FOR, which is the spleen and lymph node lines' form -- an extinction
day inside the documented dosing window, not a flat survival curve. Window 278 days (PMID 39761568),
6.5 logs from the residual after resection, which is the entry condition Wes confirmed.

  day 155  perfused soft tissue, responder, no resistance        (+0.0964/day)
  day 155  periarticular / synovial, responder, no resistance    (+0.0965/day)
  day 202  uveal / choroidal, responder, no resistance           (+0.0740/day)
  day 218  bone, responder, no resistance                        (+0.0687/day)
  day 240  periarticular / synovial, responder, fourfold          (+0.0624/day)
  day 276  bone, responder, fourfold                              (+0.0542/day)

SIX OF THE 22 HOLDING ROWS REMOVE THE DISEASE; THE OTHER 16 ONLY HOLD IT OFF. Every extinction day is
inside the window. THE LAST ROW IS NOT ROBUST AND IS NAMED RATHER THAN COUNTED SILENTLY: bone at
fourfold reaches extinction on day 276 of a 278-day window, two days inside it.

AND THE DOG SURVIVES THE TREATMENT: 0.692, one minus whole-course treatment mortality. CHECKED that
the entry condition's own harm is inside that figure rather than assumed: the craniotomy sits in the
mortality ledger at 21 of 160 dogs by day 30 (PMID 30668253) and is THE LARGEST SINGLE MORTALITY TERM
ON THE LINE, with ten anaesthetic episodes for the radiation course and six more for the sonications
beside it. So the operation that delivers the entry condition is paid for; 0.692 is not too kind.

WHICH STATE EACH CREDITED RATE WAS MEASURED IN, since a kill measured in bulk disease is not a kill
against residual. The proteasome inhibitor is cells in a dish, neither state, so the question does not
arise for the figure carrying the clearing claim. Mebendazole is a concentration against a potency,
no cohort. LOMUSTINE IS THE ONE MISMATCH: 46% of 59 dogs with MEASURABLE, i.e. BULK, disease. The
direction is NOT DETERMINED and is said so rather than guessed -- a residual deposit is small and
well perfused, which understates a per-cell kill, while a response threshold in measurable disease
says nothing about the last decade of logs. The consequence is already carried: a response share is on
the FORBIDDEN list for clearing, so that rate contributes to holding only.

700 core tests pass.
