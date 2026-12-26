"""L6 term 7: the blockade constant is measured, in dog, in the platform's own source.

Report 152. Corrects part of report 151 and replaces its dimensionless requirement with a
concentration.

Report 151 withdrew an inadmissible refusal and left the brake term as a requirement on
``R = C_plasma / K_D``, stating that "no K_D for a canine SIRPalpha construct is in hand -- the same
absence :mod:`l6_effector_reach` recorded". **That statement was inherited, not checked.** The
platform's load-bearing source for this whole arm, PMID 27856424, is open access and reports the
constants directly. According to PubMed it states:

* CV1-hIgG4 binds canine CD47 with an **EC50 of 741 pM (56.33 ng/mL)**;
* CV1-hIgG4 antagonises the canine CD47/SIRPalpha interaction with an **IC50 of 2.92 nM
  (405.2 ng/mL)**, measured in competition against 50 nM canine SIRPalpha tetramers;
* **Hu5F9-G4 "was unable to antagonize canine CD47 even at the highest concentration tested"**
  (10 ug/mL), because of "its weaker affinity for canine CD47";
* the in vivo arm dosed **250 ug of CV1-hIgG4 daily per mouse**.

Eighteen reports asserted the absence of a number that was in the paper they all cite.

Two corrections and one conversion
----------------------------------

**Correction 1 -- report 151's carried route does not apply to this agent.** Report 151 built a
route in which "a monocyte in the bloodstream sees the full plasma concentration of a SIRPalpha
antagonist and loads its own SIRPalpha", then crosses carrying the complex. CV1 is a SIRPalpha-*
derived* protein that **binds CD47 on the target cell**; it does not occupy macrophage SIRPalpha.
The carried route is therefore mechanistically wrong for CV1 and is withdrawn for it. It remains
coherent for an **anti-SIRPalpha** agent, a different and real class, and it was already reported as
the minor contributor (8.35% of closures), so withdrawing it costs the arm little. What it costs is
a claim, and the claim is withdrawn rather than quietly left standing.

**Correction 2 -- the glioma bracket's reference agent does not work on dog CD47.** The resident
phagocytic bracket is built from PMID 30602457, which dosed **Hu5F9-G4**. PMID 27856424 reports that
this agent cannot antagonise canine CD47 at all. Report 150 showed the bracket's *lineage* is the
inefficient one; this adds that its *reagent* is inactive in the species the route is about. Both
caveats point the same way -- the bracket understates what CV1 would do in a dog -- but the bracket
can no longer be read as "the rate this agent produces", only as "a rate some blockade produced in
another lineage with another reagent".

**The conversion.** Using the functional constant, the fraction of the CD47/SIRPalpha interaction
blocked at compartment concentration ``C`` is ``C/(C + IC50)``. Inverting at the fraction
:func:`l6_carried_blockade.required_blocked_fraction` computes (written there, not restated
here -- a number in prose with no owner is the defect form report 140 tracks):

====================================  ================
compartment concentration required    1.24927 nM
plasma concentration required         **624.63 nM**
in mass terms                         47.48-86.68 ug/mL
====================================  ================

The mass figure is a **bracket, not a point**, because the paper's own two ng/mL conversions imply
different molecular weights: 56.33 ng/mL per 741 pM gives 76.019 kDa, while 405.2 ng/mL per 2.92 nM
gives 138.767 kDa, a ratio of 1.8254. That is a discrepancy in the source, recorded here rather than
resolved by picking the convenient one. The molar requirement is unambiguous and is what the module
computes; the mass range is reported for orientation only.

Why IC50 is the conservative choice
-----------------------------------
An IC50 measured in competition against a fixed ligand concentration overstates the intrinsic
affinity: by Cheng-Prusoff, ``K_i = IC50 / (1 + [L]/K_L)``, so ``K_i <= IC50`` whenever competitor is
present, and PMID 27856424's assay used 50 nM SIRPalpha tetramers. ``K_L`` for the tetramer is not
reported, so ``K_i`` is not computed here; only its direction is used. Using IC50 therefore demands
**more** drug than the true constant would, which is the right error to make.

What this settles and what it does not
--------------------------------------
It settles the constant. The term is no longer a requirement on a dimensionless ratio of two
unmeasured quantities; it is a requirement on **one** quantity -- the plasma concentration of a named
agent achievable in a dog at a tolerated dose. PMID 27856424 reports the murine dose (250 ug daily)
and does **not** report an achieved plasma concentration in any species, so the comparison still
needs a canine pharmacokinetic measurement, and a murine dose cannot be converted into a canine
exposure without one. The route is **not** moved.

Mathematical assumptions
------------------------
Single-site competitive blockade at equilibrium, ``blocked = C/(C + IC50)``; the 0.002 coefficient
applied as a concentration ratio, which is what it is. No new constitutive law and no PK model: this
module deliberately contains no absorption, distribution or clearance, because fitting one to a
murine dose and reading it as a canine exposure is the substitution invariant 2 forbids.

Limitations
-----------
The 0.002 coefficient is transferred from a caninised anti-CD20 monoclonal (~150 kDa) to a smaller
Fc fusion (76-139 kDa by the source's own inconsistent conversions). Smaller proteins generally
penetrate better, so the transfer is conservative in direction, but no penetration measurement for
CV1-hIgG4 exists in any compartment. The required blockade fraction still rests on the glioma-derived
rate bracket, now carrying two scope caveats. The linear rate-versus-blockade map stipulated by
report 151 is unchanged and still stipulated.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_carried_blockade import required_blocked_fraction

__all__ = [
    "CANINE_BINDING_EC50_NM",
    "CANINE_BLOCKADE_IC50_NM",
    "COMPETITOR_TETRAMER_NM",
    "EC50_MASS_NG_PER_ML",
    "HU5F9_DOES_NOT_ANTAGONISE_CANINE_CD47",
    "IC50_MASS_NG_PER_ML",
    "MURINE_DAILY_DOSE_UG",
    "THE_CARRIED_ROUTE_IS_WITHDRAWN_FOR_THIS_AGENT",
    "THE_CONSTANT_WAS_IN_THE_SOURCE_ALL_ALONG",
    "BlockadeRequirement",
    "blockade_requirement",
    "blocked_fraction_at",
    "compartment_concentration_required_nm",
    "decide_measured_blockade_constant",
    "ic50_is_the_conservative_constant",
    "implied_molecular_weight_kda",
    "measured_blockade_constant_claim",
    "plasma_concentration_required_nm",
    "plasma_requirement_mass_bracket_ug_per_ml",
    "the_bracket_reagent_is_inactive_in_dogs",
    "the_source_conversions_disagree",
    "what_remains_after_the_constant",
]


#: PMID 27856424: "CV1-hIgG4 demonstrated potent antagonism of canine CD47 with an IC_50_ of
#: 2.92 nM" against canine SIRPalpha tetramers. The FUNCTIONAL constant -- blockade of the
#: CD47/SIRPalpha interaction, which is what the brake term needs.
CANINE_BLOCKADE_IC50_NM: float = 2.92

#: The same figure in mass units as the source gives it: "2.92 nM (405.2 ng/mL)".
IC50_MASS_NG_PER_ML: float = 405.2

#: PMID 27856424: "The EC_50_ of binding for CV1-hIgG4 was 741 pM", i.e. binding to canine CD47
#: displayed on yeast. Reported for completeness; the functional IC50 is what is used.
CANINE_BINDING_EC50_NM: float = 0.741

#: The same figure in mass units as the source gives it: "741 pM (56.33 ng/mL)".
EC50_MASS_NG_PER_ML: float = 56.33

#: Canine SIRPalpha tetramer concentration in the competition assay, per the source's methods.
#: Present only to record that the IC50 is a competitive one, so K_i <= IC50.
COMPETITOR_TETRAMER_NM: float = 50.0

#: PMID 27856424's in vivo monotherapy dose: "250 ug CV1-hIgG4 daily" per mouse. Recorded because
#: it is the dose behind the censored survival this platform prices, and NOT used to infer an
#: exposure: no achieved plasma concentration is reported in any species.
MURINE_DAILY_DOSE_UG: float = 250.0


THE_CONSTANT_WAS_IN_THE_SOURCE_ALL_ALONG: str = (
    "Reports 134 through 151 asserted that no K_D for a canine SIRPalpha/CD47 construct was in hand, "
    "and report 151 built its entire model in the dimensionless R = C_plasma/K_D to avoid naming a "
    "concentration. PMID 27856424 -- the paper every one of those reports cites as the load-bearing "
    "canine source -- is open access and reports an IC50 of 2.92 nM for antagonism of canine CD47 "
    "and an EC50 of 741 pM for binding it. The absence was inherited language, repeated across "
    "eighteen reports, and never checked against the full text of the paper it was about."
)

THE_CARRIED_ROUTE_IS_WITHDRAWN_FOR_THIS_AGENT: str = (
    "Report 151 had a monocyte load 'its own SIRPalpha' from plasma and carry the complex across the "
    "blood-nerve barrier. CV1 is a SIRPalpha-DERIVED protein that binds CD47 on the TARGET cell; it "
    "does not occupy macrophage SIRPalpha, so there is nothing for the effector to load. The route "
    "is withdrawn for CV1. It stays coherent for an anti-SIRPalpha agent, which is a real and "
    "different class, and report 151 had already measured it as the minor contributor at 8.35% of "
    "closures -- so what is lost is a claim, not the arm."
)

HU5F9_DOES_NOT_ANTAGONISE_CANINE_CD47: str = (
    "PMID 27856424: 'Due to its weaker affinity for canine CD47, Hu5F9-G4 was unable to antagonize "
    "canine CD47 even at the highest concentration tested' (10 ug/mL). The resident phagocytic "
    "bracket this route depends on is built from PMID 30602457, which dosed Hu5F9-G4. Report 150 "
    "established that the bracket's LINEAGE is the inefficient one; this establishes that its "
    "REAGENT is inactive in the species the route is about. Both caveats run toward understatement, "
    "but the bracket can no longer be read as the rate CV1 would produce in a dog."
)


@dataclass(frozen=True)
class BlockadeRequirement:
    """The concentration requirement implied by the measured canine constant."""

    required_fraction: float
    ic50_nm: float
    reach_coefficient: float
    compartment_nm: float
    plasma_nm: float

    def __post_init__(self) -> None:
        if not 0.0 < self.required_fraction < 1.0:
            raise ValueError("required fraction must lie strictly in (0, 1)")
        for label, value in (
            ("ic50_nm", self.ic50_nm),
            ("reach_coefficient", self.reach_coefficient),
            ("compartment_nm", self.compartment_nm),
            ("plasma_nm", self.plasma_nm),
        ):
            if value <= 0.0:
                raise ValueError(f"{label} must be positive")

    @property
    def fold_over_the_ic50(self) -> float:
        """How far above the functional constant the plasma level must sit."""
        return self.plasma_nm / self.ic50_nm


def blocked_fraction_at(concentration_nm: float) -> float:
    """``C/(C + IC50)``: fraction of the canine CD47/SIRPalpha interaction blocked."""
    if concentration_nm < 0.0:
        raise ValueError("concentration cannot be negative")
    return concentration_nm / (concentration_nm + CANINE_BLOCKADE_IC50_NM)


def compartment_concentration_required_nm() -> float:
    """Invert the blockade curve at the required fraction."""
    fraction = required_blocked_fraction()
    return CANINE_BLOCKADE_IC50_NM * fraction / (1.0 - fraction)


def plasma_concentration_required_nm() -> float:
    """Divide by the reach coefficient, which is a concentration ratio and is used as one."""
    return compartment_concentration_required_nm() / cd47_arm_cns_access()


def blockade_requirement() -> BlockadeRequirement:
    """Assemble the requirement from the measured constant and the owned coefficient."""
    return BlockadeRequirement(
        required_fraction=required_blocked_fraction(),
        ic50_nm=CANINE_BLOCKADE_IC50_NM,
        reach_coefficient=cd47_arm_cns_access(),
        compartment_nm=compartment_concentration_required_nm(),
        plasma_nm=plasma_concentration_required_nm(),
    )


# ---------------------------------------------------------------------------
# The source's two conversions disagree
# ---------------------------------------------------------------------------


def implied_molecular_weight_kda(mass_ng_per_ml: float, molar_nm: float) -> float:
    """Molecular weight implied by a reported (mass, molar) pair, in kDa."""
    if mass_ng_per_ml <= 0.0 or molar_nm <= 0.0:
        raise ValueError("both the mass and molar figures must be positive")
    return mass_ng_per_ml / molar_nm


def the_source_conversions_disagree() -> dict[str, object]:
    """The paper's two ng/mL conversions imply molecular weights differing by 1.83-fold."""
    from_ec50 = implied_molecular_weight_kda(EC50_MASS_NG_PER_ML, CANINE_BINDING_EC50_NM)
    from_ic50 = implied_molecular_weight_kda(IC50_MASS_NG_PER_ML, CANINE_BLOCKADE_IC50_NM)
    return {
        "kda_implied_by_the_ec50_pair": round(from_ec50, 3),
        "kda_implied_by_the_ic50_pair": round(from_ic50, 3),
        "ratio": round(from_ic50 / from_ec50, 4),
        "pairs_as_published": {
            "741 pM": f"{EC50_MASS_NG_PER_ML} ng/mL",
            "2.92 nM": f"{IC50_MASS_NG_PER_ML} ng/mL",
        },
        "resolved_here": False,
        "why_not": (
            "picking one would be choosing a molecular weight for a published protein on the basis "
            "of which figure is convenient. The molar requirement is unambiguous and is what this "
            "module computes; the mass range is reported for orientation and carries no verdict"
        ),
        "possible_causes_not_adjudicated": (
            "monomer versus bivalent-Fc species, glycosylation, or an arithmetic slip in one of the "
            "two parentheticals -- the source does not say which"
        ),
    }


def plasma_requirement_mass_bracket_ug_per_ml() -> tuple[float, float]:
    """The plasma requirement in mass terms, bracketed by the two implied molecular weights."""
    plasma_nm = plasma_concentration_required_nm()
    weights = (
        implied_molecular_weight_kda(EC50_MASS_NG_PER_ML, CANINE_BINDING_EC50_NM),
        implied_molecular_weight_kda(IC50_MASS_NG_PER_ML, CANINE_BLOCKADE_IC50_NM),
    )
    masses = tuple(plasma_nm * w / 1000.0 for w in weights)
    return (min(masses), max(masses))


# ---------------------------------------------------------------------------
# Honesty about the constant and the corrections
# ---------------------------------------------------------------------------


def ic50_is_the_conservative_constant() -> dict[str, object]:
    """Cheng-Prusoff direction: a competitive IC50 demands more drug than the true K_i."""
    return {
        "constant_used_nm": CANINE_BLOCKADE_IC50_NM,
        "measured_in_competition_against_nm": COMPETITOR_TETRAMER_NM,
        "cheng_prusoff": "K_i = IC50 / (1 + [L]/K_L), so K_i <= IC50 whenever competitor is present",
        "k_l_reported": False,
        "k_i_computed_here": False,
        "direction_only": True,
        "consequence": (
            "using IC50 as the half-blockade constant demands MORE drug than the intrinsic affinity "
            "would, so the concentration requirement derived here is an upper bound on the true one"
        ),
    }


def the_bracket_reagent_is_inactive_in_dogs() -> dict[str, object]:
    """Correction 2: the rate bracket's reference agent cannot block canine CD47."""
    return {
        "bracket_source": "PMID 30602457",
        "bracket_reagent": "Hu5F9-G4",
        "reagent_antagonises_canine_cd47": False,
        "quote": HU5F9_DOES_NOT_ANTAGONISE_CANINE_CD47,
        "highest_concentration_tested_ug_per_ml": 10.0,
        "caveats_now_on_the_bracket": (
            "lineage: measured on non-haematopoietic glioma, the inefficient lineage (report 150)",
            "reagent: Hu5F9-G4 does not antagonise canine CD47 at all (this report)",
        ),
        "both_run_toward": "understatement",
        "but": (
            "the bracket can no longer be read as the rate CV1 would produce in a dog, only as a "
            "rate some blockade produced in another lineage with another reagent"
        ),
    }


def what_remains_after_the_constant() -> tuple[str, ...]:
    """The residue. One pharmacokinetic number, and the caveats that survive it."""
    requirement = blockade_requirement()
    low, high = plasma_requirement_mass_bracket_ug_per_ml()
    return (
        (
            f"A canine plasma concentration for CV1-hIgG4. The requirement is "
            f"{requirement.plasma_nm:.2f} nM ({low:.2f}-{high:.2f} ug/mL), which is "
            f"{requirement.fold_over_the_ic50:.1f}-fold over the functional IC50. PMID 27856424 "
            f"reports the murine dose ({MURINE_DAILY_DOSE_UG:.0f} ug daily) and no achieved plasma "
            "concentration in any species. A murine dose cannot be converted into a canine exposure "
            "without a canine PK measurement, and this module deliberately contains no PK model."
        ),
        (
            "The 0.002 coefficient is itself transferred, from a caninised anti-CD20 monoclonal "
            "(~150 kDa) to a smaller Fc fusion (76-139 kDa by the source's own disagreeing "
            "conversions). Smaller proteins generally penetrate better, so the direction is "
            "conservative, but no penetration measurement for CV1-hIgG4 exists in any compartment."
        ),
        (
            "The required blockade fraction rests on the glioma-derived rate bracket, which now "
            "carries two scope caveats: wrong lineage (report 150) and a reagent inactive on canine "
            "CD47 (this report)."
        ),
        (
            "The linear rate-versus-blockade map stipulated by report 151 is unchanged and still "
            "stipulated. No phagocytic threshold against graded blockade has been measured."
        ),
        (
            "Report 151's carried route is withdrawn for CV1 and survives only for an "
            "anti-SIRPalpha agent, for which no canine constant, canine rate or canine PK exists."
        ),
    )


def decide_measured_blockade_constant() -> dict[str, object]:
    """Decide what the measured constant moves. It replaces a ratio with a concentration."""
    requirement = blockade_requirement()
    low, high = plasma_requirement_mass_bracket_ug_per_ml()
    return {
        "constant_found_in_the_platforms_own_source": True,
        "functional_ic50_nm": CANINE_BLOCKADE_IC50_NM,
        "binding_ec50_nm": CANINE_BINDING_EC50_NM,
        "species_of_the_constant": "canine (canine CD47, canine SIRPalpha tetramers)",
        "required_blockade_fraction": round(requirement.required_fraction, 6),
        "compartment_concentration_required_nm": round(requirement.compartment_nm, 5),
        "plasma_concentration_required_nm": round(requirement.plasma_nm, 2),
        "plasma_requirement_ug_per_ml": (round(low, 2), round(high, 2)),
        "fold_over_the_ic50": round(requirement.fold_over_the_ic50, 1),
        "requirement_is_now_a_concentration_not_a_ratio": True,
        "corrections_published": (
            (
                "report 151's carried route is withdrawn for CV1 (it binds target CD47, not "
                "effector SIRPalpha)"
            ),
            "the rate bracket's reagent Hu5F9-G4 does not antagonise canine CD47",
        ),
        "unmeasured_quantities_remaining": 1,
        "the_remaining_quantity": "canine plasma concentration of CV1-hIgG4 at a tolerated dose",
        "route_verdict": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "the arm stops depending on a dimensionless ratio of two unmeasured quantities and "
            "depends instead on one pharmacokinetic quantity, against a blockade constant that is "
            "measured, canine, and was in the platform's own load-bearing source the whole time"
        ),
        "what_did_not_move": (
            "no canine PK for this agent exists, the reach coefficient is transferred from a "
            "different and larger molecule, the rate bracket carries two scope caveats, and the "
            "rate-versus-blockade map is still stipulated. One unmeasured number is not zero."
        ),
    }


@lru_cache(maxsize=1)
def measured_blockade_constant_claim() -> Claim:
    """The gradeable claim: the constant is measured in dog, and the requirement is a concentration."""
    decision = decide_measured_blockade_constant()
    low, high = plasma_requirement_mass_bracket_ug_per_ml()
    return Claim(
        name="the canine blockade constant is measured and fixes a concentration requirement",
        statement=(
            "PMID 27856424 reports that CV1-hIgG4 antagonises canine CD47 with an IC50 of "
            f"{CANINE_BLOCKADE_IC50_NM} nM against canine SIRPalpha tetramers, and binds canine CD47 "
            f"with an EC50 of {CANINE_BINDING_EC50_NM} nM. Reports 134-151 asserted no such constant "
            "was in hand. With it, the required "
            f"{decision['required_blockade_fraction']} blockade fraction needs "
            f"{decision['compartment_concentration_required_nm']} nM in the compartment and "
            f"{decision['plasma_concentration_required_nm']} nM in plasma "
            f"({low:.2f}-{high:.2f} ug/mL) at the owned reach coefficient of "
            f"{cd47_arm_cns_access()}. IC50 is used rather than K_i, which by Cheng-Prusoff makes "
            "the requirement an upper bound. Two corrections accompany this: report 151's carried "
            "route is withdrawn for CV1, which binds target CD47 rather than effector SIRPalpha; and "
            "the rate bracket's reagent Hu5F9-G4 is reported unable to antagonise canine CD47 at "
            "all. The term now turns on ONE unmeasured quantity -- canine plasma concentration at a "
            "tolerated dose -- not on a ratio of two. That is not closure."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMID 27856424 (Weiskopf et al., Cancer Immunol Res 2016), full text via PMC5454476: "
                "IC50 2.92 nM (405.2 ng/mL) in competition against 50 nM canine SIRPalpha tetramers; "
                "EC50 741 pM (56.33 ng/mL); Hu5F9-G4 inactive against canine CD47 at 10 ug/mL; "
                "in vivo 250 ug CV1-hIgG4 daily per mouse"
            ),
            scope="population",
            note=(
                "The constants are canine and measured, which is why this claim is graded MEASURED. "
                "The CONCENTRATION REQUIREMENT derived from them is arithmetic over those constants "
                "and the transferred 0.002 reach coefficient, and the coefficient's transfer from a "
                "~150 kDa monoclonal to a 76-139 kDa fusion is not measured. The source's two "
                "mass/molar pairs imply molecular weights differing 1.83-fold, which is recorded "
                "and not resolved, so the mass bracket carries no verdict."
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "report-152", "self-correction"),
    )
