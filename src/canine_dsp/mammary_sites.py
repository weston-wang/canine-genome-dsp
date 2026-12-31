"""WHERE THIS DISEASE GOES: the site table, built before any treatment was chosen.

WHY FIRST. A site the disease occupies but the model does not list reads as closed, because no
verdict mentions it. That defect has been found on other lines after the fact (one line's model
held two compartments, both inside the skull, and its "every site closes" was a statement about
the brain). So this table was written from the necropsy and case literature before the catalogue
of treatments existed, and the closing work reads its sites from here and from nowhere else.

WHAT A ROW IS. One anatomical structure, behind one kind of barrier, reached by stated routes. A
row never holds two organs that a treatment, an operation or a patient assumption could separate:
the lesson of a row on another line that carried "testis, scrotum and prostate" together, so that
an assumption which removed one retired all three. Where a row does name more than one structure,
it must say why they cannot come apart (`grouped_because`), and a test fails if it does not.

FOUR STATUSES, KEPT DISTINCT. Every row has exactly one.
  OCCUPIED            the disease is documented there in dogs. Goes forward to be scored.
  NOT APPLICABLE      the structure is absent in this patient. A fact about the dog, and it
                      credits the programme with nothing.
  NOT SHOWN OCCUPIED  searched for, with the search recorded, and not found. Not the same as
                      closed: the row stays in the table carrying its barrier class, so that if a
                      report appears the row is already there to be scored.
  (OUT OF SCOPE is a mark the SCOPE module uses for presentations. No site carries it: a site
   reached only through the inflammatory form is still reached in the covered case, because
   inflammatory recurrence after surgery is a covered escape route.)

WHAT GUARANTEES COMPLETENESS, since no list of organs is ever complete. Closure is decided by
BARRIER CLASS, not by organ name: a perfused organ with no barrier that this table failed to name
would inherit the verdict of every other such organ. What cannot be inherited is a barrier. So the
table is required to hold at least one row for EVERY barrier class a dog's body has
(`BARRIER_CLASSES_OF_THE_BODY`), occupied or not, and a test fails if one is missing.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_dsp import mammary_inputs  # noqa: F401  (loads the ledger)
from canine_dsp.mammary_evidence import (
    INFLAMMATORY, LEDGER, METASTATIC, THIS_DISEASE, UnknownName, source,
)

_ME = "mammary_sites"

OCCUPIED = "OCCUPIED"
NOT_APPLICABLE = "NOT APPLICABLE"
NOT_SHOWN_OCCUPIED = "NOT SHOWN OCCUPIED"
STATUSES = (OCCUPIED, NOT_APPLICABLE, NOT_SHOWN_OCCUPIED)

# ---------------------------------------------------------------------------------- barrier classes
FIELD = "operated field: scar and cut lymph vessels, reduced blood supply"
CONTINUOUS = "no barrier: continuous capillaries, unbound small drugs equilibrate"
FENESTRATED = "no barrier: fenestrated or sinusoidal vessels, proteins and particles also pass"
LYMPH_VESSEL = "inside a lymph vessel: fed by lymph, not by its own blood supply"
NODE = "lymph node: perfused, and filtered by lymph from the tumour's own drainage"
CAVITY = "body-cavity lining and its fluid: no blood supply of its own"
BONE_MINERAL = "mineralised bone: low flow, and the lesion is walled by mineral"
MARROW = "bone marrow: sinusoidal, freely reached, and the organ that limits the dose"
BLOOD_BRAIN = "blood-brain barrier"
BLOOD_CSF = "blood-cerebrospinal-fluid barrier"
BLOOD_RETINAL = "inner blood-retinal barrier"
BLOOD_NERVE = "blood-nerve barrier"
BLOOD_LABYRINTH = "blood-labyrinth barrier of the inner ear"
BLOOD_TESTIS = "blood-testis barrier"
IN_BLOOD = "the blood itself"

BARRIERS = (FIELD, CONTINUOUS, FENESTRATED, LYMPH_VESSEL, NODE, CAVITY, BONE_MINERAL, MARROW,
            BLOOD_BRAIN, BLOOD_CSF, BLOOD_RETINAL, BLOOD_NERVE, BLOOD_LABYRINTH, BLOOD_TESTIS,
            IN_BLOOD)

# Every barrier class of a dog's body must have at least one row. The tissue barriers listed are
# the ones with tight-junctioned endothelium or epithelium and active efflux; cartilage, lens and
# cornea are avascular and are not sites a blood-borne carcinoma seeds.
BARRIER_CLASSES_OF_THE_BODY = BARRIERS

# ------------------------------------------------------------------------------ how cells get there
LEFT_BEHIND = "left behind at the operation"
NEW_TUMOUR = "a new tumour arising in tissue of the same kind"
BY_SKIN_LYMPH = "through the lymph vessels of the skin"
BY_LYMPH_FIRST = "by lymph, as the first node on the drainage"
BY_LYMPH_NEXT = "by lymph, as a later node on the drainage"
BY_BLOOD_FIRST = "by blood, as the first capillary bed after the tumour's veins"
BY_BLOOD = "by blood, after passing the lung"
BY_VERTEBRAL_VEINS = "by the veins of the spine, which bypass the lung"
ACROSS_CAVITY = "by shedding into a body cavity"
BY_GROWTH = "by direct growth from an adjacent deposit"
ROUTES_IN = (LEFT_BEHIND, NEW_TUMOUR, BY_SKIN_LYMPH, BY_LYMPH_FIRST, BY_LYMPH_NEXT,
             BY_BLOOD_FIRST, BY_BLOOD, BY_VERTEBRAL_VEINS, ACROSS_CAVITY, BY_GROWTH)


@dataclass(frozen=True)
class Site:
    key: str
    organ: str                     # ONE structure; see grouped_because
    barrier: str
    routes_in: tuple[str, ...]
    status: str
    evidence: str
    sources: tuple[str, ...] = ()
    figures: tuple[tuple[str, str], ...] = ()   # (ledger key, what the figure is about)
    grouped_because: str = ""      # required if the row names more than one structure
    # A row is ALSO bundled when two different ACCESS ARGUMENTS share one anatomical label, which
    # an organ-level check does not catch. Where that is so, name them and say which one the row
    # is scored at; the scored one must be the WORSE, so that bundling cannot flatter a closure.
    access_arguments: tuple[str, ...] = ()
    scored_at: str = ""

    not_applicable_because: str = ""
    searched: str = ""             # required for NOT SHOWN OCCUPIED: the search and its result
    only_through_inflammatory_recurrence: bool = False
    note: str = ""


_Q_PREFIX = "PubMed, 2026-12-31: (mammary[Title]) AND (dog OR canine OR bitch) AND "

SITES: tuple[Site, ...] = (
    # ============================================================ the operated region
    Site("operated field",
         "the bed the tumour was cut from: skin edge, fat and the muscle sheath beneath",
         FIELD, (LEFT_BEHIND,), OCCUPIED,
         "recurrence where the tumour was removed in 76 of 350 dogs within two years of surgery "
         "alone. Margins were clean in only about half of operations in the one series that "
         "counted, and a dirty margin cut median survival from 992 to 324 days in a Korean "
         "series.",
         ("nguyen2018", "kim2024", "hornfeldt2023"),
         (("local.recurrence_at_the_operated_site", THIS_DISEASE),),
         access_arguments=(
             "scar: a diffusion barrier of collagen with few vessels running through it",
             "cut lymph vessels: a way cells leave, which is not a barrier to a drug at all",
             "reduced blood supply: fewer vessels per gram than the tissue had before"),
         scored_at="reduced blood supply: fewer vessels per gram than the tissue had before",
         grouped_because="one surgical field: a single route in (cells left at the cut edge), and "
                         "every local treatment (wider excision, radiation, a depot at the "
                         "margin) addresses it as one volume. THE BARRIER IS NOT SINGLE, and the "
                         "row now says so: three arguments sit under this one name and only two "
                         "of them are about getting a drug to a cell. The row is scored at "
                         "reduced perfusion, the worse of those two for a systemic agent."),
    Site("remaining glands, same side", "mammary glands left in place on the operated side",
         CONTINUOUS, (NEW_TUMOUR, BY_SKIN_LYMPH), OCCUPIED,
         "after removal of only part of the chain, 57 of 99 bitches grew a new tumour in the "
         "glands left on that side. Adjacent glands share lymph vessels.",
         ("stratmann2008", "nguyen2018", "patsikas2006"),
         (("local.new_tumour_in_the_same_chain_after_partial_removal", THIS_DISEASE),
          ("local.new_primary_tumour", THIS_DISEASE))),
    Site("glands of the other side", "mammary glands of the opposite chain",
         CONTINUOUS, (NEW_TUMOUR,), OCCUPIED,
         "a new, separate mammary tumour in 56 of 350 dogs within two years; the cohort does not "
         "say which side, so the figure is shared with the row above and belongs wholly to "
         "neither.",
         ("nguyen2018",), (("local.new_primary_tumour", THIS_DISEASE),)),
    Site("skin lymph vessels over the chain", "lymph vessels of the skin overlying the mammary "
         "chain", LYMPH_VESSEL, (BY_SKIN_LYMPH, LEFT_BEHIND), OCCUPIED,
         "tumour cells plugging the skin's lymph vessels are what the inflammatory form IS, and "
         "17 of 43 inflammatory cases arose after an earlier mammary operation. Vascular invasion "
         "is present in 171 of 350 ordinary invasive carcinomas at surgery.",
         ("marconato2009", "perezalenza2001", "kim2011", "nguyen2018"),
         (("ic.arose_after_surgery", INFLAMMATORY), ("esc.vascular_invasion", THIS_DISEASE))),
    # ============================================================ regional nodes, one row each
    Site("superficial inguinal node", "superficial inguinal lymph node", NODE,
         (BY_LYMPH_FIRST,), OCCUPIED,
         "first node for the two hindmost glands and partly the third, where about 60% of "
         "tumours arise; 14 of 39 dogs with node deposits at necropsy, and the only node "
         "involved in 82% of node-positive dogs at surgery.",
         ("oliveirafilho2010", "patsikas2006", "dearaujo2015", "mulligan1975"),
         (("occ.node_superficial_inguinal", THIS_DISEASE),
          ("node.positive_with_fine_sectioning", THIS_DISEASE))),
    Site("axillary node", "axillary lymph node", NODE, (BY_LYMPH_FIRST,), OCCUPIED,
         "first node for the two foremost glands and partly the third; 12 of 39 dogs with node "
         "deposits. Not removed in a routine operation.",
         ("oliveirafilho2010", "patsikas2006", "mccourt2018"),
         (("occ.node_axillary", THIS_DISEASE),)),
    Site("sternal node", "sternal lymph node", NODE, (BY_LYMPH_FIRST,), OCCUPIED,
         "an occasional first node for the two foremost glands. Inside the chest, so it is never "
         "sampled at mammary surgery. Counted inside the necropsy series' 'nodes inside the "
         "chest', which does not separate it.",
         ("patsikas2006", "oliveirafilho2010"), (("occ.node_inside_the_chest", THIS_DISEASE),)),
    Site("medial iliac nodes", "medial iliac lymph nodes", NODE,
         (BY_LYMPH_NEXT, BY_LYMPH_FIRST), OCCUPIED,
         "the next station after the inguinal node, and an occasional first node for the third "
         "gland. Inside the abdomen; found at necropsy in a dog with bone deposits.",
         ("patsikas2006", "garcia2025")),
    Site("popliteal node", "popliteal lymph node", NODE, (BY_LYMPH_FIRST, BY_SKIN_LYMPH),
         OCCUPIED,
         "an occasional first node for the hindmost gland, through the lymph plexus of the inner "
         "thigh; documented at necropsy in three separate dogs.",
         ("patsikas2006", "mccourt2018", "merinogutierrez2020", "salgado2013")),
    Site("nodes inside the chest beyond the sternal",
         "mediastinal and tracheobronchial lymph nodes", NODE, (BY_LYMPH_NEXT,), OCCUPIED,
         "14 of 39 dogs with node deposits had them inside the chest. These nodes drain the lung "
         "and pleura, so they are a second station behind lung deposits.",
         ("oliveirafilho2010", "salgado2013"), (("occ.node_inside_the_chest", THIS_DISEASE),),
         grouped_because="the necropsy series reports them together, they share one barrier "
                         "class and one route in (lymph from the lung), and no operation or "
                         "treatment in use addresses one without the other"),
    # ============================================================ distant, no barrier
    Site("lung", "lung", CONTINUOUS, (BY_BLOOD_FIRST, BY_LYMPH_NEXT), OCCUPIED,
         "the first capillary bed after the mammary veins, and by far the commonest distant "
         "site: 55 of 64 dogs with distant spread.",
         ("oliveirafilho2010", "clemente2010"), (("occ.lung", THIS_DISEASE),)),
    Site("pleural space", "pleura and pleural fluid", CAVITY, (ACROSS_CAVITY, BY_GROWTH),
         OCCUPIED,
         "a metastatic cell line was grown from a dog's malignant pleural effusion (University "
         "of Tokyo). No frequency was found.",
         ("nakagawa2006",),
         grouped_because="the lining and the fluid it encloses are one compartment: cells in one "
                         "are in the other"),
    Site("liver", "liver", FENESTRATED, (BY_BLOOD,), OCCUPIED,
         "15 of 64 dogs with distant spread.", ("oliveirafilho2010", "garcia2025", "kim2011"),
         (("occ.liver", THIS_DISEASE),)),
    Site("heart", "heart muscle", CONTINUOUS, (BY_BLOOD,), OCCUPIED,
         "14 of 64 dogs with distant spread, which is higher than most tumours reach.",
         ("oliveirafilho2010", "kim2011"), (("occ.heart", THIS_DISEASE),)),
    Site("kidney", "kidney", FENESTRATED, (BY_BLOOD,), OCCUPIED,
         "13 of 64 dogs with distant spread.", ("oliveirafilho2010", "garcia2025"),
         (("occ.kidney", THIS_DISEASE),)),
    Site("adrenal gland", "adrenal gland", FENESTRATED, (BY_BLOOD,), OCCUPIED,
         "10 of 64 dogs with distant spread; in one dog deposits in both glands caused fatal "
         "adrenal failure days after the mammary operation.",
         ("oliveirafilho2010", "merinogutierrez2020", "garcia2025"),
         (("occ.adrenal", THIS_DISEASE),)),
    Site("spleen", "spleen", FENESTRATED, (BY_BLOOD,), OCCUPIED,
         "recorded as present in the necropsy series without a count, and in a single dog with "
         "inflammatory recurrence after surgery.", ("oliveirafilho2010", "kim2011")),
    Site("distant skin and the fat under it", "skin and subcutis away from the mammary chain",
         CONTINUOUS, (BY_BLOOD, BY_SKIN_LYMPH), OCCUPIED,
         "the commonest distant site in one series of dogs presenting already metastatic, 10 of "
         "them with skin as the only site.",
         ("marconato2019", "mccourt2018", "nam2022"),
         grouped_because="skin and the fat under it are one perfused sheet with one barrier "
                         "class; the reports do not separate them and no treatment does"),
    Site("skeletal muscle", "skeletal muscle", CONTINUOUS, (BY_BLOOD, BY_GROWTH), OCCUPIED,
         "muscle beside the lumbar spine in one dog, thigh muscle in another.",
         ("merinogutierrez2020", "salgado2013")),
    Site("joint lining", "synovium", FENESTRATED, (BY_BLOOD,), OCCUPIED,
         "the lining of several joints in one dog.", ("mccourt2018",)),
    Site("intestine", "wall of the intestine", CONTINUOUS, (BY_BLOOD,), OCCUPIED,
         "tumour emboli in intestinal vessels in one necropsied dog.", ("garcia2025",),
         note="thin: one case"),
    Site("uterus", "uterus, or its stump after a spay", CONTINUOUS, (BY_BLOOD, BY_SKIN_LYMPH),
         OCCUPIED,
         "deposits in the uterus were found at necropsy in intact dogs. Whether this patient has "
         "a uterus depends on how she was spayed: removing the ovaries alone leaves it. The row "
         "is therefore SCORED rather than retired, which costs nothing if the uterus is gone.",
         ("garcia2025", "clemente2010"),
         grouped_because="one organ in two states, whole or the stump a spay leaves; not two "
                         "organs"),
    Site("vagina", "vagina", CONTINUOUS, (BY_SKIN_LYMPH, BY_BLOOD), OCCUPIED,
         "documented only in dogs with the inflammatory form. Kept because inflammatory "
         "recurrence after surgery is a covered escape route.", ("clemente2010",),
         only_through_inflammatory_recurrence=True),
    Site("urinary bladder", "urinary bladder", CONTINUOUS, (BY_SKIN_LYMPH, BY_BLOOD), OCCUPIED,
         "documented only in dogs with the inflammatory form.", ("clemente2010", "salgado2013"),
         only_through_inflammatory_recurrence=True),
    # ============================================================ bone and marrow
    Site("bone", "mineralised bone: vertebrae, humerus, femur", BONE_MINERAL,
         (BY_BLOOD, BY_VERTEBRAL_VEINS), OCCUPIED,
         "mammary gland is the commonest primary location among dogs with bone metastasis from "
         "a solid cancer. Routine necropsy found bone deposits in 4 of 64 dogs with distant "
         "spread, but a necropsy that examines the whole skeleton finds them in 21 of 110 dogs "
         "with any malignant tumour, a quarter of them microscopic only. So the routine figure "
         "is a floor. A deposit here kills by fracture, pain or paralysis rather than by burden.",
         ("agnoli2023", "trost2014", "oliveirafilho2010", "garcia2025", "nam2022",
          "merinogutierrez2020"),
         (("occ.bone_by_routine_necropsy", THIS_DISEASE),
          ("occ.bone_when_looked_for", THIS_DISEASE),
          ("occ.death_by_skeletal_event_once_bone_is_involved", THIS_DISEASE)),
         grouped_because="the named bones are examples of one tissue; the barrier, the route in "
                         "and every bone-directed treatment are the same for all of them"),
    Site("bone marrow", "bone marrow", MARROW, (BY_BLOOD,), OCCUPIED,
         "tumour cells in the marrow of 11 of 14 dogs with metastatic disease. For an operable "
         "dog that is a ceiling, carried as a transfer from a later state. Marrow is also the "
         "organ that limits the dose of most cytotoxic drugs, so the kill needed here and the "
         "harm allowed here are the same tissue and must be drawn together.",
         ("marconato2019",), (("occ.marrow_cells_in_metastatic_dogs", METASTATIC),)),
    # ============================================================ behind a barrier
    Site("brain substance", "brain parenchyma", BLOOD_BRAIN, (BY_BLOOD,), OCCUPIED,
         "a brain deposit in about 12% of 54 necropsied dogs in the classic series and in 3 of "
         "33 dogs with non-inflammatory tumours in a later one (both read at second hand), and "
         "in individual spayed dogs at first hand.",
         ("kim2011", "behlingkelly2010", "fidler1967", "clemente2010", "snyder2008"),
         (("occ.brain_fidler", THIS_DISEASE),
          ("occ.brain_noninflammatory_clemente", THIS_DISEASE))),
    Site("linings of the brain and cord, and their fluid",
         "leptomeninges and cerebrospinal fluid", BLOOD_CSF, (BY_BLOOD, BY_GROWTH), OCCUPIED,
         "carcinoma spread along the meninges, with tumour cells found in the spinal fluid, in a "
         "spayed dog.", ("behlingkelly2010",),
         access_arguments=(
             "the fluid: secreted by the choroid plexus as a plasma ultrafiltrate, so a small "
             "unbound drug arrives at roughly its unbound plasma concentration",
             "the membranes themselves: the pia and arachnoid are perfused by vessels of the "
             "blood-brain type, so a cell sitting in the membrane is behind an endothelium"),
         scored_at="the membranes themselves: the pia and arachnoid are perfused by vessels of "
                   "the blood-brain type, so a cell sitting in the membrane is behind an "
                   "endothelium",
         grouped_because="the fluid and the membrane that contains it are one compartment FOR "
                         "THE DISEASE: cells in one are in the other. They are not one "
                         "compartment for a drug, which is why the two access arguments are "
                         "named above and the row is scored at the membrane, the worse of the "
                         "two. A concentration measured in spinal fluid may not be used to cover "
                         "a cell lying in the pia."),
    Site("spinal cord substance", "spinal cord parenchyma", BLOOD_BRAIN, (BY_BLOOD,),
         NOT_SHOWN_OCCUPIED,
         "cord COMPRESSION from a deposit in a vertebra is documented and is carried as a way a "
         "bone deposit kills. A deposit inside the cord itself was not found.",
         ("nam2022",),
         searched=_Q_PREFIX + "(perineural OR \"peripheral nerve\" OR \"inner ear\" OR "
                  "intramedullary OR \"spinal cord\"): 3 records, none a deposit inside the cord"),
    Site("eye, uveal tract", "iris, ciliary body and choroid", FENESTRATED, (BY_BLOOD,),
         OCCUPIED,
         "27 of 233 dogs with metastatic disease of any origin had a deposit in the eye, mammary "
         "carcinoma the second commonest source in bitches, mostly one eye and in the uveal "
         "tract. The choroid's vessels are fenestrated and lie OUTSIDE the inner retinal "
         "barrier, so this row is pharmacologically a perfused site, not a sanctuary.",
         ("bandinelli2020",), (("occ.eye_any_metastatic_tumour", THIS_DISEASE),),
         grouped_because="iris, ciliary body and choroid are one continuous vascular coat with "
                         "one blood supply and one barrier class"),
    Site("eye, retina and vitreous", "retina and vitreous body", BLOOD_RETINAL, (BY_BLOOD,),
         NOT_SHOWN_OCCUPIED,
         "the reported eye deposits of this tumour are uveal. Enucleation is not an option on "
         "any line, so if this row is ever occupied it has to close by therapy.",
         ("bandinelli2020",),
         searched=_Q_PREFIX + "(retina OR retinal OR vitreous OR choroid OR uveal OR ocular) AND "
                  "(metastasis OR metastases OR metastatic): 1 record, not about a dog",
         grouped_because="the vitreous has no blood supply and is fed across the retina; one "
                         "barrier governs both"),
    Site("peripheral nerve", "peripheral nerve", BLOOD_NERVE, (BY_GROWTH,), NOT_SHOWN_OCCUPIED,
         "no report of spread along or into a nerve in this disease in dogs.",
         searched=_Q_PREFIX + "(perineural OR \"peripheral nerve\" OR \"inner ear\" OR "
                  "intramedullary OR \"spinal cord\"): 3 records, none a nerve deposit"),
    Site("inner ear", "inner ear", BLOOD_LABYRINTH, (BY_BLOOD,), NOT_SHOWN_OCCUPIED,
         "no report in this disease in dogs.",
         searched=_Q_PREFIX + "(perineural OR \"peripheral nerve\" OR \"inner ear\" OR "
                  "intramedullary OR \"spinal cord\"): 3 records, none an inner-ear deposit"),
    # ============================================================ the blood
    Site("blood", "circulating blood", IN_BLOOD, (BY_BLOOD,), OCCUPIED,
         "tumour cells circulating in 12 of 27 dogs with metastatic disease, and those dogs "
         "lived 105 days against 339. Every blood-borne site is seeded through here. For an "
         "operable dog the figure is a ceiling.",
         ("marconato2019",), (("occ.blood_cells_in_metastatic_dogs", METASTATIC),)),
    # ============================================================ searched and not found
    Site("pancreas", "pancreas", FENESTRATED, (BY_BLOOD,), NOT_SHOWN_OCCUPIED,
         "no report found.",
         searched=_Q_PREFIX + "(pancreatic OR peritoneum OR omentum OR hypophysis OR \"thyroid "
                  "gland\") AND (metastasis OR metastases OR metastatic): 1 record, a melanoma"),
    Site("peritoneum", "peritoneum and omentum", CAVITY, (ACROSS_CAVITY,), NOT_SHOWN_OCCUPIED,
         "no report of seeding of the abdominal lining by this tumour found.",
         searched=_Q_PREFIX + "(pancreatic OR peritoneum OR omentum OR hypophysis OR \"thyroid "
                  "gland\") AND (metastasis OR metastases OR metastatic): 1 record, a melanoma",
         grouped_because="the omentum is a fold of peritoneum: one lining, one cavity"),
    Site("thyroid gland", "thyroid gland", FENESTRATED, (BY_BLOOD,), NOT_SHOWN_OCCUPIED,
         "no report found.",
         searched=_Q_PREFIX + "(pituitary OR thyroid OR pancreas OR peritoneal OR carcinomatosis) "
                  "AND metasta*: 2 records, neither a deposit in these organs"),
    Site("pituitary gland", "pituitary gland", FENESTRATED, (BY_BLOOD,), NOT_SHOWN_OCCUPIED,
         "no report found. Its hind lobe has no blood-brain barrier, so it would be a perfused "
         "site.",
         searched=_Q_PREFIX + "(pituitary OR thyroid OR pancreas OR peritoneal OR carcinomatosis) "
                  "AND metasta*: 2 records, neither a deposit in these organs"),
    # ============================================================ absent in this patient
    Site("ovary", "ovary", CONTINUOUS, (BY_BLOOD, BY_SKIN_LYMPH), NOT_APPLICABLE,
         "deposits in the ovary are documented in intact dogs with the inflammatory form.",
         ("clemente2010",),
         not_applicable_because="removed by either kind of spay; the patient is neutered"),
    Site("testis", "testis", BLOOD_TESTIS, (BY_BLOOD,), NOT_APPLICABLE,
         "no report in this disease; the row exists so the barrier class is represented.",
         not_applicable_because="the patient is female"),
    Site("prostate", "prostate", CONTINUOUS, (BY_BLOOD,), NOT_APPLICABLE,
         "no report in this disease.",
         not_applicable_because="the patient is female"),
)

SITES_BY_KEY = {s.key: s for s in SITES}


def site(key: str) -> Site:
    try:
        return SITES_BY_KEY[key]
    except KeyError:
        raise UnknownName(f"no site named {key!r} in the site table") from None


# Words that signal a row holding more than one structure. Such a row must justify itself.
_BUNDLING_WORDS = (" and ", " or ", ",", "/", ":")


def validate() -> None:
    seen: set[str] = set()
    organs: set[str] = set()
    for s in SITES:
        if s.key in seen:
            raise UnknownName(f"site {s.key!r} listed twice")
        seen.add(s.key)
        if s.organ in organs:
            raise UnknownName(f"organ {s.organ!r} appears in two rows")
        organs.add(s.organ)
        if s.status not in STATUSES:
            raise UnknownName(f"{s.key}: status {s.status!r} is not one of {STATUSES}")
        if s.barrier not in BARRIERS:
            raise UnknownName(f"{s.key}: barrier {s.barrier!r} is not a declared barrier class")
        if not s.routes_in:
            raise ValueError(f"{s.key}: no route by which cells reach it")
        for r in s.routes_in:
            if r not in ROUTES_IN:
                raise UnknownName(f"{s.key}: route {r!r} is not a declared route")
        if len(s.access_arguments) > 1 and s.scored_at not in s.access_arguments:
            raise ValueError(
                f"{s.key}: {len(s.access_arguments)} different access arguments share this row's "
                f"name, and it does not say which one the row is scored at. A row is bundled "
                f"when two ACCESS ARGUMENTS share a label, not only when two organs do.")
        if s.scored_at and len(s.access_arguments) < 2:
            raise ValueError(f"{s.key}: names a scored access argument with nothing to choose "
                             f"between")
        if any(w in s.organ for w in _BUNDLING_WORDS) and not s.grouped_because:
            raise ValueError(
                f"{s.key}: the row names more than one structure ({s.organ!r}) and does not say "
                f"why they cannot come apart")
        if s.status == NOT_APPLICABLE and not s.not_applicable_because:
            raise ValueError(f"{s.key}: NOT APPLICABLE with no reason about the patient")
        if s.status != NOT_APPLICABLE and s.not_applicable_because:
            raise ValueError(f"{s.key}: gives a not-applicable reason but is {s.status}")
        if s.status == NOT_SHOWN_OCCUPIED and not s.searched:
            raise ValueError(f"{s.key}: NOT SHOWN OCCUPIED with no search recorded; an unsearched "
                             f"site is unknown, not unoccupied")
        if s.status == OCCUPIED and not s.sources:
            raise ValueError(f"{s.key}: OCCUPIED with no source")
        for k in s.sources:
            source(k)
        for key, _about in s.figures:
            i = LEDGER._inputs.get(key)
            if i is None:
                raise UnknownName(f"{s.key}: no input registered under {key!r}")
            LEDGER.get(key, _ME, about=i.about)
    missing = [b for b in BARRIER_CLASSES_OF_THE_BODY if b not in {s.barrier for s in SITES}]
    if missing:
        raise ValueError(f"barrier classes with no row in the site table: {missing}")


def statuses() -> dict:
    """Every row under exactly one status. The count is never added by hand."""
    validate()
    out = {st: [] for st in STATUSES}
    for s in SITES:
        out[s.status].append(s.key)
    if sum(len(v) for v in out.values()) != len(SITES):
        raise ValueError("a site row has no status or more than one")
    return out


def to_be_scored() -> tuple[Site, ...]:
    """The rows the closing work must give a verdict for: every OCCUPIED row, no others."""
    validate()
    return tuple(s for s in SITES if s.status == OCCUPIED)


def by_barrier() -> dict:
    validate()
    out: dict[str, list[str]] = {b: [] for b in BARRIERS}
    for s in SITES:
        out[s.barrier].append(f"{s.key} [{s.status}]")
    return out


def table() -> list[dict]:
    """The site table as rows, for the record and the page."""
    validate()
    rows = []
    for s in SITES:
        figs = []
        for key, _about in s.figures:
            i = LEDGER._inputs[key]
            if i.kind == "count":
                figs.append(f"{i.value[0]} of {i.value[1]}")
            elif i.kind == "km":
                figs.append(f"{i.value[0]:.0%} of {i.value[1]}")
            elif i.kind == "range":
                figs.append(f"{i.value[0]:.0%} to {i.value[1]:.0%}")
        rows.append({"site": s.key, "status": s.status, "barrier": s.barrier,
                     "routes_in": s.routes_in, "figures": tuple(figs), "evidence": s.evidence,
                     "sources": s.sources})
    return rows


WHAT_THIS_TABLE_DOES_NOT_DO = (
    "It does not say any site is closed. Status is about whether the disease is THERE; the "
    "verdict (closed, partial, open) is computed by the closing work for every OCCUPIED row and "
    "for no other.",
    "Its frequencies come from necropsy series, which over-represent dogs that died of the "
    "tumour, and from cohorts that were mostly intact. They weight the sites; they are not the "
    "chance that an operable, neutered dog has a deposit there.",
    "Four rows rest on a single dog each (pleural space, joint lining, intestine, uterus). They "
    "are scored anyway: one documented case is enough to make a site real.",
    "Two frequencies for the brain were read through another paper's quotation. They weight the "
    "row; the row's existence rests on first-hand case reports.",
)
