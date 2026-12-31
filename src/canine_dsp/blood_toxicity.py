"""What the treatment costs, charged to the organ it injures, over the whole course.

THREE RULES THIS MODULE EXISTS TO ENFORCE, each from a fault found on another line of this
project or on this one.

1. THE EXPOSURE UNIT IS A DECLARED FIELD, not an assumption. Four lines have now compounded a
   whole-course count over its own cycles, the largest of them nineteen times over, and in every
   case the harm stopped binding once it was fixed. A rate's unit says what it is per -- once over
   a course, per cycle, per dose, or conditional on reaching a state -- and this module REFUSES an
   entry whose unit it cannot parse, rather than guessing. The clearest case on this line is the
   bladder figure: 2 dogs in 81 across 252 doses, so charging it per dose would charge about three
   times the measured whole-course harm.

2. A HARM IS CHARGED TO THE ORGAN IT INJURED. Two lines found a harm filed against the mechanism
   that caused it instead -- graft-versus-host disease filed under immunity rather than skin, a
   checkpoint antibody's platelet fall filed under immunity rather than marrow -- and in both the
   mis-filing left the real organ's budget looking emptier than it was.

3. THE BUDGET IS OVER THE WHOLE COURSE AND IT IS A GATE. Nothing here is reported as closing
   unless it is also survivable, and a cut dose cannot undo a death, so deaths have a ledger of
   their own with their own denominators rather than being averaged into a harm rate.

MARROW IS BOTH A SITE AND A BUDGET ORGAN on this line, which no other line's budget has to handle:
the kill term wants the marrow emptied and the budget term wants it working. The disease has
already spent part of that budget before anything is given -- platelets low in 43 of 50 dogs,
anaemia in 34 of 50 -- which is recorded here as the reason a marrow harm measured in dogs with
better marrow is a floor.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional

from .blood_ledger import LEDGER, Role
from .blood_catalogue import CATALOGUE, BY_KEY
from .core.blood_regimen import Effect, Regimen
from .blood_schedule import days_given


class Exposure(Enum):
    """What a harm rate is PER: the thing it is counted over in time."""

    ONCE_PER_COURSE = "once over a course"
    PER_CYCLE = "per cycle"
    PER_DOSE = "per dose"
    ON_REACHING_A_STATE = "conditional on reaching a state"


class Denominator(Enum):
    """WHAT the rate is a share OF. A separate question from the exposure, and the guard below
    found out why on its first run: the eye figure is a share of EYES, and a dog has two. A
    programme that charged it as a share of dogs would under-count by whatever share of dogs are
    treated in both eyes, and one that added the two eyes would double-count the dog."""

    DOGS = "dogs"
    EYES = "eyes"


class CourseLengthNotPriced(Exception):
    """A course length was asked for that this line's harm evidence cannot price.

    Every canine harm figure on this line -- all 23, the measured ten and the thirteen class
    assumptions alike -- is declared ONCE_PER_COURSE, which means it is a whole-course count
    collected over ONE protocol of a measured length. Such a figure carries no exposure
    dimension, so it returns the same share of injured dogs whether it is asked for a month or
    for ten years.

    The kill side has no such limit: it scales with the days each agent is given. So a caller
    asking the budget for a long course silently receives MORE KILL AT IDENTICAL HARM, which is
    a flattering answer produced by the shape of the evidence rather than by any property of the
    drugs. The compounding branches in `Harm.share` (PER_DOSE, PER_CYCLE) are the machinery that
    would price it, and no harm on this line declares either, so they are unreached.

    This is raised rather than answered because the alternative is a number that reads as priced.
    A caller that genuinely wants the unpriced figure -- an audit demonstrating this very shape,
    for instance -- passes allow_unpriced=True and gets it with this limitation on the record.
    """


class ExposureMismatch(Exception):
    """The exposure or denominator declared on a harm does not match the unit on its ledger
    entry. Raised rather than reconciled: the point of declaring both is that they disagree out
    loud."""


class Organ(Enum):
    MARROW = "the marrow"
    GUT = "the gut"
    HEART = "the heart"
    BLADDER = "the bladder"
    LIVER = "the liver"
    EYE = "the eye"
    NERVE = "the nerves"
    SKIN = "the skin"
    KIDNEY = "the kidneys"
    IMMUNE_DEFENCE = "the ability to fight infection"
    WHOLE_BODY = "the dog as a whole"


@dataclass(frozen=True)
class Harm:
    """A treatment harm. `exposure` and `denominator` are DECLARED FIELDS, not read off the prose:
    a guard elsewhere in this project inferred a unit from wording and got it wrong four times out
    of four, and one of those guards passed everything because its pattern matched nothing, which
    looks exactly like a guard that works. These two are declared here and CROSS-CHECKED against
    the ledger entry's unit string by `exposure_agrees_with_the_ledger()`, so a disagreement is a
    loud failure instead of a silent parse."""

    agent: str
    organ: Organ
    key: str
    exposure: Exposure
    denominator: Denominator
    why_this_organ: str

    def share(self, course_days: float, mode: str = "conservative") -> float:
        """The share of DOGS this harm befalls over the whole course."""
        get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
        rate = get(self.key)
        if self.exposure is Exposure.PER_DOSE:
            doses = days_given(self.agent, course_days) / LEDGER.value("cycle_days_weekly")
            rate = 1.0 - (1.0 - rate) ** doses
        elif self.exposure is Exposure.PER_CYCLE:
            cycles = days_given(self.agent, course_days) / LEDGER.value("cycle_days_three_weekly")
            rate = 1.0 - (1.0 - rate) ** cycles
        # ONCE_PER_COURSE is already a whole-course count and is NOT compounded; a conditional rate
        # is returned as it stands, for its caller to multiply by the condition.
        if self.denominator is Denominator.EYES:
            # Both eyes are treated when both are involved, and a dog with either eye injured is
            # one injured dog. Charged as the chance that at least one of two eyes is injured,
            # which is the honest conversion and is WORSE than the per-eye figure, not better.
            rate = 1.0 - (1.0 - rate) ** 2
        return rate


#: Every treatment harm this line has a canine figure for. An agent absent from this table has NO
#: harm figure, which is listed by `agents_with_no_harm_figure()` rather than treated as harmless.
HARMS = (
    Harm("asparaginase_peg", Organ.KIDNEY, "clinical_tumour_lysis_on_the_enzyme",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "Tumour lysis injures the KIDNEY, and it had no organ on this line until now -- the harm "
         "was being carried only as a death, which meant a dog who survived it was charged "
         "nothing. The mechanism is the released contents of a large lysed lymphoid burden: "
         "phosphate binding calcium and precipitating in the tubules, potassium reaching the "
         "heart, and clotting consuming platelets. CHARGED ONCE PER COURSE AND NOT PER DOSE, for a "
         "measured reason rather than for convenience: the association in dogs is specifically "
         "with THE INITIAL ADMINISTRATION of the enzyme (PMID 41742550), because that is when the "
         "burden is largest and has never been reduced. A dog who gets through the first dose does "
         "not face the same risk again, which also makes this a SCHEDULE question -- the same shape "
         "as this line's bladder finding, where the same total dose divided over three days took "
         "the harm from 24 of 219 to 0 of 57. "
         "NOTE WHAT THE DOG DOES NOT HAVE: a urate problem. Dogs express hepatic urate oxidase, "
         "which humans and the other higher primates have lost, so a dog converts urate to "
         "soluble allantoin -- and a canine case of this syndrome accordingly shows ALLANTOIN "
         "crystalluria rather than urate (PMID 26437206). The consequence for this line is a "
         "DIRECTION, not a reassurance: a human tumour-lysis mortality is a CEILING for the dog "
         "on the urate pathway, so the canine syndrome has to run through phosphate, potassium "
         "and clotting instead. That is exactly what the canine series describe, and it is why "
         "the enzyme's own death figure here is phrased as tumour breakdown OR clotting."),
    Harm("doxorubicin", Organ.HEART, "heart_failure_doxorubicin",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "The anthracycline injures the myocardium directly, by free-radical damage with iron as a "
         "cofactor, and the injury is cumulative and irreversible. Nothing about the marrow is "
         "involved, which is also why the figure transfers from dogs with other cancers."),
    Harm("cytarabine_infusion", Organ.GUT, "gut_harm_cytarabine_infusion_severe",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "The paper's own conclusion, and the opposite of the human expectation: in dogs the gut "
         "and not the marrow is what limits this drug's dose."),
    Harm("cytarabine_infusion", Organ.MARROW, "marrow_harm_cytarabine_infusion_severe",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "Severe thrombocytopenia is marrow failure, measured in the same cohort."),
    Harm("cytarabine_infusion", Organ.LIVER, "liver_harm_cytarabine_infusion",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "A transaminase rise is hepatocellular injury, charged to the liver and not to the "
         "marrow, so that the liver's own budget sees it."),
    Harm("cyclophosphamide", Organ.BLADDER, "bladder_harm_cyclophosphamide_divided_over_three_days",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "Acrolein, the drug's metabolite, is concentrated in the urine and injures the bladder "
         "lining. The organ injured is downstream of the route of excretion, not of the target. "
         "THE SCHEDULE IS THE DIVIDED ONE and this is the figure that goes with it: the same total "
         "dose spread over three days gave sterile haemorrhagic cystitis in NONE of 57 dogs with "
         "no diuretic, against 24 of 219 given it in one day, with the remission rate holding at "
         "47 of 57. The one-day figures stay in the ledger as what the alternative schedules cost "
         "and are read by `the_schedules_not_chosen()`, not left as figures nothing consults."),
    Harm("vincristine", Organ.MARROW, "hospitalised_on_the_four_drug_backbone",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "Neutropenia was the dose-limiting toxicosis for every drug in that protocol, and "
         "hospitalisation is what a serious one costs. Charged to the marrow, which is what fails."),
    Harm("asparaginase_peg", Organ.WHOLE_BODY, "hypersensitivity_asparaginase_weekly",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "A reaction to a foreign protein is systemic, not an injury to one organ."),
    Harm("cytarabine_intrathecal", Organ.NERVE, "seizure_after_intrathecal_cytarabine",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "A seizure after an injection into the spinal fluid is an injury to the nervous system, "
         "not to the marrow the drug otherwise costs. The lowest serious-harm rate of any delivery "
         "route on this line, and the reason the spinal fluid is reachable at all."),
    Harm("intravitreal_antifolate", Organ.EYE, "local_eye_harm_rate",
         Exposure.ONCE_PER_COURSE, Denominator.EYES,
         "An injection into the eye injures the eye. The rate is set by the schedule, which is "
         "what makes this the clearest dose-response on the line."),
)

#: Agents with no canine harm figure of their own, each given the class assumption its delivery
#: route earns, charged to the organ that class injures. Written out agent by agent rather than
#: generated, so that the reader can see which organ each one is charged to and object to it.
#: Before this existed, every one of these contributed NOTHING to the budget, which is the most
#: generous assumption available: an unmeasured side-effect rate is never swept flat, because a
#: flat prior is generous rather than neutral.
_CLASS = "class_serious_harm_systemic_agent"
_CELLS = "class_serious_harm_cell_therapy"
BY_CLASS_ASSUMPTION = (
    Harm("prednisolone", Organ.MARROW, _CLASS, Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "A glucocorticoid's harms are many and mostly not marrow, but the budget organ it shares "
         "with the rest of the backbone is the one that gates, and no canine count exists for "
         "this disease."),
    Harm("bcl2_blockade", Organ.MARROW, _CLASS, Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "Blocking the survival protein kills platelets along with blasts; the marrow is where "
         "that is paid."),
    Harm("kinase_inhibitor_receptor", Organ.MARROW, _CLASS, Exposure.ONCE_PER_COURSE,
         Denominator.DOGS, "Charged to the marrow as a systemic agent; the canine label's own "
         "harms are gastrointestinal and hepatic, which would spread the load rather than "
         "concentrate it, so this is the unflattering assignment."),
    Harm("azacitidine", Organ.MARROW, _CLASS, Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "A hypomethylating agent's dose-limiting harm is myelosuppression in every species it "
         "has been given in."),
    Harm("anti_cd20_antibody", Organ.IMMUNE_DEFENCE, _CLASS, Exposure.ONCE_PER_COURSE,
         Denominator.DOGS, "Depleting a whole B-cell compartment costs the ability to make "
         "antibody, which is an immune-defence cost and not a marrow one."),
    Harm("cd47_blockade", Organ.MARROW, _CLASS, Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "The signal being blocked is displayed on red cells as well as blasts, so anaemia is the "
         "expected harm and the marrow is where it is charged."),
    Harm("checkpoint_pdl1", Organ.IMMUNE_DEFENCE, _CLASS, Exposure.ONCE_PER_COURSE,
         Denominator.DOGS, "Taking a brake off T cells costs self-tolerance, which is an immune "
         "harm; it can land in any organ, and charging it to the immune axis rather than guessing "
         "an organ is the honest placement."),
    Harm("anti_cd45_radioantibody", Organ.LIVER, "class_serious_harm_targeted_radionuclide",
         Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "The organ the canine dose-finding study found failing: liver failure above 405 "
         "microcuries per kilogram. A threshold is not a rate, which is why the rate is a class "
         "assumption while the ORGAN is measured."),
    Harm("tbi_conditioning", Organ.MARROW, _CELLS, Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "Whole-body irradiation in this protocol exists to empty the marrow, so the marrow is "
         "where its harm is charged. Its cost is inside the transplant series' own events, which "
         "is why it takes the cell-therapy figure and not a second one."),
    Harm("allogeneic_graft", Organ.IMMUNE_DEFENCE, _CELLS, Exposure.ONCE_PER_COURSE,
         Denominator.DOGS,
         "Graft-versus-host disease and the immunosuppression given to prevent it are both costs "
         "to immune defence. The deaths are charged separately, in DEATHS, because a reduced dose "
         "cannot undo a death."),
    Harm("car_t_b_lineage", Organ.IMMUNE_DEFENCE, _CELLS, Exposure.ONCE_PER_COURSE,
         Denominator.DOGS, "Cytokine release and the loss of the normal compartment the receptor "
         "also recognises are both immune costs."),
    Harm("car_t_t_lineage", Organ.IMMUNE_DEFENCE, _CELLS, Exposure.ONCE_PER_COURSE,
         Denominator.DOGS, "As above, and worse for a T-lineage target, because the product "
         "recognises the cells that would clear an infection."),
    Harm("nk_cells", Organ.IMMUNE_DEFENCE, _CELLS, Exposure.ONCE_PER_COURSE, Denominator.DOGS,
         "An infused effector population, charged like the others on its axis."),
)

#: The schedules this line did NOT choose, kept so that the alternatives are visible rather than
#: deleted. A figure in the ledger that nothing reads is the fault this line has hit three times.
SCHEDULES_NOT_CHOSEN = (
    ("cyclophosphamide", "bladder_harm_cyclophosphamide_one_day",
     "the whole dose in one day with no diuretic"),
    ("cyclophosphamide", "bladder_harm_cyclophosphamide_one_day_with_furosemide",
     "the whole dose in one day with furosemide"),
    ("doxorubicin", "heart_failure_doxorubicin_given_over_an_hour",
     "given as a one-hour infusion rather than a bolus"),
    ("intravitreal_antifolate", "local_eye_harm_rate_milder_series",
     "seven injections in all rather than the intensive induction"),
)


def the_schedules_not_chosen(mode: str = "conservative") -> tuple:
    """What each alternative schedule would have cost, beside what the chosen one costs. The
    point is that an alternative is REPORTED rather than silently absent -- and on the bladder the
    alternative is worse by a factor of about three, which is the line's clearest case of delivery
    rather than drug choice deciding a budget."""
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    chosen = {h.agent: h.key for h in HARMS}
    return tuple((agent, what, get(key), chosen.get(agent), get(chosen[agent]))
                 for agent, key, what in SCHEDULES_NOT_CHOSEN if agent in chosen)


#: Deaths, with their own denominators and their own conditions. A death is not a harm with a
#: bigger number: a reduced dose cannot undo it, so it is never averaged into an organ load.
DEATHS = (
    ("asparaginase_peg", "death_from_tumour_breakdown_or_clotting_asparaginase", None,
     "Death from the tumour coming apart, which is worse in this disease than in the nodal one it "
     "was measured in, because the burden is in the blood and marrow."),
    ("the marrow of any myelosuppressive agent", "death_once_febrile_and_neutropenic",
     "marrow_harm_cytarabine_infusion_severe",
     "CONDITIONAL. The 8.5% is the chance of dying ONCE ALREADY FEBRILE AND NEUTROPENIC, so it is "
     "multiplied by the chance of reaching that state and never charged to every dog."),
    ("allogeneic_graft", "death_from_the_transplant_itself", None,
     "Two deaths in fifteen dogs, BOTH in dogs not in remission at transplant. For a dog grafted "
     "in first remission the series records none, so the figure used is that group's rule-of-"
     "three bound, 3 of 9 = 33%, which is far worse than 2 in 15: conditioning costs the "
     "programme here rather than flattering it."),
    ("allogeneic_graft", "graft_not_sustained", None,
     "Graft failure is not in itself a death, and the transplant series' own two deaths in fifteen "
     "dogs were both in dogs NOT in remission at transplant; for a dog grafted in first remission "
     "the series records none. Listed here so that the conditioning is on the face of the record "
     "rather than in a footnote."),
)


def all_harms() -> tuple:
    """Every harm that enters the budget: the measured ones and the class assumptions alike. Kept
    as one function so that no caller can read the measured half and miss the other."""
    return HARMS + BY_CLASS_ASSUMPTION


def organ_loads(regimen: Regimen, course_days: Optional[float] = None,
                mode: str = "conservative", allow_unpriced: bool = False) -> dict:
    """Share of dogs injured in each organ over the whole course, by agent.

    Refuses a course length the harm evidence cannot price: see `CourseLengthNotPriced`.
    """
    measured = LEDGER.value("course_days_measured_backbone")
    if course_days is None:
        course_days = measured
    keys = {a.key for a in regimen.agents}
    contributing = tuple(h for h in all_harms() if h.agent in keys)
    if not allow_unpriced and contributing:
        tolerance = LEDGER.value("course_length_tolerance_fraction")
        off_by = abs(course_days - measured) / measured
        unpriced = all(h.exposure is Exposure.ONCE_PER_COURSE for h in contributing)
        if unpriced and off_by > tolerance:
            raise CourseLengthNotPriced(
                f"asked for a {course_days:.0f}-day course against harm figures measured over "
                f"{measured:.0f} days, and all {len(contributing)} contributing harms are "
                f"{Exposure.ONCE_PER_COURSE.value}, so the load would not move at all while the "
                f"kill grew with the days. Pass allow_unpriced=True to see that shape on purpose."
            )
    out = {}
    for h in contributing:
        out.setdefault(h.organ, []).append((h.agent, h.key, h.share(course_days, mode)))
    return out


def heaviest_organ(regimen: Regimen, course_days: Optional[float] = None,
                   mode: str = "conservative", allow_unpriced: bool = False) -> tuple:
    """The organ carrying the most, and what it carries. Loads on one organ are combined as
    independent chances of being injured rather than added, because two drugs injuring the same
    organ in the same dog is one injured dog and not two."""
    loads = organ_loads(regimen, course_days, mode, allow_unpriced)
    rows = []
    for organ, items in loads.items():
        kept = 1.0
        for _agent, _key, share in items:
            kept *= (1.0 - share)
        rows.append((organ, 1.0 - kept, tuple(items)))
    rows.sort(key=lambda r: -r[1])
    return tuple(rows)


def agents_with_no_harm_figure() -> tuple:
    """Agents in the catalogue with no canine harm figure at all. NOT harmless -- unmeasured. The
    project's standing rule forbids sweeping an unmeasured side-effect rate flat, because a flat
    prior is generous rather than neutral, so these are listed as a gap in the record and an agent
    here cannot be reported as cheap."""
    have = {h.agent for h in HARMS}
    return tuple(a.key for a in CATALOGUE if a.key not in have)


def agents_on_a_class_assumption() -> tuple:
    """Agents whose only harm figure is a class assumption. Separate from the list above because
    the two say different things: one is a gap in the record, the other is a stated assumption
    standing in the gap. A programme leaning on these cannot be called cheap."""
    return tuple(h.agent for h in BY_CLASS_ASSUMPTION)


def harms_the_budget_never_reads() -> tuple:
    """Every HARM or MORTALITY entry in the ledger that no harm in this module points at and that
    is not recorded as an alternative schedule. Three times on this line a figure has sat in the
    model and been read by nothing, each time standing in for a maximal assumption, so this is
    checked rather than remembered."""
    pointed = {h.key for h in all_harms()}
    pointed |= {key for _agent, key, _what in SCHEDULES_NOT_CHOSEN}
    pointed |= {key for _who, key, _cond, _why in DEATHS}
    pointed |= {cond for _who, _key, cond, _why in DEATHS if cond}
    return tuple(k for k, e in LEDGER._entries.items()
                 if e.role in (Role.HARM, Role.MORTALITY) and k not in pointed)


def exposure_census() -> dict:
    """Every harm by what its rate is per."""
    out = {e: [] for e in Exposure}
    for h in all_harms():
        out[h.exposure].append(h.key)
    return {k: tuple(v) for k, v in out.items()}


#: Words a ledger unit must contain for each declared exposure and denominator. This is a
#: CROSS-CHECK on a declared field, not a parse of one: the field decides, and disagreement is an
#: error. It exists because an exposure read off prose was wrong four times out of four on
#: another line.
_MUST_SAY = {
    Exposure.ONCE_PER_COURSE: "once over a course",
    Exposure.PER_CYCLE: "per cycle",
    Exposure.PER_DOSE: "per dose",
    Exposure.ON_REACHING_A_STATE: "reach this state",
}
_DENOMINATOR_SAYS = {Denominator.DOGS: "dogs", Denominator.EYES: "eyes"}


def exposure_agrees_with_the_ledger(harms=None) -> tuple:
    """Every harm whose declared exposure or denominator its ledger unit does not bear out.
    Returns the disagreements; a caller that wants a hard stop raises on a non-empty result.
    Takes the harm set as an argument so that a test can plant a fault and see this fail -- a
    guard with no such case cannot be told from one whose pattern matches nothing."""
    bad = []
    for h in (all_harms() if harms is None else harms):
        unit = LEDGER.entry(h.key).unit
        if _MUST_SAY[h.exposure] not in unit:
            bad.append((h.key, "exposure", h.exposure.name, unit))
        if _DENOMINATOR_SAYS[h.denominator] not in unit:
            bad.append((h.key, "denominator", h.denominator.name, unit))
    return tuple(bad)
