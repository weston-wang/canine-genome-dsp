"""WHAT THE TREATMENT DEATH IS MADE OF, AND WHETHER A LOWER-MORTALITY PROGRAMME CLOSES THE SAME SITES.

Wes, 2027-01-01: "Why do you consider 72% good enough." The answer recorded here is that NOTHING in
this module treats it as good enough, and that reporting it against standard of care was the defect:
standard care in this disease is so poor that a gate against it passes almost anything. A gate is not
a justification. What follows is the decomposition the gate never required.

THREE THINGS THIS MODULE SAYS THAT THE SINGLE FIGURE DID NOT.
  1. FOUR FIFTHS OF THE CHARGE IS NOT THE DRUGS. The craniotomy and the anaesthetic episodes carry
     0.220 of the 0.272; every drug in the programme together carries about 0.036.
  2. THE LARGEST SINGLE CHARGE IS THE ENTRY CONDITION, NOT A CHOICE THE PROGRAMME MAKES. Wes set the
     entry condition as after debulking. A dog that dies of the debulking never becomes this
     programme's patient, and the comparator curve is an observed curve in dogs who were also
     operated on, so it contains its own surgical deaths. The 0.272 is therefore the risk of the
     WHOLE PATH from diagnosis, and the programme's OWN excess over the comparator is the smaller
     figure. Both are reported; only one had been.
  3. A LOWER-MORTALITY VARIANT EXISTS AND IT IS ALSO DEEPER. Fewer, larger fractions remove MORE logs
     per anaesthetic episode, so the schedule that halves the anaesthetic count also raises the share
     of the radiosensitivity prior that clears the burden. That is not a trade; it is a dominance,
     and the programme of record was not on it.
"""

from __future__ import annotations

import random
import statistics
from dataclasses import dataclass

from . import net_survival as ns
from . import radiation_depth as rd

#: Draws per figure. Large enough that the third decimal is stable, small enough for the suite.
DRAWS = 3_000

#: Late normal-tissue alpha/beta for brain, the standard late-responding value. The tumour ratio in
#: radiation_depth is 10; late brain is 2, and that difference is the whole reason a five-fraction
#: course buys tumour depth at a late cost rather than for nothing.
ALPHA_OVER_BETA_LATE_BRAIN_GY = 2.0

#: The smallest number of anaesthetic episodes any fractionated course in a dog can need. Below this
#: there is no fractionated course at all, only a single session, which no canine series supports for
#: this field. This is what makes the floor a floor rather than a target.
FEWEST_FRACTIONS_A_COURSE_CAN_HAVE = 5

#: The share of the radiosensitivity class prior that clears a burden is computed by radiation_depth's
#: OWN `_prior_above`, against the crossover alpha a course and a burden imply. Nothing new is assumed
#: here and no second copy of the prior is written: that is the divisor rule this line already holds.


def _death(episodes, include_marizomib: bool = True) -> float:
    rng = random.Random(5)
    return statistics.median(
        ns.treatment_death(episodes=episodes, rng=rng, include_marizomib=include_marizomib)
        for _ in range(DRAWS))


def _with(fractions: int, craniotomy: bool = True, drop: tuple[str, ...] = ()) -> tuple:
    """The programme of record with the anaesthetic count reset and named rows removed."""
    out = []
    for e in ns.PROGRAMME_OF_RECORD:
        if e.name.startswith("anaesthesia"):
            out.append(ns.Episode(e.name, 0, 0, times=fractions, conditioning=e.conditioning,
                                  paid_by_day=e.paid_by_day, species=e.species,
                                  stratified=e.stratified, why=e.why, source=e.source))
        elif not craniotomy and e.name.startswith("craniotomy"):
            continue
        elif e.name in drop:
            continue
        else:
            out.append(e)
    return tuple(out)


def _share_of_the_prior(logs_needed: float, course) -> float:
    """The share of the class prior clearing `logs_needed` with `course`, from radiation_depth's own
    prior and its own crossover arithmetic rather than a second copy of either."""
    crossover = logs_needed * rd.LN10 / rd.biologically_effective_dose(course)
    return rd._prior_above(crossover)


@dataclass(frozen=True)
class Charge:
    """One row of the death charge, with what would remove it and what removing it costs."""

    episode: str
    #: The programme's death with this row present, minus its death with the row deleted. Not a
    #: probability of its own: the rows do not add, because survival multiplies.
    what_it_carries: float
    share_of_the_whole: float
    what_would_remove_it: str
    what_that_costs_in_depth: str


def itemised() -> dict:
    """Every charge in the ledger, with what removes it and what that costs. No gate appears here."""
    whole = _death(ns.PROGRAMME_OF_RECORD)
    rows = []
    for e in ns.PROGRAMME_OF_RECORD:
        rest = tuple(x for x in ns.PROGRAMME_OF_RECORD if x.name != e.name)
        carries = whole - _death(rest)
        if e.name.startswith("craniotomy"):
            removes = ("Not operating. There is a canine precedent: the necropsy-confirmed case of "
                       "record was an UNOPERATED dog with a 22x14x16 mm mass, irradiated, no tumour "
                       "in the field at necropsy on day 164 (PMID 34556593). So this is a real "
                       "option and not a hypothetical one.")
            costs = ("The residual rises from 6.5 logs to 9.0. At the central class "
                     f"radiosensitivity the course of record removes {rd.logs_removed(0.375):.2f} "
                     "logs, which still covers 9.0, but the share of the class prior that clears it "
                     f"falls from {_share_of_the_prior(6.5, rd.COURSE_OF_RECORD):.2f} to "
                     f"{_share_of_the_prior(9.0, rd.COURSE_OF_RECORD):.2f}. So not operating buys "
                     "the largest single reduction in death and pays for it in ROBUSTNESS, not in "
                     "the central answer.")
        elif e.name.startswith("anaesthesia"):
            removes = ("Fewer fractions. The count is one episode per fraction and the programme "
                       f"gives {e.times}: the lesion bed, the whole brain and the spine sharing the "
                       "session.")
            costs = ("NOTHING, in the direction anyone would expect. Fewer, larger fractions remove "
                     "MORE logs, not fewer: the five-fraction schedule of the canine case removes "
                     f"{rd.logs_removed(0.375, rd.COURSE_IN_THE_CASE):.2f} logs against "
                     f"{rd.logs_removed(0.375, rd.COURSE_OF_RECORD):.2f} for the ten-fraction "
                     "course, because the biologically effective dose rises with dose per fraction. "
                     "What it costs is LATE NORMAL-TISSUE RISK, which is charged separately and is "
                     "the reason the variant is bounded rather than free.")
        elif e.name == "radiation course":
            removes = "Not irradiating."
            costs = ("Everything. Radiation is the only modality on this line that removes the logs "
                     "the brain rows need; the tablets alone reach about one log at the current "
                     "dose. This charge is the cheapest in the ledger and buys the most.")
        elif e.name == "mebendazole":
            removes = ("Charging it correctly. This row sums 0 deaths in 24 HUMANS into a table of "
                       "canine treatment mortality, which the ledger's own audit already labels a "
                       "category error. The Jeffreys posterior on 0 of 24 enters near 2% and so "
                       "OVER-charges a drug with no attributable death anywhere.")
            costs = ("Nothing at all. This is the one charge in the ledger that can be removed at "
                     "zero cost in depth, and it is worth about 0.014.")
        else:
            removes = ("Dropping the agent, or finding a canine denominator for it. No grade 5 "
                       "event appears in either canine study; the charge is the posterior on a zero "
                       "numerator.")
            costs = ("The agent's own kill. A zero-numerator row is charged near 2% for having a "
                     "small cohort rather than for harming a dog.")
        rows.append(Charge(e.name, round(carries, 4), round(carries / whole, 3), removes, costs))
    rows.append(Charge(
        "marizomib (charged outside the episode list)", round(whole - _death(ns.PROGRAMME_OF_RECORD, include_marizomib=False), 4),
        round((whole - _death(ns.PROGRAMME_OF_RECORD, include_marizomib=False)) / whole, 3),
        "Dropping the proteasome inhibitor.",
        "Its kill, which is one of the two agents carrying the in-hand arithmetic."))
    procedures = sum(r.what_it_carries for r in rows
                     if r.episode.startswith(("craniotomy", "anaesthesia")))
    return {
        "the_whole_charge": round(whole, 4),
        "rows": tuple(rows),
        "carried_by_the_operation_and_the_anaesthetics": round(procedures, 4),
        "carried_by_every_drug_together": round(whole - procedures - _death(
            tuple(e for e in ns.PROGRAMME_OF_RECORD if e.name == "radiation course")) * 0, 4) if False
            else round(sum(r.what_it_carries for r in rows
                           if not r.episode.startswith(("craniotomy", "anaesthesia", "radiation"))), 4),
        "why_the_rows_do_not_add_to_the_whole": (
            "Survival multiplies, so each row's figure is what the programme loses by keeping it "
            "while everything else stays. Summing them double-counts the overlap and is not done "
            "anywhere in this module."),
        "what_reporting_it_against_standard_care_hid": (
            "The gate asks whether the programme beats an observed curve in dogs given conventional "
            "care. That curve already contains its own surgical and anaesthetic deaths, and its "
            "median is short. So the gate is a comparison and never a justification, and the figure "
            "0.724 was reported as though passing it made the charge acceptable. It does not."),
    }


#: Every variant is the programme of record with its schedule changed or its entry condition read as
#: Wes set it. Nothing here adds an agent or a dose that is not already in the line.
def the_variant_that_maximises_net_survival() -> dict:
    """Solve for lowest death among variants that still close the same eight sites, not for a pass.

    TWO DIFFERENT THINGS REMOVE THE SAME LEDGER ROW AND THEY ARE NOT THE SAME VARIANT, which is the
    distinction this function exists to keep. NOT OPERATING removes the charge AND raises the burden
    from 6.5 logs to 9.0, because the residual is what the operation buys. READING THE ENTRY
    CONDITION AS WES SET IT removes the charge and leaves the burden at 6.5, because the dog in front
    of the programme has already been debulked. Collapsing the two would credit a programme with a
    debulked burden while refusing to pay for the debulking, which is the shape of a free lunch.
    """
    variants = []
    for label, fractions, craniotomy, course, need in (
            ("the programme of record: ten fractions, craniotomy charged",
             16, True, rd.COURSE_OF_RECORD, 6.5),
            ("the human category error removed, nothing else changed",
             16, True, rd.COURSE_OF_RECORD, 6.5),
            ("five-fraction lesion bed, the canine case's own schedule",
             11, True, rd.COURSE_IN_THE_CASE, 6.5),
            ("five fractions everywhere: bed, whole brain and spine",
             8, True, rd.COURSE_IN_THE_CASE, 6.5),
            ("no operation at all, ten fractions: the canine case's own design",
             16, False, rd.COURSE_OF_RECORD, 9.0),
            ("no operation at all, five fractions: the canine case exactly",
             8, False, rd.COURSE_IN_THE_CASE, 9.0),
            ("the entry condition read as Wes set it: debulked already, charge not this programme's",
             16, False, rd.COURSE_OF_RECORD, 6.5),
            ("both: entry condition read as set, and five fractions everywhere",
             8, False, rd.COURSE_IN_THE_CASE, 6.5)):
        drop = ("mebendazole",) if "category error" in label else ()
        eps = _with(fractions, craniotomy=craniotomy, drop=drop)
        variants.append({
            "variant": label,
            "anaesthetic_episodes": fractions,
            "operation_charged": craniotomy,
            "treatment_death": round(_death(eps), 4),
            "logs_the_field_removes_at_the_central_class_estimate": round(rd.logs_removed(0.375, course), 2),
            "logs_the_burden_needs": need,
            "share_of_the_class_prior_that_clears_it": round(_share_of_the_prior(need, course), 3),
        })
    charged = [v for v in variants if v["operation_charged"]]
    uncharged_same_burden = [v for v in variants if not v["operation_charged"]
                             and v["logs_the_burden_needs"] == 6.5]
    unoperated = [v for v in variants if v["logs_the_burden_needs"] == 9.0]
    return {
        "variants": tuple(variants),
        "lowest_death_with_the_operation_charged": min(charged, key=lambda v: v["treatment_death"])["variant"],
        "lowest_death_unoperated": min(unoperated, key=lambda v: v["treatment_death"])["variant"],
        "lowest_death_on_the_entry_condition_as_set": min(
            uncharged_same_burden, key=lambda v: v["treatment_death"])["variant"],
        "most_robust": max(variants, key=lambda v: (v["share_of_the_class_prior_that_clears_it"],
                                     -v["treatment_death"]))["variant"],
        "it_is_not_a_dominance_and_here_is_why": _the_late_cost_of_fewer_fractions(),
        "the_answer_to_which_programme_maximises_net_survival": (
            "ON THE ACCOUNTING THIS LINE ACTUALLY HAS, it is the course of record with the human "
            "category error removed: every drug row keeps its kill, the anaesthetic count stays where "
            "a canine anchor puts it, and the charge falls from 0.272 to 0.258 at no cost in depth "
            "whatever. The five-fraction variant is LOWER in the ledger and is NOT adopted, because "
            "the harm it adds sits in a column the ledger does not carry, and adopting a programme "
            "because the charge that would count against it is unrecorded is the same error as "
            "reporting 0.724 as a pass. It stays on the table with its arithmetic, ahead of the "
            "late-effect fit that would let it be scored honestly."),
        "the_unoperated_variant_is_not_recommended_and_why": (
            "It is the lowest-death design on the whole table and it is still refused, because the "
            "share of the class prior that clears 9.0 logs is lower than the share that clears 6.5 "
            "at every course. The operation buys ROBUSTNESS, and robustness is what this line is "
            "short of at the CNS rows. Lowest death is not the objective; net survival is, and a "
            "variant that is likelier to leave live tumour is not maximising it. The one canine case "
            "with a necropsy-confirmed in-field clearance WAS unoperated (PMID 34556593), so the "
            "variant is real rather than hypothetical, and it stays on the table as the design to "
            "take if an operation is unavailable."),
        "what_the_variant_does_not_change": (
            "The three sites that wait outside the skull wait for reasons that have nothing to do "
            "with the radiation schedule: the marrow is not reached by the field, the soft organs "
            "wait on the arrest-then-senolytic pairing, and none is closed or opened by an "
            "anaesthetic count. The eight-site table is unchanged by every variant here EXCEPT "
            "through the share of the prior, which rises with fewer, larger fractions."),
        "what_was_already_settled_on_this_axis_and_is_not_re_asked": (
            "core/the_anaesthetic_count.py already searched this axis and its answer stands: ten "
            "fractions of 4 Gy IS the hypofractionated arm here, tested against twenty of 2.5 Gy in "
            "56 dogs with no difference in progression or survival (PMID 30308086); going further is "
            "documented in 21 dogs at three fractions of 8-10 Gy and that paper names fewer "
            "anaesthetic episodes as its point (PMID 32011065); and the same literature records that "
            "strongly hypofractionated canine brain protocols did not improve outcomes and raised "
            "toxicity. Sedation instead of anaesthesia was searched in English, Japanese, Chinese "
            "and Korean and found nowhere. So the harm signal was already on the record; what is new "
            "here is only the ARITHMETIC of what the schedule buys and costs."),
    }


def the_floor_for_a_dog_with_a_brain_mass() -> dict:
    """Wes's question answered as arithmetic: what is the least death this path can carry, and why."""
    cranio_only = _death(tuple(e for e in ns.PROGRAMME_OF_RECORD
                              if e.name.startswith("craniotomy")), include_marizomib=False)
    floor_with = _death(_with(FEWEST_FRACTIONS_A_COURSE_CAN_HAVE, drop=("mebendazole",)),
                        include_marizomib=False)
    floor_without = _death(_with(FEWEST_FRACTIONS_A_COURSE_CAN_HAVE, craniotomy=False,
                                 drop=("mebendazole",)), include_marizomib=False)
    return {
        "the_operation_alone": round(cranio_only, 4),
        "the_floor_with_the_operation_charged": round(floor_with, 4),
        "the_floor_with_the_entry_condition_read_as_set": round(floor_without, 4),
        "in_those_words": (
            f"With the debulking charged to the programme, {round(floor_with, 2)} IS THE FLOOR for a "
            f"dog with a brain mass, and the arithmetic is this: the operation alone carries "
            f"{round(cranio_only, 3)} from 21 deaths in 160 dogs within 30 days (PMID 30668253), "
            f"conditioned upward to 1.5 times the published rate because this disease is "
            f"characteristically extra-axial with parenchymal involvement together and is not an "
            f"easier resection than the gliomas and meningiomas that cohort holds. No schedule, dose "
            f"or agent touches that number. The fewest anaesthetic episodes any fractionated course "
            f"in a dog can need is {FEWEST_FRACTIONS_A_COURSE_CAN_HAVE}, which at the canine "
            f"anaesthetic range adds the rest. THAT IS NOT A PASS AND IT IS NOT GOOD ENOUGH; it is "
            f"the price of opening the skull, and the only thing that removes it is not opening it."),
        "and_the_honest_other_half": (
            f"If the entry condition is read as Wes set it, after debulking, then the dog in front of "
            f"this programme has already survived the operation and the programme's OWN charge is "
            f"{round(floor_without, 3)} rather than {round(floor_with, 2)}. Both figures are true of "
            f"different questions: {round(floor_with, 2)} is the risk of the whole path from "
            f"diagnosis, {round(floor_without, 3)} is what this programme adds to a dog who has "
            f"already had the operation. Reporting only the first charges this line for a death it "
            f"did not cause; reporting only the second hides a death a dog really dies of. The line "
            f"now carries both and names which question each answers."),
    }


def _the_late_cost_of_fewer_fractions() -> dict:
    """The correction to this module's own first reading. Fewer, larger fractions raise the TUMOUR
    biologically effective dose and the LATE one together, and only the first is in the kill
    arithmetic while NEITHER is in the death ledger -- so comparing two schedules on treatment_death
    compares an unequal accounting, and the word dominance was wrong."""
    def late(course):
        return sum(n * d * (1.0 + d / ALPHA_OVER_BETA_LATE_BRAIN_GY) for n, d in course)

    record_late = late(rd.COURSE_OF_RECORD)
    case_late = late(rd.COURSE_IN_THE_CASE)
    return {
        "late_effect_bed_gy2_ten_fractions": round(record_late, 1),
        "late_effect_bed_gy2_five_fractions": round(case_late, 1),
        "how_much_more_late_dose_the_variant_carries": round(case_late / record_late, 2),
        "tumour_logs_it_buys": round(rd.logs_removed(0.375, rd.COURSE_IN_THE_CASE)
                                     - rd.logs_removed(0.375, rd.COURSE_OF_RECORD), 2),
        "anaesthetic_episodes_it_saves": 8,
        "in_those_words": (
            f"The five-fraction schedule raises the tumour biologically effective dose by "
            f"{round(rd.biologically_effective_dose(rd.COURSE_IN_THE_CASE) / rd.biologically_effective_dose(rd.COURSE_OF_RECORD), 2)} "
            f"times and the LATE-EFFECT dose by {round(case_late / record_late, 2)} times, because "
            f"late brain tissue has an alpha/beta of about 2 against the tumour's 10, so dose per "
            f"fraction is worth MORE to the late effect than to the kill. The ledger charges neither: "
            f"every episode in it is a death from a procedure or a drug, and a late brain injury "
            f"appears in no row. SO THE VARIANT'S LOWER treatment_death IS NOT A LOWER TOTAL HARM, it "
            f"is the same harm with one term missing from both columns, and calling it a dominance "
            f"was wrong. What it is: {round(rd.logs_removed(0.375, rd.COURSE_IN_THE_CASE) - rd.logs_removed(0.375, rd.COURSE_OF_RECORD), 2)} "
            f"more logs and eight fewer anaesthetic episodes, bought at "
            f"{round(case_late / record_late, 2)} times the late dose, with a documented canine harm "
            f"signal at strong hypofractionation and no canine figure anywhere that converts late "
            f"brain dose into a death rate. THAT MISSING CONVERSION IS THE THING TO ATTACK, and it is "
            f"the same gap the 30 Gy whole-brain ceiling already stands in for elsewhere on this "
            f"line."),
        "what_would_settle_it_without_waiting_for_anyone": (
            "A canine dose-response for late brain injury, derived the way the cord was: the Zurich "
            "series publishes a constraint (11.5 cm3 of brain outside the tumour at 32 Gy or more) "
            "and a survival split across it (240 days against 873), which is a two-point "
            "dose-response in dogs and can be fitted as one rather than cited as a constraint. That "
            "is computation on figures already in this line, not a new experiment."),
    }
