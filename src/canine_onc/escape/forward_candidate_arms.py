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

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "FORWARD_CANDIDATE_ARMS",
    "extend_with_forward_candidates",
]

#: Systemic perfusion of the common sanctuaries (lung, liver, node). Where a disease's sanctuary
#: is the CNS, the GPX4 inhibitor's own proposed csf/plasma ratio of 0.05 applies instead, which
#: is precisely why the earlier apparatus carried a separate intrathecal candidate for that case.
_SANCTUARY_ACCESS_SYSTEMIC: float = 0.85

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
        cns_access=_SANCTUARY_ACCESS_SYSTEMIC,
        # From the tag: p53/BCL2-independent. Ferroptosis proceeds without caspase activation,
        # so an anti-apoptotic buffer does not block it.
        momp_dependent=False,
        # Forward proposal with proposed PK: bounded from above until a canine PK/PD study exists.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD non-substrate cytotoxic",
        0.110,
        "FORWARD PROPOSAL. The earlier apparatus closed L1 (P-gp/ABCB1 and BCRP/ABCG2 efflux) "
        "with this class under Michaelis-Menten efflux kinetics. independence_tag: "
        "non_pump_substrate. PK values proposed; per-day rate is MODELLED",
        # The whole point of the class: not a transport substrate, so the efflux tail misses it.
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        # It remains a conventional cytotoxic in its KILL -- replication-dependent and
        # MOMP-gated. Escaping efflux is not escaping apoptosis evasion or quiescence.
        quiescent_retention=0.10,
        adherent_retention=0.55,
        cns_access=_SANCTUARY_ACCESS_SYSTEMIC,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD triple adhesion blocker",
        0.080,
        "FORWARD PROPOSAL. The earlier apparatus closed L8 (niche protection / CAM-DR) with this "
        "class. Blocking integrin engagement removes the survival signal rather than killing, so "
        "it is priced as a low-rate arm. PK values proposed; per-day rate is MODELLED",
        # Its defining property: it is the arm CAM-DR cannot blunt, because it is what abolishes
        # CAM-DR. Myeloma (report 321) is the disease this most directly addresses.
        adherent_retention=1.00,
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        # Removing a survival signal does not kill a cell that is not dividing.
        quiescent_retention=0.20,
        cns_access=_SANCTUARY_ACCESS_SYSTEMIC,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD intrathecal small molecule",
        0.100,
        "FORWARD PROPOSAL. The earlier apparatus closed L6 (reservoir/sanctuary clearance) with "
        "this class under a plasma/CSF partition model. Delivery is PAST the barrier rather than "
        "through it. PK values proposed; per-day rate is MODELLED",
        defeated_by_chemo_resistance=True,
        # Reaches the sanctuary -- which is the only axis it addresses.
        cns_access=0.95,
        quiescent_retention=0.10,
        adherent_retention=0.60,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "FORWARD quadruple checkpoint blockade",
        0.100,
        "FORWARD PROPOSAL. The earlier apparatus closed L9/L11-L13 (PD-L1 upregulation, T-cell "
        "exhaustion, MHC-I loss) with this class under a T-cell exhaustion integrator. PK values "
        "proposed; per-day rate is MODELLED",
        # Restoring a T-cell response requires the target to PRESENT antigen on MHC-I. MHC-I loss
        # is itself one of the mechanisms in this group, so checkpoint blockade does not answer
        # it -- the arm is antigen-dependent and must be marked so.
        defeated_by_antigen_loss=True,
        defeated_by_chemo_resistance=False,
        quiescent_retention=1.00,
        adherent_retention=0.80,
        cns_access=_SANCTUARY_ACCESS_SYSTEMIC,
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
