"""CLOSING A ROUTE IS NOT CLEARING THE TUMOUR, and on this line that distinction is the question.

A closed route means a treatment beats the growth rate while it is being given. The toxicity
budget forces every course to stop, so ten years does not turn on a rate comparison at all; it
turns on how many cells are left when the last course ends, which is log-kill arithmetic.

This disease puts the question in its sharpest form. The amputation removes the primary outright,
so there is nothing left to clear at the site of origin; what has to be cleared is the disease
already elsewhere on the day of diagnosis, in nearly every dog, at a burden nobody can see. That
burden cannot be measured, so it is DERIVED here, from this line's own two measured quantities:
how long a dog lives after amputation alone, and how fast the tumour grows.

Three numbers decide every verdict this line will ever reach, so all three are named here, in one
place, with their basis:

    BURDEN_LEFT_AFTER_AMPUTATION   derived, 6.5 logs, from survival after the operation alone
    BURDEN_THAT_KILLS              derived, 11 to 12 logs, in bone.gates
    THE_LOG_KILL_REQUIRED          the difference, plus the margin the last cell needs

The arithmetic has a consequence the rate comparison concealed. Measured as rates, no agent on
this line reaches the growth bar and the picture looks hopeless. Measured in logs over the window
each agent is actually given, the strongest single agents deliver five of the six and a half logs
required. The question is therefore quantitative and close, not qualitative and lost -- and the
same arithmetic predicts, from a starting burden derived without reference to them, the measured
share of dogs free of disease at one year and the measured share alive past three.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from . import gates as _gates
from . import kill as _kill

LN10 = math.log(10.0)


class UnknownName(Exception):
    """A quantity or agent this module does not hold."""


class AClosedRouteIsNotAClearedTumour(Exception):
    """Raised when a clearance claim is made from a rate comparison alone."""


@dataclass(frozen=True)
class LogBurden:
    name: str
    low: float
    high: float
    basis: str
    grade: str


def _derive_burden(days_to_death: float, growth: float, lethal_log10: float) -> float:
    """Back-calculate the burden that reaches the lethal burden in this many days."""
    if days_to_death <= 0 or growth <= 0:
        raise UnknownName("a burden is derived from a positive time and a positive growth rate")
    return lethal_log10 - growth * days_to_death / LN10


def _growth_range() -> tuple[float, float, float]:
    b = _gates.growth_bar()["per_day"]
    return b["p05"], b["median"], b["p95"]


def burden_left_after_amputation() -> LogBurden:
    """What the operation leaves behind, derived rather than assumed.

    162 dogs amputated and given nothing else lived a median of 134 days, and 72.5% of them died
    of disease elsewhere. Run the growth bar backwards from the burden that kills over those 134
    days and the burden present on the day of the operation falls out. The spread comes from the
    growth bar's own 5th-to-95th range and the lethal burden's two ends, not from a choice.
    """
    lo, _mid, hi = _growth_range()
    lethal = _gates.BURDEN_THAT_KILLS
    days = 134.0
    values = [_derive_burden(days, rate, top)
              for rate in (lo, hi) for top in (lethal.low, lethal.high)]
    return LogBurden(
        "burden elsewhere in the body on the day of amputation",
        min(values), max(values),
        "Derived: the burden that reaches a lethal size in the 134 days a dog survives "
        "amputation alone (Spodnick 1992, PMID 1577656, 162 dogs, 72.5% dying of spread), at this "
        "line's own growth bar and lethal burden. Nothing here is measured, because no instrument "
        "sees this disease at this size: the smallest deposit an image can resolve still holds "
        "tens of millions of cells, so a dog reported free of visible disease is a dog whose "
        "burden is below the floor, not a dog whose burden is zero.",
        "derived")


def the_log_kill_required(for_days: float = 3650.0, early: bool = True) -> dict:
    """How many logs have to go, to hold for this long after every treatment has stopped.

    Two starting burdens are available and they agree, which is worth more than either alone.
    The gates derive 5.7 to 6.3 logs forwards, from the size of a deposit when it first becomes
    visible and the time from there to death, under this line's standing assumption of early
    detection. This module derives 4.4 to 8.2 logs backwards, from how long a dog survives the
    operation alone. The forward figure is the tighter of the two and is the one used by default,
    with the backward derivation as the check on it.
    """
    start = (_gates.BURDEN_AT_START_UNDER_EARLY_DETECTION if early
             else burden_left_after_amputation())
    wide = burden_left_after_amputation()
    lethal = _gates.BURDEN_THAT_KILLS
    slowest, _mid, _fast = _growth_range()
    regrowth_logs = slowest * for_days / LN10
    return {
        "starting_burden_log10": (start.low, start.high),
        "which_burden": ("derived forwards from early detection, bone.gates" if early
                         else "derived backwards from survival after the operation alone"),
        "the_other_derivation_log10": (wide.low, wide.high),
        "the_two_agree": wide.low <= start.low and start.high <= wide.high,
        "lethal_burden_log10": (lethal.low, lethal.high),
        "logs_to_the_lethal_burden": (lethal.low - start.high, lethal.high - start.low),
        "logs_the_tumour_would_regrow_in_the_horizon": regrowth_logs,
        "so_holding_is_not_an_option": regrowth_logs > (lethal.high - start.low),
        "log_kill_required_for_extinction": (start.low, start.high),
        "why_extinction_and_not_control":
            f"over {for_days:.0f} days the tumour regrows {regrowth_logs:.0f} logs at the slow "
            f"end of the growth bar, against the {lethal.high - start.low:.1f} logs of headroom "
            "between what the operation leaves and what kills. A burden merely reduced regrows "
            "through the lethal burden many times over inside the horizon, so a ten-year answer "
            "needs the last cell, not a smaller tumour.",
        "the_margin_the_last_cell_needs":
            "log kill is a mean. Removing exactly as many logs as there are cells leaves about "
            "a third of dogs with at least one survivor, so the requirement is the starting "
            "burden plus roughly half a log for a nine-in-ten chance, and a full log for "
            "ninety-nine in a hundred.",
    }


def what_each_agent_delivers_in_logs(growth: float | None = None) -> dict:
    """The kill table read in logs over the window each agent is given, not as a rate."""
    g = growth if growth is not None else _growth_range()[1]
    need = the_log_kill_required()
    rows = []
    for s in _kill.EFFECT_SOURCES:
        if not s.control_days or not s.treated_days or s.agent in _kill.NOT_IN_DAYS:
            continue
        logs = _kill.one_off_log_kill(s, g)
        rows.append({
            "agent": s.agent,
            "days_bought": s.treated_days - s.control_days,
            "logs": logs,
            "share_of_the_requirement": logs / need["log_kill_required_for_extinction"][1],
            "dogs": s.dogs_treated,
        })
    rows.sort(key=lambda r: -r["logs"])
    best = rows[0] if rows else None
    return {
        "growth_used": g,
        "requirement_log10": need["log_kill_required_for_extinction"],
        "rows": tuple(rows),
        "the_strongest_single_agent": best,
        "none_alone_is_enough": all(
            r["logs"] < need["log_kill_required_for_extinction"][0] for r in rows),
        "two_strongest_together": (rows[0]["logs"] + rows[1]["logs"]) if len(rows) > 1 else None,
        "what_this_changes": "read as rates, nothing on this line reaches the growth bar and the "
                             "picture is hopeless. Read in logs over the window each agent is "
                             "actually given, the strongest single agents deliver most of what is "
                             "required. The shortfall is quantitative, and two agents that do not "
                             "share a mechanism would exceed it on paper, which is what makes the "
                             "search worth running at all.",
        "the_catch": "adding logs assumes the second agent kills independently of the first, "
                     "which is the additivity question, and it assumes every cell is reachable "
                     "by both, which is what the site table is for. Neither is granted here.",
    }


def the_arm_matched_check() -> dict:
    """The one validation on this line that is not circular, and it passes.

    Three quantities, each derived from a different cohort, meet in one prediction:
      * the starting burden, from 162 dogs amputated and given nothing else, run backwards
        through the growth bar, and independently from the size of a deposit when it first
        becomes visible;
      * the spread of that burden across dogs, from the SHAPE of the relapse curve in 48 dogs;
      * the log kill carboplatin delivers, from the disease-free interval in the same 48 dogs.
    The prediction is the share of dogs whose burden is below the kill, and it is compared with
    the share of dogs measured free of disease at one year IN THAT SAME ARM. The arm matters: a
    sibling line's calibration passed on a coincidence because it compared a prediction for one
    stage against a cohort of every stage, so the comparison here is carboplatin against the
    carboplatin cohort and nothing else.
    """
    from . import calibration as cb
    agent = "carboplatin, six doses, after amputation"
    from . import readout as rd, gates as gt
    row = next(r for r in what_each_agent_delivers_in_logs()["rows"] if r["agent"] == agent)
    corrected = rd.bracket_for_an_agent_with_only_a_survival_reading(
        rd.BOTH_READOUTS_IN_ONE_COHORT[agent]["relapse"][1], 134.0,
        gt.growth_bar()["per_day"]["median"])["logs"]["floor"]
    pred = the_share_of_dogs_this_predicts(row["logs"])
    pred_corrected = the_share_of_dogs_this_predicts(corrected)
    # THE ANCHOR IS CHOSEN, NOT TAKEN IN LIST ORDER. An earlier version took the first
    # disease-free anchor at day 365, so adding the largest cohort in the disease silently
    # re-pointed the check at a different cohort without anyone deciding to. It now takes the
    # LATEST day measured, because a cured dog is disease-free at every later day and the latest
    # share is therefore the tightest bound on the cured fraction; ties go to the largest cohort.
    free = [a for a in cb.ANCHORS if a.readout == cb.FREE_OF_DISEASE]
    anchor = max(free, key=lambda a: (a.day, a.dogs))
    lo, hi = cb.interval_for(anchor)
    return {
        "arm": "amputation and carboplatin",
        "logs_delivered_reading_the_survival_difference": row["logs"],
        "logs_delivered_reading_the_relapse_interval": corrected,
        "predicted_share_cleared": pred["share_of_dogs_cleared"],
        "predicted_share_cleared_at_the_relapse_reading":
            pred_corrected["share_of_dogs_cleared"],
        "measured_share_free_of_disease": anchor.share,
        "at_day": anchor.day,
        "in_dogs": anchor.dogs,
        "interval_its_denominator_supports": (lo, hi),
        "inside_the_interval": lo <= pred["share_of_dogs_cleared"] <= hi,
        # The hard part, which no interval is needed for: a cleared dog is free of disease on
        # every later day, so the predicted cleared share can never exceed a MEASURED
        # disease-free share. Exceeding it is not a disagreement about a prior.
        "violates_the_inequality_a_cure_must_satisfy":
            pred["share_of_dogs_cleared"] > hi,
        "the_inequality": "a dog this model calls cleared is disease-free at every later day, so "
                          "the predicted cleared share cannot exceed the share measured free of "
                          "disease at any day, nor the top of that share's own interval",
        "nothing_was_fitted_to_it": "the burden comes from Spodnick's 162 dogs, the spread from "
                                    "the shape of Bergman's curve and the kill from Bergman's "
                                    "disease-free interval; the share free of disease was used "
                                    "in none of them",
        "which_reading_survives_the_check": (
            "THE RELAPSE READING. The survival reading predicts that this programme clears "
            "almost three times as many dogs as the largest cohort in the disease measured free "
            "of disease at two years, which breaks an inequality rather than a prior. The "
            "relapse reading lands inside that cohort's own interval. Neither reading was "
            "derived using the share it is tested against, so this is still the one check on "
            "this line that is not circular -- it has simply stopped passing the figure it was "
            "written to confirm."),
        "sources": f"{anchor.source}; Spodnick 1992, PMID 1577656",
    }


def the_share_of_dogs_this_predicts(delivered_logs: float,
                                    spread_logs: float = 4.73) -> dict:
    """What share of dogs a given log kill clears, and the check that makes it credible.

    The starting burden is a median across dogs, and this line has already derived how widely it
    must vary: the relapse curve measured in one cohort requires about 4.7 logs of spread across
    the middle half of dogs (bone.calibration). Put those two together and the share of dogs whose
    burden is below the delivered kill follows, with nothing fitted to the outcome it predicts.
    """
    start = burden_left_after_amputation()
    median = (start.low + start.high) / 2.0
    sigma = spread_logs / 1.349  # interquartile range of a normal distribution
    z = (delivered_logs - median) / sigma
    cleared = 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))
    return {
        "median_starting_burden_log10": median,
        "spread_assumed_log10": spread_logs,
        "where_the_spread_comes_from": "derived in bone.calibration from the relapse curve of 48 "
                                       "dogs, not chosen here",
        "delivered_logs": delivered_logs,
        "share_of_dogs_cleared": cleared,
        "measured_for_comparison": {
            "free of disease at one year, amputation and carboplatin, 48 dogs": 0.312,
            "alive at three years, amputation with doxorubicin and cisplatin, 19 dogs": 2 / 19,
        },
        "note": "a share cleared is not a share alive: a cleared dog still dies of something, "
                "and an uncleared dog is alive until its burden reaches the lethal one. The "
                "comparison is a sanity check on the arithmetic, not a prediction of survival.",
    }


def verify_the_arithmetic_is_consulted() -> dict:
    """Cases the log-kill arithmetic must get right or refuse."""
    checks = {}
    need = the_log_kill_required()
    checks["holding_is_ruled_out_over_ten_years"] = need["so_holding_is_not_an_option"]
    checks["the_burden_is_derived_and_not_typed"] = (
        burden_left_after_amputation().grade == "derived")
    rows = what_each_agent_delivers_in_logs()["rows"]
    need_hi = need["log_kill_required_for_extinction"][1]
    # Kept, and it still passes, but it is a statement about the DELAY-derived table only: those
    # figures are holding evidence (bone.readout), so "within reach" here means within reach of
    # holding the tumour, never of clearing it. The clearing version is the check three lines
    # below, and it fails.
    checks["the_requirement_is_within_reach_of_single_agents_on_the_holding_reading"] = any(
        0.7 * need_hi <= r["logs"] <= 1.3 * need_hi for r in rows)
    matched = the_arm_matched_check()
    # THIS CHECK WAS INVERTED ON 2026-12-31 AND THE INVERSION IS THE RESULT, not a repair. It
    # asserted that the prediction built on a survival-derived kill lands inside the measured
    # interval, and it did while the only anchor was a 48-dog cohort at one year. Against the
    # 157-dog cohort at two years the same prediction breaks the inequality a cure must satisfy,
    # so what the arithmetic must now confirm is that the survival reading is refused and the
    # relapse reading is not.
    checks["the_survival_reading_is_refuted_by_the_largest_cohort"] = (
        matched["violates_the_inequality_a_cure_must_satisfy"])
    _lo, _hi = matched["interval_its_denominator_supports"]
    checks["the_relapse_reading_is_not_refuted"] = (
        matched["predicted_share_cleared_at_the_relapse_reading"] <= _hi)
    checks["the_clearing_claim_is_short_of_the_requirement"] = (
        the_clearing_ledger()["the_gap_at_the_generous_end"] > 0.0)
    pred = the_share_of_dogs_this_predicts(
        matched["logs_delivered_reading_the_survival_difference"])
    checks["a_bigger_kill_clears_more_dogs"] = (
        the_share_of_dogs_this_predicts(
            matched["logs_delivered_reading_the_survival_difference"] + 1.0)["share_of_dogs_cleared"]
        > pred["share_of_dogs_cleared"])
    checks["a_zero_kill_clears_almost_nobody"] = (
        the_share_of_dogs_this_predicts(0.0)["share_of_dogs_cleared"] < 0.10)
    return checks


# ---------------------------------------------------------------------------------------------
# THREE KINDS OF EFFECT, WHICH BEHAVE DIFFERENTLY WHEN THE COURSE STOPS
#
# A sibling line made errors in both directions by treating these alike. The distinction decides
# every verdict here, because this line's first step is an operation and its evidence base is
# adjuvant chemotherapy:
#
#   A RATE holds only while the agent is given. Stop it and the tumour grows at its own rate from
#   whatever is left, which is why the log-kill arithmetic above and not the rate comparison is
#   what a ten-year question needs.
#   AN ALL-OR-NOTHING EFFECT is a compartment removed or replaced. It does not stop when the
#   course stops, and it has no rate at all: the limb is off, or it is not.
#   CONDITIONING is an agent given to make another step possible. It is not therapy in its own
#   right and must not be credited with a kill of its own.
# ---------------------------------------------------------------------------------------------

A_RATE = "a kill per day, only while the agent is given"
ALL_OR_NOTHING = "a compartment removed or replaced: it holds or it does not, and it does not stop"
CONDITIONING = "given to make another step possible, not therapy in its own right"

EFFECT_KIND: dict[str, str] = {
    "amputation of the limb": ALL_OR_NOTHING,
    "limb-sparing surgery with an implant or graft": ALL_OR_NOTHING,
    "removal of lung deposits": ALL_OR_NOTHING,
    "focused ultrasound that breaks the tumour up (histotripsy)": ALL_OR_NOTHING,
    "microwave heating of the primary": ALL_OR_NOTHING,
    "microwave heating of a lung deposit": ALL_OR_NOTHING,
    "focused radiation to the primary instead of surgery": ALL_OR_NOTHING,
    "carboplatin, six doses, after amputation": A_RATE,
    "cisplatin, four doses, after amputation": A_RATE,
    "carboplatin alternating with doxorubicin": A_RATE,
    "daily low-dose cyclophosphamide after carboplatin": A_RATE,
    "toceranib": A_RATE,
    "sirolimus added to standard care": A_RATE,
    "pamidronate": A_RATE,
    "auranofin added to standard care": A_RATE,
    "macrophage activator in liposomes (L-MTP-PE)": A_RATE,
    "peptide vaccine made from bacteria-infected tumour cells": A_RATE,
    "bone-seeking samarium-153": A_RATE,
    "radiation before limb-sparing surgery": CONDITIONING,
    "cisplatin into the limb artery, with radiation, before limb-sparing surgery": CONDITIONING,
}


def effect_kinds() -> dict:
    """Which agents survive the end of the course, and which do not."""
    by_kind: dict[str, list[str]] = {A_RATE: [], ALL_OR_NOTHING: [], CONDITIONING: []}
    for agent, kind in EFFECT_KIND.items():
        by_kind[kind].append(agent)
    return {
        "a_rate": tuple(sorted(by_kind[A_RATE])),
        "all_or_nothing": tuple(sorted(by_kind[ALL_OR_NOTHING])),
        "conditioning": tuple(sorted(by_kind[CONDITIONING])),
        "why_it_decides_the_verdicts":
            "the toxicity budget stops every rate, so whatever a rate achieved is spent by the "
            "time the horizon starts; an all-or-nothing effect is still in place at ten years. On "
            "this line the primary is dealt with by an all-or-nothing effect and the disease that "
            "kills is dealt with by rates, which is precisely the wrong way round for a durability "
            "question and is the reason the clearance arithmetic above is the one that matters.",
        "what_may_not_be_credited_a_kill": tuple(sorted(by_kind[CONDITIONING])),
        "the_local_radiation_case": "focused radiation to the primary is filed as all-or-nothing "
                                    "because it is given INSTEAD of the operation, as local "
                                    "treatment of one compartment; the same beam used to delay "
                                    "progression elsewhere would be a rate, and the two uses must "
                                    "not share a row.",
    }


def a_rate_cannot_be_credited_past_its_course(agent: str, horizon_days: float = 3650.0) -> dict:
    """What an agent still contributes at the horizon, by kind."""
    kind = EFFECT_KIND.get(agent)
    if kind is None:
        raise UnknownName(f"{agent!r} has no recorded kind of effect")
    if kind == CONDITIONING:
        return {"agent": agent, "kind": kind, "credited_at_the_horizon": 0.0,
                "why": "conditioning for another step is not therapy and carries no kill"}
    if kind == ALL_OR_NOTHING:
        return {"agent": agent, "kind": kind, "credited_at_the_horizon": 1.0,
                "why": "the compartment stays removed, so the effect is present at any horizon, "
                       "and what it does NOT do is touch any compartment it did not remove"}
    window, basis = _kill.TREATMENT_WINDOW.get(agent, (_kill.UNRETRIEVED, "not retrieved"))
    return {
        "agent": agent, "kind": kind,
        "window_days": None if window == _kill.UNRETRIEVED else window,
        "share_of_the_horizon_it_is_given_for":
            None if window == _kill.UNRETRIEVED else window[1] / horizon_days,
        "credited_at_the_horizon": 0.0,
        "why": "a rate buys a reduction in burden while it runs and nothing after it stops, so "
               "its contribution at the horizon is whatever logs it removed, held in the "
               "clearance arithmetic, and not a rate at all",
        "basis": basis,
    }


# ---------------------------------------------------------------------------------------------
# THE HORIZON, STATED WITH THE DOG'S OWN EXPECTED LIFE BESIDE IT
# ---------------------------------------------------------------------------------------------

AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH = (
    "RULED BY THE USER ON 2026-12-31, IN HIS OWN WORDS: 'no all of those hold, i believe these "
    "diseases are part of the reason why dogs dont live longer, so 10 years is an important "
    "hold', and then 'dont look at age as part of this, im saying that shouldnt be a factor in "
    "our search from the getgo'. THE REASONING IS A STATISTICAL POINT AND IT IS CORRECT. A "
    "population lifespan figure is built from dogs who died, and the dogs who died of this "
    "disease are inside it, so using that figure as a ceiling on what curing the disease is worth "
    "assumes the answer: remove the cancer deaths and the figure itself moves. This line is where "
    "that argument is strongest, because this tumour kills dogs that are young by the standards "
    "of their own breeds. So ten years means ten years ALIVE, no stratum is deprioritised for the "
    "age of its dogs, and no all-cause or age-based curve may bound the prize. What stays is "
    "treatment mortality and the toxicity budget, computed in the real animal, because the "
    "therapy cannot kill the patient."
)

WHAT_THIS_LINE_HAD_TO_CHANGE = (
    "Three places treated the dog's remaining years as a ceiling and now report them as a "
    "consequence instead: this horizon note, which argued that ten years is longer than the dog "
    "will live; the escape route named for natural lifespan, which is kept as a route the "
    "programme must survive rather than a bound on what it can win; and the site table's note "
    "that the ceiling is stated for all dogs. The arithmetic does not move, because nothing on "
    "this line ever multiplied a kill by a lifespan: the log requirement is a property of the "
    "burden and the growth rate, and the tail readout is a property of the course. That is why "
    "this line was the least exposed of the ten, and the exposure it did have was in the prose."
)

THE_HORIZON = {
    "asked_for": "ten or more years of durability, the user's standing standard across this "
                 "project, and settled on 2026-12-31 as ten years ALIVE rather than as a test "
                 "for cure that the dog need not live to see",
    "the_dog_this_line_treats": "median age 8.2 years at diagnosis, median weight 38 kg, in 90 "
                                "dogs of this disease who lived past a year (Culp 2014, PMID "
                                "25356715, doi 10.2460/javma.245.10.1141), and median 8.1 years "
                                "at 38.8 kg in the 309-dog trial",
    "why_it_matters": "it fixes what the arithmetic is asked to deliver. It is NOT a licence to "
                      "bound the prize by how long the dog would otherwise live: " +
                      AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH,
    "how_this_line_reports_it": "the arithmetic runs to ten years because that is what was asked "
                               "for, and the share still alive is reported at 1, 2, 3, 5 and 10 "
                               "years as a CONSEQUENCE of the programme, never as a ceiling on "
                               "it. The dog's age enters no gate, no stratum weighting and no "
                               "prize calculation on this line",
    "what_changed_and_why_it_moves_no_number": WHAT_THIS_LINE_HAD_TO_CHANGE,
}



def the_guards_with_no_production_caller() -> dict:
    """Which guards on this line are called only from tests, which is a guard that does nothing.

    A sibling line found its own entity-mismatch guard raising correctly, proven by two tests,
    and called from no production path at all. The distinction is not whether the guard works; it
    is whether anything consults it when the model runs.
    """
    return {
        "called_from_the_scoring_path": {
            "the pairing guard": "closure.propose() calls "
                                 "assert_the_mechanism_survives_the_escape before anything else, "
                                 "and propose() is the only way to record a closure",
            "the reading guard": "closure.propose() refuses any reading but the declared one",
            "the variant guard": "closure.propose() refuses a site the chosen operation does not "
                                 "create",
            "the response guard": "kill.net_effect_proportional raises on a response readout",
            "the compounding guard": "harms.whole_course_load raises on a per-course rate given a "
                                     "repeat count",
            "the partition guard": "sites and escapes check their marks cover every row exactly "
                                   "once, on import, through validate()",
        },
        "called_only_from_tests": {
            "harms.no_agent_with_its_own_measurement_carries_a_class_assumption":
                "nothing in the scoring path consults it, because no class assumption exists to "
                "consult it about. It stays as a test, and the honest label is that the defect "
                "is unreachable today rather than impossible.",
        },
        "the_rule": "a guard whose only caller is a test proves that it works and nothing more. "
                    "Every guard above that can be reached from the scoring path is called from "
                    "it, not beside it.",
    }


# ---------------------------------------------------------------------------------------------
# WHERE THE BACKBONE'S OWN EFFECT IS CREDITED, DECLARED RATHER THAN LEFT IMPLICIT
# ---------------------------------------------------------------------------------------------

THE_BACKBONE = {
    "what_it_is": "the amputation. Every effect size in this line's kill table is measured as "
                  "amputation PLUS an agent against amputation ALONE, so the comparator arm is "
                  "what every kill is subtracted from.",
    "the_trap": "the backbone's own effect is then credited to neither side. Its kill is zero by "
                "construction, because it is the baseline; and the growth bar comes from a "
                "different cohort, the time from deposits becoming visible to death, in which "
                "the amputation was never the variable. A sibling line found that attributing "
                "that effect to the drug rather than to the cohort moved its closed count and "
                "changed how far its result depended on kills adding up.",
    "declared": "this line credits the amputation's effect to the COHORT, not to any drug: the "
                "134-day median survival of 162 dogs amputated and given nothing else is used to "
                "DERIVE the starting burden, and the amputation is then carried as an "
                "all-or-nothing removal of one compartment with no kill rate at all.",
    "why": "the operation removes the primary outright and does not touch the disease elsewhere, "
           "which is what kills. Giving it a kill rate would credit it with an effect on "
           "compartments it never reached, and this line's credit rules already forbid that.",
    "the_other_reading": "credit the amputation with the difference between an untreated dog and "
                         "an amputated one. This line does NOT use it, and cannot: no untreated "
                         "cohort exists, because a dog with this tumour is euthanised for the "
                         "limb long before the disease kills it, so the comparison has no arm.",
    "what_changes_if_the_other_reading_is_taken": "the starting burden would no longer be derived "
                                                  "from the amputation-alone arm, and the growth "
                                                  "bar would have to come from the same cohort as "
                                                  "the kills, which it does not. Every figure in "
                                                  "bone.clearance would move.",
}

THE_EARLY_DETECTION_ASSUMPTION = {
    "what_it_buys": "the difference between the burden when a deposit first becomes visible and "
                    "the burden under early detection, which this line's own gates put at 8.26 "
                    "to 8.58 logs and 5.7 to 6.3 logs respectively",
    "logs": 8.42 - 6.0,
    "agreement": "a sibling line derived the same figure independently from its own imaging "
                 "floor and put screening at about two logs. Two lines, two derivations, the "
                 "same answer, which is worth more than either alone.",
    "the_limit": "about two logs is not nothing and it is not a closure either. The requirement "
                 "here is five to six logs, so earlier detection moves roughly a third of the "
                 "way and the rest has to come from treatment. Early detection is the user's "
                 "standing assumption on this line and is already inside every figure above; it "
                 "is not an additional lever to be counted twice.",
}


# ---------------------------------------------------------------------------------------------
# What satisfying the published condition is worth, before any agent is judged
# ---------------------------------------------------------------------------------------------

THE_PUBLISHED_CONDITION = (
    "EVERY TRIAL THIS LINE READS ENROLLS DOGS 'FREE OF GROSS METASTATIC DISEASE', and that "
    "phrase is the condition governing every number in the record. It is worth pricing before "
    "any agent is judged, because a condition satisfied by a detection threshold rather than by "
    "a treatment costs nothing to satisfy and may be worth more than the drug. On this line the "
    "compartment question that governs a soft-tissue sarcoma is answered in our favour by "
    "construction: an amputation takes the primary whole, so there is no margin to argue about "
    "and no fraction of tumours sitting where a surgeon cannot reach. What is left for the "
    "condition to decide is WHICH DOGS ARE ACTUALLY FREE OF SPREAD when it is satisfied."
)

# How leaky the condition is, measured rather than assumed.
BETTER_IMAGING_FINDS_MORE = (10, 66, "whole-body CT missed bone lesions that a metabolic scan "
                                     "found suspicious for spread in 10 of 66 dogs at staging")
WHEN_A_DEPOSIT_FIRST_SHOWS = (8.26, 8.58, "the burden at which a deposit is first visible, "
                                          "derived in bone.gates")


def what_the_condition_is_worth() -> dict:
    """The condition priced in logs and in dogs, before any agent's strength is considered."""
    burden = _gates.BURDEN_AT_START_UNDER_EARLY_DETECTION
    low, high = burden.low, burden.high
    visible_low, visible_high, _ = WHEN_A_DEPOSIT_FIRST_SHOWS
    found, screened, basis = BETTER_IMAGING_FINDS_MORE
    bought = ((visible_low + visible_high) / 2.0) - ((low + high) / 2.0)
    required = (low + high) / 2.0
    return {
        "the_condition": "free of gross metastatic disease at surgery",
        "what_it_buys_in_logs": bought,
        "what_the_requirement_is": required,
        "share_of_the_problem_the_condition_solves": bought / (bought + required),
        "and_it_costs_nothing": "this is bought by the imaging threshold and by the owner "
                                "presenting the dog, not by any treatment, which is why it is "
                                "priced first",
        "how_leaky_it_is": {
            "dogs_called_clear_who_are_not": f"{found} of {screened}",
            "share": found / screened,
            "basis": basis,
            "where_they_sit": "BONE, which is where the cells this programme leaves open sit. "
                              "The leak and the open cells are the same dogs: a dog with an "
                              "unseen bone deposit is enrolled as clear, carries a burden above "
                              "the derived one, and is at the site nothing in the blood reaches.",
        },
        "what_this_leaves_for_a_drug": (
            f"the condition is worth {bought:.2f} logs of a {bought + required:.2f} log problem, "
            f"so {100 * bought / (bought + required):.0f}% of it is solved before a drug is "
            f"given, and the adjuvant course has to find the remaining {required:.2f} logs. "
            "Carboplatin delivers 5.48 of them. That is the whole arithmetic of this disease in "
            "one line, and it says why the gap is small and why it has not closed: the easy "
            "logs were taken by detection and by the knife, and what is left is the part no "
            "drug in this catalogue quite reaches."),
        "the_method": THE_PUBLISHED_CONDITION,
    }


def the_kill_the_cure_fraction_implies(spread_logs: float = 4.73) -> dict:
    """Run the arithmetic backwards: what log kill does the measured cured share require?

    Every other derivation on this line starts from a delay and predicts a cured share. A delay
    is holding evidence (bone.readout), so that direction asserts clearance from evidence that
    cannot support it. This direction starts from the one quantity an arrest cannot produce --
    the share of dogs still free of disease long after the last dose -- and asks what kill it
    takes. It needs no readout judgement at all, because it never touches a median.
    """
    from . import calibration as cb, readout as rd
    free = [a for a in cb.ANCHORS if a.readout == cb.FREE_OF_DISEASE]
    anchor = max(free, key=lambda a: (a.day, a.dogs))
    lo, hi = cb.interval_for(anchor)

    def share_at(logs: float) -> float:
        return the_share_of_dogs_this_predicts(logs, spread_logs)["share_of_dogs_cleared"]

    def invert(target: float) -> float:
        a, b = 0.0, 20.0
        for _ in range(200):
            m = (a + b) / 2.0
            if share_at(m) < target:
                a = m
            else:
                b = m
        return (a + b) / 2.0

    return {
        "measured_share_free_of_disease": anchor.share,
        "at_day": anchor.day,
        "in_dogs": anchor.dogs,
        "course_length_days": (105, 126),
        "course_lengths_after_the_last_dose": anchor.day / COURSE_LENGTH_DAYS[1],
        "implied_log_kill": invert(anchor.share),
        "implied_log_kill_interval": (invert(lo), invert(hi)),
        "basis": rd.CLEARING_EVIDENCE,
        "why_this_direction": WHY_RUN_IT_BACKWARDS,
        "source": anchor.source,
    }


WHY_RUN_IT_BACKWARDS = (
    "THE QUANTITY THAT IS CLEARING EVIDENCE IS THE OUTPUT OF EVERY OTHER DERIVATION HERE AND THE "
    "INPUT OF NONE. A delay-derived kill predicts a cured share, and the cured share is then used "
    "to check it -- but the delay is holding evidence, so that chain asserts clearance from a "
    "median. Inverting it uses the cured share as the input, where it is the only measured thing "
    "on this line an arrest cannot imitate, and the delays become a cross-check instead of a "
    "foundation. The burden spread is still needed and still comes from the SHAPE of a relapse "
    "curve rather than from any median, so the inversion does not smuggle a delay back in."
)


def the_clearing_ledger() -> dict:
    """What the line requires in logs, what it can assert from clearing evidence, and the gap."""
    from . import readout as rd
    inv = the_kill_the_cure_fraction_implies()
    cond = what_the_condition_is_worth()
    # what_the_requirement_is IS ALREADY NET OF THE CONDITION: the condition's 2.42 logs are part
    # of the 8.42-log total and 6.00 is what is left after them. Subtracting them again would
    # charge early detection twice, which is the error this line's own record warns about, and a
    # first version of this function did exactly that and reported a 1.03-log gap instead of 3.45.
    left = float(cond["what_the_requirement_is"])
    assert isinstance(cond["what_this_leaves_for_a_drug"], str), (
        "that field is prose; if it becomes a number, read it here instead of the requirement")
    have = inv["implied_log_kill"]
    lo, hi = inv["implied_log_kill_interval"]
    return {
        "logs_required_of_the_adjuvant_course": left,
        "logs_clearing_evidence_supports": have,
        "its_interval": (lo, hi),
        "the_gap": left - have,
        "the_gap_as_a_fold": 10.0 ** (left - have),
        "the_gap_at_the_generous_end": left - hi,
        "where_the_clearing_number_comes_from": inv["source"],
        "what_may_carry_it": rd.MAY_SUPPORT_CLEARING,
        "what_may_not": len(rd.MAY_SUPPORT_HOLDING_ONLY),
        "the_finding": (
            "THE REQUIREMENT IS STATED IN LOGS AND ONLY ONE MEASURED QUANTITY ON THIS LINE IS "
            "ENTITLED TO PRODUCE A LOG. Every per-agent figure in the catalogue derives from a "
            "median delay, which an arrest produces as readily as a kill, so none of them may "
            "stand behind a clearing claim. The single quantity that may -- the share of dogs "
            "free of disease nearly six course-lengths after the last dose -- implies about "
            "2.6 logs for the whole course, against a requirement of about 6. The shortfall is "
            "not a cell that is hard to reach; it is roughly a thousandfold of burden for which "
            "no clearing evidence exists in this disease at all."),
    }


COURSE_LENGTH_DAYS = (105.0, 126.0)
"""How long the adjuvant course runs: four to six doses three weeks apart, 15 to 18 weeks.

Declared once here because two things divide by it -- how many course lengths the measured tail
sits past the last dose, and when the residual regrows to a detectable size -- and a figure two
callers share must not be written twice.
"""

THE_BAR_IS_REMOVAL_NOT_TIME = (
    "RESET BY THE USER ON 2026-12-31, IN HIS OWN WORDS: 'you are thinking statistics, im "
    "thinking if you remove that as a failure mode, and start introducing anti aging things, 20+ "
    "is probably much more possible right', and then 'ok so anchor everything on that'. THE "
    "STANDARD IS NO LONGER TEN YEARS ALIVE. It is that the disease is removed as a failure mode, "
    "permanently, with the dog surviving the treatment. The years the dog then lives belong to "
    "the ageing side of the problem rather than to this search, because removing a cause of death "
    "and lowering the rate of ageing compound rather than add. Two consequences bite here. "
    "HOLDING EARNS NOTHING AT ALL: a programme that beats the tumour while it is being given "
    "scores zero under this bar, so this line's per-horizon holding result stops being a "
    "shortfall and becomes irrelevant. And DURABILITY IS JUDGED BY WHETHER THE TUMOUR CAN COME "
    "BACK rather than by how long a dog was watched, which is what the tail readout measures and "
    "what a median cannot."
)

WHAT_A_CLOSURE_MUST_NOW_SHOW = (
    "Two things, and this line has one of them. GONE BY A RECORDED DAY: the burden driven below "
    "one cell at a stated day inside the dosing window. STILL GONE LONG AFTER THE DOSING STOPPED: "
    "a share free of disease many course lengths after the last dose. The second is this line's "
    "tail readout and it is measured. The first this line CANNOT show, and the reason is the "
    "arithmetic rather than a missing measurement: the credited clearing kill leaves a residual "
    "above one cell in the median dog, so no extinction day exists for that dog at all. It exists "
    "only in the share of dogs the measured tail counts."
)


def is_there_a_day_the_last_cell_is_gone() -> dict:
    """Under the new bar this replaces the holding question. Computed, not asserted.

    The honest answer on this line is NO for the median dog, and the figure that says so is the
    same gap the clearing ledger reports. The useful part is what the residual then predicts,
    because that is falsifiable against a cohort whose median was not used to derive it.
    """
    ledger = the_clearing_ledger()
    required = ledger["logs_required_of_the_adjuvant_course"]
    credited = ledger["logs_clearing_evidence_supports"]
    residual_logs = required - credited
    detectable = _gates.BURDEN_AT_START_UNDER_EARLY_DETECTION
    growth = _gates.growth_bar_per_stratum()["one_rate_for_every_dog"]
    midpoint = (detectable.low + detectable.high) / 2.0
    logs_to_regrow = midpoint - residual_logs
    days_to_detection = logs_to_regrow * math.log(10.0) / growth
    course = COURSE_LENGTH_DAYS
    measured_relapse = 180.0
    window = (measured_relapse - course[1], measured_relapse - course[0])
    return {
        "a_day_exists_for_the_median_dog": residual_logs <= 0.0,
        "residual_after_the_course_logs": residual_logs,
        "residual_after_the_course_cells": 10.0 ** residual_logs,
        "in_what_share_of_dogs_a_day_does_exist": the_kill_the_cure_fraction_implies()[
            "measured_share_free_of_disease"],
        "and_that_share_is_measured_not_modelled": "it is the tail itself: dogs free of disease "
                                                  "at 730 days, which is the only place on this "
                                                  "line where an extinction day is evidenced",
        "predicted_days_from_the_end_of_the_course_to_a_detectable_relapse": days_to_detection,
        "measured_days_from_the_last_dose_to_the_median_relapse": window,
        "the_prediction_lands_in_the_measured_window": window[0] <= days_to_detection <= window[1],
        "how_independent_this_check_is": "PARTIALLY. The 2.55 logs come from the cured share at "
                                        "730 days and from the burden SPREAD, and the spread was "
                                        "derived from the shape of one relapse curve, so a "
                                        "relapse curve is upstream of the prediction. What is "
                                        "NOT upstream is the 180-day median of the other trial's "
                                        "standard arm, which is the figure the prediction is "
                                        "tested against. So this is a check across cohorts with "
                                        "one shared class of input, not an independent "
                                        "derivation, and it is reported at that strength.",
        "what_it_would_take_to_falsify_it": "a treated cohort whose median relapse falls much "
                                           "later than about ten weeks after its last dose "
                                           "without a larger cured share to go with it, which "
                                           "would mean the residual is smaller than 3.45 logs "
                                           "and the kill larger than the tail supports.",
    }
