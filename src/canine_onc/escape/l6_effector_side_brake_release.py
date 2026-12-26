"""L6 term 7: a hypothesis refuted, and a claim this platform made three times that is false.

Report 154. Corrects reports 150, 151 and 152.

**The hypothesis.** Report 150 closed nerve-arm term 5 by finding that the *activating* signal is
constitutively present on a haematopoietic target, and that the deficit blocking it had been imported
from a setting where it does not apply. The symmetric question for term 7 is whether the *brake* is
even engaged on this effector: if endoneurial macrophages carry little or no SIRPalpha, no release is
needed and the term is satisfied constitutively, exactly as term 5 turned out to be.

**It is refuted, directly and in the right tissue.** According to PubMed, PMID 21401967 reports that
"microglia and macrophages express both CD47 and SIRPalpha", and that blocking CD47-SIRPalpha binding
with monoclonal antibodies *augments* myelin phagocytosis -- so the brake is not merely present but
actively restraining engulfment in nerve. PMID 31883525 confirms the expression pattern in vivo:
"macrophages but not Schwann cells expressed SIRPalpha in wild-type mice". The hypothesis is dead and
is recorded as a negative result rather than dropped.

**And in refuting it, the search found that a claim this platform repeated three times is false.**
Reports 148, 151 and 152 stated that the effector-side route -- an engrafting phagocyte whose own
SIRPalpha is disrupted -- has "no construct in any species". PMID 31883525 is titled *"Deletion of
SIRPalpha (signal regulatory protein-alpha) promotes phagocytic clearance of myelin debris in
Wallerian degeneration, axon regeneration, and recovery from nerve injury"*, and reports that
"SIRPalpha-/- macrophages phagocytosed significantly more than wild-type macrophages", with "myelin
debris removal, axon regeneration, and the recovery of functions ... all faster in SIRPalpha-/- mice
than in wild-type mice".

That is effector-side brake release, demonstrated **in vivo**, in the **peripheral nerve**, with a
functional readout. The platform asserted its non-existence while the experiment was in print. The
claim was never checked; it was written once in report 148 and copied forward twice -- the same
failure mode report 152 found for the blockade constant, two reports later and in the same arm.

PMID 37872624 adds that deleting CD47 from Schwann cells and from macrophages each accelerates
clearance independently, so the brake in nerve is layered rather than single: CD47 on the target
ligating SIRPalpha on the phagocyte, CD47 on the phagocyte itself, and CD47 on Schwann cells
restraining their own scavenging.

Why this matters for the arm
----------------------------
Report 153 reduced the *delivered-antagonist* route to two blockers: a penetration coefficient in
which every dose is inverse-linear, and the tolerability of 99.5% erythrocyte CD47 occupancy, which
is the mechanism of the agent's published anemia. **The effector-side route is subject to neither.**
Nothing is delivered into the compartment, so no penetration coefficient applies; and nothing
systemic blocks CD47, so there is no erythrocyte sink and no on-target anemia. The two routes fail
for different reasons, which is what makes them worth having both.

What it does not do
-------------------
It does not close the route, and the gap it leaves is specific. A germline knockout is not a therapy:
PMID 31883525's phagocytes were SIRPalpha-null from conception, in every tissue, in a mouse. The
readout was **myelin debris**, not a lymphoma cell. No vehicle exists for disrupting SIRPalpha in a
dog's monocytes, and the one lentiviral knockdown in this literature (PMID 21401967's SIRPalpha-shRNA
phagocytes) was done in primary culture, not engrafted. So the correct statement -- the one that
replaces the false one -- is that **the mechanism is demonstrated in vivo in the right compartment
and lacks a translational vehicle**, which is a different and much smaller gap than non-existence.

Mathematical assumptions
------------------------
None. This module records literature and corrects three statements; it computes nothing and prices
no rate. Any rate for a SIRPalpha-null phagocyte against a lymphoma target would need the phagocytic
index on this platform's footing, which none of these papers report.

Limitations
-----------
All three sources are murine. The transfer to canine endoneurial macrophages is named on the claim
and is not measured. The readout is myelin debris clearance and axon regeneration, not tumour-cell
engulfment, so the magnitude of the effect on a lymphoma target is unknown and no rate is assigned
here. The in-vivo work is germline deletion; nothing establishes that a transduced or edited
monocyte would engraft into the endoneurium carrying the same phenotype.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "BRAKE_LAYERS_IN_NERVE",
    "THE_CLAIM_WAS_COPIED_FORWARD_NOT_CHECKED",
    "THE_HYPOTHESIS_IS_REFUTED",
    "THE_MECHANISM_IS_DEMONSTRATED_AND_LACKS_A_VEHICLE",
    "BrakeLayer",
    "decide_effector_side_brake_release",
    "effector_side_brake_release_claim",
    "modules_that_carried_the_false_claim",
    "sirpa_is_expressed_on_nerve_macrophages",
    "the_effector_side_route_avoids_both_report_153_blockers",
    "the_hypothesis_that_was_tested",
    "what_the_knockout_does_not_show",
    "what_the_knockout_shows",
]


THE_HYPOTHESIS_IS_REFUTED: str = (
    "The hypothesis was that endoneurial macrophages might carry little or no SIRPalpha, so that no "
    "brake release would be needed and term 7 would be satisfied constitutively, as term 5 turned "
    "out to be in report 150. PMID 21401967 refutes it: 'microglia and macrophages express both CD47 "
    "and SIRPalpha', and blocking the interaction with monoclonal antibodies AUGMENTS myelin "
    "phagocytosis, so the brake is not merely present but actively restraining engulfment in nerve. "
    "PMID 31883525 confirms the pattern in vivo: 'macrophages but not Schwann cells expressed "
    "SIRPalpha in wild-type mice'. Recorded as a negative result rather than dropped."
)

THE_CLAIM_WAS_COPIED_FORWARD_NOT_CHECKED: str = (
    "Reports 148, 151 and 152 stated that the effector-side route has 'no construct in any species'. "
    "PMID 31883525 is titled 'Deletion of SIRPalpha promotes phagocytic clearance of myelin debris in "
    "Wallerian degeneration, axon regeneration, and recovery from nerve injury' and reports that "
    "SIRPalpha-/- macrophages phagocytosed significantly more than wild-type macrophages, with faster "
    "debris removal, axon regeneration and functional recovery in vivo. The claim was written once in "
    "report 148 and copied forward twice without being checked -- the same failure mode report 152 "
    "found for the blockade constant, two reports later and in the same arm."
)

THE_MECHANISM_IS_DEMONSTRATED_AND_LACKS_A_VEHICLE: str = (
    "The statement that replaces the false one: effector-side SIRPalpha disruption is demonstrated in "
    "vivo, in the peripheral nerve, with a functional readout, and lacks a translational vehicle. "
    "PMID 31883525's phagocytes were germline-null in every tissue of a mouse, and the readout was "
    "myelin debris rather than a lymphoma cell; PMID 21401967's SIRPalpha-shRNA knockdown phagocytes "
    "were primary cultures, not engrafted. No vehicle exists for disrupting SIRPalpha in a dog's "
    "monocytes. That is a much smaller gap than non-existence, and a different one."
)


@dataclass(frozen=True)
class BrakeLayer:
    """One inhibitory interaction restraining phagocytosis in injured nerve."""

    layer: str
    molecule_location: str
    evidence: str
    source: str

    def __post_init__(self) -> None:
        if not self.layer or not self.evidence or not self.source:
            raise ValueError("a brake layer must name itself, its evidence and its source")


#: The brake in nerve is layered, not single (PMID 21401967, PMID 37872624).
BRAKE_LAYERS_IN_NERVE: tuple[BrakeLayer, ...] = (
    BrakeLayer(
        layer="target CD47 ligating phagocyte SIRPalpha",
        molecule_location="CD47 on myelin, SIRPalpha on macrophages and microglia",
        evidence=(
            "phagocytosis of CD47+/+ myelin is augmented when binding is blocked by mAbs against "
            "CD47 and SIRPalpha; SIRPalpha knockdown augments it for CD47+/+ but not CD47-/- myelin"
        ),
        source="PMID 21401967",
    ),
    BrakeLayer(
        layer="phagocyte's own CD47",
        molecule_location="CD47 on macrophages",
        evidence=(
            "CD47-deleted macrophages phagocytosed more myelin debris than CD47-expressing "
            "phagocytes from wild-type mice"
        ),
        source="PMID 37872624",
    ),
    BrakeLayer(
        layer="Schwann-cell CD47 restraining its own scavenging",
        molecule_location="CD47 on Schwann cells",
        evidence=(
            "CD47-deleted Schwann cells displayed enhanced disruption/dismantling and scavenging of "
            "myelin"
        ),
        source="PMID 37872624",
    ),
)


def the_hypothesis_that_was_tested() -> dict[str, object]:
    """The symmetric question to report 150's, and its refutation."""
    return {
        "hypothesis": (
            "endoneurial macrophages carry little or no SIRPalpha, so term 7 is satisfied "
            "constitutively, as term 5 proved to be"
        ),
        "motivated_by": "report 150, where the activating signal turned out to be already present",
        "refuted": True,
        "refuting_sources": ("PMID 21401967", "PMID 31883525"),
        "how": THE_HYPOTHESIS_IS_REFUTED,
        "recorded_as_a_negative_result": True,
    }


def sirpa_is_expressed_on_nerve_macrophages() -> dict[str, object]:
    """The expression finding, with the cell types each source assigns it to."""
    return {
        "expresses_sirpa": ("macrophages", "microglia"),
        "does_not_express_sirpa": ("Schwann cells", "oligodendrocytes", "myelin"),
        "carries_cd47": ("myelin", "oligodendrocytes", "Schwann cells", "macrophages", "microglia"),
        "sources": ("PMID 21401967", "PMID 31883525"),
        "brake_is_actively_restraining_not_merely_present": True,
        "evidence_that_it_restrains": (
            "blocking CD47-SIRPalpha binding with monoclonal antibodies augments myelin "
            "phagocytosis (PMID 21401967)"
        ),
        "brake_layers_in_nerve": len(BRAKE_LAYERS_IN_NERVE),
    }


def what_the_knockout_shows() -> dict[str, object]:
    """PMID 31883525, the experiment the platform said did not exist."""
    return {
        "source": "PMID 31883525",
        "model": "SIRPalpha null (SIRPalpha-/-) versus littermate wild-type mice",
        "compartment": "peripheral nerve, Wallerian degeneration after traumatic nerve injury",
        "in_vivo": True,
        "phagocytosis_increased": True,
        "quote_phagocytosis": (
            "SIRPalpha-/- macrophages phagocytosed significantly more than wild-type macrophages"
        ),
        "quote_in_vivo": (
            "Myelin debris removal, axon regeneration, and the recovery of functions were all "
            "faster in SIRPalpha-/- mice than in wild-type mice"
        ),
        "functional_readout": ("myelin debris removal", "axon regeneration", "recovery of function"),
        "this_is_effector_side_brake_release": True,
        "in_the_compartment_the_route_is_about": True,
    }


def what_the_knockout_does_not_show() -> tuple[str, ...]:
    """The gap that replaces non-existence. Smaller, and different in kind."""
    return (
        (
            "A germline knockout is not a therapy. PMID 31883525's phagocytes were SIRPalpha-null "
            "from conception, in every tissue, in a mouse. Nothing here establishes that a "
            "transduced or edited monocyte would engraft into the endoneurium carrying the same "
            "phenotype."
        ),
        (
            "The readout was MYELIN DEBRIS, not a lymphoma cell. The magnitude of the effect on a "
            "haematopoietic tumour target is unknown, and no rate is assigned in this module "
            "because none of these papers reports a phagocytic index on this platform's footing."
        ),
        (
            "All three sources are murine. The transfer to canine endoneurial macrophages is named "
            "on the claim and is not measured; no canine SIRPalpha knockout or knockdown phagocyte "
            "exists."
        ),
        (
            "The only knockdown in this literature -- PMID 21401967's SIRPalpha-shRNA phagocytes by "
            "lentiviral infection -- was done in primary culture and was not engrafted, so it "
            "demonstrates the cell biology and not the delivery."
        ),
        (
            "No vehicle exists for disrupting SIRPalpha in a dog's monocytes, and that single "
            "missing item is now the whole of this route's gap."
        ),
    )


def modules_that_carried_the_false_claim() -> tuple[dict[str, str], ...]:
    """Where the false statement was written and copied, for the record."""
    return (
        {
            "report": "148",
            "module": "l6_brake_not_signal",
            "statement": "the corrected third horn has no construct demonstrated anywhere",
        },
        {
            "report": "151",
            "module": "l6_carried_blockade",
            "statement": (
                "an effector whose own SIRPalpha is disrupted ... exists in no species"
            ),
        },
        {
            "report": "152",
            "module": "l6_measured_blockade_constant",
            "statement": (
                "the carried route survives only for an anti-SIRPalpha agent, for which no canine "
                "constant, canine rate or canine PK exists"
            ),
        },
    )


def the_effector_side_route_avoids_both_report_153_blockers() -> dict[str, object]:
    """Why having two routes matters: they fail for different reasons."""
    return {
        "report_153_blockers": (
            "the 0.002 penetration coefficient, in which every delivered dose is inverse-linear",
            (
                "tolerability of 99.53% erythrocyte CD47 occupancy, the mechanism of the agent's "
                "published anemia"
            ),
        ),
        "penetration_applies_to_the_effector_route": False,
        "why_not_penetration": (
            "nothing is delivered into the compartment; the modification travels inside a cell that "
            "is measured to cross (PMID 32284604)"
        ),
        "erythrocyte_sink_applies_to_the_effector_route": False,
        "why_not_sink": (
            "nothing systemic blocks CD47, so there is no stoichiometric erythrocyte sink and no "
            "on-target anemia from saturating it"
        ),
        "the_effector_routes_own_blocker": (
            "a vehicle for disrupting SIRPalpha in a dog's monocytes"
        ),
        "the_two_routes_fail_differently": True,
        "reading": (
            "this is why the arm is worth holding open rather than refusing: the delivered route's "
            "two blockers and the effector route's one blocker are disjoint, so neither refutes the "
            "other"
        ),
    }


def decide_effector_side_brake_release() -> dict[str, object]:
    """Decide what this report moves: one refutation, one correction, no closure."""
    return {
        "hypothesis_tested": "endoneurial macrophages lack SIRPalpha",
        "hypothesis_refuted": True,
        "false_claim_corrected": "the effector-side route has no construct in any species",
        "modules_that_carried_it": len(modules_that_carried_the_false_claim()),
        "replacement_statement": THE_MECHANISM_IS_DEMONSTRATED_AND_LACKS_A_VEHICLE,
        "brake_layers_identified": len(BRAKE_LAYERS_IN_NERVE),
        "effector_route_blockers": 1,
        "delivered_route_blockers": 2,
        "blockers_are_disjoint": True,
        "rate_assigned": None,
        "route_verdict": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "a false statement out of the platform. Effector-side SIRPalpha disruption is "
            "demonstrated in vivo in the peripheral nerve with a functional readout, not absent "
            "from every species. The route's gap narrows from non-existence to a missing "
            "translational vehicle, and it is subject to neither of report 153's blockers."
        ),
        "what_did_not_move": (
            "a germline murine knockout with a myelin-debris readout is not a canine therapy "
            "against a lymphoma target. No rate is assigned, no canine SIRPalpha-disrupted phagocyte "
            "exists, and the hypothesis this report set out to prove was refuted."
        ),
    }


@lru_cache(maxsize=1)
def effector_side_brake_release_claim() -> Claim:
    """The gradeable claim: the mechanism is demonstrated in the right compartment, in vivo."""
    return Claim(
        name="effector-side SIRPalpha disruption is demonstrated in nerve in vivo",
        statement=(
            "Reports 148, 151 and 152 stated that an engrafting phagocyte with disrupted SIRPalpha "
            "exists in no species. PMID 31883525 reports that SIRPalpha-/- macrophages 'phagocytosed "
            "significantly more than wild-type macrophages' and that 'myelin debris removal, axon "
            "regeneration, and the recovery of functions were all faster in SIRPalpha-/- mice', in "
            "vivo in Wallerian degeneration of the peripheral nerve -- the compartment this route is "
            "about. PMID 21401967 establishes that macrophages and microglia express both CD47 and "
            "SIRPalpha and that blocking the interaction augments myelin phagocytosis, which refutes "
            "this report's own starting hypothesis that the brake might not be engaged on this "
            "effector. PMID 37872624 adds two further CD47-dependent inhibitory layers in nerve. The "
            "effector-side route is subject to neither of report 153's blockers, since nothing is "
            "delivered and nothing systemic blocks CD47, so its blocker and the delivered route's "
            "two are disjoint. The replacement statement is that the mechanism is demonstrated and "
            "lacks a translational vehicle. No rate is assigned: the readout was myelin debris, not "
            "a lymphoma cell, and the deletion was germline in a mouse. The route does not move."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 31883525 (Elberg et al., J Neuroinflammation 2019) for the in-vivo knockout "
                "phenotype; PMID 21401967 (Gitik et al., 2011) for SIRPalpha expression on "
                "macrophages and microglia and for antibody blockade augmenting phagocytosis; "
                "PMID 37872624 (Gitik et al., 2023) for the additional CD47-dependent layers"
            ),
            transfer_direction=(
                "murine nerve macrophage -> canine endoneurial macrophage, and myelin-debris "
                "clearance -> lymphoma-cell engulfment. Both legs are named because neither is "
                "measured; the claim is about what has been DEMONSTRATED, not about a canine rate"
            ),
            scope="population",
            note=(
                "This claim corrects a factual error the platform repeated three times. It assigns "
                "no rate and moves no route. A germline knockout in every tissue of a mouse, read "
                "out on myelin debris, does not establish that an edited canine monocyte would "
                "engraft into the endoneurium and engulf lymphoma at any particular rate. What it "
                "does establish is that the mechanism is not hypothetical."
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "report-154", "self-correction", "negative-result"),
    )
