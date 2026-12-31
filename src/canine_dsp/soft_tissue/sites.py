"""Every anatomical site the disease occupies, or could be mistaken to occupy.

A site that is absent from a table reads as closed. So every site is a row, every row carries
exactly one occupancy status, and `validate()` raises if a row has none or an unknown one. A
presentation that is a different disease is its own status, OUT OF SCOPE; it is not folded into
'not applicable', which would say the compartment is absent in the patient.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from . import evidence as ev

OCCUPIED = "OCCUPIED: measured in this group"
THIN = "SEARCHED, THIN: case-level evidence only, carried with a prior"
NOT_SHOWN = "NOT SHOWN OCCUPIED: searched, nothing found"
OUT_OF_SCOPE = "OUT OF SCOPE: a different disease"
ABSENT_IN_PATIENT = "NOT APPLICABLE: compartment absent in this patient"
OCCUPANCY_STATUSES = (OCCUPIED, THIN, NOT_SHOWN, OUT_OF_SCOPE, ABSENT_IN_PATIENT)

PRIMARY = "where the tumour sits"
BED = "what an operation leaves behind"
CONTIGUOUS = "reached by growing into it"
REGIONAL = "regional spread"
DISTANT = "distant spread"
OTHER_DISEASE = "a presentation that is a different disease"


class Site(Enum):
    TRUNK_UPPER_LIMB_SUPERFICIAL = "trunk or upper limb, above the deep fascia"
    TRUNK_UPPER_LIMB_DEEP = "trunk or upper limb, in or under muscle, or fixed to the body wall"
    LOWER_LIMB = "limb at or below the elbow or stifle"
    PERINEUM_ISCHIATIC = "perineum and ischiatic region"
    HEAD_NECK_SKIN = "skin and subcutis of head and neck, including beside the eye"
    SCAR_AND_SURGICAL_FIELD = "scar, wound bed, tract and drain site of an earlier operation"
    OVERLYING_SKIN = "skin over the tumour"
    IN_TRANSIT_SUBCUTIS = "subcutaneous lymphatics between the tumour and its node"
    NERVE_TOWARD_CANAL = "along a limb nerve toward plexus, root and spinal canal"
    BODY_CAVITY_BY_EXTENSION = "chest or abdomen, through the body wall"
    UNDERLYING_BONE = "bone beneath the tumour, by direct invasion"
    REGIONAL_NODE = "regional lymph node"
    LUNG = "lung"
    DISTANT_SKIN_SUBCUTIS = "skin and subcutis elsewhere"
    ABDOMINAL_ORGANS = "liver, spleen and kidney, as landing sites"
    SKELETON = "skeleton, as a landing site"
    BRAIN_AND_CSF = "brain and cerebrospinal fluid"
    EYE = "eye"
    ORAL_CAVITY = "mouth"
    JOINT_LINING = "joint"
    ABDOMINAL_VISCERA_PRIMARY = "abdominal organ as the primary site"
    RETROPERITONEUM = "retroperitoneum"
    BONE_FORMING_PRIMARY = "bone-forming tumour outside the skeleton"
    NERVE_PLEXUS_ROOT_CRANIAL = "plexus, nerve root or cranial nerve as the primary site"
    OTHER_LINES_DISEASES_IN_SKIN = "skin presentations of the Spleen and Histiocyte lines' diseases"


@dataclass(frozen=True)
class Occupancy:
    kind: str
    status: str
    evidence: tuple[str, ...]          # source keys
    figures: tuple[str, ...] = ()      # figure names that measure it
    note: str = ""


S = Site
SITE_OCCUPANCY: dict[Site, Occupancy] = {
    S.TRUNK_UPPER_LIMB_SUPERFICIAL: Occupancy(PRIMARY, OCCUPIED, ("kuntz1997", "patel2026", "milovancev2020"),
        note="a wide margin and one fascial plane are anatomically available"),
    S.TRUNK_UPPER_LIMB_DEEP: Occupancy(PRIMARY, OCCUPIED, ("avallone2014", "chase2009"),
        note="depth and fixation shorten disease-free time; no group series gives a rate by depth"),
    S.LOWER_LIMB: Occupancy(PRIMARY, OCCUPIED, ("stefanello2008", "chiti2021", "patel2026"),
        ("recurrence_distal_limb_low_grade_marginal",),
        "no tissue for a wide margin; more than half of tumours are on a limb"),
    S.PERINEUM_ISCHIATIC: Occupancy(PRIMARY, OCCUPIED, ("paulos2022",),
        ("days_to_recurrence_incomplete_ischiatic",),
        "margin limited by anus, urethra and sciatic nerve"),
    S.HEAD_NECK_SKIN: Occupancy(PRIMARY, THIN, ("kjvr2014",),
        note="no group series by head and neck site was found; beside the eye the organ may not be "
             "removed to gain a margin (standing rule), so this row must close by therapy"),
    S.SCAR_AND_SURGICAL_FIELD: Occupancy(BED, OCCUPIED, ("bacon2007", "mcsporran2009", "bray2014"),
        ("residual_tumour_found_in_scar", "marginal_excision_share_first_opinion"),
        "the commonest state at referral: three in four first operations are marginal"),
    S.OVERLYING_SKIN: Occupancy(BED, OCCUPIED, ("delmagno2021",),
        ("overlying_skin_infiltrated", "overlying_skin_infiltrated_grade2_3")),
    S.IN_TRANSIT_SUBCUTIS: Occupancy(REGIONAL, THIN, ("hicks2023",),
        note="one report, described by its authors as the first in the dog"),
    S.NERVE_TOWARD_CANAL: Occupancy(CONTIGUOUS, THIN, ("vanstee2017", "narita2020"),
        note="the group's sanctuary is anatomical and reached by growth along a nerve, not by blood"),
    S.BODY_CAVITY_BY_EXTENSION: Occupancy(CONTIGUOUS, THIN, ("narita2020",),
        note="one case; no body-wall resection series for this group was found in this pass"),
    S.UNDERLYING_BONE: Occupancy(CONTIGUOUS, NOT_SHOWN, (),
        note="no series read reports invasion of bone by a tumour of the group; bone injury here is "
             "a harm of radiation, charged in the toxicity ledger"),
    S.REGIONAL_NODE: Occupancy(REGIONAL, OCCUPIED, ("jeong2025", "iwaki2019", "cabon2016"),
        ("mucinous_node_or_lung_spread",),
        "more often at grade III and in the mucinous type; no pooled rate for the group was found, "
        "so the group rate is a prior"),
    S.LUNG: Occupancy(DISTANT, OCCUPIED, ("villedieu2021", "lamb2019"),
        ("lung_nodules_at_presentation_grade1", "lung_nodules_at_presentation_grade2",
         "lung_nodules_at_presentation_grade3", "lung_nodules_first_ct_referral")),
    S.DISTANT_SKIN_SUBCUTIS: Occupancy(DISTANT, THIN, ("schaffer2013",),
        note="widespread deposits in single reports"),
    S.ABDOMINAL_ORGANS: Occupancy(DISTANT, THIN, ("schaffer2013",),
        note="widespread deposits in single reports"),
    S.SKELETON: Occupancy(DISTANT, NOT_SHOWN, ("bae2025",),
        note="the only skeletal deposit found belongs to an entity that is out of scope"),
    S.BRAIN_AND_CSF: Occupancy(DISTANT, NOT_SHOWN, ("snyder2008",),
        note="not a named category among 177 secondary brain tumours at necropsy"),
    S.EYE: Occupancy(DISTANT, NOT_SHOWN, (),
        note="no report found; the standing rule that the eye is never removed applies to the head "
             "and neck row, where a tumour can sit beside it"),
    S.ORAL_CAVITY: Occupancy(OTHER_DISEASE, OUT_OF_SCOPE, ("martano2018", "gualtieri2024")),
    S.JOINT_LINING: Occupancy(OTHER_DISEASE, OUT_OF_SCOPE, ("vail1994",)),
    S.ABDOMINAL_VISCERA_PRIMARY: Occupancy(OTHER_DISEASE, OUT_OF_SCOPE, ("linden2019", "morey2026")),
    S.RETROPERITONEUM: Occupancy(OTHER_DISEASE, OUT_OF_SCOPE, ("walter2024",)),
    S.BONE_FORMING_PRIMARY: Occupancy(OTHER_DISEASE, OUT_OF_SCOPE, ("langenbach1998", "bae2025")),
    S.NERVE_PLEXUS_ROOT_CRANIAL: Occupancy(OTHER_DISEASE, OUT_OF_SCOPE,
        ("stokes2023", "potamopoulou2024", "swift2017", "hansen2016")),
    S.OTHER_LINES_DISEASES_IN_SKIN: Occupancy(OTHER_DISEASE, OUT_OF_SCOPE, ()),
}

SITE_ORDER: tuple[Site, ...] = tuple(Site)
PRIMARY_SITES: tuple[Site, ...] = tuple(s for s in SITE_ORDER if SITE_OCCUPANCY[s].kind == PRIMARY)


class SiteNotDeclared(KeyError):
    """A site has no occupancy row, or a row names a site that does not exist."""


class UnknownOccupancy(ValueError):
    """An occupancy row carries a status or kind outside the declared vocabulary."""


def validate() -> dict[str, object]:
    """Every site has exactly one row, every row a known status, every citation a known source."""
    missing = [s for s in Site if s not in SITE_OCCUPANCY]
    if missing:
        raise SiteNotDeclared(f"sites with no occupancy row: {[m.name for m in missing]}")
    extra = [k for k in SITE_OCCUPANCY if not isinstance(k, Site)]
    if extra:
        raise SiteNotDeclared(f"rows that are not sites: {extra}")
    counts = {st: 0 for st in OCCUPANCY_STATUSES}
    for site, occ in SITE_OCCUPANCY.items():
        if occ.status not in OCCUPANCY_STATUSES:
            raise UnknownOccupancy(f"{site.name}: {occ.status!r}")
        for key in occ.evidence:
            if key not in ev.SOURCES:
                raise ev.UnknownSource(f"{site.name} cites {key}")
        for name in occ.figures:
            ev.figure(name)
        if occ.status == OCCUPIED and not occ.evidence:
            raise UnknownOccupancy(f"{site.name} is called occupied with no evidence")
        counts[occ.status] += 1
    if sum(counts.values()) != len(Site):
        raise SiteNotDeclared("the statuses do not cover every site exactly once")
    return {"sites": len(Site), "by_status": counts}


def occupancy(site: Site) -> Occupancy:
    if not isinstance(site, Site):
        raise SiteNotDeclared(repr(site))
    return SITE_OCCUPANCY[site]
