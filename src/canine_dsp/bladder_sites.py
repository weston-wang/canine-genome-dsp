"""Every anatomical site the disease occupies, and what can physically reach each one.

Two rules from the other lines are built in rather than remembered.

1. **An absent site cannot read as closed.** The site list is an enumeration over the whole body
   (`BODY_AUDIT`), every row carries exactly one occupancy mark, and `validate()` fails if a row has
   none or two. A site nobody listed has no row, so no verdict can be printed for it.
2. **Reach is declared, never defaulted.** `REACH` holds one entry for every (delivery channel, site)
   pair, each with its basis. `reach()` raises `SiteNotDeclared` on a missing pair, so a new site or a
   new channel cannot inherit "reaches" by omission.

Occupancy figures are the measured end-of-life shares from a necropsy series of dogs diagnosed on
clinical signs. For the case under analysis (found by screening, nothing visible beyond the bladder)
they are a CEILING, and `occupancy_at_detection()` derives the ceiling for the case and says so.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from . import bladder_evidence as E


class Site(str, Enum):
    TRIGONE_WALL = "bladder wall at the trigone: the primary, grown into the muscle"
    LINING_FIELD = "the rest of the bladder lining: other foci and the mutant field"
    URETHRA = "urethra"
    PROSTATE = "prostate and its ducts"
    UPPER_TRACT = "ureter openings, ureters and the kidney's collecting system"
    PERIVESICAL = "direct extension: fat around the bladder, vagina or uterine stump, pelvic wall"
    REGIONAL_NODES = "regional lymph nodes (iliosacral)"
    DISTANT_NODES = "distant lymph nodes (thoracic and others)"
    LUNG = "lung"
    BONE = "bone, mainly vertebrae"
    LIVER = "liver"
    OTHER_VISCERA = "kidney tissue, adrenal, spleen, heart, gut"
    SKIN = "skin and the tissue under it (perineal, inguinal, ventral abdomen)"
    WALL_TRACT = "abdominal wall and instrument tracts: implantation at a single, findable place"
    PERITONEAL_SURFACE = "the lining of the abdomen as a SURFACE: many small deposits, no one target"
    BRAIN_PARENCHYMA = "a deposit inside the brain tissue itself, behind the blood-brain barrier"
    MENINGES_CSF = ("the coverings of the brain and cord and the fluid around them, behind the "
                    "blood-spinal-fluid barrier: a different barrier and a different route in")
    EYE = "eye"
    JOINT = "joints"
    NOT_REPORTED = ("sites with no report in the sources read: pleura, bone marrow, endocrine "
                    "glands other than the adrenal, testis, muscle")
    NON_INVASIVE_FORM = "the non-invasive papillary form confined to the lining"


class Occupancy(str, Enum):
    SHOWN = "SHOWN OCCUPIED"
    SHOWN_SINGLE_CASE = "SHOWN OCCUPIED (single case)"
    NOT_SHOWN = "NOT SHOWN OCCUPIED"
    OUT_OF_SCOPE = "OUT OF SCOPE"


class Sex(str, Enum):
    MALE = "male"
    FEMALE = "female"


@dataclass(frozen=True)
class SiteRow:
    site: Site
    occupancy: Occupancy
    evidence: tuple[str, ...]          # ledger keys
    end_of_life_share: float | None    # measured share at necropsy or in the cited series
    present_at_detection: str          # what the screening cohort shows for the case
    kills_by: tuple[str, ...]          # death-mode keys that arise here (bladder_death_modes)
    note: str = ""


def _share(key: str) -> float:
    f = E.fact(key)
    return f.share() if isinstance(f.value, tuple) else float(f.value)


ROWS: dict[Site, SiteRow] = {}


def _row(site, occupancy, evidence, share, at_detection, kills_by=(), note=""):
    if site in ROWS:
        raise ValueError(f"site {site.name} is declared twice")
    for k in evidence:
        E.fact(k)
    ROWS[site] = SiteRow(site, occupancy, tuple(evidence), share, at_detection, tuple(kills_by),
                         note)


_row(Site.TRIGONE_WALL, Occupancy.SHOWN, ("case.trigone", "case.muscle_or_deeper"),
     _share("case.trigone"),
     "22 of 32 screened tumours already involve the trigone; 29 of 32 are in muscle or deeper",
     ("urethral_obstruction", "ureteral_obstruction"),
     "The site that makes the disease inoperable and that blocks the outflow.")
_row(Site.LINING_FIELD, Occupancy.SHOWN,
     ("case.multifocal", "field.mutant_urine_without_tumour", "field.new_site_after_benign_nodule"),
     _share("case.multifocal"),
     "14 of 32 screened dogs have more than one focus; the driver mutation is in the urine of "
     "33 of 80 dogs with no tumour at all",
     (), "A supply of new tumours, not only a place where the first one sits.")
_row(Site.URETHRA, Occupancy.SHOWN, ("site.urethra_extension", "site.location_series"),
     _share("site.urethra_extension"),
     "not reported separately for the screened cohort; over half at later stages",
     ("urethral_obstruction", "ascending_infection"))
_row(Site.PROSTATE, Occupancy.SHOWN, ("site.prostate_in_males", "site.prostatic_duct_extension"),
     _share("site.prostate_in_males"),
     "not reported for the screened cohort; 29% of male dogs at later stages, 17 of 39 along the "
     "ducts", ("urethral_obstruction",),
     "Male dogs only. In a female the row is marked NOT APPLICABLE by `rows_for()`.")
_row(Site.UPPER_TRACT, Occupancy.SHOWN, ("site.upper_tract_obstruction",),
     _share("site.upper_tract_obstruction"),
     "the screened cohort had no obstruction; 22 of 53 dogs coming to bladder removal had a "
     "dilated ureter and kidney", ("ureteral_obstruction", "ascending_infection"))
_row(Site.PERIVESICAL, Occupancy.SHOWN, ("case.muscle_or_deeper", "margin.positive"),
     _share("margin.positive"),
     "2 of 32 screened tumours were already through the wall (T3)", (),
     "Measured here as tumour at the cut edge when the whole bladder is removed: 31 of 57.")
_row(Site.REGIONAL_NODES, Occupancy.SHOWN, ("necropsy.node_regional", "site.nodes_at_enrolment"),
     _share("necropsy.node_regional"), "none visible in 32 of 32 screened dogs", ())
_row(Site.DISTANT_NODES, Occupancy.SHOWN, ("necropsy.node_thoracic", "necropsy.node_other"),
     _share("necropsy.node_thoracic") + _share("necropsy.node_other"),
     "none visible in 32 of 32 screened dogs", ())
_row(Site.LUNG, Occupancy.SHOWN, ("necropsy.lung", "site.lung_at_enrolment"),
     _share("necropsy.lung"), "none visible in 32 of 32 screened dogs", ("metastatic_death",))
_row(Site.BONE, Occupancy.SHOWN, ("necropsy.bone", "site.bone_confirmed",
                                  "site.bone_ct_plus_necropsy"),
     _share("necropsy.bone"), "none visible in 32 of 32 screened dogs", ("skeletal_event",))
_row(Site.LIVER, Occupancy.SHOWN, ("necropsy.liver",), _share("necropsy.liver"),
     "none visible in 32 of 32 screened dogs", ("metastatic_death",))
_row(Site.OTHER_VISCERA, Occupancy.SHOWN,
     ("necropsy.kidney", "necropsy.adrenal", "necropsy.spleen", "necropsy.heart", "necropsy.gut"),
     max(_share(f"necropsy.{k}") for k in ("kidney", "adrenal", "spleen", "heart", "gut")),
     "none visible in 32 of 32 screened dogs", ("metastatic_death",),
     "Five organs, each between 2% and 7% at necropsy; the share shown is the largest of them.")
_row(Site.SKIN, Occupancy.SHOWN, ("necropsy.skin", "site.skin_course"), _share("necropsy.skin"),
     "none in the screened cohort", ("metastatic_death",),
     "No remission in any of 12 dogs once present; possible spread through urine-scalded skin.")
_row(Site.WALL_TRACT, Occupancy.SHOWN,
     ("site.wall_seeding_after_cystotomy", "site.wall_seeding_without_cystotomy",
      "site.needle_tract_seeding_case"),
     _share("site.wall_seeding_after_cystotomy"),
     "created by procedures: 18 of 177 dogs after a cystotomy against 6 of 367 without one", (),
     "No remission in any of 18 treated dogs once clinically detectable. SPLIT OUT of a row that "
     "also covered the lining of the abdomen: the measured counts are of wall and tract deposits, "
     "which is a findable place a beam can be aimed at, and they are NOT counts of surface spread.")
_row(Site.PERITONEAL_SURFACE, Occupancy.NOT_SHOWN, ("necropsy.distant_any",), None,
     "no separate report", (),
     "The other half of the split. No source read reports surface spread of the abdominal lining "
     "separately from wall and tract deposits, so this row is NOT SHOWN OCCUPIED rather than "
     "carrying the tract's numbers. The access argument is what differs and is why it is its own "
     "row: a surface has no single deposit for a focused beam, and a drug reaches a serosal surface "
     "from the blood side rather than through it.")
_row(Site.BRAIN_PARENCHYMA, Occupancy.SHOWN, ("necropsy.brain",), _share("necropsy.brain"),
     "none in the screened cohort", ("metastatic_death",),
     "SPLIT OUT of a row labelled 'brain'. The necropsy count is of deposits in brain TISSUE, and "
     "the barrier argument for tissue is the blood-brain barrier.")
_row(Site.MENINGES_CSF, Occupancy.NOT_SHOWN, ("necropsy.distant_any",), None,
     "no separate report", (),
     "The other half of that split, and the reason the split matters: this compartment sits behind "
     "a DIFFERENT barrier, is reached by a DIFFERENT route (into the fluid), and has no single "
     "deposit for a focused beam -- so the one declared reach that covered 'brain' was carrying the "
     "more flattering of two access arguments. No source read reports it in this disease.")
_row(Site.EYE, Occupancy.SHOWN_SINGLE_CASE, ("site.eye_case",), None,
     "none in the screened cohort", (), "One dog, with thirteen other sites at necropsy.")
_row(Site.JOINT, Occupancy.SHOWN_SINGLE_CASE, ("site.joint_case",), None,
     "none in the screened cohort", (), "One dog.")
_row(Site.NOT_REPORTED, Occupancy.NOT_SHOWN, ("necropsy.distant_any",), None,
     "no report", (),
     "Absent from the necropsy table and from every series read. Carried as a row so that the "
     "absence is a stated finding and not an omission.")
_row(Site.NON_INVASIVE_FORM, Occupancy.OUT_OF_SCOPE, ("case.invasive",), None,
     "3 of the 32 screened tumours were non-invasive", (),
     "A different disease course; the case under analysis is the invasive tumour.")


# -------------------------------------------------------------------------------------------------
# The whole-body audit: the site list is checked against the body, not against itself.
# -------------------------------------------------------------------------------------------------
BODY_AUDIT: dict[str, tuple[Site, ...]] = {
    "bladder wall": (Site.TRIGONE_WALL,),
    "bladder lining": (Site.LINING_FIELD, Site.NON_INVASIVE_FORM),
    "urethra": (Site.URETHRA,),
    "prostate": (Site.PROSTATE,),
    "ureter and renal pelvis": (Site.UPPER_TRACT,),
    "kidney tissue": (Site.OTHER_VISCERA,),
    "vagina, uterus, pelvic fat and wall": (Site.PERIVESICAL,),
    "testis": (Site.NOT_REPORTED,),
    "regional lymph nodes": (Site.REGIONAL_NODES,),
    "distant lymph nodes": (Site.DISTANT_NODES,),
    "spleen": (Site.OTHER_VISCERA,),
    "bone marrow": (Site.NOT_REPORTED,),
    "lung": (Site.LUNG,),
    "pleura": (Site.NOT_REPORTED,),
    "bone": (Site.BONE,),
    "joints": (Site.JOINT,),
    "skeletal muscle": (Site.NOT_REPORTED,),
    "liver": (Site.LIVER,),
    "gut": (Site.OTHER_VISCERA,),
    "adrenal": (Site.OTHER_VISCERA,),
    "other endocrine glands": (Site.NOT_REPORTED,),
    "heart": (Site.OTHER_VISCERA,),
    "skin": (Site.SKIN,),
    "abdominal wall and instrument tracts": (Site.WALL_TRACT,),
    "lining of the abdomen": (Site.PERITONEAL_SURFACE,),
    "brain": (Site.BRAIN_PARENCHYMA,),
    "spinal cord and meninges": (Site.MENINGES_CSF,),
    "eye": (Site.EYE,),
}


# -------------------------------------------------------------------------------------------------
# Delivery channels and explicit reach.
# -------------------------------------------------------------------------------------------------
class Channel(str, Enum):
    BLOOD_SMALL = "by blood: tablets and injected small molecules"
    BLOOD_ANTIBODY = "by blood: antibodies, and the immune cells they release"
    INSTILLED = "instilled into the bladder"
    PELVIC_BEAM = "radiation to the pelvis (whole bladder, urethra, prostate, regional nodes)"
    ARTERIAL = "through the tumour's own arteries (embolisation with drug)"
    EXCISION = "cut out"
    FOCAL_BEAM = "focused radiation to one deposit"


class Reach(str, Enum):
    YES = "REACHES"
    PARTIAL = "PARTLY REACHES"
    NO = "DOES NOT REACH"


class SiteNotDeclared(KeyError):
    """Raised when a (channel, site) pair has no declared reach."""


REACH: dict[tuple[Channel, Site], tuple[Reach, str, tuple[str, ...]]] = {}


def _reach(channel, reach, basis, *sites, evidence=()):
    for k in evidence:
        E.fact(k)
    for s in sites:
        if (channel, s) in REACH:
            raise ValueError(f"reach for {channel.name} at {s.name} is declared twice")
        REACH[(channel, s)] = (reach, basis, tuple(evidence))


_SOLID = (Site.TRIGONE_WALL, Site.LINING_FIELD, Site.URETHRA, Site.PROSTATE, Site.UPPER_TRACT,
          Site.PERIVESICAL, Site.REGIONAL_NODES, Site.DISTANT_NODES, Site.LUNG, Site.BONE,
          Site.LIVER, Site.OTHER_VISCERA, Site.SKIN, Site.WALL_TRACT, Site.JOINT)
_BARRIER = (Site.BRAIN_PARENCHYMA, Site.MENINGES_CSF, Site.EYE)
_SURFACE = (Site.PERITONEAL_SURFACE,)
_UNSCORED = (Site.NOT_REPORTED, Site.NON_INVASIVE_FORM)

_reach(Channel.BLOOD_SMALL, Reach.YES,
       "perfused tissue. Measured for this disease as tumour shrinkage in the bladder, urethra and "
       "prostate on tablets (the lapatinib, sorafenib and COX inhibitor trials) and as conjugate "
       "uptake in nodal and lung deposits on scintigraphy (the folate conjugate trial)", *_SOLID,
       evidence=("reach.folate_conjugate_in_deposits",))
_reach(Channel.BLOOD_SMALL, Reach.NO,
       "conservative default, per agent: no brain or eye level was found for any agent in the "
       "catalogue, and the one agent with a measurement (the MEK inhibitor) is pumped out of the "
       "brain by both efflux transporters in mice. An agent may override this only with a "
       "measurement in the compartment", *_BARRIER, evidence=("reach.mek_inhibitor_brain",))
_reach(Channel.BLOOD_ANTIBODY, Reach.YES,
       "the antibody acts on circulating and tissue immune cells, which traffic to perfused sites. "
       "Measured as remission of bladder and of prostatic tumours on the anti-CCR4 antibody",
       *_SOLID)
_reach(Channel.BLOOD_ANTIBODY, Reach.NO,
       "antibodies do not cross the intact barrier in useful amounts; no measurement to the "
       "contrary was found", *_BARRIER)
_reach(Channel.INSTILLED, Reach.PARTIAL,
       "measured in the dog bladder wall: the drug halves every 500 micrometres of depth, 24 ug/g "
       "under the lining against 1 ug/g at 2 millimetres. It reaches the lining and the first "
       "millimetre, not a tumour grown into muscle", Site.TRIGONE_WALL,
       evidence=("depth.halving_distance_um", "depth.surface_ug_per_g", "depth.at_2000um_ug_per_g"))
_reach(Channel.INSTILLED, Reach.YES,
       "the lining is the surface the instilled drug bathes; same measurement", Site.LINING_FIELD,
       evidence=("depth.surface_ug_per_g",))
_reach(Channel.INSTILLED, Reach.PARTIAL,
       "only the surface the urine passes, during voiding", Site.URETHRA)
_reach(Channel.INSTILLED, Reach.NO, "outside the bladder cavity", Site.PROSTATE, Site.UPPER_TRACT,
       Site.PERIVESICAL, Site.REGIONAL_NODES, Site.DISTANT_NODES, Site.LUNG, Site.BONE, Site.LIVER,
       Site.OTHER_VISCERA, Site.SKIN, Site.WALL_TRACT, Site.JOINT, *_BARRIER)
_reach(Channel.PELVIC_BEAM, Reach.YES,
       "inside the treated volume of the published whole-pelvis and bladder protocols",
       Site.TRIGONE_WALL, Site.LINING_FIELD, Site.URETHRA, Site.PROSTATE, Site.PERIVESICAL,
       Site.REGIONAL_NODES)
_reach(Channel.PELVIC_BEAM, Reach.PARTIAL,
       "the ureter openings are in the volume; the ureters above the pelvis and the kidneys are "
       "kept out of it on purpose", Site.UPPER_TRACT)
_reach(Channel.PELVIC_BEAM, Reach.NO, "outside the pelvis", Site.DISTANT_NODES, Site.LUNG,
       Site.BONE, Site.LIVER, Site.OTHER_VISCERA, Site.SKIN, Site.WALL_TRACT, Site.JOINT,
       *_BARRIER)
_reach(Channel.ARTERIAL, Reach.YES,
       "measured: tumour volume fell in 29 of 29 dogs after embolisation through the feeding "
       "arteries of bladder and urethral tumours, and in 20 of 20 prostates",
       Site.TRIGONE_WALL, Site.URETHRA, Site.PROSTATE,
       evidence=("reach.arterial_bladder_volume_fell", "reach.arterial_prostate_volume_fell"))
_reach(Channel.ARTERIAL, Reach.NO,
       "the catheter treats the territory of the artery it is in and nothing else",
       Site.LINING_FIELD, Site.UPPER_TRACT, Site.PERIVESICAL, Site.REGIONAL_NODES,
       Site.DISTANT_NODES, Site.LUNG, Site.BONE, Site.LIVER, Site.OTHER_VISCERA, Site.SKIN,
       Site.WALL_TRACT, Site.JOINT, *_BARRIER)
_reach(Channel.EXCISION, Reach.PARTIAL,
       "measured: tumour at the cut edge in 31 of 57 whole-bladder removals; the trigone cannot be "
       "removed without the outflow", Site.TRIGONE_WALL, Site.URETHRA, Site.PROSTATE,
       Site.PERIVESICAL, evidence=("margin.positive",))
_reach(Channel.EXCISION, Reach.PARTIAL,
       "removing the bladder removes its lining but not the lining of the urethra, ureters and "
       "kidney", Site.LINING_FIELD)
_reach(Channel.EXCISION, Reach.NO,
       "not removed by a bladder operation", Site.UPPER_TRACT, Site.REGIONAL_NODES,
       Site.DISTANT_NODES, Site.LUNG, Site.BONE, Site.LIVER, Site.OTHER_VISCERA, Site.SKIN,
       Site.WALL_TRACT, Site.JOINT, *_BARRIER)
_reach(Channel.FOCAL_BEAM, Reach.YES,
       "a single visible deposit can be targeted wherever a beam can be aimed",
       Site.BONE, Site.BRAIN_PARENCHYMA, Site.EYE, Site.LUNG, Site.LIVER, Site.SKIN, Site.WALL_TRACT,
       Site.DISTANT_NODES, Site.REGIONAL_NODES, Site.JOINT)
_reach(Channel.FOCAL_BEAM, Reach.NO,
       "covered by the pelvic volume instead, or too diffuse to aim at",
       Site.TRIGONE_WALL, Site.LINING_FIELD, Site.URETHRA, Site.PROSTATE, Site.UPPER_TRACT,
       Site.PERIVESICAL, Site.OTHER_VISCERA)
_reach(Channel.FOCAL_BEAM, Reach.NO,
       "THE REASON THE SPLIT MATTERS. A focused beam needs one deposit to aim at. Neither of these "
       "is one: the lining of the abdomen is a surface, and the coverings and the fluid are a "
       "compartment. The row that bundled each of these with a findable deposit was declaring the "
       "findable one's access for both",
       Site.PERITONEAL_SURFACE, Site.MENINGES_CSF)
_reach(Channel.BLOOD_SMALL, Reach.PARTIAL,
       "a serosal surface is reached from the blood side, not through it: the deposit is fed by the "
       "vessels under it, so a small deposit is perfused and a thick one is not. No concentration "
       "has been measured in this compartment in this disease, so the mark is PARTLY, not REACHES",
       Site.PERITONEAL_SURFACE)
_reach(Channel.BLOOD_ANTIBODY, Reach.PARTIAL,
       "same argument as for small molecules, and large molecules cross a serosal surface worse",
       Site.PERITONEAL_SURFACE)
_reach(Channel.INSTILLED, Reach.NO,
       "the instilled drug is inside the bladder; a leak into the abdomen is the complication these "
       "protocols are designed to avoid, not a route", Site.PERITONEAL_SURFACE)
_reach(Channel.PELVIC_BEAM, Reach.NO, "the pelvic volume is drawn to spare the gut and the lining "
       "of the abdomen, which is the dose-limiting structure for it", Site.PERITONEAL_SURFACE)
_reach(Channel.ARTERIAL, Reach.NO,
       "the catheter treats the territory of the artery it is in and nothing else",
       Site.PERITONEAL_SURFACE)
_reach(Channel.EXCISION, Reach.NO,
       "a bladder operation does not remove the lining of the abdomen, and an operation is what "
       "seeds it", Site.PERITONEAL_SURFACE)
for _c in Channel:
    _reach(_c, Reach.NO, "not a site with disease to reach (see its occupancy mark)", *_UNSCORED)


def reach(channel: Channel, site: Site) -> tuple[Reach, str]:
    try:
        r, basis, _ = REACH[(channel, site)]
        return r, basis
    except KeyError:
        raise SiteNotDeclared(
            f"no reach declared for {getattr(channel, 'name', channel)!r} at "
            f"{getattr(site, 'name', site)!r}. Declare it with its basis; an undeclared pair must "
            f"not default to reaching") from None


def validate_reach_is_explicit() -> dict:
    missing = [(c.name, s.name) for c in Channel for s in Site if (c, s) not in REACH]
    if missing:
        raise SiteNotDeclared(f"undeclared (channel, site) pairs: {missing}")
    return {"channels": len(Channel), "sites": len(Site), "pairs": len(REACH)}


# -------------------------------------------------------------------------------------------------
# Rows as seen by one dog, and the checks that make a missing row a failure.
# -------------------------------------------------------------------------------------------------
NOT_APPLICABLE = "NOT APPLICABLE"


def rows_for(sex: Sex) -> dict[Site, str]:
    """The occupancy mark of every row for one dog. A female has no prostate: that row is marked
    NOT APPLICABLE, which says the compartment is absent, not that it is closed."""
    out = {}
    for s, r in ROWS.items():
        if s is Site.PROSTATE and sex is Sex.FEMALE:
            out[s] = NOT_APPLICABLE
        else:
            out[s] = r.occupancy.value
    return out


def scored_sites(sex: Sex) -> tuple[Site, ...]:
    """Sites that must receive a closure verdict for this dog."""
    marks = rows_for(sex)
    return tuple(s for s in Site
                 if marks[s] in (Occupancy.SHOWN.value, Occupancy.SHOWN_SINGLE_CASE.value))


def validate() -> dict:
    """Marks cover every row exactly once; the body audit leaves no part of the dog without a row."""
    missing = [s.name for s in Site if s not in ROWS]
    if missing:
        raise ValueError(f"sites with no row (and so no mark): {missing}")
    audited = {s for sites in BODY_AUDIT.values() for s in sites}
    unaudited = [s.name for s in Site if s not in audited]
    if unaudited:
        raise ValueError(f"site rows not tied to any body part in the audit: {unaudited}")
    for sex in Sex:
        marks = rows_for(sex)
        if set(marks) != set(Site):
            raise ValueError(f"marks for a {sex.value} dog do not cover every row exactly once")
    validate_reach_is_explicit()
    counts: dict[str, int] = {}
    for r in ROWS.values():
        counts[r.occupancy.value] = counts.get(r.occupancy.value, 0) + 1
    return {"rows": len(ROWS), "body_parts_audited": len(BODY_AUDIT), "marks": counts,
            "scored_male": len(scored_sites(Sex.MALE)),
            "scored_female": len(scored_sites(Sex.FEMALE))}


def occupancy_at_detection(site: Site) -> dict:
    """A ceiling on the chance that a distant site already holds cells when the tumour is found by
    screening.

    DERIVED. The screened cohort had nothing visible beyond the bladder in 32 of 32 dogs, yet 26%
    had distant spread at death. Scaling each site's necropsy share by the ratio of that 26% to the
    58% of the necropsy series treats EVERY later deposit as already seeded on the day of
    detection. That is the unfavourable reading, so the figure is a ceiling, and it is used as one.
    """
    row = ROWS[site]
    if row.end_of_life_share is None or site in (Site.TRIGONE_WALL, Site.LINING_FIELD,
                                                 Site.URETHRA, Site.PROSTATE, Site.UPPER_TRACT,
                                                 Site.PERIVESICAL, Site.WALL_TRACT):
        return {"site": site.name, "ceiling": None,
                "reason": "local or procedure-created site: read its row, not a scaled share"}
    ratio = float(E.value("case.distant_at_death")) / float(E.value("necropsy.distant_any"))
    return {"site": site.name, "ceiling": row.end_of_life_share * ratio, "ratio": ratio,
            "kind": E.Kind.DERIVED.value,
            "direction": "ceiling: counts every later-seeded deposit as present at detection"}
