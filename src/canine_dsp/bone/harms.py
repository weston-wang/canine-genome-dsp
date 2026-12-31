"""WHAT EACH TREATMENT COSTS, charged to the ORGAN INJURED and counted over the whole course.

The gate is the project's standing one: a serious-event budget of one in three per organ, over the
WHOLE course and not per phase, and nothing is reported as closing unless it is also survivable.

FOUR RULES THIS MODULE ENFORCES, each from a fault a sibling line found the expensive way.

1. THE HARM IS CHARGED TO THE ORGAN INJURED, NOT TO THE MECHANISM. A sibling line charged a
   checkpoint antibody's grade 4 platelet fall to an axis called "immune" and a macrophage
   activator's events to one called "inflammation". A platelet event is MARROW. Charging by
   mechanism spreads a load across axes that no organ owns and leaves the binding organ looking
   free. Every row here names an organ, and there is no axis named after a mechanism.

2. A WHOLE-COURSE RATE MAY NOT BE COMPOUNDED OVER ITS OWN CYCLES. A sibling line turned 3.9% into
   22.4% that way and failed every programme it had. Each rate declares what it is a rate PER --
   an episode, a cycle, or a whole course -- and whole_course_load() raises if asked to compound
   one that already covers the course.

3. AN ANAESTHETIC EPISODE IS COUNTED PER FRACTION, NOT PER COURSE OF RADIATION. The same line
   charged one episode where its programme needed thirty-one, because a dog is anaesthetised for
   every fraction. The counts here are measured in this disease: two fractions for the
   hypofractionated palliative protocol, four for the four-fraction one, one to five for
   stereotactic.

4. A REDUCED DOSE GETS A DERIVED RATE, NEVER A FLAT ONE. A flat prior over an unmeasured
   side-effect rate is generous, not neutral. The rate at a fraction of the dose is derived from
   the measured rate at full dose through a dose-response whose steepness is swept, and where no
   anchor exists in any species the class at its maximum tolerated dose is used and LABELLED a
   class assumption rather than a measurement.

WHAT IS DELIBERATELY NOT HERE: any kill, which is in bone.kill, and any verdict, which needs both
and must also pass the day-zero charge and the net-survival gate in bone.gates.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from . import candidates as _candidates
from . import gates as _gates


class UnknownName(KeyError):
    """An organ, denominator, agent or grade this module does not define."""


class ARateAlreadyCoversTheCourse(ValueError):
    """A whole-course rate was handed to the compounding arithmetic."""


# ---------------------------------------------------------------------------------------------
# The organs. Named for the tissue that is injured, never for a mechanism or a field.
MARROW = "marrow"
GUT = "gut"
HEART = "heart"
KIDNEY = "kidney"
BLADDER = "bladder"
LIVER = "liver"
RED_CELLS = "red cells"
THE_LIMB = "the limb and its skin"
LUNG_TISSUE = "lung tissue"
WHOLE_ANIMAL = "the dog, as a death"
IMMUNE = "the immune system, as inflammation or autoimmunity"
ORGANS = (MARROW, GUT, HEART, KIDNEY, BLADDER, LIVER, RED_CELLS, THE_LIMB, LUNG_TISSUE,
          WHOLE_ANIMAL, IMMUNE)

# What a rate is a rate PER. The distinction exists because confusing them cost a sibling line
# every programme it had.
PER_EPISODE = "per anaesthetic or procedure episode"
PER_CYCLE = "per cycle of the drug"
PER_COURSE = "per whole course as given in the trial"

# A harm figure that names no organ cannot enter an organ ledger, and inventing one would be
# worse than leaving it out. This is where such a figure is recorded instead, so that it is in
# the record rather than lost, and so that nobody reads the agent's absence from HARMS as safety.
NAMES_NO_ORGAN: tuple[dict, ...] = (
    {"agent": "toceranib",
     "what_was_counted": "dogs withdrawn from the randomised maintenance trial for "
                         "treatment-related adverse events: 8 of the toceranib arm against 1 of "
                         "the control arm",
     "rate": 8 / 63, "dogs": 63, "in_this_disease": True,
     "why_it_is_not_in_the_ledger": "a withdrawal is a harm serious enough to stop the drug, but "
                                    "the trial does not say which organ it hit, and this line "
                                    "charges harms to the organ injured. Filing it under the "
                                    "whole dog would put it on the axis this line reserves for "
                                    "DEATHS and overstate mortality eightfold.",
     "source": "London 2015, PMID 25923466, doi 10.1371/journal.pone.0124889"},
)
DENOMINATORS = (PER_EPISODE, PER_CYCLE, PER_COURSE)

# The budget. The project's standing figure, in the user's own terms: a serious event in one dog
# in three is the most a programme may spend on any one organ across the entire course. It is a
# STATED PRIOR, not a measurement, and it is the same for every organ because nothing measured
# says one organ should be allowed more than another.
BUDGET_PER_ORGAN = 0.33
BUDGET_GRADE = "stated prior"
BUDGET_BASIS = ("the project's standing standard, over the whole course rather than per phase. "
                "Not a measurement and not derived; it is the limit the work is asked to respect.")


@dataclass(frozen=True)
class Harm:
    agent: str              # a candidate name in bone.candidates, or "" for a procedure
    organ: str
    rate: float             # share of dogs with a serious (grade 3 or worse) event
    per: str
    dogs: int
    in_this_disease: bool
    what_was_counted: str   # plain words. NO PubMed IDs: the source comes from the catalogue.
    cycles_in_that_course: int = 1
    note: str = ""

    @property
    def source(self) -> str:
        if not self.agent:
            return "see bone.gates, which carries the procedure figures and their sources"
        for c in _candidates.CANDIDATES:
            if c.name == self.agent:
                return c.evidence
        raise UnknownName(f"{self.agent!r} is not a candidate in bone.candidates")


H = Harm

# ---------------------------------------------------------------------------------------------
# Measured harms. Two of the three drug rows are measured in dogs with this disease, which is
# better than this line expected and is the reason the budget can be applied at all.
HARMS: tuple[Harm, ...] = (
    H("carboplatin alternating with doxorubicin", MARROW, 0.09, PER_COURSE, 33, True,
      "grade 3 to 4 neutropenia in 9% of 33 dogs over a course of two doxorubicin doses followed "
      "by four carboplatin doses, ALL of it after the doxorubicin. Grade 1 to 2 was the highest "
      "in a further 56%.",
      cycles_in_that_course=6,
      note="The cleanest harm figure on this line: this disease, this protocol, graded events, "
           "and the paper says which drug they followed. It is a rate PER COURSE of six doses "
           "and compounding it over those six is the fault that turned 3.9% into 22.4% on "
           "another line."),
    H("carboplatin alternating with doxorubicin", GUT, 0.16, PER_COURSE, 33, True,
      "grade 3 to 4 gastrointestinal events in 5 of 33 dogs over the same course, with grade 1 to "
      "2 the highest in a further 47%.",
      cycles_in_that_course=6,
      note="The gut is charged separately from the marrow because they are different organs and "
           "a programme can break one budget while the other has room."),
    # ------------------------------------------------------------- found in the kill's own paper
    H("carboplatin, six doses, after amputation", MARROW, 0.04, PER_COURSE, 25, True,
      "grade 3 to 4 neutropenia in 1 of 25 dogs in the carboplatin-alone arm (one grade 4, no "
      "grade 3), with grade 2 in a further 6 and one grade 2 thrombocytopenia.",
      cycles_in_that_course=6,
      note="THIS FIGURE WAS IN THE SAME TABLE AS THE KILL and the agent had been declared "
           "uncharged for want of one. The 425-day disease-free interval this line reads off "
           "Skorupski's carboplatin-alone arm and the toxicity count come from one paper, two "
           "tables apart. Three carboplatin marrow figures now stand in this line's record, 4% "
           "here, 9% in the alternating course and 18% in a 50-dog series, and the spread is "
           "the finding: the binding number is a distribution, not a point."),
    H("carboplatin, six doses, after amputation", GUT, 0.00, PER_COURSE, 25, True,
      "no grade 3 or 4 vomiting, diarrhoea or anorexia in 25 dogs; one grade 1 vomiting was the "
      "highest recorded.",
      cycles_in_that_course=6,
      note="A ZERO IS CARRIED AS A BOUND and not as a zero: with 25 dogs the rule of three puts "
           "the upper 95% limit at 12.0% per course, which is what a budget must be charged. "
           "The row exists so that the gut is not silently free for this agent."),
    H("peptide vaccine made from bacteria-infected tumour cells", IMMUNE, 0.00, PER_COURSE, 20,
      True,
      "no vaccine-associated toxicity recorded in 20 vaccinated dogs given six monthly doses "
      "alongside amputation and adjuvant carboplatin.",
      cycles_in_that_course=6,
      note="A ZERO HERE IS A BOUND AND NEVER A ZERO. THE LARGEST KILL IN THIS LINE'S TABLE HAD "
           "NO TOXICITY FIGURE AT ALL, and the figure "
           "was one sentence inside the trial that supplied the kill. Charged as a bound: 3 of "
           "20 by the rule of three is 15.0% per course, which is the honest charge for an "
           "unobserved event in a cohort of twenty, and it is larger than anything else this "
           "programme pays on the immune axis."),
    H("inhaled interleukin-15, for visible lung spread", LUNG_TISSUE, 0.00, PER_COURSE, 6, True,
      "no dose-limiting toxicity in the 50 ug twice-daily cohort, which is the dose this trial "
      "declared tolerated; the two dose-limiting events that set the ceiling were soft-tissue "
      "necrosis at 70 ug, and of 19 grade 3 to 4 events across all 21 dogs only 5 were judged "
      "possibly treatment-related, the rest being attributed to the disease.",
      cycles_in_that_course=1,
      note="A ZERO AT THE RECOMMENDED DOSE IS A BOUND AND NEVER A ZERO. A DOSE-FINDING TRIAL "
           "PRICES THE DOSE IT RECOMMENDS, not the dose that failed. "
           "Charging the 70 ug events against a 50 ug schedule would be charging a dose nobody "
           "would give. The bound at the recommended dose is 3 of 6 by the rule of three, 50% "
           "per course, which is wide because the cohort is six dogs, and that width is the "
           "point: this agent is cheap to give and expensive to be sure about. The attribution "
           "split matters too, because 19 of 19 charged to the drug would be a figure about "
           "advanced lung disease rather than about interleukin-15."),
    H("bone-seeking samarium-153", MARROW, 0.075, PER_COURSE, 40, True,
      "no dose-limiting marrow failure in 40 dogs given one or two doses at 37 MBq/kg, so this "
      "is the bound 40 dogs support (3/40) and not a count. What the trial DID measure is a "
      "depression of platelets and white cells below baseline for up to four weeks in the "
      "cohort as a whole, significant at p < 0.05 and transient in every dog.",
      cycles_in_that_course=2,
      note="THE LIMITING ORGAN FOR THIS AGENT, PREVIOUSLY UNCHARGED and recorded as such in the "
           "row below. It is charged here at the bound its cohort size supports, NOT at the "
           "share of dogs whose counts fell, because a transient depression that recovered in "
           "four weeks is not a serious event and charging it as one would bar the agent for "
           "the thing it was shown to survive. The absorbed dose agrees with the mild reading: "
           "2.1 Gy to the red marrow a course against 11.5 Gy to the bone surface, a ratio of "
           "about five and a half, which is why a bone-seeker can be given at all. The cohort is "
           "the forty-dog series already cited for this agent, and the marrow dose comes from "
           "the dosimetry cited in bone.cytotoxic, at the identical activity per kilogram."),
    H("bone-seeking samarium-153", THE_LIMB, 0.125, PER_COURSE, 32, True,
      "worsening lameness two weeks after the first dose in 4 of 32 dogs with a primary limb "
      "tumour, against improvement in 20 and no change in 8.",
      cycles_in_that_course=4,
      note="THE AGENT'S OWN SERIES CARRIES BOTH ITS EFFECT AND ITS HARM, and the harm here is a "
           "worsening of the thing it is given to relieve. Its marrow dose is not in this paper "
           "and the marrow is where a bone-seeking radionuclide concentrates by the same "
           "mechanism that takes it to bone, so the limiting organ for this agent is still "
           "uncharged and is recorded as such. The same series also measures a survival of 93 "
           "days against 134 for amputation alone, not significantly different, so this agent "
           "arrives at the one site nothing else reaches and carries no kill when it gets "
           "there."),
    H("sirolimus added to standard care", GUT, 0.033, PER_COURSE, 92, True,
      "grade 3 or 4 events in 3 of the 92 dogs that started it, two fevers and one nausea, with "
      "no fatal event; 17 of 92 had any event at all, most commonly lethargy in 7, diarrhoea in "
      "6, anorexia in 5 and nausea in 4.",
      cycles_in_that_course=4,
      note="FROM THE SAME TRIAL AS ITS KILL, and that trial is the largest in this disease at "
           "309 dogs. The gut carries the charge because the named events are gut events; the "
           "two fevers have no organ and stay out of the ledger on this line's own rule. The "
           "authors call the drug well tolerated and report no benefit, so this row prices an "
           "agent that is cheap and does nothing, which is worth having because a programme can "
           "otherwise add it for free."),
    H("toceranib", GUT, 0.111, PER_COURSE, 63, True,
      "withdrawal for treatment-related adverse events in 8 of 63 dogs on toceranib against 1 of "
      "63 controls on the same backbone, an increment of 7 of 63; the events named are diarrhoea, "
      "neutropenia and weight loss.",
      cycles_in_that_course=1,
      note="CONDITIONED ON THE CONTROL ARM, which is what makes it an increment rather than a "
           "rate: both arms were on piroxicam and cyclophosphamide, so 8 of 63 counts the "
           "backbone as well. This line previously held the same 8 of 63 in NAMES_NO_ORGAN "
           "because the withdrawal count names no organ, and that was right about the count and "
           "wrong about the paper, which names the organs one sentence later. The gut carries "
           "the charge because diarrhoea leads the list; the marrow charge for this agent is "
           "still unseparated from it and is declared, not assumed to be zero."),
    H("carboplatin alternating with doxorubicin", HEART, 0.02, PER_COURSE, 133, False,
      "congestive heart failure in 3 of 133 dogs at a median cumulative dose of 120 mg/m2, with "
      "electrocardiographic changes in 16 (12%) against a historical 17.7% of 175, the lower rate "
      "being attributed to giving the drug over an hour rather than as a push.",
      cycles_in_that_course=4,
      note="DOGS IN GENERAL AND A DIFFERENT COHORT from the two rows above, which are this "
           "disease; the row is filed under the protocol that contains the drug because that is "
           "the only entry in the catalogue that carries it. The organ is the one that makes this "
           "drug unrepeatable: the injury is cumulative and irreversible, so a second course is "
           "not a second draw from the same budget. The infusion rate is a free lever on it."),
    H("daily low-dose cyclophosphamide after carboplatin", BLADDER, 0.58, PER_COURSE, 19, True,
      "treatment stopped for bladder inflammation in 11 of 19 dogs.",
      note="The highest single-organ rate in this catalogue, measured in this disease, and it is "
           "a stopping rate rather than a graded event rate, so it bounds the harm from below as "
           "a share of dogs in whom the drug could not be continued."),
    H("zoledronate", KIDNEY, 0.08, PER_COURSE, 95, True,
      "raised kidney values on 8 occasions in 95 dogs. The denominator is occasions and not dogs, "
      "so this is an upper bound on the share of dogs affected.",
      note="Carried as a bound, with its direction stated: 8 occasions in 95 dogs cannot be more "
           "than 8 dogs in 95."),
    H("antibody against PD-L1", MARROW, 0.083, PER_COURSE, 12, False,
      "a grade 4 fall in platelets in 1 of 12 dogs. CHARGED TO THE MARROW, because a platelet is "
      "made in the marrow.",
      note="This is the exact row a sibling line charged to an axis called 'immune', which left "
           "the marrow looking free while the marrow was the binding organ. Two of the twelve "
           "dogs had this tumour."),
    H("antibody against PD-L1", LIVER, 0.083, PER_COURSE, 12, False,
      "a grade 3 rise in a liver enzyme in 1 of 12 dogs."),
    H("JPH203, a blocker of the amino-acid transporter the cell uses to raise that signal",
      LIVER, 0.167, PER_COURSE, 6, False,
      "grade 3 liver dysfunction in 1 of 6 people at 60 mg/m2, which set the maximum tolerated "
      "dose, and in the first person dosed at 85.",
      note="People, not dogs. THE ORGAN MAY NOT TRANSFER: the liver events clustered in rapid "
           "acetylators and the dog is acetylation deficient as a species, which for a drug of "
           "this chemistry points the harm away from the liver and towards the red cell. Both "
           "rows are therefore carried and the budget is charged twice until a dog is dosed, "
           "which is the conservative direction."),
    H("JPH203, a blocker of the amino-acid transporter the cell uses to raise that signal",
      RED_CELLS, 0.167, PER_COURSE, 6, False,
      "the same rate moved to the organ the species difference points at, rather than removed "
      "from the ledger.",
      note="A DERIVED DIRECTION, not a measurement. It is charged at the same size as the "
           "measured liver rate because nothing supports making it smaller, and charging it "
           "twice is the only honest way to carry a transfer whose target organ is uncertain."),
    H("focused radiation to the primary instead of surgery", THE_LIMB, 0.41, PER_COURSE, 123, True,
      "the treated bone broke in 41% of 123 dogs.",
      note="The highest rate of any kind in this line and it is the cost of keeping the limb "
           "without removing the bone. It is charged to the limb and not to the dog, because a "
           "fracture is not a death; the gates charge the anaesthetic for its repair."),
    H("live bacterial vaccine carrying HER2", WHOLE_ANIMAL, 0.082, PER_COURSE, 49, True,
      "4 of 49 dogs were infected by the vaccine strain itself.",
      note="Charged to the whole dog rather than to an organ because a systemic infection by the "
           "agent is not an organ injury. It is the only row in this catalogue where the "
           "treatment can give the dog a different disease."),
    H("inhaled doxorubicin or paclitaxel", LUNG_TISSUE, 0.20, PER_COURSE, 18, False,
      "lung scarring with the doxorubicin arm. The share is this line's reading of 'several of "
      "18' and is the weakest number in this table.",
      note="Marked as the weakest row: the paper reports the injury without a clean denominator, "
           "so 20% is a placeholder that must be replaced before any programme uses this route. "
           "It is deliberately NOT given a smaller value, because the lung is the compartment "
           "this whole line is trying to clear."),

    # ---- added when the kill table was checked against this one, agent by agent ----
    Harm("macrophage activator in liposomes (L-MTP-PE)", MARROW, 0.0,
         PER_COURSE, 14, True,
         "a randomised double-blind trial reporting NO significant toxic effect beyond a rise in "
         "body temperature of 1 to 2 C for a few hours after each injection",
         1,
         "A ZERO-EVENT COUNT, carried as a zero rate and never to be read as a zero risk: with "
         "14 dogs the rule of three puts the upper bound at 3/14, so this agent's serious-event "
         "rate is bounded at 21% rather than known to be nil, and zero_event_bound() is what a "
         "load calculation must use. The figure is the randomised trial's own, read at source."),
    Harm("pamidronate", KIDNEY, 1 / 33, PER_COURSE, 33, True,
         "clinically relevant rises in creatinine and urea in 1 of 33 tumour-bearing dogs given "
         "1.0 mg/kg every 28 days, with kidney function tested before every dose",
         1,
         "Ten of the 33 dogs had this disease. The safety cohort is cited in the candidate "
         "entry, which is where every source on this table is read from."),
)

# How many anaesthetic episodes each treatment costs. One per radiation FRACTION, because a dog
# cannot be asked to hold still. Measured in this disease where stated.
ANAESTHETIC_EPISODES: tuple[tuple[str, int, int, str], ...] = (
    ("amputation of the limb", 1, 1,
     "one operation, one anaesthetic."),
    ("limb-sparing surgery with an implant or graft", 1, 3,
     "one for the operation, and up to two more for the revisions that 31 of 192 dogs needed."),
    ("palliative radiation to the primary", 2, 4,
     "the 165-dog cohort this line cites was given 8 Gy twice, so two fractions and two "
     "anaesthetics; the four-fraction protocol in 24 dogs is four, on days 0, 7, 14 and 21."),
    ("focused radiation to the primary instead of surgery", 1, 5,
     "stereotactic protocols in this disease ran from one to five fractions. The protocol of the "
     "123-dog cohort itself was not retrieved this pass, so the range is taken from the 9-dog "
     "stereotactic series and marked as a transfer within the same disease and modality."),
    ("focused radiation to a deposit in a vertebra", 1, 5,
     "the same series, which is the source for this row rather than a transfer."),
    ("removal of lung deposits", 1, 2,
     "one for each thoracotomy; two where both sides are done."),
    ("microwave heating of the primary", 1, 1, "one procedure."),
    ("cisplatin into the limb artery, with radiation, before limb-sparing surgery", 2, 6,
     "one for each arterial infusion plus the radiation fractions and the operation."),
)


def validate() -> None:
    names = {c.name for c in _candidates.CANDIDATES}
    for h in HARMS:
        if h.agent and h.agent not in names:
            raise UnknownName(f"{h.agent!r} is not a candidate in bone.candidates")
        if h.organ not in ORGANS:
            raise UnknownName(f"{h.agent}: {h.organ!r} is not an organ")
        if h.per not in DENOMINATORS:
            raise UnknownName(f"{h.agent}: {h.per!r} is not a denominator")
        if not 0.0 <= h.rate <= 1.0:
            raise UnknownName(f"{h.agent}: {h.rate} is not a share of dogs")
        if h.dogs <= 0:
            raise UnknownName(f"{h.agent}: a rate with no denominator")
        if "PMID" in h.what_was_counted or "PMID" in h.note:
            raise UnknownName(f"{h.agent}: a harm row carries a PubMed ID of its own")
        if h.agent and "PMID" not in h.source:
            raise UnknownName(f"{h.agent}: the candidate entry carries no source")
    for agent, low, high, why in ANAESTHETIC_EPISODES:
        if agent not in names:
            raise UnknownName(f"{agent!r} (episodes) is not a candidate in bone.candidates")
        if not 1 <= low <= high:
            raise UnknownName(f"{agent}: {low} to {high} is not a count of episodes")
        if not why:
            raise UnknownName(f"{agent}: an episode count with no basis")
    # No axis may be named after a mechanism rather than a tissue.
    for banned in ("immune", "inflammation", "epigenetic", "metabolic"):
        if banned in ORGANS:
            raise UnknownName(f"{banned!r} is a mechanism, not an organ")


def whole_course_load(harm: Harm, repeats: int = 1) -> float:
    """The share of dogs with a serious event in this organ over the whole course.

    A per-cycle or per-episode rate compounds: one minus the chance of getting through every one
    of them. A PER-COURSE rate does not, because it already counts the course, and compounding it
    is the fault that turned 3.9% into 22.4% on a sibling line. Asking for that raises.
    """
    validate()
    if harm.per == PER_COURSE:
        if repeats != 1:
            raise ARateAlreadyCoversTheCourse(
                f"{harm.agent or 'procedure'}: {harm.rate:.1%} is already a rate per whole course "
                f"of {harm.cycles_in_that_course} cycles. Compounding it over {repeats} would "
                f"give {1 - (1 - harm.rate) ** repeats:.1%}, which counts the same dogs again.")
        return harm.rate
    if repeats < 1:
        raise UnknownName("a course with no cycles in it")
    return 1.0 - (1.0 - harm.rate) ** repeats


def load_by_organ(agents: tuple[str, ...]) -> dict:
    """Every organ's load under a set of agents, and which organs break the budget.

    Two agents injuring the same organ compound, because they are separate insults to the same
    tissue; that IS the right place to compound, and it is why the organ and not the mechanism has
    to be the axis.
    """
    validate()
    unknown = [a for a in agents if not any(h.agent == a for h in HARMS)]
    if unknown:
        raise UnknownName(f"no harm on record for {unknown}")
    loads: dict[str, float] = {}
    who: dict[str, list[str]] = {}
    for h in HARMS:
        if h.agent in agents:
            surviving = 1.0 - loads.get(h.organ, 0.0)
            loads[h.organ] = 1.0 - surviving * (1.0 - whole_course_load(h))
            who.setdefault(h.organ, []).append(h.agent)
    over = {o: v for o, v in loads.items() if v > BUDGET_PER_ORGAN}
    return {"loads": dict(sorted(loads.items(), key=lambda kv: -kv[1])),
            "agents_per_organ": {o: tuple(a) for o, a in who.items()},
            "budget": BUDGET_PER_ORGAN, "organs_over_budget": dict(sorted(over.items())),
            "passes": not over}


def rate_at_a_reduced_dose(full_dose_rate: float, dose_fraction: float,
                           slope_per_halving: float) -> float:
    """The event rate at a fraction of the full dose, DERIVED rather than swept flat.

    A probit on log dose through the measured full-dose rate: the rate falls by slope_per_halving
    standard deviations for every halving of the dose. A flat prior would put as much weight on
    'the same rate at a quarter dose' as on 'no events at all', which is generous rather than
    neutral, and is how an unmeasured harm comes to look affordable.
    """
    if not 0.0 < dose_fraction <= 1.0:
        raise UnknownName(f"{dose_fraction} is not a fraction of the dose")
    if not 0.0 < full_dose_rate < 1.0:
        raise UnknownName(f"{full_dose_rate} is not a rate a probit can pass through")
    if slope_per_halving <= 0:
        raise UnknownName("a dose-response that does not respond")
    halvings = math.log(1.0 / dose_fraction, 2.0)
    z = _probit(full_dose_rate) - slope_per_halving * halvings
    return _phi(z)


def _probit(p: float) -> float:
    """The inverse normal, by bisection: no third-party package is importable on this line."""
    lo, hi = -8.0, 8.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if _phi(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def _phi(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


# The steepness of that dose-response is not measured in any of these trials, so it is a stated
# prior with its range written down rather than a number chosen to suit.
SLOPE_LOW = 0.5
SLOPE_HIGH = 2.0
SLOPE_GRADE = "stated prior"


def dose_that_fits_the_budget(harm: Harm, draws: int = 20000, seed: int = 13) -> dict:
    """The largest share of the full dose that keeps this organ inside the budget, swept."""
    validate()
    rng = random.Random(seed)
    out = []
    for _ in range(draws):
        slope = rng.uniform(SLOPE_LOW, SLOPE_HIGH)
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2.0
            if rate_at_a_reduced_dose(harm.rate, max(mid, 1e-6), slope) <= BUDGET_PER_ORGAN:
                lo = mid
            else:
                hi = mid
        out.append(lo)
    out.sort()
    return {"agent": harm.agent, "organ": harm.organ, "full_dose_rate": harm.rate,
            "budget": BUDGET_PER_ORGAN, "slope_prior": (SLOPE_LOW, SLOPE_HIGH),
            "median_share_of_full_dose": out[draws // 2], "p05": out[int(0.05 * draws)],
            "p95": out[int(0.95 * draws)],
            "already_inside_the_budget": harm.rate <= BUDGET_PER_ORGAN}


def episodes_for(agents: tuple[str, ...]) -> dict:
    """How many anaesthetic episodes a programme costs, counted per fraction.

    This is the count bone.gates.day_zero_charge() must be given. A sibling line charged one
    episode where its programme needed thirty-one, because it counted courses of radiation rather
    than fractions.
    """
    validate()
    low = high = 0
    named = []
    for agent in agents:
        row = next((r for r in ANAESTHETIC_EPISODES if r[0] == agent), None)
        if row is None:
            continue
        low += row[1]
        high += row[2]
        named.append({"agent": agent, "low": row[1], "high": row[2], "why": row[3]})
    return {"episodes_low": low, "episodes_high": high, "per_treatment": tuple(named),
            "charge_low": _gates.day_zero_charge(max(low, 1)),
            "charge_high": _gates.day_zero_charge(max(high, 1))}


def verify_the_budget_bites() -> dict:
    """Hand the gate cases it must reject, because this project has shipped a gate that matched
    nothing and passed silently."""
    validate()
    checks = {}
    # 1. A programme on the agent with the highest single-organ rate must fail.
    worst = max(HARMS, key=lambda h: h.rate)
    checks["the_worst_single_agent_fails"] = not load_by_organ((worst.agent,))["passes"]
    # 2. Two agents on the same organ must compound to more than either alone.
    both = load_by_organ(("carboplatin alternating with doxorubicin", "antibody against PD-L1"))
    one = load_by_organ(("carboplatin alternating with doxorubicin",))
    checks["two_agents_on_one_organ_compound"] = both["loads"][MARROW] > one["loads"][MARROW]
    # 3. Compounding a per-course rate must raise.
    try:
        whole_course_load(HARMS[0], repeats=6)
        checks["a_course_rate_cannot_be_compounded"] = False
    except ARateAlreadyCoversTheCourse:
        checks["a_course_rate_cannot_be_compounded"] = True
    # 4. A radiation course must cost more than one anaesthetic.
    checks["radiation_costs_more_than_one_anaesthetic"] = (
        episodes_for(("palliative radiation to the primary",))["episodes_high"] > 1)
    # 5. A reduced dose must lower the rate.
    checks["a_lower_dose_lowers_the_rate"] = (
        rate_at_a_reduced_dose(0.5, 0.25, 1.0) < rate_at_a_reduced_dose(0.5, 1.0, 1.0))
    return checks


def findings() -> dict:
    validate()
    in_disease = [h for h in HARMS if h.in_this_disease]
    return {"harms_on_record": len(HARMS),
            "organs_charged": len({h.organ for h in HARMS}),
            "measured_in_this_disease": len(in_disease),
            "budget_per_organ": BUDGET_PER_ORGAN,
            "highest_single_organ_rate": max(h.rate for h in HARMS),
            "agents_with_an_episode_count": len(ANAESTHETIC_EPISODES),
            "gate_checks": verify_the_budget_bites()}


# ---------------------------------------------------------------------------------------------
# TWO ASSERTIONS ABOUT HOW A HARM FIGURE IS CARRIED, both from defects found on a sibling line
# ---------------------------------------------------------------------------------------------

# Agents that carry a kill in bone.kill and have NO harm entry here. An absent harm reads as a
# charge of zero. A sibling line credited almost all of its programme's depth to an agent with no
# harm entry at all, whose figures sat in the SAME PAPER as the kill, toxicity being that trial's
# primary endpoint; charged, its treatment mortality went from 0.8% to 13% and the programme fell
# behind standard care. This list is declared so the gap is visible in the record and so that a
# newly added kill without a harm breaks the suite instead of passing quietly.
KNOWN_UNCHARGED: tuple[str, ...] = (
    "auranofin added to standard care",
    "cisplatin into the limb artery, with radiation, before limb-sparing surgery",
    "cisplatin, four doses, after amputation",
    # Added when the audit's scope widened from "carries a kill" to "could contribute to a
    # verdict". Three of these are CHARGED ELSEWHERE and the rest are not sourced.
    "amputation of the limb",
    "limb-sparing surgery with an implant or graft",
    "removal of lung deposits",
    "focused ultrasound that breaks the tumour up (histotripsy)",
    "microwave heating of the primary",
    "microwave heating of a lung deposit",
    "inhaled interleukin-2 in liposomes",
    "a blocker of the do-not-eat-me signal, built for the dog",
)

CHARGED_ELSEWHERE = (
    "amputation of the limb",
    "limb-sparing surgery with an implant or graft",
    "removal of lung deposits",
)

WHY_EACH_IS_STILL_UNCHARGED: dict[str, str] = {
    "cisplatin, four doses, after amputation":
        "the kidney is its limiting organ in this species and the review that says so gives no "
        "rate for this schedule",
    "auranofin added to standard care": "no canine figure retrieved this pass",
    "cisplatin into the limb artery, with radiation, before limb-sparing surgery":
        "filed as conditioning for another step rather than therapy, so it carries no kill of its "
        "own to charge against; its procedural hazard belongs with the operation",
    "amputation of the limb":
        "CHARGED ELSEWHERE, in bone.gates: an operation's hazard is a death per anaesthetic "
        "episode and a bound on surgical death, paid once rather than over a course, and it is "
        "deliberately not an organ load. The limb-sparing complications are in gates too.",
    "limb-sparing surgery with an implant or graft":
        "CHARGED ELSEWHERE, in bone.gates, and the six reconstructions have separately measured "
        "infection and failure rates in bone.candidates.RECONSTRUCTIONS, which the bundled row "
        "cannot represent",
    "removal of lung deposits":
        "CHARGED ELSEWHERE, in bone.gates, as anaesthetic episodes; a thoracotomy's own "
        "complication rate in this disease was not retrieved this pass",
    "focused ultrasound that breaks the tumour up (histotripsy)":
        "no harm figure retrieved: the only canine report in this disease is a first use",
    "microwave heating of the primary": "no canine harm figure retrieved this pass",
    "microwave heating of a lung deposit": "no canine harm figure retrieved this pass",
    "inhaled interleukin-2 in liposomes": "no harm figure retrieved this pass",
    "a blocker of the do-not-eat-me signal, built for the dog":
        "a near-future agent with no dog exposure at all. Under the project's rule its load must "
        "be derived from the class at its maximum tolerated dose and labelled a class "
        "assumption; this line has no class assumption yet and adding one is the next step here, "
        "because the class's known harm in people is destruction of red cells.",
}


CHARGED_AFTER_RE_READING_THE_KILL_S_OWN_PAPER: dict[str, str] = {
    "carboplatin, six doses, after amputation":
        "grade 3 to 4 neutropenia 1 of 25, and no grade 3 or 4 gut event in 25, both in the same "
        "table as the 425-day disease-free interval this line reads off that arm",
    "peptide vaccine made from bacteria-infected tumour cells":
        "no vaccine-associated toxicity in 20 dogs, one sentence in the trial that supplied the "
        "kill; charged as a 15.0% bound by the rule of three",
    "toceranib":
        "the withdrawal count names no organ, but the next sentence names diarrhoea, neutropenia "
        "and weight loss, and the control arm gives the increment, 7 of 63",
    "bone-seeking samarium-153":
        "worsening lameness in 4 of 32, in the same series as its survival figure",
    "sirolimus added to standard care":
        "grade 3 or 4 in 3 of the 92 dogs that started it, in the same 309-dog trial that "
        "supplied its kill and found it had none",
    "inhaled interleukin-15, for visible lung spread":
        "the dose-finding trial's own table, with the recommended dose's cohort carrying no "
        "dose-limiting event and the two that set the ceiling given at a higher dose",
}

WHAT_THE_RE_READING_FOUND = (
    "FIVE AGENTS WERE DECLARED UNCHARGED FOR WANT OF A HARM FIGURE AND EVERY FIGURE WAS INSIDE A "
    "PAPER THIS LINE ALREADY CITED, in one case in the same table as the kill. The declaration "
    "was honest and the reasons were written down, which is exactly why nothing in the record "
    "showed the gap: a reason for an absence reads like a finding about the drug. The charged "
    "count went from 6 of 23 contributors to 11 of 23 without a single new search, and the "
    "agent it mattered most for is the one carrying the largest kill in the table. The lesson is "
    "procedural: before an agent is declared uncharged, the paper its kill came from is re-read "
    "for an adverse-event table, and the declaration records that this was done."
)


def zero_event_bound(dogs: int) -> float:
    """The upper bound a zero-event count supports, which is what gets charged, never zero."""
    if dogs <= 0:
        raise UnknownName("a bound needs a denominator")
    return 3.0 / dogs


def every_agent_with_a_kill_carries_a_harm() -> dict:
    """An agent with a kill and no harm entry is charged nothing at all.

    Checked against a DECLARED list rather than against zero, so the absences sit in the record
    and a newly added kill with no harm fails the suite instead of passing quietly.
    """
    from . import closure as _closure
    from . import kill as _kill
    # The scope is every agent that can CONTRIBUTE TO A VERDICT, not every agent with a kill
    # row. A sibling line's arrest agent sat in its catalogue as an arm with no agent
    # declaration at all, so it had neither a kill entry nor a harm entry and nothing counted it
    # missing. Here the contributors are the agents with an effect source AND the agents the
    # closure engine can use, which is a larger set.
    with_a_kill = ({s.agent for s in _kill.EFFECT_SOURCES}
                   | set(_closure.AGENT_EFFECTORS))
    with_a_harm = {h.agent for h in HARMS}
    uncharged = tuple(sorted(with_a_kill - with_a_harm))
    undeclared = tuple(a for a in uncharged if a not in KNOWN_UNCHARGED)
    stale = tuple(a for a in KNOWN_UNCHARGED if a not in uncharged)
    return {
        "agents_that_could_contribute_to_a_verdict": len(with_a_kill),
        "agents_with_a_kill": len({s.agent for s in _kill.EFFECT_SOURCES}),
        "of_those_with_a_harm_entry": len(with_a_kill & with_a_harm),
        "uncharged": uncharged,
        "undeclared_and_therefore_a_new_defect": undeclared,
        "declared_but_now_charged": stale,
        "clean": not undeclared and not stale,
        "zero_event_rows": tuple((h.agent, h.dogs, zero_event_bound(h.dogs))
                                for h in HARMS if h.rate == 0.0),
        "why_each_is_still_uncharged": {
            a: WHY_EACH_IS_STILL_UNCHARGED.get(
                a, "NOT DECLARED: this agent carries a kill, has no harm entry, and no reason "
                   "is on record, so it is being charged nothing at all")
            for a in uncharged},
        "the_direction": "an absent harm always favours the agent, so charging these is a "
                         "correction that runs against every programme that would use one",
    }


EXPOSURE_UNITS = ("per whole course as given in the trial", "per episode", "per cycle",
                  "per dog-day")


def every_harm_has_an_explicit_exposure_unit() -> dict:
    """A rate with no unit is the defect that compounds a whole-course figure over its own cycles.

    On a sibling line thirteen of sixteen harm-bearing agents carried a count with no exposure
    unit and the binding organ load fell from 0.146 to 0.019 once it was fixed -- a correction
    that FAVOURS the programme, which is why nobody had looked for it. Here every row carries a
    unit from a closed set, and whole_course_load() already refuses to compound a per-course rate,
    so the defect cannot arise; this function is what fails if a row ever arrives without one.
    """
    missing = tuple(h.agent for h in HARMS if h.per not in EXPOSURE_UNITS)
    if missing:
        raise UnknownName(f"harm rows with no recognised exposure unit: {missing}")
    units = {}
    for h in HARMS:
        units[h.per] = units.get(h.per, 0) + 1
    return {
        "rows": len(HARMS),
        "units_in_use": units,
        "rows_with_no_unit": 0,
        "the_guard_that_makes_it_safe": "whole_course_load() raises ARateAlreadyCoversTheCourse "
                                        "if a per-course rate is given a repeat count, and names "
                                        "the inflated number it would otherwise have produced",
        "direction": "this correction favours a programme rather than penalising it, which is "
                     "why it is the kind that survives an audit: nobody checks a number that "
                     "argues against what they are proposing",
    }


def no_agent_with_its_own_measurement_carries_a_class_assumption() -> dict:
    """A class figure is a fallback where no anchor exists in any species, never a substitute.

    On a sibling line the strongest agent in the model was wrongly excluded because it was
    charged a class figure from a three-plus-three anchor while six canine series and 126 dogs
    sat behind it. Every row here is measured, so there is no class assumption to misapply; the
    point of the function is that adding one on top of a measured row fails the suite.
    """
    offenders = []
    measured = {h.agent for h in HARMS if h.dogs > 0}
    for h in HARMS:
        if h.dogs == 0 and h.agent in measured:
            offenders.append(h.agent)
    return {
        "harm_rows": len(HARMS),
        "rows_measured_in_dogs": len(measured),
        "rows_from_a_class_assumption": sum(1 for h in HARMS if h.dogs == 0),
        "agents_carrying_both": tuple(offenders),
        "clean": not offenders,
        "latent_not_absent": "this line has no class assumption today, so the defect is not "
                             "reachable; that is not the same as the machinery being unable to "
                             "produce it, and the check stays in the suite for when a class "
                             "figure is added for an agent that has no canine anchor at all",
    }


# ---------------------------------------------------------------------------------------------
# Where the budget appears, checked rather than assumed
# ---------------------------------------------------------------------------------------------

WHERE_THE_BUDGET_APPEARS = (
    "THE BUDGET IS 0.33 AND IT IS ONLY EVER COMPARED AGAINST, NEVER DIVIDED BY. A sibling line "
    "found its own cap coded at 0.50 against this project's standing figure of one serious event "
    "in three, with every load computed as a measured rate divided by that cap, so the generous "
    "value sat silently under every margin and one of its rows fell from +0.030 to +0.006 when "
    "corrected. This branch was cut from the line that came back clean, and the check confirms "
    "it inherited the clean form in both respects: the constant is 0.33, and every use of it is "
    "a comparison, so a load here is a probability of a serious event accumulated over the whole "
    "course and tested against the budget directly. There is no second divisor for a generous "
    "number to hide in. The one place a 0.5 appears on this line is the upper end of a sweep "
    "over an unmeasured event rate, which is a different quantity and is labelled as one."
)


def the_budget_matches_the_standing_figure() -> dict:
    """The value itself, checked here; HOW it is used is checked in the test, which may read
    this file. This module may not: the import fence in bone.inheritance refuses any module in
    the package that opens a file, because a module that reads a file can read a number from
    outside the package, and that fence is worth more than the convenience of checking my own
    source from inside myself."""
    return {
        "the_value": BUDGET_PER_ORGAN,
        "the_standing_figure": 1.0 / 3.0,
        "matches_the_standing_figure": abs(BUDGET_PER_ORGAN - 1.0 / 3.0) < 0.01,
        "the_grade": BUDGET_GRADE,
        "why_it_matters": WHERE_THE_BUDGET_APPEARS,
    }
