"""The ways a dog with this tumour dies, kept apart from the ways a tumour cell survives.

THE DECISION, written down so it is not re-argued: a blocked outflow is NOT A KILL TEST. It is a
death mode of the dog. `OBSTRUCTION_IS` gives the four tests that decide it and the ledger figures
behind each.

Why it matters which list it is on. Left in the escape ledger, obstruction reads as one more place
a drug has failed to reach, and the fix that suggests is a stronger drug. Three measured facts say
that is the wrong fix: the block can be relieved without killing a single tumour cell (a stent), it
can kill a dog whose tumour has not regrown (after radiation), and the organ it destroys, the
kidney, is the same organ the treatments spend. None of the three can be expressed as a cell
surviving a treatment. All three are terms in a survival calculation.

So each mode here is scored inside net survival (`bladder_net_survival`), where it has to bite:

    alive(t) = (1 - treatment deaths paid by t) x product over modes of (1 - died of that mode by t)

and each mode says what makes it fall (control of the tumour at the place it arises), what makes it
RISE (treatments that scar, divert or injure), which measures relieve it and what each relief
costs, and which organ budget it shares, so that a kidney appearing in a death mode, a kill term
and a harm budget is drawn once per sampled dog and not scored three times side by side.

The cause-of-death shares are counted in dogs diagnosed on clinical signs. For the screened case
they are a transfer, with its direction stated in `standard_care_causes()`.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from . import bladder_evidence as E
from . import bladder_escapes as X
from .bladder_sites import ROWS, Site


class Cause(str, Enum):
    PLACE = "where the tumour sits"
    BURDEN = "how much tumour there is, and where it has spread"
    TREATMENT = "the treatment, with no tumour needed"


NOT_A_KILL_TEST = "NOT A KILL TEST"


def _n(key: str) -> str:
    k, of = E.value(key)
    return f"{k} of {of} ({100 * k / of:.0f}%)"


# -------------------------------------------------------------------------------------------------
# The classification of obstruction.
# -------------------------------------------------------------------------------------------------
def _obstruction_tests() -> tuple[tuple[str, str, tuple[str, ...]], ...]:
    stent = E.value("obstruction.stent_relief")
    rt = E.value("radiation.obstruction_without_regrowth")
    obs, local = E.value("death.obstruction")
    tumour, deaths = E.value("death.tumour")
    spread = E.value("death.metastasis")[0]
    return (
        ("Is it a population of cells that survives a treatment aimed at it?",
         "No. The same cells block or do not block depending on which few millimetres of the "
         "outflow they occupy. A route is defined by a property of the surviving cell; this is "
         "defined by the width of a tube.",
         ("case.trigone", "site.urethra_extension")),
        ("Does killing more tumour reliably remove it?",
         f"No. {rt[0]} of {rt[1]} dogs given radiation with chemotherapy were put down for a "
         f"blocked urethra with no regrowth of the tumour: scarring from the treatment did it. A "
         f"kill test can only improve when kill rises; this does not.",
         ("radiation.obstruction_without_regrowth",)),
        ("Can it be removed without killing one tumour cell?",
         f"Yes. A stent reopened the urethra in {stent[0]} of {stent[1]} dogs. No kill test can "
         f"score that, so in a route ledger the stent has nowhere to go.",
         ("obstruction.stent_relief",)),
        ("Does it kill at a tumour burden that would otherwise be survivable?",
         f"Yes. It is the largest single cause of death: {obs} of {deaths} deaths, against {spread} "
         f"from distant spread, and {obs} of the {local} deaths from local growth.",
         ("death.obstruction", "death.metastasis", "death.tumour")),
    )


OBSTRUCTION_IS = {
    "decision": f"{NOT_A_KILL_TEST}. A death mode of the dog.",
    "tests": _obstruction_tests(),
    "where_it_is_scored": "in net survival, as two hazards: one from the tumour, which falls as "
                          "local control rises, and one from treatment, which RISES with radiation "
                          "dose and with surgery on the outflow. A programme that controls the "
                          "tumour by scarring the urethra is charged for the scar.",
    "what_the_route_ledger_keeps": "the cells themselves. Tumour at the trigone, in the urethra "
                                   "and along the prostate ducts is still a place to be cleared "
                                   "(site rows, and routes D1, D2 and D5); what is taken out of "
                                   "the ledger is only the block, which is not a cell.",
    "why_the_kidney_is_drawn_once": "a blocked ureter destroys kidney; so do the COX inhibitor, "
                                    "platinum drugs, the vessel-directed drug, infection behind a "
                                    "block and diversion of the ureters. They spend one reserve. "
                                    "Each sampled dog therefore gets one kidney, charged by all of "
                                    "them together.",
}


# -------------------------------------------------------------------------------------------------
# Measures that relieve a death mode without being a kill.
# -------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Mitigation:
    key: str
    name: str
    relieves: tuple[str, ...]
    evidence: tuple[str, ...]
    relief: str
    cost: str
    raises: tuple[str, ...] = ()       # death modes this measure itself feeds
    note: str = ""


MITIGATIONS: dict[str, Mitigation] = {}


def _m(key, name, relieves, evidence, relief, cost, raises=(), note=""):
    if key in MITIGATIONS:
        raise ValueError(f"mitigation {key} is declared twice")
    for k in evidence:
        E.fact(k)
    MITIGATIONS[key] = Mitigation(key, name, tuple(relieves), tuple(evidence), relief, cost,
                                  tuple(raises), note)


_m("urethral_stent", "Urethral stent", ("urethral_obstruction",),
   ("obstruction.stent_relief", "obstruction.stent_severe_incontinence",
    "obstruction.stent_survival_days", "obstruction.stent_early_death"),
   f"outflow restored in {_n('obstruction.stent_relief')}",
   f"severe incontinence in {_n('obstruction.stent_severe_incontinence')}; "
   f"{_n('obstruction.stent_early_death')} put down within two days in a second series",
   raises=("ascending_infection",),
   note=f"Median survival after a stent is {E.value('obstruction.stent_survival_days')} days when "
        f"nothing else changes: it relieves the block and does nothing to the tumour.")
_m("ureteral_stent", "Ureteral stent", ("ureteral_obstruction",),
   ("obstruction.ureteral_stent_survival_days", "site.needle_tract_seeding_case"),
   "placed in all 12 dogs of the one series, all discharged",
   "tumour planted along the needle track through the kidney in one reported dog",
   raises=("ascending_infection",),
   note=f"Median survival after placement {E.value('obstruction.ureteral_stent_survival_days')} "
        f"days; the authors advise placing it before the kidney is lost.")
_m("laser", "Laser removal of obstructing tissue", ("urethral_obstruction",),
   ("obstruction.laser_improved", "obstruction.laser_survival_days"),
   f"clinical improvement in {_n('obstruction.laser_improved')}",
   "tumour spread within the tract and to the urethrostomy site in the diode-laser series",
   note="Repeatable. It removes tissue from the lumen only, so it is a relief and not a clearance.")
_m("radiation_for_relief", "Radiation given to reopen the outflow", ("urethral_obstruction",
                                                                      "ureteral_obstruction"),
   ("obstruction.radiation_relief", "radiation.obstruction_without_regrowth"),
   f"relief in {_n('obstruction.radiation_relief')} of obstructed dogs",
   f"itself a cause of late blockage: {_n('radiation.obstruction_without_regrowth')} at the "
   f"highest-dose protocol",
   raises=("treatment_stricture",))
_m("antiresorptive", "Bone-protecting drug", ("skeletal_event",),
   ("bone.antiresorptive_is_not_a_kill",),
   "less bone destruction", "none charged yet; kidney is the organ at risk for this class",
   note="A relief of the event only. The one study shows it does not reduce the deposits, so it "
        "is never credited as a kill.")
_m("culture_and_treat", "Urine culture on a schedule, treated when positive",
   ("ascending_infection",), ("site.infection_during_treatment",),
   "infection found before it climbs", "none beyond the antibiotic itself",
   note=f"{_n('site.infection_during_treatment')} of dogs grow bacteria at least once during "
        f"treatment, so this is part of every programme and not an option.")


# -------------------------------------------------------------------------------------------------
# The death modes.
# -------------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class DeathMode:
    key: str
    name: str
    how: str
    cause: Cause
    falls_with: tuple[str, ...]        # what lowers the hazard
    raised_by: tuple[str, ...]         # treatments that raise it
    shares_organ: str | None           # the harm budget it is drawn together with
    evidence: tuple[str, ...]
    rate: str
    mitigations: tuple[str, ...] = ()
    note: str = ""

    @property
    def mark(self) -> str:
        return NOT_A_KILL_TEST

    @property
    def sites(self) -> tuple[Site, ...]:
        return tuple(s for s, row in ROWS.items() if self.key in row.kills_by)


MODES: dict[str, DeathMode] = {}


def _d(key, name, how, cause, falls_with, raised_by, organ, evidence, rate, mitigations=(),
       note=""):
    if key in MODES:
        raise ValueError(f"death mode {key} is declared twice")
    for k in evidence:
        E.fact(k)
    for m in mitigations:
        if m not in MITIGATIONS:
            raise KeyError(f"death mode {key} names an unknown mitigation {m!r}")
    MODES[key] = DeathMode(key, name, how, cause, tuple(falls_with), tuple(raised_by), organ,
                           tuple(evidence), rate, tuple(mitigations), note)


LOCAL, SYSTEMIC = "control of the tumour in the bladder, urethra and prostate", \
                  "control of tumour outside the pelvis"

_d("urethral_obstruction", "Blocked urethra",
   "The dog cannot pass urine. Without relief this ends in euthanasia within days.",
   Cause.PLACE, (LOCAL,), ("radiation to the urethra (scarring)", "surgery at the bladder neck"),
   "bladder and urethra",
   ("death.obstruction", "death.local_progression", "case.trigone", "site.urethra_extension",
    "site.prostate_in_males"),
   f"{E.value('death.obstruction')[0]} of {E.value('death.tumour')[1]} deaths under standard "
   f"care; {_n('case.trigone')} of screened tumours already sit at the trigone",
   ("urethral_stent", "laser", "radiation_for_relief"))
_d("ureteral_obstruction", "Blocked ureter, and loss of the kidney behind it",
   "Urine backs up into the kidney; with both sides blocked, or one side and a damaged partner, "
   "the dog dies of kidney failure.",
   Cause.PLACE, (LOCAL,), ("radiation to the trigone (scarring)", "diversion of the ureters"),
   "kidney",
   ("site.upper_tract_obstruction", "obstruction.upper_tract_survival_days"),
   f"{_n('site.upper_tract_obstruction')} of dogs coming to bladder removal; median survival "
   f"{E.value('obstruction.upper_tract_survival_days')[0]} days with it against "
   f"{E.value('obstruction.upper_tract_survival_days')[1]} without",
   ("ureteral_stent", "radiation_for_relief"),
   note="Counted inside the local-progression deaths in the cause-of-death series; split out here "
        "because it spends a different organ from the blocked urethra.")
_d("ascending_infection", "Infection climbing to the kidney and blood",
   "Bacteria behind a partial block, on a stent or in a diverted ureter reach the kidney.",
   Cause.PLACE, (LOCAL,), ("stents", "diversion of the ureters", "drugs that lower white cells"),
   "kidney",
   ("site.infection_during_treatment", "infection.kidney_after_diversion"),
   f"bacteria in the urine of {_n('site.infection_during_treatment')} of dogs during treatment; "
   f"kidney infection in {_n('infection.kidney_after_diversion')} after diversion",
   ("culture_and_treat",))
_d("local_other", "Local growth without a block",
   "Pain, bleeding and straining from the tumour in the pelvis, ending in euthanasia.",
   Cause.PLACE, (LOCAL,), (), "bladder and urethra",
   ("death.local_progression", "death.obstruction"),
   f"{E.value('death.local_progression')[0] - E.value('death.obstruction')[0]} of "
   f"{E.value('death.tumour')[1]} deaths under standard care")
_d("metastatic_death", "Distant spread",
   "Failure of the lungs, liver or another organ carrying deposits.",
   Cause.BURDEN, (SYSTEMIC,), (), None,
   ("death.metastasis", "necropsy.distant_any", "case.distant_at_death"),
   f"{E.value('death.metastasis')[0]} of {E.value('death.tumour')[1]} deaths under standard care")
_d("skeletal_event", "Bone pain, fracture or spinal cord compression",
   "A deposit, mostly in a vertebra, destroys the bone; the dog is put down for pain or paralysis.",
   Cause.BURDEN, (SYSTEMIC,), (), None,
   ("site.bone_confirmed", "site.bone_ct_plus_necropsy", "necropsy.bone"),
   f"bone deposits confirmed in {_n('site.bone_confirmed')} of dogs, "
   f"{_n('site.bone_ct_plus_necropsy')} when the whole body is scanned at death",
   ("antiresorptive",),
   note="The one hazard that can rise when the tumour is controlled elsewhere: the dog has to be "
        "alive to suffer it. The authors of the bone series say as much.")
_d("treatment_stricture", "Late blockage from scarring after radiation",
   "The treated urethra or ureter opening narrows months later, with no tumour present.",
   Cause.TREATMENT, (), ("radiation dose to the urethra and trigone",), "bladder and urethra",
   ("radiation.obstruction_without_regrowth", "radiation.permanent_incontinence"),
   f"{_n('radiation.obstruction_without_regrowth')} of dogs at the highest-dose protocol",
   ("urethral_stent", "laser"),
   note="Charged on a dose-response fitted across the canine radiation series, not at one "
        "protocol's rate.")
_d("kidney_failure_from_treatment", "Kidney failure caused by treatment",
   "Kidney lost to drugs, to infection after diversion or to the operation.",
   Cause.TREATMENT, (),
   ("COX inhibitor", "platinum drugs", "vessel-directed drug", "whole-bladder removal"), "kidney",
   ("kidney.cisplatin_toxicosis", "kidney.failure_after_diversion", "surgery.whole_bladder_death"),
   f"moderate to severe kidney toxicosis in {_n('kidney.cisplatin_toxicosis')} on cisplatin with "
   f"a COX inhibitor; chronic kidney disease in {_n('kidney.failure_after_diversion')} after "
   f"whole-bladder removal")
_d("treatment_death", "Death caused directly by a procedure or a drug",
   "Anaesthesia, an operation, or a drug reaction.",
   Cause.TREATMENT, (), ("every anaesthetic", "every operation", "every drug cycle"), None,
   ("anaesthesia.death_healthy", "surgery.whole_bladder_death", "obstruction.stent_early_death"),
   f"per episode, each with its own count: {_n('surgery.whole_bladder_death')} around "
   f"whole-bladder removal; anaesthesia "
   f"{100 * E.value('anaesthesia.death_healthy')[0]:.2f}% in a healthy dog and "
   f"{100 * E.value('anaesthesia.death_healthy')[1]:.2f}% in a sick one",
   note="Paid on the day of the episode and never recovered. A cut dose cannot undo it.")


NOT_DEATH_MODES = {
    "permanent incontinence": (
        "a serious harm, charged against the bladder-and-urethra budget at full weight, not a "
        "death. Measured after radiation ("
        + _n("radiation.permanent_incontinence") + "), after a urethral stent ("
        + _n("obstruction.stent_severe_incontinence") + ") and after removal of the prostate ("
        + _n("incontinence.after_prostate_removal") + ")."),
    "death from an unrelated cause": (
        f"{E.value('death.tumour')[1] - E.value('death.tumour')[0]} of {E.value('death.tumour')[1]} "
        "deaths under standard care. Common to every arm including standard care, so it cancels "
        "in the comparison and is not charged to the programme."),
}


def standard_care_causes() -> dict:
    """Shares of ALL deaths under standard care, from the one series that splits them.

    Counted in dogs diagnosed on clinical signs, so for the screened case this is a transfer.
    Direction: the screened cohort had less distant spread at death (26% against 58% at necropsy
    in the clinical series) and 22 of 32 tumours already at the trigone, so the LOCAL share is a
    floor for the case and the distant share a ceiling.
    """
    tumour, deaths = E.value("death.tumour")
    local = E.value("death.local_progression")[0]
    block = E.value("death.obstruction")[0]
    spread = E.value("death.metastasis")[0]
    if local + spread != tumour:
        raise ValueError("local and distant deaths do not add up to tumour deaths in the ledger")
    counts = {"blocked outflow": block, "local growth without a block": local - block,
              "distant spread": spread, "not the tumour": deaths - tumour}
    return {"deaths": deaths, "counts": counts,
            "shares": {k: v / deaths for k, v in counts.items()},
            "scope": "dogs diagnosed on clinical signs",
            "direction_for_the_case": "local share a floor, distant share a ceiling",
            "evidence": ("death.tumour", "death.local_progression", "death.obstruction",
                         "death.metastasis", "case.distant_at_death", "necropsy.distant_any")}


def validate() -> dict:
    used = set()
    for site, row in ROWS.items():
        for k in row.kills_by:
            if k not in MODES:
                raise KeyError(f"site {site.name} names a death mode {k!r} that is not defined")
            used.add(k)
    for m in MODES.values():
        if m.cause is not Cause.TREATMENT and not m.sites and m.key != "local_other":
            raise ValueError(f"death mode {m.key} is caused by tumour but arises at no site row")
        if m.cause is not Cause.TREATMENT and not m.falls_with:
            raise ValueError(f"death mode {m.key} names nothing that lowers it")
        if m.cause is Cause.TREATMENT and not m.raised_by:
            raise ValueError(f"treatment-caused death mode {m.key} names no treatment")
    for g in MITIGATIONS.values():
        for k in g.relieves + g.raises:
            if k not in MODES:
                raise KeyError(f"mitigation {g.key} names an unknown death mode {k!r}")
    for r in X.ROUTES.values():
        text = (r.name + " " + r.mechanism).lower()
        if "obstruct" in text or "blocked ure" in text:
            raise ValueError(f"route {r.key} describes a blockage; a blockage is a death mode")
    causes = standard_care_causes()
    return {"modes": len(MODES), "mitigations": len(MITIGATIONS),
            "tumour_caused": sum(m.cause is not Cause.TREATMENT for m in MODES.values()),
            "treatment_caused": sum(m.cause is Cause.TREATMENT for m in MODES.values()),
            "share_blocked_outflow": round(causes["shares"]["blocked outflow"], 3),
            "organs_drawn_together": sorted({m.shares_organ for m in MODES.values()
                                             if m.shares_organ})}


def mode(key: str) -> DeathMode:
    try:
        return MODES[key]
    except KeyError:
        raise KeyError(f"{key!r} is not a death mode of the bladder line; the modes are "
                       f"{sorted(MODES)}") from None
