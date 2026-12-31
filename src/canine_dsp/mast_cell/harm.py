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
    estimate_of: str = ""
    #: A treatment class the programme must ALSO contain for this row to apply. A row measuring a combination
    #: cannot be charged to a programme that does not give the combination, and -- the failure found on
    #: 2026-12-31 -- it must actually be charged to one that does. The checkpoint antibody's severe-event rate is
    #: 3 of 51 given alone and 5 of 18 given with radiation, and the reported programme gives it with two
    #: radiation fields while being charged the solo figure, a 4.7-fold undercharge on the organ that row names.
    with_class: str = ""   # entries sharing (agent, organ, estimate_of) are ALTERNATIVE estimates of one event
    note: str = ""

    @property
    def rate(self) -> float:
        return fact(self.fact_name).value

    def draw(self, rng, size):
        return fact(self.fact_name).draw(rng, size)


def _h(key, agent, organ, owner, shape, kind, fact_name, note="", *, estimate_of="", with_class=""):
    if organ not in ORGANS:
        raise UnknownOrgan("harm %s names unknown organ %r; the ledger holds %s" % (key, organ, sorted(ORGANS)))
    if owner not in OWNERS:
        raise ValueError("harm %s has unknown owner %r" % (key, owner))
    if shape not in SHAPES:
        raise ValueError("harm %s has unknown shape %r" % (key, shape))
    if kind not in KINDS:
        raise ValueError("harm %s has unknown kind %r" % (key, kind))
    fact(fact_name)
    if with_class:
        from .agents import AGENTS
        if with_class not in {a.treatment_class for a in AGENTS.values()}:
            raise ValueError("harm %s is conditioned on unknown class %r" % (key, with_class))
    return Harm(key, agent, organ, owner, shape, kind, fact_name, estimate_of or key, with_class, note)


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
    _h("masitinib_gut", "masitinib", "gut", "treatment", "whole course", "severe clinical event",
       "masitinib_vomiting", estimate_of="severe gut event",
       note="CHARGED WHOLE AS A CEILING BECAUSE THE GRADE IS NOT REPORTED. Toceranib's gut rows take the grade "
            "three or four subset; this trial gives only 'vomiting in 6'. With no severe subset to take, the "
            "whole share is charged and labelled a ceiling, which errs against the programme. Before this row "
            "masitinib carried two rows and cost the budget NOTHING, because both were graded reversible "
            "laboratory changes and the budget counts serious kinds only -- so it passed the "
            "is-every-agent-charged guard while being free. That guard asks whether a row EXISTS, not whether "
            "any row COUNTS."),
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
       "ordinary infusion reaction: these cells carry the mediators that make a tumour bleed.",
       estimate_of="checkpoint antibody severe event"),
    _h("checkpoint_antibody_with_radiation", "the checkpoint antibody", "immune", "treatment",
       "whole course", "severe clinical event", "checkpoint_antibody_with_radiation_severe_event",
       "5 of 18 when the antibody is given with radiation, against 3 of 51 given alone. Charged to the SAME agent "
       "as the solo figure and grouped with it, so the two are alternative estimates of one event and the larger "
       "is taken -- which is the whole point, since the reported programme gives the antibody with two radiation "
       "fields and was being charged the solo rate.",
       estimate_of="checkpoint antibody severe event", with_class="radiation"),
    _h("injected_agent_wound", "the injected local agent", "skin_and_wound", "procedure", "whole course",
       "expected local reaction", "injected_agent_wound_needing_intervention",
       "The wound is expected: the tumour sloughs between days 3 and 14 and the site heals by second intention in "
       "about a month. Only the five dogs of 117 that needed something done are charged. SHAPE CORRECTED "
       "2026-12-31: the denominator is 117 DOGS, not 117 injections, so charging it per session would compound a "
       "per-dog figure over its own sessions. It was inert, because this agent is declared at one cycle, but a "
       "wrong shape sitting on a one-cycle agent bites the moment the schedule changes."),
    _h("injected_agent_serious", "the injected local agent", "immune", "procedure", "whole course",
       "severe clinical event", "injected_agent_serious_event_human",
       "From the first-in-human trial, because the canine trials report no serious-event count. Both events "
       "followed injection of a head or neck tumour, so this figure is partly about WHERE it is injected. SHAPE "
       "CORRECTED 2026-12-31: 2 of 22 PATIENTS, not 2 of 22 injections."),
    _h("electrochemotherapy_serious", "electric-pulse chemotherapy", "skin_and_wound", "procedure",
       "whole course", "severe clinical event", "electrochemotherapy_serious_event",
       "SHAPE CORRECTED 2026-12-31: 2 of 21 DOGS, not 2 of 21 sessions."),
    # THE AGENT THE VERDICT RESTS ON, CHARGED AT LAST. Until 2026-12-31 the transferred natural killer cells were
    # charged nothing, here and in the mortality ledger, because no figure had been sought. The figures were in the
    # paper already cited for the kill: toxicity was that trial's primary endpoint, graded on VCOG-CTCAE v1 and
    # reported dog by dog. See `facts.py` for the direction argument -- the injections were into irradiated bone,
    # a worse wound bed than skin, so these are ceilings and are charged in full anyway.
    _h("innate_cells_wound", "the transferred innate cells", "skin_and_wound", "procedure", "whole course",
       "severe clinical event", "innate_cells_injection_site_infection_needing_surgery",
       "Two of ten dogs needed surgical debridement of the injection site.", estimate_of="injection site infection"),
    _h("innate_cells_wound_any", "the transferred innate cells", "skin_and_wound", "procedure", "whole course",
       "expected local reaction", "innate_cells_injection_site_infection_any",
       "Three of ten. An alternative estimate of the row above, not a second event.",
       estimate_of="injection site infection"),
    _h("innate_cells_cytokine_reaction", "the transferred innate cells", "immune", "treatment", "whole course",
       "severe clinical event", "innate_cells_grade_three_cytokine_reaction",
       "Attributed by the authors to the interleukin-2 given with the cells, and charged here anyway because the "
       "cytokine is part of the treatment as given and the kill was measured with it."),
    _h("innate_cells_death", "the transferred innate cells", "life", "treatment", "whole course", "death",
       "innate_cells_death_attributed_to_treatment",
       "No death attributed to the transfer in ten dogs. Carried as a row rather than as an absence so that the "
       "mortality ledger reads a zero WITH ITS DENOMINATOR, and the rule-of-three bound is what the gate sees."),
    # ---- the anti-KIT antibody, priced at last from the paper that supplied its kill ----------------------------
    # The figures were in Tables 2a and 2b of London 2017 all along, dog by dog and grade by grade, while this
    # ledger carried the agent as unpriceable. Nothing was transferred and nothing was assumed: same species, same
    # disease, same antibody, same dose as the programme gives.
    _h("kit_antibody_marrow", "the anti-KIT antibody", "marrow", "treatment", "whole course",
       "reversible laboratory change", "kit_antibody_marrow_grade_three_or_worse",
       "A grade 3 platelet fall and a grade 3 neutrophil fall at 10 mg/kg, both between day 7 and day 14 and both "
       "resolved. Filed as a laboratory change because the paper calls these events subclinical and reports no "
       "infection with the neutropenia; charging them as serious events instead is tested, not assumed."),
    _h("kit_antibody_liver", "the anti-KIT antibody", "liver", "treatment", "whole course",
       "reversible laboratory change", "kit_antibody_liver_grade_three_or_worse",
       "AST raised to grade 3 or worse in 2 of the 7 dogs given the tolerated dose. Sporadic, not dose-dependent, "
       "and steroids were given to some dogs for biopsy-induced degranulation, so causation is not clean.",
       estimate_of="anti-KIT antibody liver injury"),
    _h("kit_antibody_liver_alt", "the anti-KIT antibody", "liver", "treatment", "whole course",
       "reversible laboratory change", "kit_antibody_liver_grade_three_alternative_marker",
       "ALT grade 3, one dog. An alternative estimate of the row above, not a second event.",
       estimate_of="anti-KIT antibody liver injury"),
    _h("kit_antibody_death", "the anti-KIT antibody", "life", "treatment", "whole course", "death",
       "kit_antibody_death_attributed_to_treatment",
       "No death at any dose or schedule in 13 dogs. Carried as a row so the mortality ledger reads the zero with "
       "its denominator rather than as an absence."),

    # ---- the three remaining kill-carrying agents, also priced from their own papers ----------------------------
    _h("chlorambucil_serious", "chlorambucil", "marrow", "treatment", "whole course", "severe clinical event",
       "chlorambucil_serious_event",
       "No toxicity detected in 21 dogs. Charged to marrow because that is where an oral alkylator's serious event "
       "falls, and a zero there is still a posterior over 21 dogs."),
    _h("chlorambucil_death", "chlorambucil", "life", "treatment", "whole course", "death",
       "chlorambucil_death_attributed_to_treatment", "None attributed, in a cohort where dogs did die."),
    _h("virus_serious", "the injected virus", "immune", "treatment", "whole course", "severe clinical event",
       "virus_serious_event",
       "Charged to the immune axis: an oncolytic virus given into and around the tumour acts by provoking a "
       "response, so that is the organ an event of its own would injure."),
    _h("virus_local", "the injected virus", "skin_and_wound", "procedure", "whole course",
       "expected local reaction", "virus_expected_local_reaction",
       "Minor and transitory in all six dogs, at injection sites in and around the tumour and under its bed."),
    _h("virus_death", "the injected virus", "life", "treatment", "whole course", "death",
       "virus_death_attributed_to_treatment", "None in six dogs; the smallest denominator in the catalogue."),

    # Imatinib is the one agent whose own paper did not yield an event count (Isotani 2008 reports response and
    # mutation status; its toxicity section was not read here). So it takes the fallback the project's own standard
    # prescribes -- the drug class at its maximum tolerated dose -- which is HARSHER than any measured rate in this
    # ledger, and is labelled a class assumption so it can never read as measured. This is the only caller of
    # class_assumption_rate_per_cycle, which existed, was documented, and until now was called by nothing.
    _h("imatinib_class_assumption", "imatinib", "liver", "treatment", "per cycle", "severe clinical event",
       "class_assumption_serious_event_per_cycle",
       "A CLASS ASSUMPTION, not a measurement: one serious event in six dogs per cycle, which is what a standard "
       "dose-finding rule means at the tolerated dose. Charged to liver, the organ that limits this class in the "
       "dog. Replaceable the moment the trial's own toxicity table is read."),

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


def harms_of(agent: str, classes_in_the_programme: tuple = ()) -> tuple:
    """Rows for this agent, including any that apply only alongside a class the programme also contains."""
    out = []
    for h in _LEDGER:
        if h.agent != agent:
            continue
        if h.with_class and h.with_class not in classes_in_the_programme:
            continue
        out.append(h)
    return tuple(out)


def companion_rows(classes_in_the_programme: tuple) -> tuple:
    """Rows whose agent is a COMBINATION, selected by the classes the programme contains.

    Without this, a row measuring a combination is dead: its agent string is one no catalogue agent carries, so
    nothing ever matches it. The check `every_agent_is_charged_or_excused` now names such rows, and this is how
    the ones that are real get into the budget.
    """
    return tuple(h for h in _LEDGER if h.with_class and h.with_class in classes_in_the_programme)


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
                 slope: float | None = None, classes: tuple = ()) -> dict:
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
            if h.with_class and h.with_class not in classes:
                # A row measuring a COMBINATION applies only to a programme that gives the combination. The
                # converse is the failure this condition exists for: until 2026-12-31 such a row could never be
                # selected at all, because its agent string was a combination no catalogue agent carried.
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


#: Catalogue agents deliberately carrying no harm row, each with the reason. An agent absent from BOTH this list
#: and the ledger is charged nothing, and a charge of nothing is the most flattering value available -- which is
#: how the agent this line's verdict rests on came to cost zero until 2026-12-31.
UNCHARGED_ON_PURPOSE = {
    "chaperone_inhibitor": "Kill is assumed and swept, so the agent never enters a closure and a harm figure "
                           "would be scored against nothing.",
    "bcl2_blocker": "Kill is assumed and swept.",
    "phagocyte_checkpoint_blocker": "Kill is assumed and swept.",

}


#: Ledger rows whose agent string is a VARIANT rather than a catalogue agent, with what selects each. Three kinds
#: of conditionality exist here and only one of them had machinery: a companion class (handled by `with_class`), a
#: site, and a dose. A row in neither this list nor any agent's `harm_agent` is dead -- it matches nothing, spends
#: nothing and passes silently, which is what the checkpoint antibody's with-radiation rate did until 2026-12-31.
ROWS_SELECTED_ELSEWHERE = {
    "removing a deep pelvic node": "Selected by the SITE, not the programme: it applies when the draining basin is "
                                   "pelvic, which is the perineal and tail-base primaries. Carried as the "
                                   "mortality of that operation at that site and read by the site work, not by "
                                   "the organ budget.",
    "toceranib at the label dose": "Selected by the DOSE. The model runs toceranib at four fifths, which is the "
                                   "dose the canine registry reports, and the label-dose figures are kept beside "
                                   "it so a reader can see what the reduction is measured against.",
}


def every_agent_is_charged_or_excused() -> dict:
    """No catalogue agent may cost nothing by default, and no ledger row may name an agent nothing points at.

    TWO FAILURES IN ONE CHECK, both found here on 2026-12-31. A catalogue agent with no `harm_agent` is charged
    nothing anywhere -- in this ledger and in the mortality ledger alike -- and nothing said so. And a ledger row
    whose agent string no catalogue agent names is dead: it matches nothing, spends nothing, and passes silently,
    which is how the first version of the innate arm's four rows behaved for the twenty minutes they sat under a
    name the agent record did not carry.
    """
    from .agents import AGENTS
    named_in_ledger = {h.agent for h in _LEDGER if h.owner != "disease"}
    pointed_at = {a.harm_agent for a in AGENTS.values() if a.harm_agent}
    silent = sorted(k for k, a in AGENTS.items()
                    if not a.harm_agent and k not in UNCHARGED_ON_PURPOSE)
    conditional = {h.agent for h in _LEDGER if h.with_class}
    orphan = sorted(named_in_ledger - pointed_at - conditional
                    - set(ROWS_SELECTED_ELSEWHERE) - {"each anaesthetic"})
    excused_without_a_reason = sorted(k for k, why in UNCHARGED_ON_PURPOSE.items() if not why)
    # AN AGENT THAT CARRIES A KILL MAY NOT BE EXCUSED. An excuse is for an agent that never enters a closure --
    # one whose kill is assumed and swept, or one carried but not reported. An agent contributing depth to a
    # reported programme and charged nothing is the defect this check exists for, and it must not be excusable.
    from . import closure as closure_module
    carrying_a_kill = sorted(
        k for k in UNCHARGED_ON_PURPOSE
        if k in AGENTS and not AGENTS[k].kill_is_assumed and closure_module._log_kill(AGENTS[k]) > 0.0)
    return {"agents": len(AGENTS),
            "charged": len(pointed_at),
            "excused": len(UNCHARGED_ON_PURPOSE),
            "charged_nothing_and_not_excused": silent,
            "ledger_rows_no_agent_points_at": orphan,
            "excused_without_a_reason": excused_without_a_reason,
            "excused_but_carrying_a_kill": carrying_a_kill,
            "passes": not silent and not orphan and not excused_without_a_reason and not carrying_a_kill}


def agents_charged_but_costing_the_budget_nothing() -> dict:
    """Agents that pass `every_agent_is_charged_or_excused()` and still cost the organ budget nothing.

    THE GUARD ASKS WHETHER A ROW EXISTS, NOT WHETHER ANY ROW COUNTS. The budget counts SERIOUS kinds only -- death,
    organ failure, severe clinical event -- so an agent whose every row is a reversible laboratory change, a
    symptomless lesion or an expected local reaction is charged on paper and free in the arithmetic.

    That is not automatically a defect: an agent with only mild measured harms genuinely should cost a
    serious-event budget nothing. It becomes a defect when a figure that WOULD have counted was never made a row,
    which is what happened here. Masitinib carried exactly two rows, both reversible laboratory changes, and its
    trial's vomiting in 6 of 39 sat unread inside the note on a pooled any-event figure. Charging it took the gut
    axis from 0.0654 to 0.2895 of a 0.33 budget -- so the agent that takes the blood-borne cell past the bar in a
    lesion-bearing dog had been entering the budget free.

    Reported as a COUNT with the rows, so the next agent added cannot repeat it quietly.
    """
    from .agents import AGENTS

    out = {}
    for key, a in sorted(AGENTS.items()):
        rows = [h for h in LEDGER.values() if h.key.startswith(key + "_") or h.key == key]
        if not rows:
            continue
        serious = [h for h in rows if h.kind in SERIOUS_KINDS]
        if not serious:
            out[key] = {"rows": sorted((h.key, h.organ, h.kind) for h in rows),
                        "serious_rows": 0,
                        "carries_a_kill": not a.kill_is_assumed}
    return {
        "agents_charged_but_free_on_the_budget": out,
        "how_many": len(out),
        "serious_kinds": list(SERIOUS_KINDS),
        "why_this_is_not_the_same_as_uncharged": (
            "`every_agent_is_charged_or_excused()` passes for every one of these: each has rows. The budget sees "
            "none of them, because none is of a serious kind."),
        "the_question_to_ask_of_each": (
            "is there a measured figure for this agent that WOULD have counted and was never made a row? For "
            "masitinib there was, in a note."),
    }
