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
    NERVE_IN_LIMB = "along a limb nerve, peripheral to the plexus"
    NERVE_ROOT_AND_CANAL = "plexus, nerve root and spinal canal reached by that growth"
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
    S.NERVE_IN_LIMB: Occupancy(CONTIGUOUS, THIN, ("vanstee2017", "narita2020"),
        note="reached by growth along the nerve, not by blood. A margin around the nerve inside the "
             "limb is anatomically available, at the cost of the nerve"),
    S.NERVE_ROOT_AND_CANAL: Occupancy(CONTIGUOUS, THIN, ("stokes2023", "vanstee2017"),
        note="SPLIT OUT of the limb-nerve row on 2026-12-31. The two were one label and they are two "
             "different access arguments: inside the limb the barrier is GEOMETRIC, and an operation "
             "or a radiation field can be put around the nerve; at the root and inside the canal the "
             "barrier is the body's own, the blood-nerve and blood-spinal-cord barrier, which a "
             "blood-delivered agent does not cross, and removing the limb does not remove the root. "
             "In 30 dogs with a nerve-sheath tumour of the plexus or root, taking the limb alone "
             "left the root behind and the operation had to be extended into the canal"),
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


# ---------------------------------------------------------------------------------------------
# The bundling audit. A row is bundled when two BARRIER CLASSES or two ACCESS ARGUMENTS sit under
# one label, which is not the same as two organs sitting under one label: liver, spleen and kidney
# share one access argument (a blood-borne deposit reached systemically) and are not bundled, while
# "along a nerve toward the canal" held a geometric barrier and the body's own barrier at once and
# was. A bundled row scores at its WORST half, so the better half's reachability disappears without
# anyone seeing it go. Every row is declared here, single or bundled; `validate` fails on a row
# that is not, so a new row cannot be added without this judgement being made.
# ---------------------------------------------------------------------------------------------
SINGLE = "one barrier class and one access argument"

BARRIER_ARGUMENTS: dict[Site, tuple[str, ...]] = {
    S.TRUNK_UPPER_LIMB_SUPERFICIAL: (SINGLE,),
    S.TRUNK_UPPER_LIMB_DEEP: (
        "a muscle compartment, where a margin runs along the fascial plane",
        "fixation to the body wall, where it does not without opening the cavity"),
    S.LOWER_LIMB: (SINGLE,),
    S.PERINEUM_ISCHIATIC: (SINGLE,),
    S.HEAD_NECK_SKIN: (
        "head and neck skin with a margin available",
        "the skin beside the eye, where it is not, and where the compartment behind it may not be "
        "removed at all"),
    S.SCAR_AND_SURGICAL_FIELD: (SINGLE,),
    S.OVERLYING_SKIN: (SINGLE,),
    S.IN_TRANSIT_SUBCUTIS: (SINGLE,),
    S.NERVE_IN_LIMB: (SINGLE,),
    S.NERVE_ROOT_AND_CANAL: (SINGLE,),
    S.BODY_CAVITY_BY_EXTENSION: (SINGLE,),
    S.UNDERLYING_BONE: (SINGLE,),
    S.REGIONAL_NODE: (SINGLE,),
    S.LUNG: (SINGLE,),
    S.DISTANT_SKIN_SUBCUTIS: (SINGLE,),
    S.ABDOMINAL_ORGANS: (SINGLE,),
    S.SKELETON: (SINGLE,),
    S.BRAIN_AND_CSF: (
        "brain tissue behind the blood-brain barrier",
        "the fluid, which a spinal injection reaches without crossing it"),
    S.EYE: (SINGLE,),
    S.ORAL_CAVITY: (SINGLE,),
    S.JOINT_LINING: (SINGLE,),
    S.ABDOMINAL_VISCERA_PRIMARY: (SINGLE,),
    S.RETROPERITONEUM: (SINGLE,),
    S.BONE_FORMING_PRIMARY: (SINGLE,),
    S.NERVE_PLEXUS_ROOT_CRANIAL: (SINGLE,),
    S.OTHER_LINES_DISEASES_IN_SKIN: (SINGLE,),
}

# Why each bundled row is still carried as one row, and what it costs.
BUNDLES_NOT_SPLIT: dict[Site, str] = {
    S.TRUNK_UPPER_LIMB_DEEP:
        "both halves are in the same two series and neither reports its outcome separately, so a "
        "split would invent two occupancy records out of one. Carried as one row scored at the "
        "worse half, fixation to the body wall; the cost is that a dog whose tumour sits in muscle "
        "with a clean plane is being graded on the harder case",
    S.HEAD_NECK_SKIN:
        "the periocular half has no series of its own in this group. The eye itself is a row, and "
        "removing it is off the table on this line, so the eye is covered; what is bundled is the "
        "SKIN beside it, scored at the harder half",
    S.BRAIN_AND_CSF:
        "nothing was ever shown in either half in this group, so the row carries no verdict and the "
        "bundle costs nothing. If a deposit is ever reported there the row has to be split first, "
        "because the two halves have different answers",
}


# Which half of a bundled row the row is scored at. HARDER means the row carries the access argument
# of the half that is harder to reach, so a verdict there is the conservative one; EASIER means the
# better-accessed half is speaking for both, which overstates reach and has to be justified in words.
HARDER, EASIER = "HARDER", "EASIER"
WHICH_HALF_SPEAKS: dict[Site, tuple[str, str]] = {
    S.TRUNK_UPPER_LIMB_DEEP: (HARDER,
        "fixation to the body wall, not the clean fascial plane. An element that can only take the "
        "muscle half therefore reads '-' here: the compartmental operation was given a 'Y' when it "
        "entered the catalogue and that was corrected the same day, because a tumour fixed to the "
        "body wall cannot be taken inside its fascia without opening the cavity"),
    S.HEAD_NECK_SKIN: (HARDER,
        "the skin beside the eye, where no margin is available and the compartment behind it may not "
        "be removed at all on this line. The compartmental operation reads '-' here for the same "
        "reason, although the one canine case in this group was a neck muscle"),
    S.BRAIN_AND_CSF: (HARDER,
        "brain tissue behind an intact barrier, not the fluid a spinal injection reaches without "
        "crossing it. Six blood-delivered elements read 'Y' here until 2026-12-31, which let the "
        "better-accessed half speak for both: an antibody, a vaccine, a cell product and a "
        "bacterial-wall agent do not cross an intact barrier, and none of them is a spinal "
        "injection. Those four now read '-'. The two small molecules keep their 'Y' on the same "
        "argument the nerve-root row already uses: a deposit that takes up contrast has an open "
        "barrier, and the mass that crosses it is the thing that decides, which is why 300 times "
        "the contrast agent's mass does not"),
}


def which_half_speaks() -> dict[str, object]:
    """For every bundled row, whether the row carries the harder or the easier access argument."""
    bundled = [s for s, v in BARRIER_ARGUMENTS.items() if v != (SINGLE,)]
    missing = [s.name for s in bundled if s not in WHICH_HALF_SPEAKS]
    if missing:
        raise ValueError(f"these bundled rows do not say which half speaks for them: {missing}")
    easier = {s.name: WHICH_HALF_SPEAKS[s][1] for s in bundled if WHICH_HALF_SPEAKS[s][0] == EASIER}
    return {
        "bundled_rows": len(bundled),
        "scored_at_the_harder_half": [s.name for s in bundled if WHICH_HALF_SPEAKS[s][0] == HARDER],
        "scored_at_the_easier_half": easier,
        "why": {s.name: WHICH_HALF_SPEAKS[s][1] for s in bundled},
        "reading": (
            "Sharing a label is not the whole fault. The question is WHICH of the two halves is "
            "speaking: a row scored at the better-accessed half reports reach the harder half does "
            "not have. This line's split nerve row had the opposite fault, the canal's argument "
            "speaking for the limb, which hid reach that was really there. Both directions are "
            "errors and only one of them flatters the programme"),
    }


def bundling_audit() -> dict[str, object]:
    """Which rows hold more than one access argument, and what that costs."""
    missing = [s.name for s in SITE_ORDER if s not in BARRIER_ARGUMENTS]
    if missing:
        raise ValueError(f"these rows are not declared single or bundled: {missing}")
    bundled = {s.name: list(v) for s, v in BARRIER_ARGUMENTS.items() if v != (SINGLE,)}
    for s in BARRIER_ARGUMENTS:
        if BARRIER_ARGUMENTS[s] != (SINGLE,) and s not in BUNDLES_NOT_SPLIT:
            raise ValueError(f"{s.name} is bundled and carries no reason for not being split")
    return {
        "rows": len(SITE_ORDER),
        "single": sum(1 for v in BARRIER_ARGUMENTS.values() if v == (SINGLE,)),
        "bundled": bundled,
        "which_half_speaks": which_half_speaks(),
        "why_each_is_still_one_row": {s.name: w for s, w in BUNDLES_NOT_SPLIT.items()},
        "split_already_done": {
            "NERVE_IN_LIMB and NERVE_ROOT_AND_CANAL":
                "one label held a geometric barrier and the body's own barrier. Splitting it "
                "CHANGED the answer: the bundled row had been scored at the canal's argument, so "
                "an operation, a radiation field, heat, electrodes, beads and light all read as "
                "not reaching a nerve inside the limb, which they do"},
        "what_a_bundle_does": (
            "a bundled row takes the worst mark among its halves, so the better half's "
            "reachability is spent without appearing anywhere. That is why the count of rows is "
            "not the thing to report; the count of ACCESS ARGUMENTS is"),
    }
