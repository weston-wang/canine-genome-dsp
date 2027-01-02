"""Why stacking marking arms cannot close L6, and the fraction cap report 141 omitted.

Report 141 composed the marking arm, the identifiability floor and the resident nerve effector
into a per-cycle operator and reported the weekly multiplier as 1.0449 -- the burden grows. That
arithmetic is right and it is not the binding constraint. This module finds the constraint, and
in doing so corrects report 141 one report later.

The cap report 141 did not apply
--------------------------------
``cycles_to_eradication`` reports ``{'shrinks': True, 'cycles': 367, 'days': 367.0}`` for the
daily schedule and treats shrinkage as the verdict. The platform already carries a cap on that
number: ``MAX_TOLERATED_CANINE_FRACTIONS = 25`` (``l6_target_marking_term``). 367 fractions is
14.7x the cap. Shrinkage is necessary and nowhere near sufficient, and report 141 reported a
quantity as a verdict while a bound on that quantity sat in a module it already imported. That
is the **ninth form** of the defect class reports 137 and 140 have been enumerating.

Applying the cap inverts report 141's reading of the schedule
-------------------------------------------------------------
Report 141 asked for the largest interval that still shrinks and found 6.2 days, pointing at
schedule *compression*. Under the cap the criterion is fraction count, not shrinkage, and it
points the other way: a longer interval gives the resident effector more time to work inside
each cycle, and the ``exp(g*dt)`` regrowth penalty is dominated so long as the marked fraction
is high. At the floor effector rate the optimum is **9.6 days / 14 fractions**; at the ceiling
rate, 4.2 days / 9 fractions. At 1, 2 and 3.5 day intervals eradication inside 25 fractions is
**impossible at any marking fraction**, including 1.0. Report 141 reported the daily corner as
"shrinks: True" without noticing it was infeasible.

The binding requirement, and why adding arms cannot meet it
-----------------------------------------------------------
With the cap applied the per-cycle multiplier must be at most 0.4208 at the larger lethal
burden, which at the weekly interval requires a per-fraction marked fraction of **0.8611** at
the floor effector rate (0.7764 at the ceiling). Under independence that is reachable by
stacking: three mechanisms at 0.5 each give 0.875. The directive asks for combinations, so this
module prices that stack -- and refuses it on mechanism.

**Every in-situ marking modality shares one node.** eIF2alpha phosphorylation "is required for
the pre-apoptotic exposure of the ER chaperone calreticulin (CALR) on the cell surface, which is
a central determinant of ICD" (PMID 25749194). It is not a correlate but a requirement, and it is
suppressible at that single node: B7-H4 "inhibits doxorubicin-induced cell death through the
suppression of eIF2alpha phosphorylation required for calreticulin exposure" (PMID 32938586). A
cell with that node suppressed is unmarked by radiation, by photodynamic and sonodynamic ER
stress, by proteasome inhibition and by anthracyclines alike. The stack's marked fraction is
therefore bounded by the eIF2alpha-competent fraction, not by ``1 - (1 - q)**n``. Adding arms
does not raise the ceiling, so the combination search over marking arms is **closed**: this is a
negative result about the search itself, not about any one arm.

**The only demonstrated bypass needs the cells in a dish.** Marking that does not route through
eIF2alpha exists, but every instance in hand is ex-vivo transfection: a mouse calreticulin-vGPCR
fusion stably transfected into B16-F1 melanoma in culture, which does raise macrophage and
dendritic-cell engulfment (PMID 21270533, PMID 23166014). Those cells are marked in a flask and
then injected as a whole-cell vaccine. There is no in-situ route. The other eIF2alpha-independent
marking -- an exogenous opsonin -- is report 133's unmet term, "opsonin delivery to the
endoneurium of a nerve trunk".

So L6's refusal is a two-horn dilemma in which each horn is blocked by a different named
constraint: in-situ marking that reaches the endoneurium shares a single suppressible node, and
marking independent of that node cannot be delivered there. That is a sharper statement than
PARTIAL, and it is still PARTIAL.

What this module does not claim
-------------------------------
It takes no kill credit, moves no route, and does not price the eIF2alpha-competent fraction in
the compartment -- no canine measurement of it exists, and the ceiling argument does not need
one, because it holds for every value. It does not reopen report 118's refusal of radiation as a
kill arm, and it does not touch report 126's corollary. The eIF2alpha requirement itself is a
transfer: it was established in murine and human cell systems, not in canine peripheral nerve.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import cache

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_cycle_conjunction import (
    WEEKLY_INTERVAL_DAYS,
    cycle_multiplier,
    cycles_to_eradication,
)
from canine_onc.escape.l6_peripheral_nerve_sanctuary import resident_nerve_rate_bracket
from canine_onc.escape.l6_target_marking_term import MAX_TOLERATED_CANINE_FRACTIONS
from canine_onc.escape.lymphoma_closure_program import program_closure_summary
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ADDING_ARMS_DOES_NOT_RAISE_THE_CEILING",
    "PER_ARM_MARKING_SWEEP",
    "SHRINKAGE_IS_NOT_FEASIBILITY",
    "THE_BYPASS_NEEDS_THE_CELLS_IN_A_DISH",
    "THE_DILEMMA",
    "MarkingMechanism",
    "binding_marking_requirement",
    "independent_mechanisms_required",
    "marking_independence_claim",
    "named_marking_mechanisms",
    "report_141_omitted_the_fraction_cap",
    "required_cycle_multiplier",
    "schedule_feasibility",
    "schedule_optimum",
    "sweep_per_arm_marking_probability",
    "the_bypass_requires_the_cells_in_a_dish",
    "the_ninth_form_of_the_defect_class",
    "the_requirement_collapses_onto_one_parameter",
    "the_stack_is_not_independent",
]


#: Per-arm marking probability, swept. Spans the same range report 134 swept for the single arm.
PER_ARM_MARKING_SWEEP: tuple[float, float] = (0.05, 0.95)

#: Intervals probed for feasibility, days. Spans daily through fortnightly.
INTERVAL_PROBE_DAYS: tuple[float, ...] = (1.0, 2.0, 3.5, 7.0, 9.6, 10.0, 14.0)


SHRINKAGE_IS_NOT_FEASIBILITY: str = (
    "Report 141 asked whether the per-cycle multiplier is below one and reported 'shrinks: True' "
    "when it is. A multiplier below one says the burden falls; it does not say the burden reaches "
    "extinction inside the number of fractions a dog tolerates. The platform carries that number "
    f"-- MAX_TOLERATED_CANINE_FRACTIONS = {MAX_TOLERATED_CANINE_FRACTIONS}, in a module report 141 "
    "already imports -- and report 141 did not apply it. Its daily corner, reported as shrinking "
    "in 367 cycles, needs 14.7 times the tolerated course. The omission ran away from closure for "
    "the weekly corner it emphasised and towards closure for every corner it called feasible."
)

ADDING_ARMS_DOES_NOT_RAISE_THE_CEILING: str = (
    "Stacking n marking mechanisms at per-arm probability q gives 1 - (1 - q)**n only if the arms "
    "fail independently. They do not. eIF2alpha phosphorylation is REQUIRED for ecto-calreticulin "
    "exposure (PMID 25749194), and suppressing that one node abolishes the exposure an inducer "
    "would otherwise produce (PMID 32938586, B7-H4 acting on doxorubicin). Radiation, photodynamic "
    "and sonodynamic ER stress, proteasome inhibition and anthracyclines are all upstream of the "
    "same node, so a cell that cannot phosphorylate eIF2alpha is unmarked by all of them at once. "
    "The stack's marked fraction is bounded above by the eIF2alpha-competent fraction, whatever "
    "that fraction is. Arms are therefore not a lever on this requirement, and the combination "
    "search over marking arms is closed by mechanism rather than exhausted by enumeration."
)

THE_BYPASS_NEEDS_THE_CELLS_IN_A_DISH: str = (
    "Marking that does not route through eIF2alpha is demonstrated, and every demonstration is "
    "ex vivo. A mouse calreticulin-vGPCR fusion stably transfected into B16-F1 melanoma is carried "
    "to the cell surface by the vGPCR membrane-locating domain and raises engulfment by macrophages "
    "(PMID 21270533) and by dendritic cells (PMID 23166014). The cells are transfected in culture "
    "and then injected as a whole-cell vaccine. Nothing in either report marks a cell that is "
    "already resident in a tissue, and a nerve trunk is the compartment at issue. The only other "
    "eIF2alpha-independent marking is an exogenous opsonin, which is report 133's unmet term."
)

THE_DILEMMA: str = (
    "L6's marking requirement is blocked on both horns by different named constraints. In-situ "
    "marking that reaches the endoneurium -- radiation, whose reach is a field and not a transport "
    "front -- routes through eIF2alpha phosphorylation, a single suppressible node shared by every "
    "ICD modality, so stacking modalities cannot raise the marked fraction above the competent "
    "fraction. Marking independent of that node -- a transfected calreticulin fusion, or an "
    "exogenous opsonin -- has no in-situ route to a nerve trunk. Neither horn is a missing "
    "measurement. Both are structural, and the route stays PARTIAL."
)


@cache
def _growth_bar_per_day() -> float:
    """The programme growth bar, cached: recomputing the programme per call is far too slow."""
    return float(program_closure_summary()["growth_bar_per_day"])


@cache
def _resident_rate_bracket() -> tuple[float, float]:
    """Report 133's resident nerve effector rate bracket, cached."""
    lo, hi = resident_nerve_rate_bracket()["bracket_per_day"]
    return float(lo), float(hi)


@dataclass(frozen=True)
class MarkingMechanism:
    """One named route to a surface mark the resident endoneurial effector can engage.

    ``routes_through_eif2a`` is the discriminator: mechanisms that do share the node cannot be
    stacked for independent gain, whatever their individual marked fractions.
    """

    name: str
    how_it_marks: str
    routes_through_eif2a: bool
    reaches_endoneurium_in_situ: bool
    source: str

    def __post_init__(self) -> None:
        if not self.name or not self.source:
            raise ValueError("a marking mechanism needs a name and a source")

    @property
    def is_usable_here(self) -> bool:
        """Independent of the shared node AND able to mark a cell resident in a nerve trunk."""
        return (not self.routes_through_eif2a) and self.reaches_endoneurium_in_situ


def required_cycle_multiplier(
    burden: float = LETHAL_BURDEN_SWEEP[1], fractions: int = MAX_TOLERATED_CANINE_FRACTIONS
) -> float:
    """The largest per-cycle multiplier that still clears ``burden`` within ``fractions``.

    This is the cap report 141 omitted. ``multiplier**fractions * burden < 1`` rearranges to
    ``multiplier < burden ** (-1 / fractions)``.
    """
    if burden <= 1.0 or fractions < 1:
        raise ValueError("burden must exceed one cell and fractions must be at least one")
    return math.exp(-math.log(burden) / fractions)


def report_141_omitted_the_fraction_cap() -> dict[str, object]:
    """Report 141's daily corner, re-decided against the platform's own fraction cap."""
    lo, _hi = _resident_rate_bracket()
    daily = cycles_to_eradication(0.4922, lo, 1.0)
    cycles = int(daily["cycles"])
    return {
        "report_141_reported": {k: daily[k] for k in ("multiplier", "shrinks", "cycles", "days")},
        "platform_cap_on_fractions": MAX_TOLERATED_CANINE_FRACTIONS,
        "cap_lives_in": "l6_target_marking_term, a module report 141 already imports",
        "fold_over_the_cap": round(cycles / MAX_TOLERATED_CANINE_FRACTIONS, 2),
        "shrinks": bool(daily["shrinks"]),
        "feasible": cycles <= MAX_TOLERATED_CANINE_FRACTIONS,
        "what_went_wrong": SHRINKAGE_IS_NOT_FEASIBILITY,
        "correction_status": "corrected rather than deleted; report 141's arithmetic is unchanged",
    }


def schedule_feasibility(interval_days: float) -> dict[str, object]:
    """The marked fraction each effector-rate corner needs at ``interval_days``, under the cap.

    Returns ``None`` for a corner where no marked fraction, including 1.0, suffices: the regrowth
    over the interval alone keeps the multiplier above the cap.
    """
    if interval_days <= 0.0:
        raise ValueError("interval must be positive")
    cap = required_cycle_multiplier()
    g = _growth_bar_per_day()
    out: dict[str, object] = {"interval_days": interval_days, "required_multiplier": round(cap, 4)}
    for rate, label in zip(_resident_rate_bracket(), ("floor", "ceiling"), strict=True):
        survival = math.exp(-rate * interval_days)
        target = cap / math.exp(g * interval_days)
        needed = (1.0 - target) / (1.0 - survival) if target < 1.0 else 0.0
        out[f"marked_fraction_needed_at_{label}"] = round(needed, 4) if needed <= 1.0 else None
    return out


def schedule_optimum(marked_fraction: float = 0.95) -> dict[str, object]:
    """The interval minimising the fraction count at ``marked_fraction``, per rate corner.

    Report 141 searched for the largest interval that still shrinks and found 6.2 days. Under the
    cap the search is for the fewest fractions, and it selects a *longer* interval.
    """
    if not 0.0 < marked_fraction <= 1.0:
        raise ValueError("marked fraction must lie in (0, 1]")
    burden = LETHAL_BURDEN_SWEEP[1]
    out: dict[str, object] = {"marked_fraction": marked_fraction}
    for rate, label in zip(_resident_rate_bracket(), ("floor", "ceiling"), strict=True):
        best: tuple[float, int] | None = None
        for step in range(1, 601):
            interval = step * 0.1
            multiplier = cycle_multiplier(marked_fraction, rate, interval)
            if multiplier >= 1.0:
                continue
            count = math.ceil(math.log(burden) / -math.log(multiplier))
            if best is None or count < best[1]:
                best = (interval, count)
        out[f"optimum_at_{label}"] = (
            {"interval_days": round(best[0], 1), "fractions": best[1]} if best else None
        )
    out["report_141_searched_for"] = "the largest interval that still shrinks: 6.2 days"
    out["the_cap_selects"] = "a longer interval, not a shorter one"
    return out


def binding_marking_requirement() -> dict[str, object]:
    """The marked fraction the weekly schedule needs once the fraction cap is applied."""
    weekly = schedule_feasibility(WEEKLY_INTERVAL_DAYS)
    floor_need = weekly["marked_fraction_needed_at_floor"]
    return {
        "interval_days": WEEKLY_INTERVAL_DAYS,
        "required_at_floor_rate": floor_need,
        "required_at_ceiling_rate": weekly["marked_fraction_needed_at_ceiling"],
        "binding_corner": "floor effector rate, under report 120's least-accessible rule",
        "infeasible_intervals": [
            probe
            for probe in INTERVAL_PROBE_DAYS
            if schedule_feasibility(probe)["marked_fraction_needed_at_floor"] is None
        ],
        "report_141_requirement_for_comparison": 0.6154,
        "why_it_rose": (
            "report 141 required only that the burden shrink; the cap requires that it reach "
            "extinction inside 25 fractions, which is a strictly stronger condition"
        ),
    }


def independent_mechanisms_required(per_arm_probability: float = 0.5) -> dict[str, object]:
    """How many *independent* mechanisms at ``per_arm_probability`` would meet the requirement.

    This is the arithmetic the directive's combination question asks for. It is reported and then
    refused: ``the_stack_is_not_independent`` shows the independence premise fails on mechanism.
    """
    if not 0.0 < per_arm_probability < 1.0:
        raise ValueError("per-arm probability must lie strictly in (0, 1)")
    required = binding_marking_requirement()["required_at_floor_rate"]
    if required is None:
        raise ValueError("the weekly interval is infeasible at the floor rate")
    count = math.ceil(math.log(1.0 - float(required)) / math.log(1.0 - per_arm_probability))
    return {
        "per_arm_probability": per_arm_probability,
        "required_marked_fraction": required,
        "independent_mechanisms_required": count,
        "achieved_by_that_many": round(1.0 - (1.0 - per_arm_probability) ** count, 4),
        "premise": "independent failure between mechanisms",
        "premise_holds": False,
        "why_not": ADDING_ARMS_DOES_NOT_RAISE_THE_CEILING,
    }


def named_marking_mechanisms() -> tuple[MarkingMechanism, ...]:
    """Every route to a surface mark the platform has named, classified by the shared node."""
    return (
        MarkingMechanism(
            name="ionising radiation (ecto-calreticulin on survivors)",
            how_it_marks="ER stress in surviving cells; reach is a field, not a transport front",
            routes_through_eif2a=True,
            reaches_endoneurium_in_situ=True,
            source="report 134; PMID 24480782, PMID 27893426",
        ),
        MarkingMechanism(
            name="Type II photodynamic (ER-targeted)",
            how_it_marks="singlet-oxygen ER stress at a placed fibre",
            routes_through_eif2a=True,
            reaches_endoneurium_in_situ=False,
            source="report 138; placement refuses the disseminated stratum",
        ),
        MarkingMechanism(
            name="sonodynamic (ROS-mediated)",
            how_it_marks="sonosensitiser accumulation plus a steerable acoustic field",
            routes_through_eif2a=True,
            reaches_endoneurium_in_situ=True,
            source="report 139; denominator left unowned, refuted as recoverable by report 140",
        ),
        MarkingMechanism(
            name="proteasome inhibition",
            how_it_marks="canonical unfolded-protein response",
            routes_through_eif2a=True,
            reaches_endoneurium_in_situ=True,
            source="PMID 25749194 (eIF2alpha as the required node for CALR exposure)",
        ),
        MarkingMechanism(
            name="anthracycline",
            how_it_marks="pre-apoptotic ER stress",
            routes_through_eif2a=True,
            reaches_endoneurium_in_situ=True,
            source="PMID 32938586 (suppressing eIF2alpha phosphorylation abolishes the exposure)",
        ),
        MarkingMechanism(
            name="exogenous opsonin (IgG Fc)",
            how_it_marks="antibody bound to a surface antigen; no ER stress required",
            routes_through_eif2a=False,
            reaches_endoneurium_in_situ=False,
            source="report 133's unmet term: opsonin delivery to the endoneurium of a nerve trunk",
        ),
        MarkingMechanism(
            name="ex-vivo calreticulin-vGPCR fusion",
            how_it_marks="stable transfection in culture; vGPCR carries the fusion to the surface",
            routes_through_eif2a=False,
            reaches_endoneurium_in_situ=False,
            source="PMID 21270533, PMID 23166014 (B16-F1 transfected in a flask, then injected)",
        ),
    )


def the_stack_is_not_independent() -> dict[str, object]:
    """The refusal: every mechanism that reaches the compartment shares one suppressible node."""
    mechanisms = named_marking_mechanisms()
    shared = tuple(m.name for m in mechanisms if m.routes_through_eif2a)
    reaching = tuple(m.name for m in mechanisms if m.reaches_endoneurium_in_situ)
    return {
        "n_mechanisms_enumerated": len(mechanisms),
        "share_the_eif2a_node": shared,
        "reach_the_endoneurium_in_situ": reaching,
        "both_independent_and_reaching": tuple(m.name for m in mechanisms if m.is_usable_here),
        "the_node_is_required_not_correlated": (
            "eIF2alpha phosphorylation 'is required for the pre-apoptotic exposure of the ER "
            "chaperone calreticulin (CALR) on the cell surface' (PMID 25749194)"
        ),
        "the_node_is_suppressible_at_one_point": (
            "B7-H4 'inhibits doxorubicin-induced cell death through the suppression of eIF2alpha "
            "phosphorylation required for calreticulin exposure' (PMID 32938586)"
        ),
        "verdict": "REFUSED",
        "refusal_is": "structural",
        "what_it_closes": "the combination search over marking arms, by mechanism",
    }


def the_bypass_requires_the_cells_in_a_dish() -> dict[str, object]:
    """The steelman of the stack, and why it does not reach a nerve trunk."""
    return {
        "bypass_exists": True,
        "bypass_mechanism": "calreticulin-vGPCR fusion carried to the surface by the vGPCR domain",
        "demonstrated_in": "B16-F1 mouse melanoma, stably transfected",
        "raises_engulfment_by": ("macrophages (PMID 21270533)", "dendritic cells (PMID 23166014)"),
        "marking_happens": "in culture, before injection as a whole-cell vaccine",
        "marks_a_cell_already_resident_in_a_tissue": False,
        "sources": ("PMID 21270533", "PMID 23166014"),
        "note": THE_BYPASS_NEEDS_THE_CELLS_IN_A_DISH,
        "verdict": "does not supply an in-situ marking route",
    }


def the_requirement_collapses_onto_one_parameter() -> dict[str, object]:
    """Why the requirement is a single shared scalar, not a count of arms.

    This is the negative result about the combination search. It holds for every value of the
    eIF2alpha-competent fraction, so it does not need that fraction to be measured or swept.
    """
    required = binding_marking_requirement()["required_at_floor_rate"]
    return {
        "requirement_before": "a per-fraction marked fraction, raisable in principle by more arms",
        "requirement_after": "the eIF2alpha-competent fraction of compartment cells",
        "required_value": required,
        "is_a_count_of_arms_a_lever": False,
        "holds_for_every_value_of_the_competent_fraction": True,
        "so_the_fraction_need_not_be_swept": (
            "the ceiling argument is independent of the value, so no bracket is stipulated here "
            "and no third unowned denominator is created"
        ),
        "what_would_move_it": (
            "an in-situ marking mechanism independent of eIF2alpha phosphorylation, or evidence "
            "that ecto-calreticulin exposure in this compartment does not require the node"
        ),
    }


def sweep_per_arm_marking_probability(n_arms: int = 3) -> RobustnessResult:
    """Sweep the per-arm probability an ``n_arms`` independent stack would need.

    Reported because the directive asks for the combination arithmetic, and immediately qualified:
    the independence premise fails on mechanism, so this sweep describes a stack that cannot be
    built. The inner test varies across the range, so this is not report 138's degenerate sweep.
    """
    if n_arms < 1:
        raise ValueError("a stack needs at least one arm")
    required = binding_marking_requirement()["required_at_floor_rate"]
    if required is None:
        raise ValueError("the weekly interval is infeasible at the floor rate")
    target = float(required)

    def closes(per_arm: float) -> bool:
        return 1.0 - (1.0 - per_arm) ** n_arms >= target

    return sweep(
        f"per-arm marking probability in a {n_arms}-arm independent stack",
        PER_ARM_MARKING_SWEEP[0],
        PER_ARM_MARKING_SWEEP[1],
        closes,
        contingent_on=(
            (
                "independent failure between marking mechanisms, which "
                "the_stack_is_not_independent refuses on mechanism: every mechanism that reaches "
                "the endoneurium in situ routes through eIF2alpha phosphorylation"
            ),
        ),
    )


def the_ninth_form_of_the_defect_class() -> dict[str, object]:
    """Report 141's omission, added to the class reports 137 and 140 have been enumerating."""
    return {
        "form": "a quantity reported as a verdict while a cap on it sits in an imported module",
        "instance": "cycles_to_eradication reporting 'shrinks: True, cycles: 367' against a cap of 25",
        "found_in": "report 141, by the report that follows it",
        "forms_now_enumerated": 9,
        "forms_covered_syntactically": 3,
        "why_coverage_did_not_rise": (
            "a checker would have to know which bound in which module governs which returned "
            "quantity; that mapping is not encoded anywhere in the platform"
        ),
        "detection_that_would_have_caught_it": (
            "flagging any returned count whose module already imports a maximum for that count"
        ),
    }


def decide_marking_independence() -> dict[str, object]:
    """Decide the marking-stack question. The route does not move."""
    summary = program_closure_summary()
    requirement = binding_marking_requirement()
    stack = the_stack_is_not_independent()
    return {
        "route": "L6",
        "binding_requirement": requirement["required_at_floor_rate"],
        "requirement_rose_from": requirement["report_141_requirement_for_comparison"],
        "schedule_optimum": schedule_optimum(),
        "stack_verdict": stack["verdict"],
        "usable_mechanisms": stack["both_independent_and_reaching"],
        "dilemma": THE_DILEMMA,
        "route_status": "PARTIAL",
        "route_moved": False,
        "programme_verdict": summary["verdict"],
        "what_this_adds": (
            "the combination search over marking arms is closed by mechanism, and report 141's "
            "schedule reading is inverted by the platform's own fraction cap"
        ),
    }


def marking_independence_claim() -> Claim:
    """The graded claim. Not load-bearing: it refuses a stack and moves no route."""
    decision = decide_marking_independence()
    cap = report_141_omitted_the_fraction_cap()
    return Claim(
        name="L6 marking stack refused on a shared node, and report 141's cap omission",
        statement=(
            "Applying the platform's own cap of "
            f"{MAX_TOLERATED_CANINE_FRACTIONS} tolerated fractions raises the weekly marking "
            f"requirement from {cap['report_141_reported']['multiplier']:.4f} per cycle to a "
            f"marked fraction of {decision['binding_requirement']} at the floor effector rate, "
            "and inverts report 141's schedule reading: at 1, 2 and 3.5 day intervals eradication "
            "inside the cap is impossible at any marked fraction. Stacking marking mechanisms "
            "would meet the requirement under independence, but every mechanism that reaches the "
            "endoneurium in situ requires eIF2alpha phosphorylation for calreticulin exposure, and "
            "the only demonstrated bypass marks cells in culture. L6 stays PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 25749194 (eIF2alpha required for CALR surface exposure), PMID 32938586 "
                "(suppression of that node abolishes exposure), PMID 21270533 and PMID 23166014 "
                "(ex-vivo calreticulin-vGPCR fusion); composed with the platform's fraction cap "
                "from l6_target_marking_term and report 133's resident effector bracket"
            ),
            note=THE_DILEMMA,
            transfer_direction=(
                "murine and human cell systems to canine peripheral nerve; the shared-node "
                "requirement is assumed to hold in canine lymphoma, which is not demonstrated, "
                "and the transfer is used only to refuse a stack, never to close a route"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "that the eIF2alpha requirement for ecto-calreticulin exposure holds in canine "
                    "lymphoma cells in the endoneurium; if it does not, the stack reopens and the "
                    "independence arithmetic in independent_mechanisms_required would apply"
                ),
                (
                    "the eIF2alpha-competent fraction in the compartment is deliberately not "
                    "assigned or swept here: the ceiling argument holds for every value, so "
                    "stipulating a bracket would add an unowned quantity without adding evidence"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "combination", "negative-result", "report-142"),
    )
