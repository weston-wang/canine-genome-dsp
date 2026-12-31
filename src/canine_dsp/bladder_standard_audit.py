"""What is genuinely open on this line, and what may never be called open again.

Run `failing()` and `wrongly_reported_as_gaps()` BEFORE answering any question of the form "is it
covered", "what is still open" or "is the ten-year goal met". The answer lists exactly what
`failing()` returns, and nothing from `wrongly_reported_as_gaps()` under any phrasing.

THE BAR, in the owner's words: real data **or a rigorous model**, with a transfer across species,
disease or class acceptable when it is justified in writing. "I'm not asking if it's been
demonstrated, I know it's not." So only two things are genuinely open:

  * a number with NO basis at all, and
  * a number whose basis is circular, tuned, or contradicted.

"Nobody has measured this in a dog with this tumour" is not either of those, and writing it as a
gap is grading against demonstration, which the owner ruled out twice.
"""
from __future__ import annotations

from . import bladder_agents as G
from . import bladder_closure as C
from . import bladder_corner as R
from . import bladder_escapes as X
from . import bladder_evidence as E
from . import bladder_kinetics as K
from . import bladder_net_survival as N
from . import bladder_sites as S
from . import bladder_toxicity as TOX

PASSES = "PASSES"
OPEN = "OPEN"

# ---------------------------------------------------------------------------------------------
# Genuinely open: no basis at all, or a basis that is circular, tuned or contradicted.
# ---------------------------------------------------------------------------------------------
_FAILING: dict[str, tuple[str, str, str]] = {
    "THE RADIATION KILL IS DERIVED FROM A VIABILITY READOUT, AND CLEARANCE IS THE ONE CLAIM THAT NEEDS A CLONOGENIC ONE": (
        "the wrong assay for the claim it carries",
        "Against a GROWING control, complete arrest alone halves a dish signal in about one doubling "
        "time, so a short viability assay cannot by itself distinguish killing from stopped division; "
        "what argues for killing is the class mechanism, which is an inference. The common reply that "
        "a radiation survival curve is clonogenic by construction is NOT true of this input: "
        "radiation.sensitivity_spread states its own unit as 'the single dose halving organoid "
        "VIABILITY', read at three days, and both radiation agents derive their kill from it. The "
        "definitive course has NO response arm at all, so the dish is its only derivation, at "
        "0.0932/day against 0.0049/day from the short course's own clinical response counts -- the "
        "dish route is 19.2x larger. Computed rather than argued, and the split is sharp: every cell "
        "this programme closes on a KILL alone is closed by radiation, so under a clinical-only "
        "reading that count falls to ZERO. THIS ENTRY ONCE SAID THE HEADLINE DOES NOT MOVE. That was "
        "true only while the arrest term lowered the bar at every route, the two that defeat the "
        "arrest agent included; with that credit taken away per route (B.25) the headline DOES move, "
        "422 of 561 with 32 open as reported against 414 with 40 open on the clinical-only reading. "
        "The figures here are not retyped from a past run: "
        "closure.does_the_kill_rest_on_a_viability_readout recomputes all three readings and states "
        "the comparison rather than asserting stability. Where it bites hardest is CLEARANCE: "
        "who_clears "
        "reads the same organoid spread as a cut on the dog, so 'the definitive course clears the "
        "primary in 53.5% of the measured range' is a viability-derived claim about killing every "
        "last cell. That share is the thing graded as failing here, not the conjunction. What would "
        "settle it is a clonogenic-survival or colony-forming figure for these organoids, or any "
        "readout showing signal BELOW baseline. closure.does_the_kill_rest_on_a_viability_readout "
        "recomputes all three readings.",
        "a clonogenic-survival or colony-forming assay for these organoids at the doses in the "
        "spread, or any published readout in which the signal falls BELOW its starting value, "
        "either of which separates killing from stopped division where a three-day viability "
        "halving dose cannot"),
    "THE COMPARATOR CURVE'S SHAPE COMES FROM A DIFFERENT COHORT THAN ITS MEDIAN": (
        "contradicted by the arm's own data",
        "The net-survival layer -- where the owner's constraint that the treatment must not kill the "
        "patient actually binds -- builds the comparator as a Weibull whose MEDIAN is the screened "
        "arm's own 615 days and whose SHAPE, 1.044, is fitted to the CLINICAL cohort's "
        "interquartile range, a different cohort with a median of 339 days. The screened arm reports "
        "two more numbers that pin its own shape, the first and last survival of its 24 dogs at 109 "
        "and 1,739 days, and they were sitting inside the unit STRING of another ledger fact where "
        "nothing could read them. Declared and used, both order statistics imply a shape of 1.48 to "
        "1.64 and the value in force is OUTSIDE that range, in the same direction at both ends. "
        "Swept honestly -- both arms, which needs the cause hazards recomputed because they are "
        "evaluated at import -- the DIRECTION of the verdict survives every shape from 0.7 to 2.0, "
        "since the shape is shared by both arms and cancels in the difference. The MARGIN does not: "
        "the worst curve point goes from ahead by 1.24 points at the shape in force to ahead by 0.09 "
        "of a point at the shape the arm's own range implies. So 'ahead at every point of the curve' "
        "is true and is thirteen times thinner than it reads. "
        "net_survival.the_comparator_curve_against_its_own_data and "
        "does_the_verdict_depend_on_the_curve_shape.",
        "refitting the shape to the comparator arm's own order statistics, or a digitised curve from "
        "the paper's own Figure 8, which reports Kaplan-Meier panels the text does not tabulate"),
    "SLEEPING CELLS, AND A BLOOD SUPPLY THAT DOES NOT NEED THE BLOCKED SIGNAL, ARE OPEN WHEREVER THE PROGRAMME REACHES": (
        "a result of the model, not a missing number",
        "These two routes were the line's FIRST verdict's open pair and were then reported closed "
        "everywhere. They closed because the arrest term lowered the growth bar 8.3-fold at every "
        "cell -- including at the two routes that DEFEAT the arrest agent's own axis. An escape takes "
        "an agent off the board; it is not a duty number scaling what the agent delivers. B5 is the "
        "worse of the two by some way: a cell that is not dividing cannot be arrested FURTHER, so "
        "the arrest term there was not merely defeated but mechanistically vacuous. With the credit "
        "removed per route, the reported programme closes 422 of 561 with 32 open at winner-takes-all "
        "(A5 and B5 at 14 sites each, plus the two access rows at brain and eye), and 436 with 18 "
        "open if the kills add. So A5 closes only on the permissive additivity reading; B5 is OPEN "
        "UNDER BOTH, and that is the honest headline. What would close them is a kill that works "
        "without division and without the blocked vessel signal: the catalogue's candidates are the "
        "addressed alpha emitter (kills without division, swept and not catalogued), the natural-"
        "killer transfer and the SIRP-alpha fusion (both antigen- and division-independent, neither "
        "with a catalogued kill), and arginine starvation, whose dependency a resting cell still has. "
        "None of them has a kill in the catalogue, which is why this is a genuine open item and not a "
        "re-grade. The HER2 agent closes the A5 row at the per-dog target-positive rate, which is how "
        "that derivation stopped being inert.",
        "a catalogued kill for any division-independent agent -- the alpha emitter, the natural-"
        "killer transfer, the SIRP-alpha fusion or arginine starvation -- measured rather than swept, "
        "which would let the conjunction score it at B5 instead of leaving the route to an arrest "
        "term that a resting cell is immune to"),
    "ACCESS TO THE COVERINGS AND THE EYE": (
        "no basis at all",
        "TWO sites, not three: the BRAIN row has been answered by its proxy and moved out of this "
        "entry, see the passing list. What remains is the fluid around the brain and the eye, where "
        "no agent in the catalogue has a measured level in this disease in any species, and the "
        "NOT REACHABLE mark still rests on an absence rather than on a measurement of exclusion. "
        "The one figure that exists is a RATIO (the MEK inhibitor's five-fold rise when both efflux "
        "pumps are deleted in mice), which says the drug is pumped out of a normal brain and says "
        "nothing about a level in either compartment. Another line in this project closed its own "
        "eye row with an ABSOLUTE concentration measured in the vitreous after local injection, "
        "which is the shape of measurement this row needs.",
        "OCCUPANCY STATED BESIDE ACCESS, because the two together are what the mark means. The "
        "necropsy series of 137 dogs reports brain in 1.5% and does NOT report the coverings "
        "separately at all, and the eye row in this line rests on ONE reported case. So these are "
        "not merely sites whose access is unmeasured; they are sites whose occupancy is a single "
        "case report or is not separately counted. That is why they carry a mark which is neither "
        "closed nor open and are deliberately left unscored, rather than being closed on a "
        "favourable inference or opened on an unfavourable one. What would move them: a measured "
        "concentration in the fluid around the brain or in the eye, for any agent on an axis the "
        "sleeping-cell route does not defeat -- and for the eye, a count of how often it is "
        "actually involved, which one case cannot supply."),
    "NO PROGRAMME IN THE CATALOGUE SURVIVES TEN YEARS": (
        "a verdict, not a missing number",
        "Every agent with measurable exposure breaks the one-in-three organ budget somewhere "
        "across ten years, and giving the whole catalogue at once fails the marrow outright. This "
        "is computed from the trials' own event counts per dog-day, not assumed.",
        "nothing: it is the reason the path has to clear and STOP rather than hold, and it is a "
        "result of the line rather than a gap in it."),
    "NO PROGRAMME IN THE CATALOGUE CLEARS WHAT EARLY DETECTION LEAVES": (
        "a verdict, not a missing number, and it is THE answer to the ten-year question -- stated "
        "as the CONDITION and not as either tail, per B.13",
        "NO DRUG-SIZED KILL CLEARS, AT ANY POINT OF ITS OWN SPREAD -- that is the part of this "
        "verdict that holds unconditionally. RADIATION CLEARS CONDITIONALLY, and the condition is a "
        "cut on the dog: a definitive course clears the primary in any dog whose tumour halves at "
        "or below 2.29 Gy, 53% of the measured spread, and a distant deposit at 2.8 Gy, 62%. The "
        "earlier wording of this entry read the same measured input at its FIFTH PERCENTILE and "
        "said nothing clears, which states a one-in-twenty dog as the answer; two code paths were "
        "reading one input at different points and reporting opposite verdicts. "
        "The screened cohort's tumour is 1.1 cm3 at detection, which at 1e8 to 1e9 cells per cm3 "
        "is 8.0 to 9.0 log10 of cells, and a deposit too small to see on staging is 6.2 to 7.2. "
        "Across 4,500 programmes, the most any of them removes with drugs alone "
        "inside the days its agents can be given is 1.8 log10, 2.3 with the arrest agent. "
        "The model is CALIBRATED by that "
        "same arithmetic: a complete remission in this disease is about 1.4 log10, because the "
        "smallest mass these trials measure is 0.04 cm3, and 13 of 21 dogs on electrochemotherapy "
        "had one. So the model reproduces the remissions the record reports and says they stop six "
        "to eight logs short of the last cell, which is what the 175 to 304 day progression-free "
        "intervals are measuring.",
        "an agent with a RADIATION-sized log kill, which no drug in this catalogue has. The "
        "definitive course clears the primary in a dog whose tumour halves at or below 2.29 Gy, "
        "53.5% of the MEASURED organoid spread; the addressed alpha emitter at the top of its "
        "measured lesion-dose range clears 99.7% of it. Both are decidable conditions on the dog, "
        "not odds, and neither is a measurement that is missing."),
}

# ---------------------------------------------------------------------------------------------
# Graded PASSES. None of these may be presented as open, including in softened wording such as
# "has never been measured in this tumour" or "rests on a transfer rather than an effect size".
# ---------------------------------------------------------------------------------------------
_PASSING: dict[str, tuple[str, str]] = {
    "THE PER-DOG CUT FOR THE DRUGS": (
        "DERIVED",
        "CLOSED, and closed by a different route than the one this entry used to point at, which is "
        "the part worth keeping. The entry formerly said the drug analogue of the radiosensitivity "
        "spread was measured and merely not extracted, and named the organoid series as the place to "
        "extract it from. Tested rather than assumed, that series CANNOT supply it: its viability is "
        "read after three days, which resolves a per-day rate only above 0.074, and the largest rate "
        "in this catalogue is 0.011 -- 6.8 times smaller (kinetics.what_a_three_day_assay_can_"
        "resolve). So the dish measures that between-dog variation EXISTS, in a different quantity, "
        "and its size does not transfer. The same arithmetic clears the backbone: the dish's nil "
        "result for a COX inhibitor in 0 of 4 organoids moves viability by 2.5% at the measured "
        "0.0086/day, so it is no evidence against that attribution. The cut is instead derived where "
        "the variation is measured on the CLINICAL quantity: HER2 prevalence, 56 of 90 over three "
        "series, with the trial's own finding that overexpression was associated with response. "
        "kinetics.the_per_dog_drug_cut splits the arm preserving its pooled response and sweeping the "
        "one unmeasured number; closure.who_the_programme_closes re-solves the conjunction for each "
        "dog. Direction unchanged and still not one-way: the pooled rate flatters the dog without "
        "the target and understates the dog with it."),
    "AN ABSENT TARGET WAS SCORED AS A ROUTE AND NOT AS A STATE": (
        "DERIVED",
        "FOUND AND FIXED, not open. 'Low HER2 at detection' was in the escape ledger as route A3 and "
        "nowhere else, so it removed the HER2 agents from one row of the table and left them scoring "
        "on the other thirty-one, while the state field carrying the same fact touched no rate at "
        "all. The arithmetic showed it: the dog WITHOUT the target closed 455 cells against 438 for "
        "the dog with it, because it was scored on one extra route and closed every site of it. An "
        "absent target is now a STATE that removes its agents at every site, and A3 is silenced in "
        "both states rather than scored in one. The two now close the same count. Do not re-raise "
        "it: closure._state_silences_agent is the code path, and across_the_state is the check."),
    "THE HER2 AGENT IS IN THE PROGRAMME AND DECIDES NOTHING IN IT": (
        "DERIVED",
        "NO LONGER TRUE, AND THE CHANGE IS RECORDED RATHER THAN THE ENTRY DELETED. While the arrest "
        "term lowered the bar at every route, this agent gained no cell at any value in its range, "
        "and that is what the entry said. Taking the arrest credit away from the two routes that "
        "defeat the arrest agent's own axis (B.25) reopened A5, which is a row this agent CAN close. "
        "It now gains 14 cells, 422 to 436, at a kill of 0.0146/day and above, and still nothing "
        "below that. The threshold is not a round number: 0.0146/day is the per-dog cut's own "
        "TARGET-POSITIVE concentrated rate, so this is the per-dog derivation of B.15 becoming "
        "decision-relevant rather than a coincidence. The grade is therefore: INERT at the pooled "
        "response rate, LOAD-BEARING at the rate the same derivation gives a target-positive dog. "
        "What stands from the old entry: it is still short on the clearance axis at eight times the "
        "pooled rate, and removing it is still a judgement about harm rather than closure, the worst "
        "organ load being 0.145 either way. Kept in this list because the question 'does this agent "
        "do anything' has a computed answer that must be read rather than re-asked; it is NOT a "
        "licence to quote the inert half."),
    "AN ORGAN AXIS CHARGED THE CLASS ANCHOR RATHER THAN THE AGENT'S OWN COHORT": (
        "DERIVED",
        "NAMED AND NOT LOAD-BEARING, which rule 11 says is not a gap. The gate reads an agent's "
        "DECLARED organ list, so a declared organ with no harm entry is charged the class at its "
        "maximum tolerated dose (0.82-0.999 over a course, outside the budget at any dose) while an "
        "undeclared one is charged nothing. Nineteen pairs ride that anchor; nine belong to agents "
        "with no cohort anywhere, where it is the only thing there is to charge. Of the ten that do "
        "have a cohort, SIX agents cross back inside the budget when the axis is bounded as a "
        "zero-event count in their own cohort. None of the six changes a verdict: four carry no kill "
        "at all, and the two that look like the catalogue's largest kills carry NEGATIVE increments "
        "against the screened comparator (-0.0122 and -0.0115 per day), floored at zero. Added at "
        "full dose, singly and together, the conjunction and the clearance are both UNMOVED under "
        "kills-add and winner-takes-all alike -- and that holds for a structural reason rather than "
        "a tested-once one, since every one of the six contributes a kill of exactly zero at every "
        "cell, which a test asserts. The anchor OVER-charges, so it "
        "cannot have inflated a closure; it can only keep an agent out, and here it keeps out no "
        "agent that would matter. toxicity.what_the_class_anchor_excludes reports the bound."),
    "ACCESS TO THE BRAIN": (
        "MEASURED",
        "ANSWERED BY ITS PROXY, and it may never be re-raised as 'no agent has a measured level in "
        "brain tissue'. Rule 14: 'can the drug reach the brain' has an operational form that has "
        "already been assayed -- a concentration in RESECTED brain tumour tissue, and a target "
        "engagement readout in the same tissue. Both exist for lapatinib, which is in the reported "
        "programme, and both run AGAINST it. In resected brain deposits the drug reaches 1.0 to 6.5 "
        "micromolar, with a tumour-to-serum ratio varying 0.19 to 9.8 (Morikawa 2015). Behind an "
        "INTACT barrier -- a primary CNS tumour rather than a leaky metastasis -- the ratio is 10 "
        "to 20 percent of plasma, and the target pathway was inhibited in 0 of 8 patients' fresh "
        "tumour (Fouladi 2013). So the answer is REACHED BUT NOT ENGAGED, measured in the "
        "compartment at issue, which is stronger and worse than the absence it replaces: a negative "
        "in the compartment is evidence about that compartment. Rule 15 direction: same compound, "
        "different species and tumour, so what transfers is exposure; lapatinib is an efflux-pump "
        "substrate and the canine barrier has functional pumps, so the human figures are a CEILING "
        "for the dog. The brain row therefore splits on barrier state exactly as the site table "
        "already splits it."),
    "DIFFERENTIATION": (
        "DERIVED",
        "ASSESSED, and it may never be re-raised as 'no differentiating agent has been tested'. "
        "Searching the concept finds nothing, which is why it sat open; searching its MEASURABLE "
        "PROXY under rule 14 finds it already in the catalogue. The proxy for differentiation -- "
        "cells leaving the dividing pool without dying -- is growth arrest without shrinkage, and "
        "two arms have exactly that shape: stable disease in 30 of 37 dogs with a median survival "
        "of 149 days, which fits as 88% of the growth rate removed, and metronomic chlorambucil at "
        "52%. Read as a KILL it comes out negative and is floored at zero, because a kill is a "
        "difference from a comparator that shrinks. Carried as a fraction of growth removed, never "
        "summed with a kill, it lifts the winner-takes-all verdict substantially -- though SEE B.25, "
        "which found a large part of that lift was the arrest credit being applied at the two routes "
        "that DEFEAT the arrest agent, and took it back. It "
        "contributes nothing to clearance and cannot, by mechanism: multiplying a rate never drives "
        "it below zero. See B.12 and kinetics.arrest_not_kill."),
    "THE GROWTH RATE OF THIS TUMOUR": (
        "DERIVED",
        "Not typed in anywhere. Fitted from the progression counts of the cisplatin-alone arms (13 "
        "of 24 progressing by day 42) through the same threshold logic as every kill rate: median "
        f"{K.growth_prior(n=4000)['median_per_day']:.4f} per day, 5th to 95th percentile given "
        "beside it. Every margin on the line is read against this bar and against its spread, not "
        "against its middle alone."),
    "THE KILL RATE OF EVERY AGENT": (
        "DERIVED",
        "No kill rate is a literal. Each arm's net rate is fitted from its own response counts, "
        "with the assessment window read out of the trial's text and held COMMON across any "
        "comparison, because the window belongs to the schedule and not to the tumour. Seventeen "
        "of the twenty-six arms turn out to be no better than the comparator, which is what a "
        "derivation that is not tuned looks like."),
    "THE DRUG LEVEL DEEP IN THE BLADDER WALL": (
        "MEASURED, in the compartment at issue",
        "The instilled drug halves every 500 micrometres of depth in the dog's own bladder wall: "
        "24 micrograms per gram under the lining against 1 at two millimetres. That is the proxy "
        "for 'reaches the muscle', measured in the dog, and it is why an instilled drug is marked "
        "PARTLY REACHES at the primary rather than REACHES."),
    "THE CONJUGATES AND THE CHECKPOINT ANTIBODY": (
        "TRANSFERRED, with a written direction",
        "None has been given to a dog with this disease, and that is not a gap under this bar. "
        "Each carries a written comparison: the response share is transferred, the spread is "
        "borrowed from the canine arms, both are read at the canine window, and the human-window "
        "value is reported beside it. The checkpoint antibody's transfer comes out NEGATIVE in "
        "this disease and is carried as such rather than dropped."),
    "THE ADDRESSED RADIONUCLIDE'S DOSE TO A DEPOSIT": (
        "TRANSFERRED, from a measurement in the compartment at issue",
        "The quantity the open route turns on is the absorbed dose in a deposit, and it has been "
        "measured lesion by lesion in people: 8.3 to 58.2 Gy from ONE cycle, in lesions of 0.4 to "
        "1.7 cubic centimetres, which is this size class. The written comparison names the "
        "different address, the different particle and the species, and says which way each "
        "pushes. Preferring this to a rodent uptake ratio is the project's own rule."),
    "THE NATURAL KILLER CELLS": (
        "EXISTS TODAY in dogs; the rate SWEPT, not catalogued",
        "Given to live dogs by two independent groups with no serious adverse event, and the one "
        "canine outcome (5 of 10 free of spread at six months, one dog 17.9 months) is recorded. "
        "The rate in THIS disease is swept rather than entered, with the dominant unknown named. "
        "Absence of canine data in this tumour is not a reason to exclude the class, and the line "
        "does not report the sweep as a closure."),
    "THE SIDE-EFFECT RATES WITH NO CANINE ANCHOR": (
        "CLASS ASSUMPTION, labelled in code",
        "Nine agents have no measured event count. Their load is not swept flat, because a flat "
        "prior is generous rather than neutral: it is anchored on the drug class at its maximum "
        "tolerated dose and reduced along a probit in log dose. Every one of them is listed by "
        "name by `bladder_agents.validate()`."),
    "LOW OXYGEN IN THIS TUMOUR": (
        "MEASURED, and not raised",
        "Ten tumours against ten normal bladders, by staining and by RNA sequencing: the marker was "
        "1.3-fold and not significant. No route is charged for it. The authors' own limit is kept "
        "in the record: they measured that marker, not every protein of low oxygen."),
    "OBSTRUCTION": (
        "DECIDED, on four tests",
        "It is a death mode of the dog and not an escape route of a cell, and it is wired into the "
        "survival calculation where it bites: a stent that kills nothing takes the three-year net "
        "from +0.177 to +0.236. Asking again whether it is a route re-opens a decision that has "
        "four written tests behind it."),
    "THE HORIZON THE VERDICT IS READ AT": (
        "DECLARED, and stated rather than used as a constraint",
        "The owner's criterion is ten or more years and this line does not substitute a shorter "
        "one. But the criterion has to be said out loud: the screened cohort's own entry rule is "
        "dogs aged SIX OR MORE, and the predisposed breed's life expectancy at birth is 12.72 years "
        "-- the LONGEST of any breed across 30,563 dogs in UK life tables, against 11.23 for all "
        "breeds. So a ten-year durable response in this disease means a dog alive at SIXTEEN. For "
        "most of these dogs the horizon is longer than the life they have left, which does not "
        "excuse the eight-log clearance shortfall but does say what else stands between this dog "
        "and ten more years. The quantity that would refine it is the breed's CONDITIONAL life "
        "expectancy at the age of diagnosis, which the same life tables contain and this line has "
        "not read out of them; until it does, the figure here is the at-birth one and is labelled "
        "as such. Reported beside the verdict, never used to lower the bar."),
    "A METABOLIC DEPENDENCY": (
        "TRANSFERRED, and the highest-value item in the line now that it is assessed",
        "ASSESSED, and the proxy is what made it findable: not 'is this tumour dependent on "
        "something' but the enzyme that lets a cell make its own arginine, which is NEGATIVE IN 40% "
        "of bladder tumours across 478 patients, by epigenetic silencing, with arginine depletion "
        "synthetically lethal in exactly those cells and confirmed independently in 635 more. "
        "Canine tumour lines die to arginase while healthy canine marrow progenitors survive nine "
        "days of it -- a window measured in the DOG and in this budget's limiting organ. Two human "
        "trials give the toxicity: no dose-limiting event in 9, one grade 3 in 10. The agent's "
        "kill is SWEPT, never catalogued, because both trials gave it with cisplatin and "
        "pemetrexed with no arginine-free control arm; swept, it clears the 95th percentile of "
        "growth in 68% of its range. It is the ONLY axis here besides radiation whose depth is not "
        "transferred from the primary, because the drug acts on the blood and never has to arrive "
        "at the deposit. It closes a STRATUM, not the disease, and route A8 says why: an "
        "epigenetic silencing can be restored without a mutation. Languages searched: English, "
        "Japanese, Chinese, Korean; the others added nothing on this axis in this disease."),
    "THE TWO ROUTES THE KILL-MECHANISM AUDIT ADDED": (
        "CLOSED by adding them, not open",
        "The natural killer cell and the macrophage had no route against them until the escape "
        "list was audited against the ways a tumour can be KILLED. Both routes now exist, each "
        "sourced on canine material. The finding is a repair, and re-listing 'the ledger was built "
        "from T-cell literature' as an open gap would be re-raising a fixed defect."),
}


def _corner_condition_text() -> str:
    """Computed, not stored: the same number the page and the documents quote."""
    need = R.the_candidate(n=2_000)["what_would_have_to_be_true"]
    lo, hi = E.value("alpha.lesion_dose_per_cycle_gy")
    return (f"needs {need['at_a_typical_canine_sensitivity_Gy']} Gy per course at a typical canine "
            f"sensitivity and {need['at_the_worst_canine_sensitivity_and_fastest_growth_Gy']} Gy at "
            f"the worst, against {lo} to {hi} Gy measured in a human deposit from one cycle.")


def failing() -> dict:
    """Exactly what is genuinely open. The answer to 'what is still open' is this and nothing else."""
    return {k: {"grade": OPEN, "kind": kind, "why": why, "what_would_close_it": closes}
            for k, (kind, why, closes) in _FAILING.items()}


def wrongly_reported_as_gaps() -> dict:
    """Graded PASSES. Presenting any of these as open re-grades against demonstration."""
    return {k: {"grade": PASSES, "as": grade, "stored_reason": reason}
            for k, (grade, reason) in _PASSING.items()}


# ---------------------------------------------------------------------------------------------
# The conditions. Rule 12: the verdict is a conjunction with a finite list of conditions, each with
# a status -- never a probability.
# ---------------------------------------------------------------------------------------------
def _additivity_detail() -> dict:
    from . import bladder_closure as C
    from . import bladder_programme as P
    return C.does_the_verdict_depend_on_the_kills_adding(P.REPORTED_PROGRAMME)


def _additivity_status() -> str:
    got = _additivity_detail()
    return ("NOT MET: the verdict is reported at winner-takes-all and depends on partial addition"
            if got["depends_on_addition"] else
            "MET: the verdict holds even when only the strongest agent counts on each route")


def _additivity_text() -> str:
    got = _additivity_detail()
    by = got["by_additivity"]
    parts = ", ".join(f"{name} {v['closed']} closed and {v['open']} open" for name, v in by.items())
    return (f"the reported programme, read three ways: {parts}. "
            f"{got['cells_that_only_close_if_kills_add']} cells close only if the kills add, and "
            f"the verdict is reported at {got['the_verdict_is_reported_at']}. The cells that turn on "
            f"it are the signal-independent blood supply row, which closes on the permissive reading "
            f"and is open at winner-takes-all; the sleeping-cell row is open under BOTH, so the "
            f"additivity question does not reach it.")


def conditions() -> dict:
    return {
        "C1. the kills add": {
            "status": _additivity_status(),
            # COMPUTED by the function this entry names, as C2's detail already was. It used to be
            # hand-typed -- "8 cells open if the kills add, 16 in quadrature, 186 at
            # winner-takes-all" -- and those were the figures of a run several corrections ago. A
            # stored number in an audit entry reads as a finding for exactly as long as nobody
            # recomputes it, and no test can fail on prose.
            "detail": _additivity_text(),
            "tested_by": "bladder_closure.does_the_verdict_depend_on_the_kills_adding"},
        "C2. a distant deposit takes up enough of an addressed radionuclide": {
            "status": "MET BY TRANSFER, and it is the condition the open route turns on",
            "detail": _corner_condition_text(),
            "tested_by": "bladder_corner.the_candidate"},
        "C3. the programme clears and stops": {
            "status": "MET, and forced",
            "detail": "no agent can run ten years inside the budget, so a holding plan is ruled out "
                      "by the gate rather than by preference.",
            "tested_by": "bladder_toxicity.no_agent_can_hold_for_ten_years"},
        "C4. the early curve is not worse than standard care": {
            "status": "BINDING, and it rejects the heaviest programme",
            "detail": "the heavier-radiation programme has the best local control and is BEHIND "
                      "standard care from 30 to 540 days because of a 31% stricture risk.",
            "tested_by": "bladder_net_survival.the_gate_bites"},
        "C5. the lining is treated or watched": {
            "status": "NOT MET by any agent; it is a surveillance condition",
            "detail": "the mutant field gives about 0.105 new primaries a year, around 65% over "
                      "ten years, so a clearing programme that ignores the lining does not hold "
                      "the ten-year horizon however well it clears the first tumour.",
            "tested_by": "bladder_escapes.ROUTES['E1']"},
    }


def caveat_consumption() -> dict:
    """The right question is not whether a caveat is honest but whether it changes a number."""
    return {
        "the growth bar's spread": {
            "live": True,
            "how": "every margin is read at the 5th, 50th and 95th percentile; the corner is open "
                   "at all three, which is what makes it a rate and not a kind of dog"},
        "the window the trials read responses at": {
            "live": True,
            "how": "holding it common changed which arm looks better; the own-schedule rate is "
                   "reported beside it"},
        "'transferred, not measured' on the conjugates": {
            "live": True,
            "how": "the transferred kills enter at the canine window, and a transfer below the "
                   "comparator adds nothing rather than subtracting"},
        "'the rate is swept, not catalogued' on the two new agents": {
            "live": True,
            "how": "both are in the catalogue with NO kill, so they contribute zero to the "
                   "deterministic table: the eight open cells stay open with them in the "
                   "programme, which is the test that the label is doing work"},
        "the class assumption on nine agents' harm": {
            "live": True,
            "how": "it is what rejects the five-marrow-drug programme; removing it would pass a "
                   "programme the gate currently refuses"},
        "'single case' on the eye and the joint": {
            "live": False,
            "how": "both rows are scored like any other, so the mark is documentation. It is kept "
                   "because the count is one dog and a reader should know."},
    }


def validate() -> dict:
    both = set(_FAILING) & set(_PASSING)
    if both:
        raise ValueError(f"graded both open and passing: {sorted(both)}")
    for k, (_, why, closes) in _FAILING.items():
        for word in ("has not been demonstrated", "no canine data", "not been shown in dogs"):
            if word in why.lower() or word in closes.lower():
                raise ValueError(f"{k} is graded open for absence of demonstration, which the bar "
                                 f"rules out")
    for k, v in conditions().items():
        if not v["status"] or not v["tested_by"]:
            raise ValueError(f"condition {k} carries no status or no code path")
    inert = [k for k, v in caveat_consumption().items() if not v["live"]]
    return {"failing": len(_FAILING), "passing": len(_PASSING), "conditions": len(conditions()),
            "caveats_live": len(caveat_consumption()) - len(inert), "caveats_inert": inert,
            "ledger": E.validate(), "routes": X.validate()["routes"],
            "kill_mechanisms": X.validate_kill_mechanisms()["mechanisms"],
            "site_rows": S.validate()["rows"], "agents": G.validate()["agents"],
            "budget": TOX.BUDGET, "comparator_days": N.COMPARATOR["median_days"]}
