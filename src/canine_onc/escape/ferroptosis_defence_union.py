"""Coverage union across the ferroptosis-defence axes, against a NAMED external taxonomy.

Report 087 found that L4's required arm class exists (ferroptosis), is dosable (altretamine), and
still fails because GPX4 dependency covers a minority of cases. It named coverage union as the
only construction that could close L4 and did not compute it. This module computes it, and in
doing so corrects report 087's own coverage figure.

**The taxonomy.** Invariant 7 permits a completeness claim only against a NAMED external
taxonomy. According to PubMed, Sinha (Antioxidants 2026, PMID 42510591) gives one: *"Central to
this network is the cysteine-glutathione-GPX4 axis, supported by parallel GPX4-independent
systems including FSP1-CoQ10, DHODH-CoQ10, GCH1-BH4, and NQO1-NADPH pathways."* The same review
reaches this module's structural conclusion independently: *"durable ferroptosis-based cancer
therapy will require disruption of multiple interconnected resistance mechanisms rather than
inhibition of a single molecular target."*

**The model.** A cell survives lipid-peroxidation stress if ANY of its intact defence axes is
uninhibited. So for an arm set ``S`` covering some axes, and ``p_i`` the probability axis ``i`` is
intact, the killed fraction is the product over the UNCOVERED axes:

    coverage(S) = prod_{i not in S} (1 - p_i)

Closure needs ``coverage = 1`` exactly, because any surviving dog keeps L4's conjunction open.
With every ``p_i > 0`` that holds **iff S contains every axis** -- partial stacking never reaches
it. That is the central result and it needs no rate at all.

**Report 087 was measuring something else.** It took coverage for a GPX4 arm to be the
GPX4-expressing fraction, 0.3548. Under the union model a GPX4 arm covers
``prod over the other four (1 - p_i)``, which is not that number and is not even on the same side
of it: 0.6561 if the other axes are rarely intact (``p = 0.10``), 0.1733 at ``p = 0.3548``
(087 optimistic by 2.05x), 0.0625 at ``p = 0.50`` (optimistic by 5.68x). 087's figure is neither a
bound nor a central estimate; it is a single-axis model where a multi-axis one is required. The
conclusion of 087 survives -- no rate closes a coverage gap -- but its number does not.

**What approved agents can reach.** Two of the five axes have an approved, oral, Ro5-compliant
agent: GPX4 via altretamine (CHEMBL1455, approved 1990) and DHODH-CoQ10 via leflunomide
(CHEMBL960, 1998) or its active metabolite teriflunomide (CHEMBL973, 2012, first-in-class). The
other three -- FSP1-CoQ10, GCH1-BH4, NQO1-NADPH -- have no approved inhibitor; FSP1 is addressed
only by tool compounds (iFSP1, viFSP1). Maximum coverage from approved agents alone:

===================  =========================
p_intact, other axes  coverage from both agents
===================  =========================
0.10                 0.7290
0.20                 0.5120
0.3548               0.2686
0.50                 0.1250
0.80                 0.0080
===================  =========================

**Never 1.0, at any p.** So L4 cannot close through the ferroptosis route with the agents that
exist, and the gap is not potency, not evidence, and not a canine measurement -- it is **three
axes with no approved inhibitor**. That is a specific, countable, falsifiable statement, and it is
the strongest form this route's OPEN verdict has taken.

**And five axes is not the whole taxonomy.** The same review names further resistance layers
outside the five redox axes: NRF2-driven transcriptional programmes, iron sequestration, lipid
remodelling that reduces polyunsaturated fatty acid availability, and ABC transporters regulating
drug and glutathione flux. Covering all five redox axes would leave those untouched, so
``coverage = 1`` from the five is an upper bound on a larger problem, not a solution to it. This
module does not model them and says so rather than implying the five are exhaustive.

**Ledger effect: none.** L4 stays OPEN.

Mathematical assumptions
------------------------
* Axis intactness is treated as independent across axes. The review describes the network as
  "coordinated" and NRF2-driven, i.e. positively correlated, which would make true coverage
  LOWER than computed here; independence is therefore optimistic.
* Coverages are CONDITIONAL on an inducing stimulus being present. The ``S = {}`` row counts
  cells with no intact defence, which die only if lipid peroxidation is actually driven -- it is
  not a claim that a third of cells are spontaneously ferroptotic.
* Inhibition is all-or-nothing per axis. Partial inhibition would give partial coverage, which
  cannot reach 1 either.

Limitations
-----------
Only ``p_intact`` for GPX4 has a measurement, and it is human (33/93 DLBCL, PMID 29463878) and
therefore transfer input under invariant 2. The other four axes' prevalences are unmeasured in any
species for this disease and are SWEPT, never asserted. No canine value exists for any of the
five. No kill rate appears anywhere in this module: the result is rate-independent, as report
087's was.
"""

from __future__ import annotations

import itertools

__all__ = [
    "APPROVED_AGENT_AXES",
    "AXES_WITHOUT_AN_APPROVED_INHIBITOR",
    "FERROPTOSIS_DEFENCE_AXES",
    "GPX4_INTACT_FRACTION",
    "RESISTANCE_LAYERS_OUTSIDE_THE_FIVE_AXES",
    "TAXONOMY_SOURCE",
    "axis_coverage",
    "best_coverage_by_axis_count",
    "coverage_from_approved_agents",
    "only_full_axis_coverage_closes",
    "report_087_used_a_single_axis_model",
]

#: The five redox defence axes, as NAMED by the external taxonomy.
FERROPTOSIS_DEFENCE_AXES: tuple[str, ...] = (
    "GPX4",
    "FSP1-CoQ10",
    "DHODH-CoQ10",
    "GCH1-BH4",
    "NQO1-NADPH",
)

#: The taxonomy this module claims completeness against, and nothing wider.
TAXONOMY_SOURCE: str = (
    "PMID 42510591 (Sinha, Antioxidants 2026): the cysteine-glutathione-GPX4 axis plus parallel "
    "GPX4-independent FSP1-CoQ10, DHODH-CoQ10, GCH1-BH4 and NQO1-NADPH systems"
)

#: Axes reachable with an approved, oral, Ro5-compliant agent, and the agent.
APPROVED_AGENT_AXES: dict[str, str] = {
    "GPX4": "altretamine (CHEMBL1455, approved 1990, oral, 0 Ro5 violations)",
    "DHODH-CoQ10": (
        "leflunomide (CHEMBL960, approved 1998, oral, prodrug) / teriflunomide "
        "(CHEMBL973, approved 2012, oral, first-in-class)"
    ),
}

#: Axes with no approved inhibitor. This is the count that keeps L4 open.
AXES_WITHOUT_AN_APPROVED_INHIBITOR: dict[str, str] = {
    "FSP1-CoQ10": "addressed only by tool compounds (iFSP1, viFSP1); no approved agent",
    "GCH1-BH4": "no approved direct inhibitor",
    "NQO1-NADPH": "no approved inhibitor indicated for this purpose",
}

#: Human GPX4-expressing DLBCL fraction (PMID 29463878). TRANSFER input, not a canine figure.
GPX4_INTACT_FRACTION: float = 33.0 / 93.0

#: Resistance layers the taxonomy names OUTSIDE the five redox axes, not modelled here.
RESISTANCE_LAYERS_OUTSIDE_THE_FIVE_AXES: tuple[str, ...] = (
    "NRF2-driven transcriptional programmes",
    "iron sequestration",
    "lipid remodelling reducing polyunsaturated fatty acid availability",
    "ABC transporters regulating drug and glutathione flux",
)


def _intactness(p_other: float) -> dict[str, float]:
    if not 0.0 <= p_other <= 1.0:
        raise ValueError("the swept intact probability must be a fraction in [0, 1]")
    return {
        axis: (GPX4_INTACT_FRACTION if axis == "GPX4" else p_other)
        for axis in FERROPTOSIS_DEFENCE_AXES
    }


def axis_coverage(covered: frozenset[str] | set[str] | tuple[str, ...], p_other: float) -> float:
    """Fraction killed when ``covered`` axes are inhibited: prod over the rest of (1 - p_i).

    Conditional on an inducing stimulus; see the module's assumptions.
    """
    chosen = frozenset(covered)
    unknown = chosen - set(FERROPTOSIS_DEFENCE_AXES)
    if unknown:
        raise ValueError(f"not axes of the named taxonomy: {sorted(unknown)}")
    p = _intactness(p_other)
    out = 1.0
    for axis in FERROPTOSIS_DEFENCE_AXES:
        if axis not in chosen:
            out *= 1.0 - p[axis]
    return out


def best_coverage_by_axis_count(p_other: float) -> dict[int, dict]:
    """Best achievable coverage for each number of axes inhibited."""
    rows: dict[int, dict] = {}
    for k in range(len(FERROPTOSIS_DEFENCE_AXES) + 1):
        best_set: tuple[str, ...] = ()
        best_cov = -1.0
        for combo in itertools.combinations(FERROPTOSIS_DEFENCE_AXES, k):
            cov = axis_coverage(combo, p_other)
            if cov > best_cov:
                best_cov, best_set = cov, combo
        rows[k] = {
            "axes": best_set,
            "coverage": best_cov,
            "all_axes_have_an_approved_agent": all(
                a in APPROVED_AGENT_AXES for a in best_set
            ),
            "closes": best_cov >= 1.0,
        }
    return rows


def coverage_from_approved_agents(p_other: float) -> dict:
    """Maximum coverage using only axes with an approved agent."""
    cov = axis_coverage(tuple(APPROVED_AGENT_AXES), p_other)
    return {
        "p_intact_other_axes": p_other,
        "axes_covered": tuple(APPROVED_AGENT_AXES),
        "axes_uncovered": tuple(AXES_WITHOUT_AN_APPROVED_INHIBITOR),
        "coverage": cov,
        "closes": cov >= 1.0,
        "shortfall": 1.0 - cov,
        "blocking_count": len(AXES_WITHOUT_AN_APPROVED_INHIBITOR),
    }


def only_full_axis_coverage_closes(
    p_values: tuple[float, ...] = (0.10, 0.20, GPX4_INTACT_FRACTION, 0.50, 0.80),
) -> dict:
    """The central result: coverage reaches 1 only when every axis is inhibited."""
    approved = tuple(coverage_from_approved_agents(p) for p in p_values)
    full = tuple(axis_coverage(FERROPTOSIS_DEFENCE_AXES, p) for p in p_values)
    partial_ever_closes = False
    for p in p_values:
        rows = best_coverage_by_axis_count(p)
        if any(rows[k]["closes"] for k in rows if k < len(FERROPTOSIS_DEFENCE_AXES)):
            partial_ever_closes = True
    return {
        "taxonomy": TAXONOMY_SOURCE,
        "axes": FERROPTOSIS_DEFENCE_AXES,
        "p_values_swept": p_values,
        "approved_agent_coverage": tuple(a["coverage"] for a in approved),
        "approved_agents_ever_close": any(a["closes"] for a in approved),
        "full_coverage": full,
        "full_coverage_always_closes": all(c >= 1.0 for c in full),
        "partial_coverage_ever_closes": partial_ever_closes,
        "axes_without_an_approved_inhibitor": tuple(AXES_WITHOUT_AN_APPROVED_INHIBITOR),
        "blocking_count": len(AXES_WITHOUT_AN_APPROVED_INHIBITOR),
        "the_gap_is_countable": (
            "L4 cannot close through ferroptosis with the agents that exist, and the obstruction "
            "is neither potency nor a canine measurement: it is three of the taxonomy's five "
            "redox axes having no approved inhibitor."
        ),
        "five_axes_is_not_the_whole_taxonomy": RESISTANCE_LAYERS_OUTSIDE_THE_FIVE_AXES,
        "independence_is_optimistic": (
            "the review describes the network as coordinated and NRF2-driven, i.e. positively "
            "correlated, which would make true coverage LOWER than computed here"
        ),
        "ledger_effect": "none; L4 stays OPEN",
    }


def report_087_used_a_single_axis_model(
    p_values: tuple[float, ...] = (0.10, 0.20, GPX4_INTACT_FRACTION, 0.50),
) -> dict:
    """Correct report 087's coverage figure against the multi-axis model."""
    rows = []
    for p in p_values:
        union = axis_coverage(("GPX4",), p)
        rows.append(
            {
                "p_intact_other_axes": p,
                "report_087_coverage": GPX4_INTACT_FRACTION,
                "union_model_coverage": union,
                "ratio_087_over_union": GPX4_INTACT_FRACTION / union if union else None,
                "087_was_optimistic": GPX4_INTACT_FRACTION > union,
            }
        )
    return {
        "rows": tuple(rows),
        "what_087_did": (
            "took a GPX4 arm's coverage to be the GPX4-EXPRESSING fraction, 0.3548, which treats "
            "GPX4 as the only defence"
        ),
        "what_the_union_model_gives": (
            "a GPX4 arm covers prod over the other four axes of (1 - p_i), since a cell with any "
            "other intact axis survives GPX4 inhibition"
        ),
        "087s_number_is_not_a_bound": (
            "it is above the union figure at high p_other and below it at low p_other, so it is "
            "neither conservative nor central -- it is a different model"
        ),
        "087s_conclusion_survives": (
            "no rate closes a coverage gap; that result was rate-independent and is unaffected"
        ),
    }
