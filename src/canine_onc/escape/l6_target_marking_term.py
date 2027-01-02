"""The target-marking term: the one term on which both unserved L6 patterns failed.

Reports 132 and 133 left L6 with an effector that is present, competent, renewable and fast
enough, facing a target with nothing on it to engage. ``l6_effector_reach`` had already named
the shape of the deficit -- ``THE_DEFICIT_IS_A_SURFACE_SIGNAL`` -- and report 133 localised it
to exactly two missing requirements in the binding sub-compartment: "target surface signal to
engage" and "opsonin delivery to the endoneurium of a nerve trunk". The platform's ``ARM_TABLE``
prices kill rates. It has never been able to price an agent whose product is a *surface marking*
on the target rather than a death. This is the fourth instance of that defect (report 121's
mobiliser, ``l6_effector_reach``'s calreticulin partner, report 131's effector modifier, report
133's target marker), and this module supplies the term.

Why radiation, and why report 118's refusal does not reach this use
-------------------------------------------------------------------
Report 118 refused radiation as a *kill* arm for L6: MOMP-dependent, division-gated. The refusal
stands and this module does not reopen it -- **no kill credit is taken here**. What is taken is
narrower and mechanistically disjoint: surface translocation of calreticulin is an ER-stress
event in cells that do **not** die. ``l6_effector_reach`` recorded that prediction; the
literature confirms it directly. Radiation "induce[s] immunogenic modulation ... by altering the
biology of surviving cells to render them more susceptible to T cell-mediated killing", with
"calreticulin cell-surface expression" up in vitro and in vivo "as an adaptive response to
endoplasmic reticulum stress, mediated by activation of the unfolded protein response"
(PMID 24480782), and the same modulation follows *sublethal* exposure (PMID 27893426). The
marking is a property of survivors, so the division- and MOMP-gating that defeats the kill arm
does not bind the marking arm.

The structural reason this term is different from every arm L6 has refused
--------------------------------------------------------------------------
Report 126's corollary -- ``L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM`` -- holds that L6 "can only
be closed by an arm whose reach is not a geometry". Radiation's reach **is** a geometry, but it
is not a *transport* geometry: there is no penetration front, no diffusion length, no convective
boundary. Dose inside a field is a planning variable, and the canine dose-volume planning data
exist (PMID 16355679: 34 of 46 dogs with computer-generated plans, high dose held to a mean
35.3% +/- 12.6 of relative brain volume). The barriers that defeat every delivered agent in this
route -- tunica media, two basement membranes, perineurium -- are transparent to a photon beam.
That is why this term can be supplied where an opsonin cannot.

What this module does NOT claim
------------------------------
It does not close L6, and the reason is now two named numbers rather than a missing term:

1. **Completeness of marking.** Every ecto-calreticulin measurement in hand reports median
   fluorescence intensity, not per-cent positive. The arm's rate already clears the guarded bar
   without any marking multiplier, so the *magnitude* 1.5-2.4x is not load-bearing. What is
   load-bearing is the *fraction* of compartment cells marked: under report 120's rule the least
   accessible sub-population sets the requirement, and an unmarked cell inside a sanctuary sees
   no backbone at all. :func:`sweep_per_fraction_marking_probability` turns that into the one
   number that decides it.
2. **Field enclosability of the nerve compartment.** Marking needs the beam to enclose the
   compartment. One cranial field encloses the perivascular and leptomeningeal sub-compartments;
   the peripheral nerve compartment, on the canine evidence ``l6_site_resolution`` owns, is
   mostly not enclosable -- see :func:`field_enclosability_of_the_canine_series`.

A finding adverse to the naive arm, recorded because it is adverse
------------------------------------------------------------------
Irradiated cells up-regulate the brake along with the signal. CD47 and PD-L1 both rise through
ATR-mediated DNA-repair signalling, "observed across various human solid tumor cells", and the
rise "prevented phagocytosis by antigen-presenting cells"; rectal cancer patients responding
poorly to neoadjuvant radiotherapy had significantly elevated post-irradiation CD47
(PMID 35687697). Radiation alone therefore makes the phagocytic arithmetic *worse*, which is
exactly why abscopal remissions are "extremely rare". The same work shows the conjunction that
does function: radiotherapy with anti-SIRPalpha and anti-PD-1 gave complete responses in
irradiated and abscopal tumours across three murine models. See
:func:`the_brake_side_decides_whether_the_penalty_binds` -- target-side CD47 blockade pays the
penalty in full, effector-side SIRPalpha blockade does not pay it at all, because a ligand that
rises has no receptor left to signal through.

Lineage
-------
The fold bracket is carcinoma-derived and transferred. The lineage is covered separately and in
the right direction: in murine B-cell lymphoma, 10 fractions of 3 Gy raised calreticulin, Hsp70
and Hsp90, and the effect was abolished in Batf3-/- animals lacking the cross-presenting
dendritic cells (PMID 30301812); in a B-cell lymphoma model, calreticulin up-regulation produced
"an increase in the rate of phagocytosis by macrophages" (PMID 26537405); and in 18 human
indolent B-NHL patients, gamma-irradiation raised surface calreticulin and "the extent of
calreticulin and HSP90 surface expression ... was significantly associated with the clinical and
immunologic responses achieved" (PMID 20884630).

Limitations
-----------
No canine measurement of ecto-calreticulin exists in any lineage. The fold bracket is human
carcinoma; the lymphoma anchors are murine and human. The alpha/beta ratio used to compare a
fractionated course against a single-dose canine endpoint is a conventional radiobiological
modelling parameter, not a canine measurement, and is swept. The marked-fraction model treats
per-fraction marking as independent across fractions, which is an upper bound on completeness;
correlated resistance to ER stress across fractions would make it worse, never better.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_peripheral_nerve_sanctuary import resident_nerve_rate_bracket
from canine_onc.escape.l6_site_resolution import CANINE_NEUROLYMPHOMATOSIS_REPORTS
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ALPHA_BETA_LATE_NERVE_GY",
    "ALPHA_BETA_SWEEP_GY",
    "CANINE_BRAIN_COHORT_DOGS",
    "CANINE_BRAIN_COHORT_PLANNED",
    "CANINE_BRAIN_DOSE_RANGE_GY",
    "CANINE_BRAIN_FRACTION_RANGE_GY",
    "CANINE_BRAIN_TOLERANCE_GY",
    "CANINE_HIGH_DOSE_BRAIN_VOLUME_FRACTION",
    "CANINE_NERVE_IORT_DOSE_LEVELS_GY",
    "CANINE_NERVE_SINGLE_DOSE_ED50_GY",
    "ECTO_CRT_CELL_LINES",
    "ECTO_CRT_DOSE_POINTS_GY",
    "ECTO_CRT_FOLD_BRACKET",
    "FIELD_ENCLOSABLE_CANINE_REPORTS",
    "HUMAN_BNHL_RESPONDERS",
    "HUMAN_BNHL_VACCINE_PATIENTS",
    "LYMPHOMA_MARKING_FRACTIONS",
    "LYMPHOMA_MARKING_FRACTION_GY",
    "LYMPHOMA_MARKING_TOTAL_GY",
    "MARKING_PROBABILITY_SWEEP",
    "MAX_TOLERATED_CANINE_FRACTIONS",
    "MAX_TOLERATED_CANINE_FRACTION_GY",
    "RADIATION_RAISES_THE_BRAKE_TOO",
    "THE_MARKING_IS_A_PROPERTY_OF_SURVIVORS",
    "THE_REACH_IS_A_FIELD_NOT_A_FRONT",
    "WHY_THE_MAGNITUDE_IS_NOT_LOAD_BEARING",
    "MarkingAnchor",
    "biologically_effective_dose_gy",
    "canine_deliverability_margin",
    "decide_target_marking_term",
    "field_enclosability_of_the_canine_series",
    "lineage_anchors",
    "marked_rate_bracket",
    "marking_multiplier_bracket",
    "required_per_fraction_marking_probability",
    "sweep_alpha_beta_margin",
    "sweep_marking_multiplier",
    "sweep_per_fraction_marking_probability",
    "target_marking_claim",
    "the_brake_side_decides_whether_the_penalty_binds",
    "the_term_exists_and_l6_is_still_partial",
    "unmarked_fraction_after_course",
]


# --------------------------------------------------------------------------------------
# Measured anchors. Every value below is attached to the study that reported it.
# --------------------------------------------------------------------------------------

#: Fold increase in ecto-calreticulin median fluorescence intensity over 48 h post-irradiation
#: versus unirradiated controls, across four human carcinoma lines (A549 lung adenocarcinoma,
#: U251MG glioma, Tca8113 tongue squamous carcinoma, CNE-2 nasopharyngeal carcinoma), photon /
#: proton / carbon-ion, P<0.05. PMID 31807524. Carcinoma, not lymphoma: transferred.
ECTO_CRT_FOLD_BRACKET: tuple[float, float] = (1.5, 2.4)

#: Physical doses at which that bracket was measured, in Gy. PMID 31807524. Photon and proton
#: raised ecto-CRT with dose escalation; the 2 and 4 Gy points sit inside the canine-tolerated
#: fraction band, so the marking dose needs no extrapolation.
ECTO_CRT_DOSE_POINTS_GY: tuple[float, ...] = (0.0, 2.0, 4.0, 10.0)

#: Number of human carcinoma lines in that bracket. PMID 31807524.
ECTO_CRT_CELL_LINES: int = 4

#: Fraction size, fraction count and total of the schedule that raised calreticulin, Hsp70 and
#: Hsp90 on murine B-cell lymphoma (A20, BL3750), PMID 30301812. The accelerated arm delivered
#: these ten fractions over 4 days and the conventional arm over 12; the accelerated arm gave
#: more complete and durable remissions. Same dose, same fraction size, different overall time:
#: a TEMPORAL parameter, which report 130 permits, not a spatial fraction, which it forbids.
LYMPHOMA_MARKING_FRACTION_GY: float = 3.0
LYMPHOMA_MARKING_FRACTIONS: int = 10
LYMPHOMA_MARKING_TOTAL_GY: float = 30.0

#: Canine normal-brain tolerance at <=3 Gy per fraction, in Gy. "When possible, multiple
#: fractions of 3 Gy or less should be used. The tolerance dose to the normal tissue with this
#: fractionation schedule is 50 to 55 Gy." PMID 8532974. Canine, in species.
CANINE_BRAIN_TOLERANCE_GY: tuple[float, float] = (50.0, 55.0)

#: The 46-dog brain-irradiation cohort, of which 34 had computer-generated plans with
#: dose-volume data; prescribed total 35-52.5 Gy in 2.5-4 Gy fractions, with "very few immediate
#: or early delayed adverse effects and no late effects". PMID 16355679.
CANINE_BRAIN_COHORT_DOGS: int = 46
CANINE_BRAIN_COHORT_PLANNED: int = 34
CANINE_BRAIN_DOSE_RANGE_GY: tuple[float, float] = (35.0, 52.5)
CANINE_BRAIN_FRACTION_RANGE_GY: tuple[float, float] = (2.5, 4.0)

#: Mean relative brain volume receiving more than 80% of the prescribed dose in that cohort.
#: PMID 16355679. This is the measured planning envelope, and the only in-species evidence the
#: platform has that a prescribed volume can actually be covered in a dog.
CANINE_HIGH_DOSE_BRAIN_VOLUME_FRACTION: float = 0.353

#: Effective dose for 50% incidence of limb paresis at 2 years, beagle dogs, 5 cm of surgically
#: exposed sciatic nerve, single intraoperative fraction of 6 MeV electrons, neurologic and
#: electrophysiologic follow-up monthly for 24 months. PMID 12118540. Canine, in species, and
#: the binding normal tissue for the compartment report 133 made binding.
CANINE_NERVE_SINGLE_DOSE_ED50_GY: float = 22.0

#: The single-dose levels that bracketed it. PMID 12118540.
CANINE_NERVE_IORT_DOSE_LEVELS_GY: tuple[float, ...] = (16.0, 20.0, 24.0, 28.0, 32.0)

#: Human indolent B-NHL autologous-vaccine cohort and its responders, in which surface
#: calreticulin after gamma-irradiation tracked clinical and immunologic response.
#: PMID 20884630. Gamma-ray was combined with heat shock and UVC, so radiation's individual
#: contribution is not isolated in that cohort; it is cited for lineage and for the
#: signal-to-outcome link, never for a fold.
HUMAN_BNHL_VACCINE_PATIENTS: int = 18
HUMAN_BNHL_RESPONDERS: int = 6

#: Conventional alpha/beta for late-responding peripheral nerve, in Gy. This is a radiobiological
#: modelling parameter, NOT a canine measurement, and it is swept rather than relied on.
ALPHA_BETA_LATE_NERVE_GY: float = 2.0
ALPHA_BETA_SWEEP_GY: tuple[float, float] = (1.5, 4.0)

#: The maximum course this module will treat as deliverable to a dog: 2 Gy fractions to the
#: upper canine brain tolerance. Derived from CANINE_BRAIN_TOLERANCE_GY, not asserted.
MAX_TOLERATED_CANINE_FRACTION_GY: float = 2.0
MAX_TOLERATED_CANINE_FRACTIONS: int = 25

#: Per-fraction marking probability, swept. No study in hand reports per-cent positive for
#: ecto-calreticulin -- all report median fluorescence intensity -- so this quantity is
#: unmeasured, load-bearing, and the thing a single flow-cytometry readout would settle.
MARKING_PROBABILITY_SWEEP: tuple[float, float] = (0.05, 0.95)

#: Of the canine neurolymphomatosis reports ``l6_site_resolution`` owns, the number describing
#: involvement a single radiation field could enclose. PMID 21900543 (femoral nerve alone) is
#: the one; PMID 40702997 (spinal nerve roots and ganglia), PMID 24419974 (radial nerves and
#: caudal brachial plexus and C8 spinal nerve) and PMID 30129396 ("peripheral nerve bundles
#: infiltrated in various organs") are not.
FIELD_ENCLOSABLE_CANINE_REPORTS: int = 1


THE_MARKING_IS_A_PROPERTY_OF_SURVIVORS: str = (
    "Surface calreticulin translocation is an endoplasmic-reticulum stress event in cells that "
    "do not die: radiation 'alter[s] the biology of surviving cells', and the modulation "
    "follows sublethal exposure. Report 118 refused radiation as a kill arm because it is "
    "MOMP-dependent and division-gated. Neither gate applies to a surface event in a survivor, "
    "so that refusal does not reach this use -- and no kill credit is taken here."
)

THE_REACH_IS_A_FIELD_NOT_A_FRONT: str = (
    "Report 126 holds that L6 can only be closed by an arm whose reach is not a geometry. A "
    "photon beam's reach IS a geometry, but it is not a TRANSPORT geometry: no penetration "
    "front, no diffusion length, no convective boundary. The tunica media, the two basement "
    "membranes and the perineurium that stop every delivered agent in this route are "
    "transparent to it. Dose inside a field is a planning variable, and canine dose-volume "
    "plans exist. What a field cannot do is enclose a compartment that is not contiguous."
)

RADIATION_RAISES_THE_BRAKE_TOO: str = (
    "Irradiated cells up-regulate CD47 and PD-L1 through ATR-mediated DNA-repair signalling, "
    "observed across various human solid tumour cells, and the rise prevents phagocytosis by "
    "antigen-presenting cells; poor responders to neoadjuvant radiotherapy had significantly "
    "elevated post-irradiation CD47. Radiation alone therefore worsens the phagocytic "
    "arithmetic. This is recorded because it is adverse to the naive arm."
)

WHY_THE_MAGNITUDE_IS_NOT_LOAD_BEARING: str = (
    "The resident rate bracket already clears the guarded bar with no marking multiplier at "
    "all, so the 1.5-2.4x fold cannot be what closure rests on. What marking supplies is not a "
    "boost but a LICENCE: a phagocytic index increment measured against an engulfable target "
    "does not transfer to a target carrying no eat-me signal. The load-bearing quantity is "
    "therefore the FRACTION of compartment cells marked, not the fold by which a marked cell's "
    "signal rises."
)


@dataclass(frozen=True)
class MarkingAnchor:
    """One published observation that irradiation marks a target's surface.

    ``fold`` is None where the study reported marking qualitatively (a Western blot, a
    marker list) rather than as a ratio; such a study anchors lineage or mechanism and is
    never read for a magnitude.
    """

    system: str
    lineage: str
    dose_gy: float
    fractions: int
    fold: float | None
    source: str

    def __post_init__(self) -> None:
        if not self.system.strip() or not self.lineage.strip():
            raise ValueError("a marking anchor needs a system and a lineage")
        if not self.source.strip():
            raise ValueError("a marking anchor needs a source")
        if self.dose_gy <= 0:
            raise ValueError("a marking anchor needs a positive dose")
        if self.fractions < 1:
            raise ValueError("a marking anchor needs at least one fraction")
        if self.fold is not None and self.fold <= 1.0:
            raise ValueError("a fold that does not exceed 1.0 is not a marking observation")

    @property
    def dose_per_fraction_gy(self) -> float:
        """Fraction size, derived rather than restated."""
        return self.dose_gy / self.fractions

    @property
    def is_canine(self) -> bool:
        """Whether this anchor is in species. None of them are, and that is reported."""
        return "canine" in self.lineage.lower() or "dog" in self.system.lower()


def lineage_anchors() -> tuple[MarkingAnchor, ...]:
    """The published marking observations, carcinoma and lymphoma kept separate."""
    return (
        MarkingAnchor(
            system="four human carcinoma lines, flow cytometry at 48 h",
            lineage="human carcinoma",
            dose_gy=4.0,
            fractions=1,
            fold=ECTO_CRT_FOLD_BRACKET[1],
            source="PMID 31807524",
        ),
        MarkingAnchor(
            system="murine A20 and BL3750 subcutaneous lymphoma, accelerated schedule",
            lineage="murine B-cell lymphoma",
            dose_gy=LYMPHOMA_MARKING_TOTAL_GY,
            fractions=LYMPHOMA_MARKING_FRACTIONS,
            fold=None,
            source="PMID 30301812",
        ),
        MarkingAnchor(
            system="B-cell lymphoma model, macrophage phagocytosis rate read out",
            lineage="B-cell lymphoma",
            dose_gy=2.0,
            fractions=1,
            fold=None,
            source="PMID 26537405",
        ),
        MarkingAnchor(
            system=f"{HUMAN_BNHL_VACCINE_PATIENTS} indolent B-NHL patients, surface CRT on the "
            "dendritic-cell antigenic cargo tracked response",
            lineage="human B-NHL",
            dose_gy=2.0,
            fractions=1,
            fold=None,
            source="PMID 20884630",
        ),
    )


def marking_multiplier_bracket() -> dict[str, object]:
    """The measured fold bracket, with its transfer stated rather than buried."""
    lo, hi = ECTO_CRT_FOLD_BRACKET
    anchors = lineage_anchors()
    return {
        "fold_bracket": (lo, hi),
        "measured_in": f"{ECTO_CRT_CELL_LINES} human carcinoma lines",
        "dose_points_gy": ECTO_CRT_DOSE_POINTS_GY,
        "readout": "median fluorescence intensity, flow cytometry, 48 h post-irradiation",
        "what_it_is_not": (
            "not a per-cent-positive figure, so it prices how brightly a marked cell is "
            "marked and says nothing about how many cells are marked"
        ),
        "lineage_covered_by": tuple(a.source for a in anchors if "lymphoma" in a.lineage.lower()),
        "canine_anchors": tuple(a.source for a in anchors if a.is_canine),
        "source": "PMID 31807524",
        "transfer": "human carcinoma to canine lymphoma",
    }


def biologically_effective_dose_gy(
    total_gy: float, fraction_gy: float, *, alpha_beta_gy: float = ALPHA_BETA_LATE_NERVE_GY
) -> float:
    """Linear-quadratic biologically effective dose, ``nd(1 + d/(alpha/beta))``.

    This is the standard conversion that makes a fractionated course comparable with a
    single-dose endpoint. It is a model, named as such, and ``alpha_beta_gy`` is swept.
    """
    if total_gy <= 0 or fraction_gy <= 0:
        raise ValueError("dose and fraction size must be positive")
    if alpha_beta_gy <= 0:
        raise ValueError("alpha/beta must be positive")
    return total_gy * (1.0 + fraction_gy / alpha_beta_gy)


def canine_deliverability_margin(
    *, alpha_beta_gy: float = ALPHA_BETA_LATE_NERVE_GY
) -> dict[str, object]:
    """Whether the marking course is deliverable to a dog, against three canine anchors."""
    course_bed = biologically_effective_dose_gy(
        LYMPHOMA_MARKING_TOTAL_GY, LYMPHOMA_MARKING_FRACTION_GY, alpha_beta_gy=alpha_beta_gy
    )
    nerve_bed = biologically_effective_dose_gy(
        CANINE_NERVE_SINGLE_DOSE_ED50_GY,
        CANINE_NERVE_SINGLE_DOSE_ED50_GY,
        alpha_beta_gy=alpha_beta_gy,
    )
    brain_lo, brain_hi = CANINE_BRAIN_TOLERANCE_GY
    return {
        "marking_course": (
            f"{LYMPHOMA_MARKING_FRACTIONS} x {LYMPHOMA_MARKING_FRACTION_GY} Gy = "
            f"{LYMPHOMA_MARKING_TOTAL_GY} Gy"
        ),
        "alpha_beta_gy": alpha_beta_gy,
        "course_bed_gy": round(course_bed, 2),
        "canine_nerve_ed50_bed_gy": round(nerve_bed, 2),
        "nerve_margin_fold": round(nerve_bed / course_bed, 3),
        "clears_the_nerve_endpoint": course_bed < nerve_bed,
        "canine_brain_tolerance_gy": CANINE_BRAIN_TOLERANCE_GY,
        "within_brain_tolerance": LYMPHOMA_MARKING_TOTAL_GY < brain_lo,
        "brain_margin_gy": (
            round(brain_lo - LYMPHOMA_MARKING_TOTAL_GY, 1),
            round(brain_hi - LYMPHOMA_MARKING_TOTAL_GY, 1),
        ),
        "fraction_size_inside_demonstrated_canine_band": (
            CANINE_BRAIN_FRACTION_RANGE_GY[0]
            <= LYMPHOMA_MARKING_FRACTION_GY
            <= CANINE_BRAIN_FRACTION_RANGE_GY[1]
        ),
        "demonstrated_in_dogs": (
            f"{CANINE_BRAIN_COHORT_DOGS} dogs at {CANINE_BRAIN_DOSE_RANGE_GY[0]}-"
            f"{CANINE_BRAIN_DOSE_RANGE_GY[1]} Gy in "
            f"{CANINE_BRAIN_FRACTION_RANGE_GY[0]}-{CANINE_BRAIN_FRACTION_RANGE_GY[1]} Gy "
            f"fractions with no late effects ({CANINE_BRAIN_COHORT_PLANNED} with dose-volume "
            "plans), PMID 16355679"
        ),
        "sources": "PMID 12118540 (nerve ED50); PMID 8532974 and PMID 16355679 (brain)",
        "what_this_does_not_establish": (
            "that the field encloses the compartment; a per-site dose margin is not coverage"
        ),
    }


def sweep_alpha_beta_margin() -> RobustnessResult:
    """Does the marking course stay under the canine nerve endpoint across alpha/beta?

    Load-bearing: it is the only thing licensing a comparison between a fractionated course
    and a single-dose canine measurement.
    """
    lo, hi = ALPHA_BETA_SWEEP_GY

    def closes(alpha_beta: float) -> bool:
        margin = canine_deliverability_margin(alpha_beta_gy=alpha_beta)
        return bool(margin["clears_the_nerve_endpoint"])

    return sweep("alpha/beta for late nerve injury (Gy)", lo, hi, closes)


def marked_rate_bracket() -> dict[str, object]:
    """The compartment rate once the target carries a signal, and why the fold is a bonus."""
    base = resident_nerve_rate_bracket()
    floor, ceiling = base["bracket_per_day"]  # type: ignore[misc]
    lo, hi = ECTO_CRT_FOLD_BRACKET
    marked_floor = floor * lo
    marked_ceiling = ceiling * hi
    return {
        "unmarked_bracket_per_day": (floor, ceiling),
        "marked_bracket_per_day": (round(marked_floor, 4), round(marked_ceiling, 4)),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "marked_floor_margin_fold": round(marked_floor / GUARDED_BAR_PER_DAY, 3),
        "unmarked_floor_margin_fold": round(floor / GUARDED_BAR_PER_DAY, 3),
        "the_fold_is_not_load_bearing": floor >= GUARDED_BAR_PER_DAY,
        "why": WHY_THE_MAGNITUDE_IS_NOT_LOAD_BEARING,
    }


def sweep_marking_multiplier() -> RobustnessResult:
    """Sweep the fold from no effect to the measured ceiling.

    This sweep is declared NOT load-bearing. It closes unanimously only because the rate
    already clears at a fold of 1.0, which is the point: the magnitude is not what L6 turns on.
    """
    base = resident_nerve_rate_bracket()
    floor = base["bracket_per_day"][0]  # type: ignore[index]

    def closes(fold: float) -> bool:
        return floor * fold >= GUARDED_BAR_PER_DAY

    return sweep(
        "ecto-calreticulin fold on the phagocytic index increment",
        1.0,
        ECTO_CRT_FOLD_BRACKET[1],
        closes,
        contingent_on=(
            (
                "not load-bearing: the unmarked floor already clears the guarded bar, so "
                "this sweep cannot be read as evidence for closure"
            ),
        ),
    )


def unmarked_fraction_after_course(
    per_fraction_probability: float, fractions: int = LYMPHOMA_MARKING_FRACTIONS
) -> float:
    """Fraction of cells never marked across a course, ``(1-p)**n``.

    Independence across fractions is an UPPER bound on completeness: a sub-population with
    correlated resistance to endoplasmic-reticulum stress would be marked less often, never
    more. Report 130 permits a temporal fraction of a course; this is one.
    """
    if not 0.0 < per_fraction_probability < 1.0:
        raise ValueError("a per-fraction marking probability must lie strictly in (0, 1)")
    if fractions < 1:
        raise ValueError("a course has at least one fraction")
    return (1.0 - per_fraction_probability) ** fractions


def required_per_fraction_marking_probability(
    *, fractions: int = MAX_TOLERATED_CANINE_FRACTIONS, burden: float = LETHAL_BURDEN_SWEEP[1]
) -> float:
    """The per-fraction probability at which no unmarked cell is expected to remain.

    Solves ``(1-p)**n * burden < 1`` for ``p``. The burden defaults to the top of the
    platform's own lethal-burden sweep, which is the conservative corner: a smaller
    compartment burden would lower the requirement, and inventing a sub-compartment fraction
    of it is exactly what report 129 was retracted for.
    """
    if fractions < 1:
        raise ValueError("a course has at least one fraction")
    if burden <= 1.0:
        raise ValueError("a burden of one cell or fewer makes the question vacuous")
    return 1.0 - math.exp(-math.log(burden) / fractions)


def sweep_per_fraction_marking_probability() -> RobustnessResult:
    """The load-bearing sweep: is the compartment marked completely enough to be eradicated?

    Under report 120's rule the least accessible sub-population sets the requirement, and an
    unmarked cell inside a sanctuary sees no backbone at all -- so a residual unmarked
    sub-population refutes eradication however fast the marked cells are cleared. This is the
    sweep the arm actually turns on, and the quantity is unmeasured: every study in hand
    reports fluorescence intensity, not per-cent positive.
    """
    lo, hi = MARKING_PROBABILITY_SWEEP
    threshold = required_per_fraction_marking_probability()

    def closes(p: float) -> bool:
        return p > threshold

    return sweep(
        "per-fraction probability that a compartment cell exposes calreticulin",
        lo,
        hi,
        closes,
        contingent_on=(
            (
                "no study in hand reports per-cent positive for ecto-calreticulin, so "
                "this parameter carries no measured value in any species"
            ),
        ),
    )


def the_brake_side_decides_whether_the_penalty_binds() -> dict[str, object]:
    """Target-side CD47 blockade pays the radiation penalty; effector-side SIRPalpha does not.

    This is the asymmetry that keeps the arm coherent after PMID 35687697. A rising ligand
    needs an available receptor to signal through. Block the receptor on the macrophage and
    the target's CD47 can rise without consequence; block the ligand on the target and every
    additional copy must be saturated.
    """
    return {
        "penalty": RADIATION_RAISES_THE_BRAKE_TOO,
        "target_side": {
            "agent_class": "high-affinity SIRPalpha-variant Fc fusion antagonising canine CD47",
            "canine_status": (
                "the canine CD47/SIRPalpha axis is 'conserved biochemically and functionally', "
                "high-affinity SIRPalpha variants antagonise canine CD47 and stimulate "
                "phagocytosis of canine cancer cells, and with the canine-specific anti-CD20 "
                "1E4-cIgGB the combination cured 100% of mice bearing canine lymphoma "
                "(PMID 27856424)"
            ),
            "pays_the_radiation_penalty": True,
            "why": (
                "a CD47-binding decoy must saturate CD47; post-irradiation up-regulation "
                "raises the amount that must be saturated"
            ),
            "crosses_a_barrier": True,
            "blocked_by": "report 126's corollary -- it is a delivered agent",
        },
        "effector_side": {
            "agent_class": "SIRPalpha blockade on circulating monocytes",
            "canine_status": (
                "canine SIRPalpha exists and the axis is functionally conserved "
                "(PMID 27856424); no canine anti-SIRPalpha reagent is documented, which is an "
                "engineering step and not a mechanism gap"
            ),
            "pays_the_radiation_penalty": False,
            "why": (
                "CD47 up-regulation on the target has no receptor left to signal through once "
                "SIRPalpha is blocked on the macrophage"
            ),
            "crosses_a_barrier": False,
            "why_not": (
                "report 133: the endoneurial and perivascular pools are replenished by "
                "circulating monocytes that engraft efficiently, so a monocyte modified in "
                "the circulation enters the compartment as a cell, not as an agent"
            ),
            "supported_by": (
                "radiotherapy with anti-SIRPalpha and anti-PD-1 gave complete responses in "
                "irradiated and abscopal tumours across three murine models (PMID 35687697); "
                "the anti-PD-1 arm addresses T-cell exhaustion, which is L9's route and "
                "already closed, not the phagocytic term L6 needs"
            ),
        },
        "which_the_arm_uses": "effector_side",
    }


def field_enclosability_of_the_canine_series() -> dict[str, object]:
    """Can a radiation field enclose the compartment? On the canine evidence, mostly not.

    This is the residue. Marking has no penetration front but it does have a field, and a
    field encloses contiguous anatomy. One cranial field encloses the perivascular and
    leptomeningeal sub-compartments -- and the canine dose-volume data for exactly that field
    exist. The peripheral nerve compartment is a different matter.
    """
    not_enclosable = CANINE_NEUROLYMPHOMATOSIS_REPORTS - FIELD_ENCLOSABLE_CANINE_REPORTS
    return {
        "canine_reports": CANINE_NEUROLYMPHOMATOSIS_REPORTS,
        "field_enclosable": FIELD_ENCLOSABLE_CANINE_REPORTS,
        "not_field_enclosable": not_enclosable,
        "enclosable_case": "PMID 21900543, femoral nerve alone, complete limb paralysis",
        "not_enclosable_cases": (
            "PMID 40702997 (spinal nerve roots and ganglia)",
            "PMID 24419974 (radial nerves, caudal brachial plexus and C8 spinal nerve)",
            "PMID 30129396 (peripheral nerve bundles infiltrated in various organs)",
        ),
        "cranial_subcompartments_are_enclosable": True,
        "why": (
            "the perivascular and leptomeningeal sub-compartments lie inside one cranial "
            f"field, and {CANINE_BRAIN_COHORT_PLANNED} of {CANINE_BRAIN_COHORT_DOGS} dogs in "
            "PMID 16355679 had planned dose-volume coverage of exactly that field"
        ),
        "the_same_parameter_breaks_the_effector": (
            "a local field spares the marrow that replenishes the effector pool; a field wide "
            "enough to enclose disseminated nerve involvement would irradiate the source of "
            "the trafficking monocytes the arm depends on, so multifocality breaks coverage "
            "and effector renewal at once"
        ),
        "falsifier": (
            "a canine series establishing that neurolymphomatosis is predominantly "
            "mononeuropathic would close this condition; the four reports in hand point the "
            "other way, and PMID 30129396 explicitly does not"
        ),
        "verdict": "OPEN",
    }


def decide_target_marking_term() -> dict[str, object]:
    """The honest decision. The term now exists; L6 is still PARTIAL."""
    margin = canine_deliverability_margin()
    rates = marked_rate_bracket()
    coverage = field_enclosability_of_the_canine_series()
    completeness = sweep_per_fraction_marking_probability()
    return {
        "term": "target marking (surface calreticulin raised by fractionated irradiation)",
        "supplies_the_requirement": "target surface signal to engage",
        "also_removes": (
            "opsonin delivery to the endoneurium -- ecto-calreticulin is itself the "
            "pro-phagocytic ligand, read by LRP1/CD91 on the macrophage (PMID 22234309, "
            "PMID 23596312), and it is generated in situ by the beam rather than delivered"
        ),
        "deliverable_in_dogs": margin["clears_the_nerve_endpoint"]
        and margin["within_brain_tolerance"],
        "nerve_margin_fold": margin["nerve_margin_fold"],
        "marked_bracket_per_day": rates["marked_bracket_per_day"],
        "magnitude_is_load_bearing": not rates["the_fold_is_not_load_bearing"],
        "completeness_verdict": completeness.verdict.name,
        "completeness_threshold": round(required_per_fraction_marking_probability(), 4),
        "coverage_verdict": coverage["verdict"],
        "route_status": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_is_still_missing": (
            (
                "the per-fraction marking probability, which no study in hand reports "
                "because all report fluorescence intensity rather than per-cent positive"
            ),
            (
                "field enclosability of the peripheral nerve compartment, which fails on "
                f"{coverage['not_field_enclosable']} of {coverage['canine_reports']} "
                "canine reports"
            ),
        ),
        "what_changed": (
            "the deficit moved from an unpriceable missing term to two named, falsifiable "
            "numbers, and the cranial sub-compartments' marking requirement is now met"
        ),
    }


def target_marking_claim() -> Claim:
    """The claim, graded TRANSFERRED and explicitly not load-bearing for closure."""
    margin = canine_deliverability_margin()
    coverage = field_enclosability_of_the_canine_series()
    return Claim(
        name="L6 target marking term",
        statement=(
            "Fractionated irradiation raises surface calreticulin on surviving cells, supplying "
            "the pro-phagocytic surface signal both unserved L6 patterns lacked, without a "
            "penetration front and without a delivered opsonin. The course that marked murine "
            f"B-cell lymphoma ({LYMPHOMA_MARKING_FRACTIONS} x {LYMPHOMA_MARKING_FRACTION_GY} Gy) "
            f"sits {margin['nerve_margin_fold']}x below the canine sciatic-nerve paresis "
            "endpoint in biologically effective dose and inside the fraction band demonstrated "
            f"in {CANINE_BRAIN_COHORT_DOGS} dogs. The term is still OPEN: the per-fraction "
            "marking probability is unmeasured in every species, and a field does not enclose "
            f"{coverage['not_field_enclosable']} of {coverage['canine_reports']} canine "
            "neurolymphomatosis presentations."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 31807524 (ecto-CRT fold, 4 human carcinoma lines); PMID 24480782 and "
                "PMID 27893426 (marking in surviving and sublethally exposed cells); "
                "PMID 30301812 (murine B-cell lymphoma, 10 x 3 Gy, Batf3-dependent); "
                "PMID 26537405 (CRT up-regulation raises macrophage phagocytosis rate in a "
                "B-cell lymphoma model); PMID 20884630 (18 human indolent B-NHL patients, "
                "surface CRT tracked response); PMID 35687697 (ATR-mediated CD47 and PD-L1 "
                "up-regulation, and the RT plus anti-SIRPalpha conjunction); PMID 27856424 "
                "(canine CD47/SIRPalpha axis conserved biochemically and functionally); "
                "PMID 12118540 (canine sciatic nerve ED50, beagles); PMID 8532974 and "
                "PMID 16355679 (canine brain tolerance and dose-volume planning, 46 dogs); "
                "PMID 22234309 and PMID 23596312 (calreticulin read by LRP1/CD91)"
            ),
            note=THE_REACH_IS_A_FIELD_NOT_A_FRONT,
            transfer_direction=(
                "human carcinoma and murine lymphoma to canine lymphoma for the marking "
                "magnitude, which pushes the quantity in an unknown direction; the canine "
                "anchors are the tolerance and planning data, which bound the dose from above "
                "and so push the arm conservatively"
            ),
            scope="population",
            transferred_value=ECTO_CRT_FOLD_BRACKET[0],
            transferred_from=(
                f"{ECTO_CRT_CELL_LINES} human carcinoma lines, ecto-calreticulin median "
                "fluorescence intensity at 48 h, PMID 31807524"
            ),
            stipulated_inputs=(
                (
                    "alpha/beta for late nerve injury, a conventional radiobiological "
                    "parameter rather than a canine measurement, swept over "
                    f"{ALPHA_BETA_SWEEP_GY[0]}-{ALPHA_BETA_SWEEP_GY[1]} Gy"
                ),
                "independence of marking across fractions, an upper bound on completeness",
            ),
        ),
        load_bearing=False,
        tags=("L6", "target-marking", "radiation", "report-134"),
    )


def the_term_exists_and_l6_is_still_partial() -> str:
    """One sentence, so no reader can take this report for a closure."""
    coverage = field_enclosability_of_the_canine_series()
    return (
        "L6 remains PARTIAL and the lymphoma programme remains NOT DURABLE. This report "
        "supplies the target-marking term the platform's ARM_TABLE could never express and "
        "prices it against canine tolerance data, which moves the cranial sub-compartments' "
        "marking requirement from missing to met; it promotes nothing, because the "
        "per-fraction marking probability is unmeasured in every species and a radiation field "
        f"does not enclose {coverage['not_field_enclosable']} of {coverage['canine_reports']} "
        "canine neurolymphomatosis presentations."
    )
