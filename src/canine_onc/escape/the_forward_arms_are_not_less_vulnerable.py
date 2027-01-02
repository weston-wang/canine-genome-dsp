"""The forward arms are NOT under-vulnerable; the licensed tier carries the larger exposure.

Report 393 recorded that twelve diseases share an identical licensed-tier open-route signature and that the
forward layer closes fifteen of them uniformly, and flagged -- WITHOUT RESOLVING IT -- that this is the
pattern report 333 caught when a forward GPX4 arm specified with no vulnerability closed all 119 open routes
across 16 diseases. THIS REPORT RUNS THAT AUDIT AND LARGELY REFUTES ITS OWN SUSPICION.

Measuring declared vulnerability
----------------------------------
Each arm may declare three trait-defeats -- defeated_by_chemo_resistance, defeated_by_antigen_loss and
defeated_by_plasticity -- and three graded retentions against quiescence, adhesion and compartment exclusion.
Counting the declared defeats per arm:

    forward arms     6 arms, 3 declared defeats, 0.50 per arm, 3 of 6 declaring NONE  (50%)
    licensed arms   63 arms, 36 declared defeats, 0.57 per arm, 29 of 63 declaring NONE  (46%)

THE TWO MEASURES DISAGREE IN DIRECTION, which is what "indistinguishable" means here rather than a hedge:
by defeats per arm the forward tier is marginally lower (0.50 against 0.57, a gap of 0.07 on a scale of 0 to
3), while by the share of arms declaring NO defeat at all the forward tier is WORSE (50% against 46%). A
difference that reverses depending on which of two measures of the same thing is used is not a difference.
The forward arms are not modelled as invulnerable, and report 393's suspicion DOES NOT HOLD AS A RELATIVE
CLAIM. It is withdrawn in that form.

What the forward layer's advantage actually is
------------------------------------------------
The difference that does separate the tiers is COMPARTMENT ACCESS:

    mean cns_access            forward 0.72    licensed 0.52
    mean quiescent_retention   forward 0.57    licensed 0.51
    mean adherent_retention     forward 0.78    licensed 0.76

Adhesion is identical and quiescence nearly so. THE FORWARD LAYER CLOSES ROUTES BECAUSE ITS ARMS REACH THE
SANCTUARY COMPARTMENT, NOT BECAUSE THEY ARE EXEMPT FROM RESISTANCE. That is a SPECIFIC, AUDITABLE MODELLING
CHOICE rather than a blanket exemption, and it is the honest form of report 393's concern: the question to
ask of these proposals is NOT "are they too invulnerable" but "IS A CNS ACCESS OF 0.72 DEFENSIBLE FOR AN
UNBUILT AGENT". This report does not answer that; it names it correctly for the first time.

The exposure is larger in the tier this programme calls deliverable
---------------------------------------------------------------------
TWENTY-NINE OF SIXTY-THREE LICENSED ARMS -- 46% -- DECLARE NO TRAIT-DEFEAT AT ALL, against three of six
forward arms. In absolute count the under-specification concern is TEN TIMES LARGER IN THE LICENSED TIER, and
the licensed tier is the one report 393 just promoted as the honest headline. SO THE CORRECTED "SIX OF
TWENTY-TWO" IS ITSELF OPTIMISTIC: it rests on arms nearly half of which have no declared way to fail. A
defect hunted in the forward layer was found, larger, in the layer used to correct it.

No arm's flags are edited here. An audit that changed the arms it audits would answer a different question,
and report 389 established that one of these flags is load-bearing for an entire row. The finding is recorded
and the remediation is left to a report that can price each arm's resistance against real evidence.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
from canine_onc.escape.program_simulation import Arm
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "THE_ADVANTAGE_IS_COMPARTMENT_ACCESS",
    "THE_FORWARD_ARMS_ARE_NOT_LESS_VULNERABLE",
    "THE_LICENSED_TIER_CARRIES_THE_LARGER_EXPOSURE",
    "ArmVulnerabilityProfile",
    "the_forward_arms_are_not_less_vulnerable",
]

_THE_DECLARED_DEFEATS = (
    "defeated_by_chemo_resistance",
    "defeated_by_antigen_loss",
    "defeated_by_plasticity",
)


@dataclass(frozen=True)
class ArmVulnerabilityProfile:
    """How one tier's arms are specified: declared trait-defeats and mean graded retentions."""

    tier: str
    arms: int
    declared_defeats: int
    declaring_none: int
    mean_cns_access: float
    mean_quiescent_retention: float
    mean_adherent_retention: float

    def __post_init__(self) -> None:
        if self.arms <= 0:
            raise ValueError(f"{self.tier}: a profile must cover at least one arm")
        if self.declaring_none > self.arms:
            raise ValueError(f"{self.tier}: more arms declaring none than arms")

    @property
    def defeats_per_arm(self) -> float:
        return round(self.declared_defeats / self.arms, 2)

    @property
    def share_declaring_none(self) -> float:
        """The fraction of arms with no declared way to fail."""
        return round(self.declaring_none / self.arms, 2)


def _profile(tier: str, arms: tuple[Arm, ...]) -> ArmVulnerabilityProfile:
    n = len(arms)
    return ArmVulnerabilityProfile(
        tier=tier,
        arms=n,
        declared_defeats=sum(
            sum(bool(getattr(a, f)) for f in _THE_DECLARED_DEFEATS) for a in arms
        ),
        declaring_none=sum(
            1 for a in arms if not any(getattr(a, f) for f in _THE_DECLARED_DEFEATS)
        ),
        mean_cns_access=round(sum(a.cns_access for a in arms) / n, 2),
        mean_quiescent_retention=round(sum(a.quiescent_retention for a in arms) / n, 2),
        mean_adherent_retention=round(sum(a.adherent_retention for a in arms) / n, 2),
    )


def _distinct_licensed_arms() -> tuple[Arm, ...]:
    seen: dict[str, Arm] = {}
    for build in PROGRAM_ARM_SETS.values():
        for arm in build().arms:
            seen[arm.name] = arm
    return tuple(seen[k] for k in sorted(seen))


#: Report 393's suspicion, withdrawn in its relative form.
THE_FORWARD_ARMS_ARE_NOT_LESS_VULNERABLE: str = (
    "Counting declared trait-defeats per arm gives the FORWARD tier 3 across 6 arms (0.50 per arm, 3 of 6 "
    "declaring NONE) and the LICENSED tier 36 across 63 arms (0.57 per arm, 29 of 63 declaring NONE). THE TWO "
    "MEASURES DISAGREE IN DIRECTION: by defeats per arm the forward tier is marginally lower (a gap of 0.07 "
    "on a scale of 0 to 3), while by the share declaring NO defeat at all it is WORSE (50% against 46%). A "
    "DIFFERENCE THAT REVERSES BETWEEN TWO MEASURES OF THE SAME THING IS NOT A DIFFERENCE. The forward arms "
    "are NOT modelled as invulnerable, and "
    "REPORT 393'S SUSPICION DOES NOT HOLD AS A RELATIVE CLAIM -- IT IS WITHDRAWN IN THAT FORM."
)

#: What actually separates the tiers.
THE_ADVANTAGE_IS_COMPARTMENT_ACCESS: str = (
    "The difference that does separate the tiers is COMPARTMENT ACCESS: mean cns_access 0.72 forward against "
    "0.52 licensed, while adhesion is IDENTICAL (0.78 against 0.76) and quiescence nearly so (0.57 against "
    "0.51). THE FORWARD LAYER CLOSES ROUTES BECAUSE ITS ARMS REACH THE SANCTUARY COMPARTMENT, NOT BECAUSE "
    "THEY ARE EXEMPT FROM RESISTANCE. That is a SPECIFIC, AUDITABLE MODELLING CHOICE rather than a blanket "
    "exemption, so the question to ask of these proposals is not 'are they too invulnerable' but 'IS A CNS "
    "ACCESS OF 0.72 DEFENSIBLE FOR AN UNBUILT AGENT'. THIS REPORT DOES NOT ANSWER THAT; it names it correctly "
    "for the first time."
)

#: The finding that turns the audit back on report 393's own headline.
THE_LICENSED_TIER_CARRIES_THE_LARGER_EXPOSURE: str = (
    "TWENTY-NINE OF SIXTY-THREE LICENSED ARMS -- 46% -- DECLARE NO TRAIT-DEFEAT AT ALL, against three of six "
    "forward arms. In absolute count the under-specification concern is TEN TIMES LARGER IN THE LICENSED "
    "TIER, and the licensed tier is the one report 393 just promoted as the honest headline. SO THE CORRECTED "
    "'SIX OF TWENTY-TWO' IS ITSELF OPTIMISTIC: it rests on arms nearly half of which have NO DECLARED WAY TO "
    "FAIL. A DEFECT HUNTED IN THE FORWARD LAYER WAS FOUND, LARGER, IN THE LAYER USED TO CORRECT IT."
)


def the_forward_arms_are_not_less_vulnerable() -> dict[str, object]:
    """Compare how the two tiers' arms are specified, and report which carries the larger exposure."""
    forward = _profile("forward", tuple(FORWARD_CANDIDATE_ARMS))
    licensed = _profile("licensed", _distinct_licensed_arms())
    return {
        "forward_arms": forward.arms,
        "licensed_arms": licensed.arms,
        "forward_defeats_per_arm": forward.defeats_per_arm,
        "licensed_defeats_per_arm": licensed.defeats_per_arm,
        "forward_is_lower_by_defeats_per_arm": forward.defeats_per_arm < licensed.defeats_per_arm,
        "forward_is_worse_by_share_declaring_none": forward.share_declaring_none
        > licensed.share_declaring_none,
        "forward_declaring_no_defeat": forward.declaring_none,
        "licensed_declaring_no_defeat": licensed.declaring_none,
        "forward_share_declaring_none": forward.share_declaring_none,
        "licensed_share_declaring_none": licensed.share_declaring_none,
        "the_two_measures_disagree_in_direction": (
            (forward.defeats_per_arm < licensed.defeats_per_arm)
            and (forward.share_declaring_none > licensed.share_declaring_none)
        ),
        "report_393_suspicion_holds_as_a_relative_claim": False,
        "mean_cns_access_forward": forward.mean_cns_access,
        "mean_cns_access_licensed": licensed.mean_cns_access,
        "mean_adherent_retention_forward": forward.mean_adherent_retention,
        "mean_adherent_retention_licensed": licensed.mean_adherent_retention,
        "the_separating_axis": "cns_access",
        "the_cns_access_assumption_is_defended_here": False,
        "arms_declaring_no_defeat_in_total": forward.declaring_none + licensed.declaring_none,
        "the_larger_exposure_is_in_the_licensed_tier": licensed.declaring_none
        > forward.declaring_none,
        "any_arm_flag_was_edited": False,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
