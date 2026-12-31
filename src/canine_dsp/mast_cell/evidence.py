"""How a number is allowed to enter the Mast cell line.

MACHINERY INHERITED, NUMBERS NOT. This module builds on `core.evidence` (a measurement that refuses to be read
for a population it was not measured in). Nothing here, and nothing in this package, imports a number from the
parent line or from any other disease line; `tests/test_mast_cell_firewall.py` enforces that by reading the
package's own syntax tree.

Six ways in, and no seventh. Each one records WHAT THE NUMBER IS (`kind`), where it came from, and how sure it is:

    measured()          counted in dogs with this disease; k of n kept so the model can draw its own uncertainty
    transferred()       counted in another population; needs a written justification AND a direction
                        (floor / ceiling / either way), because a transfer with no direction reads as measured
    derived()           computed from other facts in this registry by a stated formula
    class_assumption()  the drug-class figure used where no anchor exists in any species; never a measurement
    prior()             a bounded unknown: a stated range and shape, swept by Monte Carlo, never a point
    convention()        a project rule (the one-in-three budget, the horizons), not a fact about the disease

`fact(name)` raises on an unknown name. An unrecognised name that is silently ignored is how the lymph node
line's first marrow budget matched nothing and passed.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from ..core.evidence import (Disease, Measurement, Population, Provenance, ProvenanceError, Quantity, Species)
from .sources import SOURCES

#: The population every number in this line must belong to before the model may read it.
DOG = Population(Species.DOG, Disease.MAST_CELL_SKIN)

DIRECTIONS = ("floor", "ceiling", "either way")
GRADES = ("MEASURED", "DERIVED", "TRANSFERRED", "CLASS ASSUMPTION", "PRIOR", "CONVENTION")
SHAPES = ("uniform", "loguniform", "beta", "triangular")

#: Rank of each grade, strongest first. Used when a derived number inherits the WEAKEST grade among its inputs.
_RANK = {g: i for i, g in enumerate(GRADES)}


class UnknownFact(KeyError):
    """A name that is not in the registry. Raised, never ignored."""


@dataclass(frozen=True)
class Fact:
    name: str
    measurement: Measurement
    grade: str
    kind: str
    k: int | None = None
    n: int | None = None
    direction: str = ""
    lo: float | None = None
    hi: float | None = None
    shape: str = ""
    inputs: tuple = ()
    sources: tuple = ()
    note: str = ""

    @property
    def value(self) -> float:
        """The central value, read through the population check."""
        return self.measurement.value_for(DOG)

    def draw(self, rng, size: int):
        """This number's own uncertainty: a Jeffreys posterior where k of n is known, the stated prior where it
        is a bounded unknown, and the point value (no spread) otherwise. `has_spread` says which."""
        if self.shape:
            if self.shape == "uniform":
                return rng.uniform(self.lo, self.hi, size)
            if self.shape == "loguniform":
                return np.exp(rng.uniform(math.log(self.lo), math.log(self.hi), size))
            if self.shape == "triangular":
                return rng.triangular(self.lo, self.value, self.hi, size)
            if self.shape == "beta":
                return rng.beta(self.lo, self.hi, size)
        if self.k is not None and self.n:
            return rng.beta(self.k + 0.5, self.n - self.k + 0.5, size)
        return np.full(size, self.value)

    @property
    def has_spread(self) -> bool:
        return bool(self.shape) or (self.k is not None and bool(self.n))

    def upper(self, level: float) -> float:
        """The `level` quantile of this number's own uncertainty, in closed form where one exists."""
        if self.k is not None and self.n and not self.shape:
            from scipy.stats import beta
            return float(beta.ppf(level, self.k + 0.5, self.n - self.k + 0.5))
        if self.shape == "uniform":
            return self.lo + level * (self.hi - self.lo)
        if self.shape == "loguniform":
            return math.exp(math.log(self.lo) + level * (math.log(self.hi) - math.log(self.lo)))
        if self.shape == "beta":
            from scipy.stats import beta
            return float(beta.ppf(level, self.lo, self.hi))
        if self.shape == "triangular":
            from scipy.stats import triang
            c = (self.value - self.lo) / (self.hi - self.lo)
            return float(triang.ppf(level, c, loc=self.lo, scale=self.hi - self.lo))
        return self.value

    def describe(self) -> str:
        tail = " (%d of %d)" % (self.k, self.n) if self.k is not None and self.n else ""
        rng = " [%g to %g, %s]" % (self.lo, self.hi, self.shape) if self.shape else ""
        way = ", a %s" % self.direction if self.direction else ""
        return "%s = %g%s%s -- %s%s; %s" % (self.name, self.value, tail, rng, self.grade, way,
                                            ", ".join(SOURCES[s].label() for s in self.sources) or "no source")


FACTS: dict = {}


def _register(f: Fact) -> Fact:
    if f.name in FACTS:
        raise KeyError("fact declared twice: %s" % f.name)
    if f.grade not in GRADES:
        raise ProvenanceError("unknown grade %r on %s" % (f.grade, f.name))
    if not f.kind:
        raise ProvenanceError("%s has no kind: say what the number IS (a death, a response, a prevalence ...)" % f.name)
    for s in f.sources:
        if s not in SOURCES:
            raise UnknownFact("%s cites an unknown source key %r" % (f.name, s))
    FACTS[f.name] = f
    return f


def _source_text(keys) -> str:
    return "; ".join(SOURCES[k].label() for k in keys)


def measured(name, value, quantity: Quantity, sources, *, kind, k=None, n=None, note="") -> Fact:
    """Counted in dogs with this disease."""
    sources = (sources,) if isinstance(sources, str) else tuple(sources)
    for s in sources:
        if s not in SOURCES:
            raise UnknownFact("%s cites an unknown source key %r" % (name, s))
        if SOURCES[s].checked in ("report", "title"):
            raise ProvenanceError("%s is graded MEASURED on %s, which was only read as a %s. A lead is not a rate."
                                  % (name, s, SOURCES[s].checked))
    if k is not None and n:
        if abs(value - k / n) > 0.006:
            raise ProvenanceError("%s: value %g does not match %d of %d" % (name, value, k, n))
    m = Measurement(float(value), quantity, DOG, _source_text(sources), Provenance.MEASURED, n=n)
    return _register(Fact(name, m, "MEASURED", kind, k, n, sources=sources, note=note))


def transferred(name, value, quantity: Quantity, sources, *, from_population: Population, justification, direction,
                kind, k=None, n=None, scale=1.0, lo=None, hi=None, shape="", note="") -> Fact:
    """Counted somewhere else and carried here on the record. The direction is mandatory: say which way the
    difference between the two populations pushes the number."""
    if direction not in DIRECTIONS:
        raise ProvenanceError("%s: a transfer needs a direction, one of %s" % (name, DIRECTIONS))
    sources = (sources,) if isinstance(sources, str) else tuple(sources)
    original = Measurement(float(value), quantity, from_population, _source_text(sources) or "unsourced", n=n)
    m = original.transfer_to(DOG, justification, scale)
    return _register(Fact(name, m, "TRANSFERRED", kind, k, n, direction, lo, hi, shape, sources=sources,
                          note=(justification + (" " + note if note else ""))))


def derived(name, value, quantity: Quantity, *, inputs, how, kind, lo=None, hi=None, shape="", note="") -> Fact:
    """Computed from other facts by a stated formula. Carries the WEAKEST grade among its inputs, so a number
    built on a transfer cannot come out reading as derived-from-measurement."""
    inputs = tuple(inputs)
    for i in inputs:
        if i not in FACTS:
            raise UnknownFact("%s is derived from an unknown fact %r" % (name, i))
    if not how:
        raise ProvenanceError("%s is derived with no formula given" % name)
    weakest = max((FACTS[i].grade for i in inputs), key=lambda g: _RANK[g]) if inputs else "DERIVED"
    grade = weakest if _RANK[weakest] > _RANK["DERIVED"] else "DERIVED"
    srcs = tuple(dict.fromkeys(s for i in inputs for s in FACTS[i].sources))
    m = Measurement(float(value), quantity, DOG, "derived: " + how, Provenance.DERIVED)
    return _register(Fact(name, m, grade, kind, lo=lo, hi=hi, shape=shape, inputs=inputs, sources=srcs,
                          note=(how + (" " + note if note else ""))))


def class_assumption(name, value, quantity: Quantity, *, why, kind, lo=None, hi=None, shape="", sources=()) -> Fact:
    """The drug-class figure, used only where no anchor exists in any species. Labelled, never measured."""
    sources = (sources,) if isinstance(sources, str) else tuple(sources)
    m = Measurement(float(value), quantity, DOG, "class assumption: " + why, Provenance.ASSUMED)
    return _register(Fact(name, m, "CLASS ASSUMPTION", kind, lo=lo, hi=hi, shape=shape, sources=sources, note=why))


def prior(name, lo, hi, quantity: Quantity, *, shape, basis, kind, central=None, sources=()) -> Fact:
    """A bounded unknown. It has a range and a shape and is swept; it is never read as a single figure without
    the sweep beside it."""
    if shape not in SHAPES:
        raise ProvenanceError("%s: unknown prior shape %r" % (name, shape))
    if not basis:
        raise ProvenanceError("%s: a prior needs its basis written down" % name)
    sources = (sources,) if isinstance(sources, str) else tuple(sources)
    if central is None:
        if shape == "loguniform":
            central = math.sqrt(lo * hi)
        elif shape == "beta":
            central = lo / (lo + hi)
        else:
            central = (lo + hi) / 2.0
    m = Measurement(float(central), quantity, DOG, "prior: " + basis, Provenance.ASSUMED)
    return _register(Fact(name, m, "PRIOR", kind, lo=float(lo), hi=float(hi), shape=shape, sources=sources, note=basis))


def convention(name, value, *, why, quantity: Quantity = Quantity.RATIO) -> Fact:
    """A rule of the project, not a property of the disease."""
    m = Measurement(float(value), quantity, DOG, "project convention: " + why, Provenance.ASSUMED)
    return _register(Fact(name, m, "CONVENTION", "convention", note=why))


def fact(name: str) -> Fact:
    try:
        return FACTS[name]
    except KeyError:
        import difflib
        near = difflib.get_close_matches(name, list(FACTS), n=3)
        raise UnknownFact("no fact named %r%s" % (name, (" -- did you mean %s?" % near) if near else "")) from None


def value(name: str) -> float:
    return fact(name).value


def census() -> dict:
    """How many numbers stand on each grade. The count the status report quotes."""
    out = {g: 0 for g in GRADES}
    for f in FACTS.values():
        out[f.grade] += 1
    out["total"] = len(FACTS)
    out["with their own spread"] = sum(1 for f in FACTS.values() if f.has_spread)
    return out
