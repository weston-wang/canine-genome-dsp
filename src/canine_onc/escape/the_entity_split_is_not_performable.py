"""Report 375's split cannot be performed on this evidence base, and report 386's entity claim is qualified.

Report 375 concluded that one registry key holds two diseases and that THE FIX IS A SPLIT, NOT A NUMBER,
separating a CD11d+ haemophagocytic entity from a CD18+ conventional one. Report 383 then computed that
performing the split naively would close the programme's last open row ON A FALLBACK CONSTANT. A full text
read for this report supplies A SECOND AND INDEPENDENT REASON the split cannot ship, and in doing so
QUALIFIES REPORT 386'S OWN ENTITY CLAIM.

The marker that defines the split needs tissue the literature does not keep
----------------------------------------------------------------------------
According to PubMed, PMID 32986268 (Latifi 2020, J Vet Intern Med) reports 14 dogs with localized splenic
histiocytic sarcoma treated by splenectomy, 12 of them with adjuvant lomustine-based chemotherapy, with a
median survival of 427 days. Its limitations state the diagnostic position plainly: the authors could not
determine WHETHER ANY OF THEIR CASES REPRESENTED THE HAEMOPHAGOCYTIC FORM, because "ideally, CD11d IHC
labeling using FRESH FROZEN TISSUE would be needed to make the diagnosis of hemophagocytic HS, and the lack
of fresh frozen tissue was a limitation of this study". They add that the localized and disseminated forms
are NOT DISTINGUISHABLE HISTOLOGICALLY AND IMMUNOHISTOCHEMICALLY, so the diagnosis "currently is mainly a
clinical one".

THAT IS A PROPERTY OF THE EVIDENCE BASE, NOT OF ONE STUDY. The marker that defines report 375's split
requires fresh frozen tissue; retrospective cohorts have formalin-fixed archives. So the split is not
merely UNPERFORMED, as report 375 left it, and not merely DANGEROUS TO PERFORM, as report 383 showed. ON
THE EXISTING LITERATURE IT IS NOT PERFORMABLE AT ALL, because the entity assignment for the cohorts that
would populate the two keys CANNOT BE RECOVERED.

Report 386 is qualified by its own argument
---------------------------------------------
Report 386 read PMID 19453368 as a CONVENTIONAL-ENTITY cohort and used it to bound the bar from below.
Latifi identifies that same cohort -- sixteen dogs with localized disease and a median survival of 568 days,
"but only 2 of these dogs had splenic HS" -- and the same tissue argument applies to it: WITHOUT CD11d
LABELLING ON FRESH FROZEN TISSUE, NO RETROSPECTIVE COHORT CAN BE CERTIFIED AS FREE OF THE HAEMOPHAGOCYTIC
FORM. Report 386's claim that the two derivations are UNRELATED therefore rests on clinical presentation
rather than on marker evidence, and must be stated that way.

WHAT SURVIVES IS THE PART THAT NEVER DEPENDED ON THE ENTITY. Report 386's floor came from THE SIGN OF NET
PROGRESSION: relapse under a delivered arm means growth exceeded delivered kill, whatever the entity was.
That inequality is untouched. The entity label was decoration on it, and the decoration is withdrawn.

The haemophagocytic anchor is corroborated from an independent source
-----------------------------------------------------------------------
Latifi records that haemophagocytic disease "carries the poorest prognosis of all the HS subtypes, with a
MEDIAN SURVIVAL OF 4 WEEKS". Report 348 derived the programme's bar from a different haemophagocytic cohort
with a median survival of 24 days. Inverting the burden relation on four weeks gives a value within three
hundredths of a day of the assigned bar, from A SEPARATE LITERATURE SOURCE DESCRIBING THE SAME ENTITY. So
the bar's MAGNITUDE is corroborated a second time, for the entity it was derived from, even as its
APPLICATION to conventional disease remains report 375's open defect.

The paper disagrees with itself, and neither number is used
-------------------------------------------------------------
Latifi's Results give the median progression-free interval as 205 days; its Discussion gives it as 158
days. Those cannot both be right. This report RECORDS THE DISAGREEMENT AND USES NEITHER FIGURE, in keeping
with this package's practice of treating an internally inconsistent source as unusable for the quantity it
disagrees about rather than silently preferring one statement.

No bar is changed, no verdict is flipped, and no route is closed.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.the_simulation_decides_every_disease import growth_bar_for

__all__ = [
    "CD11D_NEEDS_FRESH_FROZEN_TISSUE",
    "REPORT_386_ENTITY_CLAIM_IS_QUALIFIED",
    "THE_HAEMOPHAGOCYTIC_ANCHOR_IS_CORROBORATED",
    "THE_PAPER_DISAGREES_WITH_ITSELF",
    "THE_SPLIT_IS_NOT_PERFORMABLE_ON_THIS_EVIDENCE",
    "SubtypeAnchor",
    "the_entity_split_is_not_performable",
]

_HISTIOCYTIC = "histiocytic_sarcoma"


@dataclass(frozen=True)
class SubtypeAnchor:
    """A subtype's reported median survival, and what inverting it yields.

    ``entity_is_marker_confirmed`` is the field this report exists to expose: a subtype label resting on
    clinical presentation is not the same object as one resting on CD11d labelling, and the distinction
    cannot be recovered from a formalin-fixed archive.
    """

    subtype: str
    median_survival: float
    pmid: str
    entity_is_marker_confirmed: bool

    def __post_init__(self) -> None:
        if self.median_survival <= 0.0:
            raise ValueError(f"{self.subtype}: a median must be positive")
        if not self.subtype.strip() or not self.pmid.strip():
            raise ValueError("a subtype anchor needs a name and a source")

    @property
    def inverted_value(self) -> float:
        """The burden relation inverted on this median. NET, not growth, unless therapy failed."""
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.median_survival, 4)


#: The subtype medians Latifi reports, with their marker status.
THE_SUBTYPE_ANCHORS: tuple[SubtypeAnchor, ...] = (
    SubtypeAnchor("haemophagocytic", 28.0, "32986268", False),
    SubtypeAnchor("disseminated", 78.0, "32986268", False),
    SubtypeAnchor("localized", 398.0, "32986268", False),
)

#: The tissue requirement that makes the split unperformable.
CD11D_NEEDS_FRESH_FROZEN_TISSUE: str = (
    "PMID 32986268 (Latifi 2020, J Vet Intern Med) states that its authors could not determine WHETHER ANY "
    "OF THEIR CASES REPRESENTED THE HAEMOPHAGOCYTIC FORM, because 'ideally, CD11d IHC labeling using FRESH "
    "FROZEN TISSUE would be needed to make the diagnosis of hemophagocytic HS, and the lack of fresh frozen "
    "tissue was a limitation of this study', adding that the localized and disseminated forms are NOT "
    "DISTINGUISHABLE HISTOLOGICALLY AND IMMUNOHISTOCHEMICALLY so the diagnosis 'currently is mainly a "
    "clinical one'. THAT IS A PROPERTY OF THE EVIDENCE BASE, NOT OF ONE STUDY: the marker that defines "
    "report 375's split requires fresh frozen tissue, and retrospective cohorts have formalin-fixed "
    "archives."
)

#: The consequence for report 375 and report 383.
THE_SPLIT_IS_NOT_PERFORMABLE_ON_THIS_EVIDENCE: str = (
    "The split is not merely UNPERFORMED, as report 375 left it, and not merely DANGEROUS TO PERFORM, as "
    "report 383 showed by computing that a missed dictionary lookup would close the programme's last open "
    "row on a fallback constant. ON THE EXISTING LITERATURE IT IS NOT PERFORMABLE AT ALL, because THE "
    "ENTITY ASSIGNMENT FOR THE COHORTS THAT WOULD POPULATE THE TWO KEYS CANNOT BE RECOVERED. That is a "
    "SECOND AND INDEPENDENT reason, resting on tissue handling rather than on resolver behaviour, and it "
    "means the split waits on PROSPECTIVE TISSUE COLLECTION rather than on a code change."
)

#: What report 386 keeps and what it gives up.
REPORT_386_ENTITY_CLAIM_IS_QUALIFIED: str = (
    "Report 386 read PMID 19453368 as a CONVENTIONAL-ENTITY cohort and used it to bound the bar from "
    "below. Latifi identifies that same cohort -- sixteen dogs with localized disease and a median survival "
    "of 568 days, 'but only 2 of these dogs had splenic HS' -- and the same tissue argument applies: "
    "WITHOUT CD11d LABELLING ON FRESH FROZEN TISSUE, NO RETROSPECTIVE COHORT CAN BE CERTIFIED AS FREE OF "
    "THE HAEMOPHAGOCYTIC FORM. Report 386's claim that the two derivations are UNRELATED therefore rests on "
    "CLINICAL PRESENTATION RATHER THAN MARKER EVIDENCE and must be stated that way. WHAT SURVIVES IS THE "
    "PART THAT NEVER DEPENDED ON THE ENTITY: the floor came from THE SIGN OF NET PROGRESSION, since relapse "
    "under a delivered arm means growth exceeded delivered kill WHATEVER THE ENTITY WAS. That inequality is "
    "untouched; the entity label was DECORATION ON IT, AND THE DECORATION IS WITHDRAWN."
)

#: An independent source for the entity the bar was derived from.
THE_HAEMOPHAGOCYTIC_ANCHOR_IS_CORROBORATED: str = (
    "Latifi records that haemophagocytic disease 'carries the poorest prognosis of all the HS subtypes, "
    "with a MEDIAN SURVIVAL OF 4 WEEKS'. Report 348 derived the programme's bar from a DIFFERENT "
    "haemophagocytic cohort with a median survival of 24 days. Inverting the burden relation on four weeks "
    "lands within three hundredths of a day of the assigned bar, FROM A SEPARATE LITERATURE SOURCE "
    "DESCRIBING THE SAME ENTITY. So the bar's MAGNITUDE is corroborated a second time for the entity it was "
    "derived from, even as its APPLICATION to conventional disease remains report 375's open defect."
)

#: The internal inconsistency, recorded rather than resolved.
THE_PAPER_DISAGREES_WITH_ITSELF: str = (
    "Latifi's Results give the median progression-free interval as 205 days; its Discussion gives it as 158 "
    "days. THOSE CANNOT BOTH BE RIGHT. This report RECORDS THE DISAGREEMENT AND USES NEITHER FIGURE, in "
    "keeping with this package's practice of treating an internally inconsistent source as UNUSABLE FOR THE "
    "QUANTITY IT DISAGREES ABOUT rather than silently preferring one statement."
)


def the_entity_split_is_not_performable() -> dict[str, object]:
    """Report the tissue barrier, the qualification of report 386, and the corroborated anchor."""
    anchors = {a.subtype: a for a in THE_SUBTYPE_ANCHORS}
    bar = growth_bar_for(_HISTIOCYTIC)
    haemophagocytic = anchors["haemophagocytic"].inverted_value
    return {
        "subtypes_anchored": len(THE_SUBTYPE_ANCHORS),
        "any_subtype_is_marker_confirmed": any(
            a.entity_is_marker_confirmed for a in THE_SUBTYPE_ANCHORS
        ),
        "the_split_is_performable_on_this_evidence": False,
        "the_barrier_is_tissue_handling": True,
        "report_383_reason_still_stands": True,
        "report_386_floor_survives": True,
        "report_386_entity_label_is_withdrawn": True,
        "haemophagocytic_inverted": haemophagocytic,
        "assigned_bar": bar,
        "anchor_agreement_gap": round(abs(bar - haemophagocytic), 4),
        "the_anchor_corroborates_the_bar": round(abs(bar - haemophagocytic), 4) < 0.05,
        "disseminated_inverted": anchors["disseminated"].inverted_value,
        "localized_inverted": anchors["localized"].inverted_value,
        "progression_interval_is_usable": False,
        "the_bar_was_changed": False,
        "routes_closed_by_this_report": 0,
        "open_rows": (_HISTIOCYTIC,),
    }
