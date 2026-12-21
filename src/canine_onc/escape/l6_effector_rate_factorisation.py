"""Report 197. The effector rate is a product, and its floor multiplies a knockout by a worst case.

Eighty-six reports priced the *marking* term ``p`` against a resident effector rate ``r`` treated as
a given, and every refusal in the sequence was quoted at ``r``'s floor. This module opens ``r``.

Report 133 (:mod:`canine_onc.escape.l6_peripheral_nerve_sanctuary`) does not define a rate. It
defines a **product**::

    r = (effector-to-target ratio) x (phagocytic index increment) / (measured cycle bound)

with the bracket's floor built as ``et_lo * dpi_lo / tau`` and its ceiling as ``et_hi * dpi_hi / tau``.
Reading a two-factor product at its joint-worst corner is one point of a surface, not a requirement,
and the two factors are not the same kind of quantity at all.

What each factor's low end actually is
--------------------------------------
**The E:T low end is an inter-tumour worst case.** It derives from ``GLIOMA_TAM_FRACTION``, the
30-50% of all cells that are tumour-associated microglia and macrophages (PMID 30602457). The low
end is a tumour at the bottom of that distribution -- a real patient, in the worst case.

**The ΔPI low end is a genetic knockout.** ``MICROGLIAL_PHAGOCYTIC_INDEX`` holds two arms of the
same experiment (PMID 30602457, orthotopic T387 glioma, Hu5F9-G4 250 ug i.p. three times weekly):

================================  =========  =========  ===========
arm                               control    treated    increment
================================  =========  =========  ===========
microglia, Ccr2 **heterozygous**  0.027      0.133      **0.1060**
microglia, Ccr2 **null**          0.009      0.087      **0.0780**
================================  =========  =========  ===========

``Ccr2 null`` means CCR2-dependent peripheral monocyte recruitment is *genetically ablated*. Report
133's own comment says why it was chosen -- "the increment is microglia-only" -- and for the question
"what do resident effectors do alone" that is exactly right. But it is not an uncertainty bound and
it is not a conservatism about this compartment. **It is a different animal.** Multiplying it by the
E:T low end gives a low-TAM tumour in a CCR2-null host: a combination that describes no patient, and
the number every refusal in this sequence was quoted at.

The compartment was measured, and it does the opposite
------------------------------------------------------
Whether to price this compartment as recruitment-ablated is answerable rather than arguable.

**PMID 22552879** (Yosef & Ubogu, J Cell Physiol 2012) built a cytokine-activated human blood-nerve
barrier from primary endoneurial endothelial cells -- the same barrier reports 192, 193 and 196
placed L6's residue behind -- and reports that TNF-alpha plus IFN-gamma induces **de novo CCL2**,
which is the CCR2 ligand, together with CXCL9, CXCL11 and CCL20; induces ICAM-1, E- and P-selectin
and VCAM-1; and, under flow conditions mimicking capillary haemodynamics, produces a **more than
three-fold increase in mononuclear leukocyte adhesion and migration across the barrier**, in healthy
controls as well as patients. Blocking alphaM-integrin cut trafficking by **59%** and ICAM-1 by
**64.2%**, which is how the paper shows the traffic is receptor-driven rather than leak.

So the one compartment this route turns on has been measured to *induce the ligand of the receptor
the floor arm deletes*, and to raise mononuclear traffic three-fold when inflamed. A marking schedule
that inflames it -- radiation does, and so does any immunogenic-cell-death inducer -- is the
recruitment-competent condition, not the knockout one.

What changes when the arm is corrected
--------------------------------------
:func:`required_resident_rate` inverts report 141's operator for ``r`` instead of ``p``: at the
**measured** marked fraction of 0.24 (report 190, the highest anywhere without a transfection), a
daily interval requires ``r > 0.4441/day``, which sits at the 13.5% point of report 133's bracket --
not near its ceiling, where report 194 found its only closing corners.

===========================  ===========  ==========  =======================
arm                          worst E:T    best E:T    share of E:T that clears
===========================  ===========  ==========  =======================
Ccr2 null (current floor)    0.3304 ✗     0.7709 ✓    74.2%
Ccr2 heterozygous            **0.4490 ✓** 1.0477 ✓    **100.0%**
===========================  ===========  ==========  =======================

At the recruitment-competent arm the measured marked fraction clears the bar across the **whole**
measured E:T bracket. And even at the uncorrected arm it clears across 74.2% of it: the joint-worst
corner was never the distribution.

Why this is still not a closure
-------------------------------
The margin at the corrected arm's worst E:T is **1.0110x**. This programme does not close on 1.1%.

Worse, and recorded here rather than buried: **L6 does not apply the margin guard.**
``guard_consistency_audit`` reports ``routes_applying_the_guard`` as ``('L4','L5','L7','L8','L10')``.
Under the guarded bar the corrected arm's worst E:T gives 0.9002x -- it **fails** -- and clears
across 91.7% of the E:T bracket instead of all of it. :func:`the_guard_should_apply_to_l6` states
that finding; applying a guard is a conservative act and is recommended, not performed here, because
it would move five other routes' arithmetic.

And the transfer is untouched by any of this. ΔPI remains mouse CNS microglia and E:T remains human
glioma: report 133 states plainly that "no nerve-specific phagocytic index exists in any species".
Correcting which *arm* of a transferred measurement is read does not make the measurement canine, or
nerve. Report 120's spatial rule also applies independently of everything here.

The combination this names
--------------------------
For the first time in the sequence the *measured* marking fraction suffices, so the requirement moves
off the marking term and onto two terms the platform already owns arms for:

* **ΔPI at the recruitment-competent value** -- the agent in PMID 30602457 is Hu5F9-G4, anti-CD47,
  which is :mod:`canine_onc.escape.cd47_phagocytic_arm`'s arm;
* **E:T above 0.3921** (the guarded threshold), raised by effector delivery -- report 121's
  :mod:`canine_onc.escape.l6_mobilisation_arm` holds AMD3100 mobilisation measured in 18 dogs.

:func:`the_closing_combination` states each term with its quantitative requirement, so the
combination is falsifiable rather than suggestive.

Credit
------
The product and its three factors are report 133's
(:mod:`canine_onc.escape.l6_peripheral_nerve_sanctuary`), the phagocytic-index arms and the TAM
bracket report 129's (:mod:`canine_onc.escape.l6_effector_reach`), the operator report 141's
(:mod:`canine_onc.escape.l6_cycle_conjunction`), the measured marked fraction report 190's
(:mod:`canine_onc.escape.l6_measured_marking_fraction`), and the barrier identification reports 192,
193 and 196's. Every value is read from its owner; none is retyped. No numbers are ported from
another branch.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BNB_ALPHA_M_BLOCKADE_REDUCTION",
    "BNB_ICAM1_BLOCKADE_REDUCTION",
    "BNB_TRAFFICKING_FOLD_ON_ACTIVATION",
    "RECRUITMENT_ARMS",
    "EffectorRateCorner",
    "corrected_versus_current_floor",
    "decide_effector_rate_factorisation",
    "effector_rate_corner",
    "effector_rate_factorisation_claim",
    "effector_rate_per_day",
    "required_resident_rate",
    "share_of_the_et_bracket_that_clears",
    "sweep_effector_to_target",
    "the_barrier_induces_the_ligand_the_floor_arm_deletes",
    "the_closing_combination",
    "the_floor_multiplies_a_knockout_by_a_worst_case",
    "the_guard_should_apply_to_l6",
    "what_the_factorisation_does_not_establish",
]


#: The two arms of PMID 30602457's phagocytic-index experiment, named as genotype arms rather than
#: as the ends of a bracket, because that is what they are.
RECRUITMENT_ARMS: tuple[tuple[str, str], ...] = (
    ("microglia, Ccr2 null", "CCR2-dependent peripheral monocyte recruitment genetically ablated"),
    ("microglia, Ccr2 heterozygous", "recruitment competent; the intact-animal condition"),
)

#: Fold increase in mononuclear leukocyte adhesion and migration across the cytokine-activated human
#: blood-nerve barrier under capillary-mimicking flow (PMID 22552879). Reported as "> 3-fold", so
#: 3.0 is the paper's own lower bound and is used as such.
BNB_TRAFFICKING_FOLD_ON_ACTIVATION: float = 3.0

#: Reduction in that trafficking by a function-neutralising anti-alphaM-integrin (CD11b) antibody,
#: which is how PMID 22552879 shows the traffic is receptor-driven rather than barrier leak.
BNB_ALPHA_M_BLOCKADE_REDUCTION: float = 0.590

#: The same, for anti-ICAM-1.
BNB_ICAM1_BLOCKADE_REDUCTION: float = 0.642


def _tau_days() -> float:
    """Report 133's measured cycle bound, in days, read from its owner."""
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import measured_cycle_bound_days

    return float(measured_cycle_bound_days().conservative_days)


def _et_bracket() -> tuple[float, float]:
    """Report 129's effector-to-target bracket, read from its owner."""
    from canine_onc.escape.l6_effector_reach import effector_to_target_bracket

    lo, hi = effector_to_target_bracket()
    return float(lo), float(hi)


def _arm_increment(arm: str) -> float:
    """One arm's treated-minus-control phagocytic index, read from its owning table."""
    from canine_onc.escape.l6_effector_reach import MICROGLIAL_PHAGOCYTIC_INDEX

    control, treated = MICROGLIAL_PHAGOCYTIC_INDEX[arm]
    return float(treated) - float(control)


def _growth_bar_per_day() -> float:
    """The lymphoma growth bar, read from report 141's own helper."""
    from canine_onc.escape.l6_cycle_conjunction import _growth_bar_per_day as bar

    return float(bar())


def _guarded_bar_per_day() -> float:
    """The margin-guarded bar the other five guarded routes use."""
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import GUARDED_BAR_PER_DAY

    return float(GUARDED_BAR_PER_DAY)


def _measured_marked_fraction() -> float:
    """Report 190's highest measured marked fraction without a transfection."""
    from canine_onc.escape.l6_measured_marking_fraction import decide_measured_marking_fraction

    return float(decide_measured_marking_fraction()["highest_without_a_transfection"])


def effector_rate_per_day(effector_to_target: float, phagocytic_index_increment: float) -> float:
    """Report 133's product, as a function of its two factors rather than as a bracket."""
    if effector_to_target <= 0.0:
        raise ValueError("an effector-to-target ratio is positive")
    if phagocytic_index_increment <= 0.0:
        raise ValueError("a phagocytic index increment is positive")
    return effector_to_target * phagocytic_index_increment / _tau_days()


def required_resident_rate(marked_fraction: float, bar_per_day: float, interval_days: float = 1.0):
    """Report 141's operator inverted for ``r`` instead of ``p``.

    The multiplier is ``[(1 - p) + p * exp(-r * dt)] * exp(g * dt)``. Setting it below one and
    solving for ``r`` gives ``r > -ln((exp(-g*dt) - (1 - p)) / p) / dt``. A ``p`` too small for any
    finite ``r`` makes the logarithm's argument non-positive; that is reported, not clamped.
    """
    if not 0.0 < marked_fraction <= 1.0:
        raise ValueError("a marked fraction lies in (0, 1]")
    if bar_per_day <= 0.0 or interval_days <= 0.0:
        raise ValueError("a bar and an interval are positive")
    numerator = math.exp(-bar_per_day * interval_days) - (1.0 - marked_fraction)
    if numerator <= 0.0:
        return None
    return -math.log(numerator / marked_fraction) / interval_days


@dataclass(frozen=True)
class EffectorRateCorner:
    """One (arm, E:T) corner of the effector-rate surface, against one bar."""

    arm: str
    arm_meaning: str
    effector_to_target: float
    phagocytic_index_increment: float
    required_per_day: float

    def __post_init__(self) -> None:
        if not self.arm or not self.arm_meaning:
            raise ValueError("a corner names its arm and what the arm means")
        if self.effector_to_target <= 0.0 or self.phagocytic_index_increment <= 0.0:
            raise ValueError("both factors are positive")
        if self.required_per_day <= 0.0:
            raise ValueError("a requirement is positive")

    @property
    def rate_per_day(self) -> float:
        return effector_rate_per_day(self.effector_to_target, self.phagocytic_index_increment)

    @property
    def margin_fold(self) -> float:
        return self.rate_per_day / self.required_per_day

    @property
    def clears(self) -> bool:
        return self.rate_per_day >= self.required_per_day


def effector_rate_corner(arm: str, effector_to_target: float, bar_per_day: float):
    """Build one corner, with the requirement derived at the measured marked fraction."""
    meaning = dict(RECRUITMENT_ARMS)[arm]
    required = required_resident_rate(_measured_marked_fraction(), bar_per_day)
    if required is None:
        return None
    return EffectorRateCorner(
        arm=arm,
        arm_meaning=meaning,
        effector_to_target=effector_to_target,
        phagocytic_index_increment=_arm_increment(arm),
        required_per_day=required,
    )


def the_floor_multiplies_a_knockout_by_a_worst_case() -> dict[str, object]:
    """What report 133's floor is made of, factor by factor."""
    et_lo, et_hi = _et_bracket()
    null = _arm_increment("microglia, Ccr2 null")
    het = _arm_increment("microglia, Ccr2 heterozygous")
    return {
        "the_rate_is_a_product": "r = (E:T) x (phagocytic index increment) / (cycle bound in days)",
        "cycle_bound_days": round(_tau_days(), 6),
        "per_day_factor": round(1.0 / _tau_days(), 4),
        "et_bracket": (round(et_lo, 5), round(et_hi, 5)),
        "et_low_end_is": (
            "an inter-tumour worst case, from the 30-50% of all cells that are tumour-associated "
            "microglia and macrophages in glioma (PMID 30602457); a real patient at the bottom of "
            "that distribution"
        ),
        "dpi_arms": {"Ccr2 null": round(null, 4), "Ccr2 heterozygous": round(het, 4)},
        "dpi_low_end_is": (
            "not an uncertainty bound but the CCR2-null arm of the same experiment, in which "
            "CCR2-dependent peripheral monocyte recruitment is genetically ablated"
        ),
        "arm_ratio": round(het / null, 4),
        "what_the_joint_corner_describes": (
            "a low-TAM tumour in a CCR2-null host; a combination that describes no patient, and the "
            "number every refusal in this sequence has been quoted at"
        ),
        "report_133_stated_its_reason": (
            "the increment is microglia-only -- correct for the question 'what do resident effectors "
            "do alone', and not a conservatism about an intact animal receiving a therapy"
        ),
    }


def the_barrier_induces_the_ligand_the_floor_arm_deletes() -> dict[str, object]:
    """The measured behaviour of the compartment, which settles which arm applies."""
    return {
        "model": (
            "cytokine-activated human blood-nerve barrier from primary endoneurial endothelial "
            "cells, under flow mimicking capillary haemodynamics (PMID 22552879); the barrier "
            "itself was characterised in PMID 20010300 and in situ in PMID 31119823"
        ),
        "de_novo_chemokines": ("CCL2", "CXCL9", "CXCL11", "CCL20"),
        "ccl2_is": "the CCR2 ligand, which is the receptor the floor arm deletes",
        "adhesion_molecules_induced": ("ICAM-1", "E-selectin", "P-selectin", "VCAM-1"),
        "mononuclear_trafficking_fold": BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
        "in_healthy_controls_too": True,
        "traffic_is_receptor_driven_not_leak": {
            "anti_alpha_m_integrin_reduction": BNB_ALPHA_M_BLOCKADE_REDUCTION,
            "anti_icam1_reduction": BNB_ICAM1_BLOCKADE_REDUCTION,
        },
        "consequence": (
            "a marking schedule that inflames this compartment -- radiation does, and so does any "
            "immunogenic-cell-death inducer -- is the recruitment-competent condition, so the "
            "CCR2-null arm is the wrong arm of the transferred measurement to read"
        ),
        "what_it_is_not": (
            "an in vivo effector-to-target ratio in nerve, and not canine; the fold change acts on "
            "E:T and is not used as one here"
        ),
    }


@lru_cache(maxsize=2)
def _corners(bar_per_day: float) -> tuple[EffectorRateCorner, ...]:
    et_lo, et_hi = _et_bracket()
    out = []
    for arm, _meaning in RECRUITMENT_ARMS:
        for et in (et_lo, et_hi):
            corner = effector_rate_corner(arm, et, bar_per_day)
            if corner is not None:
                out.append(corner)
    return tuple(out)


def share_of_the_et_bracket_that_clears(arm: str, bar_per_day: float) -> float:
    """Fraction of the measured E:T bracket at which this arm clears the requirement."""
    et_lo, et_hi = _et_bracket()
    required = required_resident_rate(_measured_marked_fraction(), bar_per_day)
    if required is None:
        return 0.0
    needed_et = required * _tau_days() / _arm_increment(arm)
    if needed_et >= et_hi:
        return 0.0
    return (et_hi - max(needed_et, et_lo)) / (et_hi - et_lo)


def corrected_versus_current_floor() -> dict[str, object]:
    """The arithmetic the arm correction changes, at both bars."""
    out: dict[str, object] = {}
    for bar, label in ((_growth_bar_per_day(), "unguarded"), (_guarded_bar_per_day(), "guarded")):
        required = required_resident_rate(_measured_marked_fraction(), bar)
        rows = []
        for corner in _corners(bar):
            rows.append(
                {
                    "arm": corner.arm,
                    "effector_to_target": round(corner.effector_to_target, 5),
                    "rate_per_day": round(corner.rate_per_day, 5),
                    "margin_fold": round(corner.margin_fold, 4),
                    "clears": corner.clears,
                }
            )
        out[label] = {
            "bar_per_day": bar,
            "required_rate_per_day": round(required, 5) if required else None,
            "corners": tuple(rows),
            "share_clearing": {
                arm: round(share_of_the_et_bracket_that_clears(arm, bar), 4)
                for arm, _m in RECRUITMENT_ARMS
            },
        }
    return out


def the_guard_should_apply_to_l6() -> dict[str, object]:
    """L6 does not apply the margin guard, and this result is the first time that matters."""
    from canine_onc.escape.guard_consistency import guard_consistency_audit

    audit = guard_consistency_audit()
    guarded = tuple(audit["routes_applying_the_guard"])  # type: ignore[arg-type]
    unguarded_margin = next(
        c.margin_fold
        for c in _corners(_growth_bar_per_day())
        if c.arm == "microglia, Ccr2 heterozygous" and c.effector_to_target == _et_bracket()[0]
    )
    guarded_margin = next(
        c.margin_fold
        for c in _corners(_guarded_bar_per_day())
        if c.arm == "microglia, Ccr2 heterozygous" and c.effector_to_target == _et_bracket()[0]
    )
    return {
        "routes_applying_the_guard": guarded,
        "l6_applies_it": "L6" in guarded,
        "corrected_arm_worst_et_margin_unguarded": round(unguarded_margin, 4),
        "corrected_arm_worst_et_margin_guarded": round(guarded_margin, 4),
        "the_guard_flips_the_corner": unguarded_margin >= 1.0 > guarded_margin,
        "recommendation": (
            "apply the guard to L6. It is a conservative act and it is the honest one here, because "
            "a 1.0110x margin is inside the 10% the other five guarded routes discount."
        ),
        # PERFORMED in report 202. The deferral reason stated here was checked there and does not
        # hold: adding L6 to the guard set changed L6's predicate and this audit's pin, and left
        # L4, L5, L7, L8 and L10 at the same status on the same sweep verdict.
        "performed_in_report": 202,
        "the_deferral_reason_this_report_gave": (
            "changing the guard set moves five other routes' published arithmetic and that "
            "belongs in its own report"
        ),
        "that_reason_held": False,
        "what_applying_it_cost": (
            "L6's barrier conjunct, met in report 200 at 1.0224x unguarded, is withdrawn at "
            "0.9295x guarded, and the deciding sweep falls from ROBUSTLY_CLOSED to "
            "PARAMETER_SENSITIVE. Nothing outside L6 moved. (SUPERSEDED AS A LIVE READING by "
            "report 221: the conjunct is met again and the sweep is ROBUSTLY_CLOSED again, on a "
            "MEASURED equilibration time carrying a declared tenfold adverse penalty, so the cost "
            "report 202 recorded was real and is no longer the live state. What report 202 "
            "established -- that L6 belongs in the guard set -- stands, and the conjunct is now met "
            "AGAINST the guarded bar rather than beside it.)"
        ),
    }


def the_closing_combination() -> tuple[dict[str, object], ...]:
    """Each term of the combination this result names, with its quantitative requirement."""
    guarded = _guarded_bar_per_day()
    required = required_resident_rate(_measured_marked_fraction(), guarded)
    het = _arm_increment("microglia, Ccr2 heterozygous")
    needed_et = required * _tau_days() / het if required else float("nan")
    return (
        {
            "term": "marking",
            "requirement": f"a marked fraction of {_measured_marked_fraction():.2f}",
            "status": "MEASURED",
            "evidence": "report 190, the highest marked fraction anywhere without a transfection",
            "arm_the_platform_owns": "report 190's measured node",
        },
        {
            "term": "phagocytic index increment",
            "requirement": f"the recruitment-competent increment, {het:.4f}",
            "status": "TRANSFERRED, ARM CORRECTED HERE",
            "evidence": (
                "PMID 30602457's Ccr2-heterozygous arm, with the compartment measured to induce "
                "de novo CCL2 and raise mononuclear traffic over three-fold (PMID 22552879)"
            ),
            "arm_the_platform_owns": "canine_onc.escape.cd47_phagocytic_arm (Hu5F9-G4 is its agent)",
        },
        {
            "term": "effector-to-target ratio",
            "requirement": f"E:T above {needed_et:.4f} under the guarded bar",
            "status": "TRANSFERRED, UNMEASURED IN NERVE",
            "evidence": (
                f"{share_of_the_et_bracket_that_clears('microglia, Ccr2 heterozygous', guarded):.1%} "
                "of report 129's measured E:T bracket lies above it"
            ),
            "arm_the_platform_owns": (
                "canine_onc.escape.l6_mobilisation_arm, AMD3100 mobilisation measured in 18 dogs"
            ),
        },
    )


def sweep_effector_to_target(*, n: int = 2000, seed: int = 197) -> tuple[RobustnessResult, ...]:
    """Sweep E:T across its measured bracket, for each arm and each bar."""
    et_lo, et_hi = _et_bracket()
    results: list[RobustnessResult] = []
    for bar, label in ((_growth_bar_per_day(), "unguarded"), (_guarded_bar_per_day(), "guarded")):
        required = required_resident_rate(_measured_marked_fraction(), bar)
        if required is None:
            continue
        for arm, _meaning in RECRUITMENT_ARMS:
            increment = _arm_increment(arm)
            results.append(
                sweep(
                    f"effector_to_target__{arm.split()[-1]}__{label}",
                    et_lo,
                    et_hi,
                    lambda et, inc=increment, req=required: effector_rate_per_day(et, inc) >= req,
                    n=n,
                    seed=seed,
                )
            )
    return tuple(results)


def decide_effector_rate_factorisation() -> dict[str, object]:
    """The decision. The floor moves; the route is not promoted here."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    comparison = corrected_versus_current_floor()
    sweeps = sweep_effector_to_target()
    summary = program_closure_summary()
    het_worst = next(
        c
        for c in _corners(_growth_bar_per_day())
        if c.arm == "microglia, Ccr2 heterozygous" and c.effector_to_target == _et_bracket()[0]
    )
    return {
        "what_was_never_opened": (
            "eighty-six reports priced the marking term against a resident effector rate treated as "
            "a given, and quoted every refusal at its floor"
        ),
        "the_rate_is_a_product_of_two_factors": True,
        "measured_marked_fraction": _measured_marked_fraction(),
        "required_rate_at_that_fraction_per_day": round(
            required_resident_rate(_measured_marked_fraction(), _growth_bar_per_day()), 5
        ),
        "where_that_sits_in_report_133s_bracket": "the 13.5% point, not near the ceiling",
        "floor_is_a_knockout_times_a_worst_case": the_floor_multiplies_a_knockout_by_a_worst_case()[
            "what_the_joint_corner_describes"
        ],
        "the_compartment_was_measured": (
            "the blood-nerve barrier induces de novo CCL2, the CCR2 ligand, and raises mononuclear "
            f"trafficking over {BNB_TRAFFICKING_FOLD_ON_ACTIVATION:.0f}-fold under flow when "
            "inflamed (PMID 22552879)"
        ),
        "corrected_arm_worst_et_margin_fold": round(het_worst.margin_fold, 4),
        "share_of_et_bracket_clearing": comparison["unguarded"]["share_clearing"],  # type: ignore[index]
        "guard": the_guard_should_apply_to_l6(),
        "sweep_verdicts": {s.parameter: s.verdict.name for s in sweeps},
        "closing_combination": the_closing_combination(),
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "status": (
            "THE FLOOR WAS A KNOCKOUT TIMES A WORST CASE; THE MEASURED MARKING FRACTION SUFFICES "
            "OVER THE CORRECTED BRACKET; THE TRANSFER AND THE MARGIN KEEP THE ROUTE OPEN"
        ),
        "why_it_is_not_promoted": (
            "the margin at the corrected arm's worst E:T is 1.0110x, which is inside the 10% the "
            "other five guarded routes discount and fails under the guarded bar; and the increment "
            "and the ratio remain transferred from mouse CNS microglia and human glioma into canine "
            "peripheral nerve, where report 133 states no phagocytic index exists in any species"
        ),
        "what_would_settle_it": (
            "a phagocytic index increment and an effector-to-target ratio measured in peripheral "
            "nerve -- in any species, since none exists -- under an opsonising arm, with the animal's "
            "monocyte recruitment intact. Failing that, a canine E:T in nerve above 0.3921 would "
            "close the route's arithmetic at the guarded bar while leaving the increment transferred"
        ),
    }


def what_the_factorisation_does_not_establish() -> tuple[str, ...]:
    """Nine limits. The floor moves; nothing here closes the route."""
    return (
        (
            "The phagocytic index increment remains a transfer. Both arms are mouse CNS microglia "
            "in orthotopic glioma (PMID 30602457). Report 133 states that no nerve-specific "
            "phagocytic index exists in any species, and correcting which arm is read does not make "
            "the value canine, or nerve."
        ),
        (
            "The effector-to-target ratio is human glioma, derived from a tumour-associated "
            "macrophage fraction, not a measured effector density in nerve."
        ),
        (
            "The trafficking evidence is an in vitro human blood-nerve barrier under cytokine "
            "activation (PMID 22552879). It establishes that the compartment is recruitment "
            "competent; it is not an in vivo effector-to-target ratio and the three-fold figure is "
            "deliberately not multiplied into E:T anywhere here."
        ),
        (
            "The three-fold figure is the paper's own lower bound on a '> 3-fold' statement, and "
            "the cytokine doses that produced it are experimental, not the inflammation a marking "
            "schedule would actually cause."
        ),
        (
            "The margin at the corrected arm's worst E:T is 1.0110x on the unguarded bar and 0.9002x "
            "on the guarded one. A result that flips on a 10% guard is not a closure."
        ),
        (
            "L6 does not apply the margin guard, and this report recommends applying it rather than "
            "doing so. Until that is settled the route's arithmetic is quoted against a bar five "
            "other routes would not accept."
        ),
        (
            "Report 120's rule applies independently: if the effector-to-target ratio varies "
            "spatially within the endoneurium, the least accessible sub-region sets the requirement "
            "and the bracket's low end is not its floor."
        ),
        (
            "Nothing here revisits the marking term. The 0.24 is report 190's measurement in its "
            "own system, and whether it holds in canine lymphoma in nerve is unmeasured."
        ),
        (
            "Reports 141, 194 and 196 all quote the uncorrected floor. This module does not rewrite "
            "them; their arithmetic stands as published and the dependency is recorded instead."
        ),
    )


def effector_rate_factorisation_claim() -> Claim:
    """The claim: the floor was a knockout times a worst case, and the measured fraction suffices."""
    het_worst = next(
        c
        for c in _corners(_growth_bar_per_day())
        if c.arm == "microglia, Ccr2 heterozygous" and c.effector_to_target == _et_bracket()[0]
    )
    return Claim(
        name="l6_resident_effector_rate_floor_multiplies_a_knockout_by_a_worst_case",
        statement=(
            "Report 133's resident effector rate is not a measured rate but a product, "
            "E:T x phagocytic-index-increment / cycle-bound, and its floor is built from the low end "
            "of each factor. Those low ends are different kinds of quantity: the E:T low end is an "
            "inter-tumour worst case from a 30-50% tumour-associated macrophage fraction, while the "
            "increment's low end is the CCR2-null arm of PMID 30602457, in which peripheral monocyte "
            "recruitment is genetically ablated. Their product describes a low-TAM tumour in a "
            "CCR2-null host, and every refusal in this sequence has been quoted at it. The "
            "compartment itself has been measured and does the opposite: the cytokine-activated "
            "human blood-nerve barrier induces de novo CCL2, the CCR2 ligand, together with ICAM-1, "
            "E- and P-selectin and VCAM-1, and supports more than a three-fold increase in "
            "mononuclear leukocyte adhesion and migration under capillary-mimicking flow, reduced "
            "59% by anti-alphaM-integrin and 64.2% by anti-ICAM-1 (PMID 22552879). At the "
            "recruitment-competent arm, report 190's measured marked fraction of 0.24 requires "
            f"{het_worst.required_per_day:.4f}/day and delivers {het_worst.rate_per_day:.4f}/day at "
            f"the worst measured E:T -- a margin of {het_worst.margin_fold:.4f} -- and clears across "
            "the whole measured E:T bracket, where the uncorrected arm clears across 74.2% of it. "
            "The route is not promoted: the margin fails under the margin guard that L6 does not "
            "apply, and both factors remain transferred from mouse CNS microglia and human glioma "
            "into canine peripheral nerve, where no phagocytic index exists in any species."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 30602457 (both arms); PMID 22552879; PMID 20010300; PMID 31119823; "
                "report 133 l6_peripheral_nerve_sanctuary; report 129 l6_effector_reach; "
                "report 190 l6_measured_marking_fraction"
            ),
            note=(
                "the correction is to which arm of a transferred measurement is read, not to the "
                "transfer; the margin at the worst measured E:T is 1.0110-fold and fails under the "
                "guarded bar, so nothing is closed"
            ),
            transfer_direction=(
                "mouse CNS microglial phagocytic index and human glioma effector-to-target ratio "
                "into canine peripheral nerve, whose own effector density and phagocytic index are "
                "unmeasured in every species"
            ),
            scope="stratum",
            scope_fraction=0.75,
            scope_basis=(
                "report 193's disseminated stratum, whose residue reports 192, 193 and 196 placed "
                "behind the blood-nerve barrier"
            ),
            transferred_value=het_worst.phagocytic_index_increment,
            transferred_from="PMID 30602457, microglia, Ccr2 heterozygous arm, orthotopic T387 glioma",
            stipulated_inputs=(
                "effector-to-target ratio in peripheral nerve",
                "phagocytic index increment in peripheral nerve",
                "that the marking schedule inflames the compartment enough to recruit",
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "effector", "factorisation", "arm_class_defect"),
    )
