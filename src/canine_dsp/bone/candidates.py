"""EVERY KIND OF TREATMENT THAT COULD BEAR ON THIS DISEASE, listed before any is scored.

Rule 9: a result is only as complete as the candidate list it searched, so the list is written
down first, class by class, from the literature and not from memory. Rule 13: a class may be
dropped only for a stated scientific reason, never because dog data are thin.

NOTHING HERE IS A CLAIM THAT A TREATMENT WORKS. Every entry carries the status NOT YET SCORED.
What each entry records is what has actually been MEASURED for it in dogs with this disease (or
the nearest evidence), which tier it is in, and whether a controlled result has already come back
negative. The negatives matter as much as the positives: they are the candidates the closing work
must not quietly re-propose.

TIERS (rule 13, the user's words: "include near future ones that are scientifically sound. Just
nothing that's pure theoretical"):
  exists today  -- licensed, usable off-label, or already given to dogs in a trial
  near-future   -- the modality has clinical-stage evidence in people or dogs and a stated path to
                   the dog
  theoretical   -- no clinical evidence of the mechanism anywhere. Never counts toward closure.

The tier is an ARGUMENT TO A FUNCTION here, closure_eligible(), from the first commit. On another
line the tiers were labels no function read, so a theoretical agent could have entered the
arithmetic unimpeded.

This module imports nothing from any other disease line.
"""

from __future__ import annotations

from dataclasses import dataclass

NOT_YET_SCORED = "NOT YET SCORED"

EXISTS_TODAY = "exists today"
NEAR_FUTURE = "near-future"
THEORETICAL = "theoretical"
TIERS = (EXISTS_TODAY, NEAR_FUTURE, THEORETICAL)

# How a negative result was obtained. Empty string means no negative is on record.
RANDOMISED = "randomised trial"
CONTROLLED = "compared with dogs treated at the same centres"
HISTORICAL = "compared with a historical control"
SINGLE_ARM = "single group, no control"
NEGATIVE_BASES = ("", RANDOMISED, CONTROLLED, HISTORICAL, SINGLE_ARM)


class UnknownName(KeyError):
    """A class key, tier or basis this module does not define."""


# key -> (plain name, the entry of the rule-9 minimum list it answers, or "")
CLASSES: dict[str, tuple[str, str]] = {
    "surgery": ("surgery on the primary and on deposits", ""),
    "cytotoxic": ("chemotherapy", "cytotoxics"),
    "targeted": ("targeted drugs", "targeted drugs"),
    "antibody_adc": ("antibodies and antibody-drug conjugates", "antibodies and ADCs"),
    "bispecific": ("antibodies that bring T cells to the tumour", "bispecifics"),
    "cell_therapy": ("cell therapies", "cell therapies"),
    "transplant": ("marrow or stem-cell transplant", "stem-cell and marrow transplant"),
    "vaccine": ("vaccines", "vaccines and other active immunotherapy"),
    "checkpoint_cytokine": ("checkpoint antibodies and immune signalling proteins",
                            "checkpoint and cytokine agents"),
    "innate_activator": ("activators of the body's scavenger cells",
                         "vaccines and other active immunotherapy"),
    "oncolytic_virus": ("viruses that infect tumour cells", ""),
    "radiation": ("radiation from outside the body", "radiation"),
    "radionuclide": ("radioactive drugs", "radiation"),
    "bone_agent": ("drugs that act on bone", ""),
    "local_ablation": ("destroying a deposit in place", ""),
    "delivery": ("putting a drug where the disease is", "sanctuary-site delivery"),
    "host_directed": ("drugs aimed at the dog's own cells that help the tumour", ""),
    "metabolic": ("starving the tumour of a fuel", ""),
    "epigenetic": ("drugs aimed at how genes are switched on and off", ""),
    # Added by the fifth pass, which audited the ways of KILLING a cell against the escape ledger
    # rather than the papers the ledger was built from. The class list itself was the limit: a
    # brake on the scavenger cell is a different class from an activator of one, and with no such
    # class in this table there was nowhere for the agent to go, so the guard that requires a
    # recorded search for every empty class could not fire. Enumerating classes from the
    # mechanisms rather than from the literature is what found it.
    "macrophage_checkpoint": ("drugs that remove a brake on the dog's own scavenger cells",
                              "antibodies and ADCs"),
}

RULE_9_MINIMUM = (
    "cytotoxics", "targeted drugs", "antibodies and ADCs", "bispecifics", "cell therapies",
    "stem-cell and marrow transplant", "vaccines and other active immunotherapy",
    "checkpoint and cytokine agents", "radiation", "sanctuary-site delivery",
)


@dataclass(frozen=True)
class Candidate:
    name: str
    cls: str
    tier: str
    what_is_known: str
    evidence: str
    negative_basis: str = ""
    status: str = NOT_YET_SCORED


CANDIDATES: tuple[Candidate, ...] = (
    # ------------------------------------------------------------------ surgery
    Candidate("amputation of the limb", "surgery", EXISTS_TODAY,
              "alone, median survival 19.2 weeks in 162 dogs; 72.5% died of spread; 11.5% alive "
              "at one year and 2.0% at two.",
              "Spodnick 1992, PMID 1577656."),
    Candidate("limb-sparing surgery with an implant or graft", "surgery", EXISTS_TODAY,
              "survival like amputation with chemotherapy (median 289 days in 45 dogs); regrowth "
              "in the limb 24%, infection 78%, implant problems 36%. 31 of 192 dogs later "
              "needed the limb removed.",
              "Mitchell 2016, PMID 26731595, doi 10.1111/vsu.12423; Wustefeld-Janssens 2020, "
              "PMID 31177624, doi 10.1111/vco.12513."),
    Candidate("removal of lung deposits", "surgery", EXISTS_TODAY,
              "36 dogs: relapse-free for a median 128 days afterwards when the first relapse came "
              "300 days or more after diagnosis, 58 days when it came sooner; 95 days with one "
              "or two nodules, 53 with three or more.",
              "O'Brien 1993, PMID 8511842, doi 10.1111/j.1532-950x.1993.tb01682.x."),
    # ------------------------------------------------------------------ chemotherapy
    Candidate("carboplatin, six doses, after amputation", "cytotoxic", EXISTS_TODAY,
              "time to relapse 425 days in one arm of a 50-dog randomised trial; 180 days, with "
              "survival 282 days, in the standard arm of the largest randomised trial.",
              "Skorupski 2016, PMID 24118677, doi 10.1111/vco.12069; LeBlanc 2021, PMID 33753454, "
              "doi 10.1158/1078-0432.CCR-21-0315."),
    Candidate("carboplatin alternating with doxorubicin", "cytotoxic", EXISTS_TODAY,
              "WORSE than carboplatin alone: time to relapse 135 against 425 days (P = 0.04).",
              "Skorupski 2016, PMID 24118677, doi 10.1111/vco.12069.", RANDOMISED),
    Candidate("carboplatin with gemcitabine", "cytotoxic", EXISTS_TODAY,
              "time to relapse 203 days, survival 279 days; the authors judge it no better than "
              "carboplatin alone.",
              "McMahon 2011, PMID 21488959, doi 10.1111/j.1939-1676.2011.0697.x.", SINGLE_ARM),
    Candidate("carboplatin as one infusion under the skin", "cytotoxic", EXISTS_TODAY,
              "survival 196 days in 45 dogs, which the authors call similar to amputation alone.",
              "Santamaria 2019, PMID 31298641, doi 10.2460/javma.255.3.345.", SINGLE_ARM),
    Candidate("cisplatin, four doses, after amputation", "cytotoxic", EXISTS_TODAY,
              "survival 9.8 months in the placebo arm of a randomised trial; 13 of 14 died of "
              "spread.",
              "Kurzman 1995, PMID 9815961."),
    Candidate("ifosfamide for visible spread", "cytotoxic", EXISTS_TODAY,
              "2 of 17 dogs responded; survival 95 days from the first dose.",
              "Batschinski 2014, PMID 22985083, doi 10.1111/j.1476-5829.2012.00355.x."),
    Candidate("daily low-dose cyclophosphamide after carboplatin", "cytotoxic", EXISTS_TODAY,
              "39 dogs after amputation and completed carboplatin, 19 of them continuing on 15 "
              "mg/m2 daily by mouth with meloxicam: no gain in time to progression or in "
              "survival. Stopped for bladder inflammation in 11 of 19 (58%), after a median of "
              "only 94 days on it, so the regimen was barely given as well as being without "
              "effect.",
              "Matsuyama 2018, PMID 29772973, doi 10.2460/javma.252.11.1377.", CONTROLLED),
    Candidate("trabectedin", "cytotoxic", NEAR_FUTURE,
              "a licensed human sarcoma drug; cells of this tumour from dogs were more sensitive "
              "to it in the laboratory than human ones. Not given to dogs with this disease.",
              "Kono 2026, PMID 42725488, doi 10.1111/cas.70524."),
    # ------------------------------------------------------------------ targeted drugs
    Candidate("sirolimus added to standard care", "targeted", EXISTS_TODAY,
              "no gain: time to relapse 204 against 180 days, survival 280 against 282.",
              "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315.", RANDOMISED),
    Candidate("toceranib", "targeted", EXISTS_TODAY,
              "no gain as maintenance in 126 dogs (time to relapse 233 against 215 days); in "
              "visible lung spread it shrank nothing and held 3 of 17.",
              "London 2015, PMID 25923466, doi 10.1371/journal.pone.0124889; Laver 2018, "
              "PMID 28621057, doi 10.1111/vco.12328.", RANDOMISED),
    Candidate("auranofin added to standard care", "targeted", EXISTS_TODAY,
              "40 dogs against 26 earlier controls: longer survival (P = 0.036), all of it in "
              "male dogs; 10 dogs (25%) alive without measurable disease at 806 to 1,525 days.",
              "Endo-Munoz 2020, PMID 31441983, doi 10.1111/vco.12533."),
    Candidate("dasatinib", "targeted", EXISTS_TODAY,
              "a licensed human drug; it reduced survival and invasion of dog tumour cells in the "
              "laboratory. No outcome in dogs read.",
              "Marley 2015, PMID 26310368, doi 10.1016/j.tranon.2015.03.006."),
    # ------------------------------------------------------------------ antibodies and ADCs
    Candidate("trastuzumab emtansine (an antibody carrying a toxin, aimed at HER2)",
              "antibody_adc", NEAR_FUTURE,
              "slowed dog tumours growing in mice; the plain antibody without the toxin did not. "
              "A licensed human drug, not given to dogs with this disease.",
              "Sakai 2025, PMID 40128930, doi 10.1292/jvms.24-0201."),
    # ------------------------------------------------------------------ cell therapies
    Candidate("vaccine from the dog's own tumour, then its own activated T cells, then "
              "interleukin-2", "cell_therapy", EXISTS_TODAY,
              "given WITHOUT chemotherapy after amputation: time to relapse 213 days, survival "
              "415 days, 5 dogs alive past 730 days.",
              "Flesner 2020, PMID 32649801, doi 10.1111/jvim.15852."),
    Candidate("engineered T cells aimed at B7-H3, carrying a homing receptor", "cell_therapy",
              NEAR_FUTURE,
              "cleared dog tumours in most mice; the same cells without the homing receptor did "
              "little. Most dog tumours carry the target and normal dog tissues tested did not.",
              "Cao 2024, PMID 38554158, doi 10.1007/s00262-024-03642-4."),
    Candidate("donor engineered killer cells aimed at B7-H3", "cell_therapy", NEAR_FUTURE,
              "a trial in dogs with lung spread is open at a veterinary school; no result has "
              "been posted. Laboratory killing shown for a related product.",
              "University of Pennsylvania trial page, read 2026-12-31; De Maria 2025, "
              "PMID 40944715, doi 10.1007/s00262-025-04163-4."),
    Candidate("engineered T cells aimed at HER2", "cell_therapy", NEAR_FUTURE,
              "dog T cells carrying the receptor killed dog tumour cells in the laboratory.",
              "Mata 2014, PMID 25198528, doi 10.1097/CJI.0000000000000052."),
    Candidate("T cells grown from the dog's own tumour", "cell_therapy", NEAR_FUTURE,
              "grown from dog tumours of this type although few T cells were in them; some of the "
              "products recognised the dog's own tumour cells. The approach is effective in people "
              "with one skin cancer. Not yet given to dogs.",
              "Foos 2026, PMID 42212155, doi 10.3389/fimmu.2026.1810955."),
    Candidate("natural killer cells", "cell_therapy", EXISTS_TODAY,
              "the dog's own cells injected into the tumour after radiation: 5 of 10 dogs free of "
              "spread at six months. Donor cells by vein were tolerated by 3 dogs with advanced "
              "solid tumours.",
              "Canter 2017, PMID 29254507, doi 10.1186/s40425-017-0305-7; Weisnicht 2026, "
              "PMID 42461253, doi 10.1111/vco.70091."),
    # ------------------------------------------------------------------ vaccines
    Candidate("live bacterial vaccine carrying HER2", "vaccine", EXISTS_TODAY,
              "promising in 18 dogs against earlier controls, then NO significant gain in the "
              "larger follow-up; 4 of 49 dogs were infected by the vaccine strain.",
              "Mason 2016, PMID 26994144, doi 10.1158/1078-0432.CCR-16-0088; Mason 2025, "
              "PMID 39955616, doi 10.1016/j.ymthe.2025.02.023; Musser 2021, PMID 32729979, "
              "doi 10.1111/vco.12642.", HISTORICAL),
    Candidate("peptide vaccine made from bacteria-infected tumour cells", "vaccine",
              EXISTS_TODAY,
              "20 vaccinated dogs against 34 earlier ones on standard care: time to spread 308 "
              "against 240 days, tumour-specific survival 621 against 278 days. Not randomised.",
              "Marconato 2022, PMID 35267655, doi 10.3390/cancers14051347."),
    Candidate("peptide vaccine against EGFR and HER2", "vaccine", EXISTS_TODAY,
              "dogs made antibodies that bound both targets, and shrinkage at sites of spread is "
              "shown; no count was read.",
              "Doyle 2021, PMID 34419682, doi 10.1016/j.tranon.2021.101205."),
    # ------------------------------------------------------------------ checkpoint and cytokines
    Candidate("antibody against PD-L1", "checkpoint_cytokine", EXISTS_TODAY,
              "a partial response in 1 of the 2 dogs with this tumour among 12 treated; 1 of 12 "
              "had a grade 4 fall in platelets and 1 a grade 3 rise in a liver enzyme.",
              "Maekawa 2023, PMID 37792729, doi 10.1371/journal.pone.0291727."),
    Candidate("inhaled interleukin-15, for visible lung spread", "checkpoint_cytokine",
              EXISTS_TODAY,
              "of 18 dogs, one complete response lasting over a year, one partial, five stable.",
              "Rebhun 2022, PMID 35680383, doi 10.1136/jitc-2022-004493."),
    Candidate("inhaled interleukin-15, added to amputation and chemotherapy",
              "checkpoint_cytokine", EXISTS_TODAY,
              "WORSE than the historical control for both relapse-free and overall survival; the "
              "trial was stopped.",
              "Rebhun 2025, PMID 41209004, doi 10.3389/fimmu.2025.1672790.", HISTORICAL),
    Candidate("inhaled interleukin-2 in liposomes", "checkpoint_cytokine", NEAR_FUTURE,
              "complete disappearance of lung deposits in 2 of 4 dogs with this tumour, lasting "
              "more than 12 and more than 20 months.",
              "Khanna 1997, PMID 9083164."),
    Candidate("interleukin-2 gene in liposomes, by vein", "checkpoint_cytokine", NEAR_FUTURE,
              "3 of 20 dogs with chemotherapy-resistant lung spread had partial or complete "
              "regression.",
              "Dow 2005, PMID 16076252, doi 10.1089/hum.2005.16.937."),
    # ------------------------------------------------------------------ innate activators
    Candidate("macrophage activator in liposomes (L-MTP-PE)", "innate_activator", EXISTS_TODAY,
              "three randomised trials. After amputation alone: 222 against 77 days (14 and 13 "
              "dogs). "
              "After cisplatin: 14.4 against 9.8 months (25 dogs). Given DURING cisplatin: no "
              "gain (64 dogs).",
              "MacEwen 1989, PMID 2733037, doi 10.1093/jnci/81.12.935; Kurzman 1995, "
              "PMID 9815961."),
    # ------------------------------------------------------------------ oncolytic viruses
    Candidate("virus carrying interferon, by vein before surgery", "oncolytic_virus",
              EXISTS_TODAY,
              "about 35% long-term survivors, a larger share than in two comparison groups.",
              "Makielski 2023, PMID 37965295, doi 10.1016/j.omto.2023.100736."),
    Candidate("dog adenovirus built to multiply in bone-forming cells", "oncolytic_virus",
              EXISTS_TODAY,
              "11 dogs; no apparent gain in survival.",
              "Agarwal 2021, PMID 33615011, doi 10.1016/j.heliyon.2021.e06210.", SINGLE_ARM),
    # ------------------------------------------------------------------ radiation
    Candidate("focused radiation to the primary instead of surgery", "radiation", EXISTS_TODAY,
              "survival 233 days in 123 dogs, with fracture in 41%; with chemotherapy 350 days "
              "against 147 for ordinary palliative radiation with chemotherapy.",
              "Martin 2021, PMID 33403752, doi 10.1111/vco.12674; Nolan 2020, PMID 32048435, "
              "doi 10.1111/vco.12576."),
    Candidate("palliative radiation to the primary", "radiation", EXISTS_TODAY,
              "survival 119 days with a bone-protecting drug and 109 without, in 165 dogs.",
              "Ringdahl-Mayland 2022, PMID 35619604, doi 10.3389/fvets.2022.892297."),
    Candidate("focused radiation to a deposit in a vertebra", "radiation", EXISTS_TODAY,
              "9 dogs: survival 139 days, pain control 77 days.",
              "Swift 2018, PMID 29181871, doi 10.1111/vco.12362."),
    # ------------------------------------------------------------------ radioactive drugs
    Candidate("bone-seeking samarium-153", "radionuclide", EXISTS_TODAY,
              "survival 100 days in 35 dogs; 150 days in 15 dogs, none cured.",
              "Barnard 2007, PMID 17571994, doi 10.2460/javma.230.12.1877; Aas 1999, "
              "PMID 10541356."),
    Candidate("targeted radioactive drug with radiation and an immune protein in the tumour",
              "radionuclide", NEAR_FUTURE,
              "tolerated in dogs with only mild side effects; the tumour took up at least twice "
              "the marrow dose in 4 of 5. No outcome measured.",
              "Magee 2021, PMID 34383787, doi 10.1371/journal.pone.0255798."),
    # ------------------------------------------------------------------ bone agents
    Candidate("pamidronate", "bone_agent", EXISTS_TODAY,
              "pain relief past four months in 12 of 43 dogs. Added to palliative care it did not "
              "lengthen pain relief (76 against 75 days, 50 dogs); added to carboplatin it "
              "changed neither relapse nor survival.",
              "Fan 2007, PMID 17552447; Fan 2009, PMID 19175734, "
              "doi 10.1111/j.1939-1676.2008.0221.x; Kozicki 2015, PMID 23663234, "
              "doi 10.1111/vco.12040.", RANDOMISED),
    Candidate("zoledronate", "bone_agent", EXISTS_TODAY,
              "with radiation, no fracture in 7 dogs against 37% overall in that series; raised "
              "kidney values on 8 occasions in 95 dogs.",
              "Norquest 2022, PMID 35263506, doi 10.1002/vms3.782; Brewer 2022, PMID 34859920, "
              "doi 10.1111/jvim.16335."),
    # ------------------------------------------------------------------ local ablation
    Candidate("focused ultrasound that breaks the tumour up (histotripsy)", "local_ablation",
              EXISTS_TODAY,
              "9 dogs treated with the limb kept; pain fell in 4 of the 6 followed.",
              "Vickers 2026, PMID 41872305, doi 10.1038/s41598-026-42319-z."),
    Candidate("microwave heating of the primary", "local_ablation", EXISTS_TODAY,
              "6 dogs: between 30% and 90% of the tumour killed (median 55%).",
              "Salyer 2020, PMID 32697356, doi 10.1111/vsu.13491."),
    Candidate("microwave heating of a lung deposit", "local_ablation", EXISTS_TODAY,
              "feasible in 3 reported dogs; they died 19, 82 and 136 days later.",
              "Dornbusch 2020, PMID 32521058, doi 10.1111/vsu.13469; Mazzaccari 2017, "
              "PMID 28940654, doi 10.1111/vsu.12723."),
    # ------------------------------------------------------------------ delivery
    Candidate("inhaled gemcitabine", "delivery", EXISTS_TODAY,
              "20 dogs: dead tissue in the lung deposits and return of a death signal the "
              "deposits had lost. No survival figure.",
              "Rodriguez 2010, PMID 19803732, doi 10.1089/jamp.2009.0773."),
    Candidate("inhaled doxorubicin or paclitaxel", "delivery", EXISTS_TODAY,
              "responses in 4 of 18 and 2 of 15 dogs with lung tumours, including three with "
              "this tumour that had failed chemotherapy by vein; lung scarring with doxorubicin.",
              "Hershey 1999, PMID 10499645."),
    Candidate("cisplatin into the limb artery, with radiation, before limb-sparing surgery",
              "delivery", EXISTS_TODAY,
              "regrowth in the limb within a year in about 8% at 32 Gy or more against 50% at "
              "28 Gy or less.",
              "Withrow 1993, PMID 8453572."),
    Candidate("cisplatin-releasing implant left in the surgical bed", "delivery", EXISTS_TODAY,
              "80 dogs, randomised: regrowth 53.5% less likely, which did not reach significance "
              "(P = 0.071).",
              "Withrow 2004, PMID 15231525, doi 10.1245/ASO.2004.10.008."),
    # ------------------------------------------------------------------ host-directed
    # -------------------------------------------------------- macrophage checkpoint (fifth pass)
    Candidate("a blocker of the do-not-eat-me signal, built for the dog", "macrophage_checkpoint",
              NEAR_FUTURE,
              "the axis is conserved in the dog biochemically and functionally, and the molecule "
              "EXISTS: high-affinity variants of the scavenger cell's own receptor, made as "
              "antibody fusions, which raise eating of canine cancer cells in the dish and worked "
              "ALONE in mice carrying canine tumour. With a canine antibody against a lineage "
              "marker they cured 100% of those mice. TWO LIMITS ON READING THAT ACROSS: the "
              "tumour was canine lymphoma, not this one, and the cure figure belongs to a "
              "COMBINATION whose partner -- an antibody against a marker every tumour cell "
              "carries -- does not exist for this disease. What transfers is the single-agent "
              "effect and the fact that a dog-reactive molecule has been built.",
              "Weiskopf 2016, PMID 27856424, doi 10.1158/2326-6066.CIR-16-0105."),
    # -------------------------------------------------------- metabolic (fifth pass)
    Candidate("JPH203, a blocker of the amino-acid transporter the cell uses to raise that signal",
              "metabolic", NEAR_FUTURE,
              "in THIS tumour, chemotherapy raises the do-not-eat-me signal through this "
              "transporter, and blocking the transporter lowered the signal, drew in more "
              "scavenger cells, raised eating and made the tumour more sensitive to doxorubicin "
              "in mice. Clinical stage in people: 17 patients, 12 to 85 mg/m2 daily for 7 days in "
              "a 28-day cycle, maximum tolerated dose 60 mg/m2, recommended dose 25 mg/m2, grade "
              "3 LIVER dysfunction at 60 and 85. THE DOG IS NOT THE SAME PATIENT: the liver "
              "events clustered in the rapid-acetylator phenotype, and the dog is acetylation "
              "DEFICIENT as a species, which for a drug of this chemistry points the harm away "
              "from the liver and towards the red cell. That is a derived direction, not a "
              "measurement, and it is the organ the budget must charge until a dog is dosed.",
              "Wang 2022, PMID 36274066, doi 10.1038/s41467-022-34064-4; Okano 2020, "
              "PMID 32198649, doi 10.1007/s10637-020-00924-3; McConkey 2009, PMID 20444014, "
              "doi 10.1111/j.1365-2885.2009.01080.x."),
    # -------------------------------------------------------- epigenetic (fifth pass)
    Candidate("vorinostat, to raise the trigger a killer cell reads", "epigenetic", EXISTS_TODAY,
              "in canine tumour cell lines it raised the gene for the killer cell's trigger, and "
              "two of three lines were then killed significantly more by activated blood cells. "
              "THE SAME EXPERIMENT MEASURED THE COST: the drug also significantly blunted the "
              "killing by the blood cells themselves, against all three lines, so the two effects "
              "run in opposite directions and the authors' own conclusion is that the inhibitory "
              "action has to be avoided for the drug to help. A licensed human drug; nothing in "
              "dogs with this disease.",
              "Oyamada 2021, PMID 33847090, doi 10.24425/pjvs.2021.136790."),
    # -------------------------------------------------------- vaccine (fifth pass)
    Candidate("a vaccine against the proteins that switch complement off", "vaccine", NEAR_FUTURE,
              "clinical stage in people WITH THIS TUMOUR: 28 young patients vaccinated 1 to 6 "
              "months after marrow-suppressing chemotherapy, 71% made a T-cell response, 59% made "
              "interferon, 32% made antibody against the protein itself, no clinically "
              "significant toxicity; replicated in 21 more, with 36% responding to the native "
              "protein. Two patients continued quarterly for two years and were alive and free of "
              "disease at 5.8 and 6.5 years, which is the only figure in this catalogue measured "
              "in YEARS, and it is two patients given it on compassionate grounds. NO KILL RATE "
              "CAN BE DERIVED from any of this: the endpoints are immune responses. The dog "
              "construct does not exist; the parts do, since a canine antibody was built from "
              "scratch for the same purpose in the paper above.",
              "Pritchard-Jones 2005, PMID 15798769, doi 10.1038/sj.bjc.6602500; Ullenhag 2008, "
              "PMID 18508409, doi 10.1016/j.clim.2008.03.512; Durrant 2001, PMID 11757799."),
    Candidate("losartan at ten times the blood-pressure dose, with toceranib", "host_directed",
              EXISTS_TODAY,
              "benefit (shrinkage or stable disease) in 50% of 28 dogs with visible lung spread.",
              "Regan 2022, PMID 34580111, doi 10.1158/1078-0432.CCR-21-2105."),
    Candidate("blockers of ezrin, a protein the cells need to survive on arrival in the lung",
              "host_directed", THEORETICAL,
              "mouse work only.",
              "Khanna 2004, PMID 14704791, doi 10.1038/nm982; Celik 2016, PMID 27137931, "
              "doi 10.1074/jbc.M116.718189."),
    # ------------------------------------------------------------------ metabolic
    Candidate("metformin", "metabolic", EXISTS_TODAY,
              "slowed the stem-like cells of dog tumours in the laboratory. Nothing in dogs.",
              "Gatti 2016, PMID 27506084."),
    Candidate("blocking the sugar-tagging enzyme the stem-like cells rely on", "metabolic",
              THEORETICAL,
              "silencing the enzyme slowed tumours in mice. No drug.",
              "Wang 2026, PMID 42587769, doi 10.3390/cells15151359."),

    # --------------------------------------------- found by re-reading this line's own citations
    Candidate("a deliberate immune stimulus at the surgical site", "innate_activator", NEAR_FUTURE,
              "not given as a therapy to any dog: the evidence is the natural experiment in "
              "INFECTION_AT_THE_GRAFT, 68 dogs across two cohorts in this disease, hazard ratio "
              "0.446 and 11 against 5 months. The buildable forms are the two bacterial vaccines "
              "already in this catalogue and an implanted immune stimulus at the margin, so this "
              "entry exists to keep the measured effect from being carried as a pure cost.",
              "Lascelles 2005, PMID 16252138, doi 10.1245/ASO.2005.01.011; Thrall 1990, PMID "
              "2370184, doi 10.1016/0360-3016(90)90308-7."),
    Candidate("radiation before limb-sparing surgery", "radiation", EXISTS_TODAY,
              "21 dogs, 36 to 52 Gy in ten fractions before a cortical allograft: fixation failed "
              "in 9 of 17, dead host bone rose with dose (p = 0.005), and every one of the 21 "
              "dogs developed spread. The authors' conclusion is that it cannot be recommended.",
              "Thrall 1990, PMID 2370184, doi 10.1016/0360-3016(90)90308-7.",
              SINGLE_ARM),
)

# --------------------------------------------------------------------------------------------
# WHAT A SECOND READING OF THIS LINE'S OWN CITATIONS TURNED UP
#
# A sibling line found a limb-sparing operation measured in nineteen dogs sitting inside a paper
# its own branch already cited for a different fact. So the 150 PubMed identifiers cited across
# this package were re-read for INTERVENTIONS rather than for numbers. Three things came out, and
# the first two are the same defect in opposite directions.
# --------------------------------------------------------------------------------------------

# ONE. "limb-sparing surgery with an implant or graft" is SIX operations under one label, each
# measured separately, in this disease, in papers this line already cites. The entry's own
# numbers are the endoprosthesis cohort's; the others are not interchangeable with it, and one of
# them carries the longest survivals anywhere in this line's record.
RECONSTRUCTIONS: tuple[dict, ...] = (
    {"technique": "cortical bone allograft", "dogs": 10,
     "measured": "randomised against an endoprosthesis in the same study, 10 dogs each",
     "source": "Liptak 2006, PMID 16911152, doi 10.1111/j.1532-950X.2006.00175.x"},
    {"technique": "metal endoprosthesis, two generations", "dogs": 45,
     "measured": "median survival 289 days; 39 complications across 45 dogs",
     "source": "Mitchell 2016, PMID 26731595, doi 10.1111/vsu.12423"},
    {"technique": "vascularised or roll-in ulnar bone graft", "dogs": 8,
     "measured": "MEAN survival 29.3 months (range 9 to 61) and mean metastasis-free interval "
                 "33.7 months; regrowth 2 of 8, spread 4 of 8, infection 5 of 8",
     "source": "Hodge 2011, PMID 21311080, doi 10.1177/0300985810377183"},
    {"technique": "ulnar rollover transposition", "dogs": 26,
     "measured": "27 limbs: complications in 20, infection in 12, mechanical problems in 15, "
                 "regrowth in 2",
     "source": "Séguin 2017, PMID 28792618, doi 10.1111/vsu.12707"},
    {"technique": "lateral translation of the paw", "dogs": 18,
     "measured": "described and reported as a case series",
     "source": "Séguin 2019, PMID 30467870, doi 10.1111/vsu.13141"},
    {"technique": "the tumour's own bone, heat treated at 65 C and put back", "dogs": 13,
     "measured": "survival 100% at 6 months, 50% at 12, 44% at 18, 22% at 24; regrowth 2 of 13, "
                 "infection 4 of 13, implant failure 3 of 13; limb function good in 12 of 13",
     "source": "Morello 2003, PMID 14648532, doi 10.1111/j.1532-950x.2003.00539.x"},
)

WHY_THE_BUNDLE_MATTERS = (
    "The harm ledger charges one infection rate to one row. Across these six it runs from 4 of "
    "13 to 5 of 8, and the bundled entry carries 78%. A programme that keeps the limb is "
    "therefore priced on whichever reconstruction the row happened to be written from. The "
    "eight-dog vascularised graft is the sharpest case: its mean survival of 29.3 months is the "
    "longest figure in this line's whole record, and the row it sits inside reads 'survival like "
    "amputation with chemotherapy'. Eight dogs, retrospective, a mean rather than a median, and "
    "half of them still developed spread, so it is not a result to build on. It is a reason the "
    "six cannot share one row.")

# TWO. The infection in those rows is not only a cost. In THIS disease, in the limb-sparing
# setting, it is a measured survival EFFECT, and the direction is the one nobody checks: an input
# that runs against an option does not get questioned either.
INFECTION_AT_THE_GRAFT = {
    "what_was_measured": "47 dogs after limb-sparing surgery and platinum chemotherapy, 32 (68%) "
                         "developed a wound infection; hazard ratio for death WITH infection "
                         "0.446, dog weight 3.37 and the share of the radius involved 3.66",
    "second_cohort": "21 dogs after radiation and a cortical allograft: median survival 5 months "
                     "uninfected against 11 months infected (logrank p = 0.029), and ALL FOUR "
                     "local failures were in dogs that did not develop an infection",
    "the_authors_own_reading": "infection acted as an immunostimulant",
    "the_negative_control_in_our_own_citations":
        "17 dogs after amputation OR limb sparing with one carboplatin infusion: no survival "
        "difference by postoperative infection (Simcock 2012, PMID 22916858, doi "
        "10.2460/javma.241.5.608). Consistent rather than contradictory: that cohort is mostly "
        "amputations, where there is no retained graft for an infection to persist at.",
    "direction_rule_15": "OBSERVATIONAL within each cohort, so a dog has to live long enough for "
                         "an infection to be diagnosed, and the dogs whose grafts become infected "
                         "may differ in other ways. Both biases run TOWARDS the finding, so 0.446 "
                         "is a CEILING on what a deliberate immune stimulus at the site could "
                         "buy, not an effect size to credit.",
    "what_it_bears_on": "this catalogue already holds the engineered descendants of this "
                        "observation (a live bacterial vaccine, and a vaccine made from "
                        "bacteria-infected tumour cells).",
    "AND_IT_WAS_ALREADY_ON_THIS_BRANCH": "the second thing the mining pass got wrong about "
        "itself. The finding is in bone.gates as INFECTION_IS_NOT_ONLY_A_COST, from the "
        "RANDOMISED 20-dog limb-sparing trial (685 days against 289, p = 0.034, Liptak 2006, "
        "PMID 16911152), which is better evidence than either cohort added here. The pass "
        "reported it as missing because it searched the catalogue and the escape ledger and not "
        "the whole package. What these two cohorts genuinely add is a second and third "
        "independent replication, an effect size as a hazard ratio, and the negative control. "
        "What they do not add is the finding.",
    "sources": "Lascelles 2005, PMID 16252138, doi 10.1245/ASO.2005.01.011; Thrall 1990, PMID "
               "2370184, doi 10.1016/0360-3016(90)90308-7.",
}

# THREE. An addition the pass first reported as missing WAS ALREADY HERE, under the name of the
# thing rather than the name of the habit. The near-miss is recorded in the function below,
# because it is the same defect the pass exists to catch.

# Classes searched and found EMPTY for this disease in the dog. They stay in the universe as
# classes with no member, which is different from being absent from it.
SEARCHED_AND_EMPTY = {
    "bispecific": "searched PubMed for bispecific antibodies in this tumour in the dog: nothing. "
                  "To be assessed by transfer from the human work on the same targets.",
    "transplant": "searched PubMed for marrow or stem-cell transplant and for high-dose "
                  "chemotherapy with rescue in this tumour in the dog: nothing.",
}

# 'epigenetic' and 'metabolic' name a FIELD, not a target, which is how a sibling line of this
# project came to apply one drug class's mechanism to another's figures. The class left this
# record on the fifth pass, when it gained its first member: a drug that does not correct the
# altered gene found in 42% of these tumours (Gardner 2019, PMID 31341965 -- still untested in
# dogs against that target) but raises the trigger a killer cell reads, on evidence of its own.
# Any agent entered under a field name has to be checked against its own target, and the two
# arguments are carried separately in the entries themselves.
A_CLASS_NAME_THAT_IS_A_FIELD_NOT_A_TARGET = ("epigenetic", "metabolic", "host_directed")

# Named in the 2025 consensus guideline (PMID 41059462) and NOT read at a primary source this pass.
NAMED_IN_A_SECONDARY_SOURCE_ONLY = (
    "a DNA vaccine against CSPG4", "a licensed dog antibody against PD-1", "OX40 activators",
    "an antibody against nerve growth factor, for bone pain", "radiation with carboplatin",
)

# Searched once, with nothing found in dogs with this disease.
DELIVERY_ROUTES_SEARCHED_AND_EMPTY = (
    "isolated perfusion of the limb", "electric pulses with chemotherapy (one modelling paper)",
    "heat, light-activated drugs, neutron capture",
)


def validate() -> dict:
    for c in CANDIDATES:
        if c.cls not in CLASSES:
            raise UnknownName(f"{c.name}: unknown class {c.cls!r}")
        if c.tier not in TIERS:
            raise UnknownName(f"{c.name}: unknown tier {c.tier!r}")
        if c.negative_basis not in NEGATIVE_BASES:
            raise UnknownName(f"{c.name}: unknown negative basis {c.negative_basis!r}")
        if c.status != NOT_YET_SCORED:
            raise UnknownName(f"{c.name}: status {c.status!r}; nothing is scored in this module")
        if not (c.what_is_known and c.evidence):
            raise UnknownName(f"{c.name}: empty field")
    for key in SEARCHED_AND_EMPTY:
        if key not in CLASSES:
            raise UnknownName(f"SEARCHED_AND_EMPTY names an unknown class {key!r}")
        if members(key):
            raise UnknownName(f"{key} is recorded as empty but has members")
    for key in CLASSES:
        if not members(key) and key not in SEARCHED_AND_EMPTY:
            raise UnknownName(f"{key} has no member and no recorded search")
    names = [c.name for c in CANDIDATES]
    if len(set(names)) != len(names):
        raise UnknownName("two candidates share a name")
    return {"candidates": len(CANDIDATES), "classes": len(CLASSES)}


def members(cls: str) -> tuple[Candidate, ...]:
    if cls not in CLASSES:
        raise UnknownName(f"unknown class {cls!r}")
    return tuple(c for c in CANDIDATES if c.cls == cls)


def candidate_named(name: str) -> Candidate:
    for c in CANDIDATES:
        if c.name == name:
            return c
    raise UnknownName(f"no candidate is called {name!r}")


def closure_eligible(candidate: Candidate) -> bool:
    """Rule 13: a theoretical agent never counts toward closure. The tier decides, here."""
    if candidate.tier not in TIERS:
        raise UnknownName(f"unknown tier {candidate.tier!r}")
    return candidate.tier != THEORETICAL


def eligible_candidates() -> tuple[Candidate, ...]:
    return tuple(c for c in CANDIDATES if closure_eligible(c))


def measured_negatives() -> tuple[Candidate, ...]:
    """Candidates with a negative result already on record in dogs with this disease."""
    return tuple(c for c in CANDIDATES if c.negative_basis)


def rule_9_coverage() -> dict:
    """Each entry of the rule-9 minimum list, and whether a class here answers it."""
    validate()
    answered: dict[str, list[str]] = {need: [] for need in RULE_9_MINIMUM}
    for key, (_, need) in CLASSES.items():
        if need:
            if need not in answered:
                raise UnknownName(f"{key} answers {need!r}, which is not in the rule-9 list")
            answered[need].append(key)
    missing = [need for need, keys in answered.items() if not keys]
    if missing:
        raise UnknownName(f"no class answers: {missing}")
    return {
        need: {"classes": tuple(keys),
               "members": sum(len(members(k)) for k in keys),
               "searched_and_empty": tuple(k for k in keys if k in SEARCHED_AND_EMPTY)}
        for need, keys in answered.items()
    }


def headline() -> dict:
    validate()
    by_tier = {t: sum(1 for c in CANDIDATES if c.tier == t) for t in TIERS}
    return {
        "classes": len(CLASSES),
        "classes_with_members": sum(1 for k in CLASSES if members(k)),
        "classes_searched_and_empty": tuple(SEARCHED_AND_EMPTY),
        "candidates": len(CANDIDATES),
        "by_tier": by_tier,
        "eligible_for_closure": len(eligible_candidates()),
        "with_a_negative_result_on_record": len(measured_negatives()),
        "scored": sum(1 for c in CANDIDATES if c.status != NOT_YET_SCORED),
    }


def what_a_second_reading_of_our_own_citations_found() -> dict:
    """The mining pass, as a result rather than a note.

    A source cited for one fact can carry an option nobody read out of it. This line's 150
    citations were re-read for interventions; what came out is one bundled row covering six
    operations, one measured effect that was being carried as a pure cost, and one more
    controlled addition without benefit.
    """
    infection_rates = tuple(r["measured"] for r in RECONSTRUCTIONS if "infection" in r["measured"])
    return {
        "citations_re_read": 150,
        "one_row_that_is_six_operations": {
            "row": "limb-sparing surgery with an implant or graft",
            "techniques": tuple(r["technique"] for r in RECONSTRUCTIONS),
            "dogs_each": tuple(r["dogs"] for r in RECONSTRUCTIONS),
            "infection_measured_separately_in": len(infection_rates),
            "why_it_matters": WHY_THE_BUNDLE_MATTERS,
        },
        "a_cost_that_is_also_an_effect": INFECTION_AT_THE_GRAFT,
        "what_the_pass_got_wrong_about_itself": {
            "claimed": "that continuous low-dose chemotherapy after the platinum was missing from "
                       "this catalogue, on the strength of a search for the word metronomic",
            "actually": "it was already here, from the same paper, as 'daily low-dose "
                        "cyclophosphamide after carboplatin', filed against three escapes",
            "why_the_search_missed_it": "the catalogue names the thing and the paper names the "
                                       "habit, so a search for the label found nothing while the "
                                       "entry sat a few rows away. The mining pass hit the defect "
                                       "it exists to catch: a search for a word rather than for "
                                       "the thing the word means.",
            "what_was_kept": "the figures the pass did add to that entry -- the 39-dog "
                             "denominator, the dose, the meloxicam, and a median of 94 days on "
                             "treatment before bladder inflammation stopped it in 58% of dogs, "
                             "which says the regimen was barely given as well as being without "
                             "effect",
        },
        "one_more_measured_negative": "radiation before limb-sparing surgery, 21 dogs, now filed "
                                      "against spread before treatment and against harm",
        "what_was_already_covered": (
            "isolated perfusion of the limb, electric pulses with chemotherapy, light-activated "
            "drugs and neutron capture were already recorded as searched and empty, and the "
            "bone-seeking radioactive drug and the inhaled agents were already candidates, so "
            "the pass did not add a class"),
        "the_general_form": (
            "re-read a citation for what it DID, not only for the number it was taken for. The "
            "two defects this found are mirror images: a row that bundles six interventions "
            "reports whichever one it was written from, and a quantity that runs against an "
            "option gets no more scrutiny than one that favours it."),
    }


# ---------------------------------------------------------------------------------------------
# The metabolic axis, searched for this disease, and what the search found
# ---------------------------------------------------------------------------------------------

THE_METABOLIC_AXIS = {
    "why_it_was_searched": "A metabolic DEPENDENCY is categorically different from every other "
        "class in this catalogue, because the treatment never has to arrive anywhere in "
        "particular: a cell that cannot make a building block fails wherever it is. That is the "
        "shape of the problem on this line, where every open cell is a delivery problem and the "
        "sites still open are the two a drug in the blood cannot reach.",
    "what_was_found_in_this_disease": "High glucose drives stemness in cell lines of this tumour, in this species, "
        "through the hexosamine pathway and O-GlcNAcylation, and knocking down the transferase "
        "markedly suppressed tumour growth in vivo; the modified proteins sit in the Wnt and "
        "Notch pathways (Wang 2026, PMID 42587769, doi 10.3390/cells15151359, Northeast "
        "Agricultural University, Harbin).",
    "which_route_it_bears_on": "stem_like_cells, which is one of the routes nothing in the "
        "current programme answers at the sites still open.",
    "tier": "THEORETICAL as an agent and so it may not count: the target is validated by "
        "knockdown and by a xenograft, inhibitors of the transferase exist as laboratory tools, "
        "and there is no dose, no schedule and no exposure in a dog. It is recorded as an "
        "assessed class with a named target rather than as a candidate, which is this project's "
        "own rule about an assumed kill becoming the best answer to every route.",
    "what_would_move_it": "a transferase inhibitor given to a dog with a measured exposure, at "
        "which point it becomes a near-future agent with a transferred kill rather than a target.",
    "the_oral_metabolic_agent_searched_separately": "Sodium dichloroacetate has one in-vivo "
        "canine trial, in mammary tumours rather than this disease: 19 bitches, 10 mg/kg twice "
        "daily for 15 days before surgery, 9 with reduced tumour volume, 9 stable, 1 "
        "progressive, with two vomiting, one diarrhoea and significant falls in haematocrit and "
        "white cells (Kluthcovsky 2024, PMID 38692860, doi 10.1292/jvms.23-0393). THAT FIGURE "
        "MAY NOT BE USED AS A SHRINKAGE READOUT and the reasons are in the paper's own body "
        "rather than its abstract: the tumours were measured with CALIPERS THROUGH THE SKIN, the "
        "authors warn that swelling contributes to the measurement, and FIVE OF THE NINE THAT "
        "SHRANK WERE BENIGN. A benign tumour shrinking says nothing about a malignant one, and "
        "a caliper reading through skin is not a tumour volume. The authors' own conclusion is "
        "safety and POTENTIAL cytoreduction in some cases. In this disease there is nothing in "
        "vivo: the only canine work is in prostate and bladder cell lines (PMID 27748833, PMID "
        "34570803). So the class is live, the agent is not, and the lesson is the general one "
        "about reading an abstract for a number and the body for whether the number means what "
        "it says.",
    "languages_searched": "English, and the finding that matters came from a Chinese group "
        "publishing in English; Japanese and Korean searched for the same axis in this disease "
        "and empty.",
}

THE_ONLY_SHRINKAGE_MEASURED_READOUT = (
    "ONE RESULT IN THIS LINE'S WHOLE RECORD IS MEASURED AS SHRINKAGE RATHER THAN AS A LONGER "
    "SURVIVAL, and it is at the site that kills these dogs: inhaled interleukin-15 in dogs with "
    "VISIBLE lung deposits, one complete response lasting over a year, one partial and five "
    "stable of 18 evaluable. That matters out of proportion to its size, because a shrinkage "
    "readout is not capped by the growth rate the way a survival readout is, so it is the only "
    "evidence here that could carry a holding claim rather than a clearing one. Two things keep "
    "it from doing so. The cohort mixed this tumour with oral melanoma, so the responses are not "
    "all this disease; and a response is not a clearance, which is a guard this line already runs. "
    "The same drug in the adjuvant setting did worse than the historical control."
)
