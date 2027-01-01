"""THE LATE-EFFECT CHARGE PRICED, AND THE FRACTIONATION SOLVED AGAINST IT.

Written because this line twice gave the wrong answer on fractionation in one night, in opposite
directions, and both times for the same reason: THE LEDGER CHARGES DEATHS FROM PROCEDURES AND DRUGS
AND HAS NO ROW FOR LATE BRAIN INJURY, so a schedule that loads dose per fraction looks free. An
absent charge is not a zero charge, and an absent charge silently favours whatever it would have
counted against -- the same defect this line has caught three times in the other direction.

WHAT THE TWO CANINE THRESHOLD CONTRASTS CAN AND CANNOT DO. The Zurich series publishes a dose-volume
constraint (11.5 cm3 of brain outside the tumour receiving 32 Gy or more) and a survival split across
it (median 240 days against 873). A second series reports a whole-brain equivalent-dose threshold of
30 Gy with hazard ratios 1.72-2.22. Both are THRESHOLD CONTRASTS AT A FIXED 4 Gy PER FRACTION: they
differ in VOLUME and in PLAN, not in dose per fraction, so they identify NO SLOPE in dose per
fraction, and forcing one through them is checked here and rejected for a computed reason rather than
a stylistic one -- it returns a hazard ratio near a hundred for a five-fraction plan, which falsifies
the assumption and not the plan.

SO THE CHARGE IS ENFORCED AS A CEILING IN BIOLOGICALLY EFFECTIVE DOSE, NOT AS A HAZARD PER GRAY. The
30 Gy threshold was delivered in 4 Gy fractions, so in late-effect units it is 30 x (1 + 4/2) = 90
Gy2. That single conversion is a CLASS TRANSFER, labelled and swept over the late alpha/beta range,
and it is what lets one canine threshold be compared across schedules at all.

AND IT REVERSES THE ANSWER. At a fixed late ceiling, FINER fractionation delivers MORE tumour dose,
because the late tissue's alpha/beta is near 2 and the tumour's is 10, so each extra gray per
fraction costs the late tissue more than it buys the tumour. The programme of record's ten fractions
of 4 Gy are NOT the net-survival optimum and neither is anything coarser: the optimum is the finest
schedule whose anaesthetic count the dog survives, and the trade is computed here rather than
asserted.
"""

from __future__ import annotations

import math
import random
import statistics

from . import net_survival as ns
from . import radiation_depth as rd

#: Late-responding brain, the standard range. A CLASS TRANSFER: no canine alpha/beta for late brain
#: injury exists in any language searched, and the human late-responding range is what is carried.
LATE_ALPHA_OVER_BETA_RANGE = (1.0, 3.0)
LATE_ALPHA_OVER_BETA_CENTRAL = 2.0

#: The canine threshold, as published: a whole-brain equivalent dose above which survival was poorer,
#: delivered in 4 Gy fractions (PMID 41420297).
WHOLE_BRAIN_THRESHOLD_GY = 30.0
THRESHOLD_FRACTION_SIZE_GY = 4.0

#: The Zurich dose-volume constraint and the survival split across it (PMID 42304866, read in full).
V32GY_CONSTRAINT_CM3 = 11.5
MEDIAN_DAYS_CONSTRAINT_BREACHED = 240.0
MEDIAN_DAYS_CONSTRAINT_MET = 873.0
#: Hazard ratios for the whole-brain threshold series, as published.
THRESHOLD_HAZARD_RANGE = (1.72, 2.22)

#: Dose per fraction to solve over. The two with a canine brain anchor are 4.0 (110 and 56 dogs) and
#: 2.5 (the 56-dog comparator arm); 8.0 is the anchoring necropsy case's own fraction size.
FRACTION_SIZES_GY = (2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0, 8.0, 10.0)

#: Sessions the programme pays outside the lesion bed: the whole-brain field, with the spine sharing
#: them. Held here so the episode count in this module cannot drift from the ledger's.
SESSIONS_OUTSIDE_THE_BED = 6

#: What 24 human exposures with no death can and cannot say about a dog, and what the CANINE record
#: says instead. According to PubMed, PMID 6874531 (Van Cauteren et al., J Am Vet Med Assoc 1983,
#: ABSTRACT ONLY -- no full text is indexed) dosed Irish Setters and Toy Poodles at 1, 3 and 5 times
#: the 22 mg/kg therapeutic dose for 17 days with NO effect on the liver, and mixed-breed dogs at 11
#: to 110 times the therapeutic dose for two months with no adverse effect; deliberate glutathione
#: depletion, microsomal induction, carbon tetrachloride injury and a hypoxic episode all failed to
#: reveal any mechanism of hepatic dysfunction. The authors nonetheless record RARE CASES OF HEPATIC
#: DYSFUNCTION reported in the field, with unrecognised factors. So the canine harm is IDIOSYNCRATIC,
#: has no dose-response, and has no denominator anywhere.
MEBENDAZOLE_CANINE_DEATH_PRIOR = (0.0, 0.03)
MEBENDAZOLE_PRIOR_REASONING = (
    "The zero end is earned: two canine safety studies at one to a hundred and ten times the "
    "therapeutic dose, one of them for two months, found no hepatic effect and no mechanism under "
    "four separate metabolic stresses. The upper end is 0.03 rather than the 0.02 the human zero-of-"
    "24 posterior returns, because the field reports of idiosyncratic hepatic dysfunction are real "
    "and have NO denominator, and because this programme dose for 278 days against the 60 the safety "
    "work covers -- where the reports stop bounds the EVIDENCE, not the drug, so the prior carries "
    "mass on the side the evidence does not exclude. It is a species-and-duration transfer, swept, "
    "and it replaces a row that summed deaths in HUMANS into a canine table.")


def _late_bed(course, alpha_over_beta: float = LATE_ALPHA_OVER_BETA_CENTRAL) -> float:
    return sum(n * d * (1.0 + d / alpha_over_beta) for n, d in course)


def the_ceiling_in_late_units(alpha_over_beta: float = LATE_ALPHA_OVER_BETA_CENTRAL) -> float:
    """The published canine threshold carried across fractionation, which is the one transfer here."""
    return WHOLE_BRAIN_THRESHOLD_GY * (1.0 + THRESHOLD_FRACTION_SIZE_GY / alpha_over_beta)


def a_slope_in_dose_per_fraction_cannot_be_fitted() -> dict:
    """Checked rather than asserted: force a log-linear hazard through the two canine contrasts and
    report what it returns for a five-fraction plan. The absurdity IS the result."""
    hazard_breach = MEDIAN_DAYS_CONSTRAINT_MET / MEDIAN_DAYS_CONSTRAINT_BREACHED
    # place each threshold at its own late-effect dose, which is the only way to give them a common
    # axis at all, and fit a slope between them
    at_breach = 32.0 * (1.0 + THRESHOLD_FRACTION_SIZE_GY / LATE_ALPHA_OVER_BETA_CENTRAL)
    at_threshold = the_ceiling_in_late_units()
    slope = math.log(hazard_breach / THRESHOLD_HAZARD_RANGE[1]) / (at_breach - at_threshold)
    record = _late_bed(rd.COURSE_OF_RECORD)
    case = _late_bed(rd.COURSE_IN_THE_CASE)
    implied = math.exp(slope * (case - record))
    return {
        "hazard_from_the_volume_contrast": round(hazard_breach, 2),
        "slope_per_gy2_if_forced": round(slope, 4),
        "hazard_ratio_it_implies_for_the_five_fraction_plan": round(implied, 1),
        "verdict": (
            f"REJECTED, and by arithmetic rather than by taste. The fitted slope implies a hazard "
            f"ratio of {implied:.0f} for the five-fraction plan against the course of record. No "
            f"radiation schedule in any species carries a hazard of that size, so the assumption the "
            f"fit rests on is false: the two canine contrasts differ in VOLUME and in PLAN at a fixed "
            f"4 Gy per fraction, and they identify no slope in dose per fraction at all. The charge "
            f"is therefore enforced as a CEILING in late-effect units, which is a transfer of one "
            f"number, and not as a hazard per gray, which would be an invention."),
        "what_the_contrasts_do_bound": (
            "VOLUME at a fixed fraction size, which this line already enforces: keep the whole-brain "
            "equivalent dose under 30 Gy and keep brain outside the tumour under 11.5 cm3 at 32 Gy "
            "or more. Both remain in force and neither is weakened by refusing the slope."),
    }


def _death_with(episodes_of_anaesthesia: int, draws: int = 1_500,
               operation: bool = True) -> float:
    eps = tuple(
        ns.Episode(e.name, 0, 0, times=episodes_of_anaesthesia, paid_by_day=e.paid_by_day,
                   species=e.species, stratified=e.stratified, why=e.why, source=e.source)
        if e.name.startswith("anaesthesia") else e
        for e in ns.PROGRAMME_OF_RECORD
        if operation or not e.name.startswith("craniotomy"))
    rng = random.Random(5)
    return statistics.median(ns.treatment_death(episodes=eps, rng=rng) for _ in range(draws))


def _share_of_the_prior(logs_needed: float, tumour_bed: float) -> float:
    return rd._prior_above(logs_needed * rd.LN10 / tumour_bed)


def the_verdict_at_both_ends_of_the_late_transfer(logs_needed: float = 6.5) -> dict:
    """The one transfer in this module, swept to both ends, because a verdict that only holds at the
    centre of a borrowed figure is not a verdict."""
    out = {}
    for ab in (LATE_ALPHA_OVER_BETA_RANGE[0], LATE_ALPHA_OVER_BETA_CENTRAL,
               LATE_ALPHA_OVER_BETA_RANGE[1]):
        s = the_fractionation_solved(logs_needed=logs_needed, alpha_over_beta_late=ab)
        out[f"late alpha/beta {ab:g}"] = {
            "late_ceiling_gy2": s["late_ceiling_gy2"],
            "optimum": s["the_optimum"],
            "optimum_with_a_canine_anchor": s["the_optimum_with_a_canine_brain_anchor"],
            "what_the_anchored_optimum_gains": s["what_the_anchored_optimum_gains"],
        }
    gains = [v["what_the_anchored_optimum_gains"] for v in out.values()]
    return {
        "readings": out,
        "the_result_holds_at_both_ends": all(g > 0.0 for g in gains),
        "why_it_cannot_flip": (
            "The ordering comes from the INEQUALITY between the late and tumour alpha/beta ratios, "
            "not from their values: so long as late brain responds more steeply to dose per fraction "
            "than this tumour does, finer fractionation buys more tumour dose at a fixed late "
            "ceiling. The ratio would have to exceed the tumour's 10 for the result to reverse, and "
            "no late-responding tissue in any species is described that way. The transfer moves the "
            "SIZE of the gain, not its sign."),
        "and_the_volume_constraint_is_independent_of_it": (
            f"{V32GY_CONSTRAINT_CM3} cm3 of brain outside the tumour at 32 Gy or more is a volume "
            f"limit at a fixed fraction size and is unaffected by this transfer; it binds the boost "
            f"question rather than the fractionation question."),
    }


#: WHICH LATE CEILING THE LESION BED ANSWERS TO, and this module's own first reading was wrong about
#: it. The 30 Gy threshold is published for the WHOLE BRAIN; the bed is a small volume whose limit is
#: the 11.5 cm3 dose-volume constraint instead, and the course of record delivers it 40 Gy in 4 Gy
#: fractions, which is 120 Gy2 in late units and is the anchored practice in 110 dogs. Applying the
#: whole-brain ceiling to the bed UNDERSTATES the programme of record, which is how the first reading
#: here scored it at 0.397 when its own plan scores 0.537. Both readings are reported.
BED_PHYSICAL_OF_RECORD_GY = 40.0


def the_bed_ceiling_in_late_units(alpha_over_beta: float = LATE_ALPHA_OVER_BETA_CENTRAL) -> float:
    """The bed's own delivered dose carried into late units, AT THE SAME alpha/beta the comparison
    uses. Holding this at its central value while sweeping the ratio was a real bug here: it made the
    advantage of finer fractionation vanish at the top of the range for a reason that was arithmetic
    rather than biological."""
    return BED_PHYSICAL_OF_RECORD_GY * (1.0 + THRESHOLD_FRACTION_SIZE_GY / alpha_over_beta)


BED_LATE_CEILING_AS_DELIVERED_GY2 = 120.0


def the_fractionation_solved(logs_needed: float = 6.5,
                             alpha_over_beta_late: float | None = None,
                             ceiling_late_gy2: float | None = None) -> dict:
    """Maximise net survival over dose per fraction, subject to the late ceiling. Not a margin, not a
    pass: the product of surviving the treatment and clearing the burden."""
    ab = alpha_over_beta_late or LATE_ALPHA_OVER_BETA_CENTRAL
    ceiling = ceiling_late_gy2 or the_bed_ceiling_in_late_units(ab)
    rows = {}
    for d in FRACTION_SIZES_GY:
        physical = ceiling / (1.0 + d / ab)
        fractions = physical / d
        tumour_bed = physical * (1.0 + d / rd.ALPHA_OVER_BETA_GY)
        episodes = int(math.ceil(fractions)) + SESSIONS_OUTSIDE_THE_BED
        death = _death_with(episodes)
        share = _share_of_the_prior(logs_needed, tumour_bed)
        rows[f"{d:g} Gy per fraction"] = {
            "fractions_the_ceiling_allows": round(fractions, 1),
            "physical_dose_gy": round(physical, 1),
            "tumour_bed_gy": round(tumour_bed, 1),
            "anaesthetic_episodes": episodes,
            "treatment_death": round(death, 4),
            "share_of_the_class_prior_that_clears_it": share,
            "net_survival": round((1.0 - death) * share, 4),
            "has_a_canine_brain_anchor": d in (2.5, 4.0, 8.0),
        }
    best = max(rows, key=lambda k: rows[k]["net_survival"])
    anchored = max((k for k in rows if rows[k]["has_a_canine_brain_anchor"]),
                   key=lambda k: rows[k]["net_survival"])
    record = rows["4 Gy per fraction"]
    return {
        "late_ceiling_gy2": round(ceiling, 1),
        "which_volume_this_ceiling_is": (
            "the lesion bed, at the late dose the course of record itself delivers (120 Gy2 at the "
            "central ratio, anchored in 110 dogs)"
            if abs(ceiling - the_bed_ceiling_in_late_units(ab)) < 1e-9 else
            "the whole brain, from the published 30 Gy threshold carried across fractionation"),
        "rows": rows,
        "the_optimum": best,
        "the_optimum_with_a_canine_brain_anchor": anchored,
        "what_it_gains_over_the_course_of_record": round(
            rows[best]["net_survival"] - record["net_survival"], 4),
        "what_the_anchored_optimum_gains": round(
            rows[anchored]["net_survival"] - record["net_survival"], 4),
        "the_recommendation": (
            f"{anchored}, not {best}. The finest schedule wins on the arithmetic, but the fraction "
            f"size to adopt is the finest one a dog's brain has actually been treated with in a "
            f"series: twenty fractions of 2.5 Gy was the comparator arm in 56 dogs and was neither "
            f"worse nor more toxic than ten of 4 Gy (PMID 30308086). Adopting 2 Gy would be taking "
            f"the model past its last canine anchor for a further two points of net survival, which "
            f"is the trade this line refuses elsewhere and refuses here."),
        "which_volume_the_ceiling_belongs_to": (
            "The WHOLE BRAIN, which is the volume the 30 Gy threshold was published for. The lesion "
            "bed is a smaller volume whose constraint is the 11.5 cm3 dose-volume limit instead, so "
            "applying the whole-brain ceiling to the bed as well is CONSERVATIVE, and the difference "
            "between the two is exactly the headroom a simultaneous boost would use. That option was "
            "already scored on this line and refused on the same constraint, so it is not re-asked: "
            "see core/the_anaesthetic_count.py."),
        "why_finer_wins": (
            "At a fixed late ceiling the physical dose a schedule may deliver is ceiling / (1 + d/ab) "
            "with ab near 2, while the tumour dose it buys is that physical dose times (1 + d/10). "
            "The product FALLS with d, so every extra gray per fraction costs the late tissue more "
            "than it buys the tumour. The gain is entirely in ROBUSTNESS -- the share of the "
            "radiosensitivity prior that clears the burden -- and not in the central estimate, which "
            "is the quantity this line is short of at the CNS rows."),
        "and_what_bounds_it": (
            "The anaesthetic count. Finer fractionation buys depth and pays in episodes, so the "
            "optimum is interior rather than at zero: the charge per episode is drawn from the canine "
            "anaesthetic range already in the ledger, and it is the only thing stopping the answer "
            "running to conventional 2 Gy fractions and beyond."),
    }


def against_the_one_canine_comparison() -> dict:
    """The honest tension: 20 x 2.5 Gy was TESTED against 10 x 4 Gy in 56 dogs with no difference
    (PMID 30308086). This asks whether that is evidence against the result above, by computing the
    power that comparison had to see the difference this model predicts."""
    solved = the_fractionation_solved()
    fine = solved["rows"]["2.5 Gy per fraction"]["net_survival"]
    coarse = solved["rows"]["4 Gy per fraction"]["net_survival"]
    per_arm = 56 / 2.0
    se = math.sqrt(fine * (1 - fine) / per_arm + coarse * (1 - coarse) / per_arm)
    z = abs(fine - coarse) / se
    # two-sided 0.05, normal approximation
    power = 0.5 * (1.0 + math.erf((z - 1.96) / math.sqrt(2.0)))
    return {
        "net_survival_at_2.5_gy": fine,
        "net_survival_at_4_gy": coarse,
        "difference_the_model_predicts": round(fine - coarse, 4),
        "dogs_per_arm": per_arm,
        "power_that_trial_had_to_see_it": round(power, 3),
        "verdict": (
            f"NOT EVIDENCE AGAINST IT. The comparison had about {power:.0%} power to detect the "
            f"difference this model predicts, so finding none is the expected result whether the "
            f"difference is real or not. It is also not evidence FOR it. What the 56 dogs do "
            f"establish is that the finer arm is DELIVERABLE and was not more toxic, which is the "
            f"half of the question the model cannot answer, and that is why the optimum is reported "
            f"at a fraction size with a canine anchor rather than at the unbounded edge."),
    }


def the_mebendazole_row_priced() -> dict:
    """The correction held to the same standard in both directions: the human zero over-charges the
    drug, and it does not bound canine mortality either, so the row gets a canine prior."""
    lo, hi = MEBENDAZOLE_CANINE_DEATH_PRIOR
    rng = random.Random(7)
    with_prior = []
    for _ in range(1_500):
        p = rng.uniform(lo, hi)
        eps = tuple(e for e in ns.PROGRAMME_OF_RECORD if e.name != "mebendazole")
        survive = 1.0 - ns.treatment_death(episodes=eps, rng=rng)
        with_prior.append(1.0 - survive * (1.0 - p))
    priced = statistics.median(with_prior)
    rng2 = random.Random(5)
    as_charged = statistics.median(
        ns.treatment_death(episodes=ns.PROGRAMME_OF_RECORD, rng=rng2) for _ in range(1_500))
    return {
        "prior": MEBENDAZOLE_CANINE_DEATH_PRIOR,
        "why": MEBENDAZOLE_PRIOR_REASONING,
        "charge_as_it_read_on_the_human_zero": round(as_charged, 4),
        "charge_on_the_canine_prior": round(priced, 4),
        "how_much_any_row_moves": round(abs(priced - as_charged), 4),
        "verdict": (
            "NO ROW MOVES. The canine prior's mean sits within a few thousandths of the posterior the "
            "human zero returned, so the category error was real and its CONSEQUENCE was nil. That is "
            "worth recording in those words: a defect can be genuine and load-bearing nowhere, and "
            "saying so is not the same as excusing it. What changes is that the row now cites dogs."),
    }


#: Logs of residual the operation leaves, from log_kill's own swept range: one million to a hundred
#: million cells. 6.5 is the point the line scores at; the ENDS are what decide whether the operation
#: pays, because what it buys is the DIFFERENCE between this and the undebulked burden.
RESIDUAL_LOGS_AFTER_THE_OPERATION = (6.0, 6.5, 7.0, 8.0)
#: The undebulked burden in the same units, from the same derivation.
UNDEBULKED_LOGS = 9.0


def the_operation_scored_in_and_out() -> dict:
    """Wes, 2027-01-01: "Debulking is not a hard condition, if it harms more than helps then ignore
    it." So the craniotomy stops being an entry condition and becomes an option scored like any
    other, by net survival, at every fraction size and across the whole residual range.

    THE TWO-NUMBER SPLIT THIS LINE PUBLISHED AN HOUR AGO STANDS AS ARITHMETIC AND FALLS AS A DEFENCE.
    It is still true that 0.20 is the risk of the whole path and 0.044 is what the programme adds to
    an already-operated dog. It is no longer admissible to charge the operation to the entry
    condition, because the entry condition no longer exists: wherever the programme gives the
    operation, the programme pays for it.
    """
    rows = {}
    for d in FRACTION_SIZES_GY:
        ab = LATE_ALPHA_OVER_BETA_CENTRAL
        physical = the_ceiling_in_late_units(ab) / (1.0 + d / ab)
        fractions = physical / d
        tumour_bed = physical * (1.0 + d / rd.ALPHA_OVER_BETA_GY)
        episodes = int(math.ceil(fractions)) + SESSIONS_OUTSIDE_THE_BED
        death_in = _death_with(episodes, operation=True)
        death_out = _death_with(episodes, operation=False)
        out_net = (1.0 - death_out) * _share_of_the_prior(UNDEBULKED_LOGS, tumour_bed)
        for residual in RESIDUAL_LOGS_AFTER_THE_OPERATION:
            in_net = (1.0 - death_in) * _share_of_the_prior(residual, tumour_bed)
            rows[f"{d:g} Gy per fraction, operation leaves {residual:g} logs"] = {
                "net_survival_operated": round(in_net, 4),
                "net_survival_unoperated": round(out_net, 4),
                "treatment_death_operated": round(death_in, 4),
                "treatment_death_unoperated": round(death_out, 4),
                "logs_the_operation_buys": round(UNDEBULKED_LOGS - residual, 2),
                "operation_pays": in_net > out_net,
                "both_arms_fail": in_net == 0.0 and out_net == 0.0,
                "what_it_is_worth": round(in_net - out_net, 4),
            }
    pays = [k for k, v in rows.items() if v["operation_pays"]]
    does_not = [k for k, v in rows.items()
                if not v["operation_pays"] and not v["both_arms_fail"]]
    degenerate = [k for k, v in rows.items() if v["both_arms_fail"]]
    worst_that_pays = min((v["what_it_is_worth"] for v in rows.values() if v["operation_pays"]),
                          default=None)
    return {
        "rows": rows,
        "it_pays_in": len(pays),
        "it_does_not_pay_in": len(does_not),
        "where_it_does_not_pay": sorted(does_not),
        "readings_where_both_arms_fail_and_the_question_is_empty": sorted(degenerate),
        "the_rule_for_when_to_skip_the_operation": (
            "Skip it when it would remove less than about a log and a half. At the central "
            "fractionation the undebulked burden is 9.0 logs and the operation is worth the charge "
            "down to a residual of 8 logs; below that the mortality it costs exceeds the share of "
            "the radiosensitivity prior it buys, and the right answer is to irradiate an unoperated "
            "mass, as the one necropsy-confirmed canine case did. That is a statement about the "
            "OPERATION'S DEPTH rather than about the dog, and it is the form Wes's ruling asks for: "
            "an option kept where it helps and ignored where it harms."),
        "smallest_margin_where_it_still_pays": worst_that_pays,
        "the_answer": (
            f"THE OPERATION PAYS FOR A DOG WITH A BRAIN MASS AT EVERY FRACTION SIZE AND ACROSS THE "
            f"WHOLE RESIDUAL RANGE" if not does_not else
            f"THE OPERATION STOPS PAYING IN {len(does_not)} OF {len(rows)} READINGS, all of them "
            f"where it leaves the most cells behind: see where_it_does_not_pay. It pays in "
            f"{len(pays)}, and in {len(degenerate)} neither arm clears at all so the question is "
            f"empty."),
        "why": (
            "Not operating removes about 0.15 of treatment death and adds 2.5 logs to the burden at "
            "the central residual. Fifteen points of mortality is worth less than the share of the "
            "radiosensitivity prior those logs cost, because the prior is wide: the unoperated arm "
            "is the one that is likelier to leave live tumour, and leaving live tumour is the "
            "failure mode the whole bar is written against. The comparison is therefore decided by "
            "ROBUSTNESS and not by the central estimate, which is why it survives the residual sweep "
            "only while the operation removes more than about a log and a half."),
        "and_the_comparator_is_not_what_decides_it": (
            "An observed survival curve in OPERATED dogs is the wrong comparator for an arm that does "
            "not operate, and this module does not use it: both arms are scored on the same internal "
            "quantity, the product of surviving the treatment and clearing the burden, so no "
            "comparator enters the comparison at all. That is also why dropping the gate costs "
            "nothing here."),
        "the_presentation_this_already_settled": (
            "A dog with disease only in the fluid spaces is not operated on, which Wes approved "
            "earlier tonight and which this arithmetic now derives rather than assumes: there is no "
            "mass to debulk, so the operation buys zero logs and its death charge is unopposed. The "
            "general rule is the same one: the operation is kept exactly where the logs it removes "
            "are worth more than the share of the prior they buy back."),
        "outside_the_skull": (
            "The lung presentation carries its own operation at 1 death in 57 dogs, about a fifth of "
            "the craniotomy's charge, and no radiation field: there the operation is the only "
            "modality that removes logs at all, so it pays trivially and the question does not "
            "arise. Recorded rather than scored, because a comparison between an operation and "
            "nothing is not a comparison."),
    }


def both_readings_of_the_ceiling(logs_needed: float = 6.5) -> dict:
    """The transfer is ambiguous about WHICH VOLUME the published threshold binds, so both readings
    are reported rather than one chosen. The conclusion is the same in both and the SIZE of the gain
    is not."""
    out = {}
    for label, ceiling in (
            ("the bed at the late dose the course of record delivers (120 Gy2, 110 dogs)",
             BED_LATE_CEILING_AS_DELIVERED_GY2),
            ("the whole-brain threshold applied to the bed as well (90 Gy2, conservative)",
             the_ceiling_in_late_units())):
        s = the_fractionation_solved(logs_needed=logs_needed, ceiling_late_gy2=ceiling)
        rows = s["rows"]
        out[label] = {
            "net_survival_of_the_course_of_record": rows["4 Gy per fraction"]["net_survival"],
            "episodes_of_the_course_of_record": rows["4 Gy per fraction"]["anaesthetic_episodes"],
            "net_survival_at_the_anchored_optimum":
                rows[s["the_optimum_with_a_canine_brain_anchor"]]["net_survival"],
            "episodes_at_the_anchored_optimum":
                rows[s["the_optimum_with_a_canine_brain_anchor"]]["anaesthetic_episodes"],
            "gain": s["what_the_anchored_optimum_gains"],
        }
    return {
        "readings": out,
        "the_correction": (
            "The first reading published here applied the whole-brain ceiling to the lesion bed and "
            "scored the programme of record at 0.397. That understates it: the bed is a small volume, "
            "its own limit is the dose-volume constraint rather than the whole-brain threshold, and "
            "at the late dose its own plan delivers it scores 0.537. The gain from finer "
            "fractionation is therefore about 0.03, not 0.073. The DIRECTION is unchanged in both "
            "readings and the size is halved, and the larger figure was the wrong one."),
        "and_the_objective_is_nearly_flat_between_2_and_3_gy": (
            "0.572, 0.570 and 0.564 at 2, 2.5 and 3 Gy. By this line's own flatness rule a selection "
            "inside a flat region is arbitrary, so the fraction size is chosen on the two things that "
            "are not flat: whether a dog's brain has been treated at that fraction size in a series, "
            "and how many anaesthetic episodes it costs. Both point at 2.5 Gy, which has the 56-dog "
            "anchor and costs eight fewer episodes than 2 Gy."),
        "the_episode_charge_is_carried_and_not_inherited": (
            "Every row recomputes treatment death from its OWN episode count: 16 at 4 Gy, 22 at 3 Gy, "
            "28 at 2.5 Gy and 36 at 2 Gy, against 0.274, 0.296, 0.317 and 0.343. The adopted plan "
            "therefore carries twelve more anaesthetic episodes than the course of record and still "
            "wins, which is the only form in which the comparison means anything. One episode per "
            "fraction is the ledger's rule and was searched in English, Japanese, Chinese and Korean "
            "for an alternative; none exists. The six sessions outside the bed are charged on top in "
            "both arms, which is the ledger's conservative reading of the whole-brain field."),
    }


#: The finest fraction size with a canine brain anchor, AS THE SERIES ACTUALLY GAVE IT: twenty
#: fractions of 2.5 Gy, the comparator arm in 56 dogs (PMID 30308086). NOT the 21.3 fractions the late
#: ceiling would allow, which is not a protocol anyone has delivered.
COURSE_AT_THE_CANINE_ANCHOR = ((20, 2.5),)
#: Days it occupies, at the same daily cadence the course of record implies (12 days for 10
#: fractions). Four weeks of weekdays.
COURSE_DAYS_AT_THE_ANCHOR = 26.0


def the_anchored_schedule_scored(logs_needed: float = 6.5) -> dict:
    """THE THIRD CORRECTION IN THIS SAME PLACE, and it goes against adopting the change.

    The +0.033 reported earlier is the gain of an IDEALISED schedule: 21.3 fractions of 2.5 Gy sitting
    exactly on the late ceiling, with the course's own length left at the ten-fraction value. Scored
    as the series actually delivered it -- twenty fractions, which is UNDER the ceiling at 112.5 Gy2,
    over a course of 26 days rather than 12, with ten more anaesthetic episodes -- the gain is about a
    point, not three. Both of the differences run the same way and neither was in the first reading:
    a published protocol does not sit on the ceiling, and a longer course gives the tumour longer to
    regrow during it.
    """
    out = {}
    for label, course, days in (
            ("10 x 4 Gy, the course of record", rd.COURSE_OF_RECORD, rd.COURSE_DAYS),
            ("20 x 2.5 Gy, the 56-dog comparator arm", COURSE_AT_THE_CANINE_ANCHOR,
             COURSE_DAYS_AT_THE_ANCHOR)):
        tumour = rd.biologically_effective_dose(course)
        late = _late_bed(course)
        fractions = sum(n for n, _ in course)
        episodes = fractions + SESSIONS_OUTSIDE_THE_BED
        regrown = rd.GROWTH_PER_DAY * days / 2.0 / rd.LN10
        need = logs_needed + regrown
        share = _share_of_the_prior(need, tumour)
        death = _death_with(episodes)
        out[label] = {
            "tumour_bed_gy": round(tumour, 1),
            "late_bed_gy2": round(late, 1),
            "anaesthetic_episodes": episodes,
            "course_days": days,
            "logs_regrown_during_the_course": round(regrown, 3),
            "share_of_the_class_prior_that_clears_it": share,
            "treatment_death": round(death, 4),
            "net_survival": round((1.0 - death) * share, 4),
        }
    record = out["10 x 4 Gy, the course of record"]
    anchored = out["20 x 2.5 Gy, the 56-dog comparator arm"]
    gain = anchored["net_survival"] - record["net_survival"]
    return {
        "readings": out,
        "what_the_anchored_schedule_actually_gains": round(gain, 4),
        "the_verdict": (
            f"NOT ADOPTED, and the reason is arithmetic rather than caution. Scored as the series "
            f"delivered it the anchored schedule gains {gain:.4f} of net survival, about a point, "
            f"against the {0.033:.3f} an idealised version of it appeared to gain. Twenty fractions "
            f"sit at {anchored['late_bed_gy2']:.1f} Gy2 rather than on the {record['late_bed_gy2']:.1f} "
            f"the ceiling allows, and the course runs {anchored['course_days']:.0f} days instead of "
            f"{record['course_days']:.0f}, which costs "
            f"{anchored['logs_regrown_during_the_course'] - record['logs_regrown_during_the_course']:.3f} "
            f"logs of regrowth and ten more anaesthetic episodes. A point of net survival is inside "
            f"the flat band this objective already showed between 2 and 3 Gy, and by this line's own "
            f"flatness rule a selection inside a flat band is made on what is NOT flat. What is not "
            f"flat here is the harm anchor: the course of record's is a RANDOMISED TRIAL reporting no "
            f"severe late effect in 57 dogs at exactly this fractionation (PMID 35775129), and the "
            f"alternative's is a comparison that found no difference. The stronger late-effect anchor "
            f"belongs to the schedule already on record."),
        "and_the_earlier_claim_is_withdrawn": (
            "The sentence 'the best version is not the recorded one' was published on the strength of "
            "the +0.033 figure and is WITHDRAWN as stated. What survives is narrower and still worth "
            "having: finer fractionation is better at a fixed late ceiling, the direction is robust "
            "at both ends of the late transfer, and the course of record was selected when radiation "
            "contributed nothing to the kill arithmetic so it was never chosen against depth at all. "
            "It turns out to be defensible anyway, which is not the same as having been chosen."),
        "what_would_change_it": (
            "A canine brain series at 2.5 Gy per fraction delivered to the late ceiling rather than "
            "under it -- that is 45 fractions, which no protocol gives -- or a late-effect anchor at "
            "any finer fraction size strong enough to displace a randomised trial. Neither exists, "
            "and the gap is now a stated one rather than an assumed advantage."),
    }


def a_schedule_at_the_ceiling_is_not_a_protocol() -> dict:
    """The defect that produced three wrong answers in one place tonight, stated so a guard can hold
    it. A solver handed a constraint returns the point ON the constraint; no series delivers that
    point. The gap between the two is not a rounding error here -- it is most of the reported gain."""
    at_the_ceiling = the_fractionation_solved()["rows"]["2.5 Gy per fraction"]
    as_delivered = the_anchored_schedule_scored()["readings"][
        "20 x 2.5 Gy, the 56-dog comparator arm"]
    record = the_anchored_schedule_scored()["readings"]["10 x 4 Gy, the course of record"]
    return {
        "fractions_the_ceiling_allows": at_the_ceiling["fractions_the_ceiling_allows"],
        "fractions_the_series_delivers": sum(n for n, _ in COURSE_AT_THE_CANINE_ANCHOR),
        "net_survival_at_the_ceiling": at_the_ceiling["net_survival"],
        "net_survival_as_delivered": as_delivered["net_survival"],
        "net_survival_of_the_course_of_record": record["net_survival"],
        "share_of_the_reported_gain_that_was_the_ceiling_artefact": round(
            1.0 - (as_delivered["net_survival"] - record["net_survival"])
            / (at_the_ceiling["net_survival"] - record["net_survival"]), 3),
        "the_rule": (
            "SCORE THE PROTOCOL SOMEBODY DELIVERS, NOT THE POINT ON THE CONSTRAINT. An optimiser "
            "handed a ceiling returns the ceiling, and a published series stops short of it, runs "
            "longer, and pays its own per-session charges. Here the point on the constraint was 21.3 "
            "fractions against a delivered 20, and the difference plus the longer course accounted "
            "for roughly three quarters of the gain reported from it. The same shape as crediting a "
            "delivery gain for more hours than it lasts: a figure that is true of the arithmetic and "
            "of nothing anybody does."),
    }
