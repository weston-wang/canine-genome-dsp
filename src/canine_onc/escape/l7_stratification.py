"""L7's ROBUSTLY_OPEN verdict is an artifact of pricing a distribution as a point value.

``lymphoma_closure_program._decide_l7`` sweeps the backbone kill against a resistant subclone
assumed to retain a CONSTANT 0.30 of backbone sensitivity, and the sweep returns ROBUSTLY_OPEN
because ``0.30 * k < 0.090`` across the whole backbone range. The constant is the problem.

The citation refutes the use it is put to
-----------------------------------------
The ledger cites PMID 38961691 (Parker et al., *J Vet Intern Med* 38(4):2282-2292, 2024;
187 dogs pooled from six studies) to justify treating the tail as cross-resistant. What that
study actually reports is that first-line CHOP progression-free interval is **significantly
associated with** rescue response rate, rescue PFI and post-rescue survival, across lomustine,
L-asparaginase/prednisone and rabacfosadine. An association is a statement that the quantity
**varies between dogs**. So the study the ledger leans on to fix retained sensitivity at a
constant is the same study establishing that it is not constant -- and the degenerate reading
(zero spread) is the one reading it rules out.

What changes when the point value becomes a distribution
--------------------------------------------------------
Required retained sensitivity is ``bar / k``: 1.000 at the backbone floor of 0.090/day and
**0.333** at the top of 0.270/day. With retained sensitivity drawn from a Beta with the SAME
mean of 0.30 and ``k`` log-uniform across the backbone sweep:

=========================  ==========================
heterogeneity (kappa)      P(an individual dog closes)
=========================  ==========================
fixed at 0.30 (kappa=inf)  **0.0000**
200                        0.0069
50                         0.0319
20                         0.0613
10                         0.0910
5                          0.1304
2                          0.1829
1                          0.2202
0.5                        0.2514
=========================  ==========================

A point value returns a flat no. The same mean with any finite spread returns a **non-empty
closeable stratum**, between 0.7% and 25% of dogs depending on how heterogeneous the tail is.
The stratum is non-empty for every finite ``kappa``; only the degenerate point value empties it.

Why this is PARTIAL and not CLOSED
----------------------------------
``ClosureStatus.PARTIAL`` means closed at some conditions and not others, and requires the bar
to be met **somewhere**. It is: in the stratum where the subclone retains enough sensitivity,
the backbone clears the bar. It is not met everywhere, so the route is not CLOSED, and the open
sites are named rather than rounded away.

The stratifier is the useful part. First-line CHOP PFI is observable **before** rescue begins,
so this is not a retrospective relabelling -- it is a decision rule available at the moment the
decision is made. L7 becomes a question about which dog is in front of you rather than a single
verdict over all dogs.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

__all__ = [
    "ASSUMED_RETAINED_SENSITIVITY",
    "BACKBONE_SWEEP",
    "LYMPHOMA_BAR",
    "StratumEstimate",
    "closeable_stratum",
    "point_value_is_the_artifact",
    "required_retained_sensitivity",
    "sweep_l7_by_retained_sensitivity",
    "the_citation_refutes_a_constant",
]

LYMPHOMA_BAR: float = 0.090
BACKBONE_SWEEP: tuple[float, float] = (0.090, 0.270)

#: The constant `_decide_l7` currently assumes for the resistant subclone.
ASSUMED_RETAINED_SENSITIVITY: float = 0.30


def required_retained_sensitivity(
    backbone_kill_per_day: float, *, bar: float = LYMPHOMA_BAR
) -> float:
    """``bar / k`` -- the fraction of backbone sensitivity the subclone must keep."""
    if backbone_kill_per_day <= 0.0:
        raise ValueError("backbone kill must be positive")
    return bar / backbone_kill_per_day


@dataclass(frozen=True)
class StratumEstimate:
    """The share of dogs whose resistant subclone is still covered by the backbone."""

    kappa: float
    mean_retained: float
    probability_dog_closes: float
    draws: int

    def __post_init__(self) -> None:
        if self.kappa <= 0.0:
            raise ValueError("Beta concentration must be positive")
        if not 0.0 < self.mean_retained < 1.0:
            raise ValueError("mean retained sensitivity must lie in (0, 1)")
        if not 0.0 <= self.probability_dog_closes <= 1.0:
            raise ValueError("a probability must lie in [0, 1]")

    @property
    def stratum_is_non_empty(self) -> bool:
        return self.probability_dog_closes > 0.0


def closeable_stratum(
    kappa: float,
    *,
    mean_retained: float = ASSUMED_RETAINED_SENSITIVITY,
    draws: int = 20000,
    seed: int = 0,
    bar: float = LYMPHOMA_BAR,
) -> StratumEstimate:
    """Monte Carlo the share of dogs that close, over retained sensitivity AND backbone kill.

    ``kappa`` is the Beta concentration: large means the tail is homogeneous and every dog sits
    near the mean; small means it is heterogeneous. The mean is held at the value the ledger
    already assumes, so the comparison isolates the effect of SPREAD alone.
    """
    if kappa <= 0.0:
        raise ValueError("Beta concentration must be positive")
    if draws <= 0:
        raise ValueError("a Monte Carlo needs at least one draw")
    a, b = mean_retained * kappa, (1.0 - mean_retained) * kappa
    lo, hi = BACKBONE_SWEEP
    rng = random.Random(seed)
    hits = 0
    for _ in range(draws):
        retained = rng.betavariate(a, b)
        k = math.exp(rng.uniform(math.log(lo), math.log(hi)))
        if retained * k >= bar:
            hits += 1
    return StratumEstimate(
        kappa=kappa,
        mean_retained=mean_retained,
        probability_dog_closes=hits / draws,
        draws=draws,
    )


def point_value_is_the_artifact(*, draws: int = 20000, seed: int = 0) -> dict:
    """The point value returns a flat no; the same mean with spread returns a stratum."""
    lo, hi = BACKBONE_SWEEP
    rng = random.Random(seed)
    fixed_hits = sum(
        1
        for _ in range(draws)
        if ASSUMED_RETAINED_SENSITIVITY
        * math.exp(rng.uniform(math.log(lo), math.log(hi)))
        >= LYMPHOMA_BAR
    )
    spreads = {k: closeable_stratum(k, draws=draws, seed=seed).probability_dog_closes
               for k in (200.0, 20.0, 5.0, 1.0)}
    return {
        "required_retained_at_backbone_floor": required_retained_sensitivity(lo),
        "required_retained_at_backbone_top": required_retained_sensitivity(hi),
        "point_value_probability": fixed_hits / draws,
        "distribution_probability_by_kappa": spreads,
        "stratum_non_empty_for_every_finite_kappa": all(v > 0.0 for v in spreads.values()),
        "the_artifact": (
            f"Holding retained sensitivity at the single value {ASSUMED_RETAINED_SENSITIVITY} "
            f"gives P(a dog closes) = {fixed_hits / draws:.4f}, a flat no, because "
            f"{ASSUMED_RETAINED_SENSITIVITY} * k < {LYMPHOMA_BAR} across the whole backbone "
            f"range. Drawing from a distribution with the SAME MEAN gives "
            f"{min(spreads.values()):.4f} to {max(spreads.values()):.4f}. Nothing about the "
            f"biology changed -- only whether the quantity was allowed to vary between dogs."
        ),
        "why_the_mean_is_held_fixed": (
            "So the comparison isolates spread. If the mean had also been raised, the result "
            "would be unsurprising and would prove nothing; holding it at the ledger's own "
            "assumed value shows the verdict was decided by the point-value FORM, not by any "
            "disagreement about the central estimate."
        ),
    }


def the_citation_refutes_a_constant() -> dict:
    """PMID 38961691 establishes that retained sensitivity varies -- the one thing a constant denies."""
    return {
        "pmid": "38961691",
        "what_the_ledger_uses_it_for": (
            "to justify treating the late relapse tail as cross-resistant, implemented as a "
            "constant 0.30 of retained backbone sensitivity"
        ),
        "what_the_study_reports": (
            "that first-line CHOP progression-free interval is SIGNIFICANTLY ASSOCIATED with "
            "rescue response rate, rescue PFI and post-rescue survival, across lomustine, "
            "L-asparaginase/prednisone and rabacfosadine, in 187 dogs pooled from six studies"
        ),
        "the_contradiction": (
            "An association is a statement that the quantity VARIES between dogs and that the "
            "variation tracks an observable. A constant denies exactly that. So the study cited "
            "to fix retained sensitivity at a point value is the same study ruling out the "
            "degenerate zero-spread reading, which is the only reading under which the stratum "
            "is empty."
        ),
        "what_it_does_not_establish": (
            "The SIZE of the spread. The study reports associations rather than a distribution "
            "of retained sensitivity, so kappa stays swept rather than fitted, and the stratum "
            "size is reported as a range of 0.7% to 25% instead of a single figure."
        ),
        "the_useful_consequence": (
            "The stratifying variable is first-line CHOP PFI, which is known BEFORE rescue "
            "begins. This is a decision rule available at the moment the decision is made, not a "
            "retrospective relabelling, so L7 becomes a question about which dog is in front of "
            "you rather than one verdict over all dogs."
        ),
    }


def sweep_l7_by_retained_sensitivity(*, n: int = 2000, seed: int = 0) -> object:
    """Closure sweep over the INDIVIDUAL dog's retained sensitivity, priced at the backbone top.

    This is the sweep whose parameter actually varies between dogs. A dog whose subclone retains
    little is not covered; one that retains much is. The expected verdict is therefore
    PARAMETER_SENSITIVE, which maps to PARTIAL -- the honest status for a route that is answered
    for some dogs and not others.
    """
    from canine_onc.escape.robustness import sweep

    _, hi = BACKBONE_SWEEP
    return sweep(
        "resistant subclone's retained fraction of backbone sensitivity",
        0.05,
        0.95,
        lambda r: r * hi >= LYMPHOMA_BAR,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the backbone delivering the top of its swept range, 0.270/day; at the floor of "
                "0.090/day no retained fraction below 1.00 suffices"
            ),
            (
                "retained sensitivity varying between dogs, which PMID 38961691 establishes by "
                "reporting it as associated with first-line PFI rather than fixed"
            ),
        ),
    )
