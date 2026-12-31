"""Graded inputs for the Oral line: every number carries its provenance INTO the computation.

Why this module exists. The other lines recorded their caveats carefully and then computed as if the
caveats were not there: a flag that said "this is an upper bound" sat beside a number that entered
the arithmetic as an expected value (57 of 63 arms on the platform). The repair, written into project
memory as a rule, is that **a graded input enters the computation at its grade**. So here a number is
not a float. It is an `Input` whose grade fixes the distribution that every sweep draws from:

* MEASURED         counted in dogs, on the subject the input declares. A count becomes its Jeffreys
                   posterior; a median with an interval becomes a lognormal through that interval.
* DERIVED          computed from other inputs by a formula stated in words. It has no distribution of
                   its own; it is recomputed inside every draw.
* TRANSFERRED      taken from another species, disease or compound. It must say what differs, which
                   way each difference pushes the quantity, and whether the result is a FLOOR or a
                   CEILING for this case (CLAUDE.md rule 15). A ceiling is drawn BELOW the flagged
                   value and a floor ABOVE it, never around it.
* CLASS ASSUMPTION the project rule for a side-effect rate with no anchor in any species: the drug
                   class at its maximum tolerated dose, one dose-limiting event in six per cycle
                   (the 3+3 definition of that dose). Labelled, never a measurement.
* ASSUMED          no basis. It may exist so that it can be named, but it may not carry a closure:
                   `Input.require_closure_grade()` raises.

The second job of the module is the defect class "an inherited figure that reads as measured". An
input graded MEASURED is refused at construction unless one of its sources is a study IN DOGS that
carries one of the subject tags the input declares (`oral_sources`). A human trial, a cell line or a
different canine tumour cannot be cited for a MEASURED number however good the number is.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from enum import Enum

import numpy as np
from scipy import stats

from . import oral_sources as src


class Grade(str, Enum):
    MEASURED = "MEASURED"
    DERIVED = "DERIVED"
    TRANSFERRED = "TRANSFERRED"
    CLASS_ASSUMPTION = "CLASS ASSUMPTION"
    ASSUMED = "ASSUMED"


class Direction(str, Enum):
    FLOOR = "FLOOR"      # the value for this case is at least the transferred figure
    CEILING = "CEILING"  # the value for this case is at most the transferred figure
    # A transfer can also be genuinely two-sided, and saying so is a direction rather than the absence
    # of one. It is only honest where the transferred baseline is ALREADY the right population -- a rate
    # measured in dogs of this disease at the age it presents -- so that what remains is variation
    # around a correct centre rather than a shortfall from a wrong one. Never use it to avoid choosing.
    SYMMETRIC = "SYMMETRIC"


class EventKind(str, Enum):
    """What a harm count actually counted. A cap on one kind cannot be met by a count of another."""
    DEATH = "death"
    GRADE3PLUS = "grade 3 or worse"
    ANY_GRADE = "any grade"


class GradeViolation(ValueError):
    """An input whose stated grade is not supported by what it cites or declares."""


class NotAClosureGrade(ValueError):
    """An ASSUMED number was asked to carry a closure."""


# --------------------------------------------------------------------------------------------
# distributions
# --------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Dist:
    """A one-dimensional prior. `kind` selects the family; a, b, c are its parameters."""
    kind: str
    a: float
    b: float = 0.0
    c: float = 0.0

    def _frozen(self):
        k = self.kind
        if k == "beta":
            return stats.beta(self.a, self.b)
        if k == "uniform":
            return stats.uniform(self.a, self.b - self.a)
        if k == "loguniform":
            return stats.loguniform(self.a, self.b)
        if k == "lognormal":
            return stats.lognorm(s=self.b, scale=math.exp(self.a))
        if k == "triangular":
            lo, mode, hi = self.a, self.b, self.c
            return stats.triang(c=(mode - lo) / (hi - lo), loc=lo, scale=hi - lo)
        if k == "gamma":  # shape a, rate b
            return stats.gamma(a=self.a, scale=1.0 / self.b)
        raise ValueError(f"unknown distribution kind {k!r}")

    def draw(self, rng: np.random.Generator, n: int) -> np.ndarray:
        if self.kind == "point":
            return np.full(n, float(self.a))
        return self._frozen().rvs(size=n, random_state=rng)

    def quantile(self, q: float) -> float:
        if self.kind == "point":
            return float(self.a)
        return float(self._frozen().ppf(q))

    @property
    def median(self) -> float:
        return self.quantile(0.5)

    def interval(self, mass: float = 0.90) -> tuple[float, float]:
        lo = (1.0 - mass) / 2.0
        return self.quantile(lo), self.quantile(1.0 - lo)


def point(value: float) -> Dist:
    """A definitional constant (a count of fractions, a threshold in a criterion). Not for evidence."""
    return Dist("point", float(value))


def beta_from_count(events: int, n: int) -> Dist:
    """Jeffreys posterior for a proportion counted as `events` in `n`."""
    if not (0 <= events <= n and n > 0):
        raise ValueError(f"not a count: {events} of {n}")
    return Dist("beta", events + 0.5, n - events + 0.5)


def lognormal_from_interval(lo: float, hi: float, mass: float = 0.95) -> Dist:
    """Lognormal whose central `mass` interval is (lo, hi). The median is their geometric mean."""
    if not (0 < lo < hi):
        raise ValueError(f"not an interval: {lo}, {hi}")
    z = stats.norm.ppf(0.5 + mass / 2.0)
    return Dist("lognormal", 0.5 * (math.log(lo) + math.log(hi)), (math.log(hi) - math.log(lo)) / (2 * z))


def lognormal_from_median(median: float, n: int) -> Dist:
    """A published median from `n` dogs with no interval given.

    The spread is the sampling spread of a median of an exponential time-to-event sample, whose log
    has standard error about 1/sqrt(n). It is a statement about cohort size, not about the dogs.
    """
    if median <= 0 or n < 2:
        raise ValueError(f"not a usable median: {median} from n={n}")
    return Dist("lognormal", math.log(median), 1.0 / math.sqrt(n))


def uniform(lo: float, hi: float) -> Dist:
    if not lo < hi:
        raise ValueError(f"not a range: {lo}, {hi}")
    return Dist("uniform", lo, hi)


def loguniform(lo: float, hi: float) -> Dist:
    if not 0 < lo < hi:
        raise ValueError(f"not a positive range: {lo}, {hi}")
    return Dist("loguniform", lo, hi)


def below(ceiling: float, floor: float = 0.0) -> Dist:
    """The prior for a CEILING: all of its mass at or below the flagged value."""
    return uniform(floor, ceiling)


def above(floor: float, cap: float) -> Dist:
    """The prior for a FLOOR: all of its mass at or above the flagged value."""
    return uniform(floor, cap)


#: Project rule for a side-effect rate with no anchor in any species: the class at its maximum
#: tolerated dose. One dose-limiting event in six dogs is the 3+3 definition of that dose; with a
#: uniform prior that is Beta(2, 6), mean 0.25 per 28-day cycle.
CLASS_AT_MTD_PER_CYCLE = Dist("beta", 2.0, 6.0)
CLASS_CYCLE_DAYS = 28.0


# --------------------------------------------------------------------------------------------
# transfers and inputs
# --------------------------------------------------------------------------------------------
@dataclass(frozen=True)
class Transfer:
    """A written cross-species, cross-disease or cross-compound comparison (rule 15)."""
    from_population: str
    differs: tuple[str, ...]   # each named difference
    pushes: str                # which way each difference pushes the transferred quantity
    direction: Direction       # FLOOR or CEILING for this case
    justification: str         # why the transfer is sound at all

    def __post_init__(self):
        if not self.differs or not self.pushes.strip() or not self.justification.strip():
            raise GradeViolation(
                "a transfer must name what differs, which way each difference pushes, and why the "
                "transfer is sound (CLAUDE.md rule 15)")


_REGISTRY: dict[str, "Input"] = {}


@dataclass(frozen=True)
class Input:
    name: str
    what: str                        # the quantity, in plain words, with its unit
    dist: Dist | None                # None only for DERIVED
    grade: Grade
    sources: tuple[str, ...] = ()
    subject: tuple[str, ...] = ()    # subject tags a MEASURED source must carry
    population: str = ""             # who or what the number was counted in
    event_kind: EventKind | None = None
    transfer: Transfer | None = None
    derivation: str = ""             # DERIVED: the formula in words
    second_hand_via: str | None = None   # key of the paper the figure was read in, when not the original
    note: str = ""
    register: bool = field(default=True, repr=False, compare=False)

    def __post_init__(self):
        src.cite_all(self.sources)  # raises on an unregistered key
        if self.second_hand_via is not None:
            src.cite(self.second_hand_via)
        g = self.grade
        if g is Grade.MEASURED:
            if self.transfer is not None:
                raise GradeViolation(f"{self.name}: MEASURED and transferred at once")
            if not self.sources or not self.subject:
                raise GradeViolation(f"{self.name}: MEASURED needs a source and a declared subject")
            if not src.has_dog_source_on(self.sources, self.subject):
                raise GradeViolation(
                    f"{self.name}: graded MEASURED but no cited source is a dog study on "
                    f"{self.subject}. A figure from another species, a cell line or another subject "
                    f"is a TRANSFER and must be graded as one.")
            if self.dist is None:
                raise GradeViolation(f"{self.name}: MEASURED needs a distribution")
        elif g is Grade.TRANSFERRED:
            if self.transfer is None or not self.sources or self.dist is None:
                raise GradeViolation(f"{self.name}: TRANSFERRED needs a source, a written transfer and a prior")
            self._check_direction()
        elif g is Grade.DERIVED:
            if not self.derivation.strip():
                raise GradeViolation(f"{self.name}: DERIVED needs its formula in words")
        elif g is Grade.CLASS_ASSUMPTION:
            if "class" not in (self.what + self.note).lower() or self.dist is None:
                raise GradeViolation(f"{self.name}: a class assumption must say so and carry a prior")
        elif g is Grade.ASSUMED:
            if self.dist is None:
                raise GradeViolation(f"{self.name}: ASSUMED still needs a stated prior so it can be swept")
        if self.register:
            if self.name in _REGISTRY:
                raise GradeViolation(f"two inputs are both named {self.name!r}")
            _REGISTRY[self.name] = self

    def _check_direction(self):
        """A ceiling must be drawn below its flagged value and a floor above it.

        `note` carries the flagged value as ``flag=<number>`` so the check is mechanical.
        """
        flag = None
        for token in self.note.replace(";", " ").split():
            if token.startswith("flag="):
                flag = float(token[5:])
        if flag is None:
            raise GradeViolation(f"{self.name}: a transfer must record its flagged value as flag=<number>")
        lo, hi = self.dist.interval(0.9998)
        tol = 1e-9 + 1e-6 * abs(flag)
        if self.transfer.direction is Direction.CEILING and hi > flag + tol:
            raise GradeViolation(f"{self.name}: a CEILING of {flag} is drawn up to {hi:.4g}, above its own bound")
        if self.transfer.direction is Direction.FLOOR and lo < flag - tol:
            raise GradeViolation(f"{self.name}: a FLOOR of {flag} is drawn down to {lo:.4g}, below its own bound")
        if self.transfer.direction is Direction.SYMMETRIC:
            # The claim a SYMMETRIC transfer makes is that the flagged value is the CENTRE, so the
            # check is that the draws sit either side of it by the same amount. Without this, calling a
            # transfer symmetric would be a way to smuggle in a shift that neither bound would catch.
            if not (lo < flag < hi):
                raise GradeViolation(
                    f"{self.name}: SYMMETRIC about {flag} but drawn over [{lo:.4g}, {hi:.4g}], which "
                    f"does not straddle it")
            if abs((flag - lo) - (hi - flag)) > 1e-6 * max(1.0, abs(flag)):
                raise GradeViolation(
                    f"{self.name}: SYMMETRIC about {flag} but reaches {flag - lo:.4g} below and "
                    f"{hi - flag:.4g} above, so it is one-sided wearing the other label")

    # ----- use -----
    @property
    def central(self) -> float:
        if self.dist is None:
            raise GradeViolation(f"{self.name} is DERIVED: compute it, do not read a central value")
        return self.dist.median

    def draw(self, rng: np.random.Generator, n: int) -> np.ndarray:
        if self.dist is None:
            raise GradeViolation(f"{self.name} is DERIVED: it is recomputed inside each draw")
        return self.dist.draw(rng, n)

    def require_closure_grade(self) -> "Input":
        """Call on any input about to carry a kill term. ASSUMED may not."""
        if self.grade is Grade.ASSUMED:
            raise NotAClosureGrade(
                f"{self.name} is ASSUMED (no basis) and cannot carry a closure. Source it, transfer "
                f"it in writing, or leave the route open.")
        return self

    @property
    def cites(self) -> str:
        parts = [src.cite(k).short for k in self.sources]
        if self.second_hand_via:
            parts.append(f"read in {src.cite(self.second_hand_via).short}")
        return "; ".join(parts)


def registry() -> dict[str, Input]:
    """Every registered input, by name. The audit reads this; nothing else should mutate it."""
    return dict(_REGISTRY)


def measured_count(name: str, what: str, events: int, n: int, sources: tuple[str, ...],
                   subject: tuple[str, ...], population: str, **kw) -> Input:
    """A proportion counted in dogs: `events` of `n`."""
    note = kw.pop("note", "")
    return Input(name, what, beta_from_count(events, n), Grade.MEASURED, sources, subject, population,
                 note=f"{events} of {n}. {note}".strip(), **kw)


def hazard_per_day(events: np.ndarray | float, exposure_days: float) -> np.ndarray | float:
    """Events per dog-day from a count over an exposure. Used for every drug harm on this line."""
    return np.asarray(events) / exposure_days


def gamma_rate_from_count(events: int, exposure_days: float) -> Dist:
    """Posterior for an event RATE per dog-day from `events` over `exposure_days` (Jeffreys prior).

    Zero events in E dog-days does not give a zero rate: the posterior mean is 0.5 / E. That is the
    reason no holding programme can run for ten years inside a whole-course budget.
    """
    if events < 0 or exposure_days <= 0:
        raise ValueError("not an exposure count")
    return Dist("gamma", events + 0.5, exposure_days)
