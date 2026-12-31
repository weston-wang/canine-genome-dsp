"""Every anatomical place this disease starts in, spreads to, or injures. The table everything else reads from.

THE CASE UNDER ANALYSIS. A tumour of mast cells arising in the skin (dermis or the fat beneath it) of a NEUTERED,
otherwise healthy dog, found as a skin mass, of any grade, any KIT status, at any stage reachable from that
primary. Evidence from another presentation (a gut or spleen primary, the cat, a cell line) is INDIRECT and is
labelled so wherever it is used.

WHY A SEPARATE MODULE. An absent site reads as closed and is not: the histiocyte line reported "every route closes
at every site" for years over a table holding only the skull, and the lymph node line's eye was absent rather
than closed. So the site list is built here, from the literature, BEFORE any closing work, and the closing code
may only return verdicts for rows this table declares.

SEVEN WAYS A ROW IS HANDLED, EXACTLY ONE PER ROW (`check_partition` enforces it):

    COMPUTED_LOCAL        a place a local treatment can be aimed at; closed or not by the local ledger
    COMPUTED_SYSTEMIC     reached through the blood with no barrier; closed or not by the systemic ledger
    COMPUTED_BARRIER      reached through the blood across a barrier; carries its own access figures
    NOT_SHOWN_OCCUPIED    searched for and not found occupied by this disease. NOT a closure: the row still
                          carries its computed margin, so the mark hides nothing
    NOT_APPLICABLE        the compartment is absent in the patient this line assumes (a neutered dog has no testis)
    OUT_OF_SCOPE          a different disease. Not the same claim as not-applicable: the dog has the organ
    HARMED_NOT_OCCUPIED   the disease injures this organ from a distance by what its cells release. These rows
                          belong to the harm ledger, and the harm is charged to the DISEASE

No row bundles two organs that one action would close differently (the histiocyte line's testis-and-prostate row
is the defect this rule comes from). The one deliberately grouped row says why the grouping is legitimate.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .evidence import fact
from .sources import SOURCES


class Handling(Enum):
    COMPUTED_LOCAL = "computed, local"
    COMPUTED_SYSTEMIC = "computed, blood-borne"
    COMPUTED_BARRIER = "computed, behind a barrier"
    NOT_SHOWN_OCCUPIED = "not shown to be occupied"
    NOT_APPLICABLE = "not applicable to this patient"
    OUT_OF_SCOPE = "out of scope (a different disease)"
    HARMED_NOT_OCCUPIED = "injured by the disease, not occupied"


COMPUTED = (Handling.COMPUTED_LOCAL, Handling.COMPUTED_SYSTEMIC, Handling.COMPUTED_BARRIER)


class SiteNotDeclared(KeyError):
    """Raised when code asks about a site this table does not hold."""


@dataclass(frozen=True)
class Site:
    key: str
    group: str
    name: str
    handling: Handling
    compartment: str          # which ledger computes it: primary, bed, in_transit, node, basin, blood_borne, barrier, ""
    found: str                # how often, and in whom, in plain words
    facts: tuple = ()         # names in the fact registry that carry the counts
    sources: tuple = ()       # sources read for the row that carry no count used by the model
    wide_margin_possible: bool = True
    note: str = ""


A = "A. Where it starts"
B = "B. Spread near the primary"
C = "C. Spread through the blood"
D = "D. Behind a barrier, or special"
E = "E. Organs it injures without being there"
F = "F. Not applicable, or a different disease"

_ROWS = (
    # ---------------------------------------------------------------------------------------------------------- A
    Site("skin_trunk_proximal_limb", A, "Skin of the trunk or upper limb", Handling.COMPUTED_LOCAL, "primary",
         "The usual presenting tumour; a wide cut is anatomically possible.",
         sources=("donnelly2015", "kiupel2011")),
    Site("skin_distal_limb_digit", A, "Skin of the lower limb or a digit", Handling.COMPUTED_LOCAL, "primary",
         "Common; there is not enough skin for a wide cut, so local control leans on other local agents.",
         sources=("musser2024",), wide_margin_possible=False,
         note="Most tumours in the field series of the injected local agent were on a limb."),
    Site("skin_head_muzzle", A, "Skin of the head, muzzle or nose", Handling.COMPUTED_LOCAL, "primary",
         "24 dogs with a muzzle tumour: 6 already at nodal stage, local control 75% at one year and 50% at three, "
         "and 8 of the 9 that died of the tumour failed locally or in the node.",
         facts=("local_control_muzzle_one_year",), sources=("gieger2003", "lamprehttratar2026"),
         wide_margin_possible=False),
    Site("skin_pinna", A, "Ear flap", Handling.COMPUTED_LOCAL, "primary",
         "39 dogs: 22 had nodal spread; 19 were high grade.", facts=("nodal_spread_pinna_primary",)),
    Site("eyelid", A, "Eyelid", Handling.COMPUTED_LOCAL, "primary",
         "Case report: removed with a skin graft, the eye kept, no recurrence at one year.", sources=("mu2021",),
         wide_margin_possible=False, note="Closed by therapy with the globe in place; removing the eye is barred."),
    Site("conjunctiva", A, "Conjunctiva (a surface lining, treated as skin)", Handling.COMPUTED_LOCAL, "primary",
         "32 dogs: margins incomplete in 25 of 30, 2 local recurrences, no dog died of the tumour.",
         facts=("tumour_death_conjunctival_primary", "local_recurrence_conjunctival_primary"),
         wide_margin_possible=False, note="The globe is not removed."),
    Site("oral_mucosa_lip", A, "Mouth lining and lip margin (a surface lining, treated as skin)",
         Handling.COMPUTED_LOCAL, "primary",
         "33 dogs: 18 already had nodal spread at diagnosis.", facts=("nodal_spread_oral_mucosal_primary",),
         wide_margin_possible=False),
    Site("skin_perineum", A, "Skin around the anus", Handling.COMPUTED_LOCAL, "primary",
         "68 dogs with a groin or perineal tumour: 79% tumour-free at one year, 71% at two. Set against 87 dogs "
         "with tumours elsewhere, 37 such dogs did no worse, so the location is not an escape by itself. The "
         "margin is limited by the sphincter.",
         facts=("tumour_free_two_years_groin_or_perineal",), sources=("sfiligoi2005",), wide_margin_possible=False),
    Site("skin_groin_prepuce", A, "Skin of the groin and prepuce", Handling.COMPUTED_LOCAL, "primary",
         "Counted with the perineal tumours in the same two series; outcome no worse than other skin.",
         sources=("cahalane2004", "sfiligoi2005"), wide_margin_possible=False),
    Site("skin_scrotum", A, "Scrotal skin", Handling.COMPUTED_LOCAL, "primary",
         "Listed first among the commonest scrotal tumours in 676 pathology cases (no count in the abstract). "
         "Kept apart from the testis: a neutered dog may still have scrotal skin, and removing that skin is a "
         "skin operation, not removal of an organ.", sources=("trappler2014",)),
    Site("skin_perivulvar", A, "Skin around the vulva", Handling.COMPUTED_LOCAL, "primary",
         "64 dogs, 85% low grade, median survival 868 days.", sources=("ahrens2026",), wide_margin_possible=False),
    Site("subcutis", A, "Fat beneath the skin (subcutaneous form)", Handling.COMPUTED_LOCAL, "primary",
         "A recognised form with its own behaviour: none of 60 carried the common KIT duplication in one series and "
         "12 of 216 in another.", facts=("kit_exon11_subcutaneous_form",), sources=("thompson2011",)),
    # ---------------------------------------------------------------------------------------------------------- B
    Site("surgical_bed", B, "The wound bed after removal", Handling.COMPUTED_LOCAL, "bed",
         "Low grade removed completely recurred in 2 of 51; high grade removed completely in 14 of 39, whatever "
         "the width of the clean margin. Middle grade removed incompletely and left alone: 7 of 30. With "
         "radiation added to the bed: 20 of 302.",
         facts=("local_recurrence_complete_low_grade", "local_recurrence_complete_high_grade",
                "local_recurrence_incomplete_middle_grade", "local_recurrence_high_grade_stage_one",
                "local_recurrence_irradiated_bed_middle_grade", "local_recurrence_after_adjunct_radiation")),
    Site("in_transit_skin", B, "Skin and lymph channels between the primary and its node", Handling.COMPUTED_LOCAL,
         "in_transit",
         "Regional dissemination, swelling or ulceration was the presenting sign in 12 of 16 dogs that went on to "
         "systemic disease; skin deposits beyond the primary are described in advanced cases.",
         sources=("okeefe1987", "ilyinskaya2018")),
    Site("sentinel_node", B, "The first draining lymph node", Handling.COMPUTED_LOCAL, "node",
         "Normal-sized on examination and already seeded in 48 of 94 dogs once it was mapped and removed.",
         facts=("occult_nodal_disease_in_normal_sized_node", "nodal_spread_at_presentation")),
    Site("node_basin_beyond_sentinel", B, "Further nodes in the same basin", Handling.COMPUTED_LOCAL, "basin",
         "Nodal relapse after removal of the primary: 6 of 49 high-grade dogs that were node-negative at surgery. "
         "Of 31 highest-grade dogs given radiation to the scar and the regional nodes and no drug, 16 were put "
         "down with progression in the bed or the basin and 1 with distant spread.",
         facts=("nodal_relapse_high_grade_stage_one", "local_regional_failure_highest_grade_after_radiation",
                "systemic_failure_highest_grade_after_radiation")),
    # ---------------------------------------------------------------------------------------------------------- C
    Site("distant_nodes", C, "Lymph nodes in other regions (abdominal, thoracic, mediastinal)",
         Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "Enlarged nodes are among the commonest findings in systemic disease; the mediastinum was seeded in one "
         "necropsy case.", sources=("okeefe1987", "beltran2010", "yale2020")),
    Site("spleen", C, "Spleen", Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "21 of 205 dogs at staging.", facts=("spleen_spread_at_staging", "visceral_spread_at_staging")),
    Site("liver", C, "Liver", Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "13 of 205 dogs at staging; 12 had both liver and spleen.", facts=("liver_spread_at_staging",)),
    Site("bone_marrow", C, "Bone marrow", Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "7 of 157 dogs over the course; 5 of 9 examined in systemic disease. A site of tumour AND the organ "
         "chemotherapy spends, so the two are drawn together and never scored side by side.",
         facts=("marrow_infiltration_overall", "marrow_involved_in_systemic_disease")),
    Site("blood", C, "Circulating blood", Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "Mast cells in blood or buffy coat in 6 of 16 dogs with systemic disease.",
         facts=("blood_mast_cells_in_systemic_disease",)),
    Site("skin_elsewhere_metastatic", C, "Skin elsewhere, seeded from the first tumour", Handling.COMPUTED_SYSTEMIC,
         "blood_borne", "Skin deposits of the same clone in advanced disease.", sources=("ilyinskaya2018",)),
    Site("skin_elsewhere_new_primary", C, "Skin elsewhere, a NEW unrelated tumour", Handling.COMPUTED_LOCAL, "primary",
         "15 of 49, 14 of 45, 11 of 28 and 14 of 94 dogs in four series. Not spread: a second tumour from the same "
         "predisposition, which no treatment of the first one can prevent.",
         facts=("new_skin_tumour_after_excision_high_grade", "new_skin_tumour_after_irradiated_bed",
                "new_skin_tumour_after_incomplete_excision", "new_skin_tumour_sentinel_node_cohort")),
    Site("bone", C, "Bone", Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "One necropsy-confirmed case infiltrating the sphenoid bones, with blindness from the bone lesion and a "
         "normal retina.", sources=("beltran2010",)),
    Site("heart_and_pericardium", C, "Heart muscle and the pericardium", Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "One necropsy case from a high-grade skin tumour: heart, pericardium, mediastinum and spleen seeded, "
         "with the draining nodes and the liver clear.", sources=("yale2020",),
         note="The fluid it produces is a separate row: fluid around the heart kills by pressure, not by cell count."),
    Site("pericardial_fluid", C, "Fluid around the heart", Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "Tumour cells in a bloody pericardial effusion in the same case.", sources=("yale2020",),
         note="Its harm is mechanical and is charged to the disease in the harm ledger."),
    Site("pleural_and_peritoneal_fluid", C, "Fluid in the chest and in the abdomen", Handling.COMPUTED_SYSTEMIC,
         "blood_borne",
         "Tumour cells in abdominal fluid seven months after a well-differentiated skin tumour; fluid in the "
         "chest in two further cases.", sources=("desouza2001", "yale2020", "ramdass2021"),
         note="GROUPED ON PURPOSE: both are fluid in a serous cavity in equilibrium with plasma, drained the same way."),
    Site("other_perfused_viscera", C, "Gut wall as a deposit, kidney, adrenal, pancreas",
         Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "Intestine is named in one highest-grade dog; otherwise described only as 'multiple organs' at necropsy, "
         "and no series counts these one by one.", sources=("hahn2004", "beltran2010", "okeefe1987"),
         note="GROUPED ON PURPOSE: these share one mechanism (no barrier, unbound drug equilibrates with plasma) and "
              "nothing in the programme is aimed at one of them rather than another, so no action closes part of "
              "the row."),
    # ---------------------------------------------------------------------------------------------------------- D
    Site("extradural_spinal_space", D, "The space around the spinal cord, outside its covering",
         Handling.COMPUTED_SYSTEMIC, "blood_borne",
         "Five cases now: one case report, and a series in which ALL FOUR canine spinal tumours of this kind were "
         "extradural -- two distinct epidural masses, one invading from the paravertebral muscle, one in bone. "
         "Outside the dura there is no barrier, so this is ordinary perfused tissue for a drug; what is special is "
         "that a small mass there compresses the cord.",
         facts=("spinal_lesions_outside_the_dura",), sources=("cooper2009", "moore2017spine"),
         note="Split from the cord itself: the two sit on opposite sides of the barrier, so one figure cannot serve "
              "both. The series also supplies this row's only outcome, and it is the longest in the table: the dog "
              "with a primary low-grade epidural tumour was clinically normal FOUR YEARS after surgery with "
              "adjunctive lomustine, a systemic drug working where a barrier was once assumed."),
    Site("spinal_cord_and_nerve_roots", D, "Spinal cord and cauda equina, inside the covering",
         Handling.COMPUTED_BARRIER, "barrier",
         "One necropsy case: tumour cells and bleeding in the lumbosacral cord and cauda equina. One case inside "
         "the covering against five outside it.",
         sources=("tyrrell2001",)),
    Site("brain", D, "Brain", Handling.NOT_SHOWN_OCCUPIED, "barrier",
         "No blood-borne deposit found in the literature searched. The one intracranial case was a neck tumour "
         "growing straight through the occipital bone, which is local extension and is handled as local disease.",
         sources=("kingsbury2024",)),
    Site("lung", D, "Lung", Handling.NOT_SHOWN_OCCUPIED, "blood_borne",
         "None of 220 staged dogs had a convincing lung deposit. The one case of widespread spread inside the "
         "chest seeded heart, pericardium and mediastinum, not lung tissue.",
         facts=("lung_deposit_on_staging",), sources=("yale2020",)),
    Site("eye_front_chamber_and_uvea", D, "Inside the eye: front chamber, iris and ciliary body",
         Handling.COMPUTED_BARRIER, "barrier",
         "One case: tumour cells in the fluid of the front chamber of a neutered dog with tumours under the skin, "
         "dead two months later. A German report describes a tumour of the iris.",
         sources=("boostrom2014", "vonbabo2011"),
         note="Occupied, so it is computed. Removing the eye is barred; this row has to close by treatment."),
    Site("eye_retina_and_vitreous", D, "Inside the eye: retina and vitreous", Handling.NOT_SHOWN_OCCUPIED, "barrier",
         "Not found. The one case of blindness had a normal retina; the lesion was in bone.",
         sources=("beltran2010",)),
    Site("prostate", D, "Prostate", Handling.NOT_SHOWN_OCCUPIED, "blood_borne",
         "No report found. Listed on its own because castration does not remove it, so it must not ride on the "
         "testis row."),
    # ---------------------------------------------------------------------------------------------------------- E
    Site("stomach_and_duodenum", E, "Stomach and duodenum", Handling.HARMED_NOT_OCCUPIED, "",
         "Ulcers in 4 of 16 dogs dying with systemic disease; plasma histamine is raised in dogs with this tumour "
         "whatever its stage, grade or size.",
         facts=("stomach_or_duodenal_ulcer_in_systemic_disease",), sources=("fox1990", "howard1969"),
         note="Also the organ the kinase inhibitors and the steroid injure. Disease harm and drug harm meet here."),
    Site("circulation", E, "Circulation (blood pressure)", Handling.HARMED_NOT_OCCUPIED, "",
         "Collapse from a sudden release of the cells' contents, spontaneous or set off by handling, surgery or "
         "rapid tumour kill.", sources=("deridder2021", "schmidtrondon2018")),
    Site("clotting_and_wound", E, "Clotting and the wound itself", Handling.HARMED_NOT_OCCUPIED, "",
         "Clotting abnormal in 3 of 5 dogs tested in systemic disease; released heparin and enzymes cause local "
         "bleeding and swelling.", facts=("clotting_abnormal_in_systemic_disease",)),
    # ---------------------------------------------------------------------------------------------------------- F
    Site("testis", F, "Testis", Handling.NOT_APPLICABLE, "",
         "The patient this line assumes is neutered, so the compartment is absent. That is an assumption about "
         "the dog, named here, and is not a closure."),
    Site("primary_in_gut_or_viscera", F, "A primary in the gut, spleen or liver with no skin tumour",
         Handling.OUT_OF_SCOPE, "",
         "A separate disease: 10 dogs all dead within two months and unresponsive to steroid; 39 gut primaries in "
         "miniature breeds with a very poor outlook.", sources=("takahashi2000", "ozaki2002"),
         note="COST OF THE EXCLUSION: nothing in this line's programme has been tested against that disease."),
    Site("primary_in_airway_nose_or_heart", F, "A primary in the windpipe, nasal cavity or heart with no skin tumour",
         Handling.OUT_OF_SCOPE, "", "Single case reports of each.", sources=("souza2025", "naganobu2000", "wiley2023")),
    Site("infiltrative_skin_disease", F, "Diffuse infiltration of the skin by mast cells (mastocytosis)",
         Handling.OUT_OF_SCOPE, "", "Described as its own entity in a multicentre case series.",
         sources=("mastocytosis2024",)),
)

SITES: dict = {s.key: s for s in _ROWS}


def site(key: str) -> Site:
    try:
        return SITES[key]
    except KeyError:
        raise SiteNotDeclared("no site named %r in the Mast cell table; rows are %s" % (key, sorted(SITES))) from None


def computed_sites() -> tuple:
    return tuple(s for s in _ROWS if s.handling in COMPUTED)


def check_partition() -> dict:
    """Every row is handled exactly one way, every cited fact and source exists, and no key repeats.

    With one handling per row the partition is structural, so what this guards is the rest: a duplicated key
    (the second silently replacing the first), a row citing a count that is not in the registry, and a computed
    row with no ledger to compute it."""
    keys = [s.key for s in _ROWS]
    if len(keys) != len(set(keys)):
        raise AssertionError("a site key appears twice: %s" % sorted(k for k in set(keys) if keys.count(k) > 1))
    for s in _ROWS:
        for f in s.facts:
            fact(f)
        for src in s.sources:
            if src not in SOURCES:
                raise KeyError("site %s cites unknown source %s" % (s.key, src))
        if s.handling in COMPUTED and not s.compartment:
            raise AssertionError("computed site %s names no ledger" % s.key)
        if s.handling in (Handling.HARMED_NOT_OCCUPIED, Handling.NOT_APPLICABLE, Handling.OUT_OF_SCOPE) and s.compartment:
            raise AssertionError("site %s is not computed but names a ledger" % s.key)
    counts = {h: sum(1 for s in _ROWS if s.handling is h) for h in Handling}
    if sum(counts.values()) != len(_ROWS):
        raise AssertionError("handling marks do not cover every row exactly once")
    return {"rows": len(_ROWS), "by_handling": {h.value: n for h, n in counts.items()},
            "computed": sum(counts[h] for h in COMPUTED)}


def check_verdicts_cover(verdicts: dict) -> None:
    """The closing code may return a verdict for a computed row or a not-shown-occupied row (which still carries
    its margin) and for nothing else, and it must return one for EVERY computed row."""
    want = {s.key for s in _ROWS if s.handling in COMPUTED}
    allowed = want | {s.key for s in _ROWS if s.handling is Handling.NOT_SHOWN_OCCUPIED}
    got = set(verdicts)
    for k in got - set(SITES):
        raise SiteNotDeclared("verdict returned for an undeclared site %r" % k)
    if got - allowed:
        raise AssertionError("verdict returned for rows that are not computed: %s" % sorted(got - allowed))
    if want - got:
        raise AssertionError("computed rows with no verdict (an absent row is not a closed row): %s" % sorted(want - got))
