"""THE MARROW GRAFT, RESTORED AS A CANDIDATE AND SCORED RATHER THAN EXCLUDED.

Wes, 2026-12-31: "I didn't bar marrow, so long as it's obtainable".

THE BAR WAS NEVER HIS. He barred removing the EYE. This line extended that to replacing a compartment
and withdrew the marrow graft on a prohibition nobody had given, then searched for a substitute and
reported "the marrow is closed by nothing at any strength". That finding rested on there being no
mechanism that is not marrow-toxic, and a graft is exactly the mechanism that makes marrow toxicity
affordable, because the compartment is replaced afterwards. So the row is re-scored here on three
computed questions, and if it fails it fails on a number.

1. IS IT OBTAINABLE FOR THIS PATIENT. Yes, and the evidence is in the fixed patient. Allogeneic
   transplant from a tissue-matched donor has been done in 15 client-owned dogs at FOUR facilities
   (PMID 35789057). The first reported case was a 10 kg neutered dog grafted from a littermate
   (PMID 25875671), and cell collection by machine has been done in dogs of 4.6 to 7.6 kg, two of
   them for transplant (PMID 31437359). What is NOT given is the donor: a full sibling matches with
   probability one in four, so "has a matched littermate" is a NAMED stratum, read off the dogs by
   tissue typing, and never a share.

2. WHAT IT COSTS. Charged from the allogeneic cohort itself, which replaces the autologous series
   this line had been using as "the nearest cohort and not the right one": 3 of 15 dead early (two in
   hospital, one soon after discharge), acute graft-versus-host disease in 3 of 15. And the cost
   splits on a second named stratum, disease state at transplant: both in-hospital deaths were among
   the 5 dogs NOT in remission.

3. DOES IT REACH ZERO IN THIS DISEASE. This is where it is decided, and it is a depth question. The
   conditioning is 10 Gy to the whole body. Its kill on these tumour cells has never been measured
   (searched: no clonogenic radiation survival for any canine line of this disease), so the
   radiosensitivity is a bounded unknown with a prior, and the crossover is solved exactly.
"""

from __future__ import annotations

import math

from . import log_kill as lk
from . import marrow_rescue as mrr
from . import net_survival as ns

WHAT_WES_SAID = "I didn't bar marrow, so long as it's obtainable"

#: The allogeneic cohort, read for THIS line from its own paper (PMID 35789057), not carried over from
#: another line's record. 15 dogs with B-cell lymphoma, four facilities.
ALLOGENEIC_COHORT = {
    "dogs": 15, "facilities": 4,
    "early_deaths": 3,                      # 2 in hospital + 1 soon after discharge
    "not_in_remission": {"dogs": 5, "died_in_hospital": 2,
                         "disease_free_days_of_the_other_three": (15, 25, 250)},
    "in_remission": {"dogs": 10, "early_deaths": 1, "alive_past_four_years": 8, "of": 9},
    "acute_graft_versus_host_disease": 3,
    "pointer": "PMID 35789057",
}

ALLOGENEIC_MORTALITY = ns.Episode(
    "allogeneic marrow graft after whole-body irradiation", 3, 15, times=1,
    conditioning=(1.0, 1.5), paid_by_day=30.0, species="dog", stratified="published",
    why="All three early deaths are charged, including the one after discharge that its authors "
        "attribute to an unrelated cause, because excluding a death on attribution is the generous "
        "reading. Conditioned UPWARD: the cohort is a lymphoma cohort, and a dog whose marrow holds "
        "this tumour starts from a worse marrow. Graft-versus-host disease is inside these deaths "
        "where it killed and is otherwise a harm, not a death, so it is not added twice.",
    source="15 client-owned dogs, tissue-matched allogeneic transplant, four facilities: 2 died in "
           "hospital, 1 soon after discharge, acute graft-versus-host disease in 3 (PMID 35789057)")

P_MATCH_PER_FULL_SIBLING = 0.25      # Mendelian: two parental haplotypes each, one in four identical


def obtainability() -> dict:
    return {
        "the_procedure": "OBTAINABLE. Done in client-owned dogs at four facilities (PMID 35789057).",
        "in_a_dog_this_size": "DEMONSTRATED. A 10 kg neutered dog grafted from a littermate "
                              "(PMID 25875671); machine collection at 4.6 to 7.6 kg (PMID 31437359).",
        "the_donor": {
            "kind": "STRATUM, NAMED",
            "property_that_decides": "a living full sibling whose tissue type is identical",
            "chance_per_sibling_typed": P_MATCH_PER_FULL_SIBLING,
            "at_least_one_match_among": {n: round(1 - (1 - P_MATCH_PER_FULL_SIBLING) ** n, 3)
                                         for n in (1, 2, 3, 4)},
            "note": "These are odds of FINDING a donor before typing, not a verdict. After typing "
                    "the dog is in one stratum or the other, and each is scored below.",
        },
        "what_obtainable_does_not_settle": "whether it clears THIS disease, which is question 3.",
    }


#: Radiosensitivity of the tumour cell, a CLASS ASSUMPTION and labelled as one: the linear term of
#: the standard survival curve across mammalian tumour lines, with the conventional ratio of ten for
#: the quadratic term. No value exists for this disease in any species.
ALPHA_PER_GY = (0.15, 0.60)
ALPHA_OVER_BETA_GY = 10.0
CONDITIONING_GY = 10.0
#: Whether the 10 Gy is given at once or in two halves is not stated in this line's sources, so both
#: are computed. One fraction kills more; it is the generous end.
FRACTIONS = (1, 2)


def logs_from_the_conditioning(alpha: float, fractions: int) -> float:
    d = CONDITIONING_GY / fractions
    return fractions * (alpha * d + (alpha / ALPHA_OVER_BETA_GY) * d * d) / lk.LN10


def does_it_reach_zero(window_days: float = 278.0) -> dict:
    """Depth supplied before the graft's own immune effect, against the depth required.

    The marrow cannot be debulked, so the burden is not the post-resection residual. A dog in
    remission holds at most what is just below detection, one log under a clinically evident burden;
    a dog not in remission holds the evident burden.
    """
    evident = lk.LOGS_TO_ONE_CELL
    burdens = {"in remission, just below detection": evident - 1.0, "not in remission": evident}
    drug_logs = {fold: max(0.0, m) * window_days / lk.LN10
                 for fold, m in mrr.THE_OPEN_REQUIREMENT["margin_today"].items()}
    best_drug = max(drug_logs.values())
    out = {}
    for state, need in burdens.items():
        row = {}
        for f in FRACTIONS:
            per_alpha = logs_from_the_conditioning(1.0, f)        # linear in alpha
            crossover = (need - best_drug) / per_alpha
            row[f"{f} fraction(s)"] = {
                "logs_from_conditioning": tuple(round(logs_from_the_conditioning(a, f), 2)
                                                for a in ALPHA_PER_GY),
                "alpha_needed_to_reach_zero_without_the_graft_effect": round(crossover, 3),
                "share_of_the_prior_at_or_above": round(
                    max(0.0, (ALPHA_PER_GY[1] - crossover) / (ALPHA_PER_GY[1] - ALPHA_PER_GY[0])), 3),
                "left_for_the_graft_s_immune_effect_logs": tuple(
                    round(max(0.0, need - best_drug - logs_from_the_conditioning(a, f)), 2)
                    for a in reversed(ALPHA_PER_GY)),
            }
        out[state] = {"logs_required": need, **row}
    return {
        "logs_from_the_drugs_first": {k: round(v, 2) for k, v in drug_logs.items()},
        "by_state": out,
        "what_decides_it": (
            "Conditioning plus the drugs does not reach zero anywhere in the radiosensitivity prior, "
            "in either disease state, at either fractionation. Everything that remains has to come "
            "from the donor cells attacking the tumour, and that effect has NO measurement in this "
            "disease in a dog. In people it is reported once, and it points both ways: the disease "
            "stayed controlled for a year and a half while graft-versus-host disease was active and "
            "returned when that resolved (PMID 26765473), which is control by the graft and not "
            "eradication."),
        "why_it_works_in_the_cohort_it_was_measured_in": (
            "Eight of nine dogs in remission passed four years (PMID 35789057), a tail no holding "
            "explains. That is a lymphoid tumour, radiosensitive and a known target of donor cells. "
            "The readout transfers as a KIND of evidence; the depth does not transfer between "
            "diseases, which is this line's own rule for a potency."),
    }


def _episode(label: str, deaths: int, dogs: int) -> ns.Episode:
    return ns.Episode(
        f"allogeneic marrow graft, {label}", deaths, dogs, times=1, conditioning=(1.0, 1.5),
        paid_by_day=30.0, species="dog", stratified="published",
        why=ALLOGENEIC_MORTALITY.why, source=ALLOGENEIC_MORTALITY.source)


#: The same cohort split on the stratum its own paper publishes: disease state at transplant.
BY_DISEASE_STATE = {
    "whole cohort": ALLOGENEIC_MORTALITY,
    "in remission at transplant": _episode("in remission", 1, 10),
    "not in remission at transplant": _episode("not in remission", 2, 5),
}


def the_gate(control_share: float = 1.0, n: int = 20_000, seed: int = 41) -> dict:
    """Net survival with the graft charged from its own cohort, per named stratum.

    Two things vary and both are properties of the dog: disease state at transplant, and where the
    disease presents. A dog with a brain mass as well pays the craniotomy and its anaesthetics on top
    of the graft. A dog without one does not, and for that dog this line has no comparator curve of
    its own, so its treatment death is reported and its gate is not claimed.
    """
    import random

    out = {}
    for state, episode in BY_DISEASE_STATE.items():
        with_brain = tuple(ns.PROGRAMME_OF_RECORD) + (episode,)
        curve = ns.score_curve(f"with the graft, {state}", control_share, episodes=with_brain,
                               grid=ns.WITHIN_A_YEAR_GRID)
        keep = {"mebendazole", "checkpoint antibody"}
        without_brain = tuple(e for e in ns.PROGRAMME_OF_RECORD if e.name in keep) + (episode,)
        rng = random.Random(seed)
        death = sum(ns.treatment_death(without_brain, rng) for _ in range(n)) / n
        out[state] = {
            "with_a_brain_mass_too": {
                "passes_the_gate": curve.passes,
                "failing_horizons": curve.failing_horizons,
                "treatment_death_at_a_year": round(curve.points[-1].treatment_death, 3),
                "net_against_standard_care_at_30_days": round(
                    curve.points[0].alive_under_the_programme
                    - curve.points[0].alive_under_standard_of_care, 3)},
            "without_a_brain_mass": {"treatment_death_at_a_year": round(death, 3),
                                     "gate": "NOT CLAIMED: no comparator curve for this presentation"},
        }
    out["read_this_with"] = (
        "The gate scores the dog as controlled, so it answers only whether the price is affordable "
        "IF the graft clears. Whether it clears is does_it_reach_zero().")
    return out


def the_marrow_row() -> dict:
    z = does_it_reach_zero()
    g = the_gate()
    return {
        "mark": "OPEN, AND NO LONGER FOR WANT OF A MECHANISM",
        "obtainable": True,
        "gate_with_a_brain_mass_too": {k: v["with_a_brain_mass_too"]["passes_the_gate"]
                                       for k, v in g.items() if isinstance(v, dict)},
        "treatment_death_without_a_brain_mass": {
            k: v["without_a_brain_mass"]["treatment_death_at_a_year"]
            for k, v in g.items() if isinstance(v, dict)},
        "shown_to_reach_zero_in_this_disease": False,
        "by_stratum": {
            "no matched sibling": "OPEN. No graft; the row is where it was, needing "
                                  f"{mrr.THE_OPEN_REQUIREMENT['needed_at_20x_per_day']}/day.",
            "matched sibling, not in remission at transplant": (
                "OPEN and the costly stratum: 2 of 5 died in hospital and the other three were "
                "disease-free for 15, 25 and 250 days (PMID 35789057)."),
            "matched sibling, in remission at transplant": (
                "OPEN on depth. Obtainable; the conditioning and the drugs leave "
                f"{z['by_state']['in remission, just below detection']['2 fraction(s)']['left_for_the_graft_s_immune_effect_logs']}"
                " logs to the donor cells' own effect, which is unmeasured in this disease."),
        },
        "what_changed": (
            "The row was OPEN because replacement had been ruled out. It is OPEN now because one "
            "specific quantity is unmeasured: how many logs donor cells remove of this tumour. That "
            "is a narrower and more useful gap, and it moves the graft from a withdrawn answer to "
            "the leading candidate for this site."),
        "retracted": "the statement that the marrow is closed by nothing at any strength",
    }


#: THE PAIRING THAT DOES NOT USE ALLOREACTIVITY AS THE MECHANISM (forward; 2027-01-01).
#: Keeping the donor effect while losing graft-versus-host disease is the same alloreactivity read
#: twice, so it is not a search this line can win: the one canine attempt found by name, depleting a
#: T-cell subset before infusion, did NOT prevent the disease (PMID 21784536, abstract). So the graft
#: is taken for what it unambiguously gives, a replaced marrow compartment that lifts the dose limit
#: the rest of the programme binds on, and the killing comes from the targeted cell product already
#: on the forward list. Neither is charged with the other's harm: the graft carries its own once-paid
#: death from the in-remission cohort and NO primed-donor harm, because no donor is primed.
CELLS_HOME_TO_THE_MARROW = 1.0   # it is a blood-filled compartment; a transferred cell reaches it natively
PRIMED_DONOR_NOT_GIVEN = ("no donor lymphocyte is primed to the recipient, so the graft-versus-host "
                          "harm of the primed series is not charged and its kill is not credited")


def the_graft_for_budget_and_a_targeted_product_for_depth(window_days: float = 278.0) -> dict:
    """Marrow row as a conjunction: the graft buys the dose limit, the CD204 product buys the depth."""
    from . import all_sites
    from . import buildable
    from . import sites

    need_logs = all_sites.every_site()["bone marrow as a TUMOUR site"]["logs_to_remove"]
    bar = sites.growth_bar(sites.MARROW_SITE)
    crossover = need_logs * lk.LN10 / window_days + bar
    grid = buildable.CAR_POTENCY_GRID
    reached = tuple(p for p in grid if p * CELLS_HOME_TO_THE_MARROW >= crossover)
    share = max(0.0, (grid[-1] - crossover) / (grid[-1] - grid[0]))
    gate = the_gate()["in remission at transplant"]
    return {
        "track": "FORWARD",
        "route_to_the_bar": "(a) zero by the last dose",
        "what_each_part_supplies": {
            "the graft": "a replaced marrow compartment, which lifts the dose limit the programme "
                         "binds on; credited with NO kill of this tumour",
            "the targeted cell product": "the whole depth, by lysis, which is cells lost by mechanism "
                                         "and is not marrow-toxic by chemistry",
        },
        "logs_to_remove": need_logs,
        "marrow_growth_bar_per_day": round(bar, 4),
        "kill_per_day_the_product_must_reach": round(crossover, 4),
        "grid_points_that_reach_it": reached,
        "robustness_across_the_declared_grid": round(share, 3),
        "graft_death_once_paid": gate["without_a_brain_mass"]["treatment_death_at_a_year"],
        "net_survival_gate": gate["without_a_brain_mass"]["gate"],
        "with_a_brain_mass_too": gate["with_a_brain_mass_too"],
        "primed_donor_not_given": PRIMED_DONOR_NOT_GIVEN,
        "verdict": ("OPEN: the requirement is inside the declared grid but no canine construct has "
                    "produced a kill rate. CD204 sitting on normal scavenger cells is PRICED, not open: "
                    "metabolic.NORMAL_SCAVENGER_HARM_DEATHS carries it as a class assumption at "
                    "maximum effect, 1 to 5 deaths over a cohort of 20, charged to the immune "
                    "compartment, and the gate passes at both ends."),
        "what_it_turns_on": "the product's own kill rate, swept, and the harm of hitting normal macrophages",
    }
