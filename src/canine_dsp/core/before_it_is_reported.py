"""THE GATE A FIGURE PASSES BEFORE IT IS REPORTED, BECAUSE CARE HAS NOT BEEN ENOUGH.

Wes, 2027-01-02: "Look at your own chat history, there way too much back and forth where you report
something and then withdraw.  Fix it"

He is right and the causes are not varied. Every withdrawal on this line tonight had one of three
causes, and all three are already forbidden by this project's standing rules:

  1. A figure taken from an ABSTRACT while the paper's own body contradicted or qualified it.
  2. A figure read at ONE END of its range without saying which end.
  3. A figure carried across without checking WHICH STATE it was measured in -- or carried
     SECOND-HAND through a review that quoted it.

A fourth cause is procedural rather than evidential: a figure reported before the guards that could
contradict it had run, or before the function computing the verdict read it from the store.

So this module is not advice. It is a LOOKUP KEYED BY THE FIGURE, and an unregistered figure RAISES
-- the same shape as reach_prior_for_the_barrier_state, which exists because an untagged barrier
state was very nearly used as evidence. A figure with no provenance record cannot be reported at
all, and a figure whose record is short of any condition is reported as PROVISIONAL with the missing
condition named IN THE SAME BREATH, never as a result.

WHAT THIS CANNOT DO, said plainly: it checks that a claim about how a figure was read EXISTS and is
consistent, not that the reading was correct. It makes the gap visible; it does not close it.
"""

from __future__ import annotations

import enum
from dataclasses import dataclass, field


class HowFarItWasRead(enum.Enum):
    """How far into the source the figure was actually read."""

    #: Only the abstract. The commonest cause of a withdrawal on this line.
    ABSTRACT_ONLY = "abstract only"
    #: The full text, but located by searching for the passages that bear on the claim.
    FULL_TEXT_BY_KEYWORD = "full text, read by keyword"
    #: The whole paper, front to back.
    FULL_TEXT_WHOLE = "full text, read whole"
    #: The deposited per-case values behind the paper, not only its summary statistics.
    DEPOSITED_PER_CASE_DATA = "deposited per-case data"
    #: Quoted by another paper. The figure's own source was not opened.
    SECOND_HAND = "second-hand through a citing paper"
    #: Derived here from figures already in the store; no external source to read.
    DERIVED_IN_THIS_REPOSITORY = "derived here, no external source"


#: The depths that satisfy the gate. A keyword read passes because a claim located by its own
#: vocabulary in the body is not an abstract reading -- but it is recorded as the weaker kind, so a
#: later session can tell the two apart.
DEPTHS_THAT_PASS = frozenset({
    HowFarItWasRead.FULL_TEXT_BY_KEYWORD,
    HowFarItWasRead.FULL_TEXT_WHOLE,
    HowFarItWasRead.DEPOSITED_PER_CASE_DATA,
    HowFarItWasRead.DERIVED_IN_THIS_REPOSITORY,
})


@dataclass(frozen=True)
class Provenance:
    """What has to be true of a figure before it may be reported as a result."""

    #: The figure, in words, as it would appear in a report.
    figure: str
    #: Where it came from: a PubMed id and DOI, or a commit on this branch.
    source: str
    how_far_it_was_read: HowFarItWasRead
    #: Which end of its range this value sits at, or why the question does not arise.
    which_end_of_its_range: str
    #: The state it was measured in -- species, barrier state, parent or induced cell, in vivo or in
    #: dish. Never blank: where it does not arise, say why.
    which_state_it_was_measured_in: str
    #: The function in the computation path that reads it from the store.
    read_from_the_store_by: str
    #: The guards that would fail if it were wrong, and whether they have been run.
    guards: tuple = field(default_factory=tuple)
    guards_have_been_run: bool = False

    def what_is_missing(self) -> tuple:
        """The conditions this figure does not meet. Empty means it may be reported as a result."""
        missing = []
        if self.how_far_it_was_read not in DEPTHS_THAT_PASS:
            missing.append(f"read only {self.how_far_it_was_read.value}")
        if not self.which_end_of_its_range.strip():
            missing.append("does not say which end of its range")
        if not self.which_state_it_was_measured_in.strip():
            missing.append("does not say which state it was measured in")
        if not self.read_from_the_store_by.strip():
            missing.append("no function in the computation path reads it from the store")
        if not self.guards:
            missing.append("no guard would fail if it were wrong")
        elif not self.guards_have_been_run:
            missing.append("its guards have not been run")
        return tuple(missing)

    def may_be_reported_as_a_result(self) -> bool:
        return not self.what_is_missing()


#: Every load-bearing figure this line reported on 2027-01-02, keyed by a short name. The audit
#: reads this; a figure reported without an entry here has no provenance and the lookup raises.
THE_FIGURES_REPORTED_TONIGHT = {
    "the pump blocker's ataxia charge": Provenance(
        figure="reversible grade 3 ataxia in 7 of 23, charged 0.304 against a budget of 0.333",
        source="PubMed 16126736, DOI 10.1093/annonc/mdi396",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_WHOLE,
        which_end_of_its_range=(
            "a point estimate from one cohort, reported with its rule-of-three bound rather than as "
            "a rate; the charge uses the observed proportion, which is the unfavourable reading for "
            "the agent and the favourable one for nobody"),
        which_state_it_was_measured_in=(
            "HUMAN, phase I, adults with solid tumours, co-dosed with two cytotoxics. Transferred to "
            "the dog as a class assumption and labelled as one. No canine exposure exists."),
        read_from_the_store_by="the_pump_blocker_charged_to_the_organ_it_injures",
        guards=("test_the_pump_blocker_is_charged_to_the_brain",
                "test_the_withdrawn_stack_is_marked_where_it_is_rendered"),
        guards_have_been_run=True,
    ),
    "the half-life theorem": Provenance(
        figure="depth D = [k0 - g(1 + ln(k0/g))]/lambda; thresholds 17.7 and 31.0 days",
        source="derived on this branch; inputs are the stored growth rate and burden",
        how_far_it_was_read=HowFarItWasRead.DERIVED_IN_THIS_REPOSITORY,
        which_end_of_its_range=(
            "reported at both ends of the rate grid at once, and the thresholds quoted are at the "
            "TOP of the grid, which is the unfavourable statement"),
        which_state_it_was_measured_in=(
            "does not arise: it is arithmetic over the stored burden and growth rate, with no "
            "measured quantity of its own"),
        read_from_the_store_by="what_the_persistence_route_requires_is_a_half_life_not_a_potency",
        guards=("test_depth_is_linear_in_the_half_life_and_convex_in_the_rate",
                "test_an_agent_below_growth_reaches_nothing_at_any_half_life"),
        guards_have_been_run=True,
    ),
    "the meningeal enhancement series": Provenance(
        figure="19 of 19 dogs with CNS disease had meningeal enhancement, often remote from the mass",
        source="PubMed 25711602, DOI 10.1111/jvim.12554",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_WHOLE,
        which_end_of_its_range=(
            "a complete count, so no range; the narrowing that matters is that it was imaged AT "
            "PRESENTATION and therefore bounds presentation rather than the residual"),
        which_state_it_was_measured_in=(
            "CANINE, this disease, at presentation, before any operation. The state is the point of "
            "the finding rather than a caveat on it."),
        read_from_the_store_by=(
            "was_the_brain_refusal_derived_in_the_state_this_tumour_presents_in"),
        guards=("test_the_state_finding_widens_the_prior_rather_than_replacing_it",
                "test_the_enhancement_series_bounds_presentation_not_the_residual"),
        guards_have_been_run=True,
    ),
    "the depleting class's two reactions": Provenance(
        figure="deiminase yields citrulline; arginase yields ornithine; one third regain the "
               "recycling enzyme on progression",
        source="PubMed 36091646, DOI 10.2147/LCTT.S335117",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_WHOLE,
        which_end_of_its_range=(
            "no range: the products are chemistry, and the one-third is a reported proportion from "
            "rebiopsy quoted as such"),
        which_state_it_was_measured_in=(
            "HUMAN thoracic cancers for the rebiopsy proportion; the reactions themselves are "
            "species-independent chemistry. The macrophage refuelling finding is human and is "
            "reported as direction rather than magnitude for that reason."),
        read_from_the_store_by="which_depleting_enzyme_and_the_row_scored_for_each",
        guards=("test_the_enzyme_choice_is_a_property_of_the_agent_and_not_a_sweep",
                "test_the_deiminase_refusal_rests_on_a_measured_resistance_mechanism_not_on_the_"
                "derivation"),
        guards_have_been_run=True,
    ),
    "the glioma trial's response figures": Provenance(
        figure="stable disease in 8 of 10, no objective responses, PFS 5.2 months",
        source="PubMed 30796035, DOI 10.1158/1078-0432.CCR-18-3729",
        how_far_it_was_read=HowFarItWasRead.ABSTRACT_ONLY,
        which_end_of_its_range=(
            "I first reported the zero-response end alone. Corrected: the recorded best overall "
            "response is stable disease in 8 of 10, which is the figure to quote. AND IT CANNOT BE "
            "CLEARED FROM HERE: the record carries no PMC identifier, so no full text is reachable "
            "by this session's tools. That is a verdict on the figure rather than a task left over "
            "-- it stays PROVISIONAL unless the text is obtained another way, and no proof on this "
            "line may rest on it. It rests on nothing: the enzyme choice is carried by the product "
            "split and by the immunogenicity reason the branch already had."),
        which_state_it_was_measured_in=(
            "HUMAN recurrent high-grade glioma, selected for lacking the recycling enzyme, and "
            "GIVEN WITH PEMETREXED AND CISPLATIN -- so it bounds the combination, not the enzyme."),
        read_from_the_store_by="which_depleting_enzyme_and_the_row_scored_for_each",
        guards=("test_the_brain_trial_is_reported_as_stable_disease_and_not_as_an_absent_response",),
        guards_have_been_run=True,
    ),
    "the degrader's potency cost": Provenance(
        figure="parent 6.2 nM against degrader 51 nM in the tumour cell, 22-fold platelet selectivity",
        source="primary found: PubMed 31754664, DOI 10.1039/c9cc07217a, PMC7057339, which the "
               "review PubMed 35263486, DOI 10.1002/cbic.202100689 cited as its reference 40",
        how_far_it_was_read=HowFarItWasRead.ABSTRACT_ONLY,
        which_end_of_its_range=(
            "point values at stated assay times, 72 hours for both arms of the comparison that the "
            "figure is used for. The grade improved by exactly one step and the figure still fails "
            "the gate: second-hand to abstract-only. The primary's abstract states the QUALITATIVE "
            "claim -- increased selectivity for the dependent line over human platelets compared "
            "with conventional inhibitors -- and does not carry the two potency values or the "
            "22-fold, so those remain unread at their source. Saying the grade moved one step when "
            "it moved one step is the whole point of having the grades."),
        which_state_it_was_measured_in=(
            "IN A DISH, human leukaemia line and human platelets, no barrier of any kind. That is "
            "what makes it usable as a lower bound on the permeability penalty."),
        read_from_the_store_by="the_platelet_sparing_agent_scored_rather_than_listed",
        guards=("test_the_permeability_cost_is_measured_where_there_is_nothing_to_cross",),
        guards_have_been_run=True,
    ),
    "the platelet-sparing mechanism": Provenance(
        figure="every strategy in the class spares platelets by restricting cell permeability",
        source="PubMed 35263486, DOI 10.1002/cbic.202100689",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_BY_KEYWORD,
        which_end_of_its_range=(
            "does not arise: it is the review's own stated explanation, in its own words, not a "
            "value with a range"),
        which_state_it_was_measured_in=(
            "a statement about molecules rather than a measurement in a state. It is the mechanism "
            "the proof rests on; the numbers beside it are corroboration."),
        read_from_the_store_by="the_platelet_sparing_agent_scored_rather_than_listed",
        guards=("test_every_platelet_sparing_strategy_spares_by_restricting_permeability",
                "test_the_degrader_claim_is_withdrawn_where_it_was_made_and_not_only_where_it_was_"
                "disproved"),
        guards_have_been_run=True,
    ),
    "the degrader's own safety result": Provenance(
        figure="phase I in 20 patients: one dose-limiting toxicity in twenty, a grade 4 platelet "
               "fall resolving within 48 hours, recovery above 50,000 within four days, no "
               "bleeding, and confined to the first cycle",
        source="PubMed 41225624, DOI 10.1186/s13045-025-01753-8. A published correction to this "
               "paper exists (PubMed 42576238, DOI 10.1186/s13045-026-01837-z) and its own text is "
               "not retrievable by this session's tools, so what it changes is unknown here and no "
               "figure from the trial may be reported as settled until it is read.",
        how_far_it_was_read=HowFarItWasRead.ABSTRACT_ONLY,
        which_end_of_its_range=(
            "REPLACED IN PLACE, and the replacement is the defect rather than the fix: an "
            "abstract-only MOUSE result was registered here while this branch already held the "
            "first-in-human trial of the same molecule, in core/metabolic.py, with its dose range, "
            "its schedule, its single dose-limiting toxicity and its recovery times. The branch was "
            "not searched before the figure was registered, which is the order-of-work rule failing "
            "on the very file that states it. The figures are counts and recovery times, so no "
            "range; the platelet nadir spans 24,000 to 297,000 and the low end is the one quoted."),
        which_state_it_was_measured_in=(
            "HUMAN, relapsed or refractory solid tumours, intravenous twice weekly. Nothing canine "
            "and nothing in brain, which is why moving from mouse to human changes the harm side of "
            "this row and changes nothing on the reach side."),
        read_from_the_store_by="the_platelet_sparing_agent_scored_rather_than_listed",
        guards=("test_the_candidate_leaves_the_forward_list_for_a_scientific_reason_not_a_missing_"
                "number",
                "test_the_degrader_safety_entry_is_the_human_trial_the_branch_already_held"),
        guards_have_been_run=True,
    ),
    "the substrate recycling review": Provenance(
        figure="constitutive recycling in neurons, an astrocyte store, inducible by inflammation",
        source="PubMed 11275358, DOI 10.1016/s0301-0082(00)00056-3",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_BY_KEYWORD,
        which_end_of_its_range=(
            "the share it feeds is SWEPT 0.30 to 1.00 with its mass weighted upward, and the verdict "
            "is reported at both ends at once"),
        which_state_it_was_measured_in=(
            "RODENT brain, normal, reviewed rather than measured here -- labelled a review in the "
            "function that reads it."),
        read_from_the_store_by="the_resupply_rate_derived_and_swept",
        guards=("test_the_resupply_derivation_runs_against_the_barrier_finding",
                "test_the_weighted_prior_is_not_reported_as_a_measurement"),
        guards_have_been_run=True,
    ),
    "the access multiplier": Provenance(
        figure="5.93-fold for carboplatin (95% bracket 1.98-17.76) and 3.76-fold for nab-paclitaxel "
               "(1.32-10.55), paired sonicated against non-sonicated brain in the same patient",
        source="PRIMARY OPENED: PubMed 37142373, DOI 10.1016/S1470-2045(23)00112-2, PMC10256454. "
               "The branch held this figure from the later PubMed 38396134, DOI "
               "10.1038/s41467-024-45818-7, which quotes the point estimate and cites this one.",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_WHOLE,
        which_end_of_its_range=(
            "BOTH ENDS, and the correction is that this line recorded it as having NO dispersion at "
            "all. The primary reports 95% intervals on both arms of both drugs. The brackets above "
            "are conservative -- opposite corners of two intervals treated as independent, where "
            "the measurements are paired -- so a published paired ratio would be tighter. The "
            "admissible transfer is the LOWER of the two drugs, nab-paclitaxel, because it is the "
            "one matching the senolytic's size, protein binding and efflux liability."),
        which_state_it_was_measured_in=(
            "HUMAN, recurrent glioblastoma, NON-ENHANCING peritumoural tissue sampled at operation, "
            "sonicated against non-sonicated in the same brain. Non-enhancing means an intact "
            "barrier on imaging, so the state matches an occult residual and the pairing controls "
            "for the patient. The transfer that remains is across DRUG and SPECIES, not across "
            "barrier state."),
        read_from_the_store_by="the_access_multipliers_provenance_censused",
        guards=("test_the_access_multiplier_has_a_published_interval_and_the_no_dispersion_claim_is_"
                "withdrawn",
                "test_the_transferred_multiplier_is_the_drug_that_matches_not_the_one_that_was_"
                "quoted"),
        guards_have_been_run=True,
    ),
    "the suppression at the site is a phenotype not a function": Provenance(
        figure="tumour-resident effectors in human brain tumours carry REDUCED surface NKp30, NKG2D, "
               "DNAM-1, CD2 and tetherin and RAISED CD9, against matched blood; and several of these "
               "suppressive pathways are constitutive in non-tumour-bearing brain",
        source="PubMed 31784984, DOI 10.1111/cei.13403, PMC7066386",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_WHOLE,
        which_end_of_its_range=(
            "NEITHER END, BECAUSE IT IS NOT A RATE. It is a set of receptor-level comparisons with no "
            "killing measured by those cells, which is exactly why this row has a threshold and no "
            "estimate. Reporting it as a magnitude would be the error."),
        which_state_it_was_measured_in=(
            "HUMAN, resected glioblastoma tissue against matched peripheral blood, flow cytometry on "
            "freshly dissociated tumour. The load-bearing half for this line is the NORMAL-BRAIN "
            "panel: resident macrophages in tissue WITHOUT tumour express the checkpoint molecules, "
            "their ligands and the suppressive cytokines, so the state that matters is the healthy "
            "compartment and not the tumour bulk."),
        read_from_the_store_by="what_loss_of_function_at_arrival_would_break_the_door",
        guards=("test_the_function_at_arrival_threshold_is_recomputed_and_stated_as_a_bar",
                "test_the_suppression_evidence_is_labelled_phenotype_not_function"),
        guards_have_been_run=True,
    ),
    "the cost of one inhibitory pathway to a tumour-resident effector": Provenance(
        figure="43% +/- 1.0 of targets killed with the receptor blocked against 22% +/- 2.6 without, "
               "at 10:1 over four hours by effectors freshly taken from resected tumour (p=0.002); "
               "degranulation 42->58% and 30->45% on two target lines",
        source="PubMed 33158916, DOI 10.1136/jitc-2020-001355, PMC7651745",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_BY_KEYWORD,
        which_end_of_its_range=(
            "BOTH, AND THE READING THAT MATTERS IS THE CONTROL ARM RATHER THAN THE EFFECT. The "
            "relief is about two-fold; the figure this row needs is that the UNRELIEVED cells were "
            "already killing 22 per cent, so suppression had not taken their function away."),
        which_state_it_was_measured_in=(
            "HUMAN AND CANINE soft-tissue sarcoma, effectors taken from freshly resected tumour and "
            "from dogs on inhaled IL-15. NOT BRAIN -- so it bounds suppression BY A TUMOUR and not "
            "by this organ, whose suppression is constitutive, and the organ is the harder case. "
            "Admitted as a CEILING on how much function suppression takes, refused as a value."),
        read_from_the_store_by="what_loss_of_function_at_arrival_would_break_the_door",
        guards=("test_the_retained_function_bound_is_labelled_a_transfer_and_read_at_the_control_arm",),
        guards_have_been_run=True,
    ),
    "the platelet clearance mechanism": Provenance(
        figure="platelet loss is an apoptosis-like change distinct from activation, causing "
               "clearance by the reticuloendothelial system, primarily the liver",
        source="PubMed 17205078, DOI 10.1038/sj.cdd.4402081 -- already on this branch, in "
               "core/metabolic.py, before tonight",
        how_far_it_was_read=HowFarItWasRead.FULL_TEXT_WHOLE,
        which_end_of_its_range=(
            "the share it feeds is SWEPT 0.50 to 1.00, because the paper says 'primarily' the liver "
            "and gives no partition; the verdict is computed at both ends at once and holds at both"),
        which_state_it_was_measured_in=(
            "CANINE, in vivo, with indium-labelled platelets and whole-body imaging -- the "
            "best-provenanced figure anywhere in this construct class and it is in the right "
            "species. The agent is the PARENT compound, not the degrader, so it bounds the mechanism "
            "of the harm and not the degrader's magnitude."),
        read_from_the_store_by="the_platelet_clearance_route_scored_as_a_transfer",
        guards=("test_the_platelet_harm_has_two_steps_and_only_the_first_is_the_drugs_mechanism",
                "test_the_clearance_relief_holds_at_the_unfavourable_corner_of_both_ranges"),
        guards_have_been_run=True,
    ),
    "the engulfment agent's depletion share": Provenance(
        figure="0.30 to 0.90 of the clearing cell removed",
        source="CLASS TRANSFER from liposomal macrophage depletion, labelled as a transfer; no "
               "measurement of this combination exists in any species, which core/metabolic.py "
               "already recorded before tonight",
        how_far_it_was_read=HowFarItWasRead.DERIVED_IN_THIS_REPOSITORY,
        which_end_of_its_range=(
            "swept end to end, and the conclusion is read at the unfavourable corner of this range "
            "and of the clearance share at once, where it still holds"),
        which_state_it_was_measured_in=(
            "not measured in any state for this combination. That is why it is a labelled transfer "
            "and why the row it serves moves to UNRESOLVABLE rather than to CLOSED."),
        read_from_the_store_by="the_platelet_clearance_route_scored_as_a_transfer",
        guards=("test_the_clearance_route_is_labelled_a_transfer_and_not_a_measurement",
                "test_the_clearance_route_does_not_close_the_row_it_serves"),
        guards_have_been_run=True,
    ),
    "the twelve per cent factor": Provenance(
        figure="one factor of 1.119 on reach times multiplier",
        source="derived on this branch from the stored access multiplier and reach prior",
        how_far_it_was_read=HowFarItWasRead.DERIVED_IN_THIS_REPOSITORY,
        which_end_of_its_range=(
            "computed at the TOP of the reach prior, the favourable end, and said to be so -- at any "
            "other point in the prior the shortfall is larger"),
        which_state_it_was_measured_in=(
            "its inputs' states are the point of the finding: the multiplier is a single "
            "TRANSFERRED human figure with no dispersion, the reach ceiling is a bounded prior and "
            "not a measurement. That is why the factor is unresolvable."),
        read_from_the_store_by="the_twelve_per_cent_gap_as_an_inequality",
        guards=("test_the_twelve_per_cent_is_one_factor_payable_on_either_side_of_a_product",
                "test_the_gap_is_reported_as_below_the_resolution_of_its_inputs_and_not_as_a_near_"
                "miss"),
        guards_have_been_run=True,
    ),
}


def provenance_of(figure_name: str) -> Provenance:
    """Raise on a figure with no provenance record, rather than fall through to a default.

    One unregistered figure is exactly how a withdrawal happens: it is reported because nothing
    stopped it. A lookup keyed by an unknown name must raise -- this line's standing rule.
    """
    try:
        return THE_FIGURES_REPORTED_TONIGHT[figure_name]
    except KeyError:
        raise KeyError(
            f"{figure_name!r} has no provenance record, so it may not be reported at all. "
            f"Register it in THE_FIGURES_REPORTED_TONIGHT with how far its source was read, which "
            f"end of its range it sits at, which state it was measured in, the function that reads "
            f"it from the store, and the guards that would fail if it were wrong. "
            f"Registered: {sorted(THE_FIGURES_REPORTED_TONIGHT)}") from None


def the_gate_run_over_everything_standing() -> dict:
    """Which of tonight's figures may be reported as results and which only as provisional."""
    passing, provisional = {}, {}
    for name, prov in THE_FIGURES_REPORTED_TONIGHT.items():
        missing = prov.what_is_missing()
        (passing if not missing else provisional)[name] = (
            prov.how_far_it_was_read.value if not missing else list(missing))
    return {
        "THE_GATE": (
            "A figure may be reported as a result only if its source was read past the abstract and "
            "not second-hand, it says which end of its range it sits at and which state it was "
            "measured in, a function in the computation path reads it from the store, and the "
            "guards that would fail if it were wrong have been run. Any figure short of one of "
            "those is reported as PROVISIONAL with the missing condition named in the same message."),
        "WHY_IT_IS_A_LOOKUP_AND_NOT_A_HABIT": (
            "Wes's point is that care has not worked: every withdrawal tonight had one of three "
            "causes this project already forbids in writing. A rule that is followed by remembering "
            "is a rule that fails under load. provenance_of RAISES on an unregistered figure, the "
            "same shape as the barrier-state lookup, which exists for the same reason."),
        "may_be_reported_as_a_result": passing,
        "*** PROVISIONAL, WITH WHAT IS MISSING ***": provisional,
        "HOW_MANY": {"as results": len(passing), "provisional": len(provisional)},
        "THE_TWO_THAT_FAIL_AND_WHAT_FOLLOWS": (
            "The glioma trial's response figures and the degrader's own safety result were read "
            "ABSTRACT ONLY, and the degrader's potency cost is SECOND-HAND through the review that "
            "quotes it. *** THE PROOF DOES NOT REST ON ANY OF THE THREE. It rests on the review's "
            "own stated mechanism, read in its own words: the class buys platelet safety by "
            "restricting cell permeability. The numbers are corroboration and are now labelled as "
            "such rather than load-bearing. The spleen line caught the first of these by checking my "
            "relay against the source, which is the check this gate automates. ***"),
        "WHAT_THIS_GATE_CANNOT_DO": (
            "It checks that a claim about how a figure was read exists and is consistent, NOT that "
            "the reading was right. It cannot catch a figure read in full and misunderstood, and it "
            "cannot catch a figure whose record is optimistic about its own depth. IT MAKES THE GAP "
            "VISIBLE; IT DOES NOT CLOSE IT. Reported as a floor, never as a ceiling."),
    }

# ------------------------------------------------- what a per-figure gate cannot catch

#: Relayed from the spleen line, which found it the hard way: a correction it had made within the
#: hour turned out to be wrong because a quantity TWO LEVELS BENEATH IT had never been opened. Every
#: figure inside the correction passed its own checks. What failed was the ORDER OF WORK.
THE_ORDER_OF_WORK_RULE = (
    "Before re-grading any conclusion, list the inputs it is computed from and confirm each has been "
    "read at its source IN THIS PASS. If one has not, the output is PROVISIONAL even where every "
    "figure in it is individually sound.")

#: Whether each conclusion re-graded tonight had its inputs audited BEFORE it was re-graded.
CONCLUSIONS_REGRADED_TONIGHT = {
    "the pump blocker's stack withdrawn on harm": (
        True,
        "The ledger and the catalogue were both read before the charge was computed, which is how "
        "the multiplicative cost was found to have no term at all. Inputs first."),
    "the resupply rate derived and swept": (
        True,
        "The barrier finding was re-opened before the derivation ran, which is what overturned my "
        "own carried-over permeability argument. Inputs first, and it paid."),
    "nothing admissible covers the twelve per cent factor": (
        False,
        "*** THIS ONE FAILED THE ORDER-OF-WORK RULE AND THE CONCLUSION IS NARROWED. I enumerated the "
        "platelet-sparing CONSTRUCT class and concluded nothing admissible covers the factor, "
        "without first auditing what this branch already held about the platelet cap. It holds a "
        "route I did not list: core/metabolic.py records that two candidates on this row DEPLETE THE "
        "RETICULOENDOTHELIAL CELL, which is the cell that clears platelets, so depleting it would be "
        "expected to REDUCE the platelet harm -- raising the tolerated dose WITHOUT TOUCHING "
        "PERMEABILITY, which is exactly what I said only a degrader could do and then proved a "
        "degrader cannot. It is recorded there as a DIRECTION ONLY with no measurement in any "
        "species, so it cannot be credited with a factor and the row does not close on it. But the "
        "conclusion must read: NOTHING IN THE PLATELET-SPARING CONSTRUCT CLASS COVERS IT, and one "
        "uncredited direction already on this branch would raise the cap at no permeability cost. "
        "THE PROOF OVER THE CONSTRUCT CLASS STANDS; THE WORD 'NOTHING' DID NOT. ***"),
    "the enzyme choice decides the starvation row": (
        True,
        "The branch's own prior was read first, which is how the entry was found to be generic over "
        "a class in which an agent-level split exists."),
}

#: Papers behind tonight's figures and what the corrections check returned. NOTE THE DISAGREEMENT,
#: recorded rather than resolved: the spleen line reports that its lookup exposes no corrections
#: field at all. In THIS session get_article_metadata DOES return a notices field, and it returned a
#: correction for one paper below, so the field exists here. Neither session's tooling bounds the
#: other's, and the weaker claim is the one to carry.
CORRECTIONS_SWEEP = {
    # Swept 2027-01-02 with the function-at-arrival work. A null bounds nothing: see the grade note
    # below. The canine cytokine paper (34103211) has no PMC id and is registered nowhere, because
    # nothing is reported from it beyond a direction already stated in its own abstract.
    "31784984": None,
    "33158916": None,
    "35680383": None,
    "16126736": None,
    "25711602": None,
    "11275358": None,
    "35353498": None,
    "17917377": None,
    "30796035": None,
    "36091646": None,
    "35263486": None,
    "32332723": None,
    "17205078": None,
    "37142373": None,
    "38396134": None,
    "31754664": None,
    "35466524": None,
    "41225624": (
        "CORRECTION PUBLISHED, J Hematol Oncol 2026;19(1):54, PMID 42576238, DOI "
        "10.1186/s13045-026-01837-z, its own text not retrievable here. THIS IS THE SWEEP'S FIRST "
        "HIT ON A PAPER THE BRANCH ACTUALLY USES: the figure resting on it is the degrader's safety "
        "result, and it is the reason that figure stays provisional even though it was upgraded "
        "from a mouse abstract to a human trial tonight. A better paper is not the same as a "
        "cleared figure."),
    "29422017": "correction published, BMC Cancer 2018;18(1):268, PMID 29519248",
    "the macrophage-resistance paper, never looked up here":
        "PUBLISHED ERRATUM, Pharmacol Rep 2023;75(3):753, PMID 37195562, text not retrievable",
}


def the_order_of_work_checked() -> dict:
    """The defect a per-figure gate passes every time, because each input is individually sound."""
    failed = {k: v[1] for k, v in CONCLUSIONS_REGRADED_TONIGHT.items() if not v[0]}
    hits = {k: v for k, v in CORRECTIONS_SWEEP.items() if v}
    return {
        "THE_RULE": THE_ORDER_OF_WORK_RULE,
        "WHY_THE_PER_FIGURE_GATE_CANNOT_CATCH_IT": (
            "Because it is not a figure defect. Every input can pass its own five conditions and the "
            "conclusion still be wrong, since the fault is that the conclusion was re-graded before "
            "the things beneath it were opened. A gate reading figures one at a time sees nothing "
            "wrong. SO THE GATE NEEDED A SECOND HALF AND THIS IS IT."),
        "conclusions_re_graded_tonight":
            {k: ("inputs audited first" if v[0] else "INPUTS NOT AUDITED FIRST")
             for k, v in CONCLUSIONS_REGRADED_TONIGHT.items()},
        "*** WHICH FAILED AND WHAT IT COST ***": failed,
        "WHY_A_CONFIDENT_CORRECTION_IS_WORSE_THAN_THE_ERROR": (
            "The spleen line's words and they are right: a correction that has to be corrected again "
            "is worse for the reader than the original error, because it spends their trust twice. "
            "That is the pattern Wes objected to across all three lines, and it is why the narrowing "
            "above is recorded here rather than relayed as a fresh result."),
        "papers_carrying_a_published_correction": hits,
        "*** THE HIT THAT MATTERS, AND IT WAS FOUND BY ANOTHER LINE SWEEPING ITS OWN CITATIONS ***": (
            "The macrophage-resistance paper -- the source of my finding that ASS1-EXPRESSING "
            "MACROPHAGES are upregulated in relapsing tumours, which I called the wrong direction "
            "for this site -- CARRIES A PUBLISHED ERRATUM. Its text is not retrievable, so per the "
            "rule that came with this check THAT PAPER IS RECORDED AS UNREAD RATHER THAN REVIEWED, "
            "and the macrophage finding is downgraded from a direction worth reporting to a pointer "
            "needing the corrected paper. Nothing numerical moves, because it was never scored."),
        "*** AND THE SHARPER LESSON, WHICH NEITHER LINE HAD STATED ***": (
            "MY OWN SWEEP MISSED IT, and not because the field was absent. It missed because I never "
            "looked that paper up: I took it SECOND-HAND through a review that cited it. A "
            "corrections sweep can only cover the papers you opened, SO EVERY SECOND-HAND CITATION "
            "IS INVISIBLE TO IT BY CONSTRUCTION. The two defects compound -- reading a figure "
            "second-hand also hides whether its source still stands -- which is a further reason the "
            "gate refuses a second-hand figure outright rather than discounting it."),
        "HOW_FAR_THE_SWEEP_REACHES_AND_NOT_ONE_STEP_FURTHER": (
            "SWEPT, NOT CLEARED. A null bounds nothing here: the spleen line demonstrated a false "
            "positive from an author-surname search, and a correction indexed without the original "
            "author, a retraction typed as something other than an erratum, or an expression of "
            "concern would all be missed. Recorded with that grade so it cannot be read as clean "
            "later."),
        "WHAT_THIS_HALF_STILL_CANNOT_DO": (
            "It records whether the inputs were audited, which is my own claim about my own process. "
            "It cannot tell a thorough audit from a cursory one, and it does not reach the level "
            "beneath the inputs. The spleen line's failure was two levels down; this check sees one."),
    }

#: Relayed from the spleen line, which lost a figure four of its modules carried: an anchor quoted as
#: a median percentage was the OTHER column of the authors' deposited per-case data, a raw count of
#: positive nuclei in an optical field. The tell was available without opening the data -- that
#: column reaches 148 and a percentage cannot -- and every guard it had compared one module against
#: another holding the same wrong literal. The check: for each load-bearing figure, ask whether its
#: paper deposited per-case data, and read the values rather than the summary.
WHETHER_EACH_PASSING_FIGURE_HAS_PER_CASE_DATA_TO_READ = {
    "the pump blocker's ataxia charge":
        "NO DEPOSIT FINDABLE. Phase I, 2005, before deposit norms; the figure is a COUNT OUT OF A "
        "COUNT (7 of 23) stated in the text, not a summary statistic over a cohort, so there is no "
        "second column for it to be the wrong one of.",
    "the meningeal enhancement series":
        "NO DEPOSIT FINDABLE, and the figure is 19 of 19 -- a complete count, read whole. The shape "
        "the spleen line's defect needs is a MEDIAN OVER A COHORT, which this is not.",
    "the platelet clearance mechanism":
        "NO DEPOSIT FINDABLE, 2007. What is taken from it is a MECHANISM in the authors' own words, "
        "not a value; the only number this line draws from it is the word 'primarily', which is "
        "swept 0.50 to 1.00 precisely because the paper gives no partition.",
    "the depleting class's two reactions":
        "NOT APPLICABLE: a review. Its rebiopsy proportion is quoted as the review states it and is "
        "labelled second-hand in the function that reads it.",
    "the platelet-sparing mechanism":
        "NOT APPLICABLE: a review, and what is taken is its own stated explanation in its own words.",
    "the substrate recycling review":
        "NOT APPLICABLE: a review, labelled as one where it is read.",
    "the access multiplier":
        "SOURCE DATA FILE EXISTS for the citing paper (PubMed 38396134) but the figure belongs to "
        "the PRIMARY (PubMed 37142373), whose per-case concentrations are not reachable from here. "
        "*** AND THIS IS THE CASE THE SPLEEN LINE'S CHECK WAS FOR: the figure is a RATIO OF TWO "
        "COHORT MEANS, exactly the shape a deposited table can disagree with, and it is the one "
        "number two rows turn on. The summary DOES carry its own 95% intervals, which is more than "
        "the spleen line's anchor had, but the per-case values are still unread. ***",
    "the suppression at the site is a phenotype not a function":
        "NO DEPOSIT FOUND, and the defect this check is for cannot occur here: the figure is a set "
        "of paired receptor-level comparisons rather than a summary statistic over a cohort, so "
        "there is no second column to be the wrong one of. Swept, not cleared.",
    "the cost of one inhibitory pathway to a tumour-resident effector":
        "NO DEPOSIT FOUND, AND THIS ONE DOES FIT THE SHAPE -- a pair of cohort means with standard "
        "errors, from three surgical specimens, which is exactly what a deposited per-case table "
        "can disagree with. The paper states replicate counts per patient in its figure legends and "
        "deposits no per-case values reachable here. SWEPT, NOT CLEARED, and it is the weaker of "
        "the two new figures for that reason as well as for being a cross-compartment transfer.",
    "the half-life theorem": "DERIVED HERE. No external figure to check.",
    "the engulfment agent's depletion share": "DERIVED HERE, a labelled class transfer, swept.",
    "the twelve per cent factor": "DERIVED HERE from two stored figures, both registered above.",
}


def the_deposited_data_check_run_over_the_passing_figures() -> dict:
    """Swept, not cleared -- and the reason this line is less exposed is structural, not luck."""
    registered = set(THE_FIGURES_REPORTED_TONIGHT)
    passing = {n for n in registered
               if THE_FIGURES_REPORTED_TONIGHT[n].may_be_reported_as_a_result()}
    covered = set(WHETHER_EACH_PASSING_FIGURE_HAS_PER_CASE_DATA_TO_READ)
    hits = [n for n, v in WHETHER_EACH_PASSING_FIGURE_HAS_PER_CASE_DATA_TO_READ.items()
            if v.startswith("DEPOSIT FOUND")]
    return {
        "THE_CHECK": (
            "For each figure that passes the gate, ask whether its paper deposited per-case data "
            "and read the values rather than the summary. Deposited data under an open licence is a "
            "PRIMARY SOURCE and is faster to read than any new search."),
        "every_passing_figure_is_covered": passing <= covered,
        "number_checked": len(covered),
        "figures_where_a_deposit_was_found": hits,
        "*** WHY THIS LINE IS LESS EXPOSED, AND IT IS STRUCTURAL RATHER THAN LUCK ***": (
            "The defect needs a figure that is a SUMMARY STATISTIC OVER A COHORT, because that is "
            "the shape a deposited table can disagree with. Four of the nine are derived here and "
            "three more are a review's own words. The two clinical papers contribute a COUNT OUT OF "
            "A COUNT (7 of 23) and a COMPLETE COUNT (19 of 19), neither of which has a second column "
            "it could be the wrong one of. SO THE CHECK RETURNS NOTHING HERE FOR THE SAME REASON "
            "THE PERCENTAGE-ABOVE-100 SWEEP DID: this line's figures are mostly not of the kind that "
            "defect attacks. THAT IS A FACT ABOUT THE FIGURES, NOT A CLEAN BILL."),
        "WHAT_IT_CANNOT_DO": (
            "SWEPT, NOT CLEARED. 'No deposit findable' is a statement about what a search returned, "
            "and a supplementary table behind a paywall, a repository entry indexed under another "
            "author, or data deposited after publication would all be missed. A null bounds nothing. "
            "And it reaches only the NINE PASSING FIGURES: the three provisional ones are not "
            "checked, because a figure that may not be reported cannot be wrong in a way that "
            "matters yet."),
    }


def does_any_passing_figure_rest_on_a_failing_one() -> dict:
    """Relayed check: a grade does not propagate along the arithmetic that produced a figure.

    Census of which consumers read a passing and a failing figure at once, because a derived quantity
    inherits the WORST grade among its inputs and nothing here enforced that.
    """
    passing, failing = {}, {}
    for name, p in THE_FIGURES_REPORTED_TONIGHT.items():
        consumers = p.read_from_the_store_by
        consumers = consumers if isinstance(consumers, tuple) else (consumers,)
        (passing if p.how_far_it_was_read in DEPTHS_THAT_PASS else failing)[name] = consumers
    shared = {}
    for fname, fcons in failing.items():
        for pname, pcons in passing.items():
            both = set(fcons) & set(pcons)
            for one in both:
                shared.setdefault(one, {"passing": set(), "failing": set()})
                shared[one]["passing"].add(pname)
                shared[one]["failing"].add(fname)
    return {
        "counts": {"passing": len(passing), "failing_or_provisional": len(failing)},
        "consumers_reading_both_a_passing_and_a_failing_figure": {
            k: {"passing": sorted(v["passing"]), "failing": sorted(v["failing"])}
            for k, v in sorted(shared.items())},
        "*** THE RULE THIS BRANCH HAD IN PROSE AND NOT IN FORCE ***": (
            "A DERIVED QUANTITY INHERITS THE WORST GRADE AMONG ITS INPUTS. Sharing a consumer is not "
            "by itself a defect -- a function may read a failing figure and decline to rest on it, "
            "which both consumers below claim in their own text. The defect is a computed clause "
            "inside such a function that reads as an independent argument. One was found and marked "
            "at the point where it is rendered: the degrader's potency-loss clause, computed from "
            "two abstract-only values and phrased as though it settled the row by itself."),
        "*** AND THE SAME CHECK ON A SWEEP RATHER THAN A GRADE ***": (
            "The companion defect is a corner assembled from two sources at once. THIS LINE HAD ONE, "
            "IN THIS PASS'S OWN HEADLINE: an effector-to-target ratio stored as 'the ratio at which "
            "deep lysis was measured' was divided into one and then compared with a serial killing "
            "rate from a different experiment, which compares the same capacity against itself. "
            "Recomputed from a single experiment the headroom falls from 47-475 fold to 6.3-15.7 and "
            "the boundary from 187-fold to 24.7. SEE the_verdicts_as_theorems."
            "the_headroom_recomputed_from_one_source_rather_than_two."),
        "what_to_run_after_any_new_figure": (
            "Both halves, because they catch different things: this census for grades, and for every "
            "swept or paired quantity ask whether its factors came from ONE experiment. A pairing of "
            "two sources is worst where one of them is not a free parameter but an outcome."),
    }

