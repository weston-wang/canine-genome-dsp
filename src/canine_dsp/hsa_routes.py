"""Is the open corner physically occupiable, which axes are left, and the verdict as ROUTES.

Wes, 2026-12-30: "First check if the remaining 6% is even physically possible. If it still
is, then get creative and see if there's an axis that we missed. Also why is it in
percentage? Should it be discrete routes".

He is right about the third point and the repository already said so: CLAUDE.md rule 12
requires closure to be reported as a decidable conjunction, never as odds. Leading with
"96% of the space" broke that rule. This module replaces the headline.

Languages searched on this pass: English, Japanese, Chinese, Korean, German.
"""

from __future__ import annotations

from math import exp, log

# ---------------------------------------------------------------------------
# 1. CAN THE CORNER EXIST?
#
# The corner was described as "the macrophage activator's effect while dosing is below
# the growth rate".  Written out of hsa_horizon.draw() it is exactly m0 < 1, where
#     hazard ratio  hr ~ min(exp(N(-0.80, 0.37)), 1)
#     time gained   = control * (1/hr - 1),  control ~ U(126, 172) days
#     m0            = gained / (56 + tau * (1 - exp(-span/tau)))
# so m0 is the trial's total time gained spread over the window it was gained in.
# ---------------------------------------------------------------------------

CORNER_IS_ONE_NUMBER = {
    "finding": "the corner is not a biological state of the tumour. It is one number: how "
               "well the macrophage activator really works. Over 400,000 draws, membership "
               "of the corner correlates with the GROWTH RATE at r = 0.002, with the "
               "persistence of the activator's effect at r = 0.17, and is decided almost "
               "entirely by the hazard ratio.",
    "the_boundary": "below a hazard ratio of about 0.5 the corner is empty; between 0.6 and "
                    "0.8 half of the draws are in it; above 0.8 every draw is. The corner is "
                    "the statement 'the activator is weaker than a hazard ratio of about 0.59'.",
    "consequence": "no search over tumour biology can prune it, because no tumour property "
                   "puts a dog in it.",
}

TRIAL_ANCHOR = {
    "trial": "Vail 1995, randomised multi-institutional, 32 dogs with splenic disease and no "
             "gross metastasis, splenectomy plus doxorubicin/cyclophosphamide, randomised to "
             "the liposomal macrophage activator or placebo liposomes. Significantly longer "
             "disease-free survival (p = 0.037) and overall survival (p = 0.029). "
             "PMID 9815908, no DOI.",
    "internal_check": "the model's prior, log hazard ratio ~ N(-0.80, 0.37), implies "
                      "z = 2.16 and a two-sided p of 0.031. The trial reported 0.029 and "
                      "0.037. So the prior IS this trial's own sampling distribution, "
                      "correctly specified -- which also means its weak tail is the trial's "
                      "own uncertainty and not a safety margin someone added.",
    "ci": "the trial's own 95% interval on the hazard ratio is 0.218 to 0.928.",
}


def occupiability(mc_corner: float = 0.1481, above_ci: float = 0.1678,
                  pinned_at_one: float = 0.1034) -> dict:
    """How much of the corner the randomised trial itself excludes.

    Figures are from a 400,000-draw regeneration of hsa_horizon.draw(seed=41,
    persistence_max_days=84), the same draws the headline was computed over.
    """
    pruned = mc_corner * (1.0 - above_ci)
    return {
        "corner_as_drawn": mc_corner,
        "share_of_corner_above_the_trials_own_95pc_upper_bound_0.928": above_ci,
        "share_of_corner_pinned_at_hazard_ratio_exactly_1": pinned_at_one,
        "why_that_is_an_artefact": "draw() applies min(..., 1.0) to the hazard ratio, which "
                                   "piles 1.5% of all draws, and a tenth of the corner, on "
                                   "'the drug did nothing'. A trial that rejected the null "
                                   "at p = 0.03 excludes that. The truncation is a modelling "
                                   "convenience, not evidence.",
        "corner_after_pruning_to_the_trial_ci": round(pruned, 4),
        "verdict": "MOSTLY OCCUPIABLE. About one sixth of the corner is excluded by the "
                   "activator's own randomised trial, because it requires an effect weaker "
                   "than the trial's 95% lower limit on benefit. The other five sixths "
                   "cannot be pruned: they are the ordinary uncertainty of a 32-dog trial, "
                   "not an exotic state. Pruning moves the corner from 0.148 to 0.123 of the "
                   "sampled space and the part still open after the second agent from about "
                   "3.3% to 2.7%.",
    }


# ---------------------------------------------------------------------------
# 2. AXES NOT PREVIOUSLY WORKED.  Each is recorded with what it would have to deliver.
# ---------------------------------------------------------------------------

AXES = (
    {
        "axis": "TIMING AND SEQUENCE between agents",
        "status": "HIT, and it acts on the corner's own parameter",
        "finding": "the activator's own randomised programme in dogs shows the sequence "
                   "matters. Given AFTER four cycles of chemotherapy it gave a significant "
                   "survival benefit (14.4 against 9.8 months, p < 0.01); given CONCURRENTLY "
                   "with chemotherapy, in a second randomised trial of 64 dogs, it gave none "
                   "(10.3 and 10.5 against 7.6 months, no significant difference). Dogs given "
                   "it after chemotherapy lived significantly longer than those given it "
                   "concurrently (p < 0.04). Kurzman 1995, PMID 9815961, no DOI.",
        "mechanism": "chemotherapy suppresses the monocyte and macrophage compartment this "
                     "agent works through, so giving the two together blunts it.",
        "bearing_on_the_corner": "TESTED, and the first reading of it was wrong -- see "
                                 "SEQUENCE_TEST. Delaying the course was coded and run; it "
                                 "costs clearing rather than buying it, and the same-disease "
                                 "trial used the concurrent schedule, so the concurrent "
                                 "effect size is correctly applied to the concurrent "
                                 "schedule. Read properly, the finding argues for the course "
                                 "EXTENDING WELL PAST the chemotherapy block, which the "
                                 "recorded 72-week course already does against a 16-week "
                                 "block.",
        "limits": "rule 10: this is osteosarcoma with cisplatin, so it is INDIRECT for this "
                  "tumour. Rule 15: the direction is supported (after >= concurrent) but the "
                  "magnitude is not identified, and Vail 1995 gave the agent concurrently in "
                  "THIS tumour and still reached significance. So this is carried as a "
                  "schedule CONDITION, not as a new effect size.",
    },
    {
        "axis": "SYNTHETIC LETHALITY against this tumour's own lesions",
        "status": "SEARCHED AND EXCLUDED, for a stated scientific reason (rule 13)",
        "finding": "the lesions are known: somatic mutations in PIK3CA, TP53, PTEN and PLCG1 "
                   "in more than half of 20 exome-sequenced splenic cases (Wang 2017, PMID "
                   "29190660, 10.1371/journal.pone.0188667), and candidate drivers in 14 of 27 "
                   "dogs with TP53 at 30%, PIK3CA 15%, AKT1 11% and CDKN2AIP 11% (Wong 2022, "
                   "PMID 35867969, 10.1371/journal.pone.0264986). A LICENSED agent matches: "
                   "alpelisib had a significant antitumour effect against PIK3CA-mutated "
                   "canine lines from this tumour, and no significant effect on canine mammary "
                   "lines carrying the same mutation, which is a specificity control rather "
                   "than a null (Maeda 2022, PMID 35234262, 10.3892/or.2022.8295; Japanese).",
        "why_excluded": "PREVALENCE, not absence of data. The corner needs the target in at "
                        "least 87% of dogs; PIK3CA is in 15%, and PIK3CA with AKT1 together "
                        "26%. Second and independent reason: Wong 2022 found extensive "
                        "INTRATUMOURAL heterogeneity on multi-region sequencing, consistent "
                        "with branched evolution, so even in a mutant dog the mutation is not "
                        "in every region of the tumour. A targeted agent cannot carry a "
                        "closure that has to hold everywhere.",
        "what_it_would_have_to_deliver": "a lesion present in 87% of dogs AND clonal rather "
                                         "than regional. TP53 at 30% is the commonest and "
                                         "still far short.",
    },
    {
        "axis": "SHIFTING WHICH ORGAN BEARS THE TOXICITY (protection or rescue)",
        "status": "THE RIGHT LEVER, AND IT CANNOT YET BE SCORED",
        "finding": "the budget, not potency, is what binds: it holds the closing agent to a "
                   "median 44% of its maximum tolerated dose, which halves its kill. A rescue "
                   "that cut the event rate on the limiting organ would buy the dose back "
                   "directly.",
        "why_not_scored": "the closing agent has never been dosed in any species, so its "
                          "limiting organ is a class assumption. There is no named organ to "
                          "protect. Scoring a rescue would mean inventing the organ first, "
                          "which is the kind of tuning the standards forbid.",
        "what_it_would_have_to_deliver": "raise the allowed dose fraction from 0.44 to about "
                                         "1.0, which takes the corner from 0.780 to 0.962 "
                                         "cleared. This is the highest-value unworked item "
                                         "on the line.",
    },
    {
        "axis": "RESENSITISING the cell instead of killing it harder",
        "status": "EXCLUDED BY THE SHAPE OF THE CORNER",
        "why": "the corner is not a resistance state. It is a state in which one agent is "
               "weaker than its trial's point estimate. There is no acquired insensitivity to "
               "reverse, so a resensitiser has nothing to act on.",
    },
    {
        "axis": "TARGETING THE ENVIRONMENT the cell needs",
        "status": "EXCLUDED BY DEFINITION, and this was already settled",
        "why": "agents of this kind slow growth rather than shrink the tumour, and "
               "hsa_horizon.CORNER_REQUIREMENT excludes every brake by definition: a brake "
               "never brings kill above growth. The programme already contains one.",
    },
    {
        "axis": "WAKING DORMANT CELLS so the kill lands",
        "status": "EXCLUDED BY THE SHAPE OF THE CORNER",
        "why": "inside the corner the tumour is GROWING during dosing, which is what an "
               "effect below the growth rate means. There is nothing dormant to wake. "
               "Dormancy matters outside the corner, where it is already carried.",
    },
    {
        "axis": "NON-DRUG LOCAL CONTROL (radiation, ablation)",
        "status": "EXCLUDED, same geometry as delivery",
        "why": "it treats a place. This tumour spreads through the blood (Geisel 1986, PMID "
               "3764885), and the corner is a rate held over a scattered clone, so treating "
               "any one place does not change the rate elsewhere. Scored in hsa_delivery.",
    },
)


SEQUENCE_TEST = {
    "what_was_run": "Schedule gained an activator_after_block flag (hsa_horizon). Both "
                    "schedules were simulated over the SAME 40,000 draws, with m0 unchanged, "
                    "so the test isolates the timing and nothing else.",
    "toxicity": "identical, 0.283 on the immune axis either way: the same number of days are "
                "given, and the whole-course load counts days, not when they fall.",
    "clearing_concurrent_as_recorded": {"overall": 0.8651, "inside_the_corner": 0.2252,
                                        "outside": 0.9750},
    "clearing_if_delayed_to_follow_the_block": {"overall": 0.8385, "inside_the_corner": 0.1325,
                                               "outside": 0.9598},
    "cost_of_delaying": "2.7 points overall and 9.3 points inside the corner. Delaying removes "
                        "the activator from the 112 days of the chemotherapy block, which is "
                        "when the tumour is driven to its lowest point, so the nadir is "
                        "shallower and more cells survive to regrow.",
    "correction": "an earlier reply on this line called moving the activator 'a free change'. "
                  "It is not free. It costs clearing in simulation, and the justification is "
                  "weaker than it looked: the sequential-versus-concurrent result is from "
                  "OSTEOSARCOMA with cisplatin, whereas Vail 1995 gave this agent "
                  "CONCURRENTLY with doxorubicin and cyclophosphamide in THIS tumour and "
                  "still reached significance on both endpoints. For this disease the "
                  "concurrent arm is the measured arm.",
    "the_resolution": "the model was never inconsistent: it applies a same-disease concurrent "
                      "effect size to a concurrent schedule. What the osteosarcoma result "
                      "supports is not a delay but a course that EXTENDS past the "
                      "chemotherapy block, so that the agent is still being given once the "
                      "marrow and monocyte suppression has lifted. The recorded schedule "
                      "already does that: 72 weeks of activator against a 16-week block, so "
                      "56 of its 72 weeks fall after the block ends.",
    "decision": "KEEP the concurrent start. The flag stays in the code because it is what "
                "demonstrates the point, and because a future same-disease trial of the "
                "sequence would be scored with it.",
}


# ---------------------------------------------------------------------------
# 3. THE VERDICT AS DISCRETE ROUTES.  Rule 12, which the percentage headline broke.
# ---------------------------------------------------------------------------

WHY_NOT_A_PERCENTAGE = (
    "A share of a sampled input space reads like a probability of cure. It is not one. It is "
    "the fraction of a grid of assumptions in which a deterministic model clears the tumour, "
    "and the grid's own shape decides it: widen a prior and the percentage falls without any "
    "fact changing. Worse, in this case the percentage hides what is actually uncertain. The "
    "3.3% that was open is not a set of escape routes left unclosed. Every route is closed "
    "under the central estimate. The 3.3% is the chance that ONE agent is weaker than its own "
    "trial measured it, on routes that are otherwise closed. Saying '96%' invites the reader "
    "to think 96 dogs in 100, when the honest statement is 'every route closes, and one "
    "condition out of eight is not met outright'."
)

STALE_LAYER = (
    "hsa_deterministic_closure.conjunction() still returns no OPEN cell; failing_conditions() "
    "used to return an empty list and now RAISES StaleLedger unless the caller acknowledges the "
    "supersession (changed 2026-12-30; this sentence was not updated until 2026-12-31, which is "
    "itself the correction-propagation fault). Both predate the whole-course toxicity gate, "
    "the clear-and-stop finding and the corner, and neither has been rebuilt. That is the "
    "known weakness of the audit layer: it records judgements and cannot check them. The "
    "matrix below supersedes it for the current programme; the old function is left in place "
    "rather than silently edited."
)


def _marks() -> dict[str, int]:
    """Read the route matrix rather than restate it (see why_these_are_computed)."""
    from canine_dsp import hsa_deterministic_closure as dc

    out: dict[str, int] = {}
    for route in dc.ROUTES:
        for site in dc.Site:
            mark = dc.route_status(route, site)
            out[mark] = out.get(mark, 0) + 1
    return out


def _mark_count(mark: str) -> int:
    return _marks().get(mark, 0)


def _route_matrix_headline() -> str:
    from canine_dsp import hsa_deterministic_closure as dc

    m = _marks()
    return (f"{len(dc.ROUTES)} routes by {len(dc.Site)} sites. Under the central estimate "
            f"{m.get('CLOSED', 0)} cells are CLOSED, {m.get('PARTIALLY CLOSED', 0)} PARTIALLY "
            f"CLOSED, {m.get('OPEN', 0)} OPEN, {m.get('N/A', 0)} NOT APPLICABLE and "
            f"{m.get('NOT SHOWN OCCUPIED', 0)} NOT SHOWN OCCUPIED. The partials are route 5 "
            f"(rupture and haemorrhage) at the brain, the heart muscle, the heart sac and inside "
            f"a muscle, and route 16 (skeletal event) at mineralised bone. None of them has "
            f"anything to do with the activator.")


# Under the CENTRAL ESTIMATE of every input: activator hazard ratio 0.45 (the trial's point
# estimate, giving kill 2.85 times growth), growth 0.091/day, persistence under 12 weeks,
# residual burden at the prior median.
CENTRAL_ESTIMATE_MATRIX = {
    "programme": "doxorubicin plus one targeted-toxin cycle; macrophage activator 72 weeks; "
                 "low-dose oral chemotherapy with a bladder protectant for 2 years; vaccine "
                 "to 2.3 years; checkpoint antibody 3 months; then STOP. Plus, for the corner "
                 "only, the epigenetic inhibitor at the budget-allowed dose and the targeted "
                 "radioligand.",
    "routes_by_site": _route_matrix_headline(),
    "open_cells": _mark_count("OPEN"),
    "partially_closed_cells": _mark_count("PARTIALLY CLOSED"),
    "cells_not_shown_occupied": _mark_count("NOT SHOWN OCCUPIED"),
    "why_these_are_computed": "until 2026-12-31 these were stored literals reading '15 routes by "
                              "6 sites', 0 and 2. They stayed that way through the pass that took "
                              "the enumeration to 16 routes and 12 sites and added the third mark, "
                              "because that pass changed the cells and not the sentence counting "
                              "them. CLAUDE.md rule 11 sends the next thread to THIS module rather "
                              "than to the stale layer, so a stored count here is the worst place "
                              "on the line for one. They now read the ledger. NOT SHOWN OCCUPIED "
                              "is not a kind of closure: it means the disease has never been shown "
                              "to reach that site at all.",
}

CONDITIONS = (
    ("C1  no agent runs for ten years; the programme clears and stops",
     "MET", "the chosen schedule finishes at 2.3 years and every organ axis is inside the "
     "whole-course limit: immune 0.283, inflammation 0.228, circulation 0.20, marrow 0.172 "
     "(0.203 with the radioligand), bladder 0.134, liver 0.12, kidney 0.094, heart 0.042."),
    ("C2  the macrophage activator's true hazard ratio is stronger than about 0.59",
     "NOT MET", "it holds across roughly 85% of the activator's own 95% confidence "
     "interval and fails in the weaker sixth. This single condition IS what the old 'open "
     "corner' was."),
    ("C3  if C2 fails, a second agent independent of the activator carries the kill",
     "PARTIAL", "the epigenetic inhibitor plus the radioligand clear about four fifths of "
     "the region where C2 fails. CORRECTED, see hsa_conditions: the remainder is NOT where the "
     "budget holds the inhibitor to a low dose. The margin is positive at every dose the "
     "budget allows. The remainder is where the activator contributes nothing, which is C2 "
     "again, and where the second agent is redundant rather than additive."),
    ("C4  the epigenetic inhibitor's limiting organ is not one already loaded",
     "NOT MET", "ANSWERED on the inhibitor pass and the answer is no: the BET first-in-human "
     "studies make platelets the limiting toxicity, and marrow is already loaded. It no longer "
     "caps C3, because the dose is not what C3 turns on. Two real levers were priced "
     "(intermittent dosing, a thrombopoietin-receptor agonist with measured canine effect) and "
     "together they move closure by under half a point: binding on the objective, slack on the "
     "verdict."),
    ("C5  the activator's effect size and the activator's schedule come from the same trial arm",
     "MET", "TESTED AND CORRECTED, see SEQUENCE_TEST. The effect size in use is from Vail "
     "1995, which gave the agent CONCURRENTLY with chemotherapy in this tumour and still "
     "reached significance, so applying it to the concurrent schedule is consistent. "
     "Delaying the course to follow the block would apply a same-disease concurrent effect "
     "size to a schedule that trial did not test, and costs simulated ground."),
    ("C6  residual tumour burden after splenectomy",
     "NOT MET", "still the one item hsa_standard_audit.failing() returns: assumed, no "
     "citation and no derivation, and load-bearing because it sets the growth rate. Replaced "
     "in part by an evidence-based prior (median 0.091/day), under which the plain plan's "
     "growth tolerance is exceeded in about 40% of the space -- which is why the programme "
     "needs the activator and the second agent at all."),
    ("C7  the activator's effect does not outlast its dosing by years",
     "MET", "persistence is capped at 12 weeks in the run the headline uses. A "
     "permanent effect would make the plan look better, not worse, so the cap is the "
     "conservative choice."),
    ("C8  bleeding at the heart and in the brain is controlled",
     "PARTIAL", "WORKED, see hsa_conditions. The heart sac CLOSES mechanically: pericardectomy "
     "with resection, 20 of 23 dogs discharged, charged once at 13% rather than per session; "
     "and the drug axis is a measured negative in this exact compartment (no difference in "
     "time to recurrence or survival against pericardiocentesis alone, 67 dogs). The brain leg "
     "stays open for a geometric reason: the disease is invariably multifocal there, so no "
     "focal measure applies, and the condition reduces to whether the systemic programme "
     "suppresses seeding."),
)


def verdict() -> dict:
    """The headline, as routes and conditions rather than as a percentage."""
    grades = {}
    for name, grade, _ in CONDITIONS:
        grades.setdefault(grade, []).append(name)
    return {
        "conditions_by_grade": {g: len(v) for g, v in sorted(grades.items())},
        "routes": "every route closes at every site under the central estimate, except "
                  "bleeding at the heart and in the brain, which are partially closed.",
        "conditions_total": len(CONDITIONS),
        "met": grades.get("MET", []),
        "partial": grades.get("PARTIAL", []),
        "not_met": grades.get("NOT MET", []),
        "unknown": grades.get("UNKNOWN", []),
        "the_decisive_one": "C2. Everything the percentage was describing is this one "
                            "condition: whether the macrophage activator is as strong as its "
                            "own randomised trial measured it. One sixth of the region where "
                            "it fails is excluded by that trial. In the rest, the second "
                            "agent closes about four fifths.",
        "sensitivity_only": "if a number is wanted for robustness and not as a verdict: the "
                            "conjunction holds in about 96% of the sampled space, 97% once "
                            "the trial's own confidence interval is imposed. That figure is a "
                            "SENSITIVITY statement, per rule 12, and is not the verdict.",
    }


# ---------------------------------------------------------------------------
# 4. THE EIGHT CONDITIONS RUN TO THE GROUND (2026-12-30, Wes: "the 8 conditions need to
#    be run to the ground, if any of them fail go look for another way to close it").
#    Four fields each: what it asserts, the evidence, the status, and what closes it if
#    it fails. A failed condition with no answer in the fourth column is the real gap.
# ---------------------------------------------------------------------------

CONDITION_LEDGER = (
    {
        "id": "C1",
        "asserts": "no agent runs for ten years; the programme clears the tumour and stops.",
        "evidence": "whole-course loads on the chosen schedule: immune 0.283, inflammation "
                    "0.228, circulation 0.20, marrow 0.172, bladder 0.134, liver 0.12, kidney "
                    "0.094, heart 0.042, all inside 0.33. A zero-event record over E dog-days "
                    "projects to a hazard of 1/E, which is why nothing can be given for ten "
                    "years inside the limit.",
        "status": "MET",
        "if_it_fails": "n/a. It is met by construction: the schedule search only returns "
                       "schedules that pass.",
    },
    {
        "id": "C2",
        "asserts": "the macrophage activator's true hazard ratio is stronger than about 0.59.",
        "evidence": "Vail 1995, randomised, 32 dogs, p = 0.037 disease-free and 0.029 overall "
                    "(PMID 9815908). The model's prior reproduces that p to within 0.006, so it "
                    "is the trial's own sampling distribution. The condition holds across about "
                    "85% of its 95% interval.",
        "status": "NOT MET",
        "if_it_fails": "the epigenetic inhibitor carries the kill instead, and this is the only "
                       "condition on the list with a real answer behind it. On this pass seven "
                       "inhibitor classes were searched for a second answer and none qualified "
                       "(hsa_inhibitors). The strongest new candidate, BET inhibition, has "
                       "in-vivo activity in this tumour but suppresses proliferation rather "
                       "than shrinking the tumour, and produced no objective response in human "
                       "solid tumours.",
    },
    {
        "id": "C3",
        "asserts": "if C2 fails, a second agent independent of the activator carries the kill.",
        "evidence": "the epigenetic inhibitor at the dose the budget allows, with the targeted "
                    "radioligand. Corner cleared 0.675 alone, 0.780 with the radioligand.",
        "status": "PARTIAL",
        "if_it_fails": "CORRECTED ON A LATER PASS (hsa_conditions). This entry said the gap was "
                       "the dose the budget allows rather than the mechanism, and pointed at "
                       "the toxicity axis. The model's own margins refute it: at the "
                       "chance-constrained dose of 0.184 of the maximum tolerated dose the "
                       "worse clone's margin is +0.85 in units of growth, and it never crosses "
                       "zero anywhere in the feasible dose range. Separating failing draws from "
                       "passing ones, what distinguishes them is the activator's effect (0.08 "
                       "against 0.50) and the second agent's independence (0.21 against 0.50). "
                       "Neither is an exposure, so neither is closed by dose, schedule, "
                       "delivery or organ protection.",
    },
    {
        "id": "C4",
        "asserts": "the epigenetic inhibitor's limiting organ is not one already loaded.",
        "evidence": "CHANGED ON THIS PASS, and for the worse. It was UNKNOWN because no agent of "
                    "its kind had been dosed in any species. The BET trials are the missing "
                    "anchor: two first-in-human studies took chromatin-directed inhibitors to "
                    "their maximum tolerated dose and in both the limiting toxicity was "
                    "platelets (PMIDs 27063978 and 32989226). Marrow is already at 0.203 once "
                    "the radioligand is added.",
        "status": "NOT MET, AND NOT BINDING",
        "if_it_fails": "drop the radioligand and give the inhibitor the whole marrow budget, "
                       "which is corner 0.675 rather than 0.780. SCORED ON A LATER PASS "
                       "(hsa_conditions): organ protection was called the highest-value "
                       "unworked item on the strength of the then-0.88 shadow price (0.715 after the kill prior was re-centred), and that was a "
                       "misreading. A shadow price is a price on the OBJECTIVE, not on the "
                       "VERDICT. Freeing the marrow budget from 0.33 to 0.45 raises the allowed "
                       "dose from 0.44 to 0.50 of the maximum tolerated dose and moves closure "
                       "by about 0.3 of a point. Both levers are real -- an intermittent "
                       "schedule is what the class is dosed on in people, and a "
                       "thrombopoietin-receptor agonist raised platelets in all five dogs it "
                       "was given to -- and both are nearly worthless here. The agonist also "
                       "carries a rule-15 direction AGAINST it: it acts upstream of the step "
                       "this class blocks.",
    },
    {
        "id": "C5",
        "asserts": "the activator's effect size and its schedule come from the same trial arm.",
        "evidence": "SEQUENCE_TEST. The effect size is from a trial that dosed concurrently in "
                    "this tumour, and the schedule doses concurrently. Delaying was coded and "
                    "run and costs 2.7 points overall, 9.3 inside the corner.",
        "status": "MET",
        "if_it_fails": "n/a.",
    },
    {
        "id": "C6",
        "asserts": "the residual tumour burden after splenectomy is within the assumed range.",
        "evidence": "the single item hsa_standard_audit.failing() returns: assumed, no citation "
                    "and no derivation, and load-bearing because it sets the growth rate. The "
                    "evidence-based growth prior gives a median of 0.091/day against a plain-plan "
                    "tolerance of 0.0839.",
        "status": "NOT MET",
        "if_it_fails": "it is not a route and no agent closes it: it is an INPUT, and the "
                       "programme is already built to survive its whole range rather than to "
                       "assume a value. What would close it is a measurement, which the "
                       "standards rule out as an answer, so the honest statement is that the "
                       "plan is designed around it: the activator and the second agent are in "
                       "the programme precisely because the plain plan fails at the median of "
                       "this prior.",
    },
    {
        "id": "C7",
        "asserts": "the activator's effect does not outlast its dosing by years.",
        "evidence": "persistence capped at 12 weeks in the run the headline uses. A permanent "
                    "effect clears 0.19 of the space and a fading one 0.87, so the cap is the "
                    "conservative choice in the direction that matters.",
        "status": "MET",
        "if_it_fails": "the plan improves, not worsens. No action.",
    },
    {
        "id": "C8",
        "asserts": "bleeding at the heart sac and in the brain is controlled.",
        "evidence": "the two partially closed cells in the route matrix. Cancer control closes "
                    "at both sites; the bleeding does not.",
        "status": "PARTIAL: HEART SAC CLOSED, BRAIN OPEN",
        "if_it_fails": "RUN TO THE GROUND ON A LATER PASS (hsa_conditions.C8_HEART_SAC and "
                       "C8_BRAIN). The heart sac closes on the MECHANICAL axis, not the drug "
                       "axis: pericardectomy with resection of the mass, 20 of 23 dogs "
                       "discharged and median survival 175 days with adjuvant chemotherapy "
                       "(Weisse 2005, PMID 15742699), charged ONCE at 13% rather than per "
                       "session, which is why a figure larger than the one that disqualified "
                       "chemoembolization is affordable here. The drug axis is a measured "
                       "NEGATIVE in this exact compartment and presentation: 67 dogs, no "
                       "difference in time to recurrence or survival (Murphy 2017, PMID "
                       "27669112). The brain leg does not close and the reason is geometric "
                       "rather than a missing number: CNS involvement in this tumour is "
                       "invariably multifocal (Marr 2021, PMID 33302811), so no focal measure "
                       "applies, and the brain lesions carry the primary's own marker "
                       "(Sabattini 2024, PMID 38112225), so the leg reduces to whether the "
                       "systemic programme suppresses seeding. Also on the earlier pass: "
                       "lipophilic statins "
                       "reduced tissue factor at both messenger RNA and protein level in cells "
                       "from this tumour, and the target enzyme is present in tumour tissue and "
                       "absent in normal vein and spleen (Kobayashi 2024, PMID 39319370). "
                       "Tissue factor drives this tumour's coagulopathy, so this is the only "
                       "agent found anywhere on this line that acts on the bleeding rather than "
                       "on the cancer. It has no in-vivo rate, so it is a candidate for C8 and "
                       "not a closure.",
    },
)


def ledger() -> dict:
    """The eight conditions with their status and what answers each one if it fails."""
    by_status: dict[str, list[str]] = {}
    for c in CONDITION_LEDGER:
        by_status.setdefault(c["status"], []).append(c["id"])
    unanswered = [c["id"] for c in CONDITION_LEDGER
                  if c["status"] not in ("MET",) and "nothing found" in c["if_it_fails"]]
    return {
        "conditions": len(CONDITION_LEDGER),
        "by_status": by_status,
        "with_no_answer_at_all": unanswered,
        "conservative_headline": {
            "corner_cleared": 0.675, "whole_space_cleared": 0.946,
            "why_lower_than_0.780": "C4. The 0.780 figure assumed the closing agent and the "
                                    "radioligand sit on different organ axes. The BET trials "
                                    "make platelets the likely limiting organ for the closing "
                                    "agent, which is the radioligand's axis, so the pairing can "
                                    "no longer be assumed. Reported as a SENSITIVITY figure, "
                                    "not as the verdict.",
        },
    }
