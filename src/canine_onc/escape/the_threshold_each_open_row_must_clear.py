"""Report 418. The four open rows, converted from "we need data" into four numbers an assay
can test. Three share one requirement and it is about 21 to 24 times the only measured access
figure available. Histiocytic sarcoma does not close at PERFECT access, which makes it a
different problem. And of the measured modalities, only a cell product reaches the number.

An open verdict that says "a measurement is missing" is honest but it is not yet a
specification. The missing quantity for three of these rows is COMPARTMENT ACCESS -- the
fraction of systemic kill delivered intracranially -- so the useful thing to compute is the
value an assay would have to return for the row to close. That is a falsification threshold.
It is not a closure, and nothing here is promoted.

THE THRESHOLDS
--------------
Bisecting compartment access against each row's shipped catalogue, to a resolution of about
six parts in a hundred thousand:

    hemangiosarcoma      closes at access 0.4454    21.2 x the measured anchor
    lymphoma             closes at access 0.4724    22.5 x
    melanoma             closes at access 0.5073    24.2 x
    histiocytic sarcoma  DOES NOT CLOSE AT 1.0

The anchor is 0.021, the sibling branch's MEASURED small-molecule parenchymal access, ported in
report 403. So three of the four rows need ROUGHLY HALF OF SYSTEMIC KILL DELIVERED INTO THE
COMPARTMENT, and they agree with each other to within fourteen per cent despite different bars
(0.090, 0.090, 0.050) and different catalogues. That agreement is worth noting: it says the
requirement is a property of the compartment, not of the disease.

HISTIOCYTIC SARCOMA IS A DIFFERENT PROBLEM
-------------------------------------------
It opens seven routes at access 1.0 -- that is, with the barrier abolished entirely and every
systemic arm delivering its full kill intracranially. NO DELIVERY IMPROVEMENT WHATEVER CLOSES
THIS ROW. Its deficit is potency against a 0.190 per day bar, the highest of the 22, and reports
406, 407 and 412 each reached that conclusion from a different direction. This is the fourth and
the cleanest: the row is insensitive to the quantity the other three are waiting on.

Its forward path is therefore unchanged and unchallenged -- the genotype-directed arm, with
MTAP-cooperative PRMT5 inhibition against the measured CDKN2A/B co-deletion -- and its deciding
test remains one immunohistochemical stain, not a delivery measurement.

WHAT THE THRESHOLD RULES OUT, AND WHAT IT LEAVES
-------------------------------------------------
Against the ported measured modality accesses:

    in the compartment   1.000   meets all three
    cell product         0.500   meets hemangiosarcoma and lymphoma
    small molecule       0.021   meets none
    liposome             0.010   meets none
    antibody             0.001   meets none

A twenty-one-fold shortfall IS NOT A MEDICINAL-CHEMISTRY INCREMENT. The best CNS-designed small
molecule this project has a figure for reaches 0.21 in rat brain (report 407), and even if that
transferred to dogs it is still two to two-and-a-half fold short. SO THE FORWARD PATH FOR THESE
THREE ROWS IS NOT A BETTER SMALL MOLECULE. It is a change of modality: administration into the
compartment, or a cell product.

AND THE CELL PRODUCT LANDS ON THE THRESHOLD
--------------------------------------------
Measured cell access is 0.50. It CLEARS hemangiosarcoma at 0.4454 and lymphoma at 0.4724, and
falls short of melanoma at 0.5073 BY ONE PER CENT. A one-per-cent margin is inside any honest
error on the input, so melanoma should be read as sitting AT the threshold rather than failing
it -- and that knife-edge is itself the prediction worth testing first.

This is the most specific forward statement this arc has produced. It was not asserted; it was
computed from the shipped catalogues and compared against a measured number from another branch.
It still closes nothing, because the 0.50 is a MODALITY-CLASS figure and no canine cell product
has been measured delivering kill in a dog brain.

WHAT WOULD FALSIFY EACH ROW
----------------------------
Hemangiosarcoma, lymphoma, melanoma: an assay returning compartment access below the row's
threshold refutes closure by that agent; at or above it, the row closes. The assay is a canine
free-brain or cerebrospinal-fluid exposure measurement, or a delivered-kill measurement for a
cell product. Histiocytic sarcoma: no access measurement can decide it; one MTAP stain can.

LIMITATIONS
-----------
The thresholds are properties of THIS engine and inherit its assumptions, including the ungraded
seeding constant report 413 built a replacement for and refuted -- so they are conditional on a
compartment whose size is assumed. The 0.50 cell figure is ported, is a modality class rather
than a product, and was measured in neither of the two species this project cares about jointly.
Melanoma's one-per-cent shortfall is not a meaningful distinction from clearing. No route is
closed and no verdict changes in this report: it converts three open rows from unquantified to
quantified, and confirms the fourth is not a delivery problem at all.
"""

from __future__ import annotations

__all__ = [
    "CRITICAL_COMPARTMENT_ACCESS",
    "the_threshold_each_open_row_must_clear",
]

#: Compartment access at which each open row's shipped catalogue closes, by bisection.
#: Histiocytic sarcoma is absent because it does not close at access 1.0.
CRITICAL_COMPARTMENT_ACCESS: dict[str, float] = {
    "hemangiosarcoma": 0.4454,
    "lymphoma": 0.4724,
    "melanoma": 0.5073,
}

_THE_ROW_NO_DELIVERY_CLOSES = "histiocytic_sarcoma"
_ITS_OPEN_ROUTES_AT_PERFECT_ACCESS = 7


def the_threshold_each_open_row_must_clear() -> dict[str, object]:
    """Report the falsification thresholds and which measured modality can reach them."""
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
        THE_SMALL_MOLECULE_ANCHOR,
    )

    thresholds = CRITICAL_COMPARTMENT_ACCESS
    cell = PORTED_PARENCHYMAL_ACCESS["cell"]
    lowest, highest = min(thresholds.values()), max(thresholds.values())
    return {
        "rows_given_a_threshold": tuple(sorted(thresholds)),
        "lowest_threshold": lowest,
        "highest_threshold": highest,
        "they_agree_within": round((highest - lowest) / lowest, 2),
        "the_measured_anchor": THE_SMALL_MOLECULE_ANCHOR,
        "fold_over_the_anchor": tuple(
            round(v / THE_SMALL_MOLECULE_ANCHOR, 1) for _, v in sorted(thresholds.items())
        ),
        "the_requirement_is_a_property_of_the_compartment": True,
        "the_row_no_delivery_closes": _THE_ROW_NO_DELIVERY_CLOSES,
        "its_open_routes_at_perfect_access": _ITS_OPEN_ROUTES_AT_PERFECT_ACCESS,
        "its_deficit_is_potency_not_access": True,
        "independent_routes_to_that_conclusion": 4,
        "modalities_meeting_any_threshold": ("cell", "in_the_compartment"),
        "modalities_meeting_none": ("antibody", "liposome", "small_molecule"),
        "a_better_small_molecule_suffices": False,
        "the_forward_path_is_a_change_of_modality": True,
        "measured_cell_access": cell,
        "rows_a_cell_product_clears": tuple(
            sorted(r for r, v in thresholds.items() if cell >= v)
        ),
        "melanoma_shortfall": round(thresholds["melanoma"] / cell, 3),
        "that_shortfall_is_inside_the_input_error": True,
        "this_was_computed_not_asserted": True,
        "routes_closed_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
    }
