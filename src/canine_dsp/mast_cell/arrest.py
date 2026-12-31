"""ARREST IS NOT A KILL, AND CARRYING IT AS ONE CREDITS IT WITH NOTHING.

A killing agent SUBTRACTS from the burden. An arresting agent MULTIPLIES the growth rate. The two cannot share a
term, and this catalogue made them share one: `Agent.log_kill` credits a stable-disease share with
`logs_of_kill_for_stable_disease`, a prior of 0 to 0.3 logs. Two things follow, and the second is worse than the
first.

  1. As a kill, arrest is negligible by construction -- the prior is "bounded close to zero" because a tumour that
     neither grows nor shrinks has had no cells removed, which is true and is exactly why the quantity does not
     belong in a kill term.
  2. `stable_fact` is set on NO AGENT in the catalogue, so the share that prior multiplies is zero everywhere.
     Arrest contributes LITERALLY NOTHING to any agent's depth. Both kinase inhibitors left the reported programme
     on harm measured at full strength against a kill they were never credited for.

WHAT THE DOG DATA SUPPORTS, by the measurable proxy rather than the concept. "Arrest" is not assayed; STABLE
DISEASE is, and the response criteria these trials use define it as under a 20% rise in the longest diameter, which
is a rise to 1.2**3 = 1.728 of the volume. A tumour that stays inside that for N days has a growth rate of at most
ln(1.728)/N per day. That is a CEILING read off a published duration, not an assumption, and three canine
measurements in this disease give:

    toceranib, time to progression in responders   127.0 d  ->  <= 0.00431/day   83.1% of the bar removed
    toceranib with prednisone, progression-free      95.5 d  ->  <= 0.00573/day   77.5% removed
    masitinib, time to progression                   79.0 d  ->  <= 0.00692/day   72.8% removed

Three independent derivations that overlap, which is the cross-check the other lines use, and the value in use
should sit at the conservative end of the overlap rather than at its best member.

WHY IT MATTERS HERE AND NOT ONLY IN THE ESCAPE TABLE. This line's founding step is that ten years disease free IS
no survivor, because one surviving cell reaches a lethal burden in 951 days -- 2.60 years, inside the goal. That
step is a statement about the GROWTH RATE, so arrest is the one mechanism that could change what the goal
REQUIRES rather than how close the programme gets to it.

AND THE ANSWER TURNS ON WHICH END OF THE OVERLAP IS READ, which is why it is reported as a function of its
assumption and not as a number. A survivor reaches the goal's edge when 73.94% of the growth is removed. The three
canine derivations STRADDLE that threshold: masitinib's 72.8% leaves a survivor lethal at 9.56 years, inside the
goal; toceranib's 77.5% and 83.1% put it at 11.6 and 15.4 years, outside it. So two of the three say sustained
arrest would change what the goal requires and one says it would not, and the conservative end is used.

AND WHY IT STILL CANNOT CARRY THE GOAL. The same measurements that bound the growth rate also bound the DURATION:
the medians above are times to PROGRESSION, so the arrest is measured to end at about three months. What ends it is
not unknown either -- it is a route already in this line's escape table (secondary KIT mutations, measured in three
toceranib-resistant canine sublines). So the duration of the arrest is the duration of that route staying closed,
which makes it a conjunction and not a constant.
"""

from __future__ import annotations

import math

from .evidence import fact, value
from .kinetics import growth_bar_for_the_model

#: The volume a tumour may reach and still be called stable: a 20% rise in the longest diameter, cubed.
STABLE_VOLUME_RATIO = value("stable_disease_diameter_rise_allowed") ** 3

#: The three canine durations that bound the growth rate under an arresting agent, and what each is a duration OF.
WHAT_BOUNDS_THE_RATE = {
    "toceranib_time_to_progression_days_responders": "time to progression among responders, 86 dogs, blinded",
    "toceranib_prednisone_progression_free_days": "progression-free interval, randomised against prednisone alone",
    "masitinib_time_to_progression_days": "time to progression, 39 dogs with measurable disease",
}


def growth_ceiling_from_a_stable_period(days: float) -> float:
    """The most a tumour can be growing and still be called stable for this many days."""
    return math.log(STABLE_VOLUME_RATIO) / days


def what_the_dog_data_bounds() -> dict:
    """Each measured duration turned into a ceiling on growth, and the overlap between them."""
    bar = growth_bar_for_the_model()
    rows = []
    for name, what in WHAT_BOUNDS_THE_RATE.items():
        f = fact(name)
        ceiling = growth_ceiling_from_a_stable_period(f.value)
        rows.append({"fact": name, "what_it_is": what, "days": f.value, "sources": f.sources,
                     "growth_ceiling_per_day": round(ceiling, 5),
                     "share_of_the_bar_removed": round(1.0 - ceiling / bar, 4)})
    shares = sorted(r["share_of_the_bar_removed"] for r in rows)
    return {"growth_bar_per_day": round(bar, 5), "derivations": rows,
            "overlap": {"lowest": shares[0], "highest": shares[-1], "used": shares[0]},
            "threshold_that_puts_a_survivor_outside_the_goal": round(
                1.0 - value("lethal_burden_log10_cells") * math.log(10.0)
                / (bar * value("mortality_horizons_days_longest")), 4),
            "derivations_above_that_threshold": sum(
                1 for r in rows if r["share_of_the_bar_removed"] > 1.0 - value("lethal_burden_log10_cells")
                * math.log(10.0) / (bar * value("mortality_horizons_days_longest"))),
            "reading": "Three independent canine derivations, overlapping between {:.1%} and {:.1%} of the growth "
                       "rate removed. The conservative end is used, not the best member.".format(
                           shares[0], shares[-1])}


def days_for_one_survivor_to_become_lethal_under_arrest(share_removed: float = None) -> dict:
    """What arrest does to the step this whole line is built on."""
    share = what_the_dog_data_bounds()["overlap"]["used"] if share_removed is None else share_removed
    bar = growth_bar_for_the_model()
    slowed = bar * (1.0 - share)
    lethal = value("lethal_burden_log10_cells") * math.log(10.0)
    goal = value("mortality_horizons_days_longest")
    plain, arrested = lethal / bar, lethal / slowed
    return {"share_of_growth_removed": round(share, 4),
            "growth_per_day_plain": round(bar, 5), "growth_per_day_under_arrest": round(slowed, 5),
            "days_for_one_survivor_plain": round(plain, 1),
            "days_for_one_survivor_under_arrest": round(arrested, 1),
            "years_under_arrest": round(arrested / value("days_per_year_convention"), 2),
            "one_survivor_is_still_lethal_inside_the_goal": arrested < goal,
            "reading": "Without arrest a survivor is lethal in %.1f years, inside the ten-year goal, which is why "
                       "this line reads the goal as NO SURVIVOR. With three quarters of the growth removed it takes "
                       "%.1f years, outside the goal -- so SUSTAINED arrest would change what the goal requires, "
                       "not merely how close the programme gets to it." % (
                           plain / value("days_per_year_convention"),
                           arrested / value("days_per_year_convention"))}


def how_long_the_arrest_actually_holds() -> dict:
    """The same measurements bound the duration, and what ends it is a route already in the escape table."""
    goal = value("mortality_horizons_days_longest")
    rows = [{"fact": n, "days": fact(n).value, "sources": fact(n).sources} for n in WHAT_BOUNDS_THE_RATE]
    longest = max(r["days"] for r in rows)
    return {"durations_days": rows, "longest_measured_days": longest, "goal_days": goal,
            "fold_short_of_the_goal": round(goal / longest, 1),
            "what_ends_it": "kit_not_the_driver",
            "holds_for_the_goal": longest >= goal,
            "reading": "Every figure that bounds the growth rate is a time to PROGRESSION, so the arrest is "
                       "measured to end: the longest median is %.0f days against a goal of %.0f, %.0fx short. What "
                       "ends it is not unknown -- secondary KIT mutations, measured in three toceranib-resistant "
                       "canine sublines, which is a route already in this line's escape table. So the arrest lasts "
                       "as long as that route stays closed, which makes its duration a conjunction, not a "
                       "constant." % (longest, goal, goal / longest)}


def the_verdict_on_arrest() -> dict:
    """Reported as a conjunction, per the rule that forbids odds as a verdict."""
    bounds = what_the_dog_data_bounds()
    survivor = days_for_one_survivor_to_become_lethal_under_arrest()
    duration = how_long_the_arrest_actually_holds()
    return {
        "is_arrest_credited_today": "NO, AND TWICE OVER: it is carried in a kill term, and the share that term "
                                    "multiplies (Agent.stable_fact) is set on no agent, so it contributes zero.",
        "does_the_dog_data_support_an_arrest": "YES, bounded by three overlapping canine measurements: {:.1%} to "
                                               "{:.1%} of the growth rate removed while it holds.".format(
                                                   bounds["overlap"]["lowest"], bounds["overlap"]["highest"]),
        "would_sustained_arrest_change_the_goal": "SPLIT, and reported as a function of the assumption: the "
                                                  "threshold is {:.1%} of growth removed and the three canine "
                                                  "derivations straddle it -- {} of 3 above (survivor outside the "
                                                  "goal), the rest below (survivor still inside at {:.2f} years). "
                                                  "The conservative end is used, so as reported the founding step "
                                                  "STANDS.".format(
                                                      bounds["threshold_that_puts_a_survivor_outside_the_goal"],
                                                      bounds["derivations_above_that_threshold"],
                                                      survivor["years_under_arrest"]),
        "does_the_arrest_last_long_enough": duration["holds_for_the_goal"],
        "conjunction": "Arrest removes three quarters of the growth rate (MEASURED, three ways) AND that would put "
                       "one survivor outside the ten-year goal (DERIVED) AND it is measured to last about three "
                       "months, %.0fx short of the goal (MEASURED), AND what ends it is a route already in the "
                       "escape table. So the second holds only at two of the three derivations and the third "
                       "fails outright: arrest changes the ESCAPE "
                       "TABLE, where a class that lowers the shared bar is not defeated route by route the way a "
                       "kill is, and it cannot change the CLEARANCE arithmetic, because multiplying a rate never "
                       "drives it below zero." % duration["fold_short_of_the_goal"],
        "what_this_does_not_excuse": "Crediting arrest with zero is still wrong. Both kinase inhibitors left the "
                                     "reported programme on harm measured at full strength weighed against a kill "
                                     "that omitted their arrest entirely, and that comparison has to be redone.",
    }


# =====================================================================================================================
# WHICH KIND OF NUMBER EACH DEPTH RESTS ON. An agent whose only evidence is LONGER SURVIVAL cannot be credited with
# more than removing all of the growth rate, because a rate cannot fall by more than itself; an agent measured by
# SHRINKAGE, by freedom from disease, or by concentration against potency is making a statement about cells removed
# and is not capped that way. Mixing the two reads a ceiling as an expected value. So before concluding that no
# single class can close this, the catalogue is split by how each figure was obtained.
# =====================================================================================================================

#: What kind of observation a depth rests on, and whether that kind caps the agent at an arrest.
EVIDENCE_KINDS = {
    "shrinkage": ("a share of dogs whose tumour got smaller", False),
    "freedom from disease": ("a share of dogs with no disease found afterwards, which is a statement about whether "
                             "any cell remained", False),
    "recurrence": ("a share of treated sites that came back, same statement", False),
    "survival time only": ("a longer median with no measurement of tumour cells, which can be produced by removing "
                           "growth and cannot exceed removing all of it", True),
}


def split_the_catalogue_by_how_its_depth_was_measured() -> dict:
    """Every agent's depth, labelled by the kind of observation behind it and whether that kind is capped."""
    from .agents import AGENTS
    from . import closure
    rows, capped = [], []
    for key, a in sorted(AGENTS.items()):
        depth = closure._log_kill(a)
        # KEYED ON THE SAME DECLARED FIELD closure._log_kill BRANCHES ON, never on an agent's name, so the split
        # cannot drift from how the depth is actually computed. Each branch below mirrors one there.
        if a.treatment_class in ("surgery", "node_surgery"):
            kind = "none (contributes no depth)"            # _log_kill returns 0.0: the burden is read after it
        elif a.treatment_class == "radiation":
            kind = "recurrence"                             # radiation_log_kill_on_a_bed, matched cohorts
        elif a.treatment_class == "innate_cells":
            kind = "freedom from disease"                   # outcome_derived_log_kill, metastasis-free share
        elif a.complete_response_fact or a.partial_or_overall_fact:
            kind = "shrinkage"                              # a.log_kill off published response shares
        elif depth <= 0.0:
            kind = "none (contributes no depth)"
        else:
            kind = "survival time only"
        rows.append({"agent": key, "logs": round(depth, 4), "evidence_kind": kind,
                     "capped_at_an_arrest": EVIDENCE_KINDS.get(kind, ("", False))[1]})
        if EVIDENCE_KINDS.get(kind, ("", False))[1]:
            capped.append(key)
    by_kind = {}
    for r in rows:
        by_kind[r["evidence_kind"]] = by_kind.get(r["evidence_kind"], 0) + 1
    return {"agents": rows, "how_many_of_each_kind": by_kind,
            "capped_at_an_arrest": sorted(capped),
            "share_of_the_catalogue_that_is_capped_evidence": round(len(capped) / len(rows), 4),
            "reading": "An agent in the capped list is making a statement about GROWTH and is being read as one "
                       "about CELLS. On this line the count is {} of {}: every depth here comes from shrinkage, "
                       "from freedom from disease, or from recurrence after a local treatment, all of which are "
                       "statements about whether cells remained. So the capped-evidence fault that reaches most of "
                       "another line's catalogue does NOT reach this one, and the structural claim is not "
                       "threatened from that direction. The arrest fault is the live one here, and it runs the "
                       "other way: arrest is credited with nothing rather than over-credited.".format(
                           len(capped), len(rows))}


# =====================================================================================================================
# A DEPTH READ FROM A RESPONSE RATE WHEN THE SAME TRIAL MEASURED CLEARANCE. The anti-KIT antibody's depth comes from
# its response share and is then cut 5.6x by the outcome calibration, because a response is not a cleared site. But
# its own trial looked for cells afterwards and reported what it found, and the two disagree in a direction the
# paper settles without needing any arithmetic.
# =====================================================================================================================


def the_antibody_s_depth_is_a_floor() -> dict:
    """Why the response-derived figure understates this agent, with the direction fixed and the size unresolvable.

    The sentence that settles it, from London 2017: the primary had no histologic evidence of tumour in 2 of 11
    dogs "DESPITE THE CONTINUED PRESENCE OF A PALPABLE MASS THROUGHOUT THE STUDY PERIOD". Those dogs contributed
    NOTHING to the response share -- the mass did not shrink -- and yet no tumour cells were found in it. So this
    agent's best outcomes occurred in dogs its response rate scores at zero, and a depth derived from that rate is
    a FLOOR on its true depth rather than an estimate of it.

    WHAT CANNOT BE DONE WITH THE CLEARANCE FIGURES, and the reason is the arm-matching rule. Converting "3 of 4
    node deposits clear" into logs needs the burden those dogs STARTED from, and they started from gross confirmed
    deposits while every founder count in this model is read off what remained after a complete excision. Running
    the Poisson conversion against this model's counts gives -0.151 logs at the primary and +0.622 at the node,
    and both are artefacts of the wrong denominator: a bigger starting burden means MORE logs were delivered, not
    fewer. The paper reports no tumour volumes, so the size of the understatement is not recoverable from it.
    """
    from . import closure
    from .agents import AGENTS
    a = AGENTS["kit_antibody"]
    return {
        "depth_the_model_uses": round(closure._log_kill(a), 4),
        "how_it_was_obtained": "the response share (3 of 6 at the tolerated dose), cut by the outcome calibration",
        "what_the_same_trial_measured": {
            "primary clear at histology": "2 of 11, with the mass still palpable in those dogs",
            "known node deposit clear at histology": "3 of 4"},
        "direction": "FLOOR. The clearances happened in dogs the response share scores at zero, so the response "
                     "share cannot be an upper bound on this agent's depth.",
        "why_the_size_is_not_recoverable": "The clearance was measured in dogs with GROSS disease while every "
                                           "founder count here is read off what remained after a complete excision. "
                                           "A larger starting burden means more logs delivered, not fewer, so the "
                                           "mismatch runs in the agent's favour -- but the paper reports no tumour "
                                           "volumes, so it cannot be turned into a number from this source.",
        "what_would_settle_it": "A clearance figure measured in the ADJUVANT setting, after a complete excision, "
                                "which is the arm this model is built on. Not a new assay of the same kind: the "
                                "same measurement in the matching arm.",
        "consequence_for_the_search": "The shortfall in the blood-borne compartment is being computed with this "
                                      "agent at a floor, so the gap is at most as large as reported and the "
                                      "search target is an upper bound.",
    }
