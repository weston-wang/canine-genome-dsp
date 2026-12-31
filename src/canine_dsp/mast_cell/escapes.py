"""Every way this disease gets past a treatment. Built from the literature BEFORE any closing work.

A route here is a REASON a treatment fails, not a drug name. Each one says what it defeats, what it is known to
spare, how often it is present and how good the evidence is. The closing code may only claim to have closed routes
this table declares, and `check()` fails if a route cites a number or a source that is not registered.

FIVE LEVELS, because they are computed differently:

    whole tumour   every cell has it (KIT status, grade, a pump, a missing receptor). A STRATUM: it gets a prior and
                   the verdict is reported both ways. Nothing is gated on testing for it.
    subclone       a minority of cells has it. A SUPPLY calculation: present once cells times frequency reaches one.
    anatomy        the cells are where the treatment is not aimed, or cannot reach.
    host           the dog, the schedule or the pharmacy fails the drug (exposure, timing, dose intensity).
    disease harm   the tumour injures the dog without growing, by what its cells release. Charged to the DISEASE.

A SEVENTH FAMILY IS NOT AN ESCAPE OF THE TUMOUR AT ALL: two treatments that defeat or endanger each other. They are
listed because a programme that ignores them closes on paper and not in the dog.

EVIDENCE STRENGTH, kept apart on purpose:

    dogs, this disease     counted in dogs with this tumour
    canine cells           shown in canine tumour cell lines or tissue, not as a clinical frequency
    other dogs             measured in dogs without this tumour
    class                  true of the drug class or of tumours generally; no figure for this disease anywhere
"""

from __future__ import annotations

from dataclasses import dataclass

from .evidence import fact
from .sources import SOURCES

# The classes of treatment a route can defeat or spare. `agents.py` must use these keys; an unknown one raises.
CLASSES = {
    "phagocyte_checkpoint": "blockade of the do-not-eat-me signal, as a canine SIRP-alpha fusion",
    "bh3_mimetic": "a blocker of the survival proteins, given by mouth",
    "innate_cells": "natural killer cells grown from the dog and put back",
    "surgery": "surgical removal",
    "node_surgery": "removal of the draining node",
    "radiation": "radiation",
    "injected": "injected local agent (tigilanol)",
    "electro": "electric-pulse chemotherapy",
    "kit_inhibitor": "KIT kinase inhibitor (toceranib, masitinib, imatinib)",
    "vinca": "vinblastine and other spindle poisons",
    "nitrosourea": "lomustine",
    "oral_alkylator": "chlorambucil",
    "steroid": "prednisolone",
    "checkpoint": "anti-PD-1 antibody",
    "kit_antibody": "anti-KIT antibody",
    "cytokine_local": "interleukin-12 given into the tumour",
    "virus": "tumour-killing virus",
    "chaperone": "HSP90 inhibitor",
}

LEVELS = ("whole tumour", "subclone", "anatomy", "host", "disease harm", "programme")
STRENGTHS = ("dogs, this disease", "canine cells", "other dogs", "class")

G = "G. Geometry: the cells are somewhere else"
K = "K. The KIT pathway"
C = "C. Cell-killing drugs and the steroid"
R = "R. Radiation and local agents"
I = "I. The immune system"
S = "S. Supply: new clones and new tumours"
P = "P. Exposure: the drug does not get there, or not for long enough"
D = "D. Harm done by the disease itself"
X = "X. Treatments that defeat or endanger each other"


class EscapeNotDeclared(KeyError):
    """Raised when code asks about a route this table does not hold."""


@dataclass(frozen=True)
class Escape:
    key: str
    family: str
    name: str
    mechanism: str
    level: str
    strength: str
    seen: str                 # how often or how strongly, in plain words, at the strength shown
    defeats: tuple = ()
    spares: tuple = ()
    #: Classes measured to give back part of what this escape removes, and the fact carrying how much. A credit
    #: here is a structural claim -- it stops a route from striking an agent out -- so it needs its own evidence
    #: and its own swept share, and the audit reports every one of them.
    neutralised_by: tuple = ()
    neutralisation_fact: str = ""
    #: Classes this route only WEAKENS, as (treatment class, fact naming the share of its kill left behind) pairs.
    #: Empty means the route strikes every class it defeats out entirely, which is this table's default and the
    #: harsher reading. A class listed here keeps its kill at the stored share instead of losing all of it, so an
    #: entry is a structural claim and needs a derivation of its own -- see `facts.py`, "how much of an agent's
    #: kill a route LEAVES BEHIND", and `audit.routes_that_only_weaken`.
    leaves_behind: tuple = ()
    facts: tuple = ()
    sources: tuple = ()
    proxy: str = ""           # the measurable stand-in, where the thing itself is not assayed
    enriched_in: str = ""
    note: str = ""


_ALL_LOCAL = ("surgery", "node_surgery", "radiation", "injected", "electro", "virus",
              "cytokine_local")
_ALL_SYSTEMIC = ("kit_inhibitor", "vinca", "nitrosourea", "oral_alkylator", "steroid", "checkpoint", "kit_antibody",
                 "chaperone")

_ROUTES = (
    # =============================================================================================================== G
    Escape("margin_extension", G, "Cells beyond the edge of the cut",
           "Microscopic strands run past the visible mass, so a cut that looks complete leaves cells behind.",
           "anatomy", "dogs, this disease",
           "Middle-grade tumours cut incompletely and left alone regrew in 7 of 30. At sites with no spare skin the "
           "cut is incomplete most of the time (25 of 30 conjunctival tumours).",
           defeats=("surgery",), spares=("radiation", "injected", "electro", "virus", "cytokine_local"),
           facts=("local_recurrence_incomplete_middle_grade", "local_recurrence_conjunctival_primary"),
           sources=("fife2011",)),
    Escape("bed_regrowth_despite_clean_margin", G, "Regrowth in the bed after a clean cut",
           "In high-grade tumours cells sit in the surrounding skin and lymph channels beyond any margin the "
           "pathologist can see, so a clean margin does not predict control.",
           "anatomy", "dogs, this disease",
           "High grade cut out completely regrew in 14 of 39, whatever the margin width; low grade in 2 of 51.",
           defeats=("surgery", "injected", "electro", "virus", "cytokine_local"), spares=("radiation",),
           facts=("local_recurrence_complete_high_grade", "local_recurrence_complete_low_grade",
                  "local_recurrence_high_grade_stage_one"),
           sources=("moore2020", "poirier2006"),
           note="Radiation is spared on a MEASUREMENT, not on geometry alone: the bed fails in 9 of 49 dogs after a "
                "complete excision with nothing after it and in 3 of 45 when the bed is irradiated. That is also "
                "where this line's radiation depth comes from, so the two statements are the same cohort read twice "
                "and not two independent facts.",
           enriched_in="high grade"),
    Escape("site_without_spare_skin", G, "A primary where a wide cut is impossible",
           "On the muzzle, eyelid, digit, lip and around the anus there is no tissue to spare.",
           "anatomy", "dogs, this disease",
           "Muzzle tumours: local control 75% at one year and 50% at three; 8 of 9 tumour deaths were local or nodal.",
           defeats=("surgery",), spares=("radiation", "injected", "electro", "virus", "cytokine_local"),
           facts=("local_control_muzzle_one_year",), sources=("gieger2003", "elliott2016")),
    Escape("in_transit_cells", G, "Cells in the skin and lymph channels on the way to the node",
           "Tumour travels in lymphatics between the primary and its node, outside both the cut and the node.",
           "anatomy", "dogs, this disease",
           "Regional spread, swelling or ulceration was the presenting sign in 12 of 16 dogs that developed "
           "systemic disease.",
           defeats=("surgery", "node_surgery", "injected", "electro", "virus", "cytokine_local"),
           spares=("radiation",),
           sources=("okeefe1987",)),
    Escape("occult_nodal_disease", G, "A seeded node that feels normal",
           "The draining node carries tumour while still normal in size, so examination and needle sampling of an "
           "enlarged node both miss it.",
           "anatomy", "dogs, this disease",
           "48 of 94 normal-sized mapped nodes held tumour. Leaving a known-positive node in place raised the risk "
           "of progression 5.47 times and of tumour death 3.61 times.",
           defeats=("surgery", "injected", "electro", "virus"), spares=("node_surgery", "radiation"),
           facts=("occult_nodal_disease_in_normal_sized_node", "nodal_spread_at_presentation",
                  "nodal_relapse_high_grade_stage_one"),
           sources=("marconato2018", "mendez2020", "weishaar2014")),
    Escape("basin_and_bed_failure_despite_radiation", G, "Regional failure even after the bed and nodes are irradiated",
           "In the highest grade the regional burden exceeds what a standard course sterilises.",
           "anatomy", "dogs, this disease",
           "16 of 31 highest-grade dogs irradiated to scar and regional nodes with no drug were put down with "
           "regional progression, against 1 with distant spread. Across all grades the irradiated bed fails in "
           "about 1 in 15.",
           defeats=("radiation",),
           facts=("local_regional_failure_highest_grade_after_radiation", "local_recurrence_after_adjunct_radiation",
                  "local_recurrence_irradiated_bed_middle_grade"),
           enriched_in="highest grade"),
    Escape("spread_that_skips_the_node", G, "Distant spread with a clean draining node",
           "Cells enter the blood directly, so a clean node does not prove the disease is local.",
           "anatomy", "dogs, this disease",
           "TWO COHORTS DISAGREE and both are kept: 6 of 10 dogs with spleen or liver spread had a clean node in "
           "one, and no dog of 220 had distant spread without nodal spread in the other. A necropsy case seeded "
           "heart and spleen with clean nodes.",
           defeats=_ALL_LOCAL, facts=("visceral_spread_without_nodal_spread", "distant_spread_at_presentation"),
           sources=("warland2014", "yale2020")),
    Escape("viscera_marrow_and_blood", G, "Tumour in spleen, liver, marrow and blood",
           "Once cells are in the reticuloendothelial organs and the circulation no local treatment addresses them.",
           "anatomy", "dogs, this disease",
           "Spleen or liver involved in 22 of 205 dogs at staging; marrow in 7 of 157 over the course; cells in "
           "blood in 6 of 16 dogs with systemic disease. Stage four dogs lived a median of 110 days whatever the "
           "grade or KIT status.",
           defeats=_ALL_LOCAL,
           facts=("visceral_spread_at_staging", "marrow_infiltration_overall", "blood_mast_cells_in_systemic_disease"),
           sources=("pizzoni2018",)),
    Escape("cavity_fluid", G, "Cells floating in body-cavity fluid",
           "Fluid in the chest, abdomen or heart sac carries tumour cells that no blade or beam can be aimed at.",
           "anatomy", "dogs, this disease", "Case reports only (three).",
           defeats=_ALL_LOCAL, sources=("desouza2001", "yale2020", "ramdass2021")),
    Escape("barrier_sanctuary", G, "Cells behind the blood barriers of the cord and the eye",
           "Large or pumped-out drugs reach low levels behind the blood-brain and blood-aqueous barriers.",
           "anatomy", "dogs, this disease",
           "Case reports only: cord and cauda equina once, front chamber of the eye once, iris once.",
           leaves_behind=(("vinca", "barrier_kill_already_priced_by_the_reach_fraction"),
                          ("kit_antibody", "barrier_kill_already_priced_by_the_reach_fraction"),
                          ("checkpoint", "barrier_kill_already_priced_by_the_reach_fraction")),
           defeats=("vinca", "kit_antibody", "checkpoint"),
           sources=("tyrrell2001", "boostrom2014", "vonbabo2011"),
           note="Which drugs are kept out is a class statement here; the access figures are sourced in the closing work."),
    Escape("low_grade_label_high_grade_behaviour", G, "A tumour graded low that behaves as high",
           "Grade is read from one section of one tumour, and behaviour varies inside a grade.",
           "whole tumour", "dogs, this disease",
           "44 of 295 low-grade tumours had already spread at first staging. One-year survival inside the middle "
           "grade splits 94% against 46% on re-grading. A well-differentiated nodule seeded the abdomen in seven months.",
           defeats=("surgery", "node_surgery", "radiation"), facts=("any_spread_at_presentation_low_grade",),
           sources=("sabattini2015", "desouza2001", "stefanello2024"),
           note="Why grade is a PRIOR with verdicts both ways and never a gate: a de-escalated low-grade programme "
                "has to hold for the dog whose label is wrong."),

    # =============================================================================================================== K
    Escape("kit_not_the_driver", K, "The tumour does not depend on KIT",
           "About three quarters carry no KIT alteration, so switching KIT off removes a signal the cell can do "
           "without. This is the generic escape of the whole axis.",
           "whole tumour", "dogs, this disease",
           "KIT altered in 50 of 191. The duplication is rare in the lowest grade (1 of 12) and in the form under "
           "the skin (12 of 216). In one randomised trial KIT status did not predict response; in another the "
           "survival gain from masitinib was concentrated in mutant tumours.",
           leaves_behind=(("kit_inhibitor", "kinase_kill_left_in_a_dog_without_the_lesion"),),
           defeats=("kit_inhibitor",),
           spares=("vinca", "nitrosourea", "oral_alkylator", "steroid", "radiation", "surgery"),
           facts=("kit_altered", "kit_duplication_lowest_grade", "kit_duplication_middle_grade",
                  "kit_duplication_highest_grade", "kit_exon11_subcutaneous_form", "stem_cell_factor_high_in_tumour"),
           sources=("weishaar2018", "hahn2008"),
           note="Partly offset: 5 of 7 tumours make the KIT ligand themselves, and toceranib also blocks the "
                "blood-vessel receptors, which is why unmutated tumours still respond."),
    Escape("activating_mutation_not_inhibited", K, "A KIT mutation the drug does not switch off",
           "Some activating mutations outside the common duplication hold the kinase in a shape toceranib cannot bind.",
           "whole tumour", "canine cells",
           "6 of 21 constitutively active canine KIT mutants were not suppressed by toceranib when expressed in "
           "cells (a Japanese grant report, so carried as a prior of 10 to 45%, not as a rate).",
           defeats=("kit_inhibitor",), spares=("vinca", "nitrosourea", "kit_antibody"),
           facts=("activating_kit_mutation_not_inhibited_fraction",), sources=("kakenhi19h03131",)),
    Escape("second_kit_mutation", K, "A second KIT mutation that blocks the drug",
           "A further change in the drug-binding pocket or the activation loop stops the inhibitor binding while "
           "KIT stays switched on.",
           "subclone", "dogs, this disease",
           "Found in two treated dogs (one a gatekeeper change under imatinib, one beside the first mutation under "
           "masitinib) and in every resistant cell line made. One resistance mutation was already present in an "
           "untreated tumour at 0.78% of reads (grant report: a prior, not a rate).",
           defeats=("kit_inhibitor",), spares=("vinca", "nitrosourea", "radiation", "surgery"),
           facts=("secondary_kit_mutation_shown_in_a_treated_dog", "resistant_kit_subclone_fraction"),
           sources=("halsey2014", "kurita2019", "kobayashi2015", "kakenhi19h03131"),
           note="All three toceranib-resistant lines stayed sensitive to vinblastine and lomustine. One of the two "
                "dogs did not respond to vinblastine either."),
    Escape("kit_overproduction", K, "More KIT protein than the drug can cover",
           "The cell stops tagging KIT for disposal, the protein lasts longer and outnumbers the drug.",
           "whole tumour", "canine cells",
           "Shown in an imatinib-resistant canine line with no new mutation, and it REVERSED when the drug was "
           "withdrawn. Also present in toceranib-resistant lines.",
           defeats=("kit_inhibitor",), spares=("vinca", "nitrosourea"), sources=("kobayashi2017", "halsey2014"),
           note="Reversible on withdrawal, so a break in dosing is a real lever here, not only a toxicity concession."),
    Escape("signal_below_kit", K, "Growth signalling switched on below KIT",
           "The pathway downstream stays active with KIT fully suppressed, so no KIT drug of any kind can work.",
           "subclone", "canine cells",
           "Shown in a canine line pushed to high imatinib resistance: ERK stayed active with KIT off, and a "
           "second-line kinase inhibitor did not reverse it.",
           defeats=("kit_inhibitor", "kit_antibody"), spares=("vinca", "nitrosourea", "radiation"),
           sources=("kobayashi2015", "kakenhi15h04601")),
    Escape("other_drivers", K, "Driver mutations outside KIT",
           "Other genes carry the growth signal.",
           "whole tumour", "dogs, this disease",
           "Somatic mutations in 87 genes; a G-protein gene in 14 of 81. The blood-vessel receptor is activated "
           "in tumours with worse outcome.",
           defeats=("kit_inhibitor",), facts=("gnb1_mutated",), sources=("vozdova2020", "thompson2016")),

    # =============================================================================================================== C
    Escape("efflux_pump", C, "Pumps that throw the drug back out",
           "Membrane pumps export vinblastine, taxanes and steroids before they act.",
           "whole tumour", "dogs, this disease",
           "One or other pump in 14 of 54 tumours. Commonest in the LOWEST grade (5 of 15), absent in the highest "
           "(0 of 8). Working pumps in two of three canine lines. The kinase class is spared on a MEASUREMENT IN "
           "THIS DISEASE, not on judgement: the C2 mastocytoma line and all three of its toceranib-resistant "
           "sublines showed minimal P-glycoprotein activity and NO FUNCTIONAL P-gp, so resistance to the kinase "
           "inhibitor arose there without this pump.",
           defeats=("vinca", "steroid"), spares=("nitrosourea", "oral_alkylator", "radiation", "surgery", "kit_inhibitor"),
           facts=("efflux_pump_either_positive", "efflux_pump_pgp_positive", "efflux_pump_mrp_positive",
                  "efflux_pump_pgp_positive_lowest_grade", "efflux_pump_pgp_positive_middle_grade",
                  "efflux_pump_pgp_positive_highest_grade"),
           sources=("nakaichi2007", "halsey2014"), enriched_in="low grade",
           note="Toceranib-resistant lines had no working pump, so the pump and KIT resistance are separate routes."),
    Escape("steroid_receptor_low", C, "Too little steroid receptor",
           "Prednisolone kills through its receptor; tumours with little of it do not respond.",
           "whole tumour", "dogs, this disease",
           "4 of 15 tumours did not respond to prednisolone, and receptor expression was lower in those.",
           defeats=("steroid",), spares=("vinca", "nitrosourea", "kit_inhibitor", "radiation"),
           facts=("steroid_nonresponse_low_receptor",)),
    Escape("cells_not_dividing", C, "Cells that are not dividing when the drug is there",
           "Vinblastine kills only at division. In a tumour with few mitoses most cells are out of reach on any day.",
           "whole tumour", "dogs, this disease",
           "Survival splits at 5 mitoses per ten fields (70 months below, 2 months above), and most low-grade "
           "tumours sit below it. Adding drugs to surgery in low-grade nodal disease bought nothing: 0 of 31 "
           "relapsed without them and 9 of 42 with them.",
           defeats=("vinca",), spares=("steroid", "kit_inhibitor", "surgery", "radiation", "injected"),
           sources=("romansik2007", "marconato2020", "scase2006"), enriched_in="low grade",
           proxy="mitotic count and the Ki-67 score",
           note="The same property makes low grade slow, so the route needs little kill; it removes the drug, not the option."),
    Escape("alkylation_repair", C, "Repair of the damage lomustine does",
           "A repair enzyme removes the lesion lomustine puts on DNA.",
           "whole tumour", "class",
           "Not measured in this disease in any species. Consistent with it: lomustine shrank 8 of 19 tumours in an "
           "open single-arm study and about 1 in 10 in a blinded randomised one, with 1 in 100 confirmed.",
           defeats=("nitrosourea",), spares=("vinca", "kit_inhibitor", "radiation"),
           facts=("lomustine_response_single_arm", "lomustine_observed_response_randomised",
                  "lomustine_confirmed_response_randomised")),
    Escape("death_threshold_raised", C, "Cells that take the damage and do not die",
           "Raised survival proteins let a damaged cell live.",
           "whole tumour", "class",
           "No frequency in this disease. One survival protein tested in 121 tumours did not track outcome.",
           defeats=("vinca", "nitrosourea", "oral_alkylator", "steroid", "radiation"), sources=("scase2006",),
           note="Carried as the UNEXPLAINED share of each drug's non-response, so it is counted even though it has no rate of its own."),

    # =============================================================================================================== R
    Escape("radiation_resistance", R, "Cells that survive the radiation dose",
           "Loss of a tumour-suppressor raises survival after irradiation.",
           "whole tumour", "canine cells",
           "Blocking it raised survival of irradiated canine tumour cells, and staining for it is lower in high "
           "grade. Surviving fraction at 2 Gy ranges from 0.19 to 0.93 across 27 canine tumour lines.",
           defeats=("radiation",), spares=("surgery", "kit_inhibitor", "vinca"),
           sources=("makii2020", "maeda2016", "shiomitsu2016"), enriched_in="high grade"),
    Escape("regrowth_between_fractions", R, "Regrowth between radiation sessions",
           "A course stretched over more days lets survivors divide between sessions.",
           "host", "dogs, this disease",
           "Courses longer than 22 days gave 12 months free of disease against more than 50 months for shorter ones.",
           defeats=("radiation",), sources=("ladue1998",),
           note="A schedule property, so it is closed by the schedule, not by another drug."),
    Escape("local_agent_incomplete", R, "A local agent that does not clear every treated tumour",
           "Injected or pulsed drug misses part of the mass, or the mass is too large.",
           "anatomy", "dogs, this disease",
           "The injected agent cleared 61 of 81 tumours with one dose; of those cleared, 57 of 64 stayed clear at "
           "a year in the trial and 64% in everyday use. Electric-pulse chemotherapy cleared 27 of 27 low-grade "
           "tumours and 5 of 12 high-grade ones.",
           defeats=("injected", "electro", "virus"), spares=("surgery", "radiation"),
           facts=("injected_agent_complete_response_one_dose", "injected_agent_site_clear_at_one_year_trial",
                  "injected_agent_site_clear_at_one_year_field", "electrochemotherapy_complete_response_low_grade",
                  "electrochemotherapy_complete_response_high_grade"),
           enriched_in="high grade"),

    # =============================================================================================================== I
    Escape("few_killer_cells_to_release", I, "Too few exhausted T cells for a checkpoint antibody to release",
           "The antibody frees T cells already in the tumour; where there are almost none it has nothing to free.",
           "whole tumour", "dogs, this disease",
           "A median of one PD-1-positive cell per field in high grade and none in low grade. The sponsor's trial "
           "reported 12 of 26 responses; an independent one with radiation saw 13 of 18 progress at a median of 116 days.",
           defeats=("checkpoint", "cytokine_local"),
           facts=("pd1_positive_cells_per_hotspot_field_high_grade", "checkpoint_antibody_response_sponsor_trial",
                  "checkpoint_antibody_with_radiation_progressed"),
           sources=("costa2022",)),
    Escape("other_brakes", I, "Brakes other than the one the antibody blocks",
           "The tumour carries a second checkpoint and feeds on tryptophan, each of which stops T cells by itself.",
           "whole tumour", "dogs, this disease",
           "PD-L1 and CTLA-4 moderate to intense in 10 of 10 high-grade tumours; the tryptophan-destroying enzyme "
           "in 3 of 3 canine lines.",
           defeats=("checkpoint", "cytokine_local"), facts=("line_expresses_tryptophan_catabolism",),
           sources=("talavera2023", "matsuda2021")),
    Escape("suppressor_cells_recruited", I, "Suppressor cells drawn in by the treatment",
           "Local immune stimulation is followed by a rise in regulatory T cells.",
           "host", "dogs, this disease",
           "Regulatory T cells were up four weeks after interleukin-12 gene transfer with electric-pulse chemotherapy.",
           defeats=("cytokine_local", "checkpoint"), sources=("salvadori2017",)),
    Escape("hidden_from_t_cells", I, "Cells that stop displaying their antigens",
           "Loss of the display machinery makes a cell invisible to T cells.",
           "subclone", "class", "No figure in this disease in any species.",
           defeats=("checkpoint", "cytokine_local", "virus")),
    Escape("less_kit_on_the_surface", I, "Less KIT on the cell surface for an antibody to find",
           "In aggressive tumours KIT sits inside the cell and the membrane carries less of it.",
           "whole tumour", "dogs, this disease",
           "A cytoplasmic pattern with decreased membrane staining predicted recurrence and death in 100 dogs. "
           "Against that, the antibody produced 5 partial responses in 13 dogs regardless of mutation.",
           defeats=("kit_antibody",), facts=("kit_antibody_partial_response",), sources=("kiupel2004", "london2017"),
           proxy="the KIT staining pattern", enriched_in="high grade"),

    # =============================================================================================================== S
    Escape("new_primary", S, "A new, unrelated tumour elsewhere in the skin",
           "The dog's predisposition produces a second tumour that was never exposed to the first treatment.",
           "host", "dogs, this disease",
           "15 of 49, 14 of 45, 11 of 28 and 14 of 94 dogs in four series.",
           defeats=_ALL_LOCAL + _ALL_SYSTEMIC,
           facts=("new_skin_tumour_after_excision_high_grade", "new_skin_tumour_after_irradiated_bed",
                  "new_skin_tumour_after_incomplete_excision", "new_skin_tumour_sentinel_node_cohort"),
           note="Nothing given for the first tumour prevents it. It re-enters the table as a new primary, and each "
                "one spends the dog's lifetime treatment budget again."),
    Escape("lesions_that_differ", S, "Lesions that do not share one biology",
           "Separate primaries are separate clones, so a KIT result or a grade from one does not describe another.",
           "whole tumour", "dogs, this disease",
           "Within ONE clone the KIT status matched between primary and metastasis in 21 of 21 dogs. Between "
           "separate primaries no such series exists.",
           defeats=("kit_inhibitor",), facts=("kit_status_same_in_primary_and_metastasis",), sources=("tani2024",),
           note="The 21 of 21 is evidence AGAINST divergence inside a clone before treatment, and is recorded as such."),
    Escape("evolution_under_treatment", S, "Resistance that arises during treatment",
           "Mutation supplies resistant cells while the drug is given, even if none existed at the start.",
           "subclone", "canine cells",
           "Resistant lines emerged after seven months of exposure; in one line the resistance mutations were not "
           "detectable before treatment.",
           defeats=("kit_inhibitor",), spares=("vinca", "nitrosourea"), sources=("halsey2014", "kurita2019"),
           note="Bounds how long a kinase inhibitor may be the only thing holding a clone."),

    # =============================================================================================================== P
    Escape("under_exposure", P, "A dog that absorbs too little drug",
           "Plasma levels vary sixfold between dogs on the same dose.",
           "host", "other dogs",
           "At the label dose toceranib runs from 30 to 180 ng/mL against 40 needed; the low end sits at the "
           "threshold. At a dose a fifth lower it measured 100 to 120 at six to eight hours.",
           defeats=("kit_inhibitor",),
           facts=("toceranib_plasma_ng_ml_needed", "toceranib_plasma_ng_ml_label_dose_low_end",
                  "toceranib_plasma_ng_ml_label_dose_high_end", "toceranib_plasma_ng_ml_reduced_dose")),
    Escape("dose_lost_to_side_effects", P, "Doses skipped or cut because of side effects",
           "The drug that is stopped does not act.",
           "host", "dogs, this disease",
           "70 of 145 dogs at the label dose needed a reduction or a break, against 8 of 40 at the lower dose. "
           "Giving vinblastine with the kinase inhibitor forced its dose down by more than half.",
           defeats=("kit_inhibitor", "vinca"),
           facts=("toceranib_dose_changed_label_dose", "toceranib_dose_changed_reduced_dose",
                  "vinblastine_dose_with_toceranib_mg_m2")),

    # =============================================================================================================== D
    Escape("mediator_release_at_rest", D, "Histamine and heparin released all the time",
           "Tumour mast cells leak their granules; histamine drives stomach acid and ulcers, heparin impairs clotting.",
           "disease harm", "dogs, this disease",
           "Plasma histamine was raised in 17 dogs whatever the stage, grade or size. Ulcers in 4 of 16 dogs dying "
           "with systemic disease; clotting abnormal in 3 of 5 tested; systemic illness in 8 of 16.",
           facts=("stomach_or_duodenal_ulcer_in_systemic_disease", "clotting_abnormal_in_systemic_disease",
                  "systemic_illness_signs_in_systemic_disease"),
           sources=("fox1990", "howard1969"),
           note="Present in the untreated dog too, so it is in BOTH arms of the survival comparison and is not a "
                "cost of treating."),
    Escape("release_when_cells_are_killed", D, "A surge of release when tumour cells die quickly",
           "Rapid kill empties the granules of many cells at once.",
           "disease harm", "dogs, this disease",
           "The injected agent's trial required antihistamines and a steroid around every dose to limit it.",
           sources=("deridder2021",),
           note="Triggered by treatment, so THIS share is charged to the treatment that causes it, scaled by how "
                "fast and how much it kills."),
    Escape("release_triggered_by_other_drugs", D, "Release set off by anaesthetic and pain drugs",
           "Several drugs degranulate skin mast cells directly.",
           "disease harm", "other dogs",
           "Morphine-class opioids and some anaesthetic agents caused a flare in canine skin; fentanyl did not.",
           sources=("schmidtrondon2018",), note="Closed by the choice of anaesthetic drugs, at no cost in efficacy."),
    Escape("marrow_consumed", D, "Marrow taken up by tumour before any drug is given",
           "Infiltrated marrow makes fewer cells, and the same organ is what chemotherapy spends.",
           "disease harm", "dogs, this disease",
           "Marrow infiltration in 7 of 157 dogs, associated with low blood counts; severe thrombocytopenia in the "
           "dog with spinal spread.",
           facts=("marrow_infiltration_overall", "marrow_involved_in_systemic_disease"), sources=("tyrrell2001",),
           note="The marrow is in a kill term and a budget term at once; the two are drawn together."),
    Escape("pressure_from_fluid", D, "Fluid around the heart or in the chest",
           "The fluid harms by pressure whatever the number of cells in it.",
           "disease harm", "dogs, this disease", "One necropsy case with fluid around the heart and in the chest.",
           sources=("yale2020",)),

    # =============================================================================================================== X
    Escape("steroid_against_immunotherapy", X, "The steroid blunts the immune treatments",
           "Prednisolone suppresses the T cells a checkpoint antibody or interleukin-12 relies on.",
           "programme", "other dogs",
           "Steroid before treatment altered canine immune-cell responses, with a trend to weaker immunotherapy.",
           defeats=("checkpoint", "cytokine_local", "virus"), sources=("zimmermann2025",)),
    Escape("chemotherapy_close_to_surgery", X, "Chemotherapy too soon after the operation",
           "Drugs that stop dividing cells stop the wound healing.",
           "programme", "dogs, this disease",
           "Wound complications in 28 of 209 excisions, more likely when chemotherapy followed within 30 days.",
           sources=("iodence2021",)),
    Escape("shared_marrow_cost", X, "Two drugs spending the same marrow",
           "Vinblastine, lomustine and the kinase inhibitors all lower the neutrophil count.",
           "programme", "dogs, this disease",
           "Combining vinblastine with toceranib cut the tolerable vinblastine dose by more than half.",
           facts=("vinblastine_dose_with_toceranib_mg_m2",), sources=("robat2012",)),
    Escape("shared_gut_cost", X, "Disease, steroid and kinase inhibitor all injuring the gut",
           "Histamine-driven acid, steroid ulceration and kinase-inhibitor gut toxicity land on one organ.",
           "programme", "dogs, this disease",
           "Ulcers in 4 of 6 healthy dogs on prednisone for a month (none with clinical bleeding); grade 3 or 4 "
           "diarrhoea in 6.9% and vomiting in 9.2% at the toceranib label dose.",
           sources=("whittemore2019", "bernabe2013")),
    Escape("shared_liver_cost", X, "Lomustine and masitinib both injuring the liver",
           "Cumulative, irreversible liver injury from lomustine, and raised liver enzymes from masitinib.",
           "programme", "dogs, this disease",
           "Lomustine was stopped for liver injury in 27 of about 82 dogs in a blinded trial; 7 of 179 dogs in an "
           "earlier series were put down for liver failure. Masitinib raised liver enzymes in 9 of 39.",
           sources=("vail2012", "kristal2004", "grant2016")),
    Escape("on_target_harm_to_normal_mast_cells", X, "Treatments that also kill normal mast cells",
           "A KIT antibody or a mast-cell-seeking virus cannot tell tumour from normal.",
           "programme", "canine cells",
           "The antibody lowered normal skin mast cells in a dose-dependent way with reversible blood changes; a "
           "reovirus that kills tumour lines also killed normal marrow-derived mast cells.",
           sources=("london2017", "hwang2013")),
    Escape("innate_effectors_depleted", I, "Too few innate killers inside the tumour",
           "The tumour keeps regulatory T cells and exhausted T cells and holds FEWER cytotoxic and natural-killer "
           "cells than the blood or the surrounding tissue, so an agent whose kill is carried out by an innate "
           "effector has no effector to work with.",
           "whole tumour", "canine cells",
           "Measured by spectral flow cytometry in canine tumours, with the same pattern reported in a mast cell "
           "tumour: more regulatory T cells, exhausted PD-1-positive T cells, and fewer cytotoxic CD8 and "
           "natural-killer-T cells inside the tumour.",
           defeats=("kit_antibody", "checkpoint", "innate_cells", "cytokine_local", "phagocyte_checkpoint"),
           spares=("radiation",),
           neutralised_by=("radiation",), neutralisation_fact="innate_function_restored_by_radiation",
           facts=("innate_effector_populations_reduced",), sources=("hindriks2026",),
           proxy="the share of cytotoxic and natural-killer cells among tumour-infiltrating lymphocytes, against "
                 "the same dog's blood",
           note="ADDED AFTER AN AUDIT OF THE ESCAPE LIST AGAINST THE LIST OF KILLING MECHANISMS rather than against "
                "the literature the ledger was built from. All five immune routes here were about T cells or about "
                "an antibody's target; the innate arm had no route at all. Two other lines found the identical "
                "hole independently, which says the omission follows from how an escape ledger gets built."),
    Escape("effector_engagement_lost", I, "The antibody binds but nothing kills",
           "An antibody kills by recruiting an effector cell through its tail. If the effector is absent, "
           "unresponsive, or the receptor that grips the tail is blocked by the dog's own circulating antibody, "
           "the target is still bound and still alive.",
           "whole tumour", "class",
           "Carried at class strength. It is listed because the anti-KIT antibody's only other escape in this "
           "ledger was loss of its target, which covers one of the two ways an antibody fails.",
           defeats=("kit_antibody", "checkpoint", "phagocyte_checkpoint"),
           spares=("kit_inhibitor", "radiation", "vinca"),
           proxy="killing of the dog's own tumour cells by its own blood cells in the presence of the antibody, "
                 "against the same pair without it",
           note="Deliberately at class strength and not dressed up. Nothing in this disease measures it."),
    # ---- THE SHARPER FORM: the treatment fails WITH ITS TARGET FULLY DISPLAYED --------------------------------
    Escape("shed_decoy_receptor", I, "A shed copy of the target mops the antibody up in the blood",
           "The cell keeps every copy of the target on its surface, and sheds the outer part of the same receptor "
           "into the blood, where it binds the antibody before it ever reaches a tumour cell. Checking that the "
           "target is still displayed does not detect this, because the target IS still displayed.",
           "whole tumour", "class",
           "Carried at class strength. A shed ectodomain acting as a decoy is general to receptor-targeting "
           "antibodies, and this cell type sheds readily. Searched for a measured soluble-receptor figure in mast "
           "cell neoplasia and did not find one, so no rate is written.",
           defeats=("kit_antibody",), spares=("kit_inhibitor", "radiation", "innate_cells"),
           proxy="the concentration of the receptor's outer part in serum, against the dose of antibody given",
           note="ADDED FROM THE SHARPENED AUDIT. Looking for routes by which a tumour HIDES finds nothing here, "
                "because this is a tumour in plain sight whose treatment never arrives."),
    Escape("do_not_eat_me_signal", I, "The cell tells the eater not to eat it",
           "CD47 on the tumour cell grips SIRP-alpha on a macrophage and switches off engulfment. Every antibody "
           "that kills by having the cell eaten is blunted, with the antibody bound and the target displayed.",
           "whole tumour", "other dogs",
           "The canine CD47/SIRP-alpha axis is conserved in biochemistry and in function, and blocking it drives "
           "canine cancer cells to be eaten; in canine lymphoma carried in mice, blocking it alone worked and "
           "blocking it with a tumour-specific antibody cured every mouse.",
           defeats=("kit_antibody", "checkpoint"), spares=("phagocyte_checkpoint", "innate_cells", "radiation"),
           neutralised_by=("phagocyte_checkpoint",),
           facts=("canine_lymphoma_cured_in_mice_by_cd47_blockade",), sources=("weiskopf2016",),
           proxy="engulfment of the dog's own tumour cells by its own macrophages, with and without the blocker",
           note="The route and its answer were found in the same paper, which is why the answer is on the record "
                "with the route rather than left for a later search."),
    Escape("complement_regulators_raised", I, "The cell turns up its own protection against complement",
           "An antibody can also kill by starting the complement cascade. A cell carrying more of the regulators "
           "that switch that cascade off survives it with the antibody bound and the target intact.",
           "whole tumour", "class",
           "Carried at class strength, and listed rather than left out, because the ledger had no route for an "
           "antibody failing while bound.",
           defeats=("kit_antibody",), spares=("innate_cells", "radiation", "kit_inhibitor"),
           proxy="killing of the cells by serum complement with the antibody, against the same without the "
                 "regulators blocked"),
    Escape("activating_ligands_shed", I, "The cell sheds the handles an innate killer grips",
           "A natural killer cell grips stress ligands on the target. Shedding them into the blood both removes "
           "the handle and blunts the killer's receptor, so an innate-cell treatment fails against a cell that is "
           "still perfectly visible and still carries its own antigens.",
           "whole tumour", "class",
           "Carried at class strength. It is the escape that matters most to the one agent in this catalogue with "
           "a clearance readout, so it is listed even though no figure for it exists in this disease.",
           defeats=("innate_cells",), spares=("radiation", "kit_inhibitor", "phagocyte_checkpoint"),
           neutralised_by=("radiation",), neutralisation_fact="innate_function_restored_by_radiation",
           proxy="the concentration of the shed ligand in serum, and killing of the dog's cells by its own innate "
                 "cells with and without it"),
    Escape("survival_protein_swapped", K, "The cell leans on whichever survival protein the blocker covers least",
           "Blocking the survival proteins only kills if the cell has no spare. Raising the one member of the "
           "family that the blocker binds weakest restores survival with the drug still bound to the others.",
           "subclone", "canine cells",
           "Shown on target in the work that supplies this candidate: forcing Mcl-1, Bcl-xL or Bcl-2 back up gave "
           "PARTIAL resistance to the pan-blocker in a mast cell line. That is the escape and the proof the "
           "mechanism is real in the same experiment.",
           defeats=("bh3_mimetic",), spares=("kit_inhibitor", "radiation", "innate_cells"),
           facts=("obatoclax_half_inhibition_canine_mast_cell_line_micromolar",), sources=("peter2014",),
           proxy="growth of the cells under the blocker after one family member is forced up, against the parent "
                 "line",
           note="This is also why the candidate is written as a PAN-blocker. A selective Bcl-2 blocker leaves "
                "Mcl-1 untouched, and Mcl-1 is the member these cells lean on."),
    Escape("nothing_says_eat_me", I, "Taking the brake off is not the same as pressing the accelerator",
           "Blocking the do-not-eat-me signal removes a brake. A macrophage still needs a pro-phagocytic signal on "
           "the target and a macrophage present to read it, and this tumour holds few innate effectors.",
           "whole tumour", "class",
           "Carried at class strength and listed because a treatment class may not sit in this catalogue with no "
           "route against it.",
           defeats=("phagocyte_checkpoint",), spares=("radiation", "kit_inhibitor"),
           neutralised_by=("radiation",), neutralisation_fact="innate_function_restored_by_radiation",
           proxy="surface calreticulin on the dog's tumour cells, and the macrophage count inside the tumour"),
)

ESCAPES: dict = {e.key: e for e in _ROUTES}


def escape(key: str) -> Escape:
    try:
        return ESCAPES[key]
    except KeyError:
        raise EscapeNotDeclared("no escape route named %r in the Mast cell table" % key) from None


def kill_routes() -> tuple:
    """Routes that defeat at least one class of treatment: the ones a closure has to answer."""
    return tuple(e for e in _ROUTES if e.defeats)


def check() -> dict:
    keys = [e.key for e in _ROUTES]
    if len(keys) != len(set(keys)):
        raise AssertionError("an escape key appears twice: %s" % sorted(k for k in set(keys) if keys.count(k) > 1))
    for e in _ROUTES:
        if e.level not in LEVELS:
            raise ValueError("escape %s has unknown level %r" % (e.key, e.level))
        if e.strength not in STRENGTHS:
            raise ValueError("escape %s has unknown evidence strength %r" % (e.key, e.strength))
        for c in e.defeats + e.spares:
            if c not in CLASSES:
                raise KeyError("escape %s names unknown treatment class %r" % (e.key, c))
        if set(e.defeats) & set(e.spares):
            raise AssertionError("escape %s both defeats and spares %s" % (e.key, sorted(set(e.defeats) & set(e.spares))))
        for f in e.facts:
            fact(f)
        for s in e.sources:
            if s not in SOURCES:
                raise KeyError("escape %s cites unknown source %s" % (e.key, s))
        if e.strength != "class" and not (e.facts or e.sources):
            raise AssertionError("escape %s claims evidence and cites none" % e.key)
    by_family, by_strength, by_level = {}, {}, {}
    for e in _ROUTES:
        by_family[e.family] = by_family.get(e.family, 0) + 1
        by_strength[e.strength] = by_strength.get(e.strength, 0) + 1
        by_level[e.level] = by_level.get(e.level, 0) + 1
    undefeated = sorted(c for c in CLASSES if not any(c in e.defeats for e in _ROUTES))
    return {"routes": len(_ROUTES), "by_family": by_family, "by_strength": by_strength, "by_level": by_level,
            "classes_no_route_defeats": undefeated}


def escapes_that_defeat_nothing() -> tuple:
    """Run the audit in REVERSE: a route filed in the ledger and never set against any way of killing.

    An escape with an empty `defeats` list is a statement about the disease that no verdict ever reads. It may be
    a stratum wearing an escape's clothes, or it may be a real route whose target classes were never filled in.
    Either way it cannot change a cell of the conjunction, so it is listed rather than counted.
    """
    return tuple(e.key for e in _ROUTES if not e.defeats)


def neutralised_routes() -> dict:
    """Every route that some agent class is credited with partly undoing, and the fact carrying how much.

    A credit here is structural: it stops a route striking an agent out. Each one is reported on the face of the
    verdict, because a credit granted quietly is how a model flatters itself.
    """
    return {e.key: {"by": e.neutralised_by, "share_fact": e.neutralisation_fact}
            for e in _ROUTES if e.neutralised_by}


def generic_escapes_by_class() -> dict:
    """For each class of treatment, the WHOLE-TUMOUR routes that defeat it. A class with one of these cannot carry
    a closure alone, whatever its dose: the lymph node line found a rescue cannot live on an axis that has one."""
    out = {c: [] for c in CLASSES}
    for e in _ROUTES:
        if e.level == "whole tumour":
            for c in e.defeats:
                out[c].append(e.key)
    return out


# =====================================================================================================================
# A ROUTE MAY NOT BE CLOSED BY AN AGENT WHOSE MECHANISM THE ROUTE ITSELF DISABLES
# =====================================================================================================================
#
# The defect this guards against is invisible to every other check in this package. A cell can be closed by an agent
# whose citation is right, whose depth is right and whose harm is priced, and the pairing still be wrong, because
# the escape removes the very thing the agent works through. Found on another line in this repository: two cells
# were closed by a checkpoint antibody, which acts through T cells, against the two escapes defined by losing what
# a T cell can read.
#
# It cannot be caught by reading `defeats`, because `defeats` is the thing that would be wrong. So the requirement
# each class works THROUGH and the requirement each route REMOVES are declared separately, from mechanism, and the
# two tables are crossed. A route that removes something a class needs must defeat that class; if it does not, the
# table is wrong rather than the programme.

#: What each treatment class works THROUGH. Not what it is, what it needs to be present in order to kill.
WHAT_A_CLASS_WORKS_THROUGH = {
    "surgery": ("the cells being inside the primary's field",
                "the plan having been made for the behaviour the tumour turns out to have"),
    "node_surgery": ("the cells being inside the regional field",
                     "the plan having been made for the behaviour the tumour turns out to have"),
    "radiation": ("the cells being inside the primary's field", "the cells being inside the regional field",
                  "the cell dying when its DNA is damaged", "the cell dying after irradiation",
                  "the burden being within what the course can sterilise",
                  "the plan having been made for the behaviour the tumour turns out to have"),
    "injected": ("the cells being inside the primary's field", "an agent put into the mass covering all of it"),
    "electro": ("the cells being inside the primary's field", "an agent put into the mass covering all of it"),
    "kit_inhibitor": ("the KIT protein carrying the growth signal",
                      "drug inside the cell, for a drug the pump carries",
                      "the KIT result from one lesion describing another"),
    "kit_antibody": ("KIT displayed on the outside of the cell", "an effector cell to do the killing",
                     "the antibody reaching the cell rather than a decoy",
                     "engulfment not being switched off at the macrophage",
                     "the complement cascade running to completion"),
    "checkpoint": ("a T cell present in the tumour", "the tumour cell displaying its antigens",
                   "engulfment not being switched off at the macrophage"),
    "cytokine_local": ("a T cell present in the tumour", "the tumour cell displaying its antigens"),
    "innate_cells": ("stress ligands displayed on the outside of the cell",),
    "phagocyte_checkpoint": ("an effector cell to do the killing",
                             "a signal that says eat me, from something other than a bound antibody"),
    "virus": ("the cells being inside the primary's field", "the tumour cell displaying its antigens",
              "an agent put into the mass covering all of it"),
    "vinca": ("drug inside the cell, for a drug the pump carries", "the cell dividing"),
    "nitrosourea": ("the O6-alkyl lesion staying in place", "the cell dying when its DNA is damaged"),
    "oral_alkylator": ("the cell dying when its DNA is damaged",),
    "steroid": ("drug inside the cell, for a drug the pump carries", "its own receptor in the cell"),
    "bh3_mimetic": ("one named survival protein being the one in use",),
    "chaperone": (),
}

#: What each route REMOVES, in the same words. A route that removes nothing on this list acts some other way --
#: by putting the cells somewhere else, by exhausting a budget, or by supplying new disease -- and is listed with
#: an empty tuple so that the table is complete rather than silently partial.
WHAT_A_ROUTE_REMOVES = {
    "efflux_pump": ("drug inside the cell, for a drug the pump carries",),
    "steroid_receptor_low": ("its own receptor in the cell",),
    "cells_not_dividing": ("the cell dividing",),
    "alkylation_repair": ("the O6-alkyl lesion staying in place",),
    "death_threshold_raised": ("the cell dying when its DNA is damaged",),
    "radiation_resistance": ("the cell dying after irradiation",),
    "kit_not_the_driver": ("the KIT protein carrying the growth signal",),
    "activating_mutation_not_inhibited": ("the KIT protein carrying the growth signal",),
    "second_kit_mutation": ("the KIT protein carrying the growth signal",),
    "kit_overproduction": ("the KIT protein carrying the growth signal",),
    "signal_below_kit": ("the KIT protein carrying the growth signal",),
    "other_drivers": ("the KIT protein carrying the growth signal",),
    "survival_protein_swapped": ("one named survival protein being the one in use",),
    "less_kit_on_the_surface": ("KIT displayed on the outside of the cell",),
    "shed_decoy_receptor": ("the antibody reaching the cell rather than a decoy",),
    "complement_regulators_raised": ("the complement cascade running to completion",),
    "effector_engagement_lost": ("an effector cell to do the killing",),
    "do_not_eat_me_signal": ("engulfment not being switched off at the macrophage",),
    "nothing_says_eat_me": ("a signal that says eat me, from something other than a bound antibody",),
    "innate_effectors_depleted": ("an effector cell to do the killing", "a T cell present in the tumour"),
    "few_killer_cells_to_release": ("a T cell present in the tumour",),
    "other_brakes": ("a T cell present in the tumour",),
    "suppressor_cells_recruited": ("a T cell present in the tumour",),
    "hidden_from_t_cells": ("the tumour cell displaying its antigens",),
    "activating_ligands_shed": ("stress ligands displayed on the outside of the cell",),
    "margin_extension": ("the cells being inside the primary's field",),
    "bed_regrowth_despite_clean_margin": ("the cells being inside the primary's field",),
    "site_without_spare_skin": ("the cells being inside the primary's field",),
    "in_transit_cells": ("the cells being inside the primary's field",
                         "the cells being inside the regional field"),
    "occult_nodal_disease": ("the cells being inside the regional field",),
    "basin_and_bed_failure_despite_radiation": ("the burden being within what the course can sterilise",),
    "spread_that_skips_the_node": ("the cells being inside the primary's field",
                                   "the cells being inside the regional field"),
    "viscera_marrow_and_blood": ("the cells being inside the primary's field",
                                 "the cells being inside the regional field"),
    "cavity_fluid": ("the cells being inside the primary's field",
                     "the cells being inside the regional field"),
    "local_agent_incomplete": ("an agent put into the mass covering all of it",),
    "regrowth_between_fractions": (),
    "barrier_sanctuary": (),            # priced in the reach fraction, per class, where it is measured
    "under_exposure": (),               # a dose and schedule statement, answered in the exposure work
    "dose_lost_to_side_effects": (),    # answered by the toxicity gate, which cuts the dose
    "low_grade_label_high_grade_behaviour": ("the plan having been made for the behaviour the tumour turns out to have",),
    "new_primary": (),                  # supplies new disease rather than disabling a mechanism
    "lesions_that_differ": ("the KIT result from one lesion describing another",),
    "evolution_under_treatment": ("the KIT protein carrying the growth signal",),
    "mediator_release_at_rest": (),
    "release_when_cells_are_killed": (),
    "release_triggered_by_other_drugs": (),
    "marrow_consumed": (),
    "pressure_from_fluid": (),
    "steroid_against_immunotherapy": (),
    "chemotherapy_close_to_surgery": (),
    "shared_marrow_cost": (),
    "shared_gut_cost": (),
    "shared_liver_cost": (),
    "on_target_harm_to_normal_mast_cells": (),
}


def mechanisms_a_route_disables(route_key: str) -> tuple:
    """Every class whose mechanism this route removes, derived from the two tables rather than from `defeats`."""
    removed = set(WHAT_A_ROUTE_REMOVES[route_key])
    return tuple(sorted(cls for cls, needs in WHAT_A_CLASS_WORKS_THROUGH.items()
                        if removed.intersection(needs)))


def check_no_route_is_closed_by_what_it_disables() -> dict:
    """Does every route defeat every class whose mechanism it removes? A gap here is a wrong table, not a wrong dose."""
    missing, extra, spared = [], [], []
    for key, e in ESCAPES.items():
        should = set(mechanisms_a_route_disables(key))
        does = set(e.defeats)
        # A CLASS EXPLICITLY SPARED IS AN ANSWER, NOT A GAP -- but only if something stands behind it. The kinase
        # class is spared by the efflux route on a measurement in this disease (no functional P-glycoprotein in the
        # C2 line or any of its toceranib-resistant sublines), and that half of the citation was sitting unused.
        for cls in sorted(should.intersection(e.spares)):
            spared.append({"route": key, "class": cls, "has_a_source": bool(e.sources),
                           "seen": e.seen})
        should = should - set(e.spares)
        for cls in sorted(should - does):
            missing.append({"route": key, "class": cls, "mechanism": e.mechanism,
                            "needs": WHAT_A_CLASS_WORKS_THROUGH[cls],
                            "removed": WHAT_A_ROUTE_REMOVES[key]})
        for cls in sorted(does - should):
            extra.append({"route": key, "class": cls,
                          "why": "defeated for a reason other than losing a mechanism it works through"})
    return {"routes": len(ESCAPES),
            "classes": len(WHAT_A_CLASS_WORKS_THROUGH),
            "spared_with_a_reason": spared,
            "spared_without_a_source": [r for r in spared if not r["has_a_source"]],
            "defeats_a_class_whose_mechanism_it_removes": not missing,
            "missing_from_defeats": missing,
            "defeated_for_another_reason": extra,
            "reading": "A class in `missing_from_defeats` can close a cell against a route that removes the very "
                       "thing it works through. A class in `defeated_for_another_reason` is not an error: a route "
                       "may defeat a class by geometry or by exhausting a budget without disabling its mechanism."}
