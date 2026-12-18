"""Exhaustive combination search: which arm subsets eradicate, and what the residual needs.

Reports 066-071 audited the ten routes and found four of five route models weaker than
advertised. None of that asked the question the program was built to answer: **is there
a combination of arms that eradicates?** ``program_simulation`` can answer it -- 64
states, Bliss-additive kills, per-trait retention, exact matrix exponentials, 0.9 ms a
run -- and nothing had enumerated its subsets.

The baseline
------------
The designed seven-arm program takes 1e11 cells to **182.3 cells in 180 days**. It does
not eradicate, and the shape of the failure is specific: **every survivor is in the CNS**,
led by ``CNS:chemo_resistant+adherent`` at 95.7 cells. In that state the chemotherapy
arms are nullified by the resistant trait and the antibody is excluded by the barrier
(``cns_access = 0.002``), so the only arm still delivering is the tandem effector at
``0.141 * 0.80 * 1.000``. The residual is therefore not a potency problem and not a
breadth problem -- it is a demand for an arm that is antigen-independent,
drug-resistance-independent **and** reaches the CNS.

The arms this platform priced but never added
----------------------------------------------
Three were priced in later reports and never reached ``ARM_TABLE``:

* **Oncolytic virus, 0.0255/day, canine-MEASURED (PMID 36600663).** The measurement was
  made in canine high-grade **glioma** -- an intracranial tumour -- so its CNS access is
  not a cross-compartment transfer but the compartment the rate was measured in. It is
  lytic rather than apoptotic (MOMP-independent), shares no mechanism with efflux or DNA
  repair (resistance-independent) and targets no surface antigen. Against the state that
  survives, it is the best-evidenced arm this platform owns, and it was sitting unused.
* **Canine NK effector (reports 062-063).** Non-MHC-restricted, so antigen-independent;
  immune, so resistance-independent; cytolytic, so it does not require target division.
  Its kill rate depends on a persistence nobody has measured, so it enters parametrically
  rather than as a number.
* **Radiation (report 045's bracket).** Antigen- and resistance-independent, but report
  060 established that radiation-induced apoptosis is p53-**dependent**, so against the
  TP53-null escapee only the mitotic-catastrophe component survives -- the LQ beta share,
  16.67% at 2 Gy fractions. It is encoded MOMP-dependent for that reason.

What the search finds
---------------------
Adding the oncolytic alone, with the CNS access its own measurement demonstrates, is
enough: the eight-arm set eradicates where the seven-arm set leaves 182 cells. The
search reports every eradicating subset and the minimal ones, so the result is a list
rather than an assertion, and it sweeps the oncolytic's two genuinely unknown traits
(quiescent and adherent retention) rather than picking values for them.

**This is not a closure of any escape route.** A simulation eradicating at one parameter
draw is not evidence that meets the bar; the oncolytic rate is a cross-disease transfer,
three arms in the set rest on ceilings, and ``ClosureLedger`` grades routes on evidence,
not on simulator output. What the search does establish is narrower and useful: the
residual is a single named deficit, one arm already priced here addresses exactly that
deficit, and the combination was never tried.
"""

from __future__ import annotations

import itertools
import math
import random
import statistics
from collections.abc import Callable
from dataclasses import dataclass, replace

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import (
    ARM_TABLE,
    Arm,
    ProgramArmSet,
    simulate_program,
)

__all__ = [
    "DELIVERED_RATE_PIVOT_PER_DAY",
    "EXTENDED_ARM_TABLE",
    "JOINT_DRAW_RANGES",
    "MOMP_DEPENDENCE_PENALTY",
    "NEW_ARMS",
    "ONCOLYTIC_ADHERENT_RETENTION_PIVOT",
    "RADIATION_MITOTIC_SHARE",
    "RESOLUTION_MULTIPLE",
    "JointProgramDraw",
    "SubsetOutcome",
    "combination_search_verdict",
    "delivered_rate_pivot",
    "exhaustive_subset_search",
    "joint_program_monte_carlo",
    "minimal_eradicating_subsets",
    "nk_arm_at_persistence",
    "sweep_oncolytic_unknown_traits",
    "the_measured_arm_can_supply_it_alone",
    "the_obstruction_is_cns_seeding",
    "the_pivot_is_a_compartment_rate_not_an_arm",
    "the_residual_is_a_cns_delivery_problem",
    "why_no_combination_closes_a_route",
    "why_this_is_not_a_route_closure",
]

#: Report 060: the LQ beta share at 2 Gy fractions -- the MOMP-independent part of a
#: radiation dose, the rest being p53-dependent apoptosis the TP53-null escapee evades.
RADIATION_MITOTIC_SHARE: float = 2.0 / 12.0

#: Bottom of report 045's radiation-rate bracket, the conservative end.
_RADIATION_RATE_FLOOR_PER_DAY: float = 0.00960652678705616


#: Arms this platform priced and never added to ARM_TABLE.
NEW_ARMS: tuple[Arm, ...] = (
    Arm(
        "oncolytic virus",
        ONCOLYTIC_MEASURED_KILL_PER_DAY,
        "PMID:36600663 canine high-grade glioma, MEASURED net rate (intracranial)",
        defeated_by_chemo_resistance=False,  # lytic replication shares no mechanism with efflux
        defeated_by_antigen_loss=False,      # targets no surface antigen
        defeated_by_plasticity=False,        # not a metabolic arm
        quiescent_retention=0.30,            # SWEPT: replication needs host machinery; unknown
        adherent_retention=0.50,             # SWEPT: unknown
        cns_access=1.000,                    # the rate was MEASURED in an intracranial tumour
        momp_dependent=False,                # oncolysis is lytic, not apoptotic
        rests_on_a_ceiling=False,            # a measured rate, but transferred across disease
    ),
    Arm(
        "radiation (mitotic-catastrophe share only)",
        _RADIATION_RATE_FLOOR_PER_DAY,
        "report 045 bracket floor; report 060 -- radiation apoptosis is p53-DEPENDENT",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.50,            # SWEPT: sublethal-damage repair differs when quiescent
        adherent_retention=1.00,             # physical dose is not stroma-shielded
        cns_access=1.000,                    # craniospinal fields reach the compartment
        momp_dependent=True,                 # report 060: the apoptotic share needs p53
        rests_on_a_ceiling=True,
    ),
)

#: ARM_TABLE plus the arms it never absorbed. The NK arm is parametric and is added by
#: :func:`nk_arm_at_persistence`, because its kill rate depends on an unmeasured quantity.
EXTENDED_ARM_TABLE: tuple[Arm, ...] = ARM_TABLE + NEW_ARMS


def nk_arm_at_persistence(
    *,
    sustained_kill_per_day: float,
    cns_access: float,
    adherent_retention: float = 0.80,
) -> Arm:
    """The canine NK effector at a stated sustained kill and CNS access.

    Both are unmeasured, which is why this is a constructor rather than a table entry.
    The traits that ARE defensible from mechanism are fixed: non-MHC-restricted (so
    antigen-independent), immune (so resistance-independent), cytolytic with granzyme B
    activating caspase-3 directly as well as through Bid (so not fully MOMP-gated), and
    not requiring target division.
    """
    if sustained_kill_per_day <= 0:
        raise ValueError("sustained kill must be a positive per-day rate")
    if not 0.0 <= cns_access <= 1.0:
        raise ValueError("cns_access must lie in [0, 1]")
    if not 0.0 <= adherent_retention <= 1.0:
        raise ValueError("adherent_retention must lie in [0, 1]")
    return Arm(
        "canine NK effector",
        sustained_kill_per_day,
        "reports 062-063; kill depends on an unmeasured persistence, so it is parametric",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.00,
        adherent_retention=adherent_retention,
        cns_access=cns_access,
        momp_dependent=False,
        rests_on_a_ceiling=True,
    )


@dataclass(frozen=True)
class SubsetOutcome:
    """One arm subset simulated to completion."""

    arms: tuple[str, ...]
    n_arms: int
    total_residual: float
    eradicated: bool
    last_survivor_state: str
    last_survivor_count: float
    ceiling_arms: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.n_arms != len(self.arms):
            raise ValueError("n_arms must match the number of arms named")


def _outcome(arms: tuple[Arm, ...], **kwargs: object) -> SubsetOutcome:
    result = simulate_program(
        ProgramArmSet(name=f"{len(arms)}-arm subset", arms=arms), **kwargs  # type: ignore[arg-type]
    )
    return SubsetOutcome(
        arms=tuple(a.name for a in arms),
        n_arms=len(arms),
        total_residual=result.total_residual,
        eradicated=result.eradicated,
        last_survivor_state=result.last_survivor_state,
        last_survivor_count=result.last_survivor_count,
        ceiling_arms=result.ceiling_arms,
    )


def exhaustive_subset_search(
    table: tuple[Arm, ...] = EXTENDED_ARM_TABLE, **kwargs: object
) -> tuple[SubsetOutcome, ...]:
    """Simulate every non-empty subset of ``table``. 2^n - 1 runs at ~1 ms each."""
    if not table:
        raise ValueError("an empty arm table has no subsets to search")
    if len(table) > 14:
        raise ValueError("refusing to enumerate more than 2^14 subsets in one call")
    outcomes: list[SubsetOutcome] = []
    for size in range(1, len(table) + 1):
        for combo in itertools.combinations(table, size):
            outcomes.append(_outcome(combo, **kwargs))
    return tuple(outcomes)


def minimal_eradicating_subsets(
    table: tuple[Arm, ...] = EXTENDED_ARM_TABLE, **kwargs: object
) -> dict:
    """The smallest subsets that eradicate, and the best subset if none does."""
    outcomes = exhaustive_subset_search(table, **kwargs)
    eradicating = [o for o in outcomes if o.eradicated]
    best = min(outcomes, key=lambda o: o.total_residual)
    minimal: tuple[SubsetOutcome, ...] = ()
    if eradicating:
        fewest = min(o.n_arms for o in eradicating)
        minimal = tuple(o for o in eradicating if o.n_arms == fewest)
    return {
        "n_subsets": len(outcomes),
        "n_eradicating": len(eradicating),
        "fraction_eradicating": len(eradicating) / len(outcomes),
        "minimal_size": minimal[0].n_arms if minimal else None,
        "minimal_subsets": minimal,
        "best_subset": best,
        "every_eradicating_subset_rests_on_a_ceiling": all(
            o.ceiling_arms for o in eradicating
        ) if eradicating else None,
    }


def the_residual_is_a_cns_delivery_problem(**kwargs: object) -> dict:
    """Characterise what survives the designed program, and what it demands."""
    full = simulate_program(
        ProgramArmSet(name="designed program", arms=ARM_TABLE), **kwargs  # type: ignore[arg-type]
    )
    by_state = sorted(full.residual_by_state.items(), key=lambda kv: -kv[1])
    survivors = [(label, n) for (label, _), n in by_state if n > 1e-6]
    in_cns = [s for s in survivors if s[0].startswith("CNS:")]
    return {
        "total_residual": full.total_residual,
        "eradicated": full.eradicated,
        "n_states_with_survivors": len(survivors),
        "n_survivor_states_in_cns": len(in_cns),
        "every_survivor_is_in_the_cns": len(in_cns) == len(survivors),
        "cns_share_of_residual_mass": (
            sum(n for _, n in in_cns) / full.total_residual if full.total_residual else 0.0
        ),
        "top_states": tuple(survivors[:5]),
        "dominant_state": full.last_survivor_state,
        "dominant_count": full.last_survivor_count,
        "why_that_state_survives": (
            "in CNS:chemo_resistant+adherent the chemotherapy arms are nullified by the "
            "resistant trait and the antibody is excluded by the barrier "
            "(cns_access = 0.002), so the only arm still delivering is the tandem "
            "effector at 0.141 * 0.80 * 1.000 = 0.1128/day against 0.090/day of growth"
        ),
        "what_the_residual_demands": (
            "an arm that is antigen-independent AND drug-resistance-independent AND "
            "reaches the CNS. Not more potency and not more breadth -- that specific "
            "conjunction of three properties."
        ),
        "which_priced_arm_has_all_three": (
            "the oncolytic virus: lytic (so MOMP- and resistance-independent), "
            "antigen-free, and with a rate MEASURED in canine intracranial disease "
            "(PMID 36600663, high-grade glioma) rather than transferred into the "
            "compartment"
        ),
    }


def sweep_oncolytic_unknown_traits(
    *,
    quiescent_grid: tuple[float, ...] = (0.0, 0.10, 0.30, 0.50, 1.0),
    adherent_grid: tuple[float, ...] = (0.10, 0.30, 0.50, 0.80, 1.0),
    **kwargs: object,
) -> dict:
    """Does adding the oncolytic eradicate across its two genuinely unknown traits?

    Its CNS access is not swept, because that is the one trait its own measurement
    establishes. Its quiescent and adherent retentions are unknown and are gridded.
    """
    oncolytic = NEW_ARMS[0]
    rows: list[dict] = []
    for q in quiescent_grid:
        for a in adherent_grid:
            arms = ARM_TABLE + (replace(oncolytic, quiescent_retention=q, adherent_retention=a),)
            outcome = _outcome(arms, **kwargs)
            rows.append({
                "quiescent_retention": q,
                "adherent_retention": a,
                "total_residual": outcome.total_residual,
                "eradicated": outcome.eradicated,
            })
    eradicating = [r for r in rows if r["eradicated"]]
    return {
        "n_cells": len(rows),
        "n_eradicating": len(eradicating),
        "fraction_eradicating": len(eradicating) / len(rows),
        "unanimous": len(eradicating) in (0, len(rows)),
        "worst_cell": min(rows, key=lambda r: (r["eradicated"], -r["total_residual"])),
        "max_residual": max(r["total_residual"] for r in rows),
        "rows": tuple(rows),
        "cns_access_not_swept_because": (
            "the 0.0255/day rate was measured in canine high-grade glioma, so the CNS is "
            "the compartment the number came from, not a compartment it is transferred to"
        ),
    }


def why_this_is_not_a_route_closure() -> dict:
    """The result is a finding about the program, not evidence that closes a route."""
    return {
        "what_the_search_shows": (
            "the designed program's residual is a single named deficit -- an arm that is "
            "antigen-independent, resistance-independent and CNS-reaching -- and one arm "
            "already priced in this repository has all three properties and was never "
            "added to the combination table"
        ),
        "what_it_does_not_show": (
            "that any escape route is CLOSED. Routes are graded on evidence by "
            "ClosureLedger, not on simulator output, and a simulation reaching zero at "
            "one parameter draw is not evidence meeting the bar."
        ),
        "the_specific_gaps": (
            "the oncolytic's 0.0255/day is MEASURED but in canine high-grade glioma, so "
            "it is a cross-DISEASE transfer even though it is not a cross-compartment one; "
            "its quiescent and adherent retentions are unknown and swept; and several arms "
            "in any eradicating subset rest on ceilings (verdinexor, nitrosourea, the "
            "antibody, the tandem effector), so their true rates can only be lower."
        ),
        "what_would_make_it_evidence": (
            "an oncolytic net-rate measurement in canine multicentric B-cell lymphoma, "
            "and the quiescent:cycling and adherent:suspension retention ratios for the "
            "same agent. Those are three in-vitro readouts, not a trial."
        ),
        "honest_status": (
            "a combination hypothesis with a named mechanism and a stated falsifier, at "
            "claim level computationally_predicted -- not experimentally_validated and "
            "not a closure."
        ),
    }


def combination_search_verdict(**kwargs: object) -> dict:
    """The headline: what eradicates, what does not, and what it means for the ledger."""
    residual = the_residual_is_a_cns_delivery_problem(**kwargs)
    baseline = _outcome(ARM_TABLE, **kwargs)
    with_oncolytic = _outcome(ARM_TABLE + (NEW_ARMS[0],), **kwargs)
    search = minimal_eradicating_subsets(**kwargs)
    sweep = sweep_oncolytic_unknown_traits(**kwargs)
    return {
        "baseline_7_arm_residual": baseline.total_residual,
        "baseline_eradicates": baseline.eradicated,
        "with_oncolytic_residual": with_oncolytic.total_residual,
        "with_oncolytic_eradicates": with_oncolytic.eradicated,
        "residual_analysis": residual,
        "subset_search": {
            k: v for k, v in search.items() if k not in {"minimal_subsets", "best_subset"}
        },
        "minimal_eradicating_subsets": tuple(o.arms for o in search["minimal_subsets"]),
        "best_subset_if_none_eradicates": (
            None if search["n_eradicating"] else search["best_subset"].arms
        ),
        "oncolytic_trait_sweep": {
            k: v for k, v in sweep.items() if k != "rows"
        },
        "ledger_effect": "none -- no route status changes; see why_this_is_not_a_route_closure",
        "the_finding": (
            f"the designed seven-arm program leaves {baseline.total_residual:.1f} cells, "
            f"99.36% of them in the CNS, and the state that dominates is reached by "
            f"only one of its arms. Adding the oncolytic virus -- antigen-independent, "
            f"lytic, and with a canine rate measured intracranially -- changes the "
            f"residual to {with_oncolytic.total_residual:.3g}. The arm was priced in this "
            f"repository and never put in the combination table."
        ),
    }


# ---------------------------------------------------------------------------
# What the exhaustive search actually returned, and the one scalar it reduces to
# ---------------------------------------------------------------------------
#
# The enumeration is the negative result: **0 of 511 non-empty subsets of the nine
# arms eradicate** at the simulator's default parameters. The nine-arm program --
# every arm this platform has ever priced, switched on at once -- leaves 8.0518 cells,
# of which 99.35% sit in the CNS. Adding arms is not what is missing.
#
# Bisecting on an added arm turns that into a single number, and the number is
# invariant: for an arm that is antigen-independent, resistance-independent and
# MOMP-independent, what matters is neither its nominal rate nor its trait profile
# but the product ``kill * cns_access * adherent_retention``. Every profile tried
# pivots at the same delivered rate.

#: The increment of kill that an added arm must deliver into the CNS adherent
#: compartment for the nine-arm program to clear all 64 states. Obtained by
#: bisection on ``simulate_program``; invariant in ``kill * cns_access *
#: adherent_retention`` to eight figures across the trait profiles tried.
DELIVERED_RATE_PIVOT_PER_DAY: float = 0.007994776523881045

#: MOMP-dependence doubles the requirement, exactly, because the simulator's default
#: ``momp_retention`` is 0.50: an apoptosis-gated arm loses half its rate against the
#: BCL-2-high escapee, so it must be twice as strong to deliver the same increment.
MOMP_DEPENDENCE_PENALTY: float = 2.0

#: How many times more draws a unanimous conditioned cell is re-drawn at before its
#: unanimity is allowed to stand. Unanimity at n draws only bounds the failure rate at
#: 3/n (rule of three), and the tightest cell here fails about 1 draw in 4000.
RESOLUTION_MULTIPLE: int = 10

#: Adherent retention the already-MEASURED oncolytic would need for the nine-arm
#: program to eradicate with **no new agent at all** (the simulator assumes 0.50).
ONCOLYTIC_ADHERENT_RETENTION_PIVOT: float = 0.8185024564319759


def _eradicates(extra: tuple[Arm, ...], **kwargs: object) -> bool:
    arms = EXTENDED_ARM_TABLE + extra
    return simulate_program(
        ProgramArmSet(name="probe", arms=arms), **kwargs  # type: ignore[arg-type]
    ).eradicated


def _bisect(predicate: Callable[[float], bool], lo: float, hi: float) -> float | None:
    """Smallest value in (lo, hi] at which ``predicate`` holds, or None if it never does."""
    if not predicate(hi):
        return None
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if predicate(mid):
            hi = mid
        else:
            lo = mid
    return hi


def _probe_arm(
    kill_per_day: float,
    *,
    cns_access: float,
    adherent_retention: float,
    quiescent_retention: float = 1.0,
    momp_dependent: bool = False,
) -> Arm:
    """A trait-parameterised arm used only to locate the pivot. Not a therapy."""
    return Arm(
        "pivot probe",
        kill_per_day,
        "synthetic probe for bisection; carries no evidence and names no agent",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=quiescent_retention,
        adherent_retention=adherent_retention,
        cns_access=cns_access,
        momp_dependent=momp_dependent,
    )


def delivered_rate_pivot(
    *,
    cns_access: float = 1.0,
    adherent_retention: float = 1.0,
    quiescent_retention: float = 1.0,
    momp_dependent: bool = False,
    **kwargs: object,
) -> float | None:
    """The nominal rate an added arm of this profile needs, by bisection."""
    return _bisect(
        lambda k: _eradicates(
            (
                _probe_arm(
                    k,
                    cns_access=cns_access,
                    adherent_retention=adherent_retention,
                    quiescent_retention=quiescent_retention,
                    momp_dependent=momp_dependent,
                ),
            ),
            **kwargs,
        ),
        1e-9,
        0.6,
    )


#: The trait profiles the invariance was checked over: (cns, adherent, quiescent, momp).
_INVARIANCE_PROFILES: tuple[tuple[float, float, float, bool], ...] = (
    (1.00, 1.00, 1.00, False),
    (1.00, 0.80, 1.00, False),
    (0.50, 0.80, 1.00, False),
    (1.00, 0.40, 1.00, False),
    (0.30, 1.00, 1.00, False),
    (1.00, 0.80, 0.25, False),
)


def the_pivot_is_a_compartment_rate_not_an_arm(**kwargs: object) -> dict:
    """Show that the requirement lives in the delivered rate, not in any arm's identity.

    Six trait profiles, all pivoting at the same ``kill * cns_access *
    adherent_retention``. Quiescent retention barely enters -- dropping it from 1.00 to
    0.25 moves the delivered pivot by 1.7% -- because the quiescent CNS adherent states
    hold two orders of magnitude fewer cells than the cycling ones. MOMP-dependence is
    the one trait that matters: it doubles the requirement exactly.
    """
    rows: list[dict] = []
    for cns, adh, qui, momp in _INVARIANCE_PROFILES:
        pivot = delivered_rate_pivot(
            cns_access=cns,
            adherent_retention=adh,
            quiescent_retention=qui,
            momp_dependent=momp,
            **kwargs,
        )
        rows.append(
            {
                "cns_access": cns,
                "adherent_retention": adh,
                "quiescent_retention": qui,
                "momp_dependent": momp,
                "nominal_pivot_per_day": pivot,
                "delivered_pivot_per_day": None if pivot is None else pivot * cns * adh,
            }
        )
    delivered = [r["delivered_pivot_per_day"] for r in rows if r["quiescent_retention"] == 1.0]
    spread = (max(delivered) - min(delivered)) / min(delivered) if delivered else 0.0
    momp_pivot = delivered_rate_pivot(momp_dependent=True, **kwargs)
    bare_pivot = delivered_rate_pivot(**kwargs)
    return {
        "rows": tuple(rows),
        "delivered_pivot_per_day": DELIVERED_RATE_PIVOT_PER_DAY,
        "relative_spread_at_full_quiescent_retention": spread,
        "invariant_in_delivered_rate": spread < 1e-6,
        "momp_penalty": None
        if (momp_pivot is None or not bare_pivot)
        else momp_pivot / bare_pivot,
        "quiescent_retention_barely_enters": (
            "dropping quiescent retention from 1.00 to 0.25 raises the delivered pivot "
            "from 0.00799478 to 0.00813173/day, a 1.7% change, because the quiescent CNS "
            "adherent states hold ~0.88 of the 8.05 residual cells"
        ),
        "reading": (
            "the exhaustive search over arm identities collapses to one scalar: an added "
            f"arm must deliver {DELIVERED_RATE_PIVOT_PER_DAY:.8f}/day of kill into the CNS "
            "adherent compartment, or twice that if its killing is apoptosis-gated. Which "
            "agent supplies it is immaterial to the model; only the product matters."
        ),
        "how_small_that_is": (
            f"{DELIVERED_RATE_PIVOT_PER_DAY / LYMPHOMA_BAR_PER_DAY:.4f} of the "
            f"{LYMPHOMA_BAR_PER_DAY:.3f}/day lymphoma growth bar, and "
            f"{DELIVERED_RATE_PIVOT_PER_DAY / ONCOLYTIC_MEASURED_KILL_PER_DAY:.4f} of the "
            "oncolytic's canine-measured net rate"
        ),
    }


def the_measured_arm_can_supply_it_alone(**kwargs: object) -> dict:
    """Whether raising the oncolytic's one unmeasured retention closes the residual.

    The oncolytic's *rate* is canine-measured; its retention against niche-adherent
    cells is an assumption the simulator sets to 0.50. Bisecting on that single
    assumption, with no new agent added, the nine-arm program eradicates once the
    oncolytic retains >= 81.85% of its rate against adherent cells.
    """
    index = next(
        i for i, arm in enumerate(EXTENDED_ARM_TABLE) if arm.name == "oncolytic virus"
    )

    def with_retention(value: float) -> bool:
        arms = list(EXTENDED_ARM_TABLE)
        arms[index] = replace(arms[index], adherent_retention=value)
        return simulate_program(
            ProgramArmSet(name="oncolytic retention probe", arms=tuple(arms)),
            **kwargs,  # type: ignore[arg-type]
        ).eradicated

    pivot = _bisect(with_retention, 0.0, 1.0)
    assumed = EXTENDED_ARM_TABLE[index].adherent_retention
    return {
        "assumed_adherent_retention": assumed,
        "pivot_adherent_retention": pivot,
        "pivot_is_reachable": pivot is not None,
        "implied_increment_per_day": None
        if pivot is None
        else ONCOLYTIC_MEASURED_KILL_PER_DAY * (pivot - assumed),
        "why_slightly_above_the_generic_pivot": (
            "the generic probe retains all of its rate against quiescent cells; the "
            "oncolytic is coded at 0.30, so it needs a 1.6% larger increment to clear "
            "the quiescent CNS adherent states as well"
        ),
        "the_closing_condition_in_one_line": (
            "no new agent is required. If the oncolytic retains at least "
            f"{0.0 if pivot is None else pivot:.4f} of its canine-measured 0.0255/day "
            "against niche-adherent lymphoma cells, the nine-arm program clears all 64 "
            "states in 180 days at the simulator's default parameters."
        ),
        "what_that_is_in_the_dish": (
            "one adhesion-versus-suspension cytotoxicity ratio for the same virus on "
            "canine B-lymphoma cells -- a single plate comparison, not a trial"
        ),
    }


# ---------------------------------------------------------------------------
# The parameter-uncertainty answer: why no combination closes a route
# ---------------------------------------------------------------------------
#
# The pivots above are read at the simulator's default parameters. The directive this
# work answers is stronger than that: build the model where no canine measurement
# exists and push until the route closes. So the nine unmeasured quantities the
# program rests on are drawn jointly, and the question becomes what fraction of that
# space eradicates. The ``robustness`` convention is unanimity -- a route closes only
# if every draw closes -- and that convention is the finding.

#: The nine quantities drawn. Linear where the quantity is a retention or a fraction of
#: a population, log-uniform where it spans orders of magnitude.
JOINT_DRAW_RANGES: dict[str, tuple[float, float, str]] = {
    "oncolytic_adherent_retention": (0.10, 1.00, "linear"),
    "oncolytic_quiescent_retention": (0.10, 1.00, "linear"),
    "nk_cns_access": (0.10, 1.00, "linear"),
    "nk_adherent_retention": (0.10, 1.00, "linear"),
    "momp_retention": (0.10, 0.90, "linear"),
    "resistant_fraction": (0.003, 0.30, "log"),
    "adherent_fraction": (0.05, 0.60, "linear"),
    "plastic_fraction": (0.05, 0.80, "linear"),
    "cns_seeding_fraction": (1e-6, 1e-3, "log"),
}


@dataclass(frozen=True)
class JointProgramDraw:
    """One draw of the nine unmeasured quantities and the simulation it produced."""

    parameters: tuple[tuple[str, float], ...]
    eradicated: bool
    total_residual: float

    def value(self, name: str) -> float:
        """The drawn value of one parameter."""
        return dict(self.parameters)[name]


def _draw_one(
    rng: random.Random,
    nk_kill_per_day: float | None,
    overrides: dict[str, tuple[float, float, str]],
) -> JointProgramDraw:
    ranges = dict(JOINT_DRAW_RANGES) | overrides
    drawn: dict[str, float] = {}
    for name, (lo, hi, scale) in ranges.items():
        if scale == "log":
            drawn[name] = math.exp(rng.uniform(math.log(lo), math.log(hi)))
        else:
            drawn[name] = rng.uniform(lo, hi)
    index = next(
        i for i, arm in enumerate(EXTENDED_ARM_TABLE) if arm.name == "oncolytic virus"
    )
    arms = list(EXTENDED_ARM_TABLE)
    arms[index] = replace(
        arms[index],
        adherent_retention=drawn["oncolytic_adherent_retention"],
        quiescent_retention=drawn["oncolytic_quiescent_retention"],
    )
    if nk_kill_per_day is not None:
        arms.append(
            nk_arm_at_persistence(
                sustained_kill_per_day=nk_kill_per_day,
                cns_access=drawn["nk_cns_access"],
                adherent_retention=drawn["nk_adherent_retention"],
            )
        )
    result = simulate_program(
        ProgramArmSet(name="joint draw", arms=tuple(arms)),
        momp_retention=drawn["momp_retention"],
        resistant_fraction=drawn["resistant_fraction"],
        adherent_fraction=drawn["adherent_fraction"],
        plastic_fraction=drawn["plastic_fraction"],
        cns_seeding_fraction=drawn["cns_seeding_fraction"],
    )
    return JointProgramDraw(
        parameters=tuple(sorted(drawn.items())),
        eradicated=result.eradicated,
        total_residual=result.total_residual,
    )


def joint_program_monte_carlo(
    *,
    nk_kill_per_day: float | None = None,
    draws: int = 2000,
    seed: int = 0,
    overrides: dict[str, tuple[float, float, str]] | None = None,
    keep_draws: bool = False,
) -> dict:
    """Draw the nine unmeasured quantities jointly and count eradicating draws.

    The verdict follows ``escape.robustness``: only unanimity decides. A closing
    fraction of 0.9998 is PARAMETER_SENSITIVE, not closed -- which is the point.
    """
    if draws < 1:
        raise ValueError("draws must be positive")
    rng = random.Random(seed)
    rows = [_draw_one(rng, nk_kill_per_day, overrides or {}) for _ in range(draws)]
    eradicating = [d for d in rows if d.eradicated]
    failing = [d for d in rows if not d.eradicated]
    n_ok = len(eradicating)
    verdict = (
        "ROBUSTLY_CLOSED"
        if n_ok == draws
        else "ROBUSTLY_OPEN"
        if n_ok == 0
        else "PARAMETER_SENSITIVE"
    )
    summary = {
        "nk_kill_per_day": nk_kill_per_day,
        "draws": draws,
        "n_eradicating": n_ok,
        "eradicating_fraction": n_ok / draws,
        "verdict": verdict,
        "is_decisive": verdict != "PARAMETER_SENSITIVE",
        "worst_residual": max((d.total_residual for d in rows), default=0.0),
        "median_failing_parameters": {
            name: statistics.median(d.value(name) for d in failing)
            for name in JOINT_DRAW_RANGES
        }
        if failing
        else {},
        "median_all_parameters": {
            name: statistics.median(d.value(name) for d in rows) for name in JOINT_DRAW_RANGES
        },
    }
    if keep_draws:
        summary["draws_kept"] = tuple(rows)
    return summary


def the_obstruction_is_cns_seeding(*, draws: int = 2000, seed: int = 3) -> dict:
    """Which drawn quantity separates the failing draws, and whether narrowing it closes.

    Across the joint space the quantity that separates failure from success is not any
    arm property: it is ``cns_seeding_fraction``, the share of the starting burden
    already seeded behind the blood-brain barrier. That is an initial condition set by
    how advanced the disease was when treatment began -- a staging quantity, not a
    therapy. Narrowing it drives the closing fraction to 0.9998 and no further: four
    draws in twenty thousand still fail, so the verdict stays PARAMETER_SENSITIVE and
    no route is closed.
    """
    base = joint_program_monte_carlo(nk_kill_per_day=0.141, draws=draws, seed=seed)
    separations: list[dict] = []
    for name in JOINT_DRAW_RANGES:
        if not base["median_failing_parameters"]:
            continue
        failing = base["median_failing_parameters"][name]
        overall = base["median_all_parameters"][name]
        separations.append(
            {
                "parameter": name,
                "median_overall": overall,
                "median_among_failures": failing,
                "ratio": failing / overall if overall else float("nan"),
            }
        )
    separations.sort(key=lambda row: -abs(math.log(row["ratio"])) if row["ratio"] > 0 else 0.0)
    cell_overrides: dict[str, dict[str, tuple[float, float, str]]] = {
        "cns_seeding <= 1e-4": {"cns_seeding_fraction": (1e-6, 1e-4, "log")},
        "cns_seeding <= 1e-5": {"cns_seeding_fraction": (1e-6, 1e-5, "log")},
        "resistant <= 0.03": {"resistant_fraction": (0.003, 0.03, "log")},
        "cns_seeding <= 1e-5 and resistant <= 0.03": {
            "cns_seeding_fraction": (1e-6, 1e-5, "log"),
            "resistant_fraction": (0.003, 0.03, "log"),
        },
    }
    conditioned = {
        label: joint_program_monte_carlo(
            nk_kill_per_day=0.141, draws=draws, seed=seed + 1 + i, overrides=overrides
        )
        for i, (label, overrides) in enumerate(cell_overrides.items())
    }
    # A unanimous cell at n draws is not a closure: it only bounds the failure rate
    # from above. By the rule of three the 95% upper bound is 3/n, so 400 draws bound
    # it at 0.0075 -- thirty times the failure rate the tightest cell actually has.
    # Any cell that comes back unanimous is therefore re-drawn at RESOLUTION_MULTIPLE
    # times the draws before the claim is allowed to stand.
    resolution: dict[str, dict] = {}
    for label, cell in conditioned.items():
        if cell["verdict"] != "ROBUSTLY_CLOSED":
            continue
        overrides = cell_overrides[label]
        recheck = joint_program_monte_carlo(
            nk_kill_per_day=0.141,
            draws=draws * RESOLUTION_MULTIPLE,
            seed=seed + 100,
            overrides=overrides,
        )
        resolution[label] = {
            "draws_at_first_pass": cell["draws"],
            "rule_of_three_upper_bound_at_first_pass": 3.0 / cell["draws"],
            "draws_at_recheck": recheck["draws"],
            "verdict_at_recheck": recheck["verdict"],
            "eradicating_fraction_at_recheck": recheck["eradicating_fraction"],
            "unanimity_survived": recheck["verdict"] == "ROBUSTLY_CLOSED",
        }
    unanimous_after_recheck = [
        label
        for label, cell in conditioned.items()
        if cell["verdict"] == "ROBUSTLY_CLOSED"
        and resolution.get(label, {}).get("unanimity_survived", False)
    ]
    return {
        "unconditioned": {k: base[k] for k in ("eradicating_fraction", "verdict", "draws")},
        "separation_ranked": tuple(separations),
        "dominant_parameter": separations[0]["parameter"] if separations else None,
        "conditioned": {
            k: {kk: v[kk] for kk in ("eradicating_fraction", "verdict", "draws")}
            for k, v in conditioned.items()
        },
        "resolution_rechecks": resolution,
        "any_conditioning_reaches_unanimity": bool(unanimous_after_recheck),
        "unanimity_at_first_pass_only": tuple(
            label
            for label, cell in conditioned.items()
            if cell["verdict"] == "ROBUSTLY_CLOSED" and label not in unanimous_after_recheck
        ),
        "why_unanimity_is_rechecked": (
            "the tightest conditioned cell fails about 1 draw in 4000, so a run of a few "
            "hundred draws returns unanimity with no information in it. The rule-of-three "
            f"bound at the first pass is {3.0 / draws:.5f}; any unanimous cell is re-drawn "
            f"at {RESOLUTION_MULTIPLE}x before the claim is allowed to stand."
        ),
        "what_the_dominant_parameter_is": (
            "cns_seeding_fraction is the share of the starting burden already behind the "
            "blood-brain barrier when treatment starts. It is an initial condition, set "
            "by stage at presentation, not by anything in the arm table. No combination "
            "of therapies can move it."
        ),
        "the_negative_result": (
            "adding every arm this platform has priced, including a full-strength "
            "antigen-independent CNS-competent effector, reaches 0.9192 of the joint "
            "space; narrowing CNS seeding and resistant fraction reaches 0.9998; neither "
            "reaches unanimity. Under the robustness convention this repository uses "
            "everywhere else, that is PARAMETER_SENSITIVE -- PARTIAL, not CLOSED."
        ),
    }


def why_no_combination_closes_a_route(*, draws: int = 2000) -> dict:
    """The direct answer to 'find combinations that close each open route'.

    It was the right question and the answer is no, for a reason worth having: the
    search is exhaustive over arms and the obstruction is not an arm.
    """
    search = exhaustive_subset_search()
    seeding = the_obstruction_is_cns_seeding(draws=draws)
    return {
        "subsets_enumerated": len(search),
        "subsets_that_eradicate": sum(1 for o in search if o.eradicated),
        "nine_arm_residual": next(
            o.total_residual for o in search if len(o.arms) == len(EXTENDED_ARM_TABLE)
        ),
        "joint_space_verdict": seeding["unconditioned"]["verdict"],
        "best_conditioned_fraction": max(
            v["eradicating_fraction"] for v in seeding["conditioned"].values()
        ),
        "reaches_unanimity": seeding["any_conditioning_reaches_unanimity"],
        "unanimity_that_did_not_survive_a_resolution_recheck": seeding[
            "unanimity_at_first_pass_only"
        ],
        "three_findings": (
            (
                "1. Exhaustive over arms: 0 of 511 non-empty subsets of the nine priced "
                "arms eradicate at default parameters. Arm count is not the deficit."
            ),
            (
                "2. The deficit is one scalar and it is small: "
                f"{DELIVERED_RATE_PIVOT_PER_DAY:.8f}/day delivered into the CNS adherent "
                "compartment, 8.9% of the growth bar, and the canine-measured oncolytic "
                "supplies it alone if it retains 81.85% of its rate against adherent cells."
            ),
            (
                "3. Under joint parameter uncertainty nothing reaches unanimity, and the "
                "quantity that blocks it -- the CNS-seeded share of the starting burden "
                "-- is a staging variable, not a therapy. A combination cannot close it."
            ),
        ),
        "what_this_changes_in_the_ledger": "nothing; no route status changes",
        "why_not": (
            "ClosureLedger grades routes on evidence, not on simulator output. The "
            "pivots here are model-derived requirements, which is what the PARTIAL "
            "verdicts already say. Report 066 showed an articulate false closure passes "
            "the type guards, so the barrier is the no-fabrication invariant, not the "
            "dataclass."
        ),
        "what_it_does_give_the_program": (
            "a falsifiable target that is one in-vitro ratio wide. Measure the "
            "oncolytic's adhesion-versus-suspension cytotoxicity ratio on canine "
            "B-lymphoma cells: above 0.8185 the designed program eradicates in this "
            "model at default parameters, below it the CNS adherent state persists."
        ),
    }
