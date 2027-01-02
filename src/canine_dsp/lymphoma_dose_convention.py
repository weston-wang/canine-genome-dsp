"""M.152. TWO HARM PATHS DISAGREE ABOUT WHAT A DOSE IS, AND THE DIRECTION IS FAVOURABLE-CONSERVATIVE.

FOUND BY A MONOTONICITY TEST THAT LOOKED LIKE A DEFECT AND WAS NOT. Adding `zanubrutinib` to the B CNS programme
at a dose of 0.001 -- a thousandth, contributing about 0.00004/day of kill -- flipped the row from CLEARING to
FAILING at every rate tested, and so did adding it with POTENCY FORCED TO ZERO. An agent that can do nothing
changing a verdict is the signature of an artefact, so it was chased before either result was reported.

IT IS NOT AN ARTEFACT. `evaluate` calls `derate(agents, ...)`, which builds `regimen_profiles` FROM THE AGENT
NAMES and scales every agent's kill down so the regimen stays inside its organ budget. An agent that is PRESENT
occupies budget whether or not it contributes, and everything else is de-rated to pay for it. That is correct
modelling, and the zero-potency flip is the model saying "you added a harm for no benefit".

THE REAL FINDING IS THE INCONSISTENCY IT EXPOSED, AND IT REACHES EVERY ROW ON THIS LINE.
  * THE CLOCK (`evaluate` -> `derate` -> `regimen_profiles`) charges each agent's harm AT FULL PROFILE STRENGTH,
    because a dose is represented everywhere on this line as `replace(agent, potency=potency * dose)` -- which
    scales the KILL only. The profile is then looked up BY NAME, so a half-dose agent is charged a full dose of
    harm inside the de-rating.
  * THE ORGAN BUDGET (`lymphoma_clearing_objective.two_phase_budget` -> `budget_ok`) charges
    `load x q x dose`, so it scales harm BY dose, as M.150's exact decomposition showed.
So the two halves of every verdict use different conventions for the same quantity.

THE DIRECTION, WHICH IS WHY NOTHING ALREADY REPORTED IS WITHDRAWN. The clock OVER-charges harm for any agent
given below full dose, so it de-rates the kill too hard and the clearing requirement it returns is a CEILING.
Every closure this line has computed through the clock is therefore UNDERSTATED, never flattered, and every row
reported OPEN may be open only under the over-charge. A correction in the favourable direction is applied and
labelled as a correction to a convention, never as progress in the medicine -- so the rows are NOT re-reported as
closed on the strength of it, and what follows is a statement about the instrument.

WHAT IT MEANS FOR THE TWO ROWS SETTLED TONIGHT, CHECKED RATHER THAN ASSUMED.
  * M.151 (T systemic, CLOSES): the requirement 0.05/day came from the clock with the oral cytarabine at 0.50,
    i.e. with its harm charged as though at 1.0, so the requirement is a ceiling and the closure is conservative.
    Affordability came from `two_phase_budget`, which scaled the dose correctly. THE CLOSURE STANDS and is if
    anything stronger than reported.
  * M.147 (B CNS, OPEN as a corner): its two halves used different conventions -- the requirement from the clock
    (harm at full dose) and the affordable ceiling from the budget (harm by dose). The corner is therefore not
    wrong but it is not tight either, and the row is the one to re-derive once the conventions agree.

WHAT IS NOT CLAIMED. The fix is not made here. Making the clock scale harm by dose changes the requirement on
every row at once, so it is a change to the instrument that decides every verdict and it is not being slipped in
beside a closure; it is named, its direction is stated, and it is left for a pass of its own.
"""
from __future__ import annotations

#: The flip that started it: same programme, same rate, one added agent that cannot act.
THE_ZERO_POTENCY_FLIP = {
    "programme": "B CNS, systemic construct 0.30 + intraventricular 0.70 + the closer, brain access 0.11",
    "car_t_rate": 0.12,
    "without the extra agent": {"clears": True, "clear_day": 166.1,
                                "schedule": "course/cell agents start day 56"},
    "with it at potency 0.0": {"clears": False, "clear_day": None,
                               "schedule": "all agents from day 0"},
    "reading": "an agent that contributes nothing occupies organ budget, and the de-rating makes everything "
               "else weaker. Correct modelling, not an artefact -- but only because harm is charged by NAME.",
}

#: Where each path gets its harm from.
THE_TWO_PATHS = {
    "clock": {"entry_point": "lymphoma_grounded.evaluate -> derate -> regimen_profiles",
              "dose_scales": "kill only", "harm_charged_at": "full profile strength, looked up by name"},
    "budget": {"entry_point": "lymphoma_clearing_objective.two_phase_budget -> budget_ok",
               "dose_scales": "kill and harm", "harm_charged_at": "load x q x dose"},
}

DIRECTION = ("The clock over-charges harm below full dose, so it de-rates kill too hard and its clearing "
             "requirement is a CEILING. Closures computed through it are understated; OPEN verdicts may be "
             "open only under the over-charge.")


def the_flip_is_explained_rather_than_called_an_artefact() -> bool:
    """Guard: the zero-potency flip is recorded WITH its mechanism. A monotonicity violation that is explained
    must not be left on the record as a suspected defect, and must not be deleted either."""
    a, b = THE_ZERO_POTENCY_FLIP["without the extra agent"], THE_ZERO_POTENCY_FLIP["with it at potency 0.0"]
    return a["clears"] and not b["clears"] and a["schedule"] != b["schedule"] and "not an artefact" in THE_ZERO_POTENCY_FLIP["reading"]


def the_two_paths_disagree_and_the_direction_is_stated() -> bool:
    """Guard: both paths are named with what each scales, and the direction is on the record. If a future edit
    makes them agree, this section is superseded and every row's requirement must be recomputed."""
    return (THE_TWO_PATHS["clock"]["dose_scales"] != THE_TWO_PATHS["budget"]["dose_scales"]
            and "CEILING" in DIRECTION)


def no_row_is_re_reported_as_closed_on_this() -> bool:
    """Guard: a favourable correction to a CONVENTION is not progress in the medicine. The rows stand as
    reported; this section makes no closure claim of its own."""
    d = __doc__ or ""
    return "WHAT IS NOT CLAIMED" in d and "not being slipped in" in d
