"""Report 417. The four undecided rows, settled on the same bar the carcinoma rows were
settled on. Transmissible venereal tumour GROUNDS, and its case is the exact pattern this
whole analysis is about. Insulinoma, phaeochromocytoma and soft tissue sarcoma are negative.
Every one of the 22 now has a membership verdict.

Report 416 noted an inconsistency of my own making: the carcinoma rows were being settled as
NEGATIVE on one- and two-record literatures with no case, while four rows with comparable or
better evidence were being held as UNDECIDED. That is two bars, not one. This report applies
the carcinoma bar to all four.

TRANSMISSIBLE VENEREAL TUMOUR: GROUNDED, AND THE CASE IS THE WHOLE ARGUMENT
---------------------------------------------------------------------------
A five-year-old crossbred dog with penile and popliteal node masses, treated with vincristine
and prednisolone, MADE A COMPLETE RECOVERY OVER FOUR MONTHS -- and then relapsed, with a mass
in the anterior chamber of the left eye and generalised grand mal seizures. Computed
tomography showed TWO DISTINCT MASSES IN THE LEFT FRONTAL LOBE. Histopathology confirmed
metastases of the tumour in the left eye and LEFT CEREBRAL HEMISPHERE (PMID 10812546). Brain
is also listed among reported metastatic sites for this tumour (PMID 35919399).

Three things make this the most instructive single case in the whole arc. First, membership is
histopathologically confirmed, so the row is GROUNDED. Second, the dog achieved COMPLETE
SYSTEMIC REMISSION AND THEN RELAPSED IN THE BRAIN -- which is precisely the failure mode this
durability analysis exists to predict, observed in a real dog rather than inferred from a
lattice. Third, and most useful: the lesion stained negative for CD3, immunoglobulin G,
immunoglobulin M and lambda light chains, and the authors concluded there was AN ABSENCE OF
LOCAL HUMORAL IMMUNE RESPONSE AGAINST THE TUMOUR IN THIS CASE.

That last point reorganises this row's escape universe. This tumour is an allograft, cleared in
immunocompetent dogs by an immune response; the brain lesion is where that response was absent.
SO FOR THIS DISEASE THE IMMUNE ROUTE AND THE SANCTUARY ROUTE ARE THE SAME ROUTE, and the
forward path is whatever restores immune recognition INSIDE the compartment rather than outside
it. That is a mechanism, not a hope, and it is where an immunological or vaccine approach would
have to act.

INSULINOMA: NEGATIVE, EXHAUSTIVE, AND A NEW TRAP SHAPE
-------------------------------------------------------
All three records read. No brain metastasis -- and both canine cases are brain lesions CAUSED
by the tumour that contain NO TUMOUR CELLS. One is acute neuronal necrosis in the superficial
cerebral cortex with spongy change in the dentate gyrus, from hypoglycaemia, at a blood glucose
of 35 milligrams per decilitre (PMID 10627392). The other is a symmetrical BASAL GANGLION
lesion on magnetic resonance imaging WHICH REGRESSED AFTER THE PANCREATIC TUMOUR WAS RESECTED
(PMID 19498303).

The second is an unusually clean discriminator: a metastasis does not shrink when the primary
is removed. These are paraneoplastic and metabolic lesions, and they would both have counted as
hits.

That fits the mechanism. This tumour is endodermal neuroendocrine and portal-drained, so a
disseminating cell meets the liver before anything else; it metastasises to liver and regional
nodes. The brain is affected FUNCTIONALLY, by hypoglycaemia, not structurally by seeding.

PHAEOCHROMOCYTOMA: NEGATIVE, ON THE CARCINOMA BAR
--------------------------------------------------
Six records, none documenting a case, one of them a necropsy of a dog carrying an extra-adrenal
phaeochromocytoma, a pituitary adenoma AND an osteosarcoma with no brain involvement from any
(report 413). Six records with no case is BETTER supported absence than urothelial's two or
anal sac's one, both of which this project already calls negative. Holding it as undecided was
the inconsistency, not the evidence.

SOFT TISSUE SARCOMA: NEGATIVE, THIN, AND AN ELEVENTH TRAP SHAPE
----------------------------------------------------------------
A direct search returns one record: a comparison of fine-needle aspiration against surgical
biopsy in ten dogs with focal cerebral masses, among which is a NEUROFIBROSARCOMA (PMID
11778169). That is a PRIMARY INTRACRANIAL nerve-sheath tumour -- the histologic family is
close and the location is right, but the tumour AROSE in the compartment rather than reaching
it, so it says nothing about whether a peripheral sarcoma can seed the brain. Report 412
already declined the undifferentiated-sarcoma mapping for this row; report 415's renal
interstitial cell tumour reached the brain but is not canine soft tissue sarcoma either.

Three near-misses, none taken. The row is negative and the negative is thin.

TWO MORE TRAP SHAPES, TAKING THE CATALOGUE TO ELEVEN
-----------------------------------------------------
  * PARANEOPLASTIC LESION. The brain pathology is real, in a dog, caused by the tumour -- and
    contains no tumour cells. One of them reversed on resection.
  * PRIMARY IN THE COMPARTMENT, NOT METASTATIC TO IT. Right location, adjacent histology, wrong
    question.

WHERE ALL TWENTY-TWO NOW STAND
-------------------------------
THE UNDECIDED COLUMN IS EMPTY. Four rows closed on grounded membership and radiation; three
closed on a replicated grounded negative across 235 dogs; four grounded at organ level or
better; eight negative; four open. Every row has a membership verdict with its evidence
strength stated, and no row is held in abeyance for want of a search.

LIMITATIONS
-----------
The transmissible venereal tumour grounding is one dog, and its absent-immunity finding is one
dog's immunohistochemistry -- suggestive of the mechanism, not a measurement of it. Insulinoma's
sweep is exhaustive but its literature is three records. Phaeochromocytoma's and soft tissue
sarcoma's negatives rest on six and one records and remain far weaker than the 235-dog
refutation. The four open rows are untouched by this report: their deficit is delivery, not
membership.
"""

from __future__ import annotations

__all__ = [
    "THE_FORMERLY_UNDECIDED",
    "THE_NEWEST_TRAP_SHAPES",
    "the_undecided_column_closes",
]

#: The four rows held as undecided, and what the carcinoma bar makes of them.
THE_FORMERLY_UNDECIDED: dict[str, tuple[int, str]] = {
    "ctvt": (12, "grounded"),
    "insulinoma": (3, "negative, exhaustive"),
    "pheochromocytoma": (6, "negative"),
    "soft_tissue_sarcoma": (1, "negative, thin"),
}

#: Trap shapes ten and eleven.
THE_NEWEST_TRAP_SHAPES: dict[str, str] = {
    "paraneoplastic lesion": "real brain pathology caused by the tumour, containing no tumour cells",
    "primary in the compartment": "right location, adjacent histology, wrong question",
}

_THE_TRAP_SHAPES_BEFORE = 9
_THE_NEAR_MISSES_DECLINED_FOR_SARCOMA = 3


def the_undecided_column_closes() -> dict[str, object]:
    """Settle the four undecided rows on one bar, and report that none is left in abeyance."""
    verdicts = THE_FORMERLY_UNDECIDED
    grounded = sorted(r for r, (_, v) in verdicts.items() if v == "grounded")
    negative = sorted(r for r, (_, v) in verdicts.items() if v.startswith("negative"))
    return {
        "the_inconsistency": "two bars -- negative on 1-2 records here, undecided on 6 there",
        "rows_resettled_on_one_bar": len(verdicts),
        "grounded": tuple(grounded),
        "negative": tuple(negative),
        "ctvt_is_histopathologically_confirmed": True,
        "ctvt_achieved_complete_remission_then_relapsed_in_the_brain": True,
        "ctvt_lesion_showed_local_humoral_immune_response": False,
        "for_ctvt_the_immune_and_sanctuary_routes_are_one_route": True,
        "ctvt_forward_path": "restore immune recognition INSIDE the compartment",
        "insulinoma_records_read": verdicts["insulinoma"][0],
        "insulinoma_brain_lesions_containing_tumour_cells": 0,
        "an_insulinoma_lesion_regressed_after_resection": True,
        "a_metastasis_does_not_shrink_when_the_primary_is_removed": True,
        "pheochromocytoma_records": verdicts["pheochromocytoma"][0],
        "pheochromocytoma_was_better_supported_than_rows_already_called_negative": True,
        "sarcoma_near_misses_declined": _THE_NEAR_MISSES_DECLINED_FOR_SARCOMA,
        "trap_shapes_now_catalogued": _THE_TRAP_SHAPES_BEFORE + len(THE_NEWEST_TRAP_SHAPES),
        "newest_trap_shapes": tuple(sorted(THE_NEWEST_TRAP_SHAPES)),
        "rows_still_undecided": 0,
        "rows_held_in_abeyance_for_want_of_a_search": 0,
        "open_rows_touched_by_this_report": 0,
        "routes_closed_by_this_report": 0,
    }
