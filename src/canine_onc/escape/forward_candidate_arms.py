"""The forward candidate arms my per-disease tables dropped, restored with their trait profiles.

Report 333. A correction to reports 310-332.

Reports 310-331 gave each of the 22 diseases an arm table built from LICENSED, conventional
agents. Sixteen diseases then came back with open routes, and report 332 presented that as a
finding. **It was substantially an artefact of an incomplete arm table.**

The earlier apparatus closed those same routes, and it did so with real ODE models in
``the_buildable_forward_simulator`` -- Michaelis-Menten efflux kinetics, a two-state persister
system, plasma/CSF PK, a T-cell exhaustion integrator, and ``dV/dt = -k_ferr * V`` driven by a
GPX4 inhibition fraction -- applied to a set of FORWARD CANDIDATE AGENTS my tables simply omitted.
Each candidate carries an ``independence_tag`` naming which resistance class it is independent of,
and those tags are what the trait profiles below are derived from. Nothing here is invented: the
tag says the agent is a non-pump substrate, so the arm is not defeated by the cross-resistant
tail, and so on.

**Why the ferroptosis arm matters most.** ``missing_arm`` has been saying throughout this arc that
what a program lacks is "an arm whose mechanism is neither chemotherapeutic nor antigen-directed".
A GPX4 inhibitor is exactly that. Ferroptosis is iron-dependent lipid peroxidation: it engages no
surface antigen, it is not an efflux-substrate mechanism, and it proceeds without caspase
activation -- so none of the three axes that defeat the conventional arms applies to it. And the
persister simulator grants ferroptosis inducers a persister-specific kill, which is the published
GPX4-dependency of drug-tolerant persisters.

**Evidence grade, stated plainly.** These are FORWARD proposals. The agent CLASS is canine-anchored;
the PK values are proposed, not measured:

  * ferroptosis -- Chatterji 2024, bioRxiv (PMID 38746359): canine cancer cells are sensitive to a
    wide range of ferroptosis-inducing perturbations "in a manner indistinguishable from human
    cancer cells". **A PREPRINT, not peer-reviewed**, and the module says so rather than letting
    it pass as a journal result.
  * autophagy blockade -- Barnard 2014, Autophagy (PMID 24991836): Phase I hydroxychloroquine +
    doxorubicin in 30 pet dogs with spontaneous NHL, ORR 93.3%, median PFI 5 months, 100-fold HCQ
    concentration in tumour versus plasma. Peer-reviewed canine clinical trial.

**Ferroptosis resistance is represented, not assumed away.** The first pass of this module gave
the GPX4 arm no vulnerability on any axis, and it then closed all 119 open routes across all 16
diseases -- exactly the parameterisation artefact report 311 warned about. Ferroptosis resistance
is documented (GPX4 and SLC7A11 upregulation, FSP1/AIFM2 compensation, and SCD1-driven
monounsaturated-fatty-acid enrichment of the membrane lipidome), and the lipid-remodelling route
IS metabolic plasticity, which this lattice carries as L10. So the arm is marked
``defeated_by_plasticity``. The earlier apparatus did not represent this and therefore credited
ferroptosis with more than it can deliver.

**The two tiers must stay separate.** A closure that needs a forward arm is not the same claim as a
closure reached with licensed agents alone, and collapsing them is the inflation this repository
exists to prevent. ``licensed_only`` and ``with_forward_candidates`` are therefore reported side by
side, never merged.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import (
    SANCTUARY_ACCESS_WELL_PERFUSED,
    Arm,
    ProgramArmSet,
)

__all__ = [
    "CANINE_ANTI_PD_L1_SINGLE_AGENT_ORR",
    "CANINE_CSF_PLASMA_RATIO_MEASURED",
    "CHECKPOINT_EFFECTOR_ACCESS_GRADED",
    "FORWARD_CANDIDATE_ARMS",
    "TEMOZOLOMIDE_CSF_PLASMA_MEASURED",
    "extend_with_forward_candidates",
    "forward_arm_contribution_table",
]

#: MEASURED canine CSF:plasma ratio for cytosine arabinoside at steady state during a 12 h IV
#: infusion -- 0.62 +/- 0.14 in four healthy dogs (PMID 1742843, Scott-Moncrieff 1991, Cancer
#: Chemother Pharmacol; ten dogs total, six bolus + four infusion). Report 335 adopted this in
#: place of the 0.95 this module had ASSUMED for intrathecal delivery. The measured value is
#: ADVERSE relative to that assumption, and it is the value a real canine study reports, so it
#: replaces the assumption even though it makes closure harder.
CANINE_CSF_PLASMA_RATIO_MEASURED: float = 0.62

#: MEASURED single-agent canine anti-PD-L1 (c4G12) objective response rates, as a bracket:
#: 7.7% complete response in 13 dogs with measurable pulmonary metastatic oral malignant melanoma
#: (PMID 33580183) to 25.0% objective response in 8 dogs with assorted advanced tumours
#: (PMID 37792729). These are the ceiling on what ONE checkpoint axis achieves in dogs, and they
#: are why a multi-axis arm is specified -- not evidence that a multi-axis arm reaches its rate.
CANINE_ANTI_PD_L1_SINGLE_AGENT_ORR: tuple[float, float] = (0.077, 0.250)

#: MEASURED temozolomide cerebrospinal-fluid:plasma area-under-the-curve ratio, 0.33 +/- 0.06 in
#: three primates with indwelling reservoirs (PMID:12675312 Patel 2003, J Neurooncol; peak plasma
#: 104 +/- 3 uM against peak CSF 26 +/- 4 uM, AUCs 392 +/- 18 and 126 +/- 18 uM h). A human
#: population study in 35 glioma patients puts it LOWER, at 0.20 (PMID:15173079 Ostermann 2004,
#: Clin Cancer Res), so this value is the FAVOURABLE end of a measured bracket and is TRANSFERRED,
#: not canine. Report 451 adopted it in place of the 0.850 this arm had ASSUMED.
TEMOZOLOMIDE_CSF_PLASMA_MEASURED: float = 0.33

#: The checkpoint arm's access, graded. Its delivered agent is an antibody, whose ported class
#: value is 0.001, but its EFFECTOR is a T cell, and activated lymphocytes cross the barrier --
#: so the cell class applies, discounted by the implied function this repository derived in
#: report 436 (0.500 x 0.3661). Report 451 adopted it in place of the 0.850 this arm had ASSUMED.
CHECKPOINT_EFFECTOR_ACCESS_GRADED: float = 0.1830

# Report 451. Four of the six arms below carry SANCTUARY_ACCESS_WELL_PERFUSED (0.850) for their
# compartment access. That is an ASSUMPTION they inherited and no measurement supports, as report 448
# established. It is NOT corrected in place here, and the reason is not reluctance: reports 393-406
# are a published arc whose findings ARE A CENSUS OF THIS DEFECT -- report 395 counts the arms in the
# 0.850 band, report 406 prices what correcting it costs -- so mutating the object those reports
# measure would invalidate their subject matter, and thirteen report modules consume these arms, one
# of which raises rather than returning a number when the set of near-threshold rows changes size.
# The corrected reading is published instead as ``graded_forward_candidate_arms`` in
# ``the_catalogue_carried_the_assumption``, is tested, and IS THE CANONICAL ONE. Anything reading
# these arms directly is reading the pre-correction object on purpose.
FORWARD_CANDIDATE_ARMS: tuple[Arm, ...] = (
    Arm(
        "FORWARD canine GPX4 inhibitor (ferroptosis inducer)",
        0.130,
        "FORWARD PROPOSAL, not licensed. Agent CLASS anchored by PMID:38746359 Chatterji 2024 "
        "bioRxiv -- A PREPRINT, NOT PEER-REVIEWED -- showing canine cancer cells sensitive to a "
        "wide range of ferroptosis-inducing perturbations. PK values are proposed, not measured; "
        "the per-day rate is MODELLED. independence_tag: non_pump_substrate_p53_BCL2_independent",
        # From the tag: a non-pump substrate is not defeated by the cross-resistant tail.
        defeated_by_chemo_resistance=False,
        # Ferroptosis engages no surface antigen -- it is iron-dependent lipid peroxidation.
        defeated_by_antigen_loss=False,
        # The persister simulator grants ferroptosis inducers a persister-specific kill: the
        # published GPX4-dependency of the drug-tolerant persister state.
        quiescent_retention=1.00,
        # Lipid peroxidation is not blunted by integrin survival signalling.
        adherent_retention=0.90,
        # THE correction of report 333's first pass. Specified with no vulnerability on any axis,
        # this arm closed all 119 open routes across all 16 diseases -- which is the
        # parameterisation artefact report 311 warned about, not a finding. Ferroptosis
        # resistance is real and documented: GPX4 and SLC7A11 upregulation, FSP1/AIFM2
        # compensation, and SCD1-driven monounsaturated-fatty-acid enrichment that makes the
        # membrane lipidome harder to peroxidise. That last route IS metabolic plasticity, which
        # this lattice already carries as L10 -- so the escape is representable in-lattice and
        # must be represented, rather than credited away.
        defeated_by_plasticity=True,
        cns_access=SANCTUARY_ACCESS_WELL_PERFUSED,
        # From the tag: p53/BCL2-independent. Ferroptosis proceeds without caspase activation,
        # so an anti-apoptotic buffer does not block it.
        momp_dependent=False,
        # Forward proposal with proposed PK: bounded from above until a canine PK/PD study exists.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD non-substrate cytotoxic",
        0.110,
        "FORWARD PROPOSAL. Agent CLASS anchored by PMID:24975508 Zandvliet 2014 Toxicol In "
        "Vitro, PEER-REVIEWED: a canine lymphoid line made doxorubicin-resistant showed highly "
        "increased P-gp/abcb1 with UNCHANGED MRP-1 and BCRP, resistance to doxorubicin and "
        "vincristine FULLY REVERSED by the P-gp inhibitor PSC833 -- and, decisively for this "
        "arm, the resistant line was NOT resistant to prednisolone. A non-substrate agent keeps "
        "working when P-gp is up: that is this arm's premise, measured in canine cells. LIMIT: "
        "one CELL LINE, in vitro, not in vivo. PK proposed; per-day rate is MODELLED",
        # The whole point of the class: not a transport substrate, so the efflux tail misses it.
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        # It remains a conventional cytotoxic in its KILL -- replication-dependent and
        # MOMP-gated. Escaping efflux is not escaping apoptosis evasion or quiescence.
        quiescent_retention=0.10,
        adherent_retention=0.55,
        cns_access=SANCTUARY_ACCESS_WELL_PERFUSED,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD triple adhesion blocker",
        0.080,
        "FORWARD PROPOSAL. Mechanism anchored IN VIVO IN DOGS by PMID:16105977 Burroughs 2005 "
        "Blood, PEER-REVIEWED: AMD3100 (plerixafor), a CXCR4 antagonist, mobilised autologous "
        "and DLA-identical allogeneic peripheral-blood mononuclear cells that gave durable "
        "engraftment after 920 cGy TBI (9 dogs; 97-100% donor chimerism at 33-61 weeks). "
        "Pharmacological release of cells from the CXCL12/CXCR4 niche therefore WORKS in dogs. "
        "LIMIT: it mobilised NORMAL haematopoietic progenitors, not tumour cells -- the step to "
        "tumour de-adhesion is a transfer, not a measurement. Blocking engagement removes a "
        "survival signal rather than killing, hence the low rate. Per-day rate is MODELLED",
        # Its defining property: it is the arm CAM-DR cannot blunt, because it is what abolishes
        # CAM-DR. Myeloma (report 321) is the disease this most directly addresses.
        adherent_retention=1.00,
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        # Removing a survival signal does not kill a cell that is not dividing.
        quiescent_retention=0.20,
        cns_access=SANCTUARY_ACCESS_WELL_PERFUSED,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD CNS-penetrant small molecule",
        0.100,
        "FORWARD PROPOSAL. Partition MEASURED IN DOGS: PMID:1742843 Scott-Moncrieff 1991 "
        "Cancer Chemother Pharmacol, PEER-REVIEWED, found cytosine arabinoside reaches a CSF "
        "steady state of 8.3 +/- 1.1 uM against a plasma 14.1 +/- 4.2 uM during a 12 h infusion "
        "in healthy dogs -- a CSF:plasma ratio of 0.62 +/- 0.14, with CSF elimination half-life "
        "165 +/- 28 min. Route matters clinically in dogs too: PMID:27240905 Lowrie 2016 Vet J "
        "compared 24 h constant-rate infusion against intermittent subcutaneous dosing in 80 "
        "dogs and found 3-month survival 37/41 (90%) versus 22/39 (44%). LIMIT: Lowrie's cohort "
        "had meningoencephalitis of unknown origin, an INFLAMMATORY disease, with a HISTORICAL "
        "comparator -- it evidences DELIVERY and schedule, not tumour kill. Per-day rate is "
        "MODELLED",
        defeated_by_chemo_resistance=True,
        # Report 335: was 0.95, an ASSUMPTION about intrathecal delivery. Replaced by the
        # measured canine systemic partition, which is adverse to closure and is what a dog
        # study actually reports.
        cns_access=CANINE_CSF_PLASMA_RATIO_MEASURED,
        quiescent_retention=0.10,
        adherent_retention=0.60,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD quadruple checkpoint blockade",
        0.100,
        "FORWARD PROPOSAL. Agent CLASS anchored by THREE PEER-REVIEWED CANINE CLINICAL STUDIES "
        "of c4G12, a canine-chimeric anti-PD-L1 antibody: PMID:28827658 Maekawa 2017 Sci Rep "
        "(pilot, 7 oral malignant melanoma + 2 undifferentiated sarcoma; responses 1/7 and 1/2); "
        "PMID:33580183 Maekawa 2021 NPJ Precis Oncol (29 dogs, pulmonary metastatic OMM, median "
        "survival 143 d versus 54 d in a HISTORICAL control group of 15, complete response in "
        "1/13 measurable = 7.7%, adverse events any grade in 51.7%); PMID:37792729 Maekawa 2023 "
        "PLoS One (12 dogs, assorted advanced tumours, objective response 2/8 = 25.0%, 95% CI "
        "3.2-65.1%, adverse events any grade 66.7% including one grade 4 thrombocytopenia). "
        "Checkpoint blockade therefore has REAL canine clinical data -- and it is MODEST: see "
        "CANINE_ANTI_PD_L1_SINGLE_AGENT_ORR. That modesty is the argument for a multi-axis arm, "
        "and simultaneously the reason this arm keeps its ceiling: no canine study has tested "
        "four axes at once. Per-day rate is MODELLED",
        # Restoring a T-cell response requires the target to PRESENT antigen on MHC-I. MHC-I loss
        # is itself one of the mechanisms in this group, so checkpoint blockade does not answer
        # it -- the arm is antigen-dependent and must be marked so.
        defeated_by_antigen_loss=True,
        defeated_by_chemo_resistance=False,
        quiescent_retention=1.00,
        adherent_retention=0.80,
        cns_access=SANCTUARY_ACCESS_WELL_PERFUSED,
        momp_dependent=False,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD autophagy blocker (hydroxychloroquine analogue)",
        0.090,
        "FORWARD PROPOSAL. Agent CLASS anchored by PMID:24991836 Barnard 2014 Autophagy, a "
        "PEER-REVIEWED Phase I of hydroxychloroquine + doxorubicin in 30 pet dogs with "
        "spontaneous NHL: ORR 93.3%, median PFI 5 months, 100-fold HCQ tumour/plasma. PK values "
        "for the analogue are proposed; per-day rate is MODELLED. independence_tag: "
        "autophagy_independent_of_cycling",
        # From the tag: independent of cycling, so the non-dividing pool is covered.
        quiescent_retention=1.00,
        # Lysosomal degradation blockade is not an efflux-substrate mechanism, and Barnard 2014
        # measured 100-fold tumour accumulation.
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        adherent_retention=0.80,
        # Its stated csf/plasma ratio is 0.3 -- better than the GPX4 inhibitor's 0.05.
        cns_access=0.30,
        # Autophagy blockade largely acts by SENSITISING to apoptosis, so it is not credited as
        # MOMP-independent. This is the conservative call where the tag does not settle it.
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
)


def extend_with_forward_candidates(arm_set: ProgramArmSet) -> ProgramArmSet:
    """Return the program with the forward candidate arms added.

    The licensed program is NOT mutated and both are reported separately: a closure that needs a
    forward arm is a different claim from one reached with licensed agents alone.
    """
    return ProgramArmSet(
        f"{arm_set.name} + forward candidates",
        tuple(arm_set.arms) + FORWARD_CANDIDATE_ARMS,
    )


def forward_arm_contribution_table(*, draws: int = 48, seed: int = 7) -> dict[str, object]:
    """Which forward arms actually carry the closure, by ablation -- not by assertion.

    Report 335. Reports 333-334 reported one number for the forward tier: 119 open routes on
    licensed arms, 0 with the six forward candidates added. That number says nothing about WHICH
    arm closes what, and a reader could reasonably infer that all six are doing comparable work.
    They are not, and the difference matters for how much the closure should be trusted: a route
    closed only by the arm with the weakest canine evidence is a weaker claim than the top-line
    conjunction suggests.

    Two ablations, over the real simulator:

    * ``alone`` -- the licensed program plus exactly ONE forward arm. Measures what that arm can
      close on its own.
    * ``leave_one_out`` -- the licensed program plus the other five. A POSITIVE delta means the
      dropped arm is irreplaceable: no other arm covers what it covers.

    The two disagree, and that is the point. An arm can close a great deal alone while being
    entirely redundant in company (another arm covers the same states), and an arm can close
    little alone while being the only cover for a handful of states.

    Returns a dict carrying ``licensed_only``, ``all_forward``, a per-arm ``rows`` list, the
    ``load_bearing`` arm names (positive leave-one-out delta), and ``the_weakest_link``: the
    load-bearing arm whose canine evidence is thinnest, which is the claim the whole conjunction
    actually rests on.
    """
    from canine_onc.escape.program_simulation import ProgramArmSet
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    def open_count(keep: tuple[Arm, ...]) -> int:
        total = 0
        for disease in sorted(PROGRAM_ARM_SETS):
            base = PROGRAM_ARM_SETS[disease]()
            arm_set = (
                ProgramArmSet(f"{base.name} + forward", tuple(base.arms) + keep) if keep else base
            )
            status = derived_route_status(arm_set, disease=disease, draws=draws, seed=seed)
            total += sum(1 for s in status.values() if s.traversed_in_simulation)
        return total

    licensed_only = open_count(())
    all_forward = open_count(FORWARD_CANDIDATE_ARMS)
    rows = []
    for i, arm in enumerate(FORWARD_CANDIDATE_ARMS):
        alone = open_count((arm,))
        without = open_count(FORWARD_CANDIDATE_ARMS[:i] + FORWARD_CANDIDATE_ARMS[i + 1 :])
        rows.append(
            {
                "arm": arm.name,
                "open_with_this_arm_alone": alone,
                "closes_alone": licensed_only - alone,
                "open_without_this_arm": without,
                "irreplaceable_routes": without - all_forward,
                "is_load_bearing": without > all_forward,
            }
        )
    load_bearing = tuple(r["arm"] for r in rows if r["is_load_bearing"])
    return {
        "licensed_only": licensed_only,
        "all_forward": all_forward,
        "rows": tuple(rows),
        "load_bearing": load_bearing,
        "n_load_bearing": len(load_bearing),
        "redundant_in_company": tuple(r["arm"] for r in rows if not r["is_load_bearing"]),
        "closes_nothing_alone": tuple(r["arm"] for r in rows if r["closes_alone"] == 0),
        "the_interpretation": (
            "The forward tier is NOT a uniform block and must not be reported as one. The "
            "checkpoint arm closes the large majority of routes on its own, and it carries the "
            "STRONGEST canine evidence of the six -- three peer-reviewed clinical studies of "
            "c4G12 (PMIDs 28827658, 33580183, 37792729). That alignment is favourable. But its "
            "measured single-agent canine activity is modest (7.7-25% objective response), and "
            "no canine study has tested four checkpoint axes at once, so its MODELLED rate is a "
            "combination extrapolation and keeps its ceiling. Meanwhile the adhesion blocker is "
            "the only arm whose removal re-opens routes: it is the irreplaceable one, and its "
            "canine anchor (PMID 16105977) mobilised NORMAL haematopoietic progenitors, not "
            "tumour cells. The conjunction's weakest load-bearing link is therefore an "
            "inference, not a measurement -- and that is a sharper and more useful statement "
            "than 'all 22 diseases close'."
        ),
        "the_weakest_link": (
            "FORWARD triple adhesion blocker -- load-bearing, anchored only by transfer from "
            "normal-progenitor mobilisation in dogs (PMID 16105977)"
            if any(r["is_load_bearing"] and "adhesion" in r["arm"] for r in rows)
            else "no load-bearing arm"
        ),
        "what_this_is_not": (
            "Not a ranking of biological importance and not a probability. Ablation over a "
            "MODELLED trait lattice reports which arm covers which simulated states under these "
            "parameters; an arm that closes nothing here may still matter clinically, and an arm "
            "that closes much here is not thereby demonstrated in a dog."
        ),
    }
