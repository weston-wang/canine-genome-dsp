"""The perivascular residue: its delivery is priced and its cycle time was never measured.

Report 131 supplied the effector-modifying term the simulator never had, and left the arm
OPEN on two quantities it called unpriceable: whether a liposome reaches a perivascular
macrophage, and what a perivascular macrophage's phagocytic cycle time is. This module
prices both, and the second one turns out not to be a missing measurement but a wrong model.

What report 126 demanded
------------------------
``l6_spatial_coverage_ceiling`` and report 126's corollary say L6 cannot be closed by a
delivery arm at all: only by "an arm whose reach is not a geometry -- one carried to every
cell by a process without a boundary". Reports 128 and 130 confirmed that convective
transport is not such a process, because branching gives it a front. Seventeen
transport-limited arms are refused on that ground and this module does not reopen any of them.

Why this arm is not a transport arm
-----------------------------------
A perivascular space exists only where a vessel has a tunica media and two separable
basement membranes. Those membranes fuse at the precapillary level, and the perivascular
macrophage population is bounded by the same anatomy: PVMs sit on arterioles and venules
above roughly 10 um and not on capillaries (PMID 32654560, two-photon in vivo plus electron
microscopy; "the vascular segments most susceptible to increased BBB permeability are
arterioles and venules >10 um and not capillaries ... arterioles where PVM are located"),
localised in the Virchow-Robin space "between smooth muscle cells and PDGFR-beta-positive
adventitial fibroblasts" (PMID 36644619).

So the effector's domain and the compartment are **the same set**, delimited by the same
anatomical feature. This is not the forbidden move of report 130. Report 129 was retracted
for averaging a *spatial fraction* of a compartment into a kill rate; the claim here is not
that some fraction of the compartment is served but that the compartment and the effector
domain are co-extensive, so report 120's conjunction rule has no unreached sub-population
to point at. If that co-extension is wrong the arm fails outright -- it is load-bearing and
stated as such, not hedged.

Delivery, now priced
--------------------
The route is the one ``l6_neuroanatomical_taxonomy`` already names as coextensive with the
target: periarterial CSF influx. Three independent lines make it concrete.

* PVM uptake of liposomes is not hypothetical; it is the mechanism of the standard depletion
  method. "The basal phagocytic activity of PVMs was exploited to selectively deplete them by
  ICV injection of liposomes encapsulating clodronate" (PMID 32245674), used the same way in
  PMID 31541222 and PMID 20142564.
* PVMs take up glymphatic tracer specifically, "in the perivascular spaces of both the
  arteries/arterioles and veins/venules" (PMID 38611644; the Research Square preprint
  PMID 37886481 is the same work and is superseded by it).
* PVMs carry functional TLR4/MyD88 signalling (PMID 32245674), which is the receptor the
  modifier acts through.

The dose follows from quantities the platform already owns. Against the macrophage EC50 of
formulated MPLA, 87 ng/mL (PMID 41653941, Bayesian-optimised lipid-coated silica; the same
paper's unformulated comparator is 280 ng/mL higher, so 367 ng/mL), the intraventricular
dose needed to reach EC50 in canine ventricular CSF is well under a microgram, against a
systemically tolerated total of 75-350 ug in the same weight range. The margin is 69.5x at
its worst corner -- unformulated EC50, largest CSF volume, lightest dog -- and 4147x at its
best. Report 131's first unpriceable quantity is priced, and not marginally.

The cycle time was not unmeasured; the model was wrong
------------------------------------------------------
``l6_effector_reach`` documents its own parameter honestly: "Phagocytic cycle time (engulf ->
degrade -> re-arm), in days. **ASSUMED and swept.** No canine or murine measurement of this
interval is in hand, so it carries no closure weight." The sweep runs to 1.0 day at the slow
end, and that slow end is what sets the bracket floor of 0.0275/day that has refused this arm.

PMID 36389667 measures engulfment in exactly the arm's own system -- human macrophages,
B-NHL targets, a CD20 antibody present, CD47 blocked -- and reports two things that bear on
this parameter:

1. **A bound.** Serial ADCP occurred within a 2 h co-culture, so at least one complete
   engulf-to-next-engulf interval fits inside 2 h. Taken at its most conservative, one cycle
   per assay, that is 0.0833 day, twelve-fold tighter than the assumed slow end.
2. **A refutation.** Figure 3A shows single macrophages *containing three target cells at
   once*. Strict serialisation -- the requirement that an effector finish degrading before
   re-arming, which is what the assumed parameter encodes -- does not hold. The slow end of
   the sweep was therefore not a conservative choice; it was an incorrect one.

With the cycle bounded by the measurement the resident phagocytic bracket is 0.3304-0.7709
per day at the Ccr2-null increment, so the **floor** clears the guarded bar by 3.34x with no
modifier applied at all, and the joint Monte Carlo over E:T, increment and cycle closes at
every sampled point across three seeds.

What this does not do
---------------------
**It does not close L6, and nothing here should be read as closing it.** Two things stand in
the way and only one of them is about this arm.

* The surviving uncertainty on this arm is whether an in-vitro engulf-to-re-arm interval
  transfers to a perivascular macrophage in vivo. Swept over the whole gap between the
  measured bound and the platform's assumed slow end, the arm is PARAMETER_SENSITIVE even
  with the modifier applied. It is unanimous only on the measured side of that gap.
* Independently of any arm, ``l6_neuroanatomical_taxonomy`` records that the platform's L6
  partition is short against the named external taxonomy: peripheral nerve involvement, "a
  frequent feature of" PTCL at 16 of 37 dogs, is absent from the partition entirely.
  Invariant 7 permits a completeness claim only against a named external taxonomy, so while
  that pattern is unenumerated L6 cannot be closed however well the perivascular pattern is
  served. That gap is the next piece of work, not this one.

It registers no route, promotes nothing, and leaves the programme NOT DURABLE.

Species composition, stated plainly
-----------------------------------
The rate composes a human-measured cycle bound with a murine-measured phagocytic index
increment and a canine-measured CSF volume and tolerance ceiling. The increment and the
assumed cycle were already composed this way by ``l6_effector_reach``; adding a
human-measured cycle is a new cross-species composition and is graded TRANSFERRED, with the
transfer direction recorded. No canine value is silently substituted anywhere.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.effector_modifier_term import (
    MP_LPS_DOG_TOLERANCE_UG_PER_KG,
    measured_repolarisation_multiplier,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_reach import (
    MICROGLIAL_PHAGOCYTIC_INDEX,
    PHAGOCYTIC_CYCLE_DAYS_SWEEP,
    effector_to_target_bracket,
)
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_migration_resolution import (
    CANINE_CSF_VOLUME_COHORT_KG,
    CANINE_VENTRICULAR_CSF_ML,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ADCP_ASSAY_HOURS",
    "CO_EXTENSION_IS_LOAD_BEARING",
    "MPLA_EC50_FORMULATED_NG_PER_ML",
    "MPLA_EC50_OFAT_NG_PER_ML",
    "MPLA_EC50_UNFORMULATED_NG_PER_ML",
    "PVM_LIPOSOME_UPTAKE_IS_THE_DEPLETION_METHOD",
    "PVM_SEGMENT_THRESHOLD_UM",
    "SERIAL_ENGULFMENT_REFUTES_STRICT_SERIALISATION",
    "THE_ENUMERATION_GAP_BLOCKS_L6_INDEPENDENTLY",
    "THE_SPECIES_COMPOSITION",
    "WHY_THIS_IS_NOT_A_TRANSPORT_ARM",
    "ZELLER_CELL_LINES",
    "ZELLER_CLL_PATIENTS",
    "ZELLER_EFFECTOR_TO_TARGET",
    "ZELLER_MCL_PATIENTS",
    "ZELLER_POLARISATION_DONORS",
    "CycleBound",
    "composed_arm_monte_carlo",
    "composition_claim",
    "composition_is_measured_not_assumed",
    "coverage_of_the_perivascular_compartment",
    "decide_composed_perivascular_arm",
    "intraventricular_dose_required_ug",
    "measured_cycle_bound_days",
    "phagocytic_index_increments",
    "resident_rate_bracket_under_the_measured_bound",
    "surviving_uncertainty_sweep",
    "systemically_tolerated_total_ug",
    "the_arm_does_not_close_l6",
    "the_unpriceable_quantities_are_now_priced",
]

#: Vessel calibre above which perivascular macrophages are found, in micrometres; below it
#: the two basement membranes fuse and neither a perivascular space nor a PVM exists
#: (PMID 32654560).
PVM_SEGMENT_THRESHOLD_UM: float = 10.0

#: Macrophage EC50 of the Bayesian-optimised lipid-coated silica MPLA formulation, ng/mL
#: (PMID 41653941).
MPLA_EC50_FORMULATED_NG_PER_ML: float = 87.0

#: The same paper's one-factor-at-a-time optimum, 60 ng/mL above the Bayesian optimum.
MPLA_EC50_OFAT_NG_PER_ML: float = 147.0

#: The same paper's unformulated MPLA comparator, 280 ng/mL above the Bayesian optimum.
MPLA_EC50_UNFORMULATED_NG_PER_ML: float = 367.0

#: Duration of the co-culture in which serial ADCP was observed (PMID 36389667), hours.
ADCP_ASSAY_HOURS: float = 2.0

#: Cohort sizes in PMID 36389667. The patient material is the part that matters: the effect
#: was not confined to lines.
ZELLER_CLL_PATIENTS: int = 12
ZELLER_MCL_PATIENTS: int = 2
ZELLER_POLARISATION_DONORS: int = 7
ZELLER_CELL_LINES: tuple[str, ...] = ("Carnaval", "Granta 519", "MEC2", "DG-75", "SU-DHL-4")

#: Effector-to-target ratio used in that paper's microscopy and live-imaging assays. It sits
#: inside the bracket ``l6_effector_reach`` already derives, which is why the cycle bound can
#: be read against that bracket at all.
ZELLER_EFFECTOR_TO_TARGET: float = 0.5

PVM_LIPOSOME_UPTAKE_IS_THE_DEPLETION_METHOD: str = (
    "Report 131 recorded as unmeasured in any species whether a liposome is taken up by a "
    "perivascular macrophage. It is in fact the mechanism of the standard method for "
    "removing that population: 'the basal phagocytic activity of PVMs was exploited to "
    "selectively deplete them by ICV injection of liposomes encapsulating clodronate' "
    "(PMID 32245674), applied the same way in PMID 31541222 and PMID 20142564, each with a "
    "downstream physiological readout confirming the cells were actually removed. PVMs also "
    "take up glymphatic tracer specifically, in the perivascular spaces of both "
    "arteries/arterioles and veins/venules (PMID 38611644). What report 131 asked for was "
    "uptake of a BLOOD-borne liposome across the barrier; that is still unmeasured, and this "
    "arm does not need it, because the CSF route reaches the same cells from the other side."
)

SERIAL_ENGULFMENT_REFUTES_STRICT_SERIALISATION: str = (
    "l6_effector_reach's cycle parameter encodes engulf -> degrade -> RE-ARM: an effector "
    "must finish digesting before it can take another target. PMID 36389667 Figure 3A shows "
    "single human macrophages containing THREE B-NHL target cells at once, and the paper "
    "classifies engulfment of subsequent cells as its own antibody-promoted event class. "
    "Simultaneous multi-target occupancy is incompatible with strict serialisation, so the "
    "1.0-day slow end of the sweep is not a conservative bound on a quantity nobody measured "
    "-- it is a model of the effector that the arm's own target class contradicts. This is "
    "the finding that moves the floor, and it is a correction to the platform, not a new "
    "assumption added on top of it."
)

WHY_THIS_IS_NOT_A_TRANSPORT_ARM: str = (
    "Reports 128 and 130 refuse transport-limited arms because branching gives convection a "
    "penetration front, and report 126's corollary generalises that to every delivery arm. "
    "This arm is not refused by it for a reason that is anatomical rather than rhetorical: "
    "the agent does not have to travel from a conduit to a cell at depth. The target cells "
    "ARE in the conduit's wall-adjacent space -- that is what the perivascular pattern means "
    "-- and the effector is resident in the same space. A perivascular space exists only "
    "where a vessel has a tunica media and two separable basement membranes, and the PVM "
    "population is bounded by the identical anatomy. There is no distance between arm and "
    "target to be fronted."
)

CO_EXTENSION_IS_LOAD_BEARING: str = (
    "The claim is that the compartment and the effector domain are the SAME SET, not that "
    "some fraction of the compartment is covered. Report 129 was retracted for averaging a "
    "spatial fraction into a kill rate and report 125 refused an arm for needing exactly "
    "that, so the distinction is not cosmetic. If a perivascular lymphoma cell can sit where "
    "no PVM can -- a perivascular space without a PVM -- then report 120's conjunction rule "
    "applies in full and this arm is refused at any rate, like the seventeen before it. The "
    "claim is therefore load-bearing and falsifiable by a single counterexample: a "
    "PVM-negative perivascular space occupied by tumour."
)

THE_ENUMERATION_GAP_BLOCKS_L6_INDEPENDENTLY: str = (
    "l6_neuroanatomical_taxonomy records that report 124 partitioned L6 into three "
    "sub-compartments while the named external taxonomy counts six patterns, and that "
    "peripheral nerve involvement -- 'a frequent feature of' PTCL, 16 of 37 dogs (43.2%) in "
    "the only systematic canine series -- appears nowhere in canine_onc. The blood-nerve "
    "barrier is a sanctuary on the same footing as the blood-brain barrier. Invariant 7 "
    "permits a completeness claim only against a NAMED external taxonomy, so L6 cannot be "
    "closed while a pattern that taxonomy names is unenumerated, however well the "
    "perivascular pattern is served. Serving one unserved pattern does not close a route "
    "whose partition is known to be short."
)

THE_SPECIES_COMPOSITION: str = (
    "Cycle bound: human macrophages, human B-NHL targets, in vitro (PMID 36389667). "
    "Phagocytic index increment: murine microglia, in vivo orthotopic (PMID 30602457), "
    "already owned and composed this way by l6_effector_reach. Effector location and calibre "
    "threshold: murine, two-photon in vivo and EM (PMID 32654560), with the canine "
    "counterpart that CD163+ macrophages occupy dog perivascular brain lesions at "
    "proportions not different from parenchymal (PMID 23651736, 8 dogs). CSF volume and "
    "tolerance ceiling: canine (12 dogs, 7.5-35.0 kg; and PMID 37223101). The product is "
    "graded TRANSFERRED and no canine value is silently substituted."
)


@dataclass(frozen=True)
class CycleBound:
    """An upper bound on the engulf-to-next-engulf interval, read off an assay duration.

    ``events_observed`` is the number of engulfment events a single effector completed
    inside ``assay_hours``; the bound on one interval is ``assay_hours / (events - 1)`` when
    events are taken as strictly sequential, and ``assay_hours`` on the most conservative
    reading of one completed cycle per assay. Both are reported; the conservative one is
    what the decision uses.
    """

    assay_hours: float
    events_observed: int
    source: str

    def __post_init__(self) -> None:
        if self.assay_hours <= 0.0:
            raise ValueError("assay_hours must be positive")
        if self.events_observed < 2:
            raise ValueError("a cycle bound needs at least two engulfment events")
        if not self.source.strip():
            raise ValueError("source must not be blank")

    @property
    def conservative_days(self) -> float:
        """One complete cycle per assay: the weakest defensible reading."""
        return self.assay_hours / 24.0

    @property
    def sequential_days(self) -> float:
        """Events taken as strictly sequential within the assay."""
        return self.assay_hours / (self.events_observed - 1) / 24.0


def measured_cycle_bound_days() -> CycleBound:
    """The cycle bound PMID 36389667 supplies, in the arm's own target class."""
    return CycleBound(
        assay_hours=ADCP_ASSAY_HOURS,
        events_observed=3,
        source=(
            "PMID 36389667: human M0 macrophages, CFSE-labelled B-NHL targets at E:T 1:2, "
            "CD20 antibody at 10 ug/mL with CD47 blocked, 2 h co-culture; Figure 3A shows "
            "macrophages having engulfed three target cells"
        ),
    )


def phagocytic_index_increments() -> tuple[float, float]:
    """Treated-minus-control phagocytic index, derived from the owning module's table.

    Returned low-to-high: the Ccr2-null increment (peripheral macrophage recruitment
    genetically ablated, so resident effectors only) and the Ccr2-heterozygous increment.
    """
    ctrl_null, treat_null = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 null"]
    ctrl_het, treat_het = MICROGLIAL_PHAGOCYTIC_INDEX["microglia, Ccr2 heterozygous"]
    return (treat_null - ctrl_null, treat_het - ctrl_het)


def intraventricular_dose_required_ug(ec50_ng_per_ml: float) -> tuple[float, float]:
    """Dose needed to reach ``ec50_ng_per_ml`` in canine ventricular CSF, in micrograms.

    Uses the ventricular volume the platform already owns (12 dogs) rather than a restated
    value. Ventricular volume is the right distribution volume for an intraventricular dose.
    """
    if ec50_ng_per_ml <= 0.0:
        raise ValueError("ec50_ng_per_ml must be positive")
    lo_ml, hi_ml = CANINE_VENTRICULAR_CSF_ML
    return (ec50_ng_per_ml * lo_ml / 1000.0, ec50_ng_per_ml * hi_ml / 1000.0)


def systemically_tolerated_total_ug() -> tuple[float, float]:
    """Total MP-LPS tolerated systemically across the CSF cohort's weight range."""
    lo_kg, hi_kg = CANINE_CSF_VOLUME_COHORT_KG
    return (
        MP_LPS_DOG_TOLERANCE_UG_PER_KG * lo_kg,
        MP_LPS_DOG_TOLERANCE_UG_PER_KG * hi_kg,
    )


def the_unpriceable_quantities_are_now_priced() -> dict[str, object]:
    """Report 131's two unpriceable quantities, priced."""
    tol_lo, tol_hi = systemically_tolerated_total_ug()
    rows: dict[str, object] = {}
    worst_margin = None
    for label, ec50 in (
        ("formulated", MPLA_EC50_FORMULATED_NG_PER_ML),
        ("one-factor-at-a-time", MPLA_EC50_OFAT_NG_PER_ML),
        ("unformulated", MPLA_EC50_UNFORMULATED_NG_PER_ML),
    ):
        dose_lo, dose_hi = intraventricular_dose_required_ug(ec50)
        margin_lo = tol_lo / dose_hi
        margin_hi = tol_hi / dose_lo
        rows[label] = {
            "ec50_ng_per_ml": ec50,
            "icv_dose_required_ug": (round(dose_lo, 4), round(dose_hi, 4)),
            "margin_fold": (round(margin_lo, 1), round(margin_hi, 1)),
        }
        worst_margin = margin_lo if worst_margin is None else min(worst_margin, margin_lo)
    bound = measured_cycle_bound_days()
    return {
        "quantity_1_uptake": PVM_LIPOSOME_UPTAKE_IS_THE_DEPLETION_METHOD,
        "quantity_1_dose": rows,
        "systemically_tolerated_total_ug": (round(tol_lo, 1), round(tol_hi, 1)),
        "worst_case_margin_fold": round(worst_margin or 0.0, 1),
        "quantity_2_cycle_time": SERIAL_ENGULFMENT_REFUTES_STRICT_SERIALISATION,
        "cycle_bound_days_conservative": round(bound.conservative_days, 5),
        "cycle_bound_days_sequential": round(bound.sequential_days, 5),
        "assumed_slow_end_days": PHAGOCYTIC_CYCLE_DAYS_SWEEP[1],
        "tightening_fold": round(PHAGOCYTIC_CYCLE_DAYS_SWEEP[1] / bound.conservative_days, 1),
    }


def coverage_of_the_perivascular_compartment() -> dict[str, object]:
    """The co-extension argument, with its own falsifier attached."""
    return {
        "claim": (
            "the perivascular compartment and the perivascular macrophage domain are "
            "co-extensive, both delimited by the presence of a tunica media and two "
            "separable basement membranes"
        ),
        "segment_threshold_um": PVM_SEGMENT_THRESHOLD_UM,
        "evidence": (
            "PMID 32654560 (arterioles and venules >10 um and not capillaries, 'arterioles "
            "where PVM are located'); PMID 36644619 (Virchow-Robin space around penetrating "
            "arterioles and ascending venules, between smooth muscle cells and PDGFR-beta+ "
            "adventitial fibroblasts); PMID 23651736 (canine, 8 dogs, CD163+ macrophages in "
            "dog perivascular brain lesions)"
        ),
        "why_it_is_not_report_129s_error": CO_EXTENSION_IS_LOAD_BEARING,
        "falsifier": (
            "one PVM-negative perivascular space occupied by tumour refutes it, and refuses "
            "this arm at any rate"
        ),
        "load_bearing": True,
    }


def composition_is_measured_not_assumed() -> dict[str, object]:
    """Why the modifier and the checkpoint lever compose rather than overlap.

    The platform's clearance form is ``(E:T) * delta_f / tau``. TLR4 repolarisation acts on
    ``delta_f``; LILRB1 co-blockade acts on repeat engulfment, i.e. on ``tau``. That they are
    independent is measured rather than argued: the same paper polarised macrophages to M1
    with GM-CSF, LPS and IFN-gamma -- a TLR4 agonist -- and found LILRB1 and LILRB2 expressed
    at levels similar to M0, with LILRB1 blockade still enhancing ADCP by M1 and M2c cells.
    """
    return {
        "levers": {
            "delta_f": "TLR4 repolarisation (report 131), multiplier 2.560 from the "
            "disease's own between-grade span in dogs",
            "tau": "LILRB1 co-blockade, which promotes engulfment of subsequent cells "
            "(PMID 36389667)",
        },
        "independence_is_measured": (
            "PMID 36389667 polarised to M1 with GM-CSF, LPS and IFN-gamma -- itself a TLR4 "
            "agonist -- and reports LILRB1 and LILRB2 'at similar levels as M0 macrophages' "
            "on M1 and M2c, with LILRB1 blockade enhancing ADCP by M1 and M2c as well as M0. "
            "The paper therefore tested the composition this arm proposes and found the "
            "second lever still worked on top of the first."
        ),
        "strict_conjunction": (
            "LILRB1 blockade is not a standalone lever: it 'strictly required simultaneous "
            "CD47 blockade and the presence of a tumour targeting CD20 antibody to become "
            "effective', and LILRB1 with rituximab alone 'did not translate into higher "
            "ADCP'. The arm is the triple or it is nothing. The platform already holds the "
            "other two members: a caninized anti-CD20 mAb and the CD47/SIRPalpha arm."
        ),
        "lilrb2_was_not_effective": True,
        "patients": {"CLL": ZELLER_CLL_PATIENTS, "MCL": ZELLER_MCL_PATIENTS},
        "polarisation_donors": ZELLER_POLARISATION_DONORS,
        "magnitude_is_not_in_hand": (
            "serial phagocytosis is reported as a proportion of phagocytic index in figures "
            "with significance marks, not as a numeric fold in the text, so no multiplier is "
            "taken from it. The lever is used only through the cycle BOUND, which is a "
            "duration and is stated."
        ),
    }


def resident_rate_bracket_under_the_measured_bound() -> dict[str, object]:
    """The resident phagocytic bracket with the cycle bounded by measurement."""
    et_lo, et_hi = effector_to_target_bracket()
    df_lo, df_hi = phagocytic_index_increments()
    tau = measured_cycle_bound_days().conservative_days
    floor = et_lo * df_lo / tau
    ceiling = et_hi * df_hi / tau
    modifier = measured_repolarisation_multiplier()["multiplier"]
    return {
        "cycle_days": round(tau, 5),
        "cycle_basis": "most conservative reading of PMID 36389667's 2 h assay",
        "bracket_per_day": (round(floor, 4), round(ceiling, 4)),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "floor_clears_the_bar": floor >= GUARDED_BAR_PER_DAY,
        "floor_margin_fold": round(floor / GUARDED_BAR_PER_DAY, 2),
        "floor_with_modifier_per_day": round(floor * modifier, 4),
        "floor_with_modifier_margin_fold": round(floor * modifier / GUARDED_BAR_PER_DAY, 2),
        "the_modifier_is_not_needed_here": floor >= GUARDED_BAR_PER_DAY,
    }


def surviving_uncertainty_sweep(*, apply_modifier: bool = True) -> RobustnessResult:
    """Sweep the cycle time across the whole gap the measurement leaves open.

    The gap runs from the measured conservative bound to the platform's assumed slow end.
    Sweeping it asks the only question left on this arm: whether an in-vitro
    engulf-to-re-arm interval transfers to a perivascular macrophage in vivo. The verdict is
    reported whatever it is.
    """
    et_lo, _ = effector_to_target_bracket()
    df_lo, _ = phagocytic_index_increments()
    modifier = measured_repolarisation_multiplier()["multiplier"] if apply_modifier else 1.0

    def closes(tau_days: float) -> bool:
        return et_lo * df_lo / tau_days * modifier >= GUARDED_BAR_PER_DAY

    return sweep(
        "phagocytic cycle time, days, measured bound to assumed slow end",
        measured_cycle_bound_days().conservative_days,
        PHAGOCYTIC_CYCLE_DAYS_SWEEP[1],
        closes,
        contingent_on=(
            "the worst corner of E:T and phagocytic index increment",
            "whether an in-vitro cycle bound transfers in vivo",
        ),
    )


def composed_arm_monte_carlo(
    *, draws: int = 20000, seeds: tuple[int, ...] = (0, 1, 2), cycle_days: float | None = None
) -> dict[str, object]:
    """Sample E:T, phagocytic index increment and cycle jointly under the measured bound.

    Reported as a unanimity check, not as odds: a result below 1.0 leaves the arm
    PARAMETER_SENSITIVE and the route open, per invariant 7.
    """
    if draws <= 0:
        raise ValueError("draws must be positive")
    et_lo, et_hi = effector_to_target_bracket()
    df_lo, df_hi = phagocytic_index_increments()
    tau_hi = cycle_days if cycle_days is not None else measured_cycle_bound_days().conservative_days
    tau_lo = tau_hi / 8.0
    fractions: list[float] = []
    for seed in seeds:
        rng = random.Random(seed)
        closed = 0
        for _ in range(draws):
            et = math.exp(rng.uniform(math.log(et_lo), math.log(et_hi)))
            tau = math.exp(rng.uniform(math.log(tau_lo), math.log(tau_hi)))
            delta_f = rng.uniform(df_lo, df_hi)
            if et * delta_f / tau >= GUARDED_BAR_PER_DAY:
                closed += 1
        fractions.append(closed / draws)
    return {
        "draws": draws,
        "seeds": seeds,
        "closed_fraction_by_seed": tuple(round(f, 4) for f in fractions),
        "unanimous": all(f == 1.0 for f in fractions),
        "cycle_range_days": (round(tau_lo, 5), round(tau_hi, 5)),
        "modifier_applied": False,
        "note": (
            "no modifier is applied; this is the resident rate alone under the measured "
            "cycle bound. Reported as unanimity, never as a probability."
        ),
    }


def decide_composed_perivascular_arm() -> dict[str, object]:
    """Decide the arm. It does not close L6 and says why in two independent ways."""
    bracket = resident_rate_bracket_under_the_measured_bound()
    swept = surviving_uncertainty_sweep()
    swept_bare = surviving_uncertainty_sweep(apply_modifier=False)
    return {
        "route": "L6",
        "pattern_addressed": "perivascular (DLBCL), the residue report 126 predicted",
        "object": (
            "perivascular lymphoma cells in the Virchow-Robin space of penetrating "
            "arterioles and ascending venules, cleared by resident perivascular macrophages"
        ),
        "arm": (
            "intraventricular liposomal MP-LPS reaching PVMs by the periarterial CSF route, "
            "composed with the caninized anti-CD20 mAb and CD47/SIRPalpha blockade the "
            "platform already holds, plus LILRB1 co-blockade"
        ),
        "status": "OPEN",
        "delivery_is_priced": True,
        "worst_case_delivery_margin_fold": the_unpriceable_quantities_are_now_priced()[
            "worst_case_margin_fold"
        ],
        "resident_bracket": bracket,
        "sweep_with_modifier": f"{swept.verdict.name} {swept.n_closed}/{swept.n_samples}",
        "sweep_without_modifier": (
            f"{swept_bare.verdict.name} {swept_bare.n_closed}/{swept_bare.n_samples}"
        ),
        "composed_arm_monte_carlo": composed_arm_monte_carlo(draws=4000),
        "why_still_open": (
            "two reasons, and only the first is about this arm. (1) Swept across the whole "
            "gap between the measured in-vitro cycle bound and the platform's assumed slow "
            "end, the arm is parameter-sensitive: it is unanimous on the measured side and "
            "fails on the assumed side, so the surviving question is whether an in-vitro "
            "engulf-to-re-arm interval transfers to a perivascular macrophage in vivo. "
            "(2) Independently of any arm, the L6 partition is short against the named "
            "external taxonomy -- peripheral nerve involvement is unenumerated -- and "
            "invariant 7 forbids a completeness claim while that is true."
        ),
        "what_changed": (
            "the refusal is no longer structural. Reports 111-130 refused seventeen arms "
            "because no delivery reaches the compartment at any kill rate. This arm is not "
            "refused that way: delivery is priced with a 69.5x worst-case margin, the "
            "effector is resident and co-extensive with the compartment, and the rate clears "
            "the bar by 3.34x at its floor under a measured cycle bound. What remains is one "
            "transfer question and one enumeration gap, both named."
        ),
        "enumeration_gap": THE_ENUMERATION_GAP_BLOCKS_L6_INDEPENDENTLY,
        "species_composition": THE_SPECIES_COMPOSITION,
    }


def composition_claim() -> Claim:
    """The claim, graded TRANSFERRED and explicitly not load-bearing for closure."""
    bracket = resident_rate_bracket_under_the_measured_bound()
    return Claim(
        name="L6 perivascular effector composition",
        statement=(
            "Under a cycle time bounded by measurement in the arm's own target class rather "
            "than assumed, the resident perivascular phagocytic bracket is "
            f"{bracket['bracket_per_day'][0]}-{bracket['bracket_per_day'][1]}/day and its "
            f"floor clears the guarded bar by {bracket['floor_margin_fold']}x without any "
            "modifier; intraventricular delivery to reach the macrophage EC50 costs under a "
            "microgram against a 75-350 ug systemically tolerated total. The arm is still "
            "OPEN: the in-vitro-to-in-vivo transfer of the cycle bound is unresolved, and "
            "the L6 partition omits a pattern the named external taxonomy lists."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 36389667 (cycle bound and the serialisation refutation, human "
                "macrophages with B-NHL targets, 12 CLL and 2 MCL patients); PMID 41653941 "
                "(MPLA macrophage EC50); PMID 32654560 and PMID 36644619 (PVM calibre "
                "threshold and location); PMID 38611644 (PVM uptake of glymphatic tracer); "
                "PMID 32245674, PMID 31541222, PMID 20142564 (liposome uptake by PVMs as the "
                "depletion method); PMID 23651736 (canine PVMs, 8 dogs); PMID 30602457 "
                "(phagocytic index increments); PMID 37223101 (canine MP-LPS tolerance)"
            ),
            note=THE_SPECIES_COMPOSITION,
            transfer_direction="human and murine to canine",
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "perivascular", "effector", "report-132"),
    )


def the_arm_does_not_close_l6() -> str:
    """One sentence, so no reader can take this report for a closure."""
    return (
        "L6 remains PARTIAL and the lymphoma programme remains NOT DURABLE. This report "
        "prices two quantities report 131 called unpriceable and corrects one wrong "
        "parameter; it promotes nothing, and the enumeration gap alone would forbid closing "
        "L6 even if the arm were unanimous."
    )
