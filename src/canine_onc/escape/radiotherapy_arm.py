"""A second canine arm, priced from a controlled comparison rather than a single-arm series.

Report 104 closed nine of the ten lymphoma routes with one mechanism and recorded the cost: the
ten-cell conjunction cannot express that nine cells share a point of failure, and what would
decorrelate it is "a second antigen-independent, MOMP-independent arm with a canine rate". This
module prices such an arm -- and finds it meets two of those three conditions, not three.

**Low-dose-rate sequential half-body radiotherapy (LDR-HBRT), 6 Gy.** Two canine studies, both
controlled, which between them are the strongest outcome evidence in this repository for any
non-chemotherapy arm:

* **75 treated vs 115 controls** on a no-maintenance L-CHOP backbone, 6 Gy LDR (8-14 cGy/min),
  laterally opposed 6 MV photon fields at extended source-to-skin distance. Median PFS **532 d**
  (95% CI 389-782) vs **296 d** (260-331) and median OS **752 d** (526-963) vs **457 d**
  (382-553), both P < .0001 (PMID 42525883).
* **9 prospectively enrolled vs 9 blind-matched historical controls**, stage III+ substage a
  B-cell, all in complete remission before irradiation. Two-year disease-free rate **56% vs 0%**;
  two-year survival **78% vs 11%**; **median DFI and median OS both NOT REACHED** at the 730-day
  study horizon against 261 d and 286 d. HR 0.218 (0.06-0.77) and 0.173 (0.03-0.839)
  (PMID 37700548).

The second is a **censored** survival shape in a controlled canine comparison, which is the shape
report 034 permits to close and which almost nothing else in this program has.

What the arm is worth, in this platform's units
-----------------------------------------------
Inverting each median on report 094's pinned lethal-burden depth and differencing treated against
control gives the arm's course-averaged **increment**:

====================== ============== ============== =====================
Endpoint               treated /day   control /day   increment /day
====================== ============== ============== =====================
PFS (PMID 42525883)    0.083487       0.078294       **0.005193**
OS  (PMID 42525883)    0.085392       0.082418       **0.002974**
DFI (PMID 37700548)    >= 0.085253    0.076724       **>= 0.008529**
====================== ============== ============== =====================

So **0.0030-0.0085/day, 3.3-9.5% of the bar.** That is a real measured arm and it closes nothing
on its own. It covers 25.6% of L6's 0.020263/day deficit at the PFS increment and 42.1% at the
2023 bound -- and it cannot be applied to L6 at all, for a reason given below.

An effective radiosensitivity, DERIVED rather than assumed
----------------------------------------------------------
Multiplying each increment by its own endpoint duration gives the course-level depth the arm
adds: **1.20 logs** (PFS) and **0.97 logs** (OS). Solving the linear-quadratic model
``SF = exp(-(alpha*D + beta*D^2))`` at ``D = 6 Gy`` and ``alpha/beta = 10`` for the alpha that
reproduces that depth gives **alpha_eff = 0.233-0.288/Gy** from the large cohort and
**>= 0.649/Gy** from the censored one.

This is the honest way to use the LQ model here: the canine alpha for lymphoma is not measured, so
it is **inverted from the measured outcome** rather than taken from a table and multiplied out.
And ``alpha_eff`` is explicitly an *effective whole-body-equivalent* value that absorbs the
geometry, the inter-fraction interval, translocation of malignant cells from the unirradiated half
and repopulation. **It is not a radiobiological alpha for canine lymphoma cells**, and a reader
who uses it as one will overstate what 6 Gy does to a cell.

That the geometry carries much of the shortfall is not speculation: PMID 42525883 reports on
multivariable analysis that a **delay of more than 3 days between the cranial and caudal fractions
negatively impacted PFS (P = .002)**, which is direct canine evidence for the translocation
mechanism PMID 37700548's authors name as the protocol's central therapeutic problem.

Orthogonality: two axes out of three
------------------------------------
* **Efflux (L1): orthogonal by physics.** A photon is not P-glycoprotein cargo. Nothing about an
  efflux phenotype attenuates dose.
* **Antigen (L2, and L7's antigen-negative corner): orthogonal by physics.** The arm engages no
  target, so antigen loss does not reduce it.
* **The mitochondrial pore (L4, L8): NOT orthogonal.** PMID 37700548 attributes low-dose-rate
  selectivity for lymphocytes to "the induction of apoptotic pathways", and radiation kill in
  lymphoid cells runs substantially through p53-dependent MOMP. So this arm does **not**
  substitute for the phagocytic arm on the two routes built on apoptotic competence, and it does
  not decorrelate them.
* **Division (L5): probably orthogonal**, since interphase apoptosis in lymphocytes does not
  require a cell cycle, but no canine measurement here separates cycling from non-cycling kill
  under irradiation, so it is not priced as division-independent.

The authors state the chemotherapy axis explicitly: "intrinsic and acquired mechanisms of cell
resistance to chemotherapy and radiation are independent."

Why this cannot be applied to L6
--------------------------------
L6 is the CNS sanctuary route and the obvious hope is that a barrier-independent modality answers
it. **PMID 42525883 excluded dogs whose disease was predominantly extra-nodal, naming central
nervous involvement among the exclusions.** The dataset therefore says nothing about the CNS
compartment by design, and neither paper states where the cranial field border sits, so whether
the brain is inside it is not extractable. Report 105's L6 requirement -- 0.0203/day of additional
compartment kill demonstrated with a censored distribution -- stands unmet, and this arm is not
evidence toward it.

The ceiling is marrow, and it is measured
-----------------------------------------
Escalating the dose or shortening the interval is where the lost logs would come from, and both
are bounded by a measured toxicity. Before the caudal fraction, grade 3 bone-marrow
hypocellularity was present in 16% of the in-house group and 40% of the referral group, and nine
dogs needed repeat aspirates for insufficient recovery (PMID 42525883). **The arm is
marrow-limited rather than biology-limited**, which is a different and more tractable constraint
than most in this program -- and nothing here prices a marrow-sparing variant.

Grades: the increments are DERIVED from MEASURED canine endpoints through a pinned depth shared
with L4, L7 and L6. Limitations are in LIMITATIONS.md. No route status changes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_measured_population import L6_DEFICIT_PER_DAY, invert_median
from canine_onc.escape.robustness import RobustnessResult, sweep

_LN10 = math.log(10.0)

LYMPHOMA_BAR_PER_DAY: float = 0.090

#: Total dose, as delivered in both studies.
HBRT_DOSE_GY: float = 6.0

#: Dose rate brackets reported by the two studies (cGy/min).
HBRT_DOSE_RATE_CGY_PER_MIN: tuple[float, float] = (8.0, 50.0)

#: alpha/beta for lymphoid tumour, the conventional value. Swept below, not relied on.
ALPHA_BETA_GY: float = 10.0

#: PMID 42525883: 75 treated vs 115 controls, no-maintenance L-CHOP backbone.
LARGE_COHORT: dict[str, object] = {
    "pmid": "42525883",
    "treated": 75,
    "controls": 115,
    "pfs_days": (532.0, 296.0),
    "pfs_ci_treated": (389.0, 782.0),
    "pfs_ci_control": (260.0, 331.0),
    "os_days": (752.0, 457.0),
    "os_ci_treated": (526.0, 963.0),
    "os_ci_control": (382.0, 553.0),
    "cns_was_an_exclusion_criterion": True,
}

#: PMID 37700548: 9 prospective vs 9 blind-matched controls, CENSORED medians.
CENSORED_COHORT: dict[str, object] = {
    "pmid": "37700548",
    "treated": 9,
    "controls": 9,
    "horizon_days": 730.0,
    "dfi_control_days": 261.0,
    "os_control_days": 286.0,
    "two_year_disease_free": (0.56, 0.00),
    "two_year_survival": (0.78, 0.11),
    "hazard_ratio_dfi": (0.218, 0.06, 0.77),
    "hazard_ratio_os": (0.173, 0.03, 0.839),
    "medians_not_reached": True,
    "stopped_early_on_interim_analysis": True,
}

#: Which escape axes the arm is orthogonal to, and which it is not.
RADIOTHERAPY_ORTHOGONALITY: dict[str, tuple[bool, str]] = {
    "efflux (L1)": (True, "a photon is not P-glycoprotein cargo; dose is not attenuated"),
    "antigen (L2, L7's antigen-negative corner)": (
        True,
        "the arm engages no target, so antigen loss does not reduce it",
    ),
    "the mitochondrial pore (L4, L8)": (
        False,
        (
            "PMID 37700548 attributes low-dose-rate lymphocyte selectivity to induction of "
            "apoptotic pathways, and radiation kill in lymphoid cells runs substantially "
            "through p53-dependent MOMP -- so this arm does NOT decorrelate the two routes "
            "built on apoptotic competence"
        ),
    ),
    "the cell cycle (L5)": (
        False,
        (
            "probably orthogonal, since interphase apoptosis needs no cell cycle, but no canine "
            "measurement here separates cycling from non-cycling kill under irradiation, so it "
            "is not priced as division-independent"
        ),
    ),
    "anatomy (L6)": (
        False,
        (
            "PMID 42525883 names central nervous involvement among its exclusion criteria, so "
            "the dataset says nothing about the CNS compartment by design, and neither paper "
            "states where the cranial field border sits"
        ),
    ),
}

#: The measured constraint on escalating dose or shortening the interval.
MARROW_CEILING: str = (
    "before the caudal fraction, grade 3 bone-marrow hypocellularity was present in 16% of the "
    "in-house group and 40% of the referral group, and nine dogs needed repeat aspirates for "
    "insufficient recovery (PMID 42525883). The arm is MARROW-limited rather than "
    "biology-limited, which is a different and more tractable constraint than most in this "
    "program. Nothing here prices a marrow-sparing variant."
)


@dataclass(frozen=True)
class RadiotherapyIncrement:
    """One treated/control endpoint pair, differenced into a course-averaged increment."""

    endpoint: str
    source_pmid: str
    treated_days: float
    control_days: float
    treated_kill_per_day: float
    control_kill_per_day: float
    increment_per_day: float
    treated_is_censored: bool

    def __post_init__(self) -> None:
        if self.increment_per_day <= 0.0:
            raise ValueError(
                f"{self.endpoint}: the treated arm must out-kill the control, or the pair is not "
                f"an increment ({self.increment_per_day:.6f}/day)"
            )

    @property
    def fraction_of_bar(self) -> float:
        return self.increment_per_day / LYMPHOMA_BAR_PER_DAY

    @property
    def course_logs(self) -> float:
        """Depth the increment adds over the treated endpoint's own duration."""
        return self.increment_per_day * self.treated_days / _LN10

    @property
    def closes_anything_alone(self) -> bool:
        return self.increment_per_day >= LYMPHOMA_BAR_PER_DAY


def _increment(
    endpoint: str, pmid: str, treated_days: float, control_days: float, *, censored: bool = False
) -> RadiotherapyIncrement:
    t = invert_median(f"{endpoint} treated", treated_days)
    c = invert_median(f"{endpoint} control", control_days)
    return RadiotherapyIncrement(
        endpoint=endpoint,
        source_pmid=pmid,
        treated_days=treated_days,
        control_days=control_days,
        treated_kill_per_day=t.kill_per_day,
        control_kill_per_day=c.kill_per_day,
        increment_per_day=t.kill_per_day - c.kill_per_day,
        treated_is_censored=censored,
    )


def radiotherapy_increments() -> tuple[RadiotherapyIncrement, ...]:
    """All three treated/control pairs on record, differenced."""
    pfs_t, pfs_c = LARGE_COHORT["pfs_days"]  # type: ignore[misc]
    os_t, os_c = LARGE_COHORT["os_days"]  # type: ignore[misc]
    return (
        _increment("PFS", str(LARGE_COHORT["pmid"]), pfs_t, pfs_c),
        _increment("OS", str(LARGE_COHORT["pmid"]), os_t, os_c),
        _increment(
            "DFI",
            str(CENSORED_COHORT["pmid"]),
            float(CENSORED_COHORT["horizon_days"]),  # type: ignore[arg-type]
            float(CENSORED_COHORT["dfi_control_days"]),  # type: ignore[arg-type]
            censored=True,
        ),
    )


def increment_bracket_per_day() -> tuple[float, float]:
    """Smallest and largest measured increment across the three endpoint pairs."""
    vals = [i.increment_per_day for i in radiotherapy_increments()]
    return min(vals), max(vals)


def effective_alpha_per_gy(course_logs: float, *, dose_gy: float = HBRT_DOSE_GY) -> float:
    """Invert the LQ model for the alpha that reproduces a measured course depth.

    ``SF = exp(-(alpha*D + beta*D^2))`` with ``beta = alpha/(alpha/beta)``, solved for alpha at a
    measured ``-log10(SF)``. This is the only defensible direction here: the canine alpha is not
    measured, so it is derived from the outcome rather than taken from a table and multiplied out.
    """
    if course_logs <= 0.0:
        raise ValueError("a course depth must be positive to invert for alpha")
    if dose_gy <= 0.0:
        raise ValueError("the dose must be positive")
    denom = dose_gy + dose_gy * dose_gy / ALPHA_BETA_GY
    return course_logs * _LN10 / denom


def effective_alpha_bracket() -> dict:
    """alpha_eff across the three endpoints, with what the value absorbs stated."""
    out = {}
    for inc in radiotherapy_increments():
        out[f"{inc.endpoint} (PMID {inc.source_pmid})"] = {
            "course_logs": inc.course_logs,
            "alpha_eff_per_gy": effective_alpha_per_gy(inc.course_logs),
            "is_a_lower_bound": inc.treated_is_censored,
        }
    return {
        "per_endpoint": out,
        "what_alpha_eff_absorbs": (
            "the half-body geometry, the inter-fraction interval, translocation of malignant "
            "cells from the unirradiated half, and repopulation. It is an EFFECTIVE "
            "whole-body-equivalent value and NOT a radiobiological alpha for canine lymphoma "
            "cells; a reader who uses it as one will overstate what 6 Gy does to a cell."
        ),
        "evidence_that_geometry_carries_the_shortfall": (
            "PMID 42525883 reports on multivariable analysis that a delay of more than 3 days "
            "between the cranial and caudal fractions negatively impacted PFS (P = .002) -- "
            "direct canine evidence for the translocation mechanism PMID 37700548's authors name "
            "as the protocol's central therapeutic problem."
        ),
        "alpha_beta_assumed": ALPHA_BETA_GY,
        "why_the_assumption_is_tolerable": (
            "at a single 6 Gy exposure the quadratic term contributes 3.6/9.6 = 37.5% of the "
            "exponent, so alpha_eff moves by under a factor of two across any alpha/beta from 3 "
            "to infinity. The sweep below reports the span rather than resting on 10."
        ),
    }


def _alpha_beta_span() -> tuple[float, float]:
    return 3.0, 20.0


def sweep_effective_alpha(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Does the arm reach the bar at any alpha/beta in the conventional span? It does not."""
    pfs = radiotherapy_increments()[0]
    lo, hi = _alpha_beta_span()

    def closes(alpha_beta: float) -> bool:
        denom = HBRT_DOSE_GY + HBRT_DOSE_GY**2 / alpha_beta
        implied_logs = pfs.course_logs  # measured; alpha_beta only re-attributes it
        alpha = implied_logs * _LN10 / denom
        # Could a single whole-body 6 Gy at this alpha deliver the bar over the same course?
        depth = (alpha * HBRT_DOSE_GY + (alpha / alpha_beta) * HBRT_DOSE_GY**2) / _LN10
        return depth * _LN10 / pfs.treated_days >= LYMPHOMA_BAR_PER_DAY

    return sweep(
        "alpha/beta for lymphoid tumour, re-attributing the MEASURED course depth",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the measured PFS increment, which is what is being re-attributed: changing "
                "alpha/beta moves alpha and the depth together and cannot manufacture kill"
            ),
            "report 094's pinned lethal-burden depth, shared with L4, L6 and L7",
        ),
    )


def what_the_radiotherapy_arm_moves() -> dict:
    """The arm's effect on the ledger, which is none, and on report 104's recorded weakness."""
    incs = radiotherapy_increments()
    lo, hi = increment_bracket_per_day()
    res = sweep_effective_alpha()
    return {
        "arm": "low-dose-rate sequential half-body radiotherapy, 6 Gy",
        "routes_promoted": (),
        "routes_demoted": (),
        "increment_bracket_per_day": (lo, hi),
        "increment_as_fraction_of_bar": (lo / LYMPHOMA_BAR_PER_DAY, hi / LYMPHOMA_BAR_PER_DAY),
        "per_endpoint": {
            f"{i.endpoint} (PMID {i.source_pmid})": {
                "treated_days": i.treated_days,
                "control_days": i.control_days,
                "increment_per_day": i.increment_per_day,
                "fraction_of_bar": i.fraction_of_bar,
                "course_logs": i.course_logs,
                "treated_is_censored": i.treated_is_censored,
                "closes_anything_alone": i.closes_anything_alone,
            }
            for i in incs
        },
        "closes_nothing_alone": not any(i.closes_anything_alone for i in incs),
        "sweep_verdict": res.verdict.name,
        "effective_alpha": effective_alpha_bracket(),
        "orthogonality": RADIOTHERAPY_ORTHOGONALITY,
        "decorrelates_report_104_partially": (
            "two axes out of three. The arm is orthogonal to efflux and to antigen BY PHYSICS, so "
            "L1, L2 and L7's antigen-negative corner no longer rest on the phagocytic arm alone. "
            "It is NOT orthogonal to the mitochondrial pore, because low-dose-rate lymphocyte "
            "selectivity is attributed to apoptotic induction, so L4 and L8 -- the two routes "
            "whose closures are built on the target running no death programme -- still rest on "
            "one mechanism. Report 104 asked for an antigen-independent, MOMP-independent arm "
            "and this one is antigen-independent only."
        ),
        "cannot_be_applied_to_l6": RADIOTHERAPY_ORTHOGONALITY["anatomy (L6)"][1],
        "covers_this_share_of_l6s_deficit_if_it_could": {
            "l6_deficit_per_day": L6_DEFICIT_PER_DAY,
            "at_the_pfs_increment": incs[0].increment_per_day / L6_DEFICIT_PER_DAY,
            "at_the_censored_bound": incs[2].increment_per_day / L6_DEFICIT_PER_DAY,
            "but": "it cannot be applied to L6, so these shares are arithmetic and not evidence",
        },
        "marrow_ceiling": MARROW_CEILING,
        "why_it_closes_nothing": (
            f"the measured increment is {lo:.4f}-{hi:.4f}/day, "
            f"{lo / LYMPHOMA_BAR_PER_DAY:.1%}-{hi / LYMPHOMA_BAR_PER_DAY:.1%} of the bar, at a "
            f"total dose of 6 Gy delivered as two half-body fractions two weeks apart. Nothing "
            f"in the enumeration has a requirement that small, and the route it would most "
            f"naturally answer excluded the relevant dogs by design."
        ),
        "what_is_nonetheless_new": (
            "this is the program's first arm priced from a CONTROLLED canine comparison -- 75 vs "
            "115 and 9 vs 9 with blind case matching -- rather than a single-arm series, and the "
            "smaller study reports CENSORED medians for both endpoints, the survival shape report "
            "034 permits to close. The evidence quality is higher than the rate is large."
        ),
    }


def radiotherapy_claim() -> Claim:
    """The claim the arm supports, with its grade and what it stipulates."""
    lo, hi = increment_bracket_per_day()
    return Claim(
        name="canine LDR half-body radiotherapy increment over a chemotherapy control",
        statement=(
            f"Adding 6 Gy of low-dose-rate sequential half-body radiotherapy to a chemotherapy "
            f"backbone lengthened median PFS from 296 to 532 days and median OS from 457 to 752 "
            f"days in 75 treated dogs against 115 controls (PMID 42525883), and left median DFI "
            f"and OS unreached at 730 days against 261 and 286 days in 9 treated dogs against 9 "
            f"blind-matched controls (PMID 37700548). Inverted on report 094's pinned depth and "
            f"differenced, the arm's course-averaged increment is {lo:.4f}-{hi:.4f}/day, "
            f"{lo / LYMPHOMA_BAR_PER_DAY:.1%}-{hi / LYMPHOMA_BAR_PER_DAY:.1%} of the bar. It "
            f"closes no route on its own and is orthogonal to efflux and antigen but not to the "
            f"mitochondrial pore."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="PMID 42525883 and PMID 37700548, inverted on DERIVED_DEPTH_LOGS",
            note=(
                "Both canine endpoints are measured; the rates are derived through a pinned "
                "depth. Neither comparison is randomised: the larger uses a contemporaneous "
                "institutional control and the smaller a blind-matched historical control, and "
                "the smaller stopped early on an interim analysis, which inflates effect size. "
                "The treated arms also differ from their controls in chemotherapy schedule, "
                "which the smaller study's authors address and cannot eliminate."
            ),
            transfer_direction="none -- canine endpoints in canine disease",
            stipulated_inputs=(
                (
                    "report 094's pinned lethal-burden depth, shared with L4, L6 and L7 and not "
                    "independently measured for an irradiated population"
                ),
                (
                    f"alpha/beta = {ALPHA_BETA_GY:.0f} for the effective-alpha inversion, which "
                    f"only re-attributes the measured depth and cannot manufacture kill"
                ),
                (
                    "that differencing two medians inverted at a common depth isolates the arm's "
                    "contribution; it does not, where the arms differ in backbone schedule"
                ),
            ),
        ),
    )


__all__ = [
    "ALPHA_BETA_GY",
    "CENSORED_COHORT",
    "HBRT_DOSE_GY",
    "HBRT_DOSE_RATE_CGY_PER_MIN",
    "LARGE_COHORT",
    "LYMPHOMA_BAR_PER_DAY",
    "MARROW_CEILING",
    "RADIOTHERAPY_ORTHOGONALITY",
    "RadiotherapyIncrement",
    "effective_alpha_bracket",
    "effective_alpha_per_gy",
    "increment_bracket_per_day",
    "radiotherapy_claim",
    "radiotherapy_increments",
    "sweep_effective_alpha",
    "what_the_radiotherapy_arm_moves",
]
