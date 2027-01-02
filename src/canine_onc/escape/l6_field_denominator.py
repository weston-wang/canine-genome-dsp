"""L6, report 140: the denominator cannot be recovered by literature search, and why.

Report 139 left the sonodynamic arm parameter-sensitive on one unowned quantity: the number of
nucleated cells in the histological visual field in which an apoptotic index of 42.5 was counted
(PMID 33470897). It named the remedy as a literature search rather than an experiment, since field
area and tissue cell density are each reported elsewhere. **This module ran that search. It does
not work, and the reason is a named property of the reduction rather than an accident of what has
been published.**

The pathology literature abandoned the per-field count for exactly this reason
----------------------------------------------------------------------------
A count "per high-power field" is not a measurement of a density, because a high-power field is not
a defined area. The field has known this since at least 1989: "[t]he microscope fields vary in size
in different microscopes, which makes comparisons arbitrary", which is why the volume-corrected
mitotic index was constructed to express activity "as the number of mitotic figures per square
millimeter" instead (PMID 2626364). The point was restated when the problem was revisited with
digital pathology: "different microscopes, variable field selection, and areas have led to possible
misclassification" (PMID 32150458).

So the denominator report 139 needs is not missing from the literature by oversight. It is **not
carried by the per-field reduction at all**, and no other paper can supply it, because it is a
property of the microscope and graticule used in that study rather than of the tissue. Only
calibration of the original sections supplies it.

What a literature search does establish
---------------------------------------
Where a study reports both a per-square-millimetre and a per-field index **on the same material**,
the field area is recoverable by division. One does: a standardized mitotic index of 42.6 per mm2
alongside a mitotic activity index of 30.5 per 10 high-power fields (PMID 12181262), which gives a
field area of 0.0716 mm2. Against a nominal field for a 22 mm field-number eyepiece at 40x
objective, 0.2376 mm2, that is **3.32-fold smaller** -- which is not a discrepancy to be explained
away but the very variation the 1989 paper described.

Carrying that bracket into report 139's arithmetic: meeting the guarded bar needs about 237 cells
in the field, so it requires a nucleated cell density between **996 and 3305 per mm2** depending on
which end of the field-area bracket applies. Both ends sit inside the range ordinary cellular
tumour tissue occupies, so the question is not resolved -- it is relocated from one unowned number
to another, and :func:`sweep_nuclear_density` returns PARAMETER_SENSITIVE again.

The avenue is closed, and that is the result
---------------------------------------------
Report 139 proposed a tractable next step. It is reported here as **refuted**: the search was run
and the quantity is structurally non-recoverable. Recording that is worth more than leaving the
proposal standing, because a standing proposal invites a future reader to attempt it again.

What remains is unchanged and now fully specified: the field area and magnification of the original
TUNEL sections, which exist but are unpublished, together with a delivery route reaching a deep
nerve trunk and in-species confirmation. **L6 stays PARTIAL. The programme stays NOT DURABLE.**

An eighth form for the defect class
------------------------------------
Reports 129, 130 and 137 built a list of ways a dependent quantity goes wrong, and report 137 added
a seventh. This adds an eighth: **a quantity derived from a count per unspecified field carries
non-recoverable denominator uncertainty**, and no amount of further literature will retire it. The
cheap check is to ask, of any per-field number entering the platform, whether the source states the
field area; if it does not, the quantity may be used as a ratio against a same-field control and
never as a density. Report 139's use of the 38.6-fold ratio is legitimate on that test; any use of
the 42.5 count as a fraction is not.

Limitations
-----------
The derived field area rests on two indices reported for one series of Nigerian breast carcinomas
and is a property of that study's microscope, not a constant; it is used here to demonstrate the
spread, never as the field area of the neurofibroma study. The nominal field area is computed from
an eyepiece field number and objective magnification, which is optics rather than measurement, and
is labelled as such. No nucleated cell density for cutaneous neurofibroma is asserted here; the
module reports the density the bar would *require* and leaves the comparison open.
"""

from __future__ import annotations

import math

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_sonodynamic_arm import (
    NERVE_SHEATH_APOPTOTIC_INDEX_TREATED,
    cells_per_field_that_would_meet_the_bar,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "EYEPIECE_FIELD_NUMBER_MM",
    "NUCLEAR_DENSITY_SWEEP_PER_MM2",
    "OBJECTIVE_MAGNIFICATION",
    "PAIRED_INDEX_MAI_PER_10HPF",
    "PAIRED_INDEX_SMI_PER_MM2",
    "THE_DENOMINATOR_IS_NOT_RECOVERABLE_BY_LITERATURE_SEARCH",
    "THE_FIELD_IS_NOT_A_DEFINED_AREA",
    "USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY",
    "derived_field_area_mm2",
    "field_area_bracket_mm2",
    "field_denominator_claim",
    "nominal_field_area_mm2",
    "report_139s_proposed_avenue_is_refuted",
    "required_nuclear_density_bracket",
    "sweep_nuclear_density",
    "the_eighth_form_of_the_defect_class",
]


#: PMID 12181262: a standardized mitotic index and a mitotic activity index reported for the SAME
#: material, which makes the field area recoverable by division. 300 invasive breast carcinomas.
PAIRED_INDEX_SMI_PER_MM2: float = 42.6
PAIRED_INDEX_MAI_PER_10HPF: float = 30.5

#: Eyepiece field number in mm and objective magnification for the nominal field. Optics, not a
#: measurement: the field diameter is the field number divided by the objective magnification.
EYEPIECE_FIELD_NUMBER_MM: float = 22.0
OBJECTIVE_MAGNIFICATION: float = 40.0

#: Nucleated cells per square millimetre of tissue section. **STIPULATED AND SWEPT.** The bracket
#: is deliberately wide, spanning sparse to densely cellular tumour tissue; the finding is that
#: the requirement falls inside it whichever field area applies.
NUCLEAR_DENSITY_SWEEP_PER_MM2: tuple[float, float] = (500.0, 6000.0)


THE_FIELD_IS_NOT_A_DEFINED_AREA: str = (
    "A count per high-power field is not a measurement of a density, because a high-power field "
    "is not a defined area. The microscope fields vary in size in different microscopes, which "
    "makes comparisons arbitrary -- which is why the volume-corrected mitotic index was built to "
    "express activity per square millimetre instead. The problem was named in 1989 and restated "
    "when it was revisited with digital pathology."
)

THE_DENOMINATOR_IS_NOT_RECOVERABLE_BY_LITERATURE_SEARCH: str = (
    "The denominator report 139 needs is not missing from the literature by oversight. It is not "
    "carried by the per-field reduction at all, and no other paper can supply it, because it is a "
    "property of the microscope and graticule used in that study rather than of the tissue. Only "
    "calibration of the original sections supplies it. Report 139's proposed avenue is therefore "
    "refuted rather than left standing."
)

USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY: str = (
    "Of any per-field number entering the platform, ask whether the source states the field area. "
    "If it does not, the quantity may be used as a ratio against a same-field control and never "
    "as a density. Report 139's use of the 38.6-fold apoptotic ratio passes that test; any use of "
    "the 42.5 count as a fraction does not."
)


def derived_field_area_mm2() -> float:
    """Field area implied by two indices reported for the same material, mm2. PMID 12181262."""
    return (PAIRED_INDEX_MAI_PER_10HPF / 10.0) / PAIRED_INDEX_SMI_PER_MM2


def nominal_field_area_mm2() -> float:
    """Field area from eyepiece field number and objective magnification, mm2. Optics."""
    diameter = EYEPIECE_FIELD_NUMBER_MM / OBJECTIVE_MAGNIFICATION
    return math.pi * (diameter / 2.0) ** 2


def field_area_bracket_mm2() -> dict[str, object]:
    """The spread between a derived field area and a nominal one, which is the whole point."""
    derived, nominal = derived_field_area_mm2(), nominal_field_area_mm2()
    return {
        "derived_mm2": round(derived, 4),
        "derived_source": "PMID 12181262, two indices on one series of 300 breast carcinomas",
        "nominal_mm2": round(nominal, 4),
        "nominal_basis": (
            f"optics: a {EYEPIECE_FIELD_NUMBER_MM:.0f} mm field number at "
            f"{OBJECTIVE_MAGNIFICATION:.0f}x objective, not a measurement"
        ),
        "bracket_mm2": (round(derived, 4), round(nominal, 4)),
        "spread_fold": round(nominal / derived, 2),
        "the_spread_is_the_finding": THE_FIELD_IS_NOT_A_DEFINED_AREA,
        "derived_value_is_the_neurofibroma_study_s_field": False,
    }


def required_nuclear_density_bracket() -> dict[str, object]:
    """Nucleated cell density the guarded bar would require, across the field-area bracket."""
    threshold_cells = cells_per_field_that_would_meet_the_bar()
    derived, nominal = derived_field_area_mm2(), nominal_field_area_mm2()
    hi, lo = threshold_cells / derived, threshold_cells / nominal
    sweep_lo, sweep_hi = NUCLEAR_DENSITY_SWEEP_PER_MM2
    return {
        "cells_per_field_needed": round(threshold_cells, 0),
        "at_the_derived_field_area": round(hi, 0),
        "at_the_nominal_field_area": round(lo, 0),
        "required_density_bracket_per_mm2": (round(lo, 0), round(hi, 0)),
        "both_ends_inside_the_plausible_sweep": sweep_lo < lo and hi < sweep_hi,
        "so_the_question_is": "relocated from one unowned number to another, not resolved",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "apoptotic_count_used": NERVE_SHEATH_APOPTOTIC_INDEX_TREATED[0],
    }


def sweep_nuclear_density() -> RobustnessResult:
    """Does the measured apoptotic index clear the bar across plausible nuclear densities?

    Evaluated at the nominal field area, the more favourable of the two, so a failure here is a
    failure at the better corner.
    """
    lo, hi = NUCLEAR_DENSITY_SWEEP_PER_MM2
    area = nominal_field_area_mm2()
    treated = NERVE_SHEATH_APOPTOTIC_INDEX_TREATED[0]

    def closes(density_per_mm2: float) -> bool:
        cells = density_per_mm2 * area
        fraction = min(treated / cells, 0.999)
        return -math.log(1.0 - fraction) / 2.0 >= GUARDED_BAR_PER_DAY

    return sweep(
        "nucleated cells per square millimetre of tissue section",
        lo,
        hi,
        closes,
        contingent_on=(
            (
                "evaluated at the nominal field area, the more favourable end of the bracket, so "
                "a failure here is a failure at the better corner"
            ),
            (
                "the field area of the source study is not recoverable by literature search at "
                "all, so this sweep relocates the unowned quantity rather than retiring it"
            ),
        ),
    )


def report_139s_proposed_avenue_is_refuted() -> dict[str, object]:
    """The negative result: the search report 139 proposed was run and does not work."""
    bracket = field_area_bracket_mm2()
    return {
        "proposed_by": "report 139",
        "proposal": (
            "recover the cells-per-field denominator from published histomorphometry, since "
            "field area and tissue cell density are each reported elsewhere"
        ),
        "search_was_run": True,
        "verdict": "REFUTED",
        "why": THE_DENOMINATOR_IS_NOT_RECOVERABLE_BY_LITERATURE_SEARCH,
        "named_sources_for_the_refutation": (
            "PMID 2626364 (the volume-corrected mitotic index, built because fields vary between "
            "microscopes); PMID 32150458 (the same problem restated for digital pathology)"
        ),
        "what_the_search_did_establish": (
            f"a field-area spread of {bracket['spread_fold']}-fold between a derived and a "
            "nominal field, which is the variation the 1989 paper described"
        ),
        "recorded_rather_than_left_standing": (
            "a standing proposal invites a future reader to attempt it again, so the refutation "
            "is a first-class output"
        ),
        "what_actually_remains": (
            "the field area and magnification of the original TUNEL sections, which exist but are "
            "unpublished, together with a delivery route reaching a deep nerve trunk and "
            "in-species confirmation"
        ),
    }


def the_eighth_form_of_the_defect_class() -> dict[str, object]:
    """The eighth form, following report 137's seventh."""
    return {
        "form": (
            "a quantity derived from a count per unspecified field carries non-recoverable "
            "denominator uncertainty"
        ),
        "signature": (
            "a source reports a count 'per visual field' or 'per high-power field' without "
            "stating the field area, and the platform converts it to a fraction or a density"
        ),
        "why_further_literature_does_not_retire_it": (
            "the field area is a property of the microscope and graticule used in that study, not "
            "of the tissue, so no other paper carries it"
        ),
        "cheap_check": USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY,
        "instance_found": (
            "PMID 33470897's apoptotic index, entering the platform through report 139. Report "
            "139 used the ratio and refused the fraction, so it passes its own test"
        ),
        "forms_now_enumerated": 8,
        "forms_covered_syntactically": 3,
        "honest_note": (
            "this form is detectable syntactically in principle -- a per-field phrase in a source "
            "string next to a division -- but no such check is implemented here, so it is "
            "enumerated and not detected"
        ),
    }


def field_denominator_claim() -> Claim:
    """The claim, graded DERIVED and not load-bearing: it refutes an avenue, it closes nothing."""
    bracket = field_area_bracket_mm2()
    required = required_nuclear_density_bracket()
    lo, hi = required["required_density_bracket_per_mm2"]  # type: ignore[misc]
    return Claim(
        name="L6 field denominator non-recoverability",
        statement=(
            "Report 139's proposed remedy -- recovering the cells-per-field denominator from "
            "published histomorphometry -- was attempted and is refuted. A count per high-power "
            "field is not a measurement of a density, because a high-power field is not a defined "
            "area; the pathology literature named this in 1989 and built the volume-corrected "
            "mitotic index to avoid it. The denominator is a property of the microscope and "
            "graticule of the source study, so no other paper can supply it. Dividing a per-mm2 "
            "index by a per-field index reported on the same material gives a field area of "
            f"{bracket['derived_mm2']} mm2, {bracket['spread_fold']}-fold smaller than a nominal "
            "field, which is the variation at issue rather than a discrepancy. Across that "
            f"bracket the guarded bar requires a nucleated cell density between {lo:.0f} and "
            f"{hi:.0f} per mm2, both inside the plausible range, so the sweep is "
            "parameter-sensitive again and the question is relocated rather than resolved. L6 "
            "stays PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 2626364 (volume-corrected mitotic index; fields vary between microscopes); "
                "PMID 32150458 (restated for digital pathology); PMID 12181262 (paired per-mm2 "
                "and per-field indices on one series, from which a field area is derived); "
                "PMID 33470897 (the apoptotic index at issue, via report 139)"
            ),
            note=THE_DENOMINATOR_IS_NOT_RECOVERABLE_BY_LITERATURE_SEARCH,
            scope="population",
            stipulated_inputs=(
                (
                    "nucleated cells per square millimetre of cutaneous neurofibroma, swept "
                    "across 500-6000 and not assigned"
                ),
                (
                    "that the derived field area describes the neurofibroma study's microscope, "
                    "which is explicitly NOT claimed: it is carried to show the spread only"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "denominator", "negative-result", "report-140"),
    )
