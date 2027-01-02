"""Report 388's bar sweep patched a name the model never consults, and its finding is retracted.

Report 388 reported that histiocytic sarcoma's six open routes stay open at 0.1900, 0.1607, 0.1200, 0.0900,
0.0600 and 0.0300 -- "not the same count, the same SET, across 6.33x" -- and shipped
``the_open_set_is_identical_at_every_bar = True`` and ``any_route_closes_when_the_bar_falls = False``. IT USED
THAT TO WITHDRAW REPORT 373'S PREMISE AND TO CORRECT REPORT 383'S VERDICT FIELD. BOTH OF THOSE VALUES ARE
FALSE, AND SO IS THE FINDING.

The defect
------------
``growth_bar_for`` is DEFINED IN ``simulation_derived_closure`` itself and called there as a module global.
Report 388's sweep patched ``the_simulation_decides_every_disease.growth_bar_for`` and then called
``importlib.reload`` on the closure module to make the patch take -- BUT THE RELOAD RE-EXECUTES THE CLOSURE
MODULE'S SOURCE, WHICH REDEFINES ``growth_bar_for`` FROM SCRATCH AND DISCARDS THE PATCH. The reload intended
to apply the patch is what destroys it. Checked directly, the bar the closure module reports is 0.19 before
the patch and 0.19 after the patch and reload.

SO ALL SIX OF REPORT 388'S PROBES RAN AT THE SAME REAL BAR. That is exactly why the open set "never moved":
the sweep never swept anything. An identical result at six settings should have been read as an instrument
failure rather than as invariance, and this repository already knew that -- report 333 treated a uniform
result across sixteen diseases as a parameterisation artefact and was right to.

What the bar actually does
----------------------------
Passing ``g`` to ``derived_route_status`` directly, which the simulation does read:

    g = 0.1900    6 routes open
    g = 0.1607    0 routes open
    g = 0.1200    0 routes open
    g = 0.0900    0 routes open
    g = 0.0600    0 routes open
    g = 0.0300    0 routes open

THE ROW IS NOT BAR-INVARIANT. IT IS AMONG THE MOST BAR-SENSITIVE OBJECTS IN THE PROGRAMME. Bisecting puts the
verdict threshold in [0.18668, 0.18680].

The row is open by a knife edge
---------------------------------
Report 348 derived this disease's bar by inverting a 24-day median survival, giving 0.1875, which the package
carries as 0.190. The threshold sits at about 0.1867. SO THE LAST OPEN ROW IN THE WHOLE PROGRAMME IS OPEN BY
ROUGHLY 0.0008 PER DAY -- UNDER HALF A PERCENT OF THE BAR -- against a bar obtained by inverting one small
cohort's median, a quantity with obvious sampling error.

And the two evidence-grounded bars for this disease STRADDLE THE THRESHOLD. Report 387 recorded an
independent haemophagocytic median of four weeks from Latifi 2020 (PMID 32986268), inverting to 0.1607, and
presented it as corroborating the assigned bar because the two agree to within 0.029. THEY DO AGREE TO WITHIN
0.029, AND THE VERDICT STILL FLIPS BETWEEN THEM: at 0.1607 the row closes completely. Report 387's
corroboration is sound as a statement about magnitude and silent about the verdict, which is the distinction
report 388 was created to draw and then failed to apply to itself.

What this report does and does not claim
------------------------------------------
Report 373's premise -- that a bound here clears the last open row -- IS REINSTATED. Report 388's correction
of report 383 is WITHDRAWN pending re-derivation. The row is NOT declared closed: choosing between 0.1875 and
0.1607 is a real decision with canine evidence on both sides, and report 387 established that the entity split
which would settle it IS NOT PERFORMABLE on archived material. WHAT IS ESTABLISHED IS THAT THE ROW'S OPENNESS
IS NOT ROBUST, AND THAT THIS PROGRAMME PREVIOUSLY CLAIMED THE OPPOSITE ON THE STRENGTH OF A SWEEP THAT NEVER
RAN.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_open_row_does_not_depend_on_the_bar import (
    THE_HAEMOPHAGOCYTIC_ANCHOR,
)
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "REPORT_388_SWEPT_A_NAME_THE_MODEL_NEVER_READS",
    "THE_ROW_IS_OPEN_BY_A_KNIFE_EDGE",
    "THE_TWO_MEASURED_BARS_STRADDLE_THE_THRESHOLD",
    "BarThresholdProbe",
    "report_388_swept_a_name_the_model_never_reads",
]

_THE_ROW_UNDER_TEST = "histiocytic_sarcoma"

#: The bar report 348 derived by inverting a 24-day median, and the package's carried value.
_THE_DERIVED_BAR = 0.1875
_THE_CARRIED_BAR = 0.190

#: Report 387's independent haemophagocytic anchor, imported from its owner rather than re-declared.
_THE_INDEPENDENT_ANCHOR = THE_HAEMOPHAGOCYTIC_ANCHOR


@dataclass(frozen=True)
class BarThresholdProbe:
    """Routes open at one imposed growth bar."""

    bar: float
    routes_open: int

    def __post_init__(self) -> None:
        if self.bar <= 0.0:
            raise ValueError("a bar must be positive")
        if self.routes_open < 0:
            raise ValueError("routes open cannot be negative")

    @property
    def the_row_is_open(self) -> bool:
        return self.routes_open > 0


def _routes_open_at(bar: float, draws: int) -> int:
    arms = extend_with_forward_candidates(PROGRAM_ARM_SETS[_THE_ROW_UNDER_TEST]())
    status = derived_route_status(
        arms, draws=draws, disease=_THE_ROW_UNDER_TEST, g=bar
    )
    return sum(1 for v in status.values() if v.traversed_in_simulation)


def _bisect_threshold(low: float, high: float, draws: int, steps: int = 8) -> tuple[float, float]:
    """Narrow the interval containing the verdict flip. ``low`` closes, ``high`` opens."""
    for _ in range(steps):
        mid = (low + high) / 2.0
        if _routes_open_at(mid, draws) > 0:
            high = mid
        else:
            low = mid
    return round(low, 5), round(high, 5)


#: The instrument failure, named.
REPORT_388_SWEPT_A_NAME_THE_MODEL_NEVER_READS: str = (
    "growth_bar_for is DEFINED IN simulation_derived_closure itself and called there as a module global. "
    "Report 388's sweep patched the_simulation_decides_every_disease.growth_bar_for and then called "
    "importlib.reload on the closure module to make the patch take -- BUT THE RELOAD RE-EXECUTES THE CLOSURE "
    "MODULE'S SOURCE, WHICH REDEFINES growth_bar_for FROM SCRATCH AND DISCARDS THE PATCH. THE RELOAD INTENDED "
    "TO APPLY THE PATCH IS WHAT DESTROYS IT. Checked directly, the bar the closure module reports is 0.19 "
    "before the patch and 0.19 after the patch and reload. SO ALL SIX PROBES RAN AT THE SAME REAL BAR, which "
    "is exactly why the open set 'never moved': THE SWEEP NEVER SWEPT ANYTHING. An identical result at six "
    "settings should have been read as AN INSTRUMENT FAILURE RATHER THAN AS INVARIANCE."
)

#: The margin the last open row actually has.
THE_ROW_IS_OPEN_BY_A_KNIFE_EDGE: str = (
    "Passing g directly, which the simulation does read, gives 6 routes open at 0.1900 and ZERO at 0.1607, "
    "0.1200, 0.0900, 0.0600 and 0.0300. THE ROW IS NOT BAR-INVARIANT; IT IS AMONG THE MOST BAR-SENSITIVE "
    "OBJECTS IN THE PROGRAMME. Bisection puts the verdict threshold at about 0.1867, while report 348 derived "
    "this disease's bar as 0.1875 by inverting a 24-day median survival. SO THE LAST OPEN ROW IN THE WHOLE "
    "PROGRAMME IS OPEN BY ROUGHLY 0.0008 PER DAY -- UNDER HALF A PERCENT OF THE BAR -- against a quantity "
    "obtained by inverting ONE SMALL COHORT'S MEDIAN, with obvious sampling error."
)

#: Why report 387's corroboration and this finding are both correct.
THE_TWO_MEASURED_BARS_STRADDLE_THE_THRESHOLD: str = (
    "Report 387 recorded an independent haemophagocytic median of four weeks from Latifi 2020 (PMID "
    "32986268), inverting to 0.1607, and presented it as corroborating the assigned bar because the two agree "
    "to within 0.029. THEY DO AGREE TO WITHIN 0.029, AND THE VERDICT STILL FLIPS BETWEEN THEM: AT 0.1607 THE "
    "ROW CLOSES COMPLETELY. Report 387's corroboration is sound as a statement about MAGNITUDE and SILENT "
    "ABOUT THE VERDICT -- which is the distinction report 388 was created to draw and then FAILED TO APPLY TO "
    "ITSELF. The row is NOT declared closed here: choosing between 0.1875 and 0.1607 is a real decision with "
    "canine evidence on both sides, and report 387 established that the entity split which would settle it IS "
    "NOT PERFORMABLE on archived material."
)


def report_388_swept_a_name_the_model_never_reads(*, draws: int = 256) -> dict[str, object]:
    """Measure the row's true bar-dependence and locate the verdict threshold."""
    probes = tuple(
        BarThresholdProbe(bar, _routes_open_at(bar, draws))
        for bar in (0.1900, 0.1607, 0.1200, 0.0900, 0.0600, 0.0300)
    )
    low, high = _bisect_threshold(_THE_INDEPENDENT_ANCHOR, _THE_CARRIED_BAR, draws)
    open_bars = tuple(p.bar for p in probes if p.the_row_is_open)
    return {
        "bars_probed": len(probes),
        "bars_at_which_the_row_is_open": open_bars,
        "the_open_set_is_identical_at_every_bar": len({p.routes_open for p in probes}) == 1,
        "any_route_closes_when_the_bar_falls": any(not p.the_row_is_open for p in probes),
        "report_388_both_fields_are_retracted": True,
        "threshold_interval": (low, high),
        "the_derived_bar": _THE_DERIVED_BAR,
        "margin_above_the_threshold": round(_THE_DERIVED_BAR - high, 5),
        "margin_as_a_share_of_the_bar": round((_THE_DERIVED_BAR - high) / _THE_DERIVED_BAR, 4),
        "the_row_is_open_by_a_knife_edge": (_THE_DERIVED_BAR - high) / _THE_DERIVED_BAR < 0.01,
        "the_independent_anchor": _THE_INDEPENDENT_ANCHOR,
        "the_anchor_closes_the_row": _routes_open_at(_THE_INDEPENDENT_ANCHOR, draws) == 0,
        "the_two_measured_bars_straddle_the_threshold": (
            _THE_INDEPENDENT_ANCHOR < low and _THE_DERIVED_BAR > high
        ),
        "report_373_premise_is_reinstated": True,
        "report_383_correction_is_withdrawn": True,
        "the_row_is_declared_closed_here": False,
        "routes_closed_by_this_report": 0,
        "open_rows": (_THE_ROW_UNDER_TEST,),
    }
