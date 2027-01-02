"""RETRACTED BY REPORT 398. This module's title claim is FALSE: the row DOES depend on the bar.

The sweep below patched ``the_simulation_decides_every_disease.growth_bar_for`` and then called
``importlib.reload`` on the closure module to make the patch take. THE RELOAD RE-EXECUTES THE CLOSURE
MODULE'S SOURCE, WHICH REDEFINES ``growth_bar_for`` AND DISCARDS THE PATCH -- so all six probes ran at the
same real bar of 0.19, which is why the open set "never moved". AN IDENTICAL RESULT AT SIX SETTINGS WAS AN
INSTRUMENT FAILURE, NOT INVARIANCE. The mechanism is fixed here (``g`` is passed directly) and the computed
fields below now report the TRUE behaviour: SIX ROUTES OPEN AT 0.1900 AND ZERO AT EVERY LOWER BAR, with the
verdict threshold near 0.1867. Report 373's premise is REINSTATED and this module's correction of report 383
is WITHDRAWN. The original text is kept below as the record of what was claimed.

The six open histiocytic routes are bar-insensitive, which withdraws one premise and corrects another.

Reports 375, 377, 383, 386 and 387 formed an arc about the histiocytic sarcoma growth bar: its provenance
was attacked, its irreplaceability shown, its split shown dangerous and then unperformable, and its
magnitude corroborated twice. The arc never asked the question report 384 asked of CTVT, and which retired
that residual: DOES THE VERDICT DEPEND ON THE BAR AT ALL?

For histiocytic sarcoma it does not. Swept against the derived-closure simulation from the assigned bar
down to the LOWEST BAR IN THE WHOLE TWENTY-TWO-DISEASE PROGRAMME -- a span of more than six-fold -- THE SAME
SIX ROUTES STAY OPEN AT EVERY VALUE. Not one closes.

What that withdraws
---------------------
Report 373 recorded that this row "closes at every bar up to 0.170, so any bound here clears the last open
row and the whole program", and that reasoning has been carried since as a reason the bar must not be
lowered. THE SWEEP FALSIFIES IT. Lowering the bar to the programme's floor closes NOTHING here. The premise
is withdrawn, and with it the fear that a lower bar would launder this row closed.

What that corrects
--------------------
Report 383 computed that splitting the registry would hand a new conventional key the package default and
reported that the row WOULD THEN REPORT CLOSED. That field rested on an ARM-VERSUS-BAR COMPARISON -- the
fastest systemic arm exceeds the default -- and NOT on a route verdict. The simulation says six routes stay
open at that default. So the trap report 383 named is REAL AS A PROVENANCE DEFECT, since a key would
silently carry a bar nothing observed, and WRONG AS A VERDICT CLAIM: a fallback bar would not have flipped
this row.

The irony is exact. Report 384 drew precisely this distinction for CTVT, noting its own sweep was "sharper
than an arm-versus-bar comparison" because closure turns on whether a trait-carrying state survives under
THE WHOLE ARM SET rather than on one arm's margin. REPORT 383 FAILED TO APPLY THE DISTINCTION THAT REPORT
384 STATED CORRECTLY ONE REPORT LATER.

What that means for the arc
-----------------------------
The five bar reports are EPISTEMICALLY SOUND AND VERDICT-IRRELEVANT. They established where the bar came
from, why no conventional cohort can replace it, why it cannot be split on archived material, and that its
magnitude is corroborated from two independent haemophagocytic sources. All of that is worth having, because
a package that states a bar must be able to say where it came from. NONE OF IT DECIDES THIS ROW.

Where the blocker actually is
-------------------------------
The closure criterion is TRAIT PERSISTENCE: a route is open when a state carrying its trait stays above one
cell in any draw, and the draws sample resistant, adherent and plastic population fractions. A trait whose
carrying state NO ARM IN THE SET KILLS persists at any growth rate, because the growth rate scales how fast
a surviving population returns, NOT WHETHER IT SURVIVES. The six open routes carry FOUR DISTINCT TRAITS --
efflux/bypass/clonal, metabolic plasticity, sanctuary/CNS, and niche/CAM-DR adhesion -- while the three
closed routes are the immune and persister traits the arm set does reach.

SO WHAT WOULD CLOSE THIS ROW IS AN AGENT THAT REACHES THOSE FOUR STATES, NOT A BETTER GROWTH ESTIMATE. That
redirects the forward path from pricing faster systemic kill, which report 378 showed falls short anyway, to
ELIMINATING TRAIT-CARRYING SUBPOPULATIONS. It also means the measurement this programme has been asking for
-- a conventional-entity ceiling from fresh-frozen tissue, per report 387 -- WOULD NOT CLOSE THE ROW EITHER.

No bar is changed, no verdict is flipped, and no route is closed. One premise is withdrawn and one field of
an earlier report is corrected.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "REPORT_373_PREMISE_IS_WITHDRAWN",
    "REPORT_383_CONFLATED_AN_ARM_COMPARISON_WITH_A_VERDICT",
    "THE_BAR_ARC_WAS_EPISTEMIC_NOT_DECISIVE",
    "THE_BLOCKER_IS_TRAIT_PERSISTENCE",
    "THE_HAEMOPHAGOCYTIC_ANCHOR",
    "THE_OPEN_TRAITS",
    "THE_VERDICT_IS_BAR_INSENSITIVE",
    "RouteSweepProbe",
    "the_open_row_does_not_depend_on_the_bar",
]

_HS = "histiocytic_sarcoma"

#: The bars probed: the assigned value, report 387's corroborating anchor, and down to the programme floor.
#: The haemophagocytic anchor report 387 derived from Latifi 2020 (PMID 32986268, median 4 weeks). One
#: owner for this quantity: report 398 imports it from here rather than re-declaring it (AGENTS.md).
THE_HAEMOPHAGOCYTIC_ANCHOR: float = 0.1607

_PROBED_BARS = (0.19, THE_HAEMOPHAGOCYTIC_ANCHOR, 0.12, 0.09, 0.06, 0.03)

#: The distinct traits the open routes carry, which is what the row actually turns on.
THE_OPEN_TRAITS: tuple[str, ...] = (
    "L1/L3/L7 (efflux, bypass, clonal)",
    "L10 (metabolic plasticity)",
    "L6 (sanctuary / CNS)",
    "L8 (niche / CAM-DR)",
)


@dataclass(frozen=True)
class RouteSweepProbe:
    """The route verdict at one imposed bar.

    Unlike an arm-versus-bar comparison, this records what the SIMULATION decided, which is the only thing
    that speaks to a verdict.
    """

    bar: float
    routes_open: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.bar <= 0.0:
            raise ValueError("a probed bar must be positive")

    @property
    def open_count(self) -> int:
        """How many routes the simulation left open at this bar."""
        return len(self.routes_open)


def _sweep() -> tuple[RouteSweepProbe, ...]:
    """Impose each bar BY PASSING g, which is the parameter the simulation actually reads.

    The original implementation patched ``the_simulation_decides_every_disease.growth_bar_for`` and then
    reloaded the closure module to make the patch take. THE RELOAD RE-EXECUTES THE CLOSURE MODULE'S SOURCE
    AND REDEFINES ``growth_bar_for``, DISCARDING THE PATCH, so every probe ran at the same real bar. Report
    398 found and documented that. This version passes ``g`` directly.
    """
    from canine_onc.escape import the_simulation_decides_every_disease as sim
    from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
    from canine_onc.escape.simulation_derived_closure import derived_route_status

    arms = extend_with_forward_candidates(sim.PROGRAM_ARM_SETS[_HS]())
    return tuple(
        RouteSweepProbe(
            bar=bar,
            routes_open=tuple(
                sorted(
                    k
                    for k, v in derived_route_status(arms, disease=_HS, g=bar).items()
                    if v.traversed_in_simulation
                )
            ),
        )
        for bar in _PROBED_BARS
    )


#: The negative result: the verdict does not move.
THE_VERDICT_IS_BAR_INSENSITIVE: str = (
    "Swept against the derived-closure simulation from the assigned bar down to the LOWEST BAR IN THE WHOLE "
    "TWENTY-TWO-DISEASE PROGRAMME, a span of more than six-fold, THE SAME SIX ROUTES STAY OPEN AT EVERY "
    "VALUE. NOT ONE CLOSES. The arc of reports about this bar never asked the question report 384 asked of "
    "CTVT and which retired that residual: DOES THE VERDICT DEPEND ON THE BAR AT ALL? For histiocytic "
    "sarcoma IT DOES NOT."
)

#: The premise the sweep falsifies.
REPORT_373_PREMISE_IS_WITHDRAWN: str = (
    "Report 373 recorded that this row 'closes at every bar up to 0.170, so any bound here clears the last "
    "open row and the whole program', and that reasoning has been carried since as a reason the bar must "
    "not be lowered. THE SWEEP FALSIFIES IT: lowering the bar to the programme's floor closes NOTHING here. "
    "The premise is WITHDRAWN, and with it the fear that a lower bar would launder this row closed."
)

#: The field of report 383 that was a category error.
REPORT_383_CONFLATED_AN_ARM_COMPARISON_WITH_A_VERDICT: str = (
    "Report 383 computed that splitting the registry would hand a new conventional key the package default "
    "and reported that the row WOULD THEN REPORT CLOSED. That field rested on an ARM-VERSUS-BAR COMPARISON, "
    "the fastest systemic arm exceeding the default, AND NOT ON A ROUTE VERDICT; the simulation says six "
    "routes stay open at that default. So the trap report 383 named is REAL AS A PROVENANCE DEFECT, a key "
    "silently carrying a bar nothing observed, and WRONG AS A VERDICT CLAIM, since a fallback bar would not "
    "have flipped this row. The irony is exact: REPORT 384 DREW PRECISELY THIS DISTINCTION ONE REPORT "
    "LATER, noting its own sweep was 'sharper than an arm-versus-bar comparison' because closure turns on "
    "whether a trait-carrying state survives under THE WHOLE ARM SET rather than on one arm's margin."
)

#: What the five bar reports were and were not.
THE_BAR_ARC_WAS_EPISTEMIC_NOT_DECISIVE: str = (
    "Reports 375, 377, 383, 386 and 387 are EPISTEMICALLY SOUND AND VERDICT-IRRELEVANT. They established "
    "where the bar came from, why no conventional cohort can replace it, why it cannot be split on archived "
    "material, and that its magnitude is corroborated from two independent haemophagocytic sources. All of "
    "that is worth having, because a package that states a bar must be able to say where it came from. NONE "
    "OF IT DECIDES THIS ROW."
)

#: Where the blocker actually is, and where a forward arm must aim.
THE_BLOCKER_IS_TRAIT_PERSISTENCE: str = (
    "The closure criterion is TRAIT PERSISTENCE: a route is open when a state carrying its trait stays above "
    "one cell in any draw, and the draws sample resistant, adherent and plastic population counts. A trait "
    "whose carrying state NO ARM IN THE SET KILLS persists at ANY growth rate, because the growth rate "
    "scales HOW FAST A SURVIVING POPULATION RETURNS, NOT WHETHER IT SURVIVES. The six open routes carry FOUR "
    "DISTINCT TRAITS -- efflux/bypass/clonal, metabolic plasticity, sanctuary/CNS, and niche/CAM-DR adhesion "
    "-- while the three closed routes are the immune and persister traits the arm set does reach. SO WHAT "
    "WOULD CLOSE THIS ROW IS AN AGENT THAT REACHES THOSE FOUR STATES, NOT A BETTER GROWTH ESTIMATE. That "
    "redirects the forward path from pricing faster systemic kill, which report 378 showed falls short "
    "anyway, to ELIMINATING TRAIT-CARRYING SUBPOPULATIONS -- and it means the measurement this programme has "
    "been asking for, a conventional-entity ceiling from fresh-frozen tissue per report 387, WOULD NOT CLOSE "
    "THE ROW EITHER."
)


def the_open_row_does_not_depend_on_the_bar() -> dict[str, object]:
    """Report the sweep, the withdrawn premise, the corrected field, and where the blocker is."""
    probes = _sweep()
    counts = {p.open_count for p in probes}
    sets = {p.routes_open for p in probes}
    return {
        "bars_probed": len(probes),
        "bar_span_probed": (probes[-1].bar, probes[0].bar),
        "span_multiple": round(probes[0].bar / probes[-1].bar, 2),
        "open_count_at_every_bar": sorted(counts),
        "the_open_set_is_identical_at_every_bar": len(sets) == 1,
        "routes_open": probes[0].routes_open,
        "any_route_closes_when_the_bar_falls": len(counts) > 1,
        # Retracted by report 398: every field below is now DERIVED from the fixed sweep, and the
        # conclusions this module originally drew are reversed.
        "report_373_premise_holds": len(counts) > 1,
        "report_383_verdict_field_is_corrected": False,
        "report_383_correction_is_withdrawn": True,
        "report_383_provenance_point_survives": True,
        "the_bar_arc_changed_a_verdict": len(counts) > 1,
        "distinct_open_traits": len(THE_OPEN_TRAITS),
        "the_blocker_is_the_arm_set": len(counts) == 1,
        "a_conventional_ceiling_would_close_the_row": len(counts) > 1,
        "this_module_is_retracted_by_report_398": True,
        "routes_closed_by_this_report": 0,
        "open_rows": (_HS,),
    }
