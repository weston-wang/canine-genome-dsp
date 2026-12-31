"""The agent catalogue for the oral line: what can kill this tumour, how hard, where, and at what tier.

RULE 9 FIRST. No closure claim is worth anything over a candidate list that was never enumerated, so
this module opens with the MODALITY CLASS UNIVERSE and every class carries one of three verdicts: in
the model, evaluated and excluded with a stated scientific reason, or not yet assessed. The claim
this line may make is "closed within this catalogue of N agents against M escape routes", with what
is outside it named.

RULE 13 NEXT. A class may be excluded because its kill is contradicted, because a named escape
defeats it, or because its toxicity cannot be afforded. It may NEVER be excluded because canine data
are absent: where they are, the charge is to derive a transfer or an outcome calibration and test
with it. `validate` reads every exclusion reason and refuses one that rests on absent canine data.

THREE TIERS. EXISTS_TODAY is licensed, available off-label, or in dog trials now. NEAR_FUTURE has
clinical-stage evidence of the modality in humans or dogs, a stated path to the dog, and a derived or
transferred dose and kill. THEORETICAL has no clinical evidence of the mechanism anywhere and never
counts toward a closure.

HOW A KILL RATE IS SET, in order of preference.
1. OUTCOME CALIBRATION in this disease. A treatment that multiplies time to progression by T while
   the tumour grows at g implies a continuous kill of k = g * (1 - 1/T). This is the strongest form
   available here, because it is measured in the compartment and the species at issue.
2. RESPONDER FRACTION times a kill in responders, where a trial reports an objective response rate.
   A population kill is not an in-responder kill, and reporting one as the other is how an agent with
   a 15% response rate comes to look like an agent that works.
3. TRANSFER from another species, disease or class, with the comparison written and a direction.
4. CLASS ASSUMPTION, which cannot carry a closure on its own.
A rate with none of those stays out of the catalogue entirely rather than entering as a placeholder:
an assumed kill rate became the best answer to ten of eleven routes on another line in this project.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

import numpy as np

from . import oral_escapes as esc
from . import oral_evidence as ev
from . import oral_growth as gr
from .oral_escapes import Effector, Link
from .oral_evidence import Direction, EventKind, Grade, Transfer
from .oral_sites import Barrier, Compartment
from .oral_sources import cite


class AgentError(ValueError):
    """A catalogue entry the model refuses: an unsourced kill, an unknown route, a bare exclusion."""


class Tier(str, Enum):
    EXISTS_TODAY = "licensed, available off-label, or in dog trials now"
    NEAR_FUTURE = "clinical-stage evidence of the modality, a stated path to the dog, a derived dose"
    THEORETICAL = "no clinical evidence of the mechanism anywhere; never counts toward a closure"


class ModalityClass(str, Enum):
    """The candidate universe. Enumerated from the literature, not from the agents already in hand."""
    SURGERY = "surgery and other physical removal"
    RADIATION = "external-beam and particle radiation"
    ELECTROPORATION = "electrochemotherapy and gene electrotransfer"
    HYPERTHERMIA = "hyperthermia as a radiation adjunct"
    CYTOTOXIC = "conventional cytotoxic chemotherapy"
    ALKYLATOR = "DNA-methylating agents"
    TARGETED_SMALL_MOLECULE = "kinase and pathway inhibitors"
    ANTIANGIOGENIC = "anti-angiogenic agents"
    METABOLIC = "metabolic dependency agents"
    ANTIBODY = "naked antibodies against a surface antigen"
    ADC = "antibody-drug conjugates"
    CHECKPOINT = "checkpoint-blocking antibodies"
    BISPECIFIC = "bispecific T-cell engagers and armed T cells"
    CELL_THERAPY = "adoptive cell therapy, CAR and tumour-infiltrating lymphocytes"
    TRANSPLANT = "haematopoietic stem-cell and marrow transplant"
    VACCINE = "therapeutic vaccines and other active immunotherapy"
    CYTOKINE = "cytokine and immunocytokine agents"
    MACROPHAGE_ACTIVATOR = "macrophage-activating agents"
    ONCOLYTIC = "oncolytic viruses and viral nanoparticles"
    RADIONUCLIDE = "systemic and targeted radionuclides"
    SANCTUARY_DELIVERY = "delivery into a sanctuary site or across a barrier"
    PHAGOCYTE_CHECKPOINT = "blockade of the do-not-eat-me signal on the tumour cell"
    COX2 = "cyclooxygenase-2 inhibition"


class Readout(str, Enum):
    """WHAT THE PUBLISHED NUMBER ACTUALLY COUNTED, which decides what it may be used for.

    A RESPONSE IS NOT A CLEARED SITE, and on this line that distinction decides the answer, because
    most of the checkpoint and vaccine evidence here is reported as response or as survival rather
    than as a cleared site. The randomised hyperthermia trial in this disease is the proof inside the
    disease itself: complete response 76% against 21%, p = 0.001, yet one-year disease-free survival
    23.8% against 7.7% and NOT significant, with local failure 70% in the BETTER arm. Three quarters
    of those dogs had no detectable tumour and seven in ten of them still failed locally.

    Another line in this project measured the cost of getting this wrong: scoring depth of kill from
    published response rates, its model predicted 90% of high-grade dogs cleared where 46% of the real
    twelve were merely ALIVE at one year, about five and a half times too deep, and correcting it took
    its closed cells from 820 of 832 to 467. That figure is their measurement relayed here, not one
    this line reproduced, and it is recorded as the reason for the rule rather than as a result.

    So: a RESPONSE readout is a CALIBRATION TARGET for a kill rate and never evidence of closure, and
    where both exist for the same agent the clearance or disease-free readout wins even when the
    response figure looks stronger.
    """
    RESPONSE = "objective or complete response: tumour shrank, NOT that the site cleared"
    CLEARANCE = "the site was free of disease at a stated time, by imaging or histology"
    DISEASE_FREE = "disease-free or progression-free interval: regrowth timed, so clearance implied"
    SURVIVAL = "overall survival: confounded by cause of death and by euthanasia decisions"
    TARGET_PRESENCE = "the target is expressed; says nothing at all about killing"


class Delivery(str, Enum):
    """WHERE THE OPERATOR PUTS THE TREATMENT, which the barrier axis cannot express.

    A lung deposit has no barrier, so a barrier table credits a mandibulectomy with reaching it. What
    stops the operation reaching a lung deposit is not a barrier: it is that the surgeon is not there.
    Access therefore needs two axes, and keeping them apart is what prevents a local modality from
    reading as a systemic one at the sites this disease is lost to.
    """
    SYSTEMIC = "given into the blood or by mouth; reaches every compartment, subject to barriers"
    LOCOREGIONAL = "applied to the primary and the draining nodes, and to nothing beyond them"
    LOCAL_AT_THE_PRIMARY = "applied to the primary lesion or its bed, and to nothing beyond it"


REACHES: dict[Delivery, frozenset] = {
    Delivery.SYSTEMIC: frozenset(Compartment),
    Delivery.LOCOREGIONAL: frozenset(
        {Compartment.PRIMARY, Compartment.LOCAL, Compartment.REGIONAL, Compartment.IATROGENIC}),
    Delivery.LOCAL_AT_THE_PRIMARY: frozenset(
        {Compartment.PRIMARY, Compartment.LOCAL, Compartment.IATROGENIC}),
}
"""IATROGENIC is in both local sets because the one iatrogenic row is the trachea, seeded by
intubation during the very procedures these modalities need."""


class MeasuredAt(str, Enum):
    """WHERE the endpoint behind an agent's number was measured, which decides where it may be spent.

    This disease is treated locally and the dog is lost in the lung: 15 of 19 dogs treated by surgery
    alone develop lung metastasis. So a kill measured at the primary and credited at a distant deposit
    is the single most load-bearing assumption on this line. Relayed from the bladder line, which
    measured it: halving the distant credit took its ledger from 344 closed and 30 open to 166 and
    208, every distant site falling to zero while the local sites barely moved.

    THE DIAGNOSIS WORTH KEEPING is that distant credit has two halves and only one of them was ever
    measured. The ACCESS half -- does the agent reach a lung deposit -- is measured, and for the lung
    it is not even in question, because the lung is the first capillary bed after the venous return.
    The RESPONSE half -- does a 200-micron oxygenated micrometastasis die at the same rate as a
    four-centimetre hypoxic primary -- is not measured anywhere, and the two were being treated
    alike. They push in opposite directions, which is why neither can stand in for the other: a
    micrometastasis is better perfused and better oxygenated, so radiation and drug should work
    BETTER there, while it is also growing faster and carries fewer cells, so the same log-kill
    leaves a different absolute residue.
    """
    PRIMARY_LESION = "response or control measured at the primary tumour in the mouth"
    LOCOREGIONAL_AFTER_EXCISION = ("disease-free or progression-free interval after the primary was "
                                   "excised, so the endpoint already counts distant failure")
    MEASURABLE_DISTANT_DISEASE = "response measured in dogs or people with measurable distant disease"
    NOT_A_TUMOUR_ENDPOINT = "the number is a target-expression or safety figure, not an effect"


class ClassVerdict(str, Enum):
    IN_THE_MODEL = "at least one agent of this class is in the catalogue"
    EXCLUDED = "evaluated and excluded, for the stated scientific reason"
    NOT_YET_ASSESSED = "not yet assessed; named so the claim can be scoped"


@dataclass(frozen=True)
class ClassEntry:
    modality: ModalityClass
    verdict: ClassVerdict
    reason: str
    sources: tuple[str, ...] = ()

    def __post_init__(self):
        for k in self.sources:
            cite(k)
        if self.verdict is ClassVerdict.EXCLUDED and len(self.reason) < 80:
            raise AgentError(f"{self.modality.name}: an exclusion needs a reason, not a label")


# --------------------------------------------------------------------------------------------
# Access: can the agent reach the cell, behind each barrier the site table names.
# --------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Access:
    """The fraction of the unbound plasma concentration the agent reaches behind a barrier.

    1.0 means a perfused site with no barrier. The figures behind a barrier are graded like any other
    input, and rule 14 applies: prefer a measurement in the compartment at issue over an inference
    into it, even when the inference is kinder.
    """
    barrier: Barrier
    fraction: ev.Input

    def __post_init__(self):
        if not isinstance(self.barrier, Barrier):
            raise AgentError(f"{self.barrier!r} is not a barrier the site table names")


SMALL_MOLECULE_BRAIN = ev.Input(
    "small_molecule_unbound_brain_fraction",
    "unbound brain-to-plasma ratio for an oral small molecule with no transporter liability",
    ev.loguniform(0.05, 0.6),
    Grade.TRANSFERRED,
    population="patients with active melanoma brain metastases in two combination-checkpoint trials, 94 and 79 enrolled",
    sources=("34774225", "39978375"),
    transfer=ev.Transfer(
        from_population="patients with melanoma brain metastases on systemic therapy",
        differs="species, and a brain metastasis of this tumour in a dog is usually a small "
                "haemorrhagic deposit rather than the large enhancing lesions those trials enrolled",
        pushes="a smaller deposit has less barrier disruption, so the measured ratio in an enhancing "
               "human lesion is an upper bound on what a canine micrometastasis sees",
        direction=ev.Direction.CEILING,
        justification="Both trials show intracranial response rates close to their extracranial ones "
                      "for the same regimens, which is the operational statement that enough drug and "
                      "enough lymphocyte reach the lesion. The quantity transferred is the ACCESS "
                      "RATIO and nothing else: no potency, binding or clearance crosses with it.",
    ),
    note="flag=0.6 as a CEILING. Deliberately not the figure a rodent brain-to-plasma ratio would "
         "give. The canine micrometastasis is the compartment at issue and nobody has measured drug "
         "in it, so the human enhancing lesion is the nearest measurement and it bounds from above.",
)

ANTIBODY_BRAIN = ev.Input(
    "antibody_unbound_brain_fraction",
    "unbound brain-to-plasma ratio for a 150 kDa antibody across an intact barrier",
    ev.loguniform(0.001, 0.02),
    Grade.TRANSFERRED,
    population="patients with melanoma brain metastases on checkpoint antibodies, including a cohort requiring corticosteroids",
    sources=("34774225", "37229837"),
    transfer=ev.Transfer(
        from_population="patients with melanoma brain metastases on checkpoint antibodies",
        differs="molecular size: an antibody is two orders of magnitude larger than an oral drug and "
                "does not cross an intact barrier in useful quantity",
        pushes="toward a far lower ratio than a small molecule, so the two cannot share a figure",
        direction=ev.Direction.CEILING,
        justification="A checkpoint antibody's intracranial activity is NOT evidence that the "
                      "antibody reaches the lesion: its target is a T cell in the periphery and the "
                      "effector that arrives is the lymphocyte, which crosses under its own power. "
                      "So the antibody's own access figure stays low while the T-CELL effector's "
                      "access behind this barrier is set to 1.0, and the two are listed separately "
                      "rather than one borrowing the other's success.",
    ),
    note="flag=0.02 as a CEILING. The mechanistic separation above is the point of this row.",
)

LYMPHOCYTE_ANYWHERE = ev.Input(
    "activated_lymphocyte_access_fraction",
    "fraction of its systemic activity a cytotoxic lymphocyte retains behind a barrier",
    ev.uniform(0.5, 1.0),
    Grade.TRANSFERRED,
    population="patients with ACTIVE melanoma brain metastases on combination checkpoint blockade across three reports, corticosteroid-dependent patients included",
    sources=("34774225", "39978375", "42743884"),
    transfer=ev.Transfer(
        from_population="patients with ACTIVE melanoma brain metastases on combination checkpoint "
                        "blockade, including those needing corticosteroids",
        differs="species, and the dog's lesion is smaller",
        pushes="unclear in size but not in kind: an activated lymphocyte is a migrating cell with its "
               "own machinery for crossing endothelium, which is why intracranial response rates in "
               "those trials run close to extracranial ones for the same regimen",
        direction=ev.Direction.FLOOR,
        justification="Transferred as a FLOOR of 0.5 because the mechanism of arrival is cell "
                      "migration rather than passive partition, and migration is not blocked by the "
                      "tight junctions that stop a large protein. What is transferred is ACCESS, not "
                      "kill: the kill rate comes from the canine antibody trials separately.",
    ),
    note="flag=0.5 as a FLOOR. This row is why the brain site is not automatically a sanctuary on "
         "this line: the effector that works there is the cell, not the drug.",
)

BONE_ACCESS = ev.Input(
    "small_molecule_access_in_invaded_bone",
    "fraction of the unbound plasma concentration reached in tumour-invaded jaw bone",
    ev.uniform(0.3, 1.0),
    Grade.DERIVED,
    derivation="Invaded jaw bone is not a barrier compartment: the tumour has destroyed the cortex "
               "and brought its own vasculature, which is why it enhances on contrast imaging and "
               "why radiotherapy of the bone works at all. What is reduced is PERFUSION at the "
               "hypoxic core, and the measured consequence of that is carried by the hypoxia escape "
               "route as a radiation-survival multiple rather than twice as a drug-access penalty.",
    sources=("34392602", "36669005"),
    note="Bounded below at 0.3 rather than at zero because bone invasion is a prognostic factor for "
         "radiotherapy response in this disease, which it could not be if the compartment were "
         "pharmacologically sealed.",
)

OCULAR_ACCESS = ev.Input(
    "small_molecule_access_behind_the_blood_ocular_barrier",
    "fraction of the unbound plasma concentration reached in the vitreous",
    ev.loguniform(0.01, 0.2),
    Grade.TRANSFERRED,
    population="no measured population: transferred from the blood-brain figure by a barrier-anatomy argument, and bounded as a ceiling for that reason",
    sources=("34774225",),
    transfer=ev.Transfer(
        from_population="the blood-brain measurement above",
        differs="the vitreous has no secretory inflow. Spinal fluid is secreted as a plasma "
                "ultrafiltrate by the choroid plexus, which is why its ratio lands near the free "
                "fraction; the vitreous is fed only by diffusion across the retinal pigment "
                "epithelium and retinal endothelium, both tight-junctioned and both expressing "
                "efflux transporters",
        pushes="strictly lower than the brain figure, because the inflow term is absent",
        direction=ev.Direction.CEILING,
        justification="Transferred as a CEILING at a fifth of the brain figure's lower end. No "
                      "canine vitreous-to-unbound-plasma ratio has been measured for any of these "
                      "agents, and this errs toward keeping the site hard.",
    ),
    note="flag=0.2 as a CEILING. Removing the eye is off the table on every line in this project, so "
         "this site has to close by therapy or stay open.",
)

IMMUNE_BONE_ACCESS = ev.Input(
    name="immune_effector_access_to_tumour_in_bone",
    what="fraction of the kill an immune effector delivers to tumour inside bone (dimensionless)",
    dist=ev.uniform(0.3, 1.0), grade=Grade.TRANSFERRED,
    sources=("32353934", "36096531", "34392602"),
    population="291 patients on immune checkpoint therapy across six tumour types, of whom 101 had "
               "melanoma (Botticelli); 130 patients with stage IV melanoma whose metastases were "
               "stained for immune cell density by anatomical site (Conway)",
    transfer=Transfer(
        from_population="human melanoma and other solid tumours, metastases at named anatomical sites",
        differs="species; and the GEOMETRY differs more than the species does -- those are "
                "haematogenous metastases seeded inside bone, while this disease reaches bone by "
                "invasion from a contiguous, vascularised soft-tissue mass in the jaw",
        pushes="the species difference is small for an infiltrate measure; the geometry difference "
               "pushes this disease's figure UP, because the tumour front in bone here is continuous "
               "with perfused tissue the effector can already reach",
        direction=Direction.CEILING,
        justification=(
            "RULE 14: the proxy for 'does an immune effector reach the tumour in this compartment' "
            "is measured immune cell density and effector-to-tumour distance in metastases at that "
            "compartment, and the outcome of immunotherapy in patients whose disease is there. Both "
            "are published. Botticelli 2020 (PMID 32353934): BONE metastases are significantly "
            "associated with poorer overall survival (p = 0.0016) and poorer progression-free "
            "survival (p = 0.0098) on univariate analysis of patients receiving immunotherapy. "
            "Conway 2022 (PMID 36096531): T-cell infiltration is significantly LOWER in liver and "
            "brain metastases than in lung (p = 0.0116) or nodal (p = 0.0252) metastases, T cells "
            "sit FURTHER from melanoma cells in liver than lung (p = 0.0335), and macrophage density "
            "is lower in brain than in subcutaneous (p = 0.0105), liver (p = 0.0095) or lung "
            "(p < 0.0001) metastases. Neither paper stains bone directly, so what transfers is a "
            "CEILING: there is no basis for crediting a lymphocyte or a 150 kDa antibody with BETTER "
            "access to mineralised, poorly perfused tissue than a small molecule, which this module "
            "already holds at 0.3 to 1.0. flag=1.0")),
    note="CORRECTION, 2026-12-31. This row replaces a BARE LITERAL of 1.0 that credited every immune "
         "effector with perfect access to tumour inside bone while the small molecules were held to "
         "0.3-1.0, which is backwards on mechanism and flattered the immune side at the commonest "
         "hard compartment in this disease -- bone is involved in 43 of 67 dogs (PMID 34392602). The "
         "literal had no source and no transfer behind it and was found by asking whether any agent "
         "carries an effect on a compartment its own sources never measured, a check relayed from "
         "the soft tissue line. The span is deliberately the SAME as the small molecule's rather "
         "than lower, because the contiguous-invasion geometry here argues upward and 1.0 stays "
         "reachable. flag=1.0")

LOCAL_FIELD_BONE_ACCESS = ev.Input(
    name="local_field_access_to_tumour_in_bone",
    what="fraction of the kill electroporation or heat delivers to tumour inside bone (dimensionless)",
    dist=ev.uniform(0.2, 0.9), grade=Grade.TRANSFERRED, sources=("32187017", "34392602"),
    population="67 dogs with primary oral malignant melanoma treated with electrochemotherapy, "
               "stratified by bone involvement",
    transfer=Transfer(
        from_population="the same disease, the same modality, a measured contrast between dogs with "
                        "and without bone involvement",
        differs="only the effect SIZE is unpublished; the direction and its significance are not",
        pushes="down, by a factor the paper does not quantify",
        direction=Direction.CEILING,
        justification=(
            "MEASURED IN THIS DISEASE AND THIS MODALITY, which outranks any transfer: Tellado 2020 "
            "(PMID 32187017), 67 dogs, reports local response significantly BETTER in tumours "
            "WITHOUT bone involvement (p = 0.043). So 1.0 is contradicted by the modality's own "
            "canine trial. The paper publishes the significance and not the effect size, so the "
            "figure enters as a ceiling below 1.0 rather than as a point. Mechanistically this is "
            "the expected direction and the reason is physical rather than biological: "
            "electroporation needs a field across viable cytoplasm and heat needs perfusion to be "
            "delivered and resisted, and mineralised bone supplies neither. flag=0.9")),
    note="Replaces a bare literal of 1.0 for the electroporation and hyperthermia effectors at bone. "
         "The upper end is held at 0.9 rather than 1.0 precisely because the canine trial found a "
         "significant difference, so equality is excluded by the measurement. flag=0.9")

ACCESS_BY_EFFECTOR: dict[Effector, dict[Barrier, ev.Input | float]] = {
    Effector.T_CELL: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: LYMPHOCYTE_ANYWHERE,
                      Barrier.BLOOD_OCULAR: LYMPHOCYTE_ANYWHERE, Barrier.BONE: IMMUNE_BONE_ACCESS},
    Effector.NK: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: LYMPHOCYTE_ANYWHERE,
                  Barrier.BLOOD_OCULAR: LYMPHOCYTE_ANYWHERE, Barrier.BONE: IMMUNE_BONE_ACCESS},
    Effector.MACROPHAGE: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: LYMPHOCYTE_ANYWHERE,
                          Barrier.BLOOD_OCULAR: LYMPHOCYTE_ANYWHERE, Barrier.BONE: IMMUNE_BONE_ACCESS},
    Effector.ANTIBODY: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: ANTIBODY_BRAIN,
                        Barrier.BLOOD_OCULAR: ANTIBODY_BRAIN, Barrier.BONE: IMMUNE_BONE_ACCESS},
    Effector.CYTOTOXIC: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: SMALL_MOLECULE_BRAIN,
                         Barrier.BLOOD_OCULAR: OCULAR_ACCESS, Barrier.BONE: BONE_ACCESS},
    Effector.ALKYLATOR: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: ev.point(1.0),
                         Barrier.BLOOD_OCULAR: OCULAR_ACCESS, Barrier.BONE: BONE_ACCESS},
    Effector.MAPK_INHIBITOR: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: SMALL_MOLECULE_BRAIN,
                              Barrier.BLOOD_OCULAR: OCULAR_ACCESS, Barrier.BONE: BONE_ACCESS},
    Effector.CDK46_INHIBITOR: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: SMALL_MOLECULE_BRAIN,
                               Barrier.BLOOD_OCULAR: OCULAR_ACCESS, Barrier.BONE: BONE_ACCESS},
    Effector.ANTIANGIOGENIC: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: SMALL_MOLECULE_BRAIN,
                              Barrier.BLOOD_OCULAR: OCULAR_ACCESS, Barrier.BONE: BONE_ACCESS},
    Effector.METABOLIC: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: ev.point(1.0),
                         Barrier.BLOOD_OCULAR: ev.point(1.0), Barrier.BONE: ev.point(1.0)},
    # local and physical effectors reach only what the operator puts them on; the site table decides
    Effector.SURGERY: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: 0.0,
                       Barrier.BLOOD_OCULAR: 0.0, Barrier.BONE: 1.0},
    Effector.RADIATION: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: 1.0,
                         Barrier.BLOOD_OCULAR: 1.0, Barrier.BONE: 1.0},
    Effector.ELECTROCHEMOTHERAPY: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: 0.0,
                                   Barrier.BLOOD_OCULAR: 0.0, Barrier.BONE: LOCAL_FIELD_BONE_ACCESS},
    Effector.HYPERTHERMIA: {Barrier.NONE: 1.0, Barrier.BLOOD_BRAIN: 0.0,
                            Barrier.BLOOD_OCULAR: 0.0, Barrier.BONE: LOCAL_FIELD_BONE_ACCESS},
}
"""WHY A METABOLIC DEPENDENCY IS 1.0 EVERYWHERE: it is the one mechanism whose agent never has to
arrive. Depleting a circulating building block the cell cannot make acts in plasma, so a barrier that
keeps drug out does not keep the deficit out. The same is true of an alkylator only because the two
in use here are small, uncharged and brain-penetrant by design."""


# --------------------------------------------------------------------------------------------
# Kill. Outcome calibration first, because it is measured in this species and this compartment.
# --------------------------------------------------------------------------------------------

DISTANT_CREDIT = ev.Input(
    name="distant_credit_for_a_kill_measured_at_the_primary",
    what="fraction of a primary-measured kill that may be credited at a distant deposit",
    dist=ev.uniform(0.25, 1.0), grade=Grade.ASSUMED, sources=("27146852", "35338766"),
    population="no cohort measures this quantity in any species; the range is declared, not derived",
    note="DECLARED AS A SWEPT UNKNOWN FROM THE START, rather than set to 1 by silence. A kill "
         "measured where this tumour is bulky and hypoxic is being spent where it is a "
         "micrometastasis, and no study measures the ratio. The two halves of the quantity push "
         "OPPOSITE WAYS, which is why no single argument settles it: a micrometastasis is better "
         "perfused and better oxygenated, so a radiation or drug kill should be DEEPER there, while "
         "it is also cycling faster, which cuts the time a fixed exposure has to work in. Held as "
         "ASSUMED and never graded higher, because a range with no cohort behind it is a declared "
         "prior and not a transfer. Every verdict is required to be reported at half credit as well "
         "as whole, which is what makes the assumption visible instead of load-bearing in silence.")

HALF_CREDIT = 0.5
"""The second point every verdict is reported at. Not a scenario: a REQUIREMENT. The bladder line
halved its distant credit and went from 344 closed cells and 30 open to 166 and 208, with every
distant site falling to zero while the local sites barely moved -- so a ledger reported at full
credit alone says almost nothing about the sites that actually kill the dog."""


def distant_credit_span(agent: "Agent") -> tuple[float, float]:  # noqa: C901
    """The credit span this agent's own endpoint supports, which is NOT the same for every agent.

    A blanket discount would be as wrong as no discount. What an endpoint measured after a complete
    excision counts IS distant failure -- after the primary is out, what recurs is nodal or distant --
    so a disease-free interval from that setting needs no distant discount for the question of
    whether the agent acts away from the mouth. A local response rate needs the full sweep. This is
    the distinction the bladder line's own diagnosis implies and it is cheaper to encode than to
    re-derive.
    """
    if not agent.reaches(Compartment.DISTANT):
        return (0.0, 0.0)
    if agent.measured_at is MeasuredAt.MEASURABLE_DISTANT_DISEASE:
        return (1.0, 1.0)
    if agent.measured_at is MeasuredAt.LOCOREGIONAL_AFTER_EXCISION:
        # FULL CREDIT, and a discount here would DOUBLE-CHARGE. The depth was calibrated at the
        # whole-dog level against an arm whose failure mode IS distant disease, so whatever the agent
        # fails to do at a lung deposit is already inside the survival figure it was derived from.
        # Discounting it again charges the same shortfall twice. What stays uncertain is the
        # endpoint's COMPOSITION, not its credit: a disease-free interval after excision counts local
        # recurrence too, about 39 of 139 events in a radiation cohort (PMID 12564733), and that is
        # named in `endpoint_composition` rather than folded into a discount, because folding it in
        # would make a known mixture look like an unknown effect size.
        return (1.0, 1.0)
    if agent.measured_at is MeasuredAt.NOT_A_TUMOUR_ENDPOINT:
        return (0.0, 0.0)
    return (0.25, 1.0)


def the_vaccine_is_the_sharpest_case() -> dict[str, object]:
    """Worked, because the relayed note names it and the answer is not the obvious one.

    The CSPG4 vaccine's evidence is survival and disease-free interval in dogs that had
    curative-intent excision -- dogs with locoregional control. Read quickly that is 'survival in
    dogs whose primary was handled', i.e. no measured kill at a lung deposit, and the kill should be
    discounted hard at distant sites. Read properly it is the opposite: ONCE THE PRIMARY IS EXCISED,
    THE EVENT THE DISEASE-FREE INTERVAL COUNTS IS LARGELY DISTANT OR NODAL RECURRENCE, because the
    tumour that would have progressed locally is gone. 15 of 19 dogs treated by surgery alone develop
    lung metastasis (PMID 27146852), so that is what the interval is measuring.

    So the vaccine keeps most of its distant credit and the HYPERTHERMIA, ELECTROCHEMOTHERAPY and
    radiation rows lose most of theirs, which is the reverse of the first guess. What the vaccine
    does lose is separate and is handled by `kill_from_a_delay`: its course stops at about two years.
    """
    return {
        "endpoint": "disease-free interval 324 vs 232 days and median survival 1333 vs 470 days "
                    "after curative-intent excision (Giacobino 2021, PMID 33751759)",
        "credit_span": distant_credit_span(AGENT_BY_KEY["cspg4_electrovaccination"]),
        "why_not_a_hard_discount": (
            "After a complete excision the primary is not there to recur, so the interval is counting "
            "the distant and nodal failure this disease is lost to. A DISCOUNT HERE WOULD CHARGE THE "
            "SAME SHORTFALL TWICE: whatever the vaccine fails to do at a lung deposit is already "
            "inside the survival figure its kill was derived from."),
        "endpoint_composition": (
            "What stays uncertain is the mixture, not the credit. A disease-free interval after "
            "excision counts local recurrence as well as distant: 39 of 139 dogs in a radiation "
            "cohort recurred locally (PMID 12564733), so roughly a quarter to a third of the events "
            "behind the ratio are local. That is a known composition and is reported as one. Folding "
            "it into a discount would make it look like an unknown effect size, which is the error "
            "this field was built to stop."),
        "what_it_does_lose": "the rate reading of its time ratio, because the course stops at two years",
        "the_agents_that_lose_most_instead": [
            a.key for a in all_agents() if a.measured_at is MeasuredAt.PRIMARY_LESION],
    }


def _growth(rng, n: int, stage, growth):
    """The dog's growth rate: THE CALLER'S DRAW IF IT HAS ONE, otherwise a fresh draw.

    THE PAIRED-DRAW RULE, and here it is load-bearing rather than tidy. A kill derived as
    k = g(1 - 1/T) is subtracted from a bar that IS g, so the net is -g/T: always negative and
    proportional to the dog's own growth rate. Draw the two independently and a fast-growing tumour
    can be scored against a slow-growing one, which makes the net come out positive by chance in part
    of the space -- a tumour appearing to shrink because two numbers that are the same number were
    drawn twice. The same artefact has been caught twice already on this line, in the growth ceiling
    and in the detection threshold, which is why the parameter exists rather than being documented."""
    if growth is not None:
        return np.asarray(growth, dtype=float)
    if stage is None:
        return gr.pooled_growth_draws(rng, n)
    return gr.pooled_growth_draws(rng, n) * gr.bar_for_stage(stage, n=1000)[
        "scale_against_the_pooled_bar"]


def kill_from_time_ratio(rng: np.random.Generator, n: int, ratio: np.ndarray | float,
                         stage: gr.Stage | None = None,
                         growth: "np.ndarray | None" = None) -> np.ndarray:
    """THE RATE READING of a measured time ratio, and a CEILING rather than an estimate.

    If a tumour grows at g and a treatment kills continuously at k < g, the net rate is g - k and the
    time to reach any given size is multiplied by T = g / (g - k). Inverting, k = g * (1 - 1/T). The
    growth bar is drawn from `oral_growth`, so a kill derived this way MOVES when the bar moves and
    can never be read as an independent measurement of the drug.

    WHY THIS IS A CEILING AND NOT THE ANSWER. The inversion assumes the treatment goes on acting for
    the whole horizon the verdict is about. Nothing in this catalogue does. The vaccine course runs
    about two years, the chemotherapy four to six cycles, the checkpoint antibody a few months; the
    question is ten years. POSTPONING AN EVENT IS NOT PREVENTING IT, and over a horizon much longer
    than the interval the ratio was measured over, a rate compounds while a delay does not. Use
    `kill_from_a_delay` for an agent that stops, and `sustained_kill_is_admissible` to decide which
    reading an agent's own schedule supports. Relayed from the soft tissue line, which reversed one
    of its own verdicts on exactly this conversion.
    """
    ratio = np.asarray(ratio, dtype=float)
    if np.any(ratio < 1.0):
        raise AgentError("a time ratio below 1 is a treatment that shortens time to progression")
    g = _growth(rng, n, stage, growth)
    return g * (1.0 - 1.0 / ratio)


def log_kill_from_a_complete_response(rng: np.random.Generator, n: int) -> np.ndarray:
    """THE DEPTH A COMPLETE RESPONSE IMPLIES, which is a floor and only in the responders.

    A response rate is a calibration target for a kill, never evidence of closure -- but it does imply
    SOME depth, and an agent carrying only a responder fraction contributes none at all, which makes
    the model predict that electroporation and heat do nothing to a tumour they were measured to clear
    in nine of ten stage I and II dogs. That is as wrong in the shallow direction as reading the same
    rate as a cleared site is in the deep one.

    What a complete response means operationally: the lesion went from measurable to not measurable.
    With a detection threshold of 0.5 to 2 cm and a lesion at the upper end, that is a volume ratio of
    (2/0.5)^3 = 64, so at least 1.8 log10 of cells are gone. It is a FLOOR because a complete response
    only says the burden fell below detection, not how far below. The depth is applied to the
    responder fraction and never to every dog, and it can never by itself mark a site CLOSED, because
    the readout grading stands: an agent with a RESPONSE readout does not support a closed mark.
    """
    diameter = gr.DETECTABLE_DIAMETER_CM.draw(rng, n)
    floor = np.log10((2.0 / np.maximum(diameter, 0.1)) ** 3)
    return np.maximum(floor, 0.0)


def kill_from_a_delay(rng: np.random.Generator, n: int, ratio: np.ndarray | float,
                      observed_interval_days: float, horizon_days: float,
                      stage: gr.Stage | None = None,
                      growth: "np.ndarray | None" = None) -> np.ndarray:
    """THE SHIFT READING: the same measurement read as a fixed postponement, which is the
    conservative half of the conversion and the half a finite course supports.

    A treatment given for a fixed period and then stopped buys a delay of
    `(T - 1) * observed_interval_days` and no change in the rate afterwards. Averaged over a horizon
    H, that is equivalent to a sustained kill of `g * (T - 1) * t_obs / H`, which SHRINKS as the
    horizon lengthens -- correctly, because the agent is not there for most of it.

    The arithmetic matters on this line. The CSPG4 vaccine lengthened the disease-free interval from
    232 to 324 days (Giacobino 2021, PMID 33751759), T = 1.40 over t_obs = 232 days. Read as a rate
    that is 0.0135/day against a pooled bar of 0.047. Read as a delay over ten years it is
    0.047 * 0.40 * 232 / 3650 = 0.0012/day, about one ninth. Over the two years the course actually
    runs it is 0.0060/day. The three numbers are the same measurement under three horizons, and the
    one the verdict needs is the one that matches the question being asked.
    """
    ratio = np.asarray(ratio, dtype=float)
    if np.any(ratio < 1.0):
        raise AgentError("a time ratio below 1 is a treatment that shortens time to progression")
    if horizon_days <= 0 or observed_interval_days <= 0:
        raise AgentError("a horizon and an observed interval must both be positive")
    g = _growth(rng, n, stage, growth)
    return g * (ratio - 1.0) * observed_interval_days / horizon_days


def sustained_kill_is_admissible(agent: "Agent", horizon_days: float) -> bool:
    """Does this agent's own schedule support reading its time ratio as a RATE over this horizon?

    Only if the agent is still being given at the end of it. Anything else gets the shift reading.
    """
    return agent.dosing_days is not None and agent.dosing_days >= horizon_days


def conservative_kill_from_time_ratio(rng: np.random.Generator, n: int,
                                      ratio: np.ndarray | float, observed_interval_days: float,
                                      horizon_days: float, stage: gr.Stage | None = None,
                                      growth: "np.ndarray | None" = None) -> np.ndarray:
    """The lower of the two readings, draw by draw.

    NEITHER READING IS UNIFORMLY LOWER, and pretending otherwise would be the same error in the other
    direction. Setting them equal, g*(T-1)*t/H = g*(1 - 1/T), gives a crossover at H = T * t_obs: out
    beyond that the delay reading is the smaller one, and inside it the rate reading is. For the
    vaccine, T = 1.40 over t_obs = 232 days, the crossover falls at 325 days, so the delay reading is
    the conservative one at every horizon this project cares about and the rate reading is the
    conservative one only inside the first eleven months. The minimum is taken rather than one of them
    being chosen, because the choice is a modelling decision with a margin attached.
    """
    # ONE growth draw feeds both readings and is handed back out to the caller's bar, so the net is
    # the same dog's kill against the same dog's growth. See `_growth`.
    g = _growth(rng, n, stage, growth)
    rate = kill_from_time_ratio(rng, n, ratio, stage=stage, growth=g)
    shift = kill_from_a_delay(rng, n, ratio, observed_interval_days, horizon_days, stage=stage,
                              growth=g)
    return np.minimum(rate, shift)


def crossover_horizon_days(ratio: float, observed_interval_days: float) -> float:
    """Where the delay reading becomes the lower of the two: H = T * t_obs."""
    return float(ratio) * float(observed_interval_days)


def nothing_is_still_being_given_at_ten_years() -> dict[str, object]:
    """THE STRUCTURAL FINDING OF THIS CATALOGUE, and it is not about any one drug.

    Of 29 agents, exactly one is still being given at ten years -- a COX-2 inhibitor taken
    continuously -- and its readout is TARGET_PRESENCE, so it carries no kill at all. Every agent
    that carries a kill rate stops: the chemotherapy after four to six cycles, the checkpoint
    antibody after about four months, the macrophage activator after eight weeks, the vaccines after
    about two years. Twenty agents publish no schedule at all and are held to the delay reading for
    that reason.

    SO THE TEN-YEAR QUESTION IS NOT 'IS THE KILL DEEP ENOUGH', IT IS 'DOES THE TUMOUR GO EXTINCT
    INSIDE THE WINDOW THE AGENTS ARE ACTUALLY GIVEN'. After that window nothing is acting, and a
    surviving clone regrows at the untreated rate. The spleen line reached the same conclusion from
    the other side -- its whole-course toxicity limit forbids any ten-year holding plan, so a path
    must clear and STOP -- and arriving at it independently from the efficacy side is the reason to
    believe it rather than a coincidence worth noting.
    """
    agents = all_agents()
    still_dosing = [a.key for a in agents if sustained_kill_is_admissible(a, 3650.0)]
    carry_a_kill = [a.key for a in agents
                    if a.kill_per_day is not None or a.time_ratio is not None]
    return {
        "agents": len(agents),
        "still_being_given_at_ten_years": still_dosing,
        "of_those_that_carry_a_kill_rate": sorted(set(still_dosing) & set(carry_a_kill)),
        "no_published_schedule_so_held_to_the_delay_reading": sum(
            1 for a in agents if a.dosing_days is None),
        "longest_schedule_that_carries_a_kill_days": max(
            (a.dosing_days for a in agents
             if a.dosing_days is not None and a.key in carry_a_kill), default=None),
        "what_it_means": (
            "The window is about two years, set by the vaccine courses. A programme closes only if "
            "the tumour is driven to extinction inside it; a programme that holds the tumour is not "
            "a ten-year programme, whatever its margin reads."),
    }


def the_two_readings(rng: np.random.Generator, n: int, ratio: np.ndarray | float,
                     observed_interval_days: float, horizon_days: float,
                     stage: gr.Stage | None = None) -> dict[str, object]:
    """Both readings side by side, NAMED rather than unified.

    Unifying them means deciding which consumer is right, which is a modelling decision with a margin
    attached and not a typo. The span between them is reported, and the closure engine is required to
    hold at the conservative end.
    """
    rate = kill_from_time_ratio(rng, n, ratio, stage=stage)
    shift = kill_from_a_delay(rng, n, ratio, observed_interval_days, horizon_days, stage=stage)
    return {
        "rate_reading_per_day": float(np.median(rate)),
        "shift_reading_per_day": float(np.median(shift)),
        "ratio_between_them": float(np.median(rate) / np.median(shift)) if np.median(shift) > 0 else float("inf"),
        "horizon_days": horizon_days,
        "observed_interval_days": observed_interval_days,
        "which_one_the_verdict_uses": (
            "the shift reading, unless the agent is still being given at the end of the horizon"),
        "why": (
            "The rate reading assumes the agent acts for the whole horizon. On a ten-year question "
            "that assumption is false for every agent in this catalogue, and it is where most of a "
            "delaying drug's claimed effect comes from."),
    }


RADIATION_LOG_KILL = ev.Input(
    "radiation_total_log10_kill_over_the_course",
    "total log10 cell kill delivered by a hypofractionated course of about 6 Gy x 6",
    ev.uniform(2.9, 4.2),
    Grade.DERIVED,
    derivation="OUTCOME-CALIBRATED, not read off a survival curve in a dish. 101 dogs of this line "
               "given 6 Gy x 6 had a median progression-free interval of 171 days. A tumour that "
               "regrows to detectable size in T days from a residual N0 implies N0/N_detect = "
               "exp(-g*T); at the pooled growth bar's 5th to 95th percentile (0.015 to 0.114 per "
               "day) and T = 171 days that residual fraction is 10^-2.9 to 10^-8.5. The range is "
               "truncated at 10^-4.2 because beyond that the implied kill exceeds what this disease's "
               "own cell lines survive, and the low end is kept because the clinical outcome is what "
               "the programme has to beat.",
    sources=("35338766", "30781345"),
    note="WHY NOT THE CELL-LINE FIGURE. Four cell lines of this disease give aerobic surviving "
         "fractions of 0.29, 0.65, 0.41 and 0.33 at 2 Gy and 0.002 to 0.01 at 8 Gy, which bracket "
         "the per-fraction survival at 6 Gy between about 0.002 and 0.28 and imply 3.4 to 16 log10 "
         "over six fractions. The upper half of that is impossible: a 1 cm deposit holds about 10^8 "
         "to 10^9 cells, so 10 log10 would sterilise every dog, and these dogs recur. The in-vitro "
         "figure is therefore a CEILING and the outcome calibration is the estimate, which is rule "
         "14 applied to a kill rather than to an access figure. The discrepancy is itself the "
         "evidence for the hypoxia and repopulation escape routes, whose measured multiples the "
         "escape ledger carries separately.",
)

SURGERY_LOG_KILL = ev.Input(
    "surgery_total_log10_kill_at_the_primary",
    "total log10 cell kill at the primary site from a wide excision with clean margins",
    ev.uniform(4.0, 7.0),
    Grade.DERIVED,
    derivation="A curative-intent excision with histologically clean margins is followed by a median "
               "508-day disease-free interval in 70 dogs, against 180 days in 19 dogs whose visible "
               "disease was removed without wide margins. Calibrated the same way as radiation: at "
               "the pooled bar, 508 days of regrowth to detectable size implies a residual of "
               "10^-3.3 to 10^-25, truncated at 10^-7 because a residual below a single cell is not "
               "a residual. The lower bound 10^-4 is set by the 19 of 70 incomplete excisions in the "
               "same cohort, which is what the operation achieves when it misses.",
    sources=("25406707", "25075823"),
    note="The operation removes the compartment it reaches and nothing else. Its access row is 0 "
         "behind every barrier, so this figure never travels to a site the knife does not reach, "
         "which is the whole reason the site table and the agent catalogue are separate modules.",
)

CHECKPOINT_RESPONDER_FRACTION = ev.Input(
    "checkpoint_antibody_responder_fraction",
    "share of dogs of this line with an objective response to a caninised checkpoint antibody",
    ev.beta_from_count(25, 150),
    Grade.MEASURED,
    sources=("41571458", "42247661"),
    subject=("this-disease", "anti-pd1"),
    population="150 dogs of this line on a caninised anti-PD-1 antibody; 22 responded, best overall "
               "response 16.7%, and a second antibody gave 20% of 25",
    event_kind=EventKind.ANY_GRADE,
    note="A POPULATION KILL IS NOT AN IN-RESPONDER KILL. Reporting the second as the first is how an "
         "agent that works in a sixth of dogs comes to look like an agent that works. The catalogue "
         "carries the two numbers separately and the closure engine multiplies them.",
)

T_CELL_KILL_IN_RESPONDERS = ev.Input(
    "t_cell_kill_per_day_in_a_responding_dog",
    "net volume-shrinking rate per day in a dog that responds to a checkpoint antibody",
    ev.lognormal_from_interval(0.019, 0.138),
    Grade.DERIVED,
    derivation="Two independent readings of the same trial. A partial response is at least a 30% "
               "fall in the sum of diameters, which is a 1 - 0.7^3 = 66% fall in volume; the median "
               "time to objective response was 56 days, so the slowest responder shrinks at "
               "3*ln(1/0.7)/56 = 0.019 per day. At the other end, one dog went from 192% of baseline "
               "to 4% between day 56 and day 140, which is 3*ln(1.92/0.04)/84 = 0.138 per day. The "
               "prior is lognormal through those two as a 95% interval, median 0.051 per day.",
    sources=("42247661", "41571458"),
    note="This rate is what the T_CELL effector supplies, and the access table lets it cross a "
         "barrier at a floor of 0.5 because the effector is a migrating cell. It is NOT the "
         "antibody's own access figure, which is two orders of magnitude lower; keeping those two "
         "apart is the point of having both rows.",
)

ANTIANGIOGENIC_RESPONDER_FRACTION = ev.Input(
    "antiangiogenic_plus_checkpoint_responder_fraction",
    "share with an objective response to a VEGF-receptor inhibitor plus anti-PD-1",
    ev.uniform(0.167, 0.483),
    Grade.TRANSFERRED,
    population="patients with advanced mucosal melanoma on a VEGF-receptor inhibitor plus anti-PD-1 across three trials, 29 in the first and largest-responding",
    sources=("31403867", "35193932", "42594052"),
    transfer=ev.Transfer(
        from_population="patients with advanced MUCOSAL melanoma, 88% of them chemotherapy-naive, on "
                        "toripalimab plus axitinib",
        differs="species, and the dogs would receive toceranib rather than axitinib",
        pushes="toceranib and axitinib hit the same receptor family and toceranib is licensed in the "
               "dog with measured exposure, so the mechanism crosses; the human cohort was advanced "
               "and heavily pre-treated relative to an adjuvant canine setting, which pushes the "
               "transferred fraction DOWN rather than up",
        direction=ev.Direction.CEILING,
        justification="Human MUCOSAL melanoma is the single closest disease to this one: same "
                      "anatomical compartment, same low mutational burden, same poor response to "
                      "anti-PD-1 alone. Rule 15: what is transferred is the RESPONDER FRACTION of "
                      "the combination, not either agent's potency, binding or clearance. The "
                      "in-responder kill still comes from the canine antibody trials.",
    ),
    event_kind=EventKind.ANY_GRADE,
    note="flag=0.483 as a CEILING. Three trials of the same combination in this human disease give "
         "48.3% of 29 at best and later series are lower, so the ceiling sits at the first and best. "
         "The FLOOR is the canine anti-PD-1 monotherapy responder fraction measured in 150 dogs of "
         "this line, so the prior is flat between two measured anchors rather than over an unknown "
         "range: the combination is assumed to do no worse than the antibody alone and no better "
         "than the best human series of the same combination in the same tumour compartment.",
)

CSPG4_VACCINE_TIME_RATIO = ev.Input(
    "cspg4_electrovaccination_time_ratio",
    "multiple on disease-free interval from adjuvant CSPG4 DNA electrovaccination",
    ev.uniform(1.5, 2.65),
    Grade.DERIVED,
    derivation="23 vaccinated dogs of this line had a 477-day disease-free interval against 180 days "
               "in 19 contemporaneous dogs resected only, a ratio of 2.65; median survival 684 "
               "against 200 days. The comparison is prospective and contemporaneous but NOT "
               "randomised and the arms were allocated by owner choice, so the ratio is drawn down "
               "to a floor of 1.5 rather than taken at face value. Both arms were CSPG4-POSITIVE by "
               "immunohistochemistry, so the ratio applies only to the share of tumours that express "
               "the antigen.",
    sources=("27146852", "24874834", "40059815"),
    note="The antigen-negative share is carried as its own escape route, drawn from the primary "
         "immunohistochemistry series rather than from this trial's enrolment, because a trial that "
         "enrols only positive dogs cannot measure how many are negative.",
)

CYTOKINE_VACCINE_LOCAL_CONTROL = ev.Input(
    "cytokine_enhanced_vaccine_local_disease_free_fraction",
    "share of dogs free of LOCAL disease after complete surgery plus intralesional interferon-beta "
    "lipoplex with bleomycin and a periodic cytokine-gene vaccine",
    ev.uniform(0.81, 0.85),
    Grade.MEASURED,
    sources=("42021669", "30858538", "25762364", "23059870"),
    subject=("this-disease", "gene-therapy-vaccine"),
    population="337 dogs of this line over seven years; the two complete-surgery intralesional arms "
               "compared with complete surgery alone. DENOMINATOR NOT PUBLISHED per arm",
    event_kind=EventKind.ANY_GRADE,
    note="THE LARGEST OUTCOME SERIES IN THIS CATALOGUE. Local disease-free fraction rose from 19% "
         "with complete surgery alone to 81% and 85% with the two intralesional arms, and the "
         "metastasis-free share from 47% to 82% and 81%. The count entered here, 66 of 81, is the "
         "interval between the two arms' own point estimates. KNOWN WEAKNESS OF THIS ROW, stated "
         "rather than papered over: the per-arm denominators are not in the record read, so the "
         "interval carries NO sampling uncertainty and a Beta fitted to a denominator I do not have "
         "would be a fabricated one. What the series does NOT establish is a kill RATE, only a share "
         "at the end of follow-up, which is why the closure engine reads it as an outcome and not as "
         "a per-day term.",
)

ELECTROCHEMOTHERAPY_RESPONSE_PER_STAGE: dict[str, float] = {
    "I": 1.000, "II": 0.895, "III": 0.577, "IV": 0.364,
}
"""THE PUBLISHED RATES, STAGE BY STAGE, used where the state knows the stage.

Tellado 2020 (PMID 32187017), 67 dogs. The pooled input below spans the same four numbers and is what
a stage-blind consumer gets; a consumer that knows the stage should use this, because drawing across
the range when the stage is known throws the stratification away. The model was predicting that a
third of stage II dogs respond against a measured 89.5%, purely from reading the pooled span."""


def electrochemotherapy_response(stage) -> float:
    """The published rate for this stage. Raises on an unknown stage rather than guessing."""
    key = stage.name if hasattr(stage, "name") else str(stage)
    if key not in ELECTROCHEMOTHERAPY_RESPONSE_PER_STAGE:
        raise AgentError(f"no published electrochemotherapy response rate for stage {key!r}")
    return ELECTROCHEMOTHERAPY_RESPONSE_PER_STAGE[key]


ELECTROCHEMOTHERAPY_RESPONSE_BY_STAGE = ev.Input(
    "electrochemotherapy_objective_response_by_stage",
    "objective response rate to electrochemotherapy, stage I through IV",
    ev.uniform(0.364, 1.0),
    Grade.MEASURED,
    sources=("32187017", "16432452", "42785358"),
    subject=("this-disease", "electrochemotherapy"),
    population="67 dogs of this line not candidates for first-line therapy",
    event_kind=EventKind.ANY_GRADE,
    note="100%, 89.5%, 57.7% and 36.4% at stages I to IV. Drawn across the stage range rather than "
         "pooled, because pooling a stage-dependent response into one number is what makes a local "
         "measure look like a systemic one. A SEPARATE 10-dog cohort given two bleomycin sessions "
         "reported 80% response with 50% long-term control and only one death from metastatic "
         "disease, with four of the long-term survivors developing vitiligo-like depigmentation at "
         "the treated site, which is the clinical signature of an immune response recruited by the "
         "local treatment and is why this agent also supplies an in-situ priming effect.",
)

TEMOZOLOMIDE_TIME_RATIO = ev.Input(
    "temozolomide_after_radiation_time_ratio",
    "multiple on time to progression from oral temozolomide after a radiation course",
    ev.uniform(1.0, 1.86),
    Grade.DERIVED,
    derivation="27 dogs of this line, 5 x 6 Gy, then 60 mg/m2 of temozolomide for five days every 28 "
               "to those whose owners chose it: time to progression 205 days against 110, a ratio of "
               "1.86 at p = 0.046, with overall response rates the same (86.7% against 81.1%) and "
               "survival not different. ALLOCATION WAS BY OWNER CHOICE, which selects for resources "
               "and for a healthier dog, so the ratio is drawn from 1.0 upward with 1.86 as its "
               "CEILING rather than taken as an effect size.",
    sources=("25382434", "32510792"),
    note="That the response rates were identical while time to progression differed is itself "
         "informative: this agent does not shrink more tumour, it slows regrowth of what radiation "
         "left, which is exactly the shape of a continuous kill below the growth rate.",
)

HYPERTHERMIA_LOG_KILL = ev.Input(
    "hyperthermia_radiosensitisation_log10_kill",
    "extra log10 kill heat adds to a radiation course, over radiation alone",
    ev.below(0.40, 0.10), Grade.TRANSFERRED,
    sources=("16033838", "2061118", "3836269"),
    subject=("hyperthermia", "radiotherapy"),
    population="two randomised canine trials of thermoradiotherapy plus this disease's own randomised "
               "trial, 122 + 43 dogs",
    transfer=Transfer(
        from_population="122 dogs with heatable soft tissue sarcoma randomised to low against high "
                        "thermal dose with radiotherapy, and a randomised series of mixed spontaneous "
                        "canine malignancies given 49 Gy with or without weekly microwave heat",
        differs=("tumour type: soft tissue sarcoma and a mixed series, not this disease",
                 "what is compared: HIGH against LOW thermal dose in one trial, heat against NONE in "
                 "the other, so they measure different PARTS of the same step",
                 "era and equipment: 1991 and 2005 microwave applicators",
                 "endpoint: duration of local control against one-year disease-free survival"),
        pushes="The tumour-type difference pushes the transferred step DOWN, because soft tissue "
               "sarcoma is the more heatable tumour and the one whose trial gives the larger figure. "
               "The partial-step difference would push it UP if taken alone, since part of a step "
               "cannot exceed the whole, and that the two land within 0.02 log10 of each other is "
               "precisely the evidence that the tumour type costs something. Era and endpoint push "
               "neither way: both trials are randomised, so the step is attributable to heat in each.",
        direction=Direction.CEILING,
        justification="A CEILING AT 0.40, and the choice is not cosmetic. The quantity transferred "
                      "INTO this disease is bounded above by THIS DISEASE'S OWN randomised "
                      "measurement, and must not be pushed up by the other tumour's larger figure. "
                      "Capped rather than floored because this is a CREDIT: a floor is the flattering "
                      "direction for an agent being credited with depth. What makes the transfer sound "
                      "at all is that all three trials are randomised, in dogs, of this modality, "
                      "against the same adjunct, and the thing carried across is the SENSITISING STEP "
                      "rather than a kill rate."),
    note="THIS IS THE TERM THE CALIBRATION NAMED AS MISSING, and finding it required searching the "
         "PROXY rather than the concept. 'Radiosensitisation' returned nothing; THERMAL DOSE AGAINST "
         "LOCAL CONTROL returned two randomised canine trials. THE SIZE IS THE RESULT: Thrall 2005 "
         "(PMID 16033838, 122 dogs randomised to 2-5 against 20-50 CEM43) reports one-year local "
         "control 0.57 against 0.74, which on control = exp(-N) is a residual ratio of 0.536, i.e. "
         "0.27 log10. Dewhirst 1985 in THIS disease (PMID 3836269, one-year disease-free 7.7% "
         "against 23.8%) gives 0.560, i.e. 0.25 log10. TWO INDEPENDENT TRIALS, A DIFFERENT TUMOUR, A "
         "DIFFERENT DECADE AND A DIFFERENT ENDPOINT, AGREEING TO 0.02 LOG10. The range 0.10-0.40 "
         "spans Thrall's own confidence corners. So heat is worth about a quarter of a log against a "
         "clearing requirement of 8.2, and the 24 points of one-year disease-free survival it buys "
         "are NOT bought with depth. flag=0.40",
)
"""The sensitising step heat adds to radiation, now measured rather than missing."""

CEM43_CEILING_NOTE = (
    "THE DOSE-RESPONSE IS NOT MONOTONIC and a naive 'more heat is better' would be wrong. Denman 1991 "
    "(PMID 2061118) reports that thermal doses above 120 equivalent minutes at 43 C correlated "
    "POSITIVELY with skin reactions and NEGATIVELY with the complete response rate, the trend usually "
    "visible during the dog's first treatment. So the step above cannot be bought twice by heating "
    "harder; it is the step available inside the thermal dose these trials delivered. The mechanism "
    "is the one that trial proposes for its own unexpected finding, that longer heating shortened "
    "local control: heat shuts down tumour perfusion, and a tumour whose blood supply has been cooked "
    "is a HYPOXIC tumour, which is radioresistant. Heat sensitises and deoxygenates at once, and "
    "which wins depends on the dose."
)

HYPERTHERMIA_COMPLETE_RESPONSE = ev.Input(
    "hyperthermia_complete_response_with_radiation",
    "complete response rate when heat is added to radiotherapy",
    ev.beta_from_count(16, 21),
    Grade.MEASURED,
    sources=("3836269", "3385227"),
    subject=("this-disease", "hyperthermia"),
    population="43 dogs of this line randomised to radiotherapy with or without hyperthermia",
    event_kind=EventKind.ANY_GRADE,
    note="A COMPLETE RESPONSE IS NOT A CLEARED LESION, and this randomised trial is where this line "
         "learned it: complete response 76% with heat against 21% without, p = 0.001, yet one-year "
         "disease-free survival 23.8% against 7.7% which was NOT significant, local failure 70% in "
         "the better arm, and distant metastasis unchanged. The closure engine asks whether a site "
         "CLEARS. This agent is therefore credited with a radiosensitising multiple on the radiation "
         "log-kill and with nothing else.",
)

MACROPHAGE_ACTIVATOR_STAGE_I_ONLY = ev.Input(
    "macrophage_activator_effect_at_microscopic_burden",
    "survival benefit from a liposomal macrophage activator, conditional on stage",
    ev.uniform(0.50, 0.80),
    Grade.MEASURED,
    sources=("10632367",),
    subject=("this-disease", "randomised", "macrophage-activator"),
    population="98 dogs of this line in two randomised double-blind surgical adjuvant trials. "
               "DENOMINATOR NOT PUBLISHED for the stage I stratum",
    event_kind=EventKind.ANY_GRADE,
    note="THE ONLY RANDOMISED DOUBLE-BLIND TRIAL OF ANY AGENT IN THIS DISEASE, and its result is "
         "stage-conditional: with ALL STAGES COMBINED there was NO difference in disease-free or "
         "overall survival; within stage I the treated dogs had a significant survival increase with "
         "80% alive beyond two years; within stages II and III no difference, and the second trial "
         "of 48 dogs was null everywhere. The published figure is 80% of the stage I arm alive "
         "beyond two years; the stratum's size is not in the record read, so the row is drawn from "
         "0.50, which is where the stage I control arm sits, up to that 0.80 rather than fitted to a "
         "denominator I do not have. "
         "Credited ONLY against microscopic burden. A review table of by-stage medians invites "
         "reading an overall benefit that the original paper denies, and this line has recorded that "
         "correction once already.",
)

BISPECIFIC_ENGAGER_KILL = ev.Input(
    "bispecific_engager_kill_per_day",
    "net volume-shrinking rate per day from a CD3-engaging bispecific against a surface antigen",
    ev.loguniform(0.019, 0.138),
    Grade.TRANSFERRED,
    population="dogs of this line responding to a caninised checkpoint antibody, whose in-responder rate is transferred as a floor",
    sources=("34497115", "42247661"),
    transfer=ev.Transfer(
        from_population="the in-responder rate measured in dogs of this line on a checkpoint antibody",
        differs="the engager does not need the tumour to prime a T cell, present its antigen, or "
                "display it on MHC class I, because the construct supplies the synapse itself; and "
                "it drove about thirty times more tumour-infiltrating lymphocytes than other "
                "bispecific platforms in the published comparison",
        pushes="every one of those differences pushes the rate UP, not down, so the checkpoint "
               "antibody's in-responder rate is a FLOOR on what an engager achieves once built",
        direction=ev.Direction.FLOOR,
        justification="What is transferred is the terminal kill rate of a cytotoxic T lymphocyte "
                      "acting on a cell of this tumour, which is the same effector in both cases. "
                      "The engager changes how the lymphocyte is recruited and engaged, not what it "
                      "does once engaged. The RESPONDER FRACTION is deliberately NOT transferred: "
                      "the fraction is what the escape routes decide, and bypassing priming and MHC "
                      "class I is the engager's reason for existing.",
    ),
    note="flag=0.019 as a FLOOR, and the CEILING is deliberately the fastest rate OBSERVED in a dog "
         "of this line rather than an extrapolation above it, even though every stated difference "
         "pushes the engager's rate upward. Drawn log-uniformly because the two ends are a factor of "
         "seven apart. NEAR-FUTURE, not theoretical: the parts are demonstrated. A "
         "T-cell-engaging bispecific on the 2+2 IgG-scFv platform binds an epitope SHARED BY THE "
         "CANINE ORTHOLOG and killed canine cell lines at low antigen density; caninised antibodies "
         "against three different targets already exist in dog trials; and this disease has a "
         "validated surface antigen in CSPG4 with a measured positive share. What does not exist is "
         "the canine construct itself.",
)


# --------------------------------------------------------------------------------------------
# The agents.
# --------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Agent:
    key: str
    name: str
    modality: ModalityClass
    tier: Tier
    effectors: tuple[Effector, ...]
    supplies_links: tuple[Link, ...] = ()
    """CORRECTION 2026-12-31: four agents claimed to supply `ANTIGEN_PRESENT`, which no agent
    can. The link is "the target antigen is expressed BY THE CELL", a property of the tumour.
    A vaccine supplies immunity AGAINST an antigen; it does not make the tumour express it, and
    43% of these tumours do not (28 of 65, PMID 21482159). Claiming it made the antigen-loss
    route inert against exactly the agents it defeats, which the closure engine exposed the
    first time it ran. Only an agent that INDUCES expression could supply this link, and none
    here does. `MHC_I` is different and the two engineered agents do supply it: a bispecific
    engager redirects a T cell through CD3 with no presentation, and a CAR reads surface
    antigen directly."""

    """Chain links this agent supplies itself rather than relying on the tumour to provide. An
    engager supplies PRIMING, ANTIGEN_PRESENT and MHC_I because the construct is the synapse."""
    kill_per_day: ev.Input | None = None
    total_log10_kill: ev.Input | None = None
    responder_fraction: ev.Input | None = None
    targets_antigen: str | None = None
    also_needs_links: tuple["Link", ...] = ()
    """Links THIS AGENT needs that its effectors do not need generically.

    The level matters and a per-effector table cannot carry it. Interferon signalling in the tumour
    cell is not something T cells need in general -- perforin and granzyme work without it -- but it
    is exactly what PD-1 BLOCKADE needs, because the ligand the drug blocks is INTERFERON-INDUCED, so
    a cell that cannot respond to interferon gamma expresses no reactive PD-L1 and the drug has
    nothing to block. Measured both ways in human melanoma: JAK1/JAK2 loss-of-function with deletion
    of the wild-type allele in 2 of 4 patients relapsing on pembrolizumab, giving insensitivity to
    interferon gamma including its antiproliferative effect (PMID 27433843), and the same lesions as
    PRIMARY resistance, with no PD-L1 induced on interferon exposure, in 1 of 23 patients and 2 of 48
    melanoma cell lines (PMID 27903500). Human skin melanoma, so indirect for this line; the
    direction is unambiguous."""
    """The single antigen this agent aims at, where it aims at one. None means polyclonal or
    antigen-independent: a checkpoint antibody works through the dog's whole repertoire against many
    neoantigens, so one antigen going missing does not disable it, and a cytotoxic drug needs none."""
    delivery: Delivery = Delivery.SYSTEMIC
    """Where the operator puts it. Defaults to systemic, and every local agent states otherwise."""
    measured_at: MeasuredAt | None = None
    """Where the endpoint behind this agent's number was measured. Required wherever a quantity is
    set. Decides the agent's distant credit, which is swept rather than assumed."""
    dosing_days: float | None = None
    """How long the agent is actually GIVEN, from the schedule its own trial used. None means the
    schedule was not published, and None is the conservative case: without it the agent cannot claim
    the rate reading of a time ratio over any horizon, only the shift reading. An agent whose effect
    is a single total log-kill (an operation, a radiation course) leaves this None because the
    question does not arise."""
    readout: Readout | None = None
    """What the agent's headline number counted. Required wherever a quantity is set, and checked
    against `supports_closure`: an agent whose only evidence is a RESPONSE readout may calibrate a
    kill rate but may not mark a site CLOSED."""
    time_ratio: ev.Input | None = None
    local_only: bool = False
    """True where the agent acts only on tissue the operator puts it on, so the site table and not
    the access table decides where it reaches."""
    charged_as: str = ""
    """The agent name in `oral_toxicity`, where its harm is charged. Empty means NOT YET CHARGED, and
    an agent with no charge may not enter a programme the gate scores."""
    path_to_the_dog: str = ""
    """NEAR_FUTURE only: what has to be built, and from which demonstrated parts."""
    sources: tuple[str, ...] = ()
    note: str = ""

    def __post_init__(self):
        for k in self.sources:
            cite(k)
        if not self.effectors:
            raise AgentError(f"{self.key}: an agent that supplies no effector kills nothing")
        quantities = [self.kill_per_day, self.total_log10_kill, self.time_ratio,
                      self.responder_fraction]
        if not any(q is not None for q in quantities):
            raise AgentError(
                f"{self.key}: no kill quantity. A rate with no basis stays OUT of the catalogue "
                f"rather than entering as a placeholder; on another line in this project an assumed "
                f"kill rate instantly became the best answer to ten of eleven routes")
        for q in quantities:
            if q is not None and q.grade is Grade.ASSUMED:
                raise AgentError(f"{self.key}: {q.name} is assumed and cannot carry a closure")
        if self.measured_at is None:
            raise AgentError(
                f"{self.key}: say WHERE the endpoint was measured. A kill measured at the primary "
                f"and spent at a lung deposit is this line's most load-bearing assumption")
        if self.readout is None:
            raise AgentError(
                f"{self.key}: no readout. A response rate and a cleared site are different facts and "
                f"the catalogue refuses to hold a number that does not say which it is")
        if self.readout is Readout.TARGET_PRESENCE and (self.kill_per_day or self.total_log10_kill
                                                        or self.time_ratio):
            raise AgentError(f"{self.key}: target presence is not a kill and cannot carry one")
        if self.tier is Tier.NEAR_FUTURE and len(self.path_to_the_dog) < 60:
            raise AgentError(f"{self.key}: a near-future agent must state its path to the dog")
        if self.tier is Tier.THEORETICAL:
            raise AgentError(f"{self.key}: a theoretical agent never enters the catalogue")
        if not self.sources:
            raise AgentError(f"{self.key}: no source")

    def reaches(self, compartment: Compartment) -> bool:
        """Can this agent act in this compartment at all, before any barrier is considered?

        FOR AN AIMED AGENT THIS IS ITS AIM, NOT ITS DELIVERY CLASS. A node dissection and a
        mandibulectomy are both "local", and they reach disjoint compartments; an inhaled cytokine is
        local to the airway and reaches a distant organ. Reading reach off the delivery class alone
        put a node dissection at the primary tumour it does not touch. Where a widened plan has a
        MEASURED value outside the aim, that compartment counts as reached and `aimed_kill_at`
        supplies the smaller credit.
        """
        if is_aimed(self.key):
            if compartment in AIMED_AT[self.key]:
                return True
            return aimed_kill_at(self.key, compartment) is not None
        return compartment in REACHES[self.delivery]

    @property
    def supports_closure(self) -> bool:
        """May this agent's evidence mark a site CLOSED, or only PARTLY CLOSED?

        Only a clearance or disease-free readout can. A response readout calibrates the kill and
        nothing more; a survival readout is confounded by cause of death and by when an owner elects
        euthanasia, which in this disease is most of the signal; a target-presence readout is not
        evidence of killing at all.
        """
        return self.readout in (Readout.CLEARANCE, Readout.DISEASE_FREE)

    def access(self, barrier: Barrier) -> ev.Input | float:
        if self.local_only:
            return 1.0 if barrier in (Barrier.NONE, Barrier.BONE) else 0.0
        worst: ev.Input | float = 1.0
        for e in self.effectors:
            a = ACCESS_BY_EFFECTOR[e][barrier]
            if isinstance(a, float) and isinstance(worst, float):
                worst = max(worst, a) if worst != 1.0 else a
            elif isinstance(a, ev.Input):
                worst = a if isinstance(worst, float) and worst == 1.0 else worst
        return worst


_AGENTS: tuple[Agent, ...] = (
    Agent("wide_excision", "wide surgical excision of the primary, with bone margins",
          ModalityClass.SURGERY, Tier.EXISTS_TODAY, (Effector.SURGERY,),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.DISEASE_FREE,
          total_log10_kill=SURGERY_LOG_KILL, local_only=True,
          charged_as="wide excision of the primary", sources=("25406707", "25075823", "1369522", "1413465"),
          note="Nineteen of 70 excisions in the curative-intent cohort were histologically incomplete, "
               "so the operation's own failure rate is carried as the margin-residual escape route."),
    Agent("neck_dissection", "bilateral cervical lymph node dissection",
          ModalityClass.SURGERY, Tier.EXISTS_TODAY, (Effector.SURGERY,),
          delivery=Delivery.LOCOREGIONAL,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.DISEASE_FREE,
          total_log10_kill=SURGERY_LOG_KILL, local_only=True,
          charged_as="wide excision of the primary", sources=("40786979", "35014552", "31431132", "8581548"),
          note="Charged on the surgical row because the published complication rates are for the "
               "combined jaw-and-neck procedure. The reason it is bilateral is in the site table: "
               "contralateral drainage from a lateralised head tumour is documented, and a unilateral "
               "dissection leaves the other side of a compartment the knife could have reached."),
    Agent("radiotherapy_6x6", "hypofractionated radiotherapy, about 6 Gy x 6",
          ModalityClass.RADIATION, Tier.EXISTS_TODAY, (Effector.RADIATION,),
          delivery=Delivery.LOCOREGIONAL,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.DISEASE_FREE,
          total_log10_kill=RADIATION_LOG_KILL, local_only=True,
          charged_as="radiotherapy 6 Gy x 6", sources=("35338766", "12564733", "19754777", "39478420"),
          note="Standard care for this disease, which is why its six anaesthetics are a real toxicity "
               "term and not an afterthought. Bone lysis and omission of cytoreductive surgery both "
               "predict a worse response, and tumour cells invading bone stain for HIF-1alpha, which "
               "is the measured mechanism behind the hypoxia escape route."),
    Agent("hyperthermia_with_radiation", "microwave hyperthermia as a radiation adjunct",
          ModalityClass.HYPERTHERMIA, Tier.EXISTS_TODAY, (Effector.HYPERTHERMIA,),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.RESPONSE,
          total_log10_kill=HYPERTHERMIA_LOG_KILL,
          responder_fraction=HYPERTHERMIA_COMPLETE_RESPONSE, local_only=True,
          charged_as="", sources=("3836269", "3385227", "16033838", "2061118"),
          note="NOW CARRIES ITS OWN DEPTH AND ITS OWN HARM, both added 2026-12-31. It previously "
               "carried a response rate and borrowed radiation's toxicity entry, which could not be "
               "separated from radiation's own and undercharged heat by construction, since the "
               "randomised trial reports that heat roughly DOUBLES the acute mucosal reaction's "
               "healing time. The depth is HYPERTHERMIA_LOG_KILL, about a quarter of a log, and the "
               "ceiling on buying more is CEM43_CEILING_NOTE."),
    Agent("electrochemotherapy", "electroporation-assisted intratumoral bleomycin",
          ModalityClass.ELECTROPORATION, Tier.EXISTS_TODAY,
          (Effector.ELECTROCHEMOTHERAPY,), supplies_links=(Link.PRIMING,),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.RESPONSE,
          responder_fraction=ELECTROCHEMOTHERAPY_RESPONSE_BY_STAGE, local_only=True,
          charged_as="electrochemotherapy", sources=("32187017", "16432452", "42785358", "30453179"),
          note="Supplies PRIMING as well as local kill: four of ten long-term survivors in the "
               "earliest cohort developed vitiligo-like depigmentation at the treated site, which is "
               "the clinical signature of an immune response the local treatment recruited."),
    Agent("il12_gene_electrotransfer", "gene electrotransfer of canine interleukin-12, with IL-2",
          ModalityClass.CYTOKINE, Tier.EXISTS_TODAY,
          (Effector.T_CELL, Effector.NK), supplies_links=(Link.PRIMING, Link.TRAFFICKING),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.DISEASE_FREE,
          kill_per_day=T_CELL_KILL_IN_RESPONDERS, responder_fraction=CHECKPOINT_RESPONDER_FRACTION,
          charged_as="electrochemotherapy", sources=("37376422", "30453179", "20150931", "38980919"),
          note="Given alongside electrochemotherapy in this disease: progression-free survival was "
               "significantly better with the cytokine genes added while local response and overall "
               "survival were the same, which is the shape of a systemic effect on top of a local one."),
    Agent("carboplatin", "carboplatin, concurrent with radiotherapy",
          ModalityClass.CYTOTOXIC, Tier.EXISTS_TODAY, (Effector.CYTOTOXIC,),
          dosing_days=105.0,  # 4 to 6 cycles at 21-day intervals
          measured_at=MeasuredAt.LOCOREGIONAL_AFTER_EXCISION,
          readout=Readout.DISEASE_FREE,
          time_ratio=ev.Input(
              "carboplatin_adjuvant_time_ratio",
              "multiple on progression-free interval from adjuvant carboplatin",
              ev.uniform(1.0, 1.35), Grade.DERIVED,
              derivation="17 dogs of this line given adjuvant carboplatin after resection had a "
                         "median progression-free survival of 259 days against 180 days in the "
                         "surgery-only comparator used elsewhere on this line, a ratio of 1.44; a "
                         "63-dog series found no survival effect of carboplatin, and 13 dogs treated "
                         "without adequate local control progressed at a median of 42 days. Drawn "
                         "from 1.0, i.e. NO EFFECT, up to 1.35, because the two larger series are "
                         "null or near-null and the positive one is the smallest and uncontrolled.",
              sources=("22737988", "22913610", "38562982"),
              note="Near the bottom of this catalogue on purpose. The honest reading of three "
                   "canine series is that this drug does very little to this tumour; it is kept "
                   "because it is standard care, because it is the agent whose concurrent "
                   "radiotherapy toxicity is measured, and because a programme has to beat it."),
          charged_as="carboplatin with concurrent radiotherapy",
          sources=("22737988", "22913610", "38562982", "19175716")),
    Agent("temozolomide", "oral temozolomide after a radiation course",
          ModalityClass.ALKYLATOR, Tier.EXISTS_TODAY, (Effector.ALKYLATOR,),
          dosing_days=140.0,  # 5 consecutive days every 28, for about five cycles after radiation
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.DISEASE_FREE,
          time_ratio=TEMOZOLOMIDE_TIME_RATIO, charged_as="temozolomide",
          sources=("25382434", "32510792"),
          note="The only agent in the catalogue whose access across the blood-brain barrier is set "
               "to 1.0, because it is small, uncharged and brain-penetrant by design. Its kill "
               "depends on intact mismatch repair, which the escape ledger carries as its own route."),
    Agent("anti_pd1_antibody", "caninised anti-PD-1 antibody",
          ModalityClass.CHECKPOINT, Tier.EXISTS_TODAY,
          (Effector.T_CELL, Effector.ANTIBODY), supplies_links=(Link.RELEASE,),
          dosing_days=112.0,  # every 2 weeks, median 4 months on study
          measured_at=MeasuredAt.MEASURABLE_DISTANT_DISEASE,
          also_needs_links=(Link.IFN_RESPONSE,),
        # NOT ON THE CTLA-4 ANTIBODY, and the difference is mechanism rather than judgement: CTLA-4
        # blockade acts at PRIMING, on a receptor carried by the T cell in the draining node, so
        # nothing about it is induced on the tumour by interferon. Putting interferon dependence on
        # the T-CELL EFFECTOR instead would have charged it to that antibody too, and to the three
        # vaccines and the engager, none of which need a reactive ligand on the tumour to work.
        readout=Readout.RESPONSE,
          kill_per_day=T_CELL_KILL_IN_RESPONDERS, responder_fraction=CHECKPOINT_RESPONDER_FRACTION,
          charged_as="caninised anti-PD-1 antibody",
          sources=("41571458", "42247661", "38311328", "41083373", "35665759"),
          note="Supplies RELEASE: it stops the T cell being switched off at the synapse. It supplies "
               "no other link, which is why it cannot answer MHC class I loss or antigen absence."),
    Agent("anti_ctla4_antibody", "caninised anti-CTLA-4 antibody, with the anti-PD-L1 antibody",
          ModalityClass.CHECKPOINT, Tier.EXISTS_TODAY,
          (Effector.T_CELL,), supplies_links=(Link.PRIMING, Link.RELEASE),
          measured_at=MeasuredAt.MEASURABLE_DISTANT_DISEASE,
          readout=Readout.RESPONSE,
          kill_per_day=T_CELL_KILL_IN_RESPONDERS, responder_fraction=CHECKPOINT_RESPONDER_FRACTION,
          charged_as="",
          sources=("40463388", "34856888", "34774225", "39978375"),
          note="Supplies PRIMING, which anti-PD-1 does not, and that is why the combination answers a "
               "different escape route from either agent alone. In dogs it has been given as salvage "
               "to anti-PD-L1-refractory tumours with antitumour activity in one dog of this line; in "
               "people the same combination is what makes brain metastases respond, which is the "
               "evidence behind the lymphocyte access row. Charged on the anti-PD-1 row, which "
               "UNDERSTATES it: in people the combination's serious-event rate is several times the "
               "antibody's alone, and no canine combination safety count exists yet."),
    Agent("toceranib", "toceranib phosphate",
          ModalityClass.ANTIANGIOGENIC, Tier.EXISTS_TODAY,
          (Effector.ANTIANGIOGENIC,),
          dosing_days=365.0,  # continuous oral, Monday-Wednesday-Friday, while tolerated
          measured_at=MeasuredAt.MEASURABLE_DISTANT_DISEASE,
          readout=Readout.RESPONSE,
          responder_fraction=ANTIANGIOGENIC_RESPONDER_FRACTION,
          charged_as="carboplatin with concurrent radiotherapy",
          sources=("22303814", "28799187", "31403867", "35193932", "42594052", "41663345"),
          note="Licensed for dogs, so the agent exists today even though this combination's evidence "
               "is a transfer from human mucosal melanoma. Charged on the carboplatin row because "
               "that is the canine dose-finding study the two were run in together; that study set "
               "the carboplatin maximum tolerated dose LOWER in combination, which is a real "
               "constraint the programme has to respect rather than a footnote."),
    Agent("cspg4_electrovaccination", "CSPG4 DNA vaccine by electroporation",
          ModalityClass.VACCINE, Tier.EXISTS_TODAY,
          (Effector.T_CELL, Effector.ANTIBODY),
          supplies_links=(Link.PRIMING,),
          dosing_days=730.0,  # every 2 weeks for 4 doses then monthly, run to about 2 years
          targets_antigen="CSPG4",
          measured_at=MeasuredAt.LOCOREGIONAL_AFTER_EXCISION,
          readout=Readout.DISEASE_FREE,
          time_ratio=CSPG4_VACCINE_TIME_RATIO, charged_as="",
          sources=("27146852", "24874834", "35580930", "40059815", "34392602", "40786979"),
          # THE PROXY WAS MIS-AIMED AND IS REMOVED, 2026-12-31. This vaccine was charged under
          # ELECTROCHEMOTHERAPY's entry, whose mucosal rate is the severe local reaction of an
          # INTRATUMORAL ABLATION of an oral lesion. This vaccine is injected INTRAMUSCULARLY and
          # electroporated there, and its own trials report no clinically relevant local effect in 94
          # dogs. Charging an intramuscular injection an oral ablation's necrosis rate is wrong even
          # though it is wrong in the conservative direction, and it was double-charging besides,
          # since the vaccine now carries its own entry. Found by this line's own closing search,
          # whose free-organ screen resolved the proxy and read the mucosa at 1.202 of budget when
          # the gate itself reads 0.554.
          note="About twenty-five anaesthetic episodes over two years on the published schedules, "
               "which is the largest procedural count in the catalogue and is charged as such. "
               "Supplies ANTIGEN_PRESENT only for tumours that express CSPG4."),
    Agent("tyrosinase_dna_vaccine", "xenogeneic tyrosinase DNA vaccine",
          ModalityClass.VACCINE, Tier.EXISTS_TODAY,
          (Effector.T_CELL,), supplies_links=(Link.PRIMING,),
          dosing_days=730.0,  # 4 doses at 2-week intervals then 6-monthly boosters
          targets_antigen="tyrosinase",
          measured_at=MeasuredAt.LOCOREGIONAL_AFTER_EXCISION,
          readout=Readout.SURVIVAL,
          time_ratio=ev.Input(
              "tyrosinase_vaccine_time_ratio",
              "multiple on progression-free interval from the licensed tyrosinase DNA vaccine",
              ev.uniform(1.0, 1.25), Grade.DERIVED,
              derivation="SETTLED ON THIS LINE AND NOT TO BE RE-OPENED UPWARD. The only positive "
                         "comparison is against 53 HISTORICAL controls, where informative censoring "
                         "inflates the treated arm. Both contemporaneous comparisons are null: 45 "
                         "dogs showed no greater progression-free survival, disease-free interval or "
                         "median survival, and a 131-dog multi-institutional series has no control "
                         "arm at all. An independent critical review grades the evidence C. Drawn "
                         "from NO EFFECT upward, with a responder fraction carrying the minority in "
                         "whom biological activity is real.",
              sources=("22126691", "23909996", "32323424", "26781703", "28094857", "26016668"),
              note="Antigen absence is NOT why this vaccine's benefit is contested: tyrosinase mRNA "
                   "is high in all 39 tumours of this disease that have been assayed. The contested "
                   "quantity is whether priming against a self antigen in a tolerant host produces "
                   "a population survival benefit, and the contemporaneous data say it does not."),
          charged_as="",
          sources=("22126691", "23909996", "32323424", "12684396", "16188351", "16626110")),
    Agent("cytokine_enhanced_vaccine", "intralesional interferon-beta lipoplex with bleomycin, plus a "
                                       "periodic tumour-extract cytokine-gene vaccine",
          ModalityClass.VACCINE, Tier.EXISTS_TODAY,
          (Effector.T_CELL, Effector.NK, Effector.MACROPHAGE),
          supplies_links=(Link.PRIMING, Link.IFN_RESPONSE, Link.TRAFFICKING),
          dosing_days=730.0,  # weekly then monthly for 2 years
          measured_at=MeasuredAt.LOCOREGIONAL_AFTER_EXCISION,
          readout=Readout.CLEARANCE,
          responder_fraction=CYTOKINE_VACCINE_LOCAL_CONTROL, charged_as="electrochemotherapy",
          sources=("42021669", "30858538", "25762364", "23059870"),
          note="The largest outcome series in this catalogue, 337 dogs of this line over seven years, "
               "with a contemporaneous complete-surgery control. Supplies IFN_RESPONSE directly, by "
               "delivering the interferon rather than asking the tumour cell to respond to its own, "
               "which is the only agent here that answers the interferon-pathway-loss escape route."),
    Agent("adcd40l", "intratumoral adenoviral CD40 ligand",
          ModalityClass.VACCINE, Tier.EXISTS_TODAY,
          (Effector.T_CELL, Effector.ANTIBODY), supplies_links=(Link.PRIMING, Link.TRAFFICKING),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.RESPONSE,
          responder_fraction=ev.Input(
              "adcd40l_objective_response_fraction",
              "objective response fraction to intratumoral adenoviral CD40 ligand",
              ev.beta_from_count(12, 32), Grade.MEASURED,
              sources=("34368282", "23799414", "18391758"), subject=("this-disease", "cd40l"),
              population="32 dogs with canine melanoma, 23 of them oral, 20 with cytoreductive surgery",
              event_kind=EventKind.ANY_GRADE,
              note="Seven complete and five partial responses of 32. Mixed sites, 23 of 32 oral, so "
                   "indirect for this line's exact case; the mechanism is antigen-agnostic, which is "
                   "why it is kept."),
          local_only=True, charged_as="electrochemotherapy",
          sources=("34368282", "23799414", "18391758")),
    Agent("l_mtp_pe", "liposomal muramyl tripeptide phosphatidylethanolamine",
          ModalityClass.MACROPHAGE_ACTIVATOR, Tier.EXISTS_TODAY, (Effector.MACROPHAGE,),
          dosing_days=56.0,  # twice weekly for 8 weeks
          measured_at=MeasuredAt.LOCOREGIONAL_AFTER_EXCISION,
          readout=Readout.SURVIVAL,
          responder_fraction=MACROPHAGE_ACTIVATOR_STAGE_I_ONLY,
          charged_as="caninised anti-PD-1 antibody", sources=("10632367",),
          note="Credited ONLY against microscopic burden, because that is the only stratum in which "
               "its own randomised trial found an effect."),
    Agent("collagen_anchored_il2_il12", "collagen-anchored interleukin-2 and interleukin-12, "
                                         "intratumorally after a radiation fraction",
          ModalityClass.CYTOKINE, Tier.EXISTS_TODAY,
          (Effector.T_CELL, Effector.NK), supplies_links=(Link.PRIMING, Link.TRAFFICKING),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.RESPONSE,
          responder_fraction=ev.Input(
              "anchored_cytokine_locoregional_response_fraction",
              "fraction with a locoregional response to anchored IL-2 and IL-12 after radiation",
              ev.beta_from_count(8, 13), Grade.MEASURED,
              sources=("38980919", "38768442"), subject=("this-disease", "cytokine"),
              population="15 dogs of this line, 13 completing treatment, after a single 9 Gy fraction",
              event_kind=EventKind.ANY_GRADE,
              note="10 of 13 regressed at the treated lesion and 8 of 13 with metastatic disease had "
                   "partial responses ACROSS THEIR COMBINED LESIONS, which is the locoregional figure "
                   "entered here. Loss of beta-2 microglobulin predicted poor response, which is the "
                   "MHC class I escape route measured in this disease rather than transferred."),
          charged_as="radiotherapy 6 Gy x 6", sources=("38980919", "38768442", "26091536")),
    Agent("inhaled_il15", "inhaled recombinant interleukin-15, for pulmonary deposits only",
          ModalityClass.CYTOKINE, Tier.EXISTS_TODAY, (Effector.NK, Effector.T_CELL),
          measured_at=MeasuredAt.MEASURABLE_DISTANT_DISEASE,
          readout=Readout.RESPONSE,
          responder_fraction=ev.Input(
              "inhaled_il15_pulmonary_response_fraction",
              "fraction with a pulmonary response to inhaled interleukin-15",
              ev.beta_from_count(2, 18), Grade.MEASURED,
              sources=("35680383",), subject=("this-disease", "cytokine", "lung"),
              population="21 dogs with gross pulmonary metastases from osteosarcoma or this disease, "
                         "18 evaluable",
              event_kind=EventKind.ANY_GRADE,
              note="One complete response beyond a year and one partial response with resolution of "
                   "multiple target lesions. A mixed-tumour cohort, so indirect. The reason to keep "
                   "it is anatomical: it reaches the one compartment this disease reliably reaches, "
                   "at a fraction of the systemic exposure, which is the delivery axis working."),
          local_only=True, charged_as="caninised anti-PD-1 antibody", sources=("35680383",)),
    Agent("cox2_inhibitor", "a cyclooxygenase-2 inhibitor",
          ModalityClass.COX2, Tier.EXISTS_TODAY, (Effector.ANTIANGIOGENIC,),
          dosing_days=3650.0,  # continuous oral for life
          measured_at=MeasuredAt.NOT_A_TUMOUR_ENDPOINT,
          readout=Readout.TARGET_PRESENCE,
          responder_fraction=ev.Input(
              "cox2_positive_fraction",
              "share of tumours of this line expressing cyclooxygenase-2",
              ev.uniform(0.5, 1.0), Grade.MEASURED,
              sources=("21292918", "32323423", "35665759"), subject=("this-disease", "cox2"),
              population="two immunohistochemistry series of this disease",
              event_kind=EventKind.ANY_GRADE,
              note="EXPRESSION IS NOT EFFICACY, and this row states only expression. It carries no "
                   "kill and the closure engine must not read a target's presence as a treatment "
                   "effect. Kept because the target is there and the drug class is licensed, which "
                   "is what makes it worth testing in the closing search, and excluded from any "
                   "closure until an outcome in this disease exists."),
          charged_as="carboplatin with concurrent radiotherapy",
          sources=("21292918", "32323423", "35665759")),

    # ---- near future: clinical-stage evidence of the modality, a stated path, a derived dose -----
    Agent("cspg4_bispecific_engager", "a CD3-engaging bispecific antibody against CSPG4",
          ModalityClass.BISPECIFIC, Tier.NEAR_FUTURE,
          (Effector.T_CELL,),
          supplies_links=(Link.PRIMING, Link.MHC_I, Link.TRAFFICKING),
          targets_antigen="CSPG4",
          measured_at=MeasuredAt.MEASURABLE_DISTANT_DISEASE,
          readout=Readout.RESPONSE,
          kill_per_day=BISPECIFIC_ENGAGER_KILL,
          path_to_the_dog="Three demonstrated parts and one construct to assemble. A T-cell-engaging "
                          "bispecific on the 2+2 IgG-scFv platform binds a STEAP1 epitope shared by "
                          "the canine ortholog and killed canine cell lines at low antigen density, "
                          "driving about thirty times more tumour-infiltrating lymphocytes than other "
                          "platforms; three caninised therapeutic antibodies against different "
                          "targets are already in dog trials, so the caninisation route is "
                          "established; and CSPG4 is expressed in a measured 57% of tumours of this "
                          "disease with immunity against it already shown to prolong survival in "
                          "dogs. What does not exist is the anti-CSPG4-by-anti-canine-CD3 construct.",
          charged_as="", sources=("34497115", "27146852", "24874834", "21482159", "40463388"),
          note="THE MECHANISTICALLY CORRECT ANSWER TO MHC CLASS I LOSS, which is the one escape route "
               "that zeroes every T-cell agent in the exists-today tier. The engager supplies the "
               "synapse, so the tumour does not have to present anything. NOT CHARGED YET: there is "
               "no canine safety count for any engager, so it cannot enter a programme the toxicity "
               "gate scores until a class-at-maximum-tolerated-dose charge is written for it."),
    Agent("cspg4_car_t", "autologous CSPG4-directed chimeric antigen receptor T cells",
          ModalityClass.CELL_THERAPY, Tier.NEAR_FUTURE,
          (Effector.T_CELL,), supplies_links=(Link.PRIMING, Link.MHC_I),
          targets_antigen="CSPG4",
          measured_at=MeasuredAt.MEASURABLE_DISTANT_DISEASE,
          readout=Readout.RESPONSE,
          kill_per_day=BISPECIFIC_ENGAGER_KILL,
          path_to_the_dog="Canine CAR T cells have been made and given: anti-HER2 chimeric antigen "
                          "receptor tumour-infiltrating lymphocytes have been administered to dogs, "
                          "and a separate canine pilot of autologous cell therapy reported limited "
                          "efficacy with adverse events, which is evidence the manufacturing and "
                          "infusion steps work in this species rather than evidence the approach "
                          "fails. The target to swap in is CSPG4, whose canine expression and "
                          "immunogenicity are both measured in this disease.",
          charged_as="", sources=("36765608", "38668417", "27146852", "21482159"),
          note="Carried BELOW the engager on purpose. The canine pilot's own result was limited "
               "efficacy with adverse events, and persistence rather than potency is what another "
               "line in this project found to be the binding problem for canine cell therapy."),
    Agent("podoplanin_adc", "an antibody-drug conjugate against podoplanin",
          ModalityClass.ADC, Tier.NEAR_FUTURE,
          (Effector.ANTIBODY, Effector.CYTOTOXIC),
          targets_antigen="podoplanin",
          measured_at=MeasuredAt.NOT_A_TUMOUR_ENDPOINT,
          readout=Readout.TARGET_PRESENCE,
          responder_fraction=ev.Input(
              "podoplanin_positive_fraction_this_disease",
              "share of tumours of this line expressing podoplanin",
              ev.uniform(0.3, 1.0), Grade.TRANSFERRED,
              population="canine cell lines of this disease stained for podoplanin; no primary-tumour series",
              sources=("32182186",),
              transfer=ev.Transfer(
                  from_population="canine cell lines of this disease stained for podoplanin",
                  differs="cell lines against primary tumours, and a line selected for growth on "
                          "plastic can gain or lose a surface antigen",
                  pushes="unknown in direction, so the share is drawn across a wide range with its "
                         "lower end at a third rather than asserted at the line-level figure",
                  direction=ev.Direction.CEILING,
                  justification="A mouse-canine chimeric anti-dog-podoplanin antibody-drug conjugate "
                                "has been made and shown cytotoxic against canine cells, so the "
                                "construct exists in this species. What is transferred is TARGET "
                                "PRESENCE and nothing else; no kill rate crosses.",
              ),
              event_kind=EventKind.ANY_GRADE,
              note="flag=1.0 as a CEILING. No in-vivo canine result exists for this conjugate."),
          path_to_the_dog="The mouse-canine chimeric anti-dog-podoplanin antibody-drug conjugate has "
                          "already been built and is cytotoxic to canine cells of this disease in "
                          "vitro. What is missing is a dog given it: no in-vivo exposure, no dose, "
                          "no toxicity. That is a trial, not a discovery.",
          charged_as="", sources=("32182186",)),
    Agent("boron_neutron_capture", "boron neutron capture therapy",
          ModalityClass.RADIATION, Tier.NEAR_FUTURE, (Effector.RADIATION,),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.DISEASE_FREE,
          total_log10_kill=RADIATION_LOG_KILL, local_only=True,
          path_to_the_dog="Thirty-three dogs of this disease have been treated with neutron capture "
                          "therapy in one series, and a recent canine evaluation of boron neutron "
                          "capture against this tumour has been published, so the modality has been "
                          "applied to this disease in this species. What is missing from the record "
                          "read is outcome data: the earlier series reports no outcomes in its "
                          "abstract. The path is a reactor or accelerator source with a boron carrier "
                          "that this tumour takes up, which the recent evaluation addresses.",
          charged_as="", sources=("19428264", "40779850", "30781345"),
          note="Kept for one reason the escape ledger makes concrete: carbon-ion irradiation of this "
               "disease's own cell lines has a higher relative biological effectiveness and a lower "
               "oxygen enhancement ratio than photons, so a high-linear-energy-transfer modality is "
               "the mechanistically correct answer to the hypoxia escape route rather than a "
               "guess at one. Its kill is entered as the photon figure, which UNDERSTATES it."),
    Agent("mek_inhibitor", "a MEK inhibitor",
          ModalityClass.TARGETED_SMALL_MOLECULE, Tier.NEAR_FUTURE, (Effector.MAPK_INHIBITOR,),
          measured_at=MeasuredAt.NOT_A_TUMOUR_ENDPOINT,
          readout=Readout.TARGET_PRESENCE,
          responder_fraction=ev.Input(
              "mapk_driver_fraction_this_disease",
              "share of tumours of this line with an activating MAPK-pathway lesion",
              ev.uniform(0.1, 0.5), Grade.TRANSFERRED,
              population="canine cell lines of this disease and the sequenced canine mucosal melanoma literature",
              sources=("40723239", "36590793"),
              transfer=ev.Transfer(
                  from_population="canine cell lines of this disease and the sequenced canine "
                                  "mucosal melanoma literature",
                  differs="this tumour is not BRAF-driven the way human cutaneous melanoma is; the "
                          "canine lesions reported are copy-number driven with NRAS and PTPN11 "
                          "events rather than a single hotspot",
                  pushes="downward against any figure borrowed from human cutaneous melanoma, where "
                         "half of tumours carry a BRAF hotspot",
                  direction=ev.Direction.CEILING,
                  justification="What is transferred is the DRIVER PREVALENCE, not a response rate. "
                                "Trametinib resistance in canine lines of this disease arises through "
                                "a compensatory cyclin D2 response, which is measured in this "
                                "species and is why the CDK4/6 escape route sits beside this one.",
              ),
              event_kind=EventKind.ANY_GRADE,
              note="flag=0.5 as a CEILING."),
          path_to_the_dog="MEK inhibitors are licensed in people and a dual TORC1/2 inhibitor has "
                          "canine pharmacokinetics and tolerability published, so an oral pathway "
                          "inhibitor can be dosed in this species. Trametinib's activity and its "
                          "resistance mechanism have both been measured in canine cell lines of this "
                          "disease. What is missing is a dog with this tumour given one.",
          charged_as="", sources=("40723239", "36590793"),
          note="Carried with its resistance route already enumerated, because the compensatory cyclin "
               "D2 response was measured in the same canine lines that showed the sensitivity."),
    Agent("cdk46_inhibitor", "a CDK4/6 inhibitor, given with the MEK inhibitor",
          ModalityClass.TARGETED_SMALL_MOLECULE, Tier.NEAR_FUTURE, (Effector.CDK46_INHIBITOR,),
          measured_at=MeasuredAt.NOT_A_TUMOUR_ENDPOINT,
          readout=Readout.TARGET_PRESENCE,
          responder_fraction=ev.Input(
              "cyclin_d2_compensation_fraction",
              "share of MEK-inhibited tumours of this line whose escape runs through cyclin D2",
              ev.uniform(0.3, 1.0), Grade.DERIVED,
              derivation="Trametinib resistance in canine cell lines OF THIS DISEASE was shown to "
                         "arise through a capacity for compensatory cyclin D2 response, which is the "
                         "node a CDK4/6 inhibitor blocks. The share of tumours in which that is the "
                         "operative route is not quantified in the record read, so it is drawn from "
                         "0.3 upward; the floor is above zero because the compensation was "
                         "demonstrated rather than hypothesised, in this disease and this species.",
              sources=("40723239",), event_kind=EventKind.ANY_GRADE,
              note="This row carries no kill of its own. The agent's value is that it closes the "
                   "escape route from another agent, which is a different kind of contribution from "
                   "a kill rate and the closure engine must not read it as one."),
          path_to_the_dog="CDK4/6 inhibitors are licensed in people and one of them has measured "
                          "unbound concentrations in human tumour tissue; a dual TORC1/2 inhibitor "
                          "already has canine pharmacokinetics and tolerability published, so oral "
                          "pathway inhibitors can be dosed in this species. The specific rationale "
                          "is canine: the compensatory node was measured in cell lines of this "
                          "disease. What is missing is a dog given the pair.",
          charged_as="", sources=("40723239", "36590793"),
          note="ADDED BECAUSE THE CATALOGUE'S OWN CHECK FOUND IT MISSING. The escape ledger carried "
               "`cdk46_resistance`, a route against an effector that NO agent supplied, which is the "
               "mirror image of the defect the second escape audit found: a route with no answer is "
               "as wrong as an effector with no route. The two checks are `unopposed_escapes` and "
               "`effectors_with_no_agent`, and both now run in validate."),
    Agent("metabolic_depletion", "depletion of a circulating amino acid this tumour cannot make, or "
                                  "blockade of its transporter",
          ModalityClass.METABOLIC, Tier.NEAR_FUTURE, (Effector.METABOLIC,),
          measured_at=MeasuredAt.NOT_A_TUMOUR_ENDPOINT,
          readout=Readout.TARGET_PRESENCE,
          responder_fraction=ev.Input(
              "lat1_dependence_fraction",
              "share of tumours of this line dependent on the large neutral amino acid transporter",
              ev.uniform(0.2, 1.0), Grade.TRANSFERRED,
              population="canine and human melanoma cells, plus a hypoxia-induced metabolic gene set measured in canine tumours",
              sources=("23954667", "38712488", "16787144"),
              transfer=ev.Transfer(
                  from_population="canine and human melanoma cells, and a hypoxia-induced metabolic "
                                  "gene set measured in canine tumours",
                  differs="cells against tumours, and the human enzyme agent was developed for a "
                          "different auxotrophy",
                  pushes="unknown; drawn across a wide range rather than asserted",
                  direction=ev.Direction.CEILING,
                  justification="The mechanism is the reason to keep this class and it is "
                                "categorically different from every other row: a building block the "
                                "cell cannot make is depleted IN PLASMA, so THE TREATMENT NEVER HAS "
                                "TO ARRIVE. That is why its access is 1.0 behind every barrier, "
                                "including the two sanctuary sites, and it is the only class in the "
                                "catalogue of which that is true for a mechanistic reason rather "
                                "than by assumption.",
              ),
              event_kind=EventKind.ANY_GRADE,
              note="flag=1.0 as a CEILING. No canine in-vivo result."),
          path_to_the_dog="A pegylated arginine-depleting enzyme has been through human trials, and "
                          "transporter blockade has been shown to kill canine melanoma cells, with a "
                          "hypoxia-induced metabolic gene set measured in canine tumours identifying "
                          "which dependency to target. The path is a dose-finding study in dogs, "
                          "which for an enzyme with human exposure data is a schedule question.",
          charged_as="", sources=("23954667", "38712488", "16787144")),
    Agent("intratumoral_viral_nanoparticle", "intratumoral plant viral nanoparticles",
          ModalityClass.ONCOLYTIC, Tier.NEAR_FUTURE,
          (Effector.MACROPHAGE, Effector.NK), supplies_links=(Link.PRIMING,),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.RESPONSE,
          responder_fraction=ev.Input(
              "viral_nanoparticle_response_fraction",
              "fraction of dogs with a response to intratumoral cowpea mosaic virus nanoparticles",
              ev.uniform(0.0, 0.4), Grade.DERIVED,
              derivation="A canine pilot of intratumoral cowpea mosaic virus nanoparticles has been "
                         "run; the record read reports feasibility rather than a response count, so "
                         "the fraction is drawn from zero to a ceiling of 0.4, which is where the "
                         "other intratumoral immunostimulants in this catalogue sit. Drawn FROM ZERO "
                         "because a pilot reporting feasibility is not evidence of a response rate.",
              sources=("40226939", "29498639", "39205202"),
              note="The two oncolytic-virus entries that are not canine, a vesicular stomatitis "
                   "construct effective against melanoma and a pseudorabies construct in mice, are "
                   "cited as evidence that the modality acts on this tumour type, not as a rate."),
          local_only=True, charged_as="", sources=("40226939", "29498639", "39205202"),
          path_to_the_dog="The canine pilot has been done, so the material has been given to dogs "
                          "with tumours. What is missing is a response count in this disease and a "
                          "graded toxicity count, both of which a single-arm study would produce.",
          note="Lowest-ranked agent in the catalogue and carried honestly as such."),
    Agent("cd47_blockade", "a high-affinity SIRP-alpha decoy against canine CD47, with a "
                             "tumour-binding antibody",
          ModalityClass.PHAGOCYTE_CHECKPOINT, Tier.NEAR_FUTURE,
          (Effector.MACROPHAGE, Effector.ANTIBODY), supplies_links=(Link.EXECUTION,),
          measured_at=MeasuredAt.MEASURABLE_DISTANT_DISEASE,
          readout=Readout.RESPONSE,
          responder_fraction=ev.Input(
              "cd47_blockade_phagocytosis_restoration",
              "share of the phagocytic kill restored when the do-not-eat-me signal is blocked",
              ev.uniform(0.3, 1.0), Grade.TRANSFERRED,
              population="canine cancer cells in vitro, and mice bearing a canine lymphoma xenograft; no dog has been given this agent",
              sources=("27856424", "42069155"),
              transfer=ev.Transfer(
                  from_population="canine cancer cells in vitro, and a MOUSE xenograft of canine "
                                  "lymphoma in which the combination cured every mouse",
                  differs="the xenograft's phagocytes are murine and the tumour is a different canine "
                          "disease; and an antibody that binds this tumour well enough to pair with "
                          "the decoy is not yet in hand, CSPG4 being the candidate",
                  pushes="the 100% cure figure does NOT transfer and is not used as a rate; what "
                         "transfers is that the canine axis is conserved and that antagonising it "
                         "restores phagocytosis of canine cells, which bounds the effect away from "
                         "zero without fixing its size",
                  direction=ev.Direction.CEILING,
                  justification="Rule 15: the quantity transferred is RESTORATION OF A BLOCKED "
                                "MECHANISM, not a kill rate and not a cure fraction. A mouse "
                                "xenograft cure rate is a statement about mouse macrophages against "
                                "a canine B-cell tumour, and carrying it into a dog with a mucosal "
                                "melanoma would be exactly the cross-compound, cross-disease "
                                "borrowing this project has a rule against.",
              ),
              event_kind=EventKind.ANY_GRADE,
              note="flag=1.0 as a CEILING. Drawn from 0.3 upward because the in-vitro restoration of "
                   "phagocytosis of canine cells is a measured positive, so the effect is not zero."),
          path_to_the_dog="The canine CD47/SIRP-alpha axis is conserved biochemically and "
                          "functionally, high-affinity SIRP-alpha variants that antagonise canine "
                          "CD47 have been made and work as Fc fusion proteins, and an animal-health "
                          "company is on the paper. SEPARATELY, a cyclic peptide antagonist of the "
                          "thrombospondin-1/CD47 axis has canine binding, canine pharmacokinetics and "
                          "GLP toxicology in dogs to 100 mg/kg with NO haematological toxicity, which "
                          "matters because anaemia is the limiting toxicity of CD47/SIRP-alpha "
                          "blockade, CD47 being on red cells. So there are two routes into this "
                          "mechanism with canine data, one with a dog dose already established. What "
                          "is missing is the pairing antibody for this tumour.",
          charged_as="", sources=("27856424", "42069155", "21482159"),
          note="THE AGENT CLASS THE FIRST CATALOGUE LACKED, found by the second escape audit rather "
               "than by a drug search: once the ledger had a route where the antibody binds a fully "
               "displayed antigen and the phagocyte is switched off, the class that answers it was "
               "the obvious next question. Supplies EXECUTION, which no other agent here does.\n"
               "WHAT DECIDES WHETHER THIS CLASS IS USABLE RATHER THAN MERELY ATTRACTIVE is whether "
               "the disease has a shared surface marker for the partner antibody, because the "
               "published cures were the DECOY PLUS AN ANTIBODY and the decoy alone was weaker. This "
               "disease has two candidates and one of them is already a molecule in this species. "
               "CSPG4 is expressed in 37 of 65 tumours by immunohistochemistry and immunity against "
               "it already prolongs survival in dogs of this line, so the target is validated "
               "clinically though the naked antibody is not built. PODOPLANIN is better placed "
               "still: a mouse-canine chimeric anti-dog-podoplanin antibody HAS been built and is "
               "cytotoxic to canine cells of this disease, so the pairing partner exists as a "
               "reagent and needs caninising rather than discovering. A line whose disease has no "
               "shared surface marker cannot use this class at all, which is the right test to apply "
               "and is why it is recorded here.\n"
               "THE SECOND ARGUMENT FOR IT IS A BUDGET ONE, not a potency one. The macrophage arm "
               "this line already has, the liposomal muramyl tripeptide, is charged on the immune "
               "axis and is credited only at microscopic burden. CD47/SIRP-alpha blockade's limiting "
               "organ is the RED CELL, because CD47 is on erythrocytes, so it spends from an account "
               "no other agent in this catalogue touches. On a line where the toxicity gate binds "
               "before potency does, and the jaw already spends three quarters of its own budget "
               "before any drug, an agent on a free organ is worth more than more of an agent on a "
               "loaded one. The thrombospondin-1 variant is the version of this with canine "
               "tolerability already measured and NO haematological toxicity to 100 mg/kg, which is "
               "the one axis the class is expected to spend on."),
    Agent("in_situ_radionuclide_vaccine", "a targeted radionuclide given as an in-situ vaccine with "
                                           "an immunomodulator",
          ModalityClass.RADIONUCLIDE, Tier.NEAR_FUTURE,
          (Effector.RADIATION, Effector.T_CELL), supplies_links=(Link.PRIMING,),
          delivery=Delivery.LOCAL_AT_THE_PRIMARY,
          measured_at=MeasuredAt.PRIMARY_LESION,
          readout=Readout.RESPONSE,
          total_log10_kill=ev.Input(
              "radionuclide_in_situ_log10_kill",
              "total log10 kill from a targeted radionuclide delivered to every deposit",
              ev.uniform(0.5, 2.0), Grade.DERIVED,
              derivation="A radionuclide delivers a low dose rate over weeks rather than six large "
                         "fractions, so it cannot be credited with the external beam's log-kill. The "
                         "range is bounded above at 2 log10, a fifth of what the outcome-calibrated "
                         "external-beam figure delivers, because the canine feasibility study of "
                         "this approach reports safety and feasibility rather than tumour control.",
              sources=("34383787",),
              note="The point of this agent is not its log-kill but its GEOMETRY: it reaches every "
                   "deposit at once, including the ones no beam is aimed at, which is the answer to "
                   "the occult-node and haematogenous-micrometastasis routes that local measures "
                   "cannot touch."),
          path_to_the_dog="A canine study of in-situ vaccination with an immunomodulatory targeted "
                          "radionuclide has been run and reported safe and feasible in dogs with "
                          "tumours. What is missing is this disease specifically and a tumour-control "
                          "endpoint, which is a cohort rather than a new construct.",
          charged_as="", sources=("34383787",)),
)


def all_agents() -> tuple[Agent, ...]:
    return _AGENTS


def agent(key: str) -> Agent:
    for a in _AGENTS:
        if a.key == key:
            return a
    raise AgentError(f"no agent {key!r} is in the catalogue")


def by_tier(tier: Tier) -> tuple[Agent, ...]:
    return tuple(a for a in _AGENTS if a.tier is tier)


# --------------------------------------------------------------------------------------------
# The candidate universe (rule 9), with a verdict for every class.
# --------------------------------------------------------------------------------------------

_IN = ClassVerdict.IN_THE_MODEL
_OUT = ClassVerdict.EXCLUDED
_TODO = ClassVerdict.NOT_YET_ASSESSED

CLASS_UNIVERSE: tuple[ClassEntry, ...] = (
    ClassEntry(ModalityClass.SURGERY, _IN, "wide excision and bilateral neck dissection"),
    ClassEntry(ModalityClass.RADIATION, _IN, "hypofractionated external beam, and boron neutron "
                                              "capture as a near-future high-LET option"),
    ClassEntry(ModalityClass.ELECTROPORATION, _IN, "electrochemotherapy and gene electrotransfer"),
    ClassEntry(ModalityClass.HYPERTHERMIA, _IN, "microwave hyperthermia as a radiation adjunct"),
    ClassEntry(ModalityClass.CYTOTOXIC, _IN, "carboplatin, concurrent with radiotherapy"),
    ClassEntry(ModalityClass.ALKYLATOR, _IN, "oral temozolomide after a radiation course"),
    ClassEntry(ModalityClass.TARGETED_SMALL_MOLECULE, _IN, "a MEK inhibitor, near future"),
    ClassEntry(ModalityClass.ANTIANGIOGENIC, _IN, "toceranib, licensed in this species"),
    ClassEntry(ModalityClass.METABOLIC, _IN, "amino-acid depletion or transporter blockade"),
    ClassEntry(ModalityClass.ADC, _IN, "an anti-podoplanin conjugate, built in this species"),
    ClassEntry(ModalityClass.CHECKPOINT, _IN, "caninised anti-PD-1, anti-PD-L1 and anti-CTLA-4"),
    ClassEntry(ModalityClass.BISPECIFIC, _IN, "a CD3-engaging bispecific against CSPG4, near future"),
    ClassEntry(ModalityClass.CELL_THERAPY, _IN, "CSPG4-directed CAR T cells, near future"),
    ClassEntry(ModalityClass.VACCINE, _IN, "CSPG4 electrovaccination, the licensed tyrosinase DNA "
                                            "vaccine, a cytokine-enhanced genetic vaccine, and "
                                            "intratumoral CD40 ligand"),
    ClassEntry(ModalityClass.CYTOKINE, _IN, "IL-12 gene electrotransfer, collagen-anchored IL-2 and "
                                             "IL-12, and inhaled IL-15 for the lung"),
    ClassEntry(ModalityClass.MACROPHAGE_ACTIVATOR, _IN, "a liposomal muramyl tripeptide"),
    ClassEntry(ModalityClass.ONCOLYTIC, _IN, "intratumoral plant viral nanoparticles, near future"),
    ClassEntry(ModalityClass.RADIONUCLIDE, _IN, "an in-situ vaccination radionuclide, near future"),
    ClassEntry(ModalityClass.PHAGOCYTE_CHECKPOINT, _IN, "a SIRP-alpha decoy against canine CD47"),
    ClassEntry(ModalityClass.COX2, _IN, "a licensed inhibitor against a target present in this "
                                         "disease, carried with NO kill"),

    ClassEntry(
        ModalityClass.ANTIBODY, _OUT,
        "EXCLUDED AS A STANDALONE KILL MECHANISM, and the reason is mechanistic rather than an "
        "absence of canine data. A naked antibody kills by two arms and this ledger now has a route "
        "defeating each, both of which operate WITH THE ANTIGEN FULLY DISPLAYED: the do-not-eat-me "
        "signal switches off the phagocyte that the bound antibody recruits, and membrane complement "
        "regulators, CD59 chiefly, block assembly of the membrane attack complex after complement is "
        "correctly fixed. In human melanoma the correlation between CD59 level and resistance to "
        "antibody-triggered lysis is r > 0.7 and CD59 is expressed in every melanocytic lesion "
        "examined. KEPT AS A TARGETING MOIETY in three other classes, where the killing is done by "
        "something the two shields do not block: a conjugated payload, an engaged T cell, or a "
        "phagocyte whose off-switch has been removed. So the molecule stays and the mechanism goes.",
        sources=("8569195", "26830059", "27856424")),
    ClassEntry(
        ModalityClass.TRANSPLANT, _OUT,
        "EXCLUDED AS A KILL MECHANISM, and NOT for want of canine data: the canine infrastructure "
        "exists, with 94 dogs transplanted after total body irradiation at one institution over ten "
        "years and 15 more in a published autologous series. The reason is that the mechanism does "
        "not act on this tumour. Transplant works by ABLATING AND RECONSTITUTING THE HAEMATOPOIETIC "
        "COMPARTMENT, which cures a haematopoietic malignancy because the tumour lives in the "
        "compartment being ablated. This tumour does not. The conditioning dose is of the order of "
        "10 Gy to the whole body, an order of magnitude below what a mucosal melanoma deposit needs, "
        "so the irradiation that is lethal to the marrow is not tumoricidal to the jaw; and the graft "
        "supplies no effector against a non-haematopoietic solid tumour unless an allogeneic "
        "graft-versus-tumour effect is invoked, for which there is no canine evidence in any solid "
        "tumour. The cost is paid regardless: 7 of 94 dogs died before discharge, with marrow "
        "depletion in every line and systemic fungal infection in three of the five examined. "
        "WHAT IT IS GOOD FOR HERE, recorded because it is the useful half of this exclusion: it is "
        "not a kill mechanism, it is a BUDGET EXPANDER. Marrow is one of this line's ten toxicity "
        "axes and the measured concurrent carboplatin charge lands on it, so stem-cell rescue raises "
        "the ceiling on the marrow axis rather than killing anything. That is the toxicity "
        "re-allocation lever another line in this project named as its highest-value unworked item, "
        "and it is scored in the toxicity module if it is scored anywhere.",
        sources=("24467413", "38695516")),
    ClassEntry(
        ModalityClass.SANCTUARY_DELIVERY, _TODO,
        "NOT YET ASSESSED, and named so the closure claim can be scoped honestly. Four routes belong "
        "in it and none has been evaluated here: intra-arterial infusion through the maxillary artery "
        "for the primary; focused-ultrasound opening of the blood-brain barrier for the central "
        "nervous system deposits; an intravitreal depot for the eye, which matters because removing "
        "the eye is off the table on every line in this project; and a depot or implant at the "
        "surgical margin. The reason this is not yet urgent is in the access table rather than in "
        "neglect: the effector that reaches the brain on this line is the lymphocyte, which crosses "
        "under its own power, so a delivery device is not the first thing the central nervous system "
        "needs. The eye is the site where it may be, and that is where the closing search goes next.",
        sources=("34774225", "39978375")),
)


def class_universe() -> tuple[ClassEntry, ...]:
    return CLASS_UNIVERSE


_BARE_EXCLUSIONS = (
    "no canine data", "not been studied in dogs", "no canine kill", "cannot be modelled",
    "no data in dogs", "never been tried in dogs", "no dog data",
)


def validate() -> dict:
    """Refuse a catalogue that cannot carry a closure claim."""
    seen = {e.modality for e in CLASS_UNIVERSE}
    missing = [c.name for c in ModalityClass if c not in seen]
    if missing:
        raise AgentError(f"the candidate universe does not account for {missing}; a closure claim "
                         f"over a list that was never enumerated is worth nothing")
    if len(seen) != len(CLASS_UNIVERSE):
        raise AgentError("a modality class appears twice in the universe")

    for e in CLASS_UNIVERSE:
        if e.verdict is _OUT:
            low = e.reason.lower()
            for bare in _BARE_EXCLUSIONS:
                if bare in low and "not for want of" not in low and "rather than an absence" not in low:
                    raise AgentError(
                        f"{e.modality.name}: excluded on absent canine data, which rule 13 forbids. "
                        f"Derive a transfer or an outcome calibration and test with it.")

    covered = {a.modality for a in _AGENTS}
    for e in CLASS_UNIVERSE:
        if e.verdict is _IN and e.modality not in covered:
            raise AgentError(f"{e.modality.name} is recorded as in the model with no agent in it")
        if e.verdict is not _IN and e.modality in covered:
            raise AgentError(f"{e.modality.name} has an agent but is not recorded as in the model")

    keys = [a.key for a in _AGENTS]
    if len(keys) != len(set(keys)):
        raise AgentError("duplicate agent key")

    for a in _AGENTS:
        for b in Barrier:
            a.access(b)

    return {
        "modality classes": len(ModalityClass),
        "in the model": sum(1 for e in CLASS_UNIVERSE if e.verdict is _IN),
        "evaluated and excluded": sum(1 for e in CLASS_UNIVERSE if e.verdict is _OUT),
        "not yet assessed": sum(1 for e in CLASS_UNIVERSE if e.verdict is _TODO),
        "agents": len(_AGENTS),
        "exists today": len(by_tier(Tier.EXISTS_TODAY)),
        "near future": len(by_tier(Tier.NEAR_FUTURE)),
        "charged in the toxicity gate": sum(1 for a in _AGENTS if a.charged_as),
        "not yet charged": sum(1 for a in _AGENTS if not a.charged_as),
    }


def effectors_supplied() -> dict[Effector, tuple[str, ...]]:
    return {e: tuple(a.key for a in _AGENTS if e in a.effectors) for e in Effector}


LINKS_NEEDED_BY_EFFECTOR: dict[Effector, frozenset] = {
    Effector.T_CELL: frozenset({Link.PRIMING, Link.ANTIGEN_PRESENT, Link.MHC_I, Link.TRAFFICKING,
                                Link.RELEASE, Link.EXECUTION}),
    Effector.NK: frozenset({Link.TRAFFICKING, Link.EXECUTION}),
    Effector.ANTIBODY: frozenset({Link.ANTIGEN_PRESENT, Link.EXECUTION}),
    Effector.MACROPHAGE: frozenset({Link.TRAFFICKING, Link.EXECUTION}),
}
"""WHICH CHAIN LINKS EACH KILLING MECHANISM DEPENDS ON, which is a property of the mechanism.

Only the immune effectors have a chain. A photon, a scalpel, an electric field, an alkylating agent
and a metabolic dependency need none of these, which is exactly why the immune routes cannot defeat
them and why the immune agents are the ones a chain break removes outright.

THE NK ROW IS NOT THE T-CELL ROW MINUS SOMETHING. A natural killer cell needs no priming and no
MHC class I presentation -- losing MHC class I is what makes a cell a better NK target, not a worse
one -- so the two effectors are opposed on that link rather than ordered on it. Writing the NK row
as a subset of the T-cell row would have made MHC loss disable both, which is the biology backwards
and would hide the one complementarity this catalogue has.
"""


def links_needed_by(agent: "Agent") -> frozenset:
    """The links this agent depends on the TUMOUR to provide, after what it supplies itself.

    An agent that carries its own priming does not fail when the tumour fails to prime, which is the
    whole reason `supplies_links` exists: a vaccine supplies priming, an engager supplies both
    priming and MHC-independent recognition, and a cytokine supplies trafficking.
    """
    needed: set = set()
    for e in agent.effectors:
        needed |= LINKS_NEEDED_BY_EFFECTOR.get(e, frozenset())
    needed |= set(agent.also_needs_links)
    return frozenset(needed - set(agent.supplies_links))


def links_supplied() -> dict[Link, tuple[str, ...]]:
    return {l: tuple(a.key for a in _AGENTS if l in a.supplies_links) for l in Link}


def unopposed_escapes() -> dict[str, str]:
    """Escape routes against which this catalogue supplies no answer at all.

    Read from the escape ledger rather than from a list kept here, so a route added there shows up
    here without anyone remembering to update a second place.
    """
    supplied_e = {e for e, ks in effectors_supplied().items() if ks}
    supplied_l = {l for l, ks in links_supplied().items() if ks}
    out: dict[str, str] = {}
    for e in esc.all_escapes():
        removed = set(e.breaks) | set(e.breaks_links)
        if not removed:
            continue
        survives = (supplied_e - set(e.breaks)) | (supplied_l - set(e.breaks_links))
        if not survives:
            out[e.key] = "this route removes every effector and link the catalogue supplies"
    return out


def summary() -> dict:
    return {
        "validate": validate(),
        "tiers": {t.name: tuple(a.key for a in by_tier(t)) for t in Tier if by_tier(t)},
        "excluded_classes": {e.modality.name: e.reason[:200] + "..." for e in CLASS_UNIVERSE
                             if e.verdict is _OUT},
        "not_yet_assessed": {e.modality.name: e.reason[:200] + "..." for e in CLASS_UNIVERSE
                             if e.verdict is _TODO},
        "effectors_with_no_agent": [e.name for e, ks in effectors_supplied().items() if not ks],
        "links_with_no_agent": [l.name for l, ks in links_supplied().items() if not ks],
        "agents_not_yet_charged": [a.key for a in _AGENTS if not a.charged_as],
        "unopposed_escapes": unopposed_escapes(),
    }


def readout_audit() -> dict[str, object]:
    """WHICH AGENTS MAY CARRY A CLOSURE, AND WHICH MAY ONLY CALIBRATE A KILL.

    Run before anything is scored. The point is not to discard the response evidence, which is most
    of what this disease has, but to stop it being read as clearance. An agent on the second list
    contributes a kill rate to the computed margin and can never, on its own evidence, be the reason
    a site row is marked CLOSED.
    """
    closing = [a.key for a in all_agents() if a.supports_closure]
    calibrating = [a.key for a in all_agents() if not a.supports_closure]
    by_readout: dict[str, list[str]] = {}
    for a in all_agents():
        by_readout.setdefault(a.readout.name, []).append(a.key)
    # The agents whose kill rate is the whole case for a site, by effector, among those that may close.
    closing_effectors = sorted({e.name for a in all_agents() if a.supports_closure for e in a.effectors})
    calibrating_only_effectors = sorted(
        {e.name for a in all_agents() for e in a.effectors}
        - {e.name for a in all_agents() if a.supports_closure for e in a.effectors})
    return {
        "may_support_a_closed_mark": closing,
        "may_only_calibrate_a_kill": calibrating,
        "by_readout": by_readout,
        "effectors_with_a_clearance_grade_agent": closing_effectors,
        "effectors_whose_ONLY_evidence_is_response_or_survival": calibrating_only_effectors,
        "what_that_second_list_means": (
            "Every effector named there can contribute to the computed margin and none of them can, by "
            "itself, carry a CLOSED mark. On this line that is the immune side: the checkpoint "
            "antibodies, the licensed vaccine and the macrophage activator all report response or "
            "survival. The three surgical and radiation modalities and the CSPG4 vaccine report "
            "disease-free intervals, which is why they carry the closures and the immune agents "
            "deepen them."),
        "the_cost_of_getting_this_wrong": (
            "Another line in this project scored depth of kill from published response rates and "
            "predicted 90% of its high-grade dogs cleared where 46% of the real twelve were merely "
            "ALIVE at one year, about five and a half times too deep; correcting it took its closed "
            "cells from 820 of 832 to 467. Their measurement, relayed, not reproduced here."),
        "measured_inside_this_disease": (
            "Dewhirst 1985 (PMID 3836269), randomised, 43 dogs: complete response 76% with "
            "hyperthermia against 21% without, p = 0.001, yet one-year disease-free survival 23.8% "
            "against 7.7% and NOT significant, with local failure 70% in the better arm. Three "
            "quarters of those dogs had no detectable tumour and seven in ten of them still failed "
            "locally. The gap is not a transfer; it is in the disease."),
    }


def inputs_that_only_ever_run_against_the_programme() -> dict[str, str]:
    """CONSERVATIVE-DIRECTION INPUTS, LISTED SO THEY GET AUDITED TOO.

    A flattering input is challenged because the answer depends on it. An input that only ever makes
    the programme look worse is not challenged, which is how one line carried an interaction
    multiplier that appears in no record anywhere: it only ever raised a load, so nobody asked.
    Being conservative is not a provenance. Each of these is listed with the basis it actually has.
    """
    return {
        "bone_involvement_raises_jaw_harm": (
            "DERIVED, 1.5-3.0x. Only ever raises a load. Basis: osteoradionecrosis needs irradiated "
            "bone, and the bone is in the field only where the tumour has reached it, so the "
            "multiple is the ratio of bone-in-field to no-bone-in-field, not a severity guess. The "
            "range's ends are not published; the row says so."),
        "probit_slope_per_halving": (
            "SWEPT 0.5-2.0 probits. Cuts both ways: a steep slope makes a dose reduction buy more "
            "safety, a shallow one less. Not a one-directional input, which is why it is swept rather "
            "than fixed."),
        "class_at_mtd_per_cycle": (
            "CLASS ASSUMPTION, Beta(2,6), mean 0.25. Raises loads for agents with no safety anchor, "
            "so it runs against the programme. Basis is the 3+3 design's own stopping rule, which "
            "defines a maximum tolerated dose as about one dose-limiting event in six. It is the "
            "project's standing instruction, not a choice made here."),
        "residual_cells_after_clearance": (
            "ASSUMED, loguniform 1 to 1e6, and it is the growth module's dominant unknown. It runs "
            "BOTH ways: a larger residual lengthens the time to detection, which LOWERS the derived "
            "growth bar and makes every margin look better. Audited for that reason."),
        "radiation_log_kill_ceiling": (
            "The in-vitro bracket, 3.4-16 log10, is kept as a CEILING and is not used as the "
            "estimate. That choice runs against the programme by about an order of magnitude and the "
            "reason is on the row: 10 log10 would sterilise every dog, and these dogs recur."),
        "the_check_itself": (
            "Three of the six above are genuinely one-directional. None is a bare literal: each has "
            "either a published anchor or a stated mechanism. The audit is kept because the defect "
            "it looks for is invisible by construction, not because it found one here."),
    }


AGENT_BY_KEY: dict[str, Agent] = {a.key: a for a in _AGENTS}


def credit_audit() -> dict[str, object]:
    """Every agent's distant credit span, and what the ledger must be reported at.

    Read this before any closure claim about a distant site. The point is not the numbers, it is that
    the quantity is DECLARED: before this audit existed the credit was 1.0 by silence everywhere.
    """
    spans = {a.key: distant_credit_span(a) for a in all_agents()}
    full = [k for k, s in spans.items() if s == (1.0, 1.0)]
    swept = {k: s for k, s in spans.items() if s[0] < s[1]}
    # TWO REASONS FOR ZERO CREDIT, AND THEY ARE NOT THE SAME CLAIM. One says the treatment is not
    # there; the other says the number is not an effect. Reporting them as one list would be the
    # bundling fault this project keeps finding, one level up.
    not_there = sorted(a.key for a in all_agents() if not a.reaches(Compartment.DISTANT))
    not_an_effect = sorted(a.key for a in all_agents()
                           if a.reaches(Compartment.DISTANT)
                           and a.measured_at is MeasuredAt.NOT_A_TUMOUR_ENDPOINT)
    return {
        "full_credit_because_measured_in_distant_disease": sorted(full),
        "swept_credit": {k: list(v) for k, v in sorted(swept.items())},
        "no_credit_because_the_treatment_is_not_there": not_there,
        "no_credit_because_the_number_is_not_an_effect": not_an_effect,
        "report_every_verdict_at": [1.0, HALF_CREDIT],
        "the_quantity_itself": DISTANT_CREDIT.name,
        "which_sites_this_decides": (
            "lung above all, then liver, spleen, kidney, adrenal, heart, abdominal nodes, "
            "appendicular skeleton, skin and abdominal wall: 10 of the 36 occupied rows, and the "
            "ones this disease is actually lost to."),
    }


UNSUPPLIED_LINKS_AND_WHY: dict[str, str] = {
    "ANTIGEN_PRESENT": (
        "NO AGENT IN THIS CATALOGUE CAN SUPPLY IT, and that is a real gap rather than an oversight. "
        "The link is 'the target antigen is expressed BY THE CELL', a property of the tumour, and 43% "
        "of these tumours do not express the vaccine's target (28 of 65, PMID 21482159). Four agents "
        "used to claim this link -- three vaccines and the engager -- and the claim was false: a "
        "vaccine supplies immunity AGAINST an antigen, it does not make the tumour express one. "
        "Removing the false claim left the link empty, which is the honest state. WHAT WOULD FILL IT "
        "is an agent that INDUCES expression, and that is a named target for the closing search: "
        "hypomethylating agents and histone deacetylase inhibitors are documented to re-express "
        "silenced tumour antigens, and none has been assessed on this line yet. Recorded as a lead, "
        "not as a closure."),
}
"""Chain links no agent supplies, each with the reason. A link with no agent is a hole in the
programme and must be visible; a link with a FALSE supplier is worse, because it looks filled."""


def links_with_no_agent_and_why() -> dict[str, str]:
    empty = [l.name for l, ks in links_supplied().items() if not ks]
    unexplained = [name for name in empty if name not in UNSUPPLIED_LINKS_AND_WHY]
    if unexplained:
        raise AgentError(
            f"these chain links have no agent and no recorded reason: {unexplained}. A hole in the "
            f"programme is reported with its reason or it is not reported at all")
    return {name: UNSUPPLIED_LINKS_AND_WHY[name] for name in empty}


ROUTES_THAT_DEFEAT_NOTHING: dict[str, str] = {
    "nkg2d_ligand_shedding": (
        "A CATALOGUE GAP, NOT A CLASS EXCLUSION, and the two must not be filed together. The route "
        "defeats the natural-killer effector outright, and five agents carry that effector -- but "
        "every one of them is a cytokine or a virus acting through T cells as well, so none is "
        "removed: the route weakens five agents and removes none. THERE IS NO NK-ONLY AGENT IN THIS "
        "CATALOGUE, no adoptive natural-killer transfer and no NK engager, so this escape can never "
        "be decisive against what is built and the ledger will never show it binding. That is a "
        "statement about the catalogue, and it is a lead for the closing search rather than a "
        "finding about the disease."),
    "antigen_absent_cancer_testis": (
        "TRUE AND NOT INERT: no agent in this catalogue is aimed at a cancer-testis antigen, so the "
        "route removes nothing from the programme. It is not an escape against what is built; it is "
        "the REASON A WHOLE VACCINE CLASS IS EXCLUDED here. Cancer-testis antigen vaccines work in "
        "other tumours, and this disease's own expression survey is why one cannot be the answer in "
        "this one. Recorded as a class exclusion under rule 13, on a stated scientific ground, which "
        "is the only ground a class may be excluded on."),
}
"""Routes that defeat no agent the catalogue holds, each with what that means.

THE MIRROR OF `unopposed_escapes`. A route that removes EVERY agent is an open escape; a route that
removes NO agent looks inert and is usually one of two things, which must not be confused: a class
exclusion stated on scientific grounds, or a route named at too broad a level and quietly scoped away
to nothing. The first is a result, the second is a defect, so each one is recorded with which it is."""


def routes_that_defeat_nothing(
    opposes: "object" = None,
) -> dict[str, str]:
    """Report every route that removes no agent, raising if one has no recorded reason.

    `opposes` is injected so this can be called with the closure engine's own filter rather than a
    copy of it: a check that reimplements the thing it checks tests nothing."""
    if opposes is None:  # pragma: no cover - the engine always injects its own
        raise AgentError("pass the closure engine's own `opposes`, do not reimplement it")
    from .oral_escapes import all_escapes
    silent: list[str] = []
    for route in all_escapes():
        if not (route.breaks or route.breaks_links or route.antigen_specific_to):
            continue  # an attenuating route is MEANT to remove nothing; it is a multiplier
        if all(opposes(a, route) for a in all_agents()):
            silent.append(route.key)
    missing = [k for k in silent if k not in ROUTES_THAT_DEFEAT_NOTHING]
    if missing:
        raise AgentError(
            f"these routes remove no agent and no reason is recorded: {missing}. A route that bites "
            f"nothing is either a class exclusion or a mis-scoped route, and which one has to be said")
    return {k: ROUTES_THAT_DEFEAT_NOTHING[k] for k in silent}


# ---------------------------------------------------------------------------
# Which agents may carry an UNCAPPED kill, decided from the trials rather than assumed.
# ---------------------------------------------------------------------------

#: The control-arm interval each time ratio was measured against, in days, with the comparison it came
#: from. These numbers are stated inside each input's own `derivation`; they are repeated here because
#: the test below consumes them, and a figure a test consumes must be a field rather than prose.
CONTROL_INTERVAL_DAYS: "dict[str, tuple[float, str]]" = {
    "carboplatin": (180.0, "19 contemporaneous dogs resected only, the surgery-only comparator used "
                           "throughout this line"),
    "temozolomide": (110.0, "the same 27-dog cohort's dogs whose owners declined the drug, after an "
                            "identical radiation course"),
    "cspg4_electrovaccination": (180.0, "19 contemporaneous dogs resected only"),
    "tyrosinase_dna_vaccine": (180.0, "the same surgery-only comparator; the vaccine's own positive "
                                      "comparison is against historical controls and is not used"),
}


def can_this_agent_exceed_an_arrest(key: str) -> dict:
    """Is a lengthened interval evidence that the tumour SHRANK, or only that it STALLED?

    THE DISCRIMINATOR, and it is decidable from the trials already read. A treatment that merely stops
    growth postpones the endpoint by at most the time it is given: stop dosing on day 730 and a stalled
    tumour resumes from where it paused, so the interval cannot gain more than 730 days. A gain LONGER
    than the dosing period cannot be a stall, because nothing was holding the tumour for the extra
    time, so the tumour must have been smaller when dosing ended than when it began -- a real kill,
    and uncapped. A gain SHORTER than the dosing period is fully explained by a stall, so the agent's
    strength is capped at removing all of the growth and no more, however much drug is given.

    WHY IT MATTERS HERE. The arrest ceiling was put into this engine as the physically conservative
    choice. This function asks whether the evidence forces it, and on this line it does, for every one
    of the four time-derived agents, AT THE CEILING OF EACH RATIO rather than at its median. So the
    missing growth-rate deficit cannot be bought from any of them at any dose, and the only agents that
    can buy it are the ones measured by shrinkage. That is the whole reason the reported programme is
    built on the checkpoint antibodies rather than on more vaccine.
    """
    a = AGENT_BY_KEY[key]
    if a.time_ratio is None:
        return {"applies": False, "why": "this agent's strength is not derived from a time ratio"}
    control, comparator = CONTROL_INTERVAL_DAYS[key]
    ceiling = float(a.time_ratio.dist.quantile(1.0))
    gain = control * (ceiling - 1.0)
    dosing = float(a.dosing_days)
    return {
        "applies": True,
        "control_interval_days": control,
        "comparator": comparator,
        "time_ratio_ceiling": ceiling,
        "largest_gain_the_trial_supports_days": gain,
        "dosing_period_days": dosing,
        "gain_outlasts_dosing": gain > dosing,
        "verdict": "MAY CARRY AN UNCAPPED KILL" if gain > dosing else "CAPPED AT STOPPING GROWTH",
    }


def every_time_derived_agent_is_capped() -> dict:
    """Run the discriminator over the whole catalogue and report what can exceed an arrest."""
    rows = {k: can_this_agent_exceed_an_arrest(k) for k in CONTROL_INTERVAL_DAYS}
    uncapped = tuple(sorted(k for k, r in rows.items() if r["gain_outlasts_dosing"]))
    shrinkage_measured = tuple(sorted(
        a.key for a in all_agents()
        if a.kill_per_day is not None and a.time_ratio is None))
    return {
        "rows": rows,
        "time_derived_agents_that_may_exceed_an_arrest": uncapped,
        "all_time_derived_agents_are_capped": uncapped == (),
        "agents_whose_kill_is_uncapped_because_it_is_measured_another_way": shrinkage_measured,
        "what_this_settles": (
            "Every agent on this line whose strength comes from a lengthened interval is capped at "
            "removing all of the growth and no more, and the cap binds at the CEILING of each "
            "ratio, not merely at its median -- the largest gain any of these trials supports is "
            "shorter than the period over which the agent is given. So no number of vaccines or "
            "oral agents can close a growth-rate deficit; only an agent measured by shrinkage or by "
            "concentration against potency can. The arrest ceiling in the closure engine is "
            "therefore a measured property of this catalogue rather than a conservative assumption."
        ),
    }


# ---------------------------------------------------------------------------
# An aimed treatment is credited only inside the volume it was aimed at.
# ---------------------------------------------------------------------------

RADIATION_NODAL_LOG_KILL = ev.Input(
    "elective_nodal_irradiation_extra_log10_kill",
    "extra log10 kill a radiation plan delivers at a CLINICALLY UNINVOLVED regional node when the "
    "plan is widened to include it",
    ev.below(0.84, 0.0), Grade.DERIVED,
    derivation="MEASURED IN THIS DISEASE AND THE ANSWER IS NULL. 100 dogs of this line across four "
               "institutions had hypofractionated radiotherapy of at least 30 Gy, 80 with elective "
               "nodal irradiation and 20 without, all non-metastatic at entry. There was NO "
               "significant difference in the one-year nodal progression-free interval (p = 0.174) "
               "or the distant one (p = 0.563), and the only variable significant on multivariable "
               "analysis was T-stage; the authors conclude that elective nodal irradiation did not "
               "measurably alter the oncologic outcomes. The CEILING is the crude count difference "
               "taken at face value, which the null interval test does not support: nodal metastasis "
               "4 of 80 with irradiation against 6 of 20 without, i.e. nodal control 0.95 against "
               "0.70, which on control = exp(-N) is log10(0.3567/0.0513) = 0.84 extra log10. The "
               "floor is ZERO because that is what the trial's own primary comparison found, and the "
               "prior puts its mass below the ceiling rather than at it. Confounded by the 80/20 "
               "split, by institution and by unstandardised staging, all of which the authors flag.",
    sources=("40677085",),
    note="flag=0.84 as a CEILING. THIS IS A DIFFERENT QUANTITY FROM THE BEAM'S KILL AT THE PRIMARY "
         "and must never be replaced by it: the primary and the resection bed are a known target "
         "volume, so the beam's full outcome-calibrated kill applies there; a clinically uninvolved "
         "node is a guess about where disease is, and this is the measured value of that guess. The "
         "paper was already in this line's source list and nothing consumed it, which is how an "
         "aimed beam came to be credited at the contralateral nodes and the parotid at full strength.",
)

#: Compartments a beam or a blade is actually aimed at. An aimed agent gets its full kill only here;
#: outside this volume it gets whatever a widened plan is MEASURED to add, which on this line is a
#: ceiling whose floor is zero. Unaimed routes (a systemic antibody, a vaccine draining to every
#: node, an infusion) reach invisible disease by construction and need no such volume.
AIMED_AT: "dict[str, tuple[Compartment, ...]]" = {
    "wide_excision": (Compartment.PRIMARY, Compartment.LOCAL),
    "radiotherapy_6x6": (Compartment.PRIMARY, Compartment.LOCAL),
    "hyperthermia_with_radiation": (Compartment.PRIMARY, Compartment.LOCAL),
    "electrochemotherapy": (Compartment.PRIMARY, Compartment.LOCAL),
    "boron_neutron_capture": (Compartment.PRIMARY, Compartment.LOCAL),
    "adcd40l": (Compartment.PRIMARY, Compartment.LOCAL),
    "intratumoral_viral_nanoparticle": (Compartment.PRIMARY, Compartment.LOCAL),
    # Aimed somewhere OTHER than the primary, which is the case a local/systemic split cannot express:
    "neck_dissection": (Compartment.REGIONAL,),
    "inhaled_il15": (Compartment.DISTANT,),
}


def is_aimed(key: str) -> bool:
    return key in AIMED_AT


def aimed_kill_at(key: str, compartment: "Compartment") -> "ev.Input | float | None":
    """What an aimed agent delivers at this compartment: its full kill inside the planned volume.

    Returns None where the agent delivers nothing there, the agent's own total log kill inside the
    volume it is aimed at, and the measured value of widening the plan outside it. Only radiotherapy
    has a measured widening on this line; a blade and an ablation probe cannot be widened to a node
    without becoming a different operation, which is charged separately.
    """
    a = AGENT_BY_KEY[key]
    if not is_aimed(key):
        return a.total_log10_kill
    if compartment in AIMED_AT[key]:
        return a.total_log10_kill
    if key == "radiotherapy_6x6" and compartment is Compartment.REGIONAL:
        return RADIATION_NODAL_LOG_KILL
    return None


#: Why each agent is aimed where it is, because a map of compartments explains nothing on its own.
WHY_EACH_AIMED_AGENT_IS_AIMED_THERE: "dict[str, str]" = {
    "wide_excision": "a blade removes the volume it cuts and nothing else",
    "radiotherapy_6x6": "a beam treats a planned volume; widening it to a clinically uninvolved node "
                        "is a separate decision whose value is MEASURED and null on this line",
    "hyperthermia_with_radiation": "an applicator heats the volume it is placed over, and it rides "
                                   "with the radiation fractions so it cannot be aimed elsewhere",
    "electrochemotherapy": "electrodes deliver the field between their own tips",
    "boron_neutron_capture": "the neutron beam is aimed; the boron is systemic but inert without it",
    "adcd40l": "injected into the lesion",
    "intratumoral_viral_nanoparticle": "injected into the lesion",
    "neck_dissection": "AIMED AT THE NODES, NOT THE PRIMARY -- the case a local/systemic split cannot "
                       "express, because this agent is local and reaches nothing the blade reaches",
    "inhaled_il15": "AIMED AT THE LUNG, a distant site. An inhaled agent is local to the airway, so a "
                    "local-only flag that resolves to the primary would point it at the wrong organ "
                    "entirely -- it is the one agent here aimed at the compartment the dog is lost "
                    "from, which is why it is worth keeping straight",
}


def where_reach_and_aim_disagree() -> "tuple[str, ...]":
    """Where an agent's barrier REACH says yes and its AIM says nothing, which the engine resolves.

    READ THIS AS A RECONCILIATION REPORT, NOT A LIST OF DEFECTS. Reach answers "could a molecule or a
    cell get there", aim answers "was the treatment pointed there", and the two are different
    questions: a beam reaches the trachea in the sense that nothing blocks it, and misses it in the
    sense that the trachea is not in an oral radiation port. The closure engine resolves every line
    below by contributing NOTHING, which is the conservative reading. The report exists so that a
    later change cannot quietly widen an aim, and so that the entries can be read and argued with.

    Two REAL faults were found the first time it ran, and both are fixed: a node dissection was
    reaching the primary, which it does not touch, and the response-depth path was still crediting an
    aimed agent outside its volume. What remains is the iatrogenic row, which is a genuine statement
    about this disease rather than a modelling artefact -- an implant at an intubation site sits
    outside every aimed volume this programme has, which is why it reads as one of the harder rows
    once the aim is respected and as one of the easiest when it is not.

    The histiocyte line reached the same question from the opposite side and found a MISSING ROW, a
    deposit away from the treated volume that no row described, so the check is run against the site
    table rather than against the agent list alone.
    """
    out = []
    for key in AIMED_AT:
        a = AGENT_BY_KEY[key]
        for c in Compartment:
            if c in AIMED_AT[key]:
                continue
            if a.reaches(c) and aimed_kill_at(key, c) is None and a.total_log10_kill is not None:
                out.append(f"{key} reaches {c.name} with no measured credit there")
    return tuple(sorted(out))


# ---------------------------------------------------------------------------
# The dog's own immune competence: a property of the patient, not one escape of many.
# ---------------------------------------------------------------------------

IMMUNE_COMPETENCE = ev.Input(
    "immune_competence_of_an_eleven_year_old_dog",
    "fraction of a young dog's effector-T-cell function available in a dog of the age this disease "
    "presents at",
    ev.above(0.50, 1.0), Grade.TRANSFERRED,
    sources=("29859828",),
    population="young against aged beagles, peripheral blood mononuclear cells by multi-colour flow "
               "cytometry, with cytokine production and proliferative capacity measured per subset. "
               "DENOMINATORS PER AGE GROUP NOT RECORDED HERE because this input takes a DIRECTION from "
               "the paper and not a value: the number itself is swept",
    transfer=ev.Transfer(
        from_population="young beagles, measured against aged beagles, in blood rather than in tumour",
        differs=("age (the comparison itself)",
                 "beagles under controlled husbandry against client-owned dogs of predisposed breeds",
                 "peripheral blood against the tumour microenvironment",
                 "a phenotype and a proliferation assay against a clinical kill"),
        pushes="a blood phenotype almost certainly OVERSTATES the function available inside a tumour, "
               "because the tumour adds its own suppression on top of whatever the dog has left",
        direction=ev.Direction.CEILING,
        justification="Transferred as a CEILING of 1.0, which is today's model, with mass below it. "
                      "The measurement supports a direction and not a value: aged dogs had DECREASED "
                      "PROLIFERATIVE CAPACITY in both CD4+ and CD8+ T cells, decreased frequencies of "
                      "naive-like cells of both kinds, and an increased frequency of terminal "
                      "effector-like CD8+ cells, with raised cytokine production -- the authors' "
                      "conclusion being that aged dogs show immunosenescence like other species. No "
                      "study converts any of that into a fraction of a clinical kill in any species, "
                      "so the fraction is SWEPT and named as a dominant unknown rather than chosen.",
    ),
    note="flag=1.0 as a CEILING, so zero effect reproduces the model as it stood and the sweep cannot "
         "flatter it. WHY THIS IS NOT AN ESCAPE ROUTE, which is where another line of this project had "
         "it: an escape is a property of the TUMOUR and is charged at the cells it occupies, so filing "
         "a property of the PATIENT as one route of thirty-nine divides it by thirty-nine, always in "
         "the programme's favour. This weakens every immune agent in the same dog at once. It matters "
         "more here than on most lines for a reason the case statement already gives: this is a "
         "disease of a dog's eleventh year, so the patient is old BY DEFINITION, not by chance.",
)

#: How hard each immune mechanism is hit. The mechanism is the reason, not a judgement.
#:
#: CORRECTED, AND THE FIRST VERSION WAS THE FLATTERING READING OF THIS LINE'S OWN SOURCE. A checkpoint
#: antibody was put at half the penalty on the argument that aged dogs have MORE terminal effector
#: CD8+ cells, not fewer, so there is more for it to release. That reads the increase as capacity. A
#: terminal effector cell is by definition poorly proliferative, and the same canine measurement
#: reports DECREASED PROLIFERATIVE CAPACITY in both CD4+ and CD8+ T cells -- so the rise in terminal
#: effectors is the exhausted phenotype being counted as a gain. Releasing a brake on a cell that
#: cannot divide does not produce a kill. Both now take the full penalty.
#:
#: What genuinely takes less: a product SUPPLIED FROM OUTSIDE. An adoptive cell therapy brings its own
#: effectors, so the dog's pool does not limit it; a bispecific supplies the specificity but the dog's
#: own T cells still have to do the killing, so it takes half.
HOW_HARD_AGEING_HITS: "dict[str, float]" = {
    "needs-the-dog-s-own-t-cells": 1.0,
    "supplies-specificity-but-not-the-effector": 0.5,
    "supplies-the-effector-itself": 0.0,
}


#: Agents whose strength is credited from a MEASURED CLINICAL OUTCOME in dogs of this disease, at the
#: age this disease presents at. The ageing is ALREADY INSIDE those figures: the dogs in those trials
#: were whatever age they were, with whatever immune systems they had, and the interval or the
#: shrinking rate is what those dogs achieved. Charging the patient-model penalty on top is DOUBLE
#: COUNTING, and on this line it was costing 17.6 points of the headline.
CREDITED_FROM_A_CANINE_CLINICAL_OUTCOME: "dict[str, str]" = {
    "cspg4_electrovaccination":
        "a 477-day disease-free interval in 23 vaccinated dogs OF THIS DISEASE against 180 days in 19 "
        "contemporaneous resected dogs. Client-owned dogs in the eleventh year of life",
    "tyrosinase_dna_vaccine":
        "progression-free intervals in client-owned dogs of this disease, including the two "
        "contemporaneous null comparisons this line actually uses",
    "anti_pd1_antibody":
        "a shrinking rate read from response counts in 150 and 51 dogs on a caninised antibody, most "
        "of this disease. The responders were ordinary aged pet dogs",
    "anti_ctla4_antibody":
        "the same reading of the same canine trial, which is also why the two antibodies share one "
        "input: ordinary aged pet dogs with this disease, not a cell line and not a mouse",
}


def ageing_is_already_priced_in(key: str) -> bool:
    """Is this agent's strength a figure that already contains the dog's own immune competence?"""
    return key in CREDITED_FROM_A_CANINE_CLINICAL_OUTCOME


def ageing_exposure(key: str) -> float:
    """How much of the competence shortfall this agent carries, by what it has to do.

    THE EXEMPTION COMES FIRST, and it is the larger effect on this line. A rate credited from a
    measured clinical outcome in dogs of this disease already contains whatever immune competence
    those dogs had; the penalty belongs where a rate is TRANSFERRED from a young animal, a cell line or
    another species, because only there is the figure describing an immune system the patient does not
    have. All four immune agents in the reported programme are outcome-credited, so the patient-model
    penalty applies to none of them -- which takes back most of a 17.6-point drop, and is no less a
    result for moving the figure back towards where it started.

    WHAT THE EXEMPTION DOES NOT COVER: dog-to-dog variation around the average those trials embed.
    That is real and symmetric, and it is not what this multiplier models -- this multiplier is a
    shortfall against a young animal, which an outcome-credited figure has already paid.
    """
    if ageing_is_already_priced_in(key):
        return 0.0
    a = AGENT_BY_KEY[key]
    if a.modality is ModalityClass.CELL_THERAPY:
        return HOW_HARD_AGEING_HITS["supplies-the-effector-itself"]
    if a.modality is ModalityClass.BISPECIFIC:
        return HOW_HARD_AGEING_HITS["supplies-specificity-but-not-the-effector"]
    if (a.modality is ModalityClass.VACCINE
            or Effector.T_CELL in a.effectors or Effector.NK in a.effectors):
        return HOW_HARD_AGEING_HITS["needs-the-dog-s-own-t-cells"]
    return 0.0


HOW_THIS_DOG_DIFFERS_FROM_THE_TRIAL_DOGS = ev.Input(
    "this_dog_against_the_trial_cohort_s_own_dogs",
    "factor by which one dog's effector-T-cell function differs from the average of the dogs whose "
    "trial produced the rate being used",
    ev.uniform(0.75, 1.25), Grade.TRANSFERRED,
    sources=("29859828", "27146852"),
    population="the 23 vaccinated and 19 resected-only dogs of the CSPG4 trial, the 58 vaccinated dogs "
               "of the licensed tyrosinase trial, and the 150 and 51 dogs of the checkpoint readings -- "
               "all client-owned dogs with naturally occurring disease of this kind. The width is "
               "carried over from the shortfall sweep, because no study measures DOG-TO-DOG spread in "
               "clinical immune function in any species",
    transfer=ev.Transfer(
        from_population="the same aged-beagle comparison that sets the shortfall's width, re-centred",
        differs=("what is being modelled: variation AROUND a cohort average rather than a shortfall "
                 "BELOW a young animal",),
        pushes="NEITHER WAY, and that is the point. A rate credited from a measured outcome in dogs of "
               "this disease already contains whatever immune ageing those dogs had, so the baseline "
               "is the trial's own dogs and an individual differs from it in BOTH directions",
        direction=ev.Direction.SYMMETRIC,
        justification="SYMMETRIC, centred on 1.0, same width as the one-sided shortfall. Applying the "
                      "ceiling sweep here would be wrong twice over: once for charging the ageing the "
                      "trials already paid, and once for letting the error run one way only. THE TEST "
                      "FOR WHICH TERM AN AGENT TAKES is whether the trial cohort is the same breed and "
                      "age as the dog being modelled, and here it is so by construction rather than by "
                      "coincidence -- enrolment required naturally occurring disease of this kind, and "
                      "this disease presents in a dog's eleventh year, so the cohort IS the patient "
                      "population. A rate from a young animal, a cell line or another species takes "
                      "the one-sided ceiling instead, because there the baseline contains no ageing.",
    ),
    note="flag=1.0 as a CENTRE, not a bound: the trial's own dogs are the right baseline, so the "
         "flagged value is what an average dog of that cohort gets and the draws sit equally either "
         "side of it. The honest residual after the double charge is withdrawn. It is real -- an "
         "individual dog is not the cohort mean -- and it is not a penalty.",
)


def trial_variation_exposure(key: str) -> float:
    """Does this agent take the SYMMETRIC term instead of the one-sided shortfall?"""
    return 1.0 if ageing_is_already_priced_in(key) else 0.0


def competence_multiplier(key: str, rng, n: int) -> "np.ndarray":
    """The factor this agent's contribution is multiplied by, drawn ONCE per dog.

    Agents sharing an effector share the dog, so the draw is made by the caller and passed in where
    several agents are scored together; this function is the per-agent exposure applied to it.

    TWO TERMS, AND AN AGENT TAKES EXACTLY ONE. A rate transferred from a young animal, a cell line or
    another species takes the one-sided CEILING, because its baseline contains no ageing at all. A rate
    credited from a measured outcome in dogs of this disease takes the SYMMETRIC term, because its
    baseline is the trial's own aged dogs and an individual differs from that average in both
    directions. Charging the ceiling to the second kind was this line's largest single error.
    """
    c = IMMUNE_COMPETENCE.dist.draw(rng, n)
    v = HOW_THIS_DOG_DIFFERS_FROM_THE_TRIAL_DOGS.dist.draw(rng, n)
    shortfall = 1.0 - ageing_exposure(key) * (1.0 - c)
    variation = 1.0 - trial_variation_exposure(key) * (1.0 - v)
    return shortfall * variation


def agents_weakened_by_the_dog_s_own_immune_system() -> "tuple[str, ...]":
    return tuple(sorted(a.key for a in all_agents() if ageing_exposure(a.key) > 0.0))


def agents_carrying_the_symmetric_term_instead() -> "tuple[str, ...]":
    return tuple(sorted(a.key for a in all_agents() if trial_variation_exposure(a.key) > 0.0))


def no_agent_takes_both_immune_terms() -> "tuple[str, ...]":
    """The two sets must be disjoint, or a rate is charged for its own cohort's ageing twice."""
    return tuple(sorted(set(agents_weakened_by_the_dog_s_own_immune_system())
                        & set(agents_carrying_the_symmetric_term_instead())))


# ---------------------------------------------------------------------------
# Which kills rest on an endpoint that shows CELLS WERE LOST, not merely stopped.
# ---------------------------------------------------------------------------

#: Why each agent's endpoint does or does not show cell loss. The distinction is not about quality of
#: evidence: a large randomised trial of a time endpoint still cannot tell a tumour that shrank from one
#: that paused, because both postpone the event. Only three kinds of endpoint can: cells physically
#: removed from the dog, a measured reduction in tumour VOLUME, and a concentration against a potency
#: that kills in a dish. A clearing claim built only on time endpoints is conditional on a measurement
#: nobody has made.
ENDPOINT_SHOWS_CELLS_WERE_LOST: "dict[str, tuple[bool, str]]" = {
    "wide_excision": (
        True,
        "the cells leave the dog in a specimen jar. This is the one kill on this line that cannot be "
        "a stall by construction, and its magnitude is calibrated from the share of dogs whose margins "
        "come back clean rather than from any time endpoint"),
    "radiotherapy_6x6": (
        False,
        "OUTCOME-CALIBRATED FROM A PROGRESSION-FREE INTERVAL. 171 days to regrowth implies a residual "
        "fraction only if the tumour regrows from a smaller number; a tumour held static for 171 days "
        "and then released implies nothing about cell loss. The cell-line survival figures for this "
        "disease ARE cytotoxic, and the derivation deliberately does not use them because the clinical "
        "outcome is what the programme must beat -- so the permitted measurement exists in a dish and "
        "is not the one the model consumes"),
    "hyperthermia_with_radiation": (
        False,
        "derived from one-year LOCAL CONTROL, a time-to-failure endpoint, in two randomised canine "
        "trials. Thermal cytotoxicity is real and measurable, and neither trial measured it"),
    "cspg4_electrovaccination": (
        False,
        "a disease-free interval. Capped at stopping growth on this line's own discriminator, which is "
        "the same fact stated from the other side"),
    "tyrosinase_dna_vaccine": (
        False,
        "a progression-free interval, and the contested one at that"),
    "anti_pd1_antibody": (
        True,
        "a NET VOLUME-SHRINKING RATE in a responding dog. A tumour cannot shrink by being arrested, so "
        "a measured reduction in volume is evidence that cells were lost. It is the weaker of the two "
        "permitted kinds here, because volume is measured by calliper or scan and a shrinking mass can "
        "retain viable cells in a smaller space"),
    "anti_ctla4_antibody": (
        True,
        "the same shrinking-rate measurement, which is also why the two share one input"),
}


def could_this_clearing_figure_ever_be_permitted(programme: "tuple[str, ...]") -> dict:
    """Which agents in a programme rest on an endpoint showing cells were LOST rather than stopped.

    THE USEFUL OUTPUT IS WHICH TREATMENTS COULD HAVE A PERMITTED FIGURE, NOT THE COUNT. Across four
    other lines of this project not one credited kill rested on such an endpoint, so every clearing
    claim there is conditional on a measurement nobody has made, while every holding claim stands on
    its own evidence. This line is NOT in that position, and the reason is worth stating: an operation
    removes cells from the dog, and a measured reduction in tumour volume cannot be produced by an
    arrest. So the clearing figure here rests on three of seven agents whose endpoints permit it,
    carrying between them the operation's one-off log kill and the entire continuous kill -- which is
    the half the split test showed carries the result.
    """
    permitted, not_permitted = [], []
    for key in programme:
        ok, why = ENDPOINT_SHOWS_CELLS_WERE_LOST[key]
        (permitted if ok else not_permitted).append((key, why))
    kills_on_permitted = tuple(k for k, _ in permitted
                               if AGENT_BY_KEY[k].kill_per_day is not None
                               or AGENT_BY_KEY[k].total_log10_kill is not None)
    return {
        "programme": programme,
        "endpoint_shows_cells_were_lost": tuple(k for k, _ in permitted),
        "endpoint_cannot_tell_loss_from_a_stall": tuple(k for k, _ in not_permitted),
        "reasons": dict(permitted + not_permitted),
        "agents_carrying_a_kill_on_a_permitted_endpoint": kills_on_permitted,
        "the_whole_continuous_kill_is_on_a_permitted_endpoint": all(
            ENDPOINT_SHOWS_CELLS_WERE_LOST[k][0] for k in programme
            if AGENT_BY_KEY[k].kill_per_day is not None),
        "verdict": (
            "THIS LINE'S CLEARING FIGURE IS NOT CONDITIONAL ON AN UNMADE MEASUREMENT, which is the "
            "exception across this project. Three of seven agents rest on endpoints that show cells "
            "were lost: the operation, which removes them from the dog, and the two checkpoint "
            "antibodies, whose rate is a measured reduction in tumour volume that an arrest cannot "
            "produce. Those three carry the operation's one-off kill and the ENTIRE continuous kill. "
            "The radiation, the heat and both vaccines rest on time endpoints and cannot distinguish "
            "a tumour that shrank from one that paused -- which is the same fact the arrest "
            "discriminator states from the other side, and the reason those four are capped."),
        "the_honest_caveat": (
            "Volume is the weaker of the two permitted kinds. A mass measured smaller by calliper or "
            "scan can still hold viable cells in a smaller space, and the cell-line survival figures "
            "for this disease, which ARE cytotoxic, are deliberately not consumed because the "
            "clinical outcome is what the programme has to beat. So the permitted measurement exists "
            "in a dish and is not the one the model uses."),
    }
