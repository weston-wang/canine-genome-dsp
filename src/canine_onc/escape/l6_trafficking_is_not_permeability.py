"""Leukocytes cross the blood-nerve barrier through INTACT junctions, so the precondition reports
215 and 216 named -- an induced barrier opening -- was the wrong object.

Reports 215 and 216 converged on a statement: the binding stratum is traversable under
inflammation, the disease does not supply the inflammation, therefore **an induced opening is a
precondition for a trafficking arm**, and the package owns no arm that opens the blood-nerve
barrier. Report 216 went further and found the only canine-measured opening is a nerve lesion.

That framing is mechanically mis-specified, and this module corrects it. **Leukocyte trafficking
at the blood-nerve barrier does not require the barrier to open.**

The two results that refute the opening model
----------------------------------------------
1. **PMID 27460017** (Dong, Palladino, Helton and Ubogu, *Acta Neuropathol* 132(5), 2016). Electron
   micrographs of Guillain-Barre (AIDP) patient sural nerve show **intact electron-dense
   endoneurial microvascular intercellular junctions DURING paracellular mononuclear leukocyte
   transmigration**. The cell goes between endothelial cells through a junction that stays shut
   around it. The same study found large clusters of endoneurial CD11b+ leukocytes on
   demyelinating axons, and validated CD11b functionally *in vivo*: a function-neutralising
   anti-CD11b antibody at 5 mg/kg, given after disease onset in severe murine experimental
   autoimmune neuritis, improved severity, electrophysiology and histopathology against both
   vehicle and isotype controls.
2. **PMID 22552879's junctional result, which this package already cites for everything else.**
   ``l6_effector_rate_factorisation`` (report 197) owns this paper's three-fold trafficking
   increase and its 59% and 64.2% blockade reductions. The same experiment reports that
   TNF-alpha plus IFN-gamma induced ICAM-1, E- and P-selectin, VCAM-1 and fibronectin
   connecting segment-1 **"without alterations in junctional adhesion molecule-A expression"**.
   The package has been reading its own fold-change alongside a barrier-opening model that the
   same paper's JAM-A result refutes.

So the quantity the route turns on is **adhesion-receptor engagement**, not permeability. That is
why PMID 8235811's intravenous protein tracer did not appear in the endoneurial space while
leukocytes cross: a 67 kDa solute cannot pass an intact tight junction, and a leukocyte does not
need it to be open. Report 216 recorded that as a caveat (limit 5, "a protein tracer does not
predict a cell"); it is now a measured mechanism with electron micrographs behind it.

What that does to reports 215 and 216
--------------------------------------
``the_correction_to_reports_215_and_216`` states it rather than working around it. Neither
report's *evidence* is disturbed -- the canine series stand, the tracer results stand, the lesion
finding stands. What is withdrawn is the **governing statement** both ended on: that an induced
opening is the precondition. It is not a precondition at all. The obstacle report 216 identified
(no obtainable opening arm) is therefore **not the binding obstacle**, and the route does not need
the barrier-modulation arm the package lacks.

And a second requirement arrives that the package has never priced
-------------------------------------------------------------------
**PMID 42851660** (Ubogu, *Front Neurol* 17:1968458, 2026) reports that **MHC class II expression
on endoneurial endothelial cells is essential for disease onset** in severe murine experimental
autoimmune neuritis, shown with conditional knockout transgenic mice, and proposes that
antigen-specific effector-memory CD4+ T cells transmigrate by engaging MHC class II-presented
peptide on the endoneurial endothelium -- "an active, molecular-dependent, coordinated multi-step
mechanistic paradigm" -- with monocyte and B-cell infiltration following.

If the directional cue for entry into nerve is **T-cell-receptor-driven**, then a CD19/CD20-directed
engineered construct does not obviously satisfy it: its receptor is directed at the tumour, not at
an endothelial MHC class II-peptide complex. **That makes report 215's shortened cell-class
transfer worse for a CAR-type construct and better for an engineered memory-CD4 platform**, and it
is a requirement nothing in this package prices. See
``a_car_construct_does_not_obviously_satisfy_the_cue``.

The inversion this makes possible, and the defect it exposes
-------------------------------------------------------------
With the opening model gone, the arithmetic is clean and runs entirely on quantities the package
already owns. Report 203's Monte Carlo over 20000 samples returns a 95th-percentile required
per-cycle endoneurial reach of **2.20%** (and a worst sampled corner of 17.03%). Report 197 owns
the activation fold of 3.0 -- PMID 22552879's own lower bound on "> 3-fold". Dividing gives the
**baseline** per-cycle engagement a circulating mononuclear effector would need before activation:

    0.73% per cycle at the p95 requirement, 5.68% at the worst sampled corner.

Both are small, and the mechanism literature says peripheral nerve *is* surveyed -- PMID 42851660
describes the cue as operating "during immunosurveillance". **But no baseline immunosurveillance
rate for peripheral nerve is measured in any species.** So the sweep is over that baseline, and it
is PARAMETER_SENSITIVE.

**And here the route's own defect decides the answer.** Report 216 recorded as limit 9 that
``binding_stratum_served`` carries two requirement figures in different units: report 210's
engagement fraction of ``REQUIRED_NERVE_ENGAGEMENT`` and report 203's per-cycle reach floor. Run
the same sweep against report 210's figure and it is **ROBUSTLY_OPEN at a closed fraction of
0.0**; run it against report 203's and it is **PARAMETER_SENSITIVE**. *The conjunct's robustness
verdict depends on which of its own two requirement figures is used.* That is not a result about
biology. It is a reconciliation the package owes itself, and until it is paid, no sweep here
decides the conjunct.

**Nothing moves.** ``binding_stratum_served`` stays UNMET, L6 stays PARTIAL, the lymphoma
programme stays NOT DURABLE. Read ``program_closure_summary()``; do not assert it.

Credit and scope
-----------------
The activation fold and both blockade reductions are imported from
``l6_effector_rate_factorisation`` (report 197, PMID 22552879); the required-reach distribution is
read from ``l6_second_effector_composition`` (report 203); report 210's figure is imported from
``l6_arm_access_resolution``. No figure is redeclared. PMID 27460017 is human sural nerve plus a
murine model; PMID 42851660 is murine with a human in vitro antecedent; PMID 22552879 is human in
vitro. **None is canine**, and that is this module's largest limit.

Limitations are enumerated in :func:`what_the_mechanism_does_not_establish` (thirteen).
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_arm_access_resolution import REQUIRED_NERVE_ENGAGEMENT
from canine_onc.escape.l6_effector_rate_factorisation import (
    BNB_ALPHA_M_BLOCKADE_REDUCTION,
    BNB_ICAM1_BLOCKADE_REDUCTION,
    BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "AN_INDUCED_OPENING_IS_NOT_THE_PRECONDITION",
    "BASELINE_IMMUNOSURVEILLANCE_SWEEP",
    "THE_ACTIVATION_DID_NOT_ALTER_JAM_A",
    "THE_MHC_CLASS_II_DIRECTIONAL_CUE",
    "THE_TWO_REQUIREMENT_FIGURES_GIVE_OPPOSITE_VERDICTS",
    "TRAFFICKING_CROSSES_INTACT_JUNCTIONS",
    "MechanismEvidence",
    "a_car_construct_does_not_obviously_satisfy_the_cue",
    "decide_trafficking_is_not_permeability",
    "mechanism_evidence",
    "required_baseline_engagement",
    "sweep_baseline_against_report_203",
    "sweep_baseline_against_report_210",
    "the_correction_to_reports_215_and_216",
    "the_receptor_axis_is_quantified_by_blockade",
    "trafficking_is_not_permeability_claim",
    "what_the_mechanism_does_not_establish",
]


#: The range a baseline per-cycle endoneurial engagement fraction for a circulating mononuclear
#: effector could physically occupy, before any cytokine activation. Unmeasured in every species,
#: so swept rather than assigned. The bottom supplies nothing, which is why no sweep over it can
#: return unanimity, and the top is one tenth of the compartment per cycle, which is generous for
#: an unstimulated immunosurveillance rate.
BASELINE_IMMUNOSURVEILLANCE_SWEEP: tuple[float, float] = (1.0e-5, 1.0e-1)

TRAFFICKING_CROSSES_INTACT_JUNCTIONS: str = (
    "PMID 27460017 reports electron micrographs of Guillain-Barre (AIDP) patient sural nerve "
    "showing INTACT electron-dense endoneurial microvascular intercellular junctions DURING "
    "paracellular mononuclear leukocyte transmigration. The leukocyte passes between endothelial "
    "cells through a junction that stays shut around it. Trafficking at this barrier is therefore "
    "an adhesion-receptor process and not a permeability process, which is why an intravenously "
    "injected 67 kDa protein tracer does not appear in the endoneurial space (PMID 8235811) while "
    "leukocytes do cross: a solute needs the junction open and a cell does not."
)

THE_ACTIVATION_DID_NOT_ALTER_JAM_A: str = (
    "The same experiment this package already cites for its trafficking fold-change says so too, "
    "and the package has not read that part. PMID 22552879 reports that TNF-alpha plus IFN-gamma "
    "induced or enhanced ICAM-1, E- and P-selectin, VCAM-1 and fibronectin connecting segment-1 "
    "in a time-dependent manner 'WITHOUT ALTERATIONS IN JUNCTIONAL ADHESION MOLECULE-A "
    "EXPRESSION'. So the owned three-fold increase in mononuclear leukocyte adhesion and migration "
    "is an adhesion effect measured alongside an unchanged junctional component. The package has "
    "been reading its own fold-change next to a barrier-opening model that the same paper refutes."
)

AN_INDUCED_OPENING_IS_NOT_THE_PRECONDITION: str = (
    "A CORRECTION TO REPORTS 215 AND 216, which both ended on the statement that an induced "
    "barrier opening is a PRECONDITION for a trafficking arm, and on the observation that the "
    "package owns no arm that supplies one. The evidence in both reports stands -- the canine "
    "series, the tracer results, the lesion finding. The GOVERNING STATEMENT is withdrawn: "
    "trafficking does not require the barrier to open, so the absence of a barrier-modulation arm "
    "for the blood-nerve barrier is NOT the binding obstacle. What an arm must supply is "
    "adhesion-receptor engagement at the endoneurial endothelium, which is a property of the "
    "effector and of the endothelium's activation state, not of the junction's permeability."
)

THE_MHC_CLASS_II_DIRECTIONAL_CUE: str = (
    "PMID 42851660 reports that MHC class II expression on endoneurial endothelial cells is "
    "ESSENTIAL FOR DISEASE ONSET in severe murine experimental autoimmune neuritis, shown with "
    "conditional knockout transgenic mice, and proposes that antigen-specific effector-memory "
    "CD4+ T cells transmigrate by engaging MHC class II-presented peptide on that endothelium "
    "during immunosurveillance -- an active, coordinated, multi-step mechanism -- with monocyte "
    "and B-cell infiltration following. This is a SECOND requirement on a trafficking arm, over "
    "and above integrin engagement, and this package prices neither it nor any arm against it."
)

THE_TWO_REQUIREMENT_FIGURES_GIVE_OPPOSITE_VERDICTS: str = (
    "Report 216 recorded as limit 9 that binding_stratum_served carries two requirement figures in "
    "different units: report 210's engagement fraction of the binding stratum and report 203's "
    "per-cycle endoneurial reach floor. Run one sweep against each and the verdicts are OPPOSITE "
    "-- ROBUSTLY_OPEN at closed fraction 0.0 against report 210's figure, PARAMETER_SENSITIVE "
    "against report 203's. The conjunct's robustness therefore depends on which of its own two "
    "requirement figures is used. That is not a result about biology; it is a reconciliation the "
    "package owes itself, and until it is paid no sweep in this module decides the conjunct."
)


@dataclass(frozen=True, slots=True)
class MechanismEvidence:
    """One mechanistic result bearing on how a leukocyte enters the endoneurium.

    ``species`` is recorded because none of these is canine, which is the module's largest limit
    and is stated rather than inferred. ``supplies_a_rate`` is False throughout: every one of these
    establishes a mechanism or a necessity, and not a quantity for the binding stratum.
    """

    pmid: str
    species: str
    preparation: str
    result: str
    supplies_a_rate: bool

    def __post_init__(self) -> None:
        if not self.pmid.isdigit():
            raise ValueError(f"pmid must be digits, got {self.pmid!r}")
        if self.supplies_a_rate:
            raise ValueError(
                "no mechanism result in this module supplies a rate for the binding stratum; "
                "setting supplies_a_rate True would invent one"
            )


def mechanism_evidence() -> tuple[MechanismEvidence, ...]:
    """The three mechanistic results, as reported. None is canine."""
    return (
        MechanismEvidence(
            pmid="27460017",
            species="human (AIDP sural nerve) and mouse (sm-EAN)",
            preparation="electron microscopy of patient sural nerve; in vivo CD11b blockade",
            result=(
                "intact electron-dense endoneurial microvascular intercellular junctions during "
                "paracellular mononuclear leukocyte transmigration; large clusters of endoneurial "
                "CD11b+ leukocytes on demyelinating axons; 5 mg/kg function-neutralising "
                "anti-CD11b given after onset improved severity, electrophysiology and "
                "histopathology against vehicle and isotype controls"
            ),
            supplies_a_rate=False,
        ),
        MechanismEvidence(
            pmid="22552879",
            species="human in vitro",
            preparation=(
                "cytokine-activated blood-nerve barrier from primary endoneurial endothelial "
                "cells, under flow mimicking capillary haemodynamics"
            ),
            result=(
                "TNF-alpha plus IFN-gamma induced or enhanced ICAM-1, E- and P-selectin, VCAM-1 "
                "and fibronectin connecting segment-1 time-dependently, WITHOUT alterations in "
                "junctional adhesion molecule-A expression; more than three-fold increase in "
                "mononuclear leukocyte adhesion and migration, in healthy controls as well as "
                "patients; blockade reductions of 59% (anti-alphaM-integrin) and 64.2% (anti-ICAM-1)"
            ),
            supplies_a_rate=False,
        ),
        MechanismEvidence(
            pmid="42851660",
            species="mouse (sm-EAN), with a human in vitro antecedent",
            preparation="conditional knockout transgenic mice",
            result=(
                "MHC class II expression on endoneurial endothelial cells is essential for disease "
                "onset, implying a T-cell-receptor-driven directional cue for antigen-specific "
                "effector-memory CD4+ T-cell transmigration during immunosurveillance"
            ),
            supplies_a_rate=False,
        ),
    )


def the_receptor_axis_is_quantified_by_blockade() -> dict:
    """The owned blockade reductions, restated as what they show about the mode of entry."""
    return {
        "alpha_m_integrin_cd11b": BNB_ALPHA_M_BLOCKADE_REDUCTION,
        "icam_1": BNB_ICAM1_BLOCKADE_REDUCTION,
        "activation_fold": BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
        "owner": "l6_effector_rate_factorisation (report 197), PMID 22552879",
        "what_the_blockade_shows": (
            "that the traffic is receptor-driven rather than barrier leak -- report 197 already "
            "says so. What this module adds is the corollary report 197 did not draw: if the "
            "traffic is receptor-driven and the junctions stay intact (PMID 27460017), then an "
            "arm does not need to open anything, and the obstacle reports 215 and 216 identified "
            "is not the binding obstacle"
        ),
        "the_in_vivo_confirmation": (
            "PMID 27460017: 5 mg/kg anti-CD11b after disease onset in sm-EAN improved severity, "
            "electrophysiology and histopathology. A necessity result in a mouse, not a rate"
        ),
    }


def required_baseline_engagement() -> dict:
    """Invert report 203's required reach through report 197's activation fold.

    Both inputs are owned elsewhere and read here. The output is the **baseline** per-cycle
    endoneurial engagement a circulating mononuclear effector would need *before* cytokine
    activation, for the activated state to supply report 203's requirement.
    """
    from canine_onc.escape.l6_second_effector_composition import monte_carlo_the_second_effector

    mc = monte_carlo_the_second_effector()
    p95 = float(mc["required_reach_p95"])
    worst = float(mc["required_reach_max"])
    fold = BNB_TRAFFICKING_FOLD_ON_ACTIVATION
    return {
        "required_reach_p95": p95,
        "required_reach_worst_sampled": worst,
        "activation_fold": fold,
        "baseline_needed_at_p95": p95 / fold,
        "baseline_needed_at_the_worst_corner": worst / fold,
        "against_report_210s_figure": REQUIRED_NERVE_ENGAGEMENT / fold,
        "why_the_division_is_legitimate": (
            "report 203's requirement is a per-cycle engagement fraction of the endoneurial target "
            "population and PMID 22552879's fold is a multiplier on mononuclear leukocyte adhesion "
            "and migration at the same barrier. Both are about the same act -- a circulating "
            "mononuclear cell arriving in the endoneurium -- so the fold composes with the "
            "baseline. It is a LOWER bound on the fold ('> 3-fold'), used as such"
        ),
        "why_it_is_not_a_closure": (
            "the baseline is unmeasured in every species. The division converts one unmeasured "
            "quantity into another, smaller unmeasured quantity; it does not supply either. What "
            "it buys is that the missing object is now a BASELINE IMMUNOSURVEILLANCE RATE and no "
            "longer a mechanism and no longer a fold-change"
        ),
        "and_the_figures_disagree": THE_TWO_REQUIREMENT_FIGURES_GIVE_OPPOSITE_VERDICTS,
    }


def sweep_baseline_against_report_203() -> RobustnessResult:
    """Sweep the baseline immunosurveillance rate against report 203's p95 requirement."""
    needed = required_baseline_engagement()["baseline_needed_at_p95"]
    lo, hi = BASELINE_IMMUNOSURVEILLANCE_SWEEP
    return sweep(
        "baseline per-cycle endoneurial engagement by a circulating mononuclear effector",
        lo,
        hi,
        lambda baseline: baseline >= needed,
        contingent_on=(
            (
                "that PMID 22552879's more-than-three-fold activation effect, measured on human "
                "primary endoneurial endothelial cells in vitro under flow, composes with a "
                "baseline rate in canine peripheral nerve in vivo. Species and preparation both "
                "transfer"
            ),
            (
                "that the endothelium is in the activated state when the effector is circulating. "
                "A marking schedule that inflames the compartment supplies that condition -- "
                "report 197's argument -- and no canine measurement confirms it in nerve"
            ),
            (
                "that integrin engagement is sufficient. PMID 42851660 adds an MHC class II / "
                "T-cell-receptor directional requirement that this sweep does not price"
            ),
        ),
    )


def sweep_baseline_against_report_210() -> RobustnessResult:
    """The same sweep against report 210's figure. It returns the opposite verdict.

    This function exists to make the disagreement between the conjunct's two requirement figures
    executable rather than editorial. Nothing here chooses between them.
    """
    needed = REQUIRED_NERVE_ENGAGEMENT / BNB_TRAFFICKING_FOLD_ON_ACTIVATION
    lo, hi = BASELINE_IMMUNOSURVEILLANCE_SWEEP
    return sweep(
        "baseline per-cycle endoneurial engagement, against report 210's requirement",
        lo,
        hi,
        lambda baseline: baseline >= needed,
        contingent_on=(
            (
                "the same three stipulations as the report-203 sweep, plus the one that matters: "
                "that report 210's engagement fraction and report 203's per-cycle reach floor are "
                "the same kind of quantity. They are reported in different units and nothing in "
                "the package reconciles them"
            ),
        ),
    )


def a_car_construct_does_not_obviously_satisfy_the_cue() -> dict:
    """What the MHC class II result does to report 215's shortened cell-class transfer."""
    return {
        "the_cue": (
            "MHC class II-presented peptide on endoneurial endothelial cells, engaged by an "
            "antigen-specific effector-memory CD4+ T-cell receptor (PMID 42851660)"
        ),
        "the_problem_for_a_car": (
            "a CD19/CD20-directed engineered construct's receptor is directed at the tumour, not "
            "at an endothelial MHC class II-peptide complex. If the directional cue for entry into "
            "nerve is T-cell-receptor-driven, the construct does not obviously have it"
        ),
        "which_direction_this_runs": (
            "HARDER for a CAR-type construct and EASIER for an engineered memory-CD4 platform, "
            "which would carry a T-cell receptor of its own. Report 215's shortened cell-class "
            "transfer -- autoreactive infiltrate to engineered construct -- is therefore not one "
            "transfer but two, and they do not have the same cost"
        ),
        "what_the_package_prices": (
            "neither. No arm in ARM_TABLE is an engineered memory-CD4 platform, and no requirement "
            "anywhere in the package names an endothelial antigen-presentation condition"
        ),
        "the_honest_status": (
            "a named requirement with no price and no arm. It is recorded so that the integrin "
            "axis is not read as the whole gate"
        ),
    }


def the_correction_to_reports_215_and_216() -> dict:
    """State the correction rather than working around it."""
    return {
        "what_both_reports_concluded": (
            "that an induced barrier opening is a PRECONDITION for a trafficking arm, and that the "
            "package owns no arm that supplies one for the blood-nerve barrier"
        ),
        "what_is_withdrawn": (
            "the governing statement, not the evidence. Trafficking crosses intact junctions "
            "(PMID 27460017) and the activation that raises it leaves junctional adhesion "
            "molecule-A unchanged (PMID 22552879), so an opening is not a precondition and the "
            "absent barrier-modulation arm is not the binding obstacle"
        ),
        "what_stands": (
            "report 215's three canine series and their inflammation-conditional reading; report "
            "216's canine tracer results, its measured-not-absent systemic baseline for a SOLUTE, "
            "and its finding that the only canine-measured barrier-opening intervention is a "
            "lesion. All three remain correct for what they measure"
        ),
        "what_replaces_it": (
            "the precondition is the endothelium's ACTIVATION STATE, which report 197 already "
            "argues a marking schedule supplies, plus the effector's own adhesion repertoire -- "
            "and, per PMID 42851660, possibly an antigen-presentation cue the package does not "
            "price"
        ),
        "the_direction_of_the_finding": "EASIER, and it is the first of this sequence that is",
        "why_that_is_stated_explicitly": (
            "reports 213 to 216 each ran HARDER, and three of them corrected an earlier framing of "
            "my own. This one runs the other way, and saying so is the same discipline: the "
            "direction is read off the mechanism, not chosen"
        ),
        "and_it_still_closes_nothing": (
            "the baseline immunosurveillance rate is unmeasured, the activation state is "
            "unconfirmed in canine nerve, the antigen-presentation cue is unpriced, and the "
            "conjunct's two requirement figures disagree about the verdict. "
            "binding_stratum_served stays UNMET"
        ),
    }


def decide_trafficking_is_not_permeability() -> dict:
    """The whole finding, assembled. Reports status; asserts no closure."""
    evidence = mechanism_evidence()
    inversion = required_baseline_engagement()
    r203 = sweep_baseline_against_report_203()
    r210 = sweep_baseline_against_report_210()
    return {
        "pmids": tuple(e.pmid for e in evidence),
        "none_is_canine": all("canine" not in e.species for e in evidence),
        "no_result_supplies_a_rate": all(not e.supplies_a_rate for e in evidence),
        "trafficking_crosses_intact_junctions": TRAFFICKING_CROSSES_INTACT_JUNCTIONS,
        "the_activation_did_not_alter_jam_a": THE_ACTIVATION_DID_NOT_ALTER_JAM_A,
        "an_induced_opening_is_not_the_precondition": AN_INDUCED_OPENING_IS_NOT_THE_PRECONDITION,
        "the_mhc_class_ii_directional_cue": THE_MHC_CLASS_II_DIRECTIONAL_CUE,
        "receptor_axis": the_receptor_axis_is_quantified_by_blockade(),
        "inversion": inversion,
        "sweep_against_report_203": r203.verdict.name,
        "sweep_against_report_203_closed_fraction": r203.closed_fraction,
        "sweep_against_report_210": r210.verdict.name,
        "sweep_against_report_210_closed_fraction": r210.closed_fraction,
        "the_two_requirement_figures_give_opposite_verdicts": (
            THE_TWO_REQUIREMENT_FIGURES_GIVE_OPPOSITE_VERDICTS
        ),
        "the_car_cue_problem": a_car_construct_does_not_obviously_satisfy_the_cue(),
        "correction": the_correction_to_reports_215_and_216(),
        "conjunct": {
            "conjunct": "binding_stratum_served",
            "status": "UNMET",
            "route_status": "PARTIAL",
            "programme_verdict": "NOT DURABLE",
            "what_is_now_missing": (
                "a baseline per-cycle endoneurial engagement rate for a circulating mononuclear "
                "effector, in any species; confirmation that the canine endoneurial endothelium "
                "activates as the human one does; a price for the MHC class II cue; and a "
                "reconciliation of the conjunct's two requirement figures"
            ),
            "what_is_no_longer_missing": (
                "a mechanism of entry, a fold-change for it, and a barrier-opening arm -- the "
                "last because no opening is required"
            ),
            "nothing_here_promotes_an_open_route": (
                "Invariant 7: an open route is never promoted to closed. A requirement that "
                "becomes smaller and better-specified is not a requirement that is met"
            ),
        },
        "read_the_program_summary_do_not_assert_it": (
            "program_closure_summary() remains the only statement of the verdict. L6 is PARTIAL "
            "and the lymphoma programme is NOT DURABLE."
        ),
    }


def trafficking_is_not_permeability_claim() -> Claim:
    """The gradeable claim: a mechanism correction, and an inversion that closes nothing."""
    inversion = required_baseline_engagement()
    return Claim(
        name="l6-trafficking-is-not-permeability",
        statement=(
            f"Mononuclear leukocytes cross the blood-nerve barrier paracellularly through INTACT "
            f"endoneurial microvascular junctions (PMID 27460017), and the cytokine activation "
            f"that raises that traffic more than three-fold leaves junctional adhesion molecule-A "
            f"unchanged (PMID 22552879). Entry is therefore adhesion-receptor-driven and requires "
            f"no barrier opening, which withdraws the governing statement of reports 215 and 216 "
            f"without disturbing their evidence. Inverting report 203's 95th-percentile required "
            f"per-cycle reach through report 197's activation fold leaves a required BASELINE "
            f"engagement of {inversion['baseline_needed_at_p95']:.6f} per cycle, unmeasured in "
            f"every species. PMID 42851660 adds an MHC class II directional requirement the "
            f"package does not price, and the conjunct's two requirement figures give opposite "
            f"robustness verdicts. binding_stratum_served stays UNMET."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 27460017; PMID 22552879; PMID 42851660; activation fold and blockade "
                "reductions from l6_effector_rate_factorisation (report 197); required reach from "
                "l6_second_effector_composition (report 203); report 210's figure from "
                "l6_arm_access_resolution"
            ),
            note=(
                "A mechanism correction plus an inversion, not a closure. The inversion converts "
                "one unmeasured quantity into a smaller unmeasured quantity and supplies neither. "
                "No transferred_value is recorded because the quantity that would transfer -- a "
                "baseline engagement rate -- does not exist in the source species either. "
                "Invariant 7: no open route is promoted here."
            ),
            transfer_direction=(
                "human AIDP sural nerve, human primary endoneurial endothelial cells in vitro and "
                "murine experimental autoimmune neuritis -> canine peripheral nerve in "
                "neurolymphomatosis. The mechanism transfer is FAVOURABLE to the route, which is "
                "why it is flagged: it withdraws an obstacle rather than adding one, and a "
                "favourable transfer across three species and two preparations is the kind this "
                "package refuses when it is load-bearing. It is not load-bearing here, because "
                "nothing closes"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the sealed distal endoneurium, which under report 120's rule sets the "
                "requirement. The fraction is of the evidence base and not of any population, "
                "following l6_diseased_nerve_permeability's convention"
            ),
            stipulated_inputs=(
                "that a human in vitro activation fold composes with a canine in vivo baseline",
                (
                    "that the canine endoneurial endothelium is in the activated state while the "
                    "effector circulates"
                ),
                "that integrin engagement is sufficient, which PMID 42851660 puts in doubt",
            ),
        ),
        load_bearing=False,
        tags=("L6", "binding_stratum_served", "mechanism", "correction", "report-217"),
    )


def what_the_mechanism_does_not_establish() -> tuple[str, ...]:
    """Thirteen limits. The first is the one that governs everything else."""
    return (
        (
            "NONE OF THE THREE MECHANISM RESULTS IS CANINE. PMID 27460017 is human sural nerve "
            "plus a murine model, PMID 22552879 is human cells in vitro, PMID 42851660 is murine. "
            "The package's canine evidence for this stratum is presence and localisation (report "
            "215) and tracer crossing (report 216); the mechanism of entry is transferred."
        ),
        (
            "THAT THE CONJUNCT MOVES. binding_stratum_served stays UNMET, L6 stays PARTIAL, the "
            "programme stays NOT DURABLE. A requirement that becomes smaller and better-specified "
            "is not a requirement that is met."
        ),
        (
            "A BASELINE IMMUNOSURVEILLANCE RATE. The inversion's output is what the baseline would "
            "have to be, not what it is, and no experiment in any species measures the per-cycle "
            "engagement of peripheral nerve by circulating mononuclear cells."
        ),
        (
            "THAT THE ENDOTHELIUM IS ACTIVATED WHEN IT NEEDS TO BE. Report 197 argues a marking "
            "schedule supplies the activated state, and that argument is not a canine measurement "
            "of endoneurial endothelial ICAM-1 or selectin induction, which exists for no dog."
        ),
        (
            "THAT INTEGRIN ENGAGEMENT IS SUFFICIENT. PMID 42851660's MHC class II result says a "
            "directional antigen-presentation cue may also be necessary, and this package prices "
            "no arm against it."
        ),
        (
            "THAT A CD19/CD20-DIRECTED CONSTRUCT CARRIES THE CUE. Its receptor is directed at the "
            "tumour. Report 215's shortened cell-class transfer splits into two transfers of "
            "unequal cost -- harder for a CAR-type construct, easier for an engineered memory-CD4 "
            "platform -- and the package contains neither arm."
        ),
        (
            "THAT REPORTS 215 AND 216 WERE WRONG ABOUT WHAT THEY MEASURED. They were not. What is "
            "withdrawn is the governing statement both ended on. The canine series, the tracer "
            "results and the lesion finding all stand."
        ),
        (
            "THAT THE THREE-FOLD IS A CEILING OR A POINT ESTIMATE. PMID 22552879 reports '> "
            "3-fold', so 3.0 is the paper's own lower bound and report 197 uses it as such. "
            "Nothing here raises it, and a larger true fold would lower the required baseline."
        ),
        (
            "THAT THE INVERSION IS UNIT-SAFE BEYOND ITS OWN STIPULATION. It composes a multiplier "
            "on in vitro adhesion-and-migration counts with a per-cycle engagement fraction of an "
            "in vivo target population. The stipulation is declared on both sweeps; it is not "
            "demonstrated."
        ),
        (
            "A VERDICT FOR THE CONJUNCT, BECAUSE THE CONJUNCT DISAGREES WITH ITSELF. The same "
            "sweep is ROBUSTLY_OPEN against report 210's figure and PARAMETER_SENSITIVE against "
            "report 203's. Report 216 recorded that defect as its limit 9 and this module makes it "
            "executable. Neither figure is chosen here."
        ),
        (
            "THAT THE BLOCKADE REDUCTIONS BOUND AN ENGINEERED EFFECTOR. 59% and 64.2% are "
            "reductions in Guillain-Barre patient mononuclear leukocyte trafficking. They show the "
            "mode of entry, not the magnitude for any therapeutic cell."
        ),
        (
            "ANY CHANGE TO _decide_l6 OR TO ARM_TABLE. No arm is added, no rate is repriced, and "
            "the deciding predicate still prices systemic compartment penetration. Report 210's "
            "per-stratum, and now per-direction, cns_access repair is still named and not built."
        ),
        (
            "THAT THE LESION FINDING IS IRRELEVANT. Report 216's compression series still bound "
            "the interstitial route, which is the route a systemic small molecule or antibody "
            "takes. This module is about a cellular arm, and the chemotherapeutic arm's barrier "
            "conjunct is untouched by any of it."
        ),
    )
