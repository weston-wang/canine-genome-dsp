"""Monte-Carlo robustness: decide a route WITHOUT measuring its closing parameter.

The calibration ledger's dominant verdict is "UNCALIBRATED -- no canine measurement of
the closing parameter, so the model abstains". That is honest but it concedes too much.
A parameter nobody has measured still has a *plausible range*, and for some routes the
verdict is the same at every point in that range. Where that holds, the route can be
decided with no measurement at all: the conclusion does not depend on the unknown.

This module samples the unmeasured parameter across its full plausible range and asks
whether the verdict ever changes.

    ROBUSTLY_CLOSED    closes at every sampled point    -> a real closure, no measurement needed
    ROBUSTLY_OPEN      closes at no sampled point       -> a real refusal, no measurement needed
    PARAMETER_SENSITIVE verdict flips inside the range  -> genuinely undecided

**Why this does not become "odds" (AGENTS.md invariant 7).** The forbidden move is
reporting "L4 closes with probability 0.78". This module never does: a mixed result is
reported as PARAMETER_SENSITIVE and the route stays OPEN. Only a *unanimous* sweep
decides anything, and unanimity is a deterministic statement about the whole range, not a
frequency. :attr:`RobustnessResult.closed_fraction` is retained for diagnostics -- to show
*where* a boundary sits -- and :func:`robust_verdict` refuses to read it as a probability.

**Where the power comes from.** Unanimity is cheap when the closing parameter does not
enter the kill path at all. That is not a trick: it is what "orthogonal effector" means.
An immune effector killing by the granzyme-B/caspase-3 route acts *downstream* of
mitochondrial outer-membrane permeabilisation, so the anti-apoptotic buffer that gates a
BH3-mimetic does not gate it. Sweeping the buffer over six orders of magnitude then
returns the same verdict at every point -- which is a structural result that a point
measurement of the buffer could not improve on.

**What it cannot do.** Robustness is only as honest as the sampled range and the model.
A range chosen to exclude the values that defeat closure manufactures unanimity, so
:func:`robust_verdict` requires the range to span at least the decades the caller
declares, and the tests sweep ranges wide enough to contain the refuting values. And a
closure that is *contingent* on another route (an immune kill needs the effector to
reach the cell -- route L9) is a COUPLING, not an independent closure; see
:mod:`canine_onc.escape.coupled_escape`. This module reports the contingency rather than
hiding it.
"""

from __future__ import annotations

import math
import random
from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum

__all__ = [
    "RobustVerdict",
    "RobustnessResult",
    "log_uniform_samples",
    "robust_verdict",
    "sweep",
]


class RobustVerdict(str, Enum):
    ROBUSTLY_CLOSED = "closes at every point in the plausible range; no measurement needed"
    ROBUSTLY_OPEN = "closes at no point in the plausible range; no measurement needed"
    PARAMETER_SENSITIVE = "the verdict flips inside the range; genuinely undecided"


@dataclass(frozen=True)
class RobustnessResult:
    """Outcome of sweeping one unmeasured parameter across its plausible range."""

    parameter: str
    lo: float
    hi: float
    n_samples: int
    n_closed: int
    verdict: RobustVerdict
    decades_swept: float
    contingent_on: tuple[str, ...] = ()

    @property
    def closed_fraction(self) -> float:
        """Diagnostic ONLY -- never a closure probability (AGENTS.md invariant 7)."""
        return self.n_closed / self.n_samples if self.n_samples else 0.0

    @property
    def is_decisive(self) -> bool:
        return self.verdict is not RobustVerdict.PARAMETER_SENSITIVE

    @property
    def closes_independently(self) -> bool:
        """Robustly closed AND not contingent on another route staying closed."""
        return self.verdict is RobustVerdict.ROBUSTLY_CLOSED and not self.contingent_on


def log_uniform_samples(lo: float, hi: float, n: int, *, seed: int = 0) -> list[float]:
    """``n`` samples log-uniform on ``[lo, hi]``: the right prior for an unknown rate
    or concentration, which is uncertain in order of magnitude rather than additively."""
    if lo <= 0 or hi <= lo:
        raise ValueError("require 0 < lo < hi")
    if n <= 0:
        raise ValueError("n must be positive")
    rng = random.Random(seed)
    a, b = math.log10(lo), math.log10(hi)
    return [10.0 ** (a + (b - a) * rng.random()) for _ in range(n)]


def sweep(
    parameter: str,
    lo: float,
    hi: float,
    closes: Callable[[float], bool],
    *,
    n: int = 2000,
    seed: int = 0,
    contingent_on: tuple[str, ...] = (),
) -> RobustnessResult:
    """Sample ``parameter`` log-uniformly on ``[lo, hi]`` and count closures.

    ``closes(value) -> bool`` must be the model's own decision at that parameter value.
    The endpoints are always included, so a verdict that flips only at an extreme cannot
    be missed by sampling luck.
    """
    values = log_uniform_samples(lo, hi, n, seed=seed) + [lo, hi]
    n_closed = sum(1 for v in values if closes(v))
    total = len(values)
    if n_closed == total:
        verdict = RobustVerdict.ROBUSTLY_CLOSED
    elif n_closed == 0:
        verdict = RobustVerdict.ROBUSTLY_OPEN
    else:
        verdict = RobustVerdict.PARAMETER_SENSITIVE
    return RobustnessResult(
        parameter, lo, hi, total, n_closed, verdict, math.log10(hi / lo), contingent_on
    )


def robust_verdict(result: RobustnessResult, *, min_decades: float) -> RobustVerdict:
    """The verdict, refused unless the swept range is wide enough to be meaningful.

    A narrow range manufactures unanimity, so a sweep spanning fewer than
    ``min_decades`` decades cannot decide anything and is downgraded to
    PARAMETER_SENSITIVE.
    """
    if min_decades <= 0:
        raise ValueError("min_decades must be positive")
    if result.decades_swept < min_decades:
        return RobustVerdict.PARAMETER_SENSITIVE
    return result.verdict
