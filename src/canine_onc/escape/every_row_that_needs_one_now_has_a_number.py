"""Report 428. The compartment cluster is complete. Every row of the twenty-two that needs a
delivery requirement now carries one, the six requirements span a factor of 1.84, and the single
measured cell-product access figure CLEARS FOUR OF THE SIX OUTRIGHT and falls within nine per cent of
the other two.

The last two rows were mast cell tumour and soft tissue sarcoma. Neither was in report 418's set --
they became open only under report 424's repricing -- so neither had a number until now. Both close,
and at LOWER thresholds than any row computed before them.

THE COMPLETED CLUSTER
---------------------
Minimum uniform systemic compartment access closing each row, forward-extended catalogue, bisected
to fourteen iterations:

    soft tissue sarcoma   0.2951   bar 0.040   cell product clears it, 1.69x headroom
    mast cell tumour      0.3250   bar 0.050   clears, 1.54x
    hemangiosarcoma       0.4454   bar 0.090   clears, 1.12x
    lymphoma              0.4724   bar 0.090   clears, 1.06x
    melanoma              0.5073   bar 0.050   SHORT by 1.5 per cent
    histiocytic sarcoma   0.5443   bar 0.190   SHORT by 8.9 per cent

Against the measured small-molecule parenchymal figure every one of the six is between fourteen and
twenty-six times short, which is the finding reports 418 and 427 already reached and this completes:
THE FORWARD PATH FOR EVERY ROW THAT NEEDS DELIVERY IS A CHANGE OF MODALITY, NOT A BETTER SMALL
MOLECULE.

THE EXCEPTION IS THE INTERESTING PART
--------------------------------------
Ranked by growth bar the six rows order soft tissue sarcoma, then mast cell tumour and melanoma
together, then hemangiosarcoma and lymphoma together, then histiocytic sarcoma. Ranked by threshold
they order soft tissue sarcoma, mast cell tumour, hemangiosarcoma, lymphoma, melanoma, histiocytic
sarcoma. FIVE OF THE SIX ARE CONCORDANT. MELANOMA IS NOT: it sits second-lowest by bar and
second-highest by threshold, demanding more delivery than two rows with nearly twice its growth bar.

That matters because report 426 found the opposite at the function layer -- eleven rows collapsing
onto six floors, every tie group sharing one growth bar, four rows agreeing to four decimals despite
differing more than twofold in base kill. At the ACCESS layer the thresholds are six distinct values
and one of them breaks the bar ordering outright. So the per-disease structure this project claims is
REAL AT THE ACCESS LAYER AND THIN AT THE FUNCTION LAYER, and reporting both is the honest answer to
the question of whether these numbers are disease-specific or manufactured.

WHAT THE MEASURED FIGURE DOES AND DOES NOT BUY
-----------------------------------------------
Four of six cleared is not four of six closed. The cell-product figure is a modality-class access
measured for an administered cell product; report 425 established that arrival of such a product into
a canine intracranial tumour has been demonstrated, with payload detected in three of nine tumours
and partial responses of seventy-six and eighty-six per cent, and that the same data price ARRIVAL
rather than KILL. A threshold met by an arrival figure is not a route closed by a kill measurement.
Nothing here is promoted.

LIMITATIONS
-----------
A uniform access imposed on every systemic arm is not what any real intervention delivers; the
as-shipped mixed profile leaves all six rows open. The thresholds depend on the forward-extended
catalogue, whose arms are not licensed agents. The concordance claim is a rank comparison over six
points, which is weak evidence of structure and is reported as such rather than tested. One seed at
one hundred and twenty-eight draws. Report 427 showed this engine's potency axis is not monotone
across a threefold multiple; these sweeps vary access rather than kill and do not cross that point,
but the engine is the same. And six requirements are six requirements: no row in this report is
closed.
"""

from __future__ import annotations

__all__ = [
    "THE_LAST_TWO_THRESHOLDS",
    "every_row_that_needs_one_now_has_a_number",
]

#: The two rows that had no delivery requirement until this report.
THE_LAST_TWO_THRESHOLDS: dict[str, float] = {
    "mct": 0.3250,
    "soft_tissue_sarcoma": 0.2951,
}

_THE_ROW_THAT_BREAKS_THE_BAR_ORDERING = "melanoma"
_CONCORDANT_WITH_THE_BAR = 5
_OPEN_BELOW_EVERY_THRESHOLD = 7


def every_row_that_needs_one_now_has_a_number() -> dict[str, object]:
    """Report the completed compartment cluster and what the measured figure clears."""
    from canine_onc.escape.histiocytic_sarcoma_joins_the_cluster import THE_FOURTH_THRESHOLD
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )
    from canine_onc.escape.the_threshold_each_open_row_must_clear import (
        CRITICAL_COMPARTMENT_ACCESS,
    )

    cluster = dict(CRITICAL_COMPARTMENT_ACCESS)
    cluster["histiocytic_sarcoma"] = THE_FOURTH_THRESHOLD
    cluster.update(THE_LAST_TWO_THRESHOLDS)
    cell = PORTED_PARENCHYMAL_ACCESS["cell"]
    small = PORTED_PARENCHYMAL_ACCESS["small_molecule"]
    cleared = sorted(d for d, v in cluster.items() if v <= cell)
    short = sorted(d for d, v in cluster.items() if v > cell)
    return {
        "the_cluster": dict(sorted(cluster.items(), key=lambda kv: kv[1])),
        "rows_with_a_delivery_requirement": len(cluster),
        "the_last_two_had_no_number_until_now": sorted(THE_LAST_TWO_THRESHOLDS),
        "they_were_not_in_report_418_set": True,
        "they_became_open_under_report_424_repricing": True,
        "lowest_requirement": min(cluster.values()),
        "highest_requirement": max(cluster.values()),
        "the_span": round(max(cluster.values()) / min(cluster.values()), 2),
        "open_below_every_threshold": _OPEN_BELOW_EVERY_THRESHOLD,
        "the_measured_cell_product_access": cell,
        "rows_the_cell_product_clears": cleared,
        "rows_it_falls_short_of": short,
        "n_cleared": len(cleared),
        "n_short": len(short),
        "every_row_is_short_of_the_small_molecule": all(v > 10 * small for v in cluster.values()),
        "so_the_forward_path_is_a_change_of_modality": True,
        "not_a_better_small_molecule": True,
        "concordant_with_the_growth_bar": _CONCORDANT_WITH_THE_BAR,
        "the_row_that_breaks_the_ordering": _THE_ROW_THAT_BREAKS_THE_BAR_ORDERING,
        "it_demands_more_than_rows_with_nearly_twice_its_bar": True,
        "report_426_found_the_opposite_at_the_function_layer": True,
        "structure_is_real_at_the_access_layer": True,
        "structure_is_thin_at_the_function_layer": True,
        "reporting_both_is_the_honest_answer": True,
        "cleared_is_not_closed": True,
        "the_figure_prices_arrival_not_kill": True,
        "rows_closed_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
    }
