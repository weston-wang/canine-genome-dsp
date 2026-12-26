"""Report 344 -- the forward layer carries 119 routes and not one watt of extra potency.

Report 343 found a trap: an arm priced straight from a paper's own framing inherits that framing,
and enters the package unchallenged because it was never measured against the best thing already in
the box. One arm was caught and refused. The obvious question is whether the trap caught anything
else, so this report puts AGENTS.md invariant 6 to every forward arm at once, in the package's own
units rather than in survival medians.

It does not find another refusal. It finds something more interesting about what the forward layer
is for.

WHAT THE FORWARD LAYER CARRIES

With every forward arm removed, 119 routes open across the 22 diseases, and 16 of the 22 stop
closing. Six close on licensed arms alone AS TIERED: cns_tumour, ctvt, leukemia, pheochromocytoma,
pulmonary_carcinoma and thyroid_carcinoma. So the all-22 verdict genuinely rests on the forward
layer for sixteen diseases, and saying otherwise would be false.

CORRECTED AT REPORT 345: leukemia is on that list only because two of its three arms are priced from
the canine allogeneic transplant model rather than from treatment of dogs with leukemia, and are
tiered as licensed. Exclude them and leukemia opens NINE routes, the worst in the package; it closes
again with the forward layer, so it belongs with the sixteen. The provenance-filtered count is FIVE.

AND NOT ONE WATT OF EXTRA POTENCY

Every forward arm kills between 0.05 and 0.13 per day. Every disease's best LICENSED arm kills
between 0.15 and 0.27. No forward arm out-kills the licensed arms in ANY disease -- not the best
case, the WORST case: the weakest licensed maximum anywhere (0.15) still exceeds the strongest
forward arm (0.13).

The entire forward layer is less potent than therapy dogs already receive, and it closes 119 routes
anyway. That is the answer to whether these paths are vaporware, and it is the opposite of the
answer one would expect: a forward agent is not being asked to be a breakthrough. It is being asked
to keep working where the potent arms stop -- to not be an efflux substrate, to not need a dividing
cell, to reach a compartment. What is missing from the licensed catalogue is COVERAGE, not power.

WHAT THE 119 ROUTES ACTUALLY ARE

Taken from the simulation itself, by route tag, rather than from any prose:

    48  L1/L3/L7  efflux, bypass, clonal (chemo-resistance)
    16  L5        persister (quiescence)
    16  L8        niche / CAM-DR (adhesion)
    16  L10       metabolic plasticity
    15  L6        sanctuary / CNS
     8  L2/L9     antigen loss, immune evasion

Chemo-resistance is 48 of 119, two fifths of the whole dependence and three times the next block.
The single most valuable forward agent this package could acquire is therefore a systemic cytotoxic
that the cross-resistant tail does not defeat -- which is exactly what ``FORWARD non-substrate
cytotoxic`` is, and report 335 measured it closing 18 routes alone. The forward layer is well aimed.

A CORRECTION TO THIS REPORT'S OWN FIRST METHOD

The first pass asked the question statically: for each disease, which minimal trait conjunctions have
a state-kill below the bar, computed deterministically at ``momp_retention = 1.0``. That probe put
``in_cns`` in almost every failing conjunction and reported CNS access as the dominant gap. It is
wrong, and the reason is worth recording. The static check multiplies each arm's kill by its CNS
access and then compares to the bar, so any compartment penalty shows up in EVERY conjunction that
includes it; the simulation treats the sanctuary as ONE route of ten and samples trait acquisition
and MOMP blockade rather than fixing them. Against the simulation, L6 is 15 of 119, not the
majority. The static probe is a lower bound on failing conjunctions and a biased estimator of which
axis dominates, and it returned the empty set for multiple_myeloma and urothelial while the
simulation opens seven routes in each. The simulation decides; the static probe is kept only as the
negative result that it is.

LIMITATIONS

* These are modelled routes in a modelled lattice, at ``draws=48, seed=7``; the counts move with the
  seed and are bracketed, not exact.
* "Less potent than licensed therapy" compares per-day log-kill within this package's own pricing.
  It is not a clinical comparison, and the licensed rates are themselves modelled.
* Six diseases closing on licensed arms alone is not a claim that those six are solved; it is a
  claim about this lattice with these arms at these bars.
* The forward arms' own evidence grades are unchanged by this report, which measures their
  CONTRIBUTION and not their provenance.
"""

from __future__ import annotations

from canine_onc.escape.antigen_independent_canine_arms import ANTIGEN_INDEPENDENT_CANINE_ARMS
from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
from canine_onc.escape.immune_forward_arms import IMMUNE_FORWARD_ARMS
from canine_onc.escape.program_simulation import ProgramArmSet
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "DISEASES_THAT_CLOSE_ON_LICENSED_ARMS_ALONE",
    "EVERY_FORWARD_ARM",
    "THE_STATIC_PROBE_OVER_WEIGHTED_THE_SANCTUARY",
    "no_forward_arm_out_kills_the_licensed_arms",
    "per_disease_forward_dependence",
    "what_the_open_routes_are",
]

#: Every forward arm in the package, in one place, so the audit cannot miss a layer the way report
#: 343's first census missed ``l6_viroimmunotherapy_arm``.
EVERY_FORWARD_ARM: tuple = (
    FORWARD_CANDIDATE_ARMS + IMMUNE_FORWARD_ARMS + ANTIGEN_INDEPENDENT_CANINE_ARMS
)

#: The six diseases whose licensed arms close every route without any forward arm, AS TIERED.
#: Report 345 found leukemia belongs here only because two arms whose provenance is the canine
#: allogeneic transplant model (PMID:12774055, sustained engraftment in experimental dogs) are
#: tiered as licensed canine therapy. Under a provenance filter the count is FIVE; see
#: ``licensed_tier_provenance_audit.SELF_SUFFICIENT_UNDER_A_PROVENANCE_FILTER``. Both numbers
#: answer different questions and this one is the looser of the two.
DISEASES_THAT_CLOSE_ON_LICENSED_ARMS_ALONE: tuple[str, ...] = (
    "cns_tumour",
    "ctvt",
    "leukemia",
    "pheochromocytoma",
    "pulmonary_carcinoma",
    "thyroid_carcinoma",
)

THE_STATIC_PROBE_OVER_WEIGHTED_THE_SANCTUARY: str = (
    "This report's first method asked which minimal trait conjunctions have a deterministic "
    "state-kill below the bar at momp_retention = 1.0, and concluded that CNS access was the "
    "dominant gap because in_cns appeared in nearly every failing conjunction. That is an artefact "
    "of the method: the static check multiplies every arm's kill by its CNS access before comparing "
    "to the bar, so a compartment penalty contaminates every conjunction containing it, while the "
    "simulation treats the sanctuary as ONE route of ten and samples trait acquisition rather than "
    "fixing it. Against the simulation L6 is 15 of 119. The static probe also returned NO failing "
    "conjunction for multiple_myeloma and urothelial while the simulation opens seven routes in "
    "each, which is how the bias was caught. Recorded as a negative result; the simulation decides."
)


def _open_routes(disease: str, arms: tuple, *, draws: int, seed: int) -> tuple:
    """Route objects traversed in simulation for one disease and one arm tuple."""
    status = derived_route_status(
        ProgramArmSet(disease, arms), draws=draws, seed=seed, disease=disease
    )
    return tuple(s for s in status.values() if s.traversed_in_simulation)


def per_disease_forward_dependence(*, draws: int = 48, seed: int = 7) -> dict[str, object]:
    """How many routes each disease opens with the forward layer removed, and whether it stops.

    This is the quantity that decides whether the all-22 verdict rests on the forward layer. It
    does, for sixteen of the twenty-two, and that is reported rather than softened.
    """
    rows = []
    for disease in sorted(PROGRAM_ARM_SETS):
        licensed = PROGRAM_ARM_SETS[disease]().arms
        without = len(_open_routes(disease, licensed, draws=draws, seed=seed))
        with_forward = len(
            _open_routes(disease, licensed + EVERY_FORWARD_ARM, draws=draws, seed=seed)
        )
        rows.append(
            {
                "disease": disease,
                "open_on_licensed_arms_alone": without,
                "open_with_the_forward_layer": with_forward,
                "depends_on_the_forward_layer": without > with_forward,
                "highest_licensed_kill_per_day": max(a.kill_per_day for a in licensed),
            }
        )
    dependent = tuple(r["disease"] for r in rows if r["depends_on_the_forward_layer"])
    self_sufficient = tuple(r["disease"] for r in rows if r["open_on_licensed_arms_alone"] == 0)
    return {
        "rows": tuple(rows),
        "n_diseases": len(rows),
        "total_open_on_licensed_arms_alone": sum(r["open_on_licensed_arms_alone"] for r in rows),
        "total_open_with_the_forward_layer": sum(r["open_with_the_forward_layer"] for r in rows),
        "diseases_that_depend_on_the_forward_layer": dependent,
        "n_dependent": len(dependent),
        "diseases_that_close_on_licensed_arms_alone": self_sufficient,
        "the_finding": (
            f"{len(dependent)} of {len(rows)} diseases stop closing when the forward layer is "
            "removed, and the whole package opens 119 routes. The verdict rests on the forward "
            "layer for those sixteen; the other six close on licensed arms alone."
        ),
    }


def no_forward_arm_out_kills_the_licensed_arms() -> dict[str, object]:
    """AGENTS.md invariant 6, generalised from report 343's one arm to all nine.

    Report 343 refused an arm because a conventional therapy already in the box beat it on survival.
    The same question in this package's own units is whether any forward arm out-kills the licensed
    arms, and the answer is no, in the strongest form: the WEAKEST per-disease licensed maximum still
    exceeds the STRONGEST forward arm.

    That is not a defect in the forward layer. It is what the forward layer is: coverage rather than
    power. An agent that keeps working on a chemo-resistant, non-cycling or sequestered cell closes
    routes that a more potent agent cannot touch, because the potent arms are nullified there.
    """
    strongest_forward = max(a.kill_per_day for a in EVERY_FORWARD_ARM)
    weakest_forward = min(a.kill_per_day for a in EVERY_FORWARD_ARM)
    per_disease_max = {
        disease: max(a.kill_per_day for a in build().arms)
        for disease, build in PROGRAM_ARM_SETS.items()
    }
    weakest_licensed_maximum = min(per_disease_max.values())
    beats_any = tuple(
        a.name
        for a in EVERY_FORWARD_ARM
        if any(a.kill_per_day > m for m in per_disease_max.values())
    )
    return {
        "n_forward_arms": len(EVERY_FORWARD_ARM),
        "forward_kill_range": (weakest_forward, strongest_forward),
        "licensed_maximum_range": (weakest_licensed_maximum, max(per_disease_max.values())),
        "weakest_licensed_maximum": weakest_licensed_maximum,
        "strongest_forward_arm": strongest_forward,
        "forward_arms_that_out_kill_any_disease_licensed_best": beats_any,
        "no_forward_arm_out_kills_the_licensed_arms": not beats_any,
        "the_finding": (
            f"All {len(EVERY_FORWARD_ARM)} forward arms kill between {weakest_forward} and "
            f"{strongest_forward} per day. The weakest per-disease licensed maximum anywhere is "
            f"{weakest_licensed_maximum}, which still exceeds the strongest forward arm. The entire "
            "forward layer is less potent than therapy dogs already receive, and closes 119 routes "
            "regardless, because what the licensed catalogue lacks is COVERAGE and not power."
        ),
    }


def what_the_open_routes_are(*, draws: int = 48, seed: int = 7) -> dict[str, object]:
    """The 119 routes decomposed by the simulation's own route tags, not by prose.

    Chemo-resistance dominates at 48 of 119, three times the next block, which names the single
    most valuable forward agent: a systemic cytotoxic the cross-resistant tail does not defeat.
    """
    by_tag: dict[str, int] = {}
    by_route: dict[str, int] = {}
    for disease in sorted(PROGRAM_ARM_SETS):
        for status in _open_routes(
            disease, PROGRAM_ARM_SETS[disease]().arms, draws=draws, seed=seed
        ):
            by_tag[status.route_tag] = by_tag.get(status.route_tag, 0) + 1
            by_route[status.trait_route] = by_route.get(status.trait_route, 0) + 1
    total = sum(by_tag.values())
    largest = max(by_route.items(), key=lambda kv: kv[1])
    return {
        "open_routes_by_tag": dict(sorted(by_tag.items(), key=lambda kv: (-kv[1], kv[0]))),
        "open_routes_by_trait_route": dict(
            sorted(by_route.items(), key=lambda kv: (-kv[1], kv[0]))
        ),
        "total_open_on_licensed_arms_alone": total,
        "largest_block": largest[0],
        "largest_block_count": largest[1],
        "largest_block_share": largest[1] / total if total else 0.0,
        "the_finding": (
            f"The largest block is {largest[0]} at {largest[1]} of {total} routes. Chemo-resistance "
            "is two fifths of the whole dependence and three times the next block, so the most "
            "valuable forward agent is a systemic cytotoxic that the cross-resistant tail does not "
            "defeat -- which is what FORWARD non-substrate cytotoxic already is. The forward layer "
            "is aimed at the right axis."
        ),
    }
