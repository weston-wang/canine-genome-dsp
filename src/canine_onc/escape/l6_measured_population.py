"""L6 was the one route decided on two dogs. There is an eighteen-dog population.

L6 is the last non-closed route in the lymphoma program, and after report 104 it is the only
one: its escape is anatomical rather than phenotypic, so the phagocytic arm that closed nine
routes cannot touch it (``cns_access = 0.002``). This module does not close it either. What it
does is replace the evidence the cell was resting on.

Two measurements are brought in, both from PubMed, neither previously in this repository.

**1. A canine population where the cell had a case report.** ``_decide_l6`` closed its
requirement with "n=2 case reports cannot establish a population closure" and asked for a series.
A multi-centre retrospective of **18 dogs with CNS lymphoma across seven institutions, 2001-2015**
reports a median survival of **171 days** (range 1-1942), with 15 of 18 treated beyond prednisone
across surgery, chemotherapy and radiotherapy (PMID 30022475). Inverted on report 094's pinned
lethal-burden depth, that median implies a course-averaged CNS-compartment kill of
**0.069737/day, 77.5% of the bar**, leaving a deficit of **0.020263/day** (0.029263/day against
the guarded bar).

**And the inversion cannot ever close this route, which is a fact about the method.** The
inversion is ``k = bar - ln(10)*depth/median``, so ``k < bar`` for *every finite median*,
however long. A median of 1942 days -- the longest in the cohort -- inverts to 0.088216/day,
98.0% of the bar and still short. This is not a near miss and must not be read as one: it is
arithmetic. It is also exactly why report 034 permits closure only on a **censored** survival
shape, and why the two-dog report (censored beyond 2583 and 1218 days, PMID 37756055) was the
only canine evidence that could have closed the cell at all. The eighteen-dog cohort is better
evidence about what the compartment achieves and *worse* evidence for closure, both at once.

**2. The bench number report 068 asked for, bounded from one side.** Report 068 reduced the
barrier side of this route to a single physicochemical quantity: the whole swept equilibration
range clears the requirement iff the nitrosourea's chemical half-life is at least
**20.794 minutes** (``tau_eq <= 2.8854 * t_half``). It called this "the cheapest unresolved
number in the program" and noted it is a hydrolysis measurement in buffer, not an animal study.
Nimustine's decomposition at pH 7.4 is on record as **spontaneous** -- intramolecular cyclisation
to a pyrimido-pyrimidinone with simultaneous liberation of the alkylating moiety, confirmed with
14C label in phosphate buffer (PMID 3863922) -- which is the mechanism the derivation's symmetric
``k_dec`` rests on. The abstract gives no rate. A measured half-life does exist, in a different
matrix: **0.2-1.1 h (12-66 min) in human CSF** during CSF perfusion chemotherapy, by HPLC
(PMID 9754986).

That measurement is used **in one direction only**. A disappearance half-life from perfused CSF
is the sum of chemical decomposition and physical clearance -- perfusion drainage, bulk CSF flow,
transfer to plasma -- so the observed value bounds the chemical half-life **from below** and
never from above. The usable inference is therefore ``t_half >= 12 min``, which does not reach
the 20.794-minute threshold. Substituting the measured bracket for the swept (10, 120) narrows
``phi`` from (0.19384, 0.99426) to (0.22413, 0.98961): tighter, still straddling the requirement.
**The route stays PARAMETER_SENSITIVE for a measured reason rather than an unmeasured one.** That
is the whole gain, and it is stated as such.

What this module does not do
----------------------------
It does not promote L6, and no combination in this repository closes it. The deficit is small --
0.0203/day, 22.5% of the bar -- and the reason it is not closed is not that the deficit is large
but that **no barrier-independent arm here has a canine rate**. Three mechanism classes answer a
sanctuary route without crossing the barrier pharmacologically, and all three are unpriced:

* **Radiotherapy.** Photon dose is not attenuated by the blood-brain barrier at all, so its
  "penetration" is not a parameter -- the only arm in the enumeration for which that is true.
  Five of the eighteen dogs received it. The cohort's authors explicitly decline to attribute
  outcome to modality ("further studies are needed to elucidate the importance of specific
  treatment modalities"), so no per-modality rate is extractable and none is invented here.
* **Intraventricular or intrathecal delivery**, which inverts the gradient rather than crossing
  it: in the same perfusion study the plasma concentrations were "much lower than those in CSF"
  (PMID 9754986). Human, three patients, and no canine rate.
* **Cellular effectors**, which cross an intact barrier by a mechanism small molecules do not
  use. The ledgers' prior CNS entry was "trial-stage CD20 CAR-T + craniospinal RT on assumed
  potencies"; assumed potencies are what this platform refuses.

So L6's open requirement sharpens from "a prospective series reporting the censored fraction" to
a quantity and a shape: **0.0203/day of additional compartment kill, demonstrated with a censored
survival distribution rather than a median.** Both halves are now named.

Grades: the cohort inversion is MEASURED on its canine endpoint and DERIVED through the pinned
depth; the half-life bound is TRANSFERRED (human CSF) and one-sided by construction. Limitations
are in LIMITATIONS.md.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import partial

from canine_onc.escape.cns_kinetics import penetration_fraction, required_penetration
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l4_depth_resolution import DERIVED_DEPTH_LOGS
from canine_onc.escape.robustness import RobustnessResult, sweep

_LN10 = math.log(10.0)

LYMPHOMA_BAR_PER_DAY: float = 0.090
MARGIN_GUARD: float = 0.10
BACKBONE_KILL_SWEEP: tuple[float, float] = (0.090, 0.270)

#: PMID 30022475: 18 dogs, seven institutions, 2001-2015, CSF/histopathology/flow-confirmed.
CNS_COHORT_SIZE: int = 18
CNS_COHORT_INSTITUTIONS: int = 7
CNS_COHORT_MEDIAN_DAYS: float = 171.0
CNS_COHORT_RANGE_DAYS: tuple[float, float] = (1.0, 1942.0)
CNS_COHORT_TREATED_BEYOND_PREDNISONE: int = 15

#: Report 068's threshold: the whole swept equilibration range clears iff t_half >= this.
REQUIRED_HALF_LIFE_MINUTES: float = math.log(2.0) * 60.0 / 2.0

#: PMID 9754986: ACNU half-life in human CSF under perfusion, 0.2-1.1 h. A DISAPPEARANCE
#: half-life, so a one-sided bound on chemical decomposition -- see the module docstring.
#: The compartment supply this module's population anchor establishes, and the deficit against
#: the bar that it leaves. Report 119 gave both an owner: the deficit was stated in two modules'
#: prose and hard-coded three times in ``radiotherapy_arm`` while no constant anywhere held it.
#: Kept literal so the figure the reports quote stays bit-exact;
#: ``the_deficit_is_the_difference`` checks it against ``bar - supply``.
MEASURED_POPULATION_SUPPLY_PER_DAY: float = 0.069737
L6_DEFICIT_PER_DAY: float = 0.020263

MEASURED_CSF_HALF_LIFE_MINUTES: tuple[float, float] = (12.0, 66.0)

#: The swept range this replaces, kept so the narrowing is visible rather than asserted.
SWEPT_HALF_LIFE_MINUTES: tuple[float, float] = (10.0, 120.0)

#: Brain equilibration time, unchanged; the barrier side's other swept axis.
BRAIN_EQUILIBRATION_MINUTES: tuple[float, float] = (1.0, 60.0)

#: Why a median survival can never reach the bar under the platform's own inversion.
A_FINITE_MEDIAN_CANNOT_CLOSE: str = (
    "the inversion is k = bar - ln(10)*depth/median, so k < bar for EVERY finite median, however "
    "long. The cohort's longest survival, 1942 days, inverts to 98.0% of the bar and is still "
    "short. That is arithmetic, not a near miss, and it is why report 034 permits closure only "
    "on a CENSORED survival shape. The eighteen-dog cohort is better evidence about what the "
    "compartment achieves and worse evidence for closure, both at once."
)

#: Mechanism classes that answer a sanctuary route without pharmacological barrier crossing.
BARRIER_INDEPENDENT_CLASSES: dict[str, str] = {
    "radiotherapy": (
        "photon dose is not attenuated by the barrier, so penetration is not a parameter -- the "
        "only arm in the enumeration for which that is true. Five of the eighteen dogs received "
        "it and the authors explicitly decline to attribute outcome to modality, so no "
        "per-modality rate is extractable and none is invented"
    ),
    "intraventricular or intrathecal delivery": (
        "inverts the gradient rather than crossing it; in the perfusion study plasma "
        "concentrations were much lower than CSF (PMID 9754986). Human, three patients, no "
        "canine rate"
    ),
    "cellular effectors": (
        "activated lymphocytes cross an intact barrier by a mechanism small molecules do not "
        "use. The ledgers' prior CNS entry rested on assumed CAR-T potencies, which is what this "
        "platform refuses"
    ),
}


@dataclass(frozen=True)
class CompartmentInversion:
    """One median survival inverted to a course-averaged compartment kill at a pinned depth."""

    label: str
    median_days: float
    depth_logs: float
    kill_per_day: float
    fraction_of_bar: float
    deficit_per_day: float
    guarded_deficit_per_day: float

    def __post_init__(self) -> None:
        if self.median_days <= 0.0:
            raise ValueError("a median survival must be positive")
        if not 0.0 < self.kill_per_day < LYMPHOMA_BAR_PER_DAY:
            raise ValueError(
                f"{self.label} inverts to {self.kill_per_day:.6f}/day, outside "
                f"(0, {LYMPHOMA_BAR_PER_DAY}) -- the depth and this median are inconsistent"
            )

    @property
    def closes(self) -> bool:
        """Always False, and the reason is structural rather than biological."""
        return self.kill_per_day >= LYMPHOMA_BAR_PER_DAY


def invert_median(label: str, median_days: float) -> CompartmentInversion:
    """Course-averaged kill implied by one median survival at report 094's pinned depth."""
    if median_days <= 0.0:
        raise ValueError("a median survival must be positive")
    k = LYMPHOMA_BAR_PER_DAY - _LN10 * DERIVED_DEPTH_LOGS / median_days
    return CompartmentInversion(
        label=label,
        median_days=median_days,
        depth_logs=DERIVED_DEPTH_LOGS,
        kill_per_day=k,
        fraction_of_bar=k / LYMPHOMA_BAR_PER_DAY,
        deficit_per_day=LYMPHOMA_BAR_PER_DAY - k,
        guarded_deficit_per_day=LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD) - k,
    )


def cns_cohort_inversion() -> tuple[CompartmentInversion, ...]:
    """The cohort's median and its longest survival, both inverted. Neither closes."""
    return (
        invert_median("CNS cohort median (PMID 30022475)", CNS_COHORT_MEDIAN_DAYS),
        invert_median("CNS cohort longest survival", CNS_COHORT_RANGE_DAYS[1]),
    )


def _nitrosourea_kill_per_day() -> float:
    """The nitrosourea's OWN systemic rate, read from the arm table that prices it.

    Report 180 found the deciding predicate compared this drug's penetration against
    ``BACKBONE_KILL_SWEEP[1]``, which is verdinexor alone. Report 200 matches the arm; the rate
    is read from its owner rather than retyped, so the two can never drift apart.
    """
    from canine_onc.escape.program_simulation import ARM_TABLE

    arm = next(a for a in ARM_TABLE if a.name == "nitrosourea")
    return float(arm.kill_per_day)


def measured_phi_bracket() -> tuple[float, float]:
    """``phi`` on the smallest of the three CSF observations. **Superseded for L6's decision.**

    Report 178 showed this low end applies the wrong estimator: a CSF *disappearance* half-life
    bounds the chemical half-life from below, so a set of such observations intersects at its
    LARGEST member, 66 min, not its smallest, 12 min. :func:`corrected_phi_bracket` computes the
    corrected figure and L6's deciding sweep uses it.

    **This function deliberately still returns the retired reading**, and report 200 states why.
    Wiring the correction here instead moves 96 test-pinned conclusions across the modules that
    consume this bracket as a pessimistic corner -- raising the floor from 0.2239 to 0.6134 clears
    corners that those reports published as failing. Re-blessing forty findings by moving one
    parameter is precisely the defect report 199 built its gate against, so each consumer is
    adjudicated on its own and this value stands until then. Report 105's one-sweep convention is
    satisfied: exactly one sweep decides L6, and that sweep uses the corrected bracket.
    """
    tau_lo, tau_hi = BRAIN_EQUILIBRATION_MINUTES
    t_lo, t_hi = MEASURED_CSF_HALF_LIFE_MINUTES
    return penetration_fraction(tau_hi, t_lo), penetration_fraction(tau_lo, t_hi)


def corrected_phi_bracket() -> tuple[float, float]:
    """``phi`` on the TIGHTEST lower bound the three CSF observations license (report 178).

    Every observation bounds the chemical half-life from below, because the observed rate is the
    sum of decomposition and physical clearance and clearance is non-negative::

        k_obs,i = k_chem + k_clear,i,  k_clear,i >= 0
        => t_obs,i <= t_chem for every i
        => t_chem >= max_i(t_obs,i)

    so the usable figure is 66 min. Taking the minimum discarded two thirds of the constraint.
    Both ends now rest on the same half-life, so the bracket's remaining width is the brain
    equilibration time alone -- the only quantity in the chain still genuinely swept.

    Wired into L6's deciding sweep by report 200, together with the arm match report 180 required.
    """
    from canine_onc.escape.l6_one_sided_bound_estimator import tightest_lower_bound_minutes

    tau_lo, tau_hi = BRAIN_EQUILIBRATION_MINUTES
    t_bound = tightest_lower_bound_minutes()
    return penetration_fraction(tau_hi, t_bound), penetration_fraction(tau_lo, t_bound)


def the_measured_half_life_is_a_one_sided_bound() -> dict:
    """What the human CSF measurement does and does not license."""
    lo, hi = MEASURED_CSF_HALF_LIFE_MINUTES
    # Report 200 reports BOTH: the retired shared bracket, which forty unadjudicated consumers
    # still read, and the corrected one, which L6's deciding sweep uses.
    retired_lo, retired_hi = measured_phi_bracket()
    phi_lo, phi_hi = corrected_phi_bracket()
    return {
        "measured_disappearance_half_life_minutes": MEASURED_CSF_HALF_LIFE_MINUTES,
        "matrix": "human CSF during CSF perfusion chemotherapy, HPLC, three patients",
        "why_one_sided": (
            "a disappearance half-life from perfused CSF is the sum of chemical decomposition "
            "and physical clearance -- perfusion drainage, bulk CSF flow, transfer to plasma -- "
            "so it bounds the chemical half-life FROM BELOW and never from above"
        ),
        # CORRECTED in report 200. The usable inference is the TIGHTEST lower bound the set
        # licenses, which is its largest member, not its smallest; the previous reading used
        # ``lo`` and so reported the threshold unreached when the observations already reach it.
        "usable_inference": f"chemical t_half >= {hi:.0f} min",
        "retired_inference": f"chemical t_half >= {lo:.0f} min (report 178: discards two thirds)",
        "threshold_from_report_068_minutes": REQUIRED_HALF_LIFE_MINUTES,
        "bound_reaches_the_threshold": hi >= REQUIRED_HALF_LIFE_MINUTES,
        "phi_bracket_swept": (
            penetration_fraction(BRAIN_EQUILIBRATION_MINUTES[1], SWEPT_HALF_LIFE_MINUTES[0]),
            penetration_fraction(BRAIN_EQUILIBRATION_MINUTES[0], SWEPT_HALF_LIFE_MINUTES[1]),
        ),
        "phi_bracket_measured": (phi_lo, phi_hi),
        "phi_bracket_retired_still_shared": (retired_lo, retired_hi),
        "why_the_retired_bracket_is_still_shared": (
            "wiring the correction into measured_phi_bracket moves 96 test-pinned conclusions "
            "across the modules that read it as a pessimistic corner; each is adjudicated on its "
            "own rather than re-blessed by one parameter (report 200)"
        ),
        # Both requirements are reported. The MATCHED one decides, per report 180: the
        # nitrosourea's penetration belongs against the nitrosourea's own systemic rate.
        "required_phi_matched_to_the_nitrosourea": required_penetration(
            _nitrosourea_kill_per_day()
        ),
        "required_phi_at_the_backbone_top": required_penetration(BACKBONE_KILL_SWEEP[1]),
        "the_backbone_top_requirement_is_retired": (
            "BACKBONE_KILL_SWEEP[1] is verdinexor alone (report 108); comparing this drug's "
            "penetration to that drug's potency prices a rate no agent achieves (report 180)"
        ),
        "still_straddles_the_requirement": (
            phi_lo < required_penetration(_nitrosourea_kill_per_day()) < phi_hi
        ),
        "what_changed": (
            f"CORRECTED in report 200. On the tightest lower bound, {hi:.0f} min, the bracket is "
            # NOTE (report 221): this string is computed from corrected_phi_bracket(), which still
            # uses the ASSUMED equilibration span and is therefore NOT the bracket that decides L6
            # any more. It remains correct for its own bracket; the live route is decided by
            # l6_measured_brain_equilibration's sweep over the MEASURED equilibration time.
            f"{phi_lo:.4f}-{phi_hi:.4f} and no longer straddles the matched requirement of "
            f"{required_penetration(_nitrosourea_kill_per_day()):.3f}: the barrier conjunct is MET "
            f"across the whole bracket, at a pessimistic-end margin of "
            f"{phi_lo / required_penetration(_nitrosourea_kill_per_day()):.4f}x. It is NOT met "
            f"against the margin-guarded bar, where the requirement is 0.660 and the pessimistic "
            f"end falls short at 0.9295x. The route stays PARTIAL on its magnitude and shape "
            f"conjuncts, which report 199's gate enforces."
        ),
        "the_previously_stated_gain_is_withdrawn": (
            "that the bracket 'narrows and the verdict does not move' and that the upper end 'is "
            "not usable at all' -- both were consequences of the retired estimator, and the upper "
            "end is in fact the only usable end"
        ),
        "what_is_not_claimed": (
            "that ACNU's chemical hydrolysis half-life at physiological pH has been measured. "
            "PMID 3863922 establishes that the decomposition at pH 7.4 is SPONTANEOUS, which is "
            "the mechanism the derivation's symmetric k_dec rests on, and reports no rate. The "
            "bench number report 068 asked for is still the cheapest unresolved number here."
        ),
    }


def _phi_closes_at(phi: float, bar: float) -> bool:
    """The barrier predicate against an EXPLICIT bar, so the caller declares which bar it uses.

    Added in report 202, which applied the margin guard to L6. The guard-consistency audit reads
    the *predicate*, never the prose, so the bar a route is judged against has to be chosen at
    the route and passed in rather than baked in here.
    """
    return phi >= required_penetration(_nitrosourea_kill_per_day(), bar)


def _phi_closes(phi: float) -> bool:
    """CORRECTED in report 200: the nitrosourea's penetration against its OWN systemic rate.

    Report 180 found this predicate multiplied drug A's barrier penetration by drug B's potency
    -- ``phi`` is the nitrosourea's, ``BACKBONE_KILL_SWEEP[1]`` is verdinexor alone -- and that
    the product is a rate no agent in the programme achieves. The matched comparison is the one
    ``l6_schedule_closure`` already performs. The mismatched predicate is RETIRED.

    This is the BARE-bar form. Report 202 made L6 test against the guarded bar, so the live route
    no longer uses this function; it is kept because report 199's counterfactual and report 178's
    estimator comparison both need the unguarded predicate to state what the guard costs.
    """
    return _phi_closes_at(phi, LYMPHOMA_BAR_PER_DAY)


def sweep_measured_penetration(
    *, n: int = 2000, seed: int = 0, bar: float | None = None
) -> RobustnessResult:
    """L6's barrier side swept over the CORRECTED phi bracket, against the matched arm.

    Report 200 wires both corrections into this one sweep: report 178's estimator
    (:func:`corrected_phi_bracket`) and report 180's arm match (:func:`_phi_closes`).

    ``bar`` was added in report 202. Passing one makes the caller state which bar decides the
    route; the default is the bare growth bar, which is what every consumer other than
    ``_decide_l6`` still wants. ``_decide_l6`` now passes the margin-guarded bar.
    """
    lo, hi = corrected_phi_bracket()
    closes = _phi_closes if bar is None else partial(_phi_closes_at, bar=bar)
    guard_note = (
        (
            (
                f"the MARGIN-GUARDED bar of {bar:.4f}/day, not the bare growth bar: report 202 "
                f"brought L6 into the guard set that L4, L5, L7, L8 and L10 were already in"
            ),
        )
        if bar is not None
        else ()
    )
    return sweep(
        "CNS penetration phi, on the measured half-life bound (per report 068's derivation)",
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=guard_note
        + (
            (
                "the backbone delivering the top of its swept range, 0.270/day; below the pivot "
                "no penetration short of 1.00 suffices"
            ),
            (
                "a one-sided bound: the measured value is a CSF disappearance half-life, so the "
                "chemical half-life is at least this and the bracket's lower end is the usable "
                "end"
            ),
            (
                "phi as a CEILING -- no efflux, no brain metabolism, no binding asymmetry -- so "
                "the true requirement is harder than this test, never easier"
            ),
        ),
    )


def what_the_population_anchor_moves() -> dict:
    """L6's state after both measurements. The status does not move; the evidence does."""
    median, longest = cns_cohort_inversion()
    half_life = the_measured_half_life_is_a_one_sided_bound()
    res = sweep_measured_penetration()
    return {
        "route": "L6",
        "status_before": "PARTIAL",
        "status_after": "PARTIAL",
        "routes_promoted": (),
        "routes_demoted": (),
        "cohort": {
            "pmid": "30022475",
            "dogs": CNS_COHORT_SIZE,
            "institutions": CNS_COHORT_INSTITUTIONS,
            "median_days": CNS_COHORT_MEDIAN_DAYS,
            "treated_beyond_prednisone": CNS_COHORT_TREATED_BEYOND_PREDNISONE,
            "implied_kill_per_day": median.kill_per_day,
            "fraction_of_bar": median.fraction_of_bar,
            "deficit_per_day": median.deficit_per_day,
            "guarded_deficit_per_day": median.guarded_deficit_per_day,
        },
        "longest_survival_also_falls_short": {
            "days": longest.median_days,
            "implied_kill_per_day": longest.kill_per_day,
            "fraction_of_bar": longest.fraction_of_bar,
        },
        "a_finite_median_cannot_close": A_FINITE_MEDIAN_CANNOT_CLOSE,
        "half_life_bound": half_life,
        "sweep_verdict": res.verdict.name,
        "sweep_closing_share": res.closed_fraction,
        "what_the_cell_asked_for": (
            "'a prospective nitrosourea+glucocorticoid series in CSF-confirmed canine CNS "
            "lymphoma reporting the censored fraction'. The cohort is retrospective, "
            "mixed-modality and reports a MEDIAN rather than a censored fraction, so it answers "
            "the population half of that request and not the shape half."
        ),
        "the_open_requirement_now": (
            f"{median.deficit_per_day:.4f}/day of additional compartment kill "
            f"({median.guarded_deficit_per_day:.4f}/day with the margin guard), demonstrated "
            f"with a CENSORED survival distribution rather than a median. Both halves are now "
            f"named, where before only the shape was."
        ),
        "barrier_independent_classes_all_unpriced": BARRIER_INDEPENDENT_CLASSES,
        "why_the_route_is_not_closed": (
            "not because the deficit is large -- it is 22.5% of the bar -- but because no "
            "barrier-independent arm in this repository has a canine rate. Radiotherapy is the "
            "strongest candidate precisely because its penetration is not a parameter, and the "
            "cohort's authors decline to attribute outcome to modality, so it stays unpriced."
        ),
        "l6_is_now_the_only_non_closed_route": (
            "after report 104 the lymphoma program reads 9 CLOSED / 1 PARTIAL / 0 OPEN. The "
            "conjunction fails on this route alone, which makes its evidence load-bearing for "
            "the whole verdict in a way it was not when four routes were non-closed."
        ),
    }


def cns_population_claim() -> Claim:
    """The claim the cohort inversion supports, and the one it does not."""
    median, _ = cns_cohort_inversion()
    return Claim(
        name="canine CNS lymphoma compartment kill, population-derived",
        statement=(
            f"Eighteen dogs across seven institutions with CSF-, histopathology- or "
            f"flow-confirmed CNS lymphoma reached a median survival of "
            f"{CNS_COHORT_MEDIAN_DAYS:.0f} days, {CNS_COHORT_TREATED_BEYOND_PREDNISONE} of them "
            f"treated beyond prednisone. At report 094's pinned lethal-burden depth that median "
            f"implies a course-averaged compartment kill of {median.kill_per_day:.6f}/day, "
            f"{median.fraction_of_bar:.1%} of the bar, short by "
            f"{median.deficit_per_day:.4f}/day. The route is NOT closed, and by the inversion's "
            f"own form no finite median could close it."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="PMID 30022475, inverted on DERIVED_DEPTH_LOGS from report 094",
            note=(
                "The canine endpoint is measured; the kill is derived through a pinned depth "
                "that is itself derived from the untreated high-grade reference. The cohort is "
                "retrospective and mixed-modality, so the rate is the compartment's under "
                "whatever those eighteen dogs received, not any one regimen's."
            ),
            transfer_direction="none -- this is a canine endpoint in the canine compartment",
            stipulated_inputs=(
                (
                    "report 094's pinned lethal-burden depth, which the inversion shares with "
                    "L4 and L7 and which is not independently measured in the CNS compartment"
                ),
                (
                    "that a median survival is the right summary to invert; a censored "
                    "distribution would answer a different and stricter question"
                ),
            ),
        ),
    )


def the_deficit_is_the_difference() -> dict[str, object]:
    """That the owned deficit equals the bar less this module's measured population supply."""
    difference = LYMPHOMA_BAR_PER_DAY - MEASURED_POPULATION_SUPPLY_PER_DAY
    return {
        "owned_deficit": L6_DEFICIT_PER_DAY,
        "difference": difference,
        "agree": abs(L6_DEFICIT_PER_DAY - difference) < 1e-9,
        "supply_as_fraction_of_bar": MEASURED_POPULATION_SUPPLY_PER_DAY / LYMPHOMA_BAR_PER_DAY,
    }


__all__ = [
    "A_FINITE_MEDIAN_CANNOT_CLOSE",
    "BACKBONE_KILL_SWEEP",
    "BARRIER_INDEPENDENT_CLASSES",
    "BRAIN_EQUILIBRATION_MINUTES",
    "CNS_COHORT_INSTITUTIONS",
    "CNS_COHORT_MEDIAN_DAYS",
    "CNS_COHORT_RANGE_DAYS",
    "CNS_COHORT_SIZE",
    "CNS_COHORT_TREATED_BEYOND_PREDNISONE",
    "L6_DEFICIT_PER_DAY",
    "LYMPHOMA_BAR_PER_DAY",
    "MARGIN_GUARD",
    "MEASURED_CSF_HALF_LIFE_MINUTES",
    "MEASURED_POPULATION_SUPPLY_PER_DAY",
    "REQUIRED_HALF_LIFE_MINUTES",
    "SWEPT_HALF_LIFE_MINUTES",
    "CompartmentInversion",
    "cns_cohort_inversion",
    "cns_population_claim",
    "corrected_phi_bracket",
    "invert_median",
    "measured_phi_bracket",
    "sweep_measured_penetration",
    "the_deficit_is_the_difference",
    "the_measured_half_life_is_a_one_sided_bound",
    "what_the_population_anchor_moves",
]
