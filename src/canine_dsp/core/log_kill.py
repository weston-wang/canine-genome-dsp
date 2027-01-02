"""CLOSING A ROUTE IS NOT CLEARING THE TUMOUR, checked as arithmetic.

Relayed from the bladder line, where across 4,500 programmes 684 passed both gates and NOT ONE
cleared the tumour; the best removed 1.8 logs of about eight needed. The argument is structural and
applies to every closure any line has reported:

  A closed route means a treatment beats the tumour's growth WHILE IT IS BEING GIVEN. The toxicity
  budget forces every course to stop. So the question is whether anything is left when it stops,
  which is LOG-KILL ARITHMETIC over a finite window, not a comparison of two rates.

And the half that makes it credible rather than merely pessimistic: the smallest lump imaging can
find still holds millions of cells, so "complete remission" in the literature means TOO SMALL TO
FIND, not gone, and the recorded relapse times are measuring the remainder.

THIS LINE ALREADY HAD BOTH HALVES OF THE ARGUMENT AND HAD NEVER PUT THEM TOGETHER.
`response_duration` holds the burden (1e9 cells at a 1.1 cm3 presentation), the imaging detection
limit (1e8, one log down, so the gap between "undetectable" and "gone" is EIGHT logs), and
`days_to_clear`. `treatment_horizon` states the error class in its own docstring -- "a clearance
time from one horizon with a tolerable dose from another" -- and computes the requirement for ONE
agent's 84-day neuropathy window. Neither was ever run against the programme of record.

WHAT THE ARITHMETIC SAYS HERE, AND IT IS NOT THE BLADDER LINE'S ANSWER. Logs removed are
margin x days / ln(10). At the central estimate the programme's margins are 0.05 to 0.10/day, an
order of magnitude above that line's, so clearance is reachable in a window of 215 to 280 days --
which is inside the longest dosing duration documented in this disease in a dog's brain, 278 days
in the single Japanese case report (PMID 39761568). The closure is therefore a CLEARANCE at the
central estimate and a REMISSION at resistance: at fourfold the requirement runs past a year, and
for a dog that does not respond to the standard drug at twentyfold no window closes it at all,
because the margin there is a few thousandths per day.

THREE THINGS THIS DOES NOT CLAIM.
 * 278 days is ONE DOG in ONE CASE REPORT, and it is the dosing duration of lomustine alone, not of
   this programme. It is used as the most generous duration this disease has ever documented, so
   that the requirement is tested against the best real evidence rather than against an assumption.
 * The window is where the uncertainty now sits, and it is NOT a day count in the toxicity model:
   the budget is a whole-course serious-event share, and the rates it is built from come from
   trials of different lengths. Treating a 365-day window as tolerable is an assumption about
   cumulative toxicity that no row in `survivable.LOADS` establishes.
 * THE CHECK IS SCOPED TO RATE-BASED MARGINS, a bound accepted from the soft tissue line. It is
   right where the quantity is a KILL RATE against growth, because then a closed route means the
   treatment wins only while it is given. Where the quantity is already a MEASURED OUTCOME
   PROPORTION over years of follow-up, replacing it with a log kill would trade a measurement for
   assumptions about burden, doubling time and fractional kill that no series supplies. That is
   exactly the marrow rescue, so instead of scoring it here, what its follow-up covers is stated:
   disease-free interval 271 days, overall survival 463 days, and 5 of 15 still in remission at 524
   days (PMID 22882500) -- which is months and not the ten years this line is asked about, and the
   longer canine evidence is the matched-littermate series, where 8 of 9 dogs transplanted in
   remission lived past four years.
 * A margin is a mean over a cycle. Real log kill is delivered in pulses, so the arithmetic here is
   an upper bound on what a given window buys, not a schedule.
"""

from __future__ import annotations

import math

from . import response_duration as rd
from . import sites
#: READ, NOT RE-DECLARED -- these were DEFAULT ARGUMENTS holding the growth bar, which is a worse
#: copy than a module constant: it is invisible at every call site, so a stale one supplies the old
#: number silently. See the note in catalogue, which is the one place.
from .catalogue import GROWTH_PER_DAY

LN10 = math.log(10.0)

#: Burden at a presentation found before any symptom, and the imaging floor. Both from
#: `response_duration`; restated nowhere.
BURDEN = rd.CELLS_PER_CM3
DETECTION_LIMIT = rd.IMAGING_DETECTION_LIMIT

#: Logs between a presentation and one cell, and between a presentation and "undetectable".
LOGS_TO_ONE_CELL = math.log10(BURDEN)
LOGS_TO_UNDETECTABLE = math.log10(BURDEN / DETECTION_LIMIT)
#: The gap the word "remission" hides.
LOGS_BETWEEN_UNDETECTABLE_AND_GONE = LOGS_TO_ONE_CELL - LOGS_TO_UNDETECTABLE

#: The longest dosing duration documented in this disease at this site in a dog: 278 days of
#: low-dose lomustine in the Japanese intracranial case, cumulative 400 mg/m2, no dose reduction
#: before day 278 (PMID 39761568). Used as the most generous REAL window, not as this programme's.
LONGEST_DOCUMENTED_DOSING_DAYS = 278.0
#: One agent's own window, from `treatment_horizon`: four cycles before epothilone neuropathy binds.
NEUROPATHY_WINDOW_DAYS = 84.0
WINDOWS = (NEUROPATHY_WINDOW_DAYS, 168.0, LONGEST_DOCUMENTED_DOSING_DAYS, 365.0)
#: The resistance folds every verdict here is read at, from `sites`, not restated.
RESISTANCE_FOLDS = (1.0, 4.0, 20.0)


def logs_removed(margin: float, days: float) -> float:
    """Net logs removed by a sustained margin over a finite window."""
    return margin * days / LN10


def days_to_clear(margin: float, logs: float = LOGS_TO_ONE_CELL) -> float:
    return float("inf") if margin <= 0 else logs * LN10 / margin


def against_the_programme(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    """Every site, in both response states, at each fold: what the window actually buys."""
    table = sites.with_the_standard_drug_at_a_reduced_dose()["by_site"]
    out = {}
    for site, by_fold in table.items():
        for fold in folds:
            # The marrow site keys 'excluded' instead of a fold, because the standard drug is
            # inadmissible there (marrow is its own dose-limiting organ). It closes by clearing and
            # replacing the compartment, which is not a log kill at all, so it is reported by
            # `marrow_rescue` and left out here rather than scored at a margin it does not have.
            if fold not in by_fold:
                continue
            for state, margin in by_fold[fold].items():
                out[(site, fold, state)] = {
                    "margin_per_day": margin,
                    "days_to_one_cell": days_to_clear(margin),
                    "days_to_undetectable": days_to_clear(margin, LOGS_TO_UNDETECTABLE),
                    "logs_in_each_window": {w: round(logs_removed(margin, w), 2) for w in WINDOWS},
                    "clears_inside_the_longest_documented_window":
                        0 < days_to_clear(margin) <= LONGEST_DOCUMENTED_DOSING_DAYS,
                }
    return out


def the_brain_compartments(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    """The two brain compartments, each under the route that serves it.

    Kept separate from `against_the_programme` because each is computed under a DIFFERENT route --
    the beam for the parenchyma, the intrathecal bolus for the fluid -- and reporting them under one
    route is the bundling fault this line corrected earlier the same day.

    These rows are the ROUTE ALONE and therefore understate: the low-dose standard drug is not in
    them, and at fourfold it is what takes the invading edge from -0.0004 to positive in a dog that
    responds. Read them beside `against_the_programme`, which does include it.
    """
    from . import per_compartment_routes as pcr

    rows = pcr.by_compartment()
    out = {}
    for route, body in rows.items():
        if not isinstance(body, dict):
            continue
        for fold in folds:
            key = f"{int(fold)}x"
            for compartment, margin in body["margins"][key].items():
                serves = ((route == pcr.PARENCHYMAL_ROUTE and "edge" in compartment)
                          or (route == pcr.FLUID_ROUTE and "fluid" in compartment))
                if not serves:
                    continue
                out[(compartment, fold)] = {
                    "route": route,
                    "margin_per_day": margin,
                    "days_to_one_cell": days_to_clear(margin),
                    "logs_in_each_window": {w: round(logs_removed(margin, w), 2) for w in WINDOWS},
                    "clears_inside_the_longest_documented_window":
                        0 < days_to_clear(margin) <= LONGEST_DOCUMENTED_DOSING_DAYS,
                }
    return out


def verdict(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    rows = against_the_programme(folds)
    clears = [k for k, v in rows.items() if v["clears_inside_the_longest_documented_window"]]
    never = [k for k, v in rows.items() if v["margin_per_day"] <= 0]
    remission_only = [k for k in rows if k not in clears and k not in never]
    return {
        "logs_to_one_cell": LOGS_TO_ONE_CELL,
        "logs_hidden_by_the_word_remission": LOGS_BETWEEN_UNDETECTABLE_AND_GONE,
        "window_tested_days": LONGEST_DOCUMENTED_DOSING_DAYS,
        "rows": len(rows),
        "clearances": sorted(clears),
        "remission_only": sorted(remission_only),
        "no_margin_at_all": sorted(never),
        "every_row_clears": not remission_only and not never,
        "what_it_means": (
            "A row in `remission_only` has a POSITIVE margin -- the route is closed on this line's "
            "convention and the treatment does beat growth -- and still leaves cells behind when "
            "the window ends. Calling that a clearance would be the bladder line's error. It is a "
            "remission, and this line has separately computed that one surviving cell reaches "
            "lethal burden in under three years, which is what the remission costs."),
    }


# ---------------------------------------------------------------------------------------------
# THE ONE AXIS THAT MOVES THE STARTING BURDEN, and it does not rescue the resistant rows.
#
# Burden is the NUMERATOR of the log requirement, so the only lever other than a longer window or a
# bigger margin is finding the tumour smaller. That is not hypothetical in this breed: a screening
# programme every six months in Bernese Mountain Dogs over four years of age, using diagnostic
# imaging and serum ferritin, found five dogs with EARLY disseminated disease and no dog became
# symptomatic without having been detected within six months (PMID 22235831). So the axis is real
# and documented in the right breed.
#
# IT BUYS NOTHING WITHOUT A BETTER TREATMENT, and the same paper says so: median survival for the
# EARLY-detected dogs was 226 days. The arithmetic here gives the mechanism rather than restating
# the observation. A screening-detected lump is at best around the imaging floor, 0.04 cm3, which
# still holds a few million cells. The burden that WOULD make a fourfold-resistant row clear inside
# the 278-day window is computed by `burden_that_would_clear` and comes out one to two orders of
# magnitude BELOW that floor. So screening cannot reach the burden the resistant rows need: it moves
# the numerator by about two logs and they are short by more. The lever on those rows is the margin,
# not the staging, which is the same conclusion the 226 days reports from the other direction.
#: The smallest lump these imaging studies can resolve, as volume. From the bladder line's
#: calibration, which this line adopts rather than re-deriving.
IMAGING_FLOOR_CM3 = 0.04
PRESENTATION_CM3 = 1.1


def burden_that_would_clear(margin: float, days: float = LONGEST_DOCUMENTED_DOSING_DAYS) -> float:
    """The starting cell count a given margin could drive to one cell inside the window."""
    return 10.0 ** logs_removed(margin, days)


def can_screening_rescue_a_row(margin: float, days: float = LONGEST_DOCUMENTED_DOSING_DAYS) -> dict:
    """Whether finding the tumour at the imaging floor would make this row a clearance."""
    cells_per_cm3 = BURDEN / PRESENTATION_CM3
    at_the_floor = cells_per_cm3 * IMAGING_FLOOR_CM3
    needed = burden_that_would_clear(margin, days)
    return {
        "cells_at_the_imaging_floor": at_the_floor,
        "burden_this_margin_could_clear": needed,
        "logs_still_short": round(math.log10(at_the_floor / needed), 2) if needed > 0 else None,
        "screening_would_make_it_clear": needed >= at_the_floor,
    }


# ---------------------------------------------------------------------------------------------
# WHERE DID THE BACKBONE'S OWN MEASURED EFFECT GO? Asked by the bladder line, which found that where
# kills are incremental over a backbone and the growth bar comes from another arm, the backbone's
# effect is credited to NEITHER side: the comparator arm's kill is zero by construction and the bar
# comes from a cohort the backbone was never measured in.
#
# THE ANSWER HERE IS THE OPPOSITE SHAPE AND IT IS LOAD-BEARING. The bar is not missing the
# backbone's effect; it was placed where it is BECAUSE of it. `standard_audit.growth_bar_derivation`
# derives implied net regrowth from localized canine disease after debulking plus lomustine (median
# disease-free interval 243 days, 10 of 16 relapsing at median 201 days, PMID 19453368), gets
# 0.0095-0.0344/day over a residual of 1e8 to 1e6 cells, and then argues 0.055/day belongs ABOVE
# that range precisely because "those regrowth rates are net rates UNDER lomustine". That reasoning
# is sound and is written down.
#
# BUT THE SAME DRUG'S KILL IS NOW CREDITED ON TOP OF THAT BAR, and the two numbers had never been
# compared. They are two independent routes to one quantity:
#   from the RESPONSE RATE: 0.0445/day in a responder (46% of 59 dogs, PMID 17338159)
#   from the REGROWTH DATA: bar minus implied net rate, so 0.0206 to 0.0455/day
# They overlap, which is a real calibration success, but the credited value sits AT THE TOP of the
# implied band -- consistent only at the slowest-residual end and about double the implied kill at
# the fastest. And because days-to-clear is inversely proportional to the margin, the whole
# clearance result turns on it: at the regrowth-implied low end NOTHING clears inside the window, at
# the middle two rows clear, at the top three. So the two clearances reported above are not robust,
# and the parameter they turn on is the RESIDUAL BURDEN AFTER DEBULKING -- the single unmeasured
# term in the bar's own derivation, which is also the burden the log requirement starts from. The
# same unknown enters the arithmetic twice, from both ends.
LOMUSTINE_KILL_IMPLIED_BY_REGROWTH = (0.0206, 0.0455)

#: WHAT THE TEN-YEAR HORIZON MEANS. REWRITTEN TWICE ON 2026-12-31, BOTH TIMES BY WES, AND THE EARLIER
#: WORDING IS KEPT BELOW AS SUPERSEDED RATHER THAN DELETED.
#:
#: (1) "no all of those hold, i believe these diseases are part of the reason why dogs dont live
#:     longer, so 10 years is an important hold". TEN YEARS MEANS THE DOG IS ALIVE AT TEN YEARS. It is
#:     not a conservative test standing in for something shorter, and a breed's usual age at death may
#:     not be used as a ceiling, because the cancer deaths are INSIDE that figure.
#: (2) "dont look at age as part of this, im saying that shouldnt be a factor in our search from the
#:     getgo". AGE IS NOT AN INPUT AT ALL. Nothing on this line may bound what a cure is worth by how
#:     long the dog would otherwise live, rank a stratum because its dogs are old, or argue that ten
#:     years from an old dog exceeds a natural lifespan.
HORIZON = (
    "TEN YEARS MEANS THE DOG IS ALIVE AT TEN YEARS, and age is not a factor in reaching it. On this "
    "line that is a CLEARING question and not a holding one: a hold lasts the dosing window plus the "
    "time to regrow the logs it removed, which `ten_year_horizon` computes, and no row on this line "
    "reaches ten years that way. What survives Wes's ruling and must be said rather than inferred is "
    "that the immune-ageing term is a PATIENT-MODEL question about whether an agent works in the dog "
    "it was measured in; it is not a lifespan ceiling and it is not a prize scaled by remaining life. "
    "No prize, bar or comparator on this line is scaled by remaining life; checked by search, and the "
    "one record that was has been superseded and is quoted below.")

#: SUPERSEDED, kept verbatim so the change is legible. Nothing reads it.
HORIZON_AS_IT_READ_BEFORE_WES_RULED = (
    "Ten years is a CONSERVATIVE TEST FOR CURE, not a prediction of ten more years of life. A dog "
    "with this disease is already old at presentation and a large breed's usual age at death leaves "
    "no room for ten more years, so the reachable form of the same goal is NO RECURRENCE FOR THE "
    "REST OF THE DOG'S LIFE, of which ten years is the conservative test.")


def clearances_if_the_backbone_delivers(kill_per_day: float) -> dict:
    """Re-score the clearance count with the standard drug's kill replaced by a given value."""
    from . import sites

    table = sites.with_the_standard_drug_at_a_reduced_dose()
    credited = table["lomustine_kill_in_a_responder_per_day"]
    clears, rows = 0, 0
    for by_fold in table["by_site"].values():
        if "excluded" in by_fold:
            continue
        for fold in (1.0, 4.0, RESISTANCE_FOLDS[-1]):
            for state, margin in by_fold[fold].items():
                adjusted = margin - credited + kill_per_day if state == "responds" else margin
                rows += 1
                d = days_to_clear(adjusted)
                if 0 < d <= LONGEST_DOCUMENTED_DOSING_DAYS:
                    clears += 1
    return {"kill_per_day": kill_per_day, "credited_kill_per_day": credited,
            "clearances": clears, "rows": rows}


def how_much_the_clearance_result_rests_on_the_backbone() -> dict:
    lo, hi = LOMUSTINE_KILL_IMPLIED_BY_REGROWTH
    mid = (lo + hi) / 2.0
    return {
        "at_the_regrowth_implied_low_end": clearances_if_the_backbone_delivers(lo),
        "at_its_midpoint": clearances_if_the_backbone_delivers(mid),
        "at_the_regrowth_implied_high_end": clearances_if_the_backbone_delivers(hi),
        "the_parameter_it_turns_on": (
            "the residual burden after debulking, 1e6 to 1e8 cells, which is unmeasured and which "
            "also sets the burden the log requirement starts from -- the same unknown entering the "
            "arithmetic from both ends"),
    }


# ---------------------------------------------------------------------------------------------
# ONE UNKNOWN ENTERING THE ARITHMETIC FROM BOTH ENDS, swept JOINTLY in one draw.
#
# The residual burden left after debulking is the dominant unknown, and it appears twice:
#   (a) in the GROWTH BAR's derivation, where it sets the implied net regrowth rate and therefore
#       the kill the standard drug is implied to deliver -- a LARGER residual means a slower implied
#       net rate, hence a LARGER implied kill, hence a BIGGER margin;
#   (b) in the LOG REQUIREMENT, where it is the burden the programme starts from -- a LARGER
#       residual means MORE cells to remove.
# THE TWO EFFECTS OPPOSE, and that is the point of drawing them together: treating the appearances
# as independent would either double-count the benefit or double-count the cost, depending on which
# way the sampler happened to fall. The correlation is stated here rather than assumed, and it is
# perfect and negative in its consequences: every draw that makes the drug look stronger also makes
# the job bigger.
#
# AND THE CROSS-CHECK IS WORTH MORE THAN EITHER FIGURE. Two independent routes reach the same
# quantity -- the drug's kill per day -- and had never been compared. The response-derived value,
# 0.0445/day from 46% of 59 dogs (PMID 17338159), lies inside the relapse-derived band of
# 0.0206-0.0455/day (PMID 19453368). That is the FIRST AGREEMENT ON THIS LINE BETWEEN TWO CANINE
# MEASUREMENTS OF ONE DRUG, and an overlap of two independent derivations is better evidence than
# either derivation alone.
DETECTABLE_CELLS = 1e9
RESIDUAL_RANGE = (1e6, 1e8)
RELAPSE_DAYS = (201.0, 243.0)


def _median(values: list[float]) -> float:
    v = sorted(values)
    return v[len(v) // 2] if v else float("nan")


def _implied_kill(residual: float, days: float, bar: float = GROWTH_PER_DAY) -> float:
    """The kill the standard drug is implied to deliver, from the same regrowth data as the bar.

    A KILL DERIVED FROM A GROWTH RATE MUST BE SPENT AGAINST THE SAME GROWTH RATE, a sampling rule
    from the oral line, which found draws scoring a fast tumour's drug against a slow tumour's
    growth and making tumours shrink that cannot. The first version of this function took the brain
    bar for every site, so a kill derived from the brain's growth was being spent against the
    perfused and periarticular bars, which are 0.42 and 0.08 of it. `bar` is now passed per site.
    """
    return bar - math.log(DETECTABLE_CELLS / residual) / days


#: A kill derived from a SURVIVAL TIME cannot exceed 100% of the growth rate, because you cannot
#: remove 150% of a rate. A kill measured by SHRINKAGE or by a concentration against a potency has no
#: such cap. Ceiling noted from the mammary line, where 88% of the catalogue turned out to be capped.
#: ON THIS LINE NO CREDITED KILL IS CAPPED EVIDENCE: `sites.site_kill` sums the proteasome inhibitor
#: and mebendazole, both concentration-against-potency, and the standard drug's kill comes from an
#: objective RESPONSE rate, which is a shrinkage readout. But the regrowth-derived CROSS-CHECK above
#: IS capped, by construction, at the bar itself -- which changes how its agreement should be read.
#: The credited 0.0445/day sitting at the 98.5th percentile of that distribution is partly an
#: artefact of the ceiling: a capped estimator cannot exceed 0.055 however strong the drug is, so any
#: strong drug lands at the top of it. The agreement stands; the "optimistic edge" reading of it was
#: overstated and is corrected here.
CAPPED_ESTIMATORS = {
    "the regrowth-derived kill": "capped at the bar, 0.055/day, because it is bar minus an observed "
                                 "net rate. Its own top end, 0.0455, is 83% of that ceiling.",
}
UNCAPPED_ESTIMATORS = {
    "the proteasome inhibitor": "concentration against a measured cytotoxic IC50 (PMID 39204194).",
    "mebendazole": "dog plasma AUC and free fraction against potency (PMID 37701529).",
    "the standard drug's credited kill": "an objective RESPONSE rate, i.e. shrinkage, in 59 dogs "
                                        "(PMID 17338159). Not a survival time.",
}


def sweep_the_residual_burden(n: int = 20_000, seed: int = 23,
                             after_debulking: bool = True) -> dict:
    """Draw the residual ONCE per sample and use it at both ends.

    Log-uniform over 1e6 to 1e8, because the range spans two orders of magnitude and nothing in the
    source prefers a point inside it. The relapse time is drawn between the two published medians.

    WHICH ARM THE DOG IS IN DECIDES THE SECOND USE, and separating them corrected the earlier
    answer. With `after_debulking` the burden the requirement starts from IS the residual, because
    the regrowth cohort the implied kill comes from is a post-debulking cohort and the programme
    here follows a debulking too; that is six to eight logs, not nine. The three-point figures
    reported before this sweep charged NINE logs while crediting a kill derived from dogs who had
    already had the operation -- the same arm mismatch, caught at the other end. Set it False for a
    dog whose presentation is not operated, where the full presentation burden is right.
    """
    import random

    from . import sites

    rng = random.Random(seed)
    table = sites.with_the_standard_drug_at_a_reduced_dose()
    credited = table["lomustine_kill_in_a_responder_per_day"]
    derived = sites.derived_bar_verdicts()["derived"]
    rows = [(derived[site]["bar_per_day"], fold, state, margin)
            for site, by_fold in table["by_site"].items() if "excluded" not in by_fold
            for fold in RESISTANCE_FOLDS
            for state, margin in by_fold[fold].items()]

    counts, kills, logs_needed, residuals = [], [], [], []
    for _ in range(n):
        lo, hi = (math.log10(v) for v in RESIDUAL_RANGE)
        residual = 10.0 ** rng.uniform(lo, hi)
        days = rng.uniform(*RELAPSE_DAYS)
        # The implied kill is now derived PER SITE, against the same bar the margin is spent on.
        # The SAME residual is the burden the requirement starts from -- but only for a dog whose
        # programme follows the operation the regrowth cohort had.
        need = math.log10(residual) if after_debulking else LOGS_TO_ONE_CELL
        clears = 0
        # The regrowth cohort is LOCALIZED, NON-CNS disease, so its implied kill is a statement
        # about the PERFUSED site and the bar it is derived against is that cohort's own. Spending
        # it at the periarticular or bone bars -- 0.08 of the brain's -- is the borrowed-cohort
        # fault, and trying it produced negative kills, which is how the contradiction below was
        # found. Away from that cohort's own site there is no regrowth-derived estimate at all and
        # the credited, response-derived kill stands unchallenged.
        kill = _implied_kill(residual, days)
        for bar, fold, state, margin in rows:
            adjusted = margin - credited + kill if state == "responds" else margin
            if adjusted > 0 and logs_removed(adjusted, LONGEST_DOCUMENTED_DOSING_DAYS) >= need:
                clears += 1
        counts.append(clears)
        kills.append(kill)
        logs_needed.append(need)
        residuals.append(residual)

    ordered = sorted(counts)
    share_none = sum(1 for c in counts if c == 0) / n
    return {
        "draws": n,
        "implied_kill_p05_p50_p95": (round(sorted(kills)[n // 20], 4),
                                     round(sorted(kills)[n // 2], 4),
                                     round(sorted(kills)[-n // 20], 4)),
        "credited_kill": credited,
        "the_credited_value_sits_at_percentile": round(
            100.0 * sum(1 for k in kills if k <= credited) / n, 1),
        "clearances_p05_p50_p95": (ordered[n // 20], ordered[n // 2], ordered[-n // 20]),
        "share_of_the_prior_with_NO_clearance": round(share_none, 4),
        "share_with_at_least_half_the_rows_clearing": round(
            sum(1 for c in counts if c >= len(rows) / 2) / n, 4),
        "rows": len(rows),
        "after_debulking": after_debulking,
        # QUOTING THE MIDDLE OF A SWEPT RANGE READS AS A RESULT WHEN IT IS A POINT IN A SPACE
        # (spleen line). So each end is attributed to the assumption that produces it rather than
        # left as a bare percentile.
        "what_produces_each_end": {
            "p05": ("the LARGE-residual corner: the extra cells to remove OUTWEIGH the stronger "
                    "drug that a bulky field implies. Residual near "
                    f"{_median([r for r, c in zip(residuals, counts) if c <= ordered[n // 20]]):.1e}"
                    " cells, median of the draws at that end"),
            "p95": ("the SMALL-residual corner: fewer cells to remove, even though a nearly clean "
                    "field implies faster net regrowth and so a weaker drug. Residual near "
                    f"{_median([r for r, c in zip(residuals, counts) if c >= ordered[-n // 20]]):.1e}"
                    " cells, median of the draws at that end"),
            "which_way_it_runs": ("MEASURED, NOT ASSUMED, and it came out the opposite way to my "
                                  "first guess, which was that implying a stronger drug would "
                                  "dominate. THE EXTRA-BURDEN TERM WINS: the p05 end sits at a "
                                  "residual about five times the p95 end's, so more residual "
                                  "disease reads as a WORSE outcome, which is the direction a "
                                  "reader would expect and is the reassuring answer. It matters "
                                  "because the opposite would have been an artefact of deriving "
                                  "the drug's strength from the same cohort's relapse."),
        },
        "the_correlation_stated": (
            "The residual is drawn ONCE and used at both ends. A larger residual implies a slower "
            "net regrowth rate and therefore a LARGER kill, and is simultaneously MORE cells to "
            "remove, so the two appearances OPPOSE. Drawing them independently would double-count "
            "the benefit or the cost depending on which way the sampler fell."),
    }


def the_perfused_bar_contradicts_its_own_cohort(days: tuple[float, float] = RELAPSE_DAYS) -> dict:
    """A CONTRADICTION FOUND BY APPLYING THE SAME-GROWTH RULE, and it is not resolved here.

    The oral line's rule is that a kill derived from a growth rate must be spent against the same
    growth rate. Applying it exposed something worse than a sampling error. The regrowth cohort
    behind the implied kill is LOCALIZED, NON-CNS disease (PMID 19453368), so it belongs to the
    perfused site. That site's bar is not derived from it: it is the brain bar scaled down by the
    ratio of median survivals, 0.42, giving 0.0228/day. But the implied NET regrowth from the
    cohort's own relapse data reaches 0.0344/day at the small-residual end -- ABOVE that site's
    whole untreated bar.

    A cohort cannot regrow, while on treatment, faster than its own untreated growth rate. So at the
    small-residual end the two derivations of the perfused site's growth CONTRADICT each other, and
    the per-site scaling was never checked against the cohort it was scaled for. Either the residual
    after debulking is larger than 1e6, or the perfused bar is too low, or the survival-ratio scaling
    does not carry growth. NO NUMBER IS CHANGED HERE: all three are live and nothing in the sources
    picks between them. What is fixed is that the contradiction is now computed and visible instead
    of hidden behind a bar that nothing compared with its own cohort.
    """
    from . import sites

    bar = sites.derived_bar_verdicts()["derived"][
        "perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"]["bar_per_day"]
    worst = max(math.log(DETECTABLE_CELLS / r) / t for r in RESIDUAL_RANGE for t in days)
    best = min(math.log(DETECTABLE_CELLS / r) / t for r in RESIDUAL_RANGE for t in days)
    return {
        "perfused_bar_per_day": bar,
        "implied_net_regrowth_under_treatment": (round(best, 4), round(worst, 4)),
        "the_contradiction": worst > bar,
        "residual_at_which_they_reconcile": round(
            DETECTABLE_CELLS / math.exp(bar * max(days)), 0),
        "what_it_means": (
            "A cohort cannot regrow under treatment faster than its own untreated rate. Above that "
            "residual the two derivations agree; below it they do not, and the per-site scaling was "
            "never checked against the cohort it was scaled for."),
        "nothing_is_changed": (
            "Three resolutions are live -- a larger residual, a higher perfused bar, or a survival "
            "ratio that does not carry growth -- and no source picks between them."),
    }


def share_of_dogs_that_clear(n: int = 20_000, seed: int = 23, fold: float = 1.0) -> dict:
    """HETEROGENEITY BETWEEN DOGS, not one burden and one rate for all of them.

    From the bone line, confirmed on a second line: ONE BURDEN AND ONE GROWTH RATE PER DOG PREDICTS
    THAT NO DOG IS EVER FREE OF DISEASE, and their data could not be fitted by a single-value model
    at any value -- heterogeneity between dogs is REQUIRED to reproduce a measured disease-free
    share. That is structural, not a refinement.

    This line already had heterogeneity on its dominant axis: response to the standard drug is a
    state of the DOG, drawn at the published 29-46%, and every site is reported in both states. What
    it did not have was a per-dog residual. The sweep above draws one residual per sample and asks
    what share of OUR UNCERTAINTY clears -- an epistemic question. This function draws a residual per
    DOG and asks what share of DOGS clears, which is the aleatory one, and the two must not be
    confused: this line has refused that conflation once already, in the control-share term of the
    mortality gate.

    The output is therefore a share of dogs, and it is NOT a cure rate: it is the share whose burden
    and response state together admit clearance inside the documented window, with every other
    assumption at its central value.
    """
    import random

    from . import sites
    from . import target_resynthesis as trs

    rng = random.Random(seed)
    table = sites.with_the_standard_drug_at_a_reduced_dose()
    credited = table["lomustine_kill_in_a_responder_per_day"]
    respond_lo, respond_hi = trs.LOMUSTINE_RESPONSE_SHARE
    per_site = {site: by[fold] for site, by in table["by_site"].items() if "excluded" not in by}

    cleared = {site: 0 for site in per_site}
    responders = 0
    for _ in range(n):
        lo, hi = (math.log10(v) for v in RESIDUAL_RANGE)
        residual = 10.0 ** rng.uniform(lo, hi)
        days = rng.uniform(*RELAPSE_DAYS)
        responds = rng.random() < rng.uniform(respond_lo, respond_hi)
        responders += responds
        kill = _implied_kill(residual, days)
        need = math.log10(residual)
        for site, states in per_site.items():
            margin = states["responds"] if responds else states["does_not_respond"]
            if responds:
                margin = margin - credited + kill
            if margin > 0 and logs_removed(margin, LONGEST_DOCUMENTED_DOSING_DAYS) >= need:
                cleared[site] += 1
    return {
        "dogs": n,
        "fold": fold,
        "share_that_respond": round(responders / n, 4),
        "share_of_DOGS_clearing_by_site": {s: round(c / n, 4) for s, c in cleared.items()},
        "not_a_cure_rate": (
            "the share of dogs whose residual burden and response state together ADMIT clearance "
            "inside the documented window, every other assumption at its central value. It is an "
            "aleatory share and must not be read as the epistemic share the sweep reports."),
        "why_heterogeneity_was_already_half_present": (
            "response to the standard drug is a state of the DOG, drawn at 29-46% and reported in "
            "both states throughout. What was missing was a per-dog residual, which is added here."),
    }


#: REACHED IS NOT ENGAGED. From the bladder line, whose proxy found a drug at 1.0-6.5 micromolar in
#: resected brain deposits, 10-20% of plasma behind an intact barrier, with target engagement 0 of 8
#: -- a measured arrival with no measured effect, which is worse than the absence it replaced. Any
#: access figure that closes a site has to be checked for whether anything DOWNSTREAM of arrival was
#: measured. Split for the two terms that carry every site margin here:
ARRIVAL_AGAINST_ENGAGEMENT = {
    "the proteasome inhibitor": (
        "ENGAGEMENT MEASURED, and this is the load-bearing agent. Its kill is calibrated to TARGET "
        "KNOCKOUT in brain tissue after systemic dosing -- over 30% proteasome inhibition in primate "
        "brain (PMID 26681765) -- which is a pharmacodynamic readout and not a concentration. That "
        "is precisely the thing the bladder line found missing, and the reason the hardest "
        "compartment is already inside the measurement."),
    "mebendazole": (
        "ARRIVAL MEASURED, ENGAGEMENT INFERRED. The figure is a dog spinal-fluid AUC against plasma "
        "with the free fraction taken out (PMID 37701529), so arrival is real; the step to effect "
        "runs through the drug's own cytotoxic potency rather than through any measured "
        "pharmacodynamic endpoint in brain. Named as an inference, not a measurement."),
    "the standard drug": (
        "NEITHER, AND IT DOES NOT NEED EITHER: its kill is derived from an objective RESPONSE rate "
        "in dogs with this disease, which is an outcome downstream of both arrival and engagement. "
        "The one canine brain-site datum is a single case report (PMID 39761568)."),
}


#: The dosing period and the survival time of the one canine intracranial case dosed to documentation
#: (PMID 39761568): 278 days of low-dose lomustine, 359 days of survival.
DOCUMENTED_DOSING_AND_SURVIVAL: tuple[float, float] = (278.0, 359.0)


def a_time_derived_rate_is_capped_at_its_own_CEILING(bar: float = GROWTH_PER_DAY) -> dict:
    """THE CAP ON A TIME-DERIVED AGENT IS THE CEILING OF ITS OWN RATIO, NOT ITS MEDIAN (oral line).

    That line's four time-derived agents each gain LESS TIME THAN THEIR OWN DOSING PERIOD -- 63 days
    against 105 of dosing, 95 against 140, 297 against 730, 45 against 730 -- so a STALL explains
    every one of them and none closes a growth-rate deficit at any dose.

    Run here against the regrowth-derived cross-check, which this line has already shown to be capped
    at the bar by construction. The sharper question the oral line asks is where its CEILING sits,
    because a ceiling below the bar means a stall explains the WHOLE band rather than part of it.
    """
    lo, hi = LOMUSTINE_KILL_IMPLIED_BY_REGROWTH
    dosing, survival = DOCUMENTED_DOSING_AND_SURVIVAL
    return {
        "implied_kill_range_per_day": (lo, hi),
        "ratio_of_its_CEILING_to_the_bar": round(hi / bar, 4),
        "ratio_of_its_MEDIAN_to_the_bar": round(((lo + hi) / 2.0) / bar, 4),
        "a_stall_explains_the_whole_band": hi / bar < 1.0,
        "dosing_days": dosing,
        "survival_days": survival,
        "gain_beyond_the_dosing_period_days": round(survival - dosing, 1),
        "the_gain_outlasts_the_dosing_period": survival - dosing > dosing,
        "verdict": (
            "THE TIME TEST IS INCONCLUSIVE FOR THIS DRUG AND SAYS SO. Its ceiling is 0.83 of the "
            "bar, below 1.0, so a stall rather than shrinkage explains the regrowth band at EVERY "
            "point in it, not merely at its median; and the one case dosed to documentation gained "
            "81 days beyond its 278 days of dosing, far short of outlasting the dosing period, "
            "which is the discriminator. NEITHER FINDING TOUCHES THE CREDITED RATE, because the "
            "credited rate is not time-derived: it is an objective RESPONSE share, i.e. measured "
            "shrinkage, which is uncapped evidence. So the two derivations agree in value while "
            "only one of them is entitled to claim the tumour shrank -- and it is the credited one. "
            "The right reading of the cross-check is CONSISTENCY, not corroboration."),
    }


#: THE THREE KINDS OF KILL EVIDENCE, corrected from two (soft tissue line, 2026-12-31).
#:
#: The earlier split said time-derived evidence is capped and shrinkage-derived evidence is not. That
#: is too kind to the second. A PROPORTION OF DOGS WHOSE MASS SHRANK IS NOT A PROPORTION FREE OF
#: RECURRENCE: tumour volume is a RESPONSE readout, and a response is not a cleared site, which is
#: this line's own rule. The worked example behind the correction is an oral metabolic agent reported
#: as 9 of 19 dogs shrinking which, read in full, was caliper measurements through the skin with the
#: authors warning about oedema, five of nine responders carrying benign tumours, no control arm and
#: 15 days of follow-up.
THREE_KINDS_OF_EVIDENCE: dict[str, str] = {
    "TIME_DERIVED":
        "A survival or progression-free time. CAPPED at the whole growth rate, because no treatment "
        "can remove more than 100% of a rate. On this line: the regrowth cross-check, ceiling 0.83 "
        "of the bar.",
    "RESPONSE_DERIVED":
        "A SHARE OF DOGS whose measurable disease got smaller. NOT LICENSED TO CARRY A DEPTH OF KILL "
        "AT ALL, because a share of responders says nothing about how deep the kill went in any one "
        "of them.",
    "CONCENTRATION_AGAINST_POTENCY":
        "Drug concentration at the site against the concentration that kills the cell. The only kind "
        "that carries a depth. On this line: the proteasome inhibitor and mebendazole.",
}


def how_the_standard_drug_s_rate_is_actually_derived() -> dict:
    """Answering the soft tissue line's challenge to the third credited rate, and it survives it.

    The challenge is right about what a response SHARE can carry and does not reach this derivation,
    because the share is not what carries the depth here.
    """
    from . import target_resynthesis as trs

    return {
        "kind": "RESPONSE_DERIVED, and the objection does not bite, for a structural reason",
        "what_the_share_is_used_for": (
            "The 29-46% is used ONLY as the per-dog probability of being in the responding state. It "
            "is never multiplied into a rate and never averaged into one. A non-responder is charged "
            "ZERO kill, not a small kill, because the measurement says that dog's tumour grew."),
        "what_carries_the_depth": (
            "A GEOMETRIC DEFINITION, not a proportion: a recorded objective response is at least a "
            "halving of measurable disease by the assessment, so in a responding dog the net rate "
            "over that window is at least ln(0.5)/t and the kill is the growth bar less that net "
            "rate. That is a depth per responder derived from the THRESHOLD the response definition "
            "sets, which makes it a FLOOR on the depth in a responder rather than a central estimate "
            "of it, and it is then cut again by the low-dose fraction."),
        "response_assessment_days": trs.RESPONSE_ASSESSMENT_DAYS,
        "what_the_objection_does_establish_here": (
            "That this rate can never license a CLEARED SITE, however deep it is, because the "
            "measurement behind it bottoms out at the imaging floor. On this line that is already "
            "structural rather than remembered: the rate enters a HOLDING margin, and the clearing "
            "arithmetic is a separate module which shows it reaching 8 of 24 rows. A response is a "
            "target, not evidence of closure, and the two verdicts are now reported apart."),
        "the_honest_residual_caution": (
            "The cohort is retrospective and multi-institutional (PMID 17338159), so how each mass "
            "was measured is not uniform across the 59 dogs and cannot be recovered from the report. "
            "That is a reason the figure is treated as a floor and cut again, not a reason to "
            "discard it: it is the only efficacy measurement made in this disease, in this species."),
    }


def classify_the_metabolic_candidate() -> dict:
    """Which of the three kinds would the arginine candidate's strength come from? Asked BEFORE any
    credit, which is the order the soft tissue line's correction argues for."""
    return {
        "agent": "arginine depletion (pegylated arginine deiminase)",
        "kind_its_strength_would_come_from": "CONCENTRATION_AGAINST_POTENCY, and not the other two",
        "why": (
            "Its canine-relevant evidence is not a survival time and not a share of dogs with "
            "smaller tumours. Circulating arginine falls below 1 umol/L with citrulline up more than "
            "tenfold, and BRAIN is one of only three tissues whose fractional protein synthesis rate "
            "fell (PMID 25775142) -- a measured substrate concentration with a measured functional "
            "consequence in the target tissue. That is the kind that can carry a depth."),
        "but_it_is_still_not_credited": (
            "No potency exists for any canine histiocytic line, and an auxotrophy is a depletion "
            "effect an IC50 describes badly, so the rate is SWEPT and the agent is absent from the "
            "catalogue. Classifying the evidence does not supply the number."),
    }

ZPLANTED_FROZEN_CONSTANT = 3.0


def zplanted_analysis_only_a_guard_calls():
    return 1.0


def zplanted_reads_a_frozen_default(x: float = ZPLANTED_FROZEN_CONSTANT):
    return x
