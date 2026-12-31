"""Every anatomical site the Oral line has to answer for, one organ to a row.

Three defects this file is built against, each found on another line and each expensive:

* **An absent site reads as closed.** The histiocyte line reported "every route closes at every
  site" for years while its model held two compartments, both inside the skull, for a disease that
  sits in spleen, liver and lung in most dogs. So this table is written before any closing work, from
  the literature and not from the model, and the closure engine must return a mark for EVERY row or
  raise (`cover_exactly_once`).
* **A row that bundles two organs.** A "testicle / scrotum / prostate" row let one assumption retire
  half a row. Here `organ` names exactly one organ and the validator refuses "and", "/" and ",".
* **Two verdicts sharing one mark.** "Not applicable" (the compartment is absent in this patient),
  "not shown occupied" (the disease has never been shown to go there) and "out of scope" (a different
  disease) are three different statements and none of them is "closed". They are separate statuses
  here and the engine may not give any of them a closure mark.

Statuses are about the DISEASE and the PATIENT MODEL. Marks (closed, partly closed, open) are about a
PROGRAMME and are computed in `oral_closure`; nothing in this file says a site is closed.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from . import oral_evidence as ev
from . import oral_sources as src
from .oral_sources import THIS_DISEASE


class Status(str, Enum):
    OCCUPIED = "OCCUPIED"
    NOT_SHOWN_OCCUPIED = "NOT SHOWN OCCUPIED"
    NOT_APPLICABLE = "NOT APPLICABLE"
    OUT_OF_SCOPE = "OUT OF SCOPE"


class Compartment(str, Enum):
    PRIMARY = "primary site"
    LOCAL = "local extension"
    REGIONAL = "regional lymphatic"
    DISTANT = "distant"
    SANCTUARY = "distant, behind a barrier"
    IATROGENIC = "seeded by a procedure"
    NOT_A_COMPARTMENT = "not a compartment of this disease"


class Barrier(str, Enum):
    NONE = "none"
    BLOOD_BRAIN = "blood-brain / blood-spinal-cord barrier"
    BLOOD_OCULAR = "blood-ocular barrier"
    BONE = "bone: poorly perfused, hypoxic when invaded"


class Level(str, Enum):
    """How strong the evidence that the disease occupies the site is."""
    SERIES = "counted in a series of dogs with this tumour"
    INDIRECT_SERIES = "counted in a series of dogs with oral tumours of all types"
    CASES = "case reports or a handful of dogs with this tumour"
    SECOND_HAND = "stated in a review, original series not read"
    NONE = "no report found"


class SiteTableError(ValueError):
    """The site table, or a set of marks laid over it, is not well formed."""


@dataclass(frozen=True)
class Site:
    key: str
    organ: str                 # exactly one organ
    label: str                 # how a lay report names it
    compartment: Compartment
    status: Status
    barrier: Barrier
    level: Level
    evidence: str              # what was counted, in words, with its denominator
    sources: tuple[str, ...]
    occupancy: ev.Input | None = None   # a counted share, where a series gives one
    in_jaw_resection: bool = False      # removed by mandibulectomy / maxillectomy when resectable
    in_neck_dissection: bool = False    # removed by bilateral mandibular + medial retropharyngeal dissection
    in_standard_rt_field: bool = False  # inside the primary-plus-regional-node radiotherapy field
    reason: str = ""           # for NOT APPLICABLE / OUT OF SCOPE / NOT SHOWN: why, and on what basis
    note: str = ""


def _count(name, what, k, n, sources, subject=(THIS_DISEASE,), population="", **kw) -> ev.Input:
    return ev.measured_count(name, what, k, n, sources, subject, population, **kw)


SURGERY_ONLY_II_III = "dogs with stage II-III tumours of this line treated by surgery alone (controls)"

_SITES: tuple[Site, ...] = (
    # ------------------------------------------------------------------ primary sites in the mouth
    Site("gingiva_mandible", "mandibular gingiva", "gum of the lower jaw", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Gingival primaries of the mandible or maxilla had median survival 470 d against 1,063 d for "
         "soft-tissue primaries (cheek, lip, tongue, soft palate) among 68 stage II-III dogs given "
         "surgery and an adjuvant vaccine.",
         ("34392602", "25406707"), in_jaw_resection=True, in_standard_rt_field=True),
    Site("gingiva_maxilla", "maxillary gingiva", "gum of the upper jaw", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Maxillary primaries: complications after maxillectomy run at odds 1.8 against "
         "mandibulectomy, and caudal maxillary tumours are the ones most often incompletely excised.",
         ("34242072", "29889637", "35622724"), in_jaw_resection=True, in_standard_rt_field=True),
    Site("labiobuccal_mucosa", "labiobuccal mucosa", "inner lip and cheek", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Soft-tissue primaries (cheek, lip, tongue, soft palate) are a better-prognosis subsite: "
         "median survival 1,063 d against 470 d for gingival primaries (68 stage II-III dogs).",
         ("34392602", "27146852"), in_jaw_resection=True, in_standard_rt_field=True),
    Site("tongue", "tongue", "tongue", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Lingual primaries are reported as their own surgical series; three series give median "
         "survival 570, 222 and 241 d.",
         ("23634684", "35622724", "42785358"), in_standard_rt_field=True,
         note="Resection is by glossectomy, not jaw resection; function limits the margin."),
    Site("hard_palate", "hard palate", "roof of the mouth (bony part)", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Palatal primaries are listed among the oral sites of this tumour; the caudal third of the "
         "hard palate is counted with the non-resectable caudal locations in the 67-dog "
         "electrochemotherapy series (31 of 67 caudal).",
         ("32187017", "39478420"), in_jaw_resection=True, in_standard_rt_field=True),
    Site("soft_palate", "soft palate", "roof of the mouth (soft part) and throat entrance",
         Compartment.PRIMARY, Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Soft palate and oropharynx are counted as caudal, non-surgical locations (31 of 67 dogs "
         "caudal in the electrochemotherapy series).",
         ("32187017",), in_standard_rt_field=True,
         note="Not removable by jaw resection: the local leg here is radiotherapy or electrochemotherapy."),
    Site("tonsil", "palatine tonsil", "tonsil", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "53 tonsillar cases of this tumour type in one laboratory series: 28 solely tonsillar (9 of "
         "them with node metastasis) and 25 metastatic from a known distant primary. No lymphatic "
         "drains to the tonsil on 53 lymphangiography studies, so tonsillar deposits arrive by blood.",
         ("32352191",), in_standard_rt_field=True,
         note="One organ, occupied both as a primary site and as a blood-borne metastatic site."),
    # ------------------------------------------------------------------ other mucosal primaries
    Site("nasal_cavity", "nasal cavity", "inside of the nose", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "Three dogs with a primary intranasal tumour of this type treated by radiotherapy (two "
         "complete remissions; one dog euthanased for seizures at 13 months). The nasal cavity is "
         "also reached by direct extension from maxillary tumours.",
         ("28982291", "39478420"), in_standard_rt_field=True,
         note="Occupied as a primary site and by local extension; no jaw resection removes it."),
    Site("anal_sac", "anal sac", "anal sac", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "Eleven dogs: median survival 107 d whatever the treatment, 10 of 11 euthanased for local or "
         "distant progression, 1 of 11 alive at a year.",
         ("28276118",),
         note="Outside every oral field. Local figures from the mouth are a ceiling here (the only "
              "series is worse than any oral series)."),
    Site("rectum", "rectum", "rectum", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "Two dogs with a primary rectal tumour of this type, locally invasive with a high mitotic "
         "count.",
         ("29386674",), note="Outside every oral field."),
    Site("conjunctiva", "conjunctiva", "lining of the eyelid", Compartment.PRIMARY,
         Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "One dog with a conjunctival and eyelid tumour of this type excised with complete margins, "
         "no recurrence at 8 months.",
         ("36947676",),
         note="A mucosal surface, so it is inside the line; it is not the globe. Removing the eye is "
              "not an available closure on any line."),
    # ------------------------------------------------------------------ local extension
    Site("mandible_bone", "mandible", "lower jaw bone", Compartment.LOCAL,
         Status.OCCUPIED, Barrier.BONE, Level.SERIES,
         "Bone involvement in 43 of 67 dogs that were not surgical candidates; bone invasion cut "
         "median survival from 1,063 d to 397 d under surgery plus vaccine; intraosseous tumour is "
         "hypoxic and responds worse to radiotherapy.",
         ("32187017", "34392602", "36669005"),
         occupancy=_count("occ_bone_in_nonsurgical", "share of non-surgical dogs with bone involvement",
                          43, 67, ("32187017",), population="67 dogs not candidates for surgery"),
         in_jaw_resection=True, in_standard_rt_field=True,
         note="ALSO the organ radiotherapy injures (osteonecrosis). Its kill term and its budget term "
              "read the same tissue and are drawn together in the model, not scored side by side."),
    Site("maxilla_bone", "maxilla", "upper jaw bone", Compartment.LOCAL,
         Status.OCCUPIED, Barrier.BONE, Level.SERIES,
         "Same series as the mandible row; of three osteonecrosis cases after 6 x 6 Gy, two were of "
         "the maxilla.",
         ("32187017", "35338766", "36669005"), in_jaw_resection=True, in_standard_rt_field=True,
         note="Kill and budget read the same tissue here too."),
    Site("orbit", "orbit", "eye socket (behind the eye)", Compartment.LOCAL,
         Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "Caudal maxillary tumours extend to the retro-orbital region; caudal maxillectomy with "
         "ventral orbitectomy is a reported operation (51 dogs, oral tumours of all types).",
         ("43162350", "32187017", "36947676"), in_jaw_resection=True, in_standard_rt_field=True,
         note="The orbit is the socket, outside the globe: no ocular barrier applies. THE BUNDLING "
              "CHECK WAS RUN ON THE EYE AND CAME BACK CLEAN, and the record of it belongs here: a "
              "site row that holds a geometric barrier and a biological one at once scores as one "
              "row under the harder argument, which would make every local modality read as unable "
              "to reach the easy half. The eye is exactly the shape where that happens. It is "
              "already two rows: this one, which the knife and the beam both reach, and the "
              "intraocular compartment behind the blood-ocular barrier, which neither does. The "
              "intraocular row was renamed from a key of `eye` so the separation is visible in the "
              "name rather than only in the note, and a duplicate orbit row written while checking "
              "was refused by this table's own guards, first for naming two tissues in one organ "
              "field and then for reusing a key. `in_jaw_resection` is set here because ventral "
              "orbitectomy is part of the cited caudal maxillectomy, which the first version of the "
              "row left out."),
    Site("tumour_bed", "excision margin", "the cut edge left after surgery", Compartment.LOCAL,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Excision was incomplete in 19 of 70 curative-intent operations; local regrowth in 11 of 40 "
         "dogs despite clean margins; local recurrence 42% in surgery-alone stage II-III controls.",
         ("25406707", "28224623", "27146852"),
         occupancy=_count("occ_incomplete_excision", "share of curative-intent excisions that were incomplete",
                          19, 70, ("25406707",), population="70 dogs, curative-intent surgery"),
         in_standard_rt_field=True),
    Site("mucosal_field", "adjacent oral mucosa", "the lining of the mouth beyond the visible tumour",
         Compartment.LOCAL, Status.OCCUPIED, Barrier.NONE, Level.SECOND_HAND,
         "Lateral (lentiginous) spread of tumour cells along the epithelium beyond the visible mass "
         "is a described feature, and is the stated reason clean margins still recur.",
         ("35448673", "28224623"), in_standard_rt_field=True),
    # ------------------------------------------------------------------ regional lymphatic
    Site("node_mandibular_ipsi", "ipsilateral mandibular lymph node", "jaw gland on the tumour's side",
         Compartment.REGIONAL, Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Mandibular node metastasis in 53 of 100 dogs; 16 of 40 dogs with NORMAL-sized nodes were "
         "positive, so size does not exclude it.",
         ("12725311",),
         occupancy=_count("occ_node_mandibular", "share with mandibular node metastasis at staging",
                          53, 100, ("12725311",), population="100 dogs with this tumour"),
         in_neck_dissection=True, in_standard_rt_field=True),
    Site("node_retropharyngeal_ipsi", "ipsilateral medial retropharyngeal lymph node",
         "deep throat gland on the tumour's side", Compartment.REGIONAL,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Involved in 13 of 16 node-positive dogs (this tumour and oral squamous carcinoma pooled), "
         "in 3 of them WITHOUT the mandibular node; 3 of 10 node-positive dogs in a mapping series of "
         "oral tumours of all types had disease only here.",
         ("30938614", "42429579"), in_neck_dissection=True, in_standard_rt_field=True),
    Site("node_mandibular_contra", "contralateral mandibular lymph node", "jaw gland on the far side",
         Compartment.REGIONAL, Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Contralateral spread in 8 of 13 node-positive dogs with a lateralised head malignancy (all "
         "types); 4 of 17 dogs that had the far side removed were positive there (this tumour and "
         "squamous carcinoma pooled); bilateral mandibular node disease in 4 of 21 node-positive "
         "dogs with this tumour before radiotherapy.",
         ("27196324", "30938614", "35338766"), in_neck_dissection=True),
    Site("node_retropharyngeal_contra", "contralateral medial retropharyngeal lymph node",
         "deep throat gland on the far side", Compartment.REGIONAL,
         Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "4 of 13 dogs with this tumour had metastasis in all four lymph centres (both sides, both "
         "levels).",
         ("27196324",), in_neck_dissection=True),
    Site("node_parotid", "parotid lymph node", "gland in front of the ear", Compartment.REGIONAL,
         Status.OCCUPIED, Barrier.NONE, Level.INDIRECT_SERIES,
         "One of three lymph centres receiving drainage from the mouth; in 97 dogs and 10 cats with "
         "oral and maxillofacial malignancies, 26.7% of node-positive cases did NOT involve the "
         "mandibular centre. Not counted for this tumour alone.",
         ("31431132", "8581548"),
         note="Carried as occupied on indirect evidence: leaving it out would let it read as closed. "
              "It is outside the usual bilateral mandibular-plus-retropharyngeal dissection."),
    # ------------------------------------------------------------------ distant, no barrier
    Site("lung", "lung", "lungs", Compartment.DISTANT, Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Lung metastasis in 15 of 19 stage II-III dogs treated by surgery alone; pulmonary "
         "metastasis already present in 4 of 98 dogs imaged before radiotherapy.",
         ("27146852", "35338766"),
         occupancy=_count("occ_lung_eventual", "share of surgery-alone stage II-III dogs who develop lung metastasis",
                          15, 19, ("27146852",), population=SURGERY_ONLY_II_III),
         note="THE SITE THAT DECIDES THIS DISEASE: 15 of 19 dogs treated by surgery alone develop "
              "lung metastasis, so the primary is treated locally and the dog is lost here. "
              "BUNDLING CHECKED 2026-12-31 and the row stands as one: the alternative split is a "
              "parenchymal nodule against pleural or effusion disease, which differ in access, but "
              "malignant effusion is not a described presentation of this tumour and the row would "
              "then assert a compartment the record does not show occupied. No barrier is correct "
              "and is mechanism rather than convenience: the lung is the first capillary bed after "
              "the venous return and is maximally perfused. ACCESS IS NOT THE PROBLEM AT THIS SITE "
              "-- see the distant-credit sweep in oral_agents, which is about whether a kill "
              "measured where the tumour is bulky and oxygenated transfers to a deposit here."),
    Site("liver", "liver", "liver", Compartment.DISTANT, Status.OCCUPIED, Barrier.NONE, Level.SECOND_HAND,
         "Abdominal metastases are described in abdominal lymph nodes, liver and adrenal glands; two "
         "cytologically confirmed abdominal metastases in 295 screened dogs with oral tumours, both "
         "with this tumour (organ not stated in the abstract).",
         ("38645640", "37770015")),
    Site("spleen", "spleen", "spleen", Compartment.DISTANT, Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "Splenic metastasis resected during antibody treatment in the 39-dog stage IV series.",
         ("37296981",)),
    Site("kidney", "kidney", "kidneys", Compartment.DISTANT, Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Kidney involved at necropsy in the 53-dog series with the brain examined (counts are in a "
         "supplementary table that could not be read).",
         ("35692802",)),
    Site("adrenal", "adrenal gland", "adrenal glands", Compartment.DISTANT, Status.OCCUPIED, Barrier.NONE,
         Level.SERIES, "Adrenal glands involved at necropsy in the 53-dog series; also named in the "
         "consensus guideline.", ("35692802", "38645640")),
    Site("heart", "heart", "heart", Compartment.DISTANT, Status.OCCUPIED, Barrier.NONE, Level.SERIES,
         "Heart involved at necropsy in the 53-dog series.", ("35692802",)),
    Site("abdominal_nodes", "abdominal lymph nodes", "glands inside the belly", Compartment.DISTANT,
         Status.OCCUPIED, Barrier.NONE, Level.SECOND_HAND,
         "Named in the consensus guideline; the anal sac primary disseminates to the sublumbar nodes.",
         ("38645640", "28276118")),
    Site("distant_bone", "appendicular skeleton", "bones of the limbs", Compartment.DISTANT,
         Status.OCCUPIED, Barrier.BONE, Level.SECOND_HAND,
         "Spread to the appendicular skeleton is listed in the critical review of surgical series; "
         "skeletal metastases are recognised in the guideline.", ("35622724", "38645640"),
         note="Not the jaw; the jaw has its own two rows because there the bone is both a tumour "
              "site and the organ radiotherapy injures. BARRIER CORRECTED 2026-12-31, from NONE to "
              "BONE, and the superseded reasoning is kept here because it shows the shape of the "
              "error: the row read 'carried as a perfused site with no barrier: a micrometastasis "
              "in marrow space is not hypoxic'. That argument is true of the MARROW SPACE and false "
              "of mineralised bone, and the marrow space already has a row of its own "
              "(`bone_marrow`), so the better-accessed half was speaking for both. What a "
              "metastasis series calls a skeletal lesion is a radiographic or post-mortem bone "
              "lesion, which is the mineralised half. Found by applying a refinement of the "
              "bundling check relayed from the bladder line: ask not only whether two things share "
              "a label but WHETHER THE BETTER-ACCESSED OF THEM IS SPEAKING FOR BOTH. Direction: "
              "this correction makes the site HARDER and was made against the programme."),
    Site("skin_subcutis", "skin and subcutis", "under the skin", Compartment.DISTANT,
         Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "Subcutaneous neck deposit in 1 of 43 dogs followed after stereotactic radiotherapy for an "
         "oral tumour.",
         ("39478420",)),
    Site("abdominal_wall", "abdominal wall", "belly wall", Compartment.DISTANT,
         Status.OCCUPIED, Barrier.NONE, Level.SECOND_HAND,
         "Listed among reported metastatic sites in the critical review of surgical series.",
         ("35622724",)),
    # ------------------------------------------------------------------ distant, behind a barrier
    Site("cerebrum", "cerebrum", "brain (forebrain)", Compartment.SANCTUARY,
         Status.OCCUPIED, Barrier.BLOOD_BRAIN, Level.SERIES,
         "Central nervous system metastasis in 20 of 53 dogs with the brain examined at necropsy, 12 "
         "of 34 with a known oral primary; the cerebrum in 15 of the 20. Six of 20 were clinically "
         "silent. Median 171 d from diagnosis to neurological signs.",
         ("35692802",),
         occupancy=_count("occ_cns_at_necropsy_oral", "share of dogs with an oral primary and CNS metastasis at necropsy",
                          12, 34, ("35692802",), population="34 dogs with an oral primary, brain sectioned at necropsy",
                          note="An END-STAGE figure: it is a ceiling for occult disease at diagnosis.")),
    Site("brainstem", "brainstem", "brain (brainstem)", Compartment.SANCTUARY,
         Status.OCCUPIED, Barrier.BLOOD_BRAIN, Level.SERIES,
         "Brainstem involved in 5 of the central-nervous-system-positive dogs, 3 with cerebral disease "
         "as well.", ("35692802",)),
    Site("spinal_cord", "spinal cord", "spinal cord and its nerve roots", Compartment.SANCTUARY,
         Status.OCCUPIED, Barrier.BLOOD_BRAIN, Level.SERIES,
         "Spinal cord in 4 dogs (one at the cauda equina), examined only when signs pointed there, so "
         "this is a floor.", ("35692802",)),
    # THE EYE IS TWO ROWS, NOT ONE. Held as a single row it carried a GEOMETRIC barrier and a
    # BIOLOGICAL one at once, and a row scored with the harder of the two makes every local modality
    # read as unable to reach the easy half. The orbit is OUTSIDE the globe: perfused, no barrier, in
    # the standard radiation field, and routinely resected with the caudal maxilla. Only the inside of
    # the globe sits behind the blood-ocular barrier. Splitting them matters more here than elsewhere
    # because removing the eye is off the table on every line in this project, so the row has to close
    # by therapy and bundling hides which half the therapy has to reach.
    Site("intraocular", "intraocular compartment", "inside the eye itself", Compartment.SANCTUARY,
         Status.OCCUPIED, Barrier.BLOOD_OCULAR, Level.CASES,
         "An ocular metastasis was among those resected during antibody treatment in the 39-dog stage "
         "IV series.", ("37296981",),
         note="Removing the eye is off the table on every line: this row has to close by therapy. The "
              "vitreous has NO secretory inflow, unlike spinal fluid, so its access figure sits below "
              "the free fraction rather than near it, and the one effector with an unimpeded route "
              "here is the lymphocyte, which crosses under its own power."),
    # ------------------------------------------------------------------ seeded by a procedure
    Site("trachea", "trachea", "windpipe", Compartment.IATROGENIC,
         Status.OCCUPIED, Barrier.NONE, Level.CASES,
         "One dog with tracheal implantation attributed to endotracheal intubation.", ("31099603",),
         note="Every anaesthetic in the programme passes a tube past the tumour, so the number of "
              "anaesthetics is exposure to this row as well as a mortality term."),
    # ------------------------------------------------------------------ not shown occupied
    Site("node_superficial_cervical", "superficial cervical lymph node", "gland in front of the shoulder",
         Compartment.REGIONAL, Status.NOT_SHOWN_OCCUPIED, Barrier.NONE, Level.NONE,
         "No report from a mucosal primary. One dog with a metastatic tumour of this type and an "
         "enlarged prescapular node, primary site not stated.", ("12655487",),
         reason="The only report does not establish the primary site."),
    Site("diaphragm", "diaphragm", "diaphragm", Compartment.DISTANT,
         Status.NOT_SHOWN_OCCUPIED, Barrier.NONE, Level.NONE,
         "Same single dog, primary site not stated.", ("12655487",),
         reason="The only report does not establish the primary site."),
    Site("bone_marrow", "bone marrow", "bone marrow", Compartment.DISTANT,
         Status.NOT_SHOWN_OCCUPIED, Barrier.NONE, Level.NONE,
         "No report found (PubMed search on this tumour with metastasis and bone marrow, pancreas, "
         "intestine, prostate, meninges or cerebellum returned nothing on point).", (),
         reason="Listed because it is a budget organ for cytotoxic drugs, not because a deposit has "
                "been found there.",
         note="Occupied or not, it stays a toxicity organ."),
    Site("gut", "gastrointestinal tract", "stomach and intestines", Compartment.DISTANT,
         Status.NOT_SHOWN_OCCUPIED, Barrier.NONE, Level.NONE,
         "No report found from a mucosal primary in the dog (same search). The human mucosal disease "
         "does go there, which is why the row is listed and not omitted.", (),
         reason="Absence of a canine report after a directed search; not evidence of closure."),
    Site("meninges", "meninges", "lining of the brain", Compartment.SANCTUARY,
         Status.NOT_SHOWN_OCCUPIED, Barrier.BLOOD_BRAIN, Level.NONE,
         "The necropsy series reports cerebrum, brainstem and spinal cord; no meningeal deposit is "
         "described in the text read, and the directed search returned nothing.", ("35692802",),
         reason="Not described in the one series that sectioned the brain."),
    # ------------------------------------------------------------------ not applicable
    Site("testis", "testis", "testicle", Compartment.SANCTUARY,
         Status.NOT_APPLICABLE, Barrier.NONE, Level.NONE,
         "The patient model is a neutered dog, so the compartment is absent.", (),
         reason="Patient model: neutered. This is an assumption about the dog, not a result of the "
                "programme, and it says nothing for an entire male."),
    # ------------------------------------------------------------------ out of scope
    Site("well_differentiated_mucosal", "well-differentiated mucosal melanocytic lesion",
         "the slow-growing look-alike of the lip and mouth", Compartment.NOT_A_COMPARTMENT,
         Status.OUT_OF_SCOPE, Barrier.NONE, Level.SERIES,
         "61 of 64 dogs alive or dead of other causes after excision alone.", ("18984791",),
         reason="A different disease by behaviour: excision alone is the whole treatment. Counting it "
                "would flatter every figure on this line."),
    Site("haired_skin_primary", "haired skin", "skin tumours of the same cell type",
         Compartment.NOT_A_COMPARTMENT, Status.OUT_OF_SCOPE, Barrier.NONE, Level.SERIES,
         "Cutaneous primaries are mostly benign in the dog and are staged and treated differently.",
         ("16537931", "35448673"),
         reason="A separate presentation with a different natural history."),
    Site("digit_primary", "digit", "nail-bed tumours of the same cell type",
         Compartment.NOT_A_COMPARTMENT, Status.OUT_OF_SCOPE, Barrier.NONE, Level.SERIES,
         "Digital primaries are pooled with oral ones in several vaccine papers but are a distinct "
         "site with amputation as the local treatment.", ("38645640",),
         reason="A separate presentation; evidence from it is indirect for this line."),
    Site("footpad_primary", "footpad", "footpad tumours of the same cell type",
         Compartment.NOT_A_COMPARTMENT, Status.OUT_OF_SCOPE, Barrier.NONE, Level.SECOND_HAND,
         "Named with the digit in the guideline as a non-oral site.", ("38645640",),
         reason="A separate presentation."),
    Site("uvea_primary", "uvea", "tumours arising inside the eye", Compartment.NOT_A_COMPARTMENT,
         Status.OUT_OF_SCOPE, Barrier.BLOOD_OCULAR, Level.SECOND_HAND,
         "Primary ocular tumours of this cell type are a separate entity in the guideline.",
         ("38645640",),
         reason="A separate disease. The EYE row above is about metastasis TO the eye, which is in scope."),
)


# --------------------------------------------------------------------------------------------
# validation and access
# --------------------------------------------------------------------------------------------
_BUNDLING_TOKENS = (" and ", "/", ",", " or ", "&")
#: Organs whose own name contains a conjunction. Each is one anatomical structure.
_ONE_ORGAN_DESPITE_THE_NAME = {"skin and subcutis"}


def validate() -> dict[str, int]:
    """Raise unless the table is well formed. Returns counts by status."""
    keys = [s.key for s in _SITES]
    organs = [s.organ for s in _SITES]
    if len(set(keys)) != len(keys):
        raise SiteTableError("a site key is used twice")
    if len(set(organs)) != len(organs):
        dup = sorted({o for o in organs if organs.count(o) > 1})
        raise SiteTableError(f"an organ has two rows: {dup}")
    for s in _SITES:
        if s.organ not in _ONE_ORGAN_DESPITE_THE_NAME and any(t in s.organ for t in _BUNDLING_TOKENS):
            raise SiteTableError(f"row {s.key!r} bundles organs: {s.organ!r}. One organ to a row.")
        src.cite_all(s.sources)
        if s.status is Status.OCCUPIED:
            if not s.sources or s.level is Level.NONE:
                raise SiteTableError(f"{s.key}: OCCUPIED needs evidence and a source")
            if s.compartment is Compartment.NOT_A_COMPARTMENT:
                raise SiteTableError(f"{s.key}: an occupied row must sit in a compartment")
        else:
            if not s.reason.strip():
                raise SiteTableError(f"{s.key}: status {s.status.value} needs its reason written down")
        if s.status is Status.NOT_APPLICABLE and "patient model" not in s.reason.lower():
            raise SiteTableError(f"{s.key}: NOT APPLICABLE is a statement about the patient model and must say so")
        if s.barrier is Barrier.BLOOD_BRAIN and s.compartment is not Compartment.SANCTUARY:
            raise SiteTableError(f"{s.key}: a site behind the blood-brain barrier is a sanctuary row")
    counts = {st.value: 0 for st in Status}
    for s in _SITES:
        counts[s.status.value] += 1
    return counts


def all_sites() -> tuple[Site, ...]:
    return _SITES


def occupied() -> tuple[Site, ...]:
    return tuple(s for s in _SITES if s.status is Status.OCCUPIED)


def site(key: str) -> Site:
    for s in _SITES:
        if s.key == key:
            return s
    raise SiteTableError(f"unknown site {key!r}. Sites are declared in oral_sites, never implied.")


#: Marks a programme may be given at an OCCUPIED site. Anything else is refused.
CLOSURE_MARKS = ("CLOSED", "PARTLY CLOSED", "OPEN")


def cover_exactly_once(closure_marks: dict[str, str]) -> dict[str, str]:
    """Lay a programme's marks over the whole table: every row gets exactly one mark, or this raises.

    `closure_marks` maps OCCUPIED site keys to one of CLOSURE_MARKS. Rows that are not occupied take
    their status as their mark and may NOT be given a closure mark: a compartment that is absent, a
    site the disease has never been shown to reach, and a different disease are not things a
    programme closes.
    """
    validate()
    out: dict[str, str] = {}
    known = {s.key for s in _SITES}
    stray = sorted(set(closure_marks) - known)
    if stray:
        raise SiteTableError(f"marks were given for sites that do not exist: {stray}")
    for s in _SITES:
        if s.status is Status.OCCUPIED:
            if s.key not in closure_marks:
                raise SiteTableError(
                    f"occupied site {s.key!r} has no mark. An unmarked site reads as closed; "
                    f"every occupied row must be marked.")
            mark = closure_marks[s.key]
            if mark not in CLOSURE_MARKS:
                raise SiteTableError(f"{s.key}: {mark!r} is not one of {CLOSURE_MARKS}")
            out[s.key] = mark
        else:
            if s.key in closure_marks:
                raise SiteTableError(
                    f"{s.key} is {s.status.value}; it cannot also be {closure_marks[s.key]!r}. "
                    f"Crediting a programme with a site it did no work at is the defect this guards.")
            out[s.key] = s.status.value
    if len(out) != len(_SITES):
        raise SiteTableError("the marks do not cover every row exactly once")
    return out


def table_markdown() -> str:
    """The site table as written for the report: one row per organ, status, barrier, evidence, source."""
    validate()
    lines = ["| # | site | in plain words | compartment | status | barrier | evidence | sources |",
             "|---|---|---|---|---|---|---|---|"]
    for i, s in enumerate(_SITES, 1):
        cites = "; ".join(f"[{src.cite(k).short}]({src.cite(k).link})" for k in s.sources) or "none"
        body = s.evidence if s.status is Status.OCCUPIED else f"{s.evidence} **Why this status:** {s.reason}"
        lines.append(f"| {i} | {s.organ} | {s.label} | {s.compartment.value} | {s.status.value} | "
                     f"{s.barrier.value} | {body} | {cites} |")
    return "\n".join(lines)
