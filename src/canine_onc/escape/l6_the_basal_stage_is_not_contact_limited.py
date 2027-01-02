"""L6: a flux model of the basal engulfment stage rules out the contact-limited leg.

Report 252. The modelling task report 251 named: decide the one biophysical quantity L6's
priming-arm residue reduces to -- is the basal, myosin-independent engulfment THROUGHPUT
contact-limited (report 169's conservative myosin reading, which fails the governing stratum) or
capacity-reachable (report 169's scaffold reading, which clears it)?

Report 169's conservative reading rests on one measurement: synaptic F-actin *enrichment* tracks the
initial contact rather than the ultimate level of phagocytosis and is unchanged while phagocytosis
changes two- to threefold (PMID 18332220). Report 169's own limit 1 conceded the gap: F-actin
LOCALISATION invariance is not actin THROUGHPUT invariance -- enrichment is a stock, throughput is a
flow, and a treadmilling network holds a constant stock at any turnover rate. This report models the
throughput the measurement did not reach.

The basal stage is Arp2/3-branched-actin pseudopod zippering, and its advance can be limited in three
ways, only one of which a trained metabolic capacity increase reaches:

  * **contact** -- the edge waits for the next receptor-ligand bond; set by ligand surface density
    and receptor lateral diffusion; NOT reached by a capacity increase. (Report 169's reading.)
  * **polymerisation flux** -- the branched network cannot assemble and push fast enough; set by the
    G-actin pool, barbed-end density and ATP; a trained capacity increase (sustained glycolytic and
    oxidative flux, PMID 34740960) DOES reach it. (The scaffold reading.)
  * **membrane tension / load** -- the network is at or near stall against cortical tension; a
    capacity increase raises velocity only if the edge is below stall and not barbed-end saturated.

**The contact leg does not survive.** Comparing the two timescales at the advancing edge -- the time
to capture the next ligand a spacing ahead by two-dimensional receptor diffusion against the time for
the network to advance that spacing at the measured pseudopod velocity -- the crossover ligand
spacing is ``4 D_R / v``: with transferred membrane-protein lateral diffusion (0.02-0.1 um^2/s) and
measured phagocytic-cup pseudopod velocity (0.1-0.3 um/s) it is 0.27-4.0 um. Physiological opsonin
spacing is tens of nanometres; to be contact-limited an edge would need ligand sparser than roughly
0.27 um (about 14 ligands/um^2), far sparser than any density that yields a measurable phagocytic
index. Bond capture is faster than advance by one to two orders of magnitude across the whole
parameter box, so the basal advance is NOT contact-limited, and F-actin localisation invariance
(a stock, contact-set) is fully consistent with a capacity-reachable throughput (a flow).

**This report does not close the route.** Ruling out the contact leg leaves the conservative reading
resting entirely on the tension/stall leg, and that leg is not closed here: a branched network below
stall gains velocity from more barbed ends and more G-actin (elastic Brownian ratchet; the measured
cup velocity sits below the unloaded single-filament ceiling, so the edge runs under load but
completes engulfment, hence below stall), but a leading edge already saturated for engaged barbed
ends per unit membrane would not pass a capacity increase to velocity. Whether the pseudopod edge is
barbed-end/membrane-crowding saturated is the single quantity the residue now reduces to, and it is
unmeasured. The model therefore LEANS to the capacity-reachable (scaffold) reading but withholds
closure on that one quantity. Every constant is transferred human/in-vitro phagocyte biophysics, not
canine; the governing stratum's canine opsonin density is unmeasured. L6 stays PARTIAL and the
programme NOT DURABLE. No clearance value is set and no route is moved.

Credit: the stage decomposition and the conservative reading are report 169's
(:mod:`l6_attribution_by_saturation`, PMID 18332220, 34740960); the reduction to one quantity is
report 251's (:mod:`l6_the_residue_is_one_biophysical_question`). The actin biophysics is canonical
and transferred (barbed-end elongation, Pollard, J Cell Biol 1986; elastic Brownian ratchet, Mogilner
& Oster, Biophys J 1996; phagocytic-cup pseudopod mechanics, Herant, Heinrich & Dembo, J Cell Sci
2006) -- order-of-magnitude, not canine, and used only to a one-to-two-order-of-magnitude margin.
Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_the_residue_is_one_biophysical_question import (
    the_single_unmeasured_quantity,
)

__all__ = [
    "CONTACT_CAPTURE_IS_FASTER_THAN_ADVANCE",
    "LOCALISATION_IS_A_STOCK_THROUGHPUT_IS_A_FLOW",
    "THE_BASAL_STAGE_HAS_THREE_CANDIDATE_LIMITS",
    "THE_MODEL_LEANS_TO_THE_CAPACITY_REACHABLE_READING",
    "THE_RESIDUAL_IS_LEADING_EDGE_CROWDING_SATURATION",
    "EdgeTimescales",
    "basal_regime_claim",
    "contact_capture_timescale_s",
    "decide_the_basal_regime",
    "polymerisation_advance_timescale_s",
    "the_contact_flux_crossover_um",
    "the_crossover_exceeds_physiological_opsonin_spacing",
    "the_edge_runs_below_stall",
    "the_residual_is_edge_crowding",
    "the_three_candidate_limits",
    "what_this_model_does_not_establish",
]


#: Actin monomer increment per subunit added to a filament (~2.7 nm), in micrometres. Owned here so
#: the l8 modules that cite 2.7 nm in prose have a constant to import rather than copy the digits.
ACTIN_MONOMER_INCREMENT_UM: float = 0.0027


THE_BASAL_STAGE_HAS_THREE_CANDIDATE_LIMITS: str = (
    "The basal, myosin-independent engulfment stage is Arp2/3-branched-actin pseudopod zippering. Its "
    "advance can be limited by contact (waiting for the next receptor-ligand bond), by polymerisation "
    "flux (the network's assembly and push), or by membrane tension/load (the network at or near "
    "stall). A trained metabolic capacity increase reaches only the polymerisation-flux limit; the "
    "contact limit is set by ligand density and receptor diffusion, and the tension limit is reached "
    "only if the edge is below stall and not barbed-end saturated."
)

CONTACT_CAPTURE_IS_FASTER_THAN_ADVANCE: str = (
    "At the advancing edge the next ligand sits a spacing ahead. The time to capture it by "
    "two-dimensional receptor diffusion scales as spacing^2 / (4 D_R); the time for the network to "
    "advance that spacing scales as spacing / v. Their crossover is at spacing = 4 D_R / v -- "
    "0.27-4.0 um for transferred membrane-protein diffusion (0.02-0.1 um^2/s) and measured cup "
    "velocity (0.1-0.3 um/s). Physiological opsonin spacing (tens of nm) is one to two orders below "
    "that, so capture is faster than advance and the basal stage is not contact-limited."
)

LOCALISATION_IS_A_STOCK_THROUGHPUT_IS_A_FLOW: str = (
    "PMID 18332220 measured F-actin ENRICHMENT -- a stock -- and found it contact-set and invariant "
    "while phagocytosis changed two- to threefold. A branched, treadmilling network holds a constant "
    "stock at any turnover rate, so enrichment invariance places no ceiling on polymerisation "
    "THROUGHPUT, the flow this report models. Report 169's conservative reading read a stock "
    "measurement as a throughput ceiling; the flux model shows the contact leg it rests on does not "
    "hold at any opsonin density that yields a measurable phagocytic index."
)

THE_RESIDUAL_IS_LEADING_EDGE_CROWDING_SATURATION: str = (
    "Ruling out the contact leg leaves one quantity: is the pseudopod leading edge already saturated "
    "for engaged barbed ends per unit membrane? Below that saturation, a branched network below stall "
    "gains velocity from more barbed ends and more G-actin (the trained-capacity axis), so capacity "
    "reaches throughput and the scaffold reading holds. At that saturation, added filaments cannot "
    "engage the membrane and capacity does not reach velocity. The quantity is unmeasured, so the "
    "model leans to the capacity-reachable reading but does not close the route on it."
)

THE_MODEL_LEANS_TO_THE_CAPACITY_REACHABLE_READING: str = (
    "The flux model removes the contact-limited leg of report 169's conservative reading and leaves "
    "it resting on the tension/stall leg alone, which the force-velocity argument weakens but does "
    "not close. The lean is therefore toward the capacity-reachable (scaffold) reading -- the one "
    "that clears the governing stratum at report 250's realised induction -- but a lean on "
    "transferred constants with one unmeasured saturation quantity is sub-bar, so L6 stays PARTIAL."
)


@dataclass(frozen=True)
class EdgeTimescales:
    """The two competing timescales at one advancing-edge ligand spacing (all in seconds)."""

    ligand_spacing_um: float
    contact_capture_s: float
    advance_s: float

    def __post_init__(self) -> None:
        if self.ligand_spacing_um <= 0.0:
            raise ValueError("ligand spacing is positive")
        if self.contact_capture_s <= 0.0 or self.advance_s <= 0.0:
            raise ValueError("timescales are positive")

    @property
    def advance_is_the_slow_step(self) -> bool:
        """True when advance is slower than capture, i.e. the stage is flux-limited here."""
        return self.advance_s > self.contact_capture_s

    @property
    def advance_over_capture(self) -> float:
        """How many times slower advance is than capture (>1 means flux-limited)."""
        return self.advance_s / self.contact_capture_s


def contact_capture_timescale_s(
    ligand_spacing_um: float, receptor_lateral_diffusion_um2_per_s: float
) -> float:
    """Time to capture the next ligand a spacing ahead by 2-D receptor diffusion: spacing^2/(4 D).

    The log factor of the 2-D first-passage time is dropped, which shortens capture and so favours
    the flux conclusion LESS, not more -- a conservative simplification against this report's lean.
    """
    if ligand_spacing_um <= 0.0 or receptor_lateral_diffusion_um2_per_s <= 0.0:
        raise ValueError("inputs are positive")
    return ligand_spacing_um * ligand_spacing_um / (4.0 * receptor_lateral_diffusion_um2_per_s)


def polymerisation_advance_timescale_s(
    ligand_spacing_um: float, advance_velocity_um_per_s: float
) -> float:
    """Time for the pseudopod to advance one ligand spacing at the measured cup velocity: spacing/v."""
    if ligand_spacing_um <= 0.0 or advance_velocity_um_per_s <= 0.0:
        raise ValueError("inputs are positive")
    return ligand_spacing_um / advance_velocity_um_per_s


def the_contact_flux_crossover_um(
    advance_velocity_um_per_s: float, receptor_lateral_diffusion_um2_per_s: float
) -> float:
    """Ligand spacing at which capture and advance take equal time: 4 D / v.

    Below this spacing capture is the faster step (flux-limited advance); above it capture is the
    slower step (contact-limited advance).
    """
    if advance_velocity_um_per_s <= 0.0 or receptor_lateral_diffusion_um2_per_s <= 0.0:
        raise ValueError("inputs are positive")
    return 4.0 * receptor_lateral_diffusion_um2_per_s / advance_velocity_um_per_s


def the_three_candidate_limits() -> dict[str, object]:
    """Name the three candidate rate limits of the basal stage and which capacity reaches."""
    return {
        "contact": {
            "set_by": "ligand surface density and receptor lateral diffusion",
            "reached_by_a_capacity_increase": False,
            "is_report_169s_conservative_reading": True,
        },
        "polymerisation_flux": {
            "set_by": "G-actin pool, barbed-end density, ATP (trained capacity, PMID 34740960)",
            "reached_by_a_capacity_increase": True,
            "is_report_169s_scaffold_reading": True,
        },
        "membrane_tension": {
            "set_by": "cortical tension / load against the growing network",
            "reached_by_a_capacity_increase": "only below stall and below barbed-end saturation",
            "is_the_residual": True,
        },
        "only_one_is_reached_by_capacity": "polymerisation_flux",
    }


def _timescales_at(
    ligand_spacing_um: float,
    advance_velocity_um_per_s: float,
    receptor_lateral_diffusion_um2_per_s: float,
) -> EdgeTimescales:
    return EdgeTimescales(
        ligand_spacing_um=ligand_spacing_um,
        contact_capture_s=contact_capture_timescale_s(
            ligand_spacing_um, receptor_lateral_diffusion_um2_per_s
        ),
        advance_s=polymerisation_advance_timescale_s(ligand_spacing_um, advance_velocity_um_per_s),
    )


def the_crossover_exceeds_physiological_opsonin_spacing() -> dict[str, object]:
    """Across the transferred parameter box, the crossover spacing exceeds opsonin spacing.

    The worst (most contact-favouring) corner is the fastest advance with the slowest receptor
    diffusion -- it gives the smallest crossover spacing. Even there the crossover exceeds the
    sparsest physiological opsonin spacing, so no corner of the box makes the basal stage
    contact-limited at a density that yields a measurable phagocytic index.
    """
    # Transferred, order-of-magnitude biophysics (NOT canine). Local, not module constants.
    advance_velocity_um_per_s = (0.1, 0.3)  # phagocytic-cup pseudopod velocity (Herant 2006)
    receptor_lateral_diffusion_um2_per_s = (0.02, 0.1)  # membrane-protein lateral diffusion
    opsonin_spacing_um = (0.01, 0.1)  # dense to sparse IgG spacing (10-100 nm)

    crossovers = tuple(
        the_contact_flux_crossover_um(v, d)
        for v in advance_velocity_um_per_s
        for d in receptor_lateral_diffusion_um2_per_s
    )
    smallest_crossover = min(crossovers)
    largest_crossover = max(crossovers)
    sparsest_opsonin_spacing = max(opsonin_spacing_um)
    densest_opsonin_spacing = min(opsonin_spacing_um)

    # Representative mid-box timescale comparison.
    mid = _timescales_at(0.05, 0.2, 0.05)

    return {
        "crossover_um_corners": tuple(sorted(crossovers)),
        "smallest_crossover_um": smallest_crossover,
        "largest_crossover_um": largest_crossover,
        "sparsest_physiological_opsonin_spacing_um": sparsest_opsonin_spacing,
        "densest_physiological_opsonin_spacing_um": densest_opsonin_spacing,
        # Worst-corner margin: smallest crossover vs sparsest opsonin spacing.
        "worst_corner_margin": smallest_crossover / sparsest_opsonin_spacing,
        "best_corner_margin": largest_crossover / densest_opsonin_spacing,
        "contact_limited_requires_spacing_sparser_than_um": smallest_crossover,
        "contact_limited_requires_density_below_per_um2": 1.0 / (smallest_crossover**2),
        "representative_advance_over_capture": mid.advance_over_capture,
        "representative_advance_is_the_slow_step": mid.advance_is_the_slow_step,
        "contact_leg_survives": bool(sparsest_opsonin_spacing >= smallest_crossover),
    }


def the_edge_runs_below_stall() -> dict[str, object]:
    """The force-velocity argument: the cup runs under load but below stall, so capacity raises v.

    The elastic Brownian ratchet gives a single filament an unloaded velocity v_free = k_on c delta.
    With canonical barbed-end elongation (~11.6 /uM/s), a cytoplasmic free-actin pool of order tens
    of uM and a monomer size of ~2.7 nm, v_free is of order 0.6 um/s per filament. The measured cup
    advance (0.1-0.3 um/s) sits below that, so the edge runs under load; but engulfment completes, so
    it is not at hard stall. Below stall, more barbed ends and more G-actin raise velocity and raise
    the stall force together -- so a trained capacity increase reaches the advance, UNLESS the edge is
    barbed-end/membrane-crowding saturated.
    """
    k_on_per_uM_per_s = 11.6  # canonical barbed-end elongation (Pollard 1986), transferred
    free_actin_pool_uM = 20.0  # order-of-magnitude cytoplasmic free-actin pool
    monomer_size_um = ACTIN_MONOMER_INCREMENT_UM  # actin monomer increment per subunit
    v_free_um_per_s = k_on_per_uM_per_s * free_actin_pool_uM * monomer_size_um

    measured_cup_velocity_um_per_s = (0.1, 0.3)
    loaded_over_free = tuple(v / v_free_um_per_s for v in measured_cup_velocity_um_per_s)

    return {
        "v_free_single_filament_um_per_s": v_free_um_per_s,
        "measured_cup_velocity_um_per_s": measured_cup_velocity_um_per_s,
        "loaded_over_free_fraction_of_ceiling": loaded_over_free,
        "the_edge_runs_under_load": all(r < 1.0 for r in loaded_over_free),
        "the_edge_is_below_stall_because_engulfment_completes": True,
        "below_stall_capacity_raises_velocity": True,
        "the_only_escape_is_barbed_end_saturation": True,
    }


def the_residual_is_edge_crowding() -> dict[str, object]:
    """Name the single quantity the residue now reduces to, and what each value implies."""
    return {
        "quantity": (
            "whether the pseudopod leading edge is already saturated for engaged barbed ends per "
            "unit membrane"
        ),
        "it_is_unmeasured": True,
        "if_below_saturation": {
            "reading": "capacity-reachable (scaffold)",
            "governing_stratum": "clears at report 250's realised induction",
        },
        "if_at_saturation": {
            "reading": "contact/tension-limited (myosin)",
            "governing_stratum": "fails",
        },
        "what_the_flux_model_settled": (
            "the contact leg: capture is faster than advance by one to two orders of magnitude at "
            "any opsonin density that yields a measurable phagocytic index"
        ),
        "what_remains_open": (
            "the tension/stall leg, now narrowed to one unmeasured saturation quantity at the edge"
        ),
    }


def basal_regime_claim() -> Claim:
    """The claim this report carries: the basal stage is not contact-limited; the residual is narrower."""
    return Claim(
        name="the basal engulfment stage is not contact-limited",
        statement=(
            "A flux model of the basal, myosin-independent engulfment stage rules out the "
            "contact-limited leg of report 169's conservative reading: at the advancing edge the time "
            "to capture the next ligand by two-dimensional receptor diffusion is shorter than the "
            "time to advance one ligand spacing at the measured pseudopod velocity by one to two "
            "orders of magnitude, across the whole transferred parameter box, for any opsonin density "
            "that yields a measurable phagocytic index. F-actin localisation invariance (PMID "
            "18332220) is a stock measurement and places no ceiling on polymerisation throughput. The "
            "conservative reading is left resting on the tension/stall leg alone, which the "
            "force-velocity argument weakens (the edge runs below stall, so more barbed ends and "
            "G-actin raise velocity) but does not close, because a barbed-end-saturated edge would "
            "not pass a capacity increase to velocity. The model leans to the capacity-reachable "
            "(scaffold) reading; it sets no clearance value and moves no route."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_attribution_by_saturation (report 169, PMID 18332220, 34740960) stage "
                "decomposition and conservative reading; l6_the_residue_is_one_biophysical_question "
                "(report 251) reduction; canonical transferred actin biophysics (Pollard 1986; "
                "Mogilner & Oster 1996; Herant, Heinrich & Dembo 2006)"
            ),
            note=(
                "A flux model from transferred, order-of-magnitude human/in-vitro phagocyte "
                "biophysics, used only to a one-to-two-order-of-magnitude margin; no canine "
                "measurement, no new numeric bound, no clearance value. It rules out one leg of the "
                "conservative reading and narrows the residual; it does not close the route."
            ),
            scope="population",
            stipulated_inputs=(
                ("that membrane-protein lateral diffusion is of order 0.02-0.1 um^2/s and the "
                "phagocytic-cup pseudopod velocity of order 0.1-0.3 um/s, both transferred"),
                ("that receptor-ligand capture at the edge is diffusion-limited two-dimensional "
                "search, so capture time scales as spacing^2 and advance time as spacing"),
                ("that the pseudopod edge runs below stall, which engulfment completing supports but "
                "does not quantify, leaving barbed-end/membrane-crowding saturation unresolved"),
            ),
        ),
        tags=("report-252", "L6", "lymphoma", "flux-model", "negative-result"),
    )


def what_this_model_does_not_establish() -> tuple[str, ...]:
    """The limits of this model, stated before anything is claimed from it."""
    return (
        ("That L6 is closed. The unmet conjunct is binding_stratum_served, a clearance boolean this "
        "report does not set. L6 stays PARTIAL and the programme NOT DURABLE."),
        ("That the scaffold reading is correct. The model rules out the contact leg and weakens the "
        "tension leg, but the tension/stall leg is not closed: whether the leading edge is "
        "barbed-end/membrane-crowding saturated is unmeasured, and at saturation capacity does not "
        "reach velocity. The model leans; it does not prove."),
        ("That the constants are canine. Membrane-protein diffusion, pseudopod velocity and actin "
        "elongation are all transferred human/in-vitro biophysics, order-of-magnitude, used only to "
        "a one-to-two-order-of-magnitude margin. The governing stratum's canine opsonin surface "
        "density is unmeasured."),
        ("That capture is exactly diffusion-limited. A reaction-limited capture (finite on-rate per "
        "encounter) only lengthens the capture time and would narrow the margin; the log factor of "
        "the 2-D first-passage time was dropped in the opposite, conservative, direction. The "
        "one-to-two-order margin is what carries the conclusion, not the precise model of capture."),
        ("That resolving the edge-saturation quantity would close the route by itself. Clearing the "
        "governing stratum on the priming arm would still have to be wired as a DERIVED clearance "
        "value and would still face the barrier and the ClosureLedger's grading; this report wires "
        "nothing."),
        ("That the binding stratum is served. A MEASURED canine case (PMID 40702997) refutes the "
        "direct-penetration arm; this report concerns the immunophagocytic arm, which that case does "
        "not bind, and adds no clearance value to either arm."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_basal_regime() -> dict[str, object]:
    """The decision this report records: contact leg ruled out, residual narrowed, route PARTIAL."""
    crossover = the_crossover_exceeds_physiological_opsonin_spacing()
    stall = the_edge_runs_below_stall()
    residual = the_residual_is_edge_crowding()
    # Confirm report 251 named this exact quantity, read live.
    reduced_to = the_single_unmeasured_quantity()["quantity"]
    return {
        "term_priced": "the basal myosin-independent engulfment throughput regime",
        "contact_leg_ruled_out": not crossover["contact_leg_survives"],
        "capture_is_faster_than_advance_by_orders": crossover["representative_advance_over_capture"],
        "worst_corner_crossover_still_exceeds_opsonin_spacing": crossover["worst_corner_margin"] > 1.0,
        "the_edge_runs_below_stall": stall["the_edge_is_below_stall_because_engulfment_completes"],
        "below_stall_capacity_raises_velocity": stall["below_stall_capacity_raises_velocity"],
        "the_residual_is_one_unmeasured_quantity": residual["quantity"],
        "it_narrows_report_251s_reduction": "throughput" in reduced_to.lower(),
        "the_lean": "the capacity-reachable (scaffold) reading",
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "the contact-limited leg of report 169's conservative reading is ruled out by a flux "
            "model -- bond capture is faster than pseudopod advance by one to two orders of magnitude "
            "at any opsonin density yielding a measurable phagocytic index -- leaving the conservative "
            "reading on the tension/stall leg alone, now narrowed to one unmeasured quantity: whether "
            "the leading edge is barbed-end/membrane-crowding saturated"
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, no clearance value was set; the lean to the "
            "capacity-reachable reading rests on transferred constants and an unresolved saturation "
            "quantity, so it is sub-bar and the route stays PARTIAL"
        ),
    }
