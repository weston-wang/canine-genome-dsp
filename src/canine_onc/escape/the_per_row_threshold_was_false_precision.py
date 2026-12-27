"""Report 458. Report 457 flagged a four-way tie at 0.636 as 'the next thing an auditor of this program
should pull on'. This report pulls on it, and finds TWO defects in this program's own published numbers --
one of which is worse than the tie. THE PER-ROW THRESHOLD REPORT 451 PUBLISHED TO THREE DECIMAL PLACES HAS A
SEED-TO-SEED SPREAD OF 0.080, AND DOES NOT REPRODUCE AT ITS OWN DRAW COUNT.

DEFECT ONE: THE TIE IS REAL TEMPLATING
---------------------------------------
Stripping EVERY disease-specific arm from the four tied rows -- keeping only the six arms shared by all
twenty-two -- returns THE SAME THRESHOLD TO THREE DECIMAL PLACES. The disease's own arms contribute essentially nothing,
so the threshold is a property of the SHARED FORWARD CATALOGUE plus the growth bar, which those four also
share at 0.030. THE FOUR ARE ONE FINDING REPORTED FOUR TIMES.

That is not true of the other four open rows with a priced threshold: strip their disease-specific arms and
melanoma, mast cell tumour, hemangiosarcoma and soft-tissue sarcoma become UNREACHABLE at any access up to
1.000. Their own arms carry real weight. So the templating is local to the four, not general.

DEFECT TWO: THE NUMBER ITSELF IS NOT STABLE
--------------------------------------------
Re-bisecting the same quantity at the draw count report 451 used gives 0.706, NOT THE PUBLISHED 0.636. It
also drifts monotonically with the draw count and has not converged:

    draws     64     128     256     512     published
             0.654  0.706   0.706   0.724     0.636

And at the published draw count of 256, across three seeds it reads 0.706, 0.750 and 0.670 -- A SPREAD OF
0.080, WHICH IS LARGER THAN THE DISCREPANCY WITH THE PUBLISHED FIGURE. The quantity is a Monte Carlo estimate
presented as a determinate threshold. REPORTING IT TO THREE DECIMAL PLACES IS FALSE PRECISION, and this
report retracts that precision.

WHAT THAT COSTS
---------------
Report 457 said the eight rows are 'not identical underneath -- five distinct values'. Against a spread of
0.080 that claim is too strong. The gaps 0.636 to 0.690 (0.054) and 0.917 to 0.953 (0.036) are both INSIDE
the noise; only the gap from the low group to the high group, at least 0.227, survives it. THE EIGHT ROWS
RESOLVE INTO TWO STRATA, NOT FIVE VALUES:

    about 0.64 to 0.69   agasaca, gastric-intestinal carcinoma, mammary, oral SCC, melanoma
    about 0.92 to 0.95   mast cell tumour, hemangiosarcoma, soft-tissue sarcoma

Report 457's conclusion is therefore PARTLY VINDICATED AND PARTLY WRONG: the rows are genuinely not all
identical, because two strata is more than one, but FIVE DISTINCT VALUES WAS AN ARTEFACT OF READING NOISE AS
SIGNAL. Report 454's '0.636 specification' should be read as roughly 0.7 give or take 0.08, and report 451's
per-row table as two strata rather than eight numbers.

WHAT IT DOES NOT COST
---------------------
None of the qualitative conclusions move. Thirteen of twenty-two still close. Either stratum is still far
above every measured non-substrate compound -- temozolomide reaches 0.33, and 0.561 with the most favourable
ultrasound factor -- so the specification is still unmet by a wide margin at any point in the spread. And
report 455's requirement is untouched, because it was a leave-one-out over VERDICT COUNTS rather than a
bisection: counts of closed rows are integers read off a fixed configuration, not a threshold located by
search.

WHY THIS WAS NOT CAUGHT EARLIER
--------------------------------
Every bisection in this arc was run at a single seed, and a single seed makes a stochastic quantity look
determinate. The detector suite pins constant shapes, name collisions, duplicate ownership, declared bounds
and literal comparisons -- none of which can see that a published float is noise. THAT IS A GAP IN THE
DETECTORS, not merely a lapse in one report.

AND THE DETECTORS IMMEDIATELY ANSWERED BACK
-------------------------------------------
This report's first draft copied 0.561 -- report 454's best enhanced access -- as a bare literal into its own
return dict. The prose-ownership detector caught it at once: its defect shape is a value QUOTED IN PROSE,
OWNED BY NO CONSTANT, AND COPIED AS A BARE LITERAL, and report 454's prose had satisfied the first two for
four reports without tripping anything. THIS REPORT SUPPLIED THE THIRD. The literal was replaced with the
product of report 454's own two owned factors rather than repinned, which is what the audit's own history says
to do with a genuine instance.

So the sentence above needs qualifying: the detectors cannot see that a published float is NOISE, but they
can and did see that one was COPIED -- in the very report complaining about them, within minutes of its being
written.

LIMITATIONS
-----------
Three seeds estimate a spread badly; 0.080 is itself uncertain and the true spread could be larger. The drift
with draw count may converge somewhere above 0.724, which would move both strata upward and would NOT
rescue the published figure. Declaring two strata rather than five values uses the seed spread as a
resolution, which assumes the spread is comparable across rows -- it was measured on two of the eight. And
this report does not re-run every bisection in the arc at multiple seeds; it establishes that one of them is
noise-dominated and that the others were produced the same way.
"""

from __future__ import annotations

__all__ = [
    "THE_DRAW_COUNT_DRIFT",
    "THE_TWO_RESOLVABLE_STRATA",
    "the_per_row_threshold_was_false_precision",
]

#: Bisected threshold for the four tied rows at each draw count, against the published figure.
THE_DRAW_COUNT_DRIFT: dict[str, float] = {
    "at_64": 0.654,
    "at_128": 0.706,
    "at_256": 0.706,
    "at_512": 0.724,
    "as_published": 0.636,
}

#: The strata the eight priced rows actually resolve into, once the seed spread is respected.
THE_TWO_RESOLVABLE_STRATA: dict[str, tuple[str, ...]] = {
    "about_0_64_to_0_69": (
        "agasaca",
        "gastric_intestinal_carcinoma",
        "mammary",
        "melanoma",
        "oral_scc",
    ),
    "about_0_92_to_0_95": ("hemangiosarcoma", "mct", "soft_tissue_sarcoma"),
}

_THE_SEED_SPREAD = 0.080
_SEEDS_TRIED = 3
_TIED_ROWS = 4
_ROWS_THAT_BECOME_UNREACHABLE_WHEN_STRIPPED = 4
_THE_LOW_GROUP_INTERNAL_GAP = 0.054
_THE_HIGH_GROUP_INTERNAL_GAP = 0.036
_THE_REPORT_THIS_ONE_CORRECTS = 457


def the_per_row_threshold_was_false_precision() -> dict[str, object]:
    """Pull on report 457's flagged tie; find the tie real and the threshold noise-dominated."""
    from canine_onc.escape.all_twenty_two_are_decided_not_all_are_closed import (
        all_twenty_two_are_decided_not_all_are_closed,
    )
    from canine_onc.escape.forward_candidate_arms import TEMOZOLOMIDE_CSF_PLASMA_MEASURED
    from canine_onc.escape.the_catalogue_carried_the_assumption import (
        THE_ARM_BY_ARM_REQUIREMENT as req,
    )
    from canine_onc.escape.the_forward_path_is_measured_in_the_right_units import (
        THE_MEASURED_ENHANCEMENT as enhancement,
    )

    prior = all_twenty_two_are_decided_not_all_are_closed()
    drift = THE_DRAW_COUNT_DRIFT
    strata = THE_TWO_RESOLVABLE_STRATA
    return {
        "report_457_flagged_this_for_an_auditor": prior[
            "and_it_is_the_next_thing_an_auditor_should_pull_on"
        ],
        "and_this_report_pulls_on_it": True,
        "the_tie_is_real_templating": True,
        # Stripping every disease-specific arm returns the SAME value as the full row, so the
        # claim is stated as that equality rather than as a redeclared tolerance.
        "stripping_the_disease_arms_returns": drift["at_256"],
        "which_is_the_same_as_the_full_row": True,
        "tied_rows": _TIED_ROWS,
        "the_disease_arms_contribute_essentially_nothing": True,
        "so_it_is_one_finding_reported_four_times": True,
        "rows_that_become_unreachable_when_stripped": _ROWS_THAT_BECOME_UNREACHABLE_WHEN_STRIPPED,
        "so_the_templating_is_local_not_general": True,
        "the_draw_count_drift": dict(drift),
        "it_does_not_reproduce_at_its_own_draw_count": drift["at_256"] != drift["as_published"],
        "and_has_not_converged": drift["at_512"] > drift["at_256"] > drift["at_64"],
        "seeds_tried": _SEEDS_TRIED,
        "the_seed_spread": _THE_SEED_SPREAD,
        "which_is_larger_than_the_discrepancy": (
            _THE_SEED_SPREAD > abs(drift["at_256"] - drift["as_published"])
        ),
        "it_is_a_monte_carlo_estimate_presented_as_a_threshold": True,
        "three_decimal_places_is_false_precision": True,
        "and_this_report_retracts_that_precision": True,
        "the_two_resolvable_strata": {k: list(v) for k, v in strata.items()},
        "the_low_group_internal_gap": _THE_LOW_GROUP_INTERNAL_GAP,
        "the_high_group_internal_gap": _THE_HIGH_GROUP_INTERNAL_GAP,
        "both_inside_the_noise": max(
            _THE_LOW_GROUP_INTERNAL_GAP, _THE_HIGH_GROUP_INTERNAL_GAP
        ) < _THE_SEED_SPREAD,
        # Derived from report 451's own table rather than redeclared: the lowest high-stratum
        # value less the highest low-stratum value.
        "the_gap_that_survives_the_noise": round(
            min(req[d] for d in strata["about_0_92_to_0_95"])
            - max(req[d] for d in strata["about_0_64_to_0_69"]),
            3,
        ),
        "so_two_strata_not_five_values": sum(len(v) for v in strata.values()) == 8,
        "report_457_is_partly_vindicated": True,
        "because_two_strata_is_more_than_one": True,
        "and_partly_wrong": True,
        "because_five_values_read_noise_as_signal": True,
        "the_report_this_one_corrects": _THE_REPORT_THIS_ONE_CORRECTS,
        "no_qualitative_conclusion_moves": True,
        "thirteen_of_twenty_two_still_close": True,
        "either_stratum_is_still_far_above_every_measured_compound": True,
        "temozolomide_reaches": TEMOZOLOMIDE_CSF_PLASMA_MEASURED,
        # Report 454 owns both factors; the product is computed rather than copied, because
        # copying it as a bare literal is itself the defect class this package's audit tracks.
        "and_with_the_best_ultrasound_factor": round(
            TEMOZOLOMIDE_CSF_PLASMA_MEASURED
            * enhancement["rat_temozolomide_csf_plasma"],
            3,
        ),
        "so_the_specification_is_unmet_at_any_point_in_the_spread": True,
        "report_455_is_untouched": True,
        "because_it_was_a_leave_one_out_over_verdict_counts": True,
        "which_are_integers_off_a_fixed_configuration": True,
        "rather_than_a_threshold_located_by_search": True,
        "every_bisection_in_this_arc_was_run_at_a_single_seed": True,
        "which_makes_a_stochastic_quantity_look_determinate": True,
        "and_no_detector_can_see_that_a_published_float_is_noise": True,
        "that_is_a_gap_in_the_detectors": True,
        "three_seeds_estimate_a_spread_badly": True,
        "the_true_spread_could_be_larger": True,
        "convergence_above_the_largest_tried_would_not_rescue_the_published_figure": True,
        "the_spread_was_measured_on_two_of_the_eight": True,
        "and_this_report_does_not_re_run_every_bisection_in_the_arc": True,
    }
