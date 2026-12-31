"""Maintenance and continuation after the clearing course, enumerated as an axis. Never was before.

The case that matters is not suppression -- holding earns nothing under the definition -- but
maintenance that keeps KILLING at a low rate, which would extend the window the depth condition is
measured against. Three things had to be established.
"""

from __future__ import annotations

import dataclasses

import numpy as np

from canine_dsp import hsa_horizon as H

MAINTENANCE_IS_ALREADY_IN_THE_RECORDED_PROGRAMME = {
    "the_finding_that_makes_this_axis_shorter_than_expected": (
        "this line already runs maintenance. The brake -- cyclophosphamide tablets with furosemide -- "
        "runs 730 days, which is LONGER than the activator's 504 and nearly as long as the vaccine's "
        "843. So the axis is not absent here; what was absent is the question of whether EXTENDING "
        "it buys anything."),
    "what_it_is_worth_now": "forcing the brake to zero takes the cleared share from 0.649 to 0.551. "
                            "So maintenance as currently given is worth about 0.098 of cleared share.",
    "and_the_readout_problem_with_that_0_098": (
        "the brake is an ARREST, not a kill, and its effect size is derived from a SURVIVAL TIME "
        "RATIO (178 days against 60-86, Lana 2007), which is a FORBIDDEN readout for a depth of "
        "kill. It earns its 0.098 in the simulation by lowering the growth rate the activator's kill "
        "has to beat, which is a legitimate mechanism for reaching zero -- an arrest cannot clear "
        "alone but it can lengthen the interval in which another agent's kill is net-negative. So "
        "the 0.098 is real arithmetic resting on a readout that licenses no depth. REPORTED BOTH "
        "WAYS, because the answer turns on the readout class exactly as expected."),
}


def does_extending_maintenance_buy_anything(n: int = 6_000) -> dict:
    """The decisive test, and it is a clean negative."""
    rows = {}
    for years in (2, 3, 5, 10):
        s = dataclasses.replace(H.RECOMMENDED, brake_years=years)
        sim = H.simulate(s, n=n)
        tox = H.cumulative_toxicity(s, n=2 * n)
        rows[years] = {
            "cleared_share": sim["tumour_died_out"],
            "toxicity_passes": tox["passes"],
            "worst_axis": tox["worst"],
            "worst_load": round(tox["axes"][tox["worst"]]["expected"], 3),
        }
    return {
        "by_years_of_maintenance": rows,
        "the_answer": "NO. Extending the brake from 2 years to 3, 5 or 10 leaves the cleared share "
                      "unchanged at 0.65, and at 10 years the toxicity budget fails on bladder.",
        "WHY_it_buys_nothing_and_this_is_the_general_point": (
            "THE WINDOW IS NOT THE BINDING CONSTRAINT HERE. The median dog that clears reaches zero "
            "on day 554 against a last dose on day 843, so there are already 289 days of UNUSED "
            "window. Extending a window that is not being used cannot help. Maintenance helps a line "
            "whose dogs run out of course before they run out of tumour; this line's dogs that fail "
            "do not fail for want of time, they fail because the kill never goes net-negative at "
            "all."),
        "so_it_does_not_rescue_the_60_ungradeable_cells": (
            "those cells are ungradeable because their closers have NO DEPTH OF KILL ANYWHERE, not "
            "because their course is short. A longer course multiplied by an underived depth is "
            "still underived."),
        "and_it_does_not_rescue_the_dogs_that_miss_zero": (
            "a dog whose kill never exceeds its growth does not reach zero at any course length. "
            "That is the same closed form that forbids a holding programme from reaching ten years, "
            "read at the level of one dog."),
    }


CAN_THE_BUDGET_REPRESENT_A_YEAR_OF_DAILY_EXPOSURE = {
    "answer": "YES, and it is already doing it. Eight of sixteen harm rows are declared per dog-day "
              "and are multiplied by the days given; the recorded schedule passes 730 days for the "
              "brake. The seven per-course rows are fixed-episode agents and correctly do not scale.",
    "what_it_costs_per_day": "the brake's own axes are bladder and marrow and kidney. At 2 years "
                             "bladder sits at 0.134 and marrow at 0.172 against a 0.33 budget; at 5 "
                             "years marrow becomes the worst axis at 0.312, still passing; at 10 "
                             "years bladder reaches 0.482 and the budget fails.",
    "so_the_ceiling_on_maintenance_here_is_about_five_years": "and it is irrelevant, because two "
                                                              "years already exhausts the benefit.",
}
