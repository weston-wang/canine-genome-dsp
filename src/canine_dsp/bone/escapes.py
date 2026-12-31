"""EVERY WAY THE DISEASE GETS PAST TREATMENT, AND EVERY WAY THE DOG IS LOST.

This is the escape ledger of the Bone line, written BEFORE any treatment is scored. Nothing in
this module says that an escape is closed. Every entry carries the status NOT YET SCORED, and
conjunction() says so in one line. The closing work will fill the cells in; this module is the
list it has to answer to.

THREE KINDS OF ENTRY, kept apart because they are closed by different things:

  cell route   a cell of this tumour survives what was done to it. Closed by killing or removing
               that cell wherever it sits.
  new tumour   a tumour that was not there when treatment stopped. Killing the first clone does
               not touch it.
  death mode   a way the dog is harmed or lost that is not a surviving cell by itself: the damage
               a deposit does where it sits, the harm of the treatment, and the dog's natural
               lifespan.

HOW THE LIST WAS BUILT (rule 9: an independent audit, not the list already in hand). Three passes
that do not depend on each other, and a guard for each:

  1. BY CLASS OF MECHANISM. Fourteen classes of failure were written down from general cancer
     biology before the literature on this disease was read (ESCAPE_CLASSES). universe_audit()
     raises if any class has no entry and no recorded search.
  2. BY WHERE THE DISEASE WAS FOUND AT NECROPSY. Every occupied row of the site table must be
     reached by at least one cell route. every_occupied_site_has_a_route() raises otherwise.
  3. BY WHAT EACH FAILED TRIAL TEACHES. A controlled treatment that did not work is direct
     evidence that some escape exists. Every negative result recorded in bone.candidates must
     point at an entry here. every_negative_teaches_something() raises otherwise.
  4. BY THE WAY A TREATMENT KILLS A CELL. The first three start from the disease; this one starts
     from the treatment and asks, for each distinct way of killing a cell, which route blunts it.
     every_effector_has_a_route() raises if a way of killing was never audited, and reports the
     ones with no route against them as leads for the closing search.

STRENGTH OF EVIDENCE is computed, never typed: each entry lists what was measured and IN WHAT
(dogs with this disease, dog tumour cells in a dish, people, mice), and strength() returns the
strongest kind present. An escape that is only known from people is still an escape; it is
carried as a transfer and labelled as one.

This module imports only the other Bone modules.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import candidates as _candidates
from . import sites as _sites
from .sites import Site

NOT_YET_SCORED = "NOT YET SCORED"
CLOSED = "CLOSED"
PARTIALLY_CLOSED = "PARTIALLY CLOSED"
OPEN = "OPEN"
CELL_MARKS = (NOT_YET_SCORED, CLOSED, PARTIALLY_CLOSED, OPEN)

CELL_ROUTE = "cell route"
NEW_TUMOUR = "new tumour"
DEATH_MODE = "death mode"
KINDS = (CELL_ROUTE, NEW_TUMOUR, DEATH_MODE)

# What a figure was measured in, strongest first. strength() returns the first one present.
IN_DOGS = "measured in dogs with this disease"
IN_DOGS_GENERAL = "measured in dogs in general"
IN_DOG_CELLS = "measured in dog tumour cells in the laboratory"
IN_PEOPLE = "measured in people with the same tumour"
# Added by the fifth pass, which needed it: a figure from human cell lines of this tumour was
# going to be labelled "measured in people", which is the label-against-text divergence this
# project keeps finding. A line is not a patient and the scale had no rung for it.
IN_HUMAN_CELLS = "measured in human tumour cells in the laboratory"
IN_MICE = "measured in mice"
DERIVED = "derived from measured figures"
SECONDARY = "read in a secondary source"
STRENGTHS = (IN_DOGS, IN_DOGS_GENERAL, IN_DOG_CELLS, IN_PEOPLE, IN_HUMAN_CELLS, IN_MICE,
             DERIVED, SECONDARY)
TRANSFERS = (IN_PEOPLE, IN_HUMAN_CELLS, IN_MICE)

# Where a cell route operates. The two named scopes are computed from the site table, so a site
# added later ADDS cells that have to be closed. That is the safe direction: the opposite mistake,
# a table that grants closure to rows nobody looked at, is guarded in bone.sites.
EVERY_OCCUPIED_SITE = "every occupied site"
EVERY_SITE_OUTSIDE_THE_LIMB = "every occupied site outside the limb"
SCOPES = (EVERY_OCCUPIED_SITE, EVERY_SITE_OUTSIDE_THE_LIMB)

# Pass 1: the classes of failure, written down before the disease literature was read.
ESCAPE_CLASSES: dict[str, str] = {
    "already spread": "the disease is somewhere else before treatment starts",
    "out of reach": "the cell sits where the treatment does not go",
    "not killed": "the treatment arrives and the cell survives it from the start",
    "learns": "the cell becomes resistant while it is being treated",
    "waits": "the cell is not dividing when the treatment is given and wakes later",
    "differs": "the cells in one dog are not all alike",
    "spare pathway": "the signal that was blocked has a second route",
    "unseen by immunity": "the immune system does not see the cell, or is absent or switched off "
                          "where the cell sits",
    # Added by the fifth pass. The old label above joined two arguments -- not seeing a cell
    # and not being able to kill one it can see -- and every row filed under it was of the
    # first kind. That is the same bundling fault this line already guards against in the
    # site table, one level up: a label that carries two arguments hides whichever one has no
    # row. The three rows of this class are the second kind.
    "the kill itself fails": "the killer arrives, the target is displayed, and the cell survives "
                             "the killing step",
    "protected by its surroundings": "the tissue around the cell protects it",
    "fuel": "the cell changes what it feeds on",
    "a new tumour": "a tumour that was not there before",
    "harm from the disease": "damage done by a deposit where it sits",
    "harm from the treatment": "damage done by the operation, the drugs or the radiation",
    "the clock": "the dog's natural lifespan",
}


class UnknownName(KeyError):
    """An escape, class, kind, scope, strength, site or treatment class this module does not define."""


class EscapeUniverseIncomplete(ValueError):
    """One of the three enumeration passes found something the ledger does not hold."""


@dataclass(frozen=True)
class Evidence:
    what: str          # what was measured, with its denominator
    source: str        # first author, year, PubMed ID and DOI
    measured_in: str   # one of STRENGTHS
    # False for an item that gives context (a search that found nothing, a related fact) and does
    # not itself show that the escape exists. strength() ignores such items, so a transfer cannot
    # borrow a stronger label from the context printed beside it.
    shows_it_exists: bool = True


@dataclass(frozen=True)
class Escape:
    key: str
    name: str                      # plain language
    kind: str
    cls: str                       # a key of ESCAPE_CLASSES
    where: object                  # a scope name, or a tuple of Site
    evidence: tuple[Evidence, ...]
    defeats: str                   # what it gets past, in plain words
    classes_to_test: tuple[str, ...] = ()   # keys of bone.candidates.CLASSES; a to-do, not a claim
    status: str = NOT_YET_SCORED

    @property
    def evidence_text(self) -> str:
        return " ".join(f"{e.what} ({e.source})" for e in self.evidence)


E = Evidence

ESCAPES: tuple[Escape, ...] = (
    # =========================================================================== CELL ROUTES
    Escape(
        "spread_before_treatment", "It has already spread when the limb is treated",
        CELL_ROUTE, "already spread", EVERY_SITE_OUTSIDE_THE_LIMB,
        (E("With amputation and nothing else, 72.5% of 162 dogs died of spread; median survival "
           "19.2 weeks; 11.5% alive at one year and 2.0% at two.",
           "Spodnick 1992, PMID 1577656", IN_DOGS),
         E("Deposits too small to see were found in the lungs of 2 of 10 dogs that had no "
           "visible spread. The authors expected more than 90% and found 20%.",
           "Kerboeuf 2021, PMID 34732227, doi 10.1186/s13028-021-00608-9", IN_DOGS),
         E("At staging, whole-body CT showed definite lung spread in 2 of 39 dogs, and a scan "
           "that reads metabolism found bone lesions that CT had missed in 10 of 66.",
           "Talbott 2017, PMID 27906470, doi 10.1111/vsu.12579; Brody 2022, PMID 35166445, "
           "doi 10.1111/vco.12805", IN_DOGS)),
        "every treatment aimed at the limb alone: amputation, limb-sparing surgery, radiation.",
        ("cytotoxic", "targeted", "vaccine", "cell_therapy", "checkpoint_cytokine",
         "innate_activator", "oncolytic_virus", "radionuclide", "host_directed", "delivery")),
    Escape(
        "cells_in_blood", "Tumour cells keep circulating through treatment",
        CELL_ROUTE, "already spread", (Site.BLOOD,),
        (E("In 3 of 3 dogs followed, tumour cells were counted in the blood before amputation "
           "(more than 100 per million white cells), were still found during chemotherapy, and "
           "rose to as many as 4,000 per million within 4 weeks of relapse or death.",
           "Wright 2019, PMID 31282052, doi 10.1002/cyto.a.23847", IN_DOGS),
         E("In people, tumour cells were found in the blood of 4 of 49 and in the marrow of 31 "
           "of 49.",
           "Bruland 2005, PMID 16000559, doi 10.1158/1078-0432.CCR-05-0165", IN_PEOPLE)),
        "removing the primary, and a fixed course of chemotherapy.",
        ("cytotoxic", "cell_therapy", "innate_activator", "host_directed", "antibody_adc")),
    Escape(
        "not_killed_by_standard_drugs", "Cells the standard drugs never kill",
        CELL_ROUTE, "not killed", EVERY_OCCUPIED_SITE,
        (E("With amputation and carboplatin, the largest randomised trial still saw relapse at a "
           "median of 180 days and death at 282 days.",
           "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315", IN_DOGS),
         E("In 470 dogs no carboplatin or doxorubicin protocol lowered the risk of spread or "
           "death compared with the others.",
           "Selmic 2014, PMID 24512451, doi 10.1111/jvim.12313", IN_DOGS),
         E("A gene-expression test meant to predict which dogs would respond to carboplatin or "
           "doxorubicin did not predict relapse or survival when tested prospectively.",
           "Gustafson 2021, PMID 34263337, doi 10.1007/s00280-021-04325-y", IN_DOGS),
         E("In visible spread, a different chemotherapy drug shrank the disease in 2 of 17 dogs.",
           "Batschinski 2014, PMID 22985083, doi 10.1111/j.1476-5829.2012.00355.x", IN_DOGS)),
        "platinum and anthracycline chemotherapy, however it is scheduled or combined.",
        ("cytotoxic", "targeted", "antibody_adc", "cell_therapy", "vaccine", "innate_activator",
         "oncolytic_virus", "radionuclide", "metabolic", "epigenetic")),
    Escape(
        "acquired_resistance", "Cells that become resistant under treatment",
        CELL_ROUTE, "learns", EVERY_OCCUPIED_SITE,
        (E("Exposing dog tumour cells to doxorubicin switched on the pump that expels the drug; "
           "the cells then held less doxorubicin and were less sensitive to a second drug.",
           "Mealey 1998, PMID 9585065, doi 10.1016/s0304-3835(98)00004-4", IN_DOG_CELLS),
         E("Small particles shed by carboplatin-resistant dog tumour cells passed the resistance "
           "to sensitive cells.",
           "Weinman 2021, PMID 33933069, doi 10.1186/s12935-021-01943-7", IN_DOG_CELLS),
         E("Repeated carboplatin exposure drove dog tumour cells into a more mobile, invasive "
           "state as resistance rose.",
           "Hodge 2023, PMID 36980828, doi 10.3390/genes14030558", IN_DOG_CELLS),
         E("Dog tumour cells resisted a class of cell-division inhibitors; drug pumps explained "
           "only a small part of it.",
           "Cannon 2015, PMID 23410058, doi 10.1111/vco.12018", IN_DOG_CELLS)),
        "a drug that worked at first, and other drugs expelled by the same pump.",
        ("cytotoxic", "targeted", "cell_therapy", "vaccine", "innate_activator", "delivery")),
    Escape(
        "stem_like_cells", "A stem-like fraction that chemotherapy spares",
        CELL_ROUTE, "not killed", EVERY_OCCUPIED_SITE,
        (E("Dog tumour cell lines contain cells that form free-floating colonies and carry "
           "embryonic stem-cell markers.",
           "Wilson 2008, PMID 17851099, doi 10.1016/j.tvjl.2007.07.025", IN_DOG_CELLS),
         E("Stem-like cells were grown from primary dog tumours; a diabetes drug slowed them.",
           "Gatti 2016, PMID 27506084", IN_DOG_CELLS),
         E("High sugar levels pushed dog tumour stem-like cells to maintain themselves through a "
           "sugar-tagging pathway; silencing its enzyme slowed tumours in mice.",
           "Wang 2026, PMID 42587769, doi 10.3390/cells15151359", IN_DOG_CELLS)),
        "chemotherapy, which shrinks the bulk and leaves the cells that can regrow it.",
        ("metabolic", "epigenetic", "cell_therapy", "vaccine", "targeted")),
    Escape(
        "dormancy", "Cells that sit quiet and wake after treatment has stopped",
        CELL_ROUTE, "waits", EVERY_SITE_OUTSIDE_THE_LIMB,
        (E("Of 90 dogs still alive a year after diagnosis, 49 (54%) went on to develop spread; "
           "median survival beyond the year was 243 days, range 1 to 1,899.",
           "Culp 2014, PMID 25356715, doi 10.2460/javma.245.10.1141", IN_DOGS),
         E("In people with no visible spread, tumour cells were already in the marrow of 15 of "
           "28 at diagnosis; 4 of those relapsed against none of 10 without them.",
           "Bruland 2005, PMID 16000559, doi 10.1158/1078-0432.CCR-05-0165", IN_PEOPLE)),
        "any course of treatment that ends. On this project the whole-course harm limit forces "
        "every course to end, so this route and that limit pull against each other.",
        ("vaccine", "cell_therapy", "innate_activator", "checkpoint_cytokine", "host_directed",
         "metabolic")),
    Escape(
        "bone_shelter", "Deposits in bone outlast deposits in lung",
        CELL_ROUTE, "protected by its surroundings",
        (Site.DISTANT_BONE, Site.VERTEBRA, Site.MARROW),
        (E("Under cisplatin after surgery, 9 of 19 dogs were put to sleep for deposits in bone "
           "and 5 for deposits in lung; the share lost to bone was significantly higher than in "
           "dogs given no chemotherapy.",
           "Berg 1992, PMID 1639715", IN_DOGS),
         E("At necropsy bone was the second most common site, in about 40% of dogs with spread, "
           "and 13 of 71 had spread mainly to bone.",
           "Silver 2023, PMID 37592810, doi 10.1111/vco.12927", IN_DOGS),
         E("Adding a bone-protecting drug to carboplatin changed neither relapse nor survival.",
           "Kozicki 2015, PMID 23663234, doi 10.1111/vco.12040", IN_DOGS)),
        "chemotherapy that holds the lung disease back, and bone-protecting drugs on their own.",
        ("radionuclide", "radiation", "bone_agent", "cell_therapy", "innate_activator",
         "local_ablation")),
    Escape(
        "kept_limb_regrowth", "Regrowth in the limb when the limb is kept",
        CELL_ROUTE, "out of reach",
        (Site.PRIMARY, Site.PRIMARY_SOFT_TISSUE, Site.SAME_BONE_CAVITY, Site.ACROSS_THE_JOINT,
         Site.KEPT_LIMB),
        (E("Regrowth in the kept limb in 24% of 45 dogs with a metal implant, in 2 of 27 limbs "
           "and 4 of 18 limbs with two bone-transfer techniques.",
           "Mitchell 2016, PMID 26731595, doi 10.1111/vsu.12423; Seguin 2017, PMID 28792618, "
           "doi 10.1111/vsu.12698; Seguin 2019, PMID 30467870, doi 10.1111/vsu.13132", IN_DOGS),
         E("Whether the surgeon got all of it decided regrowth, spread and survival in 17 dogs "
           "with upper-arm tumours.",
           "Kuntz 1998, PMID 9749511, doi 10.1111/j.1532-950x.1998.tb00150.x", IN_DOGS),
         E("Imaging read the tumour as shorter than it was in some limbs.",
           "Davis 2002, PMID 11990963, doi 10.2460/javma.2002.220.1171", IN_DOGS),
         E("Microwave heating killed between 30% and 90% of the primary, never all of it.",
           "Salyer 2020, PMID 32697356, doi 10.1111/vsu.13491", IN_DOGS)),
        "limb-sparing surgery, focused radiation and heating in place of amputation.",
        ("surgery", "radiation", "delivery", "local_ablation", "bone_agent")),
    Escape(
        "barrier_sanctuary", "Deposits behind the brain and eye barriers",
        CELL_ROUTE, "out of reach", (Site.BRAIN, Site.MENINGES, Site.EYE),
        (E("Brain deposits in 7% of Rottweilers against 0% of other breeds.",
           "McNeill 2007, PMID 19754792, doi 10.1111/j.1476-5829.2006.00116.x", IN_DOGS),
         E("One dog's deposit in the eye appeared months before spread anywhere else.",
           "Yoshikawa 2008, PMID 18772558, doi 10.1292/jvms.70.825", IN_DOGS)),
        "drugs that do not cross from blood into the brain or the eye. Removing the eye is not "
        "an accepted answer on this project.",
        ("delivery", "radiation", "cytotoxic", "targeted", "cell_therapy")),
    Escape(
        "lymphatic_spread", "Spread through the lymph nodes",
        CELL_ROUTE, "already spread", (Site.REGIONAL_NODE, Site.DISTANT_NODE),
        (E("The regional node held tumour in 10 of 228 dogs at amputation; those dogs relapsed "
           "at a median of 48 days against 238, and died at 59 days against 318.",
           "Hillers 2005, PMID 15844430, doi 10.2460/javma.2005.226.1364", IN_DOGS),),
        "an operation that leaves the node behind, and staging that reads the dog as clear.",
        ("surgery", "radiation", "cytotoxic", "vaccine", "cell_therapy")),
    Escape(
        "many_clones", "Many different clones in one dog",
        CELL_ROUTE, "differs", EVERY_OCCUPIED_SITE,
        (E("Dog tumours have few single-letter mutations (median 1.98 per million letters, with "
           "a trend to more in deposits than in the primary) and heavily rearranged chromosomes; "
           "the main guardian gene is altered in 71%.",
           "Gardner 2019, PMID 31341965, doi 10.1038/s42003-019-0487-2", IN_DOGS),
         E("Somatic variants per tumour ranged from 145 to 2,697 across 26 samples.",
           "Das 2021, PMID 34635775, doi 10.1038/s42003-021-02683-0", IN_DOGS),
         E("All eight dog tumour cell lines showed fused chromosome ends, a sign of ongoing "
           "chromosome instability.",
           "Maeda 2012, PMID 22916246, doi 10.1371/journal.pone.0043355", IN_DOG_CELLS)),
        "any treatment that depends on one feature being present in every cell.",
        ("cytotoxic", "radionuclide", "innate_activator", "oncolytic_virus", "cell_therapy",
         "vaccine")),
    Escape(
        "target_missing", "The target is missing on some of the cells",
        CELL_ROUTE, "differs", EVERY_OCCUPIED_SITE,
        (E("A vaccine against one surface protein looked promising in 18 dogs and gave no "
           "significant gain in the larger follow-up.",
           "Mason 2016, PMID 26994144, doi 10.1158/1078-0432.CCR-16-0088; Mason 2025, "
           "PMID 39955616, doi 10.1016/j.ymthe.2025.02.023", IN_DOGS),
         E("A homing receptor was present in 8 of 11 primaries and only 2 of 8 lung deposits, so "
           "a deposit need not carry what its primary carries.",
           "Fan 2008, PMID 18466248, doi 10.1111/j.1939-1676.2008.0089.x", IN_DOGS),
         E("Two different ways of keeping chromosome ends long are in use: one enzyme-based in "
           "73% of 67 tumours, the other in 10 of 50.",
           "Kow 2008, PMID 18761602, doi 10.1111/j.1939-1676.2008.0175.x; Bicanova 2021, "
           "PMID 33211388, doi 10.1111/vco.12665", IN_DOGS),
         E("A surface protein used as a cell-therapy target is on most dog tumours, not all.",
           "Cao 2024, PMID 38554158, doi 10.1007/s00262-024-03642-4", IN_DOGS)),
        "antibodies, engineered cells and vaccines aimed at a single target.",
        ("cell_therapy", "antibody_adc", "bispecific", "vaccine", "innate_activator",
         "cytotoxic")),
    Escape(
        "spare_pathway", "A blocked growth signal has a spare",
        CELL_ROUTE, "spare pathway", EVERY_OCCUPIED_SITE,
        (E("Blocking one growth-control pathway added nothing to standard care in 324 dogs.",
           "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315", IN_DOGS),
         E("A multi-kinase inhibitor given as maintenance added nothing in 126 dogs.",
           "London 2015, PMID 25923466, doi 10.1371/journal.pone.0124889", IN_DOGS),
         E("Two separate growth pathways carry mutations, one in 37% of tumours and the other "
           "in 17%.",
           "Gardner 2019, PMID 31341965, doi 10.1038/s42003-019-0487-2", IN_DOGS)),
        "a drug that blocks one growth pathway.",
        ("targeted", "cytotoxic", "epigenetic", "metabolic")),
    Escape(
        "immune_desert", "No immune cells inside the tumour",
        CELL_ROUTE, "unseen by immunity", EVERY_OCCUPIED_SITE,
        (E("Dog tumours fall into three types by their surroundings, one of them an immune "
           "desert; the same three types are found in people and predict their outcome.",
           "Patkar 2024, PMID 39412757, doi 10.1158/1078-0432.CCR-24-1854", IN_DOGS),
         E("T cells were plentiful around dog tumours and rare inside them.",
           "Cascio 2021, PMID 33387703, doi 10.1016/j.vetimm.2020.110169", IN_DOGS),
         E("Immune-related genes are expressed at low levels in dog tumours.",
           "Gardner 2019, PMID 31341965, doi 10.1038/s42003-019-0487-2", IN_DOGS)),
        "checkpoint antibodies and vaccines, which need T cells to be in the tumour already.",
        ("cell_therapy", "oncolytic_virus", "innate_activator", "radiation",
         "checkpoint_cytokine", "bispecific")),
    Escape(
        "immune_brakes", "Brakes on the immune cells that are there",
        CELL_ROUTE, "unseen by immunity", EVERY_OCCUPIED_SITE,
        (E("Dogs with this disease had fewer killer T cells and more regulatory T cells in the "
           "blood than healthy dogs, and a low ratio of the two went with shorter survival.",
           "Biller 2010, PMID 20666983, doi 10.1111/j.1939-1676.2010.0557.x", IN_DOGS),
         E("Three brake signals are displayed by dog tumours, at higher levels in deposits than "
           "in primaries.",
           "Cascio 2021, PMID 33387703, doi 10.1016/j.vetimm.2020.110169", IN_DOGS)),
        "vaccines and cell therapies given without releasing the brakes.",
        ("checkpoint_cytokine", "cell_therapy", "cytotoxic")),
    Escape(
        "hidden_flags", "The tumour stops showing its flags to T cells",
        CELL_ROUTE, "unseen by immunity", EVERY_OCCUPIED_SITE,
        (E("In people, the molecule that shows tumour fragments to T cells was lost or reduced "
           "in 13 of 25 primaries and 7 of 8 deposits.",
           "Tsukahara 2006, PMID 16995877, doi 10.1111/j.1349-7006.2006.00317.x", IN_PEOPLE),
         E("A second human series found it negative or weak in only 6% and patchy in 38%, with "
           "no difference between stages. The two series disagree, so the share is a bounded "
           "unknown to be swept, not a number.",
           "Sundara 2017, PMID 27853827, doi 10.1007/s00262-016-1925-3", IN_PEOPLE),
         E("Not measured in dogs with this tumour (searched). In the dog, T cells grown from "
           "tumours do depend on that molecule to recognise their target.",
           "Foos 2026, PMID 42212155, doi 10.3389/fimmu.2026.1810955", IN_DOG_CELLS,
           shows_it_exists=False)),
        "everything that works through T cells recognising the tumour: vaccines, checkpoint "
        "antibodies, T cells grown from the tumour. It does not defeat natural killer cells, "
        "engineered receptors, antibodies or scavenger-cell activators.",
        ("cell_therapy", "innate_activator", "antibody_adc", "epigenetic", "radiation")),
    Escape(
        "nk_trigger_missing", "The tumour does not give the natural killer cell its trigger",
        CELL_ROUTE, "unseen by immunity", EVERY_OCCUPIED_SITE,
        (E("In untreated tumours of this type in dogs, the gene for the natural killer cell's "
           "main activating receptor was expressed at low absolute level, alongside low CD3 and "
           "CD8. In the same programme, radiation of the tumour sensitised it to killer cells "
           "given into the lesion, which is the other side of the same finding: the trigger can "
           "be restored.",
           "Judge 2020, PMID 32084139, doi 10.1371/journal.pone.0224775", IN_DOGS),),
        "killer cells given as a treatment, and anything that relies on them, including the "
        "natural killer arm of an antibody. It is NOT defeated by the loss of the flag that T "
        "cells read: losing that flag should make the cell MORE visible to a killer cell, which "
        "is why the two are separate rows and why neither alone closes immunity.",
        ("cell_therapy", "innate_activator", "radiation", "checkpoint_cytokine")),
    # ----------------------------------------------------------------------------------------
    # The three rows below came from the fifth pass: auditing the ways of KILLING a cell against
    # the ledger, instead of auditing the papers the ledger was built from. Each is a failure with
    # the target FULLY DISPLAYED, which is the shape a catalogue assembled from the literature
    # misses, because a paper about a treatment reports whether it worked, not which step of it
    # the cell survived.
    Escape(
        "do_not_eat_me", "The cell shows the signal that stops a scavenger cell eating it",
        CELL_ROUTE, "the kill itself fails", EVERY_OCCUPIED_SITE,
        (E("In 24 biopsies of this tumour the do-not-eat-me protein was present in 20.8%, and "
           "being present went with spread already at diagnosis. Blocking it did not kill the "
           "cells or make them die on their own -- viability and death were unchanged -- but "
           "scavenger cells pre-treated with the blocking antibody ate significantly more of "
           "them. So the signal defeats the eating, not the marking.",
           "Ko 2024, PMID 39594611, doi 10.3390/cells13221862", IN_PEOPLE),
         E("In the same tumour, the protein was higher in tumour than in the patient's own "
           "adjacent tissue and than in normal bone-forming cells, 80% to 99% of the stem-like "
           "fraction carried it, a higher level went with shorter time to progression and shorter "
           "survival, and blocking it cut spontaneous lung spread in mice and raised eating.",
           "Xu 2015, PMID 26093091, doi 10.18632/oncotarget.4282", IN_PEOPLE),
         E("CHEMOTHERAPY RAISES IT. In this tumour, chemotherapy markedly increased the signal; "
           "the chain was measured -- scavenger cells reply to chemotherapy with interleukin-18, "
           "the tumour cell raises an amino-acid transporter, takes up more leucine and "
           "glutamine, and switches the signal on through mTORC1 and c-Myc. Removing the "
           "transporter, or inhibiting it with a drug, lowered the signal, drew in more scavenger "
           "cells, raised eating and made the tumour more sensitive to doxorubicin in mice.",
           "Wang 2022, PMID 36274066, doi 10.1038/s41467-022-34064-4", IN_PEOPLE),
         E("In the dog the same axis is conserved, biochemically and functionally, and a "
           "canine-blocking molecule has been made: high-affinity variants of the scavenger "
           "cell's receptor, as antibody fusions, which raised eating of canine cancer cells and "
           "worked alone in mice carrying canine tumour. This is the species bridge, measured in "
           "another canine tumour.",
           "Weiskopf 2016, PMID 27856424, doi 10.1158/2326-6066.CIR-16-0105", IN_DOG_CELLS,
           False)),
        "every treatment whose kill runs through a scavenger cell eating the cell: the "
        "macrophage activator in this line's own catalogue, the eating arm of any antibody, and "
        "the scavenger-cell half of a vaccine response. It does NOT defeat a T cell, a killer "
        "cell or any drug. It is separate from the row above it because the marking is intact: "
        "nothing has to be hidden for this to work.",
        ("innate_activator", "antibody_adc", "metabolic", "macrophage_checkpoint")),
    Escape(
        "complement_regulators", "The cell turns up the proteins that switch complement off",
        CELL_ROUTE, "the kill itself fails", EVERY_OCCUPIED_SITE,
        (E("The three membrane proteins that protect a cell from its own complement are "
           "deregulated in cancer, tumours losing one and strongly overexpressing others, which "
           "the authors give as a MAJOR LIMITATION on using antibodies as single agents; "
           "sensitivity is restored by antibodies against the functional domains of those "
           "proteins.",
           "Durrant 2001, PMID 11757799 (review, no DOI)", SECONDARY),
         E("One of the three is overexpressed on this tumour specifically, and was targeted in "
           "patients with it: 28 young patients vaccinated with an antibody that mimics it, "
           "within one to six months of marrow-suppressing chemotherapy. 20 of 28 (71%, 95% CI "
           "51-87) made a T-cell response to the vaccine and not to plain antibody, 13 of 22 "
           "(59%) made antigen-specific interferon, 9 of 28 (32%) made weak antibody against the "
           "protein itself, and there was no clinically significant toxicity.",
           "Pritchard-Jones 2005, PMID 15798769, doi 10.1038/sj.bjc.6602500", IN_PEOPLE),
         E("Replicated in the same tumour with a wider panel: 7 of 21 made an interferon response "
           "to the vaccine, and 5 of 14 (36%) made responses to the NATIVE protein, which the "
           "less sensitive assays missed. Immunogenicity is shown; a survival effect is not.",
           "Ullenhag 2008, PMID 18508409, doi 10.1016/j.clim.2008.03.512", IN_PEOPLE)),
        "the complement arm of every antibody, which is one of the two ways an antibody kills; "
        "the other arm, calling in killer cells, is blunted by a different row. An antibody can "
        "therefore have its target fully displayed and still fail by both arms for two unrelated "
        "reasons, which is why the ledger needs both rows.",
        ("antibody_adc", "vaccine", "cell_therapy")),
    Escape(
        "decoy_ligands", "The cell sheds its own stress trigger as a soluble decoy",
        CELL_ROUTE, "the kill itself fails", EVERY_OCCUPIED_SITE,
        (E("Dogs with lymphoma had higher blood levels of the soluble forms of both stress "
           "triggers than eight healthy dogs, while the triggers themselves were present on the "
           "tumour (one in 26% of 27 cases, the other in 74%). Measured in dogs, in another "
           "tumour.",
           "Lopez-Montano 2023, PMID 37672843, doi 10.1016/j.vetimm.2023.110647",
           IN_DOGS_GENERAL),
         E("In this tumour the shedding mechanism was identified: the trigger is cut off its "
           "outer domain by a matrix-degrading enzyme, and an inhibitor of that enzyme stopped "
           "the soluble form being released. Human cell lines.",
           "Sun 2011, PMID 21143201, doi 10.1042/CBI20100431", IN_HUMAN_CELLS)),
        "killer cells and the killer-cell arm of an antibody, and any construct built to be read "
        "by that receptor. It is NOT the same as the row that says the trigger is missing: there "
        "the cell shows no trigger, here it shows one and ALSO puts a soluble copy into the "
        "blood, which blunts the receptor away from the cell. A treatment that raises the "
        "trigger therefore does not necessarily close this row, and may feed it.",
        ("cell_therapy", "epigenetic", "innate_activator", "targeted")),
    Escape(
        "helper_scavengers", "The dog's own scavenger cells are recruited to help the tumour",
        CELL_ROUTE, "unseen by immunity", EVERY_OCCUPIED_SITE,
        (E("Dog tumour cells release a signal that draws in circulating scavenger cells; a "
           "blood-pressure drug blocked it at ten times its usual dose.",
           "Regan 2022, PMID 34580111, doi 10.1158/1078-0432.CCR-21-2105", IN_DOGS),
         E("Before any deposit forms, the lungs of dogs with this disease already hold more "
           "scavenger and marrow-derived cells than healthy lungs.",
           "Kerboeuf 2025, PMID 39526499, doi 10.1111/vco.13026", IN_DOGS),
         E("A low count of circulating scavenger cells before treatment went with later relapse.",
           "Das 2021, PMID 34635775, doi 10.1038/s42003-021-02683-0", IN_DOGS),
         E("DIRECTION WARNING. Inside the primary the opposite holds: more scavenger cells went "
           "with LONGER time to relapse and longer survival in two series. A drug that simply "
           "removes these cells could do harm.",
           "Withers 2019, PMID 30156029, doi 10.1111/vco.12444; Chamel 2026, PMID 41474225, "
           "doi 10.1111/vco.70039", IN_DOGS)),
        "immune treatments, by preparing the lung before the tumour cells arrive.",
        ("host_directed", "innate_activator", "checkpoint_cytokine")),
    Escape(
        "treatment_blunts_immunity", "Surgery and chemotherapy blunt the immune attack",
        CELL_ROUTE, "unseen by immunity", EVERY_OCCUPIED_SITE,
        (E("The killing power of blood immune cells fell after surgery and again after "
           "chemotherapy, by 18.2 points (plus or minus 16.1) from start to end of treatment; "
           "the dogs in which it rose lived longer.",
           "Rebhun 2025, PMID 41209004, doi 10.3389/fimmu.2025.1672790", IN_DOGS),
         E("A scavenger-cell activator lengthened survival when given after chemotherapy (14.4 "
           "against 9.8 months) and did nothing when given during it (64 dogs).",
           "Kurzman 1995, PMID 9815961", IN_DOGS),
         E("Starting chemotherapy within 5 days of amputation went with later progression (375 "
           "against 202 days) and longer survival (445 against 239 days).",
           "Marconato 2021, PMID 34516257, doi 10.2460/javma.259.7.749", IN_DOGS)),
        "an immune treatment given at the wrong moment, and a gap left open after surgery.",
        ("innate_activator", "vaccine", "cell_therapy", "checkpoint_cytokine", "cytotoxic")),
    Escape(
        "lung_settling", "Machinery for surviving arrival in the lung",
        CELL_ROUTE, "protected by its surroundings", (Site.LUNG,),
        (E("A death signal the lung uses against arriving cells was lower in lung deposits than "
           "in the primary; inhaled chemotherapy brought it back.",
           "Rodriguez 2010, PMID 19803732, doi 10.1089/jamp.2009.0773", IN_DOGS),
         E("A protein linking the cell's surface to its skeleton gave tumour cells an early "
           "survival advantage on reaching the lung in mice, and high levels in dog tumours went "
           "with early spread.",
           "Khanna 2004, PMID 14704791, doi 10.1038/nm982", IN_DOGS)),
        "the lung's own clearing of arriving tumour cells.",
        ("delivery", "host_directed", "checkpoint_cytokine", "innate_activator")),
    Escape(
        "low_oxygen", "Low oxygen and new blood vessels",
        CELL_ROUTE, "protected by its surroundings", EVERY_OCCUPIED_SITE,
        (E("Low oxygen was found in one of two dog tumours of this type that were scanned.",
           "Bruehlmeier 2005, PMID 16229439, doi 10.1111/j.1740-8261.2005.00065.x", IN_DOGS),
         E("High levels of the signal that grows new vessels went with earlier relapse.",
           "Gola 2024, PMID 39595235, doi 10.3390/ani14223181", IN_DOGS),
         E("A drug that blocks that signal's receptor added nothing as maintenance.",
           "London 2015, PMID 25923466, doi 10.1371/journal.pone.0124889", IN_DOGS)),
        "radiation, which needs oxygen to work, and any drug that has to arrive by blood.",
        ("radiation", "targeted", "host_directed", "local_ablation")),
    Escape(
        "fuel_switch", "The cell changes what it feeds on",
        CELL_ROUTE, "fuel", EVERY_OCCUPIED_SITE,
        (E("The main sugar transporter was present in 27 of 44 dog tumours and did not track "
           "with outcome.",
           "Petty 2008, PMID 19178673, doi 10.1111/j.1476-5829.2007.00155.x", IN_DOGS),
         E("Dog tumour cells that were better at re-forming colonies had switched on fat-making "
           "genes; others had switched on fat-burning genes.",
           "Kim 2018, PMID 29152836, doi 10.1111/vco.12368", IN_DOG_CELLS),
         E("High sugar levels supported the stem-like cells of dog tumours.",
           "Wang 2026, PMID 42587769, doi 10.3390/cells15151359", IN_DOG_CELLS)),
        "a treatment that starves the tumour of one fuel.",
        ("metabolic",)),
    # =========================================================================== NEW TUMOURS
    Escape(
        "second_bone_primary", "A new primary tumour in another bone",
        NEW_TUMOUR, "a new tumour", (Site.DISTANT_BONE, Site.VERTEBRA),
        (E("X-ray surveys of the whole skeleton found another unsuspected tumour site in 7.1% "
           "of 42 dogs with primary bone tumours, and tumours in several bones at once made up "
           "9.5% of cases.",
           "LaRue 1986, PMID 3457000", IN_DOGS),
         E("In one large breed, bone sarcoma was diagnosed in 12.6% of 683 dogs during "
           "follow-up. Those neutered before one year of age had about a one in four lifetime "
           "risk and were 3.8 times (males) and 3.1 times (females) as likely to develop it as "
           "dogs left entire.",
           "Cooley 2002, PMID 12433723", IN_DOGS),
         E("A new bone lesion cannot be told apart from a deposit on the necropsy data: an older "
           "series records them together as 'skeletal sites or second primary bone lesions'.",
           "Bergman 1996, PMID 8683484, as quoted in Silver 2023, PMID 37592810", SECONDARY)),
        "any programme that clears the first tumour and then stops.",
        ("vaccine", "bone_agent", "surgery", "radiation")),
    Escape(
        "second_cancer", "A different cancer",
        NEW_TUMOUR, "a new tumour", (),
        (E("A second, unrelated cancer was found at necropsy in 10 of 83 dogs (12%).",
           "Silver 2023, PMID 37592810, doi 10.1111/vco.12927", IN_DOGS),
         E("At staging, 12 of 71 dogs had findings highly suspicious for or confirmed as a "
           "second malignancy.",
           "Crooks 2021, PMID 33629412, doi 10.1111/vru.12959", IN_DOGS)),
        "nothing aimed at this tumour touches it. It counts against the horizon all the same.",
        ()),
    # =========================================================================== DEATH MODES
    Escape(
        "limb_pain_and_fracture", "Pain and fracture at the primary",
        DEATH_MODE, "harm from the disease", (Site.PRIMARY, Site.KEPT_LIMB),
        (E("After focused radiation instead of surgery the bone broke in 41% of 123 dogs, and in "
           "23%, 35% and 57% by how much bone the scan showed destroyed.",
           "Martin 2021, PMID 33403752, doi 10.1111/vco.12674; Martin 2022, PMID 34672060, "
           "doi 10.1111/vru.13033", IN_DOGS),
         E("With palliative radiation alone, median survival was 109 to 119 days in 165 dogs.",
           "Ringdahl-Mayland 2022, PMID 35619604, doi 10.3389/fvets.2022.892297", IN_DOGS)),
        "every plan that keeps the limb: the bone can fail even where the tumour is dead.",
        ("surgery", "bone_agent", "radiation", "local_ablation")),
    Escape(
        "breathing_failure", "Breathing failure from deposits in the lung",
        DEATH_MODE, "harm from the disease", (Site.LUNG, Site.PLEURA),
        (E("The lungs were the first site of visible spread in 60.8% of 162 dogs treated by "
           "amputation alone, and 54 of the 71 dogs with spread at necropsy had lung deposits.",
           "Spodnick 1992, PMID 1577656; Silver 2023, PMID 37592810, doi 10.1111/vco.12927",
           IN_DOGS),
         E("Dogs already showing spread at diagnosis lived a median of 76 days.",
           "Boston 2006, PMID 16784383, doi 10.2460/javma.228.12.1905", IN_DOGS)),
        "it is the usual way the disease kills.",
        ("surgery", "local_ablation", "delivery", "checkpoint_cytokine")),
    Escape(
        "skeletal_events", "Fracture and spinal cord pressure from deposits in other bones",
        DEATH_MODE, "harm from the disease", (Site.DISTANT_BONE, Site.VERTEBRA),
        (E("9 of 19 dogs on chemotherapy were put to sleep for deposits in bone.",
           "Berg 1992, PMID 1639715", IN_DOGS),
         E("Radiation to a deposit in a vertebra gave pain control for a median of 77 days and "
           "survival of 139 days in 9 dogs.",
           "Swift 2018, PMID 29181871, doi 10.1111/vco.12362", IN_DOGS)),
        "a dog that has already lost a limb cannot spare another.",
        ("radiation", "bone_agent", "radionuclide", "surgery")),
    Escape(
        "heart_failure", "Rhythm failure and fluid around the heart",
        DEATH_MODE, "harm from the disease", (Site.MYOCARDIUM, Site.PERICARDIUM),
        (E("The heart was the fifth most common site at necropsy, and 3 of 26 dogs with spread "
           "in a second series had heart deposits.",
           "Silver 2023, PMID 37592810, doi 10.1111/vco.12927; Trost 2012, "
           "doi 10.1590/S0100-736X2012001200018", IN_DOGS),),
        "sudden death from a small deposit in the wrong place.",
        ()),
    Escape(
        "abdominal_organ_failure", "Failure or bleeding of an abdominal organ",
        DEATH_MODE, "harm from the disease",
        (Site.KIDNEY, Site.LIVER, Site.SPLEEN, Site.GUT_WALL),
        (E("Kidney and liver were the third and fourth most common sites at necropsy.",
           "Silver 2023, PMID 37592810, doi 10.1111/vco.12927", IN_DOGS),
         E("Six dogs with liver deposits lived a mean of 35 days after they were found; three "
           "had no lung deposits.",
           "Cesario 2016, PMID 27113987, doi 10.1111/avj.12435", IN_DOGS)),
        "fast once found, and easy to miss if only the chest is followed.",
        ()),
    Escape(
        "brain_signs", "Seizures and loss of function from deposits in the brain",
        DEATH_MODE, "harm from the disease", (Site.BRAIN, Site.MENINGES),
        (E("Brain deposits in 7% of Rottweilers against 0% of other breeds.",
           "McNeill 2007, PMID 19754792, doi 10.1111/j.1476-5829.2006.00116.x", IN_DOGS),),
        "rare, breed-linked, and behind a barrier.",
        ("radiation", "delivery")),
    Escape(
        "painful_eye", "A painful, blind eye",
        DEATH_MODE, "harm from the disease", (Site.EYE,),
        (E("One reported dog.", "Yoshikawa 2008, PMID 18772558, doi 10.1292/jvms.70.825",
           IN_DOGS),),
        "removing the eye is not accepted, so the deposit has to be treated in place.",
        ("radiation", "delivery")),
    Escape(
        "limb_swelling_from_lung_disease", "Painful swelling of the legs driven by lung deposits",
        DEATH_MODE, "harm from the disease", (Site.LUNG,),
        (E("Seen in 2 of 54 dogs with lung deposits; in one reported dog it resolved after the "
           "lung deposit was destroyed.",
           "Silver 2023, PMID 37592810, doi 10.1111/vco.12927; Mazzaccari 2017, PMID 28940654, "
           "doi 10.1111/vsu.12723", IN_DOGS),),
        "pain that drug treatment of the lung disease does not quickly relieve.",
        ("local_ablation", "surgery")),
    Escape(
        "harm_from_drugs_and_radiation", "Harm from the drugs and the radiation",
        DEATH_MODE, "harm from the treatment", (),
        (E("Low white cell counts limited the dose of carboplatin.",
           "Bergman 1996, PMID 8683484, doi 10.1111/j.1939-1676.1996.tb02031.x", IN_DOGS),
         E("Side effects of any grade in 48.4% of dogs on six doses of carboplatin and 60.8% to "
           "75.8% on the other protocols.",
           "Selmic 2014, PMID 24512451, doi 10.1111/jvim.12313", IN_DOGS),
         E("3 of 45 dogs admitted to hospital for gut signs; no deaths from chemotherapy.",
           "Santamaria 2019, PMID 31298641, doi 10.2460/javma.255.3.345", IN_DOGS),
         E("A checkpoint antibody: grade 4 fall in platelets in 1 of 12 dogs.",
           "Maekawa 2023, PMID 37792729, doi 10.1371/journal.pone.0291727", IN_DOGS),
         E("A live bacterial vaccine: the vaccine strain was grown from 4 of 49 dogs.",
           "Musser 2021, PMID 32729979, doi 10.1111/vco.12642", IN_DOGS),
         E("Daily low-dose cyclophosphamide: stopped for bladder inflammation in 11 of 19 dogs.",
           "Matsuyama 2018, PMID 29772973, doi 10.2460/javma.252.11.1377", IN_DOGS)),
        "a programme that controls the tumour and injures the dog. Charged over the whole "
        "course, organ by organ, in the closing work.",
        ()),
    Escape(
        "harm_from_the_operation", "Harm from the operation, and a dog that cannot manage on "
        "three legs",
        DEATH_MODE, "harm from the treatment", (),
        (E("Limb-sparing with a metal implant: infection in 78% of 45 dogs and in 68% of 47; "
           "implant problems in 36%.",
           "Mitchell 2016, PMID 26731595, doi 10.1111/vsu.12423; Lascelles 2005, "
           "PMID 16252138, doi 10.1245/ASO.2005.01.011", IN_DOGS),
         E("31 dogs needed the limb removed after a limb-sparing operation, most often for "
           "regrowth or infection.",
           "Wustefeld-Janssens 2020, PMID 31177624, doi 10.1111/vco.12513", IN_DOGS),
         E("Amputation is advised against in dogs whose other limbs have a nerve disorder that "
           "affects walking or a significant orthopaedic problem; the same guideline reports "
           "good mobility after amputation even in large and giant dogs. The death rate of the "
           "amputation itself was NOT read this pass.",
           "2025 consensus guideline, PMID 41059462, doi 10.3389/fvets.2025.1633593", SECONDARY)),
        "the day-zero cost of local control, which differs between amputation and each "
        "limb-sparing method and has to be charged to the arm that pays it.",
        ()),
    Escape(
        "natural_lifespan", "The dog's natural lifespan",
        DEATH_MODE, "the clock", (),
        (E("Median age at diagnosis 8.3 years (83 dogs) and 8.2 years (90 dogs).",
           "Silver 2023, PMID 37592810, doi 10.1111/vco.12927; Culp 2014, PMID 25356715, "
           "doi 10.2460/javma.245.10.1141", IN_DOGS),
         E("Life expectancy at birth is 11.51 years for large dogs and 9.51 for giant dogs; a "
           "dog of any size alive at 8 has 5.94 more years on average.",
           "Montoya 2023, PMID 36896289, doi 10.3389/fvets.2023.1082102", IN_DOGS_GENERAL),
         E("From the same life table, 15.1% of ALL dogs alive at 8 reach 17 (13,204 of 87,205). "
           "Large and giant dogs do worse than that, so 15.1% is a ceiling for them.",
           "derived from Montoya 2023, PMID 36896289, doi 10.3389/fvets.2023.1082102", DERIVED)),
        "a ten-year horizon. Ten years from a diagnosis at 8.3 is 18.3 years of age, which very "
        "few large dogs reach with no cancer at all. As on the other lines, ten years is kept "
        "as the horizon the user asked for, meaning ten years ALIVE. The dog's natural lifespan "
        "is NOT a ceiling on what this programme can win -- see "
        "bone.clearance.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH, since a population lifespan figure "
        "contains this disease's own deaths and so assumes the answer. It is kept here as a "
        "route the programme must survive, which is what a programme is scored against. The "
        "life-table figures below are kept as a reported CONSEQUENCE and enter no gate.",
        ()),
)


def by_key(key: str) -> Escape:
    for e in ESCAPES:
        if e.key == key:
            return e
    raise UnknownName(f"no escape is called {key!r}")


def of_kind(kind: str) -> tuple[Escape, ...]:
    if kind not in KINDS:
        raise UnknownName(f"unknown kind {kind!r}")
    return tuple(e for e in ESCAPES if e.kind == kind)


def strength(escape: Escape) -> str:
    """The strongest kind of evidence the entry rests on. Computed from its evidence, not typed."""
    present = {ev.measured_in for ev in escape.evidence if ev.shows_it_exists}
    for s in STRENGTHS:
        if s in present:
            return s
    raise UnknownName(f"{escape.key} has no evidence of a known kind")


def rests_only_on_a_transfer(escape: Escape) -> bool:
    return strength(escape) in TRANSFERS


def applies_at(escape: Escape) -> tuple[Site, ...]:
    """The occupied sites where the entry operates. A named scope is computed from the site table."""
    occupied = _sites.occupied_sites()
    if escape.where == EVERY_OCCUPIED_SITE:
        return occupied
    if escape.where == EVERY_SITE_OUTSIDE_THE_LIMB:
        return tuple(s for s in occupied if _sites.row(s).group != "the limb")
    if isinstance(escape.where, str):
        raise UnknownName(f"{escape.key}: unknown scope {escape.where!r}")
    for s in escape.where:
        if not isinstance(s, Site):
            raise UnknownName(f"{escape.key}: {s!r} is not a Site")
        if s not in occupied:
            raise UnknownName(f"{escape.key} names {s.name}, which is not an occupied site")
    return tuple(escape.where)


def validate() -> dict:
    keys = [e.key for e in ESCAPES]
    if len(set(keys)) != len(keys):
        raise UnknownName("two escapes share a key")
    for e in ESCAPES:
        if e.kind not in KINDS:
            raise UnknownName(f"{e.key}: unknown kind {e.kind!r}")
        if e.cls not in ESCAPE_CLASSES:
            raise UnknownName(f"{e.key}: unknown class {e.cls!r}")
        if e.status not in CELL_MARKS:
            raise UnknownName(f"{e.key}: unknown status {e.status!r}")
        if not any(ev.shows_it_exists for ev in e.evidence):
            raise UnknownName(f"{e.key} has no evidence that it exists")
        for ev in e.evidence:
            if ev.measured_in not in STRENGTHS:
                raise UnknownName(f"{e.key}: unknown strength {ev.measured_in!r}")
            if not (ev.what and ev.source):
                raise UnknownName(f"{e.key}: an evidence item is empty")
        for c in e.classes_to_test:
            if c not in _candidates.CLASSES:
                raise UnknownName(f"{e.key}: {c!r} is not a treatment class in bone.candidates")
        applies_at(e)
        if e.kind == CELL_ROUTE and not applies_at(e):
            raise UnknownName(f"{e.key} is a cell route with no site")
        if e.kind == CELL_ROUTE and not e.classes_to_test:
            raise UnknownName(f"{e.key} is a cell route with no treatment class to test")
    return {"escapes": len(ESCAPES)}


# =================================================================================================
# Pass 1 guard: every class of failure is populated, or its search is on record.
# =================================================================================================

CLASSES_SEARCHED_AND_EMPTY: dict[str, str] = {}


def universe_audit() -> dict:
    validate()
    by_class = {c: tuple(e.key for e in ESCAPES if e.cls == c) for c in ESCAPE_CLASSES}
    for c in CLASSES_SEARCHED_AND_EMPTY:
        if c not in ESCAPE_CLASSES:
            raise UnknownName(f"CLASSES_SEARCHED_AND_EMPTY names an unknown class {c!r}")
    silent = [c for c, keys in by_class.items() if not keys and c not in CLASSES_SEARCHED_AND_EMPTY]
    if silent:
        raise EscapeUniverseIncomplete(f"classes with no entry and no recorded search: {silent}")
    return {"classes": len(ESCAPE_CLASSES), "by_class": by_class,
            "searched_and_empty": dict(CLASSES_SEARCHED_AND_EMPTY)}


# =================================================================================================
# Pass 2 guard: every occupied site is reached by at least one cell route.
# =================================================================================================

def every_occupied_site_has_a_route() -> dict:
    validate()
    routes_at: dict[Site, list[str]] = {s: [] for s in _sites.occupied_sites()}
    for e in of_kind(CELL_ROUTE):
        for s in applies_at(e):
            routes_at[s].append(e.key)
    bare = [s.name for s, r in routes_at.items() if not r]
    if bare:
        raise EscapeUniverseIncomplete(f"occupied sites that no cell route reaches: {bare}")
    return {s.name: len(r) for s, r in routes_at.items()}


# =================================================================================================
# Pass 3 guard: every negative result on record points at an escape.
# =================================================================================================

WHAT_EACH_NEGATIVE_TEACHES: dict[str, tuple[str, ...]] = {
    "carboplatin alternating with doxorubicin": ("not_killed_by_standard_drugs",),
    "carboplatin with gemcitabine": ("not_killed_by_standard_drugs",),
    "carboplatin as one infusion under the skin": ("not_killed_by_standard_drugs",),
    "daily low-dose cyclophosphamide after carboplatin": ("dormancy", "low_oxygen",
                                                          "harm_from_drugs_and_radiation"),
    "sirolimus added to standard care": ("spare_pathway",),
    "toceranib": ("spare_pathway", "low_oxygen"),
    "live bacterial vaccine carrying HER2": ("target_missing", "hidden_flags"),
    "inhaled interleukin-15, added to amputation and chemotherapy": (
        "treatment_blunts_immunity", "immune_desert", "nk_trigger_missing"),
    "dog adenovirus built to multiply in bone-forming cells": ("target_missing",
                                                               "spread_before_treatment"),
    "pamidronate": ("bone_shelter",),
    "radiation before limb-sparing surgery": ("spread_before_treatment",
                                              "harm_from_drugs_and_radiation"),
}


def every_negative_teaches_something() -> dict:
    validate()
    negatives = {c.name for c in _candidates.measured_negatives()}
    for name, keys in WHAT_EACH_NEGATIVE_TEACHES.items():
        if name not in negatives:
            raise UnknownName(f"{name!r} is not a negative result in bone.candidates")
        if not keys:
            raise EscapeUniverseIncomplete(f"{name!r} points at no escape")
        for k in keys:
            by_key(k)
    unexplained = sorted(negatives - set(WHAT_EACH_NEGATIVE_TEACHES))
    if unexplained:
        raise EscapeUniverseIncomplete(f"negative results that point at no escape: {unexplained}")
    return {"negatives": len(negatives)}


# ---------------------------------------------------------------------------------------------
# PASS 4: BY THE WAY A TREATMENT KILLS A CELL.
#
# The first three passes start from the disease. This one starts from the treatment, and it was
# added because a sibling line of this project found a hole that the other three cannot find: its
# ledger had no route against the natural killer cell at all, because the ledger had been built
# from the literature on T cells. Enumerating the EFFECTORS -- the distinct ways a treatment can
# kill a cell -- and asking which route blunts each one is a different cut through the same space.
#
# It found the same hole here. The T-cell row says in its own text that it does not defeat a
# killer cell, and nothing else did either; the row above it, measured in dogs with this tumour,
# is the result. An effector with no route against it is NOT hidden: it is reported as a lead for
# the closing search, because it names a way of killing this tumour has no recorded defence to.
EFFECTORS: dict[str, str] = {
    "T cell reading a flag": "kills a cell that shows a tumour fragment on the molecule T cells read",
    "natural killer cell": "kills a cell that shows stress triggers, or that has LOST that molecule",
    "scavenger cell eating the cell": "engulfs a cell that is marked, unless the cell says do not eat me",
    "antibody calling in killer cells": "an antibody on the surface recruits the dog's own killers",
    "complement": "an antibody on the surface punches holes in the membrane",
    "cytokine waking the lymphocytes": "a signalling protein raises the activity of whatever killers are present",
    "breaking both strands of DNA": "platinum, radiation and radionuclides damage DNA past repair",
    "poisoning the enzyme that unwinds DNA": "anthracyclines trap the enzyme and break the strand",
    "blocking the machinery of division": "spindle and division-checkpoint drugs kill a cell as it divides",
    "blocking a signal the cell depends on": "a kinase inhibitor removes a growth or survival signal",
    "forcing the cell to kill itself": "a drug releases the cell's own death programme directly",
    "blocking the export of the cell's own brakes": "traps tumour-suppressor proteins in the nucleus",
    "starving a dependency the cell cannot make": "removes a building block the cell cannot synthesise",
    "taking away the bone the tumour feeds on": "blocks the bone-dissolving cells the tumour recruits",
    "cutting the cell out": "the operation removes the tissue the cells are in",
    "heating or freezing the cell": "ablation destroys the tissue in a defined volume",
    "a virus multiplying inside the cell": "an engineered virus bursts the cell and shows it to immunity",
    "stopping the cell dividing without killing it": "differentiation and arrest agents hold rather than clear",
    "cutting off the blood supply": "removes oxygen and nutrients from the tissue",
}

# Which recorded routes blunt or defeat each effector. Empty means: searched this pass and no
# route in the ledger defeats it, which is a lead, not an omission.
EFFECTOR_ROUTES: dict[str, tuple[str, ...]] = {
    "T cell reading a flag": ("hidden_flags", "immune_desert", "immune_brakes",
                              "treatment_blunts_immunity", "helper_scavengers", "many_clones"),
    "natural killer cell": ("nk_trigger_missing", "decoy_ligands", "immune_desert",
                            "immune_brakes", "treatment_blunts_immunity"),
    "scavenger cell eating the cell": ("do_not_eat_me", "helper_scavengers", "immune_desert"),
    "antibody calling in killer cells": ("target_missing", "nk_trigger_missing", "decoy_ligands",
                                         "many_clones"),
    "complement": ("complement_regulators", "target_missing", "many_clones"),
    "cytokine waking the lymphocytes": ("immune_desert", "immune_brakes",
                                        "treatment_blunts_immunity", "nk_trigger_missing"),
    "breaking both strands of DNA": ("not_killed_by_standard_drugs", "acquired_resistance",
                                     "stem_like_cells", "dormancy", "low_oxygen", "bone_shelter",
                                     "barrier_sanctuary", "many_clones"),
    "poisoning the enzyme that unwinds DNA": ("not_killed_by_standard_drugs",
                                              "acquired_resistance", "dormancy", "bone_shelter"),
    "blocking the machinery of division": ("dormancy", "stem_like_cells",
                                           "not_killed_by_standard_drugs"),
    "blocking a signal the cell depends on": ("target_missing", "spare_pathway", "many_clones",
                                             "acquired_resistance"),
    "forcing the cell to kill itself": ("acquired_resistance", "many_clones"),
    "blocking the export of the cell's own brakes": ("acquired_resistance", "barrier_sanctuary"),
    "starving a dependency the cell cannot make": ("fuel_switch",),
    "taking away the bone the tumour feeds on": ("bone_shelter", "lung_settling"),
    "cutting the cell out": ("spread_before_treatment", "kept_limb_regrowth", "lymphatic_spread",
                             "cells_in_blood"),
    "heating or freezing the cell": ("spread_before_treatment", "kept_limb_regrowth"),
    "a virus multiplying inside the cell": ("target_missing", "spread_before_treatment",
                                            "treatment_blunts_immunity"),
    "stopping the cell dividing without killing it": ("dormancy", "stem_like_cells"),
    "cutting off the blood supply": ("low_oxygen", "spread_before_treatment"),
}


# ============================================================================================
# PASS 5. The fourth pass asked whether each way of killing has ANY route against it, and every
# one of the nineteen did. That is a weaker question than it looks, because a route can defeat a
# treatment in three different places and only one of them is hard to find:
#
#   THE TARGET IS NOT THERE   -- the molecule the treatment reads is absent, lost or varies.
#   THE KILLER IS NOT THERE   -- the immune cell is absent, switched off, or working for the
#                                tumour; the drug does not arrive.
#   THE KILL ITSELF FAILS     -- the target is displayed, the killer is present and engaged, and
#                                the cell survives the step anyway.
#
# A catalogue assembled from the literature fills the first two and misses the third, because a
# paper about a treatment reports whether it worked, not which step of it the cell survived. The
# audit that finds the third kind starts from the MECHANISM of killing, not from the papers.
#
# Run on this line it found three, all of them absent from the ledger: the do-not-eat-me signal
# (named in the EFFECTORS text above -- "unless the cell says do not eat me" -- and filed as no
# row, which is the bundling fault one level up), the proteins that switch complement off, and
# the stress trigger shed as a soluble decoy. Each is now a row with its own evidence.
WHERE_THE_FAILURE_SITS: dict[str, str] = {
    "the target is not there": "the molecule the treatment reads is absent, lost or not uniform",
    "the killer is not there": "the killer is missing, switched off or working for the tumour, or "
                               "the drug does not arrive",
    "the kill itself fails": "the target is displayed and the killer is engaged, and the cell "
                             "survives the step",
}

# Every cell route, placed in one of the three. A route in two places would be a bundled row.
ROUTE_FAILS_AT: dict[str, str] = {
    "target_missing": "the target is not there",
    "hidden_flags": "the target is not there",
    "nk_trigger_missing": "the target is not there",
    "many_clones": "the target is not there",
    "immune_desert": "the killer is not there",
    "immune_brakes": "the killer is not there",
    "treatment_blunts_immunity": "the killer is not there",
    "helper_scavengers": "the killer is not there",
    "barrier_sanctuary": "the killer is not there",
    "bone_shelter": "the killer is not there",
    "low_oxygen": "the killer is not there",
    "dormancy": "the kill itself fails",
    "stem_like_cells": "the kill itself fails",
    "not_killed_by_standard_drugs": "the kill itself fails",
    "acquired_resistance": "the kill itself fails",
    "spare_pathway": "the kill itself fails",
    "fuel_switch": "the kill itself fails",
    "do_not_eat_me": "the kill itself fails",
    "complement_regulators": "the kill itself fails",
    "decoy_ligands": "the kill itself fails",
    # These four are not about a treatment failing on a cell at all: they say where the cells
    # already are when treatment starts, or how they travel. They are kept in the audit so that
    # the classification covers every row rather than the convenient ones.
    "spread_before_treatment": "the killer is not there",
    "kept_limb_regrowth": "the killer is not there",
    "lymphatic_spread": "the killer is not there",
    "cells_in_blood": "the killer is not there",
    "lung_settling": "the kill itself fails",
}


# Three of the nineteen ways of killing CANNOT fail with the target displayed, because they read
# no target: an operation, an ablation and cutting off the blood supply act on a volume of tissue.
# For those, "no displayed-target failure on record" is not applicable rather than a lead, and
# mixing the two would repeat the fault a sibling line found when "not applicable" and "out of
# scope" shared one mark: two different verdicts reading as one.
NO_TARGET_TO_DISPLAY = (
    "cutting the cell out", "heating or freezing the cell", "cutting off the blood supply",
)


def where_each_way_of_killing_fails() -> dict:
    """Pass 5. Raise if a route is unclassified; report which effectors have no displayed-target
    failure recorded against them.

    An effector with no route of the third kind is NOT an error and does not raise: it may be
    true that nothing in the record survives that kind of killing with its target displayed. It
    is reported, because that is where an added agent is most likely to work, and because the
    opposite case -- an effector that already has one -- is where an agent of that class needs a
    partner rather than a higher dose.
    """
    validate()
    routes = {e.key for e in of_kind(CELL_ROUTE)}
    unclassified = sorted(routes - set(ROUTE_FAILS_AT))
    if unclassified:
        raise EscapeUniverseIncomplete(
            f"routes never placed against a step of the kill: {unclassified}")
    for key, place in ROUTE_FAILS_AT.items():
        by_key(key)
        if place not in WHERE_THE_FAILURE_SITS:
            raise UnknownName(f"{key}: {place!r} is not one of the three places a kill fails")
    out = {}
    for effector, keys in EFFECTOR_ROUTES.items():
        by_place = {p: tuple(k for k in keys if ROUTE_FAILS_AT[k] == p)
                    for p in WHERE_THE_FAILURE_SITS}
        out[effector] = by_place
    for name in NO_TARGET_TO_DISPLAY:
        if name not in EFFECTORS:
            raise UnknownName(f"{name!r} is not a listed way of killing a cell")
    no_displayed = tuple(sorted(n for n, d in out.items()
                                if not d["the kill itself fails"]
                                and n not in NO_TARGET_TO_DISPLAY))
    counts = {p: sum(1 for k in ROUTE_FAILS_AT
                     if k in routes and ROUTE_FAILS_AT[k] == p) for p in WHERE_THE_FAILURE_SITS}
    return {"routes_by_where_the_failure_sits": counts,
            "by_way_of_killing": out,
            "ways_of_killing_with_no_displayed_target_failure": no_displayed,
            "ways_of_killing_with_no_target_to_display": NO_TARGET_TO_DISPLAY}


def every_effector_has_a_route() -> dict:
    """Pass 4. Raise if a way of killing was never audited; report the ones with no route.

    A missing effector is a hole in the audit and raises. An effector that was audited and has
    no route against it is a LEAD: the ledger records no way this tumour survives that kind of
    killing, so it is where the closing search should start.
    """
    validate()
    for name in EFFECTOR_ROUTES:
        if name not in EFFECTORS:
            raise UnknownName(f"{name!r} is not a listed way of killing a cell")
        for key in EFFECTOR_ROUTES[name]:
            by_key(key)
    missing = sorted(set(EFFECTORS) - set(EFFECTOR_ROUTES))
    if missing:
        raise EscapeUniverseIncomplete(f"ways of killing never audited against the ledger: {missing}")
    leads = tuple(sorted(n for n, keys in EFFECTOR_ROUTES.items() if not keys))
    covered = {n: len(keys) for n, keys in EFFECTOR_ROUTES.items() if keys}
    unused = sorted({e.key for e in of_kind(CELL_ROUTE)}
                    - {k for keys in EFFECTOR_ROUTES.values() for k in keys})
    return {"ways_of_killing": len(EFFECTORS), "routes_against_each": covered,
            "with_no_route_against_them": leads, "routes_no_effector_reaches": tuple(unused)}


# Looked at and deliberately NOT given an entry of their own, with the reason.
CONSIDERED_AND_NOT_ENTERED = (
    ("how the tumour keeps its chromosome ends long",
     "measured (enzyme-based in 73% of 67 tumours, the other mechanism in 10 of 50) and carried "
     "as evidence under 'the target is missing on some of the cells'. It becomes a route of its "
     "own only if a treatment aimed at one mechanism is proposed."),
    ("how well the cell repairs damage to its DNA",
     "not searched as a separate item; it is one of the mechanisms inside 'cells the standard "
     "drugs never kill' and will be sourced with the kill rates."),
    ("seeding of tumour along a biopsy track or a surgical wound",
     "not searched this pass. It matters only when the limb is kept and belongs with the "
     "limb-sparing axis of the closing work."),
)

SEARCHED_AND_NOTHING_FOUND = (
    "tumour cells in the marrow of dogs with this case (the route is carried on human figures)",
    "loss of the flag-showing molecule in dogs with this tumour (carried on human figures)",
    "regrowth in the amputation bed after the whole limb is removed",
)

# =================================================================================================
# Things the closing work may NOT turn into a test-gated branch. Each is carried as a spread to be
# swept, with what is known about that spread.
# =================================================================================================

MAY_NOT_BECOME_A_GATE = (
    ("whether the regional lymph node holds tumour", "10 of 228 dogs (Hillers 2005, PMID 15844430)"),
    ("whether a given surface target is on the tumour",
     "'most' tumours for one target (Cao 2024, PMID 38554158); 8 of 11 primaries and 2 of 8 lung "
     "deposits for another (Fan 2008, PMID 18466248)"),
    ("which of the three immune types the tumour is", "three types (Patkar 2024, PMID 39412757); "
                                                      "shares not read this pass"),
    ("whether the tumour still shows its flags to T cells",
     "between 6% and 88% affected in two human series that disagree (Sundara 2017, "
     "PMID 27853827; Tsukahara 2006, PMID 16995877)"),
    ("whether the tumour will respond to chemotherapy",
     "a predictor built for this failed prospectively (Gustafson 2021, PMID 34263337)"),
    ("which way the tumour keeps its chromosome ends long",
     "73% of 67 one way (Kow 2008, PMID 18761602); 10 of 50 the other (Bicanova 2021, "
     "PMID 33211388)"),
)

# =================================================================================================
# FACTS THAT SHAPE THE CLOSING WORK. Not escapes: constraints on how any answer has to be built.
# =================================================================================================

@dataclass(frozen=True)
class StructuralFact:
    name: str
    statement: str
    evidence: str
    consequence: str


STRUCTURAL_FACTS: tuple[StructuralFact, ...] = (
    StructuralFact(
        "A site that responds is not a site that is clear, and in bone it is hardest to tell",
        "Where the limb is kept, the local treatment succeeds by every measure a clinician can "
        "see and the tumour still comes back in the field: regrowth in up to 28% of dogs across "
        "the earlier series, 24% of 45 dogs with a metal implant, and 2 of 8 dogs in a small "
        "graft series. In the 80-dog randomised trial of a drug-releasing implant at the site, "
        "the only thing that predicted local failure once the other factors were weighed was "
        "whether the removal had been complete. Disease-free limb salvage in a prospective "
        "comparison of two techniques was 70%, against 85% of limbs kept. After focused radiation "
        "rather than surgery the bone broke in 41% of 123 dogs, which is a treated lesion that "
        "cannot be read on an image.",
        "Withrow 2004, PMID 15231525, doi 10.1245/ASO.2004.10.008; Mitchell 2016, PMID 26731595, "
        "doi 10.1111/vsu.12423; Hodge 2011, PMID 21311080, doi 10.5326/JAAHA-MS-5504; Liptak "
        "2006, PMID 16911152, doi 10.1111/j.1532-950X.2006.00185.x; Martin 2021, PMID 33403752, "
        "doi 10.1111/vco.12674.",
        "Every verdict on this line asks whether a site CLEARS, never whether it responds. For "
        "the limb that means the question is completeness of removal, not shrinkage, and an "
        "image of a treated bone lesion is the weakest evidence in the table: mineral that is "
        "dying and mineral that holds tumour look alike. A sibling line measured the same thing "
        "in another disease with a randomised comparison, 76% against 21% complete response and "
        "one-year disease-free 23.8% against 7.7%, with local failure 70% in the better arm."),
    StructuralFact(
        "Removing the primary does not by itself lengthen life",
        "With amputation and nothing else, median survival was 19.2 weeks (134 days) in 162 "
        "dogs, and 72.5% died of spread that was already under way.",
        "Spodnick 1992, PMID 1577656. Another line of this project cites the same figure through "
        "a later paper that quotes it (Barnard 2007, PMID 17571994); the primary source is the "
        "one given here.",
        "Local control is a comfort and fracture problem. The kill problem is everywhere else."),
    StructuralFact(
        "What standard care achieves",
        "Amputation with carboplatin: relapse at a median of 180 days and death at 282 days in "
        "the standard arm of the 324-dog randomised trial; 291 and 284 days across 470 dogs; "
        "257 and 321 days in 48 dogs; relapse at 425 days in one arm of a 50-dog randomised "
        "trial.",
        "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315; Selmic 2014, "
        "PMID 24512451, doi 10.1111/jvim.12313; Bergman 1996, PMID 8683484, "
        "doi 10.1111/j.1939-1676.1996.tb02031.x; Skorupski 2016, PMID 24118677, "
        "doi 10.1111/vco.12069.",
        "The comparator is a whole survival curve, not one median, and it is fixed in the "
        "closing work. The series disagree by more than a factor of two on time to relapse."),
    StructuralFact(
        "The two ways of treating the limb give two different site tables",
        "Amputation removes the whole bone and leaves an amputation bed in which no regrowth "
        "has been reported. Keeping the limb leaves a row that regrows in up to a quarter of "
        "dogs, breaks in 41% after focused radiation, and is infected in 68% to 78% after an "
        "implant.",
        "bone.sites, rows AMPUTATION_BED and KEPT_LIMB, with the sources given there.",
        "Limb-sparing is a real axis and is not free: it adds rows and day-zero costs that "
        "amputation does not have, and amputation has costs limb-sparing does not."),
    StructuralFact(
        "The immune system can hold this disease, and this is measured",
        "A scavenger-cell activator lengthened survival in two randomised trials (222 against "
        "77 days; 14.4 against 9.8 months). Dogs whose limb-sparing implant became infected "
        "were less than half as likely to die (hazard ratio 0.446), and lived 685 against 289 "
        "days in a second series. Without any chemotherapy, a vaccine-and-T-cell programme left "
        "5 dogs alive past 730 days.",
        "MacEwen 1989, PMID 2733037, doi 10.1093/jnci/81.12.935; Kurzman 1995, PMID 9815961; "
        "Lascelles 2005, PMID 16252138, doi 10.1245/ASO.2005.01.011; Liptak 2006, "
        "PMID 16911152, doi 10.1111/j.1532-950X.2006.00185.x; Flesner 2020, PMID 32649801, "
        "doi 10.1111/jvim.15852.",
        "Immune treatments are not a speculative class here. Their timing against chemotherapy "
        "is itself measured and has to be respected."),
    StructuralFact(
        "Ten years is longer than the natural life left to the dog",
        "Median age at diagnosis is 8.3 years; life expectancy at birth is 11.51 years for "
        "large dogs and 9.51 for giant dogs.",
        "Silver 2023, PMID 37592810, doi 10.1111/vco.12927; Montoya 2023, PMID 36896289, "
        "doi 10.3389/fvets.2023.1082102.",
        "A programme is scored against the dog's natural lifespan, with ten years kept as the "
        "conservative stand-in for cure."),
)

# =================================================================================================
# THE HEADLINE. A decidable conjunction (rule 12), which today decides nothing: every cell is
# NOT YET SCORED. CELL_STATUS is empty on purpose and is the only place a verdict can be typed.
# =================================================================================================

# (escape key, Site) -> one of CELL_MARKS. A cell absent from this table is NOT YET SCORED.
CELL_STATUS: dict[tuple[str, Site], str] = {}


def cells() -> tuple[tuple[str, Site], ...]:
    """Every cell-route-by-site cell that has to be closed."""
    validate()
    return tuple((e.key, s) for e in of_kind(CELL_ROUTE) for s in applies_at(e))


def cell_status(key: str, site: Site, table: dict | None = None) -> str:
    table = CELL_STATUS if table is None else table
    if (key, site) not in cells():
        raise UnknownName(f"({key}, {getattr(site, 'name', site)}) is not a cell of the ledger")
    mark = table.get((key, site), NOT_YET_SCORED)
    if mark not in CELL_MARKS:
        raise UnknownName(f"({key}, {site.name}): unknown mark {mark!r}")
    return mark


def validate_cell_status(table: dict | None = None) -> dict:
    """Refuse a verdict typed for a cell that does not exist, or with a mark that is not defined."""
    table = CELL_STATUS if table is None else table
    known = set(cells())
    for (key, site), mark in table.items():
        if (key, site) not in known:
            raise UnknownName(f"a verdict is typed for ({key}, {getattr(site, 'name', site)}), "
                              f"which is not a cell of the ledger")
        if mark not in CELL_MARKS:
            raise UnknownName(f"({key}, {site.name}): unknown mark {mark!r}")
    return {"cells_with_a_typed_verdict": len(table)}


def claims_closed(table: dict | None = None) -> tuple[tuple[str, str], ...]:
    table = CELL_STATUS if table is None else table
    validate_cell_status(table)
    return tuple((k, s.name) for (k, s) in cells() if cell_status(k, s, table) == CLOSED)


def conjunction(table: dict | None = None) -> dict:
    """Every cell CLOSED, PARTIALLY CLOSED, OPEN or NOT YET SCORED, and the one-line verdict.

    The disease is closed only if EVERY cell is CLOSED, every new-tumour entry and every death
    mode is answered, and the programme passes the whole-course harm limit. One cell that is not
    CLOSED is enough for the verdict to be NOT CLOSED. There are no odds in this function.
    """
    table = CELL_STATUS if table is None else table
    validate_cell_status(table)
    all_cells = cells()
    counts = {m: 0 for m in CELL_MARKS}
    for k, s in all_cells:
        counts[cell_status(k, s, table)] += 1
    others = [e for e in ESCAPES if e.kind != CELL_ROUTE]
    others_answered = [e.key for e in others if e.status == CLOSED]
    closed = (counts[CLOSED] == len(all_cells)) and len(others_answered) == len(others)
    if counts[NOT_YET_SCORED] == len(all_cells):
        verdict = "NOT CLOSED: nothing has been scored yet"
    elif closed:
        verdict = "CLOSED"
    else:
        verdict = "NOT CLOSED"
    return {
        "verdict": verdict,
        "cell_routes": len(of_kind(CELL_ROUTE)),
        "occupied_sites": len(_sites.occupied_sites()),
        "cells": len(all_cells),
        "cells_by_mark": counts,
        "new_tumour_entries": len(of_kind(NEW_TUMOUR)),
        "death_modes": len(of_kind(DEATH_MODE)),
        "entries_outside_the_grid_answered": len(others_answered),
    }


def headline() -> dict:
    validate()
    by_strength: dict[str, int] = {}
    for e in ESCAPES:
        by_strength[strength(e)] = by_strength.get(strength(e), 0) + 1
    return {
        "entries": len(ESCAPES),
        "cell_routes": len(of_kind(CELL_ROUTE)),
        "new_tumour_entries": len(of_kind(NEW_TUMOUR)),
        "death_modes": len(of_kind(DEATH_MODE)),
        "by_strongest_evidence": by_strength,
        "resting_only_on_a_transfer": tuple(e.key for e in ESCAPES if rests_only_on_a_transfer(e)),
        "conjunction": conjunction(),
    }


def findings() -> dict:
    return {
        "headline": headline(),
        "pass_1_classes": universe_audit(),
        "pass_2_sites": every_occupied_site_has_a_route(),
        "pass_3_negatives": every_negative_teaches_something(),
        "pass_4_effectors": every_effector_has_a_route(),
        "pass_5_where_the_kill_fails": where_each_way_of_killing_fails(),
    }
