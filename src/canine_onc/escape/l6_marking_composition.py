"""Two deliverable marking nodes compose to a sufficient fraction, in the stratum radiation reaches.

Reports 188 to 191 priced marking arms one at a time. The directive this programme serves asks
for **combinations**, and the composition had never been computed. This module computes it, and
finds the answer turns on a stratum rather than on a number.

The two nodes that survive the delivery test
--------------------------------------------
Report 188 identified three mechanistically distinct routes to a surface eat-me signal. Two are
field-delivered and so pass horn 1's own reach test for a nerve trunk:

* **eIF2alpha / calreticulin**, driven by radiation. Report 137 established that the published
  ecto-calreticulin statistic yields a **floor** on the marked fraction, not a ceiling, and that
  the floor *rises* with overlap: 0.5013 at clean separation, 0.6276 at a marked-population
  spread of 1.8, 0.7614 at 3.5. A censored estimator read correctly is informative in the
  closing direction.
* **Ca2+ / TMEM16F scrambling**, driven by 33 kHz ultrasound. Report 190 found its achievable
  fraction is measured, not unmeasured, and caps at **0.24** for any agent deliverable in situ.

The third node, CD47 engagement, needs an antibody across a blood-nerve barrier that
``l6_diseased_nerve_permeability`` found intact on the canine evidence, so it is excluded here.

Composing them
--------------
Report 188's finding was that the ultrasound route bypasses eIF2alpha while the radiation route
requires it. That is mechanistic independence of the *pathways*; it is not independence of which
*cells* get marked, and ``l6_target_marking_term`` already warns that treating marking as
independent is an **upper bound on completeness**. So the composition is reported as an interval
rather than a point:

* worst correlation -- the cells one node marks are a subset of the other's -- gives
  ``max(p1, p2)``, and the second node contributes nothing;
* independence gives ``1 - (1 - p1) * (1 - p2)``.

At clean separation that interval is 0.5013 to 0.6210; at a spread of 1.8 it is 0.6276 to 0.7170.
Against report 191's rescoped requirements the independent composition clears the ceiling-rate
corner at **both** ends of the declared seeding range, and the binding floor-rate corner at the
optimistic end once overlap reaches a spread of 1.8. **This is the first composition in this
sequence to clear any corner at the binding rate.**

Why it still does not close the route
-------------------------------------
Radiation is field-delivered, and a field is **focal**. ``l6_target_marking_term`` already owns
the relevant canine inventory: ``FIELD_ENCLOSABLE_CANINE_REPORTS = 1``. Of four canine
neurolymphomatosis reports, exactly one describes involvement a single radiation field could
enclose (PMID 21900543, femoral nerve alone). The other three do not -- spinal nerve roots and
ganglia (PMID 40702997), radial nerves with caudal brachial plexus and C8 spinal nerve
(PMID 24419974), and "peripheral nerve bundles infiltrated in various organs" (PMID 30129396).

So the composition splits by stratum:

* in the **field-enclosable** stratum both nodes apply, and the composition clears;
* in the **non-enclosable** stratum radiation does not reach, ``p1`` falls to zero, and the
  composition collapses to the ultrasound node alone at 0.24 -- which report 190 refuted at
  every corner.

Report 120's rule decides between them: **the least accessible sub-population sets the
requirement**, and splitting a cell cannot close a route. The non-enclosable stratum binds. On a
uniform prior its posterior share is Beta(4, 2) with a mean of 0.667 and a 95th percentile of
0.924.

This is a named structural reason for L6's standing PARTIAL status, and it is not a missing
measurement: **the one node that marks enough is focal, and the disease is characteristically
not.** Report 126's corollary predicted exactly this -- that the residue is extravascular and
non-focal -- and the composition is where that prediction bites.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_marking_identifiability import overlap_raises_the_floor
from canine_onc.escape.l6_marking_independence import _resident_rate_bracket
from canine_onc.escape.l6_measured_marking_fraction import measured_marking_fractions
from canine_onc.escape.l6_sanctuary_burden_scope import (
    declared_seeding_range,
    requirement_at_share,
)
from canine_onc.escape.l6_site_resolution import CANINE_NEUROLYMPHOMATOSIS_REPORTS
from canine_onc.escape.l6_target_marking_term import FIELD_ENCLOSABLE_CANINE_REPORTS
from canine_onc.escape.robustness import sweep

__all__ = [
    "ComposedFraction",
    "composed_marked_fraction",
    "composition_table",
    "decide_marking_composition",
    "enclosable_fraction_posterior",
    "marking_composition_claim",
    "monte_carlo_the_composition",
    "the_binding_stratum_has_no_radiation_field",
    "the_composition_clears_where_the_disease_is_focal",
    "what_the_marking_composition_does_not_establish",
]


@dataclass(frozen=True)
class ComposedFraction:
    """The marked fraction two nodes reach together, as an interval over their correlation."""

    radiation_floor: float
    ultrasound_fraction: float
    marked_spread: float
    worst_correlation: float
    independent: float

    def __post_init__(self) -> None:
        for value in (self.radiation_floor, self.ultrasound_fraction):
            if not 0.0 <= value <= 1.0:
                raise ValueError("a marked fraction must lie in [0, 1]")
        if self.marked_spread < 1.0:
            raise ValueError("a geometric spread is at least one")
        if self.worst_correlation > self.independent:
            raise ValueError("independence cannot mark fewer cells than worst-case correlation")

    @property
    def the_second_node_adds_nothing_at_worst_correlation(self) -> bool:
        """Under full subsumption the composition is just the larger node."""
        return math.isclose(
            self.worst_correlation, max(self.radiation_floor, self.ultrasound_fraction)
        )


def composed_marked_fraction(first: float, second: float) -> tuple[float, float]:
    """``(worst correlation, independent)`` marked fraction for two nodes.

    Worst correlation means one node's marked cells are a subset of the other's, so the
    composition is ``max``. Independence multiplies the unmarked fractions. Any real
    correlation lies between, and the interval is reported rather than a point because
    ``l6_target_marking_term`` establishes independence as an upper bound on completeness.
    """
    for value in (first, second):
        if not 0.0 <= value <= 1.0:
            raise ValueError("a marked fraction must lie in [0, 1]")
    return (max(first, second), 1.0 - (1.0 - first) * (1.0 - second))


def _deliverable_ultrasound_fraction() -> float:
    """Report 190's highest in-situ deliverable fraction: no transfection credited."""
    return max(m.marked_fraction for m in measured_marking_fractions() if m.is_deliverable_in_situ)


def composition_table() -> tuple[ComposedFraction, ...]:
    """The composition across report 137's overlap grid. No value is interpolated."""
    ultrasound = _deliverable_ultrasound_fraction()
    rows = []
    for row in overlap_raises_the_floor()["rows"]:
        floor = float(row["implied_fraction"])
        spread = float(row["marked_spread"])
        worst, independent = composed_marked_fraction(floor, ultrasound)
        rows.append(
            ComposedFraction(
                radiation_floor=floor,
                ultrasound_fraction=ultrasound,
                marked_spread=spread,
                worst_correlation=round(worst, 4),
                independent=round(independent, 4),
            )
        )
    return tuple(rows)


def _requirements() -> dict[str, float]:
    """Report 191's rescoped requirements at the four corners that matter."""
    floor_rate, ceiling_rate = _resident_rate_bracket()
    low, high = declared_seeding_range()
    return {
        "floor_rate_pessimistic_share": requirement_at_share(
            high, floor_rate
        ).required_marked_fraction,
        "floor_rate_optimistic_share": requirement_at_share(
            low, floor_rate
        ).required_marked_fraction,
        "ceiling_rate_pessimistic_share": requirement_at_share(
            high, ceiling_rate
        ).required_marked_fraction,
        "ceiling_rate_optimistic_share": requirement_at_share(
            low, ceiling_rate
        ).required_marked_fraction,
    }


def the_composition_clears_where_the_disease_is_focal() -> dict[str, object]:
    """Which corners the composition meets, in the stratum a radiation field encloses."""
    requirements = _requirements()
    table = composition_table()
    cleared_independent = {
        row.marked_spread: tuple(
            name for name, need in requirements.items() if row.independent >= need
        )
        for row in table
    }
    cleared_worst = {
        row.marked_spread: tuple(
            name for name, need in requirements.items() if row.worst_correlation >= need
        )
        for row in table
    }
    binding_name = "floor_rate_pessimistic_share"
    return {
        "requirements": requirements,
        "ultrasound_node_alone": _deliverable_ultrasound_fraction(),
        "radiation_floor_range": (table[0].radiation_floor, table[-1].radiation_floor),
        "composition_range_independent": (table[0].independent, table[-1].independent),
        "composition_range_worst_correlation": (
            table[0].worst_correlation,
            table[-1].worst_correlation,
        ),
        "corners_cleared_under_independence": cleared_independent,
        "corners_cleared_under_worst_correlation": cleared_worst,
        "the_binding_corner": binding_name,
        "binding_corner_cleared_under_independence_at_spreads": tuple(
            spread for spread, names in cleared_independent.items() if binding_name in names
        ),
        "binding_corner_cleared_under_worst_correlation_at_spreads": tuple(
            spread for spread, names in cleared_worst.items() if binding_name in names
        ),
        "first_composition_to_clear_a_floor_rate_corner": any(
            any(name.startswith("floor_rate") for name in names)
            for names in cleared_independent.values()
        ),
        "the_ultrasound_node_alone_clears": tuple(
            name
            for name, need in requirements.items()
            if _deliverable_ultrasound_fraction() >= need
        ),
    }


def enclosable_fraction_posterior() -> dict[str, object]:
    """Beta posterior on the share of canine cases a single radiation field could enclose."""
    successes = FIELD_ENCLOSABLE_CANINE_REPORTS
    total = CANINE_NEUROLYMPHOMATOSIS_REPORTS
    alpha = successes + 1
    beta_param = total - successes + 1

    def _cdf(x: float) -> float:
        n = alpha + beta_param - 1
        return sum(
            math.comb(n, j) * x**j * (1.0 - x) ** (n - j) for j in range(alpha, n + 1)
        )

    def _quantile(probability: float) -> float:
        low, high = 0.0, 1.0
        for _ in range(200):
            mid = (low + high) / 2.0
            if _cdf(mid) < probability:
                low = mid
            else:
                high = mid
        return round((low + high) / 2.0, 4)

    return {
        "canine_reports": total,
        "field_enclosable": successes,
        "prior": "uniform",
        "posterior": f"Beta({alpha}, {beta_param})",
        "enclosable_share_mean": round(alpha / (alpha + beta_param), 4),
        "enclosable_share_p05": _quantile(0.05),
        "enclosable_share_p50": _quantile(0.50),
        "enclosable_share_p95": _quantile(0.95),
        "non_enclosable_share_mean": round(beta_param / (alpha + beta_param), 4),
        "non_enclosable_share_p95": round(1.0 - _quantile(0.05), 4),
        "which_stratum_binds": "non-enclosable",
        "why": (
            "report 120: the least accessible sub-population sets the requirement, and "
            "splitting a cell cannot close a route"
        ),
    }


def the_binding_stratum_has_no_radiation_field() -> dict[str, object]:
    """In the stratum that binds, the composition collapses to the refuted node."""
    ultrasound = _deliverable_ultrasound_fraction()
    requirements = _requirements()
    _worst, independent = composed_marked_fraction(0.0, ultrasound)
    return {
        "radiation_floor_in_this_stratum": 0.0,
        "why": (
            "radiation reach is a field and a field is focal; three of four canine "
            "neurolymphomatosis reports describe involvement no single field encloses"
        ),
        "non_enclosable_reports": (
            "PMID 40702997 (spinal nerve roots and ganglia); PMID 24419974 (radial nerves, "
            "caudal brachial plexus, C8 spinal nerve); PMID 30129396 (peripheral nerve bundles "
            "infiltrated in various organs)"
        ),
        "enclosable_report": "PMID 21900543 (femoral nerve alone)",
        "composition_collapses_to": round(independent, 4),
        "collapses_to_the_single_node": math.isclose(independent, ultrasound),
        "corners_cleared_in_this_stratum": tuple(
            name for name, need in requirements.items() if independent >= need
        ),
        "report_190_already_refuted_this": True,
        "report_126_predicted_it": (
            "L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM predicted the residue is extravascular and "
            "non-focal; the composition is where that prediction bites"
        ),
        "the_ultrasound_field_is_also_bounded": (
            "a 33 kHz field is diffuse relative to a radiation field but still requires "
            "acoustic access to the trunk, and no study retrieved demonstrates reach to a "
            "nerve trunk in any species; assigning it unbounded reach would be unearned"
        ),
    }


def monte_carlo_the_composition() -> dict[str, object]:
    """Sweep the seeding share for each stratum and correlation assumption."""
    low, high = declared_seeding_range()
    floor_rate, ceiling_rate = _resident_rate_bracket()
    table = composition_table()
    achieved = {
        "enclosable_independent_clean_separation": table[0].independent,
        "enclosable_worst_correlation_clean_separation": table[0].worst_correlation,
        "enclosable_independent_spread_1_8": table[2].independent,
        "enclosable_worst_correlation_spread_1_8": table[2].worst_correlation,
        "non_enclosable_any_correlation": _deliverable_ultrasound_fraction(),
    }
    corners: dict[str, object] = {}
    for rate_name, rate in (("floor_rate", floor_rate), ("ceiling_rate", ceiling_rate)):
        for label, value in achieved.items():
            result = sweep(
                "cns_seeding_fraction",
                low,
                high,
                lambda share, _r=rate, _v=value: (
                    _v >= requirement_at_share(share, _r).required_marked_fraction
                ),
            )
            corners[f"{rate_name}__{label}"] = {
                "achieved_fraction": round(value, 4),
                "closed_fraction": round(result.closed_fraction, 4),
                "verdict": result.verdict.name,
            }
    return {
        "declared_range_swept": (low, high),
        "scale": "log-uniform, endpoints included",
        "n_samples_per_corner": 2002,
        **corners,
        "the_binding_corner": "floor_rate__non_enclosable_any_correlation",
        "binding_corner_verdict": corners["floor_rate__non_enclosable_any_correlation"][
            "verdict"
        ],
        "any_corner_robustly_closed": any(
            corner["closed_fraction"] == 1.0  # type: ignore[index]
            for corner in corners.values()
        ),
    }


def decide_marking_composition() -> dict[str, object]:
    """Decide the composition. The route does not move."""
    clears = the_composition_clears_where_the_disease_is_focal()
    stratum = the_binding_stratum_has_no_radiation_field()
    posterior = enclosable_fraction_posterior()
    monte = monte_carlo_the_composition()
    return {
        "route": "L6",
        "subcompartment": "peripheral nerve (neurolymphomatosis), the binding one",
        "what_was_composed": (
            "the two of report 188's three marking nodes that are field-delivered: radiation "
            "via eIF2alpha/calreticulin, and 33 kHz ultrasound via Ca2+/TMEM16F"
        ),
        "third_node_excluded": (
            "CD47 engagement needs an antibody across a blood-nerve barrier that "
            "l6_diseased_nerve_permeability found intact on the canine evidence"
        ),
        "radiation_node_is_a_floor_not_a_ceiling": True,
        "radiation_floor_range": clears["radiation_floor_range"],
        "ultrasound_node_measured": clears["ultrasound_node_alone"],
        "composition_range_independent": clears["composition_range_independent"],
        "composition_range_worst_correlation": clears["composition_range_worst_correlation"],
        "first_composition_to_clear_a_floor_rate_corner": clears[
            "first_composition_to_clear_a_floor_rate_corner"
        ],
        "enclosable_stratum": {
            "share_mean": posterior["enclosable_share_mean"],
            "share_p05": posterior["enclosable_share_p05"],
            "share_p95": posterior["enclosable_share_p95"],
            "corners_cleared_under_independence": clears["corners_cleared_under_independence"],
        },
        "non_enclosable_stratum": {
            "share_mean": posterior["non_enclosable_share_mean"],
            "share_p95": posterior["non_enclosable_share_p95"],
            "composition_collapses_to": stratum["composition_collapses_to"],
            "corners_cleared": stratum["corners_cleared_in_this_stratum"],
        },
        "which_stratum_binds": posterior["which_stratum_binds"],
        "binding_corner_verdict": monte["binding_corner_verdict"],
        "any_corner_robustly_closed": monte["any_corner_robustly_closed"],
        "canine_evidence_for_the_composition": 0,
        "status": "SUFFICIENT IN THE FOCAL STRATUM, REFUTED IN THE STRATUM THAT BINDS",
        "route_status": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "the composition, computed for the first time in this sequence. Read as report 137 "
            "established -- a floor, not a ceiling -- the radiation node supplies 0.5013 to "
            "0.7614 depending on overlap, and composing it with report 190's measured 0.24 "
            "gives 0.6210 to 0.8187 under independence. Against report 191's rescoped "
            "requirements that clears the ceiling-rate corner at both ends of the declared "
            "seeding range, and the binding floor-rate corner at the optimistic end once "
            "overlap reaches a spread of 1.8. No previous arm or composition in this sequence "
            "cleared any floor-rate corner."
        ),
        "what_did_not_move": (
            "the route, for a structural reason rather than a numerical one. Radiation reach is "
            "a field and a field is focal: of four canine neurolymphomatosis reports exactly "
            "one describes involvement a single field could enclose. In the other three the "
            "radiation node contributes nothing and the composition collapses to the ultrasound "
            "node alone at 0.24, which report 190 refuted at every corner. Report 120's "
            "least-accessible rule makes that stratum binding, and its posterior share is 0.667 "
            "on a uniform prior with a 95th percentile of 0.924."
        ),
        "what_would_change_it": (
            "a marking node with non-focal reach to a nerve trunk, or canine evidence that "
            "neurolymphomatosis is more often field-enclosable than one report in four. The "
            "second is an inventory question a larger canine series could settle; the first is "
            "the same unmet requirement reports 126 and 142 named."
        ),
    }


def what_the_marking_composition_does_not_establish() -> tuple[str, ...]:
    """The limits. A composition that clears a corner is not a closure."""
    return (
        (
            "Independence across nodes is an UPPER bound on completeness, as "
            "l6_target_marking_term already states for independence across fractions. "
            "Correlated resistance -- cells both radioresistant and mechanically shielded -- "
            "would push the composition toward max(p1, p2), where the second node adds nothing. "
            "Both ends are reported; neither is measured."
        ),
        (
            "The radiation floor is derived from a human carcinoma ecto-calreticulin statistic "
            "(PMID 31807524). No canine measurement of ecto-calreticulin exists in any lineage."
        ),
        (
            "The floor depends on a marked-population geometric spread the source study does "
            "not report. Whether the composition clears the binding corner turns on that "
            "unreported spread, which is report 137's finding restated, not resolved."
        ),
        (
            "The ultrasound fraction is human breast carcinoma and melanoma in vitro, with no "
            "lymphoma line and no canine data."
        ),
        (
            "The field-enclosable count is 1 of 4 case reports, not a cohort. The Beta posterior "
            "quantifies that ignorance; it does not reduce it, and case reports are a biased "
            "sample of presentations."
        ),
        (
            "No radiation dose to a nerve trunk is priced here. Whether the enclosable stratum "
            "could receive a marking course within peripheral-nerve tolerance is a separate "
            "question this module does not answer, and the composition assumes it away."
        ),
        (
            "The 33 kHz field's reach to a nerve trunk is not demonstrated in any species. It "
            "is treated as reaching the compartment in the enclosable stratum only because the "
            "radiation field defines that stratum; it is not independently established."
        ),
        (
            "The route does not move: route_moved False, route_status PARTIAL, programme "
            "verdict NOT DURABLE. A composition sufficient in a minority stratum is not a "
            "closure, and invariant 7 forbids promoting it to one."
        ),
    )


def marking_composition_claim() -> Claim:
    """The graded claim. Load-bearing: it is the first composition to clear a binding-rate corner."""
    decision = decide_marking_composition()
    return Claim(
        name="l6_marking_composition_is_sufficient_only_in_the_focal_stratum",
        statement=(
            "Composing the two field-delivered marking nodes -- radiation's calreticulin floor "
            f"of {decision['radiation_floor_range']} and ultrasound's measured "
            f"{decision['ultrasound_node_measured']} -- gives "
            f"{decision['composition_range_independent']} under independence, which clears "
            "report 191's ceiling-rate requirement at both ends of the declared seeding range "
            "and the binding floor-rate corner at the optimistic end. It does not close L6: "
            "radiation's reach is focal and three of four canine neurolymphomatosis reports "
            "describe involvement no single field encloses, so in the stratum report 120 makes "
            "binding the composition collapses to the refuted single node."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 31807524; PMID 34589605; PMID 21900543; PMID 40702997; PMID 24419974; PMID 30129396",
            note=(
                "Transferred from human carcinoma and human tumour cell lines in vitro to "
                "canine peripheral nerve, with the stratum split taken from the canine case "
                "inventory l6_site_resolution owns. Clears corners in a minority stratum; "
                "closes nothing."
            ),
            transfer_direction=(
                "human carcinoma and human tumour cell lines in vitro to canine peripheral "
                "nerve in vivo"
            ),
            scope="stratum",
            scope_fraction=0.3333,
            scope_basis=(
                "the posterior mean share of canine neurolymphomatosis reports describing "
                "involvement a single radiation field could enclose, 1 of 4 on a uniform prior"
            ),
            stipulated_inputs=(),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "peripheral_nerve", "composition", "report_192"),
    )
