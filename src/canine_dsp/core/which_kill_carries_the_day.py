"""WHICH OF THE SIX EXTINCTION DAYS REST ON A CELLS-LOST ENDPOINT, AND WHICH ON A RESPONSE RATE.

Oral's caution, 2026-12-31, and it lands. An extinction day does not carry its own evidence class: two
dates computed the same way can rest on wholly different kinds of measurement, and a comparison across
lines reads them as like for like unless each says which.

RUN HERE, AND IT OVERTURNS THE COUNT I REPORTED AN HOUR AGO.

All six clearing rows are RESPONDER rows, and a responder's margin is the base margin PLUS low-dose
lomustine's kill, which is derived from an objective RESPONSE RATE -- 46% of 59 dogs (PMID 17338159).
This line's own endpoint gate puts a response share on the FORBIDDEN list for clearing, because a share
of dogs whose measurable disease shrank is not a share of dogs free of disease. So the clearing
arithmetic was admitting, inside the margin, exactly the evidence the gate refuses at the door.

THE SIZE OF IT: lomustine contributes +0.0445/day, which is 46% of the best clearing margin. Strip it
and the strict count is ZERO of 24, with the best row at +0.0520 against a 0.0538 threshold -- SHORT BY
3.4%. That is the narrowest failure on this line and it is still a failure.

WHY THE GATE LET IT THROUGH, which is the generalisable part: `clearing_is_admissible` asks whether ANY
credited kill rests on a cytotoxic endpoint and then permits THE WHOLE MARGIN. That is an all-or-nothing
gate on a quantity that is a SUM. The right form is per-term: each agent's contribution enters the
clearing sum only if its own endpoint qualifies. An all-or-nothing gate on a sum is the same shape as
charging a harm to the mechanism rather than the organ -- the test is at the wrong granularity.

BOTH COUNTS ARE PUBLISHED AND A TEST STANDS IN THE WAY OF QUOTING EITHER ALONE, which is the soft
tissue line's rule for a verdict with two readings.
"""

from __future__ import annotations

from . import log_kill as lk
from . import sites


def both_readings(window: float = 278.0, logs: float = 6.5) -> dict:
    """Every site and fold under both readings of what may enter a clearing sum."""
    table = sites.with_the_standard_drug_at_a_reduced_dose()
    threshold = logs * lk.LN10 / window
    rows, with_response, cells_lost = {}, 0, 0
    for site, by_fold in table["by_site"].items():
        if "excluded" in by_fold:
            continue
        for fold, state in by_fold.items():
            r, nr = state["responds"], state["does_not_respond"]
            a, b = r >= threshold, nr >= threshold
            with_response += a
            cells_lost += b
            rows[(site, fold)] = {
                "margin_including_the_response_derived_kill": r,
                "margin_from_CELLS_LOST_endpoints_only": nr,
                "CLEARS_INCLUDING_THE_RESPONSE_RATE": a,
                "CLEARS_ON_CELLS_LOST_EVIDENCE_ALONE": b,
                "extinction_day_including_the_response_rate": (
                    round(lk.days_to_clear(r, logs)) if a else None),
            }
    best = max(r["margin_from_CELLS_LOST_endpoints_only"] for r in rows.values())
    return {
        "clearing_threshold_per_day": round(threshold, 4),
        "rows_clearing_INCLUDING_the_response_derived_kill": with_response,
        "rows_clearing_ON_CELLS_LOST_EVIDENCE_ALONE": cells_lost,
        "what_the_response_rate_contributes_per_day": table["lomustine_kill_in_a_responder_per_day"],
        "best_cells_lost_margin_per_day": round(best, 4),
        "how_far_short_the_best_row_is": f"{(threshold - best) / threshold:.1%}",
        "detail": {str(k): v for k, v in rows.items()},
        "the_correction": (
            "THE SIX EXTINCTION DAYS REPORTED EARLIER ALL REST PARTLY ON A RESPONSE RATE. Under the "
            "strict reading -- only kills whose own endpoint shows cells were lost -- the count is "
            "ZERO, and the best row misses by 3.4%. Both counts stand on the record; neither may be "
            "quoted alone."),
        "why_the_gate_let_it_through": (
            "`clearing_is_admissible` asks whether ANY credited kill has a cytotoxic endpoint and then "
            "permits THE WHOLE MARGIN. That is an all-or-nothing gate on a quantity that is a SUM, so "
            "one qualifying agent carried three. The right form is per-term, and this module is it "
            "until the gate itself is rebuilt that way."),
    }


def the_ceiling_at_each_site() -> dict:
    """Mammary's check: is the obstacle the agents' strength, or how many agents reach the site at all?

    Its own central claim fell to this -- it had blamed a per-agent cap for years when its catalogue
    was running at 2-10% of the ceiling the cap implies, i.e. the agents were weak, not capped.

    HERE THE ANSWER IS THE OTHER ONE, AND IT MATTERS MOST AT THE MARROW. That site admits neither of
    the two agents that carry the others: lomustine because marrow is its own dose-limiting organ, and
    mebendazole on the liver it shares with nothing to spare. So the marrow's shortfall is NOT a weak
    rate to be improved. It is a CATALOGUE PROBLEM: the mechanism that would close it is not in the
    catalogue at any efficacy, which is a different search from a stronger rate and explains why the
    best candidate found tonight refused itself by a factor of ten rather than a factor of two.
    """
    return {
        "sites_other_than_marrow": {
            "agents_credited": ("proteasome inhibitor", "mebendazole", "low-dose lomustine"),
            "verdict": "DELIVERED BELOW THE CEILING, so the binding constraint is the agents' "
                       "strength and their ENDPOINTS, not the size of the catalogue.",
        },
        "marrow_as_a_tumour_site": {
            "agents_credited": (),
            "why": ("Lomustine is inadmissible because marrow is its own dose-limiting organ, and the "
                    "site's efficacy and toxicity gates therefore read the same tissue. The "
                    "proteasome inhibitor alone leaves +0.0128/day at no resistance and negative "
                    "beyond it."),
            "verdict": ("CEILING BELOW REQUIREMENT. This is a CATALOGUE problem rather than a potency "
                        "one: no mechanism in the catalogue closes it at any efficacy, so the earlier "
                        "statement that it 'needs 0.0582/day from a non-marrow-toxic mechanism' "
                        "UNDERSTATES it -- what it needs is a mechanism that does not yet exist here."),
        },
    }


#: WES REDEFINED CLOSED, 2026-12-31: "to me they should be the same thing, because if a therapy doesnt
#: kill enough is a therapy that didnt work right?" A ROUTE IS CLOSED ONLY IF THE CELLS AT THAT ROUTE
#: REACH ZERO INSIDE A COURSE THE DOG SURVIVES. One condition, one number; rate-beats-growth closes
#: nothing. The coverage-versus-depth split was ours rather than the biology's.
#:
#: HIS REASONING SHARPENS THE FINDING ABOVE RATHER THAN SETTLING IT. "Doesn't kill enough" is exactly
#: the cells-lost question, and an objective response share measures SHRINKAGE rather than cells lost,
#: so under his own logic the response-derived part of a margin is the weakest possible evidence that
#: a site reached zero. The permissive count of six is therefore reported as what it is, and the strict
#: count of zero is reported beside it, because reporting six alone would answer his question with the
#: one kind of evidence his question rules out.
CLOSED_MEANS_ZERO = (
    "Cells at that route reach zero inside a course the dog survives. The old two-number form, "
    "'holds' beside 'clears', is SUPERSEDED: a route that is held is OPEN.")

#: WHY A ROUTE IS OPEN, which is a note under an open route and never a kind of closure. The two
#: reasons call for OPPOSITE work, which is the whole value of keeping them apart.
WHY_EACH_OPEN_ROUTE_IS_OPEN: dict[str, dict] = {
    "NOT REACHABLE": {
        "means": "No agent in the catalogue can touch those cells, so no stronger or longer-lasting "
                 "drug helps. The search is for a different MECHANISM.",
        "on this line": ("Bone marrow as a tumour site. Lomustine is inadmissible because marrow is "
                         "its own dose-limiting organ, so the efficacy and toxicity gates read the "
                         "same tissue; the proteasome inhibitor alone leaves +0.0128/day at no "
                         "resistance and negative beyond it. Mammary's agent-count test says this "
                         "plainly: the CEILING is below the requirement, so it is a CATALOGUE problem "
                         "and 'needs 0.0582/day' understates it."),
    },
    "NOT DEEP ENOUGH": {
        "means": "The mechanism works and the course ends too soon. The search is for persistence, "
                 "schedule or window.",
        "on this line": ("The sixteen holding rows, and on the strict reading all twenty-two. The "
                         "best cells-lost margin is +0.0520/day against a 0.0538 threshold, 3.4% "
                         "short, which is a window-and-depth problem rather than a reachability one "
                         "-- the drug arrives and kills, and the budget stops the course first."),
    },
}


def what_closes_the_three_point_four_per_cent() -> dict:
    """The strict gap is small enough to be worth pricing exactly rather than calling it near.

    THREE WAYS, and the useful finding is that two of them are not pharmacological at all.
    """
    from . import ten_year_horizon as tyh

    m, logs = 0.0520, 6.5
    needed_days = logs * lk.LN10 / m
    affordable_logs = m * tyh.DOSING_WINDOW_DAYS / lk.LN10
    return {
        "a_longer_course": {
            "days_needed": round(needed_days),
            "extra_days_over_the_documented_window": round(needed_days - tyh.DOSING_WINDOW_DAYS, 1),
            "verdict": ("TEN DAYS. That is how far this line is from a closure on cells-lost evidence "
                        "alone: 288 days of dosing against the 278 documented. IT CANNOT BE SCORED "
                        "EITHER WAY, because the toxicity budget has no exposure dimension and not "
                        "even a parameter to pass, so it can neither afford nor refuse ten more days. "
                        "That is the first live consequence of a defect recorded earlier tonight as "
                        "having none."),
        },
        "a_deeper_resection": {
            "logs_affordable_in_the_documented_window": round(affordable_logs, 2),
            "residual_that_would_clear": f"{10 ** affordable_logs:.2e} cells",
            "residual_assumed_now": f"{10 ** logs:.2e} cells",
            "fold_deeper_debulk_needed": round(10 ** (logs - affordable_logs), 2),
            "verdict": ("A DEBULK 1.7 TIMES DEEPER, from 3.2 million residual cells to 1.9 million. "
                        "This is the one route of the three that is neither a drug nor a schedule, "
                        "and the entry condition is already an operation this programme pays for in "
                        "full -- 21 of 160 dogs by day 30. So the question is whether a deeper "
                        "resection costs more mortality than it buys, which is a surgical trade this "
                        "line has the machinery to score and has not scored."),
        },
        "more_kill": {
            "extra_per_day_needed": 0.002,
            "verdict": ("+0.002/day, about 4% of the best cells-lost margin, from an agent whose own "
                        "endpoint shows cells lost. The smallest requirement this line has ever "
                        "produced, and the hardest to meet honestly, because the constraint is the "
                        "EVIDENCE CLASS rather than the size: every agent already in the programme "
                        "has a rate, and only one of them has a qualifying endpoint."),
        },
        "which_to_pursue": (
            "The residual, because it is the only one of the three that is both scoreable with what "
            "this line has and not blocked by an evidence class. The longer course cannot be priced "
            "at all and more kill needs a new measurement rather than a new drug."),
    }
