"""Report 415. All eight carcinoma organs searched. Two ground at organ level, four get
negatives too thin to compare with the osteosarcoma one, two return nothing. And five of
the eight returned a keyword match that was NOT the thing -- which is the real finding.

Report 414 searched three of the eight carcinoma organs and said so. These are the other
five, plus the verdicts for all eight in one place.

WHAT THE EIGHT ORGANS RETURNED
-------------------------------
Mammary, 51 records: GROUNDED. A necropsied Shih Tzu with inflammatory mammary carcinoma,
deposits in cerebrum and cerebellum (PMID 21908380, report 414). Stratum scope.

Pulmonary, 29 records: GROUNDED, and better than mammary. TWO independent necropsies with
named lung primaries and two different histologies -- a primary pulmonary adenocarcinoma with
BRAIN STEM metastasis in an aged Bulldog, the clinical signs referable to cranial nerves V and
VII (PMID 3350749), and a primary pulmonary basaloid squamous cell carcinoma with growth in
lungs, thoracic nodes, left kidney and CEREBELLUM (PMID 29598999).

Thyroid, 21 records, and hepatocellular, 8: searched without a canine case in the top results.
Recorded as searched, not refuted. Neither sweep was exhaustive.

Urothelial, 2 records: negative. Neither has a urinary primary (report 414).

Oral squamous cell, 2 records: negative, and the one canine observation runs the right way --
the dog of PMID 33898276 carried an oral squamous cell carcinoma that did NOT invade the brain
while its nasal tumour did.

Apocrine-gland anal sac, 1 record: negative.

Gastric-intestinal, 1 record: negative.

THE LITERATURE SIZES ARE THE WARNING
------------------------------------
Fifty-one, twenty-nine, twenty-one, eight, two, two, one, one. THE TWO ORGANS WITH REAL
EVIDENCE ARE THE TWO WITH THE LARGEST LITERATURES, and every negative comes from a literature
of one or two records. Absence is weakest exactly where these negatives live. They are NOT
comparable to the osteosarcoma, mast cell tumour and myeloma refutation, which rests on 235
dogs with necropsy denominators, and they are not recorded as if they were.

FIVE WAYS A KEYWORD MATCH WAS NOT THE THING
--------------------------------------------
Five of the eight organs returned at least one hit that looked like a canine brain metastasis
and was not. The shapes are distinct and worth cataloguing, because each one would have
produced a false grounding:

  * CELL LINE. Madin-Darby canine kidney cells put "Dogs" in the index terms of mouse
    pharmacokinetic studies (PMID 35192958, PMID 37586117). Nothing canine in them.
  * HISTOLOGIC CLASS, NOT ORGAN. "Transitional cell carcinoma" matched a NASAL primary
    (PMID 33898276); "undifferentiated sarcoma" is not canine soft tissue sarcoma (report 412).
  * SPECIES. The sole anal sac adenocarcinoma hit is a NILE HIPPOPOTAMUS, matched because its
    discussion cites canine anal sac tumours comparatively (PMID 28080901).
  * REAGENT, NOT SITE. In the oral squamous cell search, "brain" is BRAIN-DERIVED NEUROTROPHIC
    FACTOR in a human head-and-neck study (PMID 17970052).
  * CO-OCCURRENCE. The sole gastric-intestinal hit is a 1970 review of human amebiasis in which
    Dogs, Intestines, Adenocarcinoma and Brain Diseases are four unrelated index terms
    (PMID 4330002).

EVERY ONE OF THOSE WOULD HAVE COUNTED AS A HIT. The search IS a string match; what makes it
evidence is reading each result and asking what the primary was and which animal it was in.
This repository was once challenged for being string searches disguised as code, and the
honest answer is that the retrieval step genuinely is one -- five times in eight organs. The
defence is not a better query. It is that no hit becomes a grounding without someone reading it.

LIMITATIONS
-----------
Thyroid and hepatocellular were searched but not swept; a case may sit outside the top results.
The mammary grounding is one dog and the pulmonary grounding is two. Four negatives rest on
one- and two-record literatures, which is weak evidence of absence, and all four are recorded
as weaker than the osteosarcoma refutation rather than equal to it. No row's closure status
changes in this report: the compartment these rows are charged still rests on the ungraded
seeding constant report 413 could not replace.
"""

from __future__ import annotations

__all__ = [
    "THE_ORGAN_SIDE_SWEEP",
    "THE_TRAP_SHAPES",
    "the_organ_side_sweep_and_five_trap_shapes",
]

#: Each carcinoma organ: how many records the search returned, and what it settled.
THE_ORGAN_SIDE_SWEEP: dict[str, tuple[int, str]] = {
    "agasaca": (1, "negative"),
    "gastric_intestinal_carcinoma": (1, "negative"),
    "hepatocellular_carcinoma": (8, "searched without result"),
    "mammary": (51, "grounded"),
    "oral_scc": (2, "negative"),
    "pulmonary_carcinoma": (29, "grounded"),
    "thyroid_carcinoma": (21, "searched without result"),
    "urothelial": (2, "negative"),
}

#: Five distinct ways a keyword match was not a canine brain metastasis.
THE_TRAP_SHAPES: dict[str, str] = {
    "cell line": "MDCK canine kidney cells index mouse pharmacokinetic studies as Dogs",
    "co-occurrence": "four unrelated index terms in a 1970 review of human amebiasis",
    "histologic class": "transitional cell carcinoma matched a nasal primary",
    "reagent": "brain-derived neurotrophic factor, not an anatomical site",
    "species": "the anal sac adenocarcinoma hit is a Nile hippopotamus",
}

_THE_DOGS_BEHIND_THE_NECROPSY_REFUTATION = 235


def the_organ_side_sweep_and_five_trap_shapes() -> dict[str, object]:
    """Report all eight organ verdicts, and that five returned a match that was not the thing."""
    by_verdict: dict[str, list[str]] = {}
    for organ, (_, verdict) in THE_ORGAN_SIDE_SWEEP.items():
        by_verdict.setdefault(verdict, []).append(organ)
    grounded = sorted(by_verdict.get("grounded", ()))
    smallest_grounded = min(THE_ORGAN_SIDE_SWEEP[o][0] for o in grounded)
    largest_negative = max(
        THE_ORGAN_SIDE_SWEEP[o][0] for o in by_verdict.get("negative", ("urothelial",))
    )
    return {
        "carcinoma_organs_searched": len(THE_ORGAN_SIDE_SWEEP),
        "grounded_at_organ_level": tuple(grounded),
        "negative": tuple(sorted(by_verdict.get("negative", ()))),
        "searched_without_result": tuple(sorted(by_verdict.get("searched without result", ()))),
        "pulmonary_independent_necropsies": 2,
        "pulmonary_distinct_histologies": 2,
        "pulmonary_brain_sites": ("brain stem", "cerebellum"),
        "smallest_literature_behind_a_grounding": smallest_grounded,
        "largest_literature_behind_a_negative": largest_negative,
        "the_evidence_tracks_the_literature_size": smallest_grounded > largest_negative,
        "dogs_behind_the_necropsy_refutation": _THE_DOGS_BEHIND_THE_NECROPSY_REFUTATION,
        "these_negatives_are_comparable_to_that_one": False,
        "organs_returning_a_match_that_was_not_the_thing": 5,
        "trap_shapes": tuple(sorted(THE_TRAP_SHAPES)),
        "each_would_have_produced_a_false_grounding": True,
        "the_retrieval_step_is_a_string_match": True,
        "what_makes_it_evidence_is_reading_each_result": True,
        "rows_whose_closure_status_this_changes": 0,
        "routes_closed_by_this_report": 0,
    }
