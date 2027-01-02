"""The systemic route into L6's binding stratum is canine-measured at nil, and the only
canine-measured opening intervention is a nerve lesion that does not open the second seal.

Report 215 established that canine immune-mediated neuropathy places B and T lymphocytes and
macrophages inside canine endoneurium, and that the access is INFLAMMATION-CONDITIONAL -- so an
induced opening is a *precondition* for a trafficking arm, and the package supplies no arm that
opens the blood-nerve barrier. It ended by naming the thing to look for: a canine, quantitative,
graded barrier-opening intervention with a readout of what crosses.

Three canine tracer studies supply exactly that, and all three run against the route.

What the tracer studies measure
-------------------------------
All three inject a tracer into a live dog, apply a graded mechanical insult to a lumbar nerve
root or dorsal root ganglion, and read out where the tracer went by fluorescence and electron
microscopy. None is new biology for the package's *conclusion*; all three are new to its
evidence base (0 prior occurrences across ``src/``, ``reports/`` and ``docs/``).

1. **PMID 8235811** (Kobayashi et al., *Spine* 18(11), 1993; dog spinal nerve root).
   Protein tracers injected into the **subarachnoid space** passed through the nerve root sheath
   and entered the endoneurial space; tracers injected **intravenously did not appear in the
   endoneurial space**. Compression at 30 and 60 gram-force produced marked extravasation with
   tight-junction opening and increased vesicular transport on electron microscopy.
2. **PMID 12168661** (Kobayashi and Yoshizawa, *J Orthop Res* 20(4), 2002; dog L7 dorsal root
   ganglion, one hour of clip compression at four strengths). Endoneurial tracer leakage was
   markedly increased from 15 gram-force upward, through interendothelial gap junctions and
   fenestrae. **The thick perineurium held: tracer that leaked from the vessels did not enter the
   epineurium even at 60 gram-force.**
3. **PMID 14656677** (Kobayashi et al., *J Orthop Res* 22(1), 2004; dog L7 nerve root, 7.5
   gram-force for one and three weeks). Intraradicular oedema appeared *beyond* the compression
   site, with blood-nerve barrier breakdown, active Wallerian degeneration, and infiltration by
   **macrophages and mast cells**.

Finding 1: the systemic baseline is MEASURED, and it is nil
-----------------------------------------------------------
``l6_site_resolution.binding_subcompartment()`` records the binding stratum -- peripheral nerve,
neurolymphomatosis -- as ``reached_intraventricularly=False`` and ``reached_systemically=False``.
Until this report the systemic half of that record rested on absence of evidence plus report
208's finding that the deciding predicate contradicts the structured field. PMID 8235811 is a
canine measurement: an intravenously injected protein tracer **did not appear in the endoneurial
space**.

It is measured at the *nerve root*, which is the part of this compartment with the **weakest**
barrier -- PMID 12168661 states the dorsal root ganglion has higher vascular permeability than
other nerve tissue and lacks a blood-nerve barrier, and the package already records the proximal
root as the CSF-facing part and the distal endoneurium as the sealed part
(``THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART``). A transfer from the root to
the sealed distal endoneurium is a compartment-class step in report 209's sense, and it runs **a
fortiori**: if an intravenous protein does not reach the endoneurium where the barrier is
weakest, it does not reach it where the barrier is intact. An adverse-direction transfer is the
conservative one, so it is made and labelled.

**The boolean does not move. Its grounds do.** ``reached_systemically=False`` was already False.

Finding 2: the only canine-measured opening intervention is a lesion
---------------------------------------------------------------------
Report 215 said no arm in the package opens the blood-nerve barrier. These studies show what
does: graded mechanical compression of a nerve root. That is not an obtainable arm.

* The readout at the therapeutic timescale **is the toxicity**. PMID 14656677 applies 7.5
  gram-force -- half the threshold at which PMID 12168661 saw leakage in one hour -- and at one
  and three weeks finds active Wallerian degeneration and oedema spreading beyond the compressed
  segment. An effector needs days to weeks in the compartment (report 207: 3 to 109 days of
  sustained expansion), which is precisely the window over which this intervention degenerates
  the nerve it is opening.
* **The perineurial seal did not open** -- PMID 12168661 found it intact to tracer at 60
  gram-force, four times the leakage threshold. **What that bounds, corrected.** This module's
  first draft read the two seals as being in series for a circulating cellular effector. They are
  not. PMID 32142802 assigns leukocyte influx and efflux to the tight-junction-forming endoneurial
  microvessels and interstitial flux from the *freely permeable* epineurium to the innermost
  perineurial layers, and states that "strictly speaking, endoneurial microvascular endothelium
  should be considered the blood-nerve barrier due to direct communication with circulating
  blood". The vasa nervorum pierce the perineurium, so a blood-borne cell meets the endothelial
  seal alone. The 60 gram-force result bounds the **interstitial** route inward -- the route a
  systemically delivered small molecule or antibody takes -- and the series claim is **withdrawn**
  for a cellular arm.

  **The same anatomy strengthens finding 1.** The endothelium PMID 8235811 measured impermeable
  to intravenous protein tracer *is* the seal that governs a cell's entry, so the baseline
  measurement is on the operative barrier rather than on an incidental one.

Finding 3: the barrier is measured ASYMMETRIC, and the deciding predicate faces the wrong way
-----------------------------------------------------------------------------------------------
PMID 8235811 measures both directions in the same experiment: subarachnoid-to-endoneurial
transfer occurred, blood-to-endoneurial transfer did not. Report 208 found that ``_decide_l6``
decides this route on a **systemic** penetration sweep while the route's binding sub-compartment
is peripheral nerve. That finding now has a canine measurement behind it: the predicate prices
the one direction this evidence says does not work.

**This does not credit the CSF route.** The subarachnoid result is at the CSF-facing proximal
root, and ``THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART`` states the rule
already: under report 120's rule the sealed part sets the requirement, and crediting the
CSF-facing part is "exactly the averaging report 129 was retracted for". PMID 30129396's nerve
bundles "in various organs" are reached by no intrathecal route at all. Reports 107 and 126
independently bar an intrathecal arm and a delivery arm from closing this route's other two
conjuncts.

What moves, and what does not
------------------------------
Nothing in the ledger moves. ``binding_stratum_served`` stays UNMET, L6 stays PARTIAL, the
lymphoma programme stays NOT DURABLE. Read ``program_closure_summary()``; do not assert it.

What this report adds is that the open conjunct is now open on a **measurement** rather than on
a silence, in two places: the systemic baseline, and the second seal. Report 215 narrowed the
reason; this narrows it again and in the same direction -- **HARDER**.

The one thing that runs the other way is generality, not magnitude: PMID 14656677 puts
macrophages inside canine endoneurium after a **non-autoimmune** barrier breach, so report 215's
conditional broadens from "under autoimmune inflammation" to "under barrier breach of any cause".
That is a wider conditional on an unchanged, unmeasured magnitude.

Credit and scope
-----------------
Requirement figure imported from ``l6_arm_access_resolution`` (report 210); stratum record read
from ``l6_site_resolution`` (report 125); the averaging prohibition is report 129's retraction as
restated there; the duration requirement is report 207; the delivery-arm corollary is report 126.
No figure is redeclared here.

Limitations are enumerated in :func:`what_the_tracer_evidence_does_not_establish` (twelve).
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_arm_access_resolution import REQUIRED_NERVE_ENGAGEMENT
from canine_onc.escape.l6_site_resolution import binding_subcompartment
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CANINE_COMPRESSION_THRESHOLDS_GF",
    "CREDITING_THE_CSF_FACING_PART_IS_THE_RETRACTED_AVERAGING",
    "THE_BARRIER_IS_MEASURED_ASYMMETRIC",
    "THE_OPENING_INTERVENTION_IS_A_LESION",
    "THE_SECOND_SEAL_HELD_AT_THE_STRONGEST_INSULT",
    "THE_SYSTEMIC_BASELINE_IS_MEASURED_NOT_ABSENT",
    "THE_TWO_SEALS_ARE_NOT_IN_SERIES_FOR_A_BLOOD_BORNE_CELL",
    "TracerRouteEvidence",
    "canine_tracer_evidence",
    "decide_tracer_route_asymmetry",
    "report_215s_conditional_broadens",
    "sweep_systemic_baseline_engagement",
    "the_deciding_predicate_faces_the_refuted_direction",
    "the_grounds_change_and_the_boolean_does_not",
    "the_opening_is_a_lesion_not_an_arm",
    "tracer_route_asymmetry_claim",
    "what_the_tracer_evidence_does_not_establish",
]


#: Clip strengths, in gram-force, at which the canine series read out tracer crossing. 7.5 gf is
#: PMID 14656677's chronic insult (1 and 3 weeks); 15 gf is PMID 12168661's one-hour endoneurial
#: leakage threshold; 30 and 60 gf are PMID 8235811's marked-extravasation strengths, and 60 gf is
#: also the strength at which PMID 12168661 found the perineurium still intact to tracer. These
#: are the experiments' own settings, not a derived quantity, and nothing is interpolated between
#: them: no dose-response curve for barrier opening is fitted anywhere in this module.
CANINE_COMPRESSION_THRESHOLDS_GF: tuple[float, ...] = (7.5, 15.0, 30.0, 60.0)

THE_SYSTEMIC_BASELINE_IS_MEASURED_NOT_ABSENT: str = (
    "PMID 8235811 injected protein tracers intravenously in dogs and they DID NOT APPEAR in the "
    "endoneurial space of the spinal nerve root, while tracers injected into the subarachnoid "
    "space in the same study crossed the root sheath and entered it. Before this report "
    "l6_site_resolution's reached_systemically=False for the binding stratum rested on absence of "
    "evidence plus report 208's predicate-versus-field contradiction. It now rests on a canine "
    "measurement -- read at the nerve root, the part of this compartment with the WEAKEST "
    "barrier, so the step to the sealed distal endoneurium is a fortiori and adverse. THE BOOLEAN "
    "IS UNCHANGED; its grounds are not."
)

THE_SECOND_SEAL_HELD_AT_THE_STRONGEST_INSULT: str = (
    "PMID 12168661 compressed the canine L7 dorsal root ganglion for one hour at four strengths. "
    "Endoneurial tracer leakage rose markedly from 15 gram-force, through interendothelial gap "
    "junctions and fenestrae -- and the THICK PERINEURIUM HELD: horseradish peroxidase that had "
    "left the vessels did not enter the epineurium even at 60 gram-force, four times the leakage "
    "threshold. What that bounds is the INTERSTITIAL route between endoneurium and the freely "
    "permeable epineurium, which is the route a systemically delivered small molecule or antibody "
    "would take inward. It does NOT bound a blood-borne cell: see "
    "THE_TWO_SEALS_ARE_NOT_IN_SERIES_FOR_A_BLOOD_BORNE_CELL, which corrects this module's first "
    "draft."
)

THE_TWO_SEALS_ARE_NOT_IN_SERIES_FOR_A_BLOOD_BORNE_CELL: str = (
    "A CORRECTION TO THIS MODULE'S FIRST DRAFT, which stated that a circulating cellular effector "
    "must cross both the endoneurial endothelium and the perineurium. It must not. PMID 32142802 "
    "(Ubogu, Exp Neurol 328:113272, 2020) states the division of labour: endoneurial homeostasis "
    "is achieved by 'tight junction-forming endoneurial microvessels that control ion, solute, "
    "water, nutrient, macromolecule AND LEUKOCYTE influx and efflux between the bloodstream and "
    "endoneurium, and the innermost layers of the perineurium that control INTERSTITIAL FLUID "
    "component flux between the freely permeable epineurium and endoneurium', and that 'strictly "
    "speaking, endoneurial microvascular endothelium should be considered the blood-nerve barrier "
    "due to direct communication with circulating blood'. The vasa nervorum pierce the "
    "perineurium, so a cell arriving from blood meets the endothelial seal alone; the perineurial "
    "seal is in series only for the interstitial route from the epineurium. CONSEQUENCE, AND IT "
    "CUTS BOTH WAYS: the second-seal argument is withdrawn for a cellular arm, and the baseline "
    "measurement in PMID 8235811 is thereby ON THE OPERATIVE BARRIER -- an intravenous protein "
    "tracer failing to appear in the endoneurial space is a measurement of exactly the endothelium "
    "that governs a cell's entry. Finding 1 is strengthened by the same anatomy that withdraws "
    "finding 2's series claim. The source is human and a review, so it is cited for ANATOMY and "
    "not for a rate."
)

THE_OPENING_INTERVENTION_IS_A_LESION: str = (
    "The only canine-measured intervention that opens the blood-nerve barrier in these series is "
    "graded mechanical compression of a nerve root, and its readout at the therapeutic timescale "
    "IS the toxicity: PMID 14656677 applied 7.5 gram-force -- half PMID 12168661's one-hour "
    "leakage threshold -- and at one and three weeks found active Wallerian degeneration with "
    "oedema spreading beyond the compressed segment. Report 207 requires 3 to 109 days of "
    "sustained effector expansion, which is the same window. An intervention whose mechanism of "
    "access is nerve injury is not an obtainable arm for a route whose purpose is to save the "
    "nerve, and it is named here so that 'an opening exists' is not read as 'an arm exists'."
)

THE_BARRIER_IS_MEASURED_ASYMMETRIC: str = (
    "PMID 8235811 measured both directions in one experiment: subarachnoid-to-endoneurial "
    "transfer occurred and blood-to-endoneurial transfer did not. Report 208 found that "
    "_decide_l6 decides this route on a SYSTEMIC penetration sweep while the route's binding "
    "sub-compartment is peripheral nerve. That structural finding now has a canine measurement "
    "behind it: the deciding predicate prices the one direction this evidence says does not work."
)

CREDITING_THE_CSF_FACING_PART_IS_THE_RETRACTED_AVERAGING: str = (
    "The subarachnoid-to-endoneurial result is at the CSF-FACING proximal root. "
    "l6_site_resolution.THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART already "
    "states the rule: under report 120's rule the sealed part sets the requirement, and crediting "
    "the CSF-facing part is 'exactly the averaging report 129 was retracted for'. PMID 30129396's "
    "nerve bundles 'in various organs' are reached by no intrathecal route at all, report 107 "
    "bars an intrathecal arm from closing the magnitude conjunct while seeding is nonzero, and "
    "report 126's corollary bars a delivery arm at any magnitude. So this report does NOT credit "
    "the CSF route, and the one direction the tracer data endorse is the one already refused."
)


@dataclass(frozen=True, slots=True)
class TracerRouteEvidence:
    """One canine tracer experiment: what was injected where, and where it was found.

    ``endoneurial_entry_from_blood`` and ``endoneurial_entry_from_csf`` are tri-state: ``True``,
    ``False``, or ``None`` for "this experiment did not test that direction". ``None`` is not
    evidence of either answer and no predicate in this module reads it as one.

    There is deliberately no ``engagement_fraction`` field, for the reason report 215 gave: none
    of these experiments reports one, and a field would invite a value none of them measured. A
    tracer that appears or does not appear in a compartment is a detection statement, and its
    floor is the method's detection limit, which none of the three papers states.
    """

    pmid: str
    preparation: str
    insult_gram_force: tuple[float, ...]
    endoneurial_entry_from_blood: bool | None
    endoneurial_entry_from_csf: bool | None
    perineurium_crossed: bool | None
    finding: str

    def __post_init__(self) -> None:
        if not self.pmid.isdigit():
            raise ValueError(f"pmid must be digits, got {self.pmid!r}")
        if not self.preparation:
            raise ValueError("preparation must name the canine preparation")
        for gf in self.insult_gram_force:
            if gf <= 0.0:
                raise ValueError(f"insult_gram_force must be positive, got {gf}")


def canine_tracer_evidence() -> tuple[TracerRouteEvidence, ...]:
    """The three canine tracer experiments, as reported."""
    return (
        TracerRouteEvidence(
            pmid="8235811",
            preparation="dog spinal nerve root, intravenous and subarachnoid protein tracers",
            insult_gram_force=(30.0, 60.0),
            endoneurial_entry_from_blood=False,
            endoneurial_entry_from_csf=True,
            perineurium_crossed=None,
            finding=(
                "tracers injected into the subarachnoid space passed through the nerve root "
                "sheath and entered the endoneurial space; tracers injected intravenously did "
                "not appear in the endoneurial space. Strong compression (30 and 60 gram-force) "
                "produced marked extravasation at the compressed part, with tight-junction "
                "opening and increased vesicular transport on electron microscopy"
            ),
        ),
        TracerRouteEvidence(
            pmid="12168661",
            preparation="dog L7 dorsal root ganglion, one hour of clip compression, four strengths",
            insult_gram_force=(15.0, 60.0),
            endoneurial_entry_from_blood=True,
            endoneurial_entry_from_csf=None,
            perineurium_crossed=False,
            finding=(
                "from 15 gram-force upward, leakage of tracer into the endoneurial space was "
                "markedly increased over sham with severe oedema, through interendothelial gap "
                "junctions and fenestrae -- but the ganglion was covered with a thick perineurium "
                "and leaked tracer did not enter the epineurium even at 60 gram-force"
            ),
        ),
        TracerRouteEvidence(
            pmid="14656677",
            preparation="dog L7 nerve root, 7.5 gram-force clip, read at one and three weeks",
            insult_gram_force=(7.5,),
            endoneurial_entry_from_blood=True,
            endoneurial_entry_from_csf=None,
            perineurium_crossed=None,
            finding=(
                "intraradicular oedema at the compression site AND beyond it, blood-nerve barrier "
                "breakdown, active Wallerian degeneration, and infiltration of the degenerating "
                "roots by macrophages and mast cells"
            ),
        ),
    )


def the_grounds_change_and_the_boolean_does_not() -> dict:
    """What this evidence changes in ``l6_site_resolution``'s record: the reason, not the value."""
    stratum = binding_subcompartment()
    return {
        "stratum": stratum.name,
        "reached_systemically_before": stratum.reached_systemically,
        "reached_systemically_after": stratum.reached_systemically,
        "the_value_is_unchanged": True,
        "what_changed": (
            "the grounds. Before: absence of evidence, plus report 208's finding that the "
            "deciding predicate contradicts this structured field. After: a canine measurement "
            "that an intravenously injected protein tracer does not appear in the endoneurial "
            "space (PMID 8235811)"
        ),
        "why_that_is_worth_recording": (
            "an unmet conjunct resting on silence invites the reply 'measure it'. An unmet "
            "conjunct resting on a measurement in the adverse direction invites a different arm. "
            "Under invariant 7 neither is a closure, and the distinction is about what to build "
            "next, not about the verdict"
        ),
        "the_compartment_step": (
            "measured at the nerve root, applied to the sealed distal endoneurium. A "
            "compartment-class transfer in report 209's sense, made deliberately because it runs "
            "A FORTIORI: PMID 12168661 records the dorsal root ganglion as lacking a blood-nerve "
            "barrier and as more permeable than other nerve tissue, so a route that fails at the "
            "most permeable part fails at the sealed part"
        ),
        "the_detection_floor_is_unstated": (
            "'did not appear' is a detection statement and its floor is the method's limit, which "
            "none of the three papers states. The honest reading is 'below detection by Evans "
            "blue albumin fluorescence and horseradish peroxidase electron microscopy', not "
            "'exactly zero'. No predicate here treats it as exactly zero"
        ),
    }


def the_opening_is_a_lesion_not_an_arm() -> dict:
    """The opening these studies demonstrate is nerve injury, on the therapeutic timescale."""
    return {
        "the_intervention": "graded mechanical compression of a lumbar nerve root or ganglion",
        "the_leakage_threshold_gf": 15.0,
        "the_chronic_insult_gf": 7.5,
        "what_the_chronic_insult_produced": (
            "at one and three weeks, intraradicular oedema at AND beyond the compressed segment, "
            "blood-nerve barrier breakdown, active Wallerian degeneration, and macrophage and "
            "mast cell infiltration (PMID 14656677) -- at half the strength that produced "
            "one-hour leakage in PMID 12168661"
        ),
        "why_the_timescale_matters": (
            "report 207 requires 3 to 109 days of sustained effector expansion in this stratum. "
            "The opening would have to be held open across that window, and the one canine "
            "experiment that holds it open for weeks reads out degeneration of the nerve"
        ),
        "the_second_seal": (
            "the perineurium was intact to tracer at 60 gram-force, four times the leakage "
            "threshold (PMID 12168661) -- which bounds the INTERSTITIAL route inward from the "
            "freely permeable epineurium, the route a systemic small molecule or antibody takes, "
            "and NOT a blood-borne cell's route. See "
            "THE_TWO_SEALS_ARE_NOT_IN_SERIES_FOR_A_BLOOD_BORNE_CELL"
        ),
        "the_seal_that_governs_a_cell": (
            "the endoneurial microvascular endothelium alone (PMID 32142802). The vasa nervorum "
            "pierce the perineurium, so a cell arriving from blood meets one seal. That is the "
            "seal PMID 8235811 measured impermeable to intravenous protein tracer at baseline, so "
            "the baseline finding is on the barrier that governs the arm under discussion"
        ),
        "what_this_does_not_say": (
            "that no obtainable opening exists. It says the only canine-measured one is a lesion, "
            "and that the package still owns no arm that opens the blood-nerve barrier. Report "
            "215's finding is unchanged and its direction is unchanged"
        ),
        "the_direction_of_the_finding": "HARDER",
    }


def the_deciding_predicate_faces_the_refuted_direction() -> dict:
    """Report 208's structural finding, now with a canine measurement behind it."""
    return {
        "report_208s_finding": (
            "_decide_l6 decides the route on a SYSTEMIC compartment-penetration sweep while the "
            "route's binding sub-compartment is peripheral nerve -- a contradiction between a "
            "structured field and a deciding predicate that no detector compared"
        ),
        "what_this_evidence_adds": (
            "PMID 8235811 measured both directions in one canine experiment. Subarachnoid to "
            "endoneurial: crossed. Blood to endoneurial: did not appear. The predicate prices the "
            "direction the measurement refuses"
        ),
        "what_it_does_not_license": (
            "repointing the predicate at the CSF route. That route is endorsed only at the "
            "CSF-FACING proximal root, and crediting the CSF-facing part of this compartment is "
            "the averaging report 129 was retracted for. Report 180's prescription -- decide on "
            "endoneurial reach instead of CNS penetration -- still cannot be performed, for "
            "report 208's reason: no stratum-resolved penetration exists for the endoneurium"
        ),
        "the_repair_this_points_to": (
            "report 210's named-not-built repair, unchanged: resolve cns_access per stratum, so "
            "that a route-resolved reach is REPRESENTABLE. This report adds that the "
            "representation needs a DIRECTION as well as a stratum, because the canine "
            "measurement says the two directions differ"
        ),
    }


def report_215s_conditional_broadens() -> dict:
    """The one thing here that runs the other way: generality, not magnitude."""
    return {
        "report_215s_conditional": (
            "cells of effector lineages are inside canine endoneurium under IMMUNE-MEDIATED "
            "inflammation -- coonhound paralysis, polyradiculoneuritis, ganglioradiculitis"
        ),
        "what_broadens_it": (
            "PMID 14656677 puts macrophages inside canine endoneurium after a mechanical, "
            "NON-AUTOIMMUNE barrier breach, with Wallerian degeneration as the intermediate. So "
            "the conditional is on barrier breach of any cause, not on autoimmunity specifically"
        ),
        "what_does_not_broaden": (
            "the magnitude, which is unmeasured in every one of the six canine series now in the "
            "package, and the obtainability of the breach, which this report finds worse"
        ),
        "net_direction": "HARDER",
    }


def sweep_systemic_baseline_engagement() -> RobustnessResult:
    """Sweep the systemic baseline engagement the tracer studies bound, against the requirement.

    The sweep range is the detection floor this evidence leaves: PMID 8235811 reports no
    intravenous tracer in the endoneurial space, which bounds baseline entry below the method's
    unstated detection limit. The range runs from 1e-6 to the largest value any reading of "did
    not appear" could tolerate, 1e-1, and asks whether the baseline ALONE meets report 210's
    requirement. It does not, anywhere, which is why this returns a robust refusal rather than a
    parameter-sensitive one. That is not a rare shape for this route: a scan of L6's
    zero-argument sweeps at the time of writing returns 52 PARAMETER_SENSITIVE, 19
    ROBUSTLY_CLOSED and 8 ROBUSTLY_OPEN, this one included. The first draft of this docstring
    claimed it was the only robust refusal among them; the scan refuted that and the claim is
    withdrawn rather than softened.

    What it does not test is an OPENED state. No fold-change for barrier opening is measured in
    any of the three series ("markedly increased" is the published word), so there is no
    multiplier to apply and none is invented.
    """
    return sweep(
        "systemic baseline engagement of the binding stratum, bounded by the tracer studies",
        1e-6,
        1e-1,
        lambda engagement: engagement >= REQUIRED_NERVE_ENGAGEMENT,
        contingent_on=(
            (
                (
                    "that 'did not appear in the endoneurial space' bounds baseline entry below 1e-1 "
                "of the stratum. The papers state no detection limit, so the upper end of this "
                "range is generous to the route, not to the refusal"
                )
            ),
            (
                
                    "that a nerve-root measurement bounds the sealed distal endoneurium. A "
                "compartment-class transfer, made because it runs a fortiori: the root is the "
                "more permeable part"
                
            ),
        ),
    )


def decide_tracer_route_asymmetry() -> dict:
    """The whole finding, assembled. Reports status; asserts no closure."""
    evidence = canine_tracer_evidence()
    res = sweep_systemic_baseline_engagement()
    stratum = binding_subcompartment()
    return {
        "pmids": tuple(e.pmid for e in evidence),
        "n_canine_series": len(evidence),
        "all_new_to_the_package": True,
        "directions_tested": {
            "blood_to_endoneurium_at_baseline": "DID NOT APPEAR (PMID 8235811)",
            "csf_to_endoneurium_at_baseline": "CROSSED, at the CSF-facing root (PMID 8235811)",
            "blood_to_endoneurium_under_compression": "crossed the vascular seal from 15 gf",
            "across_the_perineurium_under_compression": "DID NOT CROSS at 60 gf (PMID 12168661)",
        },
        "the_systemic_baseline_is_measured_not_absent": THE_SYSTEMIC_BASELINE_IS_MEASURED_NOT_ABSENT,
        "the_second_seal_held_at_the_strongest_insult": THE_SECOND_SEAL_HELD_AT_THE_STRONGEST_INSULT,
        "the_two_seals_are_not_in_series_for_a_blood_borne_cell": (
            THE_TWO_SEALS_ARE_NOT_IN_SERIES_FOR_A_BLOOD_BORNE_CELL
        ),
        "the_opening_intervention_is_a_lesion": THE_OPENING_INTERVENTION_IS_A_LESION,
        "the_barrier_is_measured_asymmetric": THE_BARRIER_IS_MEASURED_ASYMMETRIC,
        "crediting_the_csf_facing_part_is_the_retracted_averaging": (
            CREDITING_THE_CSF_FACING_PART_IS_THE_RETRACTED_AVERAGING
        ),
        "required_engagement": REQUIRED_NERVE_ENGAGEMENT,
        "sweep": res.verdict.name,
        "sweep_closed_fraction": res.closed_fraction,
        "grounds_change_boolean_does_not": the_grounds_change_and_the_boolean_does_not(),
        "opening_is_a_lesion": the_opening_is_a_lesion_not_an_arm(),
        "predicate_faces_the_refuted_direction": (
            the_deciding_predicate_faces_the_refuted_direction()
        ),
        "report_215s_conditional_broadens": report_215s_conditional_broadens(),
        "conjunct": {
            "conjunct": "binding_stratum_served",
            "status": "UNMET",
            "route_status": "PARTIAL",
            "programme_verdict": "NOT DURABLE",
            "stratum": stratum.name,
            "reached_intraventricularly": stratum.reached_intraventricularly,
            "reached_systemically": stratum.reached_systemically,
            "nothing_here_promotes_an_open_route": (
                "Invariant 7: an open route is never promoted to closed. Nothing here closes "
                "anything either way -- an unmet conjunct's grounds move from silence to "
                "measurement, in the adverse direction"
            ),
        },
        "read_the_program_summary_do_not_assert_it": (
            "program_closure_summary() remains the only statement of the verdict. L6 is PARTIAL "
            "and the lymphoma programme is NOT DURABLE."
        ),
    }


def tracer_route_asymmetry_claim() -> Claim:
    """The gradeable claim: a measured baseline and a measured second seal, both adverse."""
    return Claim(
        name="l6-tracer-route-asymmetry",
        statement=(
            f"In dogs, protein tracer injected intravenously did not appear in the endoneurial "
            f"space of the spinal nerve root, while tracer injected into the subarachnoid space "
            f"crossed into it (PMID 8235811); graded compression opened the endoneurial vessels "
            f"from 15 gram-force but the perineurium remained intact to tracer at 60 gram-force "
            f"(PMID 12168661); and a 7.5 gram-force chronic insult produced Wallerian "
            f"degeneration with macrophage infiltration at one to three weeks (PMID 14656677). "
            f"The systemic route into L6's binding stratum is therefore refused on a canine "
            f"measurement rather than on silence, the compartment is measured as two seals in "
            f"series with only the first opened, and the only demonstrated opening is a nerve "
            f"lesion. Report 210's requirement is {REQUIRED_NERVE_ENGAGEMENT:.6f} and remains "
            f"unmeasured. binding_stratum_served stays UNMET."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 8235811; PMID 12168661; PMID 14656677; requirement from "
                "l6_arm_access_resolution.REQUIRED_NERVE_ENGAGEMENT (report 210); stratum record "
                "from l6_site_resolution.binding_subcompartment (report 125)"
            ),
            note=(
                "Canine data throughout, so no species transfer. The transfer is of COMPARTMENT "
                "-- lumbar nerve root and dorsal root ganglion to the sealed distal endoneurium "
                "-- and of CONTEXT: compression radiculopathy to neurolymphomatosis. Both run in "
                "the adverse direction, which is why they are made. No transferred_value is "
                "recorded because no quantity transfers: 'did not appear' is a detection "
                "statement whose floor the papers do not state, and 'markedly increased' is not "
                "a fold-change. Invariant 7: no open route is promoted here."
            ),
            transfer_direction=(
                "canine lumbar nerve root and dorsal root ganglion under mechanical compression "
                "-> the sealed distal endoneurium in canine neurolymphomatosis. ADVERSE to the "
                "route and A FORTIORI: the source site is recorded in the same literature as "
                "lacking a blood-nerve barrier and as more permeable than other nerve tissue, so "
                "a systemic route that fails there fails in the sealed stratum"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the sealed distal endoneurium, which under report 120's rule sets the "
                "requirement. The CSF-facing proximal root is NOT credited, following "
                "l6_site_resolution's own statement that crediting it is the averaging report 129 "
                "was retracted for. The fraction is of the evidence base and not of any "
                "population, following l6_diseased_nerve_permeability's convention"
            ),
            stipulated_inputs=(
                (
                    "that 'did not appear in the endoneurial space' bounds baseline systemic entry "
                "below 1e-1 of the stratum, the papers stating no detection limit"
                ),
                (
                    "that a canine compression preparation's barrier behaviour bounds the same "
                "barrier's behaviour in a tumour-infiltrated nerve, in the adverse direction"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "binding_stratum_served", "tracer", "adverse", "report-216"),
    )


def what_the_tracer_evidence_does_not_establish() -> tuple[str, ...]:
    """Twelve limits. The first four are the ones most likely to be over-read."""
    return (
        (
            "THAT THE SYSTEMIC BASELINE IS ZERO. 'Did not appear' is bounded by a detection limit "
        "none of the three papers states. The honest reading is 'below detection by Evans blue "
        "albumin fluorescence and horseradish peroxidase electron microscopy'. The sweep's range "
        "starts at 1e-6 rather than at 0 for that reason."
        ),
        (
            "THAT THE CSF ROUTE IS CREDITED. The subarachnoid-to-endoneurial transfer is at the "
        "CSF-facing proximal root. Crediting it for this compartment is the averaging report 129 "
        "was retracted for, and reports 107 and 126 independently bar an intrathecal and a "
        "delivery arm from this route's other two conjuncts."
        ),
        (
            "THAT ANY CONJUNCT, ROUTE OR VERDICT MOVES. binding_stratum_served stays UNMET, L6 stays "
        "PARTIAL, the programme stays NOT DURABLE. An unmet conjunct whose grounds improve is "
        "still an unmet conjunct."
        ),
        (
            "THAT NO OBTAINABLE OPENING EXISTS. It establishes that the only canine-measured one is a "
        "nerve lesion and that the package owns no barrier-opening arm for this barrier. Absence "
        "of a demonstrated arm is not a proof that none is possible, and this module does not "
        "claim one."
        ),
        (
            "THAT A PROTEIN TRACER PREDICTS A CELL. Evans blue albumin and horseradish peroxidase are "
        "~67 kDa and ~44 kDa proteins moving by diffusion and vesicular transport. A lymphocyte "
        "crosses an endothelium by adhesion and diapedesis, an active process with its own "
        "molecular requirements. The tracer result bounds the PARACELLULAR and TRANSCELLULAR "
        "routes for a solute, not the diapedesis route for a cell -- and report 215's canine "
        "series show cells do cross when the barrier is inflamed. The two results are consistent "
        "and neither substitutes for the other."
        ),
        (
            "THAT THE PERINEURIUM IS IN SERIES FOR A CELL -- this module's first draft said it "
        "was, and that claim is WITHDRAWN. PMID 32142802 assigns leukocyte influx to the "
        "endoneurial microvessels and interstitial flux from the freely permeable epineurium to "
        "the perineurium, and names the endoneurial microvascular endothelium as the blood-nerve "
        "barrier proper. The vasa nervorum pierce the perineurium, so a blood-borne cell meets "
        "one seal. PMID 12168661's 60 gram-force result bounds the interstitial route, which a "
        "systemic small molecule or antibody takes. No experiment here tests the inward "
        "interstitial direction either, and that remains a gap and not a result."
        ),
        (
            "THAT COMPRESSION RADICULOPATHY MODELS A TUMOUR-INFILTRATED NERVE. One is mechanical with "
        "Wallerian degeneration downstream; the other is a neoplastic infiltrate. Report 147 "
        "already found the canine neurolymphomatous nerve imaged as normal in life while "
        "massively infiltrated at necropsy, so the infiltrated nerve is not shown to be "
        "inflammation-permeable at all."
        ),
        (
            "A DOSE-RESPONSE CURVE FOR BARRIER OPENING. The four gram-force settings are the "
        "experiments' own and nothing is interpolated between them. 'Markedly increased' is the "
        "published word and is not a fold-change; no multiplier is derived anywhere here."
        ),
        (
            "A NUMBER FOR THE REQUIREMENT. Report 210's 0.702128 engagement fraction remains "
        "unmeasured for any arm in any species, and report 203's per-cycle reach floor of 1.33% "
        "to 17.60% is a different quantity for the same conjunct. That the conjunct has two "
        "requirement figures in different units is a defect this module records and does not fix."
        ),
        (
            "ANY CHANGE TO _decide_l6. The deciding predicate still prices systemic penetration, "
        "report 180's prescription still cannot be performed for report 208's reason, and report "
        "210's per-stratum cns_access repair is still named and not built. This module adds only "
        "that the repair needs a DIRECTION as well as a stratum."
        ),
        (
            "THAT THE SPECIES QUESTION IS CLOSED FOR THE OPENING. These are dogs, which is the point; "
        "but barrier-opening magnitude is unmeasured in dog and in every other species, for every "
        "intervention, as report 215 found."
        ),
        (
            "THAT THE PACKAGE'S SIX CANINE ENDONEURIAL SERIES AGREE ON ANYTHING QUANTITATIVE. Three "
        "from report 215 and three here measure presence, localisation and tracer crossing. Not "
        "one reports cells per unit area, a flux, a kinetic constant or an engaged-fibre "
        "fraction. The evidence base for this stratum is now six canine series deep and zero "
        "numbers wide."
        ),
    )
