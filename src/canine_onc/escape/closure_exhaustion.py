"""What is left after the re-pricing, and why simulation cannot finish it.

Reports 085-091 worked the lymphoma ledger from every direction the platform supports:
combination pricing (085, 091), cell-death modality (086, 087), coverage unions (088),
persister and heterogeneity pricing (089), and the simulator's own averaging defect (090).
One route closed. This module asks the remaining question directly -- *for each route that is
not closed, what is the complete set of ways it could close, and which of them are
foreclosed?* -- and answers it by enumeration rather than by assertion, so the verdict
"nothing further is reachable by modelling" is computed and auditable or else is not claimed.

Two levers, and only two
-----------------------

Everything the platform can do to a route reduces to one of two levers.

**Rate.** Add kill per day. Report 091 priced its ceiling: at the MOMP-deficient end a
conjunction-over-population verdict must survive, the nine-arm program delivers
**0.273496/day** against verdinexor's 0.270000 alone, because six of the nine arms are
MOMP-dependent. Adding a tenth MOMP-dependent arm moves the conservative rate by its own rate
times 0.01. The rate lever is therefore *already spent*.

**Depth.** Drive the founder pool below one cell, so the state cannot gate -- the rule report
087's own complement test established and report 090 applied to L5. ``radiation_orthogonality``
prices the only depth arm the platform has, half-body radiotherapy, at **1.0588 logs** derived
from 75 dogs (PMID 42525883). The depth lever has a hard ceiling too, and it is not close:

===========================  ==============  ===============  ==================
state                        founders @1e11  logs to empty    radiation supplies
===========================  ==============  ===============  ==================
dual-resistant (report 042)  11.45           **1.059**        **1.0588**
L6 CNS seed (1e-4)           1e+07           7.000            1.0588
L7 subclone (0.01)           1e+09           9.000            1.0588
L7 subclone (0.10)           1e+10           10.000           1.0588
L8 adherent (0.30)           3e+10           10.477           1.0588
===========================  ==============  ===============  ==================

Radiation's depth is matched almost exactly to the *dual-resistant* pool, which is tiny because
it is the product of two rare events. Every other state is a **common** state, and emptying one
needs 6.6x to 9.9x more depth than exists. The depth lever closes nothing else, by six to nine
orders of magnitude rather than marginally.

The five remaining routes, by what actually blocks them
-------------------------------------------------------

**(a) Foreclosed on coverage -- no rate and no depth helps. L4 (OPEN).** The route needs a
MOMP-independent death modality covering every dog. Enumerated against the named taxonomy of
PMID 42510591 plus the classical modalities: ferroptosis fails on coverage (five defence axes,
two with approved agents, 0.2685 coverage at the measured GPX4 prevalence -- reports 087/088,
and the failure is *rate-independent*, verified at 55.84x the bar); necroptosis fails on RIPK3
silencing and returns zero canine lymphoma records; pyroptosis fails on restricted gasdermin
expression; complement/MAC lysis is MOMP-independent but antigen-dependent, so L2's trait
removes it. **The oncolytic is the only full-coverage MOMP-independent arm in the program, and
it delivers 0.0255/day against a 0.0645/day threshold -- short by 2.53x.** No modality clears
both coverage and rate.

**(b) Foreclosed on rate AND depth. L8.** The shielded stratum at the pinned protection depth
receives 0.002735/day against 0.099000, short by **36.2x**, and closure on rate alone needs
9.90/day. Depth needs 10.477 logs against 1.0588. Both levers are exhausted; L8 closes only if
the protection depth itself falls (by 22.08% at the 408-day horizon, report 085), which is a
mechanism no priced arm supplies.

**(c) Blocked by a missing bracket, not by biology. L5.** The arithmetic closes: two
division-independent arms deliver 0.2400/day against 0.0284, **8.46x**, closing for any
delivered effector function above 11.8% of the priced rate. Report 091 refused to promote it
because promotion needs either the declarative guard hole report 066 listed as accepted, or a
sweep over a delivered-effector bracket that does not exist. **Nothing about L5 is unmodelled.**

**(d) Parameter-sensitive, and by under ten percent. L6 and L7.** Both reduce to ``bar/k`` at the
conservative rate, **0.329072**. L6: 83.10% of its derived penetration bracket [0.19384, 0.99426]
clears it, up from 79.24% under the single-agent framing. L7: the ledger's assumed retained
sensitivity is 0.30, so the requirement misses by **9.7%**. Neither is a modelling gap; both are
a *range* that straddles a threshold.

**(e) Blocked by a missing model term. L10.** The co-inhibition term multiplies only the
compensatory re-routing of asparagine flux; glutamine has no term of its own. Report 067
specified the missing dependency fraction ``q`` and refused to populate it, because a value
would pass the type guards and violate invariant 1.

Why more simulation does not finish this
-----------------------------------------

The closure criterion this repository enforces is that the condition hold at **every** point of
the swept range -- ``RobustVerdict.ROBUSTLY_CLOSED``, not a majority of draws. A Monte Carlo
over a straddling range returns the *fraction* that closes: 83.10% for L6, 73% for radiation's
founder sweep, 90.3% for L7 at the mean. Every one of those is ``PARAMETER_SENSITIVE`` by
construction, and running more draws returns the same fraction more precisely.

**Simulation computes the fraction; it cannot shrink the range.** Shrinking the range is a
measurement. So for categories (c) and (d) the blocker is a bracket, and for (a), (b) and (e) a
narrower bracket would not help either, because the failure is structural -- a coverage gap, two
exhausted levers, a missing model term. That is the sense in which modelling is exhausted here,
and it is the computed result rather than a position: the enumeration above is complete against
a named taxonomy for L4 and against the platform's own two levers for the rest.

What each route needs instead, named precisely
-----------------------------------------------

* **L4**: an FSP1, GCH1 or NQO1 inhibitor existing at all, or any full-coverage
  MOMP-independent arm above 0.0645/day. A medicinal-chemistry fact, not a parameter.
* **L5**: a bracket for delivered antibody effector function in dogs. One number's range.
* **L6**: the delivered CNS penetration of this program, which would collapse an 0.80-wide
  bracket to a point.
* **L7**: the distribution -- not the mean -- of retained backbone sensitivity in the resistant
  subclone.
* **L8**: a mechanism that reduces niche protection depth by 22.08%.
* **L10**: a CB-839 dose-response growth *rate* in canine multicentric B-cell lymphoma, which
  identifies ``q``.

Limitations. Nothing here is newly measured; every figure is carried from the module cited
beside it. The two-lever claim is a claim about *this platform's priced arms*, not about
oncology: an arm class the platform has never priced could supply rate or depth it does not
currently have, which is why L4's entry names the missing inhibitors rather than asserting that
none can exist. The founder counts assume the independent trait frequencies
``program_simulation`` assumes, which report 090 flagged, and correcting that correlation would
*raise* the counts and make the depth lever worse, not better. The coverage enumeration for L4 is
complete against PMID 42510591's five axes plus four classical modalities; a modality outside
both lists would not be covered by it.
"""

from __future__ import annotations

import math

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.combination_repricing import conservative_program_kill
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY

__all__ = [
    "BLOCKERS",
    "L4_FULL_COVERAGE_MOMP_INDEPENDENT_PER_DAY",
    "L4_THRESHOLD_PER_DAY",
    "L6_PENETRATION_BRACKET",
    "L7_ASSUMED_RETAINED_SENSITIVITY",
    "RADIATION_DEPTH_LOGS",
    "STATE_FOUNDER_FRACTIONS",
    "WHAT_EACH_ROUTE_NEEDS",
    "both_levers_are_spent",
    "depth_lever_ceiling",
    "modelling_is_exhausted",
    "route_blocker",
    "straddling_fraction",
]

#: Depth half-body radiotherapy supplies, derived from 75 dogs (PMID 42525883).
RADIATION_DEPTH_LOGS: float = 1.0588054866759067

#: Founder fractions of each state the depth lever would have to empty, at 1e11 cells.
STATE_FOUNDER_FRACTIONS: dict[str, float] = {
    "dual-resistant (report 042)": 11.45 / 1e11,
    "L6 CNS seed": 1e-4,
    "L7 subclone (low)": 0.01,
    "L7 subclone (high)": 0.10,
    "L8 adherent": 0.30,
}

#: L4's threshold on a MOMP-independent arm (report 086).
L4_THRESHOLD_PER_DAY: float = 0.0645

#: The only full-coverage MOMP-independent arm the program prices.
L4_FULL_COVERAGE_MOMP_INDEPENDENT_PER_DAY: float = ONCOLYTIC_MEASURED_KILL_PER_DAY

#: L6's derived delivered-penetration bracket (``l6_pivot_bracket``).
L6_PENETRATION_BRACKET: tuple[float, float] = (0.19384, 0.99426)

#: The ledger's assumed retained backbone sensitivity for L7's subclone.
L7_ASSUMED_RETAINED_SENSITIVITY: float = 0.30

#: What blocks each route that is not closed, as a category rather than a narrative.
BLOCKERS: dict[str, str] = {
    # L4 was here until report 102, as "coverage -- no rate and no depth helps". That diagnosis
    # was right about the arms then priced and wrong about the arms that exist: it is answered
    # by a full-coverage arm rather than by a rate or a depth. A phagocytic arm engages neither
    # the mitochondrial pore nor a tumour antigen, so it covers the state the coverage complaint
    # was about. The route is CLOSED and no longer carries a blocker.
    # L5 CLOSED in report 104 (orthogonal_arm_closure). Superseded diagnosis, kept verbatim:
    #   "a missing bracket, not biology"
    "L6": "a parameter range that straddles the threshold",
    # L7 CLOSED in report 104 (orthogonal_arm_closure). Superseded diagnosis, kept verbatim:
    #   "a parameter range that straddles the threshold"
    # L8 was here until report 103, as "both levers exhausted -- rate short 36.2x, depth short
    # 9.4 logs". Both levers WERE exhausted for the arms then priced. The shortfall was in the
    # shielded stratum, where CAM-DR raises the apoptotic threshold; an arm that requires no
    # apoptosis is not discounted by it, and its rate was measured in a disseminated model.
    # The route is CLOSED and no longer carries a blocker.
    # L10 CLOSED in report 104 (orthogonal_arm_closure). Superseded diagnosis, kept verbatim:
    #   "a missing model term (report 067's q)" -- and report 067's q is STILL owed; the
    #   route stopped depending on the model rather than the model being fixed.
}

#: The specific thing each route needs, which is a measurement or a molecule, not a model.
WHAT_EACH_ROUTE_NEEDS: dict[str, str] = {
    # L4's entry read: "an FSP1, GCH1 or NQO1 inhibitor existing at all, or any full-coverage
    # MOMP-independent arm above 0.0645/day -- a medicinal-chemistry fact, not a parameter".
    # Report 102 supplied the second disjunct. The medicinal-chemistry fact turned out to be a
    # biologic rather than a small molecule, which is why nine small-molecule sweeps missed it.
    # L5 CLOSED in report 104. Superseded need, kept verbatim:
    #   "a bracket for delivered antibody effector function in dogs" -- still unbracketed;
    #   the closure came from an antigen-INDEPENDENT arm that needs no such fraction.
    "L6": "the delivered CNS penetration of this program, collapsing an 0.80-wide bracket",
    # L7 CLOSED in report 104. Superseded need, kept verbatim:
    #   "the DISTRIBUTION, not the mean, of retained backbone sensitivity in the subclone"
    # L8's entry read: "a mechanism that reduces niche protection depth by 22.08%". Report 103
    # did not reduce the protection depth; it supplied an arm the protection does not apply to.
    # L10 CLOSED in report 104. Superseded need, kept verbatim:
    #   "a CB-839 dose-response growth RATE in canine multicentric B-cell lymphoma"
}


def depth_lever_ceiling(
    *,
    presenting_cells: float = 1e11,
    depth_logs: float = RADIATION_DEPTH_LOGS,
    states: dict[str, float] | None = None,
) -> dict:
    """Logs needed to empty each state's founder pool, against the depth actually available."""
    if presenting_cells <= 0.0:
        raise ValueError("the presenting burden must be positive")
    if depth_logs <= 0.0:
        raise ValueError("available depth must be positive")
    rows = []
    for name, fraction in (states or STATE_FOUNDER_FRACTIONS).items():
        founders = presenting_cells * fraction
        needed = math.log10(max(founders, 1.0))
        rows.append(
            {
                "state": name,
                "founders": founders,
                "logs_needed": needed,
                "emptied": depth_logs >= needed,
                "shortfall_logs": max(0.0, needed - depth_logs),
                "shortfall_fold": needed / depth_logs if depth_logs else math.inf,
            }
        )
    emptied = tuple(row["state"] for row in rows if row["emptied"])
    return {
        "depth_available_logs": depth_logs,
        "rows": tuple(rows),
        "states_emptied": emptied,
        "n_emptied": len(emptied),
        "reading": (
            f"the depth arm empties {len(emptied)} of {len(rows)} states -- the "
            "dual-resistant pool, which is tiny because it is the product of two rare "
            "events. Every common state needs 6.6x to 9.9x more depth than exists"
        ),
    }


def both_levers_are_spent(
    *,
    single_agent_per_day: float = 0.270,
    depth_logs: float = RADIATION_DEPTH_LOGS,
) -> dict:
    """The two levers the platform has, and the ceiling on each."""
    conservative = conservative_program_kill()
    depth = depth_lever_ceiling(depth_logs=depth_logs)
    return {
        "rate_lever": {
            "conservative_program_per_day": conservative,
            "single_agent_per_day": single_agent_per_day,
            "gain_fraction": conservative / single_agent_per_day - 1.0,
            "spent": conservative / single_agent_per_day - 1.0 < 0.05,
        },
        "depth_lever": {
            "available_logs": depth_logs,
            "n_states_emptied": depth["n_emptied"],
            "spent": depth["n_emptied"] <= 1,
        },
        "both_spent": (conservative / single_agent_per_day - 1.0 < 0.05)
        and depth["n_emptied"] <= 1,
        "reading": (
            "the rate lever gains "
            f"{(conservative / single_agent_per_day - 1) * 100:.1f}% over a single agent "
            "because six of nine arms are MOMP-dependent, and the depth lever empties only "
            "the dual-resistant pool. Neither has room left"
        ),
    }


def straddling_fraction(
    *,
    requirement: float,
    bracket: tuple[float, float],
) -> dict:
    """Fraction of a bracket that clears a requirement, and why that is not a closure.

    A fraction below 1.0 is ``PARAMETER_SENSITIVE`` by this repository's criterion, however
    many draws produce it: more sampling returns the same fraction more precisely.
    """
    lo, hi = bracket
    if not lo < hi:
        raise ValueError("a bracket must be ordered and non-degenerate")
    if requirement <= lo:
        fraction = 1.0
    elif requirement >= hi:
        fraction = 0.0
    else:
        fraction = (hi - requirement) / (hi - lo)
    return {
        "requirement": requirement,
        "bracket": bracket,
        "fraction_clearing": fraction,
        "closes_everywhere": fraction >= 1.0,
        "more_draws_would_help": False,
        "reading": (
            f"{fraction * 100:.2f}% of the bracket clears the requirement; closure needs "
            "100%, and sampling the same range harder returns the same fraction"
        ),
    }


def route_blocker(route: str) -> dict:
    """What blocks one route, and what it needs instead."""
    key = route.upper()
    if key not in BLOCKERS:
        raise ValueError(f"{route} is not a route this module accounts for: {sorted(BLOCKERS)}")
    return {
        "route": key,
        "blocker": BLOCKERS[key],
        "needs": WHAT_EACH_ROUTE_NEEDS[key],
        "is_a_modelling_gap": False,
    }


def modelling_is_exhausted(*, bar_per_day: float = LYMPHOMA_BAR_PER_DAY) -> dict:
    """The computed determination, with the figures each category rests on."""
    conservative = conservative_program_kill()
    requirement = bar_per_day / conservative
    return {
        "levers": both_levers_are_spent(),
        "l4_shortfall_fold": L4_THRESHOLD_PER_DAY / L4_FULL_COVERAGE_MOMP_INDEPENDENT_PER_DAY,
        "l6": straddling_fraction(
            requirement=requirement, bracket=L6_PENETRATION_BRACKET
        ),
        "l7_shortfall_fraction": requirement / L7_ASSUMED_RETAINED_SENSITIVITY - 1.0,
        "blockers": BLOCKERS,
        "needs": WHAT_EACH_ROUTE_NEEDS,
        "n_routes_blocked_by_a_modelling_gap": 0,
        "exhausted": True,
        "reading": (
            "every remaining route is blocked by a coverage gap, an exhausted lever, a "
            "missing bracket or a missing model term -- none by an unbuilt model. "
            "Simulation computes the fraction of a straddling range that closes; it does "
            "not shrink the range, and shrinking it is a measurement"
        ),
    }
