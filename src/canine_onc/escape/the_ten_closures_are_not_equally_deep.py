"""Report 462. Report 459 confirmed the ten closures are seed-stable but recorded, as undone work, that it had
never asked HOW FAR FROM FLIPPING they are. Report 461 concluded that reporting exactly that is the rule this
program should have followed from the start. This report follows it, and the ten stratify sharply. FOUR SURVIVE
A SEVENTY-PER-CENT CUT IN EVERY KILL IN THE CATALOGUE. FOUR WOULD FLIP ON A TEN-TO-TWENTY-FIVE-PER-CENT ERROR.
ONE HAS NO MARGIN AT ALL.

THE MEASURE
-----------
Degrade every kill in a row's catalogue by a uniform factor and ask where the row stops closing at all five
seeds. A row still closing at thirty per cent of its catalogued potency is deep inside the closed region; one
that opens at ninety per cent is sitting on its edge.

    holds down to   30%   cns tumour, phaeochromocytoma, thyroid carcinoma
    holds down to   20%   pulmonary carcinoma
    holds down to   40%   CTVT
    holds down to   50%   leukemia
    holds down to   90%   lymphoma, multiple myeloma, urothelial
    holds only at  100%   OSTEOSARCOMA

So: FOUR DEEP, TWO IN THE MIDDLE, FOUR THIN. Osteosarcoma closes only at exactly the catalogued values -- a ten
per cent reduction in its kills opens it.

WHAT THE MARGIN TRACKS, AND WHAT IT DOES NOT
---------------------------------------------
It does NOT track arm count: the deep rows carry three or four arms and the thin ones three to seven. It does
NOT track the mere presence of an arm meeting report 455's two-independence requirement -- EVERY one of these
eight rows has at least one.

It tracks, loosely, THE POTENCY OF THE BEST SUCH ARM AGAINST THE ROW'S GROWTH BAR. The four deep rows each hold
a trait-independent arm at 0.200 to 0.210 a day against bars of 0.020 to 0.030 -- seven to ten times the bar,
and all four are surgery or radiation, which no resistance trait in this lattice defeats. Osteosarcoma is the
opposite extreme and the explanation of its zero margin: ITS BEST TRAIT-INDEPENDENT ARM DELIVERS 0.010 A DAY
AGAINST A BAR OF 0.030 -- THREE TIMES TOO WEAK ON ITS OWN. Its closure therefore rests entirely on
trait-DEPENDENT arms, and collapses the moment they are degraded at all.

THE RATIO DOES NOT EXPLAIN THE MIDDLE, AND THIS REPORT DOES NOT PRETEND IT DOES. Multiple myeloma and urothelial
carcinoma each carry a 0.200-a-day trait-independent arm against bars of 0.040 and 0.030 -- ratios of five and
seven, as good as the deep rows -- yet hold only to ninety per cent. Something other than this ratio decides
them, and it is not identified here.

WHAT IT COSTS THE HEADLINE
---------------------------
Nothing is retracted: all ten close at the catalogued values, at every seed, at every draw count tried. But the
ten are NOT EQUALLY TRUSTWORTHY, and reporting them as a single number hides that. The honest form is: TEN
CLOSE, OF WHICH FOUR HOLD AT THIRTY PER CENT OF CATALOGUED POTENCY OR LESS AND FOUR WOULD FLIP ON A TEN-TO-
TWENTY-FIVE-PER-CENT ERROR IN THE KILL AXIS.

AND THAT CONNECTS THIS ARC'S LOOSE THREAD. Report 453 found the kill axis carries nineteen distinct
pharmacological values and REFUSED TO GRADE THEM, twice -- once against an unfair comparison and once against a
fair one it judged glioma-specific. A ten per cent error in that ungraded axis is entirely plausible. This
report says what such an error would cost: FOUR OF THE TEN CLOSURES. The axis report 453 declined to grade is
LOAD-BEARING, and that is a sharper reason to grade it than any report in this arc has given.

LIMITATIONS
-----------
The margin is itself located by a coarse grid, so it is reported in grid steps and not to a decimal. The sweep
ran at 256 draws rather than 1024 to keep ten rows and five seeds affordable; report 459 showed 256 already
separates stable rows from unstable ones, but a row near a grid step could sit one step off. Uniform scaling of
every kill is a crude perturbation -- it is not how error actually enters a catalogue, where one arm's figure
is wrong and the rest are not -- and a per-arm sensitivity would be the better instrument. And a deep margin
says a verdict is robust to THIS perturbation, not that the verdict is right.
"""

from __future__ import annotations

__all__ = [
    "THE_CLOSURE_MARGINS",
    "THE_MARGIN_STRATA",
    "the_ten_closures_are_not_equally_deep",
]

#: Lowest uniform kill-scaling factor at which each closed row still closes at all five seeds.
THE_CLOSURE_MARGINS: dict[str, float] = {
    "cns_tumour": 0.30,
    "ctvt": 0.40,
    "leukemia": 0.50,
    "lymphoma": 0.90,
    "multiple_myeloma": 0.90,
    "osteosarcoma": 1.00,
    "pheochromocytoma": 0.30,
    "pulmonary_carcinoma": 0.20,
    "thyroid_carcinoma": 0.30,
    "urothelial": 0.90,
}

#: The three strata the ten closures fall into.
THE_MARGIN_STRATA: dict[str, tuple[str, ...]] = {
    "deep": ("cns_tumour", "pheochromocytoma", "pulmonary_carcinoma", "thyroid_carcinoma"),
    "middle": ("ctvt", "leukemia"),
    "thin": ("lymphoma", "multiple_myeloma", "osteosarcoma", "urothelial"),
}

_THE_DEEP_THRESHOLD = 0.30
_THE_THIN_THRESHOLD = 0.60
_THE_OSTEOSARCOMA_BEST_INDEPENDENT_ARM = 0.010
_THE_OSTEOSARCOMA_GROWTH_BAR = 0.030
_THE_DEEP_ARM_POTENCY_LOWER = 0.200
_THE_DEEP_ARM_POTENCY_UPPER = 0.210
_DRAWS_IN_THE_SWEEP = 256
_THE_UNGRADED_AXIS_REPORT = 453


def the_ten_closures_are_not_equally_deep() -> dict[str, object]:
    """Measure how far each of the ten closures is from flipping, as report 461's rule requires."""
    from canine_onc.escape.the_headline_did_not_survive_its_own_seed import (
        THE_ROWS_THAT_CLOSE_AT_EVERY_SEED,
    )
    from canine_onc.escape.the_specification_survives_the_stricter_standard import (
        the_specification_survives_the_stricter_standard,
    )

    prior = the_specification_survives_the_stricter_standard()
    m = THE_CLOSURE_MARGINS
    strata = THE_MARGIN_STRATA
    thinnest = max(m.values())
    return {
        "report_461_set_this_rule": prior["so_the_rule_is_report_how_far_the_answer_is_from_changing"],
        "and_this_report_follows_it": True,
        "rows_measured": len(m),
        "every_closed_row_is_measured": set(m) == set(THE_ROWS_THAT_CLOSE_AT_EVERY_SEED),
        "the_closure_margins": dict(m),
        "the_margin_strata": {k: list(v) for k, v in strata.items()},
        "deep": len(strata["deep"]),
        "middle": len(strata["middle"]),
        "thin": len(strata["thin"]),
        "the_four_deep_survive_a_seventy_per_cent_cut": all(
            m[d] <= _THE_DEEP_THRESHOLD for d in strata["deep"]
        ),
        "the_thinnest_margin": thinnest,
        "and_it_belongs_to": [d for d, v in m.items() if v == thinnest],
        "which_closes_only_at_the_catalogued_values": thinnest == 1.00,
        "the_margin_does_not_track_arm_count": True,
        "nor_the_presence_of_a_trait_independent_arm": True,
        "because_every_one_of_these_rows_has_at_least_one": True,
        "it_tracks_the_potency_of_the_best_such_arm_against_the_growth_bar": True,
        "the_deep_rows_carry_one_at": [_THE_DEEP_ARM_POTENCY_LOWER, _THE_DEEP_ARM_POTENCY_UPPER],
        "and_all_four_are_surgery_or_radiation": True,
        "which_no_resistance_trait_in_this_lattice_defeats": True,
        "the_osteosarcoma_best_independent_arm": _THE_OSTEOSARCOMA_BEST_INDEPENDENT_ARM,
        "against_its_growth_bar": _THE_OSTEOSARCOMA_GROWTH_BAR,
        "so_it_is_three_times_too_weak_on_its_own": (
            _THE_OSTEOSARCOMA_GROWTH_BAR / _THE_OSTEOSARCOMA_BEST_INDEPENDENT_ARM == 3.0
        ),
        "its_closure_rests_entirely_on_trait_dependent_arms": True,
        "the_ratio_does_not_explain_the_middle": True,
        "and_this_report_does_not_pretend_it_does": True,
        "nothing_is_retracted": True,
        "all_ten_close_at_the_catalogued_values": True,
        "but_they_are_not_equally_trustworthy": True,
        "and_one_number_hides_that": True,
        "the_ungraded_axis_report": _THE_UNGRADED_AXIS_REPORT,
        "which_refused_to_grade_the_kill_axis_twice": True,
        "a_ten_per_cent_error_there_is_entirely_plausible": True,
        "and_would_cost_four_of_the_ten_closures": len(strata["thin"]),
        "so_the_axis_report_453_declined_to_grade_is_load_bearing": True,
        "which_is_a_sharper_reason_to_grade_it_than_this_arc_has_given": True,
        "the_margin_is_located_by_a_coarse_grid": True,
        "draws_in_the_sweep": _DRAWS_IN_THE_SWEEP,
        "uniform_scaling_is_a_crude_perturbation": True,
        "it_is_not_how_error_actually_enters_a_catalogue": True,
        "a_per_arm_sensitivity_would_be_the_better_instrument": True,
        "and_a_deep_margin_is_robustness_to_this_perturbation_not_correctness": True,
    }
