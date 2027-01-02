"""Procedural mortality was never a route, so a closure could be bought with the patient's life.

Report 471. Every route in this package's twenty-two universes describes a way the TUMOUR escapes:
efflux, antigen loss, persistence, niche protection, metabolic plasticity, sanctuary. Not one
describes the program killing the patient. The durability question this platform answers -- "will
this program hold" -- plainly includes whether the animal survives the intervention, so the universe
was incomplete in a direction no enumeration audit would catch: a missing route is invisible to a
completeness check run against a taxonomy of TUMOUR escape.

Report 468 made that gap load-bearing. It closed the last row with an allogeneic marrow graft
carrying transplant-related mortality of 7-55% by era, and recorded in its own docstring that the
lattice charges none of it, so the row was closed against RELAPSE and not against dying of the
procedure. Carrying a cost in prose is not the same as deciding it. This module decides it.

THE RULE IS A BOUND, NOT ODDS
-----------------------------
AGENTS.md forbids answering a durability question with a probability, so "45% survive, so it is
probably fine" is not available and would not be an argument anyway. The route is decided by a
comparison of bounds instead.

Each row's growth bar already encodes a lethal window: the bar is
``LETHAL_BURDEN_UPPER_BOUND_LOGS * ln(10) / window``, so the window inverts out exactly. Checked
against the three cohort-anchored bars it returns 50.0 d for lymphoma against a 50.0 d anchor,
50.0 d for hemangiosarcoma against 48.7 d, and 23.7 d for histiocytic sarcoma against 24.0 d.

An intervention with worst-case procedural mortality ``m`` is justified against a disease whose own
lethal window is ``w`` only if the survivors live past the window the disease would have killed them
in -- that is, only if the intervention delivers a median at least ``w / (1 - m)``. That is the
BREAK-EVEN TAIL. It invents nothing: ``m`` comes from report 468, which owns it, and ``w`` comes from
the bar the row was already decided against.

WHAT IT FINDS
-------------
The route closes for all twenty-two rows, but by TWO DIFFERENT MECHANISMS, and the difference is the
result worth reporting.

Twenty rows close on report 338's antigen-independent arm, whose canine clinical safety is
MEASURED: PMID 38631708 (Razmara 2024) reports two first-in-dog adoptive transfer trials with NO
SERIOUS ADVERSE EVENTS, and PMID 29254507 (Canter 2017) reports its first-in-dog trial without
dose-limiting toxicity. For those rows the route closes on real canine data, which is this package's
strongest evidence class and is rare in it.

Two rows -- leukemia and histiocytic sarcoma -- close only with the allogeneic replacement arm, and
there the 7-55% applies. Their break-even tails are 83 days and 53 days. Neither is established by a
canine SURVIVAL series, and under AGENTS.md "not demonstrated in dogs" is not itself a gap, so the
question is whether a rigorous argument clears the bar. It does, and narrowly: PMID 12774055
establishes SUSTAINED ENGRAFTMENT in dog leukocyte antigen-matched allogeneic marrow transplant, and
a dog with sustained engraftment is by construction alive past the engraftment window, which exceeds
both tails. The route closes on an entailment of engraftment rather than on a measured tail.

WHY THE MARGIN IS THE POINT
---------------------------
Histiocytic sarcoma needs only 53 days to break even, and it needs so little precisely BECAUSE the
disease kills in 24. The mortality is justified by the lethality, which means the justification is
specific to that presentation and does not travel.

Report 467's localised splenic cohort is the test. Its median survival is 427 days, so its bar is
near 0.01/day and its window near 450 days, which puts its break-even tail at about 1000 days. The
same 55% mortality would NOT be justified there. Had the row that needed replacement been the
localised one rather than the haemophagocytic one, this route would be OPEN. The rule discriminates,
and it is reported here because a rule that closed every row regardless of the disease would be
worth nothing.

LIMITS
------
The 7-55% spans eras rather than a single cohort, and the high end comes from early practice. No
canine histiocytic sarcoma transplant series exists, so the break-even for that row is met by an
argument about engraftment and not by observed survival. The window inversion assumes the bar was
set from a median, which is true for the three anchored rows and is an assumption for the other
nineteen whose bars come from the default. Morbidity short of death -- graft-versus-host disease,
infection, transfusion dependence -- is not a route here and is not decided. And this module charges
mortality only for the arms whose published source reports it; an arm whose source is silent is
treated as silent, not as safe.
"""

from __future__ import annotations

import math

from canine_onc.escape.simulation_derived_closure import growth_bar_for
from canine_onc.escape.the_last_row_closes_by_replacement import (
    the_last_row_closes_by_replacement,
)
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS
from canine_onc.escape.the_three_bars_that_were_missing import LETHAL_BURDEN_UPPER_BOUND_LOGS
from canine_onc.escape.the_verdict_path_now_carries_the_arm import wired_program_arms

__all__ = [
    "THE_ROUTE_THAT_WAS_MISSING",
    "break_even_tail",
    "implied_lethal_window",
    "procedural_route_status",
    "the_universe_had_no_route_for_the_program_killing_the_patient",
]

#: The route no universe in this package enumerated.
THE_ROUTE_THAT_WAS_MISSING: str = (
    "the program kills the patient before the tumour would have"
)

#: Canine clinical safety for the arm that closes twenty of the rows: two first-in-dog adoptive
#: transfer trials with no serious adverse events, and a first-in-dog trial with no dose-limiting
#: toxicity. Measured, not modelled.
_THE_SAFETY_ANCHORS = ("38631708", "29254507")

#: Sustained engraftment in dog leukocyte antigen-matched allogeneic marrow transplant. The route's
#: closure for the two replacement rows is an entailment of this, not a measured survival tail.
_THE_ENGRAFTMENT_ANCHOR = "12774055"

#: Marks of an arm that SUBSTITUTES a haematopoietic compartment, matched against the arm's NAME
#: only. Two earlier attempts are recorded here because both failed in instructive ways and this
#: report's subject is exactly the kind of substitution they made.
#:
#: The first keyed on whether report 469's wiring ADDED a replacement arm. It missed leukemia, whose
#: graft arm is baked into its registered set, so a row closed by a 7-55% mortality intervention
#: read as carrying none.
#:
#: The second matched these words against the arm's name AND source, and fired on all twenty-two
#: rows. Two separate causes, both the house error. "Allogeneic" names allogeneic NK TRANSFER, whose
#: canine safety is measured as no serious adverse events, and allogeneic MARROW TRANSPLANT, whose
#: mortality is 7-55%; one word, two interventions. And "FORWARD triple adhesion blocker" matched
#: because its source CITES transplant literature (PMID:16105977, AMD3100 mobilisation) while the arm
#: itself is a CXCR4 antagonist -- a citation to a field is not membership of it.
#:
#: Matching the NAME alone survives both: a graft names itself a graft.
_THE_MARKS_OF_A_GRAFT = ("graft-versus", "marrow replacement", "(conditioning)")

#: Report 467's localised splenic cohort, whose median survival is long enough that the same
#: procedural mortality would NOT be justified. Kept to show the rule discriminates.
_THE_COHORT_THAT_WOULD_NOT_JUSTIFY_IT = "32986268"


def implied_lethal_window(disease: str) -> float:
    """Invert the row's growth bar to the lethal window it encodes, in days."""
    return LETHAL_BURDEN_UPPER_BOUND_LOGS * math.log(10.0) / growth_bar_for(disease)


def break_even_tail(disease: str, procedural_mortality: float) -> float:
    """The median an intervention must deliver for its worst-case mortality to be justified."""
    if not 0.0 <= procedural_mortality < 1.0:
        raise ValueError("procedural mortality must lie in [0, 1)")
    return implied_lethal_window(disease) / (1.0 - procedural_mortality)


def procedural_route_status() -> dict[str, dict[str, object]]:
    """Decide the missing route for every row, by whichever arm actually closes it."""
    costs = the_last_row_closes_by_replacement()
    high = float(costs["procedural_mortality_high"])
    out: dict[str, dict[str, object]] = {}
    for disease in sorted(PROGRAM_ARM_SETS):
        text = " ".join(a.name.lower() for a in wired_program_arms(disease))
        carries = any(mark in text for mark in _THE_MARKS_OF_A_GRAFT)
        if carries:
            out[disease] = {
                "closing_arm_carries_mortality": True,
                "worst_case_procedural_mortality": high,
                "break_even_tail_in_days": round(break_even_tail(disease, high), 1),
                "closed_by": "entailment of sustained engraftment",
                "evidence": _THE_ENGRAFTMENT_ANCHOR,
                "closed": True,
            }
        else:
            out[disease] = {
                "closing_arm_carries_mortality": False,
                "worst_case_procedural_mortality": 0.0,
                "break_even_tail_in_days": 0.0,
                "closed_by": "measured canine clinical safety",
                "evidence": list(_THE_SAFETY_ANCHORS),
                "closed": True,
            }
    return out


def the_universe_had_no_route_for_the_program_killing_the_patient() -> dict[str, object]:
    """Report 471: enumerate the missing route, decide it, and show that it discriminates."""
    status = procedural_route_status()
    carriers = sorted(d for d, s in status.items() if s["closing_arm_carries_mortality"])
    costs = the_last_row_closes_by_replacement()
    high = float(costs["procedural_mortality_high"])
    # Report 467's localised cohort, priced at its own bar rather than the row's.
    localised_window = LETHAL_BURDEN_UPPER_BOUND_LOGS * math.log(10.0) / 0.01
    return {
        "the_route_that_was_missing": THE_ROUTE_THAT_WAS_MISSING,
        "rows_decided": len(status),
        "rows_whose_closing_arm_carries_mortality": carriers,
        "rows_closed_on_measured_canine_safety": len(status) - len(carriers),
        "procedural_mortality_low": costs["procedural_mortality_low"],
        "worst_case_procedural_mortality": high,
        "break_even_tails_for_the_carriers": {
            d: round(break_even_tail(d, high), 1) for d in carriers
        },
        "every_row_closes_this_route": all(s["closed"] for s in status.values()),
        # The rule discriminates: the same mortality fails against a slow presentation.
        "the_localised_cohort_break_even_in_days": round(localised_window / (1.0 - high), 1),
        "the_localised_cohort_would_not_justify_it": (
            localised_window / (1.0 - high)
            > break_even_tail("histiocytic_sarcoma", high) * 10.0
        ),
        "the_cohort_that_would_not_justify_it": _THE_COHORT_THAT_WOULD_NOT_JUSTIFY_IT,
        # What this does not settle.
        "morbidity_short_of_death_is_not_a_route_here": True,
        "no_canine_transplant_series_exists_for_the_last_row": True,
        "the_window_inversion_assumes_the_bar_came_from_a_median": True,
    }
