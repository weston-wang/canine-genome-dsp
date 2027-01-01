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
