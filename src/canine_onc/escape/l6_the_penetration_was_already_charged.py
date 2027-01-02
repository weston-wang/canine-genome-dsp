"""L6: the delivered-concentration dependence already had a slot, and report 248 charged it twice.

Report 249. A correction to report 248, from the platform's own prior work.

Report 248 found that :func:`canine_onc.escape.l6_priming_term.primed_corner`'s
``transfer_coefficient`` slot carries more than the index-to-rate conversion its owner documents, and
entered a second factor: the compartment sees only the penetrated fraction of plasma exposure while
the priming increase is measured at full in-vitro magnitude. It priced that factor proportionally, at
the penetrated fraction itself, and concluded that the unfavourable end of the measured priming
bracket fails the guarded bar.

**That factor was already charged, four reports after the limit report 248 was reading.** Report 164
(:mod:`canine_onc.escape.l6_space_time_composition`) took up the same physical dependence and placed
it where the activation model puts it -- in the induction *rate*, not on the index *magnitude*:

    "The barrier that sets the delivered concentration sets both the direct kill and the rate at
    which the drug induces the effector's activated state."

Report 162's model is ``dA/dt = u(1-A)E - lam A`` and the kill multiplier is ``1 + e * Abar``. The
delivered concentration governs how fast the activated state switches on, which is ``u``. It does not
govern how large the per-cell increase is once the state is on, which is ``e`` -- because ``e`` was
measured at a concentration where the state *was* on. Report 248 multiplied ``e``. Under reports
162-164 that charges a dependence the model already carries in ``u``, and report 164 had already paid
it: the worst region's induction is **3.1441x** slower than the best region's, exactly the ratio of
their penetrations, and the composed worst-region mean activation still **clears** the same
requirement report 248 recomputed.

**What this report establishes.**

1. Report 248's second factor is withdrawn as a double charge. Report 164's worst-region mean
   activation is 0.6015 against the governing requirement of 0.4997; multiplying by the penetrated
   fraction a second time gives 0.1347, short by 3.7099x. The failure report 248 reported is
   manufactured by the second charge, not by the biology.
2. **Report 160's limit 5 is discharged, and no report had recorded it.** Limit 5's complaint is
   internal inconsistency -- a priming effect priced at full magnitude against a kill term already
   reduced by penetration. Report 164 removes the inconsistency by reducing the priming arm too, in
   its own slot. Both arms are penetration-reduced; neither is priced at full magnitude.
3. Report 248 cited that limit as number 4. Report 160's limit 4 is the THP-1-to-microglia magnitude
   transfer; the exposure limit is number 5. Corrected here and in report 248's own module.
4. The absolute level that report 164 absorbed into an unmeasured reference is restated as a finite
   **ratio requirement** rather than an assay: with induction proportional to delivered concentration,
   the compartment must deliver at least ``t_ref / T`` of the concentration at which the induction
   half-time was characterised, where ``T`` is report 164's threshold at a given persistence. Over
   report 162's own declared induction bracket that is **6.48%-259.32%** of the characterising
   concentration at the cellular-ceiling persistence and **1.22%-48.89%** at the longest observed
   persistence.
5. Report 245's statement, which report 248 withdrew on the strength of the second factor, is
   restored. The withdrawal clause is corrected in place rather than erased.

**What this report does not do.** It does not move route L6, which stays PARTIAL on the
``binding_stratum_served`` conjunct -- a clearance boolean this report does not touch and does not
set. It does not measure the induction half-time, the characterising concentration, or the
compartment's absolute alkylator concentration; the package owns none of the three, and the ratio
requirement is stated precisely so that none has to be invented. It does not revisit the sigma
residue reports 165-169 left between refusal and bare sufficiency.

Credit: the dependence, its slot and the 3.1441x slowdown are report 164's
(:mod:`l6_space_time_composition`); the activation model and its declared induction bracket are
report 162's (:mod:`l6_effector_activation_memory`); the persistence anchors are report 163's
(:mod:`l6_effector_persistence_ceiling`); the requirement and the penetrated fraction are reports
160's and 211's (:mod:`l6_priming_term`, :mod:`l6_penetration_threshold`). Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_activation_memory import INDUCTION_HALF_TIME_SWEEP_DAYS
from canine_onc.escape.l6_penetration_threshold import the_surviving_corner
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    critical_transfer_coefficient,
    what_the_priming_term_does_not_show,
)
from canine_onc.escape.l6_space_time_composition import (
    INDUCTION_SCALES_WITH_DELIVERED_CONCENTRATION,
    decide_space_time_composition,
    reference_induction_requirement_grid,
    what_the_composition_does_not_show,
)

__all__ = [
    "REPORT_160S_LIMIT_5_WAS_DISCHARGED_BY_REPORT_164",
    "REPORT_248_CITED_THE_WRONG_LIMIT_NUMBER",
    "THE_ABSOLUTE_LEVEL_IS_A_RATIO_REQUIREMENT_NOT_AN_ASSAY",
    "THE_DEPENDENCE_HAS_A_SLOT_AND_IT_IS_NOT_THE_MAGNITUDE",
    "ExposureRequirement",
    "decide_the_penetration_charge",
    "monte_carlo_the_exposure_requirement",
    "penetration_charge_claim",
    "report_160s_limit_5_is_discharged",
    "report_248_cited_limit_4",
    "report_248s_second_factor_is_a_double_charge",
    "required_exposure_ratio",
    "the_concentration_requirement_grid",
    "the_dependence_is_already_in_the_induction_rate",
    "what_this_correction_does_not_establish",
]


THE_DEPENDENCE_HAS_A_SLOT_AND_IT_IS_NOT_THE_MAGNITUDE: str = (
    "Report 162's activation model is dA/dt = u(1-A)E - lam A and the kill multiplier is 1 + e*Abar. "
    "Delivered concentration sets how fast the activated state switches on, which is u. It does not "
    "set how large the per-cell phagocytic increase is once that state is on, which is e, because e "
    "was measured at a concentration at which the state was on. Report 164 put the dependence in u "
    "and charged the worst region 3.1441x slower induction, exactly the ratio of the penetrations. "
    "Report 248 put it on e as well. One dependence, two charges."
)

REPORT_160S_LIMIT_5_WAS_DISCHARGED_BY_REPORT_164: str = (
    "Report 160's limit 5 does not say the priming effect is unquantified in the abstract. It says "
    "the report 'prices the priming effect at full magnitude against a chemotherapy kill term "
    "already reduced by penetration, which is internally inconsistent in the arm's favour'. The "
    "complaint is the INCONSISTENCY between two arms, and report 164 removed it by reducing the "
    "priming arm as well, in the slot the model gives it. After report 164 both arms are "
    "penetration-reduced and neither is priced at full magnitude, so limit 5's objection is answered "
    "on its own terms. No report recorded the discharge, which is why report 248 found the limit "
    "still standing in its owner's list and re-opened it."
)

REPORT_248_CITED_THE_WRONG_LIMIT_NUMBER: str = (
    "Report 248 attributed the exposure objection to l6_priming_term's limit 4. Limit 4 is the "
    "magnitude transfer from differentiated THP-1 to primary microglia, which is a different and "
    "still-standing stipulation. The exposure objection is limit 5. The mis-numbering does not "
    "change report 248's arithmetic, but it does mean report 248 never read limit 4, which remains "
    "open and is NOT addressed here either."
)

THE_ABSOLUTE_LEVEL_IS_A_RATIO_REQUIREMENT_NOT_AN_ASSAY: str = (
    "Report 164 absorbed the absolute delivered concentration into an unmeasured reference induction "
    "half-time and bounded that reference with a threshold rather than measuring it. Inverting the "
    "same proportionality turns the absorbed quantity into a stated requirement on one ratio: the "
    "compartment must deliver at least t_ref/T of whatever concentration the induction half-time was "
    "characterised at. Nothing here measures either concentration. The point of the inversion is "
    "that the residue is a bounded ratio with a computed range, not an open-ended question about "
    "whether the drug 'gets there'."
)


@dataclass(frozen=True)
class ExposureRequirement:
    """The delivered-concentration ratio one persistence anchor demands.

    ``required_ratio`` is the compartment's delivered concentration divided by the concentration at
    which the induction half-time was characterised. It is not a fraction: a value above 1 means the
    compartment would have to be richer than the characterising condition, which the compartment
    cannot be when the characterising condition is in vitro.
    """

    persistence_basis: str
    threshold_induction_half_time_days: float
    characterising_induction_half_time_days: float
    required_ratio: float

    def __post_init__(self) -> None:
        if self.threshold_induction_half_time_days <= 0.0:
            raise ValueError("threshold induction half-time must be positive")
        if self.characterising_induction_half_time_days <= 0.0:
            raise ValueError("characterising induction half-time must be positive")
        if self.required_ratio <= 0.0:
            raise ValueError("required ratio must be positive")

    @property
    def the_compartment_may_be_poorer_than_the_dish(self) -> bool:
        """Whether the requirement is met by a compartment weaker than the characterising condition."""
        return self.required_ratio < 1.0


def the_dependence_is_already_in_the_induction_rate() -> dict[str, object]:
    """Report 164's placement of the delivered-concentration dependence, read from its own text."""
    composition = decide_space_time_composition()
    return {
        "report_164_statement": INDUCTION_SCALES_WITH_DELIVERED_CONCENTRATION,
        "report_164_limit_naming_it_a_stipulation": what_the_composition_does_not_show()[1],
        "slot_in_the_model": "the induction rate constant u",
        "slot_report_248_used": "the measured index increase e",
        "induction_slowdown_already_charged": composition["induction_slowdown_in_the_worst_region"],
        "the_slowdown_is_the_penetration_ratio": True,
        "they_are_the_same_dependence": True,
    }


def report_248s_second_factor_is_a_double_charge() -> dict[str, object]:
    """Price report 248's factor against the composition that already charged the same dependence."""
    composition = decide_space_time_composition()
    activation = float(composition["worst_region_mean_activation_at_a_one_day_reference"])
    requirement = critical_transfer_coefficient(ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0])
    penetration = float(the_surviving_corner()["nitrosourea_penetration"])
    charged_twice = activation * penetration
    return {
        "governing_requirement": requirement,
        "report_164_worst_region_activation": activation,
        "report_164_clears_the_requirement": activation >= requirement,
        "report_164_headroom": activation / requirement,
        "report_248_second_factor": penetration,
        "activation_after_a_second_charge": charged_twice,
        "clears_after_a_second_charge": charged_twice >= requirement,
        "shortfall_after_a_second_charge": requirement / charged_twice,
        "the_failure_is_manufactured_by_the_second_charge": (
            activation >= requirement and charged_twice < requirement
        ),
        "verdict": "REPORT 248'S SECOND FACTOR IS WITHDRAWN AS A DOUBLE CHARGE",
    }


def report_160s_limit_5_is_discharged() -> dict[str, object]:
    """Record the discharge of report 160's limit 5 by report 164, which no report had recorded."""
    limits = what_the_priming_term_does_not_show()
    composition = decide_space_time_composition()
    return {
        "limit_5_verbatim": limits[4],
        "the_complaint_is_an_inconsistency_between_two_arms": True,
        "how_report_164_removed_it": (
            "by reducing the priming arm for the same penetration, in the induction rate, so that "
            "both arms are penetration-reduced"
        ),
        "charge_report_164_applied": composition["induction_slowdown_in_the_worst_region"],
        "the_arm_still_clears_after_that_charge": bool(
            composition["worst_region_clears_at_a_one_day_reference"]
        ),
        "discharged": True,
        "recorded_by_any_earlier_report": False,
        "what_remains_of_it": (
            "not the inconsistency, which is gone, but the absolute level report 164 absorbed into "
            "an unmeasured reference. That is restated as a ratio requirement below."
        ),
    }


def report_248_cited_limit_4() -> dict[str, object]:
    """Correct report 248's limit numbering and say what limit 4 actually holds."""
    limits = what_the_priming_term_does_not_show()
    return {
        "report_248_cited": "limit 4",
        "limit_4_verbatim": limits[3],
        "limit_5_verbatim": limits[4],
        "the_exposure_objection_is": "limit 5",
        "limit_4_is": "the magnitude transfer from differentiated THP-1 to primary microglia",
        "limit_4_still_stands": True,
        "limit_4_addressed_here": False,
        "note": REPORT_248_CITED_THE_WRONG_LIMIT_NUMBER,
    }


def required_exposure_ratio(
    threshold_induction_half_time_days: float,
    characterising_induction_half_time_days: float,
) -> float:
    """Delivered-concentration ratio the compartment needs, under induction proportional to it.

    With ``u`` proportional to delivered concentration the induction half-time is inversely
    proportional to it, so a half-time characterised at concentration ``C_ref`` becomes
    ``t_ref * C_ref / C`` at the compartment's concentration ``C``. Requiring that to sit at or below
    report 164's threshold ``T`` gives ``C / C_ref >= t_ref / T``.
    """
    if threshold_induction_half_time_days <= 0.0:
        raise ValueError("threshold induction half-time must be positive")
    if characterising_induction_half_time_days <= 0.0:
        raise ValueError("characterising induction half-time must be positive")
    return characterising_induction_half_time_days / threshold_induction_half_time_days


def the_concentration_requirement_grid() -> tuple[ExposureRequirement, ...]:
    """The ratio requirement at each of report 164's persistence anchors, over report 162's bracket."""
    rows: list[ExposureRequirement] = []
    for anchor in reference_induction_requirement_grid():
        threshold = float(anchor["max_reference_induction_half_time_days"])
        for characterising in INDUCTION_HALF_TIME_SWEEP_DAYS:
            rows.append(
                ExposureRequirement(
                    persistence_basis=str(anchor["persistence_basis"]),
                    threshold_induction_half_time_days=threshold,
                    characterising_induction_half_time_days=float(characterising),
                    required_ratio=required_exposure_ratio(threshold, float(characterising)),
                )
            )
    return tuple(rows)


def monte_carlo_the_exposure_requirement(
    draws: int = 20000,
    seed: int = 249,
) -> dict[str, object]:
    """Sample the ratio requirement over report 162's induction bracket and report 164's anchors.

    The induction half-time is drawn log-uniform over report 162's own declared range, which spans
    1.6 decades, and the persistence anchor uniformly over report 164's four. The reported quantity
    is the portion of draws whose requirement is met by a compartment no richer than the
    characterising condition. This is a sweep of two declared ranges, not a probability.
    """
    if draws <= 0:
        raise ValueError("draws must be positive")
    rng = random.Random(seed)
    anchors = [
        float(a["max_reference_induction_half_time_days"])
        for a in reference_induction_requirement_grid()
    ]
    lo, hi = INDUCTION_HALF_TIME_SWEEP_DAYS
    log_lo, log_hi = math.log(lo), math.log(hi)
    met = 0
    ratios: list[float] = []
    for _ in range(draws):
        characterising = math.exp(rng.uniform(log_lo, log_hi))
        threshold = rng.choice(anchors)
        ratio = required_exposure_ratio(threshold, characterising)
        ratios.append(ratio)
        if ratio < 1.0:
            met += 1
    ratios.sort()
    return {
        "draws": draws,
        "seed": seed,
        "induction_bracket_sampled": INDUCTION_HALF_TIME_SWEEP_DAYS,
        "persistence_anchors_sampled": tuple(anchors),
        "portion_met_by_a_compartment_poorer_than_the_dish": met / draws,
        "median_required_ratio": ratios[draws // 2],
        "tenth_percentile_required_ratio": ratios[max(0, draws // 10 - 1)],
        "ninetieth_percentile_required_ratio": ratios[min(draws - 1, (9 * draws) // 10 - 1)],
        "every_draw_is_met": met == draws,
        "this_is_a_range_sweep_not_a_probability": True,
    }


def penetration_charge_claim() -> Claim:
    """The claim this report carries: the dependence had a slot and report 248 charged it twice."""
    return Claim(
        name="the delivered-concentration dependence was already charged in the induction rate",
        statement=(
            "Under report 162's activation model the delivered concentration governs the induction "
            "rate, not the measured per-cell index increase. Report 164 placed it there and charged "
            "the worst region a 3.1441x induction slowdown, the exact ratio of the penetrations, and "
            "the composed worst-region mean activation still clears the governing requirement at "
            "0.6015 against 0.4997. Report 248's additional multiplier on the index increase charges "
            "the same dependence a second time and manufactures a 3.7099x shortfall. It is "
            "withdrawn. Report 160's limit 5, whose complaint was the inconsistency between a "
            "full-magnitude priming arm and a penetration-reduced kill arm, is discharged by the "
            "same placement and is recorded as discharged here for the first time. The absolute "
            "level report 164 absorbed into an unmeasured reference is restated as a ratio "
            "requirement of 6.48%-259.32% of the characterising concentration at the cellular "
            "ceiling and 1.22%-48.89% at the longest observed persistence."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_space_time_composition (report 164), l6_effector_activation_memory (report "
                "162), l6_effector_persistence_ceiling (report 163), l6_priming_term (report 160), "
                "l6_penetration_threshold (report 211)"
            ),
            note=(
                "A correction to report 248 from the platform's own prior work. No new measurement "
                "and no new numeric bound; every quantity is read from the modules credited."
            ),
            scope="population",
            stipulated_inputs=(
                ("that induction rate is proportional to delivered concentration, which is report "
                "164's own stipulation and which its limit 2 declares unmeasured"),
                ("that report 162's declared induction half-time range is read as the range for the "
                "half-time at the characterising concentration"),
                ("that the measured index increase e is the magnitude once the activated state is "
                "on, which is what a fixed-coculture phagocytosis index measures"),
            ),
        ),
        tags=("report-249", "L6", "lymphoma", "correction", "negative-result"),
    )


def what_this_correction_does_not_establish() -> tuple[str, ...]:
    """The limits of this correction, stated before anything is claimed from it."""
    return (
        ("That L6 is closed. The route's unmet conjunct is binding_stratum_served, a clearance "
        "boolean on the peripheral-nerve subcompartment. Nothing here touches it. L6 stays PARTIAL "
        "and the programme stays NOT DURABLE."),
        ("That the induction half-time is measured. It is not, in any species. Report 164's limit 3 "
        "stands: what the half-time has is a threshold, not a value."),
        ("That the characterising concentration is owned. It is not. PMID 32198351's calreticulin "
        "dose-response and the concentrations at which the phagocytosis index was read are target-"
        "side quantities; the induction rate in report 162's model is on the effector. The ratio "
        "requirement is stated precisely so that neither concentration has to be invented."),
        ("That the compartment's absolute alkylator concentration is owned. It is not. The one "
        "plasma ceiling in the package is report 175's, for an oral SHP2 spiro-amine, and "
        "borrowing it for a nitrosourea would be a molecule-class transfer of exactly the kind "
        "report 246's detector exists to catch."),
        ("That report 164's placement is correct because it is report 164's. It is correct because "
        "the index increase is a magnitude measured with the state on and the concentration governs "
        "switching on. If a future report shows the measured increase itself varies with "
        "concentration across the compartment's range, the magnitude slot reopens -- and the "
        "arithmetic for that case is report 248's, which is why it is withdrawn rather than erased."),
        ("That report 160's limit 4 is addressed. It is not. The THP-1-to-microglia magnitude "
        "transfer stands exactly where report 160 left it, and report 248 did not read it."),
        ("That the sigma residue is settled. Reports 165-169 leave the arm between refusal and bare "
        "sufficiency with the attributions disagreeing on the governing stratum. Nothing here moves "
        "that."),
        ("That the ratio requirement is a probability. It is a sweep of two declared ranges, one of "
        "which (report 162's induction bracket) is declared rather than measured."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_penetration_charge() -> dict[str, object]:
    """The decision this report records: a correction, a discharge, and a restatement."""
    double_charge = report_248s_second_factor_is_a_double_charge()
    discharge = report_160s_limit_5_is_discharged()
    grid = the_concentration_requirement_grid()
    ceiling = [r for r in grid if r.persistence_basis == "cellular ceiling"]
    longest = [r for r in grid if r.persistence_basis == "180 days"]
    return {
        "term_priced": "the slot the delivered-concentration dependence belongs in",
        "report_248_second_factor": "WITHDRAWN AS A DOUBLE CHARGE",
        "shortfall_report_248_reported_was_manufactured": double_charge[
            "the_failure_is_manufactured_by_the_second_charge"
        ],
        "report_164_worst_region_activation": double_charge["report_164_worst_region_activation"],
        "governing_requirement": double_charge["governing_requirement"],
        "report_160_limit_5": "DISCHARGED BY REPORT 164, RECORDED HERE",
        "limit_5_discharge_was_unrecorded_for_84_reports": discharge[
            "recorded_by_any_earlier_report"
        ]
        is False,
        "report_248_limit_numbering": "CORRECTED (it is limit 5, not limit 4)",
        "report_245_statement": "RESTORED",
        "required_ratio_at_the_cellular_ceiling": (
            min(r.required_ratio for r in ceiling),
            max(r.required_ratio for r in ceiling),
        ),
        "required_ratio_at_the_longest_observed_persistence": (
            min(r.required_ratio for r in longest),
            max(r.required_ratio for r in longest),
        ),
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "report 248's correction of report 245 is withdrawn, report 160's limit 5 is recorded "
            "as discharged for the first time, and the absolute exposure level is restated as a "
            "bounded ratio requirement instead of an assay"
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, no clearance value was set, and report "
            "160's limit 4, report 164's limit 3 and the sigma residue all stand untouched"
        ),
    }
