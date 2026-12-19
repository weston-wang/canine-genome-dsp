"""Per-disease route-model calibration map -- fidelity without fabrication.

The route models in this package (``efflux_kinetics`` ... ``metabolic_dependency``)
each *derive* the governing condition for closing one escape route and name the
single kinetic parameter that a therapy must beat. This module asks, for every
OPEN (disease, route) cell, the honest per-disease modelling question:

    Does a canine MEASUREMENT exist that calibrates this route's closing
    parameter for THIS disease?

It never invents a value (AGENTS.md invariant 1). The output is one of three
calibration states per cell:

* ``CALIBRATED``   -- a measured canine value for the closing parameter exists
                      (none currently do; closing a route needs exactly this).
* ``BOUNDED``      -- a measured canine quantity constrains the timescale/ordering
                      but does NOT determine the closing parameter (so the route is
                      still OPEN; the value and PMID are recorded).
* ``UNCALIBRATED`` -- no canine measurement; the model abstains and names the
                      specific measurement that would raise fidelity.

The dominant state is ``UNCALIBRATED``. That is the point: this is the per-disease
*experiment roadmap* -- each cell names the one number whose absence keeps the route
open -- not a set of fabricated per-disease models. Verdicts never change here; a
route is closed only through its ledger on bar-meeting evidence.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape import registry
from canine_onc.escape.routes import ClosureStatus

__all__ = [
    "ROUTE_BOUNDARY_ACCESSOR",
    "ROUTE_CANDIDATE_INTERVENTION",
    "ROUTE_CLOSING_PARAMETER",
    "CalibrationCell",
    "CalibrationState",
    "RevisitRow",
    "calibration_summary",
    "disease_calibration",
    "open_route_revisit_ledger",
]


class CalibrationState:
    CALIBRATED = "CALIBRATED"
    BOUNDED = "BOUNDED"
    UNCALIBRATED = "UNCALIBRATED"


# The single parameter each route model requires to close the route, and the model
# module that derives the condition. Mirrors the models' own docstrings.
ROUTE_CLOSING_PARAMETER: dict[str, tuple[str, str, str]] = {
    # route_tag: (model_module, closing_parameter, unit)
    "L1": ("efflux_kinetics", "efflux pump level P (and ratio rho) vs influx", "dimensionless"),
    "L2": ("driver_addiction", "oncogene-addiction depth delta", "fraction"),
    "L3": ("bypass_kinetics", "compensatory-flux gain c at primary fraction p", "dimensionless"),
    "L4": ("apoptotic_priming", "anti-apoptotic buffer vs tolerable exposure", "fraction of x_max"),
    "L5": ("persister", "persister reversion/eradication rate kp", "1/day"),
    "L6": ("sanctuary", "delivered-fraction phi at the sanctuary site", "fraction"),
    "L7": ("clonal_coverage", "net growth rate of the worst-covered subclone", "1/day"),
    "L8": ("niche_protection", "adherent fraction f and niche protection pi", "fraction"),
    "L9": ("immune_dynamics", "saturating immune-kill ceiling kmax (checkpoint relief r)", "fraction"),
    "L10": ("metabolic_dependency", "metabolic plasticity phi (compensatory flux)", "fraction"),
}


# The decision-boundary function each route model exposes: the critical value the
# closing parameter must beat for the route to close. Every OPEN cell cites its
# accessor so the roadmap names a runnable closing condition, not just an unknown.
# Keyed by route_tag -> "module.function".
ROUTE_BOUNDARY_ACCESSOR: dict[str, str] = {
    "L1": "efflux_kinetics.min_efflux_inhibition",
    "L2": "driver_addiction.min_dependence_for_closure",
    "L3": "bypass_kinetics.min_bypass_suppression",
    "L4": "apoptotic_priming.min_added_neutralisation",
    "L5": "persister.min_persister_kill",
    "L6": "sanctuary.min_penetration",
    "L7": "clonal_coverage.coverage_shortfall",
    "L8": "niche_protection.min_niche_disruption",
    "L9": "immune_dynamics.min_checkpoint_relief",
    "L10": "metabolic_dependency.min_compensatory_inhibition",
}


# The mechanistic intervention CLASS that would beat each route's boundary -- the
# "different combo to try" for an open route, drawn from each model's own derivation
# (not invented biology). These are PROPOSED hypotheses (AGENTS.md invariant 3), never
# evidence: naming a candidate does not close a route and changes no verdict. Each is
# a resistance-reversal class added to the active program, to be confirmed/falsified by
# the experiment the cell names.
ROUTE_CANDIDATE_INTERVENTION: dict[str, str] = {
    "L1": "add an MDR1/P-gp efflux inhibitor to the cytotoxic to restore intracellular exposure",
    "L2": "deepen driver blockade (covalent/vertical pathway inhibition) to raise addiction depth",
    "L3": "co-target the compensatory bypass node so primary + bypass are suppressed together",
    "L4": "add a BH3-mimetic to lower the apoptotic threshold below tolerable exposure",
    "L5": "add a persister-directed agent (autophagy/ferroptosis induction) to lift the kc->inf cap",
    "L6": "use a trafficking effector (adoptive cell therapy) or local delivery to raise phi toward 1",
    "L7": "add an agent covering the worst subclone so every clone declines past the bar",
    "L8": "add a niche-disruptor (CXCR4 / integrin / CAM-DR blockade) to strip stromal protection",
    "L9": "add checkpoint relief or an immune agonist to raise the saturating kill ceiling kmax",
    "L10": "co-inhibit the compensatory metabolic flux to collapse plasticity phi",
}


# Measured canine quantities that BOUND (never determine) a closing parameter, keyed
# by (disease, route_tag). Every entry cites a PMID already grounded in the ledgers.
# These are the only non-UNCALIBRATED cells; all were verified against PubMed.
_BOUNDED: dict[tuple[str, str], tuple[str, str]] = {
    ("lymphoma", "L5"): (
        # Precise about which quantity is measured: the source reports a LEAD TIME
        # (molecular relapse detectable 42-168 d BEFORE clinical manifestation), which
        # constrains off-therapy regrowth, not the on-therapy dormancy-exit rate beta
        # that caps eradication. escape.identifiability proves beta is non-identifiable
        # from this observable (it spans ~4 orders of magnitude inside the window), so
        # this cell cannot be closed on it however much more such data is collected.
        ("MRD molecular-relapse lead time 42-168 d before clinical manifestation "
         "(ASO-PCR/NGS) constrains off-therapy regrowth; beta (and hence the "
         "eradication cap beta+kp) is NON-IDENTIFIABLE from it -- see identifiability"),
        "PMID:42847792",
    ),
    # (lymphoma/leukemia L4 are PARTIAL, not OPEN, so they do not surface here; the
    # venetoclax EC50 bound PMID 36433867 is recorded in those ledgers' L4 text.)
    ("osteosarcoma", "L10"): (
        ("18F-FDG PET/CT total-lesion-glycolysis / metabolic-tumour-volume quantify "
         "the glycolytic flux readout but not the compensatory plasticity phi"),
        "PMID:38655687",
    ),
}


@dataclass(frozen=True)
class CalibrationCell:
    """Calibration status of one route model for one disease."""

    disease: str
    program: str
    route_tag: str
    model_module: str
    closing_parameter: str
    unit: str
    state: str
    note: str
    source: str | None = None
    candidate: str = ""  # PROPOSED intervention class to beat the boundary (invariant 3)

    def __post_init__(self) -> None:
        if self.state not in (
            CalibrationState.CALIBRATED,
            CalibrationState.BOUNDED,
            CalibrationState.UNCALIBRATED,
        ):
            raise ValueError(f"unknown calibration state: {self.state}")
        if self.state == CalibrationState.BOUNDED and not self.source:
            raise ValueError("BOUNDED cell must cite a source (PMID)")


def disease_calibration(disease: str) -> list[CalibrationCell]:
    """Calibration status of every OPEN route of ``disease`` (all programs).

    Routes are read live from the ledgers so this never drifts from the verdicts.
    A route with no derived model (not in ROUTE_CLOSING_PARAMETER) is skipped.
    """
    cells: list[CalibrationCell] = []
    for led in registry.ledgers_for(disease):
        for closure in led.closures:
            if closure.status.name != "OPEN":
                continue
            tag = closure.route.tag
            spec = ROUTE_CLOSING_PARAMETER.get(tag)
            if spec is None:
                continue
            module, parameter, unit = spec
            accessor = ROUTE_BOUNDARY_ACCESSOR[tag]
            key = (registry._canonical(disease), tag)
            bounded = _BOUNDED.get(key)
            if bounded is None:
                # try the raw disease string too (registry keys are canonical)
                bounded = _BOUNDED.get((disease, tag))
            if bounded is not None:
                bnote, source = bounded
                note = f"{bnote}; closing condition computed by {accessor}()"
                state = CalibrationState.BOUNDED
            else:
                note = (
                    f"no canine measurement of {parameter}; model abstains -> route "
                    f"OPEN by insufficient data. Closing condition computed by "
                    f"{accessor}(); falsifying experiment: measure {parameter} in "
                    f"this disease and compare to that boundary"
                )
                source = None
                state = CalibrationState.UNCALIBRATED
            cells.append(
                CalibrationCell(
                    disease=led.cancer,
                    program=led.program,
                    route_tag=tag,
                    model_module=module,
                    closing_parameter=parameter,
                    unit=unit,
                    state=state,
                    note=note,
                    source=source,
                    candidate=ROUTE_CANDIDATE_INTERVENTION[tag],
                )
            )
    return cells


def calibration_summary() -> dict[str, int]:
    """Tally calibration states across every enumerated disease and program."""
    totals = {
        CalibrationState.CALIBRATED: 0,
        CalibrationState.BOUNDED: 0,
        CalibrationState.UNCALIBRATED: 0,
    }
    for disease in registry.available_cancers():
        for cell in disease_calibration(disease):
            totals[cell.state] += 1
    return totals


@dataclass(frozen=True)
class RevisitRow:
    """One revisited OPEN (disease, program, route) cell: the proposed different
    combination, the decision boundary it must beat, and the single canine measurement
    whose absence keeps the route OPEN. Joined to the LIVE ledger verdict, so the ledger
    is provably the current OPEN set -- not a stale restatement.
    """

    disease: str
    program: str
    route_tag: str
    route_name: str
    closing_parameter: str
    unit: str
    boundary_accessor: str
    candidate_combination: str
    missing_measurement: str


def open_route_revisit_ledger() -> list[RevisitRow]:
    """Revisit every route that is OPEN in the live registry and emit, per cell, the
    different combination proposed and the measurement that would close it.

    This is the honest form of "go back to the drawing board for each open": a complete,
    per-route accounting generated by joining the live OPEN closures to the calibration
    map. It invents nothing and closes nothing -- each row names the one canine datum whose
    absence (AGENTS.md invariant 7) keeps the route OPEN, and the boundary a therapy must
    beat. The row count equals the live OPEN verdict by construction.
    """
    cells_by_key: dict[tuple[str, str, str], CalibrationCell] = {}
    for disease in registry.available_cancers():
        for cell in disease_calibration(disease):
            cells_by_key[(cell.disease, cell.program, cell.route_tag)] = cell

    rows: list[RevisitRow] = []
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            for rc in led.closures:
                if rc.status is not ClosureStatus.OPEN:
                    continue
                key = (led.cancer, led.program, rc.route.tag)
                cell = cells_by_key.get(key)
                if cell is None:  # pragma: no cover - guarded by completeness test
                    raise KeyError(f"no calibration cell for live OPEN cell {key}")
                accessor = ROUTE_BOUNDARY_ACCESSOR.get(rc.route.tag, cell.model_module)
                rows.append(
                    RevisitRow(
                        disease=led.cancer,
                        program=led.program,
                        route_tag=rc.route.tag,
                        route_name=rc.route.name,
                        closing_parameter=cell.closing_parameter,
                        unit=cell.unit,
                        boundary_accessor=accessor,
                        candidate_combination=cell.candidate,
                        missing_measurement=cell.note,
                    )
                )
    return rows
