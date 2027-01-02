"""L6: the required penetration is a number the platform already owned, and it is straddled.

Report 157. This module does three things, in order of how much they change the picture.

**1. An identity nobody had noticed.** Report 146 priced a "required receptor efficiency at the
pessimistic corner" -- the fraction of the antibody-directed phagocytic rate that a
receptor-directed effector would have to retain. Report 151 reported an "implied blocked fraction",
and report 156 rederived the same figure from a free-concentration coefficient. They are all the
same quantity, and it is simpler than any of the three names given to it: it is the **penetration
fraction this compartment requires**, ``GUARDED_BAR_PER_DAY / resident_floor``.

Report 147 then **retired** report 146's figure "as misconceived", and was right to: an efficiency
ratio priced an opsonin-to-CAR substitution against a reference rate measured with no opsonin, and
an effector whose brake is released genetically operates under the mechanism the bracket measures
rather than an analogue of it. That retires the *interpretation*, not the arithmetic. The same
quotient is the penetration fraction a **delivered** agent must achieve here, which is a different
arm from the genetically brake-released effector report 147 is about; both statements are current
and they do not conflict. What went unnoticed across four modules was what the quotient *is*.

The value is deliberately NOT written as a literal anywhere in this module, in prose or in a
constant. Writing it down would make this the fourth place the platform states a figure that two
existing constants already determine -- the defect this report is about. It is returned by
``required_penetration_fraction`` and pinned by a test against report 146's published value.

**2. The blocker report 155 called binary is not binary, and not unresolved.** Report 155 ended on
"whether a polyamine-modified anti-CD47 Fc fusion still binds canine CD47", and report 156 repeated
it. Treating that as an unanswerable yes/no was an error of mine. Cationization is not a mystery
reaction: PMID 11833458 states it "causes the conversion of **superficial carboxyl groups** on a
protein into extended primary amino groups", so loss of binding requires modifying a carboxylate
that is *in the contact interface* -- a stoichiometric question, not a coin flip. More to the
point, the question has a **measured answer in the affirmative**: PMID 10537059 cationized
anti-tetanus Fab'2 fragments and reports that "cationization does not alter Fab'2 affinity for
tetanus toxin", with transport across a blood-brain-barrier model "without any modification of
affinity". PMID 11833458 also records that cationization *can* compromise affinity. Taken
together the honest reading is that retention is **demonstrated and achievable, not guaranteed** --
a yield question with an existence proof, which is a different kind of object from the blocker two
reports claimed.

**3. The requirement is straddled by measurement, and one corner survives.** With the stored
penetration coefficient raised by the measured polyamine multiplier bracket (111-349x, PMID
8627316), delivered penetration runs 0.2220-0.6980. The requirement sits **inside** that
range, crossing at **149.82x**. Over the two measured brackets jointly -- permeability and the
resident phagocytic rate this compartment already owns -- **three of four corners close** and the
joint log-uniform closure fraction is **0.9661**. Adding the nitrosourea arm the route is already
graded against takes it to **fifteen of sixteen corners** and **0.99998**.

**The surviving corner is the finding, and it is why this route does not move.** At 111x
permeability, 0.3304/day resident phagocytosis, 0.2239 nitrosourea penetration and a 0.09/day
backbone -- all four at their simultaneous pessimistic ends -- the compartment kill is
**0.0935/day**. That is **1.0389x the bare bar and 0.9445x the guarded bar**: it clears the bar
this programme would grade against if the bar were certain, and fails the 10% margin that exists
precisely because it is not. A closure resting on a 3.9% margin is the thing ``MARGIN_GUARD`` was
introduced to refuse, so it is refused here, by the same rule and without special pleading.

Credit: the resident phagocytic bracket is report 133's and is imported from
``l6_receptor_carrying_effector``; the permeability multipliers are report 155's and are imported
from ``l6_molecular_penetration``; the stored penetration coefficient is read through
``l6_brake_not_signal.cd47_arm_cns_access`` and is not redeclared; the guarded bar is imported from
``l6_intrathecal_arm``. No quantity in this module is a new literal.

Limitations: see ``what_this_does_not_show``. The load-bearing one is that adding two arms' rates
assumes they act additively on the same cells in the same compartment.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_molecular_penetration import (
    PENETRATION_COEFFICIENT_CAP,
    POLYAMINE_IGG_MULTIPLIER_BRACKET,
)
from canine_onc.escape.l6_receptor_carrying_effector import (
    RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
)
from canine_onc.escape.lymphoma_closure_program import (
    BACKBONE_KILL_SWEEP,
    LYMPHOMA_BAR_PER_DAY,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "CATIONIZATION_AFFINITY_EVIDENCE",
    "THE_BLOCKER_WAS_NOT_BINARY",
    "THREE_NAMES_FOR_ONE_NUMBER",
    "CornerOutcome",
    "all_sixteen_corners",
    "combined_compartment_kill",
    "corners_of_the_two_measured_brackets",
    "crossover_multiplier",
    "decide_penetration_threshold",
    "delivered_penetration",
    "delivered_penetration_bracket",
    "penetration_threshold_claim",
    "required_penetration_fraction",
    "sweep_delivered_penetration",
    "sweep_two_measured_brackets",
    "sweep_with_the_nitrosourea_arm",
    "the_surviving_corner",
    "the_three_names_are_one_number",
    "what_this_does_not_show",
]


THREE_NAMES_FOR_ONE_NUMBER: str = (
    "Report 146's 'required receptor efficiency at the pessimistic corner', report 151's "
    "'implied blocked fraction' and report 156's free-concentration coefficient c/(1+c) are one "
    "quantity under three names: the penetration fraction this compartment requires, "
    "GUARDED_BAR_PER_DAY divided by the pessimistic resident phagocytic rate. Report 147 retired "
    "the first of those namings as misconceived, correctly, and a fourth module kept a hard-coded "
    "copy of the figure until report 157 replaced it with the computation. Naming one quotient "
    "four times, retiring one naming and recognising what it was in none of them is a defect of "
    "this platform's bookkeeping, not of its arithmetic."
)

THE_BLOCKER_WAS_NOT_BINARY: str = (
    "Reports 155 and 156 both closed on 'whether a polyamine-modified anti-CD47 Fc fusion still "
    "binds canine CD47', treated as an unanswerable binary. It is neither. Cationization converts "
    "SUPERFICIAL CARBOXYL GROUPS (PMID 11833458), so abolishing binding requires modifying a "
    "carboxylate inside the contact interface -- a stoichiometric question. And retention has been "
    "MEASURED: cationized anti-tetanus Fab'2 fragments retained affinity for tetanus toxin and "
    "crossed a barrier model without any modification of affinity (PMID 10537059). The same "
    "literature records that affinity CAN be compromised (PMID 11833458), so the honest statement "
    "is that retention is achievable and demonstrated, not guaranteed."
)

#: What the literature says about whether cationization preserves antigen binding. Both
#: directions are recorded, because both are reported.
CATIONIZATION_AFFINITY_EVIDENCE: tuple[tuple[str, str], ...] = (
    (
        "PMID 10537059",
        ("cationization does not alter Fab'2 affinity for tetanus toxin; transported across a "
         "blood-brain-barrier model without any modification of affinity"),
    ),
    (
        "PMID 11833458",
        ("cationization converts superficial carboxyl groups into extended primary amino groups, "
         "and can cause damage to an antibody molecule and so compromise its binding affinity"),
    ),
    (
        "PMID 8627316",
        ("putrescine-IgG raised the permeability-surface area product 111-349-fold for nerve and "
         "brain regions compared with native IgG"),
    ),
)


@dataclass(frozen=True)
class CornerOutcome:
    """One corner of the measured brackets, and whether it clears each bar."""

    multiplier: float
    resident_rate_per_day: float
    nitrosourea_penetration: float
    backbone_kill_per_day: float
    compartment_kill_per_day: float

    def __post_init__(self) -> None:
        if self.multiplier <= 0.0:
            raise ValueError("a permeability multiplier must be positive")
        if self.resident_rate_per_day <= 0.0:
            raise ValueError("a phagocytic rate must be positive")
        if not 0.0 < self.nitrosourea_penetration <= PENETRATION_COEFFICIENT_CAP:
            raise ValueError("a penetration fraction must lie in (0, 1]")
        if self.compartment_kill_per_day < 0.0:
            raise ValueError("a compartment kill rate cannot be negative")

    @property
    def clears_the_guarded_bar(self) -> bool:
        """The bar this programme grades closure against."""
        return self.compartment_kill_per_day >= GUARDED_BAR_PER_DAY

    @property
    def clears_the_bare_bar(self) -> bool:
        """The bar without the 10% margin. Reported to show where the margin is decisive."""
        return self.compartment_kill_per_day >= LYMPHOMA_BAR_PER_DAY

    @property
    def only_the_margin_refuses_it(self) -> bool:
        """Clears the bar itself and fails only the guard. The honest description of one corner."""
        return self.clears_the_bare_bar and not self.clears_the_guarded_bar


def required_penetration_fraction(resident_rate_per_day: float) -> float:
    """Penetration this compartment requires at a given resident phagocytic rate.

    ``GUARDED_BAR_PER_DAY / rate``. At the pessimistic end of report 133's bracket this is
    the number reports 146, 151 and 156 each named differently.
    """
    if resident_rate_per_day <= 0.0:
        raise ValueError("a phagocytic rate must be positive")
    return GUARDED_BAR_PER_DAY / resident_rate_per_day


def the_three_names_are_one_number() -> dict[str, object]:
    """Prove the identity by computation rather than asserting it in prose."""
    from canine_onc.escape.l6_receptor_carrying_effector import (
        decide_receptor_carrying_effector,
    )

    required = required_penetration_fraction(RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0])
    report_146 = decide_receptor_carrying_effector()[
        "required_efficiency_at_the_pessimistic_corner"
    ]
    return {
        "required_penetration_fraction": required,
        "report_146_required_receptor_efficiency": report_146,
        # Report 146 publishes its figure rounded to six decimals, so the comparison is made at
        # the precision that report actually states. A tighter tolerance would reject an identity
        # that is exact and report a difference that is only the other module's rounding.
        "comparison_precision_decimals": 6,
        "they_are_the_same_number": round(required, 6) == round(report_146, 6),
        "difference_is_only_rounding": abs(required - report_146) < 5e-7,
        "the_arithmetic": (
            f"{GUARDED_BAR_PER_DAY} / {RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]} = {required:.6f}"
        ),
        "why_it_matters": (
            "a requirement expressed as a receptor efficiency looks like it needs a new "
            "measurement on a new footing; the same requirement expressed as a penetration "
            "fraction is met by a modification whose effect is already measured"
        ),
        "note": THREE_NAMES_FOR_ONE_NUMBER,
    }


def delivered_penetration(multiplier: float) -> float:
    """Stored penetration raised by a permeability multiplier, capped at one."""
    if multiplier <= 0.0:
        raise ValueError("a permeability multiplier must be positive")
    return min(PENETRATION_COEFFICIENT_CAP, cd47_arm_cns_access() * multiplier)


def delivered_penetration_bracket() -> tuple[float, float]:
    """Delivered penetration over the measured polyamine multiplier bracket."""
    return (
        delivered_penetration(POLYAMINE_IGG_MULTIPLIER_BRACKET[0]),
        delivered_penetration(POLYAMINE_IGG_MULTIPLIER_BRACKET[1]),
    )


def crossover_multiplier() -> float:
    """Permeability multiplier at which the pessimistic corner begins to clear the guarded bar."""
    return required_penetration_fraction(
        RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
    ) / cd47_arm_cns_access()


def combined_compartment_kill(
    multiplier: float,
    resident_rate_per_day: float,
    nitrosourea_penetration: float,
    backbone_kill_per_day: float,
) -> float:
    """Compartment kill from the phagocytic arm plus the nitrosourea arm.

    The two terms add. That is an ASSUMPTION about independence, not a measurement, and it is the
    load-bearing one in this module; see ``what_this_does_not_show``.
    """
    phagocytic = delivered_penetration(multiplier) * resident_rate_per_day
    return phagocytic + nitrosourea_penetration * backbone_kill_per_day


@lru_cache(maxsize=1)
def corners_of_the_two_measured_brackets() -> tuple[CornerOutcome, ...]:
    """The phagocytic arm alone, over permeability and the resident rate."""
    rows: list[CornerOutcome] = []
    for multiplier in POLYAMINE_IGG_MULTIPLIER_BRACKET:
        for rate in RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY:
            rows.append(
                CornerOutcome(
                    multiplier=multiplier,
                    resident_rate_per_day=rate,
                    nitrosourea_penetration=PENETRATION_COEFFICIENT_CAP,
                    backbone_kill_per_day=0.0,
                    compartment_kill_per_day=delivered_penetration(multiplier) * rate,
                )
            )
    return tuple(rows)


@lru_cache(maxsize=1)
def all_sixteen_corners() -> tuple[CornerOutcome, ...]:
    """Every corner of the four measured brackets, with both arms."""
    rows: list[CornerOutcome] = []
    for multiplier in POLYAMINE_IGG_MULTIPLIER_BRACKET:
        for rate in RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY:
            for penetration in _nitrosourea_penetration_bracket():
                for backbone in BACKBONE_KILL_SWEEP:
                    rows.append(
                        CornerOutcome(
                            multiplier=multiplier,
                            resident_rate_per_day=rate,
                            nitrosourea_penetration=penetration,
                            backbone_kill_per_day=backbone,
                            compartment_kill_per_day=combined_compartment_kill(
                                multiplier, rate, penetration, backbone
                            ),
                        )
                    )
    return tuple(rows)


def _nitrosourea_penetration_bracket() -> tuple[float, float]:
    """The nitrosourea arm's measured penetration bracket, read from the route's own module."""
    from canine_onc.escape.lymphoma_closure_program import measured_phi_bracket

    return measured_phi_bracket()


def sweep_delivered_penetration(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep delivered penetration against the pessimistic requirement.

    Informative by construction: the requirement lies strictly inside the delivered bracket, so
    this sweep can and does both close and refuse. Guarded, so it cannot silently go vacuous.
    """
    lo, hi = delivered_penetration_bracket()
    threshold = required_penetration_fraction(RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0])
    if not lo < threshold < hi:  # pragma: no cover - guarded so the sweep cannot go vacuous
        raise ValueError("the requirement must lie inside the delivered bracket for this sweep")
    return sweep(
        "delivered_penetration_fraction",
        lo,
        hi,
        lambda phi: phi >= threshold,
        n=n,
        seed=seed,
    )


def _joint_fraction(
    *,
    with_nitrosourea: bool,
    n: int,
    seed: int,
) -> dict[str, float]:
    """Log-uniform joint sample over the measured brackets."""
    rng = random.Random(seed)
    nitro_lo, nitro_hi = _nitrosourea_penetration_bracket()
    closing = 0
    worst = math.inf
    for _ in range(n):
        multiplier = math.exp(
            rng.uniform(
                math.log(POLYAMINE_IGG_MULTIPLIER_BRACKET[0]),
                math.log(POLYAMINE_IGG_MULTIPLIER_BRACKET[1]),
            )
        )
        rate = math.exp(
            rng.uniform(
                math.log(RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]),
                math.log(RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[1]),
            )
        )
        if with_nitrosourea:
            penetration = math.exp(rng.uniform(math.log(nitro_lo), math.log(nitro_hi)))
            backbone = math.exp(
                rng.uniform(math.log(BACKBONE_KILL_SWEEP[0]), math.log(BACKBONE_KILL_SWEEP[1]))
            )
        else:
            penetration, backbone = PENETRATION_COEFFICIENT_CAP, 0.0
        kill = combined_compartment_kill(multiplier, rate, penetration, backbone)
        worst = min(worst, kill)
        closing += kill >= GUARDED_BAR_PER_DAY
    return {
        "n": float(n),
        "closing_fraction": closing / n,
        "worst_sampled_kill_per_day": worst,
    }


def sweep_two_measured_brackets(*, n: int = 200000, seed: int = 157) -> dict[str, object]:
    """The phagocytic arm alone, over permeability and the resident phagocytic rate."""
    result = _joint_fraction(with_nitrosourea=False, n=n, seed=seed)
    corners = corners_of_the_two_measured_brackets()
    return {
        **result,
        "n_corners": len(corners),
        "n_corners_clearing_the_guarded_bar": sum(
            1 for c in corners if c.clears_the_guarded_bar
        ),
        "crossover_multiplier": crossover_multiplier(),
        "crossover_is_inside_the_measured_bracket": (
            POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
            < crossover_multiplier()
            < POLYAMINE_IGG_MULTIPLIER_BRACKET[1]
        ),
        "verdict": "PARAMETER_SENSITIVE",
    }


def sweep_with_the_nitrosourea_arm(*, n: int = 200000, seed: int = 157) -> dict[str, object]:
    """Both arms, over all four measured brackets."""
    result = _joint_fraction(with_nitrosourea=True, n=n, seed=seed)
    corners = all_sixteen_corners()
    failing = tuple(c for c in corners if not c.clears_the_guarded_bar)
    return {
        **result,
        "n_corners": len(corners),
        "n_corners_clearing_the_guarded_bar": sum(
            1 for c in corners if c.clears_the_guarded_bar
        ),
        "n_corners_failing": len(failing),
        "every_failing_corner_clears_the_bare_bar": all(
            c.only_the_margin_refuses_it for c in failing
        ),
        "backbone_rate_that_would_close_the_worst_phagocytic_corner": (
            (
                GUARDED_BAR_PER_DAY
                - delivered_penetration(POLYAMINE_IGG_MULTIPLIER_BRACKET[0])
                * RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
            )
            / _nitrosourea_penetration_bracket()[0]
        ),
        "verdict": "PARAMETER_SENSITIVE",
    }


def the_surviving_corner() -> dict[str, object]:
    """The one corner of sixteen that refuses, and exactly what refuses it."""
    corners = [c for c in all_sixteen_corners() if not c.clears_the_guarded_bar]
    if len(corners) != 1:  # pragma: no cover - pinned by a test
        raise ValueError(f"expected exactly one failing corner, found {len(corners)}")
    corner = corners[0]
    return {
        "multiplier": corner.multiplier,
        "resident_rate_per_day": corner.resident_rate_per_day,
        "nitrosourea_penetration": corner.nitrosourea_penetration,
        "backbone_kill_per_day": corner.backbone_kill_per_day,
        "compartment_kill_per_day": corner.compartment_kill_per_day,
        "ratio_to_the_bare_bar": corner.compartment_kill_per_day / LYMPHOMA_BAR_PER_DAY,
        "ratio_to_the_guarded_bar": corner.compartment_kill_per_day / GUARDED_BAR_PER_DAY,
        "clears_the_bare_bar": corner.clears_the_bare_bar,
        "clears_the_guarded_bar": corner.clears_the_guarded_bar,
        "only_the_margin_refuses_it": corner.only_the_margin_refuses_it,
        "what_this_means": (
            "all four measured brackets at their simultaneous pessimistic ends clear the bar this "
            "programme would grade against if the bar were certain, and fail the 10% margin that "
            "exists because it is not. MARGIN_GUARD was introduced to refuse a closure resting on "
            "a margin this thin, so it refuses this one, by the same rule and with no exception "
            "made for the route it inconveniences."
        ),
    }


def what_this_does_not_show() -> tuple[str, ...]:
    """The limits, stated where they cannot be separated from the result."""
    return (
        ("That the two arms' rates add. Independent additivity of a phagocytic rate and a "
         "nitrosourea kill on the same cells in the same compartment is an assumption, not a "
         "measurement, and it is this module's load-bearing one. If the arms compete -- for "
         "example if a nitrosourea-damaged cell is a worse phagocytic target -- the combination "
         "overstates the kill and the surviving corner widens."),
        ("That a cationized anti-CD47 construct retains canine CD47 binding. PMID 10537059 "
         "measured retention for a cationized anti-tetanus Fab'2, which is a different antibody "
         "against a different antigen in a different species' system. The transfer is named, not "
         "hidden, and it is a transfer."),
        ("That the permeability multiplier measured for putrescine-IgG in rats transfers to a "
         "canine Fc fusion. PMID 8627316 measured IgG, and an Fc fusion is a larger and differently "
         "shaped molecule; the multiplier is carried across both species and format."),
        ("That the resident phagocytic bracket applies in the sanctuary sub-compartment. Report "
         "146 already recorded that engraftment is measured into the resident PNS macrophage pool "
         "and not specifically into the endoneurium of a nerve trunk, and that distinction is "
         "unchanged by anything here."),
        ("That 0.9661 or 0.99998 is a probability of durability. They are fractions of a swept "
         "parameter box under a log-uniform prior chosen for scale-invariance, not frequencies of "
         "anything. Durability remains a conjunction, and one corner of the box refuses."),
    )


def decide_penetration_threshold() -> dict[str, object]:
    """What this report does and does not move."""
    two = sweep_two_measured_brackets(n=20000)
    four = sweep_with_the_nitrosourea_arm(n=20000)
    return {
        "the_three_names_are_one_number": the_three_names_are_one_number()[
            "they_are_the_same_number"
        ],
        "required_penetration_fraction": required_penetration_fraction(
            RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
        ),
        "delivered_penetration_bracket": delivered_penetration_bracket(),
        "crossover_multiplier": crossover_multiplier(),
        "phagocytic_arm_corners_clearing": two["n_corners_clearing_the_guarded_bar"],
        "phagocytic_arm_corners": two["n_corners"],
        "with_nitrosourea_corners_clearing": four["n_corners_clearing_the_guarded_bar"],
        "with_nitrosourea_corners": four["n_corners"],
        "surviving_corners": four["n_corners_failing"],
        "the_surviving_corner_clears_the_bare_bar": the_surviving_corner()[
            "clears_the_bare_bar"
        ],
        "report_155_blocker_status": (
            "reframed, not closed: retention of antigen binding under cationization is measured "
            "in another system (PMID 10537059) and the mechanism is a surface-carboxyl "
            "substitution (PMID 11833458), so the question is stoichiometric and has an existence "
            "proof rather than being an unanswerable binary"
        ),
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "why_the_route_does_not_move": (
            "one corner of sixteen fails the guarded bar. Invariant 7 admits no sub-bar closure "
            "and the ClosureLedger refuses it structurally. A 96.61% or 99.998% closing fraction "
            "is PARAMETER_SENSITIVE, which is not closure however close to unanimity it comes."
        ),
    }


def penetration_threshold_claim() -> Claim:
    """The graded claim: a requirement met across most, not all, of two measured brackets."""
    corner = the_surviving_corner()
    return Claim(
        name="L6 required penetration is straddled by the measured polyamine bracket",
        statement=(
            "The penetration fraction this compartment requires is "
            f"{required_penetration_fraction(RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]):.6f}, the "
            "same number reports 146, 151 and 156 each named differently. Raising the stored "
            "penetration coefficient by the measured polyamine multiplier bracket delivers "
            f"{delivered_penetration_bracket()[0]:.4f}-{delivered_penetration_bracket()[1]:.4f}, "
            f"which straddles it at {crossover_multiplier():.2f}x. Three of four corners of the "
            "two measured brackets clear the guarded bar, and fifteen of sixteen once the "
            "nitrosourea arm the route is already graded against is added. The surviving corner "
            f"delivers {corner['compartment_kill_per_day']:.5f}/day, which is "
            f"{corner['ratio_to_the_bare_bar']:.4f}x the bare bar and "
            f"{corner['ratio_to_the_guarded_bar']:.4f}x the guarded bar: it clears the bar and "
            "fails the margin. The route therefore remains PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 8627316 (polyamine permeability multipliers, rat BNB and BBB); PMID "
                "10537059 (cationized anti-tetanus Fab'2 retains affinity); PMID 11833458 "
                "(cationization converts superficial carboxyl groups, and can compromise "
                "affinity); report 133's resident phagocytic bracket; this programme's "
                "measured nitrosourea penetration bracket and backbone kill sweep"
            ),
            note=(
                "Reported as a swept box with one failing corner, not as odds. The failing corner "
                "clears the bare bar and fails only MARGIN_GUARD, which is stated rather than "
                "rounded away."
            ),
            transfer_direction="rat and bovine/rat in vitro barrier systems -> canine CNS and PNS",
            scope="stratum",
            scope_fraction=0.9375,
            scope_basis=(
                "fifteen of the sixteen corners of the four measured brackets clear the guarded "
                "bar; the sixteenth is the simultaneous pessimistic corner and it does not"
            ),
            transferred_value="111-349x permeability multiplier; retained antigen affinity",
            transferred_from="PMID 8627316; PMID 10537059",
            stipulated_inputs=(
                ("that the phagocytic and nitrosourea arms' rates add independently on the same "
                 "cells in the same compartment"),
                ("that the polyamine multiplier measured for rat IgG transfers to a canine Fc "
                 "fusion of different size and shape"),
                ("that affinity retention measured for a cationized anti-tetanus Fab'2 transfers "
                 "to a cationized anti-CD47 construct"),
                ("that report 133's resident phagocytic bracket applies in the sanctuary "
                 "sub-compartment rather than only the pool it was measured in"),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "penetration", "report-157"),
    )
