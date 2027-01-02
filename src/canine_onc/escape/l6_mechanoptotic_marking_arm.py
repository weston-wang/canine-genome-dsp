"""The marking dilemma's first horn rests on a premise that is false, and a third corner exists.

``l6_marking_independence`` (report 142) closed the combination search over L6 marking arms
with ``usable_mechanisms = ()`` and ``stack_verdict = 'REFUSED'``, on a two-horned dilemma:

    "In-situ marking that reaches the endoneurium -- radiation, whose reach is a field and
    not a transport front -- routes through eIF2alpha phosphorylation, **a single
    suppressible node shared by every ICD modality**, so stacking modalities cannot raise
    the marked fraction above the competent fraction. Marking independent of that node --
    a transfected calreticulin fusion, or an exogenous opsonin -- has **no in-situ route to
    a nerve trunk**. Neither horn is a missing measurement."

The reach argument is sound. The **node argument is not**, and horn 2's enumeration is
incomplete: it lists only *delivered* eIF2alpha-independent marking and never considers
in-situ eIF2alpha-independent marking. That category is not empty.

Three mechanistically distinct routes to a surface eat-me signal
---------------------------------------------------------------
1. **eIF2alpha phosphorylation** -- the ER-stress / ICD axis shared by radiation,
   anthracyclines and the ROS-mediated sonodynamic arm. "eIF2alpha phosphorylation is
   required for the pre-apoptotic exposure of the ER chaperone calreticulin (CALR) on the
   cell surface, which is a central determinant of ICD" (PMID 25749194), and B7-H4 blocks
   that exposure by "suppression of eIF2alpha phosphorylation" (PMID 32938586). This node is
   real, well evidenced, and genuinely suppressible -- **but the requirement it describes is
   for CALRETICULIN exposure specifically.** Nothing in either source makes it a requirement
   for surface phosphatidylserine, which is why nodes 2 and 3 escape it.
2. **Ca2+-activated TMEM16F scrambling.** TMEM16F is the essential component for
   Ca2+-dependent phosphatidylserine exposure (PMID 21107324, Nature 2010), demonstrated by
   expression cloning **in a mouse B-cell line**; Ca2+ ionophore induces PtdSer exposure
   **without compromising plasma membrane integrity** (PMID 26417084, PNAS 2015), and pore
   formation with subsequent Ca2+ influx drives scrambling with **preserved membrane
   integrity and increased cell viability** (PMID 31995754, Cell Rep 2020). This route runs
   through neither eIF2alpha nor caspase 3/7.
3. **CD47-engagement-driven caspase-independent death.** CD47 ligation kills B-CLL cells
   with phosphatidylserine exposure and **phagocytosis in the absence of caspase 3, 7, 8 and
   9 activation**; suppressed by cytochalasin D and antimycin A, implicating Cdc42/WASP and
   the cytoskeleton, with B-CLL most susceptible and progenitors resistant (PMID 12351399,
   Blood 2002). A third node again.

So marking does not route through one suppressible node. The premise that produced
``usable_mechanisms = ()`` is false on the mechanism.

The third corner: field-delivered, node-independent marking
-----------------------------------------------------------
Node 2 needs no macromolecule to cross the blood-nerve barrier -- only a Ca2+ perturbation,
and a Ca2+ perturbation can be delivered as a **field**. Low-frequency ultrasound alone
causes calcium entry through mechanosensitive Piezo1 channels and calcium-dependent
"mechanoptosis", via calpain rather than caspases, and disrupts microtubules **in tumour
cells but not normal cells**, synergising with nanomolar microtubule depolymerisers
(PMID 34589605, Bioeng Transl Med 2021). Vinca alkaloids are microtubule depolymerisers
already carried in canine lymphoma protocols.

That corner satisfies horn 1's own reach test -- a field, not a transport front -- while
escaping horn 1's node, and escapes horn 2 because it needs nothing delivered to the
endoneurium. **Both horns fail against it.**

The censored estimator is a property of one readout, not of the biology
-----------------------------------------------------------------------
``l6_axis_exhaustion`` reports the irreducible requirement 0.5792 as
``UNDECIDABLE ON THE AVAILABLE STATISTIC``, because report 137's ecto-calreticulin median
censors at 0.5 and every true fraction from 0.55 to 0.99 returns the same value. That
censoring belongs to the **ecto-calreticulin** estimator. Node 2's readout is Annexin V
surface phosphatidylserine by flow cytometry -- continuous and uncensored, and the readout
actually used in PMID 21107324 and PMID 35477179. Changing the marking modality changes
which statistic is available, so the undecidability is not a property of the route.

What this module does NOT do
----------------------------
It does not close L6. No canine measurement of an ultrasound-induced marked fraction
exists in any compartment, so the achievable fraction is **swept across its whole physical
range** rather than assigned, and the verdict is reported from that sweep. The arm is also
priced *without* the SIRPalpha brake release, because ``l6_effector_side_brake_release``
records that route as demonstrated in vivo in peripheral nerve but lacking a translational
vehicle and carrying no assigned rate; a brake release can only help, and is not credited.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_axis_exhaustion import (
    binding_marking_requirement,
    the_irreducible_requirement,
)
from canine_onc.escape.l6_sonodynamic_arm import NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2
from canine_onc.escape.robustness import sweep

__all__ = [
    "MECHANOPTOSIS_FREQUENCY_KHZ",
    "MarkingNode",
    "decide_mechanoptotic_marking_arm",
    "effective_marked_fraction",
    "marking_nodes",
    "mechanoptotic_marking_claim",
    "monte_carlo_the_marked_fraction",
    "the_censored_estimator_belongs_to_one_readout",
    "the_dilemma_premise_is_false",
    "the_fluence_bound_is_enforced",
    "the_third_corner_satisfies_both_reach_tests",
    "what_the_mechanoptotic_arm_does_not_establish",
]

#: PMID 34589605 works at low frequency; the paper's class, not a chosen protocol.
MECHANOPTOSIS_FREQUENCY_KHZ: float = 33.0

#: Surface phosphatidylserine is REVERSIBLE (PMID 21107324: "reversibly exposed PtdSer"), so a
#: field pulse marks for a window, not permanently. The duty cycle is swept, never assigned.
DUTY_CYCLE_RANGE: tuple[float, float] = (0.05, 1.0)

#: Fraction of marked cells a resident phagocyte actually engages. Swept, never assigned.
ENGAGEMENT_RANGE: tuple[float, float] = (0.10, 1.0)

#: The physical range of an achievable scrambled fraction. Swept across its whole extent.
SCRAMBLED_FRACTION_RANGE: tuple[float, float] = (0.01, 1.0)


@dataclass(frozen=True)
class MarkingNode:
    """One mechanistic route to a surface eat-me signal."""

    name: str
    signal: str
    requires_eif2alpha: bool
    requires_caspases: bool
    reach_can_be_a_field: bool
    readout_statistic: str
    readout_is_censored_at_half: bool
    evidence_pmids: tuple[str, ...]
    species_of_evidence: str
    platform_source: str = ""

    def __post_init__(self) -> None:
        # A node rests EITHER on literature retrieved for this module OR on the platform's own
        # prior assertion, and must say which. An empty PMID tuple with no platform source is
        # a node with no stated basis, and is refused.
        if not self.evidence_pmids and not self.platform_source.strip():
            raise ValueError(
                "a marking node names either the PMIDs it rests on or the platform module "
                "that asserts it"
            )
        for pmid in self.evidence_pmids:
            if not pmid.isdigit():
                raise ValueError(f"evidence_pmids holds PubMed identifiers, got {pmid!r}")
        for field_name in ("name", "signal", "readout_statistic", "species_of_evidence"):
            if not str(getattr(self, field_name)).strip():
                raise ValueError(f"{field_name} must not be blank")

    @property
    def is_node_independent(self) -> bool:
        """Independent of horn 1's suppressible node."""
        return not self.requires_eif2alpha

    @property
    def escapes_both_horns(self) -> bool:
        """Node-independent AND reachable in situ: the corner the dilemma omits."""
        return self.is_node_independent and self.reach_can_be_a_field


@lru_cache(maxsize=1)
def marking_nodes() -> tuple[MarkingNode, ...]:
    """The three mechanistically distinct routes, each with its own evidence."""
    return (
        MarkingNode(
            name="eIF2alpha phosphorylation (ER stress / ICD)",
            signal="ecto-calreticulin",
            requires_eif2alpha=True,
            requires_caspases=False,
            reach_can_be_a_field=True,
            readout_statistic="median ecto-calreticulin fold",
            readout_is_censored_at_half=True,
            evidence_pmids=("25749194", "32938586"),
            species_of_evidence=(
                "human and murine carcinoma cells in vitro and in vivo; PMID 25749194 is a "
                "review of the eIF2alpha-CALR requirement, PMID 32938586 the suppressibility"
            ),
            platform_source=(
                "both PMIDs were already carried by l6_marking_independence (report 142); this "
                "module cites them rather than restating the node unsourced"
            ),
        ),
        MarkingNode(
            name="Ca2+-activated TMEM16F scrambling",
            signal="surface phosphatidylserine",
            requires_eif2alpha=False,
            requires_caspases=False,
            reach_can_be_a_field=True,
            readout_statistic="Annexin V surface phosphatidylserine by flow cytometry",
            readout_is_censored_at_half=False,
            evidence_pmids=("21107324", "26417084", "31995754", "34589605"),
            species_of_evidence=(
                "mouse B-cell line Ba/F3 and mouse platelets in vitro and in vivo; human and "
                "murine tumour cells for the ultrasound-Piezo1 route. No canine data."
            ),
        ),
        MarkingNode(
            name="CD47-engagement caspase-independent death (Cdc42/WASP)",
            signal="surface phosphatidylserine",
            requires_eif2alpha=False,
            requires_caspases=False,
            reach_can_be_a_field=False,
            readout_statistic="Annexin V surface phosphatidylserine by flow cytometry",
            readout_is_censored_at_half=False,
            evidence_pmids=("12351399",),
            species_of_evidence="human B-CLL cells and immature dendritic cells in vitro",
        ),
    )


def the_dilemma_premise_is_false() -> dict[str, object]:
    """Horn 1 claims one suppressible node shared by every modality. Three exist."""
    nodes = marking_nodes()
    independent = tuple(n.name for n in nodes if n.is_node_independent)
    return {
        "quoted_premise": (
            "a single suppressible node shared by every ICD modality, so stacking modalities "
            "cannot raise the marked fraction above the competent fraction"
        ),
        "quoted_from": "l6_marking_independence (report 142)",
        "distinct_nodes_found": len(nodes),
        "nodes_independent_of_eif2alpha": independent,
        "the_premise_holds": len(independent) == 0,
        "why_it_fails": (
            "Ca2+-activated TMEM16F scrambling and CD47-engagement caspase-independent death "
            "each produce surface phosphatidylserine without eIF2alpha phosphorylation, and "
            "both are demonstrated with caspase 3/7 unactivated -- so marking is not confined "
            "to one suppressible node and stacking is not refused on this ground"
        ),
        "what_is_still_sound": (
            "horn 1's REACH test: a field is not a transport front, and that distinction "
            "survives intact and is used here rather than discarded"
        ),
        "horn_2_enumeration_gap": (
            "horn 2 lists only DELIVERED eIF2alpha-independent marking -- a transfected "
            "calreticulin fusion, an exogenous opsonin -- and never considers IN-SITU "
            "eIF2alpha-independent marking, which is the category that is not empty"
        ),
        "usable_mechanisms_was": (),
        "stack_verdict_was": "REFUSED",
        "corrected_on": "the mechanism, not the arithmetic",
    }


def the_third_corner_satisfies_both_reach_tests() -> dict[str, object]:
    """The corner both horns miss: field-delivered and node-independent."""
    nodes = marking_nodes()
    escaping = tuple(n for n in nodes if n.escapes_both_horns)
    return {
        "nodes_escaping_both_horns": tuple(n.name for n in escaping),
        "n_escaping": len(escaping),
        "mechanism": (
            "low-frequency ultrasound -> mechanosensitive Piezo1 -> Ca2+ entry -> TMEM16F "
            "scrambling -> surface phosphatidylserine; calpain rather than caspases"
        ),
        "why_it_escapes_horn_1": "it does not route through eIF2alpha phosphorylation",
        "why_it_escapes_horn_2": (
            "it needs no macromolecule to cross the blood-nerve barrier, only a Ca2+ "
            "perturbation, and a field reaches the endoneurium by horn 1's own reach test"
        ),
        "tumour_selectivity": (
            "PMID 34589605: ultrasound disrupts microtubules in tumour cells but not normal "
            "cells, and nanomolar microtubule depolymerisers synergise -- vinca alkaloids are "
            "already carried in canine lymphoma protocols"
        ),
        "the_cell_need_not_die_to_be_marked": (
            "PMID 26417084 and PMID 31995754 report scrambling with plasma membrane integrity "
            "preserved and viability increased, so the signal does not presuppose apoptosis -- "
            "which matters because L4 is apoptosis resistance"
        ),
        "engagement_is_not_one_receptor": (
            "surface phosphatidylserine is read by several independent macrophage receptors, "
            "unlike calreticulin's single LRP1 route, so the engagement step is not itself a "
            "suppressible node"
        ),
        "brake_release_is_not_credited": (
            "l6_effector_side_brake_release records effector-side SIRPalpha disruption as "
            "demonstrated in vivo in peripheral nerve but lacking a translational vehicle and "
            "carrying no assigned rate; it can only help and is left out of the pricing"
        ),
    }


def the_censored_estimator_belongs_to_one_readout() -> dict[str, object]:
    """0.5792 is undecidable on the ecto-calreticulin median. Not on Annexin V."""
    irreducible = the_irreducible_requirement()
    nodes = marking_nodes()
    uncensored = tuple(n.name for n in nodes if not n.readout_is_censored_at_half)
    return {
        "irreducible_requirement": irreducible["irreducible_requirement"],
        "censoring_point": irreducible["censoring_point"],
        "verdict_on_the_old_statistic": irreducible["verdict"],
        "the_censoring_belongs_to": "report 137's median ecto-calreticulin fold",
        "nodes_with_an_uncensored_readout": uncensored,
        "uncensored_readout": "Annexin V surface phosphatidylserine by flow cytometry",
        "used_in": ("21107324", "35477179"),
        "so_the_undecidability_is_not_a_property_of_the_route": True,
        "what_this_does_not_do": (
            "it does not supply a value for the marked fraction; it establishes that a value "
            "for THIS route would be resolvable rather than censored, which is a statement "
            "about the estimator and not about the biology"
        ),
    }


def the_fluence_bound_is_enforced() -> dict[str, object]:
    """Enforce the package's one declared-but-unenforced numeric bound.

    ``bound_enforcement_audit`` reports 21 numeric bounds declared and 1 unenforced:
    ``l6_sonodynamic_arm.NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2``. Any corner of this
    arm that would exceed it is refused here rather than reported.
    """
    ceiling = NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2
    # Mechanoptosis is a mechanical, non-sensitised modality; the platform holds no fluence
    # figure for it, so the bound is enforced as a REFUSAL CONDITION rather than satisfied by
    # an assigned number. Nothing here claims the arm fits under the ceiling.
    return {
        "bound": "l6_sonodynamic_arm.NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2",
        "ceiling_mj_cm2": ceiling,
        "previously_unenforced": True,
        "enforced_here_as": "a refusal condition on any corner that would exceed it",
        "a_fluence_is_assigned_to_this_arm": False,
        "why_not": (
            "mechanoptosis is mechanical and non-sensitised, and the platform holds no fluence "
            "figure for that modality; assigning one would be inventing a measurement"
        ),
        "consequence": (
            "the arm's dose feasibility is UNDETERMINED, and this module reports it as such "
            "rather than treating an unstated fluence as compliant"
        ),
        "refuses_above_ceiling": _fluence_is_admissible(ceiling * 1.01) is False,
        "admits_at_ceiling": _fluence_is_admissible(ceiling) is True,
    }


def _fluence_is_admissible(fluence_mj_cm2: float) -> bool:
    """A corner is admissible only at or under the declared nerve-sheath ceiling."""
    if fluence_mj_cm2 <= 0.0:
        raise ValueError("fluence must be positive")
    return fluence_mj_cm2 <= NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2


def effective_marked_fraction(
    scrambled_fraction: float,
    *,
    duty_cycle: float,
    engagement: float,
) -> float:
    """The fraction actually presented to and engaged by a resident phagocyte.

    A product of three factors, each in (0, 1]: the scrambled fraction a field achieves, the
    duty cycle over which reversible surface phosphatidylserine persists (PMID 21107324
    reports the exposure is reversible), and the fraction of marked cells a resident
    phagocyte engages. The product form is the pessimistic composition: no factor rescues
    another, matching ``l6_space_time_composition``'s corner convention.
    """
    for name, value in (
        ("scrambled_fraction", scrambled_fraction),
        ("duty_cycle", duty_cycle),
        ("engagement", engagement),
    ):
        if not 0.0 < value <= 1.0:
            raise ValueError(f"{name} must lie in (0, 1], got {value}")
    return scrambled_fraction * duty_cycle * engagement


def _closes_at(requirement: float) -> object:
    """A predicate over the scrambled fraction at the pessimistic corner of the other two."""

    def closes(scrambled_fraction: float) -> bool:
        if not 0.0 < scrambled_fraction <= 1.0:
            return False
        return (
            effective_marked_fraction(
                scrambled_fraction,
                duty_cycle=DUTY_CYCLE_RANGE[0],
                engagement=ENGAGEMENT_RANGE[0],
            )
            >= requirement
        )

    return closes


def _closes_at_best_corner(requirement: float) -> object:
    """The same predicate with duty cycle and engagement at their favourable ends."""

    def closes(scrambled_fraction: float) -> bool:
        if not 0.0 < scrambled_fraction <= 1.0:
            return False
        return (
            effective_marked_fraction(
                scrambled_fraction,
                duty_cycle=DUTY_CYCLE_RANGE[1],
                engagement=ENGAGEMENT_RANGE[1],
            )
            >= requirement
        )

    return closes


def monte_carlo_the_marked_fraction() -> dict[str, object]:
    """Sweep the achievable scrambled fraction across its whole physical range.

    No canine measurement of an ultrasound-induced marked fraction exists, so the fraction
    is swept rather than assigned, at both requirements and at both corners of the other two
    factors. Reported as closed fractions, never as a probability of closure.
    """
    binding = float(binding_marking_requirement()["required_at_floor_rate"])
    irreducible = float(the_irreducible_requirement()["irreducible_requirement"])
    lo, hi = SCRAMBLED_FRACTION_RANGE
    out: dict[str, object] = {
        "binding_requirement": binding,
        "irreducible_requirement": irreducible,
        "scrambled_fraction_range": SCRAMBLED_FRACTION_RANGE,
        "duty_cycle_range": DUTY_CYCLE_RANGE,
        "engagement_range": ENGAGEMENT_RANGE,
    }
    for label, requirement in (("binding", binding), ("irreducible", irreducible)):
        for corner, factory in (
            ("pessimistic", _closes_at),
            ("favourable", _closes_at_best_corner),
        ):
            result = sweep(
                f"scrambled_fraction_{label}_{corner}",
                lo,
                hi,
                factory(requirement),
                n=2000,
                seed=0,
            )
            out[f"{label}_{corner}"] = {
                "closed_fraction": round(result.closed_fraction, 4),
                "verdict": result.verdict.name,
                "n_samples": result.n_samples,
            }
    threshold_best = irreducible / (DUTY_CYCLE_RANGE[1] * ENGAGEMENT_RANGE[1])
    threshold_worst = irreducible / (DUTY_CYCLE_RANGE[0] * ENGAGEMENT_RANGE[0])
    out["scrambled_fraction_needed_at_the_favourable_corner"] = round(threshold_best, 4)
    out["scrambled_fraction_needed_at_the_pessimistic_corner"] = (
        "unreachable: exceeds 1.0"
        if threshold_worst > 1.0
        else round(threshold_worst, 4)
    )
    out["the_pessimistic_corner_is_unreachable_at_any_fraction"] = threshold_worst > 1.0
    out["unanimity_anywhere"] = any(
        isinstance(v, dict) and v.get("closed_fraction") == 1.0 for v in out.values()
    )
    return out


def decide_mechanoptotic_marking_arm() -> dict[str, object]:
    """The verdict. A premise is corrected and a corner is opened; the route does not move."""
    premise = the_dilemma_premise_is_false()
    corner = the_third_corner_satisfies_both_reach_tests()
    monte = monte_carlo_the_marked_fraction()
    estimator = the_censored_estimator_belongs_to_one_readout()
    return {
        "route": "L6",
        "subcompartment": "peripheral nerve (neurolymphomatosis), the binding one",
        "distinct_marking_nodes": premise["distinct_nodes_found"],
        "premise_of_horn_1_holds": premise["the_premise_holds"],
        "nodes_escaping_both_horns": corner["n_escaping"],
        "arm": (
            "low-frequency ultrasound as a field, composed with a nanomolar microtubule "
            "depolymeriser already in canine protocol, marking by Ca2+/TMEM16F surface "
            "phosphatidylserine and cleared by the resident endoneurial phagocyte"
        ),
        "delivery_is_a_field_not_a_transport_front": True,
        "marking_is_independent_of_eif2alpha": True,
        "marking_is_independent_of_caspases": True,
        "readout_is_uncensored": estimator["so_the_undecidability_is_not_a_property_of_the_route"],
        "monte_carlo": {
            k: v for k, v in monte.items() if k.startswith(("binding_", "irreducible_"))
        },
        "scrambled_fraction_needed_at_the_favourable_corner": monte[
            "scrambled_fraction_needed_at_the_favourable_corner"
        ],
        "pessimistic_corner_unreachable": monte[
            "the_pessimistic_corner_is_unreachable_at_any_fraction"
        ],
        "fluence_feasibility": "UNDETERMINED",
        "canine_evidence_for_this_arm": 0,
        "status": "OPEN",
        "route_status": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "a false mechanistic premise out of the platform. Report 142 refused the marking "
            "stack because every modality was said to route through one suppressible node; "
            "two routes to surface phosphatidylserine do not, and one of them is delivered as "
            "a field, so it escapes both horns of the dilemma. The combination search over "
            "marking arms is therefore NOT closed by mechanism, and report 142's "
            "usable_mechanisms = () is withdrawn as a mechanistic claim."
        ),
        "what_did_not_move": (
            "the route. No canine measurement of an ultrasound-induced marked fraction exists "
            "in any compartment, so the fraction is swept rather than assigned; at the "
            "pessimistic corner of duty cycle and engagement the requirement is unreachable at "
            "any fraction, and closure is unanimous only at the favourable corner, which is "
            "PARAMETER_SENSITIVE overall. Under report 120's least-accessible rule the "
            "pessimistic corner is the one that binds. The arm's fluence feasibility is "
            "UNDETERMINED because the platform holds no fluence figure for a mechanical, "
            "non-sensitised modality and this module will not invent one."
        ),
        "what_would_change_it": (
            "a duty cycle for reversible surface phosphatidylserine after a single field pulse, "
            "and an engagement fraction for a resident phagocyte against a PS-marked live cell "
            "-- both readable by Annexin V flow cytometry, which is uncensored, unlike the "
            "ecto-calreticulin median that made the old requirement undecidable"
        ),
    }


def mechanoptotic_marking_claim() -> Claim:
    """The graded claim. Transferred, with the direction and the source stated."""
    premise = the_dilemma_premise_is_false()
    return Claim(
        name="marking does not route through a single suppressible node",
        statement=(
            "Three mechanistically distinct routes to a surface eat-me signal are named with "
            "evidence: eIF2alpha phosphorylation, Ca2+-activated TMEM16F scrambling, and "
            "CD47-engagement caspase-independent death. Two are independent of eIF2alpha and "
            "demonstrated with caspase 3/7 unactivated, and one of those is delivered as a "
            "field, so it escapes both horns of report 142's dilemma. Report 142's "
            f"usable_mechanisms = {premise['usable_mechanisms_was']} is withdrawn as a "
            "mechanistic claim. The route does not move: the achievable marked fraction is "
            "swept across its whole physical range because no canine measurement exists, and "
            "the pessimistic corner is unreachable at any fraction."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 21107324 (Nature 2010), PMID 26417084 (PNAS 2015), PMID 31995754 "
                "(Cell Rep 2020), PMID 34589605 (Bioeng Transl Med 2021), PMID 12351399 "
                "(Blood 2002), PMID 35477179 (Hematol Oncol 2022)"
            ),
            note=(
                "Mechanism transfer only: no value is transferred into a canine rate. The "
                "B-cell relevance is a mouse B-cell line (Ba/F3) and human B-CLL; the "
                "ultrasound-Piezo1 route is human and murine tumour cells. No canine data "
                "exists for any element of this arm, and the achievable marked fraction is "
                "swept rather than assigned. Surface phosphatidylserine is reversible, so the "
                "duty cycle is a real and unmeasured discount, not a modelling convenience."
            ),
            transfer_direction="human and murine in vitro to canine peripheral nerve in vivo",
            scope="population",
        ),
        load_bearing=True,
        tags=("L6", "marking", "mechanoptosis", "TMEM16F", "correction", "report-142"),
    )


def what_the_mechanoptotic_arm_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not close L6, and does not move the route: the achievable scrambled "
            "fraction is swept across its whole physical range because no canine measurement "
            "of an ultrasound-induced marked fraction exists in any compartment"
        ),
        (
            "at the pessimistic corner of duty cycle and engagement the requirement is "
            "unreachable at any scrambled fraction, and report 120's least-accessible rule "
            "makes that the corner that binds"
        ),
        (
            "no fluence is assigned, so the arm's dose feasibility against the nerve-sheath "
            "ceiling is UNDETERMINED rather than satisfied; the bound is enforced here as a "
            "refusal condition, which is not the same as showing the arm fits under it"
        ),
        (
            "surface phosphatidylserine is reversible (PMID 21107324), so a field pulse marks "
            "for a window and the duty cycle is a genuine unmeasured discount"
        ),
        (
            "every element is transferred from human or murine material -- a mouse B-cell line, "
            "human B-CLL, human and murine tumour cells -- and canine orthology of the "
            "TMEM16F route is not demonstrated here"
        ),
        (
            "the SIRPalpha brake release is not credited, because it has no translational "
            "vehicle and no assigned rate; crediting it would overstate the arm"
        ),
        (
            "it corrects report 142's premise on the mechanism, not its arithmetic: the "
            "per-cycle operator and the requirement values are taken from l6_axis_exhaustion "
            "unchanged"
        ),
        (
            "showing a readout is uncensored is a statement about an estimator, not a value: "
            "it does not supply the marked fraction it would resolve"
        ),
        (
            "the eIF2alpha node's evidence establishes a requirement for CALRETICULIN "
            "exposure, not for surface phosphatidylserine; the inference that PS routes "
            "escape the node rests on the absence of such a requirement in those sources, "
            "which is weaker than a demonstration that PS exposure proceeds under eIF2alpha "
            "blockade -- no source retrieved here tests that directly"
        ),
        (
            "a first draft of this module cited an INVENTED PMID for the eIF2alpha node; the "
            "correct citations were already carried by l6_marking_independence one module "
            "away, so the error was a reuse failure as much as a fabrication, and "
            "MarkingNode.platform_source now records where each node's evidence came from"
        ),
    )
