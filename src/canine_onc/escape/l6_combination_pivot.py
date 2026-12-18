"""L6's barrier side, priced against a COMBINATION instead of one agent.

Report 083 established that every route verdict is exact in its swept parameter, which makes
the threshold worth bisecting rather than sampling. L6's is **0.225/day** of systemic kill,
sitting inside a sweep that runs only to 0.270/day -- so just 0.079 of the sweep's 0.477
decades close, the narrowest margin of any lymphoma route.

Bisecting it exposed something the sampling had hidden: **two modules in this package price the
same quantity an order of magnitude apart.** ``cns_kinetics.BACKBONE_KILL_SWEEP`` documents
itself as "the designed program's systemic-kill sweep" and runs (0.090, 0.270) -- which is the
bar at one end and the best SINGLE agent (verdinexor, 0.2700/day) at the other, so it prices no
combination at all. The flux model used throughout reports 072-082 sums the same designed
program Bliss-independently and gets 0.6653/day at ``momp_retention = 0.50``, **2.464x the
sweep's top** (and 1.0651/day, 3.945x, at ``momp_retention = 1.00``). This report computed the
first figure as 0.7153/day and 2.649x; report 086 then corrected prednisolone to
``momp_dependent=True``, which lowers it. The inconsistency the report is about is unaffected.
One of the two is wrong about the same program, and neither figure should be adopted because it
gives the convenient answer. So this module prices the question at the doses the route's own
mechanism names, and reports what each combination buys.

Three findings, in increasing strength:

1. **At its own named dose L6's barrier side does not close.** The mechanism names a nitrosourea
   WITH prednisolone: 0.1500 + 0.1000 = **0.2500/day**, requiring ``phi >= bar/k = 0.3600``
   against a derived bracket of (0.19384, 0.99426). **79.24%** of the bracket meets it --
   PARAMETER_SENSITIVE, and close to report 068's independently computed 76.787%.
2. **Three arms retire the phi question entirely.** The whole derived bracket closes once
   systemic kill reaches ``bar/phi_lo`` = **0.4643/day**, and the minimal subsets of the nine
   priced arms that reach it have **three** members (15 of them do), e.g. verdinexor +
   rabacfosadine + nitrosourea at 0.5700/day. Above that threshold no penetration assumption is
   load-bearing at all.
3. **The barrier is already covered without the unpriced quantity.** Summing each arm's kill
   times its OWN priced CNS access -- which needs no ``phi`` derivation for the arms whose
   access is measured or structural -- the nine arms deliver **0.3333/day into the CNS, 3.70x
   the bar**. Dropping the two arms whose access depends on the unpriced ``phi`` (the
   nitrosourea and prednisolone) still leaves **0.2033/day, 2.26x the bar**, and restricting
   further to the chemo-resistance-independent carriers leaves **0.1763/day, 1.96x**.

So L6's barrier arithmetic is settled, and three of report 068's findings stop being
load-bearing on the verdict: the hardcoded ``phi = 0.40``, the point-artifact pivot, and the
structural defect that the derivation cannot price the glucocorticoid. None of them can change a
verdict that holds without ``phi`` at all.

**That does not close the route, and the reason is not arithmetic.** L6 is PARTIAL because n=2
censored case reports cannot establish a population closure, and because the arms carrying the
phi-independent 0.2033/day are precisely report 082's four carriers -- a trial-stage tandem
effector whose engraftment decays, an oncolytic measured intracranially in a different disease,
and a radiation bracket floor that rests on a ceiling. What changes is **which site is open**:
the barrier was the open site, and now the open site is the population evidence and the
deliverability of the arms that reach the compartment.

**Ledger effect: none.** L6 stays PARTIAL, with a narrower and better-named open site.
"""

from __future__ import annotations

import itertools

from canine_onc.escape.cns_kinetics import (
    BACKBONE_KILL_SWEEP,
    L6_PIVOT_PER_DAY,
    cns_penetration,
    required_penetration,
)
from canine_onc.escape.combination_closure_search import Arm
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY

__all__ = [
    "CNS_DELIVERED_PER_DAY",
    "MINIMAL_SUBSET_SIZE",
    "NAMED_MECHANISM_ARMS",
    "NAMED_MECHANISM_BRACKET_FRACTION",
    "NAMED_MECHANISM_PER_DAY",
    "PHI_DEPENDENT_ARMS",
    "PHI_RETIRING_KILL_PER_DAY",
    "cns_delivered_rate",
    "minimal_subsets_reaching",
    "named_mechanism_requirement",
    "the_barrier_is_settled_the_evidence_is_not",
    "the_two_modules_disagree_about_one_quantity",
]

#: The two agents L6's closing mechanism actually names.
NAMED_MECHANISM_ARMS: frozenset[str] = frozenset({"nitrosourea", "prednisolone"})

#: The arms whose CNS access rests on the unpriced ``phi`` derivation rather than on a measured
#: or structural access of their own. Dropping them is how finding 3 removes ``phi`` from the
#: verdict altogether.
PHI_DEPENDENT_ARMS: frozenset[str] = NAMED_MECHANISM_ARMS

#: Systemic kill of the named mechanism, and the share of the derived ``phi`` bracket it meets.
NAMED_MECHANISM_PER_DAY: float = 0.2500
NAMED_MECHANISM_BRACKET_FRACTION: float = 0.7924

#: Systemic kill above which the WHOLE derived bracket closes, so no penetration assumption is
#: load-bearing: ``bar / phi_lo``.
PHI_RETIRING_KILL_PER_DAY: float = 0.4643

#: Smallest number of the nine priced arms that reaches it.
MINIMAL_SUBSET_SIZE: int = 3

#: CNS-delivered rate (sum of kill x each arm's own priced access), by arm set.
CNS_DELIVERED_PER_DAY: dict[str, float] = {
    "all nine priced arms": 0.3333,
    "excluding the two phi-dependent arms": 0.2033,
    "chemo-resistance-independent carriers only": 0.1763,
}


def named_mechanism_requirement(arms: tuple[Arm, ...]) -> dict:
    """Price L6's requirement at the dose its own mechanism names, not at a sweep bound."""
    kill = sum(a.kill_per_day for a in arms if a.name in NAMED_MECHANISM_ARMS)
    if kill <= 0.0:
        raise ValueError("no arm of the named mechanism is present in this table")
    phi_lo, phi_hi = cns_penetration().phi_bracket
    needed = required_penetration(kill)
    if needed <= phi_lo:
        fraction = 1.0
    elif needed >= phi_hi:
        fraction = 0.0
    else:
        fraction = (phi_hi - needed) / (phi_hi - phi_lo)
    return {
        "arms": tuple(sorted(NAMED_MECHANISM_ARMS)),
        "systemic_kill_per_day": kill,
        "required_phi": needed,
        "derived_phi_bracket": (phi_lo, phi_hi),
        "fraction_of_bracket_meeting_it": fraction,
        "verdict": (
            "ROBUSTLY_CLOSED"
            if fraction >= 1.0
            else "ROBUSTLY_OPEN"
            if fraction <= 0.0
            else "PARAMETER_SENSITIVE"
        ),
        "at_its_own_named_dose_it_does_not_close": 0.0 < fraction < 1.0,
    }


def minimal_subsets_reaching(
    arms: tuple[Arm, ...],
    target_per_day: float,
    *,
    max_size: int = 5,
) -> dict:
    """Smallest arm subsets whose Bliss-independent systemic kill reaches ``target_per_day``.

    Summation matches ``escape_flux.state_kill_per_day``, which every result in reports 072-082
    uses, so this imports no new liberty -- but it does inherit that model's assumption that
    each arm is delivered at the full dose its own study used, which a real multi-agent protocol
    would dose-reduce. Report 082 made the same objection about duration; it applies to
    simultaneity too.
    """
    if target_per_day <= 0.0:
        raise ValueError("target must be positive")
    ordered = sorted(arms, key=lambda a: -a.kill_per_day)
    for size in range(1, max_size + 1):
        hits = [
            combo
            for combo in itertools.combinations(ordered, size)
            if sum(a.kill_per_day for a in combo) >= target_per_day
        ]
        if hits:
            return {
                "target_per_day": target_per_day,
                "minimal_size": size,
                "n_subsets_of_that_size": len(hits),
                "examples": tuple(
                    (
                        tuple(a.name for a in combo),
                        sum(a.kill_per_day for a in combo),
                    )
                    for combo in hits[:3]
                ),
            }
    return {
        "target_per_day": target_per_day,
        "minimal_size": None,
        "n_subsets_of_that_size": 0,
        "examples": (),
    }


def cns_delivered_rate(
    arms: tuple[Arm, ...],
    *,
    exclude: frozenset[str] = frozenset(),
    carriers_only: bool = False,
) -> dict:
    """Rate delivered INTO the CNS by each arm's own priced access, with no ``phi`` appeal.

    This is the strongest of the three findings because it does not use the penetration
    derivation at all: the tandem effector, the oncolytic and radiation each carry a CNS access
    of their own (1.00, 1.00, 1.00), two of them measured intracranially or physically
    unavoidable. Excluding the ``phi``-dependent arms shows the verdict does not rest on the
    quantity report 068 found unwired.
    """
    chosen = [
        a
        for a in arms
        if a.name not in exclude
        and a.cns_access > 0.0
        and (not carriers_only or not a.defeated_by_chemo_resistance)
    ]
    delivered = sum(a.kill_per_day * a.cns_access for a in chosen)
    return {
        "n_arms": len(chosen),
        "delivered_per_day": delivered,
        "bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "multiple_of_bar": delivered / LYMPHOMA_BAR_PER_DAY,
        "clears_the_bar": delivered > LYMPHOMA_BAR_PER_DAY,
        "by_arm": tuple(
            sorted(
                ((a.name, a.kill_per_day * a.cns_access) for a in chosen),
                key=lambda item: -item[1],
            )
        ),
        "uses_the_phi_derivation": bool({a.name for a in chosen} & PHI_DEPENDENT_ARMS),
    }


def the_two_modules_disagree_about_one_quantity(arms: tuple[Arm, ...]) -> dict:
    """``BACKBONE_KILL_SWEEP`` and the flux model price the designed program 3.95x apart."""
    from canine_onc.escape.escape_flux import state_kill_per_day

    naive = {
        "chemo_resistant": False,
        "antigen_negative": False,
        "quiescent": False,
        "adherent": False,
        "plastic": False,
    }
    flux = state_kill_per_day(arms, naive, in_cns=False, momp_retention=0.50)
    sweep_top = BACKBONE_KILL_SWEEP[1]
    return {
        "cns_kinetics_sweep": BACKBONE_KILL_SWEEP,
        "its_docstring_calls_it": "the designed program's systemic-kill sweep",
        "but_its_top_is": "the best SINGLE agent (verdinexor, 0.2700/day); it prices no combination",
        "flux_model_same_program_per_day": flux,
        "ratio": flux / sweep_top,
        "which_is_right": (
            "neither is adopted here. The sweep prices one agent where the mechanism names two, "
            "and the flux sum assumes nine simultaneous full doses that no protocol delivers. "
            "This module prices the mechanism's own dose instead, and reports what each added "
            "arm buys."
        ),
        "it_is_a_real_inconsistency": abs(flux / sweep_top - 1.0) > 1.0,
    }


def the_barrier_is_settled_the_evidence_is_not(arms: tuple[Arm, ...]) -> dict:
    """What the combination settles for L6, and what it leaves open."""
    named = named_mechanism_requirement(arms)
    retiring = minimal_subsets_reaching(arms, PHI_RETIRING_KILL_PER_DAY)
    without_phi = cns_delivered_rate(arms, exclude=PHI_DEPENDENT_ARMS)
    return {
        "threshold_bisected_per_day": L6_PIVOT_PER_DAY,
        "sweep_decades_closing": "0.079 of 0.477 -- the narrowest margin of any lymphoma route",
        "at_the_named_dose": named["verdict"],
        "arms_that_retire_phi": retiring["minimal_size"],
        "delivered_without_any_phi_dependent_arm": without_phi["delivered_per_day"],
        "multiple_of_bar_without_phi": without_phi["multiple_of_bar"],
        "report_068_findings_no_longer_load_bearing": (
            "the hardcoded phi = 0.40 (wiring defect)",
            "the single 0.225/day pivot (point artifact)",
            "the derivation cannot price the glucocorticoid (structural defect)",
        ),
        "why_they_stop_mattering": (
            "none of them can change a verdict that holds without phi at all: the arms with "
            "their own priced CNS access deliver 2.26x the bar on their own"
        ),
        "the_open_site_moves": {
            "was": "the barrier -- does anything reach the CNS at the bar?",
            "is_now": (
                "the population evidence (n=2 censored case reports) and the deliverability of "
                "the arms that reach the compartment, which are report 082's four carriers"
            ),
        },
        "ledger_effect": "none -- L6 stays PARTIAL, with a narrower open site",
        "why_not_closed": (
            "arithmetic was never L6's reason for being PARTIAL. The decision records n=2 case "
            "reports and real countervailing canine data; a combination that settles the "
            "barrier does not supply a population closure, and the arms carrying it are the "
            "ones report 082 showed cannot be sustained."
        ),
    }
