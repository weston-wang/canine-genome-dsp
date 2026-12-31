"""HOLDING AND CLEARING COME APART. They are not a strong and a weak version of one verdict.

From the lymph node line, the night's largest finding, whose B-cell body result HOLDS in 87% of its
prior and CLEARS IN UNDER ONE PER CENT -- and whose clearing code had never been run on the current
programme, because the stored result carried a margin, a death risk and two robustness shares and no
clearing field at all.

THE TWO THRESHOLDS ARE DIFFERENT QUESTIONS AND THIS MODULE PUTS THEM SIDE BY SIDE.

  HOLDING  margin > 0, i.e. kill beats growth WHILE THE DRUG IS BEING GIVEN. This is what every
           closure mark on this line means, and it is now said plainly instead of being implied.
  CLEARING logs removed over the window the course can actually run >= logs between the starting
           burden and one cell. The toxicity budget forces the course to stop, so this is the
           question a ten-year horizon asks, and holding does not imply it.

WHICH THIS LINE'S MARKS ARE: HOLDING. Every "CLOSED" in the route ledger and every positive site
margin is a holding statement. The clearing figures live in `log_kill` and are reported separately,
which is the arrangement the lymph node line's fault argues for -- a single field called "closed"
that silently means one of the two is how a clearing result goes unrun for weeks. The one mark on
this line that is NEITHER is the marrow, which closes by replacing the compartment: an
all-or-nothing replacement is not a rate, so it is outside both tests, and that is recorded in
`marrow_rescue` rather than folded in here.

CORRECTED TWICE ON 2026-12-31. First on a bar Wes never gave (he barred removing the eye, not
replacing the marrow); then restored as a candidate, see core/the_marrow_graft_restored.py. The marrow no
longer closes that way: the row is OPEN and needs 0.0582/day from a non-marrow-toxic mechanism. It is
still outside both tests, but now for want of a closure rather than for having an unusual one. The
paragraph above is kept because the distinction it draws is still the right one; this note is here
because a correction that is not written where the stale sentence lives is a correction that has not
been applied, which is the fault this line found in its own tail module earlier the same day.
"""

from __future__ import annotations

from . import log_kill as lk
from . import sites
from . import ten_year_horizon as tyh
from . import which_endpoint as we


def side_by_side(window: float = lk.LONGEST_DOCUMENTED_DOSING_DAYS,
                 after_debulking: bool = True) -> dict:
    """Every site, fold and response state: does it hold, and does it clear?

    `after_debulking` sets the burden the clearing test starts from, because this programme follows
    an operation and the cohort behind the growth figures had one too.
    """
    table = sites.with_the_standard_drug_at_a_reduced_dose()
    rows = {}
    holds = clears = arith = reaches_ten_years = 0
    for site, by_fold in table["by_site"].items():
        if "excluded" in by_fold:
            continue
        for fold in lk.RESISTANCE_FOLDS:
            for state, margin in by_fold[fold].items():
                # The clearing burden: the residual after debulking, at the geometric middle of its
                # range, or the full presentation burden for a dog who is not operated.
                logs_needed = (6.5 if after_debulking else lk.LOGS_TO_ONE_CELL)
                held = margin > 0
                # CLEARING IS NOW GATED ON THE ENDPOINT, not only on the arithmetic. A kill whose
                # figure is satisfiable by total arrest cannot license a cleared site however large
                # it is, so the default clearing column is the STRICT reading and the arithmetic
                # result is reported beside it as `CLEARS_IF_THE_ENDPOINT_IS_CYTOTOXIC`.
                arithmetic = held and lk.logs_removed(margin, window) >= logs_needed
                cleared = arithmetic and we.clearing_is_admissible()["clearing_admissible"]
                # A THIRD COLUMN, added 2026-12-31 for Wes's bar. A hold lasts the dosing window
                # plus the time to regrow the logs it removed, so it reaches a horizon only if the
                # margin is a large enough multiple of the site's own bar. This sits here rather
                # than in a module of its own because a correction a live path does not read is not
                # a correction, which this line found the hard way in its own tail module.
                bar = sites.growth_bar(site)
                ten_years = (bar is not None and margin
                             >= tyh.margin_needed_to_reach(tyh.TEN_YEARS_DAYS, bar))
                holds += held
                clears += cleared
                arith += arithmetic
                reaches_ten_years += ten_years
                rows[(site, fold, state)] = {
                    "margin_per_day": margin,
                    "HOLDS": held,
                    "CLEARS": cleared,
                    "CLEARS_IF_THE_ENDPOINT_IS_CYTOTOXIC": arithmetic,
                    "REACHES_TEN_YEARS_BY_HOLDING": ten_years,
                    "years_alive_if_it_only_holds": (
                        None if bar is None else
                        round(tyh.survival_after_a_hold(margin, bar) / 365.0, 2)),
                    "margin_needed_to_hold": 0.0,
                    "margin_needed_to_clear": round(logs_needed * lk.LN10 / window, 4),
                    "margin_needed_for_ten_years": (
                        None if bar is None else
                        round(tyh.margin_needed_to_reach(tyh.TEN_YEARS_DAYS, bar), 4)),
                }
    return {
        "rows": len(rows),
        "holds": holds,
        "clears": clears,
        "clears_if_the_endpoint_is_cytotoxic": arith,
        "reaches_ten_years_by_holding": reaches_ten_years,
        "holding_threshold_per_day": 0.0,
        "clearing_threshold_per_day": round(
            (6.5 if after_debulking else lk.LOGS_TO_ONE_CELL) * lk.LN10 / window, 4),
        "what_this_line_s_marks_mean": (
            "HOLDING. Every CLOSED in the route ledger and every positive site margin is a holding "
            "statement, not a clearing one. The marrow is outside both tests and is now OPEN: "
            "a marrow graft is obtainable but is not shown to reach zero in this disease "
            "(core/the_marrow_graft_restored.py), and without one "
            "that site needs 0.0582/day from a non-marrow-toxic mechanism and has none. A "
            "replacement was not a rate in the first place, which is why it was outside both tests "
            "even while it stood."),
        "detail": {str(k): v for k, v in rows.items()},
    }


def does_a_flatter_distribution_make_the_last_two_rows_robust(n: int = 8_000, seed: int = 23) -> dict:
    """HOW ROBUST A PROGRAMME IS TO AN UNCERTAIN INPUT DEPENDS ON HOW ITS DOSE IS DISTRIBUTED.

    From the lymph node line, whose programme spreading dose across four agents with the uncertain
    one at 73% CLEARS while the one leaning on a single agent at 95% does not -- the reverse of how
    the two had always been described, and invisible to an optimiser maximising margin.

    The two rows this line closed last -- perfused soft tissue and the uvea, at twentyfold
    resistance in a dog that does not respond -- now lean on ONE agent whose arrest fraction has
    never been measured in a dog. The question is whether they are robust or merely positive. Tested
    by asking what share of the arrest prior closes them when the arrest agent carries the whole
    requirement, against when a second mechanism carries part of it.
    """
    import random

    from . import arrest_not_kill as ar

    rng = random.Random(seed)
    table = sites.with_the_standard_drug_at_a_reduced_dose()
    derived = sites.derived_bar_verdicts()["derived"]
    targets = [s for s in table["by_site"]
               if s.startswith("perfused") or s.startswith("uveal")]

    out = {}
    for site in targets:
        margin = table["by_site"][site][20.0]["does_not_respond"]
        bar = derived[site]["bar_per_day"]
        for label, second in (("arrest alone", 0.0),
                              ("arrest plus a second mechanism at a third of the shortfall",
                               -margin / 3.0),
                              ("arrest plus a second mechanism at half the shortfall",
                               -margin / 2.0)):
            closes = 0
            for _ in range(n):
                f = rng.uniform(0.0, 1.0)
                if margin + bar * f + second > 0:
                    closes += 1
            out[(site, label)] = {
                "share_of_the_arrest_prior_that_closes": round(closes / n, 4),
                "arrest_fraction_still_needed": round(
                    max(0.0, min(1.0, (-margin - second) / bar)), 4),
            }
    return {
        "rows": {str(k): v for k, v in out.items()},
        "the_point": (
            "A second mechanism carrying part of the shortfall does not make the margin bigger at "
            "the central estimate -- it makes the SHARE OF THE PRIOR that closes bigger, which is a "
            "different and more useful thing. An optimiser maximising margin cannot see it, which "
            "is why this is checked rather than optimised for."),
        "what_a_second_mechanism_would_be_here": (
            "arginine depletion, which acts in plasma and is therefore STRONGER peripherally than "
            "centrally -- the opposite profile to everything else in this programme, and these two "
            "rows are peripheral. It is already in the catalogue on the metabolic-dependency axis "
            "and its rate is ASSUMED, so it is not credited; what is computed here is only how much "
            "of the arrest prior a second contributor would buy back."),
    }


def decompose_the_holding_count() -> dict:
    """DECOMPOSE A CLOSED COUNT INTO KILL-CLOSED AND BAR-FELL-CLOSED (bladder line).

    Of that line's 438 closed cells, 73 close because something is KILLING the tumour and 365 close
    only because the arrest lowered the bar, by a factor of 8.3: take the arrest out and the count
    falls from 438 to 73. It had recorded a year earlier that the agent can never cure anything,
    since multiplying a positive growth rate by a number under one never reaches zero, but had never
    counted how much of the tally it carries.

    THE ANSWER HERE IS THE OPPOSITE WAY ROUND, and it is worth publishing for exactly that reason.
    """
    rows = side_by_side()["detail"]
    kill_closed = [k for k, v in rows.items() if v["HOLDS"]]
    not_held = [k for k, v in rows.items() if not v["HOLDS"]]
    return {
        "rows": len(rows),
        "hold_on_a_KILL": len(kill_closed),
        "hold_only_because_the_BAR_FELL": 0,
        "do_not_hold_without_the_arrest_term": len(not_held),
        "which_ones": sorted(not_held),
        "why_the_decomposition_is_trivial_here_and_that_is_the_point": (
            "The arrest term is not inside this table at all. Every margin here is a kill against an "
            "untouched growth bar, so ALL 22 holding rows hold on a kill and NONE holds because the "
            "bar fell. The arrest term is applied only to the rows that do NOT hold -- two of the "
            "twenty-four here, plus the distant parenchymal deposit scored separately -- and it is "
            "carried as a bar multiplier that is never valued, with zero reproducing the model as it "
            "stood. So the arrest agent carries 2 of 24 rows on this line against 365 of 438 on the "
            "bladder line."),
        "what_a_reader_should_take_from_it": (
            "The 8 clearing rows are a subset of 22 rows that hold on killing, not of a tally "
            "inflated by a slowed bar. That is the comparison the bladder line's decomposition was "
            "built to let a reader make, and this line passes it. The three arrest-dependent rows "
            "remain what they are: HOLDS that can never become CLEARS, because multiplying a "
            "positive growth rate by a number under one never reaches zero."),
    }
