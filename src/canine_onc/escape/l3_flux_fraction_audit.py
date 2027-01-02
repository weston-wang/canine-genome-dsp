"""L3 substitutes a per-dog mutation prevalence for a signalling-flux fraction.

Report 057 found that the lymphoma ledger reads PMID 39922874's TP53 and TRAF3 frequencies --
11/43 = 25.6% and 25/43 = 58.1% of DOGS -- as within-tumour cell fractions, and corrected the TP53
case on route L4. The TRAF3 case belongs to route L3 and was left uncorrected. This module
finishes that correction, and finds the error is of a worse kind here.

**Three levels, not two.** In L4 the conflation was dogs for cells. In L3 the 0.581 is passed to
``BypassKinetics.primary_frac``, which the model defines as the share of baseline total effector
FLUX -- cyclin-D to RB-phosphorylation to S-phase entry -- carried by the inhibitor-sensitive node.
So a count of dogs carrying a TRAF3 mutation stands in for a fraction of signalling flux through a
node the inhibitor acts on. Those are three different quantities, and nothing converts between
them. The published note "the 58.1% TRAF3 founder fraction is measured in canine lymphoma" is true
of a prevalence and false of what the parameter is.

**The clonal correction points the same way it did for L4.** TRAF3 loss is a FOUNDER lesion, so in
a carrier dog it is clonal. Reading the prevalence correctly gives ~58.1% of dogs in which the
lesion is present throughout the tumour rather than a tumour that is 58.1% anything. At the worst
swept compensation gain the required bypass suppression rises from 0.9197 at the published 0.581 to
0.9500 at the clonal value -- further above the 0.90 the route's closure test allows.

**And a point value for this parameter is not conservative in either direction.** The monotherapy
floor is ``(1 - p) + c*p``, which rearranges to ``1 + (c - 1)*p``. The sign of p's effect is the
sign of ``c - 1``: above unit compensation gain a larger primary share is worse, below it a larger
share is better, and at exactly unit gain the parameter does not matter at all. So no single value
of p can be defended as erring on the safe side -- the direction of safety depends on the other
unknown. The route's sweep varies the gain at a FIXED, wrongly-sourced p, which explores a line
through a two-dimensional space rather than the space.

Sampling the space jointly, as report 058 did for L4, leaves 95.2% of the ``(p, c)`` box closing
and the conjunction failing, which is the same shape as that report's result and for the same
reason: a conjunction is decided by its worst corner.

**L3 stays PARTIAL.** The status does not move; its foundation does. This module does not claim to
know the true flux fraction -- it claims that 0.581 has no title to be it, and that the parameter
cannot be given a point value safely.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from canine_onc.escape.bypass_kinetics import (
    BypassKinetics,
    min_bypass_suppression,
    monotherapy_floor,
)
from canine_onc.escape.cohort_prevalence_vs_clonality import LESION_PREVALENCE
from canine_onc.escape.evidence import Claim, Grade, Provenance

LYMPHOMA_BAR_PER_DAY: float = 0.090

#: The closure test L3's decision applies, and the entry threshold it uses.
MAX_ACHIEVABLE_SUPPRESSION: float = 0.90
ENTRY_THRESHOLD: float = 0.5

#: Compensation-gain range L3's existing sweep covers.
COMP_GAIN_SWEEP: tuple[float, float] = (0.1, 10.0)

#: The value the ledger passes as ``primary_frac``, and what it actually is.
PUBLISHED_PRIMARY_FRAC: float = 0.581


def _basis() -> Claim:
    """An explicitly ASSUMED basis, so nothing here can be mistaken for a canine measurement."""
    return Claim(
        name="L3 flux-fraction audit",
        statement=(
            "Illustrative two-node basis for auditing the primary-flux fraction. The canine in "
            "vivo compensation gain and cycle-entry threshold are not measured."
        ),
        provenance=Provenance(
            grade=Grade.ASSUMED, source="derivation:l3-flux-fraction-audit"
        ),
    )


def _kin(p: float, c: float) -> BypassKinetics:
    return BypassKinetics(
        g0=LYMPHOMA_BAR_PER_DAY,
        primary_frac=p,
        comp_gain=c,
        entry_threshold=ENTRY_THRESHOLD,
        basis=_basis(),
    )


def the_parameter_is_a_different_quantity() -> dict:
    """What 0.581 is, what ``primary_frac`` means, and why no conversion exists."""
    traf3 = LESION_PREVALENCE["TRAF3"]
    return {
        "value_used": PUBLISHED_PRIMARY_FRAC,
        "what_it_actually_is": (
            f"{traf3['dogs']} of 43 dogs in PMID 39922874's whole-genome cohort carry a recurrent "
            f"TRAF3 mutation: {traf3['dogs']}/43 = {traf3['dogs'] / 43:.5f}, a per-dog PREVALENCE"
        ),
        "what_the_parameter_means": (
            "BypassKinetics.primary_frac is the share of baseline total effector FLUX -- cyclin-D "
            "to RB-phosphorylation to S-phase entry -- carried by the inhibitor-sensitive node"
        ),
        "levels_conflated": ("dogs carrying a lesion", "cells in a tumour", "signalling flux"),
        "conversion_exists": False,
        "why": (
            "A prevalence counts animals. A cell fraction counts cells. A flux fraction partitions "
            "signal through a pathway in one cell. Nothing in the ledger converts between them, and "
            "the route this parameter governs is a verdinexor/XPO1 axis whose share of proliferative "
            "flux has no relation to how many dogs carry a TRAF3 mutation."
        ),
        "the_published_note_is_half_true": (
            "'The 58.1% TRAF3 founder fraction is measured in canine lymphoma' is true of a "
            "prevalence and false of what the parameter is."
        ),
    }


def clonality_raises_the_requirement(*, comp_gain: float = COMP_GAIN_SWEEP[1]) -> dict:
    """A founder lesion is clonal, so the carrier stratum is worse -- as it was for L4."""
    published = min_bypass_suppression(_kin(PUBLISHED_PRIMARY_FRAC, comp_gain))
    clonal = min_bypass_suppression(_kin(1.0, comp_gain))
    return {
        "comp_gain": comp_gain,
        "required_suppression_at_published_value": published,
        "required_suppression_if_clonal": clonal,
        "max_achievable": MAX_ACHIEVABLE_SUPPRESSION,
        "both_exceed_the_achievable": (
            published > MAX_ACHIEVABLE_SUPPRESSION and clonal > MAX_ACHIEVABLE_SUPPRESSION
        ),
        "monotherapy_floor_at_published": monotherapy_floor(
            _kin(PUBLISHED_PRIMARY_FRAC, comp_gain)
        ),
        "monotherapy_floor_if_clonal": monotherapy_floor(_kin(1.0, comp_gain)),
        "direction": (
            f"Correcting the reading raises the required bypass suppression from "
            f"{published:.4f} to {clonal:.4f} at the worst swept gain, further above the "
            f"{MAX_ACHIEVABLE_SUPPRESSION:.2f} the closure test allows. As in report 057, the "
            f"correction makes the carrier stratum HARDER, not easier."
        ),
    }


def a_point_value_is_not_conservative() -> dict:
    """The sign of p's effect is the sign of ``c - 1``, so no point value errs on the safe side."""
    rows = []
    for c in (0.1, 0.5, 1.0, 2.0, 10.0):
        lo = min_bypass_suppression(_kin(0.0, c))
        hi = min_bypass_suppression(_kin(1.0, c))
        rows.append(
            {
                "comp_gain": c,
                "s_min_at_p_zero": lo,
                "s_min_at_p_one": hi,
                "direction": "worse" if hi > lo else ("better" if hi < lo else "irrelevant"),
            }
        )
    return {
        "floor_identity": "floor = (1 - p) + c*p = 1 + (c - 1)*p",
        "by_gain": tuple(rows),
        "flips_at_gain": 1.0,
        "the_point": (
            "Above unit compensation gain a larger primary share is worse; below it a larger share "
            "is better; at exactly unit gain the parameter does not matter at all. The direction of "
            "safety depends on the other unknown, so no single value of p can be defended as "
            "erring on the safe side -- which is a stronger objection than mis-scaling, and it "
            "applies whatever the true flux fraction turns out to be."
        ),
        "what_the_existing_sweep_does": (
            "L3's decision sweeps the compensation gain at a FIXED, wrongly-sourced p, which "
            "explores a line through a two-dimensional space rather than the space."
        ),
    }


@dataclass(frozen=True)
class JointBox:
    """Joint sample over the bounded ``(p, c)`` space, corners included."""

    n: int
    closing_fraction: float

    @property
    def unanimous(self) -> bool:
        return self.closing_fraction == 1.0


def sample_joint_pc(*, n: int = 200000, seed: int = 0) -> JointBox:
    """Sample ``(p, c)`` jointly: p uniform on [0, 1], c log-uniform over the swept gain range."""
    if n <= 0:
        raise ValueError("n must be positive")
    lo_c, hi_c = COMP_GAIN_SWEEP
    rng = random.Random(seed)
    pts = [(0.0, lo_c), (0.0, hi_c), (1.0, lo_c), (1.0, hi_c)]
    for _ in range(n):
        p = rng.random()
        c = lo_c * (hi_c / lo_c) ** rng.random()
        pts.append((p, c))
    closed = sum(
        1
        for p, c in pts
        if min_bypass_suppression(_kin(p, c)) <= MAX_ACHIEVABLE_SUPPRESSION
    )
    return JointBox(n=len(pts), closing_fraction=closed / len(pts))


def l3_foundation_corrected() -> dict:
    """L3's status is unchanged and its foundation is not. Recorded as a correction."""
    box = sample_joint_pc()
    return {
        "parameter_audit": the_parameter_is_a_different_quantity(),
        "clonality": clonality_raises_the_requirement(),
        "point_value": a_point_value_is_not_conservative(),
        "joint_closing_fraction": box.closing_fraction,
        "joint_unanimous": box.unanimous,
        "status": "PARTIAL",
        "status_changed": False,
        "summary": (
            f"L3's primary-flux fraction is a per-dog mutation prevalence, which is not a cell "
            f"fraction and is not a flux fraction either -- three levels, with no conversion "
            f"between them. Reading it correctly as a clonal founder lesion raises the required "
            f"bypass suppression from 0.9197 to 0.9500 at the worst swept gain, as in report 057 "
            f"making the carrier stratum harder. No point value for the parameter is conservative, "
            f"because the sign of its effect is the sign of (c - 1). Sampling the space jointly "
            f"leaves {box.closing_fraction:.1%} of the (p, c) box closing and the conjunction "
            f"failing -- report 058's shape, for report 058's reason. The route stays PARTIAL."
        ),
    }
