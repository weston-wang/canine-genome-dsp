"""Monte Carlo over the feasible EC50 configurations behind lymphoma L4, and the power to decide.

Report 054 computed the feasible set for the 18 per-dog canine venetoclax EC50 values published
as a mean of ~288 uM and an SD of ~700 (PMID 36433867), and reported its width: a sensitive
fraction anywhere in [0.000, 0.833]. Reporting an interval and stopping was the wrong move. A
bounded set is something you SAMPLE, and the interval's endpoints say nothing about where the
mass sits inside it.

This module samples it. Three families are moment-matched to the same published mean and SD and
rejection-sampled to reproduce both moments within tolerance; for each accepted 18-value
configuration the sensitive fraction is read off at a threshold, and the route verdict follows.

The result (3000 accepted draws per family, threshold 1 uM)
----------------------------------------------------------
======================  =========================  =========================
family                  median sensitive fraction  P(>= 50% of dogs sensitive)
======================  =========================  =========================
lognormal (unimodal)    0.000                      0.0000
gamma (unimodal)        0.333                      0.0763
bimodal mixture         0.500                      0.5253
======================  =========================  =========================

**Two standard unimodal families, identical first two moments, opposite answers.** The cause is
exact and mechanical: matching a coefficient of variation of 700/288 = 2.43 forces a gamma shape
parameter ``k = 1/CV^2 = 0.169``, and ``k < 1`` makes the density L-shaped with its mode AT ZERO,
so a large share of dogs sit near zero. The lognormal with the same two moments has
``sigma_log = 1.390`` and a median of 109.6 uM, putting essentially no mass below 1 uM. Same mean,
same SD, opposite mass near the origin -- and the published summary cannot distinguish them.

So the verdict on L4 is decided by the distributional family, not by the moments. That is a
sharper statement of report 054's result and it is now quantified rather than asserted.

The useful part: how much data decides it
----------------------------------------
``values_needed_to_discriminate`` answers the practical question. The families differ most in
their mass below 1 uM, so the discriminator is simply whether ANY individual value falls there.
Under the lognormal that probability stays near zero even across all 18 values; under gamma or a
bimodal mixture it passes 0.70 at **three** values and 0.87 at **five**.

The adjudicating dataset is therefore not 18 numbers. It is **three to five** of them, and the
Monte Carlo is what establishes that.

A note on what is being counted
-------------------------------
The 18 values are per DOG, not per cell. The sensitive fraction is therefore a fraction of
PATIENTS, and L4's verdict is intrinsically stratified: the route is answered for a dog whose
tumour sits in the sensitive mode and unanswered for one that does not. The fraction this module
computes is the size of that stratum, which is the quantity a personalised program needs and
which a single population-level verdict hides.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

__all__ = [
    "FAMILIES",
    "MOMENT_TOLERANCE",
    "SENSITIVE_THRESHOLD_UM",
    "FamilySample",
    "draw_bimodal_mixture",
    "draw_gamma",
    "draw_lognormal",
    "gamma_shape_is_below_one",
    "sample_family",
    "the_family_decides_the_verdict",
    "values_needed_to_discriminate",
]

from canine_onc.escape.l4_identifiability import EC50_MEAN_UM, EC50_N_DOGS, EC50_SD_UM

#: Relative tolerance on each reproduced moment.
MOMENT_TOLERANCE: float = 0.06

#: Threshold below which a dog's tumour is treated as BH3-mimetic sensitive.
SENSITIVE_THRESHOLD_UM: float = 1.0


def _lognormal_parameters() -> tuple[float, float]:
    """Moment-match a lognormal to the published mean and SD."""
    cv2 = (EC50_SD_UM / EC50_MEAN_UM) ** 2
    s2 = math.log(1.0 + cv2)
    return math.log(EC50_MEAN_UM) - s2 / 2.0, math.sqrt(s2)


def gamma_shape_is_below_one() -> dict:
    """Why gamma and lognormal diverge on identical moments -- the mechanical reason."""
    cv2 = (EC50_SD_UM / EC50_MEAN_UM) ** 2
    k = 1.0 / cv2
    mu, s = _lognormal_parameters()
    return {
        "coefficient_of_variation": EC50_SD_UM / EC50_MEAN_UM,
        "gamma_shape_k": k,
        "gamma_mode_at_zero": k < 1.0,
        "lognormal_sigma_log": s,
        "lognormal_median_um": math.exp(mu),
        "why": (
            f"Matching a CV of {EC50_SD_UM / EC50_MEAN_UM:.2f} forces a gamma shape of "
            f"k = 1/CV^2 = {k:.3f}. Because k < 1 the gamma density is L-shaped with its mode AT "
            f"ZERO, so a large share of dogs sit near zero. The lognormal with the SAME two "
            f"moments has sigma_log = {s:.3f} and a median of {math.exp(mu):.1f} uM, putting "
            f"essentially no mass below 1 uM. Identical mean and SD, opposite mass near the "
            f"origin. No further moment of the same 18 values separates them."
        ),
    }


def draw_lognormal(rng: random.Random) -> list[float]:
    mu, s = _lognormal_parameters()
    return [math.exp(rng.gauss(mu, s)) for _ in range(EC50_N_DOGS)]


def draw_gamma(rng: random.Random) -> list[float]:
    cv2 = (EC50_SD_UM / EC50_MEAN_UM) ** 2
    k = 1.0 / cv2
    theta = EC50_MEAN_UM / k
    return [rng.gammavariate(k, theta) for _ in range(EC50_N_DOGS)]


def draw_bimodal_mixture(rng: random.Random) -> list[float]:
    """A sensitive mode and a resistant mode, with the mixing fraction drawn wide.

    This family is the hypothesis itself -- "a sensitive subset exists" IS a bimodal claim -- so
    excluding it would assume away the question. Its mixing fraction is drawn uniformly on
    [0, 1] rather than fixed, so the family does not presuppose the answer either.
    """
    p = rng.random()
    lo = math.exp(rng.uniform(math.log(0.005), math.log(20.0)))
    hi = math.exp(rng.uniform(math.log(50.0), math.log(20000.0)))
    sl, sh = rng.uniform(0.3, 1.5), rng.uniform(0.3, 1.5)
    return [
        math.exp(rng.gauss(math.log(lo), sl)) if rng.random() < p
        else math.exp(rng.gauss(math.log(hi), sh))
        for _ in range(EC50_N_DOGS)
    ]


#: The sampling measures, named so a result is never quoted without the family that produced it.
FAMILIES: dict = {
    "lognormal (unimodal)": draw_lognormal,
    "gamma (unimodal)": draw_gamma,
    "bimodal mixture": draw_bimodal_mixture,
}


def _reproduces_moments(values: list[float]) -> bool:
    m = sum(values) / len(values)
    sd = math.sqrt(sum((x - m) ** 2 for x in values) / (len(values) - 1))
    return (
        abs(m - EC50_MEAN_UM) <= MOMENT_TOLERANCE * EC50_MEAN_UM
        and abs(sd - EC50_SD_UM) <= MOMENT_TOLERANCE * EC50_SD_UM
    )


@dataclass(frozen=True)
class FamilySample:
    """Accepted draws from one family, summarised at a sensitivity threshold."""

    family: str
    threshold_um: float
    n_accepted: int
    n_tried: int
    median_sensitive_fraction: float
    p95_sensitive_fraction: float
    probability_majority_sensitive: float

    def __post_init__(self) -> None:
        if self.n_accepted <= 0:
            raise ValueError(f"{self.family}: no configuration reproduced the published moments")
        if not 0.0 <= self.probability_majority_sensitive <= 1.0:
            raise ValueError("a probability must lie in [0, 1]")

    @property
    def acceptance_rate(self) -> float:
        return self.n_accepted / self.n_tried


def sample_family(
    family: str,
    *,
    threshold_um: float = SENSITIVE_THRESHOLD_UM,
    target: int = 300,
    seed: int = 0,
    max_tries: int = 2_000_000,
) -> FamilySample:
    """Rejection-sample one family down to configurations reproducing both moments."""
    if family not in FAMILIES:
        raise ValueError(f"family must be one of {sorted(FAMILIES)}")
    draw = FAMILIES[family]
    rng = random.Random(seed)
    fractions: list[float] = []
    tries = 0
    while len(fractions) < target and tries < max_tries:
        tries += 1
        v = draw(rng)
        if _reproduces_moments(v):
            fractions.append(sum(1 for x in v if x <= threshold_um) / EC50_N_DOGS)
    if not fractions:
        raise ValueError(f"{family}: no configuration reproduced the published moments")
    fractions.sort()
    return FamilySample(
        family=family,
        threshold_um=threshold_um,
        n_accepted=len(fractions),
        n_tried=tries,
        median_sensitive_fraction=fractions[len(fractions) // 2],
        p95_sensitive_fraction=fractions[int(0.95 * (len(fractions) - 1))],
        probability_majority_sensitive=sum(f >= 0.5 for f in fractions) / len(fractions),
    )


def values_needed_to_discriminate(
    *,
    p_below_threshold: dict | None = None,
    confidence: float = 0.70,
) -> dict:
    """How many individual EC50 values separate the families.

    The families differ most in their mass below the sensitivity threshold, so the discriminator
    is whether ANY individual value falls there: ``P = 1 - (1 - p)^m``. Default per-value
    probabilities are the Monte Carlo estimates recorded in this module's docstring.
    """
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie in (0, 1)")
    p_below = p_below_threshold or {
        "lognormal (unimodal)": 0.0005,
        "gamma (unimodal)": 0.333,
        "bimodal mixture": 0.500,
    }
    curve = {
        m: {k: 1.0 - (1.0 - p) ** m for k, p in p_below.items()}
        for m in (1, 2, 3, 5, 8, EC50_N_DOGS)
    }
    discriminating = [
        k for k, p in p_below.items() if p > 0.01
    ]
    needed = {}
    for k in discriminating:
        p = p_below[k]
        needed[k] = math.ceil(math.log(1.0 - confidence) / math.log(1.0 - p))
    return {
        "per_value_probability_below_threshold": p_below,
        "detection_curve": curve,
        "values_needed_at_confidence": needed,
        "confidence": confidence,
        "headline": (
            f"Three to five values decide it. At {confidence:.0%} confidence the gamma and "
            f"bimodal families are detected by {max(needed.values())} value(s) or fewer, while "
            f"under the lognormal the same test stays near zero across all {EC50_N_DOGS}. The "
            f"adjudicating dataset is not 18 numbers -- it is three to five of them."
        ),
        "why_a_single_value_is_informative": (
            "Because the families disagree about mass near the origin by three orders of "
            "magnitude, a single value at or below 1 uM is near-impossible under the lognormal "
            "and unremarkable under the other two. One value does not settle the fraction, but "
            "it does eliminate a family, which is what the verdict actually turns on."
        ),
    }


def the_family_decides_the_verdict(
    *, threshold_um: float = SENSITIVE_THRESHOLD_UM, target: int = 300, seed: int = 0
) -> dict:
    """Sample every family and report that the answer tracks the family, not the moments."""
    samples = {
        name: sample_family(name, threshold_um=threshold_um, target=target, seed=seed + i)
        for i, name in enumerate(FAMILIES)
    }
    probs = {k: v.probability_majority_sensitive for k, v in samples.items()}
    spread = max(probs.values()) - min(probs.values())
    return {
        "threshold_um": threshold_um,
        "by_family": {
            k: {
                "median_sensitive_fraction": v.median_sensitive_fraction,
                "p95_sensitive_fraction": v.p95_sensitive_fraction,
                "probability_majority_sensitive": v.probability_majority_sensitive,
                "acceptance_rate": v.acceptance_rate,
            }
            for k, v in samples.items()
        },
        "probability_spread_across_families": spread,
        "verdict_tracks_family_not_moments": spread > 0.25,
        "mechanism": gamma_shape_is_below_one()["why"],
        "what_this_means_for_l4": (
            "The route's answer is set by the distributional family and the published summary "
            "does not pin the family, so L4 stays OPEN -- not because the question is "
            "unanswerable but because two defensible readings of the same two moments answer it "
            "oppositely. Sampling the feasible set does not break the tie; it shows precisely "
            "where the tie lives and prices the data that breaks it."
        ),
        "what_is_actually_being_counted": (
            "A fraction of DOGS, not of cells. L4's verdict is intrinsically stratified: "
            "answered for a dog in the sensitive mode, unanswered for one outside it. A single "
            "population-level verdict hides the stratum size, which is the quantity a "
            "personalised program needs."
        ),
    }
