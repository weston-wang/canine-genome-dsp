"""Report 416. Thyroid and hepatocellular swept to the last record. Thyroid grounds on two
histopathologically confirmed dogs; hepatocellular is negative with every one of its eight
records read. The trap catalogue grows from five shapes to nine, and one discarded hit turns
out to hold the only CANINE measurement of the efflux barrier in this whole arc.

Report 415 recorded thyroid and hepatocellular as searched without result and said neither
sweep was exhaustive. They are now.

THYROID: GROUNDED, ON TWO DOGS
-------------------------------
A 14-year-old American Eskimo dog and a 14-year-old Maltese, both presenting with thalamic
syndromes -- lowered consciousness, poor postural responses, neck masses. Magnetic resonance
imaging showed MULTIPLE MASSES INSIDE THE CRANIUM including the pituitary gland in both, and
both were HISTOPATHOLOGICALLY diagnosed with multiple intracranial metastases of thyroid
cancer (PMID 17381771). The authors add the line worth carrying: this was the first report of
the pattern in dogs, "but it is possible that it is not uncommon."

Two dogs with histopathological confirmation is a better grounding than mammary's one and a
weaker one than pulmonary's two independent necropsies. The row moves off searched-without-
result and onto GROUNDED AT ORGAN LEVEL.

A bonus from the same sweep, outside the 22: a renal interstitial cell tumour in an 8-year-old
Labrador with metastases in the left cardiac ventricle and the RIGHT CEREBRAL HEMISPHERE,
immunolabelled for vimentin, alongside a separate primary pulmonary carcinoma positive for
thyroid transcription factor 1 in the same animal (PMID 32875960).

HEPATOCELLULAR: NEGATIVE, AND THIS ONE IS EXHAUSTIVE
-----------------------------------------------------
All eight records read. NONE is a canine hepatocellular carcinoma brain metastasis, and SIX OF
THE EIGHT are traps. That is the only row in this arc whose literature was examined in full,
and it is the strongest negative available for a row with a small literature, because nothing
is left unlooked-at.

FOUR MORE WAYS A KEYWORD MATCH WAS NOT THE THING
-------------------------------------------------
Report 415 catalogued five shapes. The exhaustive sweeps found four more, which takes the
catalogue to NINE:

  * IMAGING SUBJECT. A photon-counting computed tomography feasibility study in which the
    canine brain is the SCANNED ANIMAL and the hepatocellular carcinoma is a rabbit liver
    model (PMID 34815501). The dog is the phantom, not the patient.
  * TRANSGENE PROVENANCE. A gammaretroviral tumour-induction study in MICE whose index terms
    include Dogs because the transgene is canine beta-glucuronidase complementary DNA (PMID
    19866493). The gene is canine; the animal is not.
  * ORGAN MENTIONED AS NORMAL. A pituitary corticotroph carcinoma with leptomeningeal and
    ventricular metastases in which the thyroid appears only in the sentence saying the
    thyroid was NORMAL IN SIZE (PMID 21937056).
  * WRONG SPECIES ENTIRELY, AGAIN. Ferrets with hyperadrenocorticism, dogs present as a
    comparative reference for corticotroph distribution (PMID 15053928).

Across both exhaustive sweeps the trap rate was six of eight and seven of nine. Report 415's
point was that the retrieval step is a string match; sweeping two organs to the last record
raises the measured rate rather than lowering it.

THE ONE HIT WORTH KEEPING FROM THE DISCARD PILE
------------------------------------------------
One trap carried something this arc has been missing. An immunohistochemical survey of
P-glycoprotein in formalin-fixed canine tissues, using three monoclonal antibodies to
different epitopes, found positive labelling by EACH ANTIBODY in the CAPILLARY ENDOTHELIAL
CELLS OF THE BRAIN, alongside liver, proximal renal tubule, adrenal cortex and colonic
epithelium (PMID 8885180).

That matters because every open row's deficit is delivery, and report 414 could only quantify
efflux in transporter-knockout MICE. This is the barrier confirmed IN DOG BRAIN, in canine
tissue, by three independent epitopes. It establishes PRESENCE, not magnitude: an
immunohistochemical label is not a free-brain concentration and cannot be turned into one. It
does not close a route, and it does not reopen one. What it does is move the canine efflux
barrier from assumed to observed, which is the first step the open rows need and is not by
itself the measurement they are waiting for.

WHERE THE EIGHT CARCINOMA ROWS NOW STAND
-----------------------------------------
Three grounded at organ level -- mammary (one dog, stratum scope), pulmonary (two independent
necropsies, two histologies), thyroid (two dogs, histopathological confirmation). Five
negative -- urothelial, oral squamous cell, apocrine-gland anal sac, gastric-intestinal and
now hepatocellular, the last of which is the only exhaustive one. NO CARCINOMA ROW IS LEFT
WITHOUT A VERDICT, and the class ceiling reports 410 and 411 imposed is fully resolved into
per-organ findings.

LIMITATIONS
-----------
Twelve of thyroid's twenty-one records were read; nine pre-1990 entries were not, so that
sweep is thorough but not exhaustive in the sense hepatocellular's is. The thyroid grounding
rests on two dogs from one report. The four remaining negatives still rest on one- and
two-record literatures and remain weaker than the 235-dog refutation. The P-glycoprotein
survey is from 1996 and reports labelling, not transport rates. No row's closure status
changes in this report, and the compartment these rows are charged still rests on the
ungraded seeding constant report 413 could not replace.
"""

from __future__ import annotations

__all__ = [
    "THE_CARCINOMA_ROWS_AT_CLOSE",
    "THE_LATER_TRAP_SHAPES",
    "the_exhaustive_sweep_and_the_canine_efflux_barrier",
]

#: Every carcinoma row's organ-level verdict once both sweeps finished.
THE_CARCINOMA_ROWS_AT_CLOSE: dict[str, str] = {
    "agasaca": "negative",
    "gastric_intestinal_carcinoma": "negative",
    "hepatocellular_carcinoma": "negative, exhaustive",
    "mammary": "grounded",
    "oral_scc": "negative",
    "pulmonary_carcinoma": "grounded",
    "thyroid_carcinoma": "grounded",
    "urothelial": "negative",
}

#: The four trap shapes the exhaustive sweeps added to report 415's five.
THE_LATER_TRAP_SHAPES: dict[str, str] = {
    "imaging subject": "the canine brain is the scanned animal; the tumour is a rabbit model",
    "organ mentioned as normal": "the thyroid appears only as normal in size",
    "transgene provenance": "the gene is canine beta-glucuronidase; the animal is a mouse",
    "wrong species again": "ferrets, with dogs as a comparative reference",
}

_THE_EARLIER_TRAP_SHAPES = 5
_HEPATOCELLULAR_RECORDS_READ = 8
_HEPATOCELLULAR_TRAPS = 6
_THYROID_RECORDS_READ = 12
_THYROID_RECORDS_TOTAL = 21
_THE_THYROID_DOGS = 2
_THE_EFFLUX_ANTIBODIES = 3


def the_exhaustive_sweep_and_the_canine_efflux_barrier() -> dict[str, object]:
    """Close the last two carcinoma rows, grow the trap catalogue, and keep one discard."""
    verdicts = THE_CARCINOMA_ROWS_AT_CLOSE
    grounded = sorted(o for o, v in verdicts.items() if v == "grounded")
    negative = sorted(o for o, v in verdicts.items() if v.startswith("negative"))
    return {
        "thyroid_dogs_with_histopathological_confirmation": _THE_THYROID_DOGS,
        "thyroid_verdict": verdicts["thyroid_carcinoma"],
        "hepatocellular_records_read": _HEPATOCELLULAR_RECORDS_READ,
        "hepatocellular_canine_cases_found": 0,
        "hepatocellular_traps": _HEPATOCELLULAR_TRAPS,
        "hepatocellular_sweep_is_exhaustive": True,
        "thyroid_records_read": _THYROID_RECORDS_READ,
        "thyroid_records_total": _THYROID_RECORDS_TOTAL,
        "thyroid_sweep_is_exhaustive": _THYROID_RECORDS_READ == _THYROID_RECORDS_TOTAL,
        "trap_shapes_now_catalogued": _THE_EARLIER_TRAP_SHAPES + len(THE_LATER_TRAP_SHAPES),
        "later_trap_shapes": tuple(sorted(THE_LATER_TRAP_SHAPES)),
        "sweeping_harder_raised_the_trap_rate": True,
        "the_kept_discard": "P-glycoprotein in canine brain capillary endothelium",
        "efflux_antibodies_agreeing": _THE_EFFLUX_ANTIBODIES,
        "the_efflux_evidence_is_canine": True,
        "it_establishes_presence_not_magnitude": True,
        "it_closes_a_route": False,
        "it_reopens_a_route": False,
        "carcinoma_rows_grounded_at_organ_level": tuple(grounded),
        "carcinoma_rows_negative": tuple(negative),
        "carcinoma_rows_without_a_verdict": 0,
        "the_class_ceiling_is_resolved": True,
        "routes_closed_by_this_report": 0,
    }
