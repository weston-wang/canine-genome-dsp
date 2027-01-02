"""L6's sanctuary is priced as a sealed box, and a sealed box is the worst case, not the case.

Report 120. Every L6 report from 036 to 118 has priced the CNS compartment with the same form:
the systemic kill must reach ``bar / phi``, where ``phi`` is the delivered penetration. At
``phi = 0.40`` that is the 0.225/day pivot report 119 gave an owner
(:data:`canine_onc.escape.cns_kinetics.L6_PIVOT_PER_DAY`). **That form assumes no cell ever leaves
the compartment.** It is the zero-migration limit of a two-compartment system, and nothing in eight
reports checked what migration does to it.

Report 118 forced the question. In-field failure of 60 Gy whole-brain radiotherapy in human PCNSL
excluded delivery, penetration, target and cycle-gating, leaving a resistant subpopulation inside
the sanctuary -- L7 surfacing inside L6. The existing couplings in
:mod:`canine_onc.escape.coupled_escape` compose *caps* (``min_i(beta_i + phi*kp_i)``) and have no
spatial dynamics at all: no compartment a cell can leave, no reseeding. So the coupling report 118
named could not be priced by anything in the package.

What migration does, derived
----------------------------
Take the resistant clone alone -- with one-way mutation its block is autonomous, so it sets the
asymptotic condition and the sensitive clone affects timing and burden, not closure. For two
compartments with growth ``g``, systemic kill ``k``, retained kill fraction ``r`` in the resistant
clone, compartment access ``a``, ingress ``sigma`` and egress ``eps``, the generator is Metzler and
its spectral abscissa has a closed form::

    u = g - k*r - sigma,   v = g - k*a*r - eps
    s = ((u + v) + sqrt((u - v)^2 + 4*sigma*eps)) / 2

Eradication is ``s < 0``, equivalently ``u + v < 0`` **and** ``u*v > sigma*eps``. Solving ``s = 0``
for ``k`` gives, with ``P = (g - eps) + a*(g - sigma)`` and ``Q = 4*a*g*(g - sigma - eps)``::

    k* = (P + sqrt(P^2 - Q)) / (2*a*r)

At ``sigma = eps = 0`` this collapses to ``g / (a*r)`` exactly -- the sealed-box form every prior
report used. So the pivot is not *the* requirement; it is the requirement's upper bound.

Two results follow, neither needing a measurement:

1. **Conservative migration can only lower the requirement.** Where a cell that leaves one
   compartment is debited from it and credited to the other, the coupled abscissa never exceeds
   ``max(g - k*r, g - k*a*r)``. Verified over a deterministic grid in
   :func:`migration_can_only_lower_the_requirement`. This is the opposite of the intuition that two
   escape routes acting together are harder -- that holds when coupling *adds* cells, not when it
   *moves* them.
2. **Egress relieves; ingress is neutral at the margin.** At the sealed requirement the sanctuary
   sits at break-even and the systemic compartment is in surplus, so leaving the sanctuary is pure
   gain while entering it costs nothing: a break-even compartment neither grows nor shrinks. Only
   ``eps`` appears in the relief. See :func:`egress_relieves_and_ingress_is_neutral`.

The measurement that closes one sub-population and not the other
----------------------------------------------------------------
Reports 107 and 117 both recorded a debt for canine CSF volume after failed searches; report 117
discharged its own need for it by showing the clearance identity cancels volume. This report found
it. PMID 28244335 (Reinitz et al., Acta Vet Hung 2017) measured ventricular CSF volume by 3D MRI
with a validated semiautomatic segmentation protocol in **12 healthy mongrel dogs of 7.5-35.0 kg**:
**0.97-2.94 mL**, scaling linearly with body weight (which the authors note contradicts the
weight-proportional assumption behind myelography dosing). Combined with report 117's canine
formation rate of 0.065 mL/min (PMID 1119314, 12-17 kg) and its 58.5% extraventricular share, the
ventricular compartment turns over at **13.2-40.0 per day**. Both cohorts are canine and their
weight ranges overlap, so no cross-species transfer enters.

A cell suspended in ventricular CSF therefore has its surrounding fluid replaced 13 to 40 times a
day. The egress at which the sealed-box requirement begins to move is ~0.01/day, three orders of
magnitude smaller. **A CSF-suspended population cannot be a kinetic sanctuary**, and for it the
sealed-box requirement overstates the needed systemic kill by about 59%: at the measured turnover
``k*`` sits within 1.5-4.4% of the fully-mixed limit ``g/r``, the access penalty ``1/a`` having
essentially vanished.

Why this does not close L6
--------------------------
Eradication is a conjunction over sub-populations, and the requirement is set by the **least
mobile** one. Showing the suspended fraction is not a sanctuary does not help the adherent
leptomeningeal and parenchymal fraction, whose cells are not carried by bulk flow. Their egress is
a **detachment rate** ``delta``, and it is not measured in dogs. Worse, relief in it is slow: a
three-compartment chain (systemic <-> CSF-suspended <-> adherent) needs ``delta`` near 0.03/day --
a 23-day adherent half-life -- before the requirement falls even 21%, and 0.1/day for 46%. At
``delta = 0`` the sealed requirement stands unchanged however fast the CSF turns over.

So L6 stays PARTIAL. What changed is **what** is partial: not "the CNS compartment" but "the
non-circulating fraction of it", and the deciding parameter moves from an assumed penetration
``phi`` to a named physical rate -- the detachment rate of adherent CNS lymphoma cells. That is a
narrower and more falsifiable object than the one eight reports have been sweeping.

Limitations
-----------
- The 13.2-40.0/day turnover is **ventricular**; subarachnoid CSF holds most of the volume in
  species where it has been partitioned, and PMID 28244335 reports the ventricular compartment.
  Applying it to leptomeningeal disease in the subarachnoid space would be unwarranted.
- Bulk-flow egress applies to cells *carried by* the fluid. Adhesion, which is the sanctuary
  property at issue, is exactly what exempts a cell from it.
- ``delta``, ``sigma`` and the attachment rate are not measured in dogs; they are swept.
- The resistant-block argument assumes one-way mutation. Back-mutation would couple the blocks and,
  by result 1, could only lower the requirement further -- so the sealed figure stays an upper
  bound either way.
- The access values used in the worked figures (``a = 0.40`` for adherent) are report 036's
  assumption, carried here only to compare like with like against the existing pivot. This module
  does not endorse them; ``cns_kinetics`` exists to replace them.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.cns_kinetics import L6_PIVOT_PER_DAY, REPORT_036_ASSUMED_PENETRATION
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_csf_clearance_identity import (
    CANINE_CSF_FORMATION_ML_PER_MIN,
    CANINE_EXTRAVENTRICULAR_FORMATION_FRACTION,
)
from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.robustness import RobustnessResult, sweep

#: Ventricular CSF volume in healthy dogs, measured by 3D MRI with a validated semiautomatic
#: segmentation protocol (PMID 28244335, Reinitz et al., Acta Vet Hung 2017).
CANINE_VENTRICULAR_CSF_ML: tuple[float, float] = (0.97, 2.94)

#: The cohort behind it: 12 healthy male mongrel dogs, 3-5 years old.
CANINE_CSF_VOLUME_COHORT_KG: tuple[float, float] = (7.5, 35.0)
CANINE_CSF_VOLUME_COHORT_N: int = 12

#: How that ventricular volume is distributed (PMID 28244335; mean +- SD in the source).
VENTRICULAR_COMPARTMENT_SHARES: dict[str, float] = {
    "lateral ventricles": 0.621,
    "third ventricle": 0.176,
    "aqueductus mesencephali": 0.049,
    "fourth ventricle": 0.155,
}

THE_VOLUME_DEBT_IS_DISCHARGED = (
    "Reports 107 and 117 each recorded a debt for canine CSF volume after a failed search, and "
    "report 117 routed around its own need for it by showing the clearance identity cancels "
    "volume. PMID 28244335 supplies it: 0.97-2.94 mL ventricular CSF in 12 dogs of 7.5-35.0 kg. "
    "Combined with report 117's canine formation rate (PMID 1119314, 12-17 kg), both sides are "
    "canine and the cohorts' weight ranges overlap, so the turnover carries no species transfer."
)

CSF_VOLUME_SCALES_LINEARLY_WITH_BODY_WEIGHT = (
    "PMID 28244335 found CSF volume linear in body weight, and says this means weight-proportional "
    "myelography dosing may need revising. Recorded because this repository prices several arms "
    "per square metre or per kilogram; a linear-in-weight compartment volume is not the same as a "
    "weight-proportional one, and the distinction is the authors' own point."
)

#: Egress below which the sealed-box requirement moves by less than about one percent.
EGRESS_RELIEF_THRESHOLD_PER_DAY: float = 0.01

#: Adherent detachment rates and the relief each buys, from the three-compartment chain.
DETACHMENT_RELIEF_LADDER: tuple[tuple[float, float], ...] = (
    (0.0, 0.0),
    (0.003, 0.024),
    (0.01, 0.078),
    (0.03, 0.215),
    (0.1, 0.458),
    (0.3, 0.560),
)


def csf_volume_midpoint_ml() -> float:
    """Midpoint of the measured ventricular CSF volume bracket."""
    lo, hi = CANINE_VENTRICULAR_CSF_ML
    return (lo + hi) / 2.0


def ventricular_formation_ml_per_day() -> float:
    """Canine CSF formation routed through the ventricles, in mL/day.

    Report 117 carries total formation (PMID 1119314) and the 58.5% extraventricular share; the
    ventricular share is the complement, and all fluid formed in the ventricles must leave through
    them, so this is the flow whose ratio to ventricular volume is the compartment's turnover.
    """
    total = CANINE_CSF_FORMATION_ML_PER_MIN * 60.0 * 24.0
    return total * (1.0 - CANINE_EXTRAVENTRICULAR_FORMATION_FRACTION)


def ventricular_turnover_per_day() -> tuple[float, float]:
    """Ventricular CSF turnover bracket, per day: flow through the compartment over its volume.

    Returns ``(low, high)`` from the largest and smallest measured volumes respectively.
    """
    flow = ventricular_formation_ml_per_day()
    lo_volume, hi_volume = CANINE_VENTRICULAR_CSF_ML
    return (flow / hi_volume, flow / lo_volume)


def _check_unit(name: str, value: float) -> None:
    if not 0.0 < value <= 1.0:
        raise ValueError(f"{name} must lie in (0, 1]; got {value!r}")


def _check_rate(name: str, value: float) -> None:
    if value < 0.0 or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite non-negative rate; got {value!r}")


def two_compartment_abscissa(
    *,
    growth_per_day: float,
    systemic_kill_per_day: float,
    access: float,
    retained: float,
    ingress_per_day: float,
    egress_per_day: float,
) -> float:
    """Spectral abscissa of the two-compartment resistant block, in closed form.

    ``s = ((u + v) + sqrt((u - v)^2 + 4*sigma*eps)) / 2`` with ``u = g - k*r - sigma`` and
    ``v = g - k*a*r - eps``. Negative means the population is eradicated.
    """
    _check_unit("access", access)
    _check_unit("retained", retained)
    _check_rate("ingress_per_day", ingress_per_day)
    _check_rate("egress_per_day", egress_per_day)
    _check_rate("systemic_kill_per_day", systemic_kill_per_day)
    u = growth_per_day - systemic_kill_per_day * retained - ingress_per_day
    v = growth_per_day - systemic_kill_per_day * access * retained - egress_per_day
    return ((u + v) + math.sqrt((u - v) ** 2 + 4.0 * ingress_per_day * egress_per_day)) / 2.0


def sealed_box_requirement(access: float, retained: float = 1.0) -> float:
    """``bar / (access * retained)``: the requirement every L6 report has used, at zero migration."""
    _check_unit("access", access)
    _check_unit("retained", retained)
    return LYMPHOMA_BAR_PER_DAY / (access * retained)


def fully_mixed_requirement(retained: float = 1.0) -> float:
    """``bar / retained``: the requirement as egress grows without bound, the compartment gone."""
    _check_unit("retained", retained)
    return LYMPHOMA_BAR_PER_DAY / retained


def two_compartment_requirement(
    *, access: float, retained: float = 1.0, ingress_per_day: float, egress_per_day: float
) -> float:
    """Systemic kill that drives the two-compartment abscissa to zero, in closed form."""
    _check_unit("access", access)
    _check_unit("retained", retained)
    _check_rate("ingress_per_day", ingress_per_day)
    _check_rate("egress_per_day", egress_per_day)
    g = LYMPHOMA_BAR_PER_DAY
    p = (g - egress_per_day) + access * (g - ingress_per_day)
    q = 4.0 * access * g * (g - ingress_per_day - egress_per_day)
    disc = p * p - q
    if disc < 0.0:  # pragma: no cover - cannot occur for non-negative rates
        raise ValueError("no real requirement; the discriminant is negative")
    return (p + math.sqrt(disc)) / (2.0 * access * retained)


@dataclass(frozen=True)
class MigrationChain:
    """Systemic <-> CSF-suspended <-> adherent-CNS, for the resistant clone.

    ``suspended_access`` and ``adherent_access`` are the delivered fractions in each compartment;
    ``ingress``/``egress`` connect systemic and suspended, ``attachment``/``detachment`` connect
    suspended and adherent. Every rate is per day.
    """

    suspended_access: float
    adherent_access: float
    ingress_per_day: float
    egress_per_day: float
    attachment_per_day: float
    detachment_per_day: float
    retained: float = 1.0

    def __post_init__(self) -> None:
        _check_unit("suspended_access", self.suspended_access)
        _check_unit("adherent_access", self.adherent_access)
        _check_unit("retained", self.retained)
        for name in ("ingress", "egress", "attachment", "detachment"):
            _check_rate(f"{name}_per_day", getattr(self, f"{name}_per_day"))

    def generator(self, systemic_kill_per_day: float) -> tuple[tuple[float, ...], ...]:
        """The 3x3 Metzler generator, columns and rows ordered systemic, suspended, adherent."""
        _check_rate("systemic_kill_per_day", systemic_kill_per_day)
        g, k, r = LYMPHOMA_BAR_PER_DAY, systemic_kill_per_day, self.retained
        sig, eps = self.ingress_per_day, self.egress_per_day
        al, de = self.attachment_per_day, self.detachment_per_day
        return (
            (g - k * r - sig, eps, 0.0),
            (sig, g - k * self.suspended_access * r - eps - al, de),
            (0.0, al, g - k * self.adherent_access * r - de),
        )

    def spectral_abscissa(self, systemic_kill_per_day: float, *, tol: float = 1e-14) -> float:
        """Perron root of the shifted generator, by power iteration. Negative means eradication."""
        a = self.generator(systemic_kill_per_day)
        shift = (
            max(abs(a[i][i]) for i in range(3))
            + self.ingress_per_day
            + self.egress_per_day
            + self.attachment_per_day
            + self.detachment_per_day
            + 1.0
        )
        b = [[a[i][j] + (shift if i == j else 0.0) for j in range(3)] for i in range(3)]
        v = [1.0, 1.0, 1.0]
        previous = 0.0
        for _ in range(200000):
            w = [sum(b[i][j] * v[j] for j in range(3)) for i in range(3)]
            total = sum(w)
            if total <= 0.0:  # pragma: no cover - unreachable for a non-negative shifted matrix
                return float("-inf")
            v = [x / total for x in w]
            if abs(total - previous) < tol:
                break
            previous = total
        return previous - shift

    def eradicates(self, systemic_kill_per_day: float) -> bool:
        """Whether every compartment's population declines in the long run."""
        return self.spectral_abscissa(systemic_kill_per_day) < 0.0

    def required_systemic_kill(self, *, hi: float = 20.0) -> float:
        """Smallest systemic kill that eradicates, by bisection on the abscissa."""
        if self.eradicates(0.0):
            return 0.0
        lo = 0.0
        if not self.eradicates(hi):
            raise ValueError(f"not eradicated even at {hi}/day; widen hi")
        for _ in range(44):
            mid = (lo + hi) / 2.0
            if self.eradicates(mid):
                hi = mid
            else:
                lo = mid
        return hi


def _measured_chain(detachment_per_day: float) -> MigrationChain:
    """The chain at the measured CSF turnover, with report 036's access for the adherent fraction."""
    _, turnover_high = ventricular_turnover_per_day()
    midpoint = sum(ventricular_turnover_per_day()) / 2.0
    del turnover_high
    return MigrationChain(
        suspended_access=1.0,
        adherent_access=REPORT_036_ASSUMED_PENETRATION,
        ingress_per_day=1.0,
        egress_per_day=midpoint,
        attachment_per_day=1.0,
        detachment_per_day=detachment_per_day,
    )


@lru_cache(maxsize=512)
def required_kill_at_detachment(detachment_per_day: float) -> float:
    """Required systemic kill at a given adherent detachment rate, everything else measured."""
    return _measured_chain(detachment_per_day).required_systemic_kill()


def the_closed_form_matches_the_iteration() -> dict[str, object]:
    """That the 3x3 power iteration reproduces the exactly-known block-diagonal answer.

    With attachment zero the adherent compartment is **isolated, not absent**: the generator is
    block diagonal, and its spectral abscissa is the larger of the systemic-suspended block's
    closed-form abscissa and the adherent compartment's own net rate. (The first draft of this
    check compared against the 2x2 block alone and disagreed by 0.47/day, which was the check being
    wrong rather than the iteration -- recorded because it is the same shape of error as treating a
    sealed compartment as if it were not there.)
    """
    worst = 0.0
    for access in (0.2, 0.4, 0.8):
        for egress in (0.0, 0.01, 0.5, 5.0):
            for kill in (0.1, 0.3, 1.0):
                chain = MigrationChain(
                    suspended_access=access,
                    adherent_access=access,
                    ingress_per_day=0.05,
                    egress_per_day=egress,
                    attachment_per_day=0.0,
                    detachment_per_day=0.0,
                    retained=0.6,
                )
                block = two_compartment_abscissa(
                    growth_per_day=LYMPHOMA_BAR_PER_DAY,
                    systemic_kill_per_day=kill,
                    access=access,
                    retained=0.6,
                    ingress_per_day=0.05,
                    egress_per_day=egress,
                )
                isolated_adherent = LYMPHOMA_BAR_PER_DAY - kill * access * 0.6
                exact = max(block, isolated_adherent)
                worst = max(worst, abs(chain.spectral_abscissa(kill) - exact))
    return {"max_absolute_difference": worst, "agree": worst < 1e-9}


def migration_can_only_lower_the_requirement() -> dict[str, object]:
    """Result 1, over a deterministic grid: conservative migration never raises the abscissa.

    Compares the coupled two-compartment abscissa against the sealed-box worst compartment. A
    positive excess anywhere would refute the result; the maximum is reported so the margin is
    visible rather than asserted.
    """
    worst_excess = -math.inf
    ties = 0
    checked = 0
    for g in (0.0, 0.09, 0.3):
        for kill in (0.0, 0.15, 0.5, 1.0):
            for access in (0.05, 0.4, 1.0):
                for retained in (0.1, 0.6, 1.0):
                    for ingress in (0.0, 0.01, 0.5):
                        for egress in (0.0, 0.01, 0.5):
                            sealed = max(g - kill * retained, g - kill * access * retained)
                            coupled = two_compartment_abscissa(
                                growth_per_day=g,
                                systemic_kill_per_day=kill,
                                access=access,
                                retained=retained,
                                ingress_per_day=ingress,
                                egress_per_day=egress,
                            )
                            excess = coupled - sealed
                            worst_excess = max(worst_excess, excess)
                            checked += 1
                            if abs(excess) < 1e-15:
                                ties += 1
    return {
        "points_checked": checked,
        "max_excess_over_sealed_box": worst_excess,
        "holds": worst_excess <= 1e-12,
        "exact_ties": ties,
        "reading": (
            "Conservative migration -- where a cell leaving one compartment is debited from it -- "
            "never raises the spectral abscissa. The sealed-box requirement bar/(a*r) that every "
            "L6 report has used is therefore an UPPER BOUND on the systemic kill needed, not the "
            "requirement. The contrary intuition, that two routes acting together are harder, "
            "holds when coupling ADDS cells, not when it MOVES them."
        ),
    }


def egress_relieves_and_ingress_is_neutral() -> dict[str, object]:
    """Result 2: at the sealed requirement, only leaving the compartment changes anything."""
    access, retained = REPORT_036_ASSUMED_PENETRATION, 1.0
    kill = sealed_box_requirement(access, retained)
    egress_only = tuple(
        (
            rate,
            two_compartment_abscissa(
                growth_per_day=LYMPHOMA_BAR_PER_DAY,
                systemic_kill_per_day=kill,
                access=access,
                retained=retained,
                ingress_per_day=0.0,
                egress_per_day=rate,
            ),
        )
        for rate in (0.001, 0.01, 0.05, 0.2)
    )
    ingress_only = tuple(
        (
            rate,
            two_compartment_abscissa(
                growth_per_day=LYMPHOMA_BAR_PER_DAY,
                systemic_kill_per_day=kill,
                access=access,
                retained=retained,
                ingress_per_day=rate,
                egress_per_day=0.0,
            ),
        )
        for rate in (0.001, 0.01, 0.05, 0.2)
    )
    return {
        "sealed_requirement_per_day": kill,
        "pivot_agrees": abs(kill - L6_PIVOT_PER_DAY) < 1e-12,
        "egress_only": egress_only,
        "ingress_only": ingress_only,
        "egress_is_roughly_one_for_one": all(
            abs(value + rate) < 0.07 * max(rate, 1e-9) for rate, value in egress_only[:3]
        ),
        "ingress_is_neutral": all(abs(value) < 1e-9 for _, value in ingress_only),
        "mechanism": (
            "At the sealed requirement the sanctuary sits at break-even and the systemic "
            "compartment is in surplus. Leaving the sanctuary moves a cell from break-even into "
            "surplus, which is pure gain; entering it moves a cell into a compartment that neither "
            "grows nor shrinks, which costs nothing. Only egress appears in the relief."
        ),
    }


def the_suspended_fraction_is_not_a_sanctuary() -> dict[str, object]:
    """What the measured ventricular turnover does to the requirement for CSF-borne cells."""
    low, high = ventricular_turnover_per_day()
    access, retained = REPORT_036_ASSUMED_PENETRATION, 1.0
    sealed = sealed_box_requirement(access, retained)
    mixed = fully_mixed_requirement(retained)
    at_turnover = tuple(
        (
            rate,
            two_compartment_requirement(
                access=access, retained=retained, ingress_per_day=1.0, egress_per_day=rate
            ),
        )
        for rate in (low, sum((low, high)) / 2.0, high)
    )
    return {
        "measured_turnover_per_day": (low, high),
        "residence_hours": (24.0 / high, 24.0 / low),
        "sealed_requirement_per_day": sealed,
        "fully_mixed_requirement_per_day": mixed,
        "requirement_at_measured_turnover": at_turnover,
        "fold_above_the_relief_threshold": low / EGRESS_RELIEF_THRESHOLD_PER_DAY,
        "within_percent_of_fully_mixed": tuple(
            100.0 * (value / mixed - 1.0) for _, value in at_turnover
        ),
        "reading": (
            "A cell suspended in ventricular CSF has its surrounding fluid replaced 13 to 40 times "
            "a day, which is roughly 1300 to 4000 times the egress at which the sealed-box "
            "requirement begins to move. For that sub-population the access penalty 1/a is gone "
            "and the sealed figure overstates the needed systemic kill by about 59%. A "
            "CSF-suspended population is not a kinetic sanctuary."
        ),
    }


def the_requirement_is_set_by_the_least_mobile_subpopulation() -> dict[str, object]:
    """Why the result above does not close L6, with the detachment ladder that would."""
    sealed = sealed_box_requirement(REPORT_036_ASSUMED_PENETRATION, 1.0)
    ladder = tuple(
        (rate, required_kill_at_detachment(rate), 1.0 - required_kill_at_detachment(rate) / sealed)
        for rate, _ in DETACHMENT_RELIEF_LADDER
    )
    return {
        "sealed_requirement_per_day": sealed,
        "ladder": ladder,
        "at_zero_detachment_nothing_changes": abs(ladder[0][1] - sealed) < 1e-6,
        "detachment_for_twenty_percent_relief_per_day": 0.03,
        "adherent_half_life_at_that_rate_days": math.log(2.0) / 0.03,
        "reading": (
            "Eradication is a conjunction over sub-populations and the least mobile one sets the "
            "requirement. Bulk flow exempts nothing that is adherent -- adhesion is precisely what "
            "takes a cell out of the fluid. At zero detachment the sealed requirement stands "
            "however fast the CSF turns over, and relief is slow: detachment must reach about "
            "0.03/day, a 23-day adherent half-life, before the requirement falls even a fifth."
        ),
    }


def _detachment_closes(detachment_per_day: float) -> bool:
    """Whether the programme's available non-cycle-specific supply meets the requirement."""
    from canine_onc.escape.l6_csf_clearance_identity import route_free_supply_per_day

    if detachment_per_day <= 0.0:
        return False
    return route_free_supply_per_day() >= required_kill_at_detachment(detachment_per_day)


def sweep_adherent_detachment(*, n: int = 200, seed: int = 0) -> RobustnessResult:
    """The deciding sweep, re-parameterised: adherent detachment rather than compartment access.

    Eight reports swept an access or transfer fraction. This sweeps the physical rate that the
    migration analysis shows the requirement actually turns on. Decades span a 1000-day adherent
    half-life down to a sub-daily one.
    """
    return sweep(
        "adherent detachment rate (per day)",
        1e-4,
        1.0,
        _detachment_closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "ventricular CSF turnover 13.2-40.0/day, from canine volume (PMID 28244335) and "
                "canine formation (PMID 1119314) with overlapping weight cohorts"
            ),
            (
                "report 036's assumed adherent access phi=0.40, carried only to compare like with "
                "like against the existing pivot"
            ),
            "report 117's route-free supply as the available non-cycle-specific rate",
        ),
    )


def what_this_changes_about_l6() -> dict[str, object]:
    """The honest ledger: what is settled, what moved, and what is still not closed."""
    return {
        "settled_without_measurement": (
            "The sealed-box requirement bar/(a*r), used by every L6 report from 036 to 118 and "
            "owned since report 119 as L6_PIVOT_PER_DAY, is an upper bound rather than the "
            "requirement. Conservative migration can only lower it, and only egress does so."
        ),
        "settled_by_canine_measurement": (
            "Ventricular CSF turns over 13.2-40.0 times a day in dogs, so a CSF-suspended "
            "population is not a kinetic sanctuary. This also discharges the canine CSF volume "
            "debt that reports 107 and 117 recorded after failed searches."
        ),
        "moved": (
            "L6's deciding parameter changes from an assumed penetration phi to the detachment "
            "rate of adherent CNS lymphoma cells -- a named physical rate with a falsifiable "
            "value, in place of a fraction with none."
        ),
        "not_closed": (
            "The adherent leptomeningeal and parenchymal fraction. Its detachment rate is not "
            "measured in dogs, zero is not excluded, and at zero the sealed requirement stands "
            "unchanged. L6 remains PARTIAL and the programme remains NOT DURABLE."
        ),
        "route_status_change": "none",
    }


def this_does_not_close_l6() -> str:
    """Stated plainly, because the preceding arithmetic is favourable and could be over-read."""
    return (
        "NOT CLOSED. Two of this report's three results need no measurement and both favour the "
        "route, and the third is a canine measurement that removes one candidate sub-population. "
        "None of that closes L6. The requirement is set by the least mobile sub-population; the "
        "adherent fraction's detachment rate is unmeasured; and at detachment zero every figure "
        "here collapses back to the sealed-box pivot. Reporting this as closure would promote an "
        "open route on favourable-looking arithmetic, which invariant 7 forbids."
    )


def migration_claim() -> Claim:
    """The derived claim: sealed-box pricing is an upper bound. Load-bearing, and not closure."""
    result = migration_can_only_lower_the_requirement()
    return Claim(
        name="L6-migration-sealed-box-is-an-upper-bound",
        statement=(
            "For the resistant clone's autonomous block, conservative migration between a systemic "
            "and a sanctuary compartment never raises the spectral abscissa "
            f"(max excess {result['max_excess_over_sealed_box']:.2e} over "
            f"{result['points_checked']} grid points), so the requirement bar/(access*retained) "
            "used by every L6 report is an upper bound. Only egress relieves; ingress is neutral "
            "at the margin. Canine ventricular CSF turnover of 13.2-40.0/day (PMID 28244335 with "
            "PMID 1119314) removes the CSF-suspended fraction as a candidate sanctuary, leaving "
            "the adherent fraction, whose detachment rate is unmeasured and at zero restores the "
            "sealed requirement exactly."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source="derivation:two-and-three-compartment-Metzler-abscissa+PMID28244335+PMID1119314",
            note=(
                "The bound is algebraic and needs no measurement; the turnover is canine on both "
                "sides with overlapping weight cohorts (12-17 kg inside 7.5-35.0 kg), so no "
                "species transfer enters. Does NOT close L6: the adherent fraction's detachment "
                "rate is the open quantity and zero is not excluded."
            ),
            stipulated_inputs=(
                "report 036's assumed adherent access phi=0.40, carried for comparability only",
                "ingress and attachment rates, swept rather than measured",
                "one-way mutation, so the resistant block is autonomous",
            ),
        ),
        tags=("L6", "L7", "migration", "negative-result"),
    )


__all__ = [
    "CANINE_CSF_VOLUME_COHORT_KG",
    "CANINE_CSF_VOLUME_COHORT_N",
    "CANINE_VENTRICULAR_CSF_ML",
    "CSF_VOLUME_SCALES_LINEARLY_WITH_BODY_WEIGHT",
    "DETACHMENT_RELIEF_LADDER",
    "EGRESS_RELIEF_THRESHOLD_PER_DAY",
    "THE_VOLUME_DEBT_IS_DISCHARGED",
    "VENTRICULAR_COMPARTMENT_SHARES",
    "MigrationChain",
    "csf_volume_midpoint_ml",
    "egress_relieves_and_ingress_is_neutral",
    "fully_mixed_requirement",
    "migration_can_only_lower_the_requirement",
    "migration_claim",
    "required_kill_at_detachment",
    "sealed_box_requirement",
    "sweep_adherent_detachment",
    "the_closed_form_matches_the_iteration",
    "the_requirement_is_set_by_the_least_mobile_subpopulation",
    "the_suspended_fraction_is_not_a_sanctuary",
    "this_does_not_close_l6",
    "two_compartment_abscissa",
    "two_compartment_requirement",
    "ventricular_formation_ml_per_day",
    "ventricular_turnover_per_day",
    "what_this_changes_about_l6",
]
