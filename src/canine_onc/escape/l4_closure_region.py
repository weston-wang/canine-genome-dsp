"""L4's closure reduced to a bounded two-parameter region, priced from canine survival.

Report 058 sampled L4's arms over their published BRACKETS and found 87-99.99% of that set
clears the bar while the conjunction fails on a corner. This module prices the same route a
second way -- by inverting measured canine median survivals into time-averaged kill rates -- and
gets a far more pessimistic answer: about 6% of the admissible region closes L4. The two results
do not conflict; they measure different things, and the disagreement is itself the finding.
A bracket open at the bottom says only what an arm *could* reach. An inversion against a
measured median says what a canine population *did* get. Where the two differ the inversion is
better grounded, so report 059 supersedes report 058's optimistic share and the route's
characterisation moves with it.

Two canine datasets carry this module.

* **PMID 34125606** (report 053): prednisone monotherapy, 109 previously untreated dogs,
  15 institutions, median overall survival 50 d (95% CI 41-59).
* **PMID 24300788**: a randomized, placebo-controlled, double-blinded trial in 19 dogs with
  naturally occurring DLBCL. Median lymphoma-specific survival 505 d with an autologous
  HSP-peptide-complex vaccine added to chemotherapy versus 159 d with chemotherapy alone.
  This is the repository's first matched RANDOMIZED canine lymphoma pair; ``ANCHORED_SURVIVAL``
  holds none.

**The lethal-burden depth stops being unknown.** With ``T = ln(10)*L/r`` (report 034) and the bar
``g`` as the untreated net rate, the prednisone arm gives ``k_p = g - ln(10)*L/T_pred``. Requiring
only that a glucocorticoid cannot have NEGATIVE kill bounds the depth outright:
``L <= g*T_pred/ln(10) = 1.954 logs``. No untreated arm, no assumed lethal count -- the same
style of argument report 053 used to refute the arm, run in the other direction to bound the
geometry. Both derived rates are therefore functions of one bounded scalar.

**A fifth arm passes both of L4's filters, and it is an immunological one.** Cytotoxic T cells
raised by the HSPPC vaccine kill through granzyme B, which cleaves caspase-3 DIRECTLY and so
does not route through the mitochondrial pore, and the response is polyclonal against "a large
repertoire of tumor-associated antigens" rather than one surface marker -- so, unlike the
anti-CD20 arm report 051 had to exclude, losing a single antigen does not evade it. It is the
only eligible arm whose contribution needs no share parameter.

**The second axis is forced by the route itself.** The inversion yields prednisone's TOTAL kill,
and in a TP53-null cell only the p53-independent share of it survives. That share, ``phi``, is a
genuine unknown in [0, 1]: NR3C1 -> BIM is transcribed by the glucocorticoid receptor and so
needs no p53, which argues for a high value, but no canine figure fixes it. So L4's closure is a
region in ``(L, phi)``, both axes bounded, and the boundary is computed rather than asserted.

Limitations are in LIMITATIONS.md. The chief one is a units mismatch worth stating here: a
survival inversion returns a kill TIME-AVERAGED over the treatment course, which is the quantity
durability needs, while the oncolytic and radiation arms are priced from short windows and may
not be sustainable at those rates (report 035's decaying-effector problem). Carrying them into
this sum unchanged is optimistic for them, so the 6% share is an upper estimate.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY

LYMPHOMA_BAR_PER_DAY: float = 0.090
_LN10: float = math.log(10.0)

#: PMID 34125606 -- prednisone monotherapy median overall survival, 109 dogs, 15 institutions.
PREDNISONE_MST_DAYS: float = 50.0

#: PMID 24300788 -- Marconato 2014, randomized placebo-controlled double-blinded, 19 dogs with
#: naturally occurring DLBCL. Median lymphoma-specific survival, chemotherapy alone vs
#: chemotherapy plus an autologous HSP-peptide-complex vaccine.
MARCONATO_TRIAL: dict = {
    "pmid": "24300788",
    "doi": "10.1158/1078-0432.CCR-13-2283",
    "design": "randomized, placebo-controlled, double-blinded",
    "n_dogs": 19,
    "disease": "naturally occurring canine diffuse large B-cell lymphoma",
    "control_lss_days": 159.0,
    "vaccine_lss_days": 505.0,
    "control_arm": "dose-intense chemotherapy plus placebo",
    "vaccine_arm": "dose-intense chemotherapy plus autologous HSPPC-hydroxylapatite vaccine",
    "why_it_is_eligible_for_L4": (
        "cytotoxic T cells raised by this vaccine kill through granzyme B, which cleaves "
        "caspase-3 directly and therefore bypasses the mitochondrial pore, so TP53 loss does not "
        "defeat it; and the response is polyclonal against a large repertoire of tumour-associated "
        "antigens rather than one surface marker, so losing a single antigen does not evade it, "
        "which is the failure that forced report 051 to exclude complement-dependent cytotoxicity"
    ),
}


def lethal_burden_upper_bound_logs(
    *, bar_per_day: float = LYMPHOMA_BAR_PER_DAY, mst_days: float = PREDNISONE_MST_DAYS
) -> float:
    """Logs from presenting to lethal burden, bounded above by the prednisone arm alone.

    ``k_p = g - ln(10)*L/T`` and a glucocorticoid cannot kill at a negative rate, so
    ``L <= g*T/ln(10)``. Needs no untreated arm and no assumed lethal cell count -- it is report
    053's argument run in the other direction, to bound the geometry instead of refuting the arm.
    """
    if bar_per_day <= 0.0 or mst_days <= 0.0:
        raise ValueError("the bar and the median survival must both be positive")
    return bar_per_day * mst_days / _LN10


def prednisolone_time_averaged_kill(
    logs_to_lethal: float,
    *,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
    mst_days: float = PREDNISONE_MST_DAYS,
) -> float:
    """Total prednisone kill at a given lethal-burden depth, time-averaged over the course.

    This is the arm's kill against an unselected tumour. Against L4's escape only the
    p53-independent share of it survives, which is what ``phi`` carries.
    """
    if logs_to_lethal < 0.0:
        raise ValueError("a burden depth may not be negative")
    return bar_per_day - _LN10 * logs_to_lethal / mst_days


def vaccine_added_kill(logs_to_lethal: float) -> float:
    """Kill the vaccine ADDS over chemotherapy alone, from the randomized pair.

    ``r = ln(10)*L/T`` for each arm, so the added rate is ``ln(10)*L*(1/T_ctrl - 1/T_vax)``. The
    randomized, placebo-controlled design is what makes the difference attributable to the arm.
    """
    if logs_to_lethal < 0.0:
        raise ValueError("a burden depth may not be negative")
    t_c = MARCONATO_TRIAL["control_lss_days"]
    t_v = MARCONATO_TRIAL["vaccine_lss_days"]
    return _LN10 * logs_to_lethal * (1.0 / t_c - 1.0 / t_v)


def combined_floor(
    logs_to_lethal: float,
    p53_independent_share: float,
    *,
    oncolytic_per_day: float = ONCOLYTIC_MEASURED_KILL_PER_DAY,
) -> float:
    """Joint kill with every arm that still lacks a lower bound set to zero.

    Three bottlenecks contribute: the mitochondrial pore (the glucocorticoid's surviving share),
    osmotic lysis (the oncolytic point) and granzyme-B-direct caspase cleavage (the vaccine).
    The BH3-mimetic shares the pore and the catastrophe arm has no floor, so both sit at zero.
    """
    if not 0.0 <= p53_independent_share <= 1.0:
        raise ValueError("the p53-independent share must lie in [0, 1]")
    momp = p53_independent_share * max(prednisolone_time_averaged_kill(logs_to_lethal), 0.0)
    return momp + oncolytic_per_day + vaccine_added_kill(logs_to_lethal)


def required_p53_independent_share(
    logs_to_lethal: float, *, bar_per_day: float = LYMPHOMA_BAR_PER_DAY
) -> float:
    """``phi*``: the share of glucocorticoid kill that must survive TP53 loss, at this depth.

    Returns ``inf`` where no share suffices, i.e. where the arm's total kill has itself fallen
    to zero. A value above 1.0 is returned as computed rather than clamped: it is the honest
    statement that the depth is infeasible.
    """
    k_p = prednisolone_time_averaged_kill(logs_to_lethal)
    deficit = bar_per_day - ONCOLYTIC_MEASURED_KILL_PER_DAY - vaccine_added_kill(logs_to_lethal)
    if k_p <= 0.0:
        return math.inf
    return deficit / k_p


def crossover_depth_logs(*, bar_per_day: float = LYMPHOMA_BAR_PER_DAY) -> float:
    """Depth at which ``phi* = 1``: beyond it, L4 cannot close even if NO kill needs p53.

    Solved in closed form from ``k_p(L) + oncolytic + k_v(L) = bar``.
    """
    t_c = MARCONATO_TRIAL["control_lss_days"]
    t_v = MARCONATO_TRIAL["vaccine_lss_days"]
    slope = _LN10 / PREDNISONE_MST_DAYS - _LN10 * (1.0 / t_c - 1.0 / t_v)
    return (bar_per_day + ONCOLYTIC_MEASURED_KILL_PER_DAY - bar_per_day) / slope


@dataclass(frozen=True)
class RegionSample:
    """Monte Carlo over the bounded ``(L, phi)`` box, corners included."""

    n: int
    closing_fraction: float
    crossover_logs: float
    depth_ceiling_logs: float

    @property
    def unanimous(self) -> bool:
        return self.closing_fraction == 1.0


def sample_closure_region(*, n: int = 200000, seed: int = 0) -> RegionSample:
    """Share of the admissible ``(L, phi)`` box on which the conjunction closes L4.

    Corners are included for the reason report 058 recorded: unanimity over a finite sample is
    not emptiness of the failing region.
    """
    if n <= 0:
        raise ValueError("n must be positive")
    ceiling = lethal_burden_upper_bound_logs()
    rng = random.Random(seed)
    pts = [(0.0, 0.0), (0.0, 1.0), (ceiling, 0.0), (ceiling, 1.0)]
    pts.extend((rng.uniform(0.0, ceiling), rng.random()) for _ in range(n))
    closed = sum(1 for L, phi in pts if combined_floor(L, phi) >= LYMPHOMA_BAR_PER_DAY)
    return RegionSample(
        n=len(pts),
        closing_fraction=closed / len(pts),
        crossover_logs=crossover_depth_logs(),
        depth_ceiling_logs=ceiling,
    )


def a_large_survival_ratio_is_a_small_rate() -> dict:
    """Why tripling survival buys so little: the inversion is logarithmic, not linear.

    Recorded because it is the single most counter-intuitive number in this module, and because
    it governs how any future survival-based arm should be priced.
    """
    ceiling = lethal_burden_upper_bound_logs()
    t_c = MARCONATO_TRIAL["control_lss_days"]
    t_v = MARCONATO_TRIAL["vaccine_lss_days"]
    return {
        "survival_ratio": t_v / t_c,
        "added_kill_at_the_depth_ceiling_per_day": vaccine_added_kill(ceiling),
        "as_a_share_of_the_bar": vaccine_added_kill(ceiling) / LYMPHOMA_BAR_PER_DAY,
        "the_point": (
            f"The vaccine arm extends median lymphoma-specific survival {t_v / t_c:.2f}-fold in a "
            f"randomized, placebo-controlled design, and that converts to at most "
            f"{vaccine_added_kill(ceiling):.4f}/day -- "
            f"{vaccine_added_kill(ceiling) / LYMPHOMA_BAR_PER_DAY:.0%} of the bar -- because "
            f"survival inverts as 1/r, so a threefold extension is a threefold reduction in an "
            f"already-small residual rate, not a threefold increase in kill. Any arm priced from "
            f"a survival ratio inherits this compression."
        ),
    }


def l4_closure_region() -> dict:
    """The whole position: a bounded region, its boundary, and why the route is still OPEN."""
    sample = sample_closure_region()
    ceiling = sample.depth_ceiling_logs
    crossover = sample.crossover_logs
    return {
        "depth_ceiling_logs": ceiling,
        "crossover_depth_logs": crossover,
        "crossover_as_burden_ratio": 10.0**crossover,
        "required_share_at_zero_depth": required_p53_independent_share(0.0),
        "closing_fraction_of_the_region": sample.closing_fraction,
        "unanimous": sample.unanimous,
        "verdict": "OPEN",
        "the_region": (
            f"L4 closes if and only if the lethal-burden depth is at most {crossover:.4f} logs -- "
            f"a {10.0**crossover:.2f}-fold rise in burden from presentation to death -- AND the "
            f"p53-independent share of glucocorticoid kill is at least "
            f"{required_p53_independent_share(0.0):.3f}, rising to 1.000 as the depth approaches "
            f"that crossover. Beyond it no share suffices, because the glucocorticoid arm's own "
            f"total kill has fallen too far. The depth itself is bounded above at "
            f"{ceiling:.4f} logs by the prednisone arm, so both axes are finite and the region is "
            f"{sample.closing_fraction:.1%} of the admissible box."
        ),
        "why_it_supersedes_report_058": (
            "Report 058 priced these arms over brackets open at the bottom and found 87-99.99% of "
            "that set closing. This module prices them by inverting measured canine medians and "
            "finds about 6%. A bracket says what an arm COULD reach; an inversion says what a "
            "canine population DID get, so where they differ the inversion governs. Report 058's "
            "structural finding -- that a conjunction is decided by its worst corner, so ceilings "
            "are the wrong statistic -- survives intact and is what this module acts on."
        ),
        "what_would_close_it": (
            "A canine lethal-burden depth at or below 0.71 logs, which is a measurable geometric "
            "quantity rather than a new agent, together with any evidence that the NR3C1 -> BIM "
            "axis carries at least ~72% of glucocorticoid killing independently of p53. Both are "
            "properties of mechanisms the program already carries."
        ),
    }
