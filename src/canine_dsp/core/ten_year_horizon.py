"""WES'S BAR READ LITERALLY: ALIVE AT TEN YEARS, AND WHAT HOLDING CAN AND CANNOT REACH.

Wes, 2026-12-31: "i believe these diseases are part of the reason why dogs dont live longer, so 10
years is an important hold". Ten years means the dog is ALIVE at ten years. This module asks what that
demands of a margin, and the answer is arithmetic rather than judgement.

TWO FAULTS IN THE GATE AS IT STOOD, both found by running the lymph node line's horizon check here.

(1) THE GRID STOPS AT ONE YEAR. net_survival.TIME_GRID_DAYS is (30, 60, 90, 180, 365), so the gate
Wes's bar is supposed to pass had never been evaluated at his horizon at all. Every "the gate passes"
statement on this line is a statement about the first twelve months.

(2) A CONTROLLED DOG IS SCORED AS ALIVE WITH CERTAINTY AT EVERY HORIZON. In net_survival.score the
controlled branch contributes 1.0 regardless of the horizon. That is right at thirty days and wrong at
ten years, because DISEASE CONTROL ON THIS LINE IS A HOLDING STATEMENT: all 22 of the 24 holding rows
hold on a margin above zero, the toxicity budget forces the course to stop, and anything merely held
RESUMES when it stops. So the gate was answering "is the dog alive at ten years" with a figure that
means "the treatment beats the tumour while it is being given".

THE ARITHMETIC THAT SETTLES IT. Over a dosing window D a margin m removes m*D/ln(10) logs. When dosing
stops the tumour regrows at the site's bar g and has to climb back through exactly those logs, which
takes m*D/g days. So survival after a HOLD is

    D * (1 + m/g),

and to reach a horizon H by holding alone the margin must satisfy m/g >= H/D - 1. With this line's
longest documented dosing window in this disease at this site in a dog (278 days) and a ten-year
horizon, that is m >= 12.1 * g: TWELVE TIMES THE GROWTH BAR. No row on this line is within an order of
magnitude of it, and no combination of agents in the catalogue approaches it, because the budget caps
how much can be given at once and the window caps how long.

SO HOLDING CANNOT REACH TEN YEARS, AT ANY MARGIN THIS LINE CAN BUILD. Ten years is a CLEARING
question, which is why the endpoint work matters more than the potency work: by this line's own
endpoint gate no credited kill rests on a cytotoxic readout, so the default clearing count is ZERO.
THE HONEST STATEMENT OF WHERE THIS LINE STANDS AGAINST WES'S BAR IS THAT NOTHING ON IT MEETS THE BAR.

WHAT THIS DOES NOT SAY. It does not say the programme is worthless: 22 rows holding and a survival
gain over standard of care at every horizon inside a year are both real. It says those are answers to a
different question from the one Wes asked.
"""

from __future__ import annotations

import math

from . import log_kill, sites

#: Wes's horizon, in days.
TEN_YEARS_DAYS: float = 3650.0

#: The longest dosing window documented in this disease at this site in a dog, 278 days
#: (PMID 39761568), which is also what log_kill.DOCUMENTED_DOSING_AND_SURVIVAL carries. Imported
#: rather than retyped so the two cannot drift.
DOSING_WINDOW_DAYS: float = log_kill.DOCUMENTED_DOSING_AND_SURVIVAL[0]


def survival_after_a_hold(margin: float, bar: float,
                          window: float = DOSING_WINDOW_DAYS) -> float:
    """Days of survival a HOLD buys: the window, plus the time to regrow the logs it removed.

    The two logarithms cancel, which is why the result is window * (1 + margin/bar) and carries no
    dependence on the starting burden at all. That is worth stating: it means early detection does
    not help a holding programme reach a horizon, only a clearing one.
    """
    if margin <= 0.0:
        return window
    return window * (1.0 + margin / bar)


def margin_needed_to_reach(horizon: float, bar: float,
                           window: float = DOSING_WINDOW_DAYS) -> float:
    """The margin a hold would need to put the dog at `horizon` alive. Exact, not sampled."""
    return bar * (horizon / window - 1.0)


def can_any_site_reach_ten_years_by_holding() -> dict:
    """Every site on this line, against Wes's bar, by holding alone."""
    rows = []
    for key in sites.SITES_BY_KEY:
        bar = sites.growth_bar(key)
        if bar is None:
            # A site with no canine cohort of its own. Its bar is SWEPT, and the requirement is a
            # fixed multiple of whatever the bar is, so the sweep cannot rescue it either.
            rows.append({
                "site": key,
                "bar_per_day": "swept, no cohort",
                "margin_needed_to_be_alive_at_ten_years_by_holding": "12.1x whatever the bar is",
                "multiple_of_the_bar": round(TEN_YEARS_DAYS / DOSING_WINDOW_DAYS - 1.0, 1),
            })
            continue
        need = margin_needed_to_reach(TEN_YEARS_DAYS, bar)
        rows.append({
            "site": key,
            "bar_per_day": round(bar, 5),
            "margin_needed_to_be_alive_at_ten_years_by_holding": round(need, 4),
            "multiple_of_the_bar": round(need / bar, 1),
        })
    return {
        "rows": tuple(rows),
        "the_multiple_is_the_same_everywhere": (
            "The needed margin is a fixed MULTIPLE of each site's own bar, 12.1x, because the bar "
            "cancels out of horizon/window. So no choice of site and no revision of a growth bar can "
            "make holding reach ten years: it is a property of the DOSING WINDOW against the HORIZON, "
            "exactly as the clearing threshold was a property of the window rather than of the drugs."),
        "verdict": (
            "NO SITE REACHES TEN YEARS BY HOLDING. The margins this line actually computes are of "
            "order 0.1/day against bars of order 0.02-0.08; the requirement is of order 0.3-1.0/day. "
            "Ten years is a CLEARING question and this line's default clearing count is ZERO."),
    }


def what_would_have_to_be_true() -> dict:
    """The three ways out, priced, so that none of them is a gesture.

    Stated because 'it does not close' is only half an answer on this line, and because each of these
    is a different KIND of claim: one is about the schedule, one about the readout, one about the
    disease's own arithmetic.
    """
    bar = sites.growth_bar(sites.PARENCHYMA)
    return {
        "a_longer_dosing_window": {
            "what": "Dose for longer than 278 days, which lowers the needed margin proportionally.",
            "window_needed_at_a_margin_of_0_1_per_day": round(
                TEN_YEARS_DAYS / (1.0 + 0.1 / bar), 0),
            "why_it_fails": (
                "That is about 1,300 days of continuous dosing, four and a half times the longest "
                "window ever documented in this disease at this site. The whole-course toxicity budget is "
                "spent well inside one year on this programme, which is why the course has to stop "
                "at all. A longer window is the one thing the budget forbids by construction."),
        },
        "a_cytotoxic_readout_for_an_agent_already_in_the_programme": {
            "what": "A clonogenic-survival or LC50 figure for the proteasome inhibitor in these lines.",
            "why_it_is_the_live_one": (
                "It changes nothing about the biology and everything about what may be credited: six "
                "rows already clear ARITHMETICALLY and are withheld only because a viability IC50 at "
                "24-48 h is satisfiable by total arrest. This is the cheapest distance between this "
                "line and Wes's bar, and it is a question about which endpoint the published figure "
                "is, not about running anything."),
        },
        "a_disease_free_tail_measured_in_dogs": {
            "what": "Relapse-free follow-up for the six non-relapsing dogs in PMID 19453368.",
            "why_it_qualifies": (
                "A tail several course-lengths past the last dose is the one clinical observation "
                "that licenses a clearing claim, and the standard drug is the only agent on this line "
                "whose endpoint is unambiguous. The cohort's SHAPE is already tail-shaped: 6 of 16 "
                "did not relapse with follow-up past the 201-day median relapse time. Suggestive, "
                "not sufficient, and the deciding figures are already printed in that paper."),
        },
    }


def holding_rows_against_the_ten_year_bar() -> dict:
    """Every holding row on this line, asked Wes's question rather than the margin question.

    Reads the same rows the holding count is computed from, so the two cannot drift apart. The
    surprise is that the answer is not uniformly far away: because the requirement is a fixed
    multiple of each site's OWN bar, the sites with the lowest bars come closest, and the best row
    reaches eight years rather than one.
    """
    from . import holding_against_clearing as hac  # local: this module is imported BY that one

    table = hac.side_by_side(DOSING_WINDOW_DAYS, after_debulking=False)
    best = None
    reaching = 0
    rows = []
    for key, row in table["detail"].items():
        if not row["HOLDS"] or row["years_alive_if_it_only_holds"] is None:
            continue
        reaching += row["REACHES_TEN_YEARS_BY_HOLDING"]
        rows.append({"row": key,
                     "years_alive_if_it_only_holds": row["years_alive_if_it_only_holds"],
                     "margin_needed_for_ten_years": row["margin_needed_for_ten_years"],
                     "REACHES_TEN_YEARS": row["REACHES_TEN_YEARS_BY_HOLDING"]})
        if best is None or rows[-1]["years_alive_if_it_only_holds"] > best["years_alive_if_it_only_holds"]:
            best = rows[-1]
    return {
        "holding_rows_examined": len(rows),
        "rows_reaching_ten_years_by_holding": reaching,
        "best_row": best,
        "rows": tuple(sorted(rows, key=lambda r: -r["years_alive_if_it_only_holds"])),
        "why_the_best_rows_are_the_joint_and_bone_ones": (
            "Not because the drugs work better there. The requirement is 12.1 times the SITE'S OWN "
            "bar, and those sites have the lowest bars on the line (0.0100/day against the marrow's "
            "0.0807, PMID 17338159), so the same margin buys far more regrowth time. The marrow "
            "is the worst row for the same reason and by the same factor of eight."),
    }


def which_rows_meet_wes_s_bar() -> dict:
    """THE ANSWER TO THE QUESTION HE ASKED, holding and clearing taken together.

    A HOLD cannot reach ten years on this line at any margin the catalogue can build. A CLEARANCE can,
    and reaches it by the only proof form that counts: not that a curve is flat, but that the burden
    goes below one cell BEFORE the dosing stops, which is exactly what the clearing test computes.
    """
    from . import holding_against_clearing as hac
    from . import net_survival as ns
    from . import which_endpoint as we

    table = hac.side_by_side(DOSING_WINDOW_DAYS, after_debulking=True)
    clearing = [k for k, v in table["detail"].items() if v["CLEARS"]]
    return {
        "rows_meeting_the_bar_by_HOLDING": table["reaches_ten_years_by_holding"],
        "rows_meeting_the_bar_by_CLEARING": len(clearing),
        "the_clearing_rows": tuple(clearing),
        "alive_at_ten_years_in_a_clearing_row": ns.holding_against_clearing_at_wes_s_bar(
            n=4_000)["alive_at_ten_years_if_the_programme_CLEARS"],
        "what_every_clearing_row_has_in_common": (
            "ALL SIX ARE RESPONDER ROWS, and none is beyond fourfold resistance. So meeting the bar "
            "on this line requires two things about the dog rather than about the programme: that it "
            "responds to the standard drug, measured at 46% of 59 dogs (PMID 17338159), and that its "
            "disease is not more than fourfold less sensitive than the reference. Nothing clears in a "
            "non-responder at any site, and nothing clears at twentyfold."),
        "what_does_not_meet_it_at_all": (
            "The marrow as a tumour site, which is OPEN: a graft is obtainable but not shown to "
            "reach zero in this disease (core/the_marrow_graft_restored.py), and no "
            "non-marrow-toxic mechanism with a measured rate supplies the 0.0582/day it needs. The "
            "best candidate found, CSF1R inhibition, refuses itself at a tenth of that."),
        "why_this_changed_tonight": (
            "Not potency and not a new agent. The endpoint gate read the proteasome inhibitor's "
            "figure as a viability IC50, which total arrest can satisfy, so the default clearing "
            "count was ZERO. Reading the source rather than its abstract showed the same study "
            "measures apoptosis directly, below the credited concentration, with a pan-caspase "
            "rescue. See which_endpoint for the two caveats that travel with it."),
        "endpoint_admissible": we.clearing_is_admissible()["clearing_admissible"],
    }


#: WES RESET THE BAR, 2026-12-31: "you are thinking statistics, im thinking if you remove that as a
#: failure mode, and start introducing anti aging things, 20+ is probably much more possible right",
#: then "ok so anchor everything on that". THE BAR IS NO LONGER TEN YEARS ALIVE. It is that the disease
#: is REMOVED AS A FAILURE MODE, PERMANENTLY, with the dog surviving the treatment. How many years the
#: dog then lives belongs to the anti-ageing side, not to this search -- which also resolves the
#: tension his age ruling created, since we are no longer asked to count remaining years at all.
THE_BAR = (
    "The disease is removed as a failure mode, permanently, and the dog survives the treatment. Two "
    "figures answer it and neither is a survival curve: an EXTINCTION DAY inside the documented dosing "
    "window, and one minus whole-course treatment mortality.")


def against_the_bar_as_wes_reset_it() -> dict:
    """The verdict in the form the new bar asks for: extinction days, not horizons.

    HOLDING IS NOW DISQUALIFIED OUTRIGHT rather than scoring a short horizon. The closed-form result
    that a hold buys window*(1 + margin/bar) is the REASON it earns nothing: it never removes the
    failure mode, it postpones it, and the 8.14-year best row is a non-answer rather than a near miss.
    """
    from . import holding_against_clearing as hac
    from . import log_kill as lk
    from . import net_survival as ns

    table = hac.side_by_side(DOSING_WINDOW_DAYS, after_debulking=True)
    logs = 6.5
    rows = []
    for key, row in table["detail"].items():
        if not row["CLEARS"]:
            continue
        day = lk.days_to_clear(row["margin_per_day"], logs)
        rows.append({"row": key, "extinction_day": round(day),
                     "days_inside_the_window": round(DOSING_WINDOW_DAYS - day)})
    rows.sort(key=lambda r: r["extinction_day"])
    return {
        "the_bar": THE_BAR,
        "rows_removing_the_disease_as_a_failure_mode": len(rows),
        "rows_merely_holding_it_off": table["holds"] - len(rows),
        "extinction_days": tuple(rows),
        "every_extinction_day_is_inside_the_window": all(
            r["days_inside_the_window"] > 0 for r in rows),
        "the_window": (
            f"{DOSING_WINDOW_DAYS:.0f} days, the longest dosing documented in this disease at this "
            "site in a dog (PMID 39761568). Logs needed from the residual after resection: 6.5."),
        "and_the_dog_survives_the_treatment": ns.holding_against_clearing_at_wes_s_bar(
            n=4_000)["alive_at_ten_years_if_the_programme_CLEARS"],
        "the_one_row_that_is_not_robust": (
            "Bone at fourfold resistance reaches extinction on day 276 of a 278-day window, two days "
            "inside it. That row is arithmetically clearing and practically on the edge, and it is "
            "named here rather than counted silently with the other five."),
        "why_holding_earns_nothing_now": (
            "A hold buys window*(1 + margin/bar) and then the disease returns, so it POSTPONES the "
            "failure mode rather than removing it. Under the previous reading that produced a short "
            "horizon, 8.14 years at best; under this one it produces no credit at all. The arithmetic "
            "did not change, the question did, and the result is stronger for it."),
    }
