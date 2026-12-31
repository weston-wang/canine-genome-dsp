"""What the treatment costs the dog, and what the disease costs the dog. Charged to the organ injured, over the
whole course, with the owner of each harm named.

FOUR RULES THIS PROJECT PAID FOR, applied here:

1. A HARM IS CHARGED TO THE ORGAN IT INJURED. The lymph node line had graft-versus-host disease charged to the
   immune axis when it injures skin, and a checkpoint antibody's platelet harm charged to the immune axis when it
   injures marrow. Each entry below names the organ.
2. THE BUDGET IS OVER THE WHOLE COURSE, not per phase, because a dog does not get a fresh organ between phases.
   A rate measured per cycle compounds across the cycles the programme contains.
3. AN UNMEASURED RATE IS NOT SWEPT FLAT. A flat prior over nothing is generous, not neutral. Where a rate is
   measured at full dose, the reduced-dose rate is DERIVED from it along a dose-response curve; where no anchor
   exists in any species, the drug class is charged at its maximum tolerated dose and labelled a class assumption.
4. A PROCEDURE IS CHARGED LIKE A DRUG. A local route is not a free dose increase; it substitutes a procedural
   hazard, and an operation paid once can carry a risk a per-session one cannot.

AND ONE THAT IS NEW HERE. PART OF THE HARM BELONGS TO THE DISEASE. These cells injure the dog by what they
release, with no growth at all: plasma histamine is raised whatever the stage, grade or size, so the ulcer, the
collapse and the clotting failure are in the UNTREATED dog too. Charging them to the programme would make every
programme look dangerous and would flatter doing nothing. Each entry names its owner, and `net_of_the_disease`
is what the treatment actually adds.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from .evidence import fact, value
from .sources import SOURCES

#: Organs a harm can be charged to. An unrecognised name RAISES: the lymph node line's first budget keyed one
#: name while the model stored another, matched nothing, and passed silently.
ORGANS = {
    "gut": "stomach, duodenum and intestine",
    "marrow": "blood-cell production",
    "liver": "liver",
    "kidney": "kidney",
    "skin_and_wound": "skin, the treated site and the surgical wound",
    "circulation": "blood pressure and clotting",
    "immune": "systemic immune reactions such as anaphylaxis",
    "eye": "sight and the ocular surface. Its own organ because Wes has ruled out removing the eye, which makes "
           "eyesight a thing the programme must keep rather than a cost it may pay",
    "nerve": "the spinal cord and nerve roots",
    "life": "death itself, which no dose reduction undoes",
}

OWNERS = ("disease", "treatment", "procedure")
SHAPES = ("once", "per cycle", "per session", "whole course")

#: What kind of event a figure counts. Never added across kinds.
KINDS = ("death", "organ failure", "severe clinical event", "reversible laboratory change",
         "lesion with no clinical signs", "expected local reaction")

#: The kinds that spend the budget. The budget means "the chance of a serious event in this organ", so a
#: reversible laboratory change, a symptomless endoscopic lesion and the expected slough after an injected agent
#: are REPORTED BESIDE IT and never summed into it. Wes's rule that a harm table needs a kind-of-event field is
#: only honoured if the field changes a number, and this is where it does: charging the symptomless ulcer seen in
#: 4 of 6 healthy dogs on prednisolone against the gut budget spends it twice over before any drug acts.
SERIOUS_KINDS = ("death", "organ failure", "severe clinical event")


class UnknownOrgan(KeyError):
    """Raised when a load names an organ this ledger does not hold."""


@dataclass(frozen=True)
class Harm:
    key: str
    agent: str
    organ: str
    owner: str
    shape: str
    kind: str
    fact_name: str
    estimate_of: str = ""   # entries sharing (agent, organ, estimate_of) are ALTERNATIVE estimates of one event
    note: str = ""

    @property
    def rate(self) -> float:
        return fact(self.fact_name).value

    def draw(self, rng, size):
        return fact(self.fact_name).draw(rng, size)


def _h(key, agent, organ, owner, shape, kind, fact_name, note="", *, estimate_of=""):
    if organ not in ORGANS:
        raise UnknownOrgan("harm %s names unknown organ %r; the ledger holds %s" % (key, organ, sorted(ORGANS)))
    if owner not in OWNERS:
        raise ValueError("harm %s has unknown owner %r" % (key, owner))
    if shape not in SHAPES:
        raise ValueError("harm %s has unknown shape %r" % (key, shape))
    if kind not in KINDS:
        raise ValueError("harm %s has unknown kind %r" % (key, kind))
    fact(fact_name)
    return Harm(key, agent, organ, owner, shape, kind, fact_name, estimate_of or key, note)


_LEDGER = (
    # ---- the disease's own harm, present in both arms of any comparison -------------------------------------------
    _h("disease_ulcer", "the disease", "gut", "disease", "whole course", "severe clinical event",
       "stomach_or_duodenal_ulcer_in_systemic_disease",
       "Measured in dogs dying with systemic disease, so it is the top of the disease's own range, not its average.", estimate_of="gut injury from the disease"),
    _h("disease_clotting", "the disease", "circulation", "disease", "whole course", "severe clinical event",
       "clotting_abnormal_in_systemic_disease"),
    _h("disease_systemic_illness", "the disease", "gut", "disease", "whole course", "severe clinical event",
       "systemic_illness_signs_in_systemic_disease", estimate_of="gut injury from the disease"),
    _h("disease_marrow", "the disease", "marrow", "disease", "whole course", "severe clinical event",
       "marrow_infiltration_overall",
       "The marrow is a tumour site AND the organ chemotherapy spends. The two are drawn together, never scored "
       "side by side as if independent."),

    # ---- vinblastine: the one agent with a measured dose-response in this disease ----------------------------------
    _h("vinblastine_marrow", "vinblastine", "marrow", "treatment", "per cycle", "severe clinical event",
       "vinblastine_grade_three_or_four_at_3_0", estimate_of="marrow suppression"),
    _h("vinblastine_stopped", "vinblastine", "marrow", "treatment", "whole course", "severe clinical event",
       "vinblastine_severe_event_requiring_discontinuation", estimate_of="marrow suppression"),
    _h("vinblastine_febrile_neutropenia", "vinblastine", "marrow", "treatment", "per cycle", "severe clinical event",
       "vinblastine_febrile_neutropenia_with_lomustine",
       "Measured when given alternating with lomustine, so it already contains the pair's overlap.", estimate_of="marrow suppression"),

    # ---- lomustine: a death, kept apart from a laboratory change ----------------------------------------------------
    _h("lomustine_liver", "lomustine", "liver", "treatment", "whole course", "organ failure", "lomustine_liver_injury",
       "Cumulative and irreversible, detected a median of eleven weeks after the last dose.", estimate_of="liver injury"),
    _h("lomustine_death", "lomustine", "life", "treatment", "whole course", "death",
       "lomustine_death_from_liver_failure",
       "The only figure for this drug that may enter a mortality ledger. A cut dose cannot undo a death."),
    _h("lomustine_stopped_randomised", "lomustine", "liver", "treatment", "whole course", "organ failure",
       "lomustine_stopped_for_liver_injury_randomised",
       "FIVE TIMES the earlier series, measured in this disease in a blinded trial. Both are carried; the model "
       "uses the higher, because the direction of that error can only count against the programme.", estimate_of="liver injury"),

    # ---- the kinase inhibitors ---------------------------------------------------------------------------------------
    _h("toceranib_gut_label_dose", "toceranib at the label dose", "gut", "treatment", "whole course",
       "severe clinical event", "toceranib_grade_three_or_four_vomiting_label_dose", estimate_of="severe gut event"),
    _h("toceranib_gut_label_dose_diarrhoea", "toceranib at the label dose", "gut", "treatment", "whole course",
       "severe clinical event", "toceranib_grade_three_or_four_diarrhoea_label_dose", estimate_of="severe gut event"),
    _h("toceranib_any_reduced_dose", "toceranib at four fifths of the dose", "gut", "treatment", "whole course",
       "severe clinical event", "toceranib_any_grade_three_or_four_reduced_dose",
       "Transferred from dogs with other tumours as a FLOOR, because this disease injures the gut by itself."),
    _h("masitinib_liver", "masitinib", "liver", "treatment", "whole course", "reversible laboratory change",
       "masitinib_liver_enzyme_rise"),
    _h("masitinib_kidney", "masitinib", "kidney", "treatment", "whole course", "reversible laboratory change",
       "masitinib_protein_losing_kidney_change",
       "Every case within one month, none azotaemic, none fatal, and both dogs taken off the drug improved."),

    # ---- the steroid, the antibody, the local agents --------------------------------------------------------------
    _h("prednisone_gut", "prednisolone", "gut", "treatment", "whole course", "lesion with no clinical signs",
       "prednisone_endoscopic_ulcer",
       "AN ENDOSCOPIC LESION, NOT A BLEED: no dog on prednisone in that trial showed a clinical sign. Charged as "
       "the kind of event it is. It lands on the same organ the disease is already injuring."),
    _h("checkpoint_antibody_serious", "the checkpoint antibody", "immune", "treatment", "whole course",
       "severe clinical event", "checkpoint_antibody_serious_event",
       "Anaphylaxis, low blood pressure and bleeding into the tumour. In THIS disease the last of those is not an "
       "ordinary infusion reaction: these cells carry the mediators that make a tumour bleed."),
    _h("checkpoint_antibody_with_radiation", "the checkpoint antibody with radiation", "immune", "treatment",
       "whole course", "severe clinical event", "checkpoint_antibody_with_radiation_severe_event"),
    _h("injected_agent_wound", "the injected local agent", "skin_and_wound", "procedure", "per session",
       "expected local reaction", "injected_agent_wound_needing_intervention",
       "The wound is expected: the tumour sloughs between days 3 and 14 and the site heals by second intention in "
       "about a month. Only the five dogs of 117 that needed something done are charged."),
    _h("injected_agent_serious", "the injected local agent", "immune", "procedure", "per session",
       "severe clinical event", "injected_agent_serious_event_human",
       "From the first-in-human trial, because the canine trials report no serious-event count. Both events "
       "followed injection of a head or neck tumour, so this figure is partly about WHERE it is injected."),
    _h("electrochemotherapy_serious", "electric-pulse chemotherapy", "skin_and_wound", "procedure", "per session",
       "severe clinical event", "electrochemotherapy_serious_event"),
    _h("radiation_late", "radiation", "skin_and_wound", "treatment", "whole course", "organ failure",
       "radiation_severe_late_toxicity", "Years after treatment, which is inside a ten-year horizon."),

    # ---- the operations ------------------------------------------------------------------------------------------
    _h("excision_wound", "removing the primary", "skin_and_wound", "procedure", "once", "severe clinical event",
       "wound_complication_after_excision",
       "Raised by chemotherapy within 30 days of surgery, which is why the programme's order is a constraint."),
    _h("node_removal_complication", "removing the draining node", "skin_and_wound", "procedure", "once",
       "severe clinical event", "node_removal_complication_after_surgery"),
    _h("deep_node_removal_death", "removing a deep pelvic node", "life", "procedure", "once", "death",
       "deep_pelvic_node_removal_death",
       "A ceiling: that series removed enlarged, known-involved nodes for another tumour."),
    _h("anaesthesia_death", "each anaesthetic", "life", "procedure", "per session", "death", "anaesthetic_death_healthy_dog",
       "The healthy band of a 98,036-dog stratification, because this project assumes an otherwise healthy dog. "
       "DERIVED from the stratification, not discounted from the overall rate."),
    _h("ocular_radiation_eye", "radiation to the eye", "eye", "treatment", "whole course",
       "severe clinical event", "severe_ocular_injury_globe_in_the_beam",
       "17 of 29 dogs whose globe sat in the beam. Charged to the EYE and not to survival, because the authors say "
       "plainly that the injuries threatened vision rather than life. It is the figure that decides whether the "
       "front of the eye can be closed at all."),
    _h("spinal_radiation_nerve", "radiation to the spine", "nerve", "treatment", "whole course",
       "severe clinical event", "late_myelopathy_after_a_spinal_field",
       "A floor, from a dose-volume model of eighteen dogs whose cord lay inside a pelvic field. A field aimed at "
       "the spine on purpose can only put more dose through the cord."),
)

LEDGER: dict = {h.key: h for h in _LEDGER}


def harms_of(agent: str) -> tuple:
    return tuple(h for h in _LEDGER if h.agent == agent)


def whole_course_rate(per_cycle_rate: float, cycles: float) -> float:
    """A per-cycle risk compounded over the cycles a programme contains."""
    return 1.0 - math.pow(1.0 - min(max(per_cycle_rate, 0.0), 1.0), max(cycles, 0.0))


def charge_over_episodes(rate: float, episodes: float, shape: str) -> float:
    """Apply a harm rate across the episodes a programme contains, according to what the rate IS.

    THE ONE PLACE THIS RULE LIVES. A rate measured PER CYCLE or PER SESSION compounds over the cycles; a rate
    measured over a WHOLE COURSE already contains them and must not be compounded again. Writing the rule twice is
    how a figure gets charged four times: the first net-survival gate compounded a seven-in-179 whole-course
    liver-failure death over four cycles and made 3.9% into 22.4%, which failed every programme it was shown.
    """
    if shape in ("per cycle", "per session"):
        return whole_course_rate(rate, episodes)
    return rate * min(episodes, 1.0)


def reduced_dose_rate(full_dose_rate: float, dose_fraction: float, slope: float = 1.0) -> float:
    """The rate at a reduced dose, DERIVED from the measured rate at full dose rather than swept flat.

    A probit curve through the measured point: the dose is read in halvings, and `slope` is how many standard
    deviations of tolerance one halving buys. Only the slope is swept, so the curve always passes through the
    measurement.
    """
    from scipy.stats import norm
    p = min(max(full_dose_rate, 1e-9), 1.0 - 1e-9)
    halvings = -math.log2(max(dose_fraction, 1e-9))
    return float(norm.cdf(norm.ppf(p) - slope * halvings))


def class_assumption_rate_per_cycle() -> float:
    """Where nothing is measured in any species: one serious event in six dogs per cycle at the maximum tolerated
    dose, which is what the standard dose-finding rule means. Labelled, never called a measurement."""
    return value("class_assumption_events_at_maximum_tolerated_dose") / value("class_assumption_denominator")


def organ_totals(agents_and_cycles: dict, include_disease: bool = True, level: float | None = None,
                 disease_share: float = 1.0, serious_only: bool = True, doses: dict | None = None,
                 slope: float | None = None) -> dict:
    """Total load on every organ from a programme, at the chance-constrained quantile of each rate's own posterior.

    `agents_and_cycles` maps an agent string from the ledger to how many cycles or sessions it runs.

    TWO THINGS THIS DOES THAT A SUM WOULD GET WRONG, both found by running it:

    ALTERNATIVE ESTIMATES OF ONE EVENT ARE NOT ADDED. Three cohorts measuring marrow suppression by vinblastine
    are three readings of one risk, not three risks: the strongest is taken and the others are not added to it.
    Entries sharing an agent, an organ and an `estimate_of` group are treated that way. Adding them put the marrow
    at 0.80 for a four-cycle course whose own trial reports one severe event in seventeen.

    A UNION, NOT A SUM, ACROSS DIFFERENT EVENTS IN AN ORGAN. A budget of a third of an organ's tolerance is a statement about the
    chance of a serious event in that organ, so entries combine as "at least one of these happens", which is
    bounded by one. Summing let the gut reach 1.9, which is not a probability. The entries overlap in the same
    dogs (vomiting and diarrhoea are measured in one cohort; ulcer and systemic illness are the same gut in
    another), and for positively correlated events a union OVERSTATES the total, so the direction of the
    remaining error still counts against the programme.

    `disease_share` SCALES THE DISEASE'S OWN HARM TO THE DOG BEING TREATED. The disease-owned figures were
    measured in dogs dying WITH SYSTEMIC DISEASE, which is the top of the disease's range, and this project
    assumes early detection. Charging the terminal rate to an early-detected dog spends the budget before the
    programme starts. The share is a stratum with a verdict reported at each end, not a discount.
    """
    level = value("chance_constraint_quantile") if level is None else level
    groups: dict = {}
    for h in _LEDGER:
        if serious_only and h.kind not in SERIOUS_KINDS:
            continue
        if h.owner == "disease":
            if not include_disease:
                continue
            n, scale = 1.0, disease_share
        else:
            if h.agent not in agents_and_cycles:
                continue
            n, scale = agents_and_cycles[h.agent], 1.0
        rate = fact(h.fact_name).upper(level) * scale
        if doses and h.owner == "treatment":
            # A DOSE REDUCTION IS NOT A PROPORTIONAL REDUCTION IN RISK. It is read through a probit on log dose
            # drawn through the measured full-dose point, which is the project's standing rule: only the slope is
            # swept, and a flat prior over an unmeasured reduced-dose rate would be generous rather than neutral.
            d = doses.get(h.agent, 1.0)
            if d < 1.0:
                rate = reduced_dose_rate(rate, d, 1.0 if slope is None else slope)
        load = charge_over_episodes(rate, n, h.shape)
        key = (h.organ, h.agent, h.estimate_of)
        groups[key] = max(groups.get(key, 0.0), min(max(load, 0.0), 1.0))
    survival = {o: 1.0 for o in ORGANS}
    for (organ, _agent, _event), load in groups.items():
        survival[organ] *= (1.0 - load)
    return {o: 1.0 - v for o, v in survival.items()}


def reported_beside_the_budget(agents_and_cycles: dict, **kw) -> dict:
    """The harms that are real and are not serious events: laboratory changes, a lesion with no signs, the
    expected slough. Reported so that excluding them from the gate is visible rather than silent."""
    out = {}
    for h in _LEDGER:
        if h.kind in SERIOUS_KINDS:
            continue
        if h.owner != "disease" and h.agent not in agents_and_cycles:
            continue
        out[h.key] = {"agent": h.agent, "organ": h.organ, "kind": h.kind, "rate": h.rate, "note": h.note}
    return out


def passes_budget(agents_and_cycles: dict, **kw) -> dict:
    """The hard gate: no organ past the whole-course budget. Nothing is reported as closing unless this passes."""
    budget = value("whole_course_organ_budget")
    totals = organ_totals(agents_and_cycles, **kw)
    over = {o: v for o, v in totals.items() if v > budget}
    return {"budget": budget, "totals": totals, "over_budget": over, "passes": not over}


def budget_left_for_treatment(disease_share: float = 1.0, level: float | None = None) -> dict:
    """How much of each organ the disease has already spent, and what is left for the programme.

    The histiocyte line's marrow lesson, applied to every organ: part of the budget is gone before treatment
    starts, and no organ-load table carried that.
    """
    budget = value("whole_course_organ_budget")
    spent = organ_totals({}, include_disease=True, level=level, disease_share=disease_share)
    return {o: {"spent_by_the_disease": spent[o], "left_for_treatment": budget - spent[o]} for o in ORGANS}


def net_of_the_disease(agents_and_cycles: dict, **kw) -> dict:
    """What the treatment ADDS, with the disease's own harm netted out of both arms.

    Without this, a programme is charged for the ulcer an untreated dog gets anyway, which flatters doing nothing.
    """
    with_treatment = organ_totals(agents_and_cycles, include_disease=True, **kw)
    disease_only = organ_totals({}, include_disease=True, **kw)
    return {o: with_treatment[o] - disease_only[o] for o in ORGANS}


def check() -> dict:
    keys = [h.key for h in _LEDGER]
    if len(keys) != len(set(keys)):
        raise AssertionError("a harm key appears twice")
    for h in _LEDGER:
        f = fact(h.fact_name)
        if h.kind == "death" and f.grade == "MEASURED" and f.k is None:
            raise AssertionError("a death charged from %s has no count" % h.fact_name)
        for s in f.sources:
            if s not in SOURCES:
                raise KeyError("harm %s cites unknown source %s" % (h.key, s))
    by_owner = {o: sum(1 for h in _LEDGER if h.owner == o) for o in OWNERS}
    by_kind = {k: sum(1 for h in _LEDGER if h.kind == k) for k in KINDS}
    organs_used = sorted({h.organ for h in _LEDGER})
    return {"entries": len(_LEDGER), "by_owner": by_owner, "by_kind": by_kind, "organs_used": organs_used,
            "organs_with_no_entry": sorted(set(ORGANS) - set(organs_used))}
