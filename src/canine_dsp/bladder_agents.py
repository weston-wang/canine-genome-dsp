"""Every treatment that could act on this disease, with the trial arm and the harm table behind it.

Three things are kept strictly apart, because conflating them is how a model credits a kill nobody
measured:

  ARMS    what a trial observed: counts of complete remission, partial remission, stable disease and
          progression, with the schedule they were read on. A kill rate is DERIVED from these in
          `bladder_kinetics`, never typed in here.
  HARMS   what a trial observed going wrong, with the EVENT KIND on every count. An any-grade count
          is not chargeable against a serious-event budget and is carried as unchargeable rather
          than quietly summed. A death is not an organ load: it goes to the mortality ledger.
  TIERS   whether the agent exists today, is near-future (clinical-stage evidence of the modality,
          a stated path to the dog, and a derived or transferred dose), or is theoretical. A
          theoretical agent never counts toward a closure, and the tier mix of any programme is
          reported with it.

A class is excluded only because its kill is contradicted, because a named escape defeats it, or
because its harm cannot be afforded -- never because canine data are absent. `EXCLUDED` records
each exclusion with which of those three it is.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from . import bladder_evidence as E
from .bladder_escapes import Axis
from .bladder_sites import Channel


class Tier(str, Enum):
    EXISTS_TODAY = "exists today (licensed, off-label, or already given to dogs in a trial)"
    NEAR_FUTURE = "near future (the modality is clinical-stage, the path to the dog is stated, the "
    THEORETICAL = "theoretical (no clinical evidence of the mechanism in any species)"


class EventKind(str, Enum):
    """What a harm count IS. Required on every harm; an undeclared count raises."""
    GRADE3PLUS_DOG = "serious (grade 3 or worse) events counted in dogs"
    GRADE3PLUS_HUMAN = "serious (grade 3 or worse) events counted in people"
    ANYGRADE_DOG = "events of ANY grade counted in dogs: NOT chargeable to a serious-event budget"
    NO_COUNT = "the source reports the event without a grade: NOT chargeable"
    DEATH = "a death: charged in the mortality ledger, never as an organ load"


CHARGEABLE = (EventKind.GRADE3PLUS_DOG, EventKind.GRADE3PLUS_HUMAN)

ORGANS = ("kidney", "bladder and urethra", "marrow", "gut", "liver", "skin", "circulation",
          "nerve", "immune", "lung")


class UnknownOrgan(KeyError):
    """Raised rather than ignored, so a mistyped organ cannot return an unconstrained answer."""


@dataclass(frozen=True)
class Arm:
    key: str
    agent: str
    cr: int
    pr: int
    sd: int
    pd: int
    source: str
    scope: E.Scope
    read_on: str                  # the response schedule, which sets the time priors
    fixed_day: float | None       # a fixed assessment day, or None for best response in a window
    note: str = ""

    @property
    def n(self) -> int:
        return self.cr + self.pr + self.sd + self.pd

    def pointer(self) -> str:
        return E.SOURCES[self.source].pointer()


@dataclass(frozen=True)
class Harm:
    agent: str
    organ: str
    events: int
    dogs: int
    kind: EventKind
    source: str
    dog_days: float | None = None   # exposure, where the source gives a treatment duration
    what: str = ""

    @property
    def chargeable(self) -> bool:
        return self.kind in CHARGEABLE


@dataclass(frozen=True)
class Agent:
    key: str
    name: str
    tier: Tier
    axes: tuple[Axis, ...]
    channels: tuple[Channel, ...]
    arms: tuple[str, ...] = ()
    organs: tuple[str, ...] = ()        # organs it loads, even where the count is zero
    note: str = ""
    path_to_the_dog: str = ""           # required for NEAR_FUTURE
    evidence: tuple[str, ...] = ()


ARMS: dict[str, Arm] = {}
HARMS: list[Harm] = []
AGENTS: dict[str, Agent] = {}

# Assessment schedules, which decide the time priors a kill rate is derived under. Read from the
# trial full texts, not assumed: the two Tokyo trials score by VOLUME at best response, assessed at
# least every four weeks; the Purdue trials score at a fixed day 42.
BEST_RESPONSE_4WK = "best response, assessed at least every 4 weeks by ultrasound volume"
FIXED_42 = "a single assessment at day 42"
BEST_RESPONSE_UNSTATED = "best response, assessment interval not stated in the text read"


def _arm(key, agent, cr, pr, sd, pd, source, scope, read_on, fixed_day=None, note=""):
    if key in ARMS:
        raise ValueError(f"arm {key} is declared twice")
    if source not in E.SOURCES:
        raise KeyError(f"arm {key} cites a source {source!r} that is not in the ledger")
    ARMS[key] = Arm(key, agent, cr, pr, sd, pd, source, scope, read_on, fixed_day, note)


# Agents that carry harm counts but are NOT in the catalogue, declared on purpose: the excluded
# pair's evidence, and radiation, whose harm is a dose-response rather than a rate.
HARM_ONLY_AGENTS = {
    "cisplatin": "excluded on kidney harm; the count is the evidence for that exclusion",
}


def _harm(agent, organ, events, dogs, kind, source, dog_days=None, what=""):
    if organ not in ORGANS:
        raise UnknownOrgan(f"{organ!r} is not an organ of this budget; the organs are {ORGANS}")
    if source not in E.SOURCES:
        raise KeyError(f"a harm of {agent} cites a source {source!r} that is not in the ledger")
    if not isinstance(kind, EventKind):
        raise ValueError(f"a harm of {agent} has no event kind; every count must say what it is")
    HARMS.append(Harm(agent, organ, events, dogs, kind, source, dog_days, what))


def _agent(key, name, tier, axes, channels, arms=(), organs=(), note="", path="", evidence=()):
    if key in AGENTS:
        raise ValueError(f"agent {key} is declared twice")
    for a in arms:
        if a not in ARMS:
            raise KeyError(f"agent {key} names an arm {a!r} that is not declared")
    for o in organs:
        if o not in ORGANS:
            raise UnknownOrgan(f"agent {key} loads {o!r}, which is not an organ of this budget")
    for k in evidence:
        E.fact(k)
    if tier is Tier.NEAR_FUTURE and not path:
        raise ValueError(f"agent {key} is near-future and states no path to the dog")
    AGENTS[key] = Agent(key, name, tier, tuple(axes), tuple(channels), tuple(arms), tuple(organs),
                        note, path, tuple(evidence))


CASE, CLIN, PROS = E.Scope.CASE, E.Scope.CLINICAL, E.Scope.PROSTATE
A, T, C = Axis, Tier, Channel

# ============================================================================== the comparator arm
_arm("deracoxib_screened", "COX inhibitor", 2, 8, 14, 0, "dhawan2022", CASE, BEST_RESPONSE_UNSTATED,
     note="THE CASE'S OWN ARM: the screened cohort's invasive tumours, treated with a COX inhibitor "
          "alone. No dog progressed as its best response, against 20 of 76 in dogs diagnosed on "
          "signs. This arm is the comparator every other kill is measured against.")
_arm("piroxicam_tokyo", "COX inhibitor", 0, 4, 28, 10, "maeda2022lap", CLIN, BEST_RESPONSE_4WK,
     note="The control arm of the lapatinib trial, by owner preference rather than randomisation.")
_arm("piroxicam_purdue", "COX inhibitor", 2, 4, 18, 10, "knapp1994", CLIN, FIXED_42, 42.0)

# ============================================================================ targeted, exists today
_arm("lapatinib", "HER2/EGFR inhibitor with a COX inhibitor", 1, 23, 15, 5, "maeda2022lap", CLIN,
     BEST_RESPONSE_4WK)
_arm("sorafenib", "vessel-directed inhibitor with a COX inhibitor", 0, 27, 11, 5, "maeda2026sor",
     CLIN, BEST_RESPONSE_4WK)
_arm("vemurafenib", "type I RAF inhibitor", 0, 9, 13, 2, "maeda2023rev", CLIN,
     BEST_RESPONSE_UNSTATED,
     note="Tabulated in the review; 18% of dogs grew new skin tumours, the drug's own class effect.")
_arm("toceranib", "multi-receptor inhibitor", 0, 2, 30, 5, "maeda2023rev", CLIN,
     BEST_RESPONSE_UNSTATED,
     note="Shares of 37 dogs rounded to counts; stable disease in 80% with a median survival of "
          "149 days is control without shrinkage.")

# ================================================================================ immune, dogs
_arm("anti_ccr4_bladder", "anti-CCR4 antibody with a COX inhibitor", 0, 17, 13, 2, "maeda2023rev",
     CLIN, BEST_RESPONSE_4WK)
_arm("anti_ccr4_prostate", "anti-CCR4 antibody with a COX inhibitor", 0, 7, 14, 2, "maeda2022jitc",
     PROS, BEST_RESPONSE_4WK,
     note="The prostatic presentation, with its own matched control arm of 23 dogs: 2 partial "
          "remissions, 13 stable, 8 progressing.")

# ================================================================================ cytotoxics
_arm("vinblastine", "vinblastine alone", 0, 10, 14, 4, "arnold2011", CLIN, BEST_RESPONSE_UNSTATED)
_arm("mitoxantrone", "mitoxantrone with a COX inhibitor", 0, 2, 18, 6, "marvel2017", CLIN, FIXED_42,
     42.0, note="The randomised arm. The single-arm series reads better and is not used.")
_arm("carboplatin", "carboplatin with a COX inhibitor", 0, 3, 13, 8, "allstadt2015", CLIN, FIXED_42,
     42.0)
_arm("cisplatin_alone", "cisplatin alone", 0, 3, 8, 13, "chun1996", CLIN, FIXED_42, 42.0,
     note="Two arms pooled, 8 and 16 dogs. The 13 of 24 progressing by day 42 is what the growth "
          "prior is derived from.")
_arm("cisplatin_cox", "cisplatin with a COX inhibitor", 2, 4, 2, 0, "knapp2000", CLIN, FIXED_42,
     42.0, note="The strongest response of any arm in this disease, and unusable: kidney toxicosis "
                "in 5 of 14 dogs.")
_arm("chlorambucil", "metronomic chlorambucil", 0, 1, 20, 9, "schrempp2013", CLIN,
     BEST_RESPONSE_UNSTATED)
_arm("gemcitabine", "gemcitabine with a COX inhibitor", 2, 8, 19, 8, "marconato2011", CLIN,
     BEST_RESPONSE_UNSTATED)
_arm("doxorubicin", "doxorubicin with a COX inhibitor", 0, 2, 14, 7, "robat2013", CLIN,
     BEST_RESPONSE_UNSTATED)

# ================================================================= addressed constructs, in dogs
_arm("folate_vinblastine", "folate-targeted vinblastine", 0, 5, 4, 0, "dhawan2013", CLIN,
     BEST_RESPONSE_UNSTATED,
     note="Scintigraphy confirmed the address is on the primary AND on nodal and lung deposits.")
_arm("folate_tubulysin", "folate-targeted tubulysin", 0, 3, 17, 8, "szigetvari2018", CLIN,
     BEST_RESPONSE_UNSTATED,
     note="Given only to dogs whose tumours were folate-receptor high. Canine neutrophils carry the "
          "receptor, so the marrow load is a dog-specific cost of this address.")
_arm("azacitidine", "demethylating agent", 0, 4, 9, 4, "hahn2012", CLIN, BEST_RESPONSE_UNSTATED,
     note="Counts sum to 17 of 18 evaluable dogs, as published.")

# ======================================================================== local and delivery routes
_arm("intravesical_mitomycin", "mitomycin instilled into the bladder", 0, 5, 7, 0, "abbo2010", CLIN,
     BEST_RESPONSE_UNSTATED,
     note="Two of 13 dogs had severe marrow suppression from systemic absorption: an instilled "
          "drug is not free of a systemic load.")
_arm("tace", "carboplatin delivered into the tumour's arteries", 0, 28, 1, 0, "jeon2026", CLIN,
     BEST_RESPONSE_4WK, note="Volume fell in 29 of 29 dogs, by a median of 76% at four weeks.")
_arm("intraarterial_carboplatin", "carboplatin into the artery, against the vein", 0, 2, 4, 2,
     "culp2015", CLIN, BEST_RESPONSE_UNSTATED,
     note="Retrospective, 11 dogs against 15 given the same drug into a vein; the arterial route "
          "shrank more and caused less anaemia, lethargy and anorexia.")
_arm("electrochemotherapy", "electrical poration with chemotherapy", 13, 5, 2, 1, "rangel2023",
     CLIN, BEST_RESPONSE_UNSTATED,
     note="13 complete and 5 partial remissions of 21, the highest complete-remission share in this "
          "disease; one death in 24 dogs pooled across series, and two ureteral strictures of 21.")
_arm("radiation_27gy", "radiation, ten fractions of 2.7 Gy", 1, 7, 5, 0, "choy2016", CLIN,
     BEST_RESPONSE_UNSTATED)
_arm("egf_toxin", "EGF-anthrax toxin instilled into the bladder", 0, 0, 6, 0, "jack2020", CLIN,
     BEST_RESPONSE_UNSTATED,
     note="Six dogs after one cycle: every mass trended smaller, none reached partial remission. "
          "Kills HER2-positive and HER2-negative cells alike, in about three minutes of contact.")

# ==================================================================================== harm tables
# Serious events only are chargeable. Exposure is given where the source reports a duration, because
# a hazard of zero events in E dog-days still projects: that is why no agent can run ten years.
_harm("lapatinib", "circulation", 1, 44, EventKind.GRADE3PLUS_DOG, "maeda2022lap", 9724.0,
      "pulmonary hypertension with fainting; the authors call attribution unclear")
_harm("lapatinib", "liver", 0, 44, EventKind.GRADE3PLUS_DOG, "maeda2022lap", 9724.0,
      "no serious liver event in 9,724 dog-days, which still projects a hazard")
_harm("lapatinib", "kidney", 0, 44, EventKind.GRADE3PLUS_DOG, "maeda2022lap", 9724.0)
_harm("lapatinib", "skin", 0, 44, EventKind.GRADE3PLUS_DOG, "maeda2022lap", 9724.0)
_harm("lapatinib", "liver", 20, 44, EventKind.ANYGRADE_DOG, "maeda2022lap", 9724.0,
      "raised ALT of any grade: recorded and NOT chargeable")
_harm("cox", "kidney", 0, 42, EventKind.GRADE3PLUS_DOG, "maeda2022lap", 5376.0)
_harm("cox", "kidney", 1, 43, EventKind.GRADE3PLUS_DOG, "maeda2026sor", 12685.0,
      "acute kidney injury the authors attribute to the COX inhibitor, which resolved when it was "
      "withdrawn while the other drug continued")
_harm("cox", "gut", 6, 34, EventKind.NO_COUNT, "knapp1994", None,
      "gastrointestinal irritation reported without a grade: NOT chargeable as a rate, and used "
      "only as a CEILING, since every serious event is also an any-grade event")
_harm("cox", "gut", 0, 42, EventKind.GRADE3PLUS_DOG, "maeda2022lap", 5376.0,
      "the graded table of the control arm lists no serious gut event")
_harm("lapatinib", "gut", 0, 44, EventKind.GRADE3PLUS_DOG, "maeda2022lap", 9724.0,
      "the graded table lists no serious gut event in either arm")
_harm("sorafenib", "gut", 0, 43, EventKind.GRADE3PLUS_DOG, "maeda2026sor", 12685.0,
      "diarrhoea of any grade in 16% of dogs; none serious")
_harm("sorafenib", "liver", 0, 43, EventKind.GRADE3PLUS_DOG, "maeda2026sor", 12685.0,
      "raised ALT of any grade in 35% of dogs; none serious")
_harm("sorafenib", "kidney", 0, 43, EventKind.GRADE3PLUS_DOG, "maeda2026sor", 12685.0,
      "the one serious kidney event of that trial is charged to the COX inhibitor, which is where "
      "its authors attribute it and where it resolved on withdrawal")
_harm("cox", "kidney", 2, 34, EventKind.NO_COUNT, "knapp1994", None,
      "renal papillary necrosis found at necropsy, not graded in life")
_harm("sorafenib", "circulation", 3, 43, EventKind.GRADE3PLUS_DOG, "maeda2026sor", 12685.0,
      "serious high blood pressure; one of the three also had hypertensive brain injury")
_harm("sorafenib", "nerve", 1, 43, EventKind.GRADE3PLUS_DOG, "maeda2026sor", 12685.0,
      "hypertensive brain injury, in a dog already counted under circulation")
_harm("anti_ccr4", "immune", 0, 55, EventKind.GRADE3PLUS_DOG, "maeda2023rev", None,
      "no serious event in 55 dogs across the bladder and prostate cohorts")
_harm("vinblastine", "marrow", 17, 28, EventKind.NO_COUNT, "arnold2011", None,
      "dose reductions for low white cells: a dose change, not a graded event, so NOT chargeable")
_harm("vinblastine", "marrow", 1, 28, EventKind.GRADE3PLUS_DOG, "arnold2011", None,
      "one clinically relevant adverse event in the series")
_harm("gemcitabine", "gut", 5, 38, EventKind.GRADE3PLUS_DOG, "marconato2011", None)
_harm("gemcitabine", "marrow", 2, 38, EventKind.GRADE3PLUS_DOG, "marconato2011", None)
_harm("cisplatin", "kidney", 5, 14, EventKind.GRADE3PLUS_DOG, "greene2007", None,
      "moderate to severe kidney toxicosis with a COX inhibitor: the reason this pair is unusable")
_harm("cisplatin", "nerve", 1, 18, EventKind.DEATH, "chun1996", None,
      "one death with seizures: the mortality ledger, not an organ load")
_harm("chlorambucil", "marrow", 1, 31, EventKind.NO_COUNT, "schrempp2013", None,
      "one dog stopped for toxicosis, grade not stated")
_harm("intravesical_mitomycin", "marrow", 2, 13, EventKind.GRADE3PLUS_DOG, "abbo2010", None,
      "severe marrow suppression from systemic absorption of an instilled drug")
_harm("intravesical_mitomycin", "bladder and urethra", 1, 13, EventKind.NO_COUNT, "abbo2010", None,
      "local toxicosis is what set the maximum tolerated dose; no graded count given")
# THE ARREST AGENT'S HARM, sought once the arrest reading gave it something to contribute. It had
# no entry either, and its kill is zero, so the test on kill-bearing agents could not see it: the
# right scope is every agent CONTRIBUTING TO A VERDICT, not every agent with a kill.
_harm("toceranib", "gut", 0, 23, EventKind.GRADE3PLUS_DOG, "hicks2024", None,
      "a single-agent series in which the only toceranib-related events were grade 1 and 2 "
      "diarrhoea or reduced appetite: a sourced ZERO at a denominator of 23, carried as a prior "
      "with its mass where 23 dogs allow and never as a flat zero. The phase I combination with "
      "carboplatin names low white cells as the dose-limiting toxicity (Wouda 2018), which bounds "
      "THE PAIR and is a ceiling for this agent alone, not its own rate")

# THE HARM THAT WAS NEVER SOUGHT. This agent carried a kill of 0.0035/day -- a third of the best
# systemic rate in the catalogue -- and NO harm entry at all, so the gates charged it nothing and it
# competed in the programme search for free. The figure was never missing: it is in the SAME PAPER
# as the kill, whose whole design is a dose escalation, and whose stated result is that the maximum
# tolerated dose is 0.25 mg/kg weekly WITH NEUTROPENIA ABOVE IT. The dose that earned the five
# partial remissions is that maximum tolerated dose, so the agent is charged at it, on the organ the
# trial named. The sibling conjugate on the same address already carried exactly this entry, which
# is how the hole was visible at all: same address, same dog-specific marrow cost, one of the two
# charged nothing. Canine neutrophils carry the folate receptor, so the marrow is where this address
# bites in the dog and not in the mouse.
_harm("folate_vinblastine", "marrow", 1, 6, EventKind.GRADE3PLUS_DOG, "dhawan2013", None,
      "low white cells is the dose-limiting toxicity named by the trial that also reports this "
      "agent's remissions; charged at the 1-of-6 the 3+3 escalation implies at its own maximum "
      "tolerated dose, because the responses were seen AT that dose")
_harm("folate_tubulysin", "marrow", 0, 28, EventKind.GRADE3PLUS_DOG, "szigetvari2018", None,
      "at the maximum tolerated dose; serious low white cells and gut events appeared ABOVE it")
_harm("azacitidine", "marrow", 6, 9, EventKind.GRADE3PLUS_DOG, "hahn2012", None,
      "serious low white cells ABOVE the maximum tolerated dose (4 of 6 and 2 of 3); none at it")
_harm("doxorubicin", "marrow", 1, 34, EventKind.DEATH, "robat2013", None,
      "one treatment-related death")
_harm("radiation", "bladder and urethra", 6, 14, EventKind.GRADE3PLUS_DOG, "ahrens2024", None,
      "late events at 12 fractions of 3.8 Gy: four dogs permanently incontinent and two put down "
      "for a blocked urethra with no tumour regrowth")
_harm("radiation", "bladder and urethra", 16, 51, EventKind.GRADE3PLUS_DOG, "clercrenaud2021", None,
      "permanent incontinence at 57 Gy in 20 fractions, at a median of 70 days")
_harm("radiation", "bladder and urethra", 3, 18, EventKind.GRADE3PLUS_DOG, "walz2020", None,
      "late events after prostate-directed radiation")
_harm("radiation", "bladder and urethra", 0, 18, EventKind.GRADE3PLUS_DOG, "gutti2026", None)
_harm("radiation", "bladder and urethra", 0, 13, EventKind.GRADE3PLUS_DOG, "choy2016", None)
_harm("radiation", "bladder and urethra", 0, 12, EventKind.GRADE3PLUS_DOG, "malfassi2021", None)
_harm("tace", "kidney", 0, 29, EventKind.GRADE3PLUS_DOG, "jeon2026", None,
      "no major complication in 29 dogs, repeated in 28 of them")
_harm("electrochemotherapy", "bladder and urethra", 2, 21, EventKind.GRADE3PLUS_DOG, "rangel2023",
      None, "ureteral strictures")
_harm("electrochemotherapy", "kidney", 1, 24, EventKind.DEATH, "dosanjos2020", None,
      "pooled deaths across the series: one dog with urine in the abdomen, dead at five days")
_harm("anti_pdl1", "liver", 2, 12, EventKind.GRADE3PLUS_DOG, "maeda2021", None,
      "raised liver enzymes and low platelets in a canine trial of this antibody in other tumours")
_harm("mek_inhibitor", "kidney", 0, 18, EventKind.NO_COUNT, "takada2024", None,
      "the dog phase I reports high blood pressure, protein in urine, lethargy and raised ALP as "
      "the dose-limiting events without a per-organ graded count")
_harm("her2_conjugate", "marrow", 58, 107, EventKind.GRADE3PLUS_HUMAN, "sheng2024", None,
      "serious events of any kind in people given a HER2 antibody-drug conjugate: a transfer, and "
      "the direction is that a dog's tolerance of this payload is unmeasured")
_harm("nectin4_conjugate", "skin", 29, 45, EventKind.GRADE3PLUS_HUMAN, "hoimes2023", None,
      "serious events in people given a nectin-4 conjugate with an immune drug, including one "
      "treatment death of 45")

# ======================================================================================== agents
_agent("cox", "COX inhibitor (piroxicam, deracoxib, firocoxib)", T.EXISTS_TODAY, (A.COX,),
       (C.BLOOD_SMALL,), ("deracoxib_screened", "piroxicam_tokyo", "piroxicam_purdue"),
       ("kidney", "gut"),
       note="The backbone of every published programme and of the comparator. It works partly "
            "through the immune response, not only on the tumour.",
       evidence=("cox.progression_as_best_response", "case.survival_days"))
_agent("lapatinib", "HER2/EGFR kinase inhibitor", T.EXISTS_TODAY, (A.HER2_KINASE,),
       (C.BLOOD_SMALL,), ("lapatinib",), ("liver", "circulation", "kidney", "skin"),
       note="The largest controlled gain in this disease. HER2 overexpression predicts the "
            "response; the driver mutation does not.",
       evidence=("her2.positive.trial", "resistance.lapatinib_pfs_days"))
# THE ARREST AGENT. It was in the catalogue as an ARM ONLY -- its response fitted and then
# discarded, because read as a kill it comes out NEGATIVE against a comparator that shrinks. Read as
# arrest it removes 88% of the growth rate. Declared here so the gates can charge it.
_agent("toceranib", "multi-receptor inhibitor, read as arrest not kill", T.EXISTS_TODAY,
       (A.VESSEL,), (C.BLOOD_SMALL,), ("toceranib",), ("gut",),
       note="Stable disease in 30 of 37 dogs with a median survival of 149 days is control without "
            "shrinkage: the volume barely moves and the dog lives, which is what an arrest looks "
            "like in a volume-response trial. Its contribution is a FRACTION OF GROWTH REMOVED, "
            "never summed with a kill, and it is excluded from the clearance test by mechanism -- "
            "multiplying a rate cannot drive it below zero.")
_agent("sorafenib", "vessel-directed inhibitor (VEGFR and PDGFR)", T.EXISTS_TODAY, (A.VESSEL,),
       (C.BLOOD_SMALL,), ("sorafenib",), ("circulation", "kidney", "liver", "nerve", "gut"),
       note="Benefit tracks the rise in blood pressure, which is the drug acting on vessels, and "
            "the tumour's own chemokine level. It does not track the driver mutation.",
       evidence=("vascular.hypertension_hazard_ratio", "immune.cx3cl1_hazard_ratio"))
_agent("anti_ccr4", "anti-CCR4 antibody (depletes regulatory T cells)", T.EXISTS_TODAY, (A.TREG,),
       (C.BLOOD_ANTIBODY,), ("anti_ccr4_bladder", "anti_ccr4_prostate"), ("immune",),
       note="Aimed at the one immune route the driver mutation itself creates. No serious event in "
            "55 dogs, which makes it the cheapest agent in the catalogue to add.",
       evidence=("immune.driver_recruits_tregs", "resistance.anti_ccr4_pfs_days"))
_agent("vemurafenib", "type I RAF inhibitor", T.EXISTS_TODAY, (A.RAF,), (C.BLOOD_SMALL,),
       ("vemurafenib",), ("skin",),
       note="EXCLUDED from every programme, for stated reasons; see EXCLUDED.",
       evidence=("driver.raf_inhibitor_new_skin_tumours",))
_agent("mek_inhibitor", "MEK inhibitor (trametinib)", T.EXISTS_TODAY, (A.MEK,), (C.BLOOD_SMALL,),
       (), ("kidney", "circulation", "liver"),
       note="Exists in dogs: a phase I found the tolerated dose. Its kill in this disease is a "
            "TRANSFER and is swept, never catalogued, because the only potency is in cell lines "
            "and the drug arrests rather than kills.",
       evidence=("resistance.mek_arrest", "resistance.mek_any_driver_status",
                 "resistance.mek_rebound_hours"))
_agent("vinblastine", "vinblastine", T.EXISTS_TODAY, (A.TUBULIN,), (C.BLOOD_SMALL,),
       ("vinblastine",), ("marrow",),
       note="Given in sequence after a COX inhibitor rather than together: the sequential order "
            "gave 531 days against 299 concurrent.")
_agent("chlorambucil", "metronomic chlorambucil", T.EXISTS_TODAY, (A.DNA_CROSSLINK,),
       (C.BLOOD_SMALL,), ("chlorambucil",), ("marrow",),
       note="Almost no shrinkage and almost no harm: an agent for holding, not for clearing.")
_agent("gemcitabine", "gemcitabine", T.EXISTS_TODAY, (A.ANTIMETABOLITE,), (C.BLOOD_SMALL,),
       ("gemcitabine",), ("gut", "marrow"))
_agent("mitoxantrone", "mitoxantrone", T.EXISTS_TODAY, (A.TOPO2,), (C.BLOOD_SMALL,),
       ("mitoxantrone",), ("marrow",),
       note="No better than the COX inhibitor alone in the randomised arm.")
_agent("carboplatin", "carboplatin", T.EXISTS_TODAY, (A.DNA_CROSSLINK,), (C.BLOOD_SMALL,),
       ("carboplatin",), ("marrow", "kidney"))
_agent("radiation", "radiation to the pelvis", T.EXISTS_TODAY, (A.RADIATION,), (C.PELVIC_BEAM,),
       ("radiation_27gy",), ("bladder and urethra",),
       note="The only agent whose harm is a dose-response across six canine series, and the only "
            "one that can itself cause the death mode it is given to prevent.",
       evidence=("radiation.sensitivity_spread", "radiation.obstruction_without_regrowth"))
_agent("tace", "carboplatin into the tumour's arteries", T.EXISTS_TODAY, (A.ISCHAEMIA, A.DNA_CROSSLINK),
       (C.ARTERIAL,), ("tace",), ("kidney",),
       note="Volume fell in 29 of 29 dogs and the procedure was repeated in 28, with no major "
            "complication. A procedure charge, not a free dose increase.",
       evidence=("reach.arterial_bladder_volume_fell",))
_agent("electrochemotherapy", "electrical poration with chemotherapy", T.EXISTS_TODAY,
       (A.PORATION, A.DNA_CROSSLINK), (C.INSTILLED,), ("electrochemotherapy",),
       ("bladder and urethra",),
       note="The highest complete-remission share of any arm, and it needs an anaesthetic and open "
            "access to the tumour each time.")
_agent("intravesical_mitomycin", "mitomycin instilled into the bladder", T.EXISTS_TODAY,
       (A.DNA_CROSSLINK,), (C.INSTILLED,), ("intravesical_mitomycin",),
       ("bladder and urethra", "marrow"),
       note="Reaches the lining, which is where the next tumour comes from, and halves every half "
            "millimetre into the wall.",
       evidence=("depth.halving_distance_um", "depth.at_2000um_ug_per_g"))
_agent("folate_vinblastine", "folate-targeted vinblastine", T.EXISTS_TODAY,
       (A.FOLATE_ADDRESS, A.TUBULIN), (C.BLOOD_SMALL,), ("folate_vinblastine",), ("marrow",),
       note="The address is confirmed on deposits as well as the primary.",
       evidence=("reach.folate_conjugate_in_deposits",))
_agent("folate_tubulysin", "folate-targeted tubulysin", T.EXISTS_TODAY,
       (A.FOLATE_ADDRESS, A.TUBULIN), (C.BLOOD_SMALL,), ("folate_tubulysin",), ("marrow", "gut"))
_agent("azacitidine", "demethylating agent", T.EXISTS_TODAY, (A.ANTIMETABOLITE,), (C.BLOOD_SMALL,),
       ("azacitidine",), ("marrow",))
_agent("doxorubicin", "doxorubicin", T.EXISTS_TODAY, (A.TOPO2,), (C.BLOOD_SMALL,), ("doxorubicin",),
       ("marrow", "circulation"))
_agent("radiation_definitive", "radiation, twenty fractions to 57 Gy", T.EXISTS_TODAY,
       (A.RADIATION,), (C.FOCAL_BEAM,), (),
       ("bladder and urethra",),
       evidence=("radiation.sensitivity_spread",),
       note="The definitive-intent canine course in this disease, costed as "
            "bladder_kinetics.RADIATION_PROTOCOLS['definitive']: twenty anaesthetic episodes, BED3 "
            "111.2 on the late-harm curve, and the log kill of 57 Gy in twenty fractions. It "
            "carries NO catalogued response, on purpose: no response count is published for this "
            "course in this disease, and a clearance test needs a log kill, which a response rate "
            "cannot give. Its late harm is the 16 serious late events in 51 dogs of the series that "
            "ran it, charged through the dose-response curve rather than as a flat count.")

_agent("excision", "partial removal of the bladder", T.EXISTS_TODAY, (A.EXCISION,), (C.EXCISION,),
       (), ("bladder and urethra", "kidney"),
       note="Rarely possible in this case: the tumour is at the trigone in 22 of 32 screened dogs. "
            "It also plants tumour in the abdominal wall.",
       evidence=("margin.recurrence_after_partial", "site.wall_seeding_after_cystotomy"))
_agent("egf_toxin", "EGF-anthrax toxin instilled into the bladder", T.EXISTS_TODAY, (A.TOXIN,),
       (C.INSTILLED,), ("egf_toxin",), ("bladder and urethra",),
       note="Kills in about three minutes of contact and works on HER2-negative cells, which is "
            "what makes it worth keeping against the low-HER2 route.")

_agent("her2_conjugate", "HER2 antibody with a tubulin payload", T.NEAR_FUTURE,
       (A.HER2_SURFACE, A.TUBULIN), (C.BLOOD_ANTIBODY,), (), ("marrow", "lung", "skin"),
       note="Not in dogs with this disease. In people the response share is about half, and the "
            "dog step is already demonstrated: the conjugate beats the bare antibody on canine "
            "cells and shrank a canine xenograft.",
       path="a canine-compatible binder against the same receptor, with the licensed payload; the "
            "canine cell and xenograft work is published",
       evidence=("her2.positive.trial",))
_agent("nectin4_conjugate", "nectin-4 antibody with a tubulin payload", T.NEAR_FUTURE,
       (A.NECTIN4_ADDRESS, A.TUBULIN), (C.BLOOD_ANTIBODY,), (), ("skin", "nerve", "marrow"),
       note="The address is on a canine line of this tumour. In people it is the most active agent "
            "in this disease.",
       path="a canine binder against nectin-4; the target is confirmed on a canine tumour line")
_agent("anti_pdl1", "anti-PD-L1 antibody", T.NEAR_FUTURE, (A.CHECKPOINT,), (C.BLOOD_ANTIBODY,), (),
       ("liver", "immune"),
       note="A canine antibody exists and has been given to dogs with other tumours. Against this "
            "tumour the expected gain is small on its own: PD-L1 is absent in most of them.",
       path="the existing canine anti-PD-L1 antibody, already given to dogs in trials of other "
            "tumours",
       evidence=("immune.pdl1_positive",))

# --- the two agents the kill-mechanism audit required ----------------------------------------
# Added after auditing the escape list against the ways a tumour can be KILLED. Both kill a cell
# that is not dividing and shows no antigen, which is what the open route turns on. Neither has a
# catalogued kill rate: the natural killer product is calibrated on its own canine OUTCOME, and the
# eating agent's kill is swept, because a xenograft cure share is not a rate in a dog.
_agent("nk_transfer", "transfer of the dog's own expanded natural killer cells, after radiation",
       T.EXISTS_TODAY, (A.NK_CELL,), (C.BLOOD_ANTIBODY,), (), ("immune",),
       note="In live dogs already, by two independent groups, with no serious adverse event. The "
            "mechanism needs neither an antigen nor a dividing target, which is why it is the only "
            "thing in the catalogue that bears on the sleeping-cell route. Its kill here is "
            "calibrated on the canine outcome (5 of 10 free of spread at six months) in ANOTHER "
            "tumour and WITH radiation, so it is graded TRANSFERRED and is swept, never catalogued.",
       evidence=("nk.first_in_dog_safety", "nk.metastasis_free_at_6_months",
                 "nk.killing_after_radiation", "nk.activating_receptor_low"))
_agent("arginine_deiminase", "pegylated arginine deiminase (starves the cell of arginine)",
       T.NEAR_FUTURE, (A.METABOLIC,), (C.BLOOD_ANTIBODY,), (), ("marrow", "immune"),
       path="in human trials at a recommended weekly dose, with target engagement confirmed for 18 "
            "weeks; arginine depletion has been tested on canine tumour lines and against healthy "
            "canine marrow progenitors, so the step to the dog is a dose-finding study rather than "
            "a construct to be built",
       note="THE ONLY AXIS HERE, BESIDES RADIATION, WHOSE DEPTH IS NOT TRANSFERRED FROM THE "
            "PRIMARY: the drug acts on the blood, so a deposit in a lung sits in blood that no "
            "longer carries arginine and the agent never has to arrive at the site. It also needs "
            "no antigen and no dividing target. Its kill is SWEPT, never catalogued: both human "
            "trials gave it WITH cisplatin and pemetrexed and neither has an arginine-free control "
            "arm, so their response counts are a calibration target and not this agent's kill. The "
            "two arms DIVERGE and the divergence is named rather than averaged -- 7 partial "
            "responses of 9 in thoracic disease against 7 merely stable of 10 in uveal melanoma, "
            "whose 91-day progression-free median is the conservative anchor. It covers the 40% of "
            "tumours whose arginine-making enzyme is silenced, so it closes a STRATUM.",
       evidence=("metabolic.ass1_negative_share", "metabolic.synthetic_lethal_in_bladder",
                 "metabolic.deprivation_sensitises_ass1_deficient", "metabolic.adi_outcome_uveal",
                 "metabolic.ass1_reexpression_escape"))
_agent("arginase", "pegylated arginase (starves the cell of arginine by a different reaction)",
       T.NEAR_FUTURE, (A.METABOLIC,), (C.BLOOD_ANTIBODY,), (), ("marrow", "immune"),
       path="tested on canine tumour lines and on healthy canine marrow progenitors in the same "
            "study, and in human trials of its own; the step to the dog is a dose-finding study",
       note="CARRIED SEPARATELY FROM THE DEIMINASE, AND THE REASON IS CHEMISTRY, NOT HEDGING. The "
            "deiminase makes citrulline, which a cell with the one missing enzyme turns back into "
            "arginine; arginase makes ornithine, whose rescue needs the whole urea cycle. So the "
            "coverage is a FLOOR for arginase and a CEILING for the deiminase, which is exactly "
            "what the canine lines showed: the lines that recovered from plain arginine withdrawal "
            "still died once arginase was added. No potency figure is moved between the two. Its "
            "kill is SWEPT, never catalogued.",
       evidence=("metabolic.canine_lines_unrecoverable", "metabolic.canine_marrow_survives",
                 "metabolic.why_arginase_covers_more"))
_agent("sirpa_fc", "blockade of the tumour's 'do not eat me' signal (SIRP-alpha fusion)",
       T.NEAR_FUTURE, (A.PHAGOCYTOSIS,), (C.BLOOD_ANTIBODY,), (), ("circulation", "immune"),
       note="The canine axis is conserved and the canine antagonist exists; it worked alone and "
            "synergised with a canine antibody in a mouse carrying canine tumour. Its kill is SWEPT "
            "and not catalogued: a cure share in mice is not a rate in a dog.",
       path="the published high-affinity canine SIRP-alpha variants as an Fc fusion, which already "
            "antagonise canine CD47 and make canine cancer cells edible",
       evidence=("phagocytosis.cd47_axis_conserved", "phagocytosis.cd47_with_antibody"))
_harm("arginine_deiminase", "marrow", 0, 9, EventKind.GRADE3PLUS_HUMAN, "beddowes2017",
      what="no dose-limiting toxicity on the recommended weekly dose with cisplatin and pemetrexed; "
           "all nine events attributed to the agent were grade 1 or 2")
_harm("arginine_deiminase", "immune", 1, 10, EventKind.GRADE3PLUS_HUMAN, "chanpy2022",
      what="one febrile neutropenia of grade 3 or worse on the same triplet. Charged to the immune "
           "axis as well as the marrow because the event is both, and splitting it would flatter")
_harm("arginase", "marrow", 0, 1, EventKind.GRADE3PLUS_DOG, "wells2013",
      what="healthy adult marrow progenitor cells from a dog recovered fully after nine days in "
           "arginase: a window measured in the DOG and in this budget's limiting organ, from one "
           "donor, so it is an existence proof of the window rather than a rate")
_harm("nk_transfer", "immune", 0, 10, EventKind.GRADE3PLUS_DOG, "canter2017",
      what="no serious adverse event across the first-in-dog trials; a zero-event count, so it is "
           "charged by the rule of three rather than as zero")

EXCLUDED: dict[str, tuple[str, str, tuple[str, ...]]] = {
    "type I RAF inhibitor": (
        "DEFEATED BY A NAMED ESCAPE, and it creates one",
        "it does nothing where the driver is absent (139 of 378 tumours) and switches the pathway "
        "ON in normal cells, which is why 18% of treated dogs grew new skin tumours; driver-"
        "positive canine lines of this tumour are insensitive to it above 5 micromolar, and a "
        "quarter of driver-negative tumours carry a lesion DOWNSTREAM of where it acts",
        ("driver.raf_inhibitor_new_skin_tumours", "driver.alternative_lesion_in_negative",
         "driver.raf_inhibitor_response")),
    "cisplatin with a COX inhibitor": (
        "HARM CANNOT BE AFFORDED",
        "the most active pair ever reported in this disease (2 complete and 4 partial remissions "
        "of 8) and unusable: moderate to severe kidney toxicosis in 5 of 14 dogs, against a kidney "
        "that this disease also destroys by obstruction",
        ("kidney.cisplatin_toxicosis",)),
    "oncolytic virus against nectin-4": (
        "THEORETICAL IN THIS DISEASE",
        "the canine line of this tumour carries the target and the virus kills it in a dish and in "
        "a mouse, but there is no clinical evidence of the mechanism in any species for this "
        "tumour, so it is tier THEORETICAL and never counts",
        ()),
    "vaccine against HER2": (
        "KILL IS CONTRADICTED",
        "the bacterial HER2 vaccine was given to 118 dogs with another tumour in a randomised "
        "trial and produced no significant gain, so the modality's one large canine test is "
        "negative; a peptide vaccine against the same receptors reached phase I in dogs without a "
        "kill rate. Carried as searched and negative, not as unassessed",
        ()),
    "bone-protecting drug as a kill": (
        "KILL IS CONTRADICTED",
        "in the canine prostate-tumour bone model it cut bone destruction and did not change the "
        "number or size of deposits; kept as a relief measure in the survival calculation",
        ("bone.antiresorptive_is_not_a_kill",)),
    "metabolic dependency": (
        "NOT YET ASSESSED",
        "no dependency has been measured in this tumour in the dog. It is recorded as a gap in the "
        "candidate universe rather than excluded, because the ONE axis a tumour cannot make itself "
        "independent of is the one it cannot live without",
        ()),
}


def validate() -> dict:
    for h in HARMS:
        if h.kind in CHARGEABLE and h.events > h.dogs:
            raise ValueError(f"{h.agent}: {h.events} events in {h.dogs} dogs")
        if h.agent not in AGENTS and h.agent not in HARM_ONLY_AGENTS:
            raise KeyError(
                f"a harm is declared for {h.agent!r}, which is neither an agent of the catalogue "
                f"nor declared in HARM_ONLY_AGENTS. A harm filed under a name no agent carries is "
                f"never charged, and the agent silently falls back to the class assumption: the "
                f"exact shape of a constraint that matches nothing and passes.")
    resting_on_the_class = sorted(
        k for k, ag in AGENTS.items()
        if ag.organs and not any(h.agent == k and h.chargeable for h in HARMS))
    for key, (verdict, reason, keys) in EXCLUDED.items():
        if verdict not in ("DEFEATED BY A NAMED ESCAPE, and it creates one",
                           "HARM CANNOT BE AFFORDED", "KILL IS CONTRADICTED",
                           "THEORETICAL IN THIS DISEASE", "NOT YET ASSESSED"):
            raise ValueError(f"{key} is excluded for a reason outside the three allowed, plus "
                             f"theoretical and not-yet-assessed: {verdict!r}")
        if "canine data" in reason and "no clinical evidence" not in reason:
            raise ValueError(f"{key} is excluded for absent canine data, which rule 13 forbids")
        for k in keys:
            E.fact(k)
    axes_covered = {a for ag in AGENTS.values() for a in ag.axes}
    return {"agents": len(AGENTS), "arms": len(ARMS), "dogs_in_arms": sum(a.n for a in ARMS.values()),
            "harms": len(HARMS),
            "chargeable_harms": sum(h.chargeable for h in HARMS),
            "unchargeable_harms": sum(not h.chargeable for h in HARMS),
            "deaths_recorded": sum(h.kind is EventKind.DEATH for h in HARMS),
            "tiers": {t.name: sum(ag.tier is t for ag in AGENTS.values()) for t in Tier},
            "agents_whose_harm_rests_on_the_class_assumption": resting_on_the_class,
            "axes_covered": len(axes_covered), "axes_total": len(Axis),
            "axes_with_no_agent": sorted(a.name for a in Axis if a not in axes_covered),
            "excluded": len(EXCLUDED)}


def agent(key: str) -> Agent:
    try:
        return AGENTS[key]
    except KeyError:
        raise KeyError(f"{key!r} is not an agent of the bladder catalogue; the agents are "
                       f"{sorted(AGENTS)}") from None


def organ_load_counts(agent_key: str) -> dict[str, tuple[int, int, float | None]]:
    """Chargeable serious-event counts per organ for one agent: (events, dogs, dog-days).

    Entries under one organ are separate cohorts, so counts and denominators both add. Radiation is
    the exception and must NOT be read from here: its six canine series differ in dose by more than
    twofold, so pooling them averages a dose-response. `bladder_toxicity` fits it instead, and this
    function refuses to pool it.
    """
    if agent_key == "radiation":
        raise ValueError("radiation harm is a dose-response across six canine series, not a pooled "
                         "rate; use bladder_toxicity.radiation_late_harm()")
    out: dict[str, tuple[int, int, float | None]] = {}
    for h in HARMS:
        if h.agent == agent_key and h.chargeable:
            e, n, d = out.get(h.organ, (0, 0, None))
            days = h.dog_days if d is None else (d + (h.dog_days or 0.0))
            out[h.organ] = (e + h.events, n + h.dogs, days)
    return out


def any_grade_ceiling(agent_key: str, organ: str) -> tuple[int, int, float | None] | None:
    """An ungraded or any-grade count in the same cohort, as a CEILING on the serious-event count.

    Every serious event is also an any-grade event, so this bounds the rate above. It is a worse
    kind of number than a graded count and a better one than a class assumption drawn from a
    different kind of drug, so it sits between them in the fallback order.
    """
    best = None
    for h in HARMS:
        if h.agent == agent_key and h.organ == organ and h.kind in (EventKind.ANYGRADE_DOG,
                                                                     EventKind.NO_COUNT):
            if best is None or h.events / h.dogs < best[0] / best[1]:
                best = (h.events, h.dogs, h.dog_days)
    return best


def tier_mix(programme: tuple[str, ...]) -> dict:
    mix = {t.name: 0 for t in Tier}
    for k in programme:
        mix[agent(k).tier.name] += 1
    if mix[Tier.THEORETICAL.name]:
        raise ValueError("a theoretical agent cannot be part of a programme")
    return mix
