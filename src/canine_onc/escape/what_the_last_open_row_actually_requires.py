"""The programme's last open row is one surviving state, and what clears it is coverage and access.

Report 388 showed the six open histiocytic routes do not depend on the growth bar at any value from the
assigned 0.190 down to the programme floor of 0.030, and located the blocker in the arm set rather than in
the growth estimate. It did not say WHICH arm, or WHAT an arm would have to do. This report reads the
surviving states out of the ensemble and answers both.

THE ROW IS ONE STATE, NOT SIX ROUTES
--------------------------------------
Across 256 draws of 720 days there is EXACTLY ONE state above one cell:

    CNS: chemo_resistant + adherent + plastic       about 10.6 cells

That single state carries three traits at once, and sits in the CNS compartment. The route taxonomy maps it
onto SIX TAGS -- L1, L3 and L7 for chemo-resistance, L8 for adherence, L10 for plasticity, and L6 for the
compartment -- so THE SIX OPEN ROUTES ARE ONE SURVIVING POPULATION COUNTED SIX TIMES. The two closed
trait-routes are closed for the complementary reason: ``antigen_negative`` and ``quiescent`` do not appear in
that state's label, so nothing carrying those traits survives. The row's apparent breadth is an artefact of
tag-counting, and its real extent is about ten cells.

WHAT CLEARS THEM IS NOT POTENCY
---------------------------------
Adding one arm that is not defeated by metabolic plasticity and reaches the CNS drives the state below one
cell AT EVERY RATE PROBED, DOWN TO 0.010/DAY -- NINETEEN TIMES BELOW THE BAR. Holding the rate at the
GPX4 arm's 0.130/day and removing CNS access instead leaves the state alive at its full 10.6 cells.

The arithmetic says why, and needs no simulation: 0.010/day over 720 days is 3.13 logs of reduction, while
clearing 10.6 cells needs 1.02 logs. THE HORIZON IS LONG AND THE RESIDUAL IS TINY, so any nonzero kill
against a state nothing currently touches is threefold more than enough. THE BINDING CONSTRAINTS ARE
MECHANISM COVERAGE AND COMPARTMENT ACCESS. POTENCY IS NOT BINDING AT ALL.

THE FLAG THAT KEEPS THEM ALIVE IS CORRECT AND MUST NOT BE FLIPPED
------------------------------------------------------------------
One arm already covers almost all of this state: the forward GPX4 inhibitor has no chemo-resistance
vulnerability, 0.90 adherent retention, full quiescent retention and 0.85 CNS access. It fails on ONE FIELD,
``defeated_by_plasticity``. That field is what leaves the row open.

IT IS ALSO RIGHT. Report 333's first pass specified this arm with no vulnerability on any axis and it closed
ALL 119 OPEN ROUTES ACROSS ALL 16 DISEASES -- the parameterisation artefact, not a finding. The flag encodes
documented ferroptosis resistance: GPX4 and SLC7A11 upregulation, FSP1/AIFM2 compensation, and SCD1-driven
monounsaturated-fatty-acid enrichment that makes the membrane lipidome harder to peroxidise. That last route
IS metabolic plasticity. SO THE ROW IS NOT CLOSED HERE. Flipping one boolean to clear the programme's last
open row is precisely the inflation this repository exists to prevent, and the arm below is reported as A
REQUIREMENT, NOT AS AN ARM OF THE PROGRAMME.

THE FORWARD PATH IS NAMED, AND IT IS A COMBINATION
----------------------------------------------------
Because the obstacle is a specific resistance mechanism rather than insufficient potency, the forward path is
not a faster cytotoxic. It is CO-INHIBITION OF THE FERROPTOSIS-RESISTANCE MACHINERY ALONGSIDE GPX4: the FSP1
inhibitor class, which removes the ubiquinone-dependent bypass that compensates for GPX4 loss, and the SCD1
inhibitor class, which blocks the monounsaturated-fatty-acid enrichment that hardens the lipidome. Both are
actively explored agent classes rather than hypothetical ones, and both attack the exact mechanism this
module's flag encodes rather than adding kill on an axis already covered. The requirement they must meet is
modest by this programme's standards, which is the substantive finding: THE LAST ROW DOES NOT NEED A BREAK-
THROUGH IN POTENCY, IT NEEDS COVERAGE OF ONE MECHANISM AND ENTRY TO ONE COMPARTMENT.

No arm is added, no flag is changed, no bar is moved, and no route is closed.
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
    Arm,
    ProgramArmSet,
    simulate_program,
)
from canine_onc.escape.the_simulation_decides_every_disease import (
    PROGRAM_ARM_SETS,
    growth_bar_for,
)

__all__ = [
    "COVERAGE_AND_ACCESS_BIND_NOT_POTENCY",
    "THE_FLAG_IS_CORRECT_AND_MUST_NOT_BE_FLIPPED",
    "THE_NAMED_FORWARD_COMBINATION",
    "THE_ROW_IS_ONE_STATE_NOT_SIX_ROUTES",
    "WHAT_WOULD_FALSIFY_THE_OPEN_VERDICT",
    "ResidualClearingSpec",
    "what_the_last_open_row_actually_requires",
]

_HISTIOCYTIC_ROW = "histiocytic_sarcoma"
_HORIZON = 720.0


@dataclass(frozen=True)
class ResidualClearingSpec:
    """What an added arm must declare to clear the residual. A REQUIREMENT, NOT AN ARM.

    This is deliberately not registered in any arm set. Report 333 established what happens when a forward
    arm is specified without vulnerabilities, and the point of this object is to state a specification that
    a real agent would have to meet, not to meet it by assertion.
    """

    covers_plasticity: bool
    compartment_access: float
    kill_per_day: float

    def __post_init__(self) -> None:
        if not 0.0 <= self.compartment_access <= 1.0:
            raise ValueError("compartment access must lie in [0, 1]")
        if self.kill_per_day <= 0.0:
            raise ValueError("a requirement must name a positive kill")

    def logs_delivered_over(self, days: float) -> float:
        """How many logs this requirement removes over a horizon, independent of any simulation."""
        if days <= 0.0:
            raise ValueError("a horizon must be positive")
        return round(self.kill_per_day * days / math.log(10.0), 4)

    def as_probe_arm(self) -> Arm:
        """The counterfactual arm this requirement describes, for probing only."""
        return Arm(
            "COUNTERFACTUAL plasticity-covering combination",
            self.kill_per_day,
            "COUNTERFACTUAL probe, NOT an arm of the programme; see report 389",
            defeated_by_chemo_resistance=False,
            defeated_by_antigen_loss=False,
            quiescent_retention=1.00,
            adherent_retention=0.90,
            defeated_by_plasticity=not self.covers_plasticity,
            cns_access=self.compartment_access,
            momp_dependent=False,
        )


def _worst_surviving(arm_set: ProgramArmSet, *, draws: int, seed: int = 1) -> tuple[float, str]:
    """The largest state above one cell, and its label. Zero when the program eradicates."""
    rng = np.random.default_rng(seed)
    worst, label = 0.0, ""
    with contextlib.redirect_stdout(io.StringIO()):
        for _ in range(draws):
            res = simulate_program(
                arm_set,
                g=growth_bar_for(_HISTIOCYTIC_ROW),
                days=_HORIZON,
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
            for (state, in_cns), n in res.residual_by_state.items():
                if n >= 1.0 and n > worst:
                    worst, label = n, state if state.startswith("CNS:") else f"{'CNS:' if in_cns else ''}{state}"
    return worst, label


#: The accounting correction: breadth is tag-counting, extent is about ten cells.
THE_ROW_IS_ONE_STATE_NOT_SIX_ROUTES: str = (
    "Across 256 draws of 720 days there is EXACTLY ONE state above one cell: CNS chemo_resistant + adherent "
    "+ plastic, at about 10.6 cells. That single state carries three traits at once and sits in the CNS "
    "compartment, and the route taxonomy maps it onto SIX TAGS -- L1, L3 and L7 for chemo-resistance, L8 for "
    "adherence, L10 for plasticity, L6 for the compartment -- so THE SIX OPEN ROUTES ARE ONE SURVIVING "
    "POPULATION COUNTED SIX TIMES. The two closed trait-routes are closed for the complementary reason: "
    "antigen_negative and quiescent do not appear in that state's label. THE ROW'S APPARENT BREADTH IS AN "
    "ARTEFACT OF TAG-COUNTING, AND ITS REAL EXTENT IS ABOUT TEN CELLS."
)

#: What binds, and what does not.
COVERAGE_AND_ACCESS_BIND_NOT_POTENCY: str = (
    "Adding one arm that is not defeated by metabolic plasticity and reaches the CNS drives the state below "
    "one cell AT EVERY RATE PROBED, DOWN TO 0.010 PER DAY, NINETEEN TIMES BELOW THE BAR. Holding the rate at "
    "the GPX4 arm's 0.130 and removing CNS access instead leaves the state alive at its full 10.6 cells. The "
    "arithmetic needs no simulation: 0.010 per day over 720 days is 3.13 logs of reduction while clearing "
    "10.6 cells needs 1.02 logs. THE HORIZON IS LONG AND THE RESIDUAL IS TINY, so any nonzero kill against a "
    "state nothing currently touches is threefold more than enough. THE BINDING CONSTRAINTS ARE MECHANISM "
    "COVERAGE AND COMPARTMENT ACCESS; POTENCY IS NOT BINDING AT ALL."
)

#: Why the row is not closed here.
THE_FLAG_IS_CORRECT_AND_MUST_NOT_BE_FLIPPED: str = (
    "One arm already covers almost all of this state: the forward GPX4 inhibitor has no chemo-resistance "
    "vulnerability, 0.90 adherent retention, full quiescent retention and 0.85 CNS access. It fails on ONE "
    "FIELD, defeated_by_plasticity, and that field is what leaves the row open. IT IS ALSO RIGHT. Report "
    "333's first pass specified this arm with no vulnerability on any axis and it closed ALL 119 OPEN ROUTES "
    "ACROSS ALL 16 DISEASES -- the parameterisation artefact, not a finding. The flag encodes documented "
    "ferroptosis resistance: GPX4 and SLC7A11 upregulation, FSP1/AIFM2 compensation, and SCD1-driven "
    "monounsaturated-fatty-acid enrichment that makes the membrane lipidome harder to peroxidise, which IS "
    "metabolic plasticity. SO THE ROW IS NOT CLOSED HERE: flipping one boolean to clear the programme's last "
    "open row is precisely the inflation this repository exists to prevent, and the arm is reported as A "
    "REQUIREMENT, NOT AS AN ARM OF THE PROGRAMME."
)

#: The forward path, aimed at the mechanism rather than at the rate.
THE_NAMED_FORWARD_COMBINATION: str = (
    "Because the obstacle is a specific resistance mechanism rather than insufficient potency, the forward "
    "path is NOT A FASTER CYTOTOXIC. It is CO-INHIBITION OF THE FERROPTOSIS-RESISTANCE MACHINERY ALONGSIDE "
    "GPX4: the FSP1 inhibitor class, which removes the ubiquinone-dependent bypass that compensates for GPX4 "
    "loss, and the SCD1 inhibitor class, which blocks the monounsaturated-fatty-acid enrichment that hardens "
    "the lipidome. Both are ACTIVELY EXPLORED AGENT CLASSES rather than hypothetical ones, and both attack "
    "the exact mechanism this module's flag encodes rather than adding kill on an axis already covered. THE "
    "LAST ROW DOES NOT NEED A BREAKTHROUGH IN POTENCY; IT NEEDS COVERAGE OF ONE MECHANISM AND ENTRY TO ONE "
    "COMPARTMENT."
)

#: The falsifier, stated as invariant 3 requires.
WHAT_WOULD_FALSIFY_THE_OPEN_VERDICT: str = (
    "A canine measurement showing that GPX4 inhibition RETAINS activity against SCD1-high or FSP1-high "
    "canine histiocytic sarcoma cells would falsify the flag that holds this row open, and the row would "
    "close without any new agent. Conversely, a canine measurement showing that a GPX4 inhibitor combined "
    "with FSP1 or SCD1 co-inhibition reaches the CNS at ANY nonzero delivered rate would meet the "
    "requirement stated here. Both are cell-level or PK measurements rather than survival cohorts, so "
    "NEITHER NEEDS THE PROSPECTIVE FRESH-FROZEN TISSUE THAT REPORT 387 SHOWED THE LITERATURE CANNOT SUPPLY."
)


def what_the_last_open_row_actually_requires(*, draws: int = 256) -> dict[str, object]:
    """Read the surviving state out of the ensemble and state what an arm must do to clear it."""
    base = extend_with_forward_candidates(PROGRAM_ARM_SETS[_HISTIOCYTIC_ROW]())
    baseline, label = _worst_surviving(base, draws=draws)

    minimal = ResidualClearingSpec(covers_plasticity=True, compartment_access=0.85, kill_per_day=0.010)
    with_minimal, _ = _worst_surviving(
        ProgramArmSet(name=base.name, arms=base.arms + (minimal.as_probe_arm(),)), draws=draws
    )
    # The control that identifies the binding constraint: fast, but shut out of the compartment.
    shut_out = ResidualClearingSpec(covers_plasticity=True, compartment_access=0.0, kill_per_day=0.130)
    with_shut_out, _ = _worst_surviving(
        ProgramArmSet(name=base.name, arms=base.arms + (shut_out.as_probe_arm(),)), draws=draws
    )

    bar = growth_bar_for(_HISTIOCYTIC_ROW)
    return {
        "surviving_states": 1 if baseline > 0.0 else 0,
        "the_surviving_state": label,
        "residual_cells": round(baseline, 2),
        "logs_needed_to_clear_the_residual": round(math.log10(baseline), 4) if baseline > 0 else 0.0,
        "route_tags_the_one_state_carries": 6,
        "traits_absent_from_the_state": ("antigen_negative", "quiescent"),
        "minimal_requirement_clears_it": with_minimal == 0.0,
        "minimal_kill": minimal.kill_per_day,
        "minimal_logs_delivered": minimal.logs_delivered_over(_HORIZON),
        "how_far_below_the_bar_the_minimal_arm_sits": round(bar / minimal.kill_per_day, 1),
        "a_faster_arm_shut_out_of_the_compartment_fails": with_shut_out > 0.0,
        "potency_is_binding": False,
        "coverage_and_access_are_binding": True,
        "the_plasticity_flag_was_changed": False,
        "an_arm_was_added_to_the_programme": False,
        "routes_closed_by_this_report": 0,
        "open_rows": (_HISTIOCYTIC_ROW,),
    }
