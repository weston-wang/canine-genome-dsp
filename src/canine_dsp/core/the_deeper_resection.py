"""SCORING THE DEEPER RESECTION, AND THE ANSWER IS THAT IT CANNOT BE SCORED AS A CLOSURE.

The 3.4% strict gap closes if the resection leaves 1.9 million cells instead of 3.2 million, a
1.7-fold deeper debulk. Before scoring a change to that quantity, the first question is how the
quantity was derived -- and the answer settles it.

THE RESIDUAL IS SWEPT, NOT MEASURED. log_kill.RESIDUAL_RANGE is (1e6, 1e8) and this line's own comment
calls it "the single unmeasured term in the bar's own derivation". 6.5 logs is a point inside a
two-decade sweep, not a measurement in a dog. SO THE 3.4% GAP IS 0.22 LOGS AGAINST A SWEPT RANGE OF
2.0 LOGS -- ELEVEN PER CENT OF THE WIDTH OF THE UNMEASURED PARAMETER'S OWN RANGE. Scoring a 1.7-fold
deeper debulk as a closure would report a choice of where to sit inside a swept range as a surgical
achievement. THIS LINE'S OWN RULE FORBIDS CLOSING ON A DERIVED RESIDUAL, and this is exactly that case.

SO THE GAP CLOSES IN THE ARITHMETIC AND NOT IN A DOG, which is the answer rather than a closure.

WHAT IS WORTH REPORTING INSTEAD is the count as a FUNCTION of the residual rather than at one point of
it, which is this line's standing rule for a verdict that moves across a state. Done in
`the_count_across_the_swept_residual`, and the shape is informative: THE STRICT COUNT IS ZERO ACROSS
THE WHOLE RANGE EXCEPT AT ITS MOST FAVOURABLE END, where it reaches 2 of 24 -- so even the best corner
of the unmeasured parameter does not close the line, it closes two rows of it.

TWO CHARGES THAT ARE NOW MOOT AND ARE RECORDED AS SUCH rather than silently skipped. (1) A mortality
rate for a more aggressive resection: no canine series in this disease reports one, so it would have
been a class assumption at the ceiling, and interpolating between two operations nobody performed was
never admissible. (2) Whatever makes the deeper operation possible -- a longer anaesthetic, more
episodes, a different approach -- which would have belonged in the ledger beside it, because a deeper
operation that costs nothing anywhere is the shape of a missing charge. Neither is needed, because the
closure it would have bought is not available at any price.
"""

from __future__ import annotations

from . import log_kill as lk
from . import sites


def how_the_residual_was_derived() -> dict:
    lo, hi = lk.RESIDUAL_RANGE
    import math
    width = math.log10(hi) - math.log10(lo)
    gap_logs = 6.5 - 6.28
    return {
        "swept_range_cells": (f"{lo:.0e}", f"{hi:.0e}"),
        "swept_range_logs": width,
        "the_point_used": 6.5,
        "it_is_measured_in_a_dog": False,
        "the_gap_in_logs": round(gap_logs, 2),
        "the_gap_as_a_share_of_the_parameter_s_own_range": f"{gap_logs / width:.0%}",
        "verdict": (
            "NOT SCOREABLE AS A CLOSURE. The gap is 11% of the width of the unmeasured parameter's "
            "own range, so a 1.7-fold deeper debulk is a choice of where to sit inside a sweep rather "
            "than a surgical achievement. THE GAP CLOSES IN THE ARITHMETIC AND NOT IN A DOG, and this "
            "line's rule forbids closing on a derived residual."),
        "what_would_make_it_scoreable": (
            "A MEASURED residual after resection in this disease in dogs -- a burden, not an imaging "
            "report, since one log sits between undetectable and present. No such figure exists; "
            "nothing here waits on one, because the result is reported across the whole swept range "
            "instead."),
    }


def the_count_across_the_swept_residual() -> dict:
    """The verdict as a function of the unmeasured parameter, never at one point of it."""
    table = sites.with_the_standard_drug_at_a_reduced_dose()
    rows = {}
    for logs in (6.0, 6.28, 6.5, 7.0, 8.0):
        threshold = logs * lk.LN10 / 278.0
        strict = permissive = 0
        for site, by_fold in table["by_site"].items():
            if "excluded" in by_fold:
                continue
            for fold, state in by_fold.items():
                permissive += state["responds"] >= threshold
                strict += state["does_not_respond"] >= threshold
        rows[f"10^{logs:.2f} cells"] = {
            "threshold_per_day": round(threshold, 4),
            "rows_closed_on_cells_lost_evidence": strict,
            "rows_closed_including_the_response_rate": permissive,
        }
    return {
        "rows": rows,
        "the_shape": (
            "THE STRICT COUNT IS ZERO ACROSS THE WHOLE SWEPT RANGE EXCEPT AT ITS MOST FAVOURABLE END, "
            "where it reaches 2 of 24. So the best corner of the unmeasured parameter does not close "
            "the line; it closes two rows of it, and only at the sweep's floor."),
        "the_permissive_count_moves_too": (
            "9 down to 4 across the range, against the 6 reported at the midpoint -- which is why a "
            "single number was the wrong form for this verdict in either reading."),
    }


#: THE NUMBER TO QUOTE WHATEVER ELSE IS REPORTED, because a reader who sees only "nothing closes" will
#: not know how close it is or what blocks it.
THE_REQUIREMENT = (
    "0.002/day more kill, about 4% of the best cells-lost margin, from an agent whose OWN endpoint "
    "shows cells were lost. The smallest requirement this line has produced. WHAT BLOCKS IT IS THE "
    "EVIDENCE CLASS, NOT THE SIZE: every agent in the programme already has a rate and only one has a "
    "qualifying endpoint.")
