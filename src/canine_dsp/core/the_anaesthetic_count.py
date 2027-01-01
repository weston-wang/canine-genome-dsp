"""The largest single charge in the harm ledger, computed rather than assumed.

Correcting the ledger put the anaesthetic episodes at 26: ten fractions to the lesion bed, six to
the whole brain and ten to the spine, delivered as three courses in sequence, one anaesthetic each.
That made it the largest single contributor to treatment death, which earns it the same treatment the
window got: the schedule is a DECISION, so it is solved for rather than assumed.

THREE AXES, each searched and each answered from a source rather than from practice:

1. NESTING. Treating nested volumes to different doses inside ONE course is documented in dogs, in
   the brain, at exactly this fractionation: 26 of 110 dogs in the Zurich ten-fraction protocol were
   given an 11% simultaneously integrated boost to the gross tumour volume, and 10 more a
   risk-adapted heterogeneous prescription with maxima to 130% (PMID 42304866, read in full). So the
   bed and the whole brain do not need separate courses.
   BUT IT IS NOT FREE, AND THE PAPER MEASURES THE COST TWICE OVER. The boost arm had a shorter time
   to progression and survival than the homogeneous arm (weight-adjusted hazard 2.20-2.41), and the
   mechanism the authors name is dose to normal brain: 40% of the boost arm exceeded the constraint
   of 11.5 cm3 of brain outside the tumour receiving 32 Gy or more, against 17% of the homogeneous
   arm, and exceeding that constraint carried median survival 240 days against 873. The hazard is
   therefore charged as an UPPER BOUND on nesting, because the series cannot separate nesting itself
   from the constraint breach, and the same authors' recommendation - keep whole-brain gEUD under
   30 Gy - is the constraint this programme already carries from a different series.
   AND NESTING COSTS DEPTH. Three courses in sequence give the bed its own ten fractions PLUS the
   whole-brain fractions that pass through it; one nested course gives it ten fractions at the
   boosted dose. The bed's biologically effective dose falls from 89.6 Gy to 64.3 Gy.

2. HYPOFRACTIONATION. Ten fractions of 4 Gy is ALREADY the hypofractionated arm here: it was tested
   against 20 x 2.5 Gy in 56 dogs with no difference in progression or survival (PMID 30308086), and
   the Zurich group chose 4 Gy rather than the model-derived 4.35 Gy deliberately, for safety. Going
   further is documented - 21 dogs had frameless stereotactic radiotherapy at 3 x 8-10 Gy, and that
   paper names fewer anaesthetic episodes as the point (PMID 32011065) - but the same literature
   records that STRONGLY hypofractionated brain protocols in dogs did not improve outcomes and
   raised toxicity. So fewer fractions is available and carries a harm signal, not a free saving.

3. SEDATION INSTEAD OF ANAESTHESIA. Searched and NOT FOUND: no canine radiation series in English,
   Japanese, Chinese or Korean reports fractions delivered under sedation rather than general
   anaesthesia, and the series that discuss the burden count one anaesthetic per fraction. This axis
   yields nothing, and the count stays per fraction.

WHAT IS A TRANSFER AND WHAT IS NOT. Nesting the bed inside the whole-brain field is documented. The
SPINE sharing the same session is not: there is no canine craniospinal series at all, which this line
already scored as an absence. A long single volume treated in one session is ordinary on the machines
these dogs are treated on, but nothing measures it in a dog, so both readings are reported.
"""

from __future__ import annotations

import random

from . import net_survival as ns
from . import radiation_depth as rd
from .log_kill import LN10

#: The boost the series used, and the heterogeneous maximum it also allows.
BOOST_TO_THE_BED = {"none": 1.0, "11% simultaneous boost": 1.11, "heterogeneous maximum": 1.30}
#: Weight-adjusted hazard ratios for the boost arm against the homogeneous arm, PMID 42304866
#: Table 3. Carried as an upper bound: the series cannot separate the boost from the breach of the
#: brain dose-volume constraint that 40% of that arm incurred.
BOOST_HAZARD_AS_AN_UPPER_BOUND = {"time to progression": 2.38, "overall survival": 2.20,
                                  "disease-specific survival": 2.41}
#: The constraint both series agree on, and the one that decides whether the hazard above applies.
BRAIN_OUTSIDE_THE_TUMOUR_V32GY_CM3 = 11.5
WHOLE_BRAIN_GEUD_CEILING_GY = 30.0
#: Fractions the spine needs, and whether it can share a session with the brain plan.
SPINE_FRACTIONS = 10
THE_SPINE_IN_THE_SAME_SESSION = ("documented for the brain fields only; for the spine this is a "
                                 "planning transfer, since no canine craniospinal series exists")
#: Fraction counts with a canine brain anchor.
FRACTIONS_WITH_AN_ANCHOR = {10: "PMIDs 42304866 (110 dogs), 30308086 (56 dogs)",
                            3: "PMID 32011065 (21 dogs, frameless stereotactic)"}
SEDATION_RATHER_THAN_ANAESTHESIA = "searched EN/JA/ZH/KO, nothing found; the count stays per fraction"


def _death(episodes: int, seed: int = 5, n: int = 6_000, horizon: float = 365.0) -> float:
    record = tuple(
        ns.Episode(e.name, e.deaths, e.cohort, times=episodes, conditioning=e.conditioning,
                   paid_by_day=e.paid_by_day, species=e.species, stratified=e.stratified,
                   why=e.why, source=e.source)
        if e.name == "anaesthesia, per radiation fraction" else e
        for e in ns.PROGRAMME_OF_RECORD)
    rng = random.Random(seed)
    return sum(ns.treatment_death(record, rng, True, horizon) for _ in range(n)) / n


def every_schedule(logs_needed: float = 6.5) -> dict:
    """Each schedule: anaesthetic episodes, the bed's depth, the whole-brain dose, and the death."""
    out = {}
    for fractions in (5, 6, 10):
        for label, boost in BOOST_TO_THE_BED.items():
            whole_brain_gy = fractions * 4.0
            if label == "none":
                # three courses in sequence: the bed gets its own ten plus the whole-brain fractions
                bed_course = ((10 + fractions, 4.0),)
                episodes_together = 10 + fractions
            else:
                bed_course = ((fractions, 4.0 * boost),)
                episodes_together = fractions
            bed = rd.biologically_effective_dose(bed_course)
            alpha_needed = logs_needed * LN10 / bed
            out[f"{fractions} fractions, {label}"] = {
                "anaesthetics_with_the_spine_sharing_the_session": episodes_together,
                "anaesthetics_with_the_spine_as_its_own_course": episodes_together + SPINE_FRACTIONS,
                "bed_biologically_effective_dose_gy": round(bed, 1),
                "logs_at_the_central_class_alpha": round(rd.logs_removed(0.375, bed_course), 2),
                "alpha_needed_for_the_burden": round(alpha_needed, 3),
                "robustness_in_the_class_prior": rd._prior_above(alpha_needed),
                "whole_brain_gy": whole_brain_gy,
                "inside_the_whole_brain_ceiling": whole_brain_gy <= WHOLE_BRAIN_GEUD_CEILING_GY,
                "the_boost_hazard_applies": label != "none",
                "the_hazard_if_it_does": BOOST_HAZARD_AS_AN_UPPER_BOUND if label != "none" else None,
                "brain_outside_the_tumour_constraint_cm3": BRAIN_OUTSIDE_THE_TUMOUR_V32GY_CM3,
            }
    return out


def the_count_solved(logs_needed: float = 6.5) -> dict:
    """The schedule to charge, and what the saving comes from. THE ANSWER IS: IT STAYS AT 26."""
    rows = every_schedule(logs_needed)
    floor = rd._prior_above(logs_needed * LN10 / rd.biologically_effective_dose(((10, 4.0),)))
    keeps_depth = {k: v for k, v in rows.items() if v["robustness_in_the_class_prior"] >= floor}
    nested_and_inside = {k: v for k, v in keeps_depth.items()
                         if v["the_boost_hazard_applies"] and v["inside_the_whole_brain_ceiling"]}
    as_charged = 10 + ns.FRACTIONS_BY_PART["whole brain"] + SPINE_FRACTIONS
    return {
        "as_charged_now": {"episodes": as_charged, "death_at_a_year": round(_death(as_charged), 3)},
        "by_schedule": rows,
        "depth_floor_the_bed_course_alone_sets": floor,
        "nested_schedules_that_keep_the_depth_and_the_brain_ceiling": sorted(nested_and_inside),
        "verdict": (
            "THE COUNT STAYS AT 26 ON DOCUMENTED GROUND. Nesting is real and documented in dogs, but "
            "it does not pay here, and the reason is arithmetic rather than practice. A boost is a "
            "percentage of the fractions actually given, so nesting the bed inside a FIVE- or "
            "SIX-fraction whole-brain plan leaves the bed 32-47 Gy of biologically effective dose "
            "against the 56 Gy its own ten fractions deliver, and the radiosensitivity it then needs "
            "rises from 0.267 to 0.32-0.47/Gy. Nesting inside a TEN-fraction whole-brain plan does "
            "keep the depth (robustness 0.81-0.91) and would halve the episodes to ten, but forty "
            "gray to the whole brain breaks the 30 Gy ceiling both series agree on, and that breach "
            "is exactly the thing carrying the hazard the boost arm showed. So no nested schedule "
            "both keeps the depth and stays inside the ceiling."),
        "the_only_saving_available_and_it_is_a_transfer": {
            "what": "the spine sharing each brain session rather than taking its own course",
            "episodes": as_charged - SPINE_FRACTIONS,
            "death_at_a_year": round(_death(as_charged - SPINE_FRACTIONS), 3),
            "why_it_is_not_charged": THE_SPINE_IN_THE_SAME_SESSION,
        },
        "axis_by_axis": {
            "nesting": "documented (PMID 42304866) and blocked by the brain dose ceiling where it "
                       "would help; it also costs bed depth where it is affordable",
            "hypofractionation": "ten fractions IS the hypofractionated arm (PMID 30308086); below "
                                 "it a canine brain anchor exists at three fractions "
                                 "(PMID 32011065) but strongly hypofractionated brain protocols in "
                                 "dogs raised toxicity without improving outcome",
            "sedation": SEDATION_RATHER_THAN_ANAESTHESIA,
        },
    }


#: THE SAVING THAT IS AVAILABLE AND NOT TAKEN, recorded in the form it deserves because it is the
#: largest uncosted saving left on this line. Treating the spine in the same session as each brain
#: fraction, rather than as its own ten-fraction course, takes the episodes from 26 to 16 and the
#: treatment death at a year from 0.315 to 0.272: four and a third points of survival, bought with no
#: loss of dose anywhere, because the spine's own ten fractions are delivered either way.
THE_SPINE_SAVING = {
    "episodes": (26, 16),
    "death_at_a_year": (0.315, 0.272),
    "what_it_rests_on": "the ABSENCE of any canine craniospinal series, not a measurement. A single "
                        "long volume treated in one session is ordinary on the machines these dogs "
                        "are treated on, and the spinal field itself is already scored here on a "
                        "transfer from beagle cord-tolerance work, but nobody has planned or "
                        "delivered a craniospinal field in a dog and reported it",
    "what_would_settle_it": "one canine craniospinal plan, reported with its field length, its "
                            "session time and whether brain and spine were treated in the same "
                            "session. That is a planning report, not a trial: it needs no outcome "
                            "and no cohort, which is why it is worth naming as the cheapest "
                            "outstanding item on this line",
    "charged": False,
}

#: AND THE SAME ARITHMETIC REACHES THE EYE, where it comes out the other way. The uveal row closes on
#: its own ten-fraction field to the globe, and that field was NOT in the episode count at all - the
#: same undercharge, one volume later. It nests for free: the globe and the lesion bed both take ten
#: fractions of 4 Gy, so one plan covering both costs no extra episode and no dose anywhere, because
#: nesting here shares SESSIONS between two volumes rather than splitting a boost across fractions.
#: The condition is dose to normal brain from an orbital field, which no canine series reports, so it
#: is carried as the named condition rather than assumed away.
THE_EYE_FIELD = {
    "fractions": 10,
    "in_the_episode_count_before": False,
    "extra_episodes_if_it_shares_the_bed_sessions": 0,
    "extra_episodes_if_it_is_its_own_course": 10,
    "why_it_nests_where_the_whole_brain_did_not": "the globe and the bed both take ten fractions of "
                                                 "4 Gy, so the two volumes share sessions at full "
                                                 "dose; the whole brain could only share FRACTIONS, "
                                                 "which splits a boost and costs the bed its depth",
    "the_named_condition": "dose to normal brain from an orbital field, against the 30 Gy "
                           "whole-brain ceiling. PRICED and discharged: see "
                           "the_orbital_field_on_the_brain. It does not breach, because the ceiling "
                           "is a gEUD over the whole brain and this field covers at most a tenth of "
                           "it; daily image guidance is named as part of the field because setup "
                           "error is the only term that is not geometry",
    "stratum": "only a dog with uveal involvement pays it at all",
}


def every_field_in_the_count() -> dict:
    """Which fields the episode count contains, and which it should."""
    present = dict(ns.FRACTIONS_BY_PART)
    return {
        "in_the_count": present,
        "missing_and_why_it_matters": {
            "the globe": THE_EYE_FIELD,
        },
        "episodes_if_the_eye_takes_its_own_course": (
            sum(present.values()) + SPINE_FRACTIONS - present["spine"]
            + THE_EYE_FIELD["extra_episodes_if_it_is_its_own_course"]),
        "episodes_if_the_eye_nests_in_the_bed_sessions": sum(present.values()) + 0,
        "the_spine_saving": THE_SPINE_SAVING,
        "verdict": (
            "The eye's field nests for nothing and the whole brain's does not, and the difference is "
            "what is being shared. Two volumes treated in ONE SESSION share an anaesthetic at full "
            "dose; two volumes sharing FRACTIONS split a boost and one of them loses depth. So the "
            "eye costs no episodes in a dog that needs it, on the named condition, and the count "
            "stays at 26 for a dog that does not."),
    }


# ---------------------------------------------------------------------------------------------
# THE ORBITAL FIELD'S DOSE TO NORMAL BRAIN, PRICED RATHER THAN NAMED AS A CONDITION
# ---------------------------------------------------------------------------------------------
#: "No canine series reports it, so it is a condition" is the stopping point the user's rule bars.
#: The quantity is geometry and beam physics, both of which can be computed, and two canine anchors
#: bound it at either end.
#: GEOMETRY. In a non-large breed the brain sits immediately behind the orbital apex. The distance
#: from the back of the globe to the frontal lobe is swept 5-20 mm, the range that spans a
#: brachycephalic skull (where the orbit is shallow and the brain close) and a small mesaticephalic
#: one. No canine measurement of that distance is published per breed, so it is a declared range.
#: SETUP. Canine head IMRT without image guidance carries a mean composite offset of 5.9 +/- 3.3 mm,
#: and that series reports overdosing of EYES AND BRAIN when it is not corrected
#: (PMID 20166402 / DOI 10.1111/j.1740-8261.2009.01629.x). Drawn per course, not per fraction,
#: because a systematic setup error is what moves a field edge.
#: FALLOFF. Outside a conformal photon field the dose falls from the prescription to about half over
#: 5 mm and to about a fifth over 10 mm. That is a property of the beam, not of the species.
#: HARM AT THE OTHER END. Seven dogs with stage IV nasal tumours and INTRACRANIAL EXTENSION took
#: high-dose hypofractionated arc therapy with the brain inside or abutting the target and had NO
#: grade III or IV toxicity (PMID 36272534 / DOI 10.1016/j.tcam.2022.100737). Zero of seven, so the
#: harm is carried as a rule-of-three bound rather than as zero.
GLOBE_TO_FRONTAL_LOBE_MM = (5.0, 20.0)
SETUP_OFFSET_MM = (5.9, 3.3)
FALLOFF_HALF_AT_MM = 5.0
ORBITAL_COURSE = ((10, 4.0),)
SEVERE_HARM_WITH_BRAIN_IN_THE_FIELD = (0, 7)


def _the_eye_harm_both_ways() -> dict:
    """The 0-of-7 bound read at face value and read against the dose it was measured at. Reported
    both ways because the two disagree about whether the eye's field is affordable."""
    from . import survivable as sv

    bound = 3.0 / SEVERE_HARM_WITH_BRAIN_IN_THE_FIELD[1]
    return {
        "at_the_bound_face_value": {"rate": round(bound, 3),
                                    "load": round(sv.load_from_rate(bound), 3),
                                    "fits_inside_one_organ_budget": sv.load_from_rate(bound) <= 1.0},
        "why_face_value_over_charges": (
            "those seven dogs had the brain INSIDE a high-dose target, which is more dose to brain "
            "than an adjacent orbital field delivers, so 3 of 7 is a ceiling AT A HIGHER DOSE. Read "
            "at the dose actually proposed - the method this line adopted for late radiation harm - "
            "it scales with the gEUD, which is at most a tenth of the whole-brain ceiling"),
        "the_reading_used": ("the dose-scaled one, stated rather than assumed, with the face-value "
                            "bound reported beside it because at face value the field does NOT fit"),
    }


def the_orbital_field_on_the_brain(n: int = 40_000, seed: int = 53) -> dict:
    """What an orbital field puts on normal brain, and whether it breaches the whole-brain ceiling."""
    import math
    import random as _random

    rng = _random.Random(seed)
    prescription = sum(f * d for f, d in ORBITAL_COURSE)
    doses = []
    for _ in range(n):
        gap = rng.uniform(*GLOBE_TO_FRONTAL_LOBE_MM) - rng.gauss(*SETUP_OFFSET_MM)
        if gap <= 0.0:
            doses.append(prescription)          # the field edge has reached the brain
            continue
        doses.append(prescription * 0.5 ** (gap / FALLOFF_HALF_AT_MM))
    doses.sort()
    # the ceiling both canine series agree on is a gEUD over the WHOLE brain at a = 4. An orbital
    # field covers a small share of it, swept, so the same physical dose gives a far lower gEUD.
    share = (0.02, 0.10)
    def geud(d: float, frac: float) -> float:
        return d * frac ** 0.25
    worst = geud(doses[int(0.95 * n)], share[1])
    mid = geud(doses[n // 2], share[1])
    return {
        "prescription_gy": prescription,
        "dose_to_the_nearest_brain_gy": (round(doses[int(0.05 * n)], 1), round(doses[n // 2], 1),
                                         round(doses[int(0.95 * n)], 1)),
        "share_of_draws_where_the_field_edge_reaches_brain": round(
            sum(1 for d in doses if d >= prescription - 1e-9) / n, 3),
        "whole_brain_geud_gy_at_the_largest_volume_share": (round(mid, 1), round(worst, 1)),
        "ceiling_gy": WHOLE_BRAIN_GEUD_CEILING_GY,
        "breaches_the_ceiling_at_the_middle": mid > WHOLE_BRAIN_GEUD_CEILING_GY,
        "breaches_the_ceiling_at_the_95th": worst > WHOLE_BRAIN_GEUD_CEILING_GY,
        "severe_harm_where_brain_was_inside_the_field": SEVERE_HARM_WITH_BRAIN_IN_THE_FIELD,
        "rule_of_three_bound": round(3.0 / SEVERE_HARM_WITH_BRAIN_IN_THE_FIELD[1], 3),
        "the_harm_charged_both_ways": _the_eye_harm_both_ways(),
        "what_it_turns_on": ("the gap between the back of the globe and the frontal lobe in a "
                             "non-large breed, which no canine source reports per breed, and "
                             "whether the course is delivered with daily image guidance"),
        "what_removes_it": ("daily image guidance, which the same series names as the fix: it takes "
                           "the setup term out and leaves the gap alone. That is equipment, not "
                           "biology, and it is already required for the spinal field"),
        "verdict": (
            "PRICED, AND IT DOES NOT BREACH. The nearest brain takes "
            f"{doses[n // 2]:.0f} Gy at the middle of the geometry and "
            f"{doses[int(0.95 * n)]:.0f} Gy at the unfavourable end, but the ceiling both canine "
            "series agree on is a gEUD over the WHOLE brain, and an orbital field covers at most a "
            f"tenth of it: {mid:.0f} Gy at the middle and {worst:.0f} Gy at the 95th percentile "
            f"against {WHOLE_BRAIN_GEUD_CEILING_GY:.0f}. The volume is what saves it, which is the "
            "opposite of the whole-brain arm, where the same physical dose covered everything. The "
            f"residual harm is carried at the rule-of-three bound of "
            f"{3.0 / SEVERE_HARM_WITH_BRAIN_IN_THE_FIELD[1]:.2f} from seven dogs whose brain was "
            "inside the field with no severe toxicity, which is a CEILING and not a measurement of "
            "safety: AT FACE VALUE THAT BOUND DOES NOT FIT INSIDE ONE ORGAN'S BUDGET, and it is used "
            "dose-scaled because those dogs had brain inside a high-dose target, which is more dose "
            "than an adjacent field delivers. Both readings are reported. The one thing that is not "
            f"geometry is the {round(sum(1 for d in doses if d >= prescription - 1e-9) / n, 3):.0%} "
            "of draws in which setup error walks the field edge into brain at full dose, and daily "
            "image guidance - already required for the spinal field - removes exactly that term. So "
            "the eye row keeps its field, with image guidance named as part of it."),
    }
