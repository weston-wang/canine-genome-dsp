"""Joint Monte Carlo over the feasible set of arms eligible to close lymphoma route L4.

Every prior analysis of L4 swept **one** arm at a time: report 047 the BH3-mimetic buffer,
report 050 the complement share, report 052 the mitotic-catastrophe fraction, report 053 the
glucocorticoid axis, report 054 the venetoclax sensitive fraction. A one-parameter sweep asks
whether a single arm reaches the bar alone. That is not L4's requirement. The requirement is
that the arms the escaping cell cannot evade, **taken together**, reach it.

This module builds that set and samples it. Each eligible arm contributes a rate bounded on
both sides by something the repository already holds, so the set is finite and enumerable
rather than unknown, and the question "does the program close L4" becomes "what share of this
set closes it, and is that share prior-robust".

Two structural rules are enforced, and they are what makes the answer non-obvious.

**Eligibility is a conjunction of two filters.** An arm counts only if it is (a) not defeated by
TP53 loss -- it induces apoptosis p53-independently, or kills without MOMP at all -- and (b)
ANTIGEN-INDEPENDENT, because report 051 showed the TP53-null cell escapes an antigen-directed
arm by also dropping the antigen, a coupled state populated at every swept corner. Complement-
dependent cytotoxicity passes (a) and fails (b), and is excluded here for that reason alone.

**Arms sharing an execution bottleneck do not add.** A glucocorticoid acting through NR3C1 ->
BIM and a BH3-mimetic acting by BH3 mimicry both converge on the mitochondrial pore; two keys
to one door do not open it twice. Within a bottleneck group the contribution is the MAXIMUM,
not the sum, which is the conservative reading (the truth lies between max and sum). Whether
mitotic catastrophe shares that bottleneck is genuinely open -- in BAX/BAK-intact cells it
largely executes through MOMP, and a TP53-null cell is BAX/BAK-intact -- so both groupings are
computed and reported rather than one being chosen.

What this module does NOT do is invert prednisolone's median survival into a rate. Report 053
established kill < 0.090/day strictly, from the existence of a finite median and nothing else.
Turning 50 days into a point value needs an untreated canine lymphoma baseline and a lethal-
burden log count, neither of which this repository holds, so the glucocorticoid arm enters the
set as the interval [0, 0.090) its measurement actually licenses. That the bound is an upper
one matters: ``clears_the_bar: false`` in ``p53_independent_arms_for_l4`` is a statement about
the arm ALONE, and a refuted monotherapy is not a zero contribution to a sum.

Limitations are recorded in LIMITATIONS.md; the chief ones are that additivity of
independent-bottleneck kill rates is an assumption, that the BH3-mimetic's kill-if-sensitive
is capped at the top of the only single-agent rate bracket the repository uses rather than at
a canine measurement, and that the priors are stated choices rather than derived ones -- which
is why the verdict is reported across three of them.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.l4_identifiability import feasible_sensitive_fraction

LYMPHOMA_BAR_PER_DAY: float = 0.090

#: Top of the only single-agent kill bracket the repository uses (``BACKBONE_KILL_SWEEP``'s
#: upper end). Used as the generous cap on a BH3-mimetic's kill in a SENSITIVE cell, because no
#: canine figure exists. Named here so the assumption is visible rather than buried in a call.
SINGLE_AGENT_KILL_CEILING_PER_DAY: float = 0.270

#: Report 045's radiation-rate bracket, as ``obtainable_antigen_independent_stack`` carries it.
RADIATION_RATE_BRACKET: tuple[float, float] = (0.00960652678705616, 0.8805490245735472)

#: Report 053's measured canine upper bound on glucocorticoid monotherapy kill. STRICT: a finite
#: median overall survival of 50 days (PMID 34125606) means the net rate stayed positive, so the
#: kill is below the bar, not at it.
GLUCOCORTICOID_CEILING_PER_DAY: float = LYMPHOMA_BAR_PER_DAY


@dataclass(frozen=True)
class L4Arm:
    """One candidate kill arm, with the bounds the repository licenses for it.

    ``lo``/``hi`` are per-day kill rates. ``bottleneck`` groups arms whose rates do not add.
    ``basis`` records where the bounds come from, so a reader can audit them without reading code.
    """

    name: str
    lo: float
    hi: float
    bottleneck: str
    p53_independent: bool
    antigen_independent: bool
    basis: str

    def __post_init__(self) -> None:
        if self.lo < 0.0:
            raise ValueError(f"{self.name}: a kill rate may not be negative")
        if self.hi < self.lo:
            raise ValueError(f"{self.name}: upper bound below lower bound")

    @property
    def eligible(self) -> bool:
        """Passes BOTH L4 filters: not defeated by TP53 loss, and not evadable by antigen loss."""
        return self.p53_independent and self.antigen_independent

    def draw(self, phi: float) -> float:
        """Rate at fraction ``phi`` of the arm's bracket. ``phi`` in [0, 1) never attains ``hi``.

        This is how the strict upper bound on the glucocorticoid arm is honoured: ``random()``
        returns [0, 1), so a draw equal to the bar is never produced.
        """
        if not 0.0 <= phi <= 1.0:
            raise ValueError("phi must lie in [0, 1]")
        return self.lo + phi * (self.hi - self.lo)


def l4_arms() -> tuple[L4Arm, ...]:
    """The complete candidate set, INCLUDING the two members that fail a filter.

    Returned whole rather than pre-filtered so the exclusions are auditable: a reader can see
    that complement-dependent cytotoxicity was considered and why it was dropped.
    """
    s_hi = feasible_sensitive_fraction(1.0).hi
    r_lo, r_hi = RADIATION_RATE_BRACKET
    return (
        L4Arm(
            name="glucocorticoid (NR3C1 -> BIM)",
            lo=0.0,
            hi=GLUCOCORTICOID_CEILING_PER_DAY,
            bottleneck="MOMP",
            p53_independent=True,
            antigen_independent=True,
            basis=(
                "upper bound MEASURED in dogs and strict: prednisone monotherapy median OS 50 d, "
                "95% CI 41-59, 109 dogs, 15 institutions (PMID 34125606, report 053). No lower "
                "bound: inverting the median to a point value would need an untreated canine "
                "baseline this repository does not hold"
            ),
        ),
        L4Arm(
            name="BH3-mimetic at MOMP",
            lo=0.0,
            hi=s_hi * SINGLE_AGENT_KILL_CEILING_PER_DAY,
            bottleneck="MOMP",
            p53_independent=True,
            antigen_independent=True,
            basis=(
                f"sensitive fraction 0-{s_hi:.3f} is the feasible set admitted by the published "
                f"mean and SD of 18 per-dog canine B-cell venetoclax EC50s (PMID 36433867, "
                f"report 054), multiplied by a kill-if-sensitive capped at "
                f"{SINGLE_AGENT_KILL_CEILING_PER_DAY}/day -- the top of the only single-agent "
                f"rate bracket this repository uses, not a canine measurement"
            ),
        ),
        L4Arm(
            name="oncolytic adenoviral lysis",
            lo=ONCOLYTIC_MEASURED_KILL_PER_DAY,
            hi=ONCOLYTIC_MEASURED_KILL_PER_DAY,
            bottleneck="lytic",
            p53_independent=True,
            antigen_independent=True,
            basis=(
                "a measured POINT, not an interval: 0.0255/day in canine high-grade glioma "
                "(PMID 36600663), transferred to lymphoma. Entry is via CAR/integrin, not CD20, "
                "so antigen loss does not evade it"
            ),
        ),
        L4Arm(
            name="radiation mitotic catastrophe",
            lo=0.0,
            hi=r_hi,
            bottleneck="mitotic",
            p53_independent=True,
            antigen_independent=True,
            basis=(
                f"catastrophe fraction 0-1 of a radiation rate bracketed at {r_lo:.4f}-{r_hi:.4f}"
                f"/day (report 045). Both factors are unmeasured in canine lymphoid cells, so this "
                f"arm's whole bracket is a magnitude range"
            ),
        ),
        L4Arm(
            name="complement-dependent cytotoxicity (anti-CD20)",
            lo=0.0,
            hi=0.4598,
            bottleneck="lytic",
            p53_independent=True,
            antigen_independent=False,
            basis=(
                "EXCLUDED by the antigen filter. Genuinely MOMP-independent -- the membrane "
                "attack complex lyses osmotically -- but report 051 showed the TP53-null AND "
                "CD20-negative state is populated at every swept corner, so the escaping cell "
                "evades it by dropping the antigen"
            ),
        ),
    )


def eligible_arms() -> tuple[L4Arm, ...]:
    """The arms that pass both filters, in the order ``l4_arms`` lists them."""
    return tuple(a for a in l4_arms() if a.eligible)


#: ``mitotic`` either shares the mitochondrial pore (conservative: BAX/BAK-intact cells execute
#: mitotic catastrophe largely through MOMP, and a TP53-null cell IS BAX/BAK-intact) or reaches
#: death necrotically without it (generous). Both are computed.
GROUPINGS: dict[str, dict[str, str]] = {
    "catastrophe_shares_momp": {"MOMP": "MOMP", "mitotic": "MOMP", "lytic": "lytic"},
    "catastrophe_independent": {"MOMP": "MOMP", "mitotic": "mitotic", "lytic": "lytic"},
}

#: Stated priors over each arm's position in its own bracket, as a Beta(a, b) on phi.
#: ``uniform`` assumes nothing; ``pessimistic`` and ``optimistic`` tilt toward the floor and the
#: ceiling. The verdict is reported across all three because none of them is derived.
PRIORS: dict[str, tuple[float, float]] = {
    "pessimistic": (1.0, 3.0),
    "uniform": (1.0, 1.0),
    "optimistic": (3.0, 1.0),
}


def combined_rate(rates: dict[str, float], arms: tuple[L4Arm, ...], grouping: str) -> float:
    """Total kill: MAXIMUM within each bottleneck group, summed ACROSS groups.

    Raises if ``grouping`` is not one of ``GROUPINGS`` -- a silently mistyped grouping would
    change the verdict.
    """
    if grouping not in GROUPINGS:
        raise ValueError(f"unknown grouping {grouping!r}; expected one of {sorted(GROUPINGS)}")
    table = GROUPINGS[grouping]
    groups: dict[str, float] = {}
    for arm in arms:
        g = table[arm.bottleneck]
        groups[g] = max(groups.get(g, 0.0), rates[arm.name])
    return sum(groups.values())


def measured_floor(grouping: str = "catastrophe_independent") -> float:
    """Combined rate when every unmeasured arm sits at its floor: the oncolytic point alone."""
    arms = eligible_arms()
    return combined_rate({a.name: a.lo for a in arms}, arms, grouping)


def required_from_the_unmeasured_arms(
    *, bar_per_day: float = LYMPHOMA_BAR_PER_DAY, grouping: str = "catastrophe_independent"
) -> float:
    """Deficit the unmeasured arms must jointly supply above the measured floor."""
    return bar_per_day - measured_floor(grouping)


@dataclass(frozen=True)
class JointSample:
    """Result of sampling the joint feasible set once, under one prior and one grouping."""

    prior: str
    grouping: str
    n: int
    closing_fraction: float
    min_rate: float
    max_rate: float
    median_rate: float

    @property
    def unanimous(self) -> bool:
        """True only if EVERY draw closes -- the repository's bar for ROBUSTLY_CLOSED."""
        return self.closing_fraction == 1.0


def sample_joint_set(
    *,
    prior: str = "uniform",
    grouping: str = "catastrophe_independent",
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
    n: int = 20000,
    seed: int = 0,
) -> JointSample:
    """Draw ``n`` points from the joint feasible set, plus both corners, and report the share
    clearing the bar.

    ``closing_fraction`` is the share of the SET that closes, which is informative in its own
    right; ``unanimous`` is the separate, stricter question the conjunction turns on.
    """
    if prior not in PRIORS:
        raise ValueError(f"unknown prior {prior!r}; expected one of {sorted(PRIORS)}")
    if n <= 0:
        raise ValueError("n must be positive")
    a, b = PRIORS[prior]
    arms = eligible_arms()
    rng = random.Random(seed)
    # The CORNERS are included, as ``robustness.sweep`` includes its endpoints, and for the same
    # reason. A prior tilted toward the ceiling can return a finite sample in which every draw
    # closes; that is a property of the sample, not of the set, whose infimum is the floor corner
    # under every prior. Omitting the corners would let a sampling artifact read as closure.
    draws: list[dict[str, float]] = [
        {arm.name: arm.lo for arm in arms},
        {arm.name: arm.hi for arm in arms},
    ]
    draws.extend(
        {arm.name: arm.draw(rng.betavariate(a, b)) for arm in arms} for _ in range(n)
    )
    totals = sorted(combined_rate(r, arms, grouping) for r in draws)
    closed = sum(1 for t in totals if t >= bar_per_day)
    n = len(totals)
    return JointSample(
        prior=prior,
        grouping=grouping,
        n=n,
        closing_fraction=closed / n,
        min_rate=totals[0],
        max_rate=totals[-1],
        median_rate=totals[n // 2],
    )


def the_joint_set_does_not_close_l4(*, n: int = 20000, seed: int = 0) -> dict:
    """The whole position: six samples, the boundary they share, and the verdict.

    The verdict is NOT a function of the priors -- every cell fails unanimity -- which is the
    one thing a prior-dependent analysis has to establish before it is worth reporting.
    """
    samples = {
        f"{prior}/{grouping}": sample_joint_set(prior=prior, grouping=grouping, n=n, seed=seed)
        for prior in PRIORS
        for grouping in GROUPINGS
    }
    deficit = required_from_the_unmeasured_arms()
    return {
        "eligible_arms": tuple(a.name for a in eligible_arms()),
        "excluded_arms": tuple(a.name for a in l4_arms() if not a.eligible),
        "measured_floor_per_day": measured_floor(),
        "deficit_the_unmeasured_arms_must_supply_per_day": deficit,
        "closing_fraction": {k: v.closing_fraction for k, v in samples.items()},
        "min_rate": {k: v.min_rate for k, v in samples.items()},
        "any_grouping_or_prior_unanimous": any(v.unanimous for v in samples.values()),
        "verdict": "OPEN",
        "share_of_the_set_that_closes": (
            f"{min(v.closing_fraction for v in samples.values()):.4f}-"
            f"{max(v.closing_fraction for v in samples.values()):.4f} (never 1.0: both corners "
            f"are sampled, and the floor corner fails under every prior)"
        ),
        "why": (
            f"The joint set's FLOOR is the measured oncolytic point, "
            f"{measured_floor():.4f}/day, because every other eligible arm's bracket reaches "
            f"zero: the glucocorticoid's measurement bounds it from ABOVE only, and the "
            f"BH3-mimetic and mitotic-catastrophe brackets are magnitude ranges open at the "
            f"bottom. A set whose floor is {measured_floor() / LYMPHOMA_BAR_PER_DAY:.0%} of the "
            f"bar contains failing points under every prior and both bottleneck groupings, so no "
            f"sample is unanimous and the route cannot be graded CLOSED. The deficit the "
            f"unmeasured arms must jointly supply is {deficit:.4f}/day. The striking part is how "
            f"NARROW the failure is: most of the feasible set clears the bar comfortably, and the "
            f"conjunction fails on a corner rather than on a region."
        ),
        "why_this_is_not_PARTIAL": (
            "PARTIAL in this repository means the bar is MET somewhere on bar-meeting evidence, "
            "with the open sites named. Every closing point in this set sits at UNMEASURED "
            "parameter values of the BH3-mimetic, catastrophe-fraction or glucocorticoid arms, so "
            "the bar is met nowhere on evidence. Grading a high closing share as PARTIAL would "
            "repeat report 032's error of reading a magnitude sweep as a closure test. A large "
            "share of a feasible set is a statement about the set, not about the evidence."
        ),
        "what_would_close_it": (
            f"A LOWER bound on any single eligible arm at or above {deficit:.4f}/day, which would "
            f"lift the joint floor over the bar and make every draw close regardless of the other "
            f"arms. None of the three unmeasured arms currently has a lower bound at all -- that, "
            f"and not the width of their upper brackets, is what keeps L4 open."
        ),
    }


def the_floor_not_the_ceiling_is_the_obstacle() -> dict:
    """Why widening the search for stronger arms cannot close L4, and what can.

    Recorded because it is the generalisable lesson: the program has spent five reports asking
    how HIGH each arm can reach, when the conjunction is decided by how LOW it can fall.
    """
    arms = eligible_arms()
    deficit = required_from_the_unmeasured_arms()
    reach = {a.name: a.hi for a in arms}
    return {
        "every_eligible_arms_ceiling_per_day": reach,
        "ceilings_that_alone_exceed_the_deficit": tuple(
            name for name, hi in reach.items() if hi >= deficit
        ),
        "arms_with_a_nonzero_measured_lower_bound": tuple(a.name for a in arms if a.lo > 0.0),
        "the_asymmetry": (
            "Three of the four eligible arms have ceilings that alone exceed the deficit, and "
            "exactly one has a non-zero lower bound. A boolean conjunction is decided by the "
            "worst corner, so ceilings are the wrong statistic: adding a fifth arm with a high "
            "ceiling and no floor leaves the joint minimum exactly where it was. This is why "
            "reports 047, 050, 052, 053 and 054 each found a plausible arm and none of them "
            "moved the verdict."
        ),
        "the_consequence_for_experimental_design": (
            "The cheapest decisive experiment is not a new agent but a LOWER bound on one the "
            "program already carries. The 18 per-dog venetoclax EC50 values (PMID 36433867) "
            "would supply one for the BH3-mimetic arm, and report 055 showed three values "
            "suffice to discriminate the distributional family at 70% confidence."
        ),
    }
