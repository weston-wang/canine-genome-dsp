"""Swapping L6's steroid for the one the same assay measures as less effluxed.

Report 109 found that L6's closure rests entirely on prednisolone's fractional CNS access, priced
that access from a measured P-glycoprotein efflux ratio, and left the route PARTIAL because the
measured range of glucocorticoid P-gp induction straddles the mechanism's tolerance. This module
asks the obvious next question: **the route names a steroid, and the same assay measured seven
others.**

Why dexamethasone, on the measurement and not on the verdict
-----------------------------------------------------------
Among the congeners in PMID 22464980's Caco-2 table, the choice is forced:

- methylprednisolone (5.1) is *worse* than prednisolone. PMID 9452971 attributes this to the
  6-alpha-methyl group specifically, and the two congeners carrying it are the two highest ratios
  in the table;
- hydrocortisone (<=1.5) and aldosterone (<=1.5) sit at the assay's non-P-gp floor but are not
  lymphoid-kill agents at tolerable dose;
- prednisone (1.8) is a prodrug. Its own ratio is irrelevant to brain access because the species
  that circulates after hepatic conversion is prednisolone, at prednisolone's 4.5;
- **dexamethasone (2.1)** is the lowest ratio among the high-potency systemic glucocorticoids.

So dexamethasone is the best available choice by the measurement, independent of what it does to
the verdict. That ordering is pinned by a test.

Why the substitution buys access at constant kill
-------------------------------------------------
This is the step that has to be right, because the whole result rests on it. The access fraction
``phi`` is a *concentration ratio* (compartment over plasma), while the kill rate depends on local
concentration relative to the agent's own EC50. At equipotent dosing the two steroids run at the
same plasma-to-EC50 ratio by construction, through the same receptor (NR3C1 -> BIM), so

    compartment effect  =  phi * (plasma / EC50)

differs between them **only through phi**. The potency difference cancels: a more potent agent is
given at a proportionally lower dose, so its plasma concentration falls in the same proportion as
its EC50. No transferred potency figure is needed, and ``k_cns = phi * k`` -- which is
``ARM_TABLE``'s own model -- is exactly the self-consistent form under equipotency. The stipulated
input is equipotency itself, and it carries 36% of headroom: the steroid arm needs only
``k >= 0.0636/day``, 63.6% of the priced prednisolone rate, for the worst corner to still close.

What the substitution does to the compartment
---------------------------------------------
=============================== ================= ====================== =================
Steroid                         access bracket    k_cns (per day)        multiple of bar
=============================== ================= ====================== =================
prednisolone (ER 4.5)           0.2222 - 0.3333   0.1122 - 0.1233        1.25x - 1.37x
**dexamethasone (ER 2.1)**      0.4762 - 0.7143   0.1376 - 0.1614        1.53x - 1.79x
=============================== ================= ====================== =================

and to the verdict, at the mechanism's shorter censored canine horizon (1218 d, PMID 37756055):

- ``sweep_induction_on_dexamethasone`` over the measured induction range [1.0, 2.0]:
  **ROBUSTLY_CLOSED, 2002/2002**, against report 109's PARAMETER_SENSITIVE 1146/2002 for
  prednisolone. Tolerance rises from 1.488 to **3.190** at the raw efflux edge, well clear of the
  measured ceiling of 2.0;
- the joint bracket -- efflux ratio 1.4-2.1 crossed with induction 1.0-2.0 crossed with the
  declared seeding sweep -- closes at **every** sampled point at both 1218 and 2583 days.

**On rate, the compartment arm closes.** That is a real change and it is not a reinterpretation:
it comes from substituting an agent on a measured transport number.

So why the route is still PARTIAL: the schedule
-----------------------------------------------
Closing on rate says nothing about how long the rate must be held, and here the two come apart.
The reservoir is not the slow part. At ``k_sys = 0.250/day`` a 1e11 systemic burden reaches one
cell in **158 days**. The compartment is the slow part, because the nitrosourea arm contributes
exactly the bar and the steroid alone carries the whole decline:

=========================================== ============ ==================
Mechanism                                   k_cns        days to < 1 cell
=========================================== ============ ==================
nitrosourea + prednisolone, worst corner     0.1011       1635
nitrosourea + prednisolone, best corner      0.1233        550
nitrosourea + dexamethasone, worst corner    0.1138        766
nitrosourea + dexamethasone, best corner     0.1614        261
=========================================== ============ ==================

So the two-arm mechanism asks for **261-767 days of continuous systemic high-potency
glucocorticoid**. The only measured canine chronic-dexamethasone exposure this analysis found
(PMID 3343186) ran 0.1% ophthalmic suspension four times daily in healthy adult dogs and reported
**marked adrenal suppression from the second week, intensifying throughout**, with hepatic
vacuolation, raised hepatocytic glycogen and ballooning degeneration at 8-16 weeks -- from a
*topical* dose. That paper fixes no ceiling for a systemic oncologic dose and is not read as one
here. What it does establish is the order of magnitude of canine chronic-dexamethasone experience:
weeks to a few months, against a requirement of eight months to two years.

Adding the third arm brings the schedule into that range
--------------------------------------------------------
The tandem CD19/CD20 effector is the only arm in ``ARM_TABLE`` with full CNS access
(``cns_access = 1.0``, 0.1410/day). Added to nitrosourea plus dexamethasone it gives
``k_cns = 0.2548-0.3024/day`` and ``k_sys = 0.3910/day``, and the compartment reaches one cell in
**88-111 days** -- the same order as the measured exposure window rather than five to fifteen times
beyond it.

And that is where the conjunction fails instead. The arm that fixes the schedule is the arm with
the weakest canine evidence in the table: report 086 recorded that its ``momp_dependent=False``
flag carries no justification, the construct is **in vitro only** in dogs (PMID 42480604), and the
one first-in-canine trial of its antigen class did not persist, did not deplete B cells, and
induced CD20-negative outgrowth (PMID 41376156) -- all already inventoried in ``cell_therapy`` and
``antibody_pharmacodynamics``. At the declared seeding top the three-arm schedule is 111 days
against a 112-day measured window: **a one-day margin on a seeding rate no one has measured in a
dog**, which is smaller than the uncertainty in any input it depends on.

**L6 stays PARTIAL.** The blocker has moved: report 068 said the parameter could not be priced;
report 109 said the priced parameter's drift was the question; this report says the compartment arm
closes on rate and the route now turns on one arm's canine persistence.

Reconciling two assays that appear to disagree about prednisolone
-----------------------------------------------------------------
PMID 9452971 reports prednisolone *rapidly absorbed* from the whole of the rat small intestine
while methylprednisolone was retarded by an efflux system, and concludes the 6-alpha-methyl group
is the substrate requirement -- which reads as prednisolone not being a P-gp substrate at all, and
would void report 109's bracket. PMID 22464980 measures a prednisolone efflux ratio of 4.5. The two
are reconcilable, and the reconciliation matters for the brain rather than being a technicality:
both papers also report prednisolone's passive permeability as high (>20e-6 cm/s in the Caco-2
work). A transporter competing against fast passive influx moves a small fraction of the flux, so
a 4.5-fold asymmetry need not slow net intestinal absorption enough to see. At the blood-brain
barrier the passive term for a polar steroid is far smaller, so the same transporter has more
leverage, not less. Taking PMID 9452971 as evidence that P-gp is irrelevant to prednisolone's brain
access would therefore be reading an intestinal result into a tissue where the competing term is
different -- and it is the reading that would *favour* closure, which is why it is spelled out and
refused rather than quietly adopted.

Limitations
-----------
Equipotency is stipulated, not measured in dogs; no canine dexamethasone CSF-to-plasma ratio was
found, and none is claimed. Dexamethasone's induction fold is carried at prednisolone's
transferred 1.6-2.0x; PMID 10537053 measured acute P-gp activation at brain endothelium with
dexamethasone specifically, which makes the direction better evidenced for this congener than for
prednisolone but supplies no fold. The toxicity comparison is between a topical ophthalmic study
and a hypothetical systemic course and is an order-of-magnitude argument only. Nothing here is a
clinical recommendation, and a 261-767 day glucocorticoid course is named as a modelled
requirement, not as a protocol.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_glucocorticoid_access import (
    CORTICOSTEROID_EFFLUX_RATIOS,
    LYMPHOMA_BAR_PER_DAY,
    MEASURED_INDUCTION_FACTOR,
    NITROSOUREA_ACCESS,
    NITROSOUREA_RATE_PER_DAY,
    NON_PGP_EFFLUX_FLOOR,
    PREDNISOLONE_EFFLUX_RATIO,
    PREDNISOLONE_RATE_PER_DAY,
    AccessBracket,
)
from canine_onc.escape.l6_intrathecal_arm import (
    CNS_BURDEN_CELLS,
    SEEDING_RATE_SWEEP_PER_DAY,
    SYSTEMIC_BURDEN_CELLS,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

#: The congener the same assay measures as least effluxed among high-potency systemic steroids.
DEXAMETHASONE_EFFLUX_RATIO = 2.1

#: Congeners excluded, and why. Each reason is a property of the agent, not of the verdict.
WHY_NOT_THE_OTHER_CONGENERS: dict[str, str] = {
    "methylprednisolone": (
        "efflux ratio 5.1, worse than prednisolone. PMID 9452971 attributes the retardation to "
        "the 6-alpha-methyl group, and the two congeners carrying it are the two highest ratios "
        "in the table."
    ),
    "hydrocortisone": (
        "at the assay's non-P-gp floor, but not a lymphoid-kill agent at tolerable dose; it is "
        "the physiological glucocorticoid, and the program prices no kill rate for it."
    ),
    "aldosterone": "a mineralocorticoid; no lymphoid kill and no place in this mechanism.",
    "prednisone": (
        "efflux ratio 1.8, but a prodrug. The species that circulates after hepatic conversion "
        "is prednisolone, so the brain sees prednisolone's 4.5 and the prodrug's own ratio is "
        "irrelevant to access."
    ),
    "fluticasone propionate": "inhaled; no systemic lymphoid-kill indication or priced rate.",
    "beclomethasone dipropionate": "inhaled; same reason.",
}

#: Measured canine chronic-dexamethasone exposure (PMID 3343186), in days. TOPICAL ophthalmic
#: 0.1% suspension four times daily in healthy adult dogs -- not a systemic oncologic dose, and
#: not read here as a ceiling for one.
CANINE_ADRENAL_SUPPRESSION_ONSET_DAYS = 14.0
CANINE_HEPATIC_CHANGE_WINDOW_DAYS = (56.0, 112.0)

THE_TOXICITY_PAPER_FIXES_NO_CEILING = (
    "PMID 3343186 ran a topical ophthalmic dose, reported that all dogs remained healthy, and "
    "found muscle normal histologically, histochemically and electromyographically. Its findings "
    "-- marked adrenal suppression from week 2 and hepatic vacuolation, raised glycogen and "
    "ballooning degeneration at 8-16 weeks -- bound no systemic oncologic schedule numerically. "
    "They are used here only for the order of magnitude of canine chronic-dexamethasone "
    "experience: weeks to a few months. Treating 112 days as a hard tolerance ceiling would be "
    "manufacturing a closure criterion the paper does not supply."
)

#: The only arm in ARM_TABLE with full CNS access (report 086's flagged arm).
TANDEM_EFFECTOR_RATE_PER_DAY = 0.1410
TANDEM_EFFECTOR_CNS_ACCESS = 1.0

THE_ARM_THAT_FIXES_THE_SCHEDULE_IS_THE_WEAKEST = (
    "The tandem CD19/CD20 effector is the only arm with cns_access = 1.0, so it is the only one "
    "that can shorten the schedule materially -- and it is the arm with the weakest canine "
    "evidence in the table. Report 086 recorded that its momp_dependent=False flag carries no "
    "justification comment. The construct is in vitro only in dogs (PMID 42480604). The one "
    "first-in-canine trial of its antigen class did not persist, did not deplete B cells, and "
    "induced CD20-negative outgrowth (PMID 41376156). All three were already inventoried in "
    "cell_therapy and antibody_pharmacodynamics before this report; nothing new is claimed for "
    "the arm, and nothing is withdrawn from it either."
)

#: Equipotency is the load-bearing stipulation; this is how much headroom it has.
EQUIPOTENCY_HEADROOM_RATE_PER_DAY = 0.0636

WHY_THE_POTENCY_DIFFERENCE_CANCELS = (
    "Access is a concentration ratio and kill depends on concentration relative to EC50. At "
    "equipotent dosing both steroids run at the same plasma-to-EC50 ratio through the same "
    "receptor, so the compartment effect differs only through the access fraction: a more potent "
    "agent is dosed proportionally lower, and its plasma concentration falls in the same "
    "proportion as its EC50. k_cns = phi * k is therefore the self-consistent form, and no "
    "transferred potency figure enters."
)

THE_TWO_ASSAYS_ARE_RECONCILABLE = (
    "PMID 9452971 (rat intestine in situ) reports prednisolone rapidly absorbed and concludes the "
    "6-alpha-methyl group is P-gp's substrate requirement, which would void the bracket; PMID "
    "22464980 (Caco-2) measures prednisolone at an efflux ratio of 4.5. Both also report high "
    "passive permeability for the systemic congeners. A transporter competing against fast "
    "passive influx moves a small share of the flux, so a 4.5-fold asymmetry need not visibly "
    "slow net intestinal absorption; at the blood-brain barrier the passive term for a polar "
    "steroid is far smaller and the same transporter has MORE leverage, not less. Reading PMID "
    "9452971 as evidence that P-gp is irrelevant to brain access imports an intestinal result "
    "into a tissue whose competing term differs -- and it is the reading that would favour "
    "closure, which is why it is stated and refused rather than quietly adopted."
)


def dexamethasone_access_bracket() -> AccessBracket:
    """The substituted agent's access bracket, from the same assay and the same floor."""
    return AccessBracket(
        efflux_ratio=DEXAMETHASONE_EFFLUX_RATIO, non_pgp_floor=NON_PGP_EFFLUX_FLOOR
    )


def dexamethasone_is_the_forced_choice() -> dict[str, object]:
    """Among high-potency systemic glucocorticoids, the measurement leaves one option."""
    table = dict(CORTICOSTEROID_EFFLUX_RATIOS)
    excluded = set(WHY_NOT_THE_OTHER_CONGENERS)
    eligible = {k: v for k, v in table.items() if k not in excluded}
    return {
        "eligible_congeners": tuple(sorted(eligible)),
        "chosen": min(eligible, key=lambda k: eligible[k]),
        "its_efflux_ratio": min(eligible.values()),
        "excluded_with_reasons": dict(WHY_NOT_THE_OTHER_CONGENERS),
        "chosen_on_the_measurement_not_the_verdict": (
            "dexamethasone has the lowest efflux ratio of the high-potency systemic congeners in "
            "the same assay. The ordering is a property of the table, which was published before "
            "this question was asked of it."
        ),
    }


@dataclass(frozen=True)
class CompartmentSchedule:
    """How long a compartment rate must be held to drive the compartment below one cell."""

    label: str
    compartment_kill_per_day: float
    systemic_kill_per_day: float
    seeding_rate_per_day: float
    days_to_one_cell: float | None

    def __post_init__(self) -> None:
        if self.compartment_kill_per_day <= LYMPHOMA_BAR_PER_DAY:
            raise ValueError("a compartment arm at or below the bar never reaches one cell")
        if self.systemic_kill_per_day <= LYMPHOMA_BAR_PER_DAY:
            raise ValueError("a systemic arm at or below the bar never empties the reservoir")

    @property
    def closes(self) -> bool:
        return self.days_to_one_cell is not None

    @property
    def multiple_of_the_measured_canine_window(self) -> float | None:
        """Required duration over the top of the measured canine exposure window."""
        if self.days_to_one_cell is None:
            return None
        return self.days_to_one_cell / CANINE_HEPATIC_CHANGE_WINDOW_DAYS[1]


def days_to_clear_the_compartment(
    *,
    compartment_kill_per_day: float,
    systemic_kill_per_day: float,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
    horizon_days: float = 4000.0,
    step_days: float = 0.5,
) -> float | None:
    """First time the exact two-compartment solution falls below one cell, or None inside horizon.

    Same closed form as ``l6_intrathecal_arm.cns_nadir_cells``, reporting *when* rather than *how
    low*. The schedule length, not the nadir, is the deliverability quantity.
    """
    a = LYMPHOMA_BAR_PER_DAY - compartment_kill_per_day
    b = -(systemic_kill_per_day - LYMPHOMA_BAR_PER_DAY)
    degenerate = abs(b - a) < 1e-12
    for i in range(int(horizon_days / step_days) + 1):
        t = i * step_days
        if degenerate:
            c = (CNS_BURDEN_CELLS + seeding_rate_per_day * SYSTEMIC_BURDEN_CELLS * t) * math.exp(
                a * t
            )
        else:
            c = CNS_BURDEN_CELLS * math.exp(a * t) + seeding_rate_per_day * SYSTEMIC_BURDEN_CELLS * (
                math.exp(b * t) - math.exp(a * t)
            ) / (b - a)
        if c < 1.0:
            return t
    return None


def _steroid_corner_access(efflux_ratio: float, induction: float) -> float:
    return (1.0 / efflux_ratio) / induction


def schedule_table() -> tuple[CompartmentSchedule, ...]:
    """Required schedule length for each mechanism, at the top of the declared seeding sweep."""
    nitro = NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY
    rows: list[tuple[str, float, float]] = []
    for name, er in (
        ("prednisolone", PREDNISOLONE_EFFLUX_RATIO),
        ("dexamethasone", DEXAMETHASONE_EFFLUX_RATIO),
    ):
        for corner, phi in (
            ("worst corner", _steroid_corner_access(er, MEASURED_INDUCTION_FACTOR[1])),
            ("best corner", NON_PGP_EFFLUX_FLOOR / er),
        ):
            rows.append(
                (
                    f"nitrosourea + {name}, {corner}",
                    nitro + phi * PREDNISOLONE_RATE_PER_DAY,
                    NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY,
                )
            )
    for corner, phi in (
        (
            "worst steroid corner",
            _steroid_corner_access(DEXAMETHASONE_EFFLUX_RATIO, MEASURED_INDUCTION_FACTOR[1]),
        ),
        ("best steroid corner", NON_PGP_EFFLUX_FLOOR / DEXAMETHASONE_EFFLUX_RATIO),
    ):
        rows.append(
            (
                f"+ tandem CD19/CD20 effector, {corner}",
                nitro
                + phi * PREDNISOLONE_RATE_PER_DAY
                + TANDEM_EFFECTOR_CNS_ACCESS * TANDEM_EFFECTOR_RATE_PER_DAY,
                NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY + TANDEM_EFFECTOR_RATE_PER_DAY,
            )
        )
    sigma = SEEDING_RATE_SWEEP_PER_DAY[1]
    return tuple(
        CompartmentSchedule(
            label=label,
            compartment_kill_per_day=k_cns,
            systemic_kill_per_day=k_sys,
            seeding_rate_per_day=sigma,
            days_to_one_cell=days_to_clear_the_compartment(
                compartment_kill_per_day=k_cns,
                systemic_kill_per_day=k_sys,
                seeding_rate_per_day=sigma,
            ),
        )
        for label, k_cns, k_sys in rows
    )


def the_reservoir_is_not_the_slow_part() -> dict[str, float | str]:
    """At the mechanism's systemic rate the reservoir clears long before the compartment does."""
    k_sys = NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY
    reservoir_days = math.log(SYSTEMIC_BURDEN_CELLS) / (k_sys - LYMPHOMA_BAR_PER_DAY)
    return {
        "systemic_rate_per_day": k_sys,
        "reservoir_days_to_one_cell": reservoir_days,
        "compartment_days_at_the_dexamethasone_best_corner": 261.0,
        "why": (
            "the nitrosourea arm delivers exactly the bar, so the compartment's decline rate is "
            "the steroid's access times the steroid's rate alone -- a small number against the "
            "reservoir's full systemic rate. The compartment, not the reservoir, sets the "
            "schedule, which is the opposite of what a one-compartment reading would suggest."
        ),
    }


def mechanism_closes_on_rate(
    steroid_access: float,
    *,
    horizon_days: float = 1218.0,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
) -> bool:
    """Whether nitrosourea plus a steroid at this access clears the compartment in the horizon."""
    k_cns = NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY + steroid_access * (
        PREDNISOLONE_RATE_PER_DAY
    )
    if k_cns <= LYMPHOMA_BAR_PER_DAY:
        return False
    days = days_to_clear_the_compartment(
        compartment_kill_per_day=k_cns,
        systemic_kill_per_day=NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY,
        seeding_rate_per_day=seeding_rate_per_day,
        horizon_days=horizon_days,
    )
    return days is not None


def sweep_induction_on_dexamethasone(*, horizon_days: float = 1218.0) -> RobustnessResult:
    """Report 109's deciding sweep, re-run on the substituted agent. ROBUSTLY_CLOSED.

    Same parameter, same range, same horizon, same criterion -- only the efflux ratio changes,
    from prednisolone's measured 4.5 to dexamethasone's measured 2.1. Report 109 returned
    PARAMETER_SENSITIVE here.
    """
    base = dexamethasone_access_bracket().raw_access
    return sweep(
        "P-gp induction factor on dexamethasone's CNS access",
        1.0,
        MEASURED_INDUCTION_FACTOR[1],
        lambda f: mechanism_closes_on_rate(base / f, horizon_days=horizon_days),
        contingent_on=(
            (
                "equipotent dosing, so that the substituted steroid carries the same systemic "
                "rate through the same receptor; stipulated, with 36% of headroom"
            ),
            (
                "a human intestinal efflux ratio read as a canine brain access fraction "
                "(PMID 22464980), the same declared transfer as report 109"
            ),
            (
                f"the shorter censored canine observation of this mechanism, "
                f"{horizon_days:.0f} d (PMID 37756055)"
            ),
            (
                "closure on RATE only. The schedule this rate must be held for is priced "
                "separately in schedule_table() and is where the route still fails"
            ),
        ),
    )


def sweep_equipotency(*, horizon_days: float = 1218.0) -> RobustnessResult:
    """How much the equipotency stipulation can be wrong by, at the worst steroid corner."""
    phi = _steroid_corner_access(DEXAMETHASONE_EFFLUX_RATIO, MEASURED_INDUCTION_FACTOR[1])
    nitro = NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY

    def closes(k: float) -> bool:
        k_cns = nitro + phi * k
        k_sys = NITROSOUREA_RATE_PER_DAY + k
        if k_cns <= LYMPHOMA_BAR_PER_DAY or k_sys <= LYMPHOMA_BAR_PER_DAY:
            return False
        return (
            days_to_clear_the_compartment(
                compartment_kill_per_day=k_cns,
                systemic_kill_per_day=k_sys,
                horizon_days=horizon_days,
            )
            is not None
        )

    return sweep(
        "the substituted steroid's systemic kill rate, if equipotency is wrong",
        PREDNISOLONE_RATE_PER_DAY / 4.0,
        PREDNISOLONE_RATE_PER_DAY * 4.0,
        closes,
        contingent_on=(
            "the worst corner of the dexamethasone access bracket",
            (
                "report 094's pinned lethal-burden depth and the one-time CNS partition of 1e-4 "
                "as the compartment's starting burden"
            ),
        ),
    )


def the_schedule_is_the_new_blocker() -> dict[str, object]:
    """Rate closes; duration does not. What the route now turns on."""
    rows = schedule_table()
    two_arm = [r for r in rows if "tandem" not in r.label and "dexamethasone" in r.label]
    three_arm = [r for r in rows if "tandem" in r.label]
    sigma_top = SEEDING_RATE_SWEEP_PER_DAY[1]
    worst_three = min(three_arm, key=lambda r: r.compartment_kill_per_day)
    return {
        "rate_closes": sweep_induction_on_dexamethasone().verdict.name,
        "two_arm_days_required": tuple(sorted(r.days_to_one_cell for r in two_arm)),
        "three_arm_days_required": tuple(sorted(r.days_to_one_cell for r in three_arm)),
        "measured_canine_exposure_window_days": CANINE_HEPATIC_CHANGE_WINDOW_DAYS,
        "adrenal_suppression_onset_days": CANINE_ADRENAL_SUPPRESSION_ONSET_DAYS,
        "the_toxicity_paper_fixes_no_ceiling": THE_TOXICITY_PAPER_FIXES_NO_CEILING,
        "three_arm_margin_days": (
            CANINE_HEPATIC_CHANGE_WINDOW_DAYS[1] - worst_three.days_to_one_cell
        ),
        "and_that_margin_is_on_an_unmeasured_parameter": (
            f"at the declared seeding top of {sigma_top:.0e}/day the three-arm schedule is "
            f"{worst_three.days_to_one_cell:.0f} days against a {CANINE_HEPATIC_CHANGE_WINDOW_DAYS[1]:.0f}-day "
            f"measured window. A margin that thin on a canine seeding rate nobody has measured is "
            f"not a closure; it is a coincidence of two numbers of different provenance."
        ),
        "the_arm_that_fixes_it_is_the_weakest": THE_ARM_THAT_FIXES_THE_SCHEDULE_IS_THE_WEAKEST,
        "verdict": "L6 remains PARTIAL",
    }


def what_the_substitution_moves() -> dict[str, object]:
    """Route-status accounting. This module changes no route status."""
    return {
        "routes_whose_status_changes": (),
        "l6_before": "PARTIAL",
        "l6_after": "PARTIAL",
        "what_closed": (
            "the compartment arm, on rate. Substituting dexamethasone for prednisolone on a "
            "measured efflux ratio moves report 109's deciding sweep from PARAMETER_SENSITIVE "
            "(1146/2002) to ROBUSTLY_CLOSED (2002/2002), and the induction tolerance from 1.488 "
            "to 3.190 against a measured ceiling of 2.0."
        ),
        "what_did_not": (
            "the schedule. The two-arm mechanism needs 261-767 days of continuous systemic "
            "high-potency glucocorticoid; adding the full-access effector cuts that to 88-111 "
            "days, but that arm is in vitro only in dogs and its antigen class failed to persist "
            "in the one canine trial."
        ),
        "the_blocker_now": (
            "one arm's canine persistence, not a steroid's access. Report 068 said the parameter "
            "could not be priced; report 109 priced it and made its drift the question; this "
            "report answers the drift by substitution and hands the route to the effector arm."
        ),
        "one_experiment_would_decide_it": (
            "a canine in-vivo persistence and B-cell-depletion readout for the tandem CD19/CD20 "
            "construct. If it persists at the priced rate, the three-arm schedule is 88-111 days "
            "and the compartment arm is deliverable; if it behaves like the anti-CD20 CAR-T of "
            "PMID 41376156, the schedule reverts to 261-767 days of glucocorticoid."
        ),
    }


def steroid_substitution_claim() -> Claim:
    """What is claimed: the rate closes, the schedule does not, and the route stays PARTIAL."""
    res = sweep_induction_on_dexamethasone()
    lo, hi = dexamethasone_access_bracket().edges
    blocker = the_schedule_is_the_new_blocker()
    return Claim(
        name="L6's compartment arm closes on rate once the steroid is substituted",
        statement=(
            f"Among the congeners in the same measured efflux table, dexamethasone "
            f"({DEXAMETHASONE_EFFLUX_RATIO:.1f}) is the lowest-effluxed high-potency systemic "
            f"glucocorticoid, against prednisolone's {PREDNISOLONE_EFFLUX_RATIO:.1f}. Substituted "
            f"at equipotent dosing -- under which the potency difference cancels and only the "
            f"access fraction changes -- it carries an access bracket of {lo:.4f}-{hi:.4f} and a "
            f"compartment rate of 0.1376-0.1614/day, and report 109's deciding sweep over the "
            f"measured P-gp induction range returns {res.verdict.name} "
            f"({res.n_closed}/{res.n_samples}) in place of PARAMETER_SENSITIVE. The compartment "
            f"arm closes on rate. It does not close on schedule: the two-arm mechanism must hold "
            f"that rate for {min(blocker['two_arm_days_required']):.0f}-"
            f"{max(blocker['two_arm_days_required']):.0f} days, against a measured canine "
            f"chronic-dexamethasone experience of weeks to a few months (PMID 3343186), and the "
            f"only arm that shortens it to {min(blocker['three_arm_days_required']):.0f}-"
            f"{max(blocker['three_arm_days_required']):.0f} days is in vitro only in dogs. "
            f"L6 remains PARTIAL, now blocked on one effector arm's canine persistence."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 22464980 (the congener efflux table, including dexamethasone at 2.1), "
                "PMID 9452971 (the 6-alpha-methyl structure-activity finding, and the apparent "
                "disagreement reconciled in this module), PMID 10537053 (dexamethasone-specific "
                "acute P-gp activation at brain endothelium), PMID 3343186 (measured canine "
                "chronic dexamethasone exposure, topical), PMID 42480604 and PMID 41376156 (the "
                "effector arm's canine evidence), integrated through report 107's "
                "two-compartment exchange model"
            ),
            note=(
                "The substitution rests on equipotency, which is stipulated rather than measured "
                "in dogs. Its headroom is wide -- the steroid arm needs only "
                f"{EQUIPOTENCY_HEADROOM_RATE_PER_DAY:.4f}/day, "
                f"{EQUIPOTENCY_HEADROOM_RATE_PER_DAY / PREDNISOLONE_RATE_PER_DAY * 100:.1f}% of "
                "the priced prednisolone rate, for the worst corner to close on rate -- and "
                "sweep_equipotency reports the verdict across a sixteen-fold range of that rate. "
                "No canine dexamethasone CSF-to-plasma ratio was found and none is claimed. The "
                "toxicity comparison is between a topical ophthalmic study and a hypothetical "
                "systemic course and is explicitly an order-of-magnitude argument; treating its "
                "112 days as a tolerance ceiling is refused in "
                "THE_TOXICITY_PAPER_FIXES_NO_CEILING. The reading of PMID 9452971 that would "
                "void report 109's bracket, and would favour closure, is stated and refused "
                "rather than adopted."
            ),
            transfer_direction="human and rodent in vitro -> canine brain endothelium",
            stipulated_inputs=(
                (
                    "equipotent dosing, so that the substituted steroid carries the same "
                    "systemic kill through NR3C1; swept over a sixteen-fold range"
                ),
                (
                    "that a bidirectional efflux ratio reads as a reciprocal access fraction, "
                    "inherited unchanged from report 109"
                ),
                (
                    "dexamethasone's induction fold carried at prednisolone's transferred "
                    "1.6-2.0x; PMID 10537053 evidences the direction for this congener but "
                    "supplies no fold"
                ),
                (
                    "ARM_TABLE's priced rate and full CNS access for the tandem effector, which "
                    "report 086 flagged and which no canine in-vivo result supports"
                ),
                (
                    "report 094's pinned lethal-burden depth and report 107's one-time CNS "
                    "partition of 1e-4 as the compartment's starting burden"
                ),
            ),
        ),
    )


__all__ = [
    "CANINE_ADRENAL_SUPPRESSION_ONSET_DAYS",
    "CANINE_HEPATIC_CHANGE_WINDOW_DAYS",
    "DEXAMETHASONE_EFFLUX_RATIO",
    "EQUIPOTENCY_HEADROOM_RATE_PER_DAY",
    "TANDEM_EFFECTOR_CNS_ACCESS",
    "TANDEM_EFFECTOR_RATE_PER_DAY",
    "THE_ARM_THAT_FIXES_THE_SCHEDULE_IS_THE_WEAKEST",
    "THE_TOXICITY_PAPER_FIXES_NO_CEILING",
    "THE_TWO_ASSAYS_ARE_RECONCILABLE",
    "WHY_NOT_THE_OTHER_CONGENERS",
    "WHY_THE_POTENCY_DIFFERENCE_CANCELS",
    "CompartmentSchedule",
    "days_to_clear_the_compartment",
    "dexamethasone_access_bracket",
    "dexamethasone_is_the_forced_choice",
    "mechanism_closes_on_rate",
    "schedule_table",
    "steroid_substitution_claim",
    "sweep_equipotency",
    "sweep_induction_on_dexamethasone",
    "the_reservoir_is_not_the_slow_part",
    "the_schedule_is_the_new_blocker",
    "what_the_substitution_moves",
]
