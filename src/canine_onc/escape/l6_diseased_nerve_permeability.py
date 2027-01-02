"""A hypothesis that the nerve arm's blocking term was evaluated on a healthy nerve. It was not.

Report 133 priced the peripheral-nerve arm with six terms and left two unmet, both reducing to
"an opsonin must cross into the endoneurium of a nerve trunk". Report 146 removed those two by
moving recognition onto the effector. While writing that report an apparent internal contradiction
surfaced, and this module tests it.

The hypothesis
--------------
Report 133's term 2 credits PMID 29153611 for resident endoneurial macrophages sufficing for
**antibody-initiated** demyelination, while its term 6 says an opsonin **cannot reach** the
endoneurium. If the antibody in that experiment was given systemically, the platform's own cited
evidence would contradict its own blocking term, and the whole receptor-carrying detour of report
146 would be unnecessary: an anti-CD20 opsonin would simply reach the target, the
antibody-directed bracket of 0.3304-1.0477/day would apply to the mechanism it was derived from with
no efficiency transfer at all, and the arm would close on the platform's existing numbers.

The administration route checks out. PMID 29153611 is **passive transfer of peripheral-nerve-myelin
specific serum antibodies**, indexed under *Immunization, Passive* and *Blood-Nerve Barrier*, and it
produced nerve conduction block and endoneurial demyelination. A systemically delivered opsonin did
reach endoneurial targets to functional effect.

Human neurolymphomatosis agreed. PMID 32492544 (Murthy et al., World Neurosurg 2020) states that MRI
in neurolymphomatosis "will usually show nonspecific findings of enlarged, **contrast-enhancing**
nerves", and PMID 30741017 reports a primary trigeminal case diagnosed on gadolinium-enhanced MRI.
Contrast crossing into an involved nerve is barrier disruption, measured in the compartment.

The refutation, and it is canine
---------------------------------
**PMID 40702997 (Muller et al., J Vet Intern Med 2025) -- the single canine neurolymphomatosis case
this platform already cites -- reports that "CT and MRI revealed no relevant abnormalities", and on
repeat imaging "solely showed a reduced ventral subarachnoid and epidural space (Th11-L2) and mild
enlargement of the central canal". Post mortem the same animal had "marked intraspinal-subdural and
intraneural, as well as intra-ganglionic, infiltration by large lymphocytes".** A nerve massively
infiltrated at necropsy imaged as normal in life.

PMID 24419974 (Ueno et al., J Vet Med Sci 2014) is the second canine case: MRI showed the radial
nerves and caudal brachial plexus **swollen**, with no enhancement reported, and lomustine plus
irradiation was **ineffective**; necropsy found extension into the subarachnoid space, liver,
pancreas, kidneys and a thoracic mass.

So the hypothesis fails where it has to succeed. The human literature says the involved nerve usually
enhances; in the two canine cases enhancement is not reported, and in the one with an explicit
imaging description the nerve looked normal while harbouring marked intraneural infiltration.
Invariant 2 makes canine the reference and forbids substituting the human finding, so the transfer is
**refused**, and :func:`why_the_transfer_is_refused` states that rather than averaging the two.

What this module does NOT claim
-------------------------------
Neither canine report states that gadolinium was administered and produced no enhancement. The honest
reading is that **enhancement was not reported**, which is weaker than a negative contrast study and
is recorded as such in :func:`canine_neurolymphomatosis_imaging`. Two case reports are also a stratum,
not a population: report 040's rule applies and the claim is scoped accordingly. The hypothesis is
refuted on the available canine evidence; it is not proven false.

Report 133's term 6 is confirmed, and for a better reason than it had
---------------------------------------------------------------------
Term 6 previously rested on an anatomical argument: PMID 1960538's fenestrated ganglionic vessels
versus non-fenestrated nerve trunks. It now also rests on canine in-life imaging of the disease
itself. That is a stronger basis for the same conclusion, which is the useful product of a refuted
hypothesis.

The extrusion mechanism does not rescue it either
--------------------------------------------------
PMID 32492544's unifying theory has malignant cells fill the intraneural space, "extrude at a weak
spot of the nerve", then fill the subparaneurial space -- maximal at branch and junction points in a
crescendo-decrescendo pattern. Extrusion is egress, and report 120 proved egress can only lower the
requirement, so it helps. But it relocates part of the burden rather than all of it: the intraneural
fraction is what remains, and report 120's own rule is that the **least accessible sub-population
sets the requirement**. :func:`extrusion_relocates_part_of_the_burden` prices that: extrusion is a
reason the compartment is not sealed, not a reason it is empty.

Consequences for report 146
---------------------------
Report 146's third horn was presented as the route that dissolves the opsonin-delivery term. This
module's negative result makes it **the only route left**, not an alternative to a simpler one: with
an opsonin unable to be shown reaching the canine endoneurium, recognition carried on the effector
is the sole remaining way to supply report 133's terms 5 and 6. That raises the value of report 146's
29.96% efficiency requirement and does not meet it.

A second canine therapeutic failure, inventoried
-------------------------------------------------
PMID 24419974's lomustine-plus-irradiation failure is a canine negative in this exact compartment,
alongside the lomustine failure at CNS progression that report 105 already carries (PMID 41495378).
:func:`canine_therapeutic_failures_in_this_compartment` lists both, because a route with two
independent canine failures and no canine success is not a route this platform should price
optimistically.

Limitations
-----------
- Two canine case reports with imaging. That is the entire canine evidence base for this question,
  and n = 2 cannot establish what fraction of canine neurolymphomatosis enhances.
- Neither case states that contrast was given; absence of reported enhancement is weaker evidence
  than a negative contrast study.
- PMID 29153611 is rat autoimmune neuritis, where the barrier is disrupted by autoimmunity rather
  than by tumour. Transfer to a neoplastic lesion is not made here; it is the hypothesis this module
  tested and could not support.
- The module registers no route, moves no verdict, and prices no new arm. It records a refutation.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY

__all__ = [
    "THE_HYPOTHESIS",
    "ImagingObservation",
    "canine_neurolymphomatosis_imaging",
    "canine_therapeutic_failures_in_this_compartment",
    "decide_diseased_nerve_permeability",
    "diseased_nerve_permeability_claim",
    "extrusion_relocates_part_of_the_burden",
    "human_neurolymphomatosis_imaging",
    "report_133_term_6_is_confirmed",
    "the_systemic_antibody_did_reach_the_endoneurium",
    "what_this_leaves_for_report_146",
    "why_the_transfer_is_refused",
]


THE_HYPOTHESIS: str = (
    "That report 133's term 6 -- an opsonin cannot reach the endoneurium of a nerve trunk -- was "
    "evaluated on a healthy nerve, whereas the compartment that matters is a nerve infiltrated by "
    "lymphoma, in which the blood-nerve barrier is disrupted by the disease itself. If true, an "
    "anti-CD20 opsonin would reach the target, the antibody-directed bracket of 0.3304-1.0477/day "
    "would apply to the mechanism it was derived from with no efficiency transfer, and the nerve "
    "arm would close on numbers the platform already holds."
)


@dataclass(frozen=True)
class ImagingObservation:
    """One imaging observation, and what it does and does not establish."""

    source: str
    species: str
    finding: str
    enhancement_reported: bool
    infiltration_confirmed_at_necropsy: bool

    def __post_init__(self) -> None:
        if not self.source or not self.species:
            raise ValueError("an observation must name its source and species")

    @property
    def supports_the_hypothesis(self) -> bool:
        """Only a reported enhancement supports barrier disruption in the involved nerve."""
        return self.enhancement_reported


def the_systemic_antibody_did_reach_the_endoneurium() -> dict[str, object]:
    """The internal contradiction is real: PMID 29153611's antibody was given systemically."""
    return {
        "source": "PMID 29153611",
        "species": "rat (Lewis), experimental autoimmune neuritis",
        "administration": "passive transfer of peripheral-nerve-myelin specific serum antibodies",
        "mesh_confirms": ("Immunization, Passive", "Blood-Nerve Barrier"),
        "effect": "nerve conduction block and endoneurial demyelination via resident macrophages",
        "so_an_opsonin_reached_the_endoneurium": True,
        "but_the_barrier_was_disrupted_by": "autoimmunity, not tumour",
        "why_that_matters": (
            "the transfer this module tested is from autoimmune barrier disruption to neoplastic "
            "barrier disruption; the canine imaging below is what decides it, and it decides "
            "against"
        ),
    }


def human_neurolymphomatosis_imaging() -> tuple[ImagingObservation, ...]:
    """The human literature, which supports the hypothesis."""
    return (
        ImagingObservation(
            source="PMID 32492544",
            species="human",
            finding="MRI 'will usually show nonspecific findings of enlarged, contrast-enhancing "
            "nerves'",
            enhancement_reported=True,
            infiltration_confirmed_at_necropsy=False,
        ),
        ImagingObservation(
            source="PMID 30741017",
            species="human",
            finding="primary trigeminal neurolymphomatosis diagnosed on gadolinium-enhanced MRI "
            "with a mass lesion in Meckel's cave",
            enhancement_reported=True,
            infiltration_confirmed_at_necropsy=False,
        ),
    )


def canine_neurolymphomatosis_imaging() -> tuple[ImagingObservation, ...]:
    """The canine literature, which refutes it. This is the whole canine evidence base."""
    return (
        ImagingObservation(
            source="PMID 40702997",
            species="canine",
            finding="'CT and MRI revealed no relevant abnormalities'; repeat MRI 'solely showed a "
            "reduced ventral subarachnoid and epidural space (Th11-L2) and mild enlargement of the "
            "central canal'",
            enhancement_reported=False,
            infiltration_confirmed_at_necropsy=True,
        ),
        ImagingObservation(
            source="PMID 24419974",
            species="canine",
            finding="MRI showed the right radial nerves and caudal brachial plexus swollen; no "
            "enhancement reported; lomustine plus irradiation ineffective",
            enhancement_reported=False,
            infiltration_confirmed_at_necropsy=True,
        ),
    )


def why_the_transfer_is_refused() -> dict[str, object]:
    """Canine is the reference. The human finding is not substituted for the canine one."""
    canine = canine_neurolymphomatosis_imaging()
    human = human_neurolymphomatosis_imaging()
    return {
        "human_observations_supporting": sum(1 for o in human if o.supports_the_hypothesis),
        "canine_observations_supporting": sum(1 for o in canine if o.supports_the_hypothesis),
        "canine_observations_total": len(canine),
        "the_decisive_case": (
            "PMID 40702997: marked intraneural and intra-ganglionic infiltration at necropsy, and "
            "no relevant abnormality on CT or MRI in life. A nerve full of lymphoma imaged as "
            "normal."
        ),
        "invariant_2": (
            "canine is the reference and human data is transfer input only; a human enhancement "
            "pattern is not substituted for canine imaging that does not show it"
        ),
        "verdict": "HYPOTHESIS REFUTED ON THE CANINE EVIDENCE",
        "what_is_not_claimed": (
            "neither canine report states that gadolinium was administered and produced no "
            "enhancement; absence of reported enhancement is weaker than a negative contrast study, "
            "and n = 2 cannot establish an enhancing fraction"
        ),
    }


def extrusion_relocates_part_of_the_burden() -> dict[str, object]:
    """PMID 32492544's three-phase theory is egress, which helps but does not empty the nerve."""
    return {
        "mechanism": (
            "malignant cells fill the intraneural space, extrude at a weak spot of the nerve "
            "(maximal at branch and junction points), then fill the subparaneurial space in a "
            "crescendo-decrescendo pattern"
        ),
        "source": "PMID 32492544",
        "this_is_egress": True,
        "report_120_result": "egress can only lower the requirement, never raise it",
        "but": (
            "extrusion relocates part of the burden, not all of it. The intraneural fraction is "
            "what remains, and report 120's own rule is that the least accessible sub-population "
            "sets the requirement"
        ),
        "net": (
            "a reason the compartment is not sealed, not a reason it is empty; the structural "
            "requirement is unchanged"
        ),
        "species": "human; no canine extrusion pattern is described in either canine case",
    }


def report_133_term_6_is_confirmed() -> dict[str, object]:
    """The refuted hypothesis leaves term 6 standing on a better basis than it had."""
    return {
        "term": "opsonin delivery to the endoneurium of a nerve trunk",
        "previously_rested_on": (
            "an anatomical argument: PMID 1960538's fenestrated ganglionic vessels versus "
            "non-fenestrated nerve trunks"
        ),
        "now_also_rests_on": (
            "canine in-life imaging of the disease itself: PMID 40702997's infiltrated nerve "
            "imaged as normal"
        ),
        "status": "CONFIRMED, on a stronger basis",
        "useful_product_of_a_refuted_hypothesis": True,
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
    }


def canine_therapeutic_failures_in_this_compartment() -> tuple[dict[str, str], ...]:
    """Two independent canine failures, no canine success. Inventoried, not averaged away."""
    return (
        {
            "source": "PMID 24419974",
            "regimen": "lomustine plus irradiation",
            "outcome": "ineffective; necropsy showed extension into the subarachnoid space, liver, "
            "pancreas, kidneys and a thoracic mass",
            "new_in_this_report": "yes",
        },
        {
            "source": "PMID 41495378",
            "regimen": "lomustine added at CNS progression",
            "outcome": "did not rescue",
            "new_in_this_report": "no -- report 105 already carries it",
        },
    )


def what_this_leaves_for_report_146() -> dict[str, object]:
    """The negative result promotes report 146's third horn from alternative to only route."""
    return {
        "before": (
            "report 146's receptor-carrying effector was one way to dissolve the opsonin-delivery "
            "term, and a systemically delivered anti-CD20 opsonin looked like a simpler one"
        ),
        "after": (
            "the simpler route cannot be shown to work in dogs, so recognition carried on the "
            "effector is the sole remaining way to supply report 133's terms 5 and 6"
        ),
        "effect_on_the_requirement": (
            "it raises the value of report 146's 29.96% retained-efficiency requirement and does "
            "not meet it"
        ),
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
    }


def decide_diseased_nerve_permeability() -> dict[str, object]:
    """Decide the hypothesis. It is refuted, and the refutation is the output."""
    refusal = why_the_transfer_is_refused()
    return {
        "hypothesis": THE_HYPOTHESIS,
        "internal_contradiction_was_real": the_systemic_antibody_did_reach_the_endoneurium()[
            "so_an_opsonin_reached_the_endoneurium"
        ],
        "human_evidence_supports_it": True,
        "canine_evidence_supports_it": False,
        "verdict": refusal["verdict"],
        "report_133_term_6": "CONFIRMED, on a stronger basis",
        "canine_failures_in_this_compartment": len(
            canine_therapeutic_failures_in_this_compartment()
        ),
        "new_canine_failure_inventoried": 1,
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "negative_result": True,
    }


def diseased_nerve_permeability_claim() -> Claim:
    """The graded claim. A stratum, not a population: two case reports (report 040's rule)."""
    return Claim(
        name="the diseased-nerve permeability hypothesis, refuted on canine imaging",
        statement=(
            "An opsonin given systemically does reach endoneurial targets to functional effect in "
            "an inflamed nerve (PMID 29153611, rat autoimmune neuritis, passive transfer), and human "
            "neurolymphomatosis usually shows contrast-enhancing nerves (PMID 32492544, PMID "
            "30741017), so the blood-nerve barrier of an involved nerve is disrupted in that "
            "species. The canine evidence does not support the same inference: in the only canine "
            "neurolymphomatosis case with a described imaging work-up, CT and MRI showed no "
            "relevant abnormality while necropsy showed marked intraneural and intra-ganglionic "
            "infiltration (PMID 40702997), and the second canine case reports swollen nerves with "
            "no enhancement and a failed lomustine-plus-irradiation course (PMID 24419974). Canine "
            "is the reference species, so the transfer is refused and report 133's sixth term -- "
            "opsonin delivery to the endoneurium of a nerve trunk -- is confirmed rather than "
            "overturned, now on canine in-life imaging as well as on vascular anatomy."
        ),
        provenance=Provenance(
            grade=Grade.CONTRADICTED,
            source=(
                "PMID 40702997 and PMID 24419974 (canine neurolymphomatosis imaging and outcome); "
                "PMID 32492544 and PMID 30741017 (human neurolymphomatosis enhancement and the "
                "three-phase extrusion theory); PMID 29153611 (passive antibody transfer reaching "
                "the endoneurium in rat autoimmune neuritis); PMID 1960538 (fenestrated ganglionic "
                "versus non-fenestrated trunk vasculature)"
            ),
            note=(
                "Neither canine report states that gadolinium was administered and produced no "
                "enhancement, so this is absence of reported enhancement rather than a negative "
                "contrast study. The hypothesis is refuted on the available canine evidence; it is "
                "not proven false."
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the two published canine neurolymphomatosis cases with an imaging work-up are the "
                "entire canine evidence base for this question; the fraction is one of that "
                "evidence base and emphatically not one of the canine neurolymphomatosis "
                "population, which n = 2 cannot characterise"
            ),
            stipulated_inputs=(
                (
                    "that reported imaging in a case report reflects what was looked for; a nerve "
                    "lesion can be missed on a study not targeted at it"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "negative-result", "refutation", "canine-reference", "report-147"),
    )
