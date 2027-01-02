"""The cell that types L6's solute route was decided by a protein tracer, and a dog refutes it.

The sixteen-cell access table types ``(peripheral nerve, from blood, solute partition/diffusion)``
as ``NOT_REACHED``, canine-MEASURED, on the authority of PMID 8235811: an **intravenous protein
tracer** was absent from dog endoneurial space of the spinal nerve root in the same experiment in
which subarachnoid tracer crossed. The module says so in its own words --
``THE_BOOLEAN_CONFLATES_A_MEASURED_NIL_WITH_AN_UNOWNED_MAGNITUDE`` reads "For a solute it is
canine-MEASURED".

A protein tracer is not a solute. A ~40-70 kDa protein crosses an endothelium paracellularly or
not at all, and a tight junction that excludes it says nothing about an 854 Da lipophilic
transcellular permeant. Report 208 named this transfer class -- **molecule-class** -- and the
package has never built the detector. This is the first demonstrated instance of the class on a
load-bearing cell.

The canine refutation
---------------------
**PMID 1850399** (Hamilton et al., *J Am Vet Med Assoc* 198(4):635-8, 1991). A 12-year-old Golden
Retriever with **mycosis fungoides** -- a cutaneous T-cell lymphoma, so a dog with a lymphoid
malignancy on a lymphoma protocol -- received 16 weekly vincristine injections and developed
peripheral neuropathy. Electromyography was consistent with muscle denervation, motor nerve
conduction velocity was depressed, and a **common peroneal nerve biopsy showed severe nerve fibre
degeneration**. Clinical and pathological improvement followed 2.5 months off the drug.

The common peroneal is a distal limb nerve, behind the blood-nerve barrier, not a spinal root. A
drug cannot degenerate axons it does not reach, and the reversibility on withdrawal makes the
effect pharmacological rather than incidental. So a systemically administered small molecule
reaches distal canine endoneurium **at pharmacodynamically active concentration**. The cell typed
``NOT_REACHED`` is refuted by canine histology, in the same species, for the mode it names.

The quantity at the same barrier
--------------------------------
**PMID 38331886** (Hu et al., *Fluids Barriers CNS* 21(1):13, 2024) measured unbound
tissue-to-plasma concentration ratios (``Kp,uu``) for eleven small molecules at the rat sciatic
nerve, dorsal root ganglion, brain and spinal cord. Three statements are explicit in its prose:

* **paclitaxel Kp,uu at the sciatic nerve and DRG is approximately 4.4**, which the source reads as
  *active influx* at the blood-nerve and blood-DRG barriers;
* at the blood-brain and blood-spinal-cord barriers, Kp,uu for paclitaxel, vincristine,
  methotrexate and nilotinib ranges **0.00074 to 0.12** -- efficient efflux;
* Kp,uu to the peripheral nervous system is **substantially higher** than to the central nervous
  system, though active efflux still dominates vincristine at the blood-nerve barrier.

So the blood-nerve barrier is not a blood-brain barrier for a small molecule. For a taxane it is
not a barrier at all: it is a pump pointing inward, concentrating free drug **4.4-fold above free
plasma**, against 0.00074-0.12 in the CNS -- a PNS-to-CNS exposure ratio of 37 to 5946 fold.

Why this needs no plasma free fraction
---------------------------------------
``Kp,uu`` is a ratio of **unbound** concentrations on both sides. The canine plasma free fraction
for paclitaxel is unowned here and is **not needed**: whatever free concentration an arm achieves
systemically, the endoneurium sees 4.4 times it. The comparison is dimensionless and transfers as
a ratio. That is deliberate -- a sweep over an unowned free fraction to find a corner that clears
would be report 197's defect, and this argument does not have that shape.

Report 126's corollary does not bind here
------------------------------------------
``L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM`` holds that L6 "can only be closed by an arm whose reach
is not a geometry -- one carried to every cell by a process without a boundary". A carrier-mediated
influx transporter on the compartment's own capillary endothelium is exactly that: not a diffusion
length from a surface, but a perfusion-limited process operating at every capillary of a
compartment whose perfusion report 224 owns (4.4 mL/min/100 g, PMID 7899983). The corollary was
derived while reach was modelled as a diffusion geometry; it is not refuted in general, and it does
not apply to this molecule class.

The error ran adverse to the package's own conclusion
------------------------------------------------------
The mistyping made L6 look **more** sealed than the evidence supports. The package was conservative
in the wrong direction: it refused a route on evidence that does not bear on it. That is worth
recording as plainly as an error in the other direction would be.

What this does not do
----------------------
It does not close L6. The deciding cell is the **cellular** one, and nothing here touches it. No
taxane kill rate in canine lymphoma is owned, so no arm is priced; canine taxane *administrability*
is measured (PMIDs 22072863, 40010801) and administrability is not activity. And the two canine
failures that ground the clearance refusal (PMIDs 40702997, 24419974) contained no taxane, which
under report 205's regimen-class rule makes them evidence about those regimens rather than about
this molecule class -- a reason they do not refute the route, not a reason the route closes.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CANINE_TAXANE_AUC_NG_H_PER_ML",
    "CANINE_TAXANE_CMAX_NG_PER_ML",
    "CANINE_TAXANE_HALF_LIFE_HOURS",
    "CANINE_TAXANE_MTD_IV_MG_PER_M2",
    "CANINE_TAXANE_MTD_ORAL_WITH_ENCEQUIDAR_MG_PER_M2",
    "PACLITAXEL_MOLAR_MASS_G_PER_MOL",
    "RAT_CNS_KPUU_RANGE",
    "RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE",
    "THE_ENRICHMENT_NEEDS_NO_FREE_FRACTION",
    "THE_ERROR_RAN_ADVERSE_TO_THE_CONCLUSION",
    "THE_FIRST_DEMONSTRATED_MOLECULE_CLASS_INSTANCE",
    "a_protein_tracer_is_not_a_solute_claim",
    "canine_taxane_administrability",
    "decide_solute_mode_retyping",
    "the_canine_refutation",
    "the_cell_that_was_decided_by_the_wrong_molecule",
    "the_corollary_does_not_bind_to_a_carrier",
    "the_label_ambiguity_this_report_declines_to_resolve",
    "the_peripheral_to_central_exposure_ratio",
    "the_two_constants_this_module_mistypes",
    "what_the_retyping_does_not_establish",
]


#: Paclitaxel molar mass, g/mol. Used only to express a measured canine plasma concentration in
#: molar units; no potency comparison is made here, because none is owned.
PACLITAXEL_MOLAR_MASS_G_PER_MOL: float = 853.9

#: Unbound sciatic-nerve-to-plasma concentration ratio for paclitaxel in rat, PMID 38331886.
#: **MEASURED in rat**, transferred to dog as a RATIO with the direction stated. The source reads
#: it as active influx at the blood-nerve barrier. Stated explicitly in the source's prose
#: ("approximately 4.4"), not read off a figure.
RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE: float = 4.4

#: Range of unbound brain- and spinal-cord-to-plasma ratios for paclitaxel, vincristine,
#: methotrexate and nilotinib at the blood-brain and blood-spinal-cord barriers in rat, PMID
#: 38331886. Efficient efflux. **MEASURED in rat.**
RAT_CNS_KPUU_RANGE: tuple[float, float] = (0.00074, 0.12)

#: Canine maximum tolerated dose of nanoparticulate paclitaxel (CTI 52010) given intravenously,
#: mg/m^2, PMID 22072863. Three normal hound dogs; dose-limiting toxicity grade 4 neutropenia at
#: 160 and 240 mg/m^2. **MEASURED in dogs.**
CANINE_TAXANE_MTD_IV_MG_PER_M2: float = 120.0

#: Canine maximum tolerated dose of ORAL paclitaxel co-administered with the P-glycoprotein
#: inhibitor encequidar, mg/m^2 on three consecutive days weekly for three weeks, PMID 40010801.
#: Nineteen client-owned dogs with spontaneous malignancy; dose-limiting grade 3-4 gastrointestinal
#: toxicity, grade 4 neutropenia and acute kidney injury at 120 mg/m^2. **MEASURED in dogs.**
CANINE_TAXANE_MTD_ORAL_WITH_ENCEQUIDAR_MG_PER_M2: float = 90.0

#: Canine plasma peak concentration range for intravenous CTI 52010 across 60-240 mg/m^2, ng/mL,
#: PMID 22072863. Wide and non-monotonic in dose, which the source attributes to the suspension
#: formulation; carried as a RANGE and never as a central value. **MEASURED in dogs.**
CANINE_TAXANE_CMAX_NG_PER_ML: tuple[float, float] = (319.0, 4531.0)

#: Canine plasma AUC(0-24) range for intravenous CTI 52010 across 60-240 mg/m^2, ng*h/mL,
#: PMID 22072863. **MEASURED in dogs.**
CANINE_TAXANE_AUC_NG_H_PER_ML: tuple[float, float] = (285.0, 1316.0)

#: Canine apparent elimination half-life range for intravenous CTI 52010, hours, PMID 22072863;
#: the source reports a median of 39.5 h and attributes the length to hepatic and splenic
#: accumulation. **MEASURED in dogs.**
CANINE_TAXANE_HALF_LIFE_HOURS: tuple[float, float] = (9.9, 203.4)


#: Why the enrichment argument carries no unowned factor.
THE_ENRICHMENT_NEEDS_NO_FREE_FRACTION: str = (
    "Kp,uu is a ratio of UNBOUND concentrations on both sides of the barrier, so the canine plasma "
    "free fraction -- which this package does not own for paclitaxel -- cancels and is not needed. "
    "Whatever free concentration an arm achieves systemically, the endoneurium sees 4.4 times it. "
    "Sweeping an unowned free fraction until some corner cleared would be report 197's defect; this "
    "argument does not have that shape, because it has no swept factor at all"
)

#: The transfer class report 208 named, instanced for the first time on a load-bearing cell.
THE_FIRST_DEMONSTRATED_MOLECULE_CLASS_INSTANCE: str = (
    "report 208 named molecule-class transfer as a class and the package never built its detector. "
    "This is its first demonstrated instance on a cell that types a route: a 40-70 kDa protein "
    "tracer's exclusion by tight junctions was recorded as the solute column's canine measurement. "
    "A protein crosses an endothelium paracellularly or not at all; an 854 Da lipophilic permeant "
    "crosses transcellularly and, for a taxane at this barrier, is actively pumped inward"
)

#: The direction of the error, stated as plainly as the opposite direction would be.
THE_ERROR_RAN_ADVERSE_TO_THE_CONCLUSION: str = (
    "the mistyping made L6 look MORE sealed than the evidence supports. The package refused a route "
    "on evidence that does not bear on it, which is conservatism in the wrong direction and is "
    "recorded here as an error rather than as caution"
)


def the_cell_that_was_decided_by_the_wrong_molecule() -> dict[str, object]:
    """The mistyped cell, read live from the access table rather than described."""
    from canine_onc.escape.l6_access_is_mode_resolved import ReachState, binding_stratum_cells

    solute = next(
        c
        for c in binding_stratum_cells()
        if c.direction == "from blood" and c.mode.startswith("solute")
    )
    return {
        "cell": (solute.stratum, solute.direction, solute.mode),
        "state_now": solute.state.name,
        "state_before_report_227": ReachState.NOT_REACHED.name,
        "the_evidence_it_rested_on": (
            "PMID 8235811, an INTRAVENOUS PROTEIN TRACER absent from dog endoneurial space of the "
            "spinal nerve root"
        ),
        "why_that_does_not_type_a_solute": THE_FIRST_DEMONSTRATED_MOLECULE_CLASS_INSTANCE,
        "what_pmid_8235811_still_establishes": (
            "that a MACROMOLECULE does not cross the canine blood-nerve barrier from blood, which "
            "is load-bearing for the antibody and protein arms and is not disturbed here"
        ),
        "decides_the_conjunct": solute.decides_the_conjunct,
        "the_deciding_cell_is_elsewhere": (
            "the cellular-diapedesis cell, which this report does not touch"
        ),
    }


def the_canine_refutation() -> dict[str, object]:
    """PMID 1850399: a dog, a distal nerve biopsy, and a drug that got there."""
    return {
        "pmid": 1850399,
        "source": "Hamilton et al., J Am Vet Med Assoc 198(4):635-8, 1991",
        "species": "dog",
        "subject": (
            "12-year-old spayed Golden Retriever with mycosis fungoides -- a cutaneous T-cell "
            "lymphoma, so a lymphoid malignancy on a protocol containing vincristine"
        ),
        "exposure": "16 weekly vincristine injections",
        "nerve_examined": "common peroneal -- a DISTAL limb nerve, not a spinal root",
        "histology": "severe nerve fibre degeneration on biopsy",
        "electrodiagnostics": (
            "electromyography consistent with muscle denervation; motor nerve conduction velocity "
            "depressed"
        ),
        "reversibility": (
            "clinical response and pathologic evidence of improvement after 2.5 months off drug"
        ),
        "what_it_establishes": (
            "a systemically administered small molecule reaches distal canine endoneurium at "
            "PHARMACODYNAMICALLY ACTIVE concentration. A drug cannot degenerate axons it does not "
            "reach, and withdrawal reversing the lesion makes the effect pharmacological"
        ),
        "grade": Grade.MEASURED.name,
        "why_it_is_not_merely_suggestive": (
            "the readout is histology of the compartment itself, in the species the package "
            "references, for the exact transport mode the mistyped cell names. It is not a "
            "transferred inference and not an absence of evidence"
        ),
        "what_it_does_not_give": (
            "a concentration. Axonal degeneration brackets the endoneurial exposure from below "
            "only qualitatively: no source states the intra-endoneurial concentration at which "
            "vincristine degenerates a canine axon, so no numeric lower bound is derived here"
        ),
    }


def the_peripheral_to_central_exposure_ratio() -> dict[str, object]:
    """How far the blood-nerve barrier is from being a blood-brain barrier, as a ratio."""
    lo_cns, hi_cns = RAT_CNS_KPUU_RANGE
    return {
        "pmid": 38331886,
        "source": "Hu et al., Fluids Barriers CNS 21(1):13, 2024",
        "species_measured": "rat",
        "transfer_direction": "rat -> dog, as a dimensionless ratio",
        "paclitaxel_kpuu_peripheral_nerve": RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE,
        "cns_kpuu_range": RAT_CNS_KPUU_RANGE,
        "pns_to_cns_ratio_span": (
            RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE / hi_cns,
            RAT_PACLITAXEL_KPUU_PERIPHERAL_NERVE / lo_cns,
        ),
        "the_source_reads_4_4_as": "active influx at the blood-nerve and blood-DRG barriers",
        "vincristine_at_the_same_barrier": (
            "active efflux still dominates, but the source states Kp,uu to the PNS is "
            "substantially higher than to the CNS -- so even the effluxed substrate is not "
            "excluded from nerve the way it is from brain"
        ),
        "what_this_changes": (
            "the blood-nerve barrier is not a blood-brain barrier for a small molecule, and for a "
            "taxane it is not a barrier at all but a pump pointing inward"
        ),
        "no_free_fraction_needed": THE_ENRICHMENT_NEEDS_NO_FREE_FRACTION,
    }


def the_label_ambiguity_this_report_declines_to_resolve() -> dict[str, object]:
    """Two numbers in the source are label-ambiguous, and are therefore not used."""
    return {
        "the_numbers": (0.55, 0.41),
        "what_the_source_writes": (
            "'limited intracellular entry in the SN (K_p,uu,SN_ 0.55 and 0.41, respectively)' for "
            "paclitaxel and vincristine, inside a sentence whose subject is INTRACELLULAR "
            "accumulation and whose two neighbouring clauses use K_p,uu,cell_"
        ),
        "the_ambiguity": (
            "the label reads as the tissue ratio while the sentence reads as the intracellular "
            "ratio. The source's figures would settle it and this package does not transcribe "
            "numbers off figures"
        ),
        "what_was_done": (
            "neither number was used anywhere in this package at report 227. SUPERSEDED AT "
            "REPORT 229: both are now used, as the INTRACELLULAR ratios, by "
            "l6_the_intracellular_step_is_owned_for_the_wrong_cell"
        ),
        "why_that_matters": (
            "if 0.55 and 0.41 were the TISSUE ratios they would contradict the explicitly stated "
            "4.4, and picking whichever reading suited the argument is exactly the failure mode "
            "AGENTS.md invariant 1 forbids. The argument here rests only on the figure the source "
            "states in prose"
        ),
        # Report 227 wrote this field, and it was WRONG. Report 229 resolved the reading
        # from the same paper's results section -- "the entry of these two drugs into SN
        # parenchymal cells was limited, reflected by K_p,uu,cell,SN < 1" -- one paragraph
        # before the sentence quoted above, in prose, with no figure transcribed. The
        # original text is kept so the error stays legible rather than being edited away;
        # the correction is stated beside it.
        "what_would_resolve_it": (
            "AS WRITTEN AT REPORT 227: the source's Fig. 3A/3B values, or a correction from "
            "its authors"
        ),
        "what_actually_resolved_it": (
            "WITHDRAWN AT REPORT 229. The source resolves it itself, in prose, one paragraph "
            "earlier: 'the entry of these two drugs into SN parenchymal cells was limited, "
            "reflected by K_p,uu,cell,SN < 1'. The reading is INTRACELLULAR. Report 227 had "
            "the full text in hand and did not read far enough. See "
            "l6_the_intracellular_step_is_owned_for_the_wrong_cell"
        ),
    }


def canine_taxane_administrability() -> dict[str, object]:
    """A taxane can be given to a dog, with measured dose ceilings. Not the same as activity."""
    return {
        "intravenous": {
            "pmid": 22072863,
            "source": "Axiak et al., Int J Nanomedicine 6:2205-12, 2011",
            "formulation": "CTI 52010, nanoparticulate paclitaxel in saline, no solubilising agent",
            "cohort": "3 normal adult hound dogs",
            "mtd_mg_per_m2": CANINE_TAXANE_MTD_IV_MG_PER_M2,
            "dose_limiting_toxicity": "grade 4 neutropenia at 160 and 240 mg/m^2",
            "hypersensitivity": "none at any dose, with no premedication",
            "cmax_ng_per_ml": CANINE_TAXANE_CMAX_NG_PER_ML,
            "auc_ng_h_per_ml": CANINE_TAXANE_AUC_NG_H_PER_ML,
            "half_life_hours": CANINE_TAXANE_HALF_LIFE_HOURS,
            "why_the_pk_is_carried_as_ranges": (
                "C_max is non-monotonic in dose across the six dose levels and the source "
                "attributes the variability to the suspension. A central value would imply a "
                "precision the data does not have"
            ),
        },
        "oral": {
            "pmid": 40010801,
            "source": "Ziegler et al., Vet Comp Oncol 23(2):197-204, 2025",
            "formulation": "oral paclitaxel with encequidar, a P-glycoprotein pump inhibitor",
            "cohort": "19 client-owned dogs with spontaneous malignancy",
            "mtd_mg_per_m2": CANINE_TAXANE_MTD_ORAL_WITH_ENCEQUIDAR_MG_PER_M2,
            "dose_limiting_toxicity": (
                "grade 3-4 gastrointestinal toxicity, grade 4 neutropenia and acute kidney injury "
                "at 120 mg/m^2"
            ),
            "why_the_p_gp_inhibitor_is_interesting_here": (
                "PMID 38331886 reports vincristine's transport at the blood-nerve barrier as "
                "efflux-dominated. A co-administered P-gp inhibitor with an established canine MTD "
                "is a named, dosable partner for that specific obstacle -- which is a combination "
                "to price, not a closure"
            ),
        },
        "what_is_owned": "that a taxane is administrable in dogs, and at what ceiling",
        "what_is_not_owned": (
            "any canine lymphoma response to a taxane. The intravenous study was in NORMAL dogs; "
            "the oral study was a tolerability study across histologies with no efficacy endpoint. "
            "Administrability is not activity and no kill rate is derived from either"
        ),
    }


def the_corollary_does_not_bind_to_a_carrier() -> dict[str, object]:
    """Report 126's corollary, read against a carrier-mediated route."""
    from canine_onc.escape.l6_spatial_coverage_ceiling import (
        L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM,
    )

    return {
        "the_corollary": L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM,
        "what_it_requires_of_a_closing_arm": (
            "a reach that is not a geometry -- carried to every cell by a process without a "
            "boundary"
        ),
        "why_a_carrier_qualifies": (
            "an influx transporter on the compartment's own capillary endothelium is not a "
            "diffusion length from a surface. It is a perfusion-limited process operating at every "
            "capillary of a compartment whose perfusion report 224 owns at 4.4 mL/min/100 g "
            "(PMID 7899983), so there is no boundary from which a geometry is measured"
        ),
        "the_corollary_is_not_refuted_in_general": True,
        "scope_of_the_exemption": (
            "this molecule class only -- a small lipophilic transcellular permeant with measured "
            "influx at this barrier. Reports 203 and 206 exempted a circulating cellular effector "
            "and a self-amplifying one; this is the third exemption and the first for a solute"
        ),
        "what_the_exemption_is_not": (
            "permission to close. It removes an a priori bar on pricing the route; the route is "
            "still unpriced, because no taxane kill rate in canine lymphoma is owned"
        ),
    }


def the_two_constants_this_module_mistypes() -> dict[str, object]:
    """Both constants this module adds to the kind table are typed wrong, one in a new way.

    Read live from ``kind_agreement_audit.constant_kinds`` rather than transcribed, so a change
    to the patterns shows up here instead of going stale.
    """
    from canine_onc.escape.kind_agreement_audit import constant_kinds

    kinds = constant_kinds()
    return {
        "the_unit_mistype": {
            "constant": "CANINE_TAXANE_HALF_LIFE_HOURS",
            "inferred_kind": kinds.get("CANINE_TAXANE_HALF_LIFE_HOURS"),
            "the_quantity": "a half-life in HOURS",
            "the_defect": (
                "the pattern `half_life` maps to TIME_DAYS. Right dimension, wrong unit -- "
                "report 178's unit-within-dimension gap, named and never built"
            ),
            "which_instance": (
                "the fourth demonstrated instance: report 223 found CHEMOKINE_HALF_LIFE_HOURS "
                "under the same pattern, and this is the same defect with a different constant"
            ),
            "consequence": (
                "TIME_DAYS and RATE_PER_DAY are a declared incompatible pair, so a wrong-unit "
                "TIME_DAYS SUPPRESSES findings rather than inventing them -- a false negative"
            ),
        },
        "the_new_shape": {
            "constant": "THE_ENRICHMENT_NEEDS_NO_FREE_FRACTION",
            "inferred_kind": kinds.get("THE_ENRICHMENT_NEEDS_NO_FREE_FRACTION"),
            "the_quantity": "none -- it is a prose string",
            "the_defect": (
                "the pattern `_fraction` matched the last word of a SENTENCE used as a constant "
                "name. The inference types a constant that has no numeric value and therefore no "
                "kind at all"
            ),
            "why_it_is_a_new_shape": (
                "report 224 found that `_fraction` does not always mean a POPULATION's "
                "(KEPLER_PACKING_FRACTION) -- a semantic error within the dimensionless kinds. "
                "This is one step further out: the constant is not dimensionless, it is not a "
                "number. No dimensionless-kind table would fix it; the inference needs to check "
                "that a constant holds a number before assigning it a kind"
            ),
            "direction": "inflates the count of constants with an inferable kind",
        },
        "neither_constant_was_renamed": (
            "the names are accurate and match this package's prose-constant style. Renaming to "
            "dodge a detector would hide the defect, which is the precedent reports 223 and 224 "
            "set for exactly this situation"
        ),
        "n_new_types_and_n_correct": (2, 0),
    }


def a_protein_tracer_is_not_a_solute_claim() -> Claim:
    """The claim. MEASURED in dog for the refutation, TRANSFERRED as a ratio for the magnitude."""
    return Claim(
        name="l6_a_protein_tracer_is_not_a_solute",
        statement=(
            "The access table typed (peripheral nerve, from blood, solute partition/diffusion) as "
            "NOT_REACHED and canine-MEASURED on the strength of an intravenous PROTEIN tracer "
            "(PMID 8235811). A protein's exclusion by a tight junction does not type a small "
            "lipophilic permeant, which is report 208's molecule-class transfer and is instanced "
            "here for the first time on a load-bearing cell. A canine histological refutation "
            "exists: PMID 1850399 reports severe nerve fibre degeneration on common peroneal nerve "
            "biopsy in a dog given 16 weekly doses of vincristine for a cutaneous T-cell lymphoma, "
            "with depressed motor nerve conduction velocity and reversal on withdrawal -- a small "
            "molecule reaching distal canine endoneurium at pharmacodynamically active "
            "concentration. The magnitude at the same barrier is measured in rat (PMID 38331886): "
            "paclitaxel Kp,uu at the sciatic nerve is approximately 4.4, read by its source as "
            "active influx, against 0.00074-0.12 at the blood-brain and blood-spinal-cord "
            "barriers. Because Kp,uu is a ratio of unbound concentrations, the unowned canine "
            "plasma free fraction cancels and no factor is swept. The cell is retyped "
            "EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED with existence MEASURED in dog. No route "
            "closes: the deciding cell is the cellular one and is untouched, and no taxane kill "
            "rate in canine lymphoma is owned"
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMID 1850399 (canine common peroneal nerve biopsy, severe fibre degeneration "
                "under vincristine) for the refutation; PMID 38331886 (rat sciatic-nerve Kp,uu) "
                "for the magnitude; PMIDs 22072863 and 40010801 for canine taxane dose ceilings; "
                "PMID 8235811 re-scoped to macromolecules"
            ),
            note=(
                "the refutation is canine and histological, so the retyping does not rest on a "
                "transfer. The magnitude is transferred from rat as a dimensionless ratio of "
                "unbound concentrations, which is why no plasma free fraction enters. Two numbers "
                "in the rat source are label-ambiguous and are deliberately unused"
            ),
            transfer_direction="rat -> dog for the Kp,uu ratio only; the refutation is canine",
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding peripheral-nerve stratum's from-blood solute cell. The three other "
                "cells of that stratum, and the twelve cells of the other strata, are untouched"
            ),
            stipulated_inputs=(
                (
                    "that axonal degeneration on biopsy entails the drug reached the compartment "
                    "-- a pharmacological inference from the mechanism of a tubulin binder, not a "
                    "statement any source makes in those words"
                ),
                (
                    "that a Kp,uu ratio measured in rat sciatic nerve transfers to dog "
                    "endoneurium. The transporter complement at the canine blood-nerve barrier is "
                    "not measured; the direction is stated and the ratio is not treated as canine"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "molecule-class", "retyping", "new-evidence"),
    )


def decide_solute_mode_retyping() -> dict[str, object]:
    """The decision. A cell retyped on canine evidence; no route closed."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    cell = the_cell_that_was_decided_by_the_wrong_molecule()
    return {
        "act_performed": (
            "found that a load-bearing cell of the access table was typed by the wrong molecule "
            "class, refuted it with canine histology, quantified the barrier at the same site, and "
            "retyped the cell"
        ),
        "cell_retyped": cell["cell"],
        "state_before": cell["state_before_report_227"],
        "state_after": cell["state_now"],
        "refuted_by": "PMID 1850399, canine common peroneal nerve biopsy",
        "quantified_by": "PMID 38331886, rat sciatic-nerve Kp,uu approximately 4.4",
        "error_direction": THE_ERROR_RAN_ADVERSE_TO_THE_CONCLUSION,
        "corollary_exemption_granted": "solute, molecule-class scoped",
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "what_is_now_priceable_that_was_not": (
            "the solute route into the binding stratum. It was barred a priori by a cell typed "
            "NOT_REACHED and by report 126's corollary; both bars are lifted for this molecule "
            "class and neither is lifted in general"
        ),
        "the_one_quantity_now_needed": (
            "a canine lymphoma kill rate for a taxane arm, against the guarded bar of 0.099/day. "
            "Administrability is owned (MTD 120 mg/m^2 IV, 90 mg/m^2 oral with encequidar); "
            "activity is not"
        ),
        "status": (
            "A LOAD-BEARING CELL WAS TYPED BY A PROTEIN TRACER AND IS REFUTED BY A CANINE NERVE "
            "BIOPSY. THE BLOOD-NERVE BARRIER IS NOT A BLOOD-BRAIN BARRIER FOR A SMALL MOLECULE AND "
            "FOR A TAXANE IT PUMPS INWARD AT 4.4x FREE PLASMA. THE SOLUTE ROUTE IS PRICEABLE FOR "
            "THE FIRST TIME. IT IS NOT PRICED: NO CANINE TAXANE LYMPHOMA ACTIVITY IS OWNED. L6 "
            "STAYS PARTIAL, THE PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_the_retyping_does_not_establish() -> tuple[str, ...]:
    """The limits. A route becomes priceable; nothing becomes closed."""
    return (
        (
            "It does not close L6 or any part of it. The conjunct that holds L6 open asks for "
            "CLEARANCE of the stratum, and arrival -- however well quantified -- is not clearance"
        ),
        (
            "It does not touch the deciding cell. (peripheral nerve, from blood, cellular "
            "diapedesis) is still EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED, and report 224's "
            "extraction-days composite and report 223's convective velocity are still unowned"
        ),
        (
            "It does not price a taxane arm. Canine administrability is measured in normal dogs "
            "(PMID 22072863) and in a mixed-histology tolerability study (PMID 40010801); neither "
            "reports lymphoma activity, and no kill rate is derived from a dose ceiling"
        ),
        (
            "It does not establish that the canine blood-nerve barrier carries the same "
            "transporter complement as the rat's. The 4.4-fold influx is rat-measured and "
            "transferred as a ratio with the direction stated; a canine measurement could be "
            "lower, and could be below unity"
        ),
        (
            "It does not weaken PMID 8235811, which still establishes that a MACROMOLECULE does "
            "not cross the canine blood-nerve barrier from blood. That is load-bearing for every "
            "antibody and protein arm and is re-scoped here, not retracted"
        ),
        (
            "It does not explain why lomustine with irradiation failed in PMID 24419974. A "
            "nitrosourea is the most brain-penetrant class the package carries, and if the nerve "
            "admits small molecules at least as well as brain then that failure points at "
            "pharmacodynamics rather than access. This report does not pursue that, and it is the "
            "single most informative thing left to pursue about this stratum"
        ),
        (
            "It does not build the molecule-class detector report 208 named. One instance is now "
            "demonstrated on a load-bearing cell; no audit would find the next one"
        ),
        (
            "It does not resolve the two label-ambiguous numbers in PMID 38331886, which are "
            "recorded and unused rather than interpreted in the direction that would suit"
        ),
    )
