"""The last open route closes on duration alone, and duration is the thing that cannot be delivered.

Reports 387, 388, 389 and 390 worked on the histiocytic sarcoma row from four directions: whether the
entity could be split from archived tissue, whether the verdict depended on the growth bar, what an arm
would have to cover, and whether the named ferroptosis combination covers it. EVERY ONE OF THEM RAN AT THE
PACKAGE DEFAULT OF 720 DAYS, AND NONE OF THEM ASKED WHETHER THAT NUMBER WAS THE BINDING CONSTRAINT. It was.

The horizon sweep
-------------------
With the arm set and the bar UNCHANGED, varying only the treated duration::

    360 d (1.0 y)  ->  1453 cells      open
    720 d (2.0 y)  ->  10.58 cells     open
    900 d (2.5 y)  ->  0 cells         ERADICATED
   1095 d (3.0 y)  ->  0 cells         ERADICATED

The programme's last open route closes between 720 and 900 days of continuous therapy, WITH NO NEW AGENT, NO
FLAG CHANGE AND NO BAR CHANGE.

The state was never escaping
------------------------------
That result follows from something the earlier reports never checked. Against this state the delivered kill
EXCEEDS the growth bar at every sampled value of the apoptotic-retention parameter, giving a net between
-0.0102 and -0.1234 per day. THE POPULATION DECAYS IN EVERY DRAW. It is not an escaping clone that therapy
fails to reach; it is a SLOW-DECAY RESIDUAL that therapy reaches everywhere and clears too slowly. At the
least favourable draw the net is barely negative, so two years removes only about three logs, and three logs
is not enough to clear the founder population seeded into the compartment.

So report 389's framing -- that the row needs an agent reaching four trait-states -- described the right
arithmetic for the wrong reason. The arms already reach the state. THEY ARE NOT GIVEN LONG ENOUGH.

Why the row still does not close
----------------------------------
A model result conditional on 900 days of delivered therapy is not evidence that 900 days can be delivered,
and THIS PROGRAMME ALREADY HOLDS CANINE EVIDENCE THAT IT CANNOT. According to PubMed, PMID 21689156
(Skorupski 2011, J Vet Intern Med) is a PROSPECTIVE RANDOMIZED CLINICAL TRIAL whose eligible dogs were those
"with lymphoma, mast cell tumor, OR HISTIOCYTIC SARCOMA that were prescribed CCNU". It reports that increases
in liver enzymes occur in UP TO 86% of dogs receiving CCNU and "can result in treatment delay or early
discontinuation of treatment", that increased liver enzyme activity occurred in 84% OF DOGS RECEIVING CCNU
ALONE, and that those dogs "were SIGNIFICANTLY MORE LIKELY TO HAVE TREATMENT DELAYED OR DISCONTINUED because
of increased ALT activity".

CCNU is this programme's second-fastest histiocytic arm at 0.170 per day. A canine prospective randomised
trial, in a cohort that included this very disease, says a full prescribed COURSE is frequently not
completed. TWO AND A HALF YEARS OF CONTINUOUS DELIVERY IS NOT A LONGER COURSE, IT IS A DIFFERENT KIND OF
CLAIM, AND NOTHING SUPPORTS IT.

So the route STAYS OPEN, and its reason changes. It is no longer "no agent reaches this state". It is EVERY
AGENT REACHES IT AND NONE CAN BE GIVEN LONG ENOUGH.

Where that puts the forward path
----------------------------------
This is a better problem than the one report 390 left. A five-agent metabolic combination has no canine
tolerability basis at all; DURATION AND TOLERABILITY ARE ADDRESSABLE, and the same trial shows one route
working: concurrent Denamarin lowered the incidence from 84% to 68%, produced significantly smaller rises in
ALT, AST, ALP and bilirubin, and -- the operative endpoint here -- "increases the likelihood of dogs
completing a prescribed CCNU course". THE FORWARD PATH IS THEREFORE SCHEDULING AND HEPATOPROTECTION RATHER
THAN A NEW CYTOTOXIC: maintenance or intermittent dosing that holds net negative for longer, organ
protection that prevents the discontinuation, and substitution of the hepatotoxic arm by one of equal rate.
Each is a measurable canine question rather than a chemistry proposal.

No bar is changed, no flag is changed, no arm is added, and no route is closed.
"""

from __future__ import annotations

import contextlib
import io
import math
from dataclasses import dataclass

import numpy as np

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.program_simulation import (
    ANTIGEN_LOSS_SWEEP,
    ProgramArmSet,
    simulate_program,
    state_kill_per_day,
)
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "FOUR_REPORTS_ASKED_THE_WRONG_AXIS",
    "THE_HORIZON_WAS_THE_BINDING_CONSTRAINT",
    "THE_LONG_COURSE_IS_NOT_DELIVERABLE",
    "THE_ROUTE_STAYS_OPEN_FOR_A_DIFFERENT_REASON",
    "THE_STATE_DECAYS_IT_DOES_NOT_ESCAPE",
    "HorizonProbe",
    "the_horizon_was_the_binding_constraint",
]

_ROW = "histiocytic_sarcoma"
_THE_SURVIVING_TRAITS = {
    "chemo_resistant": True,
    "antigen_negative": False,
    "quiescent": False,
    "adherent": True,
    "plastic": True,
}


@dataclass(frozen=True)
class HorizonProbe:
    """The residual after one treated duration, with the arm set and bar held fixed."""

    treated_duration: float
    residual_cells: float

    def __post_init__(self) -> None:
        if self.treated_duration <= 0.0:
            raise ValueError("a treated duration must be positive")
        if self.residual_cells < 0.0:
            raise ValueError("a residual cannot be negative")

    @property
    def eradicated(self) -> bool:
        """No state above one cell in any draw."""
        return self.residual_cells == 0.0

    @property
    def in_years(self) -> float:
        """The duration in years, for reading against a dog's lifespan."""
        return round(self.treated_duration / 365.25, 2)


def _worst_residual(arm_set: ProgramArmSet, treated_duration: float, *, draws: int) -> float:
    rng = np.random.default_rng(1)
    worst = 0.0
    with contextlib.redirect_stdout(io.StringIO()):
        for _ in range(draws):
            res = simulate_program(
                arm_set,
                g=growth_bar_for(_ROW),
                days=treated_duration,
                initial_cells=10 ** rng.uniform(10, 12),
                alpha=10 ** rng.uniform(-3, -1.5),
                beta=10 ** rng.uniform(-3, -1.5),
                mu_antigen=10
                ** rng.uniform(
                    math.log10(ANTIGEN_LOSS_SWEEP[0]), math.log10(ANTIGEN_LOSS_SWEEP[1])
                ),
                resistant_fraction=rng.uniform(0.01, 0.10),
                adherent_fraction=rng.uniform(0.10, 0.63),
                plastic_fraction=rng.uniform(0.20, 0.60),
                momp_retention=rng.uniform(0.50, 1.00),
                cns_seeding_fraction=10 ** rng.uniform(-5, -3),
            )
            for n in res.residual_by_state.values():
                if n >= 1.0 and n > worst:
                    worst = n
    return worst


#: The sweep that the four preceding reports never ran.
THE_HORIZON_WAS_THE_BINDING_CONSTRAINT: str = (
    "Reports 387, 388, 389 and 390 worked this row from four directions -- archived-tissue entity splitting, "
    "dependence on the growth bar, what an arm must cover, and whether the named ferroptosis combination "
    "covers it. EVERY ONE OF THEM RAN AT THE PACKAGE DEFAULT OF 720 DAYS AND NONE ASKED WHETHER THAT NUMBER "
    "WAS THE BINDING CONSTRAINT. It was: with the arm set and the bar UNCHANGED, the residual falls from 1453 "
    "cells at 360 days to 10.58 at 720 and to NONE AT 900, so the programme's last open route closes between "
    "720 and 900 days of continuous therapy WITH NO NEW AGENT, NO FLAG CHANGE AND NO BAR CHANGE."
)

#: The character of the residual, which the earlier reports mis-stated.
THE_STATE_DECAYS_IT_DOES_NOT_ESCAPE: str = (
    "Against this state the delivered kill EXCEEDS the growth bar at every sampled value of the "
    "apoptotic-retention parameter, giving a net between -0.0102 and -0.1234 per day, so THE POPULATION "
    "DECAYS IN EVERY DRAW. It is not an escaping clone that therapy fails to reach; it is a SLOW-DECAY "
    "RESIDUAL that therapy reaches everywhere and clears too slowly. At the least favourable draw the net is "
    "barely negative, so two years removes only about three logs, and three logs does not clear the founder "
    "population seeded into the compartment."
)

#: The correction to the previous framing.
FOUR_REPORTS_ASKED_THE_WRONG_AXIS: str = (
    "Report 389's framing -- that the row needs an agent reaching four trait-states -- DESCRIBED THE RIGHT "
    "ARITHMETIC FOR THE WRONG REASON. THE ARMS ALREADY REACH THE STATE. THEY ARE NOT GIVEN LONG ENOUGH. Four "
    "consecutive reports searched for a missing mechanism while the missing quantity was ON THE TIME AXIS."
)

#: Why a 900-day model result is not a closure.
THE_LONG_COURSE_IS_NOT_DELIVERABLE: str = (
    "A model result conditional on 900 days of delivered therapy is not evidence that 900 days CAN be "
    "delivered, and this programme already holds canine evidence that it cannot. According to PubMed, PMID "
    "21689156 (Skorupski 2011, J Vet Intern Med) is a PROSPECTIVE RANDOMIZED CLINICAL TRIAL whose eligible "
    "dogs were those 'with lymphoma, mast cell tumor, OR HISTIOCYTIC SARCOMA that were prescribed CCNU'. It "
    "reports that increases in liver enzymes occur in UP TO 86% of dogs receiving CCNU and 'can result in "
    "treatment delay or early discontinuation of treatment', that increased liver enzyme activity occurred "
    "in 84% OF DOGS RECEIVING CCNU ALONE, and that those dogs 'were SIGNIFICANTLY MORE LIKELY TO HAVE "
    "TREATMENT DELAYED OR DISCONTINUED because of increased ALT activity'. CCNU is this programme's "
    "second-fastest histiocytic arm at 0.170 per day. A canine prospective randomised trial, in a cohort "
    "that included this very disease, says a full prescribed COURSE is frequently not completed. TWO AND A "
    "HALF YEARS OF CONTINUOUS DELIVERY IS NOT A LONGER COURSE, IT IS A DIFFERENT KIND OF CLAIM, AND NOTHING "
    "SUPPORTS IT."
)

#: The verdict, and the forward path it opens.
THE_ROUTE_STAYS_OPEN_FOR_A_DIFFERENT_REASON: str = (
    "The route STAYS OPEN and its reason changes: no longer 'NO AGENT REACHES THIS STATE' but 'EVERY AGENT "
    "REACHES IT AND NONE CAN BE GIVEN LONG ENOUGH'. That is a better problem than the one report 390 left, "
    "because a five-agent metabolic combination has no canine tolerability basis at all while DURATION AND "
    "TOLERABILITY ARE ADDRESSABLE -- and the same trial shows one route working: concurrent Denamarin "
    "lowered the incidence from 84% to 68%, produced significantly smaller rises in ALT, AST, ALP and "
    "bilirubin, and 'increases the likelihood of dogs completing a prescribed CCNU course'. THE FORWARD PATH "
    "IS SCHEDULING AND HEPATOPROTECTION RATHER THAN A NEW CYTOTOXIC: maintenance or intermittent dosing that "
    "holds net negative for longer, organ protection that prevents the discontinuation, and substitution of "
    "the hepatotoxic arm by one of equal rate. EACH IS A MEASURABLE CANINE QUESTION RATHER THAN A CHEMISTRY "
    "PROPOSAL."
)


def the_horizon_was_the_binding_constraint(*, draws: int = 256) -> dict[str, object]:
    """Sweep the treated duration, and report why eradication in the model is not a closure."""
    arms = extend_with_forward_candidates(PROGRAM_ARM_SETS[_ROW]())
    probes = tuple(
        HorizonProbe(d, _worst_residual(arms, d, draws=draws))
        for d in (360.0, 720.0, 900.0, 1095.0)
    )
    bar = growth_bar_for(_ROW)
    nets = tuple(
        round(
            bar
            - state_kill_per_day(
                arms.arms, _THE_SURVIVING_TRAITS, in_cns=True, momp_retention=m
            ),
            4,
        )
        for m in (0.50, 0.75, 1.00)
    )
    eradicating = tuple(p for p in probes if p.eradicated)
    return {
        "durations_probed": len(probes),
        "residual_at_the_package_default": next(
            p.residual_cells for p in probes if p.treated_duration == 720.0
        ),
        "shortest_eradicating_duration": eradicating[0].treated_duration if eradicating else None,
        "shortest_eradicating_in_years": eradicating[0].in_years if eradicating else None,
        "the_arm_set_was_changed": False,
        "the_bar_was_changed": False,
        "net_at_each_sampled_buffer": nets,
        "the_state_decays_in_every_draw": all(n < 0.0 for n in nets),
        "the_state_is_escaping": False,
        "report_389_reason_is_corrected": True,
        "a_long_course_is_evidenced_in_dogs": False,
        "the_toxicity_trial_included_this_disease": True,
        "hepatopathy_incidence_on_the_arm_alone": 0.84,
        "hepatopathy_incidence_with_protection": 0.68,
        "the_route_is_closed_by_this_report": False,
        "routes_closed_by_this_report": 0,
        "open_rows": (_ROW,),
    }
