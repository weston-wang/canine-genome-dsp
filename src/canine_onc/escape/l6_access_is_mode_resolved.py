"""`cns_access` resolved onto the three axes it actually has, which shows the binding stratum's
boolean is not FALSE but ILL-TYPED -- and localises the whole remaining L6 gap to one cell of
sixteen.

Report 210 found that ``program_simulation.ARM_TABLE`` carries one ``cns_access`` scalar per arm
for a compartment ``l6_site_resolution.L6_SUBCOMPARTMENTS`` resolves into four strata, and named
the repair: a per-stratum access number. Report 216 showed the repair needs a second axis --- the
canine blood--nerve barrier is measured **asymmetric**, so reach from CSF and reach from blood are
different questions with different answers. Report 217 showed it needs a third --- a solute
partitions and a leukocyte transmigrates, across junctions that stay intact, so the two travel by
mechanisms that share no rate. Report 218 restated the repair as still owed and recorded the
contradiction it would dissolve. This module builds it.

The three axes
---------------
``access_cells()`` indexes reach by **(stratum, direction, transport mode)**: four strata read from
``L6_SUBCOMPARTMENTS``, two directions (from blood, from CSF), two modes (solute
partition/diffusion, cellular diapedesis). Sixteen cells, each with a state, a grade and a named
owner. No cell invents a figure; every one points at the report and the PMID that holds it.

The finding the type change forces
-----------------------------------
A boolean holds two states. The sixteen cells need **five**: reached, not reached, existence
established with the magnitude unowned, untested in any species, and not owned in this package.
The binding stratum's ``reached_systemically = False`` resolves, once the mode axis exists, into

* **(peripheral nerve, from blood, solute) = NOT_REACHED, canine-MEASURED.** PMID 8235811 put an
  intravenous protein tracer into dogs and found it absent from the endoneurial space of the spinal
  nerve root --- the compartment's thinnest point. Report 216 owns it.
* **(peripheral nerve, from blood, cellular diapedesis) = EXISTENCE_ESTABLISHED, MAGNITUDE
  UNOWNED.** Report 215's three canine series (PMIDs 27743643, 12102209, 12243475) place T and B
  lymphocytes and macrophages inside canine endoneurium; report 217's PMID 27460017 shows the
  mechanism --- paracellular mononuclear transmigration across electron-dense junctions that remain
  intact. No source in any species supplies the rate.

So ``reached_systemically = False`` is **true of a solute and ill-typed for a cell**. The route the
deciding arm actually uses has never been priced, and the boolean reports that as a measured nil.
See :data:`THE_BOOLEAN_CONFLATES_A_MEASURED_NIL_WITH_AN_UNOWNED_MAGNITUDE`.

The contradiction report 218 found dissolves
---------------------------------------------
``cns_access = 1.0`` for the tandem CD19/CD20 effector against ``reached_systemically = False`` is
not two answers to one question. The 1.0 is true of the CSF-facing cells, which an intrathecally
delivered cellular effector reaches by construction; the ``False`` is true of the nerve/from-blood
**solute** cell, which is canine-measured. Neither of them is about the cell that decides. See
:func:`the_cns_access_contradiction_dissolved`.

The gap is one cell
--------------------
Of sixteen cells, fifteen are settled by an owner or are irrelevant to the conjunct. The conjunct
turns on cell fourteen alone. ``the_deciding_cell()`` names it and states, from report 218's owner,
what magnitude would serve: **0.83%** per cycle at the governing composition.

And that cell's magnitude cannot be modelled to closure standard
-----------------------------------------------------------------
The physiologically grounded form of the missing number is an arrival rate:

    engagement per cycle = 1 - exp(-lambda * dt),
    lambda = Q_nerve * C_effector * E_extraction / N_target

Three of its four inputs have no owner, and one of them has been **formally refused**:

1. ``Q_nerve`` --- canine endoneurial blood flow. Not in this package; a PubMed search for canine
   endoneurial blood flow returns two records, and neither carries a flow rate (PMID 7884244 reports
   post-hyperthermia vessel *percentages* by morphometry; PMID 17969427 mentions flow *regulation*
   qualitatively, in an English abstract of a Russian paper).
2. ``E_extraction`` --- the fraction of a pass that adheres and transmigrates. Unmeasured in nerve
   in any species. Report 197's 3.0-fold activation factor multiplies it and does not supply it.
3. ``N_target`` --- the endoneurial target population. **Report 140 already ran this search and
   refused the answer**: a per-high-power-field count is "a property of the microscope and graticule
   used in that study rather than of the tissue. Only calibration of the original sections supplies
   it." Its own rule is ``USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY``.

A product of three swept unknowns read at a joint corner is exactly the defect class report 197
named. So the model **can be written and cannot be believed**, and writing it would manufacture a
closure out of three brackets. That is recorded here as a first-class negative result, per AGENTS.md,
rather than built. See :func:`why_the_arrival_rate_model_cannot_be_built`.

A correction this module carries
---------------------------------
An earlier statement in this sequence put the canine nerve-blood-flow result as "zero PubMed hits".
That was the outcome of one narrow query and is not the right claim. The defensible claim is the
one above: records exist, and **none of them carries a flow rate**. The absence is of a *quantity*,
not of a *literature*. See :data:`THE_ABSENCE_CLAIM_RESTATED_CORRECTLY`.

Nothing in the ledger moves
----------------------------
``binding_stratum_served`` stays UNMET --- ``met`` is computed from the two booleans, and resolving
what they mean does not change what they return. L6 stays PARTIAL; the lymphoma programme stays NOT
DURABLE. Read ``program_closure_summary()``; do not assert it.

Credit
-------
Every figure is read from its owner: the strata from ``l6_site_resolution``, the requirement from
``l6_requirement_reconciliation`` (report 218), the alone figure from ``l6_arm_access_resolution``
(report 210), the activation fold from ``l6_effector_rate_factorisation`` (report 197), the arm row
from ``program_simulation``, the denominator refusal from ``l6_field_denominator`` (report 140).
The canine tracer evidence is report 216's and the trafficking mechanism report 217's. No figure is
redeclared. Limitations in :func:`what_the_mode_resolution_does_not_establish` (twelve).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_arm_access_resolution import (
    NERVE_ENGAGEMENT_SWEEP,
    REQUIRED_NERVE_ENGAGEMENT,
)
from canine_onc.escape.l6_site_resolution import L6_SUBCOMPARTMENTS, binding_subcompartment
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ACCESS_HAS_THREE_AXES_NOT_ONE",
    "THE_ABSENCE_CLAIM_RESTATED_CORRECTLY",
    "THE_ARRIVAL_RATE_MODEL_CANNOT_BE_BUILT_TO_CLOSURE_STANDARD",
    "THE_BOOLEAN_CONFLATES_A_MEASURED_NIL_WITH_AN_UNOWNED_MAGNITUDE",
    "THE_CONTRADICTION_DISSOLVES_INTO_DIFFERENT_CELLS",
    "THE_WHOLE_REMAINING_GAP_IS_ONE_CELL",
    "AccessCell",
    "ReachState",
    "access_cells",
    "access_is_mode_resolved_claim",
    "binding_stratum_cells",
    "cell_state_census",
    "decide_access_mode_resolution",
    "mode_resolution_does_not_meet_the_conjunct",
    "sweep_the_deciding_cell_against_the_governing_requirement",
    "the_arrival_rate_model_inputs",
    "the_cns_access_contradiction_dissolved",
    "the_deciding_cell",
    "what_the_mode_resolution_does_not_establish",
    "why_the_arrival_rate_model_cannot_be_built",
]


DIRECTIONS: tuple[str, ...] = ("from blood", "from CSF")
MODES: tuple[str, ...] = ("solute partition/diffusion", "cellular diapedesis")


class ReachState(Enum):
    """What is known about one (stratum, direction, mode) cell.

    A boolean holds two of these. The table needs five, and the distinction that decides L6 is
    between ``NOT_REACHED`` (a measurement says the species is absent) and
    ``EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED`` (the species is measured present and no source
    anywhere states the rate). The present ``reached_systemically = False`` returns the first for
    a stratum whose governing cell is the second.
    """

    REACHED = "reached: an owned measurement or derivation places the species inside"
    NOT_REACHED = "not reached: a measurement or the stratum's own column says absent"
    EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED = (
        "present, rate unknown: the species is measured inside and no source in any species "
        "supplies the magnitude"
    )
    UNTESTED = "untested: the experiment has not been done in any species"
    UNOWNED_HERE = "not owned in this package: no module carries a figure and no search is claimed"


@dataclass(frozen=True, slots=True)
class AccessCell:
    """One cell of the access table.

    ``grade`` is ``None`` exactly when the state carries no quantity to grade --- ``UNTESTED`` and
    ``UNOWNED_HERE`` always, and ``EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED`` for the magnitude
    (its *existence* is graded in ``existence_grade``). A cell never carries a numeric value: this
    table types the route, it does not price it.
    """

    stratum: str
    direction: str
    mode: str
    state: ReachState
    owner: str
    note: str
    grade: Grade | None = None
    existence_grade: Grade | None = None
    decides_the_conjunct: bool = False

    def __post_init__(self) -> None:
        if self.direction not in DIRECTIONS:
            raise ValueError(f"direction must be one of {DIRECTIONS}: {self.direction!r}")
        if self.mode not in MODES:
            raise ValueError(f"mode must be one of {MODES}: {self.mode!r}")
        if self.state in (ReachState.UNTESTED, ReachState.UNOWNED_HERE) and self.grade is not None:
            raise ValueError(
                f"{self.state.name} cannot carry a grade: there is no quantity to grade "
                f"({self.stratum}, {self.direction}, {self.mode})"
            )
        if self.state is ReachState.EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED:
            if self.grade is not None:
                raise ValueError(
                    "an unowned magnitude cannot carry a grade; grade its existence in "
                    "existence_grade instead"
                )
            if self.existence_grade is None:
                raise ValueError(
                    "EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED must state existence_grade"
                )
        if not self.owner:
            raise ValueError("every cell must name the module or report that owns its state")


ACCESS_HAS_THREE_AXES_NOT_ONE: str = (
    "cns_access is one number per arm. Reach into L6 is a function of stratum (four, from "
    "L6_SUBCOMPARTMENTS), direction (two, because report 216 measured the canine blood-nerve "
    "barrier asymmetric), and transport mode (two, because report 217 showed a solute partitions "
    "and a leukocyte transmigrates across intact junctions, sharing no rate). Sixteen cells "
    "collapsed into one scalar, and the collapse is where the route's gap was hiding."
)

THE_BOOLEAN_CONFLATES_A_MEASURED_NIL_WITH_AN_UNOWNED_MAGNITUDE: str = (
    "The binding stratum's reached_systemically = False is true of a solute and ill-typed for a "
    "cell. For a solute it is canine-MEASURED: PMID 8235811 found intravenous protein tracer "
    "absent from dog endoneurial space at the compartment's thinnest point. For a trafficking "
    "leukocyte the state is EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED -- report 215's three canine "
    "series put the lineages inside the endoneurium and report 217's PMID 27460017 shows them "
    "crossing intact junctions, while no source in any species states the rate. The boolean "
    "reports an unpriced route as a measured nil, which is a stronger claim than the evidence "
    "makes and in the adverse direction."
)

THE_CONTRADICTION_DISSOLVES_INTO_DIFFERENT_CELLS: str = (
    "Report 218 recorded cns_access = 1.0 for the tandem CD19/CD20 effector against "
    "reached_systemically = False as the route's largest contradiction. Under the three axes it is "
    "not a contradiction: the 1.0 is true of the CSF-facing cells, which an intrathecally "
    "delivered cellular effector reaches by construction, and the False is true of the "
    "nerve/from-blood/SOLUTE cell, which is canine-measured. They are different cells of one "
    "table. What the dissolution does not do is supply the cell that decides, which neither number "
    "was ever about."
)

THE_WHOLE_REMAINING_GAP_IS_ONE_CELL: str = (
    "Fifteen of sixteen cells are settled by an owner or do not bear on the conjunct. The conjunct "
    "turns on (peripheral nerve, from blood, cellular diapedesis): existence established, magnitude "
    "unowned. Report 218's governing composition would be served by 0.83% engagement per cycle. "
    "That is the entire remaining content of L6's PARTIAL status, and naming it as one cell is the "
    "only thing this module changes."
)

THE_ARRIVAL_RATE_MODEL_CANNOT_BE_BUILT_TO_CLOSURE_STANDARD: str = (
    "The deciding cell's magnitude has a physiologically grounded form -- arrival rate = nerve "
    "blood flow x effector concentration x extraction fraction / target population -- and three of "
    "its four inputs have no owner. Canine endoneurial blood flow is not in the literature as a "
    "rate; the extraction fraction is unmeasured in nerve in any species; and the target "
    "population is the denominator report 140 searched for and REFUSED, because a per-field count "
    "is a property of the microscope rather than the tissue. A product of three swept unknowns "
    "read at a joint corner is the defect class report 197 named. The model can be written and "
    "cannot be believed. Recording that is a first-class negative result, not a failure to try."
)

THE_ABSENCE_CLAIM_RESTATED_CORRECTLY: str = (
    "An earlier statement in this sequence of reports said a PubMed search for canine peripheral "
    "nerve blood flow returned zero hits. That was one narrow query's outcome and is not the right "
    "claim. Records exist -- PMID 7884244 (canine sciatic nerve after intraoperative hyperthermia, "
    "reporting vessel percentages by morphometry) and PMID 17969427 (canine sciatic endoneurial "
    "cell content under distraction osteosynthesis, mentioning flow regulation qualitatively) -- "
    "and NONE of them carries a flow rate. The absence is of a quantity, not of a literature, and "
    "the weaker claim is the true one."
)


def _nerve_stratum_name() -> str:
    """The binding stratum's name, read from its owner."""
    return binding_subcompartment().name


def access_cells() -> tuple[AccessCell, ...]:
    """The sixteen (stratum, direction, mode) cells, each with its owner.

    Strata are read from ``L6_SUBCOMPARTMENTS``; their existing booleans supply the solute cells
    for the three non-binding strata, because that is what those booleans were measuring. The
    binding stratum's four cells are set from reports 215, 216 and 217.
    """
    nerve = _nerve_stratum_name()
    cells: list[AccessCell] = []

    for sub in L6_SUBCOMPARTMENTS:
        if sub.name == nerve:
            continue
        cells.append(
            AccessCell(
                stratum=sub.name,
                direction="from blood",
                mode="solute partition/diffusion",
                state=ReachState.REACHED if sub.reached_systemically else ReachState.NOT_REACHED,
                owner="l6_site_resolution.L6_SUBCOMPARTMENTS",
                note=(
                    "the stratum's own reached_systemically column, which is a statement about a "
                    "partitioning solute and is read here as one"
                ),
                grade=Grade.TRANSFERRED,
            )
        )
        cells.append(
            AccessCell(
                stratum=sub.name,
                direction="from CSF",
                mode="solute partition/diffusion",
                state=(
                    ReachState.REACHED
                    if sub.reached_intraventricularly
                    else ReachState.NOT_REACHED
                ),
                owner="l6_site_resolution.L6_SUBCOMPARTMENTS",
                note=(
                    "the stratum's own reached_intraventricularly column; for the "
                    "intraparenchymal stratum the NOT_REACHED is the 10 mm depth penalty, not an "
                    "absolute seal"
                ),
                grade=Grade.TRANSFERRED,
            )
        )
        csf_cellular_reached = sub.reached_intraventricularly
        cells.append(
            AccessCell(
                stratum=sub.name,
                direction="from CSF",
                mode="cellular diapedesis",
                state=(
                    ReachState.REACHED if csf_cellular_reached else ReachState.UNOWNED_HERE
                ),
                owner=(
                    "construction: an intrathecally delivered cellular effector is in the CSF"
                    if csf_cellular_reached
                    else "no module in this package"
                ),
                note=(
                    "a cell placed in the CSF needs no transport to be CSF-suspended or "
                    "leptomeningeal-adherent; this cell is true by where the dose is put"
                    if csf_cellular_reached
                    else "CSF-to-parenchyma cellular ingress is not owned here and is not claimed"
                ),
                grade=Grade.DERIVED if csf_cellular_reached else None,
            )
        )
        cells.append(
            AccessCell(
                stratum=sub.name,
                direction="from blood",
                mode="cellular diapedesis",
                state=ReachState.UNOWNED_HERE,
                owner="no module in this package",
                note=(
                    "blood-to-CSF and blood-to-parenchyma leukocyte ingress rates are not carried "
                    "by any module here; they do not bear on the conjunct, which turns on the "
                    "nerve stratum, and no search is claimed for them"
                ),
            )
        )

    cells.append(
        AccessCell(
            stratum=nerve,
            direction="from blood",
            mode="solute partition/diffusion",
            # RETYPED AT REPORT 227. This cell was NOT_REACHED, canine-MEASURED, on PMID 8235811 --
            # an intravenous PROTEIN tracer absent from dog endoneurial space. A protein's
            # exclusion by a tight junction does not type a small lipophilic permeant: report 208's
            # molecule-class transfer, instanced here for the first time on a load-bearing cell.
            # PMID 1850399 refutes it in dog and by histology, and PMID 38331886 quantifies the
            # same barrier in rat. See l6_a_protein_tracer_is_not_a_solute.
            state=ReachState.EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED,
            owner=(
                "l6_a_protein_tracer_is_not_a_solute (report 227), PMID 1850399 for existence; "
                "PMID 8235811 (report 216) re-scoped to macromolecules; PMID 38331886 for the "
                "transferred ratio"
            ),
            note=(
                "PMID 1850399: 16 weekly vincristine doses in a dog with cutaneous T-cell "
                "lymphoma produced SEVERE NERVE FIBRE DEGENERATION on common peroneal nerve "
                "biopsy, with depressed motor nerve conduction velocity, reversing on withdrawal "
                "-- a small molecule reaching DISTAL canine endoneurium at pharmacodynamically "
                "active concentration. PMID 8235811's intravenous tracer was a PROTEIN and types "
                "the macromolecule column, not this one. No source states a canine endoneurial "
                "concentration; PMID 38331886 measures paclitaxel Kp,uu at rat sciatic nerve at "
                "approximately 4.4 (active influx) against 0.00074-0.12 in the CNS, transferred "
                "as a ratio and not as a canine magnitude"
            ),
            existence_grade=Grade.MEASURED,
        )
    )
    cells.append(
        AccessCell(
            stratum=nerve,
            direction="from blood",
            mode="cellular diapedesis",
            state=ReachState.EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED,
            owner=(
                "l6_blood_nerve_barrier_traversal (report 215) for existence; "
                "l6_trafficking_is_not_permeability (report 217) for mechanism"
            ),
            note=(
                "PMIDs 27743643, 12102209 and 12243475 place T and B lymphocytes and macrophages "
                "inside canine endoneurium; PMID 27460017 shows paracellular mononuclear "
                "transmigration across electron-dense junctions that remain INTACT. No source in "
                "any species states the rate. This is the cell the conjunct turns on"
            ),
            existence_grade=Grade.MEASURED,
            decides_the_conjunct=True,
        )
    )
    cells.append(
        AccessCell(
            stratum=nerve,
            direction="from CSF",
            mode="solute partition/diffusion",
            state=ReachState.NOT_REACHED,
            owner="l6_tracer_route_asymmetry (report 216) and l6_site_resolution",
            note=(
                "subarachnoid tracer DID cross into endoneurial space -- at the proximal nerve "
                "root only. l6_site_resolution's own "
                "THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART forbids crediting "
                "the stratum for its CSF-facing part, and report 120's minimum rule makes the "
                "sealed part govern. Recorded as NOT_REACHED for the stratum, with the partial "
                "reach stated rather than averaged in"
            ),
            grade=Grade.MEASURED,
        )
    )
    cells.append(
        AccessCell(
            stratum=nerve,
            direction="from CSF",
            mode="cellular diapedesis",
            state=ReachState.UNTESTED,
            owner="no experiment in any species",
            note=(
                "whether an intrathecally delivered cellular effector migrates from the "
                "subarachnoid space along nerve roots into distal endoneurium has not been tested "
                "in any species. It is the one cell of the four where the gap is an experiment "
                "rather than a number"
            ),
        )
    )
    return tuple(cells)


def binding_stratum_cells() -> tuple[AccessCell, ...]:
    """The four cells of the stratum that governs the conjunct."""
    nerve = _nerve_stratum_name()
    return tuple(c for c in access_cells() if c.stratum == nerve)


def cell_state_census() -> dict[str, object]:
    """How the sixteen cells fall across the five states, and why two is not enough."""
    cells = access_cells()
    counts: dict[str, int] = {}
    for c in cells:
        counts[c.state.name] = counts.get(c.state.name, 0) + 1
    deciding = [c for c in cells if c.decides_the_conjunct]
    return {
        "n_cells": len(cells),
        "n_strata": len(L6_SUBCOMPARTMENTS),
        "n_directions": len(DIRECTIONS),
        "n_modes": len(MODES),
        "states_used": tuple(sorted(counts)),
        "n_states_used": len(counts),
        "counts": counts,
        "n_states_a_boolean_holds": 2,
        "n_deciding_cells": len(deciding),
        "the_deciding_cell": (
            (deciding[0].stratum, deciding[0].direction, deciding[0].mode) if deciding else None
        ),
        "the_type_finding": THE_BOOLEAN_CONFLATES_A_MEASURED_NIL_WITH_AN_UNOWNED_MAGNITUDE,
    }


def the_cns_access_contradiction_dissolved() -> dict[str, object]:
    """Report 218's 1.0-versus-False contradiction, located on the resolved table."""
    from canine_onc.escape.program_simulation import ARM_TABLE

    tandem = next(a for a in ARM_TABLE if "tandem" in a.name)
    cells = binding_stratum_cells()
    solute_from_blood = next(
        c for c in cells if c.direction == "from blood" and c.mode.startswith("solute")
    )
    deciding = next(c for c in cells if c.decides_the_conjunct)
    return {
        "arm": tandem.name,
        "cns_access_in_arm_table": tandem.cns_access,
        "reached_systemically_in_site_record": binding_subcompartment().reached_systemically,
        "what_the_1_0_is_true_of": (
            "the CSF-facing cells -- CSF-suspended and leptomeningeal-adherent, from CSF, cellular "
            "diapedesis -- which an intrathecally delivered cellular effector reaches by "
            "construction"
        ),
        "what_the_false_is_true_of": (
            solute_from_blood.stratum,
            solute_from_blood.direction,
            solute_from_blood.mode,
            solute_from_blood.state.name,
        ),
        "neither_is_about": (deciding.stratum, deciding.direction, deciding.mode),
        "so_it_is_not_a_contradiction": (
            "two true statements about different cells of one table, read as two answers to one "
            "question because the table had been collapsed to a scalar"
        ),
        "what_the_dissolution_does_not_do": (
            "supply the deciding cell's magnitude, which neither number was ever about. The "
            "conjunct is no closer to met than before"
        ),
        "report_208_class": (
            "this is report 208's predicate-versus-field defect at its maximum instance, and "
            "resolving the field onto the predicate's axes is the general form of its repair"
        ),
    }


def the_deciding_cell() -> dict[str, object]:
    """The one cell the conjunct turns on, and what magnitude would serve it."""
    from canine_onc.escape.l6_requirement_reconciliation import the_governing_requirement

    cell = next(c for c in access_cells() if c.decides_the_conjunct)
    governing = the_governing_requirement()["governing_figure"]
    return {
        "stratum": cell.stratum,
        "direction": cell.direction,
        "mode": cell.mode,
        "state": cell.state.name,
        "existence_grade": cell.existence_grade.name if cell.existence_grade else None,
        "magnitude_grade": cell.grade.name if cell.grade else None,
        "owner_of_existence": cell.owner,
        "governing_requirement_per_cycle": governing,
        "governing_requirement_percent": governing * 100.0,
        "alone_requirement_for_comparison": REQUIRED_NERVE_ENGAGEMENT,
        "ratio_alone_over_governing": REQUIRED_NERVE_ENGAGEMENT / governing,
        "what_would_serve_it": (
            "a per-cycle endoneurial engagement fraction for a circulating mononuclear effector, "
            "graded at least TRANSFERRED with a stated direction, at or above the governing figure"
        ),
        "what_would_falsify_it": (
            "a canine or transferable measurement of endoneurial leukocyte engagement below the "
            "governing figure, which would close the route's last avenue rather than open it"
        ),
    }


def the_arrival_rate_model_inputs() -> tuple[dict[str, object], ...]:
    """The four inputs of the physiologically grounded model, with ownership stated per input."""
    from canine_onc.escape.l6_effector_rate_factorisation import (
        BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
    )

    return (
        {
            "symbol": "Q_nerve",
            "quantity": "canine nerve blood flow per unit mass",
            # CORRECTED AT REPORT 224. This entry read owned=False until report 224 located the
            # quantity: PMID 7899983 measured canine spinal nerve-root regional blood flow with
            # microspheres in eight Labradors at 4.4 +/- 0.5 mL/min/100 g. This module's search was
            # for "canine endoneurial blood flow"; the measurement is indexed under spinal nerve
            # roots. The original record is preserved in "why_it_was_recorded_unowned" rather than
            # deleted, because the error was a search and recording it is the point.
            "owned": True,
            "owner": "l6_perfusion_owned_arrival (report 224), from PMID 7899983",
            "why_not": None,
            "owned_since": "report 224",
            "why_it_was_recorded_unowned": (
                "not carried by any module here, and the canine endoneurial-circulation literature "
                "reports morphometry and qualitative regulation, not a rate (PMIDs 7884244, "
                "17969427)"
            ),
            "what_was_wrong_with_that": (
                "the search term. A canine nerve perfusion rate exists, measured by microspheres, "
                "and is indexed under spinal nerve roots rather than endoneurium. It is measured "
                "in ROOTS, so a distal value still rests on a stipulated adverse factor"
            ),
        },
        {
            "symbol": "C_effector",
            "quantity": "circulating effector concentration",
            "owned": True,
            "owner": "a dose parameter, settable by the protocol",
            "why_not": None,
            "what_it_still_needed": (
                "the volume to divide the dose by. Canine blood volume is measured at 89.8 +/- 6.8 "
                "mL/kg (PMID 2607738), located at report 224"
            ),
        },
        {
            "symbol": "E_extraction",
            "quantity": "fraction of one pass that adheres and transmigrates",
            "owned": False,
            "owner": None,
            "why_not": (
                "unmeasured in nerve in any species. Report 197's "
                f"{BNB_TRAFFICKING_FOLD_ON_ACTIVATION}-fold activation factor MULTIPLIES this "
                "input and does not supply it, so owning the fold does not own the fraction"
            ),
        },
        {
            "symbol": "N_target",
            "quantity": "endoneurial target population per unit mass",
            "owned": False,
            "owner": None,
            "why_not": (
                "report 140 searched for this denominator and REFUSED it: a per-high-power-field "
                "count is a property of the microscope and graticule rather than of the tissue, "
                "and only calibration of the original sections supplies it. Its standing rule is "
                "USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY"
            ),
        },
    )


def why_the_arrival_rate_model_cannot_be_built() -> dict[str, object]:
    """The negative result: this model cannot reach closure standard, and the reason is structural."""
    inputs = the_arrival_rate_model_inputs()
    unowned = tuple(i["symbol"] for i in inputs if not i["owned"])
    return {
        "form": (
            "engagement per cycle = 1 - exp(-lambda*dt), with "
            "lambda = Q_nerve * C_effector * E_extraction / N_target"
        ),
        "n_inputs": len(inputs),
        "n_unowned": len(unowned),
        "unowned": unowned,
        "one_of_them_is_formally_refused": "N_target",
        "the_refusing_report": "l6_field_denominator (report 140)",
        "the_defect_if_built_anyway": (
            "a product of three swept unknowns read at a joint corner, which is exactly the defect "
            "class report 197 named. The output's bracket would span orders of magnitude and its "
            "pessimistic end would be set by the arbitrary low end of three independent guesses"
        ),
        "why_a_sweep_does_not_rescue_it": (
            "a sweep states a range it was given. Where all three unknowns are chosen rather than "
            "measured, the sweep reports the choice, and PARAMETER_SENSITIVE over a manufactured "
            "range is not evidence about the tissue"
        ),
        "what_is_recorded_instead": (
            "that the deciding cell's magnitude is not reachable by this model, which is a "
            "first-class negative result under AGENTS.md and is the honest terminus of the "
            "modelling avenue for this cell"
        ),
        "n_unowned_as_of_report_219": 3,
        "superseded_at_report_224": (
            "this refusal was recorded with THREE unowned inputs. Two of them -- Q_nerve and the "
            "systemic volume C_effector needed -- are measured in dogs (PMIDs 7899983, 2607738) "
            "and were mislocated by this module's search term, not missing. Report 224 also shows "
            "the four inputs enter the requirement only through ONE composite, "
            "E_extraction * tau_eff / N_target, so the three-bracket product this entry feared is "
            "not what the requirement asks for"
        ),
        "what_of_this_refusal_still_stands": (
            "its STANDARD, in full: a product of swept unknowns read at a joint corner to "
            "establish a number is report 197's defect, and report 224 does not do that -- it "
            "inverts for the composite and asserts no value for any factor. What fell is the count "
            "of unknowns, which was a fact about a literature search"
        ),
        "the_terminus_was_premature": True,
        "what_remains_reachable": (
            "the magnitude itself is a single transferable fraction, not a product: a measured "
            "endoneurial engagement fraction in any species, with a stated direction, would serve "
            "the cell directly without any of the three unowned inputs. The avenue that closes is "
            "the physiological decomposition, not the cell"
        ),
        "statement": THE_ARRIVAL_RATE_MODEL_CANNOT_BE_BUILT_TO_CLOSURE_STANDARD,
    }


def sweep_the_deciding_cell_against_the_governing_requirement() -> RobustnessResult:
    """Sweep the deciding cell's engagement fraction against report 218's governing figure.

    The range is report 210's ``NERVE_ENGAGEMENT_SWEEP``, read from its owner; the threshold is
    report 218's governing requirement, read from its owner. This re-runs report 218's deciding
    sweep on the mode-resolved cell rather than on the collapsed boolean, and must agree with it:
    the resolution changes what the number is about, never the number.
    """
    from canine_onc.escape.l6_requirement_reconciliation import the_governing_requirement

    governing = float(the_governing_requirement()["governing_figure"])
    lo, hi = NERVE_ENGAGEMENT_SWEEP
    return sweep(
        "endoneurial engagement per cycle, (nerve, from blood, cellular diapedesis)",
        lo,
        hi,
        lambda x: x >= governing,
    )


def mode_resolution_does_not_meet_the_conjunct() -> dict[str, str]:
    """What resolving the axes does and does not change in the ledger."""
    return {
        "what_it_changes": (
            "the type of the access record, the location of report 218's contradiction, and the "
            "size of the remaining gap, which is now one named cell rather than a compartment"
        ),
        "what_it_does_not_change": (
            "binding_stratum_served.met, which is computed from l6_site_resolution's two booleans. "
            "Resolving what a boolean MEANS does not change what it RETURNS"
        ),
        "the_conjunct_stays_unmet": (
            "and the two other conjuncts, barrier and magnitude, are untouched by this module"
        ),
        "the_route_stays_partial": (
            "L6 stays PARTIAL and the lymphoma programme stays NOT DURABLE. Read "
            "program_closure_summary(); do not assert it. Invariant 7: an open route is never "
            "promoted to closed"
        ),
        "the_honest_direction_of_this_finding": (
            "NEITHER. The mode resolution makes the route's gap smaller to state and no easier to "
            "close. It removes a false precision in the adverse direction (a measured nil standing "
            "for an unowned magnitude) and adds no favourable quantity"
        ),
    }


def access_is_mode_resolved_claim() -> Claim:
    """The claim this module adds: the access record is mode-resolved, and one cell decides."""
    return Claim(
        name="L6 access resolved onto stratum x direction x transport mode",
        statement=(
            "Reach into L6 is a sixteen-cell function of stratum, direction and transport mode, "
            "not a per-arm scalar. The binding stratum's reached_systemically = False is "
            "canine-measured for a solute and ill-typed for a trafficking cell, whose state is "
            "existence established with the magnitude unowned. Fifteen cells are settled; the "
            "conjunct turns on one, and that one's magnitude is not reachable by a physiological "
            "arrival-rate model because three of its four inputs are unowned and one of them "
            "report 140 formally refused."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_site_resolution (strata), l6_tracer_route_asymmetry / PMID 8235811 (the solute "
                "cell), l6_blood_nerve_barrier_traversal / PMIDs 27743643, 12102209, 12243475 and "
                "l6_trafficking_is_not_permeability / PMID 27460017 (the cellular cell), "
                "l6_requirement_reconciliation (the governing figure), l6_field_denominator "
                "(the refused denominator)"
            ),
            note=(
                "A typing result, not a measurement. Every state is read from an owner and no cell "
                "carries a numeric value. The direction of the finding is NEITHER: it removes a "
                "false precision in the adverse direction and supplies no favourable quantity."
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding stratum is one of four and governs the conjunct by report 120's "
                "minimum rule, so the resolution is scoped to it and claimed for it alone"
            ),
            stipulated_inputs=(
                (
                    "that the three non-binding strata's existing booleans were statements about a "
                    "partitioning solute, which is how they are read into the solute cells here"
                ),
                (
                    "that an intrathecally delivered cellular effector is in the CSF by "
                    "construction, which makes two CSF/cellular cells REACHED without a transport "
                    "measurement"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "access", "typing", "negative-result"),
    )


def decide_access_mode_resolution() -> dict[str, object]:
    """The module's summary: the table, the census, the deciding cell, the refused model."""
    census = cell_state_census()
    return {
        "axes": {"strata": len(L6_SUBCOMPARTMENTS), "directions": DIRECTIONS, "modes": MODES},
        "census": census,
        "contradiction": the_cns_access_contradiction_dissolved(),
        "deciding_cell": the_deciding_cell(),
        "the_model_that_cannot_be_built": why_the_arrival_rate_model_cannot_be_built(),
        "sweep": sweep_the_deciding_cell_against_the_governing_requirement(),
        "ledger_effect": mode_resolution_does_not_meet_the_conjunct(),
        "claim": access_is_mode_resolved_claim(),
    }


def what_the_mode_resolution_does_not_establish() -> tuple[str, ...]:
    """Twelve limits."""
    return (
        (
            "It does not meet binding_stratum_served. met reads l6_site_resolution's two booleans "
            "and this module does not change them, only what they mean."
        ),
        (
            "It does not repair ARM_TABLE. The scalar cns_access is still what program_simulation "
            "uses; this module supplies the resolved table beside it, and wiring the simulator "
            "onto the table is a further act."
        ),
        (
            "It does not supply the deciding cell's magnitude, and it establishes that the "
            "physiological decomposition cannot supply it either."
        ),
        (
            "The three non-binding strata's solute cells are read from existing booleans that were "
            "never explicitly typed as solute statements. That reading is stipulated, not derived, "
            "and is declared in the claim's stipulated_inputs."
        ),
        (
            "The two REACHED CSF/cellular cells are true by construction -- a cell placed in the "
            "CSF is in the CSF -- and carry no measurement of retention, viability or persistence "
            "there."
        ),
        (
            "Four cells are UNOWNED_HERE. No search is claimed for them; they are marked absent "
            "from this package, not absent from the literature."
        ),
        (
            "The one UNTESTED cell -- intrathecal cellular effector migrating along roots into "
            "distal endoneurium -- is the module's own strongest unexplored avenue, and it is "
            "recorded as untested rather than attempted."
        ),
        (
            "Report 216's subarachnoid crossing at the proximal root is recorded as NOT_REACHED "
            "for the stratum under report 120's minimum rule. A reader who disputes that rule "
            "would type the cell differently, and the dispute is about the rule, not the "
            "measurement."
        ),
        (
            "The sweep re-runs report 218's comparison on the resolved cell and agrees with it by "
            "construction. It is a consistency check, not new evidence."
        ),
        (
            "The grades on the solute cells are TRANSFERRED because the booleans they come from "
            "are, and this module does not re-audit the provenance of those booleans."
        ),
        (
            "Nothing here addresses the barrier or magnitude conjuncts, which are the other two "
            "unmet conjuncts of L6 and are untouched."
        ),
        (
            "The correction to the earlier zero-hits statement is a correction to a claim about a "
            "literature search, not to any figure in the package. No stored value changes."
        ),
    )
