"""L6: the mixed-enhancement continuum report 169 left as a bracket, priced.

Report 255. Report 169 priced three attributions of the trained phagocytic enhancement -- myosin
(conversion ratio 0.16-0.25), scaffold (ratio 1 exactly) and basal (ratio 2-3) -- and its limit 4
conceded they are not exhaustive:

    "A trained enhancement that raises both stages in some ratio gives a [ratio] between the branches
    at a position set by the split, and nothing retrieved excludes a mixed enhancement. The three
    priced here bracket that family rather than enumerating it."

This report enumerates the family. Let ``p`` be the fraction of the trained capacity increase that
lands on the myosin-execution component, with ``1 - p`` on the basal actin component. The conversion
ratio on the governing MGMT-proficient stratum is then, for each CD47-blockade fold ``f`` in report
169's bracket,

    ratio(p) = [p*m_req(f) + (1-p)*(1-m_req(f))] / [p*m_meas(f) + (1-p)*(1-m_meas(f))]

where ``m_req`` and ``m_meas`` are the braked (required-axis) and unbraked (measured-axis) myosin
shares report 169 measures. This single expression **reproduces all three branches as points**:
``p = 1`` gives the myosin branch exactly, ``p = 0`` the basal branch exactly, and ``p = 0.5`` gives
ratio 1 on every fold -- the scaffold branch -- because ``0.5*x + 0.5*(1-x) = 0.5`` cancels. The
three branches are not three hypotheses; they are three points on one line.

**What the continuum shows.** The conversion ratio falls monotonically with ``p`` (more weight on the
brake-suppressed myosin component lowers the ratio). For each governing row there is a split
threshold ``p*`` below which the worst-case ratio clears the row:

===========================  ============  =======
governing induction (days)   requirement   p*
===========================  ============  =======
0.25                         0.6144        0.7096
0.5                          0.6800        0.6685
1.0                          0.8308        0.5831
2.0                          1.1439        0.4221
3.0                          1.4599        0.2584
===========================  ============  =======

The three fast rows report 250's realised induction lands on (<= 1.0 d) clear for any split up to
``p ~ 0.58-0.71`` -- a majority of the split range. **But report 169's measured titration balance
places the split myosin-heavy.** Two independent convertibility titrations load the myosin component
(NMM IIA abundance; blebbistatin ATPase) and none loads the actin component, so the evidence-weighted
split sits near ``p = 1`` -- above every fast-row ``p*`` -- in the FAILING region. That is the same
conclusion report 169 reached, now quantified against the whole family rather than three points: the
continuum clears for most of the split range, and the measured weighting is not in that range.

**This closes nothing.** It prices report 169's limit-4 family, confirms the three branches are one
continuum, and shows exactly how much of the split range clears each governing row and where the
measured weighting lands. The route does not move; L6 stays PARTIAL and the programme NOT DURABLE. No
clearance value is set.

Credit: the shares, folds and branch definitions are report 169's and report 165/166's
(:mod:`l6_axis_share_identity`, :mod:`l6_brake_relief_ceiling`, PMID 18332220); the required fractions
are report 165's (:mod:`l6_opsonin_axis_transfer`); the titration weighting is report 169's
(:mod:`l6_attribution_by_saturation`, PMID 34740960). Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_axis_share_identity import (
    CD47_BLOCKADE_FOLD_BRACKET,
    sigma_basal_branch,
    sigma_myosin_branch,
    suppression_readings,
)
from canine_onc.escape.l6_brake_relief_ceiling import myosin_share_at_relief
from canine_onc.escape.l6_opsonin_axis_transfer import shared_fraction_grid
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "THE_CONTINUUM_REPRODUCES_THE_THREE_BRANCHES",
    "THE_MEASURED_WEIGHTING_LANDS_IN_THE_FAILING_REGION",
    "THE_SPLIT_PARAMETERISES_THE_ENHANCEMENT",
    "SplitOutcome",
    "conversion_ratio_at_split",
    "decide_the_split_continuum",
    "split_continuum_claim",
    "the_clearing_threshold_per_row",
    "the_continuum_reproduces_the_three_branches",
    "the_split_parameter_meaning",
    "what_this_pricing_does_not_establish",
    "where_the_measured_weighting_lands",
]


THE_SPLIT_PARAMETERISES_THE_ENHANCEMENT: str = (
    "Let p be the fraction of the trained capacity increase that lands on the myosin-execution "
    "component and 1-p on the basal actin component. p = 1 is report 169's myosin branch, p = 0 its "
    "basal branch, and p = 0.5 its scaffold branch (conversion ratio 1 on every fold). The three "
    "branches are three points on one continuum, not three independent hypotheses."
)

THE_CONTINUUM_REPRODUCES_THE_THREE_BRANCHES: str = (
    "The one expression ratio(p) reproduces all three branches exactly: p = 1 gives the myosin branch "
    "(0.16-0.25), p = 0 the basal branch (2-3), and p = 0.5 gives 1 on every fold because the mix "
    "cancels. Pricing the continuum therefore prices report 169's limit-4 family without adding any "
    "new measurement."
)

THE_MEASURED_WEIGHTING_LANDS_IN_THE_FAILING_REGION: str = (
    "The three fast governing rows clear for any split up to p ~ 0.58-0.71, a majority of the range. "
    "But report 169's measured titration balance loads the myosin component (two convertibility "
    "titrations) and not the actin component (zero), placing the evidence-weighted split near p = 1, "
    "above every fast-row p* and in the failing region. The continuum clears for most of the split "
    "range; the measured weighting is not in that range, which is why the conservative reading fails."
)


def _governing_total() -> float:
    """The suppression factor of the governing reading (brake intact), read live."""
    return next(r for r in suppression_readings() if r.governs).suppression_factor


def conversion_ratio_at_split(myosin_split: float) -> tuple[float, float]:
    """The (worst, best) conversion ratio on the governing stratum at split p, over the fold bracket.

    p is the fraction of the capacity increase on the myosin component; 1-p on the basal component.
    """
    if not 0.0 <= myosin_split <= 1.0:
        raise ValueError("the split is a fraction in [0, 1]")
    total = _governing_total()
    ratios: list[float] = []
    for fold in CD47_BLOCKADE_FOLD_BRACKET:
        m_req = myosin_share_at_relief(fold, total)
        m_meas = myosin_share_at_relief(fold, 1.0)
        num = myosin_split * m_req + (1.0 - myosin_split) * (1.0 - m_req)
        den = myosin_split * m_meas + (1.0 - myosin_split) * (1.0 - m_meas)
        ratios.append(num / den)
    return (min(ratios), max(ratios))


def _pstar_for_fold(fold: float, requirement: float) -> float:
    """Analytic split at which this fold's conversion ratio equals the requirement (no bisection)."""
    total = _governing_total()
    m_req = myosin_share_at_relief(fold, total)
    m_meas = myosin_share_at_relief(fold, 1.0)
    numerator = requirement * (1.0 - m_meas) - (1.0 - m_req)
    denominator = (2.0 * m_req - 1.0) - requirement * (2.0 * m_meas - 1.0)
    return numerator / denominator


def _worst_case_pstar(requirement: float) -> float:
    """Split below which the worst-case ratio clears the requirement, clamped to [0, 1].

    The worst-case ratio is the minimum over folds, which crosses the requirement at the smallest
    per-fold threshold. Computed from the closed form, not by search.
    """
    thresholds = [_pstar_for_fold(fold, requirement) for fold in CD47_BLOCKADE_FOLD_BRACKET]
    return max(0.0, min(1.0, min(thresholds)))


@dataclass(frozen=True)
class SplitOutcome:
    """One governing row's requirement and the split threshold below which it clears."""

    induction_days: float
    requirement: float
    p_star: float

    def __post_init__(self) -> None:
        if self.requirement <= 0.0:
            raise ValueError("a requirement is positive")
        if not 0.0 <= self.p_star <= 1.0:
            raise ValueError("a threshold split is a fraction in [0, 1]")

    @property
    def clears_at_the_scaffold_midpoint(self) -> bool:
        """Whether the scaffold split (p = 0.5) clears this row."""
        return self.p_star >= 0.5


def _governing_rows() -> tuple[tuple[float, float], ...]:
    rows = [
        (r.reference_induction_half_time_days, r.required_shared_fraction)
        for r in shared_fraction_grid()
        if r.stratum == "MGMT-proficient"
    ]
    return tuple(sorted(rows))


def the_split_parameter_meaning() -> dict[str, object]:
    """What the split p means and which branch each value is."""
    return {
        "p_is": "the fraction of the trained capacity increase on the myosin-execution component",
        "p_equals_1": "report 169's myosin branch",
        "p_equals_0": "report 169's basal branch",
        "p_equals_0_5": "report 169's scaffold branch (conversion ratio 1)",
        "ratio_falls_with_p": True,
    }


def the_continuum_reproduces_the_three_branches() -> dict[str, object]:
    """Verify, live, that ratio(p) reproduces report 169's three branches at p = 1, 0.5, 0."""
    myosin = conversion_ratio_at_split(1.0)
    scaffold = conversion_ratio_at_split(0.5)
    basal = conversion_ratio_at_split(0.0)
    return {
        "p1_reproduces_myosin_branch": myosin == sigma_myosin_branch(),
        "p0_reproduces_basal_branch": basal == sigma_basal_branch(),
        "p_half_is_scaffold_unity": scaffold == (1.0, 1.0),
        "myosin_point": myosin,
        "scaffold_point": scaffold,
        "basal_point": basal,
    }


def the_clearing_threshold_per_row() -> tuple[SplitOutcome, ...]:
    """For each governing row, the split threshold below which the worst-case ratio clears it."""
    return tuple(
        SplitOutcome(
            induction_days=h,
            requirement=req,
            p_star=_worst_case_pstar(req),
        )
        for h, req in _governing_rows()
    )


def where_the_measured_weighting_lands() -> dict[str, object]:
    """The measured titrations weight the split myosin-heavy, above the fast-row thresholds."""
    outcomes = the_clearing_threshold_per_row()
    fast = tuple(o for o in outcomes if o.induction_days <= 1.0)
    fast_pstars = tuple(o.p_star for o in fast)
    return {
        "measured_titrations_myosin": 2,
        "measured_titrations_actin": 0,
        "evidence_weighted_split_is_near": 1.0,
        "fast_row_thresholds": fast_pstars,
        "largest_fast_row_threshold": max(fast_pstars),
        "measured_split_is_above_every_fast_threshold": all(1.0 > p for p in fast_pstars),
        "fraction_of_split_range_that_clears_the_fastest_row": max(fast_pstars),
        "the_conservative_reading_fails_because": (
            "the measured titration balance places the split near p = 1, above the fast-row "
            "thresholds (~0.58-0.71), in the failing region"
        ),
    }


def split_continuum_claim() -> Claim:
    """The claim: the three branches are one continuum, priced, and the measured split fails."""
    return Claim(
        name="the mixed-enhancement continuum is one line and the measured split fails",
        statement=(
            "Report 169's three attribution branches are three points on one continuum in the split p "
            "(the fraction of the trained capacity increase on the myosin component): p = 1 is the "
            "myosin branch, p = 0 the basal branch, p = 0.5 the scaffold branch, reproduced here "
            "exactly from report 169's measured shares. The conversion ratio falls monotonically with "
            "p; the three fast governing rows clear for any split below p ~ 0.58-0.71, a majority of "
            "the range. But report 169's measured titration balance (two myosin convertibility "
            "titrations, zero actin) places the evidence-weighted split near p = 1, above every "
            "fast-row threshold and in the failing region. The limit-4 family is now priced rather "
            "than bracketed; the route does not move and no clearance value is set."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 255 from l6_axis_share_identity / l6_brake_relief_ceiling measured "
                "myosin shares and CD47-blockade folds (report 169/166, PMID 18332220), "
                "l6_opsonin_axis_transfer required fractions (report 165), and report 169's titration "
                "weighting (PMID 34740960); all read live"
            ),
            note=(
                "An enumeration of report 169's limit-4 family as one continuum. No new measurement, "
                "no new numeric bound, no clearance value."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the trained enhancement distributes between the myosin and basal components in "
                "a single split p, so the conversion ratio is the one expression ratio(p)"),
                ("that report 169's measured titration balance weights the split myosin-heavy, which "
                "is report 169's declared evidence rule, not a new measurement"),
            ),
        ),
        tags=("report-255", "L6", "lymphoma", "continuum", "negative-result"),
    )


def what_this_pricing_does_not_establish() -> tuple[str, ...]:
    """The limits of this pricing, stated before anything is read out of it."""
    return (
        ("That L6 is closed. The continuum clears for a majority of the split range, but the measured "
        "weighting lands in the failing region, so the conservative reading fails. L6 stays PARTIAL "
        "and the programme NOT DURABLE."),
        ("That the split p is measured. It is a parameter; the whole continuum is priced over it. "
        "What is measured is report 169's titration balance, which places p myosin-heavy; the "
        "continuum shows what a different split would give, not that it obtains."),
        ("That the single-split model is the only mix. The enhancement could distribute unevenly "
        "across folds or depend on the stratum; this prices the one-parameter family, which is the "
        "family report 169's limit 4 named."),
        ("That the fast-row thresholds transfer to the dog. The shares and folds are report 169's "
        "transferred human measurements; the required fractions are report 165's transferred "
        "kinetics. No figure here is canine."),
        ("That clearing the fast rows would close the route. It would still require a split the "
        "measured evidence does not support and would still face the binding-stratum conjunct unset "
        "for the separate reasons reports 252 and 254 give; this pricing wires nothing."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_split_continuum() -> dict[str, object]:
    """The decision: the family is priced as one continuum; the measured split fails; route PARTIAL."""
    summary = program_closure_summary()
    branches = the_continuum_reproduces_the_three_branches()
    landing = where_the_measured_weighting_lands()
    return {
        "term_priced": "report 169's limit-4 mixed-enhancement continuum",
        "three_branches_are_one_continuum": (
            branches["p1_reproduces_myosin_branch"]
            and branches["p0_reproduces_basal_branch"]
            and branches["p_half_is_scaffold_unity"]
        ),
        "fraction_of_split_range_clearing_the_fastest_row": landing[
            "fraction_of_split_range_that_clears_the_fastest_row"
        ],
        "measured_split_is_in_the_failing_region": landing[
            "measured_split_is_above_every_fast_threshold"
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
            "report 169's limit-4 family is priced as one continuum in the split p: the three "
            "branches are three points on it, the three fast governing rows clear for a majority of "
            "the split range (p up to ~0.58-0.71), and the measured titration balance places the "
            "evidence-weighted split near p = 1, in the failing region"
        ),
        "what_did_not": (
            "the route did not move and no clearance value was set; the split that would clear is not "
            "the split the measured evidence supports, so the conservative reading still fails and L6 "
            "stays PARTIAL"
        ),
    }
