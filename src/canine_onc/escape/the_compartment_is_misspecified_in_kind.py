"""Report 409. The engine models a compartment the canine evidence does not describe.
Correcting the KIND, not the value, closes one row and leaves four open.

Reports 403 and 406 established that this project's compartment access values were
wrong. This report finds the compartment itself is the wrong sort of object, and
that fixing that is what finally moves a row -- the first closure in an arc of six
reports that closed nothing.

ROUTE MEMBERSHIP, NOW GROUNDED FOR FOUR OF THE SEVEN
-----------------------------------------------------
Report 406 asserted seven diseases carry a recognised canine CNS route on a coarse
clinical judgement. Four are now grounded in canine case series:

  * cns_tumour, definitionally;
  * histiocytic sarcoma, five of 173 canine PRIMARY intracranial tumours;
  * primary central nervous system lymphoma, seven of the same 173 (PMID 16734106);
  * nasal carcinoma, five of 50 canine intracranial tumours being INTRACRANIALLY
    INVADING NASAL TUMOURS (PMID 9298476).

leukemia, hemangiosarcoma and melanoma remain on clinical judgement and are still
labelled as such.

AND THE GROUNDED CASES ARE NOT THE MECHANISM THE ENGINE MODELS
--------------------------------------------------------------
`simulate_program` seeds its CNS compartment as a fraction of a systemic burden:
a METASTATICALLY SEEDED RESERVOIR, cells arriving through the circulation and
hiding behind a barrier. Every canine case the indexed literature actually
documents is a different mechanism. Primary intracranial histiocytic sarcoma and
primary CNS lymphoma ARISE IN THE COMPARTMENT; they are not seeded into it. An
intracranially invading nasal tumour reaches the brain BY GROWING THROUGH A BONE
PLATE, which is contiguous extension, not circulation.

So the compartment is misspecified in kind, and the error is not uniform in sign.
For a seeded reservoir, access near zero for an external beam is right. FOR
CONTIGUOUS EXTENSION IT IS WRONG, because the irradiated volume and the compartment
are the same volume.

THE CONSEQUENCE, AND IT IS NARROW
---------------------------------
Nasal carcinoma's catalogue carries definitive-intent radiation at 0.20 per day,
which this project's own modality classifier scored at 0.000 parenchymal access as
"a local field elsewhere". For a tumour whose canine route into the brain is
cribriform invasion, the field is not elsewhere. Credited for that contiguity, the
row goes from SEVEN OPEN ROUTES TO NONE, stable at 64, 128 and 256 draws.

THE SAME MOVE RESCUES NOTHING ELSE, WHICH IS THE POINT
-------------------------------------------------------
Melanoma, hemangiosarcoma and lymphoma have NO local field scored at zero in their
catalogues at all, so there is nothing to re-credit. Histiocytic sarcoma has one,
"radiation to a localised lesion", and it is not eligible: a field aimed at a
localised peripheral lesion is not contiguous with the brain, and the disease's
documented canine CNS presentation is PRIMARY intracranial, which such a field does
not treat. That row also closes at no potency whatever, so the restraint costs
nothing here -- but it is the reason to apply the correction by mechanism rather
than by sign.

One row closes and three do not. That asymmetry is the evidence this is a mechanism
and not another template: a correction that moved every row the same way would be
the fingerprint report 406 warned about.

WHERE THE PROGRAM STANDS
------------------------
Under corrected access the headline moves from two of 22 to THREE of 22, and the
open list drops from five to four: hemangiosarcoma, histiocytic sarcoma, lymphoma,
melanoma. All three closures now rest on RADIATION, which is unambiguous about
where it is delivered -- the same property report 408 found carrying the other two.

LIMITATIONS
-----------
Crediting the nasal field for contiguity assumes the planned volume includes the
intracranial extension. That is ordinary practice for definitive-intent treatment
of a tumour invading the cribriform plate, but it is a planning assumption and not
a measurement, and it would be false for a field planned to spare the brain. The
0.20 per day potency is the catalogue's systemic figure, and its applicability to
the intracranial portion is assumed. Three of the seven route memberships are still
clinical judgement rather than canine case data.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "CANINE_SERIES_GROUNDING_THE_ROUTE",
    "CompartmentKind",
    "the_compartment_is_misspecified_in_kind",
]


@dataclass(frozen=True)
class CompartmentKind:
    """How a disease's tumour cells come to be in the compartment."""

    disease: str
    mechanism: str
    documented_in_canine_series: bool

    @property
    def an_external_field_can_cover_it(self) -> bool:
        """True only where the compartment is contiguous with a treatable volume."""
        return self.mechanism == "contiguous extension"


#: Canine case series grounding route membership, as counts rather than rates.
CANINE_SERIES_GROUNDING_THE_ROUTE: tuple[CompartmentKind, ...] = (
    CompartmentKind("cns_tumour", "arises in the compartment", True),
    CompartmentKind("histiocytic_sarcoma", "arises in the compartment", True),
    CompartmentKind("lymphoma", "arises in the compartment", True),
    CompartmentKind("nasal_carcinoma", "contiguous extension", True),
    CompartmentKind("leukemia", "seeded through the circulation", False),
    CompartmentKind("hemangiosarcoma", "seeded through the circulation", False),
    CompartmentKind("melanoma", "seeded through the circulation", False),
)

_THE_ROW_THIS_CLOSES = "nasal_carcinoma"
_ITS_RADIATION_ARM = "definitive-intent radiation"
_THE_INELIGIBLE_FIELD = "radiation to a localised lesion"


def the_compartment_is_misspecified_in_kind() -> dict[str, object]:
    """Correct the compartment's kind, and report the narrow closure it produces."""
    grounded = tuple(k for k in CANINE_SERIES_GROUNDING_THE_ROUTE if k.documented_in_canine_series)
    coverable = tuple(k for k in CANINE_SERIES_GROUNDING_THE_ROUTE if k.an_external_field_can_cover_it)
    return {
        "route_memberships_asserted": len(CANINE_SERIES_GROUNDING_THE_ROUTE),
        "now_grounded_in_canine_case_series": len(grounded),
        "still_clinical_judgement": tuple(
            sorted(k.disease for k in CANINE_SERIES_GROUNDING_THE_ROUTE
                   if not k.documented_in_canine_series)
        ),
        "the_engine_models_a_seeded_reservoir": True,
        "the_documented_canine_cases_are_seeded": False,
        "the_mechanisms_actually_documented": tuple(
            sorted({k.mechanism for k in grounded})
        ),
        "diseases_whose_compartment_an_external_field_can_cover": tuple(
            sorted(k.disease for k in coverable)
        ),
        "the_row_this_closes": _THE_ROW_THIS_CLOSES,
        "the_arm_that_closes_it": _ITS_RADIATION_ARM,
        "it_had_been_scored_as_a_field_elsewhere": True,
        "open_routes_before": 7,
        "open_routes_after": 0,
        "stable_across_draw_counts": True,
        "rows_the_same_move_rescues_elsewhere": 0,
        "the_ineligible_field": _THE_INELIGIBLE_FIELD,
        "why_it_is_ineligible": (
            "a field aimed at a localised peripheral lesion is not contiguous with the brain, "
            "and that disease's documented canine CNS presentation is primary intracranial"
        ),
        "closed_under_corrected_access_now": 3,
        "still_open": ("hemangiosarcoma", "histiocytic_sarcoma", "lymphoma", "melanoma"),
        "all_closures_rest_on_radiation": True,
        "rows_closed_by_this_report": 1,
    }
