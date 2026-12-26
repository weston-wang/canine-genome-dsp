"""Report 414. Searched from the organ side instead of the brain side. Mammary carcinoma
is grounded at organ level; urothelial gets a thin negative; and the carcinoma gap turns
out to be STRUCTURAL rather than a missing paper.

Reports 410 and 411 asked which primaries canine brain metastases come from, and both
answers stopped at a histologic class: "carcinoma" at 27.6 per cent of 58 dogs, "metastatic
carcinoma" at 12 per cent of 177. Neither resolves to an organ, so eight rows got a class
ceiling and no verdict. This report asks the question from the other end -- per disease, is
brain involvement documented? -- because the per-disease literature reports SITES where the
metastasis-series literature reports CLASSES.

MAMMARY: GROUNDED AT ORGAN LEVEL, IN A STRATUM
-----------------------------------------------
A 10-year-old spayed Shih Tzu with inflammatory mammary carcinoma, necropsied: metastatic
mammary neoplastic cells IN THE CEREBRUM AND CEREBELLUM, with further deposits in heart,
lung, liver, spleen and inguinal node (PMID 21908380). That is organ-resolved canine
evidence of exactly the kind the two brain-metastasis series could not supply, and it moves
this row off the class ceiling.

It does not move it to the population. The authors describe inflammatory mammary carcinoma
as a rare, very aggressive and highly metastatic SUBTYPE, so what is grounded is membership
for that stratum, not for canine mammary carcinoma at large. This project's Provenance
carries scope and scope_fraction for precisely this distinction, and the row is recorded as
STRATUM, not population.

UROTHELIAL: THE HISTOLOGIC-CLASS TRAP, CAUGHT
----------------------------------------------
The whole canine literature on transitional cell carcinoma and brain metastasis is two
records. One is an immunohistochemistry survey of mismatch-repair proteins whose Brain
Neoplasms index term comes from the hereditary-syndrome context rather than any canine case
(PMID 34538134). The other is a transitional carcinoma OF THE NASAL CAVITY, frontal and
ethmoidal sinus, invading the cribriform plate and meninges (PMID 33898276).

The second matched because "transitional cell carcinoma" is a histologic type, and the
primary was nasal. Taking it would have grounded the urinary row on a nasal tumour. So
urothelial has no documented canine brain metastasis from a urinary primary -- a negative,
and a thin one, resting on absence from a two-record literature rather than on a necropsy
denominator.

THE FAILURE MODE, NAMED TWICE NOW
----------------------------------
Report 412 declined "undifferentiated sarcoma" as a grounding for soft tissue sarcoma
because the entities are not the same object. This report declines "transitional cell
carcinoma" for urothelial for the same reason. Two rows, two near-misses, one cause:
HISTOLOGIC CLASS IS NOT ORGAN OF ORIGIN.

And that is the same thing wrong with "carcinoma at 27.6 per cent" and "metastatic carcinoma
at 12 per cent". THE CARCINOMA GAP IS STRUCTURAL. It is not waiting on a paper nobody has
found; it is a consequence of how necropsy series index tumours -- by what the cells look
like, not by where they came from. A series that resolved primary site would answer it, and
the two largest canine series do not, by construction.

REPORT 409 GAINS A SECOND SOURCE
---------------------------------
Report 409 closed nasal carcinoma by crediting definitive-intent radiation against a route my
own classifier had scored zero, on the grounds that nasal tumours reach the brain by
CONTIGUOUS EXTENSION THROUGH THE CRIBRIFORM PLATE rather than by circulatory seeding. PMID
33898276 is that mechanism, independently: nasal cavity to cribriform plate to meninges to
brain, with immunohistochemistry confirming the brain infiltrate shared the nasal tumour's
origin. The same dog also carried an oral squamous cell carcinoma that did NOT invade the
brain -- a natural control inside one animal.

AN EFFLUX FINDING, NOTED AND REFUSED
-------------------------------------
Two pharmacology papers surfaced in these searches because Madin-Darby canine kidney cells
sit in their index terms, not because they are canine studies. They are worth recording
anyway: in transporter-knockout mice the brain-to-plasma ratio of sotorasib rose 5.9-fold
without Abcb1a/1b and 7.6-fold without Abcb1a/1b and Abcg2 (PMID 35192958), and adagrasib's
rose 33-fold and 55-fold in the same models, with a dual inhibitor raising brain penetration
41-fold in wild-type mice (PMID 37586117).

That is a quantification of the very co-dose the sibling branch's retracted brain-closing
regimen rested on, and it shows why the branch retracted it: the whole route hangs on one
pharmacological intervention. These are mouse knockouts, so they are transfer-grade at best
and are NOT used to close anything here.

WHAT WAS NOT ATTEMPTED
----------------------
Three of the eight carcinoma organs were searched: mammary, urothelial, thyroid. Thyroid
returned twenty-one records whose top hits are an endocrine review and a 1969 prostaglandin
paper matched on index terms, so it is recorded as searched without result rather than
refuted. Pulmonary, hepatocellular, gastric-intestinal, oral squamous cell and
apocrine-gland anal sac carcinoma were NOT searched. Once the gap was diagnosed as
structural the remaining five searches stopped being the high-value move, and saying so is
more useful than implying a sweep that did not happen.

LIMITATIONS
-----------
One necropsied dog is one dog; the mammary grounding is a single case report and carries the
weight of one. Absence from a two-record literature is weak evidence of absence, and the
urothelial negative is explicitly weaker than the osteosarcoma one, which had 235 dogs behind
it. The oral squamous cell observation is one animal and is not a verdict on that row. No row's
closure status changes in this report.
"""

from __future__ import annotations

__all__ = [
    "THE_HISTOLOGIC_CLASS_NEAR_MISSES",
    "THE_MAMMARY_NECROPSY",
    "histologic_class_is_not_organ_of_origin",
]

#: The necropsied inflammatory mammary carcinoma, organ-resolved (PMID 21908380).
THE_MAMMARY_NECROPSY: dict[str, object] = {
    "dogs": 1,
    "age_in_years": 10,
    "brain_sites": ("cerebrum", "cerebellum"),
    "other_organs": ("heart", "lung", "liver", "spleen", "inguinal lymph node"),
    "subtype": "inflammatory mammary carcinoma",
    "subtype_is_the_population": False,
}

#: Rows where a histologic-type match pointed at the wrong organ of origin.
THE_HISTOLOGIC_CLASS_NEAR_MISSES: dict[str, str] = {
    "soft_tissue_sarcoma": "undifferentiated sarcoma, declined in report 412",
    "urothelial": "transitional cell carcinoma of the NASAL cavity, declined here",
}

_THE_CARCINOMA_ORGANS = 8
_THE_ORGANS_SEARCHED = 3
_THE_UROTHELIAL_LITERATURE = 2


def histologic_class_is_not_organ_of_origin() -> dict[str, object]:
    """Report the organ-side search: one grounding, one thin negative, one structural gap."""
    return {
        "asked_from_the_organ_side_not_the_brain_side": True,
        "mammary_is_organ_resolved": True,
        "mammary_brain_sites": THE_MAMMARY_NECROPSY["brain_sites"],
        "mammary_scope": "stratum",
        "mammary_scope_is_the_population": THE_MAMMARY_NECROPSY["subtype_is_the_population"],
        "urothelial_records_in_the_literature": _THE_UROTHELIAL_LITERATURE,
        "urothelial_records_with_a_urinary_primary": 0,
        "urothelial_negative_is_thin": True,
        "histologic_class_near_misses": tuple(sorted(THE_HISTOLOGIC_CLASS_NEAR_MISSES)),
        "the_same_cause_as_the_unresolved_carcinoma_class": True,
        "the_carcinoma_gap_is_structural": True,
        "it_is_not_waiting_on_an_unfound_paper": True,
        "report_409_cribriform_mechanism_sources": 2,
        "a_natural_control_inside_one_animal": "concurrent oral carcinoma did not invade",
        "efflux_papers_are_canine": False,
        "efflux_papers_used_to_close_anything": False,
        "carcinoma_organs": _THE_CARCINOMA_ORGANS,
        "organs_searched": _THE_ORGANS_SEARCHED,
        "organs_not_attempted": _THE_CARCINOMA_ORGANS - _THE_ORGANS_SEARCHED,
        "routes_closed_by_this_report": 0,
    }
