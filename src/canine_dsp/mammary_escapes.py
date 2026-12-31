"""EVERY WAY THE DISEASE GETS PAST A TREATMENT, listed before any treatment was chosen.

Three kinds of failure, and they are not interchangeable:

  a CELL survives         the tumour cell is still there after the treatment. Either it was
                          somewhere the operation did not remove (SEEDING), the treatment never
                          reached it (ACCESS), it had a way to survive a drug (INSIDE THE CELL), or
                          it hid from the immune system (IMMUNE).
  the DOG dies            the cells are being killed and the dog dies anyway, because a small
                          deposit in the wrong place causes a fracture, a seizure, a flooded chest
                          or a clotting failure. A model whose every term is a cell count has no
                          place to put these, which is how another line found that 83% of dogs
                          with a bone deposit die of an event its ledger could not represent.
  the PROGRAMME fails     nothing escaped, and the programme still did not deliver: the dose had
                          to be cut, the dog died of something else, the harm landed on dogs
                          surgery had already cured, or the dog was staged wrongly.

HOW THE LIST WAS BUILT, AND CHECKED. The first list was written from the disease: the literature on
where it recurs, what its cells carry, and what dogs with it die of. Then a second list was written
without looking at the first, from general cancer biology (the hallmark framework), the
pharmacology of resistance, and a clinical walk through how a treated dog can still be lost. Every
item of the second list has to map to a route of the first, or be recorded as not a route with a
reason, and every route has to be reached from the second list. The second list found thirteen
routes the first had missed, most of them ways the DOG is lost or the PROGRAMME fails rather than
ways a cell survives; they are marked `found_by_second_enumeration` and named in
`WHAT_THE_SECOND_ENUMERATION_FOUND`. The first list was a list of tumour biology, and that is the
general lesson: a list written from the tumour does not contain the operation, the patient's age,
or the decision that ends a dog's life.

WHAT "BASIS" MEANS. It grades the evidence that the route EXISTS in this disease, nothing else.
  SHOWN IN DOGS         counted or documented in dogs with this disease; the source is cited.
  SHOWN IN CANINE CELLS shown in canine mammary carcinoma cells in culture.
  EXPECTED              carried over from human breast cancer or from how the drug class works.
                        Canine papers may exist and are listed where a search found them; they
                        have not been read for this record, so nothing is claimed from them.
An EXPECTED route is still a route. An escape list is the one place where including something that
turns out not to matter costs only work, and leaving out something real costs the verdict.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_dsp import mammary_inputs  # noqa: F401  (loads the ledger)
from canine_dsp import mammary_sites as st
from canine_dsp.mammary_evidence import (
    INFLAMMATORY, LEDGER, METASTATIC, THIS_DISEASE, UnknownName, source,
)

_ME = "mammary_escapes"

CELL = "a CELL survives"
DOG = "the DOG dies"
PROGRAMME = "the PROGRAMME fails"
KINDS = (CELL, DOG, PROGRAMME)

SEEDING = "seeding: cells the operation did not remove"
ACCESS = "access: the treatment does not reach the cell"
INSIDE = "inside the cell: the cell survives the drug"
IMMUNE = "immune: the cell hides from or disarms the immune system"
EVENT = "event: a small deposit kills by where it is"
DELIVERY = "delivery: the programme does not deliver what it was scored for"
FAMILIES = {CELL: (SEEDING, ACCESS, INSIDE, IMMUNE), DOG: (EVENT,), PROGRAMME: (DELIVERY,)}

SHOWN_IN_DOGS = "SHOWN IN DOGS"
SHOWN_IN_CELLS = "SHOWN IN CANINE CELLS"
EXPECTED = "EXPECTED"
BASES = (SHOWN_IN_DOGS, SHOWN_IN_CELLS, EXPECTED)

# The classes a treatment can belong to (CLAUDE.md rule 9's candidate universe). A route names
# the classes it defeats; the catalogue of the closing work assigns every agent to one class,
# and an agent is credited against a route that defeats its class only if it says, by name and
# with a reason, why it is the exception.
SURGERY = "surgery"
RADIATION = "radiation"
CYTOTOXIC = "cytotoxic chemotherapy"
HORMONE = "hormone therapy"
TARGETED = "targeted small molecule"
ANTIBODY = "antibody or antibody-drug conjugate"
ENGAGER = "bispecific T-cell engager"
CELL_THERAPY = "cell therapy"
TRANSPLANT = "stem-cell or marrow transplant"
VACCINE = "vaccine or other active immunotherapy"
CHECKPOINT = "checkpoint or cytokine agent"
# A CLASS OF ITS OWN, added after the pairing audit. An agent that releases a MACROPHAGE to eat the
# cell was sitting in the checkpoint class, and a class is what decides which escapes defeat an
# agent -- so it inherited the defeats written for a T-cell-directed drug and was being stopped by
# the two escapes that remove what a T CELL reads, which its effector does not read. Its own record
# said it was exempt from exactly those, and the exemption field is inert at scoring, so the code
# won and contradicted the record. Separating the class is what makes the mechanism decide.
INNATE_PHAGOCYTOSIS = "innate phagocytosis (do-not-eat-me blockade)"
VIRUS = "oncolytic virus"
ANTIANGIOGENIC = "anti-angiogenic or COX-2 inhibitor"
BONE_AGENT = "bone-directed agent"
LOCAL_DELIVERY = "local or regional delivery"
#: THE SEVENTEENTH CLASS. A metabolic agent was filed under `targeted small molecule`, which was
#: conservative -- it inherited that class's defeats, including every growth-signal bypass -- but it
#: is the wrong frame, and the distinction came from a sibling line that had already enumerated it.
#:
#: A METABOLIC DEPENDENCY is a dependency on a SUBSTRATE THE CELL CANNOT MAKE FOR ITSELF. That is
#: categorically unlike a signalling target, because the treatment NEVER HAS TO ARRIVE: depleting the
#: substrate in plasma starves the cell wherever it is, so no barrier and no efflux pump defeats it.
#: Its escape is re-expression of the missing enzyme, the canonical case being ASS1 whose silencing
#: is by CpG island methylation and therefore reversible.
#:
#: METABOLIC REWIRING is a different thing wearing the same word. A pyruvate dehydrogenase kinase
#: inhibitor does not exploit anything the cell cannot make; it pushes flux from glycolysis back into
#: the mitochondrion. The drug must arrive, and the escape is the reverse shift rather than an enzyme
#: coming back. So it inherits NEITHER the growth-signal bypasses of a targeted agent NOR the
#: dependency class's ASS1 route, and giving it its own row is what stops it borrowing either.
METABOLIC_DEPENDENCY = "metabolic dependency (a substrate the cell cannot make)"
METABOLIC_REWIRING = "metabolic rewiring (flux pushed, not a dependency exploited)"
CLASSES = (SURGERY, RADIATION, CYTOTOXIC, HORMONE, TARGETED, ANTIBODY, ENGAGER, CELL_THERAPY,
           TRANSPLANT, VACCINE, CHECKPOINT, INNATE_PHAGOCYTOSIS, VIRUS, ANTIANGIOGENIC,
           BONE_AGENT, LOCAL_DELIVERY, METABOLIC_DEPENDENCY, METABOLIC_REWIRING)
SYSTEMIC_DRUGS = (CYTOTOXIC, HORMONE, TARGETED, ANTIBODY, ENGAGER, CELL_THERAPY, VACCINE,
                  CHECKPOINT, VIRUS, ANTIANGIOGENIC, METABOLIC_DEPENDENCY, METABOLIC_REWIRING)
IMMUNE_CLASSES = (ENGAGER, CELL_THERAPY, VACCINE, CHECKPOINT)

ALL_OCCUPIED = ("every occupied site",)


@dataclass(frozen=True)
class Route:
    key: str
    name: str
    kind: str
    family: str
    plainly: str
    basis: str
    sites: tuple[str, ...]                 # site keys, or ALL_OCCUPIED
    defeats: tuple[str, ...] = ()          # treatment classes this route defeats
    sources: tuple[str, ...] = ()
    figures: tuple[tuple[str, str], ...] = ()
    direction: str = ""                    # required when basis is EXPECTED
    unread_canine_records: tuple[str, ...] = ()   # PubMed ids a search found; not read
    found_by_second_enumeration: bool = False
    # Set when the route came from the THIRD enumeration -- the audit against the ways a cell can
    # be killed -- rather than from the literature or the blind re-derivation. Such a route is not
    # expected to appear in the second list, and the validator accepts it on that ground alone, so
    # that a frame is never retro-fitted to make the lists agree.
    found_by_effector_audit: bool = False
    note: str = ""


_NODE_SITES = tuple(s.key for s in st.SITES if s.barrier == st.NODE)
_BARRIER_SITES = tuple(s.key for s in st.SITES if s.status == st.OCCUPIED and s.barrier in (
    st.FIELD, st.LYMPH_VESSEL, st.CAVITY, st.BONE_MINERAL, st.BLOOD_BRAIN, st.BLOOD_CSF))
_DISTANT_SITES = tuple(s.key for s in st.SITES if s.status == st.OCCUPIED and s.key not in (
    "operated field", "remaining glands, same side", "glands of the other side",
    "skin lymph vessels over the chain", *_NODE_SITES))

ROUTES: tuple[Route, ...] = (
    # =========================================================================== A. SEEDING
    Route("A1", "cells left at the cut edge", CELL, SEEDING,
          "the operation does not get all of it. Recurrence where the tumour was removed in 76 of "
          "350 dogs; a dirty margin cut median survival from 992 to 324 days.",
          SHOWN_IN_DOGS, ("operated field",), (SURGERY,),
          ("nguyen2018", "kim2024", "hornfeldt2023"),
          (("local.recurrence_at_the_operated_site", THIS_DISEASE),)),
    Route("A2", "a new tumour in the glands that remain", CELL, SEEDING,
          "not the old tumour coming back but a new one, from tissue with the same history. 57 "
          "of 99 bitches after partial removal; 56 of 350 within two years in the invasive "
          "cohort. A drug that cleared every cell of the first tumour does nothing about this.",
          SHOWN_IN_DOGS, ("remaining glands, same side", "glands of the other side"),
          SYSTEMIC_DRUGS + (RADIATION,),
          ("stratmann2008", "nguyen2018", "kristiansen2013", "benjamin1999"),
          (("local.new_tumour_in_the_same_chain_after_partial_removal", THIS_DISEASE),
           ("local.new_primary_tumour", THIS_DISEASE))),
    Route("A3", "cells already in a node nobody examined", CELL, SEEDING,
          "the draining node was never examined in 236 of 350 operated dogs. When nodes are "
          "taken and stained, 57 of 90 hold tumour cells, and even isolated cells shortened "
          "survival. Three of the six node rows are inside the chest, the abdomen or the back of "
          "the knee and are never reached by a mammary operation.",
          SHOWN_IN_DOGS, _NODE_SITES, (SURGERY,),
          ("nguyen2018", "dearaujo2015", "patsikas2006", "soultani2017"),
          (("node.not_sampled", THIS_DISEASE), ("node.positive_with_fine_sectioning", THIS_DISEASE),
           ("node.positive_when_examined", THIS_DISEASE))),
    Route("A4", "cells in the skin's lymph vessels: inflammatory recurrence", CELL, SEEDING,
          "tumour cells left inside the lymph vessels of the skin grow along them, and the "
          "disease returns as the inflammatory form in the operated field. 17 of 43 inflammatory "
          "cases arose after an earlier operation. Once established it behaves as the "
          "out-of-scope form does: no further surgery, weeks of survival.",
          SHOWN_IN_DOGS, ("skin lymph vessels over the chain", "vagina", "urinary bladder"),
          (SURGERY,), ("marconato2009", "perezalenza2001", "kim2011"),
          (("ic.arose_after_surgery", INFLAMMATORY),)),
    Route("A5", "microscopic deposits already in distant organs at surgery", CELL, SEEDING,
          "the reason dogs die after a complete operation. 68% of stage IIIB dogs die of the "
          "cancer within a year of surgery alone, so the deposits were there on the day. Tumour "
          "cells are inside vessels in 171 of 350 invasive carcinomas.",
          SHOWN_IN_DOGS, _DISTANT_SITES, (SURGERY, RADIATION, LOCAL_DELIVERY),
          ("chocteau2019", "nguyen2018", "oliveirafilho2010"),
          (("nh.cancer_death_1y.IIIB", THIS_DISEASE), ("esc.vascular_invasion", THIS_DISEASE),
           ("occ.any_distant_site_at_necropsy", THIS_DISEASE))),
    Route("A6", "cells shed into the blood by the operation itself", CELL, SEEDING,
          "handling a tumour releases cells into its veins. One randomised trial in dogs gave a "
          "drug aimed at exactly this around surgery and found no difference; that is evidence "
          "about the drug, not that the route is absent.",
          EXPECTED, ("blood", "lung"), (SURGERY,), ("sorenmo2020",),
          direction="from human surgery and from mice; the size in dogs is unknown, so it is "
                    "swept from zero"),
    Route("A7", "the operation wakes what was asleep", CELL, SEEDING,
          "wound healing releases growth and vessel-forming signals, and anaesthesia and surgical "
          "stress suppress immunity for days. In women this is the leading explanation for the "
          "early peak of relapse after breast surgery.",
          EXPECTED, _DISTANT_SITES, (SURGERY,),
          direction="from human breast cancer relapse timing; no canine measurement; swept from "
                    "zero",
          found_by_second_enumeration=True),
    Route("A8", "dormant cells that wake late", CELL, SEEDING,
          "single cells or tiny clusters that are not dividing sit in marrow or around small "
          "vessels and resume growth months or years later. Deaths from the cancer continue out "
          "to 56 months after surgery, and tumour cells were in the marrow of 11 of 14 dogs with "
          "metastatic disease. A cell that is not dividing is untouched by any drug that kills "
          "dividing cells, however well the drug reaches it.",
          SHOWN_IN_DOGS, ("bone marrow", "lung", "liver", "bone", "brain substance"),
          (CYTOTOXIC, RADIATION), ("nguyen2018", "marconato2019", "chocteau2019"),
          (("occ.marrow_cells_in_metastatic_dogs", METASTATIC),)),
    Route("A9", "one surviving deposit re-seeds the rest", CELL, SEEDING,
          "a deposit that survives at any one site sheds cells that re-seed sites the treatment "
          "had cleared, including the operated field. This is why the verdict is a conjunction: "
          "every site has to close together.",
          EXPECTED, ALL_OCCUPIED, (SURGERY, RADIATION, LOCAL_DELIVERY),
          direction="from mouse and human studies of tumour self-seeding; it can only add "
                    "seeding, so leaving it in is the conservative choice",
          found_by_second_enumeration=True),
    # =========================================================================== S. ACCESS
    Route("S1", "the treatment does not reach the site", CELL, ACCESS,
          "the cell is behind a barrier, inside a lymph vessel, in a cavity with no blood supply, "
          "walled in by bone, or in a scar. The drug is in the dog and not at the cell. Scored "
          "separately at each such site, with that site's own access figure.",
          SHOWN_IN_DOGS, _BARRIER_SITES, SYSTEMIC_DRUGS,
          ("kim2011", "behlingkelly2010", "nakagawa2006", "agnoli2023"),
          (("occ.brain_fidler", THIS_DISEASE),
           ("occ.brain_noninflammatory_clemente", THIS_DISEASE)),
          note="the brain and its linings are occupied in this disease, so this is not a "
               "theoretical sanctuary"),
    # =========================================================================== B. INSIDE THE CELL
    Route("B1", "the cell pumps the drug back out", CELL, INSIDE,
          "37 of 50 carcinomas that had never seen chemotherapy already carried at least one of "
          "the two export pumps. So this is there on day one, not acquired later.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (CYTOTOXIC, TARGETED), ("levi2021",),
          (("esc.any_efflux_pump", THIS_DISEASE), ("esc.p_glycoprotein", THIS_DISEASE),
           ("esc.bcrp", THIS_DISEASE))),
    Route("B2", "the cell neutralises the drug inside itself", CELL, INSIDE,
          "glutathione and detoxifying enzymes inactivate platinum drugs and cyclophosphamide "
          "before they reach DNA.",
          EXPECTED, ALL_OCCUPIED, (CYTOTOXIC,),
          direction="a general property of carcinoma cells; unknown frequency in dogs, swept",
          unread_canine_records=("24686389", "25807360"),
          found_by_second_enumeration=True),
    Route("B3", "stem-like and slow-cycling cells", CELL, INSIDE,
          "a small fraction of cells, about 1% in a canine mammary carcinoma line, that survive "
          "doxorubicin and radiation and can regrow the tumour. The same cells make up the "
          "drug-tolerant survivors that appear under any sustained treatment.",
          SHOWN_IN_CELLS, ALL_OCCUPIED, (CYTOTOXIC, RADIATION, TARGETED), ("pang2011",)),
    Route("B4", "shape-shifting: cells that detach, survive alone and build their own channels",
          CELL, INSIDE,
          "cells switch to a mobile, mesenchymal state in which they survive without attachment "
          "and resist drugs. A basal-like subtype with this programme switched on, and a worse "
          "prognosis, is a defined group among 191 sequenced canine tumours. Tumour cells also "
          "form their own blood channels without vessel cells, in 1 of 20 advanced "
          "non-inflammatory tumours and 7 of 21 inflammatory ones.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (CYTOTOXIC, ANTIANGIOGENIC),
          ("kim2020", "clemente2010b", "pang2011"),
          (("esc.own_blood_channels_noninflammatory", THIS_DISEASE),
           ("esc.own_blood_channels_inflammatory", INFLAMMATORY))),
    Route("B5", "the tumour never needed hormones", CELL, INSIDE,
          "267 of 350 invasive carcinomas carry neither hormone receptor, and a tumour that arose "
          "years after a spay grew without ovarian hormones. There is nothing for an anti-hormone "
          "treatment to take away.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (HORMONE,), ("nguyen2018", "sorenmo2000", "rutteman1992"),
          (("esc.hormone_receptor_negative", THIS_DISEASE),
           ("esc.oestrogen_receptor_positive", THIS_DISEASE))),
    Route("B6", "the drug's target is missing in most dogs", CELL, INSIDE,
          "a targeted drug helps only the dogs whose tumour carries the target. Strong HER2 "
          "staining: 0 of 350. PIK3CA mutation: 18 of 62 in one series, 43% of 191 in another. "
          "A treatment that covers a third of dogs cannot carry a closure that has to hold for "
          "all of them.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (TARGETED, ANTIBODY, ENGAGER, CELL_THERAPY),
          ("nguyen2018", "lee2019", "kim2020"),
          (("esc.her2_strongly_positive", THIS_DISEASE), ("esc.pik3ca_hotspot", THIS_DISEASE),
           ("esc.pik3ca_any_mutation", THIS_DISEASE))),
    Route("B7", "the target is lost, or the cell routes around it", CELL, INSIDE,
          "under a targeted drug the tumour sheds the target or switches to a parallel growth "
          "pathway. 62% of canine tumours already have some alteration in the PI3K-Akt pathway, "
          "which is the usual bypass.",
          EXPECTED, ALL_OCCUPIED, (TARGETED, ANTIBODY, ENGAGER, CELL_THERAPY), ("kim2020",),
          (("esc.pi3k_akt_pathway_altered", THIS_DISEASE),),
          direction="the pathway alteration is counted in dogs; that it acts as a bypass under "
                    "treatment is carried from human breast cancer"),
    Route("B8", "the brakes on cell division are gone", CELL, INSIDE,
          "loss of the p16 and RB checkpoint lets cells divide through signals that should stop "
          "them, and makes drugs that work by restoring that brake useless.",
          EXPECTED, ALL_OCCUPIED, (TARGETED, HORMONE),
          direction="from human breast cancer; canine records exist and are unread",
          unread_canine_records=("18836773", "29056711", "31375107", "28927257"),
          found_by_second_enumeration=True),
    Route("B9", "damaged DNA gets repaired, or the damage alarm is broken", CELL, INSIDE,
          "cells with strong DNA repair shrug off platinum drugs and radiation; cells with a "
          "broken p53 alarm do not kill themselves when damaged. The reverse also matters and is "
          "an opening, not an escape: 7 of 15 malignant canine tumours carried a BRCA1 promoter "
          "deletion with reduced BRCA1, which should make those tumours MORE sensitive to "
          "platinum.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (CYTOTOXIC, RADIATION), ("qiu2015",),
          (("esc.brca1_promoter_deletion", THIS_DISEASE),),
          unread_canine_records=("26202431", "15028887", "32005245", "34328705")),
    Route("B10", "the cell refuses to die", CELL, INSIDE,
          "high levels of survival proteins raise the threshold for self-destruction, so a dose "
          "that damages the cell does not kill it.",
          EXPECTED, ALL_OCCUPIED, (CYTOTOXIC, TARGETED, RADIATION),
          direction="a general property of carcinomas; canine records exist and are unread",
          unread_canine_records=("25975851", "32970284", "22326935")),
    Route("B11", "low oxygen, new vessels and inflammation keep cells alive", CELL, INSIDE,
          "every one of 46 carcinomas stained for COX-2, more COX-2 went with more vessels, and "
          "both went with shorter survival. Poorly oxygenated tumour resists radiation and many "
          "drugs. This applies to a deposit large enough to need its own vessels, not to single "
          "cells.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (RADIATION, CYTOTOXIC), ("lavalle2009",),
          (("esc.cox2_positive", THIS_DISEASE),)),
    Route("B12", "the cell changes what it feeds on", CELL, INSIDE,
          "tumour cells switch fuel when one supply is cut. Searched for this disease in dogs "
          "and nothing specific found, so it is carried as an unknown to be swept rather than "
          "assumed away.",
          EXPECTED, ALL_OCCUPIED, (TARGETED,),
          direction="from general cancer biology; it can only defeat a metabolic treatment, and "
                    "none is yet in the catalogue"),
    Route("B13", "several clones, several tumours, not one target", CELL, INSIDE,
          "a dog usually has more than one mammary tumour and they differ; within one tumour "
          "receptor and target expression is patchy. Whatever one biopsy shows is not true of "
          "every cell, so any treatment chosen from a test result covers part of the disease.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (TARGETED, ANTIBODY, HORMONE, ENGAGER, CELL_THERAPY),
          ("benjamin1999", "bae2024", "nguyen2018")),
    # =========================================================================== C. IMMUNE
    Route("C1", "the tumour switches T cells off", CELL, IMMUNE,
          "PD-L1 is expressed in canine mammary carcinomas, more in grade 3 tumours and in the "
          "basal type, and unevenly.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (VACCINE, ENGAGER, CELL_THERAPY), ("bae2024",)),
    Route("C2", "regulatory T cells stand guard", CELL, IMMUNE,
          "37 of 39 carcinomas were infiltrated by regulatory T cells, more so in grade III "
          "tumours, with lymphatic invasion, and in dogs that died.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (VACCINE, ENGAGER, CELL_THERAPY, CHECKPOINT),
          ("parisi2023",), (("esc.regulatory_t_cells_present", THIS_DISEASE),)),
    Route("C3", "macrophages and other suppressor cells protect the tumour", CELL, IMMUNE,
          "more macrophages in and around the tumour went with higher grade and lymphatic "
          "invasion.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (VACCINE, ENGAGER, CELL_THERAPY, CHECKPOINT),
          ("lim2015",)),
    Route("C4", "the cell stops showing its identity", CELL, IMMUNE,
          "T cells recognise a tumour cell by fragments displayed on its surface. A cell that "
          "stops displaying them is invisible to any T-cell treatment, whatever the dose.",
          EXPECTED, ALL_OCCUPIED, (VACCINE, ENGAGER, CELL_THERAPY, CHECKPOINT),
          direction="from human cancers under immunotherapy; canine records exist and are unread",
          unread_canine_records=("35305714", "31921690")),
    Route("C5", "too little that looks foreign", CELL, IMMUNE,
          "a tumour with few mutations offers few targets a vaccine or a checkpoint drug can use.",
          EXPECTED, ALL_OCCUPIED, (VACCINE, CHECKPOINT), ("kim2020",),
          direction="canine tumours in general carry fewer mutations than human ones; the count "
                    "for this disease was not extracted, so the route is carried and swept",
          unread_canine_records=("31413331", "25082814", "35932380", "31105876")),
    Route("C6", "T cells cannot get in", CELL, IMMUNE,
          "dense scar-like tissue around a deposit, or the absence of homing signals, keeps T "
          "cells at the edge.",
          EXPECTED, ALL_OCCUPIED, IMMUNE_CLASSES,
          direction="from human breast cancer; applies to established deposits more than to "
                    "single cells",
          found_by_second_enumeration=True),
    Route("C7", "the cell tells the macrophage not to eat it", CELL, IMMUNE,
          "a surface protein, CD47, is read by the macrophage as a do-not-eat-me signal. The "
          "macrophage can be present, activated and touching the cell and still not swallow it. "
          "This is the escape that the general 'macrophages here are suppressive' route does not "
          "describe: the suppression is on the tumour's surface, not in the macrophage.",
          EXPECTED, ALL_OCCUPIED, ("antibody or antibody-drug conjugate",
                                   "vaccine or other active immunotherapy",
                                   "checkpoint or cytokine agent"),
          ("weiskopf2016", "lee2025cd47"),
          direction="The axis is conserved in the dog and functional: canine CD47 was antagonised "
                    "by engineered SIRP-alpha variants and canine cancer cells were then "
                    "phagocytosed in vitro. WHAT IS NOT MEASURED is CD47 on the surface of THIS "
                    "tumour. The one canine mammary measurement that exists is CD47 on the "
                    "CIRCULATING MONOCYTES of tumour-bearing dogs, which is a different cell "
                    "making a different claim -- a monocyte displaying CD47 is not a tumour cell "
                    "hiding behind it. Carried as EXPECTED on the conserved mechanism, with the "
                    "prevalence on this tumour named as unmeasured rather than assumed.",
          note="Found by the third enumeration, against the ways a cell can be killed, after the "
               "effector audit named CD47 as the proxy to search for macrophage phagocytosis. "
               "Searching the proxy is what produced it; searching the concept had produced "
               "nothing for two enumerations.",
          found_by_effector_audit=True),
    # =========================================================================== E. THE DOG DIES
    Route("E1", "a bone deposit breaks, hurts or paralyses", DOG, EVENT,
          "of dogs with a bone deposit from a solid cancer, 83% died of a fracture, pain or "
          "paralysis rather than of tumour burden, a median 30 days after it was found. A "
          "deposit in a neck vertebra compressed the cord and paralysed a spayed Toy Poodle.",
          SHOWN_IN_DOGS, ("bone",), (), ("agnoli2023", "nam2022", "merinogutierrez2020"),
          (("occ.death_by_skeletal_event_once_bone_is_involved", THIS_DISEASE),)),
    Route("E2", "a deposit in the brain or its linings", DOG, EVENT,
          "seizures, pressure or spread along the linings end life at a tumour volume that "
          "would be trivial elsewhere.",
          SHOWN_IN_DOGS, ("brain substance", "linings of the brain and cord, and their fluid"),
          (), ("behlingkelly2010", "kim2011"),
          found_by_second_enumeration=True),
    Route("E3", "fluid in the chest", DOG, EVENT,
          "a thin layer of tumour on the chest lining pours out fluid and the dog cannot "
          "breathe, long before the cell count would kill.",
          SHOWN_IN_DOGS, ("pleural space", "lung"), (), ("nakagawa2006",)),
    Route("E4", "clotting failure", DOG, EVENT,
          "tumour cells in the blood trigger clotting throughout the body. A clotting disorder "
          "was present in 6 of 29 dogs tested with the inflammatory form.",
          SHOWN_IN_DOGS, ("blood",), (), ("marconato2009",),
          (("ic.clotting_disorder", INFLAMMATORY),),
          note="measured in the inflammatory form; for the covered case it is reached through "
               "inflammatory recurrence (A4) or heavy blood-borne spread"),
    Route("E5", "a small deposit in an organ the dog cannot do without", DOG, EVENT,
          "deposits in both adrenal glands caused fatal adrenal failure four days after one "
          "dog's mammary operation. The heart holds deposits in 14 of 64 dogs with distant "
          "spread.",
          SHOWN_IN_DOGS, ("adrenal gland", "heart"), (),
          ("merinogutierrez2020", "oliveirafilho2010"), (("occ.heart", THIS_DISEASE),),
          found_by_second_enumeration=True),
    Route("E6", "local misery ends life", DOG, EVENT,
          "in dogs the end is usually a decision made on suffering. An ulcerated, painful "
          "recurrence or a leg swollen by blocked lymph ends life with no distant disease at "
          "all. 95 of 132 necropsied dogs died or were put down because of the tumour.",
          SHOWN_IN_DOGS, ("operated field", "skin lymph vessels over the chain",
                          "remaining glands, same side"), (),
          ("oliveirafilho2010", "perezalenza2001"),
          (("occ.died_of_the_tumour_at_necropsy", THIS_DISEASE),),
          found_by_second_enumeration=True),
    # =========================================================================== P. THE PROGRAMME
    Route("P1", "side effects force the dose down or the course short", PROGRAMME, DELIVERY,
          "the hard gate. A programme that closes every route on paper and cannot be given in "
          "full has closed nothing.",
          EXPECTED, ALL_OCCUPIED,
          direction="true of every treatment; scored by the whole-course toxicity gate"),
    Route("P2", "the dog dies of something else first", PROGRAMME, DELIVERY,
          "she is about eleven. Of 352 deaths, 73 were unrelated to the tumour and 87 had no "
          "known cause. A treatment whose benefit arrives in year three is paid for by dogs who "
          "do not reach it.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (), ("chocteau2019",),
          (("nh.cause_of_death_unrelated", THIS_DISEASE),
           ("nh.cause_of_death_unknown", THIS_DISEASE))),
    Route("P3", "a second, unrelated cancer", PROGRAMME, DELIVERY,
          "38% of dogs with low oestrogen developed a cancer outside the mammary gland, against "
          "15% with high oestrogen. A long-spayed dog is at the low end.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (), ("sorenmo2019",),
          (("prog.second_unrelated_cancer_low_oestrogen", THIS_DISEASE),)),
    Route("P4", "the operation itself", PROGRAMME, DELIVERY,
          "death under anaesthesia, or a wound that breaks down and delays everything after it. "
          "No deaths in 95 operations in one series; wound infection in 12.",
          SHOWN_IN_DOGS, ("operated field",), (), ("kim2024",),
          (("prog.death_at_the_operation", THIS_DISEASE),
           ("prog.wound_infection", THIS_DISEASE)),
          found_by_second_enumeration=True),
    Route("P5", "the harm lands on dogs surgery had already cured", PROGRAMME, DELIVERY,
          "in stage I, 86% of dogs do not die of the cancer in the first year after surgery "
          "alone. Every side effect of an added treatment is paid by all of them; only the "
          "other 14% can gain. This is what the net-survival gate exists to catch.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (), ("chocteau2019",),
          (("nh.cancer_death_1y.I", THIS_DISEASE), ("nh.cancer_death_1y.0", THIS_DISEASE)),
          found_by_second_enumeration=True),
    Route("P6", "the dog is in the wrong stratum", PROGRAMME, DELIVERY,
          "stage decides how much treatment is justified, and stage rests on a node that was not "
          "examined in two dogs out of three and on whether the pathologist saw cells in a "
          "vessel. A dog treated as low-risk who is not gets too little; the reverse gets harm "
          "for nothing.",
          SHOWN_IN_DOGS, ALL_OCCUPIED, (), ("nguyen2018", "soultani2017", "dearaujo2015"),
          (("node.not_sampled", THIS_DISEASE),),
          found_by_second_enumeration=True),
    Route("P7", "an old immune system answers a vaccine weakly", PROGRAMME, DELIVERY,
          "the thymus has shrunk by eleven years of age and the pool of fresh T cells is small, "
          "so any treatment that works by raising a new immune response starts from less.",
          EXPECTED, ALL_OCCUPIED, (VACCINE, CHECKPOINT),
          direction="from ageing immunology in dogs and people; lowers the effect of immune "
                    "treatments, so it is carried as a discount on them",
          found_by_second_enumeration=True),
    Route("P8", "treatments that undo each other", PROGRAMME, DELIVERY,
          "marrow-suppressing chemotherapy given alongside a vaccine removes the cells the "
          "vaccine needs; steroids given for side effects blunt immune treatments; two drugs "
          "cleared by the kidney raise each other's harm.",
          EXPECTED, ALL_OCCUPIED, (VACCINE, CELL_THERAPY, CHECKPOINT, ENGAGER),
          direction="a property of combinations; scored by sequencing rules and by drawing "
                    "shared organs together",
          found_by_second_enumeration=True),
    # ------------------------------------------------- the seventeenth class's own escapes
    # A metabolic agent was filed under `targeted small molecule` until now, which meant it
    # inherited every growth-signal bypass and had no escape of its own. These two routes are the
    # class's own, and they are deliberately NOT shared: a dependency and a rewiring are different
    # mechanisms with different ways out, and giving them one row would let either borrow the
    # other's defence.
    Route("C8", "the missing enzyme comes back", CELL, INSIDE,
          "an agent that starves the cell of a substrate it cannot make works only while the cell "
          "still cannot make it. Argininosuccinate synthetase is silenced by methylation of a CpG "
          "island, which is reversible, and restoring it is the measured route out of arginine "
          "starvation in breast cancer lines.",
          SHOWN_IN_CELLS, ALL_OCCUPIED, (METABOLIC_DEPENDENCY,),
          sources=("chu2021", "qiu2014"),
          direction="measured in human breast cancer lines selected for resistance; transfers to "
                    "this disease as a MECHANISM, the enzyme and its silencing being the same, "
                    "and carries no rate",
          found_by_effector_audit="metabolic deprivation"),
    Route("C9", "resistance to substrate starvation that does not need the enzyme back", CELL,
          INSIDE,
          "the same screens found a second, independent way out: activation of the TREM1/CCL2 "
          "axis through AKT, mTOR and STAT3 confers full resistance WITHOUT the enzyme being "
          "restored, and over-expressing the enzyme alone gave only moderate resistance. So the "
          "class has two exits and closing the obvious one does not close the class.",
          SHOWN_IN_CELLS, ALL_OCCUPIED, (METABOLIC_DEPENDENCY,),
          sources=("chu2021",),
          direction="genome-wide CRISPR/Cas9 knockout screening plus RNA-seq in MDA-MB-231 and "
                    "BT-549 breast lines; it is the stronger of the two resistance factors and is "
                    "the reason a single enzyme-reversal row would have understated this class",
          found_by_effector_audit="metabolic deprivation"),
    Route("C10", "the flux shifts back", CELL, INSIDE,
          "a pyruvate dehydrogenase kinase inhibitor does not exploit anything the cell cannot "
          "make; it pushes flux out of glycolysis and into the mitochondrion. The way out is the "
          "reverse shift, which needs no enzyme restored and no new mutation, and the drug must "
          "still arrive to have any effect at all.",
          EXPECTED, ALL_OCCUPIED, (METABOLIC_REWIRING,),
          direction="asserted from the mechanism rather than measured: no selected-resistance "
                    "experiment for this agent in this disease exists in any species. It is kept "
                    "EXPECTED rather than shown, and it inherits NEITHER the growth-signal "
                    "bypasses of a targeted agent NOR C8 and C9, which belong to a dependency"),
    # NOT claimed as an effector-audit finding. The audit's effector is METABOLIC DEPRIVATION,
    # which is the dependency mechanism; rewiring is a different thing and this route came from
    # drawing that distinction, not from the audit. Claiming the audit would have retro-fitted a
    # frame to make two lists agree, which the validator exists to refuse.
)

ROUTES_BY_KEY = {r.key: r for r in ROUTES}

NAMED_AND_OUTSIDE_THE_MODEL = (
    {"what": "the owner stops treatment, or cannot afford it",
     "why_outside": "not biology; it changes whether a programme is given, not whether it works"},
)


def route(key: str) -> Route:
    try:
        return ROUTES_BY_KEY[key]
    except KeyError:
        raise UnknownName(f"no escape route named {key!r}") from None


# =================================================================================================
# THE INDEPENDENT SECOND ENUMERATION. Written from general frameworks, then mapped onto the first.
# =================================================================================================
@dataclass(frozen=True)
class SecondListItem:
    frame: str
    item: str
    maps_to: tuple[str, ...]      # route keys; empty means "not a route", and then why_not is set
    note: str = ""
    why_not: str = ""


SECOND_ENUMERATION: tuple[SecondListItem, ...] = (
    # ---- hallmarks of cancer (the 2022 list of fourteen)
    SecondListItem("hallmark", "sustaining growth signals", ("B5", "B6", "B7")),
    SecondListItem("hallmark", "evading growth suppressors", ("B8",)),
    SecondListItem("hallmark", "resisting cell death", ("B10",)),
    SecondListItem("hallmark", "replicative immortality (telomerase)", (),
                   why_not="it is how a clone persists, not how it survives a treatment. It "
                           "matters twice elsewhere: it is what makes late relapse (A8) possible, "
                           "and telomerase is a vaccine target for the catalogue."),
    SecondListItem("hallmark", "inducing or accessing blood vessels", ("B11", "B4")),
    SecondListItem("hallmark", "invasion and metastasis", ("A3", "A4", "A5", "A6", "B4")),
    SecondListItem("hallmark", "reprogramming metabolism", ("B12", "C10"),
                   "B12 is the tumour's own reprogramming as a way past a treatment; C10 is the "
                   "escape from a treatment that ATTACKS metabolism by pushing flux, added with "
                   "the metabolic classes. C8 and C9 are deliberately NOT listed here even though "
                   "they are metabolic: they were found by the EFFECTOR AUDIT, and the validator "
                   "refuses a third-enumeration route that has been retro-fitted into the second "
                   "list, because that would make the two lists agree by editing one of them. "
                   "C10 belongs here because it came from drawing the dependency/rewiring "
                   "distinction rather than from the audit."),
    SecondListItem("hallmark", "avoiding immune destruction", ("C1", "C2", "C3", "C4", "C5",
                                                               "C6")),
    SecondListItem("hallmark", "genome instability and mutation", ("B9", "B13")),
    SecondListItem("hallmark", "tumour-promoting inflammation", ("B11", "C3", "A4", "A7"),
                   "the wound-healing half of this is A7"),
    SecondListItem("hallmark", "phenotypic plasticity", ("B3", "B4")),
    SecondListItem("hallmark", "non-mutational epigenetic reprogramming", ("B3",),
                   "drug-tolerant survivor cells; folded into B3 because the same treatments "
                   "are defeated and the same ones are not"),
    SecondListItem("hallmark", "senescent cells", ("A8",),
                   "cells pushed into arrest by treatment that later feed regrowth; carried "
                   "inside late relapse"),
    SecondListItem("hallmark", "the microbiome", (),
                   why_not="no evidence in any species that it is a route past adjuvant "
                           "treatment of this disease. Recorded as NOT ASSESSED, not as absent."),
    # ---- pharmacology of resistance
    SecondListItem("pharmacology", "the drug does not reach the tissue", ("S1",)),
    SecondListItem("pharmacology", "the drug is pumped out of the cell", ("B1",)),
    SecondListItem("pharmacology", "the drug is inactivated inside the cell", ("B2",)),
    SecondListItem("pharmacology", "the target is absent, altered or lost", ("B5", "B6", "B7")),
    SecondListItem("pharmacology", "a parallel pathway takes over", ("B7",)),
    SecondListItem("pharmacology", "the damage is repaired", ("B9",)),
    SecondListItem("pharmacology", "the cell is not dividing when the drug is there",
                   ("A8", "B3")),
    SecondListItem("pharmacology", "the surrounding tissue protects the cell",
                   ("B11", "C3", "C6", "A8"),
                   "physical exclusion of T cells is C6"),
    SecondListItem("pharmacology", "the dose that works cannot be given", ("P1",)),
    SecondListItem("pharmacology", "two treatments interfere", ("P8",)),
    # ---- a clinical walk: how is a treated dog still lost?
    SecondListItem("clinic", "the tumour comes back where it was cut out", ("A1",)),
    SecondListItem("clinic", "a new lump appears in another gland", ("A2",)),
    SecondListItem("clinic", "the chain becomes hot, swollen and painful", ("A4",)),
    SecondListItem("clinic", "a node enlarges", ("A3",)),
    SecondListItem("clinic", "nodules appear in the lungs", ("A5", "A6", "A7", "A8", "A9")),
    SecondListItem("clinic", "she goes lame or cannot stand", ("E1",)),
    SecondListItem("clinic", "she has a seizure", ("E2",)),
    SecondListItem("clinic", "she cannot breathe", ("E3",)),
    SecondListItem("clinic", "she bleeds or bruises", ("E4",)),
    SecondListItem("clinic", "she collapses with no visible tumour", ("E5",)),
    SecondListItem("clinic", "the wound ulcerates and she is put down", ("E6",),
                   "in dogs the end is a decision made on suffering, so local disease kills "
                   "without ever spreading"),
    SecondListItem("clinic", "she dies under anaesthesia or the wound breaks down", ("P4",)),
    SecondListItem("clinic", "the treatment makes her too ill to continue", ("P1",)),
    SecondListItem("clinic", "she dies of kidney failure or another cancer at thirteen",
                   ("P2", "P3")),
    SecondListItem("clinic", "she was treated for a risk she did not have", ("P5", "P6")),
    SecondListItem("clinic", "the vaccine does not take", ("P7", "C1", "C2", "C4", "C5")),
    SecondListItem("clinic", "the owner stops treatment", (),
                   why_not="named and outside the model: it changes whether a programme is "
                           "given, not whether it works"),
)

WHAT_THE_SECOND_ENUMERATION_FOUND = tuple(r.key for r in ROUTES if r.found_by_second_enumeration)


# =================================================================================================
# CHECKS
# =================================================================================================
def validate() -> None:
    st.validate()
    seen: set[str] = set()
    occupied = {s.key for s in st.to_be_scored()}
    for r in ROUTES:
        if r.key in seen:
            raise UnknownName(f"route {r.key!r} listed twice")
        seen.add(r.key)
        if r.kind not in KINDS:
            raise UnknownName(f"{r.key}: kind {r.kind!r} is not one of {KINDS}")
        if r.family not in FAMILIES[r.kind]:
            raise UnknownName(f"{r.key}: family {r.family!r} does not belong to kind {r.kind!r}")
        if r.basis not in BASES:
            raise UnknownName(f"{r.key}: basis {r.basis!r} is not one of {BASES}")
        if r.basis == EXPECTED and not r.direction:
            raise ValueError(f"{r.key}: an EXPECTED route must say where it is carried from and "
                             f"which way that pushes")
        if r.basis != EXPECTED and not r.sources:
            raise ValueError(f"{r.key}: basis {r.basis} with no source")
        if not r.sites:
            raise ValueError(f"{r.key}: applies at no site")
        if r.sites != ALL_OCCUPIED:
            for k in r.sites:
                if st.site(k).status != st.OCCUPIED:
                    raise ValueError(f"{r.key}: applies at {k!r}, which is not an occupied site")
        for c in r.defeats:
            if c not in CLASSES:
                raise UnknownName(f"{r.key}: defeats {c!r}, which is not a treatment class")
        if r.kind == CELL and not r.defeats:
            raise ValueError(f"{r.key}: a cell-survival route must name the treatment classes "
                             f"it defeats, or it cannot be scored")
        for k in r.sources:
            source(k)
        for key, about in r.figures:
            LEDGER.get(key, _ME, about=about)
    # every occupied site is reachable by at least one seeding route, or it is in the table for
    # no reason the escape list knows about
    seeded = set()
    for r in ROUTES:
        if r.family == SEEDING:
            seeded |= occupied if r.sites == ALL_OCCUPIED else set(r.sites)
    seeded_without_a9 = set()
    for r in ROUTES:
        if r.family == SEEDING and r.key != "A9":
            seeded_without_a9 |= set(r.sites) if r.sites != ALL_OCCUPIED else occupied
    orphan = occupied - seeded_without_a9
    if orphan:
        raise ValueError(f"occupied sites that no seeding route explains: {sorted(orphan)}")
    # the second enumeration: every item maps to real routes or says why it is not one
    for it in SECOND_ENUMERATION:
        if it.maps_to and it.why_not:
            raise ValueError(f"second-list item {it.item!r} both maps to routes and says it is "
                             f"not a route")
        if not it.maps_to and not it.why_not:
            raise ValueError(f"second-list item {it.item!r} maps to nothing and gives no reason")
        for k in it.maps_to:
            route(k)
    # and the reverse: every route is reached from the second list, or the two lists disagree
    reached = {k for it in SECOND_ENUMERATION for k in it.maps_to}
    unreached = [r.key for r in ROUTES
                 if r.key not in reached and not r.found_by_effector_audit]
    if unreached:
        raise ValueError(f"routes the independent enumeration never arrives at: {unreached}")
    # A route credited to the third enumeration must name the effector it was found against, so
    # that the claim is checkable rather than a label.
    for r in ROUTES:
        if r.found_by_effector_audit and not any(
                r.key in e.routes for e in EFFECTORS):
            raise ValueError(f"route {r.key!r} says the effector audit found it, but no effector "
                             f"lists it")


def counts() -> dict:
    validate()
    out: dict[str, int] = {}
    for k in KINDS:
        out[k] = sum(1 for r in ROUTES if r.kind == k)
    out["routes in all"] = len(ROUTES)
    for b in BASES:
        out[b] = sum(1 for r in ROUTES if r.basis == b)
    return out


def sites_of(r: Route) -> tuple[str, ...]:
    return tuple(s.key for s in st.to_be_scored()) if r.sites == ALL_OCCUPIED else r.sites


def cells_to_score() -> list[tuple[str, str]]:
    """Every (route, site) pair the closing work must give a verdict for. Cell-survival routes
    are scored at each site they apply to; death modes and programme failures are scored once
    each, as conditions."""
    validate()
    return [(r.key, s) for r in ROUTES if r.kind == CELL for s in sites_of(r)]


def _figures(r: Route) -> str:
    out = []
    for key, _about in r.figures:
        i = LEDGER._inputs[key]
        if i.kind == "count":
            out.append(f"{i.value[0]} of {i.value[1]}")
        elif i.kind == "km":
            out.append(f"{i.value[0]:.0%} of {i.value[1]}")
        elif i.kind == "range":
            out.append(f"{i.value[0]:.0%} to {i.value[1]:.0%}")
        elif i.kind == "point":
            out.append(f"{i.value:g}")
    return "; ".join(out) or "no count"


def table() -> list[dict]:
    validate()
    return [{"key": r.key, "name": r.name, "kind": r.kind, "family": r.family,
             "plainly": r.plainly, "figures": _figures(r), "basis": r.basis,
             "sites": sites_of(r), "defeats": r.defeats} for r in ROUTES]


def second_enumeration_rows() -> list[dict]:
    validate()
    rows = []
    for it in SECOND_ENUMERATION:
        new = [k for k in it.maps_to if ROUTES_BY_KEY[k].found_by_second_enumeration]
        note = it.note or it.why_not
        if new:
            note = (note + ". " if note else "") + "Not on the first list: " + ", ".join(new)
        rows.append({"item": f"{it.frame}: {it.item}",
                     "maps_to": ", ".join(it.maps_to) if it.maps_to else "not a route",
                     "note": note})
    return rows


def summary() -> dict:
    validate()
    c = counts()
    cells = cells_to_score()
    return {
        "routes": c["routes in all"],
        "by_kind": {k: c[k] for k in KINDS},
        "by_basis": {b: c[b] for b in BASES},
        "route_site_cells_to_score": len(cells),
        "conditions_to_score": c[DOG] + c[PROGRAMME],
        "found_only_by_the_second_enumeration": WHAT_THE_SECOND_ENUMERATION_FOUND,
        "second_list_items": len(SECOND_ENUMERATION),
        "second_list_items_that_are_not_routes": tuple(
            it.item for it in SECOND_ENUMERATION if not it.maps_to),
        "plainly": "This is a list of what has to be closed. Nothing in it says anything is "
                   "closed.",
    }


# =================================================================================================
# A THIRD ENUMERATION, FROM THE OTHER END: the list of ways a tumour cell can be killed.
#
# The 43 routes above were enumerated from the disease (where cells go, what they carry, what the
# dog dies of) and audited against a second list built from the hallmarks of cancer, the
# pharmacology of resistance and a clinical walk. Both of those start from the literature on this
# tumour, so both inherit whatever that literature is built from. A sibling line found the gap
# this creates: its ledger had no route against natural-killer-cell killing at all, because the
# ledger had been built from the T-cell literature.
#
# So this list starts from the EFFECTOR instead. For each way of killing a cell, which enumerated
# route defeats it? An effector with no route against it is not a hole in the model -- it is a
# LEAD, a mechanism nothing in this disease is known to be able to stop.
# =================================================================================================
@dataclass(frozen=True)
class Effector:
    """One way a tumour cell can be killed, and what in this disease stops it."""
    name: str
    how: str
    routes: tuple[str, ...] = ()
    # Set when the only routes against this effector are GENERAL ones (suppressive cells, a
    # missing antigen) and no escape specific to this mechanism is enumerated. Names the proxy to
    # search. An effector in this state is not covered just because the general routes touch it.
    no_specific_escape_enumerated: str = ""


EFFECTORS: tuple[Effector, ...] = (
    Effector("DNA damage", "a platinum or an alkylator breaks the strands and the cell dies "
             "trying to divide", ("B1", "B2", "B3", "B9", "B10", "B11")),
    Effector("mitotic arrest", "a taxane or a vinca jams the spindle", ("B1", "B3", "B10")),
    Effector("apoptosis on demand", "the drug trips the cell's own death programme", ("B10",)),
    Effector("growth-signal blockade", "a kinase inhibitor takes away the signal the cell grows "
             "on", ("B6", "B7", "B8", "B12", "B13")),
    Effector("hormone withdrawal", "the tumour is starved of the hormone it depends on",
             ("B5", "B8", "B13")),
    Effector("anti-angiogenic shutdown", "the tumour's blood supply is cut off",
             ("B4", "B11")),
    Effector("cytotoxic T-cell killing", "a CD8 cell recognises the tumour and kills it",
             ("C1", "C2", "C3", "C4", "C5", "C6")),
    Effector("natural-killer-cell killing", "an NK cell kills a cell BECAUSE it has lost its MHC "
             "class I -- which is the very escape that hides a cell from the T cell",
             ("C2", "C3"),
             no_specific_escape_enumerated="C4 (the cell stops showing its identity) is "
             "deliberately NOT listed here: losing MHC class I is what makes a cell a target for "
             "an NK cell, so the T-cell escape is an NK-cell invitation and counting it twice "
             "would be wrong. What is left against NK killing is only the two general "
             "suppressive-cell routes. No NK-SPECIFIC escape is enumerated, and three are known "
             "in other tumours: shedding of the stress ligands NK cells read, surface HLA-E (MHC-E "
             "in the dog) switching off the NKG2A receptor, and loss of the adhesion molecules "
             "the synapse needs. Proxy to search: NKG2D-ligand (MIC/ULBP) expression and MHC-E in "
             "canine mammary carcinoma. Until that is searched, any closure resting on NK killing "
             "is resting on an unenumerated escape."),
    Effector("antibody-dependent cellular cytotoxicity", "an antibody coats the cell and a killer "
             "cell destroys it", ("B6", "B7", "C3")),
    Effector("complement lysis", "antibody fixes complement and the membrane is punched",
             ("B6", "B7", "C5")),
    # RESOLVED by searching the proxy. The gap this effector named -- "every macrophage study
    # this line holds counts how MANY macrophages are present, never whether they CAN eat" -- was
    # filled by searching CD47 rather than the concept, which produced route C7 and an agent class
    # the catalogue did not hold. What is STILL unmeasured is CD47 on this tumour's own cells: the
    # one canine mammary CD47 measurement is in circulating monocytes, a different cell. That is
    # recorded on C7's direction, not here, because it is a fact about the escape's prevalence and
    # not about whether the escape is enumerated.
    Effector("macrophage phagocytosis", "a macrophage eats the cell", ("C3", "C7")),
    Effector("local ablation", "the tumour is cut out", ("A1", "A3", "A5", "A9")),
    Effector("radiation", "ionising damage inside a defined volume",
             ("A5", "B3", "B9", "B10", "B11", "S1")),
    Effector("bone-matrix denial", "the osteoclast the bone deposit lives off is switched off, so "
             "the deposit loses the surface it grows on", (),
             no_specific_escape_enumerated="NOTHING ENUMERATED DEFEATS IT. The escape list was "
             "built from ways a tumour cell survives a drug, and this effector does not attack "
             "the cell: it takes away the bone turnover the deposit feeds on. A cell cannot "
             "mutate its way out of its host's osteoclasts being inhibited. That is why this is "
             "recorded as a LEAD and not a hole -- it is the mechanism behind the one agent on "
             "this line whose human evidence lands in exactly this patient's hormonal state."),
    # THIS EFFECTOR'S LEAD IS NOW CLOSED, and it closed by searching the proxy the lead itself
    # named: "an auxotrophy -- an enzyme of amino-acid synthesis deleted or silenced". Searched in
    # the dog: nothing, no canine mammary ASS1 measurement exists. Searched in the counterpart
    # human disease: ASS1 low or absent in more than 60% of 149 breast cancers, with a
    # clinical-stage agent and the killing mechanism worked out. So the effector keeps its
    # structural advantage -- it is still the only one here whose delivery crosses none of this
    # line's barriers -- and the class is excluded on PREVALENCE rather than on absent canine data,
    # 60% being unable to carry a closure that must hold in every dog.
    Effector("metabolic deprivation", "a building block the cell cannot make is taken out of the "
             "blood, so the treatment never has to arrive anywhere", ("B12", "C8", "C9")),
    Effector("differentiation or senescence", "the cell is pushed out of the cycle rather than "
             "killed", ("B3", "B8")),
)

#: Effectors no enumerated route defeats outright, and effectors whose only cover is general.
#: Both are leads for the closing search, not holes in the model; the second kind is also a
#: warning that a closure resting on that effector rests on an escape nobody has enumerated.
EFFECTORS_NOTHING_DEFEATS = tuple(e.name for e in EFFECTORS if not e.routes)
EFFECTORS_WITH_NO_SPECIFIC_ESCAPE = tuple(
    e.name for e in EFFECTORS if e.no_specific_escape_enumerated)


def effector_audit() -> dict:
    """Which killing mechanisms the enumerated routes defeat, and which they leave alone."""
    known = {r.key for r in ROUTES}
    rows = []
    for e in EFFECTORS:
        for k in e.routes:
            if k not in known:
                raise UnknownName(f"effector {e.name!r} names route {k!r}, not enumerated")
        if not e.routes and not e.no_specific_escape_enumerated:
            raise ValueError(f"effector {e.name!r} has no route against it and says nothing about "
                             f"why; an uncovered effector is a lead and must be written up")
        rows.append({"effector": e.name, "how it kills": e.how, "defeated by": e.routes,
                     "routes against it": len(e.routes),
                     "no specific escape": e.no_specific_escape_enumerated})
    covered = sorted({k for e in EFFECTORS for k in e.routes})
    return {
        "effectors": len(EFFECTORS),
        "with at least one route against them": sum(1 for r in rows if r["routes against it"]),
        "with nothing against them": EFFECTORS_NOTHING_DEFEATS,
        "covered only by general routes": EFFECTORS_WITH_NO_SPECIFIC_ESCAPE,
        "routes reached by this enumeration": len(covered),
        "cell routes NOT reached by it": tuple(
            r.key for r in ROUTES if r.kind == CELL and r.key not in covered),
        "rows": tuple(rows),
    }


def effector_table() -> str:
    a = effector_audit()
    out = ["| how a cell can be killed | what it is | escape routes that defeat it |",
           "|---|---|---|"]
    for row in a["rows"]:
        routes = ", ".join(row["defeated by"]) or "**nothing enumerated defeats it**"
        if row["no specific escape"]:
            routes += " -- *no escape specific to this mechanism is enumerated*"
        out.append(f"| {row['effector']} | {row['how it kills']} | {routes} |")
    return "\n".join(out)


def route_or_effector_note(effector_name: str) -> str:
    """The recorded reason an effector has no escape of its own enumerated against it."""
    for e in EFFECTORS:
        if e.name == effector_name:
            if not e.no_specific_escape_enumerated:
                raise ValueError(f"{effector_name!r} has an escape enumerated against it")
            return e.no_specific_escape_enumerated
    raise UnknownName(f"no effector {effector_name!r}")


#: Words that mark a route as removing what a T CELL reads, as opposed to immunity generally.
WHAT_A_T_CELL_READS = ("mhc", "antigen", "t cell", "t-cell", "presentation", "neoantigen")


def mechanism_pairing_audit() -> tuple[dict, ...]:
    """Is any agent stopped by an escape that removes something its mechanism does not use?

    THE DEFECT THIS CATCHES, found on a sibling line: two of its brain cells were closed by a
    checkpoint antibody acting through T cells, against the precise escapes defined by losing what
    a T cell can read. Citation, number and toxicity were all sound; only the pairing was wrong,
    and no audit in use caught it. The inverse was live here: an agent that releases a MACROPHAGE
    sat in the checkpoint class, so it inherited the defeats written for a T-cell drug and was
    stopped by two escapes its effector does not read -- while its own record claimed exemption
    from exactly those. A CLASS IS WHAT DECIDES WHICH ESCAPES DEFEAT AN AGENT, so an agent in the
    wrong class has the wrong escapes, however good its evidence.
    """
    from canine_dsp import mammary_catalogue as cat
    out = []
    for r in ROUTES:
        # THE FAMILY, NOT THE WORDS. The first version of this audit matched on the route's text
        # and returned three false positives, all on the dormancy route -- which mentions marrow
        # and antigen in passing and whose actual mechanism is NOT DIVIDING. A dormant cell really
        # does defeat radiation and a cytotoxic, because those kill dividing cells, so that pairing
        # was correct and the audit was wrong. A text search is not a mechanism, which is the same
        # lesson this line has now learnt in four places.
        if not r.family.startswith("immune:"):
            continue
        text = (r.name + " " + (r.plainly or "")).lower()
        if not any(w in text for w in WHAT_A_T_CELL_READS):
            continue
        for a in cat.AGENTS:
            if a.cls not in r.defeats:
                continue
            reads_t_cells = a.cls in IMMUNE_CLASSES
            if not reads_t_cells:
                out.append({"route": r.key, "agent": a.key, "class": a.cls,
                            "fault": "stopped by an escape that removes what a T cell reads, "
                                     "although its effector does not read it"})
    return tuple(out)
