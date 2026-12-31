"""Which question each measured delay answered, because two of them shared one label.

THE DEFECT THIS MODULE EXISTS FOR. The effect table's readout constant is spelled
``"how long dogs lived, or how long until the disease came back"`` -- one label over two
different quantities, carried by eleven of its twelve rows. Nothing in the code could tell
which row was which, so every row was read as though it measured the same thing.

They are not the same thing, and the difference is not a nicety. A log kill on this line is
derived from a DELAY: the treatment is credited with however many cell divisions fit into the
extra days it bought. That reasoning is only valid for days bought BEFORE the disease came
back. Days a dog lives AFTER relapse were bought by treating a dog that had already failed --
by the second-line drug, by the lung surgery, by the owner's willingness to go on -- and no
number of those days is evidence that a cell was killed. Reading an overall-survival difference
as a kill credits the drug for all of them.

The size of the error is measurable, because two trials on this line report BOTH readouts in
the SAME dogs, and in both the survival difference is the larger one. Nothing had to be
assumed to find this; the numbers were in the abstracts the kills were already taken from.
"""
from __future__ import annotations

import math

# ---------------------------------------------------------------------------------------------
# The two readouts, named apart. Never one constant for both.
TIME_TO_RELAPSE = "days until the disease was next detected"
OVERALL_SURVIVAL = "days until the dog died"

WHY_THEY_MUST_NOT_SHARE_A_LABEL = (
    "A KILL IS DERIVED FROM A DELAY, SO THE DELAY HAS TO BE A DELAY IN THE DISEASE. Days before "
    "relapse are days the treatment held the burden below detection, and converting them into "
    "cell divisions is the whole basis of this line's potency table. Days after relapse are days "
    "a dog lived WITH the disease, bought by whatever was done next. Crediting them to the "
    "adjuvant drug asserts that a cell was killed by a treatment that had already stopped, in a "
    "dog whose tumour was already visible again. The two quantities also move in opposite "
    "directions for the same reason: a cohort with good salvage care has a LONGER survival and "
    "an UNCHANGED relapse time, so the better the follow-up care, the larger the kill the "
    "survival reading invents."
)


class ReadoutsWereBundled(Exception):
    """Raised when an agent's kill is read off a survival difference with no relapse reading."""


# ---------------------------------------------------------------------------------------------
# Which question each row of the effect table actually answered, in the paper's own words.
WHICH_READOUT: dict[str, tuple[str, str]] = {
    "carboplatin, six doses, after amputation": (
        OVERALL_SURVIVAL,
        "the 282 days is median OVERALL SURVIVAL in the standard arm; the same cohort's "
        "disease-free interval is 180 days (LeBlanc 2021, PMID 33753454)"),
    "cisplatin, four doses, after amputation": (
        OVERALL_SURVIVAL,
        "9.8 months is median SURVIVAL of the placebo arm (MacEwen 1989, PMID 2733037); that "
        "paper reports no relapse interval"),
    "macrophage activator in liposomes (L-MTP-PE)": (
        OVERALL_SURVIVAL,
        "222 against 77 days is median SURVIVAL in the randomised trial (MacEwen 1989, PMID "
        "2733037). It reports four dogs alive AND FREE OF METASTASIS past one year, which is a "
        "SHARE and not an interval, so it cannot replace the delay"),
    "peptide vaccine made from bacteria-infected tumour cells": (
        OVERALL_SURVIVAL,
        "621 against 278 days is TUMOUR-SPECIFIC SURVIVAL; the same 20 dogs and the same 34 "
        "controls also give TIME TO METASTASIS, 308 against 240 days (Marconato 2022, PMID "
        "35267655)"),
    "focused radiation to the primary instead of surgery": (
        OVERALL_SURVIVAL, "a median survival in dogs whose primary was irradiated"),
    "sirolimus added to standard care": (
        OVERALL_SURVIVAL,
        "280 against 282 days is median OVERALL SURVIVAL; the same trial's disease-free "
        "intervals are 180 against 180 days, and both readouts agree there is no effect"),
    "toceranib": (OVERALL_SURVIVAL, "a median survival under continuous maintenance"),
    "carboplatin alternating with doxorubicin": (
        OVERALL_SURVIVAL, "a median survival, and the row is already a measured negative"),
    "pamidronate": (
        OVERALL_SURVIVAL,
        "75 against 76 days is survival in dogs treated for pain, not for the disease"),
    "auranofin added to standard care": (
        OVERALL_SURVIVAL,
        "413 against 282 days is overall survival against a historical cohort (Endo-Munoz 2020, "
        "PMID 31441983); no relapse interval is reported"),
}

# ---------------------------------------------------------------------------------------------
# The two cohorts that report BOTH readouts, which is what makes the size of the error a
# measurement rather than an argument. Each entry: control and treated days under each readout.
BOTH_READOUTS_IN_ONE_COHORT: dict[str, dict] = {
    "carboplatin, six doses, after amputation": {
        "relapse": (None, 180.0),
        "survival": (None, 282.0),
        "dogs": 157,
        "source": "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315",
        "note": "the control arm is from another cohort entirely, so only the TREATED arm's two "
                "readouts are matched here; the gap between them is still measured in one set "
                "of dogs",
    },
    "peptide vaccine made from bacteria-infected tumour cells": {
        "relapse": (240.0, 308.0),
        "survival": (278.0, 621.0),
        "dogs": 20,
        "source": "Marconato 2022, PMID 35267655, doi 10.3390/cancers14051347",
        "note": "both arms under both readouts, in one trial: time to metastasis 308 against 240 "
                "days (p = 0.010) and tumour-specific survival 621 against 278 (p = 0.002)",
    },
}


def the_gap_is_life_after_relapse() -> dict:
    """How many of each agent's credited days fall after the disease was already back."""
    out = {}
    for agent, row in BOTH_READOUTS_IN_ONE_COHORT.items():
        t_relapse, t_survival = row["relapse"][1], row["survival"][1]
        entry = {
            "treated_days_to_relapse": t_relapse,
            "treated_days_to_death": t_survival,
            "days_lived_after_relapse": t_survival - t_relapse,
            "share_of_the_treated_arm_spent_with_visible_disease":
                (t_survival - t_relapse) / t_survival,
            "dogs": row["dogs"],
            "source": row["source"],
        }
        c_relapse, c_survival = row["relapse"][0], row["survival"][0]
        if c_relapse is not None:
            entry["control_days_after_relapse"] = c_survival - c_relapse
            entry["the_delay_under_each_readout"] = {
                "relapse": t_relapse - c_relapse,
                "survival": t_survival - c_survival,
            }
            entry["how_many_times_larger_the_survival_delay_is"] = (
                (t_survival - c_survival) / (t_relapse - c_relapse))
        out[agent] = entry
    return out


def kill_from_each_readout(growth_per_day: float) -> dict:
    """Each agent's log kill under both readouts, where both were measured.

    One-off reading, which is this line's declared basis: logs = g * delay / ln(10).
    """
    out = {}
    for agent, row in BOTH_READOUTS_IN_ONE_COHORT.items():
        c_relapse, t_relapse = row["relapse"]
        c_survival, t_survival = row["survival"]
        if c_relapse is None:
            continue
        out[agent] = {
            "logs_from_time_to_relapse":
                growth_per_day * (t_relapse - c_relapse) / math.log(10.0),
            "logs_from_overall_survival":
                growth_per_day * (t_survival - c_survival) / math.log(10.0),
            "dogs": row["dogs"],
            "source": row["source"],
        }
    return out


# ---------------------------------------------------------------------------------------------
# Where only one readout exists, the kill is a BRACKET, not a value.
#
# The agent every other figure on this line rests on is in exactly that position: its treated
# arm reports a relapse interval (180 days) but the only untreated comparator in the disease
# reports a SURVIVAL (134 days, 162 dogs), and those two cannot be subtracted from one another.
# What CAN be said is bounded at both ends, and the bounds are arithmetic rather than assumed:
#   * a cohort's relapse interval cannot exceed its survival, so the control's own relapse
#     interval is at most 134 days and the delay is therefore AT LEAST 180 - 134 = 46 days;
#   * the control's relapse interval cannot be shorter than its survival minus the longest
#     post-relapse life anyone has measured in this disease, which is the treated arm's own
#     102 days -- and an untreated dog cannot outlive a treated one after relapse, since the
#     post-relapse days are bought by the treatment given at relapse. So the delay is AT MOST
#     180 - (134 - 102) = 148 days, which is exactly the survival-derived figure.
# The survival reading is therefore not merely different from the relapse reading. It is the
# CEILING of the bracket, reached only if an untreated dog survives relapse exactly as long as
# a treated one.
LONGEST_POST_RELAPSE_LIFE_MEASURED_HERE = (102.0, "days, the treated arm of the largest trial: "
                                                  "282 days of survival against 180 to relapse")


def bracket_for_an_agent_with_only_a_survival_reading(
        treated_relapse_days: float, control_survival_days: float,
        growth_per_day: float) -> dict:
    """The floor and ceiling on a kill when the two arms are measured on different readouts."""
    gap = LONGEST_POST_RELAPSE_LIFE_MEASURED_HERE[0]
    delay_floor = treated_relapse_days - control_survival_days
    delay_ceiling = treated_relapse_days - max(0.0, control_survival_days - gap)
    return {
        "delay_days": {"floor": delay_floor, "ceiling": delay_ceiling},
        "logs": {"floor": growth_per_day * delay_floor / math.log(10.0),
                 "ceiling": growth_per_day * delay_ceiling / math.log(10.0)},
        "why_the_floor": "the control arm's relapse interval cannot exceed its own survival",
        "why_the_ceiling": "an untreated dog cannot live longer after relapse than a treated one",
        "the_old_figure_sits_at": "the ceiling",
    }


def what_this_costs_the_catalogue(growth_per_day: float) -> dict:
    """Every kill on this line, as carried and as the readout actually supports it."""
    rows = []
    for agent, (which, words) in sorted(WHICH_READOUT.items()):
        entry = {"agent": agent, "readout_of_the_figure_carried": which, "the_papers_words": words}
        both = BOTH_READOUTS_IN_ONE_COHORT.get(agent)
        if both and both["relapse"][0] is not None:
            k = kill_from_each_readout(growth_per_day)[agent]
            entry["logs_as_carried"] = k["logs_from_overall_survival"]
            entry["logs_the_readout_supports"] = k["logs_from_time_to_relapse"]
            entry["basis"] = "BOTH READOUTS MEASURED IN ONE COHORT, so this is a replacement"
        elif both:
            br = bracket_for_an_agent_with_only_a_survival_reading(
                both["relapse"][1], 134.0, growth_per_day)
            entry["logs_as_carried"] = br["logs"]["ceiling"]
            entry["logs_the_readout_supports"] = br["logs"]["floor"]
            entry["basis"] = "ONE READOUT EACH SIDE, so this is a bracket and the old figure is " \
                             "its ceiling"
        else:
            entry["basis"] = "NO RELAPSE READING RETRIEVED, so the figure stands as a ceiling " \
                             "and what it would take to replace it is this cohort's own " \
                             "disease-free interval"
        rows.append(entry)
    replaced = [r for r in rows if "logs_the_readout_supports" in r]
    return {
        "rows": rows,
        "agents_whose_kill_moves": [r["agent"] for r in replaced],
        "every_other_kill_is_now_a_ceiling": [r["agent"] for r in rows
                                             if "logs_the_readout_supports" not in r],
        "largest_overstatement": max(
            ((r["logs_as_carried"] / r["logs_the_readout_supports"], r["agent"])
             for r in replaced if r["logs_the_readout_supports"] > 0), default=(0.0, "")),
        "why": WHY_THEY_MUST_NOT_SHARE_A_LABEL,
    }


# ---------------------------------------------------------------------------------------------
# What the correction does to the one agent that closes cells, which has no relapse reading.
#
# After the two measured agents are corrected, the programme's closed cells are carried entirely
# by the macrophage activator, whose figure is 222 against 77 days of SURVIVAL in 27 dogs. No
# relapse interval was reported for it, so under this module it stays at its ceiling while the
# two agents that CAN be checked both fell. That is the opposite of reassuring: the one number
# holding the closure up is the one number the correction cannot reach.
#
# So it is tested by transfer, with the direction written down as the standing rule requires.
# What transfers is not a kill and not a delay: it is the SHARE OF A SURVIVAL DIFFERENCE THAT
# FALLS BEFORE RELAPSE, a property of how a cohort is followed and treated at relapse rather
# than of any drug. It is measured once (68 of 343 days, the vaccine cohort) and bounded once
# (at least 46 of 148 days, the largest trial). Direction: the activator's trial is from 1989
# and its control arm received empty liposomes and nothing else, so its dogs had LESS salvage
# treatment than either of the modern cohorts, which pushes its pre-relapse share UP relative to
# them. The transferred share is therefore a FLOOR on the activator's pre-relapse fraction, and
# the kill it implies is a FLOOR on the activator's kill.
PRE_RELAPSE_SHARE_OF_A_SURVIVAL_DIFFERENCE = {
    "measured": (68.0 / 343.0, "the vaccine cohort, both readouts in the same 20 dogs and 34 "
                               "controls (Marconato 2022, PMID 35267655)"),
    "bounded_below": (46.0 / 148.0, "the largest trial, where the control arm's relapse interval "
                                    "is unknown but cannot exceed its survival (LeBlanc 2021, "
                                    "PMID 33753454)"),
}
DIRECTION_OF_THE_TRANSFER = (
    "A FLOOR, because the 1989 trial's control arm received empty liposomes and no salvage "
    "treatment, so less of its survival difference can be post-relapse life than in a cohort "
    "followed thirty years later. A floor on the share is a floor on the kill."
)


def the_activator_under_the_transfer(growth_per_day: float,
                                     survival_delay_days: float = 145.0) -> dict:
    """The closing agent's kill if its survival difference is read the way the measured ones are."""
    out = {}
    for name, (share, source) in PRE_RELAPSE_SHARE_OF_A_SURVIVAL_DIFFERENCE.items():
        delay = survival_delay_days * share
        out[name] = {
            "share_of_the_difference_that_is_pre_relapse": share,
            "implied_delay_days": delay,
            "implied_logs": growth_per_day * delay / math.log(10.0),
            "source": source,
        }
    out["as_carried"] = {
        "share_of_the_difference_that_is_pre_relapse": 1.0,
        "implied_delay_days": survival_delay_days,
        "implied_logs": growth_per_day * survival_delay_days / math.log(10.0),
        "source": "the whole survival difference, which is what the bundled label let through",
    }
    out["direction"] = DIRECTION_OF_THE_TRANSFER
    return out


# ---------------------------------------------------------------------------------------------
# Does the evidence behind a kill show cells LOST, or only cells STOPPED?
#
# A clearing claim needs evidence that cells were removed. A treatment that merely arrests
# produces, against a growing control, every one of the following: longer survival, longer time
# to progression, responders, tumours that shrink, and a lower viability count at a fixed hour.
# None of those distinguishes a cell that died from a cell that stopped, so none may stand behind
# a log kill used to assert clearance.
#
# EVERY ROW IN THIS LINE'S EFFECT TABLE IS A CLINICAL TIME-TO-EVENT READOUT, so on the face of
# it every kill here is holding evidence and this line's log requirement has nothing behind it.
# That conclusion is too quick, and the reason is specific to this disease rather than a plea.
#
# A MEDIAN IS HOLDING EVIDENCE. A TAIL IS CLEARING EVIDENCE. The median of a survival or
# progression curve says how long the tumour was held down, which is exactly what an arrest buys
# and exactly what it stops buying when the drug stops. The TAIL says something an arrest cannot
# produce: this line's adjuvant course ends at eighteen weeks, and 14.3% of dogs in the largest
# cohort are free of disease at two years, ninety-five weeks after the last dose. An arrested
# tumour resumes growing when the arrest is withdrawn -- that is what distinguishes it from a
# killed one -- so a dog still free of disease more than five times the treatment's own length
# after it ended did not have its cells stopped. It had them removed. The falling hazard this
# line measured in that same arm is the same statement read off the curve's shape: the risk of
# relapse per day DECLINES with time in the treated arm and does not in the untreated one, which
# is the signature of a mixture containing cured dogs.
#
# So the usable rule here is not "clinical endpoints are weak evidence". It is that the clearing
# claim must be derived from the part of the curve an arrest cannot imitate.
HOLDING_EVIDENCE = "a median delay, which an arrest produces as readily as a kill"
CLEARING_EVIDENCE = "a share still free of disease long after the treatment stopped"

WHAT_AN_ARREST_CANNOT_IMITATE = (
    "A DOG STILL FREE OF DISEASE LONG AFTER THE LAST DOSE. The adjuvant course here runs 105 to "
    "126 days. The measured share free of disease at 730 days therefore sits about five course "
    "lengths past the end of treatment, with nothing being given. An arrest that ends when the "
    "drug ends cannot put a dog there; only a burden actually removed can. This is why the "
    "clearing claim on this line is derived from the TAIL of the measured curve and not from any "
    "median, and why the derivation is stronger rather than weaker for being clinical: it is "
    "measured in the animal, over the right duration, with the treatment withdrawn, which is the "
    "one condition a dish cannot reproduce."
)

EVERY_ROW_IS_A_TIME_TO_EVENT_READOUT = (
    "No row in this line's effect table rests on a colony-formation count, a lethal "
    "concentration, a lysis assay or a radiation dose-to-kill curve. Searched and not found for "
    "this tumour in this species at a usable dose. So no kill here may be asserted from a dish, "
    "and every median-derived figure in the table is reclassified as holding evidence."
)


# ---------------------------------------------------------------------------------------------
# Which class of evidence stands behind each kill, and therefore what each kill may be used for.
#
# The permitted list for a CLEARING claim: colonies that fail to form, a lethal concentration, an
# assay showing tumour cells lysed, a radiation dose against a known dose-to-kill curve, and -- the
# addition this disease supplies -- a share of dogs free of disease many course-lengths after the
# last dose. The refused list: survival time, progression time, a share of responders, a tumour
# that shrank, and a viability count at a fixed hour.
MAY_SUPPORT_CLEARING: dict[str, str] = {
    "the course as a whole, from the share free of disease at two years": CLEARING_EVIDENCE,
}
MAY_SUPPORT_HOLDING_ONLY: tuple[str, ...] = tuple(sorted(WHICH_READOUT))

CLEARING_IS_A_PROPERTY_OF_THE_COURSE_NOT_OF_AN_AGENT = (
    "THE ONE CLEARING NUMBER ON THIS LINE CANNOT BE ATTRIBUTED TO A DRUG. The dogs free of "
    "disease at two years had the limb removed AND six doses of carboplatin, and no arm separates "
    "them, so the 2.55 logs the tail implies belong to the whole course. Splitting it between the "
    "operation and the drug would be an assumption dressed as an allocation. This matters for the "
    "grid: a cell may be marked closed by the COURSE, and no single agent in the catalogue carries "
    "clearing evidence of its own, so every per-agent closure on this line is a holding statement "
    "until a kill assay in this tumour exists or another cohort separates the arms."
)


def what_each_kill_may_be_used_for() -> dict:
    """Every effect row, with the class of evidence behind it and what it licenses."""
    rows = []
    for agent in MAY_SUPPORT_HOLDING_ONLY:
        which, words = WHICH_READOUT[agent]
        rows.append({
            "agent": agent,
            "readout": which,
            "class_of_evidence": HOLDING_EVIDENCE,
            "may_assert_clearance": False,
            "may_assert_holding": True,
            "the_papers_words": words,
        })
    for what, basis in MAY_SUPPORT_CLEARING.items():
        rows.append({
            "agent": what,
            "readout": "a share, not a median",
            "class_of_evidence": basis,
            "may_assert_clearance": True,
            "may_assert_holding": True,
            "the_papers_words": "27.5% free of disease at one year and 14.3% at two, in 157 dogs "
                                "(LeBlanc 2021, PMID 33753454), against a course that ends at "
                                "eighteen weeks",
        })
    return {
        "rows": rows,
        "agents_that_may_assert_clearance": [r["agent"] for r in rows if r["may_assert_clearance"]],
        "agents_that_may_only_assert_holding":
            [r["agent"] for r in rows if not r["may_assert_clearance"]],
        "no_dish_evidence_exists_here": EVERY_ROW_IS_A_TIME_TO_EVENT_READOUT,
        "what_an_arrest_cannot_imitate": WHAT_AN_ARREST_CANNOT_IMITATE,
        "clearing_belongs_to_the_course": CLEARING_IS_A_PROPERTY_OF_THE_COURSE_NOT_OF_AN_AGENT,
    }
