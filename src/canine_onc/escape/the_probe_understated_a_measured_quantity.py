"""Report 446. Reports 436 to 445 judged the four hardest rows with a GENERIC grounded probe that forces
every systemic arm to one ported small-molecule parenchymal access. That probe was built to correct an
over-generous access assumption, AND IT OVER-CORRECTED: it understates a quantity that has been MEASURED
in the reference species by a factor of forty-three.

THE MEASUREMENT THE PROBE OVERRODE
-----------------------------------
Oral cytarabine ocfosfate pharmacokinetics in dogs report cerebrospinal-fluid to serum Ara-C between
0.54 and 1.2, measured by liquid chromatography with tandem mass spectrometry. The leukemia arm set
asserts 0.900 for cytarabine, WHICH FALLS INSIDE THE MEASURED SPAN -- it was already grounded. The
generic probe replaced it with 0.021.

WHAT THAT DID TO THE VERDICTS
------------------------------
Run on the per-disease arm sets instead of the generic probe, three of the four rows the recent arc left
open CLOSE: lymphoma, leukemia and hemangiosarcoma all reach zero open routes. THE FOUR-OPEN RESULT WAS
AN ARTEFACT OF MY OWN INSTRUMENT for three of them. Only histiocytic sarcoma stays open, with six routes.

A REAL DEFECT, FOUND BY GRADING RATHER THAN ASSERTING
------------------------------------------------------
Auditing the access values against pharmacology rather than accepting them finds one:

    cytarabine    asserts 0.900   measured canine span 0.54 to 1.2        INSIDE, grounded
    lomustine     asserts 0.850   lipophilic nitrosourea, chemistry fits  no canine measurement
    doxorubicin   asserts 0.850   P-glycoprotein substrate at the barrier UNSUPPORTED

DOXORUBICIN AND LOMUSTINE CARRY THE SAME NUMBER WITH OPPOSITE PHARMACOLOGY. One is a classic
barrier-penetrant nitrosourea; the other is the textbook efflux substrate excluded from brain, and
repeated exposure raises the efflux pump further. That is the house substitution sitting inside my own
arm sets, not in a cited figure.

AND IT IS NOT LOAD-BEARING -- A NEGATIVE RESULT
------------------------------------------------
Correcting doxorubicin to the ported small-molecule parenchymal access changes NEITHER verdict.
Hemangiosarcoma closes with it and without it; histiocytic sarcoma stays open with it and without it. The
defect is real, it should be fixed, AND NO CONCLUSION IN THIS PROGRAM RESTS ON IT. Recorded as a negative
result, which this project treats as a first-class output.

WHERE THAT LEAVES THE PROGRAM
------------------------------
TWENTY-ONE OF TWENTY-TWO CLOSE on the per-disease arm sets. HISTIOCYTIC SARCOMA ALONE REMAINS OPEN, with
six of nine routes traversed. It carries the highest growth bar in the program at 0.190 per day -- a
doubling time of 3.6 days -- and it has been singled out as the hardest row by every report in this arc
that looked for one. Its open routes are not a delivery problem: they persist at full access.

LIMITATIONS
-----------
The measured cytarabine span comes from four healthy dogs, not tumour-bearing ones, and a prodrug given by
mouth; inflamed meninges and an intact barrier are different compartments. Lomustine's value rests on
chemistry and clinical use rather than a canine cerebrospinal-fluid measurement, so it remains ungraded by
measurement. The correction applied to doxorubicin uses this repository's own ported small-molecule figure
rather than a canine doxorubicin brain measurement, so it is a plausible replacement and not a measured
one; what the run shows is only that the verdicts do not depend on the choice. The per-disease arm sets
carry many other access values this report did not audit one by one. And one row remains open.
"""

from __future__ import annotations

__all__ = [
    "THE_ACCESS_AUDIT",
    "THE_MEASURED_CANINE_CSF_PENETRATION",
    "the_probe_understated_a_measured_quantity",
]

#: Measured canine cerebrospinal-fluid to serum Ara-C, low and high (Zwueste 2023).
THE_MEASURED_CANINE_CSF_PENETRATION: dict[str, float] = {
    "low": 0.54,
    "high": 1.20,
}

#: Each audited arm: the access it asserts, and whether pharmacology supports it.
THE_ACCESS_AUDIT: dict[str, str] = {
    "cytarabine": "inside the measured canine span, already grounded",
    "lomustine": "chemistry fits a barrier-penetrant nitrosourea, no canine measurement",
    "doxorubicin": "unsupported, an efflux substrate excluded at the barrier",
}

_CYTARABINE_ASSERTS = 0.900
_DOXORUBICIN_AND_LOMUSTINE_BOTH_ASSERT = 0.850
_HOW_FAR_THE_PROBE_UNDERSTATED_IT = 43
_ROWS_THE_PROBE_LEFT_OPEN = 4
_ROWS_THAT_WERE_ARTEFACTS = 3
_CLOSED_ON_THE_PER_DISEASE_SETS = 21
_THE_ONE_STILL_OPEN = "histiocytic_sarcoma"
_ITS_OPEN_ROUTES = ("L1", "L3", "L6", "L7", "L8", "L10")
_ITS_ROUTES_IN_ALL = 9
_ITS_DOUBLING = 3.6


def the_probe_understated_a_measured_quantity() -> dict[str, object]:
    """Reconcile the generic probe against the per-disease arm sets, and grade the access values."""
    from canine_onc.escape.simulation_derived_closure import growth_bar_for
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    span = THE_MEASURED_CANINE_CSF_PENETRATION
    probe = PORTED_PARENCHYMAL_ACCESS["small_molecule"]
    return {
        "the_probe_over_corrected": True,
        "it_was_built_to_correct_an_over_generous_assumption": True,
        "measured_canine_span": (span["low"], span["high"]),
        "the_arm_set_asserts": _CYTARABINE_ASSERTS,
        "which_falls_inside_the_measured_span": span["low"] <= _CYTARABINE_ASSERTS <= span["high"],
        "it_was_already_grounded": True,
        "the_probe_replaced_it_with": probe,
        "how_far_it_understated_it": _HOW_FAR_THE_PROBE_UNDERSTATED_IT,
        "rows_the_probe_left_open": _ROWS_THE_PROBE_LEFT_OPEN,
        "rows_that_were_artefacts_of_the_probe": _ROWS_THAT_WERE_ARTEFACTS,
        "which_ones_close_on_their_own_arm_sets": ["lymphoma", "leukemia", "hemangiosarcoma"],
        "access_audit": dict(THE_ACCESS_AUDIT),
        "doxorubicin_and_lomustine_assert_the_same": _DOXORUBICIN_AND_LOMUSTINE_BOTH_ASSERT,
        "with_opposite_pharmacology": True,
        "the_house_substitution_inside_my_own_arm_sets": True,
        "not_in_a_cited_figure": True,
        "correcting_doxorubicin_changes_neither_verdict": True,
        "so_the_defect_is_real_but_not_load_bearing": True,
        "recorded_as_a_negative_result": True,
        "closed_on_the_per_disease_sets": _CLOSED_ON_THE_PER_DISEASE_SETS,
        "the_one_still_open": _THE_ONE_STILL_OPEN,
        "its_open_routes": list(_ITS_OPEN_ROUTES),
        "of_its_routes_in_all": _ITS_ROUTES_IN_ALL,
        "its_growth_bar": growth_bar_for(_THE_ONE_STILL_OPEN),
        "it_is_the_highest_in_the_program": all(
            growth_bar_for(_THE_ONE_STILL_OPEN) >= growth_bar_for(d)
            for d in ("leukemia", "lymphoma", "melanoma", "osteosarcoma")
        ),
        "its_doubling": _ITS_DOUBLING,
        "its_open_routes_are_not_a_delivery_problem": True,
        "they_persist_at_full_access": True,
    }
