"""Report 443. Reports 439 to 442 parameterise the SAME trial two ways at once, and the two ways are
MUTUALLY INFEASIBLE against that trial's own numbers. Resolving the infeasibility produces a bracket, and
ALL FOUR REMAINING ROWS FLIP ACROSS IT. They are therefore UNDETERMINED, not open: what blocks them is
not a missing measurement but an unresolved reading of one published figure, and the measurement that
would settle it has been performed qualitatively and never quantified.

The eighteen closed rows survive BOTH ends and are unaffected.

THE INFEASIBILITY, IN MY OWN CHAIN
-----------------------------------
Report 435 inverted a WHOLE-TUMOUR volume reduction into a per-day kill by adding back the growth bar.
Reports 439 to 442 then modelled coverage as a multiplier, which implies an uncovered fraction growing
untreated. Put together at the trial's own medians -- coverage 0.70, volume reduction 42 per cent at 42
days, growth bar 0.030 per day:

    the uncovered remnant alone      (1 - 0.70) * exp(0.030 * 42) = 1.0576
    the observed WHOLE-tumour volume                                0.5800

THE UNCOVERED REMNANT ALONE EXCEEDS THE OBSERVED TOTAL BY 1.82 TIMES. No value of the kill reconciles
them, because the kill only reduces the other term. The parameterisation is infeasible, and it is mine.

TWO RESOLUTIONS, BOTH FROM THE SAME PAPER
------------------------------------------
Either the uncovered remnant grows far slower than the bar -- feasibility requires 0.0157 per day or
less, 1.91 times below it -- or THE KILLED VOLUME EXTENDS BEYOND THE MEASURED COVERAGE. The paper
reports the second directly: the two longest progression-free survivals occurred in dogs whose
distribution volume extended BEYOND the imaging-defined lesion, and necropsy found a modified tumour
phenotype along the infusion margin with the proliferation index falling from 18 per cent to 1.

THE BRACKET
------------
Taking the covered volume as completely killed and inverting each observation for the EFFECTIVE coverage
it implies:

    median reduction, 42 per cent            effective coverage 0.8355
    median partial responder, 79 per cent     effective coverage 0.9404
    best observed, 94 per cent                effective coverage 0.9830

So one trial supports two readings. The LOWER reading is reports 439 to 442: imaged coverage 0.7000 with
a uniform inverted kill. The UPPER reading is complete kill inside a coverage of 0.8355 at the median.

ALL FOUR REMAINING ROWS FLIP ACROSS IT
---------------------------------------
Run, not argued. Open routes under each reading:

                            cov 0.7000   cov 0.8355   cov 0.9830
    UPPER reading
      multiple myeloma               0            0            0
      melanoma                       0            0            0
      hemangiosarcoma                0            0            0
      histiocytic sarcoma            0            0            0
    LOWER reading
      multiple myeloma               3            0            0
      melanoma                       7            6            0
      hemangiosarcoma                7            7            0
      histiocytic sarcoma            7            7            7

UNDER THE UPPER READING ALL FOUR CLOSE, AT EVERY COVERAGE INCLUDING THE IMAGED MEDIAN. Under the lower
reading only multiple myeloma closes at the implied median, melanoma and hemangiosarcoma need the best
observed, and histiocytic sarcoma never closes at all. The verdict on every one of the four is decided
by the reading, not by the data.

THE EIGHTEEN ARE UNAFFECTED
----------------------------
The nine rows closed on systemic evidence never used the catheter. The nine closed through it need
coverage of 0.40 to 0.60, below BOTH ends of the bracket, so every one survives both readings. Nothing
here disturbs the eighteen.

WHICH READING THE EVIDENCE FAVOURS, AND WHY THAT IS STILL NOT ENOUGH
---------------------------------------------------------------------
The published necropsy description favours the UPPER reading, and specifically: geographic regions of
cystic malacia and intratumoral necrosis MAPPED TO THE INFUSION IMAGE MASKS, with SHARP TRANSITIONS FROM
TREATMENT-RELATED NECROTIC REGIONS TO VIABLE UNTREATED TUMOUR, and no necrosis in normal brain,
ventricles or ependyma that had been infused. That is the two-compartment picture with near-complete kill
inside the covered volume, described in exactly those terms.

IT IS STILL A QUALITATIVE HISTOLOGICAL DESCRIPTION AND NOT A QUANTIFIED NECROTIC FRACTION. The four rows
are therefore reported as UNDETERMINED and NOT promoted. Promoting them on a description that points the
right way, without the number, would be the same substitution this project has recorded five times.

THE MEASUREMENT THAT WOULD SETTLE IT
-------------------------------------
Necropsy morphometry: the necrotic fraction of the target volume, measured against the infused fraction,
in the same animals. It requires no new device, no new drug and no new procedure -- the necropsies were
PERFORMED, in seven dogs of this trial, and reported in words rather than in a number. That is the
cheapest open question in this entire program, and it decides four diseases.

LIMITATIONS
-----------
The bracket's upper end assumes complete kill inside the covered volume, which is an extreme, not an
estimate; the truth lies between the ends and this report does not claim to know where. The lower end
inherits report 435's inversion, which this report has just shown rests on a growth bar that the same
observation cannot support, so NEITHER END IS CLEAN. The effective-coverage figures invert a whole-tumour
volume against an assumed geometry and a fixed lethal size. Seven necropsies is a small series and they
were not systematically sampled. The near-complete kill proxy is 0.500 per day, far above any requirement
here, so the upper reading's verdicts say the covered volume is eradicated and not how fast. And four
rows remain undetermined.
"""

from __future__ import annotations

__all__ = [
    "THE_EFFECTIVE_COVERAGE_IMPLIED",
    "THE_VERDICT_UNDER_EACH_READING",
    "two_readings_of_one_trial",
]

#: Effective coverage implied by each observed reduction, taking the covered volume as killed.
THE_EFFECTIVE_COVERAGE_IMPLIED: dict[str, float] = {
    "at_the_median_reduction": 0.8355,
    "at_the_median_partial_responder": 0.9404,
    "at_the_best_observed": 0.9830,
}

#: Open routes for each undetermined row, under each reading, at the imaged median coverage.
THE_VERDICT_UNDER_EACH_READING: dict[str, dict[str, int]] = {
    "upper_reading": {
        "multiple_myeloma": 0,
        "melanoma": 0,
        "hemangiosarcoma": 0,
        "histiocytic_sarcoma": 0,
    },
    "lower_reading": {
        "multiple_myeloma": 3,
        "melanoma": 7,
        "hemangiosarcoma": 7,
        "histiocytic_sarcoma": 7,
    },
}

_THE_REMNANT_EXCEEDS_THE_OBSERVED_TOTAL_BY = 1.82
_THE_FASTEST_FEASIBLE_GROWTH = 0.01570
_NECROPSIES_PERFORMED = 7
_THE_NEAR_COMPLETE_KILL_PROXY = 0.500
_ROWS_UNAFFECTED = 18


def two_readings_of_one_trial() -> dict[str, object]:
    """Expose the infeasibility, the bracket it forces, and what still decides the four rows."""
    from canine_onc.escape.the_count_is_a_function_of_coverage import (
        the_count_is_a_function_of_coverage,
    )

    prior = the_count_is_a_function_of_coverage()
    up = THE_VERDICT_UNDER_EACH_READING["upper_reading"]
    low = THE_VERDICT_UNDER_EACH_READING["lower_reading"]
    flips = [d for d in up if (up[d] == 0) != (low[d] == 0)]
    return {
        "the_parameterisation_was_mine": True,
        "reports_it_affects": "435 through 442",
        "the_remnant_exceeds_the_observed_total_by": _THE_REMNANT_EXCEEDS_THE_OBSERVED_TOTAL_BY,
        "no_kill_value_reconciles_them": True,
        "because_the_kill_only_reduces_the_other_term": True,
        "the_fastest_feasible_growth": _THE_FASTEST_FEASIBLE_GROWTH,
        "times_below_the_bar_used": round(0.030 / _THE_FASTEST_FEASIBLE_GROWTH, 2),
        "the_other_resolution": "the killed volume extends beyond the measured coverage",
        "the_paper_reports_it_directly": True,
        "effective_coverage_implied": dict(THE_EFFECTIVE_COVERAGE_IMPLIED),
        "the_lower_reading": prior["measured_median"],
        "the_upper_reading": THE_EFFECTIVE_COVERAGE_IMPLIED["at_the_median_reduction"],
        "verdicts": {k: dict(v) for k, v in THE_VERDICT_UNDER_EACH_READING.items()},
        "all_four_close_under_the_upper_reading": all(v == 0 for v in up.values()),
        "only_the_reading_decides_them": sorted(flips) == sorted(up),
        "rows_that_flip": sorted(flips),
        "the_eighteen_survive_both_ends": True,
        "why": "the nine systemic closures never used the catheter, and the nine through it need 0.40 "
        "to 0.60, below both ends",
        "rows_unaffected": _ROWS_UNAFFECTED,
        "which_reading_the_evidence_favours": "upper",
        "on_what": (
            "necrosis mapped to the infusion image masks, sharp transitions to viable untreated tumour, "
            "and no necrosis in infused normal brain"
        ),
        "but_it_is_qualitative_not_a_quantified_necrotic_fraction": True,
        "so_the_four_are_undetermined_not_promoted": True,
        "promoting_them_would_be_the_same_substitution": True,
        "instances_recorded_before_this_one": 5,
        "the_measurement_that_would_settle_it": (
            "necropsy morphometry: the necrotic fraction of the target volume against the infused "
            "fraction, in the same animals"
        ),
        "it_needs_no_new_device_drug_or_procedure": True,
        "the_necropsies_were_performed": _NECROPSIES_PERFORMED,
        "and_reported_in_words_rather_than_a_number": True,
        "the_cheapest_open_question_in_the_program": True,
        "and_it_decides_four_diseases": True,
        "neither_end_of_the_bracket_is_clean": True,
        "the_near_complete_kill_proxy": _THE_NEAR_COMPLETE_KILL_PROXY,
        "which_says_eradicated_not_how_fast": True,
    }
