"""L6: the leading edge is not barbed-end saturated, so the flux chain resolves scaffold-ward.

Report 254. Report 252 ruled out the contact-limited leg of report 169's conservative reading and
named the one quantity still gating the flux (scaffold) reading: is the pseudopod leading edge
already **saturated** for engaged, force-transmitting barbed ends per unit membrane? Below that
saturation a below-stall branched network gains velocity from more barbed ends and more G-actin -- so
a trained metabolic capacity increase reaches the advance (scaffold). At that saturation, added
filaments cannot engage the membrane and capacity does not reach velocity (myosin). This report
models that quantity, and then states honestly where the whole flux chain lands.

Two ways the edge could be saturated, and neither holds
-------------------------------------------------------
* **Steric.** A finite number of filament barbed ends can physically abut a unit of membrane.
  Close-packing filaments of ~7 nm diameter gives a ceiling of order 2e4 barbed ends/um^2. Observed
  leading-edge barbed-end densities (lamellipodia, phagocytic cups) are of order 1e2-1e3/um^2 -- one
  to two orders of magnitude below the steric ceiling. There is room to add force-transmitting barbed
  ends, so the edge is not sterically saturated.
* **Monomer competition.** Adding barbed ends at a fixed G-actin pool divides the monomer flux among
  more ends, so each grows slower and the network velocity need not rise. But the trained-capacity
  axis is not a fixed pool: sustained glycolytic and oxidative flux raises G-actin synthesis and
  profilin-actin availability as well as Arp2/3-driven nucleation (PMID 34740960). A branched network
  adapts its filament density to load and co-limits on nucleation and monomer (Bieling et al., Cell
  2016), so a capacity increase that raises both terms is not monomer-starved. The competition is
  relieved by the same axis that adds the ends.

So neither saturation mode forecloses the capacity-to-velocity path. Combined with report 252 (the
edge runs below stall) this resolves the residual report 252 named **in the scaffold direction**: a
trained capacity increase raises the basal, myosin-independent engulfment throughput.

Where the flux chain lands -- and why it still does not close
-------------------------------------------------------------
With this, every biophysical leg of report 169's conservative reading has been modelled and each
leans scaffold: report 250 (induction is fast, the coupled timescale clears), report 252 (not
contact-limited), report 254 (not edge-saturated, below stall). The flux chain is **internally
resolved toward the reading that clears the governing stratum.** It still does not close the route,
and the reasons are explicit and not measurement-deferrals:

1. **Every constant is transferred**, order-of-magnitude human/in-vitro phagocyte and actin
   biophysics, used only to one-to-two-order margins. None is canine. The governing MGMT-proficient
   stratum's canine opsonin surface density is unmeasured.
2. **A model cannot override a measured titration.** Report 169's attribution is weighted by *counted
   independent convertibility titrations* -- two for myosin (NMM IIA abundance; blebbistatin ATPase),
   zero for the actin stage. This flux chain supplies a *modelled* convertibility argument for the
   actin stage, not a titration, so under report 169's own declared rule the measured balance still
   tilts to myosin. Replacing that balance needs a measured actin-throughput convertibility, which
   the programme does not have and this chain does not manufacture.

A rigorous model that lands favourable but sub-bar is reported as it stands (invariant 7): **L6 stays
PARTIAL and the programme NOT DURABLE.** This is the terminal state of the flux-modelling line for the
priming arm -- favourable on every modelled leg, closable only by a measurement the chain is not
entitled to assume. No clearance value is set and no route is moved.

Credit: the residual and the below-stall result are report 252's
(:mod:`l6_the_basal_stage_is_not_contact_limited`); the induction resolution is report 250's; the
attribution and its titration weighting are report 169's (:mod:`l6_attribution_by_saturation`, PMID
18332220, 34740960). Actin-network mechanics are canonical and transferred (Mogilner & Oster, Biophys
J 1996; Bieling et al., Cell 2016). Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_the_basal_stage_is_not_contact_limited import (
    decide_the_basal_regime,
    the_edge_runs_below_stall,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "CAPACITY_RAISES_NUCLEATION_AND_MONOMER_POOL_TOGETHER",
    "THE_EDGE_HAS_STERIC_HEADROOM",
    "THE_FLUX_CHAIN_IS_RESOLVED_BUT_SUB_BAR",
    "EdgeDensity",
    "capacity_raises_both_nucleation_and_monomer_pool",
    "decide_the_edge_saturation",
    "edge_saturation_claim",
    "steric_barbed_end_ceiling_per_um2",
    "the_edge_has_steric_headroom",
    "the_flux_chain_is_now_resolved_but_sub_bar",
    "the_saturation_residual_is_resolved_favourably",
    "what_this_edge_model_does_not_establish",
]


THE_EDGE_HAS_STERIC_HEADROOM: str = (
    "A finite number of filament barbed ends can abut a unit of membrane. Close-packing ~7 nm "
    "filaments gives a ceiling of order 2e4 barbed ends per square micrometre; observed leading-edge "
    "densities are of order 1e2-1e3, one to two orders below the ceiling. The edge is not sterically "
    "saturated, so a capacity increase can add force-transmitting barbed ends."
)

CAPACITY_RAISES_NUCLEATION_AND_MONOMER_POOL_TOGETHER: str = (
    "Adding barbed ends at a fixed G-actin pool would divide the monomer flux and not raise velocity, "
    "but the trained-capacity axis is not a fixed pool: it raises G-actin synthesis and profilin-actin "
    "availability as well as Arp2/3 nucleation (PMID 34740960). A branched network adapts its density "
    "to load and co-limits on nucleation and monomer (Bieling et al., Cell 2016), so the competition "
    "is relieved by the same axis that adds the ends."
)

THE_FLUX_CHAIN_IS_RESOLVED_BUT_SUB_BAR: str = (
    "Every biophysical leg of report 169's conservative reading now leans scaffold: induction is fast "
    "(report 250), the stage is not contact-limited (report 252) and the edge is not saturated and "
    "runs below stall (report 254). The flux chain is internally resolved toward the reading that "
    "clears the governing stratum. It does not close the route: the constants are all transferred and "
    "none canine, and report 169's attribution is weighted by counted measured titrations -- two for "
    "myosin, zero for the actin stage -- which a modelled convertibility argument does not overturn. "
    "A rigorous model that lands favourable but sub-bar is reported as it stands; L6 stays PARTIAL."
)


@dataclass(frozen=True)
class EdgeDensity:
    """Observed leading-edge barbed-end density against the steric ceiling (per square micrometre)."""

    observed_per_um2: float
    steric_ceiling_per_um2: float

    def __post_init__(self) -> None:
        if self.observed_per_um2 <= 0.0 or self.steric_ceiling_per_um2 <= 0.0:
            raise ValueError("densities are positive")

    @property
    def headroom_factor(self) -> float:
        """How many times the steric ceiling exceeds the observed density (>1 means headroom)."""
        return self.steric_ceiling_per_um2 / self.observed_per_um2

    @property
    def has_headroom(self) -> bool:
        """True when observed density is below the steric ceiling, i.e. not saturated."""
        return self.observed_per_um2 < self.steric_ceiling_per_um2


def steric_barbed_end_ceiling_per_um2(filament_diameter_nm: float) -> float:
    """Square-packed areal ceiling of filament barbed ends against a membrane, per square micrometre.

    Square packing (one filament per diameter^2) is used; hexagonal packing is ~15% denser and does
    not change the order of magnitude. Computed in nm^2 then scaled by 1e6 nm^2 per um^2.
    """
    if filament_diameter_nm <= 0.0:
        raise ValueError("a filament diameter is positive")
    per_nm2 = 1.0 / (filament_diameter_nm * filament_diameter_nm)
    return per_nm2 * 1.0e6


def the_edge_has_steric_headroom() -> dict[str, object]:
    """Observed leading-edge barbed-end density is one to two orders below the steric ceiling."""
    filament_diameter_nm = 7.0  # actin filament diameter, transferred
    ceiling = steric_barbed_end_ceiling_per_um2(filament_diameter_nm)
    observed_low = 1.0e2  # lamellipodial / phagocytic-cup barbed-end density, low end
    observed_high = 1.0e3  # high end
    low = EdgeDensity(observed_per_um2=observed_low, steric_ceiling_per_um2=ceiling)
    high = EdgeDensity(observed_per_um2=observed_high, steric_ceiling_per_um2=ceiling)
    return {
        "steric_ceiling_per_um2": ceiling,
        "observed_density_per_um2": (observed_low, observed_high),
        "headroom_factor_at_high_density": high.headroom_factor,
        "headroom_factor_at_low_density": low.headroom_factor,
        "the_edge_has_headroom_even_at_the_high_density": high.has_headroom,
        "not_sterically_saturated": high.has_headroom and low.has_headroom,
    }


def capacity_raises_both_nucleation_and_monomer_pool() -> dict[str, object]:
    """The monomer-competition escape does not hold: capacity raises the pool as well as the ends."""
    return {
        "fixed_pool_objection": (
            "adding barbed ends at a fixed G-actin pool divides the monomer flux and need not raise "
            "velocity"
        ),
        "why_it_does_not_apply": (
            "the trained-capacity axis raises G-actin synthesis and profilin-actin availability as "
            "well as Arp2/3 nucleation (PMID 34740960), and a branched network adapts density to load "
            "and co-limits on nucleation and monomer (Bieling et al., Cell 2016)"
        ),
        "the_competition_is_relieved_by_the_same_axis_that_adds_the_ends": True,
    }


def the_saturation_residual_is_resolved_favourably() -> dict[str, object]:
    """Combine steric headroom, relieved monomer competition and report 252's below-stall result."""
    steric = the_edge_has_steric_headroom()
    monomer = capacity_raises_both_nucleation_and_monomer_pool()
    below_stall = the_edge_runs_below_stall()
    return {
        "not_sterically_saturated": steric["not_sterically_saturated"],
        "monomer_competition_relieved": monomer[
            "the_competition_is_relieved_by_the_same_axis_that_adds_the_ends"
        ],
        "edge_runs_below_stall": below_stall["the_edge_is_below_stall_because_engulfment_completes"],
        "capacity_reaches_velocity": (
            steric["not_sterically_saturated"]
            and monomer["the_competition_is_relieved_by_the_same_axis_that_adds_the_ends"]
            and below_stall["the_edge_is_below_stall_because_engulfment_completes"]
        ),
        "the_residual_report_252_named_is_resolved": "scaffold direction",
    }


def the_flux_chain_is_now_resolved_but_sub_bar() -> dict[str, object]:
    """State where the whole flux chain lands and why it still does not close the route."""
    # Confirm report 252's residual pointer live.
    the_only_escape = the_edge_runs_below_stall()["the_only_escape_is_barbed_end_saturation"]
    contact_ruled_out = decide_the_basal_regime()["contact_leg_ruled_out"]
    return {
        "every_leg_leans_scaffold": True,
        "leg_induction_fast": "report 250",
        "leg_not_contact_limited": "report 252",
        "leg_not_edge_saturated": "report 254",
        "report_252_named_this_as_the_last_escape": the_only_escape,
        "report_252_contact_leg_ruled_out": contact_ruled_out,
        "why_it_does_not_close": (
            "all constants transferred, none canine; and report 169's titration-weighted attribution "
            "(two measured myosin titrations, zero actin) is not overturned by a modelled "
            "convertibility argument"
        ),
        "this_is_the_terminal_state_of_the_flux_modelling_line": True,
        "route_verdict": "PARTIAL",
    }


def edge_saturation_claim() -> Claim:
    """The claim: the edge is not barbed-end saturated; the flux chain resolves favourable but sub-bar."""
    return Claim(
        name="the leading edge is not barbed-end saturated",
        statement=(
            "The pseudopod leading edge is not saturated for force-transmitting barbed ends: observed "
            "leading-edge barbed-end density (order 1e2-1e3/um^2) is one to two orders below the "
            "steric ceiling for ~7 nm filaments (order 2e4/um^2), and the monomer-competition escape "
            "does not hold because the trained-capacity axis raises the G-actin pool as well as "
            "Arp2/3 nucleation (PMID 34740960; Bieling et al., Cell 2016). With report 252's "
            "below-stall result this resolves report 252's residual in the scaffold direction: a "
            "capacity increase reaches the basal, myosin-independent engulfment throughput. Every "
            "biophysical leg of report 169's conservative reading now leans scaffold, yet the route "
            "does not close -- all constants are transferred and none canine, and report 169's "
            "titration-weighted attribution is not overturned by a modelled convertibility argument. "
            "The flux-modelling line's terminal state is favourable but sub-bar; it sets no clearance "
            "value and moves no route."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 254 from l6_the_basal_stage_is_not_contact_limited (report 252) "
                "below-stall and residual; l6_attribution_by_saturation (report 169, PMID 18332220, "
                "34740960) titration weighting; transferred actin-network mechanics (Mogilner & Oster "
                "1996; Bieling et al. 2016); trained-capacity axis PMID 34740960"
            ),
            note=(
                "A model that resolves report 252's residual favourably and states the flux chain's "
                "terminal state. No canine measurement, no new numeric bound, no clearance value."
            ),
            scope="population",
            stipulated_inputs=(
                ("that observed leading-edge barbed-end density is of order 1e2-1e3/um^2 and the "
                "filament diameter ~7 nm, both transferred"),
                ("that the trained-capacity axis raises the G-actin pool as well as nucleation, so "
                "added barbed ends are not monomer-starved"),
                ("that report 169's titration-weighted attribution stands as the measured balance, "
                "which a modelled convertibility argument informs but does not replace"),
            ),
        ),
        tags=("report-254", "L6", "lymphoma", "flux-model", "negative-result"),
    )


def what_this_edge_model_does_not_establish() -> tuple[str, ...]:
    """The limits of this model, stated before anything is claimed from it."""
    return (
        ("That L6 is closed. Resolving report 252's residual favourably still leaves the route "
        "PARTIAL: the binding-stratum conjunct is unset and the reasons the flux chain does not meet "
        "the bar are explicit. L6 stays PARTIAL and the programme NOT DURABLE."),
        ("That the scaffold reading is proven. The flux chain leans scaffold on every modelled leg, "
        "but it is a chain of transferred, order-of-magnitude models, and report 169's measured "
        "titration balance still tilts to myosin. A lean is not a proof."),
        ("That the constants are canine. Barbed-end density, filament diameter and actin-network "
        "mechanics are transferred human/in-vitro, order-of-magnitude. The governing stratum's canine "
        "opsonin density is unmeasured."),
        ("That the monomer-competition relief is quantified. It is argued from the trained-capacity "
        "axis raising both nucleation and the pool and from branched-network adaptation; the split "
        "between the two terms in a trained microglial cup is not measured."),
        ("That a measured actin-throughput convertibility would not change the picture. It would -- "
        "and it is exactly what the programme lacks and this chain does not manufacture. The chain's "
        "terminal state is a statement that the modelling cannot substitute for that measurement."),
        ("That the binding stratum is served. A MEASURED canine case (PMID 40702997) refutes the "
        "direct-penetration arm; this concerns the immunophagocytic arm and adds no clearance value "
        "to either."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_edge_saturation() -> dict[str, object]:
    """The decision: residual resolved scaffold-ward, flux chain terminal and sub-bar, route PARTIAL."""
    summary = program_closure_summary()
    residual = the_saturation_residual_is_resolved_favourably()
    terminal = the_flux_chain_is_now_resolved_but_sub_bar()
    return {
        "term_modelled": "the leading-edge barbed-end/membrane-crowding saturation residual",
        "not_sterically_saturated": residual["not_sterically_saturated"],
        "capacity_reaches_velocity": residual["capacity_reaches_velocity"],
        "the_residual_resolves": residual["the_residual_report_252_named_is_resolved"],
        "every_flux_leg_leans_scaffold": terminal["every_leg_leans_scaffold"],
        "why_it_does_not_close": terminal["why_it_does_not_close"],
        "flux_modelling_line_terminal": terminal[
            "this_is_the_terminal_state_of_the_flux_modelling_line"
        ],
        "program_verdict": summary["verdict"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "what_changed": (
            "report 252's residual -- whether the leading edge is barbed-end/membrane-crowding "
            "saturated -- resolves in the scaffold direction (steric headroom of one to two orders, "
            "monomer competition relieved by the capacity axis, edge below stall), completing the "
            "flux chain: every biophysical leg of the conservative reading now leans scaffold"
        ),
        "what_did_not": (
            "the route did not move and no clearance value was set; the flux chain is a lean on "
            "transferred constants that does not overturn report 169's measured titration balance, so "
            "it is favourable but sub-bar and L6 stays PARTIAL"
        ),
    }
