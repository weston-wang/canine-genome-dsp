"""Escape enumeration for the Oral line: every way a cell of this tumour survives a treatment, and
every way the treatment kills the dog instead.

WHAT THIS MODULE IS
-------------------
The escape ledger is a grid of ROUTES x SITES. `oral_sites` holds the sites. This module holds the
routes, and nothing else: it states, for each route, the mechanism, what was counted and in which
dogs, which killing mechanisms the route defeats or weakens, which link of the T-cell chain it cuts,
and where it applies. It computes no verdict. A verdict belongs to `oral_closure`, which reads this
module and the agent catalogue together, so no closure can be stored in a table (`CLAUDE.md` rule 11
and the "stored record graded against itself" finding).

HOW A ROUTE EARNS ITS PLACE
---------------------------
Rule 9: the candidate universe is enumerated before any claim of closure, from the literature rather
than from memory, and recorded. The escape list here is the independent audit of the escape side: it
was built by reading this disease's own series, genomics, microenvironment and trial reports, not by
copying another line's route list. Where a route is real but its rate has never been counted in this
disease, the route is still listed, with a derived or transferred prior and the derivation written
down. A route is never left out because the dog measurement is absent (rules 11 and 13).

THREE THINGS THIS MODULE DELIBERATELY KEEPS APART
-------------------------------------------------
1. A route that defeats a killing mechanism OUTRIGHT (`breaks`) from one that only weakens it
   (`attenuates`). "The model contains an agent that covers it" is not "the agent still works".
2. The PREVALENCE of a route from its EFFECT. Prevalence lives here. The effect size is the agent's
   and lives with the agent.
3. A cell-survival route from a HOST DEATH MODE. A dog that dies of the treatment is not a dog whose
   tumour escaped, and the two are never summed. Death modes are at the bottom of this file and feed
   the net-survival gate, not the margin.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from . import oral_evidence as ev
from . import oral_sites as st
from . import oral_sources as src
from .oral_evidence import Direction, Grade, Transfer
from .oral_sites import Level
from .oral_sources import THIS_DISEASE


# --------------------------------------------------------------------------------------------
# vocabulary
# --------------------------------------------------------------------------------------------
class Effector(str, Enum):
    """A mechanism that can kill a cell of this tumour. Agents supply these; escapes remove them."""
    SURGERY = "surgical removal"
    RADIATION = "ionising radiation"
    ELECTROCHEMOTHERAPY = "electroporation-assisted local cytotoxic"
    HYPERTHERMIA = "heat, as a radiation adjunct"
    T_CELL = "cytotoxic T lymphocyte"
    ANTIBODY = "antibody against a surface antigen (ADCC / complement)"
    NK = "natural killer cell"
    MACROPHAGE = "activated macrophage"
    CYTOTOXIC = "conventional cytotoxic drug"
    ALKYLATOR = "DNA-methylating agent (its kill needs mismatch repair)"
    MAPK_INHIBITOR = "MEK / MAPK-pathway inhibitor"
    CDK46_INHIBITOR = "CDK4/6 inhibitor"
    ANTIANGIOGENIC = "anti-angiogenic, acting on tumour vessels"
    METABOLIC = "metabolic dependency (a building block the cell cannot make)"


class Link(str, Enum):
    """A link in the chain a T-cell effector needs. Any broken link zeroes `Effector.T_CELL`."""
    PRIMING = "a T cell is primed against the tumour"
    ANTIGEN_PRESENT = "the target antigen is expressed by the cell"
    MHC_I = "the antigen is presented on MHC class I"
    IFN_RESPONSE = "the cell responds to interferon gamma"
    TRAFFICKING = "the T cell reaches the site"
    RELEASE = "the T cell is not switched off at the synapse"
    EXECUTION = "the T cell can kill once engaged"


class Kind(str, Enum):
    ANATOMICAL = "where the cell is"
    RADIOBIOLOGICAL = "how the cell answers radiation"
    PHARMACOLOGICAL = "how the cell answers a drug"
    IMMUNE = "how the cell answers an immune attack"
    PHENOTYPE = "what the cell turns into"


class EscapeError(ValueError):
    """The escape ledger, or a set of marks laid over it, is not well formed."""


ALL_OCCUPIED = "ALL OCCUPIED SITES"


@dataclass(frozen=True)
class Escape:
    key: str
    name: str                      # technical name
    label: str                     # how a lay report names it
    kind: Kind
    mechanism: str                 # how the cell survives, in words
    evidence: str                  # what was counted, in which dogs, with the denominator
    sources: tuple[str, ...]
    level: Level
    sites: tuple[str, ...]         # site keys, or (ALL_OCCUPIED,)
    breaks: tuple[Effector, ...] = ()
    attenuates: dict[Effector, str] = field(default_factory=dict)
    breaks_links: tuple[Link, ...] = ()
    attenuates_links: dict[Link, str] = field(default_factory=dict)
    prevalence: ev.Input | None = None
    inactive_at_stages: tuple[str, ...] = ()
    """Stages at which this route does not operate, where its own evidence says so. A route whose
    mechanism is a BURDEN limit does not act at microscopic burden, and scoring it as unconditional
    makes the agent it defeats contribute nothing even in the dogs where it was measured to work."""
    antigen_specific_to: str | None = None
    """The antigen this route is about, where it is about one. A route scoped to an antigen removes
    only the agents that target THAT antigen; an agent against another antigen, or one that works
    through a polyclonal repertoire, is untouched. Without this, one antigen going missing disabled
    every targeted agent and both checkpoint antibodies at once."""
    prevalence_of: str = ""        # what the share is a share OF, when it is not "dogs with this tumour"
    shares_input_with_site: str = ""   # name of an `oral_sites` occupancy input used as this prevalence
    rate_basis: str = ""           # required when there is no prevalence count: what WILL stand
                                   # behind the number, so the route is never scored at zero and
                                   # never re-raised as a gap (rule 11)
    note: str = ""

    @property
    def defeats_anything(self) -> bool:
        # ANTIGEN SCOPING IS A FOURTH WAY A ROUTE ACTS, and leaving it out of this test is what
        # kept two antigen routes declaring the GENERIC antigen link: the validator demanded they
        # break something, and the only thing on offer was a link far broader than the escape.
        return bool(self.breaks or self.attenuates or self.breaks_links or self.attenuates_links
                    or self.antigen_specific_to)


def _count(name, what, k, n, sources, subject, population, **kw) -> ev.Input:
    return ev.measured_count(name, what, k, n, sources, subject, population, **kw)


# site groupings, computed from the site table so they cannot drift from it
def _keys(**pred) -> tuple[str, ...]:
    out = []
    for s in st.occupied():
        if all(getattr(s, k) == v for k, v in pred.items()):
            out.append(s.key)
    return tuple(out)


PRIMARY_SITES = _keys(compartment=st.Compartment.PRIMARY)
LOCAL_SITES = _keys(compartment=st.Compartment.LOCAL)
NODE_SITES = _keys(compartment=st.Compartment.REGIONAL)
DISTANT_SITES = _keys(compartment=st.Compartment.DISTANT)
SANCTUARY_SITES = _keys(compartment=st.Compartment.SANCTUARY)
IATROGENIC_SITES = _keys(compartment=st.Compartment.IATROGENIC)
BONE_SITES = _keys(barrier=st.Barrier.BONE)
BRAIN_SITES = _keys(barrier=st.Barrier.BLOOD_BRAIN)
IN_RT_FIELD = _keys(in_standard_rt_field=True)
NOT_IN_RT_FIELD = tuple(s.key for s in st.occupied() if not s.in_standard_rt_field)

#: dogs enrolled on the collagen-anchored cytokine trial who progressed and had their primary profiled
PROGRESSORS_PROFILED = "the 8 progressor dogs on the anchored-cytokine trial whose primary was profiled"


_ESCAPES: tuple[Escape, ...] = (
    # ----------------------------------------------------------------- where the cell is
    Escape(
        "margin_residual", "residual disease at the excision margin",
        "cells left behind at the edge of the cut", Kind.ANATOMICAL,
        "Curative-intent excision of a jaw tumour is bounded by the jaw. Cells beyond the resected "
        "edge are untouched by the operation and are the seed of local regrowth.",
        "Of 70 dogs given curative-intent excision, 51 had complete histological margins and 19 did "
        "not; 32 of the 70 progressed. Caudal maxillary tumours are the ones most often incompletely "
        "excised.",
        ("25406707", "29889637"), Level.SERIES, LOCAL_SITES + PRIMARY_SITES,
        breaks=(Effector.SURGERY,),
        note="PREVALENCE OUTCOME-CALIBRATED 2026-12-31, and this is what a measured anchor is for. The route had no published share, so it was drawn from the declared 0.1-0.9 prior, and at a median of 0.5 the model predicted the primary clears in 50% of dogs against a MEASURED 72% local control. The anchor supplies the number: Freeman 2003 (PMID 12564733) recorded local recurrence in 39 of 139 dogs, 28%, which is precisely the share in whom margin residual is CONSEQUENTIAL. Note the denominator distinction kept on the row: this is not the share with a microscopically positive margin, which is larger, because not every positive margin recurs once the bed is irradiated. " + "Prevalence is the site table's own count for the tumour bed; it is not registered twice.",
            # THE SHARED-INPUT LINK WAS DROPPED HERE, 2026-12-31, and the ledger's own guard is what forced
        # the choice: a route may carry its own prevalence or point at a site's occupancy, never both,
        # so the same count is never read twice under two names. This route used to point at the
        # tumour bed's occupancy, which is the share of dogs with residual disease at the margin. The
        # measured recurrence share is a DIFFERENT and later quantity -- the share in whom that
        # residual goes on to recur after the bed is irradiated -- and it is the one the closure
        # question needs, because a residual cell that never recurs did not defeat the operation. The
        # occupancy stays where it belongs, on the site row.
        prevalence=_count("prev_margin_residual_that_recurs",
                          "share of dogs in whom residual disease at the margin actually produces "
                          "local recurrence, after excision with hypofractionated radiation",
                          39, 139, ("12564733",), (THIS_DISEASE, "surgery-outcome"),
                          "dogs with this tumour treated by hypofractionated radiation with "
                          "platinum, in whom local recurrence was recorded"),
        prevalence_of="dogs treated with local radiation after excision, not dogs with a "
                      "microscopically positive margin -- the two are different and the second is "
                      "larger",
),
    Escape(
        "clean_margin_regrowth", "regrowth despite clean histological margins",
        "the tumour comes back although the edges looked clear", Kind.ANATOMICAL,
        "Histology samples a fraction of the margin surface. A clean report is evidence of absence "
        "over the sections cut, not over the margin, so a complete excision still leaves a residual "
        "burden with a non-zero mean.",
        "11 of 40 dogs whose excision was reported complete had local regrowth.",
        ("28224623",), Level.SERIES, ("tumour_bed", "mucosal_field"),
        breaks=(Effector.SURGERY,),
        prevalence=_count("prev_clean_margin_regrowth",
                          "share of completely excised dogs that regrew locally", 11, 40,
                          ("28224623",), (THIS_DISEASE,),
                          "dogs of this line whose excision was histologically complete",
                          second_hand_via="35622724"),
        note="Read in the critical review, not in the original paper; recorded as second-hand.",
    ),
    Escape(
        "field_spread", "junctional spread beyond the visible lesion",
        "scattered cells in normal-looking mucosa around the lump", Kind.ANATOMICAL,
        "Melanocytes sit along the basal layer of the mucosa, so malignant cells spread laterally in "
        "a sheet that is not visible and not palpable. The surgical and radiation margins are drawn "
        "around what can be seen.",
        "Subsite is prognostic independently of stage (gingival primaries 470 d against 1,063 d for "
        "soft-tissue primaries in 68 dogs), and local recurrence persists at 15-35% after both wide "
        "excision and adjuvant radiotherapy, which is the behaviour of a field rather than a mass.",
        ("34392602", "12564733", "27146852"), Level.SERIES, ("mucosal_field", "tumour_bed"),
        rate_basis="DERIVED from local recurrence after each local modality: 15% of 39 after "
                   "adjuvant radiotherapy, 11 of 40 after a complete excision, 34.8% and 42% in the "
                   "two arms of the vaccine trial. The field's WIDTH is not measured in this disease; "
                   "its consequence is, and the consequence is what the model needs.",
        attenuates={Effector.SURGERY: "a margin drawn around the visible lesion under-covers the field",
                    Effector.RADIATION: "the same, for the planning target volume",
                    Effector.ELECTROCHEMOTHERAPY: "electrode coverage is set by the visible lesion"},
        note="No series counts the width of the field directly in this disease. Carried as a route "
             "whose rate is bounded by the local-recurrence counts above, not as a measured width.",
    ),
    Escape(
        "bone_niche", "cells inside invaded bone",
        "cells hiding in the jaw bone, where blood and oxygen are poor", Kind.ANATOMICAL,
        "Invaded bone is poorly perfused and hypoxic. Drug arrives at a lower unbound concentration "
        "than in mucosa, and the same radiation dose kills less (see `hypoxia_radioresistance`). The "
        "jaw bone is also the organ the radiation injures, so the kill term and the budget term read "
        "one tissue.",
        "Bone was involved in 43 of 67 dogs referred for a non-surgical local treatment. Bone invasion "
        "halved survival (397 d against 1,063 d, 68 dogs). Bone lysis on imaging predicted a worse "
        "response to radiotherapy in 68 dogs, and staining placed HIF-1alpha in the cells invading bone.",
        ("32187017", "34392602", "36669005"), Level.SERIES, BONE_SITES,
        attenuates={Effector.RADIATION: "hypoxic cells in the invaded bone, measured as a worse response",
                    Effector.CYTOTOXIC: "perfusion-limited delivery",
                    Effector.T_CELL: "perfusion-limited trafficking"},
        attenuates_links={Link.TRAFFICKING: "poor perfusion limits how many cells arrive"},
        shares_input_with_site="occ_bone_in_nonsurgical",
    ),
    Escape(
        "occult_node", "metastasis in a normal-sized node",
        "the cancer is already in a lymph node that feels and measures normal", Kind.ANATOMICAL,
        "Nodal metastasis is established before the node enlarges, so a node left in place on the "
        "grounds of its size is a site with disease and no treatment.",
        "53 of 100 dogs of this line had nodal metastasis, and 16 of 40 normal-sized nodes contained "
        "tumour. In a staging series of this tumour 10 of 27 were node-positive, with the medial "
        "retropharyngeal node affected in 13 of 16 node-positive dogs and 3 positive without any "
        "mandibular involvement. Cytology misses 6.9%.",
        ("12725311", "30938614", "42429579"), Level.SERIES, NODE_SITES,
        breaks=(Effector.SURGERY,),
        prevalence=_count("prev_occult_node_normal_size",
                          "share of normal-sized regional nodes that contain tumour", 16, 40,
                          ("12725311",), (THIS_DISEASE, "nodes"),
                          "normal-sized regional nodes removed from dogs of this line"),
        prevalence_of="normal-sized nodes, not dogs",
    ),
    Escape(
        "contralateral_drainage", "drainage to the opposite side of the neck",
        "the cancer drains to nodes on the other side of the neck", Kind.ANATOMICAL,
        "Lymph from a mouth tumour does not respect the midline. A one-sided node dissection or a "
        "radiation field built on the side of the tumour leaves the contralateral centres untreated.",
        "8 of 13 dogs with a lateralised head malignancy and nodal metastasis had contralateral "
        "spread, and 4 of the 13 dogs of this line in that series had metastasis in all four lymph "
        "centres. Sentinel mapping found bilateral or contralateral drainage in over 55% of rostral "
        "tumours, and named a parotid centre in the drainage of some tumours.",
        ("27196324", "42429579", "31431132"), Level.INDIRECT_SERIES,
        ("node_mandibular_contra", "node_retropharyngeal_contra", "node_parotid"),
        breaks=(Effector.SURGERY, Effector.RADIATION),
        prevalence=_count("prev_contralateral_dissemination",
                          "share of node-positive dogs with a lateralised head tumour that had "
                          "contralateral nodal spread", 8, 13,
                          ("27196324",), ("nodes",),
                          "dogs with a lateralised malignancy of the head and nodal metastasis; "
                          "13 of the 31 dogs in that series had this tumour and the contralateral "
                          "count is reported for the pooled lateralised group"),
        note="Pooled across head malignancies, so indirect for this tumour; the four-centre count "
             "(4 of 13) is reported for this tumour alone and agrees in direction.",
    ),
    Escape(
        "haematogenous_micrometastasis", "micrometastasis already seeded in the blood",
        "single cells already carried away in the bloodstream", Kind.ANATOMICAL,
        "The tumour is in the blood before it is found, so local treatment of any completeness "
        "leaves a disseminated burden. This is the route that decides the ten-year question.",
        "15 of 19 control dogs given surgery alone eventually had distant metastasis, with distant "
        "disease the cause of death in 15 of 19 and a median of 137 d to metastasis; 51% of 39 dogs "
        "given radiotherapy and platinum developed metastatic disease at a median of 311 d.",
        ("27146852", "12564733"), Level.SERIES, DISTANT_SITES + SANCTUARY_SITES,
        breaks=(Effector.SURGERY, Effector.ELECTROCHEMOTHERAPY, Effector.HYPERTHERMIA),
        attenuates={Effector.RADIATION: "only what is inside the field, and the field is the head"},
        shares_input_with_site="occ_lung_eventual",
    ),
    Escape(
        "cns_sanctuary", "disease behind the blood-brain barrier",
        "cancer inside the brain, where most drugs do not reach", Kind.ANATOMICAL,
        "An intact blood-brain barrier holds back antibodies and polar small molecules, and the "
        "compartment is outside every local treatment used for the mouth.",
        "Metastatic disease was in the central nervous system in 12 of 34 dogs of this line whose "
        "brain was examined at necropsy, the cerebrum in 15 of 20 CNS-positive dogs, with brainstem "
        "and spinal-cord deposits also recorded.",
        ("35692802",), Level.SERIES, BRAIN_SITES,
        breaks=(Effector.SURGERY, Effector.ELECTROCHEMOTHERAPY, Effector.HYPERTHERMIA),
        attenuates={Effector.ANTIBODY: "an intact barrier admits a small percent of a large protein",
                    Effector.CYTOTOXIC: "polar cytotoxics are excluded",
                    Effector.T_CELL: "trafficking across an intact barrier is the limiting step"},
        attenuates_links={Link.TRAFFICKING: "crossing an intact barrier is the limiting step, and it "
                                            "is a reduction rather than a block: activated T cells do "
                                            "cross, which is why the human brain-metastasis trials "
                                            "read out at all"},
        shares_input_with_site="occ_cns_at_necropsy_oral",
        note="A necropsy series is an end-stage ceiling, not the share at diagnosis. Direction is "
             "stated on the site row and must not be read as a rate in a treated dog.",
    ),
    Escape(
        "ocular_sanctuary", "disease behind the blood-ocular barrier",
        "cancer inside the eye", Kind.ANATOMICAL,
        "The vitreous has no secretory inflow and is fed only by diffusion across tight-junctioned, "
        "efflux-expressing barriers, so it sits below the free plasma fraction rather than at it.",
        "An ocular metastasis was among those resected during antibody treatment in a 39-dog stage IV "
        "series; no canine series measures intraocular drug concentration for this disease.",
        ("36947676", "35692802"), Level.CASES, ("intraocular",),
        rate_basis="DERIVED, and deliberately hard: the vitreous has no secretory inflow, so its "
                   "access is placed BELOW the free plasma fraction rather than at it, from barrier "
                   "anatomy and transporter expression. No canine vitreous-to-unbound-plasma ratio "
                   "exists for any of these agents. Errs toward keeping the site closed to drug.",
        note="SCOPE CORRECTED. This route was scoped to the intraocular compartment, the ORBIT and "
             "the CONJUNCTIVA together, which is the same bundling defect one level up from the site "
             "table: a route named for a sanctuary barrier was charged against two rows that have NO "
             "barrier at all. The orbit is the socket outside the globe, in the standard radiation "
             "field and resected with the caudal maxilla; the conjunctiva is likewise perfused and "
             "superficial. Scored as written, both read as unreachable by every local modality on the "
             "strength of an argument that is true only of the vitreous. They are covered by "
             "`field_spread`, which is the route that actually describes them, so nothing is left "
             "unopposed by narrowing this one. Found while checking the site table for the same "
             "defect, where the eye was ALREADY two rows and came back clean. Removing the eye is "
             "not available as a closure on any line in this project, by the owner's instruction, so "
             "this site must close by therapy.",
        breaks=(Effector.ELECTROCHEMOTHERAPY, Effector.HYPERTHERMIA),
        attenuates={Effector.ANTIBODY: "a large protein crosses the blood-retinal barrier poorly",
                    Effector.CYTOTOXIC: "below the free fraction, by the same argument"},
    ),
    Escape(
        "iatrogenic_seeding", "seeding along an instrument track",
        "the cancer is carried to a new place by a tube or an instrument", Kind.ANATOMICAL,
        "Every general anaesthetic for this disease passes a tube over the tumour, and a programme "
        "with radiotherapy, repeated electrovaccination and surgery buys many of them.",
        "Tracheal melanoma was attributed to seeding by the endotracheal tube placed for anaesthesia "
        "seven months earlier, in a dog of this line that also had hypofractionated radiotherapy.",
        ("31099603",), Level.CASES, IATROGENIC_SITES,
        attenuates={Effector.SURGERY: "the new site is outside any planned resection",
                    Effector.RADIATION: "and outside the planned field"},
        prevalence=ev.Input(
            "prev_seeding_per_intubation",
            "ceiling on tracheal seeding per intubation episode, per episode",
            ev.gamma_rate_from_count(0, 593.0), Grade.DERIVED,
            sources=("31099603", "35338766"), subject=(THIS_DISEASE, "seeding"),
            population="593 anaesthetic episodes in the 101-dog weekly radiotherapy cohort",
            derivation="No series counts seeding. The cohort of 101 dogs given 6 Gy x 6 weekly "
                       "delivered about 593 anaesthetic episodes (96 dogs completing six fractions, "
                       "five stopping at three or four) and reports no seeding event, so a Jeffreys "
                       "posterior on zero events over that exposure is a CEILING on the per-episode "
                       "rate. Reported as a bound on the hazard a programme buys with its "
                       "intubations, never as a measured rate.",
            note="Zero events over an exposure is not a zero rate: the posterior mean is 0.5/E, which "
                 "is why an episode count is a real cost and not a free parameter."),
    ),

    # ----------------------------------------------------------------- how the cell answers radiation
    Escape(
        "intrinsic_radioresistance", "intrinsic radioresistance",
        "some of these tumours simply do not die from radiation", Kind.RADIOBIOLOGICAL,
        "Clonogenic survival after a large fraction varies by more than an order of magnitude between "
        "tumours of this disease, so one fractionation cannot be right for all of them. The "
        "hypofractionated schedule in standard use was chosen for convenience and anaesthetic count, "
        "not from this tumour's radiobiology.",
        "Four cell lines of this disease: alpha/beta ratio from 0.3 to over 100 at 6 MV, surviving "
        "fraction at 2 Gy 0.29-0.65 and at 8 Gy 0.002-0.01 under air. Clinically, 15% of 39 dogs "
        "recurred locally after adjuvant radiotherapy at a median of 139 d, and local progression was "
        "the cause of death in 31 of 101 dogs given the weekly protocol.",
        ("30781345", "12564733", "35338766"), Level.SERIES, (ALL_OCCUPIED,),
        attenuates={Effector.RADIATION: "the surviving fraction per fraction spans an order of "
                                        "magnitude across tumours of this disease"},
        prevalence=_count("prev_local_failure_after_rt",
                          "share of dogs dying of local progression after the weekly protocol", 31, 101,
                          ("35338766",), (THIS_DISEASE, "radiotherapy"),
                          "dogs of this line given 36 Gy in six weekly fractions, with or without "
                          "prior cytoreductive surgery",
                          note="Cause-of-death share, so it understates local failure in dogs that "
                               "died of metastasis first. A FLOOR for the route's prevalence."),
    ),
    Escape(
        "hypoxia_radioresistance", "hypoxic radioresistance",
        "cells short of oxygen survive radiation that would kill the rest", Kind.RADIOBIOLOGICAL,
        "Oxygen fixes radiation-induced DNA damage. Without it the same dose does less, and the "
        "effect is largest exactly where this tumour sits hardest: inside invaded bone.",
        "In four cell lines of this disease the surviving fraction at 8 Gy rose from 0.002-0.01 under "
        "air to 0.02-0.12 under hypoxia, a 7 to 25-fold rise, with an oxygen enhancement ratio of "
        "1.3-1.9 for the clinical 6 MV beam; the alpha/beta ratio rose under hypoxia in most lines. "
        "In dogs, bone lysis predicted a worse radiotherapy response and HIF-1alpha stained the "
        "bone-invading cells; hypoxia markers predicted a shorter disease-free interval in 36 tumours.",
        ("30781345", "36669005", "38613423"), Level.SERIES, (ALL_OCCUPIED,),
        attenuates={Effector.RADIATION: "7 to 25-fold more cells survive a clinical fraction"},
        prevalence=ev.Input(
            "prev_hypoxic_survival_multiple",
            "multiple by which hypoxia raises the surviving fraction at a clinical 8 Gy fraction",
            ev.uniform(6.7, 25.0), Grade.TRANSFERRED,
            sources=("30781345",), subject=(THIS_DISEASE, "radiobiology"),
            population="four established cell lines of this disease, clonogenic assay under an "
                       "oxygen-absorber atmosphere",
            transfer=Transfer(
                from_population="cell lines of this disease under induced hypoxia",
                differs=("cells in plastic against cells in invaded bone",
                         "a uniform induced hypoxia against a gradient around a vessel",
                         "no immune or stromal contribution in the dish"),
                pushes="a dish is uniformly hypoxic where a tumour is partly hypoxic, which pushes the "
                       "multiple UP relative to a real lesion; the absence of any immune contribution "
                       "pushes survival UP as well. Both push the same way, so the measured multiple "
                       "is a CEILING on the in-vivo penalty.",
                direction=Direction.CEILING,
                justification="These are lines of this tumour from this species, assayed on the beam "
                              "quality and the fraction size this disease is actually treated with, so "
                              "the quantity transferred is the radiobiology of these cells and not "
                              "a generic oxygen effect."),
            note="flag=25.0 the largest line-level multiple measured. The four lines give 6.7, 9, 12 "
                 "and 25, so the prior is flat BETWEEN TWO MEASURED ANCHORS rather than flat over an "
                 "unknown range, and is drawn at or below the ceiling."),
    ),
    Escape(
        "repopulation", "repopulation between fractions",
        "the tumour grows back in the gaps between radiation treatments", Kind.RADIOBIOLOGICAL,
        "A weekly schedule leaves six or seven days between fractions. Cells divide in the gap, so "
        "part of each fraction's kill is spent re-killing cells that were already killed.",
        "The schedule in standard use delivers 36 Gy in six fractions once or twice weekly. A "
        "randomised comparison of once-weekly against twice-weekly in 101 dogs found no difference in "
        "progression-free or overall survival, which bounds how much the gap costs at these two "
        "spacings but does not price a shorter gap.",
        ("35338766", "26517618"), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="NOT A SEPARATE RATE: the growth term runs during the radiotherapy course, so "
                   "repopulation is already priced by the growth bar and must not be charged twice. "
                   "Bounded above by the randomised weekly-against-twice-weekly comparison finding no "
                   "survival difference at those two spacings.",
        attenuates={Effector.RADIATION: "net kill per fraction is reduced by growth in the interval"},
        note="Modelled as the growth term running during the radiotherapy course rather than as a "
             "separate parameter, so it cannot be double-counted against the growth bar.",
    ),

    # ----------------------------------------------------------------- how the cell answers a drug
    Escape(
        "cytotoxic_resistance", "resistance to conventional cytotoxic drugs",
        "ordinary chemotherapy does not work on this cancer", Kind.PHARMACOLOGICAL,
        "This tumour's measured response to the cytotoxics used in dogs is low, and no adjuvant "
        "cytotoxic has been shown to change survival. The route is therefore not a rate to be "
        "estimated but a near-null effect to be respected.",
        "Across 151 dogs given excision with or without a range of systemic adjuvants, no clear "
        "survival benefit was evident with any of them. Platinum regimens for gross disease give "
        "response rates at or below 18-28%, and the consensus guideline states there is no evidence "
        "that adjuvant cytotoxics help. Carboplatin series are null or near-null.",
        ("25075823", "38645640", "22737988", "22913610"), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="MEASURED, as a near-null EFFECT rather than a prevalence: no clear survival "
                   "benefit from any systemic adjuvant across 151 dogs, response at or below 18-28% "
                   "for platinum in gross disease, and a consensus guideline stating there is no "
                   "evidence adjuvant cytotoxics help. The route's rate is 1 minus that response.",
        breaks=(Effector.CYTOTOXIC,),
        note="Graded as a measured near-null, so the agent catalogue may not carry a cytotoxic kill "
             "term at this disease's doses without contradicting these series.",
    ),
    Escape(
        "mmr_deficiency_alkylator", "mismatch-repair loss defeating a methylating agent",
        "a repair system the brain drug depends on is missing", Kind.PHARMACOLOGICAL,
        "A methylating agent such as temozolomide kills through futile mismatch-repair cycling on "
        "O6-methylguanine. A cell that has lost a mismatch-repair protein tolerates the lesion, so the "
        "one brain-penetrant cytotoxic in this disease's repertoire loses its mechanism in exactly the "
        "cells it is given for.",
        "9 of 15 samples of this tumour had lost immunolabelling of at least one mismatch-repair "
        "protein (MSH2, MSH6 or MLH1), the highest proportion among eight canine tumour types tested.",
        ("34538134",), Level.SERIES, (ALL_OCCUPIED,),
        breaks=(Effector.ALKYLATOR,),
        prevalence=_count("prev_mmr_protein_loss",
                          "share of tumours of this line that have lost at least one mismatch-repair "
                          "protein", 9, 15, ("34538134",), (THIS_DISEASE, "mismatch-repair"),
                          "tumour samples of this line, immunohistochemistry against human MSH2, "
                          "MSH6 and MLH1 cross-reactive with the canine proteins"),
        note="Cuts both ways and the ledger keeps the two apart: repair loss raises the mutation "
             "supply and so should raise immunogenicity, which is an argument on the T-cell side, "
             "not a reduction of this route.",
    ),
    Escape(
        "driver_absent", "no targetable driver in most tumours",
        "most of these tumours have no mutation a targeted drug can aim at", Kind.PHARMACOLOGICAL,
        "A targeted agent cannot carry a closure that has to hold in every cell if its target is "
        "present in a minority of tumours. This disease has no BRAF mutation and a low point-mutation "
        "rate, with copy-number and structural change instead.",
        "Across 37 tumours (31 mucosal) no BRAF mutation was found; activating RAS mutations occurred "
        "in 24% overall but in 13% of the mucosal subtype, MDM2 amplification in 24% and TP53 mutation "
        "in 19%, mutually exclusive, amid a low point-mutation rate and no ultraviolet signature. A "
        "cross-species comparison of 65 tumours of this line found pervasive intra-tumour heterogeneity.",
        ("30188888", "30664638"), Level.SERIES, (ALL_OCCUPIED,),
        breaks=(Effector.MAPK_INHIBITOR,),
        prevalence=_count("prev_ras_mutation_mucosal",
                          "share of mucosal tumours with an activating RAS mutation", 4, 31,
                          ("30188888",), (THIS_DISEASE, "genomics"),
                          "mucosal tumours in the 37-tumour integrated genomic series; 13% of 31 "
                          "mucosal cases, rounded to the nearest whole tumour"),
        note="The share is the share that COULD respond, so the escape's prevalence is its complement. "
             "Recorded this way round because that is how the paper reports it.",
    ),
    Escape(
        "mapk_reactivation", "compensatory cyclin D2 under MEK inhibition",
        "the cancer finds another way to keep dividing when the drug blocks one", Kind.PHARMACOLOGICAL,
        "MEK inhibition drops cyclin D1 in every line of this disease, but resistant lines raise "
        "cyclin D2 and keep entering the cell cycle. The compensation is the resistance, so the "
        "escape is present from the start rather than acquired.",
        "In five cell lines of this disease with differing sensitivity, trametinib diminished cyclin "
        "D1 in all; relatively resistant lines upregulated cyclin D2 and kept proliferating, while "
        "sensitive lines lacked the compensation. Knockdown and inducible overexpression of cyclin D2 "
        "moved sensitivity in the expected directions.",
        ("40723239",), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="SWEPT, with the mechanism MEASURED in cells of this disease (five lines, "
                   "knockdown and overexpression both moving sensitivity). The share of dogs carrying "
                   "the compensation is unknown, so it is swept across its full range and named if it "
                   "dominates the variance.",
        breaks=(Effector.MAPK_INHIBITOR,),
        note="Cell lines of this disease, so the mechanism is established in this tumour but the "
             "share of dogs carrying it is not. No prevalence prior is invented here; the agent "
             "module sweeps it and names it if it dominates.",
    ),
    Escape(
        "cdk46_resistance", "resistance to CDK4/6 inhibition",
        "the drug that blocks cell division stops working", Kind.PHARMACOLOGICAL,
        "The Rb-E2F route is the obvious target where CDK4 is amplified, but a subset of these "
        "tumours is insensitive to a CDK4/6 inhibitor, and the insensitive cells are marked by high "
        "expression of an E2F target gene before treatment.",
        "Three of four cell lines of this disease were sensitive to palbociclib; the resistant line "
        "had higher H2AFZ before treatment, and H2AFZ was expressed in 91.4% of 34 primary tumours "
        "and higher in cases with an unfavourable outcome.",
        ("34485433", "35053440"), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="TRANSFERRED from the cell panel (1 of 4 lines insensitive) with the marker's own "
                   "prevalence in dogs as the upper anchor (H2AFZ expressed in 91.4% of 34 primary "
                   "tumours, higher in unfavourable outcomes). Transferred as a FLOOR on the "
                   "resistant share, because a panel of four cannot bound it above.",
        attenuates={Effector.CDK46_INHIBITOR: "one line in four insensitive, with a marker expressed "
                                              "in nearly every primary tumour"},
    ),
    Escape(
        "quiescence", "quiescent or dormant cells",
        "sleeping cells that no drug aimed at dividing cells can touch", Kind.PHARMACOLOGICAL,
        "A cell out of cycle is invisible to every agent whose mechanism needs division, and it can "
        "re-enter cycle years later. This is the mechanism by which a dog can relapse long after a "
        "complete response.",
        "No canine series measures a dormant fraction in this disease. In human melanoma, "
        "micrometastases are documented to persist in a non-proliferating state for years before "
        "re-entering cycle, which is the transfer used here.",
        ("23510193",), Level.SECOND_HAND, (ALL_OCCUPIED,),
        breaks=(Effector.CYTOTOXIC, Effector.ALKYLATOR, Effector.CDK46_INHIBITOR),
        rate_basis="SWEPT over a stated prior, with the mechanism TRANSFERRED from the human "
                   "disease. Its consequence is structural rather than numerical and is what the "
                   "model actually uses: a programme built only of mechanisms that need the cell to "
                   "divide cannot clear, whatever the dormant fraction is.",
        attenuates={Effector.RADIATION: "a cell out of cycle repairs between fractions",
                    Effector.T_CELL: "a cell that presents less antigen is engaged less often"},
        note="Species transfer, stated as such. Its consequence is structural rather than numerical: "
             "a programme that only kills dividing cells cannot clear, so the closing programme needs "
             "at least one mechanism that does not need the cell to divide.",
    ),

    # ----------------------------------------------------------------- how the cell answers the immune system
    Escape(
        "low_immunogenicity", "a tumour the immune system barely sees",
        "the immune system hardly notices the tumour at all", Kind.IMMUNE,
        "Spontaneous priming needs antigen and inflammation. A fifth of these tumours have no "
        "T-cell infiltrate at all and a fifth only a scattered one, and the point-mutation rate is "
        "low, so the neoantigen supply that drives priming in sun-driven melanoma is not there.",
        "Of 48 samples of this tumour assessed for infiltrate distribution, 10 had an absent pattern "
        "and 10 a non-brisk pattern, against 28 brisk; survival tracked the infiltrate. The genomic "
        "series records a low point-mutation rate with no ultraviolet signature.",
        ("33764216", "30188888"), Level.SERIES, (ALL_OCCUPIED,),
        breaks_links=(Link.PRIMING,),
        prevalence=_count("prev_til_absent_or_nonbrisk",
                          "share of tumours of this line with an absent or non-brisk T-cell infiltrate",
                          20, 48, ("33764216",), (THIS_DISEASE, "microenvironment"),
                          "samples of this tumour from dogs that had no treatment before surgery"),
    ),
    Escape(
        "antigen_absent_cspg4", "the vaccine's target antigen is not expressed",
        "the vaccine aims at a marker that not every tumour carries", Kind.IMMUNE,
        "A vaccine against a single surface antigen does nothing in a tumour that does not express it, "
        "and the trials of this antigen enrolled only antigen-positive dogs, so their survival figures "
        "carry no information about the rest.",
        "CSPG4 was detected by immunohistochemistry in 37 of 65 canine malignant melanomas, so about "
        "43% were negative. The vaccine trials enrolled CSPG4-positive dogs only.",
        ("21482159", "24874834"), Level.INDIRECT_SERIES, (ALL_OCCUPIED,),
        # THE GENERIC LINK WAS THE WRONG LEVEL, 2026-12-31, and the pairing guard in oral_closure
        # is what found it. Breaking Link.ANTIGEN_PRESENT says NO ANTIGEN IS EXPRESSED, which this
        # disease's own measurement denies: tyrosinase mRNA is high in all 39 tumours assayed
        # (PMID 22280389). So the loss of one marker removed the checkpoint antibody, the podoplanin
        # agent and every polyclonal immune agent, none of which read this marker. Scoped to the
        # antigen instead. SAME FAULT AS THE PRESENTATION ROUTE naming the T-cell effector rather
        # than the MHC class I link, and the general form is worth keeping: a route must name the
        # NARROWEST thing it removes, because a route named too broadly denies closures the biology
        # permits, exactly as a route named too narrowly credits closures it forbids.
        antigen_specific_to="CSPG4",
        # SCOPE CORRECTED 2026-12-31, the same fault as mhc1_loss and found the same way. This route
        # also carried `breaks=(Effector.ANTIBODY,)`, which removed the anti-podoplanin conjugate --
        # an agent against a DIFFERENT antigen, untouched by CSPG4 being absent. And the generic
        # antigen link still over-reached, because a checkpoint antibody works through the dog's whole
        # T-cell repertoire against many neoantigens, so one antigen going missing does not disable
        # it. The route is now scoped to the antigen it is about, and an agent is removed only if that
        # is the antigen it targets. An agent with no single antigen is polyclonal and stands.
        prevalence=_count("prev_cspg4_negative",
                          "share of tumours not expressing the vaccine's target antigen", 28, 65,
                          ("21482159",), (THIS_DISEASE, "cspg4-expression"),
                          "canine malignant melanomas stained with an anti-human CSPG4 antibody; the "
                          "abstract read does not state the subsite mix, so the share is indirect for "
                          "the oral presentation specifically"),
        note="A second, second-hand figure of about 57% expression among oral tumours agrees. Recorded "
             "as indirect rather than as this presentation's own count, because the denominator read "
             "is a mixed melanoma series.",
    ),
    Escape(
        "antigen_absent_cancer_testis", "cancer-testis antigens mostly absent",
        "the shared tumour markers used in other vaccines are mostly missing here", Kind.IMMUNE,
        "A vaccine or engineered T cell aimed at a cancer-testis antigen needs the antigen. In this "
        "disease most of that family is absent or weak, which removes a whole class of off-the-shelf "
        "targets rather than reducing one agent's effect.",
        "MAGE protein was detected in 4 of 33 cases of canine melanoma including oral cases; CAGE1, "
        "CTCFL, DDX53 and SSX6 were weak or absent; MAGE, PAGE3-like and PRAME messenger RNA were "
        "strongly expressed in oral tumour and metastatic cell lines, with CTCFL and DDX53 also "
        "expressed in normal kidney, which disqualifies them as targets.",
        ("40359694",), Level.SERIES, (ALL_OCCUPIED,),
        # THE GENERIC LINK WAS THE WRONG LEVEL, 2026-12-31, and the pairing guard in oral_closure
        # is what found it. Breaking Link.ANTIGEN_PRESENT says NO ANTIGEN IS EXPRESSED, which this
        # disease's own measurement denies: tyrosinase mRNA is high in all 39 tumours assayed
        # (PMID 22280389). So the loss of one marker removed the checkpoint antibody, the podoplanin
        # agent and every polyclonal immune agent, none of which read this marker. Scoped to the
        # antigen instead. SAME FAULT AS THE PRESENTATION ROUTE naming the T-cell effector rather
        # than the MHC class I link, and the general form is worth keeping: a route must name the
        # NARROWEST thing it removes, because a route named too broadly denies closures the biology
        # permits, exactly as a route named too narrowly credits closures it forbids.
        antigen_specific_to="CANCER_TESTIS_FAMILY",
        prevalence=_count("prev_mage_absent",
                          "share of cases without detectable MAGE protein", 29, 33,
                          ("40359694",), (THIS_DISEASE, "antigen-expression"),
                          "canine melanoma cases including digital and oral tumours, immunohistochemistry"),
        note="Tyrosinase is the counter-example and is recorded with this route rather than against it: "
             "tyrosinase messenger RNA was high in all 39 tumours tested, so the licensed vaccine's "
             "target IS present and antigen absence is not why that vaccine's benefit is contested.",
    ),
    Escape(
        "mhc1_loss", "loss of MHC class I presentation",
        "the cell stops displaying what the immune system looks for", Kind.IMMUNE,
        "A cytotoxic T cell can only kill what is presented on MHC class I. Losing beta-2-microglobulin "
        "or the heavy chain makes the cell invisible to every T-cell-based treatment at once, whatever "
        "the antigen and whatever the checkpoint drug.",
        "Among progressor dogs on an anchored-cytokine plus radiotherapy trial in this disease, "
        "unsupervised clustering of antigen-presentation genes split them into two groups of four, "
        "differing significantly in B2m and DLA-79 transcript; the low group also had more "
        "tumour-suppressive myeloid cells and a worse outcome. In human melanoma a truncating B2M "
        "mutation is a documented cause of acquired resistance to PD-1 blockade.",
        ("38980919", "27433843"), Level.SERIES, (ALL_OCCUPIED,),
        breaks_links=(Link.MHC_I,),
        # SCOPE CORRECTED 2026-12-31: `breaks=(Effector.T_CELL,)` was here as well, and the effector
        # break removed the two agents whose entire purpose is MHC-INDEPENDENT recognition -- the
        # bispecific engager, which redirects a T cell through CD3 with no presentation at all, and
        # the CAR-T, which reads surface antigen directly. Scored as written, losing MHC class I
        # disabled the two agents designed to survive it, and the one real complementarity in this
        # catalogue vanished. Breaking the LINK does the work correctly: the vaccines and the
        # checkpoint antibodies fall, the MHC-independent agents stand. Found by RUNNING the closure
        # engine, not by reading the ledger -- a route set against an effector generically looks
        # right in a table and is wrong in a computation.
        prevalence=_count("prev_mhc1_low_among_progressors",
                          "share of profiled progressor dogs in the low-presentation cluster", 4, 8,
                          ("38980919",), (THIS_DISEASE, "immune-escape"),
                          PROGRESSORS_PROFILED),
        prevalence_of="dogs that progressed on that trial, not dogs with this disease",
        note="The denominator is progressors, so this is not the share of all tumours. It is the right "
             "denominator for the question the ledger asks of it (given that an immune programme "
             "failed, how often was presentation the reason) and the wrong one for prevalence at "
             "diagnosis. Kept distinct on the face of the row.",
    ),
    Escape(
        "ifn_pathway_loss", "loss of the interferon-gamma response",
        "the cell stops listening to the immune system's main signal", Kind.IMMUNE,
        "Interferon gamma from an engaged T cell both raises MHC class I on the target and is directly "
        "antiproliferative. A cell with a broken JAK-STAT arm neither raises presentation nor stops "
        "growing, so it resists the T-cell mechanism without losing anything a stain would show.",
        "In human melanoma, loss-of-function JAK1 or JAK2 mutations with deletion of the wild-type "
        "allele were found in two of four patients relapsing on PD-1 blockade, abolishing the "
        "interferon response. The pathway is intact and functional in this disease: canine "
        "interferon gamma raised MHC class I 131-fold in a canine melanoma line, and in lines of this "
        "disease interferon gamma raises PD-L1, STAT1 and STAT3 through JAK-STAT, blocked by a JAK "
        "inhibitor. So the pathway exists to be lost.",
        ("27433843", "7645983", "36802270"), Level.SECOND_HAND, (ALL_OCCUPIED,),
        rate_basis="SWEPT, anchored on the human melanoma figure (2 of 4 relapsing patients) as an "
                   "upper anchor, with the pathway's presence and inducibility MEASURED in cells of "
                   "this disease. The human figure is from relapses on checkpoint blockade, a "
                   "selected denominator, so it is a CEILING on the share at diagnosis.",
        breaks_links=(Link.IFN_RESPONSE,),
        note="No canine series has sequenced JAK1 or JAK2 in this tumour, so no prevalence is claimed. "
             "The route is listed because its mechanism is demonstrated in this species' cells and its "
             "consequence is measured in the human disease. Rule 14: the proxy searched for was the "
             "interferon RESPONSE rather than the mutation, and that response is what the canine work "
             "reports.",
    ),
    Escape(
        "fas_ligand_counterattack", "Fas-ligand counter-attack on the T cell",
        "the tumour kills the immune cells that come for it", Kind.IMMUNE,
        "Fas ligand on tumour or stromal cells deletes the activated lymphocytes that arrive, so an "
        "immune programme that succeeds in attracting T cells still fails at the synapse. This is the "
        "escape that explains failure in tumours whose presentation is intact.",
        "Among progressor dogs on the anchored-cytokine trial whose presentation genes were HIGH, "
        "Fas ligand was the most differentially expressed gene, alongside IDO1 and interferon-inducible "
        "genes, which the authors read as active counter-regulation of a working anti-tumour response.",
        ("38980919",), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="DERIVED as the complement of `mhc1_loss` within the same profiled cohort: 4 of "
                   "8 progressor dogs were in the presentation-high cluster, and Fas ligand was that "
                   "cluster's most differentially expressed gene. The two routes are drawn together "
                   "rather than multiplied, because they partition one cohort.",
        breaks_links=(Link.EXECUTION,),
        note="Paired with `mhc1_loss` by construction: between them the two cover both halves of the "
             "progressor cohort, which is why neither alone explains immune failure in this disease.",
    ),
    Escape(
        "adaptive_checkpoint", "PD-L1 induced by the attack itself",
        "the tumour raises a shield as soon as the immune system attacks", Kind.IMMUNE,
        "PD-L1 on the tumour switches off the T cell at the synapse, and it is induced by the very "
        "interferon gamma that a successful attack produces, so the brake tightens as the attack "
        "works. It is present before treatment in this disease rather than only induced.",
        "PD-L1 messenger RNA was expressed by tumour cells in 24 of 24 cases of this disease. In lines "
        "of this disease, interferon gamma and tumour necrosis factor alpha each raised PD-L1 protein, "
        "through JAK-STAT and NF-kappa-B respectively; blocking PD-L1 raised interferon gamma "
        "production by tumour-infiltrating cells.",
        ("39789732", "36802270", "24915569"), Level.SERIES, (ALL_OCCUPIED,),
        breaks_links=(Link.RELEASE,),
        prevalence=_count("prev_pdl1_positive",
                          "share of cases expressing PD-L1 on tumour cells", 24, 24,
                          ("39789732",), (THIS_DISEASE, "microenvironment"),
                          "cases of this disease assessed by messenger-RNA in-situ expression"),
        note="This is the one route with a licensed and a trialled agent against it in this species, "
             "which is why the measured response rate to checkpoint blockade alone is the calibration "
             "the whole immune side of this ledger has to reproduce.",
    ),
    Escape(
        "suppressive_microenvironment", "a suppressive microenvironment",
        "the tumour surrounds itself with cells that hold the immune system back", Kind.IMMUNE,
        "Regulatory T cells, suppressive myeloid cells, tumour-associated macrophages and "
        "prostaglandin together hold back a response that is otherwise primed, presented and released. "
        "It is a separate route from the checkpoint because blocking the checkpoint does not remove it.",
        "In 26 oral tumours of this line, more FoxP3-positive cells and more IDO-positive cells each "
        "predicted death from the tumour, with IDO independent in multivariable analysis. Both "
        "myeloid-derived suppressor subsets and IL-10 and MCP-1 were raised in 33 dogs with this "
        "disease against 30 healthy controls. CD163, CD204 and MAC387 macrophage counts were higher in "
        "oral melanomas than in benign oral melanocytic tumours. High COX-2 expression, in 22 of 25 "
        "oral tumours, tracked mitotic and proliferative index and survival, and serum PGE2 predicted "
        "shorter survival under anti-PD-L1.",
        ("30381008", "31446208", "35937296", "21292918", "35665759", "32323423"),
        Level.SERIES, (ALL_OCCUPIED,),
        attenuates={Effector.T_CELL: "primed, presented and released T cells are still held back",
                    Effector.NK: "the same suppressive cells act on innate effectors",
                    Effector.MACROPHAGE: "polarisation of the macrophage the treatment is activating"},
        prevalence=_count("prev_cox2_high_oral",
                          "share of oral tumours with high or moderate COX-2 expression", 22, 25,
                          ("21292918",), (THIS_DISEASE, "cox2"),
                          "oral melanocytic neoplasms in a 57-tumour series of oral and cutaneous cases"),
        note="COX-2 is used as the countable handle on this route because it has a denominator and a "
             "licensed drug against it; the regulatory, myeloid and macrophage arms are listed with "
             "their own evidence but are not separately priced.",
    ),
    Escape(
        "vaccine_non_response", "the dog does not mount the response the vaccine asks for",
        "the vaccine does not take in every dog", Kind.IMMUNE,
        "A xenogeneic vaccine has to break tolerance to a self antigen. Where it does not, the dog is "
        "vaccinated and unprotected, and the trials that report survival in responders cannot "
        "distinguish the vaccine working from responders being the dogs who would have done better.",
        "Of 9 dogs given the human tyrosinase DNA vaccine, 3 developed tyrosinase-specific antibody, "
        "and in 2 of those 3 it cross-reacted with the canine protein; the onset coincided with the "
        "clinical responses. Against the CSPG4 vaccine all 14 vaccinated dogs developed antibody, but "
        "of 7 tested for a T-cell response only 2 gave a detectable interferon-gamma response.",
        ("16626110", "24874834"), Level.SERIES, (ALL_OCCUPIED,),
        breaks_links=(Link.PRIMING,),
        prevalence=_count("prev_no_antibody_to_tyrosinase_vaccine",
                          "share of vaccinated dogs with no detectable antibody response", 6, 9,
                          ("16626110",), (THIS_DISEASE, "tyrosinase-vaccine"),
                          "dogs with advanced disease of this line given the human tyrosinase DNA "
                          "vaccine in the phase I study"),
        note="The two vaccines differ sharply on this route and the ledger keeps them apart: the "
             "antibody arm of the CSPG4 vaccine takes in every dog while its T-cell arm takes in two "
             "of seven, which is why that agent is modelled with an antibody effector as well as a "
             "T-cell one.",
    ),
    Escape(
        "cytokine_tachyphylaxis", "falling response to repeated cytokine dosing",
        "the immune boost works less well each time it is given", Kind.IMMUNE,
        "Repeated dosing of a local cytokine produces a smaller response each cycle, so a programme "
        "cannot buy more kill by giving more cycles. It bounds the schedule rather than the dose.",
        "Tachyphylaxis in response to repeat dosing was observed over six fortnightly cycles of "
        "collagen-anchored IL-2 and IL-12 after a single 9 Gy fraction in 15 dogs with advanced "
        "disease of this line.",
        ("38980919",), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="MEASURED as a SCHEDULE BOUND rather than a prevalence: observed over six "
                   "fortnightly cycles in 15 dogs of this line. Enters the model as a cap on cycles "
                   "that add kill, so the closing search cannot buy more effect by adding cycles.",
        attenuates={Effector.T_CELL: "the per-cycle gain falls with repetition",
                    Effector.NK: "the same"},
    ),

    Escape(
        "nk_inhibition", "inhibition of the natural killer cell",
        "the tumour switches off the immune system's first-response cells", Kind.IMMUNE,
        "A natural killer cell kills what has LOST MHC class I, so it is the natural partner to a T "
        "cell and the answer to `mhc1_loss`. Non-classical MHC molecules switch it off again, which "
        "restores the escape that losing classical MHC had given up. This is the one route whose "
        "mechanism makes it ANTI-CORRELATED with another route in this ledger, and the closure model "
        "must draw the pair together rather than multiply their prevalences.",
        "No canine series measures non-classical MHC or natural killer inhibition in this disease. In "
        "a melanoma selected until it could be transplanted across a histocompatibility barrier, the "
        "transplantable cells had raised MHC class I, PD-L1 and the non-classical Qa-1, and blocking "
        "PD-L1 together with Qa-1 caused rejection, so the inhibitory arm was load-bearing. In this "
        "disease, interferon gamma raises MHC class I 131-fold in a canine melanoma line, so the "
        "machinery the route acts on is present and inducible in this species.",
        ("40946314", "7645983"), Level.SECOND_HAND, (ALL_OCCUPIED,),
        rate_basis="SWEPT, and drawn ANTI-CORRELATED with `mhc1_loss` because the mechanisms are "
                   "opposed: a cell that loses classical MHC becomes a better natural killer target. "
                   "No canine measurement exists, so the prior is stated and the pair is drawn "
                   "jointly rather than multiplied.",
        attenuates={Effector.NK: "an inhibitory ligand switches the effector off at the synapse"},
        note="Species transfer from a mouse experiment, stated as such, and listed because leaving it "
             "out would make the innate effector look unopposed. Rule 9 asks for the candidate "
             "universe of ESCAPES to be audited independently, and the first version of this ledger "
             "had no route against the natural killer cell at all, which was an artefact of starting "
             "from the T-cell literature.",
    ),
    Escape(
        "cd47_dont_eat_me", "the do-not-eat-me signal on the tumour cell",
        "the tumour wears a badge that tells the body's scavengers to leave it alone", Kind.IMMUNE,
        "THE TREATMENT FAILS WITH ITS TARGET FULLY DISPLAYED. The antigen is there, the antibody "
        "binds it, the macrophage arrives and reads CD47 against its own SIRP-alpha receptor, and "
        "phagocytosis is switched off at that moment. This is categorically different from "
        "`macrophage_burden_limit`, which is a capacity argument about how many cells a scavenger can "
        "eat: here the scavenger has arrived, has engaged, and is actively told to stop. It is the "
        "reason a naked antibody against a well-expressed antigen can do nothing at all.",
        "No canine series measures CD47 on this tumour. What IS measured in this species is the axis "
        "itself: the canine CD47/SIRP-alpha pair is conserved biochemically and functionally, "
        "high-affinity SIRP-alpha variants antagonise canine CD47, and antagonising it stimulates "
        "phagocytosis of canine cancer cells. That the blockade restores phagocytosis in this species "
        "is what makes the signal load-bearing here, by the same logic that makes a checkpoint "
        "load-bearing when blocking it works.",
        ("27856424", "42069155"), Level.INDIRECT_SERIES, (ALL_OCCUPIED,),
        rate_basis="SWEPT. No measurement of CD47 on tumours of this disease exists in any species, "
                   "so the share is a stated prior. The direction is fixed by the blockade "
                   "experiment rather than assumed: if the signal were not operating, removing it "
                   "could not have increased phagocytosis of canine cells.",
        breaks={Effector.MACROPHAGE: "the phagocyte engages and is told not to eat"},
        attenuates={Effector.ANTIBODY: "the phagocytic arm of antibody-dependent killing is the arm "
                                       "this signal blocks, so a bound antibody loses it"},
        note="FOUND ON THE SECOND ESCAPE AUDIT, run against the list of KILLING MECHANISMS rather "
             "than against the papers the ledger was built from. The question that found it is: for "
             "each effector, is there a route where the target is FULLY DISPLAYED and the effector "
             "still fails? For the antibody effector this ledger had only `antigen_absent_cspg4`, "
             "i.e. the antigen missing, and nothing at all for the antigen present and the killing "
             "blocked. Generalisable to every line in this project.",
    ),
    Escape(
        "complement_regulator_block", "membrane complement regulators stop the hole being punched",
        "the tumour carries shields that stop the blood's own killing proteins finishing the job",
        Kind.IMMUNE,
        "The other half of the same failure. An antibody binds the displayed antigen and fixes "
        "complement correctly; CD59 then blocks assembly of the membrane attack complex, with CD46 "
        "and CD55 acting earlier in the cascade, and no hole is punched. Again the target is fully "
        "displayed and the effector arrives: what fails is the terminal step.",
        "Measured in human melanoma, which is the nearest disease. Across nine melanoma lines an "
        "INVERSE correlation of r > 0.7 holds between membrane CD59 level and the extent of "
        "complement-mediated lysis after sensitising with an anti-ganglioside antibody; no such "
        "correlation holds for CD46 or CD55, so CD59 is the restriction factor. Masking CD59 induced "
        "or enhanced lysis, correlated with its level at r > 0.865, and enzymatically stripping the "
        "GPI-anchored protein progressively increased lysis. CD59 is CONSISTENTLY EXPRESSED IN VIVO "
        "across 38 melanocytic lesions. A second study blocking all three regulators enhanced lysis "
        "and opsonisation but found SOME MELANOMA CELLS REMAINED RESISTANT, so the shields are "
        "load-bearing without being the whole story.",
        ("8569195", "26830059"), Level.INDIRECT_SERIES, (ALL_OCCUPIED,),
        rate_basis="SWEPT, with its direction and its approximate strength taken from the human "
                   "melanoma correlation rather than invented. Species transfer: human melanoma to "
                   "canine mucosal melanoma, stated as indirect. Complement regulators are not "
                   "tumour-specific proteins and the mechanism is not species-specific, which is why "
                   "the transfer is of the mechanism and not of a prevalence.",
        attenuates={Effector.ANTIBODY: "complement is fixed and the membrane attack complex is "
                                       "blocked at assembly"},
        note="Second escape audit. The pair with `cd47_dont_eat_me` covers both arms of how a naked "
             "antibody kills: phagocytosis and complement. Before this pass the ledger had an "
             "ANTIBODY effector that could only fail by its antigen going missing.",
    ),
    Escape(
        "nkg2d_ligand_shedding", "the activating ligand is shed as a soluble decoy",
        "the tumour throws off copies of its own alarm signal to jam the detector", Kind.IMMUNE,
        "The third form of the same failure, and the most elegant. The activating ligand IS expressed "
        "on the cell. Sheddases cut its ectodomain loose, and the soluble form does two things: it "
        "occupies the NKG2D receptor on killer cells, and it down-modulates that receptor's surface "
        "expression. So the signal is present, the effector carries the right receptor, and the "
        "engagement still fails. ONE MECHANISM IS SPECIFIC TO THIS LINE'S WORST ROUTE: platelets "
        "coating a tumour cell travelling in the blood carry ADAM10 and ADAM17 on their surface and "
        "in their releasate, which strips the ligand off exactly the cells in transit.",
        "Measured in human disease. Soluble MICA and MICB are elevated in patient sera and absent "
        "from healthy donors', while the same cells are lysed by natural killer cells in an "
        "NKG2D-dependent fashion when the ligand is on the surface. Serum soluble MICA runs about "
        "threefold higher in patients than controls, and elevated levels are associated with "
        "down-modulation of NKG2D on CD8 T cells, so the decoy desensitises as well as blinds. "
        "Platelet coating reduces surface MICA and MICB and increases soluble ectodomain release, "
        "diminishing NKG2D-dependent lysis, with the sheddases at higher levels on platelets of "
        "patients with metastasised disease than controls.",
        ("12714493", "22215138", "29308299"), Level.INDIRECT_SERIES, (ALL_OCCUPIED,),
        rate_basis="SWEPT. No canine measurement of soluble NKG2D ligands exists in this disease. The "
                   "prior is stated and drawn across the occupied sites, with the note that the "
                   "platelet mechanism applies specifically to cells in transit, which is the "
                   "haematogenous route this tumour uses.",
        breaks={Effector.NK: "the receptor is occupied by a decoy and down-modulated"},
        attenuates={Effector.T_CELL: "the same decoy down-modulates NKG2D on CD8 T cells, removing a "
                                     "co-stimulatory arm rather than the T-cell receptor itself"},
        note="Second escape audit, and the route that closed the last hole: before this pass NO route "
             "BROKE the natural killer effector outright. Mechanistically it is the opposite of "
             "`antigen_absent_cancer_testis`: the ligand is present and that is precisely how the "
             "escape works, because a cell with no ligand has nothing to shed.",
    ),
    Escape(
        "macrophage_burden_limit", "the macrophage effector works only at low burden",
        "the treatment that wakes the immune system's scavengers only works when little is left",
        Kind.IMMUNE,
        "An activated macrophage kills a few cells at a time. Against a burden above what the "
        "monocyte-macrophage system can consume, the same activation produces no effect, so this "
        "effector is bounded by burden rather than by dose and cannot be pushed with more drug.",
        "In two randomised, double-blind surgical adjuvant trials in 98 dogs of this line: with all "
        "stages combined, the macrophage activator gave NO difference in disease-free or overall "
        "survival; within stage I it gave a significant increase in survival, with 80% of treated "
        "dogs alive beyond two years; within each of stage II and stage III there was no difference. "
        "The second trial, adding GM-CSF, found no difference within any stage or combined. The "
        "authors conclude no significant activity in advanced-stage disease and activity in early "
        "stage.",
        ("10632367",), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="MEASURED as a STAGE-CONDITIONAL EFFECT rather than a prevalence, in two "
                   "randomised double-blind trials in 98 dogs of this line: significant survival gain "
                   "within stage I, none within stage II or stage III, none when all stages are "
                   "combined. It enters the model as a burden threshold on the effector.",
        breaks=(Effector.MACROPHAGE,),
        inactive_at_stages=("I",),
        # CONDITIONAL, 2026-12-31, and the condition is in the route's own evidence. This is a BURDEN
        # limit, and the randomised trials that establish it also establish where it does not bite:
        # no difference with all stages combined, a significant survival increase WITHIN STAGE I.
        # Scored as an unconditional break, the macrophage activator contributed nothing even in the
        # dogs it was measured to help, which is an unmeasured quantity charged at its worst value.
        # Stage is the proxy for burden here because that is the stratification the trial published.
        note="Read in the original report, not in the review table. CORRECTION KEPT ON THE RECORD: "
             "the review's by-stage median table invites reading an overall benefit (disease-free "
             "346 d against 174 d) that the original explicitly denies when all stages are combined. "
             "The route is therefore graded on the randomised comparison and not on the medians. "
             "Consequence for the closing search: this effector may only be credited where the "
             "burden is microscopic, and never as a way to shrink gross disease.",
    ),
    Escape(
        "local_failure_after_response", "the lesion regrows after a complete response",
        "the lump disappears and then comes back", Kind.ANATOMICAL,
        "A complete response is measured on what can be seen, so it is consistent with a residual "
        "burden below the limit of detection. In this disease the gap between response and durability "
        "is wide and has been measured in a randomised trial, which is why response rate cannot stand "
        "in for closure anywhere in this project.",
        "43 dogs randomised to radiotherapy alone or radiotherapy plus hyperthermia: complete "
        "response 76% with heat against 21% without (p = 0.001), but one-year disease-free survival "
        "only 23.8% against 7.7% (not significant), local failure 70% even in the heated group, and no "
        "difference in distant metastasis. Response rates to hypofractionated radiotherapy of gross "
        "disease exceed 80% with at least 44% complete, against a median overall survival of 122-363 d.",
        ("3836269", "35338766"), Level.SERIES, (ALL_OCCUPIED,),
        attenuates={Effector.RADIATION: "a complete response is not a cleared lesion",
                    Effector.HYPERTHERMIA: "the measured gain is in response, not in durability",
                    Effector.ELECTROCHEMOTHERAPY: "the same distinction applies to any local modality"},
        prevalence=_count("prev_local_failure_after_heat_and_rt",
                          "share with local failure despite the higher complete-response rate", 15, 21,
                          ("3836269",), (THIS_DISEASE, "randomised"),
                          "dogs randomised to hyperthermia plus radiotherapy; 70% local failure of "
                          "the 21 dogs in that arm, rounded to the nearest whole dog",
                          note="The arm with the BETTER response rate. Using the better arm is "
                               "deliberate: it bounds how much a local modality can buy."),
        note="This route is why the closure model asks whether a site CLEARS, not whether it responds.",
    ),

    # ----------------------------------------------------------------- what the cell turns into
    Escape(
        "amelanotic_switch", "amelanotic, high-turnover phenotype",
        "a pigment-free, faster-growing form of the same tumour", Kind.PHENOTYPE,
        "A recurrent focal amplification marks a phenotype that is amelanotic and highly mitotic and "
        "carries a worse outcome. It matters to this ledger twice: it is harder to recognise, and the "
        "pigment-pathway antigens that the licensed vaccine aims at are the ones a depigmented cell "
        "has least reason to express.",
        "Focal amplification on chromosome 30 was present in 50.7% of 73 dogs of this line given "
        "surgery alone, significantly associated with the amelanotic phenotype and a high mitotic "
        "index, and independently prognostic; median survival in that cohort was 220 d. A genomic and "
        "transcriptomic study of 32 tumours of this line defined two subgroups, one with a high "
        "structural-variant burden and overexpressed pigmentation pathways and TERT, the other with "
        "a T-cell-rich microenvironment.",
        ("31461207", "35053440"), Level.SERIES, (ALL_OCCUPIED,),
        attenuates={Effector.T_CELL: "the pigment-pathway antigen a differentiation vaccine targets "
                                     "is the one a depigmented cell need not express"},
        attenuates_links={Link.ANTIGEN_PRESENT: "the antigen a differentiation vaccine primes against "
                                                "is a PIGMENT-PATHWAY protein, so losing pigment "
                                                "production is losing the target itself. REVERSE "
                                                "ESCAPE AUDIT, same pass as the three "
                                                "target-displayed routes: this route was filed as a "
                                                "change of phenotype and set against the T-cell "
                                                "EFFECTOR generically, which the closure engine reads "
                                                "as a rate penalty. What it actually cuts is a LINK, "
                                                "and the engine zeroes an agent whose kill depends on "
                                                "that link. Without this the tyrosinase vaccine in "
                                                "the catalogue would have survived a route written "
                                                "specifically about it."},
        prevalence=_count("prev_cfa30_amplification",
                          "share with the chromosome 30 focal amplification", 37, 73,
                          ("31461207",), (THIS_DISEASE, "genomics"),
                          "dogs of this line with histologically confirmed disease removed surgically "
                          "without adjuvant therapy; 50.7% of 73, rounded to the nearest whole dog"),
    ),
    Escape(
        "lesion_heterogeneity", "lesions that answer differently in one dog",
        "one lump shrinks while another in the same dog grows", Kind.PHENOTYPE,
        "Escape is not a property of a dog but of a lesion. A programme scored on the primary can be "
        "failing at a metastasis in the same animal, which is why a verdict has to be stated per site "
        "rather than per dog.",
        "Dissociated responses, with some lesions regressing while others progressed, occurred in 4 of "
        "150 dogs of this line on a caninised anti-PD-1 antibody, with 4 delayed responses in the same "
        "cohort. Sequencing of recurrences and metastases against the primary shows pervasive "
        "intra-tumour heterogeneity in this disease.",
        ("41571458", "30664638"), Level.SERIES, (ALL_OCCUPIED,),
        attenuates={Effector.T_CELL: "a response measured on one lesion does not transfer to another"},
        prevalence=_count("prev_dissociated_response", "share of dogs with a dissociated response",
                          4, 150, ("41571458",), (THIS_DISEASE, "anti-pd1"),
                          "dogs of this line treated with a caninised anti-PD-1 antibody and assessed "
                          "for response every ten weeks"),
        note="Structural consequence, recorded with the route: this is the evidence that forbids "
             "reporting a single cohort-level response as a per-site closure.",
    ),
    Escape(
        "angiogenic_supply", "a vessel supply the tumour rebuilds",
        "the tumour grows its own blood supply back", Kind.PHENOTYPE,
        "Starving the tumour of vessels is a mechanism, but in this disease the receptor it aims at "
        "sits on the endothelium rather than on the tumour cell, so the agent acts on the supply and "
        "not on the cell. A cell that survives the vessel loss re-establishes supply.",
        "Comparing antibody clones in this disease, VEGFR2 staining that was specific labelled "
        "endothelial cells, and apparent expression on neoplastic melanocytes came from the "
        "less specific clones, so earlier reports overestimate expression on the tumour cell itself. "
        "Hypoxia markers including VEGF-A predicted a shorter disease-free interval in 36 tumours.",
        ("41319225", "38613423"), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="MEASURED as a TARGET-LOCATION finding rather than a prevalence: the receptor "
                   "sits on the endothelium, and apparent tumour-cell expression was an "
                   "antibody-clone artefact. It enters the model by moving the effector from a kill "
                   "term to a supply term, which is strictly weaker.",
        attenuates={Effector.ANTIANGIOGENIC: "the target is the vessel, so the effect is on supply "
                                             "rather than a kill term on the cell"},
        note="Direction recorded under rule 15: this finding makes the anti-angiogenic case WEAKER "
             "than the earlier literature reads, and the weaker reading is the one used.",
    ),
    Escape(
        "metabolic_plasticity", "metabolic rerouting under stress",
        "the tumour changes how it feeds itself", Kind.PHENOTYPE,
        "A metabolic dependency is the one mechanism that does not need the drug to reach the cell, "
        "because it removes a building block from the plasma. The escape is the cell rerouting to "
        "another supply, and hypoxia drives exactly that rerouting in canine tumour cells.",
        "L-type amino acid transporter 1 messenger RNA was significantly higher in 25 tumours of this "
        "line than in 48 normal tissues, higher again with distant metastasis, and selective inhibitors "
        "blocked leucine uptake and growth in a line of this disease dose-dependently. Hypoxia induced "
        "a set of metabolism-associated genes in canine tumour cells.",
        ("23954667", "38712488"), Level.SERIES, (ALL_OCCUPIED,),
        rate_basis="SWEPT, with the DEPENDENCY measured in this disease (transporter messenger RNA "
                   "higher in 25 tumours than 48 normal tissues, higher again with distant metastasis, "
                   "and inhibitors blocking uptake and growth dose-dependently in a line of this "
                   "disease) and the rerouting demonstrated in canine tumour cells under hypoxia.",
        attenuates={Effector.METABOLIC: "an alternative supply route for the same building block"},
        note="Listed as a route with a named handle rather than dismissed: the dependency itself is "
             "measured in this disease, and no canine arginine-deiminase or ASS1 data exist, so that "
             "particular agent enters as a transfer or not at all.",
    ),
)


# --------------------------------------------------------------------------------------------
# host death modes: how the treatment kills the dog
# --------------------------------------------------------------------------------------------
class Charged(str, Enum):
    PER_EPISODE = "charged once for each episode the programme buys"
    PER_COURSE = "charged once over the whole course"
    PER_CYCLE = "charged for each dosing cycle"


@dataclass(frozen=True)
class DeathMode:
    key: str
    name: str
    label: str
    mechanism: str
    evidence: str
    sources: tuple[str, ...]
    charged: Charged
    counted_in: str                 # what the denominator is an exposure of
    rate: ev.Input | None
    fatal: bool                     # True: a death. False: a serious event, charged to the budget
    note: str = ""


_DEATH_MODES: tuple[DeathMode, ...] = (
    DeathMode(
        "anaesthetic_death", "death under general anaesthesia",
        "the dog dies under anaesthetic",
        "Every fraction of radiotherapy, every electrovaccination and every operation in this "
        "disease needs a general anaesthetic, and the programme is charged for each one. A reduced "
        "drug dose cannot undo a death, so this term has its own ledger and is never swept into a "
        "grade-3 budget.",
        "In the 101-dog weekly radiotherapy cohort of this disease, about 593 anaesthetic episodes "
        "were delivered and no anaesthetic death is reported. The confidential enquiry into "
        "perioperative small animal fatalities gives 0.05% for healthy dogs and 1.33% for sick ones, "
        "which brackets the figure a dog with an oral mass sits at.",
        ("35338766", "18466167", "18828720"), Charged.PER_EPISODE,
        "anaesthetic episodes",
        ev.Input("death_per_anaesthetic_episode",
                 "probability of death per anaesthetic episode, per episode",
                 ev.gamma_rate_from_count(0, 593.0), Grade.DERIVED,
                 sources=("35338766",), subject=(THIS_DISEASE, "anaesthesia"),
                 population="about 593 anaesthetic episodes in the 101-dog weekly radiotherapy cohort "
                            "of this disease",
                 derivation="Zero deaths over the cohort's episodes, as a Jeffreys posterior: the "
                            "rate is 0.5/E, not zero. Episodes are counted as 96 dogs completing six "
                            "fractions plus five stopping at three or four fractions. Cross-checked "
                            "against the national enquiry's 0.05% healthy / 1.33% sick band, which "
                            "the posterior sits inside.",
                 note="This disease's own cohort is the right denominator because these are the same "
                      "dogs, with the same mass, under the same short inhalational anaesthetics."),
        fatal=True,
    ),
    DeathMode(
        "aspiration_pneumonia", "aspiration pneumonia after anaesthesia",
        "the dog breathes fluid into the lungs after an anaesthetic",
        "An oral mass, repeated intubation over a tumour and repeated recovery raise the risk of "
        "aspiration, and the hazard rises with the number of fractions completed.",
        "One dog in the 101-dog cohort developed aspiration pneumonia in association with the "
        "anaesthetic for its fourth fraction and survived 103 days. In 295 dogs anaesthetised "
        "repeatedly for radiotherapy, pneumonia was associated with the number of fractions completed "
        "and the odds were about ten times higher before a change of anaesthetic procedure "
        "(odds ratio 9.9, 95% CI 2.0-48.7).",
        ("35338766", "30375098"), Charged.PER_EPISODE,
        "anaesthetic episodes",
        ev.Input("pneumonia_per_anaesthetic_episode",
                 "probability of aspiration pneumonia per anaesthetic episode, per episode",
                 ev.beta_from_count(1, 593), Grade.MEASURED,
                 sources=("35338766",), subject=(THIS_DISEASE, "anaesthesia"),
                 population="about 593 anaesthetic episodes in the 101-dog weekly radiotherapy cohort",
                 event_kind=ev.EventKind.GRADE3PLUS,
                 note="A serious event, not a death, in the one dog it happened to; charged to the "
                      "respiratory budget. The second source shows the rate is modifiable by "
                      "procedure, which is a reason to keep the episode count low rather than a "
                      "licence to discount it."),
        fatal=False,
    ),
    DeathMode(
        "radiation_toxicity_death", "death from radiation injury",
        "the dog is put to sleep because of damage done by the radiation",
        "Late radiation injury in the jaw is the price of the dose that controls the local disease, "
        "and in this anatomy it reaches bone. It is charged as a death because it ends the dog's "
        "life even though the tumour did not.",
        "Among 95 dogs with spontaneous oral tumours given stereotactic radiotherapy, radiation "
        "toxicity was the sole reason for euthanasia in 2 and a contributing reason in 9; late grade 3 "
        "effects occurred in 24 of 81, bone in 23 of those. In the weekly 6 Gy x 6 cohort, late "
        "toxicity occurred in 6 of 90 and osteonecrosis in 3, at 96, 109 and 279 days.",
        ("39478420", "35338766", "26664934"), Charged.PER_COURSE,
        "dogs given a definitive radiotherapy course",
        ev.Input("death_from_radiation_injury",
                 "probability that radiation injury is the sole reason for euthanasia, per course",
                 ev.beta_from_count(2, 95), Grade.MEASURED,
                 sources=("39478420",), subject=("radiotherapy-harm", "oral-tumours"),
                 population="dogs with spontaneous oral tumours given stereotactic radiotherapy; the "
                            "series pools tumour types and only squamous histology predicted bone "
                            "toxicity, so this is a ceiling for this tumour type",
                 event_kind=ev.EventKind.DEATH,
                 note="Pooled oral tumours, and the predictor of bone injury in that series was the "
                      "OTHER histology, so using it here is conservative in the safe direction."),
        fatal=True,
    ),
    DeathMode(
        "osteoradionecrosis", "osteonecrosis of the irradiated jaw",
        "the jaw bone dies in the area that was irradiated",
        "Bone in the radiation field can die months after treatment, with or without the tumour "
        "recurring. It is the complication that couples the kill term and the budget term on one "
        "tissue, because the bone being irradiated is the bone the tumour invaded.",
        "Late toxicity occurred in 6 of 90 dogs in the weekly cohort, osteonecrosis in 3 of them, two "
        "maxillary and one mandibular, at 279, 109 and 96 days. A dedicated series describes 15 "
        "osteonecrosis lesions in 13 dogs irradiated for oral tumours, with the tumour recurrent at "
        "diagnosis in 5 of them.",
        ("35338766", "26664934", "39478420"), Charged.PER_COURSE,
        "dogs completing a definitive radiotherapy course",
        ev.Input("osteonecrosis_per_rt_course",
                 "probability of jaw osteonecrosis per radiotherapy course",
                 ev.beta_from_count(3, 90), Grade.MEASURED,
                 sources=("35338766",), subject=(THIS_DISEASE, "radiotherapy-harm"),
                 population="dogs of this line followed long enough for late effects after 36 Gy in "
                            "six weekly fractions",
                 event_kind=ev.EventKind.GRADE3PLUS),
        fatal=False,
    ),
    DeathMode(
        "local_disease_death", "euthanasia for uncontrolled local disease",
        "the dog is put to sleep because the tumour in the mouth cannot be controlled",
        "A mouth tumour kills by preventing eating and breathing before it kills by metastasis. This "
        "is the disease's own death mode and the comparator any programme is scored against, not a "
        "cost of treatment.",
        "28 of 95 dogs with spontaneous oral tumours given stereotactic radiotherapy were euthanased "
        "for local oral disease. In the weekly cohort, 31 of 101 deaths were from local progression "
        "and 16 from metastatic disease.",
        ("39478420", "35338766"), Charged.PER_COURSE,
        "dogs treated for local disease",
        ev.Input("death_from_local_disease",
                 "probability of euthanasia for uncontrolled local disease, per course",
                 ev.beta_from_count(28, 95), Grade.MEASURED,
                 sources=("39478420",), subject=("radiotherapy-harm", "oral-tumours"),
                 population="dogs with spontaneous oral tumours given stereotactic radiotherapy, "
                            "tumour types pooled",
                 event_kind=ev.EventKind.DEATH,
                 note="Belongs to the disease, not to the treatment. Carried here so the net-survival "
                      "gate has both sides of the comparison in one place."),
        fatal=True,
    ),
    DeathMode(
        "perioperative_death", "death around a jaw operation",
        "the dog dies during or soon after jaw surgery",
        "Mandibulectomy and maxillectomy are major operations on an airway, with haemorrhage, "
        "dehiscence and an inability to eat among their complications. No canine series reports a "
        "perioperative death rate for them.",
        "Complication series exist and were read: complications after maxillectomy run at odds 1.8 "
        "against mandibulectomy, caudal tumours and larger resections carry more, and a cutting "
        "technique that reduces them has been reported. None of these series reports a death rate, "
        "which is why the figure below is derived rather than measured.",
        ("34242072", "29889637", "37225159", "18466167"), Charged.PER_EPISODE,
        "jaw operations",
        ev.Input("death_per_jaw_operation",
                 "probability of death per jaw operation, per operation",
                 ev.uniform(0.0005, 0.0133), Grade.DERIVED,
                 sources=("18466167", "18828720", "34242072"), subject=("anaesthesia", "death"),
                 population="the national perioperative enquiry's healthy and sick bands, applied to "
                            "a dog with an oral mass undergoing a major oral operation",
                 derivation="Searched and not found: no jaw-surgery series in dogs reports a "
                            "perioperative death rate. Bounded between the enquiry's healthy-dog "
                            "figure (0.05%) and its sick-dog figure (1.33%). The lower bound is not "
                            "asserted as the answer; the interval is swept and named if it dominates.",
                 event_kind=ev.EventKind.DEATH,
                 note="A flat interval between two measured anchors, not a flat prior over the whole "
                      "range: both ends are published figures for dogs."),
        fatal=True,
    ),
    DeathMode(
        "immune_related_toxicity", "immune-related organ injury",
        "the immune treatment attacks the dog's own organs",
        "Releasing the immune brake releases it everywhere. In this species the serious events are "
        "hepatic, renal, haemolytic and pancreatic, and they are charged to those organs rather than "
        "to a single immune axis.",
        "Across 150 dogs of this line on a caninised anti-PD-1 antibody, 60 dogs had 108 "
        "treatment-related events: 91 grade 1-2, 16 grade 3, 1 grade 4 and none grade 5. The grade "
        "3-4 events were ALT 7, AST 2, ALP 2, bilirubin 1 (the grade 4), creatinine 1, appetite 1, "
        "neutropenia 1, immune-mediated haemolytic anaemia 1 and pancreatitis 1. On an anti-PD-L1 "
        "antibody, grade 3 events occurred in 2 of 20 dogs given no radiotherapy, 3 of 9 given it "
        "previously and 2 of 10 given it concurrently.",
        ("41571458", "37296981"), Charged.PER_CYCLE,
        "dogs treated with a checkpoint antibody",
        ev.Input("grade3plus_per_checkpoint_course",
                 "probability of a grade 3 or worse treatment-related event, per course",
                 ev.beta_from_count(17, 150), Grade.MEASURED,
                 sources=("41571458",), subject=(THIS_DISEASE, "drug-harm"),
                 population="dogs of this line given a caninised anti-PD-1 antibody, median 5 doses "
                            "(range 1-43)",
                 event_kind=ev.EventKind.GRADE3PLUS,
                 note="17 = 16 grade 3 plus 1 grade 4, counted as dogs-with-an-event would "
                      "over-count because one dog can have several; this is events over dogs and is "
                      "therefore a CEILING on the per-dog share. No grade 5 event occurred, so the "
                      "death term for this agent is a zero-event posterior over 150 dogs."),
        fatal=False,
    ),
    DeathMode(
        "neurological_death", "death from disease in the brain",
        "the dog dies of the cancer in its brain",
        "A deposit in the cerebrum or brainstem kills by seizure or by brainstem signs long before it "
        "kills by bulk, so the brain site has a shorter fuse than its size suggests.",
        "Metastatic disease of this line was in the central nervous system in 12 of 34 dogs examined "
        "at necropsy, the cerebrum in 15 of 20 CNS-positive dogs, brainstem in 5 and spinal cord in 4 "
        "including one cauda equina deposit.",
        ("35692802",), Charged.PER_COURSE,
        "dogs with brain involvement",
        None,
        fatal=True,
        note="No per-dog hazard is claimed. The route is scored through the brain site's own margin "
             "in the closure model, not through a separate death rate, so that it cannot be "
             "double-counted against `cns_sanctuary`.",
    ),
)


# --------------------------------------------------------------------------------------------
# validation and views
# --------------------------------------------------------------------------------------------
def validate() -> dict[str, int]:
    """Check the ledger is well formed. Raises `EscapeError` on anything that would let a route, a
    site or a prevalence denominator pass silently."""
    seen: set[str] = set()
    site_keys = {s.key for s in st.all_sites()}
    occupied = {s.key for s in st.occupied()}
    by_kind: dict[str, int] = {}
    for e in _ESCAPES:
        if e.key in seen:
            raise EscapeError(f"two escapes are both keyed {e.key!r}")
        seen.add(e.key)
        if not e.defeats_anything:
            raise EscapeError(
                f"{e.key}: an escape must name at least one effector it breaks or attenuates, or one "
                f"link it cuts. A route that defeats nothing is not a route.")
        if not e.sites:
            raise EscapeError(f"{e.key}: an escape must say where it applies")
        if e.sites != (ALL_OCCUPIED,):
            for k in e.sites:
                if k not in site_keys:
                    raise EscapeError(f"{e.key}: site {k!r} is not in the site table")
                if k not in occupied:
                    raise EscapeError(
                        f"{e.key}: site {k!r} is not occupied by this disease, so a route cannot "
                        f"apply there. Scope the route or change the site's status, deliberately.")
        if not e.evidence.strip() or not e.sources:
            raise EscapeError(f"{e.key}: every route states what was counted and cites it")
        src.cite_all(e.sources)
        if e.prevalence is None and not e.shares_input_with_site and not e.rate_basis.strip():
            raise EscapeError(
                f"{e.key}: no prevalence count, so it must state its rate_basis -- what stands behind "
                f"the number instead. A route with neither is scored at zero by accident, and comes "
                f"back later as a gap (rule 11).")
        if e.prevalence is not None and e.shares_input_with_site:
            raise EscapeError(
                f"{e.key}: carries its own prevalence AND claims to share a site's input. One or the "
                f"other, so the same count is never used twice under two names.")
        if e.shares_input_with_site and e.shares_input_with_site not in ev.registry():
            raise EscapeError(
                f"{e.key}: shares input {e.shares_input_with_site!r}, which is not registered")
        # a share whose denominator is not "dogs with this disease" must say so on its face
        if e.prevalence is not None and e.prevalence_of and e.prevalence_of not in e.note:
            if "share" not in e.prevalence.what:
                raise EscapeError(f"{e.key}: prevalence_of is set but the quantity does not read as a share")
        by_kind[e.kind.value] = by_kind.get(e.kind.value, 0) + 1
    # death modes
    dm_seen: set[str] = set()
    for d in _DEATH_MODES:
        if d.key in dm_seen:
            raise EscapeError(f"two death modes are both keyed {d.key!r}")
        dm_seen.add(d.key)
        if not d.sources or not d.evidence.strip():
            raise EscapeError(f"{d.key}: every death mode states what was counted and cites it")
        src.cite_all(d.sources)
        if d.rate is None and not d.note.strip():
            raise EscapeError(
                f"{d.key}: a death mode with no rate must say where it IS scored, so it is neither "
                f"dropped nor double-counted")
        if d.rate is not None and d.fatal and d.rate.event_kind is not ev.EventKind.DEATH:
            if d.rate.grade is not Grade.DERIVED:
                raise EscapeError(
                    f"{d.key}: charged as a death but its rate is not a death count. A grade-3 rate "
                    f"cannot stand in for a mortality.")
    out = {"escapes": len(_ESCAPES), "death modes": len(_DEATH_MODES),
           "fatal modes": sum(1 for d in _DEATH_MODES if d.fatal)}
    out.update(by_kind)
    return out


def all_escapes() -> tuple[Escape, ...]:
    return _ESCAPES


def death_modes() -> tuple[DeathMode, ...]:
    return _DEATH_MODES


def escape(key: str) -> Escape:
    for e in _ESCAPES:
        if e.key == key:
            return e
    raise EscapeError(f"{key!r} is not an enumerated escape. Enumerate it before using it.")


def sites_for(e: Escape) -> tuple[str, ...]:
    """The site keys a route applies at, with ALL_OCCUPIED expanded against the site table."""
    if e.sites == (ALL_OCCUPIED,):
        return tuple(s.key for s in st.occupied())
    return e.sites


def cells() -> tuple[tuple[str, str], ...]:
    """Every (route, site) cell of the ledger. This is what `oral_closure` must put a verdict on."""
    out = []
    for e in _ESCAPES:
        for k in sites_for(e):
            out.append((e.key, k))
    return tuple(out)


def effector_removed_by() -> dict[Effector, tuple[str, ...]]:
    """For each killing mechanism, the routes that defeat it outright."""
    out: dict[Effector, list[str]] = {f: [] for f in Effector}
    for e in _ESCAPES:
        for f in e.breaks:
            out[f].append(e.key)
    return {f: tuple(v) for f, v in out.items()}


def links_cut_by() -> dict[Link, tuple[str, ...]]:
    out: dict[Link, list[str]] = {l: [] for l in Link}
    for e in _ESCAPES:
        for l in e.breaks_links:
            out[l].append(e.key)
    return {l: tuple(v) for l, v in out.items()}


def routes_without_a_counted_rate() -> dict[str, str]:
    """Routes carrying neither their own prevalence share nor a shared site count, each with the
    basis that stands behind its number instead.

    This is NOT a list of gaps (rule 11), and several entries have strong measured evidence of a
    shape that is not a prevalence: a stage-conditional effect from a randomised trial, a measured
    near-null, a dose-response, or a mechanism demonstrated in cells of this disease. It is reported
    so that no route is quietly scored at zero.
    """
    return {e.key: e.rate_basis for e in _ESCAPES
            if e.prevalence is None and not e.shares_input_with_site}


def _plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def table_markdown() -> str:
    rows = ["| route | what it is | where | defeats | weakens | rate |",
            "|---|---|---|---|---|---|"]
    for e in _ESCAPES:
        where = ("every occupied site" if e.sites == (ALL_OCCUPIED,)
                 else _plural(len(e.sites), "site"))
        parts = [f.name.lower().replace("_", " ") for f in e.breaks]
        parts += ["the chain's " + l.name.lower().replace("_", " ") for l in e.breaks_links]
        breaks = ", ".join(parts) or "-"
        weak = [f.name.lower().replace("_", " ") for f in e.attenuates]
        weak += ["the chain's " + l.name.lower().replace("_", " ") for l in e.attenuates_links]
        weakens = ", ".join(weak) or "-"
        if e.prevalence is not None:
            unit = "-fold" if "multiple" in e.prevalence.what else ""
            rate = f"{e.prevalence.central:.3g}{unit} ({e.prevalence.grade.value})"
        elif e.shares_input_with_site:
            shared = ev.registry()[e.shares_input_with_site]
            rate = f"{shared.central:.3g} ({shared.grade.value}, site table)"
        elif e.rate_basis:
            head = e.rate_basis.split()[0].rstrip(",:")
            rate = "not a separate rate" if head == "NOT" else head.lower()
        else:
            rate = "unstated"
        rows.append(f"| {e.key} | {e.label} | {where} | {breaks} | {weakens} | {rate} |")
    return "\n".join(rows)


def death_table_markdown() -> str:
    rows = ["| mode | what it is | charged | rate | kind |", "|---|---|---|---|---|"]
    for d in _DEATH_MODES:
        rate = "scored elsewhere" if d.rate is None else f"{d.rate.central:.4g} ({d.rate.grade.value})"
        rows.append(f"| {d.key} | {d.label} | {d.charged.value} | {rate} | "
                    f"{'death' if d.fatal else 'serious event'} |")
    return "\n".join(rows)


# ---------------------------------------------------------------------------
# IS THE FACT ABOUT THE CANCER OR ABOUT THE PLACE?
# ---------------------------------------------------------------------------
#
# WHERE A FACT WAS MEASURED SAYS NOTHING ABOUT WHERE IT APPLIES, and six routes on this line were
# scoped by where their evidence came from rather than by what the evidence is about. A property of
# the TUMOUR CELL travels with the tumour cell, so it applies wherever the cancer is; a property of
# the ORGAN stays where it was measured, which is why a lymphatic drainage pattern or a surgical
# margin is genuinely local. Relayed from the bladder line, which found the same fault and corrected
# it in the same direction.
#
# AND THE COUNTING POINT, WHICH IS THE LESS OBVIOUS HALF: A SKIPPED CELL IS NEITHER CLOSED NOR OPEN,
# so an omission makes the ledger SHORT rather than flattering. Rescoring the six adds 137 cells that
# were previously not scored as anything, and EVERY ONE OF THEM READS CLOSED, because the route's
# agent was not acting at that site to begin with. Measured at stage II: 957 cells with 848 closed and
# 109 open became 1,094 cells with 985 closed and THE SAME 109 OPEN. So the ledger got longer and no
# weaker, which is the opposite direction from most corrections on this line. The open set is what to
# watch, not the total.
PLACE_OR_CELL: "dict[str, tuple[str, str]]" = {
    # --- about the PLACE: correctly scoped to the sites where the anatomy exists ---
    "margin_residual": ("PLACE", "a surgical margin exists only where an operation was performed"),
    "clean_margin_regrowth": ("PLACE", "the tumour bed is a place the operation created"),
    "field_spread": ("PLACE", "field change is a property of the mucosa it is measured in"),
    "bone_niche": ("PLACE", "the niche IS the bone; there is no niche where there is no bone"),
    "occult_node": ("PLACE", "a node is an organ and the route is about what is inside one"),
    "contralateral_drainage": ("PLACE", "a drainage pattern is anatomy, measured per lymph centre"),
    "haematogenous_micrometastasis": (
        "PLACE", "the route IS arrival at a distant site, so it cannot act at the site departed from"),
    "cns_sanctuary": ("PLACE", "a barrier is a property of the vessel wall in that organ"),
    "ocular_sanctuary": ("PLACE", "likewise, and the globe is the only compartment with that wall"),
    "iatrogenic_seeding": (
        "PLACE", "seeding happens where the tube goes, which is one site and one procedure"),
    # --- about the CANCER, the DOG or the MEASUREMENT: rescored at every occupied site ---
    "intrinsic_radioresistance": (
        "CELL", "clonogenic survival varying by more than an order of magnitude between tumours of "
                "this disease is a property of the cell line, and a radioresistant cell is "
                "radioresistant in the lung as much as in the gum. It had been scoped to the standard "
                "radiation field, which is a property of the TREATMENT PLAN"),
    "repopulation": (
        "CELL", "accelerated repopulation is cell kinetics. Scoped to the radiation field it read as "
                "a fact about where the beam goes. Scored everywhere it is usually trivially closed, "
                "because no fractions are given there -- which is a SCORED cell, not a missing one"),
    "quiescence": (
        "CELL", "dormancy is a property of the cell cycle and this route had the INVERSE omission: "
                "scoped to distant sites only, as though a primary tumour contained no quiescent "
                "cells, when the gap between a complete response and a cleared lesion says it does"),
    "hypoxia_radioresistance": (
        "CELL", "a tumour builds its own hypoxic core wherever it outgrows the diffusion distance. The "
                "organ modulates the MAGNITUDE, which is why the bone and orbit evidence is the "
                "strongest, but it does not decide whether the route exists"),
    "cytokine_tachyphylaxis": (
        "DOG", "a falling response to repeated dosing is a property of the dog's immune system, not of "
               "the tissue dosed. It had been scoped to the radiation field, which has nothing to do "
               "with it, and that omission hid the lung, where an inhaled cytokine acts"),
    "local_failure_after_response": (
        "MEASUREMENT", "a complete response is consistent with residual burden below the limit of "
                       "detection, and that is a fact about imaging. A lung nodule that shrinks to "
                       "invisible on a radiograph is the same situation as a gum lesion that does"),
}


def every_route_says_whether_it_is_about_the_cancer_or_the_place() -> "tuple[str, ...]":
    """A route scoped to particular sites must say WHY, and only a PLACE reason is admissible."""
    out = []
    for e in all_escapes():
        scoped = bool(e.sites) and e.sites != (ALL_OCCUPIED,)
        kind = PLACE_OR_CELL.get(e.key)
        if scoped and kind is None:
            out.append(f"{e.key} is scoped to particular sites and does not say why")
        elif scoped and kind[0] != "PLACE":
            out.append(f"{e.key} is scoped to particular sites but its fact is about the "
                       f"{kind[0]}, which travels with the cancer: {kind[1]}")
    return tuple(sorted(out))
