"""Report 240: the regimen report 228 called unnamed is named, and it separated two compartments.

The correction
--------------
Report 228 built `l6_no_dog_failed_only_in_the_nerve` to narrow L6's clearance refusal to what the
canine cases actually support. Its central finding was a zero: `no_dog_failed_only_in_the_nerve`,
because the one treated dog whose CSF was measured had its regimen recorded as *"chemotherapy, agent
and schedule NOT NAMED by the report"*, which under report 205's regimen-class rule is evidence about
no identifiable arm. Its module docstring describes its case table as **"every canine
neurolymphomatosis report, read in full rather than by abstract fragment"**.

For PMID 40702997 it was read by abstract fragment. The abstract says only *"Chemotherapy ensued with
no improvement of clinical signs"*. The full text names the regimen, states every dose and the
interval between them, states why those agents were chosen, and reports the CSF cell count and
protein concentration **before and after**, as numbers.

What the full text says
-----------------------
A 10-year-old mixed-breed dog with primary peripheral-nervous-system T-cell lymphoma (CD3+ in >95% of
CSF cells, PAX5+ in <3%) received, in order: cytarabine 150 mg/m^2 subcutaneously every 12 h for 48 h
from day 0; prednisolone 40 mg/m^2 orally every 24 h, reduced to 30 at day 7 and 20 at day 14;
vincristine 0.7 mg/m^2 as an intravenous bolus at day 7; lomustine 60 mg/m^2 at day 14. The report
states the agents **"were chosen based on their documented ability of crossing the blood-brain barrier
in dogs"**. L-asparaginase was unavailable and was not given. Toxicity was VCOG grade II then grade I
diarrhoea, with no neutropenic or thrombocytopenic event, so the regimen was delivered as planned.

At day 21 the dog had **new** facial paralysis and **new** Horner's syndrome on the left, and
segmental reflexes had gone from "markedly reduced" to **completely absent** in the left thoracic and
both pelvic limbs. It was euthanised. Necropsy found severe to complete subdural, intraneural and
intra-ganglionic infiltration by lymphoblasts at C6, C7, L2, L3 and L6, diffuse intraneural
infiltration of the left brachial plexus, thickened spinal nerve roots and ganglia, and spheroids with
Wallerian degeneration in the sciatic nerve.

Over those same 21 days the CSF went from 837 nucleated cells/uL and 14 843.8 mg/L protein to **22
cells/uL and 1840.3 mg/L** -- a **38.0-fold** fall in cell concentration and an **8.1-fold** fall in
protein.

Why this is the observation report 228 said did not exist
---------------------------------------------------------
`the_decisive_observation()` states the shape required: "one dog in documented systemic remission with
progressive neurolymphomatosis". This dog is a cleaner instance of that shape than the one asked for,
because it had **no systemic disease to confound it**: the report establishes the lymphoma as primary
to the peripheral nervous system, with the spleen and abdominal lymph nodes histologically free of
neoplastic cells. The only two compartments with a measurable readout were the CSF and the nerve. A
named, multi-agent, deliberately CNS-penetrant regimen cleared one by 38-fold and failed in the other
in the same animal at the same time, with the failure ascertained by necropsy rather than inferred.

That is a compartment-specific treatment failure, and `compartment_specific_failure` is corrected from
False to True in report 228's own table.

The direction this cuts
-----------------------
**Against closure.** This is the first canine evidence that the peripheral-nerve stratum behaves as a
sanctuary rather than as a compartment that merely received an inadequate regimen, and a sanctuary
that is real is harder to serve, not easier. L6 stays PARTIAL on `binding_stratum_served`;
`cleared_systemically` stays False on the binding stratum, and the point of this report is that the
False is now **discriminating** where report 228 correctly showed it was not. A refusal with better
grounds is a better refusal, and under this repository's rules that is an output.

Where it redirects the deficit
------------------------------
The dorsal root **ganglion** was severely infiltrated at death. Per PMID 12168661 the canine DRG has
fenestrated vessels and **no blood-nerve barrier** -- it is the accessible sub-compartment, the one a
barrier argument predicts should have been served. It was not. So the failure is not purely a barrier
phenomenon, and the deficit moves from *delivery*, which this package has priced across many reports,
toward *the kill rate achievable in situ*, which is report 133's quantity that exists in no species.
Reports 126 (the residue is extravascular and non-focal) and 238 (a cell in the endoneurium is packed
between fibres it must displace) point the same way: a cell in CSF is in suspension and fully exposed
to the bulk concentration, while a cell in the endoneurium sits in a solid sheet. The same plasma
concentration does not buy the same per-cell exposure, and this case is the first canine observation
consistent with that being the operative difference.

One check the package gains
---------------------------
Two of the four named agents are priced in `program_simulation.ARM_TABLE` -- nitrosourea at 0.150/day
with `cns_access` 0.6, and prednisolone at 0.100/day with 0.4. Under the package's own additive
CNS-delivered model those two predict 0.130/day. The measured net CSF decline is 0.173/day, and the
gross figure with the growth bar added back is at least 0.263/day. **The model under-predicts the one
canine CSF measurement now available**, by 1.33-fold on the net figure and 2.02-fold on the gross one,
before counting cytarabine and vincristine, which the package does not price at all. That matters for
report 234's named-and-unbuilt act of changing `cns_delivered_rate` from a sum to a conjunction: a
conjunction would lower the prediction further, so the direction of that correction runs away from the
only measurement there is.

What this does not establish
----------------------------
n = 1; see :func:`what_the_separation_does_not_establish` for the eight limits, of which the governing
ones are that a nucleated cell count is a concentration and not a burden, that prednisolone is
directly lympholytic against T-cell disease, that three weeks is a short observation, and that
clinical progression is not a rate measurement, so the nerve compartment's rate is bounded below by
zero and not measured.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

__all__ = [
    "A_CONCENTRATION_IS_NOT_A_BURDEN",
    "CSF_PROTEIN_AT_DIAGNOSIS_MG_PER_L",
    "CSF_PROTEIN_AT_REANALYSIS_MG_PER_L",
    "CSF_TNCC_AT_DIAGNOSIS_PER_UL",
    "CSF_TNCC_AT_REANALYSIS_PER_UL",
    "INTERVAL_DAYS",
    "THE_ACCESSIBLE_SUBCOMPARTMENT_WAS_NOT_SERVED_EITHER",
    "THE_DIRECTION_THIS_CUTS_IS_AGAINST_CLOSURE",
    "THE_NAMED_REGIMEN",
    "THE_REGIMEN_WAS_NAMED_AFTER_ALL",
    "THE_SEPARATION_IS_WITHIN_ONE_ANIMAL",
    "CompartmentOutcome",
    "decide_the_separation",
    "the_additive_model_under_predicts_the_measurement",
    "the_compartment_outcomes",
    "the_correction_to_report_228",
    "the_csf_compartment_rate",
    "the_deficit_moves_from_delivery_to_rate",
    "the_differential_between_compartments",
    "the_named_regimen_table",
    "the_separation_claim",
    "what_the_separation_does_not_establish",
]


#: CSF total nucleated cell count at diagnosis, cells/uL (PMID 40702997, full text).
CSF_TNCC_AT_DIAGNOSIS_PER_UL: float = 837.0

#: CSF total nucleated cell count at reanalysis 21 days later, cells/uL (PMID 40702997).
CSF_TNCC_AT_REANALYSIS_PER_UL: float = 22.0

#: CSF protein at diagnosis, mg/L (PMID 40702997).
CSF_PROTEIN_AT_DIAGNOSIS_MG_PER_L: float = 14843.8

#: CSF protein at reanalysis, mg/L (PMID 40702997).
CSF_PROTEIN_AT_REANALYSIS_MG_PER_L: float = 1840.3

#: Days between the two CSF samples: chemotherapy started at day 0, reanalysis at the day-21
#: follow-up, which is the examination at which the dog was euthanised.
INTERVAL_DAYS: float = 21.0

#: The regimen the abstract does not name and the full text does, with doses as reported.
THE_NAMED_REGIMEN: tuple[tuple[str, str, str], ...] = (
    ("cytarabine", "150 mg/m^2 subcutaneously every 12 h for 48 h", "day 0"),
    ("prednisolone", "40 mg/m^2 orally every 24 h, reduced to 30 then 20", "day 0 onward"),
    ("vincristine", "0.7 mg/m^2 intravenous bolus", "day 7"),
    ("lomustine", "60 mg/m^2", "day 14"),
)

THE_REGIMEN_WAS_NAMED_AFTER_ALL = (
    "Report 228 recorded PMID 40702997's regimen as 'chemotherapy, agent and schedule NOT NAMED by "
    "the report', which under report 205's regimen-class rule made it evidence about no "
    "identifiable arm. The abstract names no agent; the full text names four, with every dose and "
    "the interval between them, and states they 'were chosen based on their documented ability of "
    "crossing the blood-brain barrier in dogs'. Report 228's own docstring says its cases were "
    "'read in full rather than by abstract fragment'. For this one that was not so."
)

THE_SEPARATION_IS_WITHIN_ONE_ANIMAL = (
    "The strength of this observation is not the size of either effect but that both were measured "
    "in the same dog over the same 21 days under the same regimen. A regimen that fails everywhere "
    "discriminates nothing, which is what report 228 correctly said of PMID 24419974. A regimen "
    "that demonstrably works in one compartment and demonstrably fails in the adjacent one "
    "discriminates a sanctuary from an inadequate regimen, because it rules out inadequacy by "
    "exhibiting adequacy a few millimetres away."
)

THE_DIRECTION_THIS_CUTS_IS_AGAINST_CLOSURE = (
    "This is evidence that the stratum is a sanctuary, and a real sanctuary is harder to serve, "
    "not easier. Nothing here moves binding_stratum_served, cleared_systemically stays False on the "
    "binding stratum, and L6 stays PARTIAL. What changes is the quality of the refusal: report 228 "
    "showed the False was not discriminating, and this report shows that it now is."
)

THE_ACCESSIBLE_SUBCOMPARTMENT_WAS_NOT_SERVED_EITHER = (
    "The dorsal root ganglion was severely infiltrated at death. PMID 12168661 reports that the "
    "canine DRG has fenestrated vessels and no blood-nerve barrier, so it is the sub-compartment a "
    "barrier argument predicts should have been served by a CNS-penetrant regimen. It was not. A "
    "barrier alone therefore does not explain the failure, and the deficit moves toward the kill "
    "rate achievable in situ."
)

A_CONCENTRATION_IS_NOT_A_BURDEN = (
    "TNCC is cells per microlitre, not cells in the compartment. CSF volume was not measured at "
    "either time point, so a fall in concentration is a fall in burden only if volume did not rise. "
    "The protein concentration fell 8.1-fold alongside it, which is consistent with less tumour "
    "rather than more fluid, but it is corroboration and not a volume measurement."
)


def the_named_regimen_table() -> dict[str, object]:
    """The four agents, and which of them this package prices."""
    priced = {"lomustine": ("nitrosourea", 0.150, 0.6), "prednisolone": ("prednisolone", 0.100, 0.4)}
    return {
        "n_agents": len(THE_NAMED_REGIMEN),
        "agents": tuple(a for a, _d, _t in THE_NAMED_REGIMEN),
        "chosen_for": "documented ability of crossing the blood-brain barrier in dogs",
        "priced_in_arm_table": tuple(sorted(priced)),
        "not_priced_anywhere": ("cytarabine", "vincristine"),
        "l_asparaginase_was_unavailable_and_not_given": True,
        "delivered_as_planned": (
            "VCOG grade II then grade I diarrhoea, no neutropenic or thrombocytopenic event, no "
            "hospitalisation, so dose intensity was not compromised"
        ),
        "why_the_pricing_gap_matters": (
            "two of four agents are unpriced, so any comparison between this regimen and the "
            "package's arms is a comparison against a subset, and the subset under-states the "
            "regimen"
        ),
    }


def the_csf_compartment_rate() -> dict[str, float | str | bool]:
    """The measured net decline in the CSF compartment, and the gross figure it implies."""
    fold = CSF_TNCC_AT_DIAGNOSIS_PER_UL / CSF_TNCC_AT_REANALYSIS_PER_UL
    net = math.log(fold) / INTERVAL_DAYS
    protein_fold = CSF_PROTEIN_AT_DIAGNOSIS_MG_PER_L / CSF_PROTEIN_AT_REANALYSIS_MG_PER_L
    return {
        "tncc_fold": fold,
        "tncc_log10": math.log10(fold),
        "net_decline_per_day": net,
        "gross_kill_per_day_lower_bound": net + 0.090,
        "multiple_of_the_guarded_bar": (net + 0.090) / 0.099,
        "fraction_of_the_backbone_sweep_upper_end": (net + 0.090) / 0.270,
        "protein_fold": protein_fold,
        "protein_net_decline_per_day": math.log(protein_fold) / INTERVAL_DAYS,
        "the_gross_figure_is_a_lower_bound_because": (
            "it adds back the lymphoma growth bar of 0.090/day, which stipulates that the CSF "
            "population was growing at the programme bar while being treated. If it was growing "
            "faster the gross kill was higher, so the bound runs one way"
        ),
        "net_is_measured_gross_is_derived": True,
    }


@dataclass(frozen=True, slots=True)
class CompartmentOutcome:
    """What the one regimen did in one compartment of one dog."""

    compartment: str
    readout: str
    measured: bool
    net_rate_per_day: float | None
    outcome: str

    def __post_init__(self) -> None:
        if self.measured and self.net_rate_per_day is None:
            raise ValueError("a measured compartment carries a rate")
        if not self.measured and self.net_rate_per_day is not None:
            raise ValueError(
                "an unmeasured compartment carries no rate; clinical progression bounds a rate "
                "below and does not measure it"
            )
        if not self.outcome.strip():
            raise ValueError("state the outcome")


def the_compartment_outcomes() -> tuple[CompartmentOutcome, ...]:
    """The two compartments, one with a number and one without, which is the honest asymmetry."""
    rate = float(the_csf_compartment_rate()["net_decline_per_day"])
    return (
        CompartmentOutcome(
            compartment="CSF / subarachnoid",
            readout="total nucleated cell count and protein, cytology, two time points 21 days apart",
            measured=True,
            net_rate_per_day=-rate,
            outcome=(
                "837 -> 22 cells/uL and 14 843.8 -> 1840.3 mg/L; a 38.0-fold and an 8.1-fold fall"
            ),
        ),
        CompartmentOutcome(
            compartment="intraneural and intra-ganglionic",
            readout="neurological examination and necropsy histopathology, no quantitative readout",
            measured=False,
            net_rate_per_day=None,
            outcome=(
                "new facial paralysis and Horner's syndrome, segmental reflexes lost in three "
                "limbs, euthanasia, and severe to complete infiltration at C6, C7, L2, L3, L6 and "
                "the left brachial plexus at necropsy"
            ),
        ),
    )


def the_differential_between_compartments() -> dict[str, object]:
    """The magnitude of the separation, stated as the bound it is."""
    net = float(the_csf_compartment_rate()["net_decline_per_day"])
    return {
        "csf_net_rate_per_day": -net,
        "nerve_net_rate_per_day": None,
        "nerve_rate_is_bounded_not_measured": (
            "the compartment progressed clinically and was severely infiltrated at necropsy, so its "
            "net rate was at least zero. Clinical progression is not a rate measurement and no "
            "number is asserted for it"
        ),
        "differential_per_day_lower_bound": net,
        "differential_as_a_multiple_of_the_guarded_bar": net / 0.099,
        "what_the_differential_is": (
            "the smallest per-day gap between the two compartments consistent with the "
            "observations: the CSF fell at 0.173/day while the nerve did not fall at all"
        ),
        "why_it_is_a_bound_and_not_an_estimate": (
            "both ends are bounds. The CSF figure is a net decline that under-states the kill, and "
            "the nerve figure is a floor of zero that under-states the growth. The true "
            "differential is larger than this in both directions"
        ),
    }


def the_additive_model_under_predicts_the_measurement() -> dict[str, object]:
    """The package's own CNS-delivered sum, against the one canine CSF measurement."""
    predicted = 0.150 * 0.6 + 0.100 * 0.4
    rates = the_csf_compartment_rate()
    net = float(rates["net_decline_per_day"])
    gross = float(rates["gross_kill_per_day_lower_bound"])
    return {
        "priced_agents": ("nitrosourea (lomustine)", "prednisolone"),
        "predicted_cns_delivered_per_day": predicted,
        "measured_net_per_day": net,
        "derived_gross_per_day": gross,
        "measurement_over_prediction_net": net / predicted,
        "measurement_over_prediction_gross": gross / predicted,
        "the_model_under_predicts": net > predicted,
        "and_it_under_predicts_on_a_subset": (
            "the prediction counts two of the four agents given, because cytarabine and vincristine "
            "are priced nowhere in this package, so the true shortfall is larger"
        ),
        "what_it_means_for_report_234s_named_act": (
            "report 234 named changing cns_delivered_rate from a sum to a conjunction and did not "
            "do it. A conjunction is smaller than a sum, so that correction moves the prediction "
            "further below the only canine measurement there is. The act may still be right on "
            "mechanism, but this report records that its direction runs away from the data"
        ),
        "this_is_one_animal": True,
    }


def the_deficit_moves_from_delivery_to_rate() -> dict[str, object]:
    """Why a barrier does not explain it, and what the three reports that agree already said."""
    return {
        "the_ganglion_lacks_a_barrier": "PMID 12168661: fenestrated vessels, no blood-nerve barrier",
        "the_ganglion_was_infiltrated_at_death": True,
        "so_a_barrier_alone_does_not_explain_it": True,
        "statement": THE_ACCESSIBLE_SUBCOMPARTMENT_WAS_NOT_SERVED_EITHER,
        "where_the_deficit_moves": (
            "from delivery, which this package has priced across many reports, to the kill rate "
            "achievable in situ, which is report 133's quantity that exists in no species"
        ),
        "the_reports_that_already_pointed_here": {
            126: "the residue is extravascular and non-focal, so no delivery arm reaches it",
            133: "the rate an opsonising or marking signal produces in the endoneurium is unowned",
            238: (
                "an endoneurial cell is packed between fibres it must displace, so it sits in a "
                "solid sheet where a CSF cell sits in suspension"
            ),
        },
        "the_mechanistic_reading": (
            "a cell in CSF is in suspension and fully exposed to the bulk concentration; a cell in "
            "the endoneurium is one of a packed sheet displacing 2.24 to 2.45 fibre profiles each. "
            "The same plasma concentration does not buy the same per-cell exposure. This case is "
            "the first canine observation consistent with that being the operative difference, and "
            "consistency is not demonstration"
        ),
        "what_would_test_it": (
            "the same regimen's effect on a suspended and a packed population of the same canine "
            "lymphoma line at equal bulk concentration, which is an in vitro experiment and not a "
            "dog study"
        ),
    }


def the_correction_to_report_228() -> dict[str, object]:
    """Exactly what changes in report 228's table, and what does not."""
    return {
        "module": "l6_no_dog_failed_only_in_the_nerve",
        "statement": THE_REGIMEN_WAS_NAMED_AFTER_ALL,
        "field_corrected": "NEUROLYMPHOMATOSIS_CASES[40702997].regimen",
        "from_value": "chemotherapy, agent and schedule NOT NAMED by the report",
        "to_value": "cytarabine, prednisolone, vincristine and lomustine, with doses and schedule",
        "flag_corrected": "compartment_specific_failure: False -> True",
        "census_consequence": "n_with_compartment_specific_failure 0 -> 1",
        "headline_consequence": "no_dog_failed_only_in_the_nerve True -> False",
        "what_report_228_got_right_and_keeps": (
            "PMID 24419974 discriminates nothing, because that regimen failed against bulk disease "
            "in four organs and a thoracic mass. That finding stands untouched and is the reason "
            "this package needed a second case at all"
        ),
        "what_does_not_change": (
            "cleared_systemically stays False on the binding stratum, is_served stays False, "
            "binding_stratum_served stays UNMET, L6 stays PARTIAL and the programme stays NOT "
            "DURABLE. The correction improves the grounds of a refusal; it does not lift one"
        ),
        "why_it_was_missed": (
            "the abstract says only 'Chemotherapy ensued with no improvement of clinical signs'. "
            "Report 228 read that sentence and recorded it faithfully. The defect is not in its "
            "reasoning but in its source, and its own docstring claims the sources were read in "
            "full"
        ),
    }


def the_separation_claim():
    """Grade the within-animal separation."""
    from canine_onc.escape.evidence import Claim, Grade, Provenance

    diff = the_differential_between_compartments()
    return Claim(
        name="within_animal_compartment_separation",
        statement=(
            "In one dog with primary peripheral-nervous-system T-cell lymphoma, a named four-agent "
            "regimen chosen for documented canine blood-brain-barrier penetration reduced CSF "
            "nucleated cells 38.0-fold and CSF protein 8.1-fold over 21 days while the intraneural "
            "and intra-ganglionic compartment progressed to new cranial-nerve deficits, loss of "
            "segmental reflexes in three limbs and euthanasia, with severe to complete infiltration "
            "at five spinal levels and the left brachial plexus at necropsy. The per-day "
            "differential between the two compartments is at least "
            f"{float(diff['differential_per_day_lower_bound']):.4f}/day, which is "
            f"{float(diff['differential_as_a_multiple_of_the_guarded_bar']):.3f} times the guarded "
            "bar."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source="PMID 40702997 (Muller et al., J Vet Intern Med 39(4):e70189, 2025), full text",
            note=(
                "A single canine case, read in full. The CSF figures are measured; the nerve "
                "compartment's rate is bounded below by zero and is not measured, so the "
                "differential is a bound and not an estimate."
            ),
            scope="individual",
            scope_basis="one dog, the only canine case with a quantitative per-compartment readout",
            stipulated_inputs=(
                (
                    "the gross CSF kill adds back the 0.090/day growth bar; if the population grew "
                    "faster the gross kill was higher, so the bound runs one way"
                ),
                (
                    "TNCC is a concentration and CSF volume was unmeasured, so a fall in "
                    "concentration is a fall in burden only if volume did not rise"
                ),
                (
                    "prednisolone is directly lympholytic against T-cell disease, which inflates "
                    "the CSF effect relative to a cytotoxic-only regimen but reaches both "
                    "compartments in the same animal and so does not weaken the contrast"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "correction", "report-240"),
    )


def decide_the_separation() -> dict[str, object]:
    """It strengthens a refusal. It closes nothing."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    return {
        "closes_l6": False,
        "route_moved": False,
        "l6_status": "PARTIAL",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": len(summary["closed"]),
        "program_open": len(summary["open"]),
        "conjunction_holds": summary["conjunction_holds"],
        "the_refusal_is_now_discriminating": True,
        "direction": THE_DIRECTION_THIS_CUTS_IS_AGAINST_CLOSURE,
        "why_it_cannot_close": (
            "it is evidence that the stratum is a sanctuary, which is the opposite of evidence "
            "that it is served. cleared_systemically stays False, is_served stays False, and a "
            "better-grounded False is still a False"
        ),
        "what_it_costs_the_programme": (
            "report 228 had left open the reading that the stratum might be an L5 or L8 route in a "
            "particular anatomy rather than an L6 sanctuary, both of which are CLOSED here. One "
            "dog now speaks against that reading, so the cheaper classification is less available "
            "than it was"
        ),
    }


def what_the_separation_does_not_establish() -> tuple[str, ...]:
    """Eight limits. n = 1 is the first of them and not the only one."""
    return (
        (
            "n = 1. One dog does not establish a compartment's character, and this report does not "
            "claim it does; it establishes that the observation report 228 called absent exists."
        ),
        A_CONCENTRATION_IS_NOT_A_BURDEN,
        (
            "Prednisolone is directly lympholytic against T-cell disease, so part of the CSF effect "
            "is a steroid effect on a steroid-sensitive lineage. It reached both compartments in "
            "the same animal, so it does not weaken the contrast, but it does mean the 0.173/day "
            "is not a general cytotoxic kill rate."
        ),
        (
            "The nerve compartment has no quantitative readout at all. Its net rate is bounded "
            "below by zero by clinical progression and necropsy, and clinical progression is not a "
            "rate measurement. The differential is a bound at both ends."
        ),
        (
            "Twenty-one days is a short observation, and the owner then declined further therapy. "
            "The report itself speculates that a longer course might have produced clinical "
            "improvement, which this module records rather than dismisses."
        ),
        (
            "Two of the four agents, cytarabine and vincristine, are priced nowhere in this "
            "package, so the comparison against ARM_TABLE's additive CNS-delivered sum is a "
            "comparison against a subset of the regimen given."
        ),
        (
            "The mechanistic reading -- suspension versus a packed sheet -- is consistent with "
            "reports 126, 133 and 238 and is demonstrated by none of them. Consistency across four "
            "reports that share an author is not independent corroboration."
        ),
        (
            "It does not close L6 and moves no boolean. binding_stratum_served is UNMET before and "
            "after, and the programme verdict is NOT DURABLE with L6 PARTIAL, 9 closed, 0 open."
        ),
    )
