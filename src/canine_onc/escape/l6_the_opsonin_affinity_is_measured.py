"""The opsonin's canine affinity is measured, and the dosing schedule decides.

Report 234 left L6's conjunction with one unowned term. The pair it prices -- CD47/SIRPalpha
blockade plus an opsonising anti-CD20 antibody -- needs a *product* of two occupancy ratios at
the binding stratum, and report 234 could supply only one of them. It swept the CD20 side over
a concentration-to-K_D multiple of ``10`` to ``1e5`` and recorded the result as
PARAMETER_SENSITIVE at 0.5619, with the note: *"PMID 27856424 reports 1E4 binding canine CD20
extracellular domain 2 'with high affinity' and gives the figure only in a supplementary panel.
No number is taken and the multiple is swept."*

**The number exists, measured in dogs, and report 234 looked in the wrong paper.** Mizuno et
al. (PMID 40577406) determine the dissociation constant of a defucosylated rat-canine chimeric
anti-canine CD20 antibody against canine CD20 by flow cytometry over a four-fold serial
dilution: **K_D = 4.2 +/- 2.6 nM**. In the same assay an obinutuzumab biosimilar gives
**17.42 +/- 1.76 nM** and rituximab's K_D is *not measurable* because the binding is too weak --
which corroborates, with a constant, the categorical statement the package has carried from
PMID 38662527 that "rituximab does not bind canine CD20".

Two further measured canine quantities for this arm were also absent from the repository, and
both come from the arm's own characterisation paper, which 234 reports had never read:
**PMID 25764941 is the paper that built 1E4-cIgGB**, and it reports an in-vivo half-life in a
healthy dog of **~14 days** and efficient B-cell depletion across **5-30 mg/kg**.

What the measured constants buy
-------------------------------
The requirement is report 234's, unchanged: the CD20 factor must retain **0.5439873** of its
reference occupancy at the binding stratum, which inverts to a concentration-to-K_D multiple of
**594.27**. With a measured affinity, that multiple stops being a free parameter and becomes a
statement about **dose, interval and distribution volume** -- three quantities of which two are
measured in dogs.

Taking the clinical canine protocol as administered (PMID 38662527: 20 mg/kg loading then
10 mg/kg maintenance, 160 doses in 42 dogs), the one-compartment steady-state trough at the
owned canine blood volume (PMID 2607738) and the owned 14-day half-life gives

=============  ==================  =====================  =============================
interval       trough at steady    K_D that just meets    measured 4.2 nM
=============  ==================  =====================  =============================
weekly         3258.7 nM           **5.4836 nM**          **meets, by 1.306x**
three-weekly    738.2 nM           **1.2423 nM**          fails, by 3.381x
=============  ==================  =====================  =============================

**The schedule decides, and both schedules have already been given to dogs** -- weekly in
cohorts 3 and 6 of PMID 38662527, three-weekly in cohorts 2, 4 and 5.

The decision then moves to the distribution volume, which is NOT owned
---------------------------------------------------------------------
At the measured affinity and the weekly interval the requirement is met for any distribution
volume below **64.48 mL/kg**, i.e. **1.306x plasma volume**. A therapeutic IgG usually
distributes into one to two times plasma volume, so the requirement sits exactly where the
unowned quantity lives. Sweeping it is therefore not optional, and the honest reading is that
**the question report 234 could not answer because an affinity was unmeasured is now a question
nobody can answer because a volume is unmeasured.** That is progress of one step, not a closure.

The dose lever is bounded and it is inside the administered range
-----------------------------------------------------------------
Because the requirement is linear in dose, the volume can be bought off:

====================  =================================
distribution volume   weekly maintenance dose required
====================  =================================
1.0x plasma            7.66 mg/kg
1.5x plasma           11.49 mg/kg
2.0x plasma           15.32 mg/kg
3.0x plasma           22.98 mg/kg
====================  =================================

Every figure lies inside the **5-30 mg/kg** range over which PMID 25764941 measured efficient
depletion in healthy beagles, and the top of it lies between the trial's 10 mg/kg maintenance
and its own 20 mg/kg loading dose. On the three-weekly interval the same table reads 33.8 to
101.4 mg/kg and leaves the measured range at once. **This is the first requirement in L6's
sequence whose entire plausible span is covered by doses that have been given to dogs.**

Why this still does not close anything
---------------------------------------
Four reasons, each recorded rather than argued around.

1. **The computation crosses two antibodies.** The affinity is 4E1-7-B_f's; the dose, schedule
   and half-life are 1E4-cIgGB's. That is report 208's molecule-class transfer and report 197's
   arm-class transfer in one expression. It bounds a requirement; it cannot meet one.
2. **Target-mediated disposition is not modelled.** A one-compartment model with a fixed
   half-life ignores the antigen sink, which in a B-cell-replete dog consumes antibody and
   lowers free concentration. The direction is unfavourable, so the arithmetic above is
   optimistic on that axis and is reported as a bound, not a prediction.
3. **The blockade side is now the weaker factor.** After this report the opsonin arm has a
   canine affinity, a canine dose, a canine schedule, a canine half-life and a canine
   pharmacodynamic readout. CV1-hIgG4 still has a murine dose into a murine volume and no
   canine pharmacokinetics at all -- report 233's unowned quantity. **The deficit has moved
   arms**, and the next measurement to take is named by that move, not by this one.
4. **``binding_stratum_served`` reads the clearance booleans.** Report 225 wired L6's deciding
   conjunct to ``cleared_intraventricularly`` and ``cleared_systemically`` deliberately. No
   delivery finding moves it, this one included.

``program_closure_summary()`` is read, never asserted. **L6 stays PARTIAL and the program stays
NOT DURABLE.**

Credit
------
The conjunctive-retention requirement, the occupancy ratio and the breakeven multiple are report
234's (:mod:`canine_onc.escape.l6_the_second_horn_rests_on_the_forbidden_model`); the forbidden
linear model and the saturating substitute are reports 129's and 233's; the canine blood volume
is report 224's (:mod:`canine_onc.escape.l6_perfusion_owned_arrival`, PMID 2607738); the
measured canine depletion timepoints are :mod:`canine_onc.escape.antibody_pharmacodynamics`'s.
Every value is read from its owner. The constants new here are the four canine measurements
PMIDs 40577406, 25764941 and 41742528 supply, and none of them existed in the repository before.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.antibody_pharmacodynamics import ANTIBODY_DEPLETION_TIMEPOINTS
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_perfusion_owned_arrival import CANINE_BLOOD_VOLUME_ML_PER_KG
from canine_onc.escape.l6_the_second_horn_rests_on_the_forbidden_model import (
    cd20_retention_at_multiple,
    the_breakeven_affinity_multiple,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ANTI_CANINE_CD20_CLONES",
    "CANINE_CD20_KD_NM",
    "CANINE_CD20_KD_SD_NM",
    "CANINE_CD20_MUTANT_KD_NM",
    "CANINE_HAEMATOCRIT_SPAN",
    "CANINE_HALF_LIFE_DAYS",
    "DISTRIBUTION_VOLUME_MULTIPLE_SPAN",
    "DOGS_DOSED",
    "DOSES_ADMINISTERED",
    "HEALTHY_DOG_DEPLETING_DOSE_SPAN_MG_PER_KG",
    "IGG_MOLECULAR_WEIGHT_DA",
    "LOADING_DOSE_MG_PER_KG",
    "MAINTENANCE_DOSE_MG_PER_KG",
    "MEASURED_CANINE_CD20_KD_SPAN_NM",
    "MEASURED_DOSING_INTERVALS_DAYS",
    "OBINUTUZUMAB_BIOSIMILAR_CANINE_CD20_KD_NM",
    "RITUXIMAB_CANINE_CD20_KD_IS_NOT_MEASURABLE",
    "TARGET_MEDIATED_DISPOSITION_IS_NOT_MODELLED",
    "THE_AFFINITY_WAS_MEASURED_AND_THE_SEARCH_READ_THE_WRONG_PAPER",
    "THE_COMPUTATION_CROSSES_TWO_ANTIBODIES",
    "THE_DEFICIT_HAS_MOVED_TO_THE_BLOCKADE_ARM",
    "THE_FIELD_NAMES_THIS_COMBINATION_INDEPENDENTLY",
    "AffinityRequirement",
    "a_second_canine_opsonin_lineage_has_a_finite_median",
    "breakeven_distribution_volume_ml_per_kg",
    "canine_plasma_volume_ml_per_kg",
    "decide_opsonin_affinity",
    "elimination_rate_per_day",
    "monte_carlo_the_unowned_inputs",
    "opsonin_affinity_claim",
    "refutations_carry_no_provenance",
    "required_affinity_nm",
    "required_maintenance_dose_mg_per_kg",
    "steady_state_peak_nm",
    "steady_state_trough_nm",
    "sweep_the_measured_affinity_span",
    "the_affinity_requirement",
    "the_arm_class_taxonomy_is_five_and_one_is_priced",
    "the_deficit_has_moved_to_the_blockade_arm",
    "the_dose_requirement_lies_inside_the_administered_span",
    "the_reference_occupancy_is_measured_not_modelled",
    "two_of_l6s_three_grounds_are_one_ground",
    "what_the_measured_affinity_does_not_establish",
]


# ---------------------------------------------------------------------------
# Measured canine inputs. Every number carries its PMID; none is invented.
# ---------------------------------------------------------------------------

#: PMID 40577406: the dissociation constant of the defucosylated rat-canine chimeric
#: anti-canine CD20 antibody 4E1-7-B_f against canine CD20, determined by flow cytometry over a
#: four-fold serial dilution from 40 to 0.04 ug/mL on NRK cells overexpressing canine CD20.
#: Reported as 4.2 +/- 2.6 x 10^-9 M. **This is a canine measurement against the canine antigen**
#: -- but of a DIFFERENT clone from the arm the ledger prices, which is report 208's
#: molecule-class transfer and is declared as such wherever it is spent.
CANINE_CD20_KD_NM: float = 4.2

#: The standard deviation the same source reports for the same constant.
CANINE_CD20_KD_SD_NM: float = 2.6

#: PMID 40577406, same assay: an obinutuzumab biosimilar against canine CD20.
OBINUTUZUMAB_BIOSIMILAR_CANINE_CD20_KD_NM: float = 17.42

#: PMID 40577406: "the K_D of rituximab was not measurable". The package has carried the
#: categorical claim that rituximab does not bind canine CD20 since the lymphoma ledger was
#: written; this is the assay that says why no constant can be given for it.
RITUXIMAB_CANINE_CD20_KD_IS_NOT_MEASURABLE: str = (
    "PMID 40577406 measured rituximab against canine CD20 in the same flow-cytometric assay and "
    "reports that its K_D 'could not be calculated' because the binding is too weak; rituximab "
    "bound canine CD20 overexpressed on NRK cells but not canine CD21+ B cells from three "
    "healthy beagles. That is the mechanistic content of the repository's standing categorical "
    "claim, and it is a measurement rather than an assertion."
)

#: The span of measured K_D values against WILD-TYPE canine CD20 for an antibody that is a
#: therapeutic candidate in dogs. The engineered canine CD20 mutants below are NOT in this span:
#: they are variants substituted toward human CD20 and are not the target of a canine therapy.
MEASURED_CANINE_CD20_KD_SPAN_NM: tuple[float, float] = (
    CANINE_CD20_KD_NM,
    OBINUTUZUMAB_BIOSIMILAR_CANINE_CD20_KD_NM,
)

#: PMID 40577406's epitope panel: 4E1-7-B_f against canine CD20 carrying substitutions toward
#: human CD20. M1 abolished binding (no constant reported). Recorded because it shows the assay
#: resolves affinity differences of a few fold, which is the resolution this report's threshold
#: needs -- not because any of these is a therapeutic target.
CANINE_CD20_MUTANT_KD_NM: dict[str, float] = {
    "cCD20-M2 (F149L, E152S)": 6.6,
    "cCD20-M3 (L156F, K158R, P160H, M161T)": 28.3,
    "cCD20-M4 (V164I, D165N, H167Y, D170E)": 48.6,
    "cCD20-M5 (L180P, I182T, G186Y, R189Q)": 16.3,
}

#: PMID 38662527: the loading dose actually administered, intravenously over 90 minutes.
LOADING_DOSE_MG_PER_KG: float = 20.0

#: PMID 38662527: every subsequent dose.
MAINTENANCE_DOSE_MG_PER_KG: float = 10.0

#: PMID 25764941, quoted by PMID 38662527 as the basis for its own dose: "efficient depletion at
#: 5-30 mg/kg" in healthy beagle dogs.
HEALTHY_DOG_DEPLETING_DOSE_SPAN_MG_PER_KG: tuple[float, float] = (5.0, 30.0)

#: PMID 38662527's two administered intervals: weekly (cohorts 3 and 6) and three-weekly
#: (cohorts 2, 4 and 5). Both are measured protocols, not proposals.
MEASURED_DOSING_INTERVALS_DAYS: tuple[float, float] = (7.0, 21.0)

#: PMID 25764941: "The in vivo half-life of 1E4-cIgGB in a healthy dog was ~14 days."
#: Report 233 recorded that daily dosing would help the blockade arm and that its half-life was
#: unowned, so the direction was named and not banked. For the OPSONIN arm it is owned, in a dog.
CANINE_HALF_LIFE_DAYS: float = 14.0

#: PMID 38662527: the safety denominator, recorded because a dose lever is only usable if the
#: dose has been tolerated. 160 doses, median 4 per dog (range 1-6), one hypersensitivity event.
DOSES_ADMINISTERED: int = 160
DOGS_DOSED: int = 42

#: Molecular weight of a chimeric IgG. **ASSUMED** at the standard value and swept; the
#: requirement is linear in it, so the sensitivity is small and is reported rather than hidden.
IGG_MOLECULAR_WEIGHT_DA: float = 150_000.0

#: Canine packed cell volume reference span, used to convert the owned BLOOD volume into a
#: plasma volume. **ASSUMED** across the usual canine reference interval and swept.
CANINE_HAEMATOCRIT_SPAN: tuple[float, float] = (0.37, 0.55)

#: Distribution volume of a therapeutic IgG as a multiple of plasma volume. **ASSUMED** and
#: swept; 3x is adversarial. This is the quantity that decides, and it is the one nobody has
#: measured for a caninised IgG.
DISTRIBUTION_VOLUME_MULTIPLE_SPAN: tuple[float, float] = (1.0, 3.0)

#: PMID 40577406's own count of the field, quoted because AGENTS.md permits a completeness claim
#: only against a NAMED external taxonomy: "only five anti-canine CD20 antibodies have been
#: reported in the literature: clones 1E4, 6C8, NCD1.2, 3N1, and our 4E1-7-B_f."
ANTI_CANINE_CD20_CLONES: tuple[str, ...] = ("1E4", "6C8", "NCD1.2", "3N1", "4E1-7-B_f")

THE_AFFINITY_WAS_MEASURED_AND_THE_SEARCH_READ_THE_WRONG_PAPER: str = (
    "Report 234 swept the CD20 concentration-to-K_D multiple over 10 to 1e5 and wrote that the "
    "affinity 'is given only in a supplementary panel. No number is taken and the multiple is "
    "swept.' It was looking in PMID 27856424, the CD47 paper. A canine anti-CD20 K_D against "
    "the canine antigen is published as a primary result in PMID 40577406 (4.2 +/- 2.6 nM) with "
    "a second antibody measured in the same assay (17.42 +/- 1.76 nM). The swept span was not a "
    "bound on an unmeasurable quantity; it was a bound on an unread one."
)

THE_COMPUTATION_CROSSES_TWO_ANTIBODIES: str = (
    "The affinity is 4E1-7-B_f's (PMID 40577406) and the dose, interval, half-life and "
    "pharmacodynamic readout are 1E4-cIgGB's (PMIDs 25764941, 38662527). Both are caninised "
    "anti-CD20 antibodies against the same antigen in the same species, and 4E1-7-B_f is the "
    "stronger depleter of the two in healthy beagles, so the transfer runs toward "
    "OVERSTATEMENT of the 1E4 arm. That is report 208's molecule-class transfer crossed with "
    "report 197's arm-class transfer, it is declared here rather than absorbed, and it is the "
    "first reason this report states a bounded requirement and closes nothing."
)

TARGET_MEDIATED_DISPOSITION_IS_NOT_MODELLED: str = (
    "The exposure model is one-compartment with a fixed 14-day half-life. A CD20 antibody in a "
    "B-cell-replete dog is consumed by its own antigen sink, which lowers free antibody below "
    "what this model gives, most strongly at the first dose. PMID 38662527 shows the sink is "
    "largely spent by day 21 (CD21+ at 0.01 of baseline), so the error shrinks over a course, "
    "but its direction is unfavourable throughout. Every figure here is therefore an upper "
    "bound on exposure and a lower bound on the affinity that would be needed."
)

THE_DEFICIT_HAS_MOVED_TO_THE_BLOCKADE_ARM: str = (
    "Before this report the pair's weaker factor was the opsonin: an unowned affinity swept over "
    "four orders of magnitude. After it the opsonin has a canine K_D, a canine dose, two canine "
    "intervals, a canine half-life, a canine depletion trajectory and a 160-dose safety "
    "denominator, while CV1-hIgG4 still has a murine dose into an assumed murine volume and no "
    "canine pharmacokinetics of any kind -- the quantity report 233 named and did not own. The "
    "conjunction's binding term is now the BLOCKADE side. The next measurement to take is a "
    "canine exposure for CV1-hIgG4, and that is a different act from this one."
)

THE_FIELD_NAMES_THIS_COMBINATION_INDEPENDENTLY: str = (
    "PMID 40577406's discussion, written about canine anti-CD20 therapy and not about this "
    "programme, states that 'CD47-mediated resistance to phagocytosis may impair efficacy' and "
    "that 'combination therapies with CD47 or immune checkpoint inhibitors may enhance its "
    "clinical applicability.' The pair L6 prices is named by the canine anti-CD20 field on its "
    "own grounds. That is corroboration of the combination's rationale and nothing more: it "
    "supplies no rate, no compartment and no canine experiment."
)


# ---------------------------------------------------------------------------
# Exposure. A one-compartment steady state, stated as the model it is.
# ---------------------------------------------------------------------------


def canine_plasma_volume_ml_per_kg(haematocrit: float = 0.45) -> float:
    """Plasma volume from the owned canine BLOOD volume and a packed cell volume.

    The blood volume is measured (PMID 2607738, read from
    :mod:`canine_onc.escape.l6_perfusion_owned_arrival`); the haematocrit is assumed across the
    canine reference interval and swept. A higher haematocrit means a smaller plasma volume and
    therefore a higher concentration, so the conservative corner is the LOW haematocrit.
    """
    if not 0.0 < haematocrit < 1.0:
        raise ValueError("haematocrit is a fraction and must lie in (0, 1)")
    return CANINE_BLOOD_VOLUME_ML_PER_KG * (1.0 - haematocrit)


def elimination_rate_per_day() -> float:
    """First-order elimination implied by the measured canine half-life."""
    return math.log(2.0) / CANINE_HALF_LIFE_DAYS


def steady_state_peak_nm(
    *,
    dose_mg_per_kg: float = MAINTENANCE_DOSE_MG_PER_KG,
    interval_days: float = 7.0,
    distribution_volume_ml_per_kg: float | None = None,
    molecular_weight_da: float = IGG_MOLECULAR_WEIGHT_DA,
) -> float:
    """Steady-state peak concentration, in nM, for a repeated intravenous dose."""
    return _steady_state_nm(
        dose_mg_per_kg=dose_mg_per_kg,
        interval_days=interval_days,
        distribution_volume_ml_per_kg=distribution_volume_ml_per_kg,
        molecular_weight_da=molecular_weight_da,
        at_trough=False,
    )


def steady_state_trough_nm(
    *,
    dose_mg_per_kg: float = MAINTENANCE_DOSE_MG_PER_KG,
    interval_days: float = 7.0,
    distribution_volume_ml_per_kg: float | None = None,
    molecular_weight_da: float = IGG_MOLECULAR_WEIGHT_DA,
) -> float:
    """Steady-state trough concentration, in nM.

    The TROUGH is what the requirement is tested against, because a route is closed only if the
    arm holds the bar continuously rather than at its best moment. Using the peak would be the
    same error as pricing a kill rate at a C_max.
    """
    return _steady_state_nm(
        dose_mg_per_kg=dose_mg_per_kg,
        interval_days=interval_days,
        distribution_volume_ml_per_kg=distribution_volume_ml_per_kg,
        molecular_weight_da=molecular_weight_da,
        at_trough=True,
    )


def _steady_state_nm(
    *,
    dose_mg_per_kg: float,
    interval_days: float,
    distribution_volume_ml_per_kg: float | None,
    molecular_weight_da: float,
    at_trough: bool,
) -> float:
    if dose_mg_per_kg <= 0.0:
        raise ValueError("a dose must be positive")
    if interval_days <= 0.0:
        raise ValueError("a dosing interval must be positive")
    if molecular_weight_da <= 0.0:
        raise ValueError("a molecular weight must be positive")
    volume = (
        canine_plasma_volume_ml_per_kg()
        if distribution_volume_ml_per_kg is None
        else distribution_volume_ml_per_kg
    )
    if volume <= 0.0:
        raise ValueError("a distribution volume must be positive")
    decay = math.exp(-elimination_rate_per_day() * interval_days)
    accumulation = (decay if at_trough else 1.0) / (1.0 - decay)
    # mg/kg -> ug/mL over mL/kg, then ug/mL -> nM through the molar mass
    per_dose_ug_per_ml = dose_mg_per_kg * 1000.0 / volume
    return per_dose_ug_per_ml * accumulation * 1.0e6 / molecular_weight_da


# ---------------------------------------------------------------------------
# The requirement, now expressed as an affinity rather than as a free multiple
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class AffinityRequirement:
    """The K_D at which the CD20 factor of report 234's conjunction is exactly met."""

    interval_days: float
    trough_nm: float
    required_multiple: float
    required_kd_nm: float
    measured_kd_nm: float

    def __post_init__(self) -> None:
        if self.interval_days <= 0.0:
            raise ValueError("a dosing interval must be positive")
        for name in ("trough_nm", "required_multiple", "required_kd_nm", "measured_kd_nm"):
            if getattr(self, name) <= 0.0:
                raise ValueError(f"{name} must be positive")

    @property
    def meets_the_requirement(self) -> bool:
        """A SMALLER K_D is a tighter binder, so the measured value must not exceed the bound."""
        return self.measured_kd_nm <= self.required_kd_nm

    @property
    def fold(self) -> float:
        """Margin above 1 when met, shortfall below 1 when not."""
        return self.required_kd_nm / self.measured_kd_nm


def required_affinity_nm(
    interval_days: float = 7.0,
    *,
    dose_mg_per_kg: float = MAINTENANCE_DOSE_MG_PER_KG,
    distribution_volume_ml_per_kg: float | None = None,
    molecular_weight_da: float = IGG_MOLECULAR_WEIGHT_DA,
) -> float:
    """The K_D that exactly meets report 234's CD20 retention at this exposure."""
    trough = steady_state_trough_nm(
        dose_mg_per_kg=dose_mg_per_kg,
        interval_days=interval_days,
        distribution_volume_ml_per_kg=distribution_volume_ml_per_kg,
        molecular_weight_da=molecular_weight_da,
    )
    return trough / float(the_breakeven_affinity_multiple()["breakeven_concentration_over_kd"])


def the_affinity_requirement(interval_days: float = 7.0) -> AffinityRequirement:
    """The requirement at one measured canine interval, against the measured canine constant."""
    breakeven = the_breakeven_affinity_multiple()
    return AffinityRequirement(
        interval_days=interval_days,
        trough_nm=steady_state_trough_nm(interval_days=interval_days),
        required_multiple=float(breakeven["breakeven_concentration_over_kd"]),
        required_kd_nm=required_affinity_nm(interval_days),
        measured_kd_nm=CANINE_CD20_KD_NM,
    )


def breakeven_distribution_volume_ml_per_kg(interval_days: float = 7.0) -> float:
    """The largest distribution volume at which the measured affinity still meets it."""
    reference = canine_plasma_volume_ml_per_kg()
    return reference * required_affinity_nm(interval_days) / CANINE_CD20_KD_NM


def required_maintenance_dose_mg_per_kg(
    interval_days: float = 7.0, *, distribution_volume_multiple: float = 1.0
) -> float:
    """The maintenance dose the measured affinity needs at a given distribution volume."""
    if distribution_volume_multiple <= 0.0:
        raise ValueError("a distribution-volume multiple must be positive")
    volume = canine_plasma_volume_ml_per_kg() * distribution_volume_multiple
    threshold = required_affinity_nm(
        interval_days,
        dose_mg_per_kg=MAINTENANCE_DOSE_MG_PER_KG,
        distribution_volume_ml_per_kg=volume,
    )
    return MAINTENANCE_DOSE_MG_PER_KG * CANINE_CD20_KD_NM / threshold


def the_dose_requirement_lies_inside_the_administered_span() -> dict[str, object]:
    """Table the dose lever against the dose range that has actually been given to dogs."""
    lo_dose, hi_dose = HEALTHY_DOG_DEPLETING_DOSE_SPAN_MG_PER_KG
    lo_mult, hi_mult = DISTRIBUTION_VOLUME_MULTIPLE_SPAN
    rows: dict[str, dict[str, object]] = {}
    inside = {7.0: True, 21.0: True}
    for interval in MEASURED_DOSING_INTERVALS_DAYS:
        for multiple in (1.0, 1.5, 2.0, 3.0):
            dose = required_maintenance_dose_mg_per_kg(
                interval, distribution_volume_multiple=multiple
            )
            ok = lo_dose <= dose <= hi_dose
            rows[f"interval {interval:.0f} d, V_d {multiple:.1f}x plasma"] = {
                "required_maintenance_mg_per_kg": round(dose, 3),
                "inside_the_measured_depleting_span": ok,
            }
            if lo_mult <= multiple <= hi_mult and not ok:
                inside[interval] = False
    return {
        "rows": rows,
        "administered_loading_mg_per_kg": LOADING_DOSE_MG_PER_KG,
        "administered_maintenance_mg_per_kg": MAINTENANCE_DOSE_MG_PER_KG,
        "measured_depleting_span_mg_per_kg": HEALTHY_DOG_DEPLETING_DOSE_SPAN_MG_PER_KG,
        "weekly_requirement_inside_the_span_across_the_volume_sweep": inside[7.0],
        "three_weekly_requirement_inside_the_span_across_the_volume_sweep": inside[21.0],
        "doses_administered": DOSES_ADMINISTERED,
        "dogs_dosed": DOGS_DOSED,
        "reading": (
            "on the weekly interval the dose the requirement needs stays inside the span over "
            "which depletion was measured in healthy beagles, across the whole plausible "
            "distribution volume; on the three-weekly interval it leaves that span at once"
        ),
        "this_is_a_requirement_not_a_closure": True,
    }


# ---------------------------------------------------------------------------
# Sweeps. The measured span replaces report 234's invented one.
# ---------------------------------------------------------------------------


def sweep_the_measured_affinity_span(
    interval_days: float = 7.0, *, n: int = 2000, seed: int = 0
) -> RobustnessResult:
    """Sweep K_D across the span of affinities MEASURED against wild-type canine CD20.

    Report 234 swept a concentration-to-K_D multiple over 10 to 1e5, a span with no empirical
    endpoint. Both endpoints here are measured in the canine system by one assay. The span is
    harsher than report 234's, because most of it sits above the threshold -- which is the point:
    the arbitrary span was flattering.
    """
    threshold = required_affinity_nm(interval_days)
    lo, hi = MEASURED_CANINE_CD20_KD_SPAN_NM
    return sweep(
        f"canine anti-CD20 K_D (nM) at a {interval_days:.0f}-day interval",
        lo,
        hi,
        lambda kd: kd <= threshold,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "that an affinity measured for 4E1-7-B_f transfers to the 1E4-cIgGB arm the "
                "ledger prices -- report 208's molecule-class transfer, declared not absorbed"
            ),
            (
                "that a one-compartment model with a fixed half-life bounds free antibody; the "
                "antigen sink is not modelled and its direction is unfavourable"
            ),
            (
                "that the distribution volume is plasma volume; it is the unowned quantity and "
                "monte_carlo_the_unowned_inputs varies it"
            ),
        ),
    )


def monte_carlo_the_unowned_inputs(
    interval_days: float = 7.0, *, draws: int = 20_000, seed: int = 20261221
) -> dict[str, object]:
    """Vary every input that is not measured, and report the fraction that meets it.

    Four inputs vary: the affinity over its measured canine span, the haematocrit over the canine
    reference interval, the distribution volume over one to three times plasma, and the molecular
    weight over a narrow band. Only the first has measured endpoints; the rest are assumed, so
    the output is a sensitivity statement and not a probability of anything.
    """
    if draws <= 0:
        raise ValueError("a Monte Carlo needs at least one draw")
    rng = random.Random(seed)
    lo_kd, hi_kd = MEASURED_CANINE_CD20_KD_SPAN_NM
    lo_hct, hi_hct = CANINE_HAEMATOCRIT_SPAN
    lo_mult, hi_mult = DISTRIBUTION_VOLUME_MULTIPLE_SPAN
    required = cd20_retention_at_multiple(
        float(the_breakeven_affinity_multiple()["breakeven_concentration_over_kd"])
    )
    met = 0
    met_at_measured_affinity = 0
    for _ in range(draws):
        kd = math.exp(rng.uniform(math.log(lo_kd), math.log(hi_kd)))
        volume = canine_plasma_volume_ml_per_kg(rng.uniform(lo_hct, hi_hct)) * rng.uniform(
            lo_mult, hi_mult
        )
        weight = rng.uniform(145_000.0, 155_000.0)
        trough = steady_state_trough_nm(
            interval_days=interval_days,
            distribution_volume_ml_per_kg=volume,
            molecular_weight_da=weight,
        )
        if cd20_retention_at_multiple(trough / kd) >= required - 1.0e-12:
            met += 1
        if cd20_retention_at_multiple(trough / CANINE_CD20_KD_NM) >= required - 1.0e-12:
            met_at_measured_affinity += 1
    return {
        "interval_days": interval_days,
        "draws": draws,
        "met_fraction_over_the_measured_affinity_span": met / draws,
        "met_fraction_at_the_single_measured_affinity": met_at_measured_affinity / draws,
        "required_cd20_retention": required,
        "what_decides": (
            "the distribution volume. At plasma volume the measured affinity meets the "
            "requirement on the weekly interval by 1.31x, and that margin is spent by a "
            "distribution volume 1.31x plasma -- which is inside the range a therapeutic IgG "
            "ordinarily occupies and which no canine measurement pins down for this molecule"
        ),
        "the_assumed_inputs": (
            "haematocrit span, distribution-volume multiple and molecular weight are ASSUMED; "
            "only the affinity span has measured endpoints"
        ),
        "this_is_a_sensitivity_not_a_probability": True,
    }


# ---------------------------------------------------------------------------
# What the measured depletion already settles, and what it does not
# ---------------------------------------------------------------------------


def the_reference_occupancy_is_measured_not_modelled() -> dict[str, object]:
    """The denominator of the retention ratio is a canine measurement, not an assumption.

    Report 233 had to argue that reference occupancy was near unity as a *consequence* of its
    arithmetic. For the opsonin arm it is read off a canine trial: circulating CD21+ B cells fall
    to 0.04 of baseline at day 7 and 0.01 at day 21 in 42 dogs, which a sub-saturating occupancy
    cannot produce. The ratio's denominator is therefore not a modelled quantity on this arm.
    """
    timepoints = dict(ANTIBODY_DEPLETION_TIMEPOINTS)
    return {
        "measured_depletion_timepoints": ANTIBODY_DEPLETION_TIMEPOINTS,
        "fraction_of_baseline_at_day_21": timepoints[21.0],
        "source": "PMID 38662527, 42 dogs with untreated B-cell lymphoma",
        "what_it_settles": (
            "the reference-compartment occupancy of the opsonin arm at the administered dose is "
            "effectively saturating in the target species"
        ),
        "what_it_does_not_settle": (
            "the occupancy at the binding stratum. Peripheral blood is the compartment the arm "
            "is easiest in; the endoneurium is the compartment L6 is about, and report 226's "
            "partition puts no measurement there"
        ),
        "owner_of_the_timepoints": "canine_onc.escape.antibody_pharmacodynamics",
    }


def the_arm_class_taxonomy_is_five_and_one_is_priced() -> dict[str, object]:
    """Completeness against a NAMED external taxonomy, as AGENTS.md requires."""
    return {
        "named_external_taxonomy": (
            "PMID 40577406: 'only five anti-canine CD20 antibodies have been reported in the "
            "literature: clones 1E4, 6C8, NCD1.2, 3N1, and our 4E1-7-B_f'"
        ),
        "clones": ANTI_CANINE_CD20_CLONES,
        "n_clones": len(ANTI_CANINE_CD20_CLONES),
        "priced_in_this_repository": ("1E4",),
        "functionally_characterised_per_the_source": ("1E4", "6C8", "4E1-7-B_f"),
        "reported_to_have_adcp_activity": ("1E4", "6C8"),
        "why_adcp_is_the_relevant_function": (
            "L6's pair needs the antibody as an OPSONIN for a resident phagocyte, so "
            "antibody-dependent cellular PHAGOCYTOSIS is the function the arm is spent for. The "
            "source reports ADCP for 1E4 and 6C8 and emphasises ADCC for 4E1-7-B_f, so the clone "
            "the ledger prices is one of the two with the function the route needs"
        ),
        "the_affinity_used_here_is_from_a_clone_the_ledger_does_not_price": True,
        "unpriced": tuple(c for c in ANTI_CANINE_CD20_CLONES if c != "1E4"),
    }


def a_second_canine_opsonin_lineage_has_a_finite_median() -> dict[str, object]:
    """A negative result, recorded as a first-class output (AGENTS.md).

    The second canine anti-CD20 lineage has reached a clinical trial, and its endpoints are
    FINITE medians. Under report 034's first result a finite median is positive evidence of an
    open route -- for the regimen that produced it, which report 205's regimen-class rule holds
    is the only thing it speaks about.
    """
    return {
        "source": "PMID 41742528, 13 client-owned dogs, high-grade B-cell lymphoma",
        "regimen": "4E1-7-B_f plus CHOP, open-label single-arm single-centre",
        "complete_response_rate": "13/13, median time to complete response 3 weeks",
        "median_progression_free_survival_days": 340.0,
        "median_overall_survival_days": 458.0,
        "one_year_survival": 0.692,
        "two_year_survival": 0.389,
        "censored": False,
        "report_034_result_1": (
            "a reported finite median is positive evidence of an open route, so this REFUTES the "
            "regimen it was measured on"
        ),
        "what_it_refutes": (
            "a systemic opsonin-plus-CHOP regimen in dogs with multicentric disease. The "
            "programme already prices that backbone as sub-bar, so the refutation confirms an "
            "existing reading rather than overturning one"
        ),
        "what_it_does_not_refute": (
            "the in-compartment pair L6 prices, which is a different regimen under report 205's "
            "rule -- blockade plus opsonin, not opsonin plus cytotoxic chemotherapy. The trial "
            "contains no CD47 arm and measures no compartment"
        ),
        "recorded_because": "a negative result is an output, and this one arrived with the "
        "affinity that helps",
    }


# ---------------------------------------------------------------------------
# Two audit findings this report could not avoid noticing
# ---------------------------------------------------------------------------


def two_of_l6s_three_grounds_are_one_ground() -> dict[str, object]:
    """Report 233 listed three places L6's refusal properly rests. Two cite one experiment.

    ``THE_DEFICIT_IS_A_SURFACE_SIGNAL`` and ``ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY`` are both
    PMID 30602457. The first states the mechanism -- blockade releases a brake and supplies no
    accelerator -- and the second is that mechanism's survival readout, in the paper's own words
    "the modest efficacy of anti-CD47 treatment **alone**". They are not two independent grounds;
    they are one finding and its consequence, and the conjunction counted them twice.
    """
    return {
        "grounds_as_report_233_listed_them": 3,
        "distinct_experiments_behind_them": 2,
        "shared_pmid": "30602457",
        "the_mechanism": "CD47 blockade releases a brake and supplies no prophagocytic accelerator",
        "the_readout": "every animal in every arm reached morbidity; no censored survivor",
        "the_papers_own_scope": "'anti-CD47 treatment alone'",
        "so_the_second_ground_refuses": "blockade MONOTHERAPY in the compartment",
        "what_the_programme_now_proposes": (
            "the pair -- blockade plus opsonin -- which report 234 identified and this report "
            "prices one factor of"
        ),
        "is_the_withdrawal_of_a_refusal_a_closure": False,
        "why_not": (
            "the absence of a refutation is not a closure. Removing a ground does not supply "
            "evidence; it removes a reason, and L6's remaining ground is architectural"
        ),
        "the_remaining_ground": (
            "binding_stratum_served reads SubCompartment's CLEARANCE booleans, which report 225 "
            "wired deliberately. No delivery finding moves it"
        ),
    }


def refutations_carry_no_provenance() -> dict[str, object]:
    """Why a cross-compartment, cross-species refusal survived 113 reports unexamined.

    ``Provenance.__post_init__`` refuses a TRANSFERRED claim that does not state which way the
    transfer pushes the quantity. ``ClosureConjunct`` has five fields -- name, statement, met,
    evidence, what_would_meet_it -- and not one of them can hold a grade. So the machinery that
    polices what CLOSES a route has no counterpart for what REFUSES one, and a refusal enters as
    prose. A structural census, not an opinion: the type has no field, so the count is total.
    """
    from canine_onc.escape.lymphoma_closure_program import ClosureConjunct

    fields = tuple(ClosureConjunct.__dataclass_fields__)
    provenance_fields = tuple(
        name for name in fields if name in {"grade", "provenance", "source", "transfer_direction"}
    )
    return {
        "closure_conjunct_fields": fields,
        "fields_that_can_hold_a_grade": provenance_fields,
        "n_fields_that_can_hold_a_grade": len(provenance_fields),
        "what_provenance_enforces_on_a_closing_claim": (
            "a TRANSFERRED claim must state the transfer direction -- what differs and which way "
            "it pushes the quantity -- or __post_init__ raises"
        ),
        "what_it_enforces_on_a_refusal": "nothing; there is no Provenance on a refusal",
        "the_instance": (
            "ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY is a murine host carrying a human tumour in "
            "brain parenchyma, read against a canine peripheral nerve. Had it been a Claim, the "
            "type would have required it to say which way that crossing pushes the quantity"
        ),
        "defect_class": "ungraded refutation",
        "detector_named_and_not_built": (
            "a refutation-provenance census: for each unmet conjunct, whether its evidence is "
            "traceable to a graded Claim. Report 222 named the comparison; the field that would "
            "make it answerable does not exist yet"
        ),
        "this_report_does_not_patch_the_type": (
            "adding a field to ClosureConjunct would touch every route's conjuncts in every "
            "universe. It is named here and left to a deliberate act"
        ),
    }


def the_deficit_has_moved_to_the_blockade_arm() -> dict[str, object]:
    """Which factor of the pair is now the weaker one, with the evidence for each side."""
    return {
        "statement": THE_DEFICIT_HAS_MOVED_TO_THE_BLOCKADE_ARM,
        "opsonin_side": {
            "affinity_nm": CANINE_CD20_KD_NM,
            "affinity_species": "dog",
            "affinity_source": "PMID 40577406",
            "dose_mg_per_kg": (LOADING_DOSE_MG_PER_KG, MAINTENANCE_DOSE_MG_PER_KG),
            "intervals_days": MEASURED_DOSING_INTERVALS_DAYS,
            "half_life_days": CANINE_HALF_LIFE_DAYS,
            "pharmacodynamic_readout": "CD21+ to 0.01 of baseline at day 21, 42 dogs",
            "safety_denominator_doses": DOSES_ADMINISTERED,
            "canine_exposure_owned": True,
        },
        "blockade_side": {
            "affinity_nm": 2.92,
            "affinity_species": "dog",
            "affinity_source": "PMID 27856424, owned by l6_measured_blockade_constant",
            "dose_ug_per_day": 250.0,
            "dose_species": "mouse",
            "distribution_volume": "assumed, swept 1-5 mL in report 233",
            "canine_exposure_owned": False,
        },
        "the_binding_term": "blockade exposure in a dog",
        "the_next_measurement": "a canine pharmacokinetic profile for CV1-hIgG4",
        "report_233_named_it_and_did_not_own_it": True,
    }


# ---------------------------------------------------------------------------
# Claim and decision
# ---------------------------------------------------------------------------


def opsonin_affinity_claim() -> Claim:
    """The claim this report adds. Scoped to the opsonin factor's exposure, not to the route."""
    weekly = the_affinity_requirement(7.0)
    three_weekly = the_affinity_requirement(21.0)
    return Claim(
        name="l6_opsonin_affinity_requirement_is_measured_and_schedule_decides",
        statement=(
            "The CD20 factor of L6's conjunctive retention requires a dissociation constant of "
            f"{weekly.required_kd_nm:.4f} nM on the weekly canine interval and "
            f"{three_weekly.required_kd_nm:.4f} nM on the three-weekly one, at the administered "
            f"{MAINTENANCE_DOSE_MG_PER_KG:.0f} mg/kg maintenance dose, the measured 14-day "
            "canine half-life and plasma-volume distribution. The measured canine anti-CD20 "
            f"constant is {CANINE_CD20_KD_NM} nM, which meets the weekly requirement by "
            f"{weekly.fold:.3f}x and misses the three-weekly one by {1.0 / three_weekly.fold:.3f}x. "
            "The requirement is met for any distribution volume below "
            f"{breakeven_distribution_volume_ml_per_kg(7.0):.2f} mL/kg, and the dose that meets "
            "it across the whole plausible distribution volume lies inside the 5-30 mg/kg span "
            "over which depletion was measured in healthy beagles."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID:40577406 + PMID:25764941 + PMID:38662527 + PMID:2607738",
            note=(
                "Canine antigen, canine species, canine dose, canine interval, canine half-life "
                "and canine blood volume. The affinity is a different anti-canine CD20 clone "
                "from the one the ledger prices, and the exposure model omits the antigen sink."
            ),
            transfer_direction=(
                "molecule-class within species: 4E1-7-B_f's canine CD20 K_D applied to the "
                "1E4-cIgGB arm. 4E1-7-B_f is the stronger depleter of the two in healthy "
                "beagles, so the transfer OVERSTATES the priced arm. Target-mediated "
                "disposition is unmodelled, which also overstates free antibody. Both errors "
                "run the same way, so the requirement stated here is a LOWER bound on the "
                "affinity the priced arm would need."
            ),
            transferred_value=CANINE_CD20_KD_NM,
            transferred_from=(
                "4E1-7-B_f, defucosylated rat-canine chimeric anti-canine CD20, flow-cytometric "
                "K_D against canine CD20 on NRK/cCD20-FL cells (PMID 40577406)"
            ),
            stipulated_inputs=(
                "a standard 150 kDa IgG molar mass, swept over 145-155 kDa",
                "a canine haematocrit of 0.37-0.55, swept, to convert blood volume to plasma",
                "a distribution volume of one to three times plasma volume, swept",
                "one-compartment first-order disposition with no antigen sink",
            ),
        ),
        load_bearing=False,
        tags=("l6", "opsonin", "occupancy", "schedule", "requirement_not_closure"),
    )


def decide_opsonin_affinity() -> dict[str, object]:
    """Decide the CD20 factor on measured inputs. It is a requirement, not a route decision."""
    weekly = the_affinity_requirement(7.0)
    three_weekly = the_affinity_requirement(21.0)
    return {
        "weekly": {
            "trough_nm": weekly.trough_nm,
            "required_kd_nm": weekly.required_kd_nm,
            "measured_kd_nm": weekly.measured_kd_nm,
            "meets": weekly.meets_the_requirement,
            "fold": weekly.fold,
            "breakeven_distribution_volume_ml_per_kg": breakeven_distribution_volume_ml_per_kg(7.0),
        },
        "three_weekly": {
            "trough_nm": three_weekly.trough_nm,
            "required_kd_nm": three_weekly.required_kd_nm,
            "measured_kd_nm": three_weekly.measured_kd_nm,
            "meets": three_weekly.meets_the_requirement,
            "fold": three_weekly.fold,
        },
        "both_intervals_have_been_administered_to_dogs": True,
        "sweep_weekly": sweep_the_measured_affinity_span(7.0).verdict.name,
        "sweep_three_weekly": sweep_the_measured_affinity_span(21.0).verdict.name,
        "the_route_decision_is_unchanged": "PARTIAL",
        "why": (
            "L6's deciding conjunct is binding_stratum_served, which report 225 wired to the "
            "SubCompartment clearance booleans. An exposure result does not reach it, and the "
            "blockade factor of the same conjunction still has no canine exposure at all"
        ),
        "closes_l6": False,
    }


def what_the_measured_affinity_does_not_establish() -> tuple[str, ...]:
    """The limits, stated as limits (AGENTS.md)."""
    return (
        (
            "It does not establish the affinity of the clone the ledger prices. 1E4-cIgGB's own "
            "constant is in PMID 25764941's flow-cytometric ranking and is not in the "
            "retrievable text; this report spends 4E1-7-B_f's and declares the transfer."
        ),
        (
            "It does not establish the distribution volume, which decides. At plasma volume the "
            "weekly margin is 1.306x and it is spent by a volume 1.306x plasma -- inside the "
            "range a therapeutic IgG ordinarily occupies."
        ),
        (
            "It does not model the antigen sink. A CD20 antibody is consumed by its target, most "
            "strongly at the first dose, so every exposure here is an upper bound."
        ),
        (
            "It does not measure occupancy in the endoneurium. It computes what occupancy the "
            "reach coefficient implies, and the reach coefficient itself is report 232's "
            "cns_access = 0.002, which no canine experiment in the binding stratum supports."
        ),
        (
            "It does not supply a kill rate. An opsonin's contribution to this pair is a surface "
            "signal for a resident phagocyte, and the rate that signal produces in the "
            "endoneurium is report 133's quantity that exists in no species."
        ),
        (
            "It does not close L6, promote any route, or change the conjunction. "
            "program_closure_summary() is read live and reports 9 closed, L6 PARTIAL, "
            "NOT DURABLE."
        ),
    )
