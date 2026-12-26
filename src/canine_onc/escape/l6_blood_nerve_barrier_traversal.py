"""Report 210 refuted the tumour's arrival as evidence of a route. The immune cells are measured.

Report 210's ``the_endoneurium_is_not_reached_by_trafficking_evidence`` tested one inference and
refuted it: *lymphoma cells are inside the canine endoneurium, therefore a lymphoid trafficking
route across the blood-nerve barrier exists in dogs*. The refutation holds and is not disturbed
here. Its first ground was that the documented pathomechanism for tumour in nerve is **perineural
spread along a dominant nerve toward the spinal canal and circumdural extension** (PMID 32468322)
-- contiguous spread along and around existing sheaths, where a cell never crosses the barrier at
all.

**That ground is about the tumour's route, and it says nothing about an immune cell's.** A clone
creeping along the perineurium from the spinal canal and a lymphocyte extravasating from an
endoneurial venule are different journeys, and refuting the first leaves the second untested.
Report 210 named the cell-class problem explicitly -- "carrying the malignant clone's trafficking
over to a therapeutic effector would be a transfer between cell classes: the malignant clone's
adhesion and chemokine repertoire is not the effector's" -- and did not commit it, "because the
premise fails first". This module tests the premise report 210 did not reach.

The canine evidence, measured and phenotyped
--------------------------------------------
Three canine nerve-pathology series, none of them previously in this package:

* **PMID 27743643** (Gross *et al.*, *Neuromuscul Disord* 2016, doi:10.1016/j.nmd.2016.08.015). A
  multi-centre nerve-biopsy series in dogs and cats with Guillain-Barre-like polyradiculoneuropathy
  -- coonhound paralysis -- screening tissue for "distribution of immune cells, targeted fibre
  components and segregating non-inflammatory lesions". Immune responses were directed at
  **Schmidt-Lanterman clefts, the paranode-node complex, or both**, and four infiltrative subtypes
  were distinguished. Those targets are *intra-fibre* structures: an infiltrate engaging a
  paranode or a Schmidt-Lanterman cleft is inside the endoneurium at the level of individual
  myelinated fibres, not in the epineurium or along the perineurial sheath. The authors note that
  "[n]atural development and clinical manifestation of large animal dysimmune neuropathy may
  reflect human Guillain-Barre syndrome more accurately than experimental models".
* **PMID 12102209** (Panciera *et al.*, *Vet Pathol* 2002, doi:10.1354/vp.39-1-146). A necropsied
  dog with polyradiculoneuritis and ganglionitis in which the infiltrate "consisted predominantly
  of **macrophages and B and T lymphocytes** that were **phenotypically confirmed by
  immunostaining**".
* **PMID 12243475** (Porter *et al.*, *Vet Pathol* 2002, doi:10.1354/vp.39-5-598). A dog with
  ganglioradiculitis characterised by "mononuclear inflammatory infiltration of peripheral ganglia
  and spinal nerve roots", the infiltrating cells "primarily **T lymphocytes**".

So cells of the effector's own lineage classes -- T, B and macrophage -- are measured inside the
canine endoneurium, nerve roots and ganglia, phenotyped by immunostaining, with intra-fibre
targets. **The existence claim report 210's refutation left shut is answered, and answered in the
target species.**

Why that does not close the conjunct, stated before anything else is said about it
----------------------------------------------------------------------------------
Three reasons, each load-bearing, and the first is fatal on its own.

1. **The route is inflammation-conditional, and the transfer direction is adverse.** In
   Guillain-Barre-like disease the blood-nerve barrier is breached *by the disease process* --
   adhesion-molecule upregulation on endoneurial venules, cytokine-driven chemotaxis. These series
   measure the route in animals whose barrier the autoimmune process has already opened. An
   effector administered to a dog with lymphoma faces an **intact** barrier unless something opens
   it. The evidence therefore shows the route *can* open, not that it *is* open, and it transfers
   in the direction that over-states baseline access.
2. **No rate.** Report 210's requirement is an engagement FRACTION, ``REQUIRED_NERVE_ENGAGEMENT =
   0.702128``, imported here rather than restated. Histology series supply no cells per square
   millimetre, no kinetics and no engaged-fibre fraction. Existence is not magnitude -- report 210
   said so about the inference it refuted, and it is just as true of the one it did not.
3. **The cell-class transfer is shortened, not eliminated.** Report 210's seventh transfer class
   was from the malignant clone to a therapeutic effector. This evidence replaces that with a
   transfer from a **polyclonal autoreactive** T/B/macrophage infiltrate to a **CD19/CD20-directed
   engineered construct**. That is a much shorter step -- both are immune effectors using
   lymphocyte trafficking machinery, rather than one being a tumour -- but it is a step, and the
   construct's own adhesion and chemokine repertoire is unmeasured in nerve.

**``binding_stratum_served`` stays UNMET and L6 stays PARTIAL.** What changes is *why* it is
unmet: from "no evidence the route exists" to "the route is measured in dogs under inflammation,
and neither the baseline rate nor the induced rate is measured". That is a narrowing of an open
conjunct, not a closure, and it is recorded as such.

Conjoined with report 147, the requirement gets HARDER
-------------------------------------------------------
``l6_diseased_nerve_permeability`` (report 147) already asked whether the barrier is disrupted in a
lymphoma-infiltrated nerve and **refused the transfer on canine grounds**: PMID 40702997, the one
canine neurolymphomatosis case with an explicit imaging description, reported "CT and MRI revealed
no relevant abnormalities" while post mortem the same animal had "marked intraspinal-subdural and
intraneural, as well as intra-ganglionic, infiltration by large lymphocytes". A nerve massively
infiltrated at necropsy imaged as normal in life, and the human finding that involved nerves
usually enhance was refused under invariant 2.

Read on their own, three canine series showing lymphocytes inside nerve invite the conclusion that
the compartment is reachable. **Read with report 147 they say the opposite**: reachable under
inflammation, and the disease does not supply the inflammation. So an induced opening is **not an
optional enhancement to the trafficking arm but a precondition for it**, and no arm in the package
supplies one for the blood-nerve barrier. ``the_combination_is_a_precondition_not_an_enhancement``
states the direction of this finding as HARDER, explicitly, because the opposite reading is the
tempting one.

The one thing it does upgrade is the species of the conditional claim. Report 133's
endoneurial-access datum is PMID 29153611 -- passive transfer of peripheral-nerve-myelin-specific
serum antibodies producing conduction block and endoneurial demyelination -- a **rat**
autoimmune-neuritis model. These three series establish the same conditional access in the target
species, with immunophenotyping and intra-fibre targets. Under invariant 2 that replaces a transfer
with a target-species datum, for the conditional claim and for nothing else: not for the magnitude,
which is unmeasured in rat and dog alike, and not for the disease, which is autoimmune neuropathy
in both.

The combination nobody priced, and why naming it is not pricing it
-------------------------------------------------------------------
The evidence names a specific combination: **open the blood-nerve barrier, then traffic the
effector.** The package has an arm class for exactly this shape -- ``l6_barrier_modulation``,
built on a canine result where low-frequency focused ultrasound with microbubbles opened the
barrier across half a brain in ten aged beagles, permeability up in all ten, mean enhancement
19 +/- 11% (PMID 28912896).

**That is a different barrier at a different site.** The blood-brain barrier in brain parenchyma
and the blood-nerve barrier in peripheral nerve are distinct structures -- the second formed by
endoneurial capillary tight junctions plus the perineurium, and famously deficient at dorsal root
ganglia and nerve roots where the first has no analogue. Spending the brain result on the nerve
would be a **compartment-class transfer**, report 209's class, and it is refused here for the same
reason report 210 refused to spend report 209's leptomeningeal detachment rate on the binding
stratum.

And the magnitude does not reach even if the transfer were allowed. A 19% permeability
enhancement is not a 0.702128 engagement fraction: they are not the same quantity, and taken at
face value the canine BBB figure falls **3.6954x** short of the requirement at its mean and
**2.3404x** short at the top of its +/- 11% range. So the combination this evidence names is not
obviously sufficient, which is the honest reading of it and is why it is named rather than priced.

Limitations are in LIMITATIONS.md. Nothing here is measured in a dog with lymphoma, no engagement
fraction is measured anywhere, and no route status moves.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_arm_access_resolution import REQUIRED_NERVE_ENGAGEMENT
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BBB_ENHANCEMENT_IS_NOT_AN_ENGAGEMENT_FRACTION",
    "CANINE_BBB_ENHANCEMENT",
    "REPORT_147_SHOWS_THE_CONDITION_IS_UNMET_IN_THE_ACTUAL_DISEASE",
    "SPENDING_THE_BRAIN_RESULT_ON_THE_NERVE_IS_A_COMPARTMENT_CLASS_TRANSFER",
    "THE_PREMISE_REPORT_210_DID_NOT_TEST",
    "THE_ROUTE_IS_INFLAMMATION_CONDITIONAL",
    "THE_TRANSFER_IS_SHORTENED_NOT_ELIMINATED",
    "EndoneurialEvidence",
    "blood_nerve_barrier_traversal_claim",
    "canine_endoneurial_evidence",
    "decide_blood_nerve_barrier_traversal",
    "sweep_induced_engagement",
    "the_bbb_result_is_a_different_barrier",
    "the_combination_is_a_precondition_not_an_enhancement",
    "the_combination_nobody_priced",
    "the_conjunct_stays_unmet",
    "what_changes_is_why_it_is_unmet",
    "what_the_traversal_evidence_does_not_establish",
]

#: Mean and standard deviation of the canine focused-ultrasound BBB permeability enhancement
#: (PMID 28912896), as ``l6_barrier_modulation`` already records it. Held here only to show that
#: it is the WRONG QUANTITY for report 210's requirement, never to spend it on the nerve.
CANINE_BBB_ENHANCEMENT: tuple[float, float] = (0.19, 0.11)

THE_PREMISE_REPORT_210_DID_NOT_TEST: str = (
    "Report 210 refuted 'lymphoma cells are inside the canine endoneurium, therefore a lymphoid "
    "trafficking route exists', on the ground that the documented pathomechanism for tumour in "
    "nerve is perineural and circumdural contiguous spread (PMID 32468322). That ground is about "
    "the TUMOUR's route. A clone creeping along the perineurium from the spinal canal and a "
    "lymphocyte extravasating from an endoneurial venule are different journeys; refuting the "
    "first leaves the second untested. Report 210 named the cell-class transfer and declined to "
    "commit it 'because the premise fails first'. This is the premise it did not reach."
)

THE_ROUTE_IS_INFLAMMATION_CONDITIONAL: str = (
    "FATAL ON ITS OWN. In Guillain-Barre-like disease the blood-nerve barrier is breached BY THE "
    "DISEASE PROCESS -- adhesion-molecule upregulation on endoneurial venules, cytokine-driven "
    "chemotaxis. These series measure the route in animals whose barrier the autoimmune process "
    "has already opened. An effector given to a dog with lymphoma faces an INTACT barrier unless "
    "something opens it. The evidence shows the route CAN open, not that it IS open, and it "
    "transfers in the direction that over-states baseline access."
)

REPORT_147_SHOWS_THE_CONDITION_IS_UNMET_IN_THE_ACTUAL_DISEASE: str = (
    "l6_diseased_nerve_permeability (report 147) already tested whether the barrier is disrupted "
    "in a lymphoma-infiltrated nerve and REFUSED the transfer on canine grounds: PMID 40702997, "
    "the one canine neurolymphomatosis case with an explicit imaging description, showed 'CT and "
    "MRI revealed no relevant abnormalities' while post mortem the same animal had 'marked "
    "intraspinal-subdural and intraneural, as well as intra-ganglionic, infiltration by large "
    "lymphocytes'. A nerve massively infiltrated at necropsy imaged as normal in life. PMID "
    "24419974, the second canine case, showed swelling with no enhancement reported. The human "
    "finding that involved nerves usually enhance was refused under invariant 2. So in the "
    "DISEASE THIS PROGRAMME IS ABOUT, the canine evidence does not show the barrier open."
)

THE_TRANSFER_IS_SHORTENED_NOT_ELIMINATED: str = (
    "Report 210's seventh transfer class ran from the malignant clone to a therapeutic effector. "
    "This evidence replaces it with a transfer from a POLYCLONAL AUTOREACTIVE T/B/macrophage "
    "infiltrate to a CD19/CD20-directed engineered construct -- a much shorter step, since both "
    "are immune effectors using lymphocyte trafficking machinery rather than one being a tumour, "
    "but a step all the same. The construct's own adhesion and chemokine repertoire is unmeasured "
    "in nerve."
)

BBB_ENHANCEMENT_IS_NOT_AN_ENGAGEMENT_FRACTION: str = (
    "A 19% rise in barrier permeability and a 0.702128 engagement fraction are not the same "
    "quantity and no arithmetic converts one into the other. Taken at face value anyway, the "
    "canine BBB figure falls 3.6954x short of the requirement at its mean and 2.3404x short at "
    "the top of its +/- 11% range, so the combination this evidence names is not obviously "
    "sufficient even on a transfer that is itself refused."
)

SPENDING_THE_BRAIN_RESULT_ON_THE_NERVE_IS_A_COMPARTMENT_CLASS_TRANSFER: str = (
    "The blood-brain barrier in brain parenchyma and the blood-nerve barrier in peripheral nerve "
    "are distinct structures -- the second formed by endoneurial capillary tight junctions plus "
    "the perineurium, and deficient at dorsal root ganglia and nerve roots where the first has no "
    "analogue. Spending the ten-beagle focused-ultrasound result on the nerve would be report "
    "209's compartment-class transfer, refused here for the reason report 210 refused to spend "
    "report 209's leptomeningeal detachment rate on the binding stratum."
)


@dataclass(frozen=True, slots=True)
class EndoneurialEvidence:
    """One canine series showing immune cells inside the nerve, with what it does and does not say.

    ``intra_fibre_target`` records whether the series localises the infiltrate to structures
    inside the endoneurium rather than to the sheath, which is the distinction report 210's
    refutation turned on. ``engagement_fraction`` is always ``None``: no series supplies one, and
    the field exists to make that refusal structural rather than a matter of prose.
    """

    # ``slots=True`` rather than a manual ``__slots__``: ``engagement_fraction`` carries a
    # default of None, and a defaulted field conflicts with a hand-written __slots__ entry.
    # The default is the point -- the absence is the normal case -- so the generated form is
    # used and the field keeps its default.

    pmid: str
    cell_classes: tuple[str, ...]
    intra_fibre_target: bool
    what_it_shows: str
    engagement_fraction: None = None

    def __post_init__(self) -> None:
        if not self.cell_classes:
            raise ValueError("a series that phenotypes no cell class establishes no lineage")
        if self.engagement_fraction is not None:
            raise ValueError(
                "no canine nerve-pathology series supplies an engagement fraction; a number here "
                "would be invented, and report 210's requirement is a fraction, so inventing one "
                "is exactly the move this module exists to refuse"
            )


def canine_endoneurial_evidence() -> tuple[EndoneurialEvidence, ...]:
    """The three canine series, none previously in this package."""
    return (
        EndoneurialEvidence(
            pmid="27743643",
            cell_classes=("immune cells (distribution screened across the series)",),
            intra_fibre_target=True,
            what_it_shows=(
                "Multi-centre nerve-biopsy series in dogs and cats with Guillain-Barre-like "
                "polyradiculoneuropathy (coonhound paralysis). Immune responses directed at "
                "Schmidt-Lanterman clefts, the paranode-node complex, or both, with four "
                "infiltrative subtypes distinguished. Those are intra-fibre structures, so the "
                "infiltrate is inside the endoneurium at the level of individual myelinated "
                "fibres rather than in the epineurium or along the perineurial sheath."
            ),
        ),
        EndoneurialEvidence(
            pmid="12102209",
            cell_classes=("macrophages", "B lymphocytes", "T lymphocytes"),
            intra_fibre_target=False,
            what_it_shows=(
                "Necropsied dog with polyradiculoneuritis and ganglionitis; the infiltrate "
                "consisted predominantly of macrophages and B and T lymphocytes, phenotypically "
                "confirmed by immunostaining."
            ),
        ),
        EndoneurialEvidence(
            pmid="12243475",
            cell_classes=("T lymphocytes",),
            intra_fibre_target=False,
            what_it_shows=(
                "Dog with ganglioradiculitis: mononuclear inflammatory infiltration of peripheral "
                "ganglia and spinal nerve roots, the infiltrating cells primarily T lymphocytes."
            ),
        ),
    )


def the_bbb_result_is_a_different_barrier() -> dict:
    """Why ``l6_barrier_modulation``'s canine result is not spendable on the binding stratum."""
    mean, sd = CANINE_BBB_ENHANCEMENT
    return {
        "the_result_the_package_owns": (
            "low-frequency focused ultrasound with intravenous microbubbles opened the "
            "BLOOD-BRAIN barrier across half a brain in ten aged beagles, permeability up in all "
            "ten, mean enhancement 19 +/- 11% (PMID 28912896)"
        ),
        "why_it_is_not_this_barrier": (
            SPENDING_THE_BRAIN_RESULT_ON_THE_NERVE_IS_A_COMPARTMENT_CLASS_TRANSFER
        ),
        "and_it_is_not_this_quantity": BBB_ENHANCEMENT_IS_NOT_AN_ENGAGEMENT_FRACTION,
        "required_engagement": REQUIRED_NERVE_ENGAGEMENT,
        "shortfall_at_the_mean": REQUIRED_NERVE_ENGAGEMENT / mean,
        "shortfall_at_one_sd_above": REQUIRED_NERVE_ENGAGEMENT / (mean + sd),
        "short_even_on_a_refused_transfer": REQUIRED_NERVE_ENGAGEMENT > mean + sd,
        "the_package_has_no_blood_nerve_barrier_arm": (
            "l6_barrier_modulation is the package's only barrier-modulation arm class and its "
            "canine anchor is a brain result. No arm anywhere in the package modulates the "
            "blood-nerve barrier."
        ),
    }


def the_combination_is_a_precondition_not_an_enhancement() -> dict:
    """Conjoining this evidence with report 147's refutation makes the requirement HARDER.

    Three canine results have to be read together, and together they point one way:

    * these series: under immune-mediated inflammation, T, B and macrophage lineages are inside
      canine endoneurium, with intra-fibre targets -- the route is traversable in the dog;
    * report 147: in canine neurolymphomatosis the nerve imaged normal while massively infiltrated,
      and the human "involved nerves enhance" finding was refused under invariant 2 -- the disease
      is not shown to open the barrier itself;
    * report 210: the effector's reach in this stratum is not merely small but inexpressible, and
      the requirement is an engagement fraction of 0.702128.

    So an induced opening is not an optional enhancement to the trafficking arm. **It is a
    precondition for it**, and the package contains no arm that supplies one for the blood-nerve
    barrier. This is a harder requirement than the one report 210 left, not a softer one, and it is
    stated that way because reading these series on their own would invite the opposite reading.
    """
    return {
        "the_three_results_conjoined": (
            (
                "canine immune-mediated neuropathy: T, B and macrophage lineages inside the "
                "endoneurium with intra-fibre targets -- the route is traversable in the dog"
            ),
            (
                "report 147: canine neurolymphomatosis imaged normal while massively infiltrated, "
                "and the human enhancement finding was refused under invariant 2 -- the disease is "
                "not shown to open the barrier itself"
            ),
            (
                "report 210: the effector's reach in this stratum is inexpressible, not small, and "
                f"the requirement is an engagement fraction of {REQUIRED_NERVE_ENGAGEMENT:.6f}"
            ),
        ),
        "what_follows": (
            "an induced opening is a PRECONDITION for the trafficking arm, not an enhancement of "
            "it, and no arm in the package supplies one for the blood-nerve barrier"
        ),
        "the_direction_of_the_finding": "HARDER",
        "why_that_is_stated_explicitly": (
            "read on their own, three canine series showing lymphocytes inside nerve invite the "
            "reading that the compartment is reachable. Conjoined with report 147's canine "
            "refutation they say the opposite: reachable under inflammation, and the disease does "
            "not supply the inflammation."
        ),
        "the_species_upgrade_this_does_supply": (
            "report 133's endoneurial-access datum is PMID 29153611, passive transfer of "
            "peripheral-nerve-myelin-specific serum antibodies producing conduction block and "
            "endoneurial demyelination -- a RAT autoimmune-neuritis model. These three series "
            "establish the same CONDITIONAL access in the target species, with immunophenotyping "
            "and intra-fibre targets. Under invariant 2 that replaces a transfer with a "
            "target-species datum, for the conditional claim and for nothing else."
        ),
        "what_it_does_not_upgrade": (
            "the magnitude, which is unmeasured in rat and dog alike, and the disease, which is "
            "autoimmune neuropathy in both."
        ),
    }


def the_combination_nobody_priced() -> dict:
    """The combination this evidence names, and what pricing it would require."""
    return {
        "the_combination": (
            "open the blood-nerve barrier, then traffic the effector: an arm that induces "
            "endoneurial adhesion-molecule upregulation or otherwise raises barrier permeability, "
            "paired with the circulating cellular effector whose reach in the binding stratum "
            "report 210 found inexpressible"
        ),
        "why_the_evidence_names_it": (
            "the three canine series measure the route open under inflammation, so the route's "
            "physical traversability by T, B and macrophage lineages in the dog is established; "
            "what is conditional is the opening, which makes the opening the thing to supply"
        ),
        "what_pricing_it_would_require": (
            "an engagement fraction in canine peripheral nerve under a named, obtainable "
            "barrier-opening intervention. Not a permeability ratio, not a contrast enhancement, "
            "and not a brain measurement: the fraction of the binding stratum's fibres an effector "
            "engages."
        ),
        "why_naming_is_not_pricing": (
            "no such fraction is measured for any intervention in any species, and the one "
            "quantitative canine barrier-opening result the package owns is a different barrier, "
            "a different site and a different quantity -- short by 2.34x to 3.70x even if all "
            "three objections were waived."
        ),
        "the_honest_reading": (
            "the combination is not obviously sufficient. That is why it is named here and not "
            "priced, and why no conjunct moves."
        ),
    }


def sweep_induced_engagement() -> RobustnessResult:
    """Sweep the engagement fraction an induced opening would have to supply.

    This is report 210's sweep run against a different premise: not whether the effector reaches
    the stratum at baseline, but what an induced opening would have to deliver. The range is
    unmeasured across the whole of it, which is why the result is a requirement and not a closure.
    """
    return sweep(
        "engagement fraction of the binding stratum under an induced barrier opening",
        0.001,
        1.0,
        lambda engagement: engagement >= REQUIRED_NERVE_ENGAGEMENT,
        contingent_on=(
            (
                "that an obtainable canine intervention opens the BLOOD-NERVE barrier at all. The "
                "package's only barrier-modulation anchor is a blood-brain result in brain "
                "parenchyma, and spending it here is report 209's compartment-class transfer"
            ),
            (
                "that an induced opening admits an engineered CD19/CD20-directed construct as "
                "readily as it admits the polyclonal autoreactive infiltrate the canine series "
                "measure -- the shortened but unextinguished cell-class transfer"
            ),
        ),
    )


def the_conjunct_stays_unmet() -> dict:
    """``binding_stratum_served`` does not move, and this says so in the module that found the way in."""
    return {
        "conjunct": "binding_stratum_served",
        "status": "UNMET",
        "route_status": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "the_three_reasons_in_order": (
            THE_ROUTE_IS_INFLAMMATION_CONDITIONAL,
            (
                "No rate. Report 210's requirement is an engagement fraction of "
                f"{REQUIRED_NERVE_ENGAGEMENT:.6f} and histology supplies no cells per square "
                "millimetre, no kinetics and no engaged-fibre fraction. Existence is not "
                "magnitude -- report 210 said so of the inference it refuted, and it is as true "
                "of the one it did not."
            ),
            THE_TRANSFER_IS_SHORTENED_NOT_ELIMINATED,
        ),
        "the_first_is_fatal_alone": True,
        "nothing_here_promotes_an_open_route": (
            "Invariant 7: an open route is never promoted to closed, and a narrowed reason for "
            "an unmet conjunct is not a met conjunct. program_closure_summary() remains the only "
            "statement of the verdict."
        ),
    }


def what_changes_is_why_it_is_unmet() -> dict:
    """The contribution, stated as a narrowing rather than a closure."""
    return {
        "before": (
            "report 210: the endoneurium is not reached by trafficking evidence -- the only "
            "candidate inference, from the tumour's presence in nerve, was REFUTED, and the route "
            "it would have opened stayed shut"
        ),
        "after": (
            "the route is measured in dogs to be traversable by T, B and macrophage lineages "
            "under immune-mediated inflammation, phenotyped by immunostaining, with intra-fibre "
            "targets; neither the baseline rate nor the induced rate is measured anywhere"
        ),
        "what_kind_of_change_this_is": (
            "a narrowing of an open conjunct's reason, not a closure. The conjunct was unmet "
            "because no evidence placed an effector-lineage cell inside the stratum; it is now "
            "unmet because the opening is conditional and no fraction exists."
        ),
        "report_210s_refutation_is_undisturbed": (
            "its subject was the tumour's arrival and its ground was the perineural and "
            "circumdural pathomechanism (PMID 32468322). Nothing here touches either."
        ),
        "the_cell_class_transfer_report_210_named": (
            "shortened from malignant-clone-to-effector down to "
            "autoreactive-infiltrate-to-engineered-construct, and still not committed as a "
            "closure. Report 210 declined to commit the seventh transfer class because its "
            "premise failed; this module reaches the premise and declines on the merits."
        ),
    }


def decide_blood_nerve_barrier_traversal() -> dict:
    """The finding, the three refusals, the named combination, and the unmoved conjunct."""
    evidence = canine_endoneurial_evidence()
    return {
        "the_premise_report_210_did_not_test": THE_PREMISE_REPORT_210_DID_NOT_TEST,
        "n_canine_series": len(evidence),
        "pmids": tuple(e.pmid for e in evidence),
        "cell_classes_measured_inside_the_nerve": tuple(
            sorted({c for e in evidence for c in e.cell_classes})
        ),
        "any_series_localises_intra_fibre": any(e.intra_fibre_target for e in evidence),
        "no_series_supplies_an_engagement_fraction": all(
            e.engagement_fraction is None for e in evidence
        ),
        "existence_in_the_target_species": "ESTABLISHED, conditionally",
        "the_condition": THE_ROUTE_IS_INFLAMMATION_CONDITIONAL,
        "magnitude": "UNMEASURED in any species, for any intervention",
        "required_engagement": REQUIRED_NERVE_ENGAGEMENT,
        "sweep": sweep_induced_engagement().verdict.name,
        "the_bbb_result_is_a_different_barrier": the_bbb_result_is_a_different_barrier(),
        "report_147_shows_the_condition_is_unmet_in_the_actual_disease": (
            REPORT_147_SHOWS_THE_CONDITION_IS_UNMET_IN_THE_ACTUAL_DISEASE
        ),
        "the_combination_is_a_precondition_not_an_enhancement": (
            the_combination_is_a_precondition_not_an_enhancement()
        ),
        "the_combination_nobody_priced": the_combination_nobody_priced(),
        "conjunct": the_conjunct_stays_unmet(),
        "what_changes": what_changes_is_why_it_is_unmet(),
        "read_the_program_summary_do_not_assert_it": (
            "program_closure_summary() remains the only statement of the verdict. L6 is PARTIAL "
            "and the lymphoma programme is NOT DURABLE, which nothing here changes."
        ),
    }


def what_the_traversal_evidence_does_not_establish() -> tuple[str, ...]:
    """Everything this module leaves open, stated plainly."""
    return (
        (
            "It does not show the blood-nerve barrier is open at baseline. Every series measures "
            "a barrier the autoimmune disease process has already breached, and the transfer runs "
            "in the direction that over-states baseline access. This alone keeps the conjunct "
            "unmet."
        ),
        (
            "It supplies no engagement fraction, in any species, for any intervention. Report "
            "210's requirement is a fraction; histology series are not a source of one, and "
            "EndoneurialEvidence refuses a number in that slot structurally."
        ),
        (
            "It does not measure anything in a dog with lymphoma. The series are immune-mediated "
            "neuropathies -- coonhound paralysis, polyradiculoneuritis with ganglionitis, "
            "ganglioradiculitis -- in dogs without cancer."
        ),
        (
            "It does not eliminate the cell-class transfer, only shorten it. A polyclonal "
            "autoreactive T/B/macrophage infiltrate is not a CD19/CD20-directed engineered "
            "construct, and the construct's adhesion and chemokine repertoire is unmeasured in "
            "nerve."
        ),
        (
            "It does not price the combination it names. No arm anywhere in the package modulates "
            "the blood-nerve barrier, and the one quantitative canine barrier-opening result the "
            "package owns is a blood-BRAIN result in brain parenchyma."
        ),
        (
            "It does not spend that brain result on the nerve, and the refusal is not merely "
            "formal: even waiving the compartment-class objection and the quantity mismatch, 19 "
            "+/- 11% falls 2.34x to 3.70x short of the required fraction."
        ),
        (
            "It does not disturb report 210's refutation, whose subject was the tumour's arrival "
            "and whose ground was the perineural and circumdural pathomechanism. That result "
            "stands exactly as written."
        ),
        (
            "It does not move binding_stratum_served, barrier or magnitude. All three of L6's "
            "unmet conjuncts remain unmet and L6 remains PARTIAL."
        ),
        (
            "PMID 27743643 is a dog AND cat series. The cell-class and intra-fibre findings are "
            "reported across both species in that paper, and this module does not separate the "
            "canine subset, because the abstract does not. The two single-dog reports are canine "
            "without qualification."
        ),
        (
            "Two of the three series are single-animal case reports (PMID 12102209, PMID "
            "12243475). They establish that the cell classes are found inside canine nerve; they "
            "are not a cohort and carry no prevalence."
        ),
        (
            "Conjoined with report 147 the finding runs HARDER, not softer: that report refused "
            "the barrier-disruption transfer on canine grounds, so the disease is not shown to "
            "open the barrier itself and an induced opening becomes a precondition rather than an "
            "enhancement. Reading these series on their own would invite the opposite conclusion, "
            "which is why the direction is stated in the module."
        ),
        (
            "The species upgrade covers the CONDITIONAL claim only. Report 133's endoneurial-"
            "access datum (PMID 29153611) is a rat autoimmune-neuritis passive-transfer model; "
            "these series put the same conditional access in the dog. Neither supplies a "
            "magnitude, and both are autoimmune neuropathy rather than lymphoma."
        ),
    )


def blood_nerve_barrier_traversal_claim() -> Claim:
    """The gradeable claim: conditional existence in the target species, no magnitude."""
    return Claim(
        name="l6-blood-nerve-barrier-traversal",
        statement=(
            f"Macrophages and B and T lymphocytes are measured inside canine endoneurium, nerve "
            f"roots and ganglia, phenotyped by immunostaining, with intra-fibre targets "
            f"(PMID 27743643, PMID 12102209, PMID 12243475) -- answering the existence question "
            f"report 210's refutation left shut, in the target species. The route is "
            f"INFLAMMATION-CONDITIONAL: every series measures a barrier the autoimmune disease "
            f"has already breached, so it shows the route can open and not that it is open. No "
            f"series supplies an engagement fraction, and report 210's requirement is "
            f"{REQUIRED_NERVE_ENGAGEMENT:.6f}. binding_stratum_served stays UNMET; what changes "
            f"is why."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 27743643; PMID 12102209; PMID 12243475; requirement from "
                "l6_arm_access_resolution.REQUIRED_NERVE_ENGAGEMENT (report 210)"
            ),
            note=(
                "Conditional existence, not magnitude. An open conjunct's REASON is narrowed and "
                "the conjunct is not met. Invariant 7: no open route is promoted here. No "
                "transferred_value is recorded because no quantity transfers -- Provenance "
                "refuses a source with no value, and that refusal is the honest encoding of a "
                "qualitative existence claim."
            ),
            transfer_direction=(
                "immune-mediated neuropathy in dogs without cancer -> an engineered effector in a "
                "dog with lymphoma. ADVERSE to the result: the source animals' barrier was opened "
                "by the disease under study, and the target animal's is intact, so baseline "
                "access is over-stated by the transfer"
            ),
            # No ``transferred_from``/``transferred_value`` pair: Provenance refuses a named
            # source system with no transferred value, and that refusal is RIGHT here. Nothing
            # numeric crosses. What transfers is a qualitative existence claim -- that cells of
            # these lineages can be inside canine nerve -- from a polyclonal autoreactive
            # T/B/macrophage infiltrate in canine Guillain-Barre-like polyradiculoneuropathy,
            # polyradiculoneuritis and ganglioradiculitis. The source is named in ``source`` and
            # the direction in ``transfer_direction``; no value is named because none exists.
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the sealed distal endoneurium, which under report 120's rule sets the "
                "requirement; the CSF-facing proximal root is not credited. Following "
                "l6_diseased_nerve_permeability's convention, the fraction is one of the "
                "EVIDENCE BASE -- these three series are the whole canine record for lymphocyte "
                "entry into canine nerve -- and emphatically not one of any canine population, "
                "which two single-animal reports and one mixed-species series cannot characterise"
            ),
        ),
        load_bearing=True,
        tags=("L6", "blood-nerve-barrier", "trafficking", "conditional-existence", "narrowing"),
    )
