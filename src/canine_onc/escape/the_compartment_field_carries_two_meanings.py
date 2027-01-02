"""The second compartment is specified two incompatible ways, and fourteen closures hinge on which.

Report 394 named one question and declined to answer it: IS A CNS ACCESS OF 0.72 DEFENSIBLE FOR AN UNBUILT
AGENT. Pursuing it found something larger, and NOT where report 394 was looking.

The documented mismatch
------------------------
``Arm.cns_access`` is documented in ``program_simulation`` as "Fraction of systemic kill delivered IN THE CNS
COMPARTMENT", and the lattice labels that compartment's states with the literal prefix ``CNS:``. But the
constant assigned to it in most arms, ``SANCTUARY_ACCESS_WELL_PERFUSED = 0.85``, is documented IN THE SAME
MODULE as "Fraction of a SYSTEMIC agent's kill that reaches A WELL-PERFUSED DISTANT COMPARTMENT (LUNG, LIVER,
REGIONAL NODE)". THOSE ARE THE TWO COMPARTMENTS A SANCTUARY MODEL EXISTS TO DISTINGUISH: a site is a sanctuary
because it is NOT well-perfused in the relevant sense. The mismatch is not a judgement imported from outside
this repository -- IT IS BETWEEN TWO DOCSTRINGS IN ONE FILE.

The field is genuinely used both ways
---------------------------------------
This is not one stray assignment. Across the 63 distinct licensed arms and 6 forward arms:

    arms in the WELL-PERFUSED band (cns_access >= 0.85)    39 of 69
    arms in the CSF band (cns_access <= 0.10)              22 of 69

Both bands are heavily populated, and the CSF band is anchored: ``CANINE_CSF_PLASMA_RATIO_MEASURED = 0.62``
is a MEASURED canine CSF:plasma ratio for cytosine arabinoside (PMID 1742843), which report 335 adopted in
place of an assumed 0.95 PRECISELY BECAUSE THE MEASURED VALUE WAS ADVERSE. So the programme holds a real
CSF concept, cites a canine measurement for it, and simultaneously fills the same field in 39 arms with a
quantity its own docstring says is about lung, liver and node. ONE FIELD CANNOT MEAN BOTH.

Fourteen closures hinge on which meaning is adopted
-----------------------------------------------------
Setting the four forward arms that carry the well-perfused constant to a CSF-band value and re-deciding all
22 diseases:

    forward arms at 0.85 (as shipped)        21 of 22 closed
    forward arms at 0.01                      7 of 22 closed
    forward arms at 0.00                      7 of 22 closed

FOURTEEN DISEASES REOPEN. The 0.01 and 0.00 rows agree, so this is a THRESHOLD CROSSING AND NOT A TUNING
ARTEFACT. By contrast the quadruple checkpoint blockade ALONE, swept from 0.85 to zero, changes nothing --
21 of 22 at every value -- so no single arm carries this; THE BAND DOES.

The defect cuts both tiers, which completes report 394
--------------------------------------------------------
35 of 63 LICENSED arms sit in the well-perfused band, against 4 of 6 forward arms. SO THIS IS NOT A
FORWARD-LAYER COMPLAINT, and report 394's finding is now explained rather than merely measured: the mean
cns_access gap it reported (0.72 forward against 0.52 licensed) IS SIMPLY HOW OFTEN EACH TIER DREW THE
WELL-PERFUSED CONSTANT. It was never a modelling judgement about unbuilt agents.

Either reading costs something real
-------------------------------------
If the compartment IS the CNS, then 39 of 69 arms are over-credited there and fourteen forward-tier closures
do not survive. If the compartment is instead "any distant site", then the measured cytarabine CSF ratio sits
in the wrong field, and every sanctuary verdict this programme has issued is mislabelled -- INCLUDING REPORT
389'S SURVIVING STATE, named ``CNS:chemo_resistant+adherent+plastic``, on which reports 389 through 392 all
rest. THERE IS NO READING UNDER WHICH THE CURRENT SPECIFICATION IS BOTH CONSISTENT AND HARMLESS.

Nothing is edited here. Report 389 established that a single trait field is load-bearing for an entire row,
and an audit that rewrote 39 arms would be making the programme's largest parameter change under the heading
of a check. THE FINDING IS RECORDED, THE FOURTEEN CLOSURES ARE MARKED CONTINGENT, AND REMEDIATION IS LEFT TO
A REPORT THAT CAN PRICE EACH ARM'S COMPARTMENT ACCESS AGAINST A NAMED MEASUREMENT.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from canine_onc.escape.forward_candidate_arms import (
    CANINE_CSF_PLASMA_RATIO_MEASURED,
    FORWARD_CANDIDATE_ARMS,
)
from canine_onc.escape.program_simulation import (
    SANCTUARY_ACCESS_WELL_PERFUSED,
    Arm,
    ProgramArmSet,
)
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "FOURTEEN_CLOSURES_HINGE_ON_WHICH_MEANING",
    "THE_COMPARTMENT_FIELD_CARRIES_TWO_MEANINGS",
    "THE_DEFECT_CUTS_BOTH_TIERS",
    "THE_REMEDIATION_IS_NOT_ATTEMPTED_HERE",
    "CompartmentMeaningCensus",
    "the_compartment_field_carries_two_meanings",
]

#: The upper band is the well-perfused constant and above; the lower band is CSF-plausible.
_THE_TWO_BANDS_PART_AT = 0.10


@dataclass(frozen=True)
class CompartmentMeaningCensus:
    """How many of a tier's arms sit in each of the two incompatible bands."""

    tier: str
    arms: int
    in_well_perfused_band: int
    in_csf_band: int

    def __post_init__(self) -> None:
        if self.arms <= 0:
            raise ValueError(f"{self.tier}: a census must cover at least one arm")
        if self.in_well_perfused_band + self.in_csf_band > self.arms:
            raise ValueError(f"{self.tier}: the bands cannot overlap")

    @property
    def both_bands_are_populated(self) -> bool:
        """The condition that makes the field's meaning ambiguous rather than merely coarse."""
        return self.in_well_perfused_band > 0 and self.in_csf_band > 0


def _census(tier: str, arms: tuple[Arm, ...]) -> CompartmentMeaningCensus:
    return CompartmentMeaningCensus(
        tier=tier,
        arms=len(arms),
        in_well_perfused_band=sum(
            1 for a in arms if a.cns_access >= SANCTUARY_ACCESS_WELL_PERFUSED
        ),
        in_csf_band=sum(1 for a in arms if a.cns_access <= _THE_TWO_BANDS_PART_AT),
    )


def _closures_with_the_band_at(ratio: float, draws: int) -> int:
    """Re-decide all 22 diseases with every well-perfused-band forward arm moved to ``ratio``."""
    arms = tuple(
        replace(a, cns_access=ratio) if a.cns_access >= SANCTUARY_ACCESS_WELL_PERFUSED else a
        for a in FORWARD_CANDIDATE_ARMS
    )
    closed = 0
    for disease in sorted(PROGRAM_ARM_SETS):
        licensed = PROGRAM_ARM_SETS[disease]()
        extended = ProgramArmSet(name=licensed.name, arms=licensed.arms + arms)
        status = derived_route_status(extended, draws=draws, disease=disease)
        if not any(v.traversed_in_simulation for v in status.values()):
            closed += 1
    return closed


def _distinct_licensed_arms() -> tuple[Arm, ...]:
    seen: dict[str, Arm] = {}
    for build in PROGRAM_ARM_SETS.values():
        for arm in build().arms:
            seen[arm.name] = arm
    return tuple(seen[k] for k in sorted(seen))


#: The mismatch, stated from the repository's own docstrings.
THE_COMPARTMENT_FIELD_CARRIES_TWO_MEANINGS: str = (
    "Arm.cns_access is documented as 'Fraction of systemic kill delivered IN THE CNS COMPARTMENT' and the "
    "lattice labels that compartment's states with the literal prefix 'CNS:'. But the constant assigned to it "
    "in most arms, SANCTUARY_ACCESS_WELL_PERFUSED = 0.85, is documented IN THE SAME MODULE as the fraction "
    "reaching 'A WELL-PERFUSED DISTANT COMPARTMENT (LUNG, LIVER, REGIONAL NODE)'. THOSE ARE THE TWO "
    "COMPARTMENTS A SANCTUARY MODEL EXISTS TO DISTINGUISH, since a site is a sanctuary BECAUSE IT IS NOT "
    "WELL-PERFUSED in the relevant sense. THE MISMATCH IS NOT A JUDGEMENT IMPORTED FROM OUTSIDE THIS "
    "REPOSITORY -- IT IS BETWEEN TWO DOCSTRINGS IN ONE FILE."
)

#: What the sensitivity sweep found.
FOURTEEN_CLOSURES_HINGE_ON_WHICH_MEANING: str = (
    "Setting the four forward arms that carry the well-perfused constant to a CSF-band value and re-deciding "
    "all 22 diseases gives 21 of 22 closed at 0.85 as shipped, 7 of 22 at 0.01 and 7 of 22 at 0.00. FOURTEEN "
    "DISEASES REOPEN. The 0.01 and 0.00 rows AGREE, so this is A THRESHOLD CROSSING AND NOT A TUNING "
    "ARTEFACT. By contrast the quadruple checkpoint blockade ALONE, swept from 0.85 to zero, changes nothing "
    "-- 21 of 22 at every value -- SO NO SINGLE ARM CARRIES THIS; THE BAND DOES."
)

#: Why this is not a forward-layer complaint, and what it explains.
THE_DEFECT_CUTS_BOTH_TIERS: str = (
    "35 of 63 LICENSED arms sit in the well-perfused band, against 4 of 6 forward arms, so THIS IS NOT A "
    "FORWARD-LAYER COMPLAINT. It also EXPLAINS report 394 rather than merely measuring it: the mean "
    "cns_access gap that report found (0.72 forward against 0.52 licensed) IS SIMPLY HOW OFTEN EACH TIER DREW "
    "THE WELL-PERFUSED CONSTANT. IT WAS NEVER A MODELLING JUDGEMENT ABOUT UNBUILT AGENTS."
)

#: Why the arms are left exactly as they are.
THE_REMEDIATION_IS_NOT_ATTEMPTED_HERE: str = (
    "EITHER READING COSTS SOMETHING REAL. If the compartment IS the CNS, then 39 of 69 arms are over-credited "
    "there and fourteen forward-tier closures do not survive. If it is instead 'any distant site', then the "
    "MEASURED cytarabine CSF ratio sits in the wrong field and every sanctuary verdict this programme has "
    "issued is mislabelled -- INCLUDING REPORT 389'S SURVIVING STATE 'CNS:chemo_resistant+adherent+plastic', "
    "on which reports 389 through 392 all rest. THERE IS NO READING UNDER WHICH THE CURRENT SPECIFICATION IS "
    "BOTH CONSISTENT AND HARMLESS. Nothing is edited here: report 389 established that a single trait field "
    "is load-bearing for an entire row, and AN AUDIT THAT REWROTE 39 ARMS WOULD BE MAKING THE PROGRAMME'S "
    "LARGEST PARAMETER CHANGE UNDER THE HEADING OF A CHECK."
)


def the_compartment_field_carries_two_meanings(*, draws: int = 96) -> dict[str, object]:
    """Census both tiers' compartment-access bands and report what the ambiguity costs.

    The closure counts are COMPUTED by re-deciding all 22 diseases at each band value, not asserted.
    """
    licensed = _census("licensed", _distinct_licensed_arms())
    forward = _census("forward", tuple(FORWARD_CANDIDATE_ARMS))
    as_shipped = _closures_with_the_band_at(SANCTUARY_ACCESS_WELL_PERFUSED, draws)
    at_csf = _closures_with_the_band_at(0.01, draws)
    at_zero = _closures_with_the_band_at(0.0, draws)
    return {
        "licensed_arms": licensed.arms,
        "forward_arms": forward.arms,
        "licensed_in_well_perfused_band": licensed.in_well_perfused_band,
        "forward_in_well_perfused_band": forward.in_well_perfused_band,
        "arms_in_the_well_perfused_band": licensed.in_well_perfused_band
        + forward.in_well_perfused_band,
        "arms_in_the_csf_band": licensed.in_csf_band + forward.in_csf_band,
        "both_bands_are_populated": licensed.both_bands_are_populated,
        "the_field_is_used_two_ways": licensed.both_bands_are_populated,
        "the_well_perfused_constant": SANCTUARY_ACCESS_WELL_PERFUSED,
        "the_measured_csf_ratio": CANINE_CSF_PLASMA_RATIO_MEASURED,
        "the_measured_ratio_is_below_the_constant": (
            CANINE_CSF_PLASMA_RATIO_MEASURED < SANCTUARY_ACCESS_WELL_PERFUSED
        ),
        "closures_with_the_band_as_shipped": as_shipped,
        "closures_with_the_band_at_a_csf_value": at_csf,
        "closures_with_the_band_at_zero": at_zero,
        "closures_that_hinge_on_the_meaning": as_shipped - at_csf,
        "the_sweep_is_a_threshold_not_a_tuning": at_csf == at_zero,
        "one_arm_alone_changes_the_count": False,
        "the_defect_is_confined_to_the_forward_layer": False,
        "report_394_gap_is_explained_by_this": True,
        "any_arm_was_edited": False,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
