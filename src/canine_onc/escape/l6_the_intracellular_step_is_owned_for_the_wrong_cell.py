"""L6, binding stratum: the intracellular step at the nerve is owned for the wrong cell.

Report 229. Follows report 227 (a protein tracer is not a solute) and report 228 (no dog
failed only in the nerve).

Report 227 found that the ``(peripheral nerve, from blood, solute partition/diffusion)``
cell of L6's access table had been typed ``NOT_REACHED`` on an intravenous *protein*
tracer, retyped it, and reported that the route was priceable for the first time. The
enrichment it reported was ``K_p,uu,SN`` ~ 4.4 (PMID 38331886): the unbound
interstitial-to-plasma ratio at the sciatic nerve, which says the blood-nerve barrier
actively pumps a taxane *in*.

Report 227 also recorded two numbers from the same source -- 0.55 for paclitaxel and 0.41
for vincristine -- as label-ambiguous between the tissue and the intracellular ratio, and
declined to use them. It stated that only the source's figures or a correction from its
authors could resolve the ambiguity.

That statement was wrong, and this report withdraws it. The source resolves the ambiguity
itself, in prose, one paragraph earlier: "the entry of these two drugs into SN parenchymal
cells was limited, reflected by K_p,uu,cell,SN < 1". The label is applied explicitly, to
the sciatic nerve, with no figure transcription. **0.55 and 0.41 are the INTRACELLULAR
ratios.** Report 227 had the full text in hand and did not read far enough.

Resolving it runs against the route, in two ways.

First, the enrichment a tubulin agent actually gets at the nerve is the *product* of the
two steps, because tubulin is intracellular: 4.4 x 0.55 ~ 2.4, not 4.4. Report 227 priced
the interstitial step alone. At the dorsal root ganglion the same product is 4.4 x 1.4 ~
6.2, so the two PNS sites are not interchangeable either.

Second, and decisively, ``K_p,uu,cell,SN`` was measured on **nerve parenchymal cells**.
The source attributes the SN/DRG/brain spread to beta-tubulin expression levels in neural
tissue. The target of a lymphoma arm in the endoneurium is an **infiltrating lymphoma
cell**, whose tubulin content and transporter complement have nothing to do with a Schwann
cell's. Using 0.55 to price a lymphoma arm is a transfer across *cell type* -- the eighth
member of the transfer-class family (endpoint 193, arm 197, regimen 205, quantity 207,
molecule 208, compartment 209, objection 213, cell type here). Report 227 demonstrated
molecule-class transfer on a cell that *types* a route; this is cell-type-class transfer
on the quantity that would *price* one.

A third finding falls out of the same reading and is independent of both. The source
states that "active efflux dominated the transport of vincristine ... at the BDB and BNB",
and gives ``K_p,uu,cell,SN`` = 0.41 for it. **The vinca in the CHOP backbone is
efflux-dominated at the blood-nerve barrier and excluded from nerve parenchymal cells.**
That is a named mechanism for why the canine lymphoma backbone's own microtubule arm does
not serve this stratum, and it is a statement about the *arm*, not the anatomy -- it does
not make the stratum a sanctuary and it does not open the route. It does say that the
right microtubule agent to price here is the influx-dominated one, not the one already in
the protocol.

This report also answers report 228's limit 5. Reports 122 and 123 ground the
*intraparenchymal* stratum's clearance evidence, and report 228 flagged that they might
carry the same necropsy-ascertainment weakness it found in the nerve stratum's. They do
not: they are prospective murine orthotopic *experiments* in which every arm reached
morbidity -- a measured finite median under a planned endpoint, which report 034's rule
refuses on its own terms -- not a case series conditioned on death. The weakness does not
transfer. That is a negative check and it is recorded as one.

Nothing here closes L6. The solute route report 227 made priceable is still unpriced, and
now for a *named* reason rather than for want of a kill rate: the intracellular step at the
nerve is owned only for nerve parenchymal cells, and the quantity a lymphoma arm needs --
an intracellular unbound ratio in a lymphoma cell in the endoneurium -- is owned in no
species.

Source credit: PMID 38331886 (Hu et al., Fluids Barriers CNS 21(1):13, 2024), read in
full. Reports 122, 123, 227 and 228 of this repository.

Assumptions and limits are enumerated in
:func:`what_the_resolved_ambiguity_does_not_establish`.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_a_protein_tracer_is_not_a_solute import (
    RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "PACLITAXEL_KPUU_CELL_BRAIN",
    "PACLITAXEL_KPUU_CELL_DRG",
    "PACLITAXEL_KPUU_CELL_SN",
    "THE_AMBIGUITY_WAS_RESOLVED_ONE_PARAGRAPH_AWAY",
    "THE_BACKBONE_VINCA_IS_EFFLUX_DOMINATED_AT_THE_NERVE",
    "THE_EIGHTH_TRANSFER_CLASS",
    "TRANSFER_CLASS_FAMILY",
    "VINCRISTINE_KPUU_CELL_BRAIN",
    "VINCRISTINE_KPUU_CELL_DRG",
    "VINCRISTINE_KPUU_CELL_SN",
    "decide_intracellular_step",
    "the_ambiguity_report_227_declined_to_resolve",
    "the_backbone_vinca_is_the_wrong_microtubule_agent",
    "the_composite_enrichment_at_the_nerve",
    "the_eighth_transfer_class",
    "the_intracellular_step_claim",
    "the_intracellular_step_is_owned_for_the_wrong_cell",
    "what_report_228s_limit_5_asked",
    "what_the_resolved_ambiguity_does_not_establish",
]

# PMID 38331886, read in full. Unbound intracellular-to-unbound-interstitial ratios
# (K_p,uu,cell) in rat. The source states them in prose in its discussion and labels the
# sciatic-nerve pair explicitly as K_p,uu,cell,SN < 1 in its results, which is what settles
# the reading report 227 called ambiguous. Measured on PARENCHYMAL cells of each tissue --
# the source attributes the spread to beta-tubulin expression levels in neural tissue --
# NOT on infiltrating lymphoid cells.
PACLITAXEL_KPUU_CELL_SN: float = 0.55
VINCRISTINE_KPUU_CELL_SN: float = 0.41
PACLITAXEL_KPUU_CELL_DRG: float = 1.4
VINCRISTINE_KPUU_CELL_DRG: float = 2.0
PACLITAXEL_KPUU_CELL_BRAIN: float = 11.0
VINCRISTINE_KPUU_CELL_BRAIN: float = 49.0

THE_AMBIGUITY_WAS_RESOLVED_ONE_PARAGRAPH_AWAY: str = (
    "Report 227 recorded 0.55 and 0.41 as label-ambiguous and stated that only the "
    "source's figures or a correction from its authors could settle it. That statement is "
    "WITHDRAWN. The same paper settles it in prose, in its results, one paragraph before "
    "the sentence report 227 quoted: 'the entry of these two drugs into SN parenchymal "
    "cells was limited, reflected by K_p,uu,cell,SN < 1'. The label is explicit, the "
    "tissue is named, and no figure is transcribed. Report 227 had the full text and did "
    "not read far enough. The declared resolution condition was wrong, not the caution"
)

THE_BACKBONE_VINCA_IS_EFFLUX_DOMINATED_AT_THE_NERVE: str = (
    "The source states that active efflux dominated the transport of vincristine at the "
    "blood-DRG and blood-nerve barriers, and gives K_p,uu,cell,SN = 0.41. Vincristine is "
    "in the CHOP backbone this programme prices. So the backbone's own microtubule arm is "
    "pumped OUT at the barrier and excluded from nerve parenchymal cells -- a named "
    "mechanism for why that arm does not serve this stratum. It is a statement about the "
    "ARM and not the anatomy: it neither makes the stratum a sanctuary nor opens the "
    "route. What it does say is that the microtubule agent worth pricing here is the "
    "influx-dominated one, which is not the one already in the protocol"
)

TRANSFER_CLASS_FAMILY: tuple[str, ...] = (
    "endpoint-class (report 193)",
    "arm-class (report 197)",
    "regimen-class (report 205)",
    "quantity-class (report 207)",
    "molecule-class (report 208)",
    "compartment-class (report 209)",
    "objection-class (report 213)",
    "cell-type-class (report 229, here)",
)

THE_EIGHTH_TRANSFER_CLASS: str = (
    "cell-type class. A quantity measured in one cell type is used to price an arm acting "
    "on a different cell type in the same anatomical place. K_p,uu,cell,SN was measured on "
    "nerve parenchymal cells -- Schwann cells and axons, whose beta-tubulin content the "
    "source itself names as the reason the value differs between sites. An infiltrating "
    "lymphoma cell in the endoneurium shares the interstitium with them and nothing else. "
    "Report 227 demonstrated molecule-class transfer on a cell that TYPES a route; this is "
    "the same failure one level down, on the quantity that would PRICE one"
)


def the_ambiguity_report_227_declined_to_resolve() -> dict[str, object]:
    """Resolve it, and withdraw report 227's claim about what resolution would take."""
    return {
        "the_numbers": (PACLITAXEL_KPUU_CELL_SN, VINCRISTINE_KPUU_CELL_SN),
        "the_reading": "intracellular",
        "what_settles_it": (
            "PMID 38331886's results state 'the entry of these two drugs into SN "
            "parenchymal cells was limited, reflected by K_p,uu,cell,SN < 1' -- the "
            "explicit label, applied to the sciatic nerve, in prose"
        ),
        "no_figure_was_transcribed": True,
        "report_227s_resolution_condition_was_wrong": True,
        "what_report_227_said_it_would_take": (
            "the source's Fig. 3A/3B values, or a correction from its authors"
        ),
        "what_it_actually_took": "reading one paragraph earlier in a text already in hand",
        "the_caution_itself_was_right": (
            "declining to use an ambiguous number was correct; only the claim about what "
            "could disambiguate it was wrong. Had the reading gone the other way the "
            "numbers would have contradicted the stated 4.4, so the caution cost nothing"
        ),
        "withdrawal": THE_AMBIGUITY_WAS_RESOLVED_ONE_PARAGRAPH_AWAY,
    }


def the_composite_enrichment_at_the_nerve() -> dict[str, object]:
    """Two barriers in series. For a tubulin agent, the product is what acts."""
    sn = RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE * PACLITAXEL_KPUU_CELL_SN
    drg = RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE * PACLITAXEL_KPUU_CELL_DRG
    return {
        "interstitial_step": RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE,
        "intracellular_step_sciatic_nerve": PACLITAXEL_KPUU_CELL_SN,
        "composite_sciatic_nerve": sn,
        "composite_dorsal_root_ganglion": drg,
        "what_report_227_priced": (
            "the interstitial step alone, 4.4, which is the enrichment in the "
            "endoneurial fluid and not at the target"
        ),
        "why_the_product": (
            "tubulin is intracellular, so a taxane's target sits behind both barriers. "
            "The interstitial step is an active influx at the blood-nerve barrier and the "
            "intracellular step at the sciatic nerve is a 1.8-fold LOSS, so the two "
            "partly cancel"
        ),
        "the_two_pns_sites_are_not_interchangeable": (
            "the same product is 2.4 at the sciatic nerve and 6.2 at the dorsal root "
            "ganglion, a 2.5-fold spread, because the intracellular step differs between "
            "them. A quantity owned for one does not price the other"
        ),
        "the_direction_of_the_correction": "adverse to the route, by a factor of 1.8",
        "still_above_unity": sn > 1.0,
        "what_above_unity_buys": (
            "nothing by itself. An enrichment is not a kill rate, and this enrichment is "
            "owned for the wrong cell -- see the_intracellular_step_is_owned_for_the_"
            "wrong_cell"
        ),
    }


def the_intracellular_step_is_owned_for_the_wrong_cell() -> dict[str, object]:
    """The second factor is measured on nerve parenchyma; the target is a lymphoma cell."""
    return {
        "what_was_measured_on": "nerve parenchymal cells -- Schwann cells and axons",
        "what_the_arm_must_act_on": "an infiltrating lymphoma cell in the endoneurium",
        "the_sources_own_explanation_of_the_spread": (
            "PMID 38331886 attributes the SN/DRG/brain difference in K_p,uu,cell to the "
            "number of neurons and to beta-tubulin expression levels between those "
            "tissues -- i.e. to properties of the resident neural cells, explicitly"
        ),
        "why_that_blocks_the_transfer": (
            "the stated mechanism of the value is a property of the cell type it was "
            "measured in. A lymphoma cell's tubulin content and transporter complement "
            "are not a Schwann cell's, so the number does not carry across"
        ),
        "the_transfer_class": "cell-type class",
        "is_this_the_eighth": True,
        "what_would_own_it": (
            "an unbound intracellular-to-interstitial ratio for a taxane in a canine "
            "lymphoma cell -- measurable in CLBL-1 or CL-1 against a canine lymphoma "
            "potency, which would give the within-cell factor; the endoneurial "
            "interstitial step is already owned as 4.4, transferred rat to dog"
        ),
        "owned_in_no_species": True,
    }


def the_eighth_transfer_class() -> dict[str, object]:
    """Name the family and where this one sits in it."""
    return {
        "family": TRANSFER_CLASS_FAMILY,
        "n_classes": len(TRANSFER_CLASS_FAMILY),
        "the_new_one": "cell-type-class (report 229, here)",
        "statement": THE_EIGHTH_TRANSFER_CLASS,
        "what_distinguishes_it_from_molecule_class": (
            "report 208's molecule class asks whether the SUBSTANCE the quantity was "
            "measured with is the substance being priced. This asks whether the CELL it "
            "was measured in is the cell being priced. Report 227's instance and this one "
            "are in the same anatomical compartment and differ on orthogonal axes"
        ),
        "none_of_the_eight_has_a_detector": True,
        "why_that_matters_here": (
            "each was found by reading, one report at a time. A package that prices routes "
            "by transferring quantities needs a check that a transfer's axes are declared, "
            "and has eight named classes and zero enforcement"
        ),
    }


def the_backbone_vinca_is_the_wrong_microtubule_agent() -> dict[str, object]:
    """Vincristine is in CHOP and is pumped out at the blood-nerve barrier."""
    return {
        "the_agent": "vincristine, in the CHOP backbone this programme prices",
        "at_the_barrier": "active efflux dominated at the blood-DRG and blood-nerve barriers",
        "into_the_cell": VINCRISTINE_KPUU_CELL_SN,
        "the_contrast": (
            "paclitaxel is influx-dominated at the same barrier (4.4) where vincristine is "
            "efflux-dominated; the two microtubule agents behave oppositely at the "
            "blood-nerve barrier despite a shared target"
        ),
        "statement": THE_BACKBONE_VINCA_IS_EFFLUX_DOMINATED_AT_THE_NERVE,
        "what_this_explains": (
            "a named mechanism for why the backbone's microtubule arm does not serve this "
            "stratum, independent of report 228's ascertainment problem"
        ),
        "what_this_does_not_establish": (
            "that the stratum is a sanctuary. A poor arm is a fact about the arm. Report "
            "228 left the stratum's character UNDETERMINED and this does not resolve it"
        ),
        "route_implication": (
            "the microtubule agent worth pricing into this stratum is the influx-dominated "
            "one, which is not the one already in the protocol"
        ),
        "the_cell_type_caveat_applies_here_too": (
            "0.41 is also a nerve-parenchymal-cell figure, so it prices vincristine's entry "
            "into Schwann cells and not into lymphoma cells. The barrier-level statement -- "
            "efflux-dominated at the BNB -- is independent of cell type and is the part that "
            "carries"
        ),
    }


def what_report_228s_limit_5_asked() -> dict[str, object]:
    """The 122/123 re-check. A negative result: the weakness does not transfer."""
    return {
        "the_question": (
            "report 228 found the nerve stratum's clearance evidence was necropsy-"
            "ascertained and asked whether reports 122 and 123, which ground the "
            "INTRAPARENCHYMAL stratum's clearance evidence, carry the same weakness"
        ),
        "the_answer": "no",
        "why": (
            "reports 122 and 123 rest on prospective murine orthotopic EXPERIMENTS in which "
            "every arm reached morbidity -- a finite median measured under a planned "
            "endpoint, which report 034's rule refuses on its own terms. A planned endpoint "
            "is not a death-conditioned case series: a cleared animal in those designs is "
            "observed and reported, so the counter-example is not structurally excluded"
        ),
        "what_weakness_those_reports_do_carry": (
            "a species transfer, mouse to dog, which their provenance already declares, and "
            "a 1.5-10.3x rate gap that is recorded rather than closed. Neither is an "
            "ascertainment problem"
        ),
        "the_check_was_run_and_found_nothing": True,
        "recorded_as_a_negative_result": True,
    }


def the_intracellular_step_claim() -> Claim:
    """The claim this report adds to the ledger."""
    return Claim(
        name="l6_intracellular_step_owned_for_the_wrong_cell",
        statement=(
            "The intracellular step of a taxane's entry at the sciatic nerve is "
            f"K_p,uu,cell,SN = {PACLITAXEL_KPUU_CELL_SN}, so the composite enrichment at "
            f"the nerve is {RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE * PACLITAXEL_KPUU_CELL_SN:.2f} "
            "and not 4.4. That second factor was measured on nerve parenchymal cells and "
            "does not price an arm acting on an infiltrating lymphoma cell, so the solute "
            "route into L6's binding stratum remains unpriced for a named reason"
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source="PMID 38331886 (Hu et al., Fluids Barriers CNS 21(1):13, 2024), read in full",
            note=(
                "the measurement is rat and the ratio form cancels the unbound fraction, so "
                "the species transfer is the same one report 227 declared. What this report "
                "adds is that the CELL TYPE is not transferable: the source attributes the "
                "value to beta-tubulin content and neuron number in neural tissue"
            ),
            transfer_direction="rat -> dog for the ratio; nerve parenchymal cell -> lymphoma cell REFUSED",
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the whole peripheral-nerve sub-compartment, which is the binding stratum "
                "under report 226's declared access limit"
            ),
            transferred_value=PACLITAXEL_KPUU_CELL_SN,
            transferred_from="rat sciatic nerve parenchymal cells",
            stipulated_inputs=(),
        ),
        load_bearing=True,
        tags=("L6", "transfer-class", "negative-result", "self-correction"),
    )


def decide_intracellular_step() -> dict[str, object]:
    """What this report moved. Read the programme summary; never assert it."""
    summary = program_closure_summary()
    composite = the_composite_enrichment_at_the_nerve()
    return {
        "act_performed": (
            "resolved the label ambiguity report 227 declined to resolve, by reading one "
            "paragraph further in a source already in hand"
        ),
        "the_reading": "intracellular",
        "report_227s_resolution_condition_withdrawn": True,
        "composite_enrichment_at_the_nerve": composite["composite_sciatic_nerve"],
        "report_227s_figure": RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE,
        "the_correction_is_adverse": True,
        "the_blocking_finding": "the intracellular step is owned for nerve parenchymal cells",
        "the_transfer_class": "cell-type class, the eighth in the family and the eighth without a detector",
        "the_backbone_finding": (
            "vincristine, already in CHOP, is efflux-dominated at the blood-nerve barrier"
        ),
        "report_228_limit_5_answered": True,
        "report_228_limit_5_verdict": "the ascertainment weakness does not transfer to reports 122 and 123",
        "solute_route_priced": False,
        "why_not_priced": (
            "not for want of a kill rate, which is what report 227 said. The intracellular "
            "factor is owned for the wrong cell type and is owned in no species for the "
            "right one"
        ),
        "route_moved": False,
        "l6_status": "PARTIAL" if "L6" in summary["partial"] else "see program_closure_summary",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "status": (
            "THE ENRICHMENT REPORT 227 REPORTED IS THE INTERSTITIAL STEP ALONE. THE "
            "COMPOSITE AT THE NERVE IS 2.42, NOT 4.4, AND THE SECOND FACTOR WAS MEASURED "
            "IN A SCHWANN CELL AND NOT IN A LYMPHOMA CELL. THE BACKBONE'S OWN VINCA IS "
            "PUMPED OUT AT THAT BARRIER, WHICH EXPLAINS AN ARM AND NOT AN ANATOMY. REPORT "
            "228'S LIMIT 5 IS ANSWERED AND FOUND NOTHING. THE SOLUTE ROUTE IS STILL "
            "UNPRICED, NOW FOR A NAMED REASON. L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT "
            "DURABLE."
        ),
    }


def what_the_resolved_ambiguity_does_not_establish() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "It does not close L6 and does not meet binding_stratum_served. Resolving an "
            "ambiguity against the route is not progress toward closing it"
        ),
        (
            "It does not price the solute arm. The composite 2.42 is an enrichment, not a "
            "kill rate, and even the enrichment's second factor is owned for the wrong cell "
            "type"
        ),
        (
            "It does not establish that a taxane would FAIL in the endoneurium. A lymphoma "
            "cell's intracellular ratio could be above or below a Schwann cell's; the point "
            "is that nothing owns it, in any species"
        ),
        (
            "It does not re-measure anything. Both new factors are rat values read out of "
            "one paper's prose, and the composite is their product under an assumption of "
            "independence that the source does not test"
        ),
        (
            "It does not resolve report 228's UNDETERMINED. The vincristine finding explains "
            "why one arm fails in the nerve; it does not say whether the stratum is a "
            "sanctuary, an inadequate-regimen artefact, or an L5/L8 route in a particular "
            "anatomy"
        ),
        (
            "It does not build the cell-type-class detector it names, and the family now has "
            "eight named classes and zero enforcement. Each was found by reading"
        ),
        (
            "It does not audit the rest of report 227 for the same failure. One paragraph "
            "was under-read in one source; the systematic citation audit across the "
            "package's 360+ PMIDs, now offered five times, would be the way to find out if "
            "there are others"
        ),
        (
            "It does not check whether the DRG rather than the sciatic nerve is the relevant "
            "sub-site for canine neurolymphomatosis. The two differ 2.5-fold in composite "
            "enrichment and report 226's partition names neither: it names 'peripheral "
            "nerve'"
        ),
    )
