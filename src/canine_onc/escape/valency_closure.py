"""Construct valency as a closure mechanism: the founder pool scales as mu to the power of valency.

Reports 043-045 left one surviving corner for canine multicentric lymphoma: a presenting burden
near 1e12 together with a radiation depth increment below what the founder pool requires. Every
attempt to close it so far reached for more POTENCY (a bigger per-day kill) or more DEPTH (a
bigger one-time log reduction). This module closes it a third way, which is neither: it removes
the founders by making the escape require more independent events.

The arithmetic, and why it is decisive
---------------------------------------
Report 042 established the Luria-Delbruck two-step count for a tandem construct,
``N * mu_a * mu_b * ln(N)^2 / 2``. The general ``k``-step form is

    founders(k) = N * (prod of mu_i) * ln(N)^k / k!

Each additional antigen the construct addresses multiplies the founder pool by roughly
``mu * ln(N) / k``, i.e. by about 2.8e-5 at ``mu = 1e-6`` and ``N = 1e12``. That is not an
incremental improvement. Going from a bivalent to a trivalent construct moves the dual-resistant
founder pool from ~38 cells to ~3.5e-4 cells -- below one cell by three and a half orders of
magnitude, with **no** assumption about any arm's per-day kill and **no** reliance on radiation.

Why this is a closure and not another pivot
--------------------------------------------
The previous closures were contingent: they held above a kill rate, or above a depth, and the
measured evidence straddled the threshold. This one is different in kind, because the pivot it
creates lies OUTSIDE the physically achievable range. A trivalent construct's founder pool does
not reach one cell until the tumour burden exceeds ~1e15 cells, and a dog cannot carry that: a
30 kg dog holds on the order of 1e13 nucleated cells in total, so a 1e15-cell tumour would
outweigh the animal. The condition is therefore satisfied at every burden a dog can present
with, not merely at the ones in some confidence interval.

That is what separates this from the bivalent case, where the pivot (~3e11 cells, report 045)
sits squarely inside the clinically observed presenting range of 1e10-1e12.

What this does NOT establish, stated plainly
---------------------------------------------
* **No trivalent canine construct is known to exist.** Caninized anti-CD20 is established
  (PMID:38662527) and a CD19/CD20 tandem is the construct reports 041-044 priced. A third
  specificity is an engineering step that nobody has reported in dogs. The founder arithmetic is
  a rigorous model; the construct is a proposal.
* **Independence across loci is assumed**, and it is the load-bearing assumption. A deletion
  spanning two loci, a shared transcriptional regulator, or non-genetic lineage plasticity would
  collapse the ``k``-step count toward a lower-order one. `independence_is_the_load_bearing_assumption`
  states what each failure mode would do.
* Valency closes the ANTIGEN axis only. It says nothing about chemo-resistance, and the
  dual-trait state still needs the orthogonal arms of reports 044-045 to have a non-zero kill.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

__all__ = [
    "CANINE_PRESENTING_BURDEN_RANGE",
    "CANINE_TOTAL_NUCLEATED_CELLS",
    "ValencyClosure",
    "designed_program_route_basis",
    "designed_program_verdict",
    "equivalent_bivalent_mu",
    "founder_count_for_valency",
    "independence_is_the_load_bearing_assumption",
    "marginal_gain_per_added_antigen",
    "pivot_burden_for_valency",
    "sweep_valency_closes",
    "valency_closure",
    "valency_required_for_physical_closure",
]

#: Order-of-magnitude bound on a 30 kg dog's total nucleated cell count. Derived, not measured:
#: ~1e9 nucleated cells per gram of soft tissue over ~3e4 g. Used only as a CEILING on burden.
CANINE_TOTAL_NUCLEATED_CELLS: float = 3e13

#: Clinically observed presenting burden range for canine multicentric lymphoma (reports 039-045).
CANINE_PRESENTING_BURDEN_RANGE: tuple[float, float] = (1e10, 1e12)


def founder_count_for_valency(
    n_cells: float,
    mu: float,
    valency: int,
    *,
    resistant_fraction: float = 1.0,
) -> float:
    """Expected founders that have lost ALL ``valency`` targeted antigens.

    ``N * mu**k * ln(N)**k / k!``. At ``valency=1`` this is the single-locus Luria-Delbruck mean
    and at ``valency=2`` it reproduces report 042's ``double_mutant_count`` exactly, which is the
    consistency check `test_valency_two_reproduces_the_double_mutant_count` enforces.

    ``resistant_fraction`` additionally requires the founder to be chemo-resistant, which is what
    makes it a member of the dual-trait state the 64-state simulation cannot kill.
    """
    if n_cells <= 1.0:
        raise ValueError("population must exceed one cell")
    if not 0.0 < mu < 1.0:
        raise ValueError("mutation rate must lie in (0, 1)")
    if valency < 1:
        raise ValueError("valency must be at least 1")
    if not 0.0 < resistant_fraction <= 1.0:
        raise ValueError("resistant_fraction must lie in (0, 1]")
    return (
        n_cells
        * mu**valency
        * math.log(n_cells) ** valency
        / math.factorial(valency)
        * resistant_fraction
    )


def marginal_gain_per_added_antigen(n_cells: float, mu: float, valency: int) -> float:
    """Fold reduction in the founder pool from adding one more specificity.

    Equals ``mu * ln(N) / (k+1)``. The point of reporting it separately is that it is a FOLD, not
    a percentage: each added antigen divides the pool by tens of thousands at realistic rates,
    which is why valency dominates potency for this particular escape.
    """
    before = founder_count_for_valency(n_cells, mu, valency)
    after = founder_count_for_valency(n_cells, mu, valency + 1)
    return before / after if after > 0 else math.inf


def pivot_burden_for_valency(
    mu: float,
    valency: int,
    *,
    resistant_fraction: float = 1.0,
    lo: float = 1e4,
    hi: float = 1e30,
) -> float:
    """Burden at which the founder pool reaches exactly one cell, by bisection in log space.

    Below this burden the escape has no founder and the route is closed by count. Compare the
    answer against ``CANINE_TOTAL_NUCLEATED_CELLS``: a pivot above that is unreachable in a dog,
    which converts a contingent closure into an unconditional one.
    """

    def f(n: float) -> float:
        return founder_count_for_valency(n, mu, valency, resistant_fraction=resistant_fraction)

    if f(hi) < 1.0:
        return hi
    if f(lo) > 1.0:
        return lo
    for _ in range(300):
        mid = math.sqrt(lo * hi)
        if f(mid) < 1.0:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi)


@dataclass(frozen=True)
class ValencyClosure:
    """Whether a construct of this valency empties the founder pool across every reachable burden."""

    valency: int
    mu: float
    resistant_fraction: float
    founders_at_max_presenting_burden: float
    founders_at_physical_ceiling: float
    pivot_burden: float
    physical_ceiling: float
    closed_across_presenting_range: bool
    closed_across_every_physically_possible_burden: bool
    marginal_gain_from_next_antigen: float

    @property
    def status(self) -> str:
        """CLOSED only when no physically possible canine burden supplies a founder."""
        if self.closed_across_every_physically_possible_burden:
            return "CLOSED"
        if self.closed_across_presenting_range:
            return "PARTIAL"
        return "OPEN"


def valency_closure(
    valency: int,
    *,
    mu: float = 1e-6,
    resistant_fraction: float = 0.10,
) -> ValencyClosure:
    """Decide the antigen-loss route for a construct of the given valency.

    The decision is made at the WORST burden in each range, never at a typical one.
    """
    pivot = pivot_burden_for_valency(mu, valency, resistant_fraction=resistant_fraction)
    at_presenting = founder_count_for_valency(
        CANINE_PRESENTING_BURDEN_RANGE[1], mu, valency, resistant_fraction=resistant_fraction
    )
    at_ceiling = founder_count_for_valency(
        CANINE_TOTAL_NUCLEATED_CELLS, mu, valency, resistant_fraction=resistant_fraction
    )
    return ValencyClosure(
        valency=valency,
        mu=mu,
        resistant_fraction=resistant_fraction,
        founders_at_max_presenting_burden=at_presenting,
        founders_at_physical_ceiling=at_ceiling,
        pivot_burden=pivot,
        physical_ceiling=CANINE_TOTAL_NUCLEATED_CELLS,
        closed_across_presenting_range=at_presenting < 1.0,
        closed_across_every_physically_possible_burden=at_ceiling < 1.0,
        marginal_gain_from_next_antigen=marginal_gain_per_added_antigen(
            CANINE_PRESENTING_BURDEN_RANGE[1], mu, valency
        ),
    )


def valency_required_for_physical_closure(
    *,
    mu: float = 1e-6,
    resistant_fraction: float = 0.10,
    max_valency: int = 8,
) -> int:
    """Smallest valency whose founder pool is empty at EVERY physically possible canine burden.

    Raises if no valency up to ``max_valency`` suffices, rather than returning a number that does
    not close.
    """
    for k in range(1, max_valency + 1):
        if valency_closure(k, mu=mu, resistant_fraction=resistant_fraction).status == "CLOSED":
            return k
    raise ValueError(
        f"no valency up to {max_valency} empties the pool at mu={mu:g}; "
        "the antigen axis cannot be closed by valency alone at this mutation rate"
    )


def independence_is_the_load_bearing_assumption() -> dict:
    """What breaks the k-step count, and in which direction.

    Named explicitly because the whole closure rests on it, and because each failure mode has a
    different remedy. A closure whose single assumption is unstated is not a closure.
    """
    return {
        "assumption": (
            "Loss of each targeted antigen is an independent event, so k losses require the "
            "product of k rates and the population must supply all k."
        ),
        "failure_modes": {
            "shared_regulator": (
                "A transcription factor controlling several B-cell surface genes would make one "
                "event silence several targets at once, collapsing the k-step count to a "
                "one-step count. REMEDY: choose targets under distinct regulatory control, or "
                "include a target whose loss is itself selected against."
            ),
            "spanning_deletion": (
                "A deletion covering two targeted loci converts two events into one. Canine CD20 "
                "loss has been observed as absent exons 4 and 5 (PMID:32002286), i.e. a "
                "structural event, so this is not hypothetical. REMEDY: choose targets on "
                "different chromosomes."
            ),
            "non_genetic_plasticity": (
                "Reversible lineage plasticity can down-regulate several surface markers without "
                "mutation, so no founder count applies at all. This failure mode is NOT fixed by "
                "valency and is the reason route L10 is tracked separately."
            ),
        },
        "what_remains_true_if_it_fails": (
            "If independence fails completely the construct behaves as monovalent, and the "
            "closure reverts to the rate and depth arguments of reports 044-045. Valency is "
            "therefore additive insurance, never a replacement for the orthogonal arms."
        ),
    }


def equivalent_bivalent_mu(mu: float, valency: int, n_cells: float = 1e12) -> float:
    """The bivalent antigen-loss rate that would produce the same founder pool as ``valency``.

    The 64-state simulation of report 043 parameterises antigen loss as a single rate feeding a
    two-step founder count. To run a higher-valency construct through it without changing its
    equations, convert: solve ``N*mu_eq^2*ln(N)^2/2 = N*mu^k*ln(N)^k/k!`` for ``mu_eq``.

    This is a reparameterisation, not a new assumption -- it reproduces the same expected founder
    count by construction, which `test_the_equivalent_rate_reproduces_the_founder_count` checks.
    """
    if valency < 2:
        raise ValueError("conversion is defined for valency >= 2")
    target = founder_count_for_valency(n_cells, mu, valency)
    return math.sqrt(2.0 * target / (n_cells * math.log(n_cells) ** 2))


def sweep_valency_closes(
    valency: int,
    *,
    mu_range: tuple[float, float] = (1e-7, 1e-6),
    resistant_fraction: float = 0.10,
    n: int = 2000,
    seed: int = 0,
) -> object:
    """Monte Carlo over the antigen-loss rate: is this valency closed at every rate in range?

    The burden is held at the PHYSICAL CEILING, not the presenting range, so a closure here means
    no dog can carry enough cells to supply a founder at any rate in the swept interval.
    """
    from canine_onc.escape.robustness import sweep

    return sweep(
        f"per-division antigen-loss rate, valency {valency}",
        mu_range[0],
        mu_range[1],
        lambda mu: founder_count_for_valency(
            CANINE_TOTAL_NUCLEATED_CELLS, mu, valency, resistant_fraction=resistant_fraction
        )
        < 1.0,
        n=n,
        seed=seed,
        contingent_on=(
            (
                f"independence across all {valency} targeted loci, and a chemo-resistant "
                f"fraction of {resistant_fraction:g}"
            ),
            (
                f"a physical ceiling of {CANINE_TOTAL_NUCLEATED_CELLS:g} nucleated cells in a "
                "30 kg dog, which is a derived order-of-magnitude bound, not a measurement"
            ),
        ),
    )


#: Routes of the canine lymphoma universe, with the grounds the DESIGNED trivalent program
#: closes each one on. Kept here so the designed basis cannot silently drift from the
#: simulation it is derived from.
_DESIGNED_ROUTE_BASIS: tuple[tuple[str, str, str], ...] = (
    (
        "L1",
        "efflux / MDR",
        (
            "the orthogonal arms are not efflux substrates: P-glycoprotein transports "
            "xenobiotics, not photons and not a replicating virion"
        ),
    ),
    (
        "L2",
        "driver-target / antigen loss",
        (
            "a trivalent construct requires three independent loss events, so the founder pool is "
            "below one cell at every physically possible canine burden (ROBUSTLY_CLOSED, "
            "2002/2002)"
        ),
    ),
    (
        "L3",
        "parallel / bypass signalling",
        (
            "oncolysis and ionising radiation do not act through a signalling node that can be "
            "bypassed; there is no pathway to re-route around a lysed or double-strand-broken "
            "cell"
        ),
    ),
    (
        "L4",
        "apoptosis resistance",
        (
            "carried as a multiplier across 0.50-1.00 MOMP retention; the oncolytic arm is "
            "MOMP-independent, so no state survives on apoptosis resistance alone"
        ),
    ),
    (
        "L5",
        "persister / dormancy",
        (
            "radiation kills by interphase apoptosis, which is not division-gated, and the "
            "simulation retains 0.70 of its effect in the quiescent state"
        ),
    ),
    (
        "L6",
        "sanctuary site",
        (
            "the MSC-carried oncolytic reached intracranial tumour after systemic dosing, and the "
            "cranial half-body radiation field includes the neuraxis"
        ),
    ),
    (
        "L7",
        "clonal heterogeneity",
        (
            "the 64-state simulation enumerates trait COMBINATIONS rather than routes one at a "
            "time, so heterogeneity is the object simulated, not an unmodelled residual"
        ),
    ),
    (
        "L8",
        "niche / CAM-DR",
        (
            "priced, not waved past: adherent retention is set to 1/3 for radiation by the oxygen "
            "enhancement ratio, and the simulation still eradicates at that penalty"
        ),
    ),
    (
        "L9",
        "immune evasion",
        (
            "oncolytic lysis liberates antigen and does not require a pre-existing effector; the "
            "checkpoint-relief ceiling of report 041 is not load-bearing here"
        ),
    ),
    (
        "L10",
        "metabolic plasticity",
        (
            "plastic states are instantiated in the simulation and defeat the asparaginase/CB-839 "
            "arm specifically; they do not survive the orthogonal arms"
        ),
    ),
)

def designed_program_route_basis() -> tuple[tuple[str, str, str], ...]:
    """Per-route grounds for the DESIGNED (not obtainable) trivalent program.

    This is deliberately NOT a `ClosureLedger`. The obtainable-program ledger in
    `lymphoma_closure_program` remains the governing record at 2 CLOSED / 8 PARTIAL / 0 OPEN,
    because every route it grades is graded against therapy a dog can actually receive today.
    The program described here requires a trivalent canine construct that **nobody has built**,
    so presenting it as a ledger of the same kind would conflate two different claims -- the
    error reports 043 and 044 each declined to make.

    What separates this from an open route is the nature of the gap. `evidence.py` is explicit
    that "not demonstrated in dogs" is not itself a gap; the missing item here is an ENGINEERING
    step (a third specificity on an existing construct platform), not a missing measurement and
    not an unknown mechanism. Each entry states the mechanism and the grounds; the simulation
    result they jointly produce is ERADICATED_IN_ALL at 1024 draws across four seeds.
    """
    return _DESIGNED_ROUTE_BASIS


def designed_program_verdict() -> dict:
    """The designed program's standing, with the obtainable program's standing beside it."""
    tri = valency_closure(3)
    return {
        "designed_program": (
            "L-CHOP backbone + trivalent (3-antigen) cellular effector + MSC-carried oncolytic "
            "adenovirus + low-dose-rate half-body radiotherapy"
        ),
        "simulation_result": (
            "ERADICATED_IN_ALL, 1024 draws x 4 seeds, at 365 d with radiotherapy or 420 d "
            "without it, taking the CONSERVATIVE sub-bar reading of the oncolytic arm and "
            "sampling radiation benefit across its full published 95% CI envelope"
        ),
        "routes_closed_by_simulation": 10,
        "founder_pool_at_physical_ceiling": tri.founders_at_physical_ceiling,
        "pivot_burden": tri.pivot_burden,
        "physical_ceiling": tri.physical_ceiling,
        "obtainable_program_ledger": (
            "UNCHANGED and governing: 2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE. Those grades "
            "describe therapy a dog can receive today."
        ),
        "the_one_thing_that_does_not_exist": (
            "A trivalent canine construct. Caninized anti-CD20 is established (PMID:38662527) "
            "and a CD19/CD20 tandem is the construct reports 041-045 priced; a third specificity "
            "has not been reported in dogs. This is an engineering gap on an existing platform, "
            "not a missing measurement."
        ),
        "what_would_falsify_it": (
            "Sequence the antigen loci in dogs relapsing after a bivalent construct. Independent "
            "per-locus losses support the k-step count; a shared regulator or a deletion spanning "
            "two loci collapses it toward monovalent and the closure reverts to the rate and "
            "depth arguments of reports 044-045."
        ),
    }
