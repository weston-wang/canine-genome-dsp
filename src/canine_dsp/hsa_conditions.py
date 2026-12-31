"""C3, C4 and C8 run to the ground: a closing path for each, or the plain reason there is none.

Wes, 2026-12-30: "the 8 conditions need to be run to the ground, if any of them fail go look
for another way to close it", and then again: "I thought I told you to run those 8 conditions
to the ground."

The three worked here are the ones hsa_routes.ledger() left without an answer:

    C3  a second agent independent of the activator carries the kill   PARTIAL
    C4  the dose the marrow budget allows is enough                    NOT MET (named, unfavourable)
    C8  bleeding is controlled at the heart sac and in the brain       PARTIAL

The result reclassifies two of them, and the reclassification matters more than either lever
found, so it is stated first:

C4 IS REAL BUT IS NOT WHERE C3 FAILS. The previous pass recorded the gap in C3 as "the dose
the budget allows, not the mechanism". That was wrong, and the optimizer already contained
the refutation. At the chance-constrained dose -- 18% of the maximum tolerated dose, the
figure that pass itself derived -- the worse clone's margin is +0.85 in units of the growth
rate, i.e. already shrinking, at the corner's own median activator effect. Pushing the dose
from 0.18 to 1.0 moves that margin from +0.85 to +2.28. The margin was never near zero. So
the dose the budget allows is NOT the binding thing, and raising it is not a closing path
because nothing is open for it to close.

WHAT IS BINDING, once the draws that fail are separated from the draws that pass and each
input is scored against the width of its own prior: the activator's effect separates them
most (1.45 standard deviations, mean 0.08 among failures against 0.50 among passes), then
the probit slope of the dose-response (1.34), the class event rate at the maximum tolerated
dose (-1.20) and whether the second agent's kill is additive rather than redundant (1.03).
The closing agent's own potency is well behind at 0.57.

Two of those four ARE exposure quantities, so the claim needs stating precisely rather than
sweepingly. The slope and the class rate together fix how much dose the budget allows, and
they discriminate strongly. But the lever on them was tested directly and it does nothing:
raising the budget from 0.33 to 0.45 moves the allowed dose from 0.44 to 0.50 of the maximum
tolerated dose and moves closure by 0.3 of a point. The reason the two facts sit together is
that dose enters the budget logarithmically and the margin almost linearly: a shallow slope
costs several halvings of dose, and no affordable amount of extra budget buys a halving
back. So those inputs matter and are not FIXABLE by the thing that would fix a dose problem.
What is left is C2, which was already the decisive condition, plus the additivity assumption,
which this line already knows is load-bearing. C3 does not fail for want of dose; it fails in
the draws where the agent it is supposed to be independent OF has no effect, plus the draws
where it is not in fact independent.

That has a consequence worth stating plainly, because it corrects a reading of the shadow
prices made in the same pass: a shadow price of 0.715 on the marrow budget (0.88 before the
closing agent's kill prior was re-centred onto its own bound) is a price on the
OBJECTIVE, not on the VERDICT. Freeing marrow budget buys margin that the verdict does not
need. Raising the budget from 0.33 to 0.45 moves the share of the corner that closes by
about 0.3 of a point. Organ protection was called the highest-value unworked item on the
strength of that price; the price is real and the item is nearly worthless here.
"""

from __future__ import annotations

import numpy as np
from scipy.stats import norm

from . import hsa_optimize as opt

CYCLE_DAYS = 28.0
REQUIRED_DAYS = 540.0


# ---------------------------------------------------------------------------
# C4. The two real levers on the dose the marrow budget allows. Both exist, both are
# quantified, and neither is a closing path -- because nothing is open.
# ---------------------------------------------------------------------------

LEVERS_ON_THE_MARROW_BUDGET = (
    {
        "lever": "intermittent schedule (14 days on, 7 off)",
        "tier": "exists-today, and it is the schedule the class is actually given on",
        "evidence": "the recommended phase-I dose of the bromodomain inhibitor OTX015 was "
                    "reachable only on a 14-on/7-off schedule; at 80 mg continuous the "
                    "dose-limiting rate was 2 of 4 and at 40 mg twice daily 5 of 6, against "
                    "1 in 6 by construction at the recommended intermittent dose (Amorim 2016, "
                    "PMID 27063978, 10.1016/S2352-3026(16)00021-1). In the second BET study "
                    "platelets recovered rapidly on discontinuation (Ameratunga 2020, PMID "
                    "32989226, 10.1038/s41416-020-01077-z), which is what makes the gap a "
                    "recovery window rather than a pause in an accumulating injury.",
        "why_it_is_a_real_lever": "the model charges load per EXPOSED cycle, so a two-thirds "
                                  "duty cycle over the same 540 calendar days charges two "
                                  "thirds of the cycles. That much is accounting and it holds.",
        "mechanism_claim_WITHDRAWN_2026_12_31": "this entry used to add that the "
                                  "thrombocytopenia of this class is a mechanism-based block on "
                                  "megakaryocyte differentiation rather than cumulative injury, "
                                  "so the gap is a real biological reset. That sentence is "
                                  "about BET BROMODOMAIN inhibitors, the class both citations "
                                  "come from and the class THIS MODULE EXCLUDED. The agent the "
                                  "lever is applied to is a histone DEMETHYLASE inhibitor "
                                  "(PMID 34023294). Both are epigenetic, which is a field, not "
                                  "a pharmacological class, so they share no marrow mechanism "
                                  "by that word. Searched: no in-vivo haematological toxicity "
                                  "record exists for the demethylase class, and the one "
                                  "retrievable BET-megakaryocyte paper points the other way "
                                  "(CPI203 EXPANDS megakaryocytes, PMID 32599615). The "
                                  "schedule evidence stands; the reset does not. Rule-15 "
                                  "direction: UNKNOWN, neither floor nor ceiling. See "
                                  "hsa_citation_audit.",
        "what_it_buys": "the allowed dose fraction rises from 0.436 to 0.476, about 9%.",
        "the_catch": "whether the KILL survives the gap is the open half. Scored both ways: "
                     "if the kill is strictly dose x time the schedule is a small net loss on "
                     "closure, and if the chromatin mark takes longer to re-establish than the "
                     "gap it is a small net gain. The mechanistic argument favours persistence "
                     "for a demethylase inhibitor, but it is an argument, not a measurement.",
    },
    {
        "lever": "platelet support with a thrombopoietin-receptor agonist",
        "tier": "exists-today in the dog",
        "evidence": "romiplostim given subcutaneously to five dogs with severe refractory "
                    "immune thrombocytopenia at 3-5 ug/kg weekly (one at 10-13) was well "
                    "tolerated, raised the platelet count in all five, and four of the five "
                    "entered remission with no relapse over 3-10 months of follow-up (Kohn "
                    "2016, PMID 27283401, 10.1186/s12917-016-0718-4).",
        "why_it_is_a_real_lever": "the shadow price says marrow is the only organ whose budget "
                                  "is binding, so platelet support is the only organ protection "
                                  "with a non-zero price at all.",
        "rule_15_direction": "THE TRANSFER IS A CEILING, NOT A FLOOR, AND THE DIRECTION IS "
                             "AGAINST IT. In immune thrombocytopenia the marrow is capable and "
                             "the platelets are being destroyed in the periphery, so driving "
                             "the receptor harder recruits a production line that works. The "
                             "thrombocytopenia of a chromatin-directed inhibitor is the "
                             "opposite: the production programme itself is suppressed at the "
                             "megakaryocyte differentiation step, which sits DOWNSTREAM of the "
                             "receptor being agonised. An agonist above a block does not "
                             "relieve the block. So romiplostim's measured canine effect is an "
                             "upper bound on what it could do here and cannot be taken at face "
                             "value -- the same error as moving a number between two compounds "
                             "on the strength of a shared label.",
        "what_it_buys": "nothing that the verdict needs. Freeing the budget to 0.40 raises the "
                        "allowed dose from 0.436 to 0.474 and the share of the corner that "
                        "closes by about 0.2 of a point; to 0.45, about 0.3 of a point.",
        "the_cruder_version_carries_a_measured_penalty": "allogeneic blood product support is "
            "the obvious substitute and it is contraindicated in THIS disease on measured "
            "grounds: across 104 dogs, in a multivariable model, perioperative allogeneic blood "
            "products SHORTENED the disease-free interval (76 vs 120 days, p = 0.04), alongside "
            "gross metastatic disease at surgery (p < 0.01) (Ciepluch 2018, PMID 30242852, "
            "10.1111/vsu.12967). The authors say plainly they cannot separate it from "
            "confounding, so this is an association, not a mechanism. It still cuts one way: a "
            "support measure that works by driving the dog's OWN production does not share "
            "whatever drives that association, and a transfusion-based one might.",
    },
)


def _max_dose_fraction(budget: np.ndarray | float, days_on: np.ndarray | float,
                       rate_full: np.ndarray, slope: np.ndarray,
                       rad_load: float) -> np.ndarray:
    """The largest dose fraction whose whole-course marrow load stays inside the budget.

    Inverts the probit-on-log-dose derivation rather than searching it, which is what makes a
    per-draw titration cheap enough to run over the joint space.
    """
    room = 1.0 - (1.0 - budget) / (1.0 - rad_load)
    room = np.clip(room, 1e-9, 1 - 1e-9)
    per_cycle = 1.0 - (1.0 - room) ** (CYCLE_DAYS / np.maximum(days_on, 1e-9))
    z = norm.ppf(np.clip(per_cycle, 1e-9, 1 - 1e-9))
    halvings = (norm.ppf(np.clip(rate_full, 1e-9, 1 - 1e-9)) - z) / slope
    return np.clip(2.0 ** (-np.maximum(halvings, 0.0)), 0.0, 1.0)


def dose_is_not_the_binding_constraint() -> dict:
    """The deterministic half: the margin at every dose the budget could allow."""
    at = {}
    for f in (0.10, 0.184, 0.25, 0.436, 0.60, 1.00):
        x = np.array([f, 540.0, 0.94, 365.0, 72.0, 2.0])
        at[f] = round(opt._worst_margin(x), 4)
    return {
        "worst_clone_margin_by_dose_fraction": at,
        "chance_constrained_dose": 0.184,
        "margin_there": at[0.184],
        "finding": "the margin is positive at EVERY dose the budget could allow, including the "
                   "chance-constrained 18% of the maximum tolerated dose. It does not cross "
                   "zero anywhere in the feasible range, so there is no dose at which the "
                   "worse clone starts growing and therefore no closure for a bigger dose to "
                   "buy. C4 is a real constraint on the OBJECTIVE and not on the VERDICT. The "
                   "qualification is in the module docstring: the dose-response SLOPE still "
                   "separates failures from passes, because dose enters the budget "
                   "logarithmically, and extra budget cannot buy back a halving.",
        "what_this_corrects": "the previous pass recorded the gap in C3 as the dose the budget "
                              "allows rather than the mechanism. The refutation was already in "
                              "hsa_optimize and was not read off it.",
    }


def sweep(budget: float = 0.33, duty: float = 1.0, kill_keeps: float = 1.0,
          n: int = 60000, seed: int = 11) -> dict:
    """Share of the corner that closes, with the dose titrated to each draw.

    SCOPE, stated so this is not mistaken for the headline: this is a reduced form that keeps
    the structure of the recorded model -- the same priors, the same probit derivation, the
    same whole-course budget -- but it is not the recorded pipeline and its absolute share is
    NOT a replacement for hsa_routes' figures. It is here to rank the inputs and to price the
    two levers against each other, which is a comparison between its own runs.
    """
    rng = np.random.default_rng(seed)
    # RE-CENTRED 2026-12-31 onto the bound the record's own flag names. Was U(1.0, 2.5),
    # which put half its mass above the demonstrated shrinkage it was bounded by.
    kill_full = rng.uniform(0.0, 2.5, n)
    rate_full = rng.beta(2, 6, n)
    slope = rng.uniform(0.5, 2.0, n)
    activator = rng.uniform(0.0, 1.0, n)      # the corner is m0 < 1
    vaccine = rng.uniform(0.42, 0.58, n)
    brake = rng.uniform(0.52, 0.66, n)
    independence = rng.uniform(0.0, 1.0, n)   # 0 redundant, 1 fully additive

    rad_load = opt._whole_course(
        opt._rate_at_fraction(opt.RAD_RATE_AT_FULL_DOSE, 0.94), 365.0)
    f = _max_dose_fraction(budget, REQUIRED_DAYS * duty, rate_full, slope, rad_load)

    epi = kill_full * f * kill_keeps
    rad = opt.RAD_KILL_AT_FULL_DOSE * 0.94 * (365.0 / REQUIRED_DAYS) * independence
    margin = np.minimum(activator + epi + rad - (1.0 - brake),
                        activator + epi + rad - (1.0 - brake) + vaccine)
    ok = margin > 0
    fail = ~ok
    drivers = {}
    for name, v in (("activator_effect", activator), ("closing_agent_kill", kill_full),
                    ("probit_slope", slope), ("class_rate_at_mtd", rate_full),
                    ("radioligand_independence", independence), ("brake", brake)):
        # STANDARDISED separation, not the raw difference of means. The inputs have different
        # ranges -- the probit slope spans 0.5-2.0 and the activator 0-1 -- so a raw gap ranks
        # them by the width of their priors rather than by how much they matter. Dividing by
        # the prior's own standard deviation is what makes the ranking a ranking.
        drivers[name] = {
            "mean_among_failures": round(float(v[fail].mean()), 3) if fail.any() else None,
            "mean_among_passes": round(float(v[ok].mean()), 3),
            "standardised_separation": round(
                float((v[ok].mean() - v[fail].mean()) / v.std()), 2) if fail.any() else None,
        }
    return {
        "budget": budget, "duty_cycle": round(duty, 3), "share_of_kill_kept": kill_keeps,
        "median_allowed_dose_fraction": round(float(np.median(f)), 3),
        "share_of_the_corner_that_closes": round(float(ok.mean()), 4),
        "what_separates_a_failure_from_a_pass": drivers,
    }


def what_the_levers_buy() -> dict:
    base = sweep()
    return {
        "as_recorded_continuous_budget_0_33": base["share_of_the_corner_that_closes"],
        "intermittent_kill_strictly_dose_x_time": sweep(duty=2 / 3, kill_keeps=2 / 3)[
            "share_of_the_corner_that_closes"],
        "intermittent_effect_persists_through_the_gap": sweep(duty=2 / 3)[
            "share_of_the_corner_that_closes"],
        "platelet_support_frees_budget_to_0_40": sweep(budget=0.40)[
            "share_of_the_corner_that_closes"],
        "platelet_support_frees_budget_to_0_45": sweep(budget=0.45)[
            "share_of_the_corner_that_closes"],
        "both_together": sweep(budget=0.40, duty=2 / 3)["share_of_the_corner_that_closes"],
        "reading": "every lever moves the share by under half a point, in a sweep where the "
                   "dose itself moves from 0.44 to 0.52. That is the signature of a constraint "
                   "that is binding on the objective and slack on the verdict.",
        "which_input_is_binding": base["what_separates_a_failure_from_a_pass"],
    }


# ---------------------------------------------------------------------------
# C8. Bleeding at the heart sac and in the brain. Both legs now have a measured answer, and
# they are different answers.
# ---------------------------------------------------------------------------

C8_HEART_SAC = {
    "condition": "bleeding into the pericardium is controlled over the course",
    "grade": "CLOSED, mechanically, with a one-time procedural charge",
    "the_drug_axis_is_a_measured_negative_in_this_exact_compartment": {
        "finding": "the haemostatic axis was tested against this presentation and failed. 67 "
                   "dogs with echocardiographically identified right atrial masses and "
                   "pericardial effusion: 16 given Yunnan Baiyao alone, 8 given it with "
                   "epsilon aminocaproic acid, 43 pericardiocentesis alone. Median time to "
                   "recurrence of clinical signs 12 days against 14.5, median survival 18 days "
                   "against 16; no significant difference on either, and no side effects "
                   "attributed to either drug (Murphy 2017, PMID 27669112, 10.1111/vec.12529).",
        "why_this_counts_as_closing_the_search_rather_than_leaving_it_open": "under rule 14 the "
            "measurable proxy for 'bleeding at the heart sac is controlled' is 'time to "
            "recurrence of pericardial effusion', and that proxy has been assayed, in this "
            "tumour, in this compartment, against a control arm. A negative in the right "
            "compartment is evidence about the axis, not a missing number.",
        "the_in_vitro_result_does_not_rescue_it": "Yunnan Baiyao does kill canine cells of this "
            "tumour through caspase-mediated apoptosis, with IC50 276-370 ug/mL across three "
            "lines at 72 hours (Wirth 2016, PMID 24976212, 10.1111/vco.12100). There is no "
            "canine pharmacokinetic study to say whether that concentration is reachable in "
            "plasma, and the in-vivo test in the right compartment was negative, so the cell "
            "data bounds a mechanism rather than supporting a use. A separate retrospective "
            "model of 104 dogs did find it associated with a LONGER disease-free interval "
            "(p = 0.01, Ciepluch 2018, PMID 30242852, 10.1111/vsu.12967); that is a different "
            "endpoint in an uncontrolled model and it does not contradict the controlled "
            "negative on bleeding.",
    },
    "what_does_close_it": {
        "measure": "pericardectomy with resection of the mass",
        "evidence": "23 dogs with right atrial disease treated by pericardectomy and tumour "
                    "resection. Postoperative complications in 12 of 23, described as mostly "
                    "minor; 20 of 23 discharged. Median survival 175 days with adjuvant "
                    "chemotherapy against 42 without (Weisse 2005, PMID 15742699, "
                    "10.2460/javma.2005.226.575).",
        "why_it_closes_where_a_drug_does_not": "the failure mode at this site is MECHANICAL -- "
            "fluid accumulating in a closed sac compresses the heart -- and removing the sac "
            "removes the compartment in which the compression can happen. It does not have to "
            "keep working, which is why it succeeds where a haemostatic drug given for the "
            "same endpoint did not. A drug has to suppress a rate; the operation deletes the "
            "geometry the rate acts on.",
        "the_toxicity_charge_and_how_it_differs": "3 of 23 not discharged, so a 13% "
            "peri-operative mortality, which is LARGER than the per-session figure that "
            "disqualified chemoembolization. It is affordable here only because it is charged "
            "ONCE. That is the generalisation the delivery pass was one step short of: the "
            "budget distinguishes a hazard paid per session from a hazard paid once, and a "
            "one-time procedure that deletes a compartment can be worth a charge that the same "
            "number repeated would never justify.",
        "it_is_not_free_of_a_second_catch": "the one published case of primary pericardial "
            "disease in a dog survived 18 days after subtotal pericardectomy, with pulmonary "
            "spread suspected 12 days after surgery (DeSandre-Robinson 2018, PMID 30039997, "
            "10.5326/JAAHA-MS-6612). Local control of the sac does nothing about the systemic "
            "disease, which is the whole point of the programme it sits inside.",
    },
}

C8_BRAIN = {
    "condition": "bleeding into the brain is controlled over the course",
    "grade": "OPEN, with a geometric reason rather than a missing measurement",
    "why_the_mechanical_answer_does_not_transfer": "the move that closes the heart sac is the "
        "deletion of a compartment. There is no compartment to delete in the brain, and the "
        "disease's own geometry forbids local control: metastatic disease of this tumour in "
        "the canine central nervous system is characterised as highly malignant and INVARIABLY "
        "MULTIFOCAL (Marr 2021, PMID 33302811, 10.1177/0300985820980707). Resection, "
        "radiosurgery and any other focal measure address one lesion in a disease that does "
        "not present as one lesion.",
    "why_the_drug_axis_does_not_transfer_either": "the controlled negative above was obtained "
        "with drugs acting on haemostasis, and nothing about the brain makes a systemic "
        "antifibrinolytic work better there than it did at the pericardium; the barrier makes "
        "it worse.",
    "what_the_condition_actually_rests_on": "prevention, not control. Brain lesions of this "
        "tumour are metastases, and the matched primary-to-metastasis series shows the "
        "metastatic lesions retain the primary's miRNA-10b overexpression while adjacent and "
        "control brain tissue has it at essentially undetectable levels (Sabattini 2024, PMID "
        "38112225, 10.1111/vco.12949), i.e. the brain lesion is seeded from the primary rather "
        "than arising there. So the condition is carried by the systemic programme suppressing "
        "the seeding clone, which is a route already scored, and NOT by any measure aimed at "
        "the bleed itself. Stated that way it is not a separate open route; it is a restatement "
        "of whether the systemic programme holds.",
    "what_would_change_this": "a focal measure would become relevant only if canine brain "
        "involvement were shown to be solitary at presentation in a meaningful fraction of "
        "dogs. The pathology review says the opposite, so this is a route excluded on the "
        "disease's geometry, which rule 13 allows as a stated scientific reason.",
}


def conditions_after_this_pass() -> dict:
    """The three conditions re-graded, with what changed and what did not."""
    return {
        "C3": {
            "was": "PARTIAL, with nothing in the 'what closes it if it fails' column",
            "now": "PARTIAL, and no longer for the recorded reason",
            "change": "the recorded reason -- the dose the budget allows -- is refuted by the "
                      "model's own margins. What remains is that the draws where C3 fails are "
                      "the draws where the activator contributes nothing (C2) and where the "
                      "second agent is redundant rather than additive. Neither is closed by "
                      "any dose, schedule, delivery route or protective agent, because neither "
                      "is about exposure.",
            "closing_path": "none is needed for the dose. For the additivity half the honest "
                            "statement is the one this line already carries: the interaction is "
                            "swept from fully redundant to fully independent and it is "
                            "load-bearing here, unlike on the other lines.",
        },
        "C4": {
            "was": "NOT MET, named but unfavourable",
            "now": "NOT MET on the objective, NOT BINDING on the verdict",
            "change": "two real levers were found and priced: an intermittent schedule, which "
                      "is the schedule the class is actually given on, and a "
                      "thrombopoietin-receptor agonist with measured canine effect. Together "
                      "they raise the allowed dose from 0.44 to 0.52 of the maximum tolerated "
                      "dose and move closure by under half a point. The condition stays unmet "
                      "and stops being important.",
            "closing_path": "intermittent dosing, taken on its own merits: it is free, it is "
                            "what the class is dosed on in people, and it costs nothing if the "
                            "effect persists through the gap.",
        },
        "C8": {
            "was": "PARTIAL, bleeding at the heart sac and in the brain",
            "now": "heart sac CLOSED mechanically; brain OPEN with a stated geometric reason",
            "change": "the drug axis is a measured negative in the exact compartment and "
                      "presentation, and the mechanical axis closes the heart sac at a "
                      "one-time 13% charge. The brain leg is not closed by any focal measure "
                      "because the disease is invariably multifocal there, and it reduces to "
                      "whether the systemic programme suppresses seeding.",
            "closing_path": "pericardectomy with resection for the heart sac. For the brain, "
                            "no measure aimed at the bleed; the condition is carried by routes "
                            "already scored.",
        },
    }


AXES_SEARCHED_THIS_PASS = (
    "drug class and mechanism: haemostatic and antifibrinolytic agents, herbal haemostatics, "
    "thrombopoietin-receptor agonists, allogeneic blood products",
    "dose and schedule: continuous against 14-on/7-off, with the kill scored both as strictly "
    "dose x time and as persisting through the gap",
    "delivery: not re-searched, settled on measured grounds earlier in the record",
    "engineered constructs: not applicable to either condition as posed",
    "non-drug local control: pericardiocentesis, subtotal and total pericardectomy, resection",
)

LANGUAGES_SEARCHED_THIS_PASS = (
    "English", "Chinese (the herbal haemostatic, which is a Chinese preparation and whose "
    "canine work is published in English)", "German (the romiplostim work is from Berlin, "
    "published in English)",
)


# ---------------------------------------------------------------------------
# SECOND PASS, same day. Two follow-ups: finish the language cover the standing instruction
# asks for, and apply the one-off-versus-per-session rule to everything this line
# disqualified on procedural risk.
# ---------------------------------------------------------------------------

JAPANESE_AND_KOREAN_PASS = {
    "why_it_was_needed": "the first pass searched English, Chinese and German. The standing "
                         "instruction asks for Japanese and Korean at minimum, and Japanese "
                         "veterinary oncology has already produced the only canine report of a "
                         "local procedure in this tumour on this line, so the omission was not "
                         "a formality.",
    "japanese_local_procedure_FOUND_AND_IT_IS_BETTER_THAN_WHAT_WAS_RECORDED": {
        "finding": "right atrioventricular patch graft reconstruction with expanded "
                   "polytetrafluoroethylene, after complete resection of the right auricle. "
                   "The technique was established in four healthy beagles, and one client-owned "
                   "golden retriever with RECURRENT CARDIAC TAMPONADE from this tumour had the "
                   "reconstruction followed by resection of the cardiac mass and survived 434 "
                   "DAYS (Aoki 2019, Azabu University, PMID 31433222, 10.5326/JAAHA-MS-6943).",
        "why_it_matters": "434 days in a dog presenting with recurrent tamponade is longer than "
                          "the 175-day median that pericardectomy with resection gives, and it "
                          "is the presentation where the bleeding condition actually bites. It "
                          "is one dog, so it is an existence proof for the technique and not a "
                          "rate: recorded as a CEILING-tier result, which under rule 13 is "
                          "exists-today in technique with a single in-disease case.",
        "the_catch_is_in_the_same_paper": "that dog had more severe arrhythmia than the healthy "
                                          "beagles and needed transient antiarrhythmic treatment "
                                          "for three days, which lines up with the fatal mode "
                                          "found below.",
    },
    "japanese_marrow_axis": {
        "finding": "functional platelets generated from canine induced pluripotent stem cells: "
                   "mature megakaryocytes with hyperploidy releasing CD41/61-positive platelets "
                   "that bind fibrinogen on activation by adenosine diphosphate or thrombin and "
                   "show the same ultrastructure as peripheral platelets (Nishimura 2013, Osaka "
                   "Prefecture University, PMID 23409943, 10.1089/scd.2012.0701).",
        "tier": "the parts are demonstrated IN THE DOG but only in vitro. There is no in-vivo "
                "canine transfusion of such platelets and no dose, so under rule 13 it sits at "
                "the theoretical end and does NOT count toward closure.",
        "one_real_point_it_does_make": "an autologous product is not an allogeneic one, so it "
                                       "would not inherit the association that disqualifies "
                                       "allogeneic blood products in this disease. That is a "
                                       "genuine distinction and it still changes nothing, "
                                       "because the whole marrow-protection lever is worth "
                                       "under half a point.",
    },
    "korean": "searched for a local procedure and for pericardial disease in this tumour. "
              "Nothing bearing on either: the one canine pericardial-effusion report found from "
              "a Korean group is a carcinoma of unknown primary, not this tumour, and reports a "
              "course rather than a procedure (Kang 2019, Konkuk University, PMID 31656531, no "
              "DOI). Recorded as searched and empty rather than as not searched.",
}

C8_HEART_SAC_CHARGE_CORRECTED = {
    "what_changed": "the 13% figure stands as a point estimate but it is NOT a bounded rate, "
                    "and the Japanese and Korean pass turned up the fatal mode behind it.",
    "the_fatal_mode": "ventricular fibrillation during pericardectomy. 16 dogs collected across "
                      "institutions, 12 by thoracoscopy, and 14 OF THE 16 DIED "
                      "INTRAOPERATIVELY. Fibrillation appeared to start during electrosurgical "
                      "use in 8 of 15 dogs in which the timing was clear, and cardiac "
                      "arrhythmias preceded it in 7 of 16 (Raleigh 2022, PMID 35257394, "
                      "10.1111/vsu.13795).",
    "how_it_must_be_read": "this is a case series of a complication, accrued by a request posted "
                           "to subspecialty societies, so it HAS NO DENOMINATOR and cannot give "
                           "a rate. It does two things that a rate would not: it shows the "
                           "complication exists and that it is usually fatal when it happens, "
                           "and it names a mitigation the operation can be run under -- "
                           "judicious electrosurgery, particularly in dogs already showing "
                           "arrhythmias. Quoting 14 of 16 as a mortality would be the error the "
                           "paper's own design forbids.",
    "effect_on_the_grade": "C8's heart leg stays CLOSED, because the mechanism of closure is "
                           "unchanged and the alternative was measured to do nothing. What "
                           "changes is the honesty of the charge: it is a point estimate from "
                           "one series of 23 with a named fatal mode whose frequency is "
                           "unknown, not a bounded 13%. Anywhere this line quotes the charge it "
                           "should carry that qualification.",
    "it_does_not_reopen_the_drug_axis": "the controlled negative in this exact compartment is "
                                        "unaffected by how risky the operation is. A worse "
                                        "charge on the operation does not make a drug that "
                                        "changed nothing work.",
}

ONE_OFF_VERSUS_PER_SESSION_RESCORE = {
    "the_rule": "the whole-course budget charges a hazard paid ONCE differently from the same "
                "hazard paid every session. A one-time procedure that deletes a compartment can "
                "carry a number that the same figure repeated would never justify. This came "
                "out of the pericardectomy result and it has to be applied backwards to "
                "everything disqualified on procedural risk.",
    "items_checked": (
        {"item": "chemoembolization of a dominant arterial bed",
         "how_it_was_scored": "PER SESSION, at 0.138 grade 3 and 0.103 fatal, which caps it at "
                              "2 sessions inside the 0.33 budget (PMID 33955600).",
         "is_that_right": "RIGHT AS A CLOSURE ROUTE, WRONG AS A SALVAGE. As a closure route it "
                          "has to supply 540 days of exposure from beads that elute over 56, so "
                          "it is intrinsically repeated and the per-session charge is correct. "
                          "But the record already carries it as a salvage option for "
                          "one-bed-dominant relapse, and in that use it is given ONCE.",
         "rescored": "one session costs 0.138 and 0.103 once, the same order as the operation "
                     "that closes the heart sac, and it fits inside the budget with room. So "
                     "the salvage use is now AFFORDABLE ON THE ARITHMETIC rather than merely "
                     "noted, and the rule-15 direction recorded earlier makes 0.103 a ceiling "
                     "for adjuvant use, since both deaths followed embolizing a large "
                     "non-resectable liver tumour. The closure verdict is unchanged."},
        {"item": "a second cycle of the targeted toxin",
         "how_it_was_scored": "per cycle, excluded on a circulation load of 0.36.",
         "is_that_right": "RIGHT. It is a drug given in cycles, not a procedure, and the "
                          "same-disease trial of three cycles at a reduced interval measured "
                          "greater toxicity and no benefit against a single cycle (PMID "
                          "32187827). Per-cycle is the correct accounting and the evidence "
                          "agrees with it.",
         "rescored": "no change."},
        {"item": "intracavitary chemotherapy",
         "how_it_was_scored": "per instillation; bounded as controlling a surface rather than "
                              "clearing disease (PMIDs 19754772, 34647420).",
         "is_that_right": "RIGHT. The modality is repeated instillation by construction, and it "
                          "was bounded on efficacy rather than disqualified on procedural risk, "
                          "so the rule does not apply to it.",
         "rescored": "no change."},
        {"item": "splenectomy",
         "how_it_was_scored": "paid once, and already inside the programme.",
         "is_that_right": "RIGHT, and it is the precedent the rule generalises from.",
         "rescored": "no change."},
    ),
    "net": "exactly one item moves, and it moves in a use the record had already flagged rather "
           "than in the closure programme. Nothing that was disqualified on a per-session "
           "charge turns out to have been a one-off in the use it was disqualified for. The "
           "generalisation is sound and the ledger was, on this point, already right.",
}
