"""Every way this tumour gets past a treatment, with the rate the evidence gives for each.

A route is a population of tumour cells that survives because of WHAT IT IS (a target it lacks, a
drug it tolerates, an immune response it avoids), WHERE IT IS (too deep, outside the field, behind a
barrier) or because it is RESUPPLIED (a new tumour from the mutant lining, cells implanted by an
instrument). Each route names the treatment axes it defeats, so that closure can be computed: a
route is closed at a site only by an agent on an axis the route does not defeat, that reaches the
site, with a kill above the growth rate, inside the toxicity budget.

Obstruction is deliberately NOT in this file. It is not a population of cells that outlives a
treatment; it is a way the dog dies, and it is scored inside net survival
(`bladder_death_modes.py`).

The list is checked against a generic catalogue of resistance classes (`ESCAPE_AUDIT`) rather than
against itself (CLAUDE.md rule 9): every class must map to at least one route or state why it does
not apply, and every route must belong to a class.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from . import bladder_evidence as E
from .bladder_sites import Channel


class Axis(str, Enum):
    """What a treatment acts through. An agent may sit on two (a target and a payload)."""
    COX = "prostaglandin blockade (COX inhibitor)"
    HER2_KINASE = "HER2/EGFR kinase blockade"
    HER2_SURFACE = "HER2 on the cell surface as an address (conjugate, vaccine)"
    RAF = "type I RAF inhibitor"
    MEK = "MEK inhibitor"
    VESSEL = "blood-vessel signalling blockade (VEGFR/PDGFR)"
    TREG = "regulatory T-cell depletion (anti-CCR4)"
    CHECKPOINT = "PD-1/PD-L1 blockade"
    VACCINE = "vaccine or other induced T-cell response"
    TUBULIN = "tubulin poisons, including conjugate payloads"
    DNA_CROSSLINK = "DNA cross-linkers and alkylators (platinum, mitomycin, chlorambucil)"
    TOPO2 = "topoisomerase II poisons"
    ANTIMETABOLITE = "antimetabolites and demethylating agents"
    RADIATION = "ionising radiation"
    ISCHAEMIA = "cutting the blood supply (embolisation)"
    PORATION = "electrical poration of cell membranes"
    TOXIN = "targeted protein toxin"
    FOLATE_ADDRESS = "folate receptor as an address"
    NECTIN4_ADDRESS = "nectin-4 as an address"
    EXCISION = "surgical removal"
    NK_CELL = "transferred natural killer cells (needs no antigen and no dividing target)"
    PHAGOCYTOSIS = "macrophage eating, by blocking the tumour's 'do not eat me' signal"
    METABOLIC = ("starving the cell of a building block it cannot make (needs no antigen, no "
                 "dividing target, and no arrival at the site)")


class Family(str, Enum):
    TARGET = "A. Target and pathway"
    TOLERANCE = "B. Drug and radiation tolerance"
    IMMUNE = "C. Immune evasion"
    PLACE = "D. Place"
    SUPPLY = "E. Resupply"


class When(str, Enum):
    AT_DETECTION = "present at detection in a share of dogs"
    UNDER_TREATMENT = "arises under the treatment it defeats"
    ALWAYS = "a property of the anatomy, present in every dog"
    AFTER = "arises after treatment, from the lining or from a procedure"


@dataclass(frozen=True)
class Route:
    key: str
    family: Family
    name: str
    mechanism: str
    when: When
    defeats: tuple[Axis, ...]
    defeats_channels: tuple[Channel, ...]
    evidence: tuple[str, ...]          # ledger keys
    rate: str                          # written from the ledger by `_n()` below
    measured_in: str                   # the strength of the rate, in words
    note: str = ""


def _n(key: str, invert: bool = False) -> str:
    """'15 of 44 (34%)' from a (count, of) ledger entry; never retyped by hand."""
    k, of = E.value(key)
    if invert:
        k = of - k
    return f"{k} of {of} ({100 * k / of:.0f}%)"


def _pooled(prefix: str, invert: bool = False) -> str:
    k, of = E.pooled(prefix)
    if invert:
        k = of - k
    return f"{k} of {of} ({100 * k / of:.0f}%)"


def _cold_by_microscopy() -> str:
    ph = E.value("immune.phenotype")
    k, of = ph["excluded"] + ph["desert"], sum(ph.values())
    return f"{k} of {of} ({100 * k / of:.0f}%)"


def _low_oxygen_reason() -> str:
    k, of = E.value("radiation.low_oxygen_marker_not_raised")
    return (f"the low-oxygen marker HIF-1 alpha was not raised in these tumours against normal "
            f"bladder in the one study that measured it ({k} tumours against {of} normal bladders, "
            f"by staining and by RNA sequencing, a 1.3-fold difference that was not significant); "
            f"no route is charged, and tolerance of radiation is carried under B4 whatever its "
            f"cause. The authors' own limit is kept: they excluded this marker, not every protein "
            f"of low oxygen and blood-vessel growth, so the class is answered for the marker that "
            f"was measured and stays open for the rest")


ROUTES: dict[str, Route] = {}


def _r(key, family, name, mechanism, when, defeats, evidence, rate, measured_in, channels=(),
       note=""):
    if key in ROUTES:
        raise ValueError(f"route {key} is declared twice")
    for k in evidence:
        E.fact(k)
    ROUTES[key] = Route(key, family, name, mechanism, when, tuple(defeats), tuple(channels),
                        tuple(evidence), rate, measured_in, note)


A, F, W = Axis, Family, When

# ---------------------------------------------------------------------------- A. target, pathway
_r("A1", F.TARGET, "The tumour has no driver mutation, or a different lesion in the same pathway",
   "A type I RAF inhibitor only blocks the mutant protein. Without it the drug does nothing, and in "
   "cells with normal RAF it switches the pathway ON.",
   W.AT_DETECTION, (A.RAF,),
   tuple(k for k in E.FACTS if k.startswith("driver.present.")) + (
       "driver.terriers", "driver.alternative_lesion_in_negative",
       "driver.raf_inhibitor_new_skin_tumours", "resistance.mek_any_driver_status"),
   f"driver absent in {_pooled('driver.present.', invert=True)} of tumours across eight series "
   f"({_n('driver.terriers', invert=True)} in terriers); {_n('driver.alternative_lesion_in_negative')} "
   f"of driver-negative tumours carry another lesion in the same pathway",
   "counted in dogs' tumours",
   note="New squamous skin tumours in 18% of dogs on the RAF inhibitor are the same effect seen "
        "in normal skin.")
_r("A2", F.TARGET, "The pathway switches back on under the drug",
   "Signalling rebounds through the ErbB receptors within a day of RAF or MEK blockade.",
   W.UNDER_TREATMENT, (A.RAF, A.MEK),
   ("driver.raf_inhibitor_response", "driver.raf_inhibitor_pfi_days",
    "resistance.mek_rebound_hours", "resistance.erbb_bypass"),
   f"{_n('driver.raf_inhibitor_response')} partial remissions and no complete one on the RAF "
   f"inhibitor, lost at a median of {E.value('driver.raf_inhibitor_pfi_days')} days; rebound by "
   f"{E.value('resistance.mek_rebound_hours')} hours in cell lines",
   "counted in dogs for the RAF inhibitor; cell lines for the rebound",
   note="The laboratory answer to this route is an ErbB inhibitor given with the MEK inhibitor.")
_r("A3", F.TARGET, "Low HER2",
   "Nothing for a HER2 drug or a HER2-addressed conjugate to act on.",
   W.AT_DETECTION, (A.HER2_KINASE, A.HER2_SURFACE),
   ("her2.positive.trial", "her2.positive.tsuboi", "her2.positive.millanta"),
   f"HER2 not overexpressed in {_pooled('her2.positive.', invert=True)} of tumours across three "
   f"series ({_n('her2.positive.trial', invert=True)} in the lapatinib trial itself)",
   "counted in dogs' tumours")
_r("A4", F.TARGET, "Growth that does not depend on prostaglandin",
   "The COX inhibitor works indirectly, through prostaglandin and the immune response; a tumour "
   "that does not need that signal is untouched.",
   W.AT_DETECTION, (A.COX,), ("cox.progression_as_best_response",),
   f"{_n('cox.progression_as_best_response')} of dogs progress as their best response on a COX "
   f"inhibitor alone",
   "counted in dogs diagnosed on clinical signs; 0 of 24 in the screened cohort")
_r("A5", F.TARGET, "Blood supply that does not depend on the blocked signal",
   "The vessel-directed drugs help the dogs whose vessels respond (those whose blood pressure "
   "rises); the others gain little.",
   W.AT_DETECTION, (A.VESSEL,),
   ("vascular.hypertension_hazard_ratio", "resistance.sorafenib_pfs_days",
    "vascular.driver_not_predictive"),
   f"benefit confined to dogs with a pressure rise (hazard ratio "
   f"{E.value('vascular.hypertension_hazard_ratio')}); control lost at a median of "
   f"{E.value('resistance.sorafenib_pfs_days')} days",
   "counted in dogs")
_r("A6", F.TARGET, "Bypass through a sister receptor under the HER2 drug",
   "Other ErbB receptors and their ligands are raised and carry the signal instead.",
   W.UNDER_TREATMENT, (A.HER2_KINASE,),
   ("resistance.lapatinib_pfs_days", "resistance.erbb_bypass"),
   f"control on lapatinib lost at a median of {E.value('resistance.lapatinib_pfs_days')} days",
   "counted in dogs; the mechanism is from cell lines")
_r("A7", F.TARGET, "The address is lost under an addressed drug",
   "Cells that drop HER2, nectin-4 or the folate receptor are invisible to a conjugate built on it.",
   W.UNDER_TREATMENT, (A.HER2_SURFACE, A.NECTIN4_ADDRESS, A.FOLATE_ADDRESS),
   ("her2.positive.trial", "lineage.divergent"),
   "no count in dogs: carried as a transferred mechanism with the cell-type change (B6) as its "
   "measured source of address-negative cells",
   "transferred from the human experience with conjugates; direction: a route to charge, not a "
   "rate to credit")

# ---------------------------------------------------------------------------- B. tolerance
_r("B1", F.TOLERANCE, "Tubulin-drug tolerance",
   "Efflux pumps and tubulin changes; shared by vinblastine and by the payloads of the HER2, "
   "nectin-4 and folate conjugates.",
   W.AT_DETECTION, (A.TUBULIN,), ("vinca.response",),
   f"no remission in {_n('vinca.response', invert=True)} of dogs on vinblastine alone",
   "counted in dogs")
_r("B2", F.TOLERANCE, "DNA-damage tolerance",
   "Repair and tolerance of cross-links.",
   W.AT_DETECTION, (A.DNA_CROSSLINK,), ("platinum.response", "platinum.progression"),
   f"no remission in {_n('platinum.response', invert=True)} of dogs on cisplatin alone; "
   f"{_n('platinum.progression')} progressing by day 42",
   "counted in dogs")
_r("B3", F.TOLERANCE, "Topoisomerase-drug tolerance",
   "The randomised arm, not the single-arm series, is the measure.",
   W.AT_DETECTION, (A.TOPO2,), ("anthracenedione.response",),
   f"no remission in {_n('anthracenedione.response', invert=True)} of dogs on mitoxantrone with a "
   f"COX inhibitor", "counted in dogs, randomised arm")
_r("B4", F.TOLERANCE, "Radiation-tolerant clone",
   "Sensitivity to radiation differs between dogs by more than tenfold.",
   W.AT_DETECTION, (A.RADIATION,), ("radiation.sensitivity_spread",),
   f"the dose halving viability ranges from {E.value('radiation.sensitivity_spread')[0]} to "
   f"{E.value('radiation.sensitivity_spread')[1]} Gy across dogs' organoids",
   "measured in organoids grown from dogs' tumours")
_r("B5", F.TOLERANCE, "Sleeping cells",
   "Cells that are not dividing survive every drug that needs division, and a drug that arrests "
   "the cycle without killing adds to them.",
   W.UNDER_TREATMENT,
   (A.TUBULIN, A.ANTIMETABOLITE, A.TOPO2, A.MEK, A.HER2_KINASE, A.RAF, A.VESSEL, A.COX),
   ("resistance.late_progression_days", "resistance.mek_arrest"),
   f"regrowth after up to {E.value('resistance.late_progression_days')} days of control on a COX "
   f"inhibitor; the MEK inhibitor arrests rather than kills in organoids",
   "the interval is counted in screened dogs; the arrest is from organoids",
   note="This is the route that decides whether treatment can stop. No count of sleeping cells "
        "exists, so their share is carried as a prior and swept.")
_r("B6", F.TOLERANCE, "Change of cell type",
   "Glandular, sarcomatoid and squamous forms, and switching between the luminal and basal types, "
   "change which targets and addresses a cell carries.",
   W.AT_DETECTION, (A.HER2_KINASE, A.HER2_SURFACE, A.NECTIN4_ADDRESS, A.FOLATE_ADDRESS),
   ("lineage.divergent", "lineage.sarcomatoid", "immune.luminal"),
   f"divergent differentiation in {_n('lineage.divergent')} of tumours, sarcomatoid in "
   f"{_n('lineage.sarcomatoid')}", "counted in dogs' tumours")
_r("B7", F.TOLERANCE, "Blocked cell death",
   "With TP53 lost, damage that should trigger death is survived.",
   W.AT_DETECTION, (A.DNA_CROSSLINK, A.TOPO2, A.RADIATION), ("immune.tp53_driver",),
   "TP53 is a recurrent driver in 87 sequenced tumours; the share is not in the text read",
   "counted in dogs' tumours (presence), no share",
   note="Charged as a partial defeat of the three DNA-damaging axes, never as a complete one.")
_r("B8", F.TOLERANCE, "Fast-mutating subset",
   "Loss of mismatch repair raises the supply of every acquired route in this list.",
   W.AT_DETECTION, (), ("immune.low_mutation_burden",),
   "a subset with both copies of MSH2 lost; the share is not in the text read",
   "counted in dogs' tumours (presence), no share",
   note="Defeats no axis by itself: it multiplies the rate of the routes marked 'arises under "
        "treatment'. It is also the subset most visible to the immune system.")

# ---------------------------------------------------------------------------- C. immune
_r("C1", F.IMMUNE, "Immune-cold tumour",
   "No T cells inside the tumour, so nothing for an immune drug to release.",
   W.AT_DETECTION, (A.TREG, A.CHECKPOINT, A.VACCINE),
   ("immune.hot", "immune.phenotype", "immune.luminal"),
   f"not immune-infiltrated in {_n('immune.hot', invert=True)} of tumours by gene signature; by "
   f"microscopy the excluded and desert patterns together are {_cold_by_microscopy()}",
   "counted in dogs' tumours; the two methods disagree and both are carried")
_r("C2", F.IMMUNE, "A different brake, and little to recognise",
   "The checkpoint in use is B7-H4 rather than PD-L1, and the tumour carries few mutations for "
   "T cells to see.",
   W.AT_DETECTION, (A.CHECKPOINT, A.VACCINE),
   ("immune.pdl1_positive", "immune.b7h4_high", "immune.low_mutation_burden"),
   f"PD-L1 absent in {_n('immune.pdl1_positive', invert=True)} of tumours; B7-H4 medium or high "
   f"in {_n('immune.b7h4_high')}", "counted in dogs' tumours")
_r("C3", F.IMMUNE, "Regulatory T cells called in by the driver",
   "The driver mutation makes the tumour release CCL17, which recruits regulatory T cells.",
   W.AT_DETECTION, (A.CHECKPOINT, A.VACCINE), ("immune.driver_recruits_tregs",),
   "present wherever the driver is; no separate count",
   "shown in dogs' tumours and urine",
   note="This is the route the anti-CCR4 antibody is aimed at, so it defeats the OTHER immune "
        "axes and not that one.")
_r("C4", F.IMMUNE, "Lactate shield",
   "Lactate exported by the tumour turns arriving T cells into regulatory ones.",
   W.AT_DETECTION, (A.CHECKPOINT, A.VACCINE, A.TREG), ("immune.lactate_shield",),
   "no count in dogs; the transporter is on most of these tumours",
   "cell lines and tissue staining",
   note="Two agents already in the catalogue act on it: the HER2 drug (upstream) and an NSAID "
        "that also blocks the transporter.")
_r("C5", F.IMMUNE, "T cells held at the edge by scar and stroma",
   "Fibrous reaction around the tumour keeps T cells and large drugs out.",
   W.AT_DETECTION, (A.TREG, A.CHECKPOINT, A.VACCINE), ("immune.excluded",),
   f"{_n('immune.excluded')} of tumours", "counted in dogs' tumours")
_r("C6", F.IMMUNE, "Myeloid suppressor cells",
   "Drawn in by CX3CL1, they switch T cells off.",
   W.AT_DETECTION, (A.TREG, A.CHECKPOINT, A.VACCINE), ("immune.cx3cl1_hazard_ratio",),
   f"dogs with high tumour CX3CL1 did better on sorafenib (hazard ratio "
   f"{E.value('immune.cx3cl1_hazard_ratio')}), the drug that lowers it",
   "counted in dogs (association)")
_r("C7", F.IMMUNE, "Immune exhaustion at progression",
   "The immune response that a drug releases wears out.",
   W.UNDER_TREATMENT, (A.TREG, A.CHECKPOINT, A.VACCINE),
   ("immune.failure_at_progression", "resistance.anti_ccr4_pfs_days"),
   f"control on the anti-CCR4 antibody lost at a median of "
   f"{E.value('resistance.anti_ccr4_pfs_days')} days", "counted in dogs")

_r("C8", F.IMMUNE, "Little for a natural killer cell to trigger on",
   "The killer arrives but the tumour shows few of the stress flags that switch it on, so it is "
   "not told to kill.",
   W.AT_DETECTION, (A.NK_CELL,), ("nk.activating_receptor_low", "nk.metastasis_free_at_6_months"),
   f"{E.pooled('nk.metastasis_free_at_6_months')[0]} of "
   f"{E.pooled('nk.metastasis_free_at_6_months')[1]} dogs free of spread at six months on this "
   f"treatment, so the other half escaped it",
   "counted in dogs (another tumour)",
   note="This route and C9 were MISSING until the escape list was audited against the ways a "
        "tumour can be KILLED rather than the ways a treatment FAILS. Both of these kill mechanisms "
        "work on a cell that is not dividing and shows no antigen, which is exactly the corner the "
        "catalogue could not reach, so having no route against them would have let the model credit "
        "them with facing no resistance at all.")
_r("C9", F.IMMUNE, "The tumour tells macrophages not to eat it",
   "CD47 on the tumour holds the eating signal off; the axis is conserved and working in the dog.",
   W.AT_DETECTION, (A.PHAGOCYTOSIS,), ("phagocytosis.cd47_axis_conserved",),
   "shown on canine material: the axis is conserved biochemically and functionally, and blocking "
   "it makes canine cancer cells edible",
   "shown in dog cells (another tumour)")

_r("A8", F.TARGET, "The silenced enzyme comes back",
   "Arginine starvation only kills a cell that cannot make its own arginine, and the enzyme that "
   "makes it is switched off epigenetically rather than deleted. The tumour switches it back on and "
   "feeds itself again.",
   W.UNDER_TREATMENT, (A.METABOLIC,), ("metabolic.ass1_reexpression_escape",
                                       "metabolic.adi_outcome_uveal"),
   f"control lost at a median of {E.value('metabolic.adi_outcome_uveal'):.0f} days on the arm whose "
   f"rebiopsies showed the enzyme back",
   "measured in rebiopsies at progression (another tumour)",
   note="This route was written from the SAME paper that supplies the agent's outcome anchor, and "
        "it is the reason a metabolic dependency closes a stratum rather than the disease: the "
        "dependency is real but reversible. An epigenetic silencing is the one kind of target that "
        "can be restored without a mutation, so the escape is expected rather than surprising.")

_r("C10", F.IMMUNE, "The trigger flags are shed as decoys",
   "The flags that switch an antigen-independent killer on are cut off the surface and float free, "
   "which both strips the cell and blunts the receptor.",
   W.AT_DETECTION, (A.NK_CELL,), ("nk.ligand_shedding_decoy",),
   "documented in human tumours; not measured in this tumour in any species, and carried because it "
   "counts AGAINST the programme",
   "reviewed in human tumours",
   note="The second half of the reverse audit: a treatment failing WITH ITS TARGET FULLY DISPLAYED. "
        "C8 is the flag never being there; this is the flag being removed and turned into a decoy. "
        "They are kept apart rather than bundled, because one is measured in canine tissue and the "
        "other is not.")

# ---------------------------------------------------------------------------- D. place
_r("D1", F.PLACE, "Too deep for an instilled drug",
   "A drug put into the bladder halves every half millimetre of wall.",
   W.ALWAYS, (), ("depth.halving_distance_um", "case.muscle_or_deeper"),
   f"{_n('case.muscle_or_deeper')} of screened tumours are in muscle or deeper; the drug halves "
   f"every {E.value('depth.halving_distance_um')} micrometres",
   "depth profile measured in the dog bladder wall; stage counted in screened dogs",
   channels=(Channel.INSTILLED,))
_r("D2", F.PLACE, "Beyond the cut edge or outside the treated volume",
   "Tumour runs along the urethra, the ureter openings and the prostatic ducts.",
   W.ALWAYS, (A.EXCISION,),
   ("margin.positive", "margin.recurrence_after_partial", "site.prostatic_duct_extension"),
   f"tumour at the cut edge in {_n('margin.positive')} of whole-bladder removals; local "
   f"recurrence in {_n('margin.recurrence_after_partial')} after partial removal",
   "counted at surgery in dogs",
   channels=(Channel.EXCISION, Channel.ARTERIAL, Channel.PELVIC_BEAM))
_r("D3", F.PLACE, "Already spread but invisible at detection",
   "Deposits below the limit of imaging are outside every local treatment.",
   W.AT_DETECTION, (A.EXCISION, A.ISCHAEMIA, A.PORATION),
   ("case.node_or_distant_on_imaging", "case.distant_at_death", "site.nodes_at_enrolment"),
   f"nothing visible in 32 of 32 screened dogs, yet "
   f"{100 * E.value('case.distant_at_death'):.0f}% had distant spread at death",
   "counted in screened dogs",
   channels=(Channel.INSTILLED, Channel.PELVIC_BEAM, Channel.ARTERIAL, Channel.EXCISION))
_r("D4", F.PLACE, "Behind a barrier: brain and eye",
   "Drugs and antibodies carried by blood do not enter in useful amounts.",
   W.ALWAYS, (), ("necropsy.brain", "site.eye_case", "reach.mek_inhibitor_brain"),
   f"brain deposits in {100 * E.value('necropsy.brain'):.1f}% of 137 dogs at necropsy; the eye in "
   f"one case report", "counted at necropsy in dogs",
   channels=(Channel.BLOOD_SMALL, Channel.BLOOD_ANTIBODY))
_r("D5", F.PLACE, "The prostate ducts",
   "Tumour spreading along the ducts sits in a gland with poor drug entry and beyond a bladder "
   "operation.",
   W.AT_DETECTION, (A.EXCISION,), ("site.prostate_in_males", "site.prostatic_duct_extension"),
   f"prostate involved in {100 * E.value('site.prostate_in_males'):.0f}% of male dogs; along the "
   f"ducts in {_n('site.prostatic_duct_extension')}", "counted in dogs",
   channels=(Channel.INSTILLED, Channel.EXCISION))

# ---------------------------------------------------------------------------- E. resupply
_r("E1", F.SUPPLY, "A new tumour from the mutant lining",
   "The driver mutation is already in lining that looks normal, so clearing one tumour does not "
   "stop the next.",
   W.AFTER, (),
   ("field.mutant_urine_without_tumour", "field.incidence_three_years", "case.multifocal",
    "field.new_site_after_benign_nodule", "field.incidence_extended"),
   f"driver mutation in the urine of {_n('field.mutant_urine_without_tumour')} of tumour-free "
   f"dogs; a tumour in {_n('field.incidence_three_years')} of screened dogs within three years; "
   f"{_n('case.multifocal')} multifocal at detection",
   "counted in screened dogs",
   note="Defeats every treatment that is stopped, whatever its axis. It is closed by treating the "
        "lining and by finding the next tumour early, not by a stronger drug.")
_r("E2", F.SUPPLY, "Implantation by an instrument or an operation",
   "Tumour cells are carried into the abdominal wall, a needle track or a new part of the lining.",
   W.AFTER, (),
   ("site.wall_seeding_after_cystotomy", "site.wall_seeding_without_cystotomy",
    "site.needle_tract_seeding_case", "site.wall_seeding_course"),
   f"abdominal wall tumour in {_n('site.wall_seeding_after_cystotomy')} of dogs after a cystotomy "
   f"against {_n('site.wall_seeding_without_cystotomy')} without one",
   "counted in dogs",
   note="A cost charged to any procedure that opens or punctures the bladder; no remission in any "
        "treated dog once established.")


# -------------------------------------------------------------------------------------------------
# The independent audit: generic resistance classes, each mapped to routes or explained.
# -------------------------------------------------------------------------------------------------
ESCAPE_AUDIT: dict[str, tuple[tuple[str, ...], str]] = {
    "the drug's target is absent or altered": (("A1", "A3"), ""),
    "the blocked pathway is re-activated downstream or upstream": (("A2", "A8"), ""),
    "a parallel pathway carries the signal": (("A6", "A4", "A5"), ""),
    "the targeted antigen is lost": (("A7", "B6"), ""),
    "the drug is pumped out or never accumulates": (("B1", "D4", "D5"), ""),
    "the drug is inactivated or its damage repaired": (("B2", "B3"), ""),
    "cell death is blocked": (("B7",), ""),
    "the cell stops dividing (dormancy, persisters, stem-like cells)": (("B5",), ""),
    "the cell changes type": (("B6",), ""),
    "radiation is tolerated": (("B4", "B7"), ""),
    "the genome mutates fast": (("B8",), ""),
    "the tumour is several independent clones": (("E1", "A1", "A3"), ""),
    "the immune system cannot see the tumour": (("C1", "C2"), ""),
    "the immune response is suppressed locally": (("C3", "C4", "C5", "C6"), ""),
    "the immune response is exhausted": (("C7",), ""),
    "the tumour shows no stress flag for an antigen-independent killer": (("C8",), ""),
    "the tumour blocks being eaten": (("C9",), ""),
    "the trigger is shed as a soluble decoy": (("C10",), ""),
    "the tumour turns up its complement brakes": ((), "NOT YET ASSESSED in this tumour. No canine "
        "measurement of the complement brakes was found, and no agent in this catalogue is claimed "
        "to kill through complement, so there is no mechanism here to resist. It is recorded rather "
        "than excluded: if an antibody were ever credited with killing through complement on this "
        "line, this class would have to be answered first. No paper is cited because none was read "
        "for it."),
    "the blood supply adapts": (("A5",), ""),
    "low oxygen protects the tumour": ((), _low_oxygen_reason()),
    "the tumour depends on a nutrient and adapts": ((), "no dependency has been measured in this "
                                                        "tumour in the dog; the lactate export it "
                                                        "does show is an immune route (C4). The "
                                                        "class is listed as NOT YET ASSESSED in "
                                                        "the candidate universe rather than "
                                                        "charged or credited"),
    "the drug cannot get deep enough": (("D1", "C5"), ""),
    "the treatment's field or margin misses tumour": (("D2",), ""),
    "tumour has already spread unseen": (("D3",), ""),
    "tumour sits behind a barrier": (("D4", "D5"), ""),
    "cells are implanted by the treatment itself": (("E2",), ""),
    "a new primary arises": (("E1",), ""),
}


# ---------------------------------------------------------------------------------------------
# THE SECOND AUDIT: against the ways a tumour cell can be KILLED.
#
# ESCAPE_AUDIT above checks the route list against a list of RESISTANCE CLASSES -- the ways a
# treatment fails. That is the wrong direction for finding a missing route, because a resistance
# class is written from the point of view of a drug that already exists, so a killing mechanism
# nobody has tried in this disease has no resistance class and therefore cannot show up as missing.
# Two other lines in this project each found the same hole this way: nothing in either escape
# ledger opposed the natural killer cell, because both ledgers had been built from the literature
# of T-cell therapy.
#
# So this audit runs the other way: enumerate how a tumour cell can be killed at all, and require
# each mechanism to have a route against it or a written reason. A mechanism with NO route is the
# dangerous shape, because the model then credits it with facing no resistance.
KILL_MECHANISM_AUDIT: dict[str, tuple[tuple[str, ...], tuple[Axis, ...], str]] = {
    "break the DNA directly": (("B2", "B3", "B4", "B7"),
                               (Axis.RADIATION, Axis.DNA_CROSSLINK), ""),
    "poison the division machinery": (("B1", "B5"), (Axis.TUBULIN, Axis.TOPO2), ""),
    "starve the cell of nucleotides": (("B5",), (Axis.ANTIMETABOLITE,), ""),
    "block a signal the cell depends on": (("A1", "A2", "A4", "A5", "A6"),
                                           (Axis.COX, Axis.HER2_KINASE, Axis.RAF, Axis.MEK,
                                            Axis.VESSEL), ""),
    "deliver a protein toxin inside the cell": (("A7", "B6"), (Axis.TOXIN, Axis.FOLATE_ADDRESS,
                                                               Axis.NECTIN4_ADDRESS), ""),
    "trigger the cell's own death programme": (("B7",), (), ""),
    "have a T cell kill it": (("C1", "C2", "C3", "C4", "C5", "C6", "C7"),
                              (Axis.TREG, Axis.CHECKPOINT, Axis.VACCINE), ""),
    "have a natural killer cell kill it": (("C8",), (Axis.NK_CELL,), ""),
    "have a macrophage eat it": (("C9",), (Axis.PHAGOCYTOSIS,), ""),
    "have an antibody recruit a killer to it": (("A7", "B6"), (Axis.HER2_SURFACE,), ""),
    "have an antibody recruit complement to it": ((), (),
        "NOT ASSESSED, and no agent in this catalogue is claimed to work this way: the antibodies "
        "here act by depleting regulatory T cells or as an address for a payload. Listed so that "
        "the absence is a stated finding."),
    "cut off its blood supply": (("A5", "D2"), (Axis.ISCHAEMIA,), ""),
    "break its membrane": (("D1", "D2"), (Axis.PORATION,), ""),
    "remove it physically": (("D2", "D3", "E2"), (Axis.EXCISION,), ""),
    "make it differentiate out of dividing": ((), (),
        "NOT YET ASSESSED. No differentiating agent has been tested in this tumour in any species "
        "that the search found, so there is no mechanism in the catalogue to resist. Recorded as "
        "unassessed rather than excluded."),
    "starve it of a building block it cannot make": (("A8",), (A.METABOLIC,), ""),
}


# What an ASSESSED mechanism is worth, kept apart from the audit tuple so the guard that a
# mechanism has a route OR a stated reason -- never both -- stays intact. That guard caught this
# entry being written into the wrong slot, which is what a guard is for.
KILL_MECHANISM_NOTES: dict[str, str] = {
    "starve it of a building block it cannot make":
        "The dependency is arginine, and the proxy that made it findable is the enzyme that lets a "
        "cell make its own: negative in 40% of bladder tumours by immunohistochemistry, by "
        "epigenetic silencing, with arginine depletion synthetically lethal in exactly those cells. "
        "Canine tumour lines die to arginase and healthy canine marrow progenitors survive nine "
        "days of it, a window measured in this budget's LIMITING organ. A dependency needs no "
        "antigen, no dividing target and NO ARRIVAL AT THE SITE -- the drug works on the blood, so "
        "a deposit in a lung sits in blood that no longer carries arginine. It is therefore the "
        "only axis in this catalogue, besides radiation, whose depth is not transferred from the "
        "primary. It covers a STRATUM rather than the disease, and route A8 is why: an epigenetic "
        "silencing is the one kind of target that can be restored without a mutation.",
}


def kill_mechanisms_without_a_route() -> dict:
    """The dangerous shape: a way of killing the tumour that no route in the ledger opposes."""
    bare = {m: reason for m, (routes, _, reason) in KILL_MECHANISM_AUDIT.items() if not routes}
    unopposed_axes = []
    for m, (routes, axes, _) in KILL_MECHANISM_AUDIT.items():
        if axes and not routes:
            unopposed_axes.append(m)
    return {"mechanisms": len(KILL_MECHANISM_AUDIT),
            "with_no_route": bare,
            "WITH_AN_AGENT_AXIS_AND_NO_ROUTE": unopposed_axes,
            "found_by_this_audit": ("C8", "C9"),
            "why_the_other_audit_missed_them":
                "a resistance class is written from the point of view of a drug that exists, so a "
                "killing mechanism never tried in this disease has no resistance class to be "
                "missing from"}


def validate_kill_mechanisms() -> dict:
    """Every kill mechanism maps to a route or carries a written reason; every route is reachable."""
    for m, (routes, axes, reason) in KILL_MECHANISM_AUDIT.items():
        if not routes and not reason:
            raise ValueError(f"kill mechanism {m!r} has no route and no stated reason")
        if routes and reason:
            raise ValueError(f"kill mechanism {m!r} has both a route and a reason; pick one")
        for r in routes:
            if r not in ROUTES:
                raise ValueError(f"kill mechanism {m!r} names an unknown route {r!r}")
        for a in axes:
            if not isinstance(a, Axis):
                raise ValueError(f"kill mechanism {m!r} names a non-axis {a!r}")
    covered = {a for _, (_, axes, _) in KILL_MECHANISM_AUDIT.items() for a in axes}
    missing = [a.name for a in Axis if a not in covered]
    if missing:
        raise ValueError(f"treatment axes that no kill mechanism accounts for: {missing}")
    out = kill_mechanisms_without_a_route()
    if out["WITH_AN_AGENT_AXIS_AND_NO_ROUTE"]:
        raise ValueError("a kill mechanism with an agent behind it and no route against it: "
                         f"{out['WITH_AN_AGENT_AXIS_AND_NO_ROUTE']}")
    return {"mechanisms": len(KILL_MECHANISM_AUDIT),
            "axes_accounted_for": len(covered),
            "unassessed": sorted(out["with_no_route"])}


def validate() -> dict:
    mapped = set()
    for cls, (routes, reason) in ESCAPE_AUDIT.items():
        if not routes and not reason:
            raise ValueError(f"audit class {cls!r} maps to no route and gives no reason")
        for r in routes:
            if r not in ROUTES:
                raise ValueError(f"audit class {cls!r} names an unknown route {r!r}")
            mapped.add(r)
    orphan = [k for k in ROUTES if k not in mapped]
    if orphan:
        raise ValueError(f"routes outside every audit class: {orphan}")
    for r in ROUTES.values():
        if not r.defeats and not r.defeats_channels and r.family not in (Family.SUPPLY,
                                                                         Family.TOLERANCE):
            raise ValueError(f"route {r.key} defeats nothing; a route must name what it gets past")
    by_family: dict[str, int] = {}
    for r in ROUTES.values():
        by_family[r.family.value] = by_family.get(r.family.value, 0) + 1
    return {"routes": len(ROUTES), "by_family": by_family, "audit_classes": len(ESCAPE_AUDIT),
            "classes_with_no_route": [c for c, (rs, _) in ESCAPE_AUDIT.items() if not rs]}


def defeated_axes(route_key: str) -> tuple[Axis, ...]:
    try:
        return ROUTES[route_key].defeats
    except KeyError:
        raise KeyError(f"{route_key!r} is not a route in the bladder escape ledger") from None
