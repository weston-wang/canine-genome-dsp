"""WHERE THIS DISEASE CAN BE, written down before anything is scored.

This is the first module of the Bone line. It answers one question and no other: in which
compartments of the dog can a cell of this tumour sit? It deliberately does NOT say whether any
treatment reaches any of them. Reach, kill rates, harm rates and verdicts belong to the closing
work, and none of them exists yet.

WHY THE SITES COME FIRST. On another line the model held exactly two compartments, both inside the
skull, so every "closes at every site" it had published was a statement about the brain. The other
sites were not open. They were ABSENT, and an absent site reads as closed. Three guards in this
module exist to make that impossible here:

  1. marks_cover_every_row_exactly_once()  -- every row carries exactly one mark. A row with two
     marks, or none, raises. The marks are declared twice (on the row and in MARK_SETS) so the
     check compares two independent entries instead of a table against itself.
  2. every_documented_site_is_enumerated() -- every site that a necropsy series or case report
     names for this disease must map to a row. A site the literature names and the enum lacks
     raises.
  3. validate_reach_is_explicit()          -- when the closing work declares which treatment reaches
     which row, it must declare every row for every mechanism, and every "reaches" must have a
     written basis naming that row. The reach table is EMPTY today on purpose.

ONE COMPARTMENT PER ROW. A row that bundles two organs with different barriers is wrong in the same
way an absent row is wrong. Where a source records two compartments together (heart muscle with the
heart sac, brain with its coverings, skin with the tissue under it) this module carries TWO rows and
marks both as occupied, graded "bundled in the source". Erring that way keeps a row visible; erring
the other way deletes one.

THE CASE (rule 10). A single high-grade primary tumour of a LIMB bone in an otherwise healthy,
neutered, large or giant breed dog, with no spread visible on staging. Disease that starts in the
skull, jaw, spine, ribs or pelvis, disease that starts outside the skeleton, the surface variants,
and dogs with visible spread at diagnosis are OUT OF SCOPE rows, kept in the table so that their
exclusion is a decision on the page and not an omission.

MACHINERY, NEVER NUMBERS. This module imports nothing from any other disease line. Every figure
below was read at its source for THIS disease in the dog, or is labelled as a transfer with its
direction. See bone.inheritance.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import re

# -------------------------------------------------------------------------------------------------
# Marks. The same strings the other lines use, plus one that only exists before scoring.
# -------------------------------------------------------------------------------------------------
CLOSED = "CLOSED"
PARTIALLY_CLOSED = "PARTIALLY CLOSED"
OPEN = "OPEN"
NOT_APPLICABLE = "N/A"                       # the compartment is absent in this patient
NOT_SHOWN_OCCUPIED = "NOT SHOWN OCCUPIED"    # searched; nothing puts this disease there in its own right
OUT_OF_SCOPE = "OUT OF SCOPE"                # a different presentation with its own course
NOT_YET_SCORED = "NOT YET SCORED"            # occupied, and no closing work has been done

MARKS_USED_BEFORE_SCORING = (NOT_YET_SCORED, NOT_SHOWN_OCCUPIED, NOT_APPLICABLE, OUT_OF_SCOPE)
MARKS_THAT_ASSERT_A_VERDICT = (CLOSED, PARTIALLY_CLOSED, OPEN)
ALL_MARKS = MARKS_USED_BEFORE_SCORING + MARKS_THAT_ASSERT_A_VERDICT

# -------------------------------------------------------------------------------------------------
# Grades of the evidence that a row is occupied.
# -------------------------------------------------------------------------------------------------
MEASURED = "measured"
DERIVED = "derived from measured parameters"
TRANSFERRED = "transferred from another population"
ASSUMED = "assumed"
BUNDLED = "bundled in the source"            # measured for a category that holds two compartments
SECONDARY = "measured, read in a secondary source"
NO_GRADE = "not applicable"
OCCUPANCY_GRADES = (MEASURED, BUNDLED, SECONDARY, TRANSFERRED, NO_GRADE)


# The case under analysis (rule 10). Every finding in this line is scoped to it.
CASE = {
    "the tumour": "a single high-grade primary tumour of a limb bone",
    "spread": "none visible on staging, which is the standing assumption of early detection",
    "the patient": "an otherwise healthy, neutered, large or giant breed dog",
    "age": "median 8.3 years, range 1.4 to 15.6 (Silver 2023, PMID 37592810, "
           "doi 10.1111/vco.12927)",
    "the limb": "treated either by amputation or by a limb-sparing method; both are carried, "
                "because they leave different rows behind",
}


class UnknownName(KeyError):
    """A mark, grade, barrier, group or site name that this module does not define."""


class SiteNotDeclared(KeyError):
    """A row is missing from a table that must hold every row, or holds one without a basis."""


class MarksDoNotPartition(ValueError):
    """Some row carries two marks or none."""


class SiteMissingFromEnumeration(KeyError):
    """The literature names a site for this disease and no row holds it."""


class Site(Enum):
    """One compartment per row. The value is the plain-language name used in reports."""

    # --- the limb ---------------------------------------------------------------------------
    PRIMARY = "the primary tumour inside the limb bone"
    PRIMARY_SOFT_TISSUE = "soft tissue around the primary"
    SAME_BONE_CAVITY = "marrow cavity of the same bone beyond the visible tumour"
    ACROSS_THE_JOINT = "across the hip joint into the pelvis"
    AMPUTATION_BED = "the amputation bed"
    KEPT_LIMB = "the kept limb after limb-sparing surgery or radiation"
    # --- regional and blood -----------------------------------------------------------------
    REGIONAL_NODE = "regional lymph node"
    BLOOD = "blood (tumour cells in circulation)"
    # --- chest ------------------------------------------------------------------------------
    LUNG = "lung tissue"
    PLEURA = "lining of the chest (pleura)"
    MEDIASTINUM = "mediastinum (the space between the lungs)"
    MYOCARDIUM = "heart muscle"
    PERICARDIUM = "heart sac (pericardium)"
    DIAPHRAGM = "diaphragm"
    # --- abdomen ----------------------------------------------------------------------------
    KIDNEY = "kidney"
    LIVER = "liver"
    SPLEEN = "spleen"
    ADRENAL = "adrenal gland"
    OMENTUM_MESENTERY = "omentum and mesentery"
    GUT_WALL = "wall of the intestine"
    PANCREAS = "pancreas"
    DISTANT_NODE = "distant lymph nodes"
    # --- skeleton ---------------------------------------------------------------------------
    DISTANT_BONE = "other bones (ribs, pelvis, long bones)"
    VERTEBRA = "vertebra and the space around the spinal cord"
    MARROW = "bone marrow away from the primary"
    # --- nervous system and eye -------------------------------------------------------------
    BRAIN = "brain tissue"
    MENINGES = "coverings of the brain (meninges)"
    EYE = "eye"
    # --- skin, muscle, mouth ----------------------------------------------------------------
    SKIN = "skin"
    SUBCUTIS = "tissue under the skin"
    MUSCLE = "muscle and body wall"
    ORAL_CAVITY = "mouth"
    # --- not a site of this case --------------------------------------------------------------
    GONADS = "testis or ovary"
    AXIAL_PRIMARY = "a primary in the skull, jaw, spine, ribs or pelvis"
    EXTRASKELETAL_PRIMARY = "a primary outside the skeleton"
    SURFACE_VARIANT = "the surface variants of this tumour"
    VISIBLE_SPREAD_AT_DIAGNOSIS = "visible spread, or more than one bone, at diagnosis"


GROUPS = (
    "the limb",
    "regional and blood",
    "chest",
    "abdomen",
    "skeleton",
    "nervous system and eye",
    "skin, muscle and mouth",
    "not a site of this case",
)

# The anatomical argument that makes a row its own row. This is NOT a statement that any treatment
# reaches or fails to reach the row. It is the reason two rows cannot be merged.
BARRIERS = {
    "leaves with the operation": "removed whole when the limb is amputated",
    "surgical or radiation field": "a field left behind by an operation or a radiation plan",
    "mineral": "inside mineralised bone",
    "marrow": "marrow spaces, which are also where blood cells are made",
    "lymphatic": "reached through lymph vessels as well as blood",
    "bloodstream": "the blood itself",
    "open blood supply": "soft tissue or an organ with an ordinary blood supply",
    "airway and blood": "an ordinary blood supply, and also open to the airway",
    "lining or cavity": "a body lining or closed cavity",
    "blood-brain barrier": "behind the barrier between blood and brain",
    "blood-eye barrier": "behind the barrier between blood and the inside of the eye",
    "absent": "this patient does not have the compartment",
    "another presentation": "a different presentation of the tumour type",
}

# A row that only exists under one way of treating the limb.
EXISTS_ALWAYS = "always"
EXISTS_IF_AMPUTATED = "only if the limb is amputated"
EXISTS_IF_LIMB_KEPT = "only if the limb is kept"
EXISTENCE = (EXISTS_ALWAYS, EXISTS_IF_AMPUTATED, EXISTS_IF_LIMB_KEPT)

WHAT_LEAVES_WITH_THE_LIMB = (
    "FIVE SITES ARE IN THE LIMB, and under an amputation they leave with it. They were all "
    "marked as existing always, which is true at diagnosis and false after the operation, and a "
    "site table is about where disease can be AFTER treatment: the clearance arithmetic on this "
    "line already starts from what is left once the limb is off. Scored with them present, the "
    "standard-care programme had 200 open cells, of which 75 were the primary, the soft tissue "
    "beside it and the joint it had crossed -- cells reported open in a dog whose tumour-bearing "
    "bone is in a bucket. The guard that refuses this (closure.the_site_exists_under) was built "
    "and tested before any scoring and still passed, because it reads a field that said ALWAYS. "
    "A guard is only as good as the declaration it reads, which is the same defect in a new "
    "place: the machinery was right and the data behind it was not."
)


@dataclass(frozen=True)
class SiteRow:
    site: Site
    group: str
    barrier: str
    mark: str
    grade: str
    how_often: str        # the measured frequency, in words, with its denominator
    evidence: str         # where it was read, with PubMed IDs and DOIs
    how_it_kills: str     # what disease at this site does to the dog
    exists: str = EXISTS_ALWAYS


# =================================================================================================
# THE TABLE. One entry per Site, in enum order. Counts are never typed anywhere else: headline()
# computes them from this table.
# =================================================================================================

SITE_ROWS: tuple[SiteRow, ...] = (
    # ------------------------------------------------------------------ the limb
    SiteRow(
        Site.PRIMARY, "the limb", "mineral", NOT_YET_SCORED, MEASURED,
        "every dog in the case. In 83 dogs examined after death the primary was in the lower "
        "forearm bone in 32, upper arm 20, lower shin 14, lower thigh 7, ulna 3, upper shin 2, "
        "other 5.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927 (necropsy of 83 dogs from two "
        "multi-centre trials).",
        "pain, then a break through the weakened bone. Removing it does not by itself prolong "
        "life: see the structural facts in bone.escapes.", EXISTS_IF_LIMB_KEPT),
    SiteRow(
        Site.PRIMARY_SOFT_TISSUE, "the limb", "open blood supply", NOT_YET_SCORED, SECONDARY,
        "a usual feature on X-ray (new bone and swelling pushing into the soft tissue beside the "
        "bone); no count read.",
        "2025 consensus guideline, PMID 41059462, doi 10.3389/fvets.2025.1633593 (secondary); one "
        "dog, with tumours in several bones, whose X-rays showed new bone forming in the soft "
        "tissue beside the bone: Aguado 2014, PMID 24993506, doi 10.1016/j.morpho.2014.05.002.",
        "pain and swelling; it is the tissue a limb-sparing operation has to cut around.",
        EXISTS_IF_LIMB_KEPT),
    SiteRow(
        Site.SAME_BONE_CAVITY, "the limb", "marrow", NOT_YET_SCORED, MEASURED,
        "imaging read the tumour as shorter than it was in some limbs: X-ray underestimated "
        "the length substantially in 1 limb and slightly in another, and CT in 1.",
        "Davis 2002, PMID 11990963, doi 10.2460/javma.2002.220.1171.",
        "tumour left in the bone when the limb is kept; the authors tie underestimated length to "
        "incomplete removal and regrowth.", EXISTS_IF_LIMB_KEPT),
    SiteRow(
        Site.ACROSS_THE_JOINT, "the limb", "mineral", NOT_YET_SCORED, SECONDARY,
        "the one stated exception to the rule that this tumour does not cross joints: from the "
        "head of the thigh bone into the hip socket. No count read.",
        "2025 consensus guideline, PMID 41059462, doi 10.3389/fvets.2025.1633593 (secondary).",
        "tumour left in the pelvis after a standard amputation; the guideline calls for part of "
        "the pelvis to be removed when this is present.", EXISTS_IF_LIMB_KEPT),
    SiteRow(
        Site.AMPUTATION_BED, "the limb", "surgical or radiation field", NOT_SHOWN_OCCUPIED,
        NO_GRADE,
        "no report found. Searched PubMed for regrowth in the amputation bed after the whole "
        "limb is removed: no series and no case.",
        "search recorded in docs/BONE_STATUS.md. The whole tumour-bearing bone leaves with the "
        "limb: the guideline places the cut at or above the shoulder for a forelimb, at the hip "
        "for a thigh-bone tumour, and in the upper thigh or at the hip for a tumour below the "
        "knee (2025 consensus guideline, PMID 41059462, doi 10.3389/fvets.2025.1633593).",
        "none shown.", EXISTS_IF_AMPUTATED),
    SiteRow(
        Site.KEPT_LIMB, "the limb", "surgical or radiation field", NOT_YET_SCORED, MEASURED,
        "regrowth in the kept limb in 24% of 45 dogs with a metal implant; up to 28% in earlier "
        "series; 2 of 27 limbs and 4 of 18 limbs with two bone-transfer techniques. After "
        "focused radiation instead of surgery the bone broke in 41% of 123 dogs.",
        "Mitchell 2016, PMID 26731595, doi 10.1111/vsu.12423; Withrow 2004, PMID 15231525, "
        "doi 10.1245/ASO.2004.10.008; Seguin 2017, PMID 28792618, doi 10.1111/vsu.12698; Seguin "
        "2019, PMID 30467870, doi 10.1111/vsu.13132; Martin 2021, PMID 33403752, "
        "doi 10.1111/vco.12674.",
        "pain, fracture, infection of the implant, and a second operation to remove the limb.",
        EXISTS_IF_LIMB_KEPT),
    # ------------------------------------------------------------------ regional and blood
    SiteRow(
        Site.REGIONAL_NODE, "regional and blood", "lymphatic", NOT_YET_SCORED, MEASURED,
        "10 of 228 dogs (4.4%) at amputation; 7 of the 26 dogs with spread in a Brazilian "
        "necropsy series.",
        "Hillers 2005, PMID 15844430, doi 10.2460/javma.2005.226.1364; Trost 2012, "
        "doi 10.1590/S0100-736X2012001200018.",
        "a marker of fast disease: time to relapse 48 days against 238 without it."),
    SiteRow(
        Site.BLOOD, "regional and blood", "bloodstream", NOT_YET_SCORED, MEASURED,
        "tumour cells counted in the blood of 3 of 3 dogs before amputation, still present during "
        "chemotherapy, and rising in the 4 weeks before visible relapse or death.",
        "Wright 2019, PMID 31282052, doi 10.1002/cyto.a.23847 (three dogs).",
        "it is the road to every other row, not a place the dog dies from."),
    # ------------------------------------------------------------------ chest
    SiteRow(
        Site.LUNG, "chest", "airway and blood", NOT_YET_SCORED, MEASURED,
        "54 of the 71 dogs that had spread at necropsy; the first site of relapse in 60.8% of "
        "162 dogs treated by amputation alone; 24 of 26 in the Brazilian series.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927; Spodnick 1992, PMID 1577656; Trost "
        "2012, doi 10.1590/S0100-736X2012001200018.",
        "breathing failure. This is the usual way the disease kills."),
    SiteRow(
        Site.PLEURA, "chest", "lining or cavity", NOT_YET_SCORED, BUNDLED,
        "recorded as one category with the mediastinum in the 83-dog necropsy series (count not "
        "read); one dog with tumour cells in chest fluid and nodules on the lining.",
        "Silver 2023, PMID 37592810; Mesquita 2017, PMID 28370186, doi 10.1111/vcp.12474 "
        "(primary in the shoulder blade).",
        "fluid around the lungs."),
    SiteRow(
        Site.MEDIASTINUM, "chest", "open blood supply", NOT_YET_SCORED, BUNDLED,
        "recorded as one category with the chest lining in the 83-dog necropsy series; count "
        "not read.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927.",
        "pressure on the airways and great vessels."),
    SiteRow(
        Site.MYOCARDIUM, "chest", "open blood supply", NOT_YET_SCORED, BUNDLED,
        "the heart is the fifth most common site in the 83-dog necropsy series, recorded "
        "together with the heart sac; 3 of 26 dogs with spread in the Brazilian series.",
        "Silver 2023, PMID 37592810; Trost 2012, doi 10.1590/S0100-736X2012001200018.",
        "rhythm failure. One dog (primary not shown to be in a limb) presented in complete "
        "heart block from a deposit in the conducting tissue: Moy-Trigilio 2026, PMID 41720066."),
    SiteRow(
        Site.PERICARDIUM, "chest", "lining or cavity", NOT_YET_SCORED, BUNDLED,
        "recorded together with heart muscle in the 83-dog necropsy series; no separate count.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927.",
        "fluid squeezing the heart."),
    SiteRow(
        Site.DIAPHRAGM, "chest", "open blood supply", NOT_YET_SCORED, MEASURED,
        "its own category in the 83-dog necropsy series (count not read); 1 of 26 in the "
        "Brazilian series.",
        "Silver 2023, PMID 37592810; Trost 2012, doi 10.1590/S0100-736X2012001200018.",
        "not usually the cause of death; a sign of wide spread."),
    # ------------------------------------------------------------------ abdomen
    SiteRow(
        Site.KIDNEY, "abdomen", "open blood supply", NOT_YET_SCORED, MEASURED,
        "third most common site in the 83-dog necropsy series; 3 of 5 necropsied dogs with skin "
        "deposits; 2 of 26 in the Brazilian series.",
        "Silver 2023, PMID 37592810; Parachini-Winter 2019, PMID 31294875, "
        "doi 10.1111/jvim.15557; Trost 2012, doi 10.1590/S0100-736X2012001200018.",
        "kidney failure, and it is the organ several of the candidate drugs injure."),
    SiteRow(
        Site.LIVER, "abdomen", "open blood supply", NOT_YET_SCORED, MEASURED,
        "fourth most common site in the 83-dog necropsy series; in a 6-dog series, 3 had liver "
        "deposits with no lung deposits, and death followed a mean of 35 days after they were "
        "found.",
        "Silver 2023, PMID 37592810; Cesario 2016, PMID 27113987, doi 10.1111/avj.12435.",
        "liver failure or bleeding; fast once it is found."),
    SiteRow(
        Site.SPLEEN, "abdomen", "open blood supply", NOT_YET_SCORED, MEASURED,
        "one necropsied dog with a forearm primary; also named among abdominal sites in an older "
        "48-dog series as quoted by the 83-dog paper.",
        "Gorman 2006, PMID 16967427, doi 10.1111/j.1939-165x.2006.tb00149.x; Bergman 1996, "
        "PMID 8683484, as quoted in Silver 2023 (secondary).",
        "bleeding into the abdomen."),
    SiteRow(
        Site.ADRENAL, "abdomen", "open blood supply", NOT_YET_SCORED, MEASURED,
        "1 of 26 dogs with spread in the Brazilian series, which pools limb and non-limb "
        "primaries about five to one.",
        "Trost 2012, doi 10.1590/S0100-736X2012001200018 (found only by the Portuguese search).",
        "none specific shown."),
    SiteRow(
        Site.OMENTUM_MESENTERY, "abdomen", "lining or cavity", NOT_YET_SCORED, BUNDLED,
        "inside the 'abdominal cavity' category of the 83-dog necropsy series (count not read); "
        "mesentery in 1 of 26 in the Brazilian series.",
        "Silver 2023, PMID 37592810; Trost 2012, doi 10.1590/S0100-736X2012001200018.",
        "none specific shown."),
    SiteRow(
        Site.GUT_WALL, "abdomen", "open blood supply", NOT_YET_SCORED, BUNDLED,
        "inside the 'abdominal cavity' category of the 83-dog necropsy series (count not read); "
        "one reported dog with a deposit in the small intestine and peritonitis.",
        "Silver 2023, PMID 37592810; Collicutt 2015, PMID 25932932, "
        "doi 10.2460/javma.246.10.1071 (title only: the record has no abstract).",
        "perforation of the bowel."),
    SiteRow(
        Site.PANCREAS, "abdomen", "open blood supply", NOT_SHOWN_OCCUPIED, NO_GRADE,
        "one dog only, and indirect: the tumour was 'suggestive' of this type and no limb "
        "primary was shown.",
        "Moy-Trigilio 2026, PMID 41720066, doi 10.1016/j.jvc.2026.01.008.",
        "none shown for this case."),
    SiteRow(
        Site.DISTANT_NODE, "abdomen", "lymphatic", NOT_YET_SCORED, BUNDLED,
        "lymph nodes are one category in the 83-dog necropsy series, not split into regional and "
        "distant; 1 of 5 necropsied dogs with skin deposits.",
        "Silver 2023, PMID 37592810; Parachini-Winter 2019, PMID 31294875.",
        "none specific shown."),
    # ------------------------------------------------------------------ skeleton
    SiteRow(
        Site.DISTANT_BONE, "skeleton", "mineral", NOT_YET_SCORED, MEASURED,
        "second most common site: about 40% of the dogs with spread had new bone sites, and 13 "
        "of 71 had spread mainly to bone. A scan that reads metabolism found bone lesions "
        "suspicious for spread in 10 of 66 dogs at staging that whole-body CT did not show.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927; Brody 2022, PMID 35166445, "
        "doi 10.1111/vco.12805. A new bone lesion cannot be told apart from a second primary on "
        "these data.",
        "pain and fracture in a dog that has already lost a limb."),
    SiteRow(
        Site.VERTEBRA, "skeleton", "mineral", NOT_YET_SCORED, MEASURED,
        "named among the bone sites in the 83-dog necropsy series; 3 dogs with spread to a "
        "vertebra in a 9-dog radiation series; one dog left unable to walk, weak in all four "
        "legs, by a deposit in a neck vertebra.",
        "Silver 2023, PMID 37592810; Swift 2018, PMID 29181871, doi 10.1111/vco.12362; Selmic "
        "2017, PMID 27841678, doi 10.5326/JAAHA-MS-6359.",
        "pressure on the spinal cord: pain, then paralysis. The cord beside it limits the "
        "radiation dose."),
    SiteRow(
        Site.MARROW, "skeleton", "marrow", NOT_YET_SCORED, TRANSFERRED,
        "not looked for in dogs with this case (searched, nothing found). In people with the "
        "same tumour and no visible spread, tumour cells were in the marrow of 15 of 28 (54%) at "
        "diagnosis. One dog with disease in many bones at once had marrow masses.",
        "Bruland 2005, PMID 16000559, doi 10.1158/1078-0432.CCR-05-0165 (people); Lee 2017, "
        "Korean J Vet Res 57(1):59-61 (one dog, many bones at once, so indirect). DIRECTION of "
        "the transfer: the dog's disease spreads earlier and faster than the human one and its "
        "blood carries more tumour cells, so the human figure is carried as a floor.",
        "a reservoir for late relapse; and the organ that limits the dose of most chemotherapy."),
    # ------------------------------------------------------------------ nervous system and eye
    SiteRow(
        Site.BRAIN, "nervous system and eye", "blood-brain barrier", NOT_YET_SCORED, MEASURED,
        "7% of Rottweilers against 0% of other breeds in a 258-dog review; 1 of 26 in the "
        "Brazilian series; 1 of 5 necropsied dogs with skin deposits.",
        "McNeill 2007, PMID 19754792, doi 10.1111/j.1476-5829.2006.00116.x; Trost 2012, "
        "doi 10.1590/S0100-736X2012001200018; Parachini-Winter 2019, PMID 31294875.",
        "seizures and loss of function."),
    SiteRow(
        Site.MENINGES, "nervous system and eye", "blood-brain barrier", NOT_YET_SCORED, BUNDLED,
        "recorded together with brain tissue in the 83-dog necropsy series; no separate count.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927.",
        "as for the brain."),
    SiteRow(
        Site.EYE, "nervous system and eye", "blood-eye barrier", NOT_YET_SCORED, MEASURED,
        "one dog: a deposit in the front of the eye appeared months before spread anywhere else "
        "and was first read as a different tumour.",
        "Yoshikawa 2008, PMID 18772558, doi 10.1292/jvms.70.825.",
        "a painful blind eye. Removing the eye is not an accepted closure on this project, so "
        "this row has to close by treatment."),
    # ------------------------------------------------------------------ skin, muscle and mouth
    SiteRow(
        Site.SKIN, "skin, muscle and mouth", "open blood supply", NOT_YET_SCORED, BUNDLED,
        "20 dogs reported with deposits in or under the skin, recorded as one group. Median "
        "survival after they appeared was 55 days: 94 with surgery and chemotherapy, 64 with "
        "chemotherapy alone, 11 with neither. 17 of the 20 also developed lung spread.",
        "Parachini-Winter 2019, PMID 31294875, doi 10.1111/jvim.15557.",
        "a sign of wide spread; ulceration."),
    SiteRow(
        Site.SUBCUTIS, "skin, muscle and mouth", "open blood supply", NOT_YET_SCORED, BUNDLED,
        "recorded with skin in the 20-dog series and in the 83-dog necropsy series; 6.5% of dogs "
        "in an older series as quoted by the 83-dog paper.",
        "Parachini-Winter 2019, PMID 31294875; Silver 2023, PMID 37592810; Bergman 1996, "
        "PMID 8683484, as quoted in Silver 2023 (secondary).",
        "as for skin."),
    SiteRow(
        Site.MUSCLE, "skin, muscle and mouth", "open blood supply", NOT_YET_SCORED, MEASURED,
        "body wall inside the 'abdominal cavity' category of the 83-dog necropsy series; one "
        "necropsied dog with deposits in thigh and shoulder soft tissue; 36 dogs with "
        "soft-tissue spread outside the lung, who lived as long as dogs with lung or bone spread "
        "(250 against 270 days).",
        "Silver 2023, PMID 37592810; Gorman 2006, PMID 16967427; Fontes 2024, PMCID "
        "PMC11411482 (PMID 39355701).",
        "none specific shown."),
    SiteRow(
        Site.ORAL_CAVITY, "skin, muscle and mouth", "open blood supply", NOT_YET_SCORED,
        MEASURED,
        "its own category in the 83-dog necropsy series; count not read.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927.",
        "pain and difficulty eating."),
    # ------------------------------------------------------------------ not a site of this case
    SiteRow(
        Site.GONADS, "not a site of this case", "absent", NOT_APPLICABLE, NO_GRADE,
        "the patient is neutered by the project's own patient model; 82 of 83 necropsied dogs "
        "and 80.9% of 744 dogs with this disease were neutered.",
        "Silver 2023, PMID 37592810; Tuohy 2019, PMID 31887114, "
        "doi 10.1371/journal.pone.0223243.",
        "not applicable."),
    SiteRow(
        Site.AXIAL_PRIMARY, "not a site of this case", "another presentation", OUT_OF_SCOPE,
        NO_GRADE,
        "a tumour starting in the trunk is more often already spread at diagnosis than one in a "
        "forelimb (odds ratio 3.28).",
        "Diessner 2019, PMID 31006987, doi 10.1002/cam4.2177.",
        "its own course; not modelled here."),
    SiteRow(
        Site.EXTRASKELETAL_PRIMARY, "not a site of this case", "another presentation",
        OUT_OF_SCOPE, NO_GRADE,
        "case reports only (for example a primary in the liver, or in a great vein).",
        "Tremolada 2023, PMID 37808103; Kim 2026, PMID 42522410.",
        "its own course; not modelled here."),
    SiteRow(
        Site.SURFACE_VARIANT, "not a site of this case", "another presentation", OUT_OF_SCOPE,
        NO_GRADE,
        "rare and slower: one reported dog lived 849 days from first presentation with lung "
        "spread.",
        "Samuels 2021, PMID 34504888, doi 10.3389/fvets.2021.715908.",
        "its own course; not modelled here."),
    SiteRow(
        Site.VISIBLE_SPREAD_AT_DIAGNOSIS, "not a site of this case", "another presentation",
        OUT_OF_SCOPE, NO_GRADE,
        "excluded by the standing assumption of early detection. Lung spread was definite on CT "
        "in 2 of 39 dogs at staging; nodes were positive in 4.4%; such dogs lived a median of 76 "
        "days.",
        "Talbott 2017, PMID 27906470, doi 10.1111/vsu.12579; Hillers 2005, PMID 15844430; "
        "Boston 2006, PMID 16784383, doi 10.2460/javma.228.12.1905.",
        "its own course; not modelled here."),
)

# -------------------------------------------------------------------------------------------------
# The marks, declared a SECOND time, independently of the rows. marks_cover_every_row_exactly_once
# compares the two. Adding a Site without placing it here raises; placing it twice raises.
# -------------------------------------------------------------------------------------------------
MARK_SETS: dict[str, frozenset[Site]] = {
    NOT_SHOWN_OCCUPIED: frozenset({Site.AMPUTATION_BED, Site.PANCREAS}),
    NOT_APPLICABLE: frozenset({Site.GONADS}),
    OUT_OF_SCOPE: frozenset({Site.AXIAL_PRIMARY, Site.EXTRASKELETAL_PRIMARY,
                             Site.SURFACE_VARIANT, Site.VISIBLE_SPREAD_AT_DIAGNOSIS}),
    NOT_YET_SCORED: frozenset({
        Site.PRIMARY, Site.PRIMARY_SOFT_TISSUE, Site.SAME_BONE_CAVITY, Site.ACROSS_THE_JOINT,
        Site.KEPT_LIMB, Site.REGIONAL_NODE, Site.BLOOD, Site.LUNG, Site.PLEURA,
        Site.MEDIASTINUM, Site.MYOCARDIUM, Site.PERICARDIUM, Site.DIAPHRAGM, Site.KIDNEY,
        Site.LIVER, Site.SPLEEN, Site.ADRENAL, Site.OMENTUM_MESENTERY, Site.GUT_WALL,
        Site.DISTANT_NODE, Site.DISTANT_BONE, Site.VERTEBRA, Site.MARROW, Site.BRAIN,
        Site.MENINGES, Site.EYE, Site.SKIN, Site.SUBCUTIS, Site.MUSCLE, Site.ORAL_CAVITY}),
}


def row(site: Site) -> SiteRow:
    """The row for one site. An unknown site raises instead of returning a default."""
    if not isinstance(site, Site):
        raise UnknownName(f"{site!r} is not a Site")
    for r in SITE_ROWS:
        if r.site is site:
            return r
    raise SiteNotDeclared(f"{site.name} has no row in SITE_ROWS")


def site_named(name: str) -> Site:
    """Look a site up by enum name or by its plain-language value. Anything else raises."""
    for s in Site:
        if name in (s.name, s.value):
            return s
    raise UnknownName(f"no site is called {name!r}")


def validate_rows() -> dict:
    """Every Site has exactly one row, in enum order, and every field uses a defined name."""
    listed = [r.site for r in SITE_ROWS]
    missing = [s.name for s in Site if s not in listed]
    if missing:
        raise SiteNotDeclared(f"no row for: {missing}")
    twice = sorted({s.name for s in listed if listed.count(s) > 1})
    if twice:
        raise SiteNotDeclared(f"more than one row for: {twice}")
    if listed != list(Site):
        raise SiteNotDeclared("SITE_ROWS is not in enum order")
    for r in SITE_ROWS:
        if r.group not in GROUPS:
            raise UnknownName(f"{r.site.name}: unknown group {r.group!r}")
        if r.barrier not in BARRIERS:
            raise UnknownName(f"{r.site.name}: unknown barrier {r.barrier!r}")
        if r.mark not in ALL_MARKS:
            raise UnknownName(f"{r.site.name}: unknown mark {r.mark!r}")
        if r.grade not in OCCUPANCY_GRADES:
            raise UnknownName(f"{r.site.name}: unknown grade {r.grade!r}")
        if r.exists not in EXISTENCE:
            raise UnknownName(f"{r.site.name}: unknown existence {r.exists!r}")
        occupied = r.mark in (NOT_YET_SCORED,) + MARKS_THAT_ASSERT_A_VERDICT
        if occupied and r.grade == NO_GRADE:
            raise SiteNotDeclared(f"{r.site.name} is marked occupied with no grade of evidence")
        if not occupied and r.grade != NO_GRADE:
            raise SiteNotDeclared(f"{r.site.name} is not occupied but carries an occupancy grade")
        if not (r.how_often and r.evidence and r.how_it_kills):
            raise SiteNotDeclared(f"{r.site.name} has an empty field")
    return {"rows": len(SITE_ROWS)}


def marks_cover_every_row_exactly_once() -> dict:
    """Raise unless every row carries exactly one mark, by two independent entries.

    This is the guard against an absent site reading as closed. A headline of the form "N rows,
    k closed" is only arithmetic if the marks partition the rows.
    """
    validate_rows()
    for mark in MARK_SETS:
        if mark not in ALL_MARKS:
            raise UnknownName(f"MARK_SETS uses an unknown mark {mark!r}")
    seen: dict[Site, list[str]] = {s: [] for s in Site}
    for mark, members in MARK_SETS.items():
        for s in members:
            if not isinstance(s, Site):
                raise UnknownName(f"{s!r} in MARK_SETS[{mark!r}] is not a Site")
            seen[s].append(mark)
    none = [s.name for s, m in seen.items() if not m]
    two = {s.name: m for s, m in seen.items() if len(m) > 1}
    if none or two:
        raise MarksDoNotPartition(f"rows with no mark: {none}; rows with two marks: {two}")
    disagree = {r.site.name: (r.mark, seen[r.site][0]) for r in SITE_ROWS
                if r.mark != seen[r.site][0]}
    if disagree:
        raise MarksDoNotPartition(f"row and MARK_SETS disagree: {disagree}")
    counts = {mark: len(members) for mark, members in MARK_SETS.items()}
    if sum(counts.values()) != len(Site):
        raise MarksDoNotPartition(f"marks sum to {sum(counts.values())}, rows are {len(Site)}")
    return counts


def occupied_sites() -> tuple[Site, ...]:
    """Rows a tumour cell is taken to occupy. These are the rows the closing work must score."""
    marks_cover_every_row_exactly_once()
    return tuple(r.site for r in SITE_ROWS
                 if r.mark in (NOT_YET_SCORED,) + MARKS_THAT_ASSERT_A_VERDICT)


def rows_claiming_a_verdict() -> tuple[str, ...]:
    """Rows marked CLOSED, PARTIALLY CLOSED or OPEN. Must be empty until the closing work exists."""
    return tuple(r.site.name for r in SITE_ROWS if r.mark in MARKS_THAT_ASSERT_A_VERDICT)


def headline() -> dict:
    """The counts, computed. Nothing in a report may state a count this function does not return."""
    counts = marks_cover_every_row_exactly_once()
    occ = occupied_sites()
    by_grade: dict[str, int] = {}
    for s in occ:
        by_grade[row(s).grade] = by_grade.get(row(s).grade, 0) + 1
    return {
        "rows": len(Site),
        "occupied_and_not_yet_scored": counts[NOT_YET_SCORED],
        "not_shown_occupied": counts[NOT_SHOWN_OCCUPIED],
        "not_applicable": counts[NOT_APPLICABLE],
        "out_of_scope": counts[OUT_OF_SCOPE],
        "closed": sum(1 for r in SITE_ROWS if r.mark == CLOSED),
        "rows_claiming_a_verdict": rows_claiming_a_verdict(),
        "occupied_by_grade_of_evidence": by_grade,
        "rows_that_exist_only_if_the_limb_is_kept": tuple(
            r.site.name for r in SITE_ROWS if r.exists == EXISTS_IF_LIMB_KEPT),
        "rows_that_exist_only_if_the_limb_is_amputated": tuple(
            r.site.name for r in SITE_ROWS if r.exists == EXISTS_IF_AMPUTATED),
    }


# =================================================================================================
# WHAT THE LITERATURE NAMES. Each entry is a site as a source records it, and the row or rows it
# maps to. Where one source name maps to two rows, the source bundled them.
# every_documented_site_is_enumerated() raises if an entry maps to nothing or to a non-Site.
# =================================================================================================

LITERATURE_SITES: tuple[tuple[str, str, tuple[Site, ...]], ...] = (
    # Silver 2023, PMID 37592810: the categories named in the text. The per-dog table is a
    # supplement that could NOT be read (see WHAT_COULD_NOT_BE_READ).
    ("lung parenchyma", "Silver 2023", (Site.LUNG,)),
    ("thoracic cavity (pleura, mediastinum)", "Silver 2023", (Site.PLEURA, Site.MEDIASTINUM)),
    ("abdominal cavity (abdominal wall, omentum, mesentery, intestinal serosa)", "Silver 2023",
     (Site.MUSCLE, Site.OMENTUM_MESENTERY, Site.GUT_WALL)),
    ("diaphragm", "Silver 2023", (Site.DIAPHRAGM,)),
    ("lymph nodes", "Silver 2023", (Site.REGIONAL_NODE, Site.DISTANT_NODE)),
    ("skin / subcutis", "Silver 2023", (Site.SKIN, Site.SUBCUTIS)),
    ("oral cavity", "Silver 2023", (Site.ORAL_CAVITY,)),
    ("heart (pericardium and cardiac structures)", "Silver 2023",
     (Site.MYOCARDIUM, Site.PERICARDIUM)),
    ("brain (meninges and parenchyma)", "Silver 2023", (Site.BRAIN, Site.MENINGES)),
    ("bone (ribs, vertebrae, pelvis, long bones)", "Silver 2023",
     (Site.DISTANT_BONE, Site.VERTEBRA)),
    ("kidney", "Silver 2023", (Site.KIDNEY,)),
    ("liver", "Silver 2023", (Site.LIVER,)),
    # Trost 2012, doi 10.1590/S0100-736X2012001200018.
    ("lung", "Trost 2012", (Site.LUNG,)),
    ("regional lymph nodes", "Trost 2012", (Site.REGIONAL_NODE,)),
    ("heart", "Trost 2012", (Site.MYOCARDIUM, Site.PERICARDIUM)),
    ("bone", "Trost 2012", (Site.DISTANT_BONE,)),
    ("liver", "Trost 2012", (Site.LIVER,)),
    ("kidney", "Trost 2012", (Site.KIDNEY,)),
    ("adrenal gland", "Trost 2012", (Site.ADRENAL,)),
    ("mesentery", "Trost 2012", (Site.OMENTUM_MESENTERY,)),
    ("diaphragm", "Trost 2012", (Site.DIAPHRAGM,)),
    ("brain", "Trost 2012", (Site.BRAIN, Site.MENINGES)),
    # Bergman 1996, PMID 8683484, as quoted by Silver 2023.
    ("liver, spleen, kidney, lymph nodes (intra-abdominal)", "Bergman 1996 via Silver 2023",
     (Site.LIVER, Site.SPLEEN, Site.KIDNEY, Site.DISTANT_NODE)),
    ("subcutaneous", "Bergman 1996 via Silver 2023", (Site.SUBCUTIS,)),
    ("skeletal sites or second primary bone lesions", "Bergman 1996 via Silver 2023",
     (Site.DISTANT_BONE,)),
    # Spodnick 1992, PMID 1577656.
    ("lungs", "Spodnick 1992", (Site.LUNG,)),
    ("skeleton", "Spodnick 1992", (Site.DISTANT_BONE,)),
    # Single-site series and case reports.
    ("regional lymph node", "Hillers 2005", (Site.REGIONAL_NODE,)),
    ("liver", "Cesario 2016", (Site.LIVER,)),
    ("cutaneous or subcutaneous", "Parachini-Winter 2019", (Site.SKIN, Site.SUBCUTIS)),
    ("lung, kidney, skin, liver, brain, lymph node (necropsy)", "Parachini-Winter 2019",
     (Site.LUNG, Site.KIDNEY, Site.SKIN, Site.LIVER, Site.BRAIN, Site.DISTANT_NODE)),
    ("lungs, spleen, ribs, thigh soft tissue, interscapular region", "Gorman 2006",
     (Site.LUNG, Site.SPLEEN, Site.DISTANT_BONE, Site.MUSCLE)),
    ("anterior chamber of the eye", "Yoshikawa 2008", (Site.EYE,)),
    ("vertebra", "Swift 2018", (Site.VERTEBRA,)),
    ("C7 vertebra, ischium, liver", "Selmic 2017",
     (Site.VERTEBRA, Site.DISTANT_BONE, Site.LIVER)),
    ("pleural fluid and pleural nodules", "Mesquita 2017", (Site.PLEURA,)),
    ("jejunum", "Collicutt 2015", (Site.GUT_WALL,)),
    ("brain (Rottweilers)", "McNeill 2007", (Site.BRAIN,)),
    ("circulating tumour cells", "Wright 2019", (Site.BLOOD,)),
    ("kept limb: local recurrence", "Mitchell 2016", (Site.KEPT_LIMB,)),
    ("tumour length beyond the imaged margin", "Davis 2002", (Site.SAME_BONE_CAVITY,)),
    ("acetabulum via the round ligament", "2025 consensus guideline", (Site.ACROSS_THE_JOINT,)),
    ("sunburst pattern into local soft tissues", "2025 consensus guideline",
     (Site.PRIMARY_SOFT_TISSUE,)),
    # Indirect: another presentation. Kept so the sites they add are visible.
    ("bone marrow of the limbs (disease in many bones at once)", "Lee 2017", (Site.MARROW,)),
    ("bone marrow (people, no visible spread)", "Bruland 2005", (Site.MARROW,)),
    ("pericardium, myocardium, rib, kidneys, pancreas, mesentery (primary not shown in a limb)",
     "Moy-Trigilio 2026",
     (Site.PERICARDIUM, Site.MYOCARDIUM, Site.DISTANT_BONE, Site.KIDNEY, Site.PANCREAS,
      Site.OMENTUM_MESENTERY)),
)

# Sites considered and deliberately NOT given a row, with the reason. A row is added the moment
# any report puts this disease there.
CONSIDERED_AND_NOT_ENUMERATED = (
    ("spinal cord tissue itself", "no report found; the cord is injured by pressure from the "
                                  "vertebra row, not by a deposit inside it"),
    ("fluid around the brain and cord", "no report found in the dog for this case"),
    ("free surface of the abdominal cavity", "no report found for a limb primary; the abdominal "
                                             "deposits recorded are solid ones on the omentum, "
                                             "mesentery, bowel and body wall, which have rows"),
    ("thyroid, bladder, prostate, mammary tissue", "no report found"),
)

WHAT_COULD_NOT_BE_READ = (
    {"what": "Supplemental Table 1 of Silver 2023 (PMID 37592810), the per-dog list of sites",
     "why": "the fetch service refused the file twice on a rate limit of its own; not a refusal "
            "by the publisher",
     "consequence": "counts for every site other than lung are missing from that series, and a "
                    "site named ONLY in that table would not be in this enumeration. The paper's "
                    "abstract says 20 sites and its results say 18."},
    {"what": "three Japanese-language database records on this disease",
     "why": "the pages came back empty to the fetch tool",
     "consequence": "unknown; the Japanese evidence used here comes from other sources"},
    {"what": "Mitin 1998, PMID 9825148 (Russian), on preventing lung spread",
     "why": "the record has no abstract",
     "consequence": "not used"},
    {"what": "size-specific rows of the life table in Montoya 2023 (PMID 36896289)",
     "why": "they are in a supplement; the main text and its all-dog table were read",
     "consequence": "the natural-lifespan ceiling is stated for all dogs and labelled as a "
                    "ceiling for large breeds"},
)


# Figures that are NOT in the abstract of the paper cited and were read in its full text. Listed
# so that a reader checking a number against PubMed knows where to look.
FIGURES_READ_IN_FULL_TEXT = (
    ("Silver 2023, PMID 37592810", "the counts for lung, the share with new bone sites, the "
     "bone-predominant group, the categories recorded together, the primary sites, the age, the "
     "neuter status, the two dogs with limb swelling"),
    ("Trost 2012, doi 10.1590/S0100-736X2012001200018", "every site count (the paper is not "
     "indexed in PubMed)"),
    ("Parachini-Winter 2019, PMID 31294875", "the sites found in the 5 necropsied dogs; read "
     "through a summarising fetch of the full text, so these five counts are the least "
     "directly checked figures in the table"),
    ("Bergman 1996, PMID 8683484", "the necropsy sites, read as quoted in Silver 2023, not in "
     "the original"),
    ("Montoya 2023, PMID 36896289", "the life-table figures"),
    ("2025 consensus guideline, PMID 41059462", "the statements on joints, the acetabulum, "
     "amputation level and contraindications"),
    ("Lee 2017, Korean J Vet Res 57(1):59-61", "the marrow finding (not indexed in PubMed)"),
)


def every_documented_site_is_enumerated() -> dict:
    """Raise unless every site the literature names for this disease maps to at least one row."""
    marks_cover_every_row_exactly_once()
    unmapped = [(name, src) for name, src, sites in LITERATURE_SITES if not sites]
    if unmapped:
        raise SiteMissingFromEnumeration(f"named in the literature with no row: {unmapped}")
    for name, src, sites in LITERATURE_SITES:
        for s in sites:
            if not isinstance(s, Site):
                raise UnknownName(f"{name!r} ({src}) maps to {s!r}, which is not a Site")
    reached = {s for _, _, sites in LITERATURE_SITES for s in sites}
    occupied_without_a_source = [s.name for s in occupied_sites()
                                 if s not in reached and s is not Site.PRIMARY]
    if occupied_without_a_source:
        raise SiteNotDeclared(
            f"marked occupied but no literature entry maps to it: {occupied_without_a_source}")
    bundles = [(name, src, tuple(s.name for s in sites))
               for name, src, sites in LITERATURE_SITES if len(sites) > 1]
    return {"literature_entries": len(LITERATURE_SITES),
            "rows_reached": len(reached),
            "entries_that_bundle_more_than_one_row": len(bundles)}


# =================================================================================================
# REACH. EMPTY ON PURPOSE. The closing work fills this in; the guard is here first so that the
# first treatment ever typed into the table has to declare every row.
# =================================================================================================

# mechanism name -> {Site: True/False}
REACH: dict[str, dict[Site, bool]] = {}
# (mechanism name, Site) -> the written argument for a True
REACH_BASIS: dict[tuple[str, Site], str] = {}


def validate_reach_is_explicit(reach: dict | None = None, basis: dict | None = None) -> dict:
    """Refuse a reach table that grants a row without an argument naming that row.

    `{s: True for s in Site}` grants reach to every row, including any row added later, without
    anyone deciding. That is how an absent site becomes a closed one. So: every mechanism must
    declare every Site, and every True must have a basis whose text names the row.
    """
    reach = REACH if reach is None else reach
    basis = REACH_BASIS if basis is None else basis
    cells = 0
    for mech, declared in reach.items():
        for s in declared:
            if not isinstance(s, Site):
                raise UnknownName(f"{mech}: {s!r} is not a Site")
        undeclared = [s.name for s in Site if s not in declared]
        if undeclared:
            raise SiteNotDeclared(f"{mech} does not declare: {undeclared}")
        for s, reaches in declared.items():
            cells += 1
            if reaches not in (True, False):
                raise UnknownName(f"{mech} / {s.name}: reach must be True or False")
            if reaches and row(s).mark in (NOT_APPLICABLE, OUT_OF_SCOPE):
                raise SiteNotDeclared(f"{mech} claims reach to {s.name}, which is {row(s).mark}")
            if reaches:
                text = basis.get((mech, s), "")
                if s.value not in text and s.name not in text:
                    raise SiteNotDeclared(
                        f"{mech} reaches {s.name} with no written basis naming that row")
    return {"mechanisms": len(reach), "cells": cells}


# =================================================================================================
# ORGANS THAT ARE BOTH A PLACE THE TUMOUR SITS AND AN ORGAN THE TREATMENT INJURES.
# When the same organ appears in a kill term and in a harm budget, the two must be drawn together
# in any sweep. Recording them as separate, independent inputs is what let one line credit a kill
# in an organ while charging its injury somewhere else.
# =================================================================================================

@dataclass(frozen=True)
class CoupledOrgan:
    organ: str
    tumour_rows: tuple[Site, ...]      # empty if the organ is injured but never occupied
    what_injures_it: str               # with the measured rate where one was read
    evidence: str


COUPLED_ORGANS: tuple[CoupledOrgan, ...] = (
    CoupledOrgan(
        "bone marrow", (Site.MARROW, Site.SAME_BONE_CAVITY),
        "platinum chemotherapy (low white cells were the dose-limiting harm in two studies); a "
        "checkpoint antibody (1 of 12 dogs with a grade 4 fall in platelets); bone-seeking and "
        "targeted radioactive agents.",
        "Bergman 1996, PMID 8683484; Wouda 2018, PMID 28799187, doi 10.1111/vco.12332; Maekawa "
        "2023, PMID 37792729, doi 10.1371/journal.pone.0291727; Magee 2021, PMID 34383787."),
    CoupledOrgan(
        "kidney", (Site.KIDNEY,),
        "a bone-protecting drug (8 episodes of raised kidney values in 95 dogs given 166 doses; "
        "the drug was not confirmed as the cause in any); cisplatin, whose kidney harm rate was "
        "NOT read this pass.",
        "Brewer 2022, PMID 34859920, doi 10.1111/jvim.16335."),
    CoupledOrgan(
        "heart", (Site.MYOCARDIUM, Site.PERICARDIUM),
        "doxorubicin. Its heart harm rate in these breeds was NOT read this pass.",
        "to be sourced in the closing work; no figure is carried."),
    CoupledOrgan(
        "lung", (Site.LUNG, Site.PLEURA),
        "inhaled doxorubicin (inflammation and scarring of the lung in some dogs); radiation to "
        "the chest.",
        "Hershey 1999, PMID 10499645."),
    CoupledOrgan(
        "the bone of the kept limb", (Site.KEPT_LIMB,),
        "focused radiation (fracture in 41% of 123 dogs; 37% in a second series, 83% with small "
        "daily doses against 30% with large spaced doses); implants (infection in 78% of 45 and "
        "68% of 47).",
        "Martin 2021, PMID 33403752; Norquest 2022, PMID 35263506, doi 10.1002/vms3.782; "
        "Mitchell 2016, PMID 26731595; Lascelles 2005, PMID 16252138, "
        "doi 10.1245/ASO.2005.01.011."),
    CoupledOrgan(
        "spinal cord", (Site.VERTEBRA,),
        "radiation to a vertebra: the cord beside it is the structure that limits the dose.",
        "Swift 2018, PMID 29181871, doi 10.1111/vco.12362."),
    CoupledOrgan(
        "gut", (Site.GUT_WALL,),
        "chemotherapy (3 of 45 dogs admitted to hospital for gut signs after carboplatin); a "
        "kinase inhibitor (more diarrhoea than control; 8 dogs withdrawn for side effects "
        "against 1).",
        "Santamaria 2019, PMID 31298641, doi 10.2460/javma.255.3.345; London 2015, "
        "PMID 25923466, doi 10.1371/journal.pone.0124889."),
    CoupledOrgan(
        "liver", (Site.LIVER,),
        "a checkpoint antibody (1 of 12 dogs with a grade 3 rise in a liver enzyme).",
        "Maekawa 2023, PMID 37792729."),
    CoupledOrgan(
        "bladder", (),
        "daily low-dose cyclophosphamide: stopped for bladder inflammation in 11 of 19 dogs "
        "(58%). Injured, never occupied.",
        "Matsuyama 2018, PMID 29772973, doi 10.2460/javma.252.11.1377."),
)


def organs_to_draw_jointly() -> tuple[str, ...]:
    """Organs that are both occupied and injured. The closing work must not sample them apart."""
    occ = set(occupied_sites())
    return tuple(c.organ for c in COUPLED_ORGANS if any(s in occ for s in c.tumour_rows))


_ID = re.compile(r"PMID \d+|PMCID PMC\d+|doi 10\.\d{4,9}/\S+|Korean J Vet Res")


# ---------------------------------------------------------------------------------------------
# TWO ACCESS ARGUMENTS UNDER ONE NAME.
#
# Added after a sibling line of this project found its one blocking row to be an anatomical name
# with three different access arguments under it and none of them measured. The lesson is that a
# row is bundled when two BARRIER CLASSES or two ACCESS ARGUMENTS share a label, not only when
# two organs do, and that an anatomical name is where it hides.
#
# This is an audit of the rows where two arguments were visible on a second reading, with the
# resolution for each. It is not a proof that no other row bundles: that would need a measured
# access figure per row, which is the closing work. A row whose barrier label joins two arguments
# with "or" must appear here, and that much is enforced.
ACCESS_ARGUMENTS: tuple[tuple[Site, tuple[str, ...], str], ...] = (
    (Site.KEPT_LIMB,
     ("a surgical bed, where the vessels were cut and the implant sits",
      "an irradiated field, where the vessels are still there but the bone is dying"),
     "NOT SPLIT, resolved by the programme axis. These are two programmes, not two places: the "
     "same limb is left behind by an operation or by radiation, and this line already scores the "
     "grid under each programme. So a verdict for this row is only readable with the programme "
     "named, and a verdict that does not name one is not a verdict. The failure modes differ in "
     "kind, which is the evidence that the arguments are two: regrowth 24% of 45 dogs and implant "
     "infection after surgery, against the bone breaking in 41% of 123 dogs after radiation."),
    (Site.AMPUTATION_BED,
     ("a surgical bed at the stump, where the vessels were cut",
      "an irradiated field, which this row would have only if a programme irradiated the stump"),
     "NOT SPLIT: only the first argument applies as the case is stated. The row shares its "
     "barrier label with the kept limb, which is how the audit found it, and the row is not shown "
     "occupied in any series read. If a programme irradiates the stump, this row is re-read, "
     "because then the second argument applies and its evidence is the kept limb's."),
    (Site.EYE,
     ("the front of the eye, behind the barrier between blood and the fluid in it",
      "the back of the eye, behind the barrier between blood and the retina"),
     "NOT SPLIT, and this is the weakest of the resolutions. The two barriers are different "
     "tissues with different leakiness, and the row carries one of them. It is kept as one row "
     "because the recorded disease in this site is a deposit in the vascular coat rather than in "
     "the fluid, so the retinal argument is the binding one; the row is scored on that argument "
     "and the other is not available to flatter it. Removing the eye is not an option on this "
     "project, so the row has to close on access."),
    (Site.PLEURA,
     ("a deposit sitting on the lining, which a drug reaches through the blood",
      "cells free in the fluid of the cavity, which a drug reaches only if it crosses into the "
      "fluid, or if it is put there"),
     "NOT SPLIT, and the distinction is kept as a condition on the verdict instead: a closure for "
     "this row has to say which of the two it covers, because a treatment given into a cavity "
     "controls a surface without clearing what is behind it. The same label is carried by the "
     "sac around the heart and by the abdominal lining, for the same reason, and the resolution "
     "is the same for all three."),
    (Site.PERICARDIUM,
     ("a deposit on the sac around the heart, reached through the blood",
      "cells free in the fluid inside the sac"),
     "NOT SPLIT: as for the chest lining. This row is also one of the coupled organs, so the "
     "harm of treating it is charged to the same organ as the deposit."),
    (Site.OMENTUM_MESENTERY,
     ("a deposit on the abdominal lining, reached through the blood",
      "cells free in abdominal fluid"),
     "NOT SPLIT: as for the chest lining. The evidence for occupancy here is bundled in its "
     "source with other abdominal sites, which is a separate weakness recorded in the row."),
    (Site.PRIMARY,
     ("a viable rim with its own blood supply, where the tumour is growing",
      "a poorly perfused centre, mineralised and under pressure, where a drug arrives last"),
     "NOT SPLIT, and it is the row most likely to need splitting in the closing work. One access "
     "figure for this row would be an average over both, and the centre is where a surviving cell "
     "would sit. The reach table is empty on purpose, so nothing has been claimed over the "
     "average yet; when a reach figure is entered for this row it has to say which part it was "
     "measured in."),
    (Site.MARROW,
     ("the marrow sinusoids, which are open and where a drug arrives easily",
      "the bone-lining niche, where a resting cell can sit against mineral"),
     "NOT SPLIT. The two arguments point opposite ways, so the row cannot be closed on the open "
     "one: this row is also the organ with the tightest harm budget, and the only row in the "
     "table whose occupancy is transferred rather than measured in this disease."),
    (Site.LUNG,
     ("a deposit large enough to have its own blood supply",
      "a single cell in a capillary, before it has one"),
     "NOT SPLIT. Both are reached by the same two routes, blood and airway, so the arguments do "
     "not disagree about access. They disagree about what a treatment has to do, which is a "
     "kill-rate question and belongs to the closing work."),
)


def rows_bundling_two_access_arguments() -> dict:
    """Raise if a row's barrier LABEL joins two arguments with "or" and is not resolved here.

    The test is on the label, not on the class description: a description lists what the class
    covers ("soft tissue or an organ with an ordinary blood supply"), which is one argument about
    several tissues, while a label that says "or" is two arguments wearing one name.
    """
    resolved = {site for site, _, _ in ACCESS_ARGUMENTS}
    for site, arguments, resolution in ACCESS_ARGUMENTS:
        site_named(site.name)
        if len(arguments) < 2 or not resolution:
            raise SiteNotDeclared(f"{site.name} is listed as bundled without two arguments and a "
                                  "resolution")
    for r in SITE_ROWS:
        if " or " in r.barrier and r.site not in resolved:
            raise SiteNotDeclared(
                f"{r.site.name} carries a barrier label that joins two access arguments with "
                f"'or' ({r.barrier!r}) and is not resolved in ACCESS_ARGUMENTS")
    return {"rows_audited": len(ACCESS_ARGUMENTS),
            "split_into_rows": 0,
            "resolved_another_way": len(ACCESS_ARGUMENTS)}


def rows_without_a_traceable_source() -> tuple[str, ...]:
    """Occupied rows whose evidence names no PubMed ID, DOI or journal reference."""
    return tuple(r.site.name for r in SITE_ROWS
                 if r.mark == NOT_YET_SCORED and not _ID.search(r.evidence))


def findings() -> dict:
    """Everything this module asserts, computed."""
    return {
        "headline": headline(),
        "literature": every_documented_site_is_enumerated(),
        "reach": validate_reach_is_explicit(),
        "two_access_arguments_under_one_name": rows_bundling_two_access_arguments(),
        "organs_to_draw_jointly": organs_to_draw_jointly(),
        "rows_without_a_traceable_source": rows_without_a_traceable_source(),
        "could_not_be_read": tuple(w["what"] for w in WHAT_COULD_NOT_BE_READ),
    }
