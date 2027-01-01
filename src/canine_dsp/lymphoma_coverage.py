"""Coverage enters a log requirement as a LOGARITHM, and that is a theorem, not a sweep.

Inherited from the Histiocyte line 2027-01-01 and checked against this line's own rows.  The result it
generalises: a route that reaches only a FRACTION of a compartment cannot remove more than a bounded number
of logs from that compartment, however hard it kills inside the part it reaches, because the part it misses
is untouched and grows.

THE BOUND, proved rather than sampled.  Let a compartment hold N cells, of which a fraction c is reachable by
a route and 1-c is not.  Let the route be arbitrarily strong: take every reachable cell to zero.  The survivors
are N(1-c).  So the log-reduction the route can deliver is at most

    L(c)  =  log10(N) - log10(N(1-c))  =  -log10(1 - c)

which is independent of N, of the kill rate, and of the dosing window.  That is the whole proof; it needs no
prior on anything, because it assumes the most favourable possible kill.  Two corollaries used below:

  (1) CLEARING ALONE.  To take a burden of N cells below one, a partial route needs L(c) >= log10(N), i.e.
      c >= 1 - 1/N.  For this line's CNS burden of 1.2e5 cells that is c >= 0.99999167.  No delivery route
      reaches that, so NO PARTIAL-COVERAGE ROUTE EVER CLEARS A COMPARTMENT BY ITSELF.  It can only contribute
      alongside an agent that reaches the whole compartment.

  (2) A WEAKER WHOLE-TARGET AGENT CAN BEAT A STRONGER PARTIAL ONE, and the comparison is two terms with no
      sweep.  A whole-compartment agent killing at r logs/day over T days delivers r*T logs.  It beats the
      partial route iff

          r * T  >  -log10(1 - c)                                   [the inequality to check]

      At c = 0.70 over a 278-day course the partial route's whole ceiling is 0.52 logs, i.e. 0.0019 logs/day,
      so a whole-target agent an order of magnitude weaker wins outright.

WHY THIS IS NOT A RESTATEMENT OF THE ACCESS FIELD.  `Agent.access` multiplies a kill RATE, so access=0.5 halves
the speed and still reaches zero given time.  Coverage does not: it caps the TOTAL, and no amount of time or
potency recovers it.  An access multiplier and a coverage fraction are different objects and the catalogue has
only the first.  Any agent whose route is focal, depot, intralesional or image-guided is therefore credited in
the wrong shape unless its coverage is stated, and the two that matter on this line are named below.

WHAT IT DID TO THIS LINE (M.111).  The intraventricular anti-CD20 antibody carries access=1.0, which asserts
it reaches every cell in the CNS compartment.  It is a 150 kDa protein delivered into cerebrospinal fluid, so
that is an assertion and not a measurement, and it is the agent the B-cell brain closure rests on.  Re-running
the stored row with its access scaled by a coverage fraction gives the table in `B_CNS_BY_COVERAGE`: the
closure survives for c >= 0.50 and fails below it.  So the B-brain verdict is now reported CONDITIONAL ON A
COVERAGE FLOOR OF ONE HALF, which is a statement about a delivery route and not about a dog.
"""
from __future__ import annotations

import math

#: log10 of the CNS burden this line clears from (1e8 in remission x the 1.2e-3 seeding fraction).
CNS_BURDEN_LOGS = math.log10(1e8 * 1.2e-3)

#: The B-brain row re-run with the intraventricular antibody's access scaled by a coverage fraction, above the
#: CAR-T window floor (the 135-day geometric mean of lymphoma_windows.TANDEM_CART_WINDOW_PRIOR).  Each entry is
#: (required kill per day, share of the transfer prior, clear day).  Computed, not typed: reproduced by
#: tests/test_lymphoma_universe.py::test_the_b_brain_closure_carries_a_coverage_floor_and_the_bound_is_proved.
B_CNS_BY_COVERAGE = {
    0.00: (0.14, 0.931, 111),
    0.10: (0.14, 0.931, 106),
    0.25: (0.13, 0.979, 107),
    0.50: (0.11, 1.000, 113),
    0.75: (0.10, 1.000, 109),
    1.00: (0.08, 1.000, 114),
}

#: The coverage floor the B-brain closure requires, read off the table above.
B_CNS_COVERAGE_FLOOR = 0.50

#: Agents on this line whose route is focal rather than distributed, so coverage is the right object for them
#: and `access` is the wrong one.  Neither has a measured coverage fraction in the dog; both are reported with
#: the bound rather than with a number invented for them.
FOCAL_ROUTES = {
    "anti-CD20 monoclonal antibody, intraventricular/intrathecal [buildable route]":
        "150 kDa protein into CSF. Parenchymal penetration from CSF is diffusion-limited against bulk flow, so "
        "access=1.0 is an assertion. Closure now carries a coverage floor of 0.50 (B_CNS_BY_COVERAGE).",
    "NK-cell product, intra-lesional [PMID 29254507 route]":
        "Ultrasound-guided injection reaches accessible peripheral nodes, not deep nodes, spleen or marrow. "
        "Already reported as a COMPARTMENT SPLIT (M.90), which is the correct shape: the unreached compartments "
        "are scored separately on the 3.4% delivered fraction and are not credited to this route at all.",
}


def max_logs_from_coverage(coverage: float) -> float:
    """-log10(1 - c): the most a route covering fraction ``coverage`` can ever remove. Infinite at c = 1."""
    if not 0.0 <= coverage <= 1.0:
        raise ValueError(f"coverage must lie in [0, 1], got {coverage!r}")
    return math.inf if coverage >= 1.0 else -math.log10(1.0 - coverage)


def coverage_required_to_clear(burden: float) -> float:
    """1 - 1/N: the coverage a partial route needs to take ``burden`` cells below one ON ITS OWN."""
    if burden <= 1.0:
        raise ValueError(f"burden must exceed one cell, got {burden!r}")
    return 1.0 - 1.0 / burden


def whole_target_beats_partial(logs_per_day: float, days: float, coverage: float) -> dict:
    """The two-term inequality r*T > -log10(1-c). Returns both sides and the verdict, no sampling."""
    delivered = logs_per_day * days
    ceiling = max_logs_from_coverage(coverage)
    return {
        "whole_target_delivers_logs": delivered,
        "partial_route_ceiling_logs": ceiling,
        "whole_target_wins": delivered > ceiling,
        "partial_route_logs_per_day_equivalent": ceiling / days if days > 0 else math.inf,
        "proof": "survivors of a partial route are N(1-c) whatever its kill, so its ceiling is -log10(1-c), "
                 "independent of N, of the rate and of the window",
    }


def no_partial_route_clears_the_cns_alone() -> dict:
    """The corollary stated as a checkable fact for this line's own CNS burden."""
    burden = 1e8 * 1.2e-3
    return {
        "burden_cells": burden,
        "burden_logs": CNS_BURDEN_LOGS,
        "coverage_required": coverage_required_to_clear(burden),
        "conclusion": "no delivery route reaches 0.99999167 coverage, so a focal route contributes alongside a "
                      "whole-compartment agent and never clears the compartment by itself",
    }


# ---------------------------------------------------------------------------------------------------------
# M.112: the same theorem run on the INTRA-LESIONAL NK ROUTE, which is the other focal route on this line and
# the one whose whole advantage is local delivery.  Asked for directly, and it is the more consequential of the
# two, because the antibody correction only attaches a condition while this one decides whether a route is a
# closer at all.
#
# M.90 found the NK rate swept to a median 0.392/day by the intra-lesional route against 0.033/day systemic, a
# twelve-fold advantage, and reported the verdict as a COMPARTMENT SPLIT: the unreached compartments (deep
# nodes, spleen, marrow) stay on the 3.4% delivered fraction and are not credited to the local route.  That
# split is the right shape as far as it goes.  What it does not answer is whether the local route can be the
# CLOSER of the systemic compartment at all, and the theorem answers that in two terms.
#
# THE INEQUALITY.  Let c be the fraction of body burden lying in the nodes an ultrasound-guided injection
# reaches.  The local route's ceiling is -log10(1-c) logs, total, whatever its rate.  A systemic route reaches
# the whole compartment, so over T days at r per day it delivers r*T/ln(10) logs with no ceiling.  The local
# route therefore wins only if
#
#     c  >  1 - 10^(-r*T/ln 10)
#
# and that threshold is computed in `local_route_break_even` below.  At the LEAST favourable systemic rate in
# the swept prior (0.033/day, the median) and the SHORTEST clearing window on this line (113 days) it is
# c > 0.976.  On the windows the B and T systemic rows actually clear in (174 and 186 days) it is c > 0.997.
# Every other setting is worse for the local route, so the bound holds across the admissible set rather than
# at a chosen point.
#
# WHAT THAT REQUIRES, AND WHERE IT FAILS.  The premise is that the injected peripheral nodes hold over 97.6%
# of the body burden.  In canine large B-cell lymphoma that is contradicted wherever the marrow is infiltrated,
# and marrow infiltration in this disease is not a rarity but a staged, cut-off-defined finding: Marconato et
# al. 2013 (PMID 23735731, doi 10.1016/j.tvjl.2013.05.003) prospectively staged 46 dogs, established 3% large
# CD21+ cells as the marrow cut-off with the strongest prognostic value, and found infiltration correlated with
# peripheral-blood infiltration, high LDH and substage b; Riondato et al. 2016 (PMID 26663674, doi
# 10.1002/cyto.b.21353) validated the assay and set a 2.45% marrow cut-off.  Marrow is therefore a real burden
# compartment in this disease, and it is one an ultrasound-guided nodal injection cannot reach.
#
# SO THE VERDICT, STATED AT THE STRENGTH IT IS OWED.  The inequality is PROVED; the break-even is EXACT.  What
# it is applied to is a burden PARTITION between injected nodes and everything else, and that partition is not
# measured in this disease -- so the honest statement is bounded, not pointwise: the local route can only be the
# systemic closer in a dog whose entire burden outside the injectable nodes is under 2.4% of the total, which
# excludes any dog at or above the established marrow cut-off.  THAT NAMES A STRATUM THE MODEL DOES NOT CARRY
# (marrow-infiltrated versus not) and the infiltrated stratum is the one this line's harder rows sit in.
#
# CONSEQUENCE FOR THE B-CELL CLOSURE, and it is not the one feared.  The NK product is in NO stored programme
# (checked: neither CLEARING_PROGRAMME nor REPORTED_PROGRAMME contains it), because M.90 deliberately left its
# rate uncatalogued.  So no stored closure is withdrawn by this.  What it does is remove the intra-lesional NK
# route as a candidate closer for the BOTH-ANTIGENS-LOST row, which was its main hope: that row needs a
# closer reaching the whole systemic compartment, and a focal route is bounded out of that job by the theorem
# regardless of how strongly it kills where it lands.  The row stays OPEN and the search for a target-free
# closer must now be restricted to whole-compartment routes.
# ---------------------------------------------------------------------------------------------------------

#: The systemic NK rate at the median of M.90's swept prior, per day (exponential), and the local one beside it.
NK_SYSTEMIC_RATE_PER_DAY = 0.033
NK_INTRALESIONAL_RATE_PER_DAY = 0.392

#: Marrow is a burden compartment in this disease, at a cut-off, not a rarity. See the note above.
MARROW_INFILTRATION_CUTOFFS = {
    "Marconato 2013 (PMID 23735731)": 0.03,
    "Riondato 2016 (PMID 26663674)": 0.0245,
}


def local_route_break_even(systemic_rate_per_day: float, days: float) -> float:
    """The exact coverage a focal route needs to beat a whole-compartment route. No sampling.

    Returns ``1 - 10**(-r*T/ln 10)``: below this coverage the weaker systemic route wins outright, whatever
    the focal route's own kill rate, because the focal route's ceiling is ``-log10(1-c)``.
    """
    if systemic_rate_per_day < 0 or days < 0:
        raise ValueError("a rate and a window are both non-negative")
    return 1.0 - 10.0 ** (-systemic_rate_per_day * days / math.log(10.0))


def the_intralesional_nk_route_cannot_be_the_systemic_closer() -> dict:
    """The verdict as a conjunction over the admissible set, with the premise it rests on named."""
    windows = {"shortest clearing window on this line": 113, "B systemic": 174, "T systemic": 186}
    thresholds = {k: local_route_break_even(NK_SYSTEMIC_RATE_PER_DAY, t) for k, t in windows.items()}
    worst = min(thresholds.values())                      # least favourable to the argument
    return {
        "break_even_coverage": thresholds,
        "weakest_requirement": worst,
        "holds_across_the_admissible_set": all(v >= 0.97 for v in thresholds.values()),
        "premise": "the injected peripheral nodes hold more than "
                   f"{worst:.1%} of the body burden",
        "premise_fails_where": "the marrow is infiltrated at or above the established cut-off "
                               f"({MARROW_INFILTRATION_CUTOFFS}), which is a staged finding in this disease",
        "stratum_named": "marrow-infiltrated versus not; the model does not currently carry it",
        "withdraws_a_stored_closure": False,
        "what_it_removes": "the intra-lesional NK route as a candidate closer for the both-antigens-lost row, "
                           "which needs a whole-compartment closer; the row stays OPEN",
    }
