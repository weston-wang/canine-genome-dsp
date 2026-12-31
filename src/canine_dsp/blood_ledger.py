"""The only place a number lives on the blood line.

WHY THIS EXISTS

The blood line inherits the method of the other organ lines and none of their numbers. The single
worst defect class this project has found is an inherited figure that reads as measured: a rate
taken from another disease, another species or another drug, sitting in a table with nothing to
say so. Prose cannot prevent that and neither can a comment, so here it is structure:

*   Every number used anywhere in a `blood_*` module is an `Entry` in this file. No other blood
    module may contain a numeric literal beyond a handful of structural ones (0, 1, 2 ...); a test
    walks the syntax trees and fails on anything else (`tests/test_blood_firewall.py`).
*   Every entry declares its KIND, and the kind is checked against its POPULATION rather than
    trusted. `MEASURED` is reserved for a figure measured **in dogs with the disease this line
    covers**. A figure from healthy dogs, from dogs with another cancer, from people or from a
    cell line is `TRANSFERRED`, and a transfer must say which way the true value is expected to lie
    (`Direction`) and why.
*   A counted proportion is stored as its count and its denominator. The fraction is computed, so
    it cannot drift from the count it came from.
*   A derived number stores a formula over other entries, never a typed result.
*   A transfer whose face value would FLATTER the programme (a kill figure that is really a
    ceiling, a harm figure that is really a floor) must carry a range, and `conservative()` returns
    the unflattering end. A caveat that does not change a number is not a caveat; this is how the
    direction of a transfer reaches the arithmetic.

Looking up a key that does not exist raises. Nothing defaults.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum
from typing import Callable, Mapping, Optional


class UnknownLedgerKey(KeyError):
    """Raised when a blood module asks for a number the ledger does not hold."""


class LedgerDefect(AssertionError):
    """Raised when an entry is constructed in a way its kind does not allow."""


class Kind(Enum):
    MEASURED = "measured in dogs with this disease"
    TRANSFERRED = "measured elsewhere and carried here with a stated direction"
    DERIVED = "computed from other entries by a stated formula"
    CLASS_ASSUMPTION = "drug class at its maximum tolerated dose; an assumption, not a measurement"
    PRIOR = "bounded unknown: a stated range and distribution, swept"
    CONVENTION = "a definition or a method parameter"


class Species(Enum):
    DOG = "dog"
    HUMAN = "human"
    MOUSE = "mouse"
    RAT = "rat"
    CANINE_CELLS = "canine cells in culture"
    HUMAN_CELLS = "human cells in culture"
    NONE = "not a biological measurement"


class Disease(Enum):
    ACUTE_ANY = "acute form, lineages mixed or unstated"
    ACUTE_LYMPHOID_OR_UNDIFFERENTIATED = "acute lymphoid or undifferentiated (no myeloid cases)"
    ACUTE_LYMPHOID = "acute lymphoid"
    ACUTE_LYMPHOID_B = "acute lymphoid, B lineage"
    ACUTE_LYMPHOID_T = "acute lymphoid, T lineage"
    ACUTE_MYELOID = "acute myeloid"
    ACUTE_UNDIFFERENTIATED = "acute undifferentiated"
    CHRONIC = "chronic form (a different disease; out of scope)"
    NODAL_B = "nodal B-cell disease (the lymph node line)"
    NODAL_T = "nodal T-cell disease (the lymph node line)"
    NODAL_MIXED = "nodal disease, lineages mixed (the lymph node line)"
    MIXED_HAEMATOPOIETIC = "mixed haematopoietic neoplasia"
    MIXED_CANCER = "mixed cancers"
    MYELOID_INCLUDING_PREMALIGNANT = "myeloid neoplasia including the pre-malignant syndrome"
    OTHER_NON_MALIGNANT = "a non-malignant condition"
    HEALTHY = "healthy subjects or normal cells"
    NONE = "not a biological measurement"

    @property
    def in_scope(self) -> bool:
        return self in _IN_SCOPE


_IN_SCOPE = frozenset({
    Disease.ACUTE_ANY, Disease.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, Disease.ACUTE_LYMPHOID,
    Disease.ACUTE_LYMPHOID_B, Disease.ACUTE_LYMPHOID_T, Disease.ACUTE_MYELOID,
    Disease.ACUTE_UNDIFFERENTIATED,
})


class Role(Enum):
    """What the number does in the model. Decides which end of a range is the unflattering one."""

    KILL = "kill"
    ACCESS = "access"
    HARM = "harm"
    GROWTH = "growth"
    ESCAPE_RATE = "escape rate"
    BURDEN = "burden"
    COMPARATOR = "what standard care achieves"
    PREVALENCE = "how often something is seen"
    REMISSION_DEPTH = "how much disease a remission leaves behind"
    REGROWTH_INTERVAL = "how long the disease took to come back"
    PHARMACOKINETIC = "pharmacokinetic"
    RESPONSE = "share of dogs whose disease cleared"
    THRESHOLD = "a level that has to be EXCEEDED for an agent to work"
    DUTY = "share of the time a kill is on"
    MORTALITY = "share of dogs the treatment itself kills"
    METHOD = "method parameter"


#: True where a HIGHER value makes the programme look better. Roles not listed are not graded.
HIGHER_FLATTERS: Mapping[Role, bool] = {
    Role.KILL: True, Role.ACCESS: True,
    Role.HARM: False, Role.GROWTH: False, Role.ESCAPE_RATE: False, Role.BURDEN: False,
    Role.COMPARATOR: False,
    # A shallower remission, or a longer one, both mean LESS regrowth per day in the derivation
    # of the growth bar, so a higher value of either flatters the programme.
    Role.REMISSION_DEPTH: True, Role.REGROWTH_INTERVAL: True,
    # A higher response rate, and a longer duty cycle, both make the programme look better; a
    # higher treatment mortality makes it look worse.
    Role.RESPONSE: True, Role.DUTY: True, Role.MORTALITY: False,
    # A THRESHOLD runs the other way from a kill and the audit caught the difference: a kill is
    # better when it is bigger, a threshold is better when it is SMALLER, because a smaller one is
    # easier to stay above. Entering one as a kill made the conservative reading of a derived duty
    # cycle come out LONGER than its central reading, which is how the mapping was found to be
    # wrong -- a caveat that made the programme look better.
    Role.THRESHOLD: False,
}

#: Roles where a spread between dogs is NOT read at its centre. A programme has to work in every
#: dog and be survivable in every dog, not in the median one, so an agent's own properties -- what
#: it kills, what fraction of the dose arrives, how much of the time its effect is on -- are read
#: at the floor of the measured
#: cohort even when the spread is honest between-dog variation. The population-kinetics roles are
#: the opposite case: the growth bar, the remission depth and the burden describe the dog in front
#: of you, so their centre is the right reading and their spread is a sensitivity.
MUST_HOLD_IN_EVERY_DOG = frozenset({
    Role.KILL, Role.ACCESS, Role.DUTY,
    # The mirror image, and it was missing. A kill read at the median dog overstates what the
    # programme does; a HARM read at the median dog understates what it costs, and the two faults
    # are the same fault. The doxorubicin heart figure is the case that found it: 4.0% over 494
    # dogs, but 15.4% in breeds predisposed to dilated cardiomyopathy against 3.0% in the rest --
    # a real split between dogs, measured in one series, which `for_a_verdict` would have read at
    # its centre because the spread is honestly BETWEEN_INDIVIDUALS. This line's case does not
    # specify a breed, so a programme has to be survivable in the predisposed dog too.
    Role.HARM, Role.MORTALITY,
})


class Spread(Enum):
    """What a range means. Two different objects were wearing one pair of fields: the variation
    BETWEEN DOGS around a measured central value, and uncertainty about where the central value
    IS. They must not be read the same way -- the first is the population a programme has to work
    across, the second is a thing nobody has pinned down, so a verdict takes the median of the
    first and the unflattering end of the second."""

    BETWEEN_INDIVIDUALS = "variation between individuals around a measured central value"
    UNCERTAIN_CENTRE = "uncertainty about where the central value lies"


class Direction(Enum):
    """Where the TRUE value in this line's patient is expected to lie relative to the stated one."""

    FLOOR = "the true value is at least this"
    CEILING = "the true value is at most this"
    EQUAL = "shown equal, with the reason given"
    UNSIGNED = "could lie on either side"


@dataclass(frozen=True)
class Population:
    species: Species
    disease: Disease
    cohort: str

    @property
    def measured_here(self) -> bool:
        return self.species is Species.DOG and self.disease.in_scope


@dataclass(frozen=True)
class Entry:
    key: str
    kind: Kind
    role: Role
    unit: str
    population: Population
    source: str
    statement: str
    qualifier: str = ""
    value: Optional[float] = None
    k: Optional[int] = None
    n: Optional[int] = None
    direction: Optional[Direction] = None
    transfer_note: str = ""
    lo: Optional[float] = None
    hi: Optional[float] = None
    dist: Optional[str] = None
    spread: Optional[Spread] = None
    inputs: tuple = ()
    formula: Optional[Callable] = None

    # ---- what the entry is ------------------------------------------------------------------
    @property
    def counted(self) -> bool:
        return self.k is not None

    @property
    def flatters_at_face_value(self) -> bool:
        """True when taking the stated value as the truth would make the programme look better
        than the direction of the transfer allows."""
        if self.kind is not Kind.TRANSFERRED or self.role not in HIGHER_FLATTERS:
            return False
        if self.direction is Direction.UNSIGNED:
            return True
        if HIGHER_FLATTERS[self.role]:
            return self.direction is Direction.CEILING
        return self.direction is Direction.FLOOR

    def render(self) -> str:
        """Qualifiers first, claim last. A record that leads with the claim and trails with the
        caveat loses the caveat to any reader who stops early."""
        parts = [f"[{self.kind.name}; {self.population.species.value}; "
                 f"{self.population.disease.value}; {self.population.cohort}]"]
        if self.direction is not None:
            parts.append(f"DIRECTION: {self.direction.value}. {self.transfer_note}")
        if self.qualifier:
            parts.append(f"QUALIFIER: {self.qualifier}")
        parts.append(self.statement)
        parts.append(f"SOURCE: {self.source}" if self.source else "SOURCE: none (see kind)")
        return " ".join(p.strip() for p in parts if p.strip())


_DISTS = ("uniform", "loguniform")

#: A source that is citable but not indexed in PubMed must say so in these words, so that the
#: audit can list every such entry rather than a non-PubMed source passing as an indexed one.
NO_PUBMED_ID = "NO PUBMED ID"


def _traceable(source: str) -> bool:
    return "PMID" in source or source.startswith(NO_PUBMED_ID)


def _check(e: Entry) -> None:
    """Refuse an entry whose kind does not match what it carries. Runs at import."""
    def bad(msg: str) -> None:
        raise LedgerDefect(f"ledger entry {e.key!r}: {msg}")

    if not e.statement.strip():
        bad("no statement")
    if e.counted:
        if e.n is None or e.n <= 0 or e.k < 0 or e.k > e.n:
            bad("a count needs 0 <= k <= n and n > 0")
        if e.value is not None:
            bad("a counted proportion stores k and n only; the fraction is computed")
    if (e.lo is None) != (e.hi is None):
        bad("lo and hi come together")
    if e.lo is not None and not e.lo <= e.hi:
        bad("lo must not exceed hi")
    if (e.lo is not None) and e.spread is None:
        bad("a range must say what it is: variation between dogs, or uncertainty about the centre")
    if e.spread is not None and e.lo is None:
        bad("only a range has a spread")
    if e.dist is not None and e.dist not in _DISTS:
        bad(f"unknown distribution {e.dist!r}")

    if e.kind is Kind.MEASURED:
        if not e.population.measured_here:
            bad("MEASURED is reserved for dogs with the disease this line covers; "
                "this population is something else, so the entry is a TRANSFER")
        if not _traceable(e.source):
            bad("a measurement needs a PubMed identifier, or a citable source marked "
                f"{NO_PUBMED_ID!r} so the audit can list it")
        if e.value is None and not e.counted:
            bad("a measurement needs a value or a count")
    elif e.kind is Kind.TRANSFERRED:
        if e.population.measured_here:
            bad("this population IS the line's own; the entry should be MEASURED")
        if e.direction is None or not e.transfer_note.strip():
            bad("a transfer needs a direction and a written reason for it")
        if not _traceable(e.source):
            bad("a transfer needs a PubMed identifier, or a citable source marked "
                f"{NO_PUBMED_ID!r} so the audit can list it")
        if e.value is None and not e.counted and e.lo is None:
            bad("a transfer needs a value, a count or a range")
        if e.value is None and not e.counted and e.dist is None:
            bad("a transfer given only as a range needs a distribution")
        if e.flatters_at_face_value and e.lo is None:
            bad("its face value would flatter the programme, so it must carry a range whose "
                "unflattering end the verdicts are computed with")
    elif e.kind is Kind.DERIVED:
        if e.formula is None or not e.inputs:
            bad("a derived entry needs a formula and its inputs")
        if e.value is not None or e.counted:
            bad("a derived entry never stores a typed result")
    elif e.kind is Kind.PRIOR:
        if e.lo is None or e.dist is None:
            bad("a prior needs a range and a distribution")
        if e.value is not None or e.counted:
            bad("a prior stores its range; its centre is computed")
    elif e.kind is Kind.CLASS_ASSUMPTION:
        if e.value is None or e.lo is None:
            bad("a class assumption needs a value and a range")
        if "class" not in e.statement.lower():
            bad("a class assumption must name the class in its statement")
    elif e.kind is Kind.CONVENTION:
        if e.value is None:
            bad("a convention needs a value")


class Ledger:
    """A set of entries plus the three ways of reading one: central, conservative, sampled."""

    def __init__(self) -> None:
        self._entries: dict[str, Entry] = {}

    # ---- construction -----------------------------------------------------------------------
    def add(self, e: Entry) -> None:
        if e.key in self._entries:
            raise LedgerDefect(f"ledger key {e.key!r} defined twice")
        _check(e)
        self._entries[e.key] = e

    # ---- lookup -----------------------------------------------------------------------------
    def entry(self, key: str) -> Entry:
        try:
            return self._entries[key]
        except KeyError:
            raise UnknownLedgerKey(
                f"{key!r} is not in the blood ledger. A number that is not in the ledger does "
                "not exist on this line; add it with its population and source, or correct the "
                "name.") from None

    def keys(self) -> tuple:
        return tuple(self._entries)

    def __contains__(self, key: str) -> bool:
        return key in self._entries

    # ---- reading ----------------------------------------------------------------------------
    def _centre(self, e: Entry) -> float:
        if e.counted:
            return e.k / e.n
        if e.value is not None:
            return e.value
        if e.dist == "loguniform":
            return math.sqrt(e.lo * e.hi)
        return (e.lo + e.hi) / 2

    def value(self, key: str, overrides: Optional[Mapping[str, float]] = None,
              mode: str = "central") -> float:
        """Read a number. `mode` is 'central' or 'conservative'; it propagates through formulas.
        `overrides` replaces base entries for one evaluation (a Monte Carlo draw)."""
        if mode not in ("central", "conservative"):
            raise ValueError(f"unknown mode {mode!r}")
        e = self.entry(key)
        if overrides and key in overrides:
            return overrides[key]
        if e.kind is Kind.DERIVED:
            return e.formula(lambda k: self.value(k, overrides, mode))
        if mode == "conservative":
            return self._conservative_base(e)
        return self._centre(e)

    def conservative(self, key: str, overrides: Optional[Mapping[str, float]] = None) -> float:
        """The value a verdict is computed with: the unflattering end of whatever the entry can
        honestly claim."""
        return self.value(key, overrides, mode="conservative")

    def _conservative_base(self, e: Entry) -> float:
        if e.role not in HIGHER_FLATTERS:
            return self._centre(e)
        low_end = HIGHER_FLATTERS[e.role]
        if e.lo is not None:
            return e.lo if low_end else e.hi
        if e.counted:
            q = self.value("chance_quantile")
            return _beta_quantile(e.k, e.n, 1 - q if low_end else q)
        return self._centre(e)

    def sample(self, rng) -> dict:
        """One joint draw of every base entry that carries uncertainty of its own."""
        draw = {}
        for key, e in self._entries.items():
            if e.kind in (Kind.DERIVED, Kind.CONVENTION):
                continue
            if e.lo is not None and e.dist is not None:
                if e.dist == "loguniform":
                    draw[key] = math.exp(rng.uniform(math.log(e.lo), math.log(e.hi)))
                else:
                    draw[key] = rng.uniform(e.lo, e.hi)
            elif e.counted:
                draw[key] = float(rng.beta(e.k + _HALF, e.n - e.k + _HALF))
            elif e.lo is not None:
                draw[key] = rng.uniform(e.lo, e.hi)
        return draw

    # ---- audit ------------------------------------------------------------------------------
    def audit(self) -> list:
        """Defects that construction cannot see because they need the whole ledger."""
        out = []
        for key, e in self._entries.items():
            if e.kind is Kind.DERIVED:
                seen = []

                def get(k, _seen=seen):
                    _seen.append(k)
                    return self.value(k)
                try:
                    e.formula(get)
                except UnknownLedgerKey as err:
                    out.append(f"{key}: formula reads a missing key ({err})")
                    continue
                if set(seen) != set(e.inputs):
                    out.append(f"{key}: declares inputs {sorted(e.inputs)} but reads {sorted(set(seen))}")
            if e.role in HIGHER_FLATTERS and _at_the_edge_of_its_support(e):
                # A count of none-of-n, or all-of-n, sits ON the boundary of what a share can be,
                # so NO reading lies further in the unflattering direction than the point estimate
                # and the posterior quantile necessarily falls on the other side of it. That is a
                # property of the arithmetic, not a defect in the entry, and the exemption is
                # deliberately narrow: it applies only to a boundary count, and the quantile must
                # still sit between the point estimate and a half, which the check below holds.
                c = self.conservative(key)
                edge = 0.0 if e.k == 0 else 1.0
                if not min(edge, 0.5) <= c <= max(edge, 0.5):
                    out.append(f"{key}: boundary count read as {c:g}, outside its own posterior")
            elif e.role in HIGHER_FLATTERS:
                c, v = self.conservative(key), self.value(key)
                if HIGHER_FLATTERS[e.role] and c > v * (1 + _TOL):
                    out.append(f"{key}: conservative value {c:g} is MORE flattering than central {v:g}")
                if not HIGHER_FLATTERS[e.role] and c < v * (1 - _TOL):
                    out.append(f"{key}: conservative value {c:g} is MORE flattering than central {v:g}")
        return out

    def census(self) -> dict:
        counts = {k: 0 for k in Kind}
        for e in self._entries.values():
            counts[e.kind] += 1
        return counts

    def for_a_verdict(self, key: str) -> float:
        """The value a verdict is computed with. Where a range is uncertainty about the centre,
        that is its unflattering end, because nobody has pinned the number down. Where it is
        variation between dogs, it is the measured centre, because the spread is a population the
        programme has to work across and is reported as a sensitivity rather than compounded into
        every other input at once."""
        e = self.entry(key)
        if e.spread is Spread.BETWEEN_INDIVIDUALS and e.role not in MUST_HOLD_IN_EVERY_DOG:
            return self._centre(e)
        return self.conservative(key)

    def ranges_by_what_they_mean(self) -> dict:
        out = {s: [] for s in Spread}
        for key, e in self._entries.items():
            if e.spread is not None:
                out[e.spread].append(key)
        return out

    def sources_without_a_pubmed_id(self) -> tuple:
        """Entries resting on a citable source that PubMed does not index. Listed rather than
        hidden: a reader checking the record needs to know which figures cannot be looked up the
        usual way."""
        return tuple(k for k, e in self._entries.items() if e.source.startswith(NO_PUBMED_ID))

    def flattering_transfers(self) -> tuple:
        """Every transfer whose face value would flatter, i.e. where `conservative()` differs
        from the stated figure by construction."""
        return tuple(k for k, e in self._entries.items() if e.flatters_at_face_value)


_HALF = 0.5          # Jeffreys prior for a counted proportion
_TOL = 1e-9          # numerical tolerance for the monotonicity audit


def _at_the_edge_of_its_support(e: "Entry") -> bool:
    """A counted entry whose count is none of n or all of n."""
    return bool(e.counted) and e.lo is None and e.k in (0, e.n)


def _beta_quantile(k: int, n: int, q: float) -> float:
    from scipy.stats import beta
    return float(beta.ppf(q, k + _HALF, n - k + _HALF))


LEDGER = Ledger()


def L(key: str) -> float:
    """Central value of a ledger entry. Raises on an unknown key."""
    return LEDGER.value(key)


# ---- short constructors -------------------------------------------------------------------------
def _pop(species, disease, cohort) -> Population:
    return Population(species, disease, cohort)


def _split(v):
    """A (k, n) tuple is a count; anything else is a plain value."""
    if isinstance(v, tuple):
        return None, v[0], v[1]
    return v, None, None


def measured(key, v, unit, role, disease, cohort, source, statement, qualifier="", lo=None, hi=None,
             dist=None, spread=None):
    value, k, n = _split(v)
    LEDGER.add(Entry(key, Kind.MEASURED, role, unit, _pop(Species.DOG, disease, cohort), source,
                     statement, qualifier, value, k, n, None, "", lo, hi, dist, spread))


def transferred(key, v, unit, role, species, disease, cohort, source, statement, direction, why,
                qualifier="", lo=None, hi=None, dist=None, spread=None):
    value, k, n = _split(v)
    LEDGER.add(Entry(key, Kind.TRANSFERRED, role, unit, _pop(species, disease, cohort), source,
                     statement, qualifier, value, k, n, direction, why, lo, hi, dist, spread))


def derived(key, unit, role, inputs, formula, statement):
    LEDGER.add(Entry(key, Kind.DERIVED, role, unit, _pop(Species.NONE, Disease.NONE, "computed"),
                     "", statement, inputs=tuple(inputs), formula=formula))


def prior(key, lo, hi, dist, unit, role, statement, source=""):
    LEDGER.add(Entry(key, Kind.PRIOR, role, unit, _pop(Species.NONE, Disease.NONE, "stated prior"),
                     source, statement, lo=lo, hi=hi, dist=dist,
                     spread=Spread.UNCERTAIN_CENTRE))


def convention(key, value, unit, statement, role=Role.METHOD):
    LEDGER.add(Entry(key, Kind.CONVENTION, role, unit,
                     _pop(Species.NONE, Disease.NONE, "definition"), "", statement, value=value))


def class_assumption(key, value, lo, hi, unit, role, source, statement):
    LEDGER.add(Entry(key, Kind.CLASS_ASSUMPTION, role, unit,
                     _pop(Species.NONE, Disease.NONE, "drug class"), source, statement,
                     value=value, lo=lo, hi=hi, spread=Spread.UNCERTAIN_CENTRE))


DOG, HUMAN, MOUSE = Species.DOG, Species.HUMAN, Species.MOUSE
FLOOR, CEILING, EQUAL, UNSIGNED = (Direction.FLOOR, Direction.CEILING, Direction.EQUAL,
                                   Direction.UNSIGNED)
D = Disease

# =================================================================================================
# 1. CONVENTIONS AND METHOD PARAMETERS
# =================================================================================================
convention("horizon_years", 10, "years",
           "The durability target, in the owner's words: 'looking for 10+ years of durability'.")
convention("days_per_year", 365.25, "days", "Mean length of a year.")
convention("hours_per_day", 24, "hours", "Hours in a day, for reading a doubling time.")
convention("microlitres_per_millilitre", 1000, "uL/mL", "Unit conversion.")
convention("reference_body_mass_kg", 30, "kg",
           "Reference dog for burden arithmetic only. Burden scales linearly with body mass, so "
           "this moves every burden together and no verdict rests on it. Chosen because "
           "retriever-sized dogs are over-represented in this disease (6 of 25 acute lymphoid "
           "cases were Golden Retrievers, PMID 19691647).")
convention("chance_quantile", 0.90, "probability",
           "One-sided posterior quantile at which a counted proportion enters a verdict. A method "
           "parameter, the same one the other lines' chance-constrained programmes use.")
transferred(
    "anti_enzyme_antibodies_after_repeat_dosing", (4, 7), "share of dogs", Role.PREVALENCE,
    Species.DOG, Disease.NODAL_MIXED,
    "dogs with lymphoid neoplasia on repeated E. coli asparaginase",
    "PMID 23253146",
    "Plasma antibodies against the bacterial enzyme in 4 of 7 dogs after repeated doses, and in 3 "
    "of 10 after a single injection, by an assay whose positive plasma could immunoprecipitate "
    "enzyme activity; naive dogs were negative.",
    Direction.EQUAL,
    "Another canine lymphoid neoplasm, dosed the same way with the same bacterial enzyme. The "
    "antibody response is to the DRUG, not to the tumour, so the tumour's lineage does not enter "
    "it; what would change it is the dog's own immune competence, and the acute disease is if "
    "anything more marrow-suppressed, which pushes the rate DOWN rather than up. Read as equal. "
    "The repeat-dosing figure is used rather than the single-dose 3 of 10, because every programme "
    "on this line gives the enzyme more than once.",
    qualifier="Seven dogs.", lo=0.18, hi=0.90, spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "enzyme_kill_kept_against_antibodies_pegylated", 0.5, "fraction of kill kept", Role.KILL,
    Species.DOG, Disease.NODAL_MIXED,
    "plasma from the same antibody-positive dogs, tested against both formulations",
    "PMID 23253146",
    "The same antibodies showed REDUCED BINDING to the PEGylated formulation of the enzyme.",
    Direction.FLOOR,
    "The paper reports the direction -- reduced binding to the PEGylated drug -- and not a "
    "fraction, so the fraction is a prior and only its SIGN is measured. Carried as a floor at half "
    "the kill, because the measurement says the escape is PARTIAL against this formulation and the "
    "catalogue's enzyme IS the PEGylated one. Before this the antibody escape abolished the "
    "enzyme's kill outright in every dog, which is part of what made the model predict that no "
    "programme containing the enzyme could ever produce a remission.",
    qualifier="A direction, not an effect size. The fraction is swept.",
    lo=0.2, hi=0.9, spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "efflux_pump_at_diagnosis_dogs", (30, 91), "share of dogs", Role.PREVALENCE,
    Species.DOG, Disease.NODAL_MIXED,
    "91 dogs with lymphoma, retrospective and prospective series combined, stained for the pump",
    "PMID 8646690",
    "The pump was NEGATIVE in 61 of 91 dogs: 16 had strong staining in more than half the malignant "
    "cells and 14 in a tenth to a half of them. Expression was much higher AFTER relapse than before "
    "treatment (83 per cent against 25 per cent by one antibody, 73 against 27 by another).",
    Direction.EQUAL,
    "This replaces a HUMAN figure that was being charged to every dog. The entry used until now was "
    "the 71 per cent measured in ELDERLY HUMAN acute lymphoid leukaemia, and reading it at its "
    "unflattering end charged seven dogs in ten with the pump; the dog figure at diagnosis is three "
    "in ten. A dog measurement in a canine lymphoid neoplasm, on the drugs this line uses, beats a "
    "human cohort transfer whatever direction the transfer carried. The acute disease is a "
    "different presentation of lymphoid malignancy, so this is still a transfer, but it is a "
    "transfer within the species and within the drug class.",
    qualifier="Counting both the strong and the partial staining as positive, which is the "
              "unflattering reading of a three-way score.",
    lo=0.24, hi=0.43, spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "efflux_kill_kept_dogs", 225 / 367, "fraction of kill kept", Role.KILL,
    Species.DOG, Disease.NODAL_MIXED,
    "the same 91 dogs, pump-positive against pump-negative before treatment",
    "PMID 8646690",
    "Median overall survival 225 days with the pump expressed before treatment against 367 days "
    "without it.",
    Direction.FLOOR,
    "A FLOOR on the fraction of kill kept, derived rather than read off: if survival goes as the "
    "reciprocal of the net rate, the pump-positive dogs ran at 225/367 = 0.61 of the net rate, and "
    "since the net rate is the kill MINUS the growth bar, the kill itself must have been kept at "
    "more than 0.61. The figure replaces a generic partial-escape prior whose unflattering end was "
    "0.10, i.e. a pump that removed nine tenths of every anthracycline and vinca kill in seven dogs "
    "out of ten -- an assumption with no measurement behind it, in the direction that makes every "
    "programme fail, which is the kind of input another line warned this morning goes unchallenged "
    "because it never flatters. A SECOND canine series is a measured negative on the same question: "
    "in 63 dogs on a doxorubicin-based protocol, transporter expression in the pre-treatment sample "
    "was NOT predictive of the first disease-free interval or of overall survival (PMID 25475167), "
    "which if anything puts the kept fraction higher than this floor.",
    qualifier="A floor, not a value. Derived from survival medians, not from a kill measurement.",
    lo=0.613, hi=1.0, spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "p53_kill_kept_dogs", 67 / 264, "fraction of kill kept", Role.KILL,
    Species.DOG, Disease.NODAL_MIXED,
    "43 dogs with untreated high-grade lymphoma, 7 carrying a p53 mutation",
    "PMID 26678182",
    "Response after induction 33 per cent with a p53 mutation against 88 per cent without it, and "
    "median survival 67 days against 264 days. The mutation was present in 7 of 43 untreated dogs.",
    Direction.FLOOR,
    "Derived the same way as the pump: a survival ratio of 67/264 = 0.25 bounds the kept fraction "
    "from BELOW, because the net rate is the kill minus the growth bar. Canine, untreated at "
    "sampling, and on the same drug classes. Carried in place of the generic partial-escape prior "
    "for the p53 tag.",
    qualifier="A floor. Seven dogs carried the mutation.",
    lo=67 / 264, hi=1.0, spread=Spread.UNCERTAIN_CENTRE)
measured(
    "orr_vincristine_prednisone", (8, 21), "share of dogs", Role.RESPONSE,
    Disease.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED,
    "21 dogs with the acute lymphoid or undifferentiated disease given vincristine and prednisone",
    "PMID 6579048",
    "Any response, complete or partial, in 8 of 21 dogs: 4 complete and 4 partial.",
    qualifier="The same 21 dogs as the complete-remission figure; this is the wider endpoint.")
convention(
    "course_days_provisional", 180.0, "days",
    "How long a programme is allowed to run while clearing the disease, pending the toxicity gate. "
    "PROVISIONAL AND NOT A RESULT: the whole-course toxicity budget is what sets this, and until "
    "that module exists the figure is a stand-in chosen because it spans the induction and "
    "consolidation of every protocol in this disease's own cohorts. Any verdict that turns on it is "
    "not a verdict yet.",
    role=Role.METHOD)
convention(
    "route_sets_searched_at_most", 400000, "sets",
    "A ceiling on how many mechanism sets the cheapest-first search may open before giving up, so "
    "that a search which cannot finish says so instead of running forever. In practice the search "
    "settles in tens of sets, because cost is additive and the cheapest qualifying set is found "
    "first.",
    role=Role.METHOD)
convention(
    "calibration_confidence", 0.95, "probability",
    "The level of the exact binomial interval each measured response rate is read as. Conventional, "
    "and stated because a measured rate on twenty-one dogs is an interval rather than a point.",
    role=Role.METHOD)
convention(
    "calibration_multiple_lowest", 0.2, "multiples of the growth bar",
    "The bottom of the range of potency multiples the calibration scans. Below it an agent kills at "
    "a fifth of the rate the disease grows, which no cohort in this disease is consistent with.",
    role=Role.METHOD)
convention(
    "calibration_multiple_highest", 60.0, "multiples of the growth bar",
    "The top of the range scanned. Chosen well above anything the data support so that the scan "
    "shows the model saturating rather than stopping at the edge of its own grid.",
    role=Role.METHOD)
convention(
    "calibration_grid_points", 24, "points",
    "How many multiples the scan tests, spaced logarithmically. The modelled share is a step "
    "function of the multiple, so the grid locates the steps rather than measuring a curve.",
    role=Role.METHOD)
convention(
    "access_radiation_no_barrier", 1.0, "fraction of the dose delivered",
    "Total-body irradiation reaches the spinal fluid, the brain and the eye in full, because a "
    "photon beam has no barrier to cross. THIS IS A SEPARATE KEY FROM `access_systemic` ON PURPOSE. "
    "The conditioning agent was borrowing the systemic key for all four of those compartments, and "
    "`access_systemic` is a statement about blood-borne drug reaching tissue with no barrier -- an "
    "argument that says nothing about the brain. The figure is the same; the argument is not, and "
    "this project has already recorded one case where an access figure travelled on an argument "
    "that did not license it. A reader of the route table must be able to see which claim is being "
    "made. What radiation does NOT escape is its toxicity, which is charged in the whole-course "
    "budget wherever the beam lands.",
    role=Role.ACCESS)
transferred(
    "graft_clears_the_marrow_in_first_remission", (8, 10), "share of dogs", Role.RESPONSE,
    Species.DOG, Disease.NODAL_B,
    "dogs grafted from a tissue-matched littermate while in first remission, after 2 x 4 Gy",
    "PMID 35789057",
    "Of the TEN dogs that had not relapsed before transplant, EIGHT LIVED PAST FOUR YEARS; every "
    "dog that lived past two years lived past four. One died of its disease and one died soon "
    "after discharge of presumed gastric dilatation-volvulus, which is why the paper's own figure "
    "is 89 per cent, 8 of 9. Transplant-related deaths were 2 of 15 over the whole series and BOTH "
    "were among the five dogs NOT in remission at transplant.",
    Direction.EQUAL,
    "THE ONLY MEASURED RESULT IN THIS PROJECT AT THE TEN-YEAR END OF THE QUESTION, and it must not "
    "be discarded because ten dogs are too few to fit a curve to -- another line set a measured "
    "cure fraction to zero for exactly that reason and then predicted 78 per cent recurrence "
    "against 76 of 350 observed. The transfer is from canine nodal B-cell disease. The MECHANISM is "
    "replacement of the marrow compartment by donor haematopoiesis, which is if anything better "
    "matched to a marrow-and-blood disease than to a nodal one, so the direction is at worst equal "
    "and arguably favourable. What does NOT transfer is the brain: replacement is not access, and "
    "the brain's resident scavenger cell is self-renewing rather than marrow-derived.",
    qualifier="TEN DOGS, AND THE DENOMINATOR MUST BE THE SAME ONE THE RISK IS READ ON. This entry "
              "stood at 8 of 9 (interval 0.5175-0.9972) while the transplant's own mortality had "
              "already been corrected to the ten-dog cohort -- so the risk was read on ten "
              "(0.300 rather than 0.333) and the benefit on nine (0.52 rather than 0.444), and "
              "BOTH of those are the flattering choice. One cohort, one denominator: ten dogs "
              "that had not relapsed, eight past four years, exact interval 0.4439-0.9748. Nine "
              "is ten minus the dog that died after discharge, which is the same circularity as "
              "the thirteen this line already rejected, one step further on. Of the two failures "
              "one died OF ITS DISEASE, a failure of this very endpoint; the other died of a "
              "twisted stomach, counted here because excluding it is what makes the denominator "
              "nine.",
    lo=0.4439, hi=0.9748, spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "graft_effect_kept_under_its_protective_drugs", 1.0, "fraction of effect kept", Role.KILL,
    Species.DOG, Disease.NODAL_B,
    "the same ten dogs grafted in first remission, all of them on immunosuppression",
    "PMID 35789057",
    "The eight-of-nine result was obtained WITH the drugs given to prevent graft disease running, "
    "not without them.",
    Direction.FLOOR,
    "A FLOOR OF ONE, which is to say the escape takes nothing away from the figure this line uses, "
    "because the figure was measured while the escape was operating. This is not optimism about "
    "immunosuppression; it is refusing to charge a cost twice. Any programme that lengthens or "
    "intensifies immunosuppression beyond that protocol must re-derive this, and the haploidentical "
    "series is the warning -- six months of double immunosuppression, 12 of 17 alive past thirty "
    "days.",
    qualifier="The effect and the escape were measured together, so they cannot be separated; what "
              "is stated is that the published result already includes it.")
convention(
    "dog_type_floor", 0.01, "share of dogs",
    "How common a combination of standing resistance mechanisms has to be before a programme is "
    "required to close it. A standing escape is a fact about THE DOG -- its disease either carries "
    "the mechanism or it does not -- and its measured prevalence is a share of DOGS, not a share of "
    "cells within one dog. Charging every dog with every mechanism ever reported in this disease "
    "produces a combination that occurs in about one dog in twenty-five thousand, which is the "
    "flat worst-case corner this project has twice recorded as not being a state anything occupies. "
    "One in a hundred is the floor used, it is stated here rather than buried, and it is swept.",
    role=Role.METHOD)
convention("reachable_at_expected_cells", 1, "cells",
           "A route is called reachable when the expected number of cells carrying every lesion "
           "in it is at least one.")
convention("substitutions_per_base", 3, "count",
           "A given base can change to three others, so one specific change is a third of the "
           "per-base rate.")

# =================================================================================================
# 2. HOW MUCH DISEASE THERE IS  (role BURDEN: higher is harder)
# =================================================================================================
transferred(
    "blood_volume_ml_per_kg", 89.8, "mL/kg", Role.BURDEN, DOG, D.HEALTHY,
    "healthy dogs; 51Cr/59Fe ratio method, mean 89.8 SD 6.8; the Evans blue method on the same "
    "dogs read higher, 98.9 SD 10.6",
    "PMID 2607738; doi 10.1292/jvms1939.51.855",
    "Blood volume of the dog, 89.8 mL per kg.",
    UNSIGNED,
    "Healthy dogs, not dogs with this disease. In an anaemic dog red-cell mass falls and plasma "
    "volume rises, so total volume is roughly kept; the sign of what is left is not known. Range "
    "is the mean plus and minus two standard deviations.",
    lo=76.2, hi=103.4, dist="uniform", spread=Spread.BETWEEN_INDIVIDUALS)
measured(
    "blasts_per_uL_lymphoid", 73500, "cells/uL", Role.BURDEN, D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED,
    "50 dogs, three US teaching hospitals, 1989-2014",
    "PMID 27402031; doi 10.1111/vco.12251 (full text)",
    "Median circulating blast count at presentation, 73,500 per microlitre.",
    qualifier="From the full text, not the abstract. A median over dogs that presented ILL, so it "
              "describes overt disease and says nothing about early detection. The cohort has no "
              "myeloid cases.")
measured(
    "blasts_per_uL_myeloid", 35700, "cells/uL", Role.BURDEN, D.ACUTE_MYELOID,
    "35 dogs, 2007-2015; 85% had countable circulating blasts; individual range 300 to 276,500",
    "PMID 29239119; doi 10.1111/vco.12377",
    "Median circulating blast count at presentation, 35,700 per microlitre.",
    qualifier="Overt disease. The individual range spans three orders of magnitude.")
prior(
    "whole_body_over_circulating", 1, 10, "loguniform", "ratio", Role.BURDEN,
    "Whole-body blast number divided by the circulating number. The lower end, 1, is arithmetic "
    "(blood alone). The upper end allows marrow, spleen, liver and nodes together to hold ten "
    "times the circulating pool. No whole-body blast mass has been measured in a dog with this "
    "disease, so this is a stated prior and it is swept.")
derived(
    "circulating_blasts_overt", "cells", Role.BURDEN,
    ("blasts_per_uL_lymphoid", "microlitres_per_millilitre", "blood_volume_ml_per_kg",
     "reference_body_mass_kg"),
    lambda g: (g("blasts_per_uL_lymphoid") * g("microlitres_per_millilitre")
               * g("blood_volume_ml_per_kg") * g("reference_body_mass_kg")),
    "Circulating blasts in the reference dog at the median presenting count: count per "
    "microlitre x microlitres per millilitre x blood volume per kg x body mass. A floor for the "
    "whole-body number, since marrow and organs add to it.")
derived(
    "burden_overt_cells", "cells", Role.BURDEN,
    ("circulating_blasts_overt", "whole_body_over_circulating"),
    lambda g: g("circulating_blasts_overt") * g("whole_body_over_circulating"),
    "Whole-body blast number at overt presentation: the circulating number times the "
    "whole-body ratio.")
prior(
    "burden_early_cells", 1e9, 1e11, "loguniform", "cells", Role.BURDEN,
    "Whole-body blast number at EARLY detection, the owner's standing assumption. Upper end: the "
    "defining threshold of the disease (20% blasts, the criterion of PMID 29239119) reached in "
    "blood and marrow that are not yet effaced. Lower end: disease found on a routine blood "
    "count at around one blast in a hundred white cells. No screening study exists in dogs, so "
    "this is a stated prior; verdicts are reported across it as a state, not at one point.")

# =================================================================================================
# 3. WHICH LINEAGE  (role PREVALENCE; the cohorts disagree, which is why no verdict is gated on it)
# =================================================================================================
measured("typed_B_bennett", (5, 37), "fraction", Role.PREVALENCE,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "37 of 50 dogs with a lineage result",
         "PMID 27402031; doi 10.1111/vco.12251 (full text)",
         "B lineage in 5 of the 37 dogs typed.")
measured("typed_T_bennett", (15, 37), "fraction", Role.PREVALENCE,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "37 of 50 dogs with a lineage result",
         "PMID 27402031; doi 10.1111/vco.12251 (full text)",
         "T lineage in 15 of the 37 dogs typed.")
measured("typed_undifferentiated_bennett", (17, 37), "fraction", Role.PREVALENCE,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "37 of 50 dogs with a lineage result",
         "PMID 27402031; doi 10.1111/vco.12251 (full text)",
         "No lineage could be assigned in 17 of the 37 dogs typed.")
measured("B_of_lymphoid_tasca", (47, 51), "fraction", Role.PREVALENCE, D.ACUTE_LYMPHOID,
         "51 acute lymphoid cases from 210 dogs typed by flow cytometry, one Italian laboratory",
         "PMID 19171020; doi 10.1111/j.1939-165X.2008.00099.x",
         "B phenotype in 47 of 51 acute lymphoid cases.",
         qualifier="Ten-antibody panel; the opposite split from the US cohort above.")
measured("myeloid_share_tasca", (33, 84), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "84 acute cases (51 lymphoid, 33 myeloid) among 210 dogs",
         "PMID 19171020; doi 10.1111/j.1939-165X.2008.00099.x",
         "Myeloid in 33 of 84 acute cases.")
measured("myeloid_share_adam", (22, 47), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "47 acute cases (25 lymphoid, 22 myeloid) among 64 confirmed cases, United Kingdom",
         "PMID 19691647; doi 10.1111/j.1476-5829.2009.00189.x",
         "Myeloid in 22 of 47 acute cases.")
measured("myeloid_share_miller", (30, 44), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "44 cases grouped as myeloid (30) or lymphoblastic (14)",
         "PMID 42487290; doi 10.1111/vcp.70134",
         "Myeloid in 30 of 44 cases.",
         qualifier="A study of an analyser cytogram, not an epidemiological sample.")
measured("meets_neither_criterion_harris", (13, 45), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "45 CD34-positive acute cases with RNA counting; 15 met lymphoid criteria, 15 myeloid",
         "PMID 35491468; doi 10.1111/vco.12825",
         "13 of 45 CD34-positive acute cases met neither the lymphoid nor the myeloid "
         "flow-cytometry criterion.",
         qualifier="12 of those 13 clustered with the lymphoid group by gene expression.")

# =================================================================================================
# 4. WHAT STANDARD CARE ACHIEVES  (role COMPARATOR: higher is harder to beat)
# =================================================================================================
measured("soc_median_survival_lymphoid_days", 55, "days", Role.COMPARATOR,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED,
         "36 dogs given cytotoxic chemotherapy; individual range 1 to 300 days",
         "PMID 27402031; doi 10.1111/vco.12251",
         "Median survival with treatment, 55 days.",
         qualifier="No myeloid cases. Nobody in the cohort reached one year.")
measured("soc_longest_survival_lymphoid_days", 300, "days", Role.COMPARATOR,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "36 treated dogs",
         "PMID 27402031; doi 10.1111/vco.12251",
         "Longest survival among treated dogs, 300 days.")
measured("soc_response_lymphoid", (23, 36), "fraction", Role.COMPARATOR,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "36 treated dogs",
         "PMID 27402031; doi 10.1111/vco.12251",
         "Complete or partial response in 23 of 36 treated dogs.")
measured("soc_remission_median_days", 56, "days", Role.COMPARATOR,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "23 responders; individual range 9 to 218 days",
         "PMID 27402031; doi 10.1111/vco.12251",
         "Median duration of first response, 56 days.")
measured("untreated_median_survival_days", 7.5, "days", Role.COMPARATOR,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "6 untreated and 8 palliatively treated dogs",
         "PMID 27402031; doi 10.1111/vco.12251",
         "Median survival without cytotoxic treatment, 7.5 days.")
measured("soc_median_survival_myeloid_days", 19, "days", Role.COMPARATOR, D.ACUTE_MYELOID,
         "34 dogs with follow-up; individual range 1 to 121 days",
         "PMID 29239119; doi 10.1111/vco.12377",
         "Median survival from diagnosis, 19 days.",
         qualifier="Mixed treatments. Haematological response was documented in only 3 dogs, "
                   "which lived 62, 103 and 121 days.")
measured("soc_longest_survival_myeloid_days", 121, "days", Role.COMPARATOR, D.ACUTE_MYELOID,
         "34 dogs with follow-up", "PMID 29239119; doi 10.1111/vco.12377",
         "Longest survival, 121 days.")
measured("soc_median_survival_myeloid_second_cohort_days", 6, "days", Role.COMPARATOR,
         D.ACUTE_MYELOID, "28 dogs classified as acute myeloid among 70 with myeloid neoplasia",
         "PMID 39291964; doi 10.1177/03009858241277982",
         "Kaplan-Meier median survival, 6 days.",
         qualifier="A pathology-database cohort; treatment not standardised.")

# =================================================================================================
# 5. THE MARROW BEFORE TREATMENT  (role HARM: the reserve the disease has already spent)
# =================================================================================================
measured("anaemia_at_presentation", (34, 50), "fraction", Role.HARM,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "50 dogs",
         "PMID 27402031; doi 10.1111/vco.12251 (full text)", "Anaemia in 34 of 50 at presentation.")
measured("thrombocytopenia_at_presentation", (43, 50), "fraction", Role.HARM,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "50 dogs",
         "PMID 27402031; doi 10.1111/vco.12251 (full text)",
         "Thrombocytopenia in 43 of 50 at presentation.")
measured("neutropenia_at_presentation", (11, 50), "fraction", Role.HARM,
         D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "50 dogs",
         "PMID 27402031; doi 10.1111/vco.12251 (full text)",
         "Neutropenia in 11 of 50 at presentation.",
         qualifier="A second laboratory found neutropenia in 64% to 78% of acute cases "
                   "(PMID 19171020), so this cohort is the low end.")
measured("neutropenia_at_presentation_high_cohort", 0.78, "fraction", Role.HARM, D.ACUTE_ANY,
         "84 acute cases; the abstract gives 64% to 78% across the lymphoid and myeloid groups",
         "PMID 19171020; doi 10.1111/j.1939-165X.2008.00099.x",
         "Neutropenia in up to 78% of acute cases.", lo=0.64, hi=0.78, dist="uniform",
         spread=Spread.UNCERTAIN_CENTRE)
measured("pancytopenia_myeloid", 0.44, "fraction", Role.HARM, D.ACUTE_MYELOID, "35 dogs",
         "PMID 29239119; doi 10.1111/vco.12377",
         "Pancytopenia in 44% of dogs; bicytopenia in a further 44%.")

# =================================================================================================
# 6. WHERE THE DISEASE IS FOUND  (role PREVALENCE; the site table reads these)
# =================================================================================================
_B = "PMID 27402031; doi 10.1111/vco.12251 (full text)"
_LU = D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED
measured("site_marrow", (26, 27), "fraction", Role.PREVALENCE, _LU, "27 dogs with a marrow sample",
         _B, "Blasts in the marrow in 26 of 27 dogs sampled.")
measured("site_spleen", (25, 33), "fraction", Role.PREVALENCE, _LU, "33 dogs with abdominal imaging",
         _B, "Abnormal spleen in 25 of 33 dogs imaged.")
measured("site_liver", (13, 33), "fraction", Role.PREVALENCE, _LU, "33 dogs with abdominal imaging",
         _B, "Abnormal liver in 13 of 33 dogs imaged.")
measured("site_abdominal_nodes", (19, 33), "fraction", Role.PREVALENCE, _LU,
         "33 dogs with abdominal imaging", _B, "Enlarged abdominal nodes in 19 of 33 dogs imaged.")
measured("site_sternal_mediastinal_nodes", (12, 37), "fraction", Role.PREVALENCE, _LU,
         "37 dogs with thoracic imaging", _B,
         "Enlarged sternal or mediastinal nodes in 12 of 37 dogs imaged.")
measured("site_peripheral_nodes_lymphoid", (27, 50), "fraction", Role.PREVALENCE, _LU, "50 dogs", _B,
         "Peripheral node enlargement in 27 of 50 dogs.",
         qualifier="The cohort EXCLUDED dogs with substantial node enlargement by definition, so "
                   "this understates nodal involvement.")
measured("site_cns_signs_lymphoid", (1, 50), "fraction", Role.PREVALENCE, _LU, "50 dogs", _B,
         "One dog of 50 had spinal involvement needing radiotherapy.",
         qualifier="Clinical recognition only; no dog was screened by spinal-fluid sampling or "
                   "imaging, and median survival was 55 days, so late involvement had no time "
                   "to appear. A floor.")
measured("site_peripheral_nodes_myeloid", 0.74, "fraction", Role.PREVALENCE, D.ACUTE_MYELOID,
         "35 dogs", "PMID 29239119; doi 10.1111/vco.12377",
         "Peripheral node enlargement in 74% of dogs.")
measured("site_mediastinal_mass_myeloid", (9, 20), "fraction", Role.PREVALENCE, D.ACUTE_MYELOID,
         "20 dogs with thoracic radiographs", "PMID 29726055; doi 10.1111/vru.12622",
         "A mediastinal mass in 9 of 20 dogs.")
measured("site_ocular_lesions_myeloid", 0.29, "fraction", Role.PREVALENCE, D.ACUTE_MYELOID,
         "19 acute cases over four years; the number that were myeloid is not in the abstract",
         "PMID 3857221",
         "Ocular lesions in 29% of dogs with the myeloid form.",
         qualifier="The abstract does not say what the lesions were. Haemorrhage from low "
                   "platelets would be counted with infiltration, so this is a ceiling on "
                   "infiltration of the eye, not a measurement of it.")
measured("site_meningeal_enhancement_neuro_series", (3, 4), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "6 dogs presenting with neurological signs; 4 had a complete MRI study",
         "PMID 39091386; doi 10.3389/fvets.2024.1385093",
         "Abnormal meningeal enhancement in 3 of the 4 dogs with a complete MRI study.",
         qualifier="A series SELECTED for neurological presentation. It shows the site is real, "
                   "not how often it is involved.")

# =================================================================================================
# 7. WHAT DRIVES IT  (canine, this disease)
# =================================================================================================
_U = "PMID 18977066; doi 10.1016/j.exphem.2008.09.005"
measured("nras_mutated", (14, 36), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "36 acute cases among 57 dogs sequenced", _U,
         "N-RAS missense mutation in 14 of the 36 acute cases.",
         qualifier="The abstract prints '14 (25%)', which is 14 of all 57 dogs including the "
                   "chronic ones. All 14 were acute, so the acute fraction is 14 of 36.")
measured("kras_mutated", (2, 36), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "36 acute cases among 57 dogs sequenced", _U,
         "K-RAS mutation in 2 dogs, both myeloid.")
measured("flt3_duplication", (3, 36), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "36 acute cases among 57 dogs sequenced", _U,
         "FLT3 internal tandem duplication in 3 dogs, all lymphoid; one more had a missense change.",
         qualifier="A second series found it in 2 of 7 lymphoid cases (PMID 21272320).")
measured("kit_mutated", (3, 36), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "36 acute cases among 57 dogs sequenced", _U, "C-KIT mutation in 3 dogs, all myeloid.")
measured("any_kinase_pathway_mutation", (22, 36), "fraction", Role.PREVALENCE, D.ACUTE_ANY,
         "36 acute cases among 57 dogs sequenced", _U,
         "A RAS, FLT3 or KIT mutation in 61% of acute cases, which is 22 of 36.")
measured("cd80_on_myeloid_blasts", 0.72, "fraction", Role.PREVALENCE, D.ACUTE_MYELOID,
         "39 dogs", "PMID 39224452",
         "CD80, a ligand that regulates T cells, on the blasts of 72% of 39 dogs.")

# =================================================================================================
# 8. HOW FAST AN ESCAPE ARISES  (role ESCAPE_RATE: higher is harder)
# =================================================================================================
transferred(
    "mutations_per_base_per_division", 2.66e-9, "per base per division", Role.ESCAPE_RATE,
    HUMAN, D.HEALTHY, "normal human fibroblasts; the same paper gives 8.1e-9 for the mouse",
    "PMID 28485371; doi 10.1038/ncomms15183 (full text; the figure is not in the abstract)",
    "Somatic mutation rate of normal human cells, 2.66e-9 per base pair per division.",
    FLOOR,
    "Two differences, both pushing UP. Species: yearly somatic mutation rates scale inversely with "
    "lifespan across sixteen mammals (PMID 35418684), and the per-division figure for the mouse in "
    "the same paper is three times the human one, so a dog sits at or above the human value. Cell: "
    "a normal fibroblast is not a blast, and a malignant genome is not more stable than a normal "
    "one. So the human figure is a floor; the measured mouse figure is carried as the upper end for "
    "a clone that has not lost mismatch repair, and loss of mismatch repair is charged separately.",
    lo=2.66e-9, hi=8.1e-9, dist="loguniform", spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "mismatch_repair_loss_fold", None, "fold", Role.ESCAPE_RATE, Species.HUMAN_CELLS,
    D.MIXED_CANCER, "human cancer cell lines lacking MLH1, PMS2 or MSH6, against a proficient line",
    "PMID 9054582; doi 10.1093/carcin/18.1.1",
    "Loss of mismatch repair raised the mutation rate at a reporter gene 50-fold to 750-fold.",
    UNSIGNED,
    "Cell lines of other cancers, not blasts and not canine. The repair pathway is conserved, and "
    "nothing argues the fold should be larger or smaller in a dog. Carried as the whole measured "
    "range and swept; a second line gave 500-fold for substitutions and 2,400-fold for single-base "
    "frameshifts (PMID 9560383), so the top of this range is not generous.",
    lo=50, hi=750, dist="loguniform", spread=Spread.UNCERTAIN_CENTRE)
prior(
    "inactivating_positions_per_gene", 300, 1000, "loguniform", "base positions", Role.ESCAPE_RATE,
    "Number of positions in one gene copy where a single change abolishes function. A property of "
    "genes in general, not of this disease: a typical coding sequence is about 1.3 kilobases and "
    "between a quarter and three quarters of it does not tolerate change. The lymph node line "
    "uses the same approximation for the same reason; it is disease-independent, and is listed as "
    "a shared value in the firewall audit.")
prior(
    "activating_changes_per_gene", 1, 20, "loguniform", "specific changes", Role.ESCAPE_RATE,
    "Number of specific single-base changes that switch one gene ON or block one drug's binding. "
    "Between one (a single gatekeeper change) and about twenty (the activating changes at the "
    "three classic codons of a RAS gene).")
prior(
    "second_copy_loss_per_division", 1e-6, 1e-4, "loguniform", "per division", Role.ESCAPE_RATE,
    "Chance per division of losing the second copy of a gene once the first is inactivated, by "
    "mitotic recombination, deletion or a second mutation. The lower end is the point-mutation "
    "rate for a whole gene; the upper end is the high end quoted for mitotic recombination in "
    "mammalian cells. No measurement in blasts was fetched, so it is a stated prior and swept.")
prior(
    "divisions_per_net_doubling", 1, 10, "loguniform", "ratio", Role.ESCAPE_RATE,
    "Cell divisions needed for each net doubling of the clone: 1 if no daughter cell dies, 10 if "
    "nine in ten do. More divisions mean more chances to mutate. Not measured in dogs with this "
    "disease, so it is a stated prior and swept.")

# =================================================================================================
# 9. HOW OFTEN EACH ESCAPE IS SEEN  (role PREVALENCE; evidence that an escape is real)
# =================================================================================================
def _seen(key, v, species, disease, cohort, source, statement, why, qualifier=""):
    transferred(key, v, "fraction", Role.PREVALENCE, species, disease, cohort, source, statement,
                UNSIGNED, why, qualifier)


_HUMAN_WHY = ("People, not dogs. Used only as evidence that the escape is real and not rare; no "
              "kill, harm or rate is computed from it, so its direction does not reach a verdict.")
_seen("efflux_pump_at_diagnosis_younger", 0.35, HUMAN, D.ACUTE_MYELOID,
      "352 previously untreated adults under 56", "PMID 10419902",
      "The efflux pump was expressed in 35% of patients at diagnosis.", _HUMAN_WHY)
_seen("efflux_pump_at_diagnosis_elderly", 0.71, HUMAN, D.ACUTE_MYELOID,
      "elderly patients at diagnosis", "PMID 9129038",
      "The efflux pump was expressed in 71% of elderly patients; functional efflux in 58%.",
      _HUMAN_WHY)
_seen("nucleoside_transporter_present_at_diagnosis", 0.83, HUMAN, D.ACUTE_MYELOID,
      "123 patients treated with cytarabine", "PMID 12060121; doi 10.1046/j.1365-2141.2002.03538.x",
      "The nucleoside transporter was expressed in 83% at diagnosis, so absent in 17%; its absence "
      "went with shorter disease-free survival.", _HUMAN_WHY)
_seen("nucleotidase_high_at_diagnosis", 0.37, HUMAN, D.ACUTE_MYELOID,
      "123 patients treated with cytarabine", "PMID 12060121; doi 10.1046/j.1365-2141.2002.03538.x",
      "The inactivating nucleotidase was expressed in 37% at diagnosis and went with shorter "
      "survival.", _HUMAN_WHY)
_seen("receptor_acetylase_mutated_at_relapse", 0.183, HUMAN, D.ACUTE_LYMPHOID,
      "relapsed cases sequenced", "PMID 21390130",
      "Mutations of the acetylase that the steroid receptor depends on in 18.3% of relapses.",
      _HUMAN_WHY)
_seen("nucleotidase_mutated_at_relapse_T", (20, 103), HUMAN, D.ACUTE_LYMPHOID_T,
      "103 relapsed T-lineage cases", "PMID 23377281",
      "Activating nucleotidase mutations in 20 of 103 relapsed T-lineage cases.", _HUMAN_WHY)
_seen("nucleotidase_mutated_at_relapse_B", (1, 35), HUMAN, D.ACUTE_LYMPHOID_B,
      "35 relapsed B-lineage cases", "PMID 23377281",
      "Activating nucleotidase mutations in 1 of 35 relapsed B-lineage cases.", _HUMAN_WHY)
_seen("purine_synthesis_mutated_at_relapse", (24, 358), HUMAN, D.ACUTE_LYMPHOID_B,
      "358 relapsed B-lineage cases", "PMID 25962120",
      "Purine-synthesis feedback mutations in 24 of 358 relapsed cases.", _HUMAN_WHY)
_seen("tp53_altered_at_relapse_B", (27, 218), HUMAN, D.ACUTE_LYMPHOID_B,
      "218 relapsed B-lineage cases", "PMID 21747090",
      "TP53 alterations in 27 of 218 relapsed B-lineage cases; over half were gained at relapse.",
      _HUMAN_WHY)
_seen("tp53_altered_at_relapse_T", (3, 47), HUMAN, D.ACUTE_LYMPHOID_T,
      "47 relapsed T-lineage cases", "PMID 21747090",
      "TP53 alterations in 3 of 47 relapsed T-lineage cases.", _HUMAN_WHY)
_seen("relapse_genes_in_early_relapse", 0.65, HUMAN, D.ACUTE_LYMPHOID,
      "relapsed cases grouped by time to relapse", "PMID 31697823",
      "Twelve relapse-enriched resistance genes were mutated in 65% of early relapses "
      "(17% of very early, 32% of late).", _HUMAN_WHY)
_seen("relapsed_after_single_antigen_cell_therapy", (166, 420), HUMAN, D.ACUTE_LYMPHOID_B,
      "420 children and young adults given CD19-directed cell therapy",
      "PMID 35482927; doi 10.1182/bloodadvances.2022007423",
      "166 of 420 treated patients relapsed.", _HUMAN_WHY)
_seen("antigen_negative_among_relapses", (68, 166), HUMAN, D.ACUTE_LYMPHOID_B,
      "166 relapses after CD19-directed cell therapy",
      "PMID 35482927; doi 10.1182/bloodadvances.2022007423",
      "68 of 166 relapses had lost the target antigen.", _HUMAN_WHY)
_seen("lineage_switch_among_relapses", (12, 166), HUMAN, D.ACUTE_LYMPHOID_B,
      "166 relapses after CD19-directed cell therapy",
      "PMID 35482927; doi 10.1182/bloodadvances.2022007423",
      "12 of 166 relapses had switched lineage.", _HUMAN_WHY,
      qualifier="One gene rearrangement was the only risk factor found; its frequency in dogs is "
                "unknown.")
_seen("cd45_negative_B_precursor", (68, 529), HUMAN, D.ACUTE_LYMPHOID_B,
      "529 children, B-precursor, at diagnosis", "PMID 9797079; doi 10.1007/s002770050424",
      "The pan-leukocyte antigen CD45 was absent (under 20% of cells positive) in 68 of 529 "
      "B-precursor cases at diagnosis.", _HUMAN_WHY)
_seen("cd45_negative_T_lineage", (4, 109), HUMAN, D.ACUTE_LYMPHOID_T,
      "109 children, T lineage, at diagnosis", "PMID 9797079; doi 10.1007/s002770050424",
      "CD45 was absent in 4 of 109 T-lineage cases at diagnosis.", _HUMAN_WHY)
_seen("tissue_type_lost_after_half_matched_graft", (5, 17), HUMAN, D.ACUTE_ANY,
      "17 relapses after half-matched transplantation", "PMID 19641204",
      "The mismatched tissue type had been deleted from the blasts in 5 of 17 relapses.",
      _HUMAN_WHY)
_seen("class_two_down_after_graft", (17, 34), HUMAN, D.ACUTE_MYELOID,
      "34 relapses after transplantation", "PMID 30380364",
      "Class II tissue-type molecules were down-regulated in 17 of 34 relapses.", _HUMAN_WHY)
_seen("adhesion_receptor_positive", (15, 25), HUMAN, D.ACUTE_MYELOID,
      "25 patients; five-year survival 100% of the 10 negative and 44.4% of the 15 positive",
      "PMID 12897778; doi 10.1038/nm909",
      "The marrow-adhesion receptor was present on the blasts of 15 of 25 patients.", _HUMAN_WHY)
transferred(
    "enzyme_antibody_after_one_dose", (3, 10), "fraction", Role.ESCAPE_RATE, DOG, D.NODAL_MIXED,
    "10 dogs given one dose of the bacterial enzyme; 4 of 7 after repeated doses",
    "PMID 23253146; doi 10.1111/vco.12014",
    "Antibodies against the asparagine-depleting enzyme in 3 of 10 dogs after a single dose.",
    CEILING,
    "Dogs, but with nodal disease rather than this one. A dog whose marrow is replaced by blasts "
    "makes antibody less readily, not more, so the figure is a ceiling for this line, and taking "
    "it at face value over-charges the escape.")
transferred(
    "graft_not_sustained", (1, 8), "fraction", Role.ESCAPE_RATE, DOG, D.HEALTHY,
    "8 healthy dogs given the astatine-211 anti-CD45 antibody and a tissue-matched graft",
    "PMID 22134165; doi 10.1182/blood-2011-09-380436",
    "Seven of eight dogs kept the donor's blood system long term, so one of eight did not.",
    CEILING,
    "Healthy research dogs with an untouched immune system and no chemotherapy beforehand. A dog "
    "coming out of induction chemotherapy is more immunosuppressed and rejects a graft less "
    "readily, so the figure is a ceiling. In 12 of 12 dogs tested after a matched graft for "
    "nodal disease the donor share was over 95% within two weeks (PMID 35789057).")


# =================================================================================================
# 10. HOW FAST IT GROWS  (role GROWTH: higher is harder. Derived, never typed -- a bare growth
#     literal gating every margin is a defect this project has already shipped once)
# =================================================================================================
prior(
    "remission_depth_fraction", 1e-4, 1e-1, "loguniform",
    "fraction of the burden at which the disease becomes visible again", Role.REMISSION_DEPTH,
    "How far BELOW THE THRESHOLD AT WHICH IT IS SEEN a remission drives the disease. The "
    "denominator matters and is deliberately not the burden at diagnosis: remission and relapse "
    "are both called on the same assay, blasts on a blood and marrow smear, so the ratio between "
    "the burden at remission and the burden at relapse is exactly the number of doublings the "
    "relapse represents. One in ten means a remission barely below what a smear can see; one in "
    "ten thousand is the depth molecular methods reach in people. Nobody has measured residual "
    "disease in a dog with this disease, so this is a stated prior, it is swept, and it is named "
    "as the dominant unknown in the growth bar.")
measured(
    "regrowth_interval_days_lymphoid", 56, "days", Role.REGROWTH_INTERVAL,
    D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED,
    "23 of 36 treated dogs that responded; median 56 days, individual range 9 to 218",
    "PMID 27402031; doi 10.1111/vco.12251",
    "Median time from response to failure or relapse, 56 days.",
    qualifier="The dogs were ON treatment throughout, and the paper says most developed resistance "
              "within weeks of starting. So the interval is the regrowth of a clone the treatment "
              "did not control, which is the quantity the growth bar wants; any residual activity "
              "against that clone makes the derived growth a FLOOR rather than a central estimate.",
    lo=9, hi=218, dist="loguniform", spread=Spread.BETWEEN_INDIVIDUALS)
transferred(
    "regrowth_interval_days_myeloid", None, "days", Role.REGROWTH_INTERVAL, DOG,
    D.MYELOID_INCLUDING_PREMALIGNANT,
    "7 responders of 11 dogs on doxorubicin with cytarabine, of whom 3 had the acute disease and 4 "
    "the pre-malignant syndrome or an intermediate state; median remission 344 days, range 109 to "
    "1,428",
    "PMID 36153810; doi 10.1111/vco.12860",
    "Median duration of remission in the responders, 344 days.",
    UNSIGNED,
    "Neither end of this range is a measurement of the quantity wanted, and both are named. The "
    "upper end, 344 days, is from a cohort that MIXES the acute disease with the pre-malignant "
    "syndrome, which in a separate cohort had a median survival of 384 days against 6 for the "
    "acute form (PMID 39291964): it therefore overstates the interval for acute myeloid disease, "
    "so it is used as a ceiling. The lower end is the lymphoid cohort's own median, carried across "
    "lineage. The true value sits between a figure inflated by another disease and a figure from "
    "another lineage, and the bar is reported across that range rather than at a point.",
    lo=56, hi=344, dist="loguniform", spread=Spread.UNCERTAIN_CENTRE)
measured(
    "untreated_survival_days_for_crosscheck", 7.5, "days", Role.REGROWTH_INTERVAL,
    D.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED,
    "6 untreated and 8 palliatively treated dogs",
    "PMID 27402031; doi 10.1111/vco.12251",
    "Median survival without cytotoxic treatment, 7.5 days.",
    qualifier="Used only as a CROSS-CHECK on the derived bar, never as its source. A dog with this "
              "disease dies of a failed marrow and of infection rather than of tumour bulk, so the "
              "interval from diagnosis to death is not a burden ratio and cannot be inverted into "
              "a growth rate. What it does bound is the time available: whatever the bar is, it is "
              "fast enough to kill an untreated dog in about a week.")
measured(
    "sanctuary_relapse_interval_days", 240, "days", Role.REGROWTH_INTERVAL, D.ACUTE_LYMPHOID_T,
    "one dog, reported in Japanese: complete remission by day 18 on an asparagine-enzyme protocol, "
    "about eight months of remission, then relapse in the olfactory bulb and the lumbar cord with "
    "a tumour-free marrow",
    NO_PUBMED_ID + ": Okamoto et al., 89th meeting of the Azabu Veterinary Society, bulletin "
    "volume 26 page 63 (Japanese)",
    "About 240 days from remission to relapse inside the nervous system.",
    qualifier="A dog with this disease and this lineage, so it is a measurement and is graded one "
              "-- the ledger refused to let it be called a transfer. Two limits sit on it. It is "
              "ONE dog, and it is the only canine evidence found in any language that the nervous "
              "system is a LATE sanctuary in this disease, which is why it is kept. And it is NOT "
              "a site-specific growth rate: a relapse starting from a handful of seeded cells "
              "needs more doublings to become visible than one starting from residual marrow "
              "disease, so the same growth rate produces a longer interval there. Used as a "
              "sensitivity on the site-specific bar and never as the systemic one. The source is "
              "a national veterinary society meeting abstract that PubMed does not index; "
              "`sources_without_a_pubmed_id()` lists it.")


# ---------------------------------------------------------------------------------------------
# WHAT A REGIMEN ACHIEVES IN THIS DISEASE, IN DOGS
#
# These are the only measurements of therapeutic effect that exist in this disease, and they are
# OUTCOMES rather than rates: how many dogs cleared. Nobody has measured a per-drug kill per day in
# a dog with this disease. The catalogue therefore does NOT carry per-drug point estimates; it
# carries a bounded potency prior that is SWEPT, and these response rates are the calibration
# target the sweep has to reproduce. That is the honest shape of the evidence: what is measured is
# which regimens clear the disease and in what share of dogs, and the escape structure is what has
# to explain which dogs those are.
# ---------------------------------------------------------------------------------------------

measured(
    "cr_rate_chop_lymphoid", (12, 21), "share of dogs", Role.RESPONSE, Disease.ACUTE_LYMPHOID,
    "21 dogs given a four-drug protocol, 19 of them also the asparagine enzyme",
    "PMID 27402031",
    "Complete remission in 12 of 21 dogs with acute lymphoid or undifferentiated leukaemia given "
    "the four-drug protocol. Six more had a partial remission, so 18 of 21 responded at all.",
    qualifier="The cohort is lymphoid and undifferentiated, with no myeloid case, and five further "
              "dogs had a three-drug protocol instead. Response was assessed clinically and on "
              "smears, which is the same assay that defines the remission depth.")
measured(
    "orr_chop_lymphoid", (18, 21), "share of dogs", Role.RESPONSE, Disease.ACUTE_LYMPHOID,
    "the same 21 dogs", "PMID 27402031",
    "Any response, complete or partial, in 18 of 21 dogs on the four-drug protocol.")
measured(
    "cr_rate_vincristine_prednisone", (4, 21), "share of dogs", Role.RESPONSE,
    Disease.ACUTE_LYMPHOID, "21 dogs given vincristine and prednisone, from a series of 30",
    "PMID 6579048",
    "Complete remission in 4 of 21 dogs and partial remission in 4 more, survival 8 to 241 days. "
    "THIS IS THE MEASURED INCREMENT THE CATALOGUE HAS TO REPRODUCE: adding the alkylator and the "
    "anthracycline to this pair took complete remission from 4 of 21 to 12 of 21 in the same "
    "disease, which is the only in-disease evidence that those two drugs contribute anything.",
    qualifier="A 1984 series; lineage was not immunophenotyped, so by this line's scope it spans "
              "the lymphoid and undifferentiated strata and cannot be assigned to one.")
measured(
    "cr_rate_single_agent_lymphoid", (0, 6), "share of dogs", Role.RESPONSE,
    Disease.ACUTE_LYMPHOID, "3 dogs given prednisone alone and 3 given cyclophosphamide alone",
    "PMID 6579048",
    "No complete remission in any of the six dogs given one drug alone, survival 1 to 60 days "
    "including the three untreated dogs. A measured negative: neither the glucocorticoid nor the "
    "alkylator clears this disease on its own, so no single-agent arm in the catalogue may be "
    "credited with clearing it either.",
    qualifier="Six dogs, so the rule-of-three upper bound on the true rate is about 3 in 6, which "
              "is why this is read as 'does not clear' and not as 'zero kill'.")
measured(
    "response_dox_cytarabine_myeloid", (7, 11), "share of dogs", Role.RESPONSE,
    Disease.ACUTE_MYELOID,
    "11 dogs with myeloid neoplasia, of which 5 were the acute disease", "PMID 36153810",
    "Cytopenias resolved in 7 of 11 dogs given the anthracycline with the antimetabolite, median "
    "5 cycles, and remission in the responders lasted a median 344 days.",
    qualifier="THE DENOMINATOR IS NOT CLEAN: 2 of the 11 had the pre-malignant marrow syndrome and "
              "4 had it in transformation, so only 5 were the acute disease in this line's scope. "
              "The acute-disease share is carried separately.")
measured(
    "cr_rate_dox_cytarabine_aml", (3, 5), "share of dogs", Role.RESPONSE, Disease.ACUTE_MYELOID,
    "the 5 dogs of that cohort with the acute myeloid disease", "PMID 36153810",
    "Cytopenias resolved in 3 of the 5 dogs that had the acute disease rather than the "
    "pre-malignant syndrome. This is the in-scope myeloid calibration target.")

# ---------------------------------------------------------------------------------------------
# POTENCY: A BOUNDED PRIOR, SWEPT, NOT A POINT ESTIMATE PER DRUG
# ---------------------------------------------------------------------------------------------

prior(
    "kill_multiple_of_the_bar", 1.0, 10.0, "loguniform", "multiples of the growth bar", Role.KILL,
    "How much faster than the growth bar a regimen kills the disease it is able to kill, as a "
    "MULTIPLE of the bar rather than an absolute rate, which keeps the kill and the growth tied to "
    "the same remission-depth unknown instead of letting them drift apart. The lower end is what a "
    "complete remission requires: a regimen that cleared the disease to below what a smear sees "
    "out-killed its regrowth, so the multiple is at least one. The upper end is set by the fastest "
    "clearance documented in this disease in a dog -- the megakaryoblastic case reached complete "
    "remission inside an eight-cycle induction, which from the early-detection burden needs about "
    "four times the bar -- with headroom above it. Nobody has measured a per-drug kill per day in "
    "a dog with this disease, so this is swept and reported as a dominant unknown rather than "
    "resolved. The thing that discriminates between agents in this catalogue is therefore NOT "
    "this number, which they share: it is which strata and compartments each agent reaches and "
    "which escapes take its kill away.",
    source="PMID 20023232 bounds the upper end; PMID 27402031 and PMID 6579048 the lower")
prior(
    "kill_fraction_kept_against_a_partial_escape", 0.1, 0.9, "uniform",
    "fraction of the kill", Role.KILL,
    "Where an escape blunts an agent rather than defeating it outright, how much of the kill "
    "survives. Used only for the escapes whose mechanism is quantitative (a transporter thinned "
    "rather than absent, a receptor reduced rather than lost); an escape whose mechanism removes "
    "the target or the activating step defeats the agent outright and takes no fraction. Swept; "
    "no canine measurement of a retained fraction exists in this disease.")
convention(
    "duty_continuous", 1.0, "fraction of the time",
    "An agent given continuously or whose effect does not switch off between doses.",
    role=Role.DUTY)
transferred(
    "duty_asparagine_depletion", 1.0, "fraction of the time", Role.DUTY, Species.DOG,
    Disease.NONE, "7 healthy beagles given the pegylated enzyme at 10 IU/kg", "PMID 35781075",
    "Asparagine stayed depleted for at least 9 days in 7 of 7 dogs, 15 days in 5, 21 days in 3 and "
    "29 days in 1. Read as the share of a 14-day dosing interval during which the depletion holds: "
    "the median dog was still depleted at 14 days, so the central value is one, and the floor "
    "across the cohort is 9 of 14. A depletion agent only kills while the depletion lasts, so this "
    "is a duty cycle and not a potency.",
    Direction.CEILING,
    "Same species, healthy rather than diseased. The comparison: a dog with this disease carries a "
    "large mass of cells consuming asparagine, and an enzyme load that raises antibodies against "
    "the enzyme in 3 of 10 dogs after a single dose, both of which SHORTEN the depletion relative "
    "to a healthy beagle; nothing in the comparison lengthens it. So the measured duty cycle is a "
    "ceiling for a dog with this disease. Only the duty cycle is transferred and never a kill: "
    "these beagles had no disease to kill.",
    qualifier="The range IS the measured spread between dogs. Because this is an agent property "
              "rather than a fact about the dog in front of you, a verdict reads it at the FLOOR "
              "of the cohort and not at the median: crediting the median would hand the programme "
              "the better half of the dogs. Which reading applies is decided by the role, not by "
              "this note.",
    lo=0.64, hi=1.0, spread=Spread.BETWEEN_INDIVIDUALS)


# ---------------------------------------------------------------------------------------------
# ACCESS: WHAT FRACTION OF THE SYSTEMIC EXPOSURE ARRIVES IN A COMPARTMENT
#
# An agent in the catalogue gets a key here for each compartment it is credited in, and for NO
# OTHER. That is deliberate: a compartment with no stated access raises rather than defaulting, so
# an agent is never quietly credited with reaching somewhere nobody has measured. Where a route
# cannot be scored, the route table will report the site OPEN instead of inventing a number.
# ---------------------------------------------------------------------------------------------

convention(
    "access_systemic", 1.0, "fraction of the systemic exposure",
    "The compartment the dose is given into. One by definition, not by measurement.",
    role=Role.ACCESS)
transferred(
    "access_csf_cytarabine_infusion", 0.62, "fraction of the plasma concentration", Role.ACCESS,
    Species.DOG, Disease.NONE, "healthy dogs on a twelve-hour infusion", "PMID 1742843",
    "Cytarabine in spinal fluid reached 0.62 of the plasma concentration during a twelve-hour "
    "infusion. The only barrier access figure on this line measured in a dog.",
    Direction.EQUAL,
    "Healthy dogs, and for THIS question that is the right population rather than a compromise. "
    "The quantity at issue is access to a sanctuary, and a sanctuary is by definition a "
    "compartment behind an INTACT barrier; a dog with meningeal disease has a barrier already "
    "broken, so measuring there would overstate what reaches a clone sitting behind an intact one. "
    "Carried as equal rather than as a floor for that reason, and the species, the route and the "
    "schedule are the same as the use. Only the drug's own ratio is transferred: nothing here "
    "licenses the same figure for another compound.")
convention(
    "access_by_injection_into_the_compartment", 1.0, "fraction of the dose",
    "A drug injected into the spinal fluid, or into the eye, is in that compartment. One by route "
    "rather than by measurement. It says nothing about reaching the tissue BEYOND the fluid, which "
    "is a separate compartment with no canine figure on this line.",
    role=Role.ACCESS)
transferred(
    "access_marrow_donor_occupancy", 0.95, "fraction of the marrow that becomes donor", Role.ACCESS,
    Species.DOG, Disease.NODAL_B, "12 dogs tested after a tissue-matched graft",
    "PMID 35789057; PMID 12070043",
    "Over 95% donor chimerism within two weeks in 12 of 12 dogs tested after full conditioning. A "
    "graft does not reach the marrow, it REPLACES it, and this is the measured share of the "
    "compartment that becomes donor.",
    Direction.CEILING,
    "Same species, another disease, and the direction matters: those dogs were grafted in "
    "remission or with nodal disease, whereas in this disease the marrow is packed with blasts "
    "competing for the same space, which can only impede occupancy. So the measured share is a "
    "ceiling here. What is transferred is OCCUPANCY OF THE MARROW and nothing else -- in "
    "particular it licenses no figure for the brain, where the resident cell is self-renewing and "
    "not marrow-derived, which is a mistake this project has already made once on another line.",
    qualifier="THE RANGE IS THE CONDITIONING, AND BOTH ENDS ARE MEASURED IN DOGS. Over 95% is what "
              "full conditioning achieved. Under the gentler radio-antibody conditioning that this "
              "line would prefer on toxicity grounds, stable mixed chimerism settled at donor "
              "contributions of 30% to 70% past 27 weeks. So a graft given gently replaces between "
              "a third and two thirds of the marrow and the rest stays the dog's own, which "
              "matters here more than in a nodal disease: what stays is where the blast lives. A "
              "verdict reads the low end, and the conditioning intensity is a choice the "
              "programme has to make rather than a number to assume.",
    lo=0.30, hi=0.95, spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "radioantibody_dose_for_stable_engraftment_mci_per_kg", 1.4, "mCi/kg", Role.ACCESS, Species.DOG,
    Disease.NONE, "15 research dogs in a dose de-escalation, plus 7 in the escalation before it",
    "PMID 15316362",
    "Engraftment was stable in every evaluable dog conditioned with 1.4 to 2.1 mCi/kg of the "
    "alpha-emitter on the anti-CD45 antibody, and EVERY dog below 1.3 mCi/kg rejected its graft. A "
    "measured canine dose-response with a threshold, which is a rarer thing on this line than a "
    "potency. The antibody's biodistribution was separately measured to blood, marrow, lymph "
    "nodes, spleen and liver.",
    Direction.FLOOR,
    "Healthy DLA-identical littermates, not dogs with this disease, and the direction is what makes "
    "the figure usable: a dog whose marrow is full of blasts has more to displace, so the "
    "healthy-dog threshold is the LEAST dose that could work here. Only the dose threshold "
    "transfers. The toxicity half does NOT -- mild transient raised liver enzymes in 4 of 15 and no "
    "graft-versus-host disease is what a research dog's liver does, not a sick dog's, and charging "
    "that would be transferring the flattering half of one experiment.")

# ---------------------------------------------------------------------------------------------
# POTENCY BOUNDS FOR THE TWO CASES THE SHARED PRIOR DOES NOT COVER
# ---------------------------------------------------------------------------------------------

prior(
    "kill_multiple_below_the_bar", 0.05, 1.0, "loguniform", "multiples of the growth bar", Role.KILL,
    "For an agent that is MEASURED NOT TO CLEAR this disease on its own. Neither the glucocorticoid "
    "nor the alkylator produced a single complete remission as a single agent in dogs with this "
    "disease, so each must kill at less than the growth bar alone -- that is what failing to clear "
    "means. It is not zero: both are in the four-drug protocol that does clear it in 12 of 21 "
    "dogs, so they contribute. The range is bounded above by the bar, which is what the measured "
    "negative says, and below by a twentieth of it, below which an agent could not contribute the "
    "measured increment. Swept.",
    source="PMID 6579048 for the negative, PMID 27402031 for the contribution")
transferred(
    "bcl2_blockade_multiple_t_lineage", 2.0, "multiples of the growth bar", Role.KILL,
    Species.CANINE_CELLS, Disease.ACUTE_LYMPHOID,
    "canine neoplastic lymphoid cells of this disease, outside the body",
    "PMID 36433867",
    "Canine neoplastic T cells were sensitive to BCL2 blockade at 0.023 micromolar, canine "
    "neoplastic B cells essentially insensitive, and the unclassified leukaemias in between. The "
    "potency is entered for the T-lineage and undifferentiated strata ONLY, and the agent has no "
    "entry at all for the B-lineage stratum: this is the one place in the catalogue where the dog "
    "data themselves split the strata.",
    Direction.CEILING,
    "Canine cells of this disease in culture, which is the right species and the right disease and "
    "the wrong setting. A concentration that kills in a dish is a CEILING on what the same "
    "concentration does in a dog, where the drug has to be free, has to reach the marrow niche and "
    "has to work on a cell the stroma is protecting. Growth suppression in culture is also not a "
    "kill per day, so what is transferred is the STRATUM SPLIT with a bounded multiple attached, "
    "not an effect size: this project has already watched an assumed kill rate become the best "
    "answer to every route on another line.",
    lo=0.5, hi=2.0, dist="loguniform", spread=Spread.UNCERTAIN_CENTRE)


# ---------------------------------------------------------------------------------------------
# THE EYE, WHICH HAS TO CLOSE BY THERAPY
#
# Removing the eye is off the table on every line in this project, so the eye closes by treatment or
# it stays open. Nothing systemic in this catalogue has a figure for either eye compartment, and the
# two are kept apart because their barriers differ in kind: the front of the eye is bathed by a
# secreted plasma ultrafiltrate, so a drug lands near its free fraction, while the vitreous has no
# secreted inflow and sits below that. A drug injected INTO the vitreous sidesteps both.
# ---------------------------------------------------------------------------------------------

transferred(
    "vitreous_concentration_24h_uM", 69.94, "micromolar", Role.ACCESS, Species.HUMAN,
    Disease.NODAL_B, "3 eyes of 2 patients with intraocular lymphoma, sampled twice",
    "PMID 20464643",
    "Methotrexate in the vitreous was still 69.94 to 82.89 micromolar 24 hours after an "
    "intravitreal injection, with a vitreous half-life of 12.4 to 21.5 hours, and the serum "
    "concentration was NOT changed by adding the intravitreal dose to the systemic one.",
    Direction.EQUAL,
    "Human, another disease, and for this quantity that matters less than usual, which is the "
    "reason to use it. This is an ABSOLUTE CONCENTRATION MEASURED IN THE COMPARTMENT AT ISSUE, not "
    "a ratio into it, so the total-against-unbound trap cannot arise and no rodent partition "
    "coefficient is involved. What sets it is the dose divided by the volume of a closed "
    "compartment plus an elimination rate measured in that compartment; a dog's vitreous is "
    "smaller than a person's, so the same concentration needs a smaller dose, which is "
    "arithmetic rather than biology. Transferred as equal for that reason. ONLY THE EXPOSURE "
    "TRANSFERS: the kill against a canine blast does not, and the 61 eyes cleared in that series "
    "are evidence about a human nodal disease.",
    qualifier="Read at the floor of the measured range and at the SHORTER half-life, so the "
              "exposure is the least the measurement supports.")
transferred(
    "vitreous_half_life_hours", 12.4, "hours", Role.PHARMACOKINETIC, Species.HUMAN, Disease.NODAL_B,
    "the same 3 eyes", "PMID 20464643",
    "Elimination half-life of the antifolate from the vitreous, 12.4 to 21.5 hours, assuming "
    "first-order kinetics.",
    Direction.CEILING,
    "Read at the SHORT end, which is the unflattering one: a faster fall means less time above a "
    "killing concentration. Human eye, and the canine eye is smaller with a comparable route of "
    "elimination, which would if anything shorten it further -- so the short end is the safe "
    "reading rather than the pessimistic one.")
class_assumption(
    "antifolate_cytotoxic_threshold_uM", 0.1, 0.01, 0.1, "micromolar", Role.THRESHOLD,
    "the drug class at the concentrations used in cell killing",
    "The concentration at which this antifolate kills a lymphoid cell. NO CANINE MEASUREMENT IN "
    "THIS DISEASE EXISTS, and this is entered as what it is: a CLASS ASSUMPTION, the first in this "
    "ledger. It is used for one thing only -- to turn the measured vitreous concentration and "
    "half-life into a duty cycle, by asking how long the compartment stays above a killing level. "
    "Read at the unflattering end, a tenth of a micromolar, which shortens the duty cycle; at the "
    "flattering end it would barely shorten it at all, which is itself informative: the measured "
    "vitreous concentration is between 700 and 7000 times this assumption, so the duty cycle is "
    "insensitive to it and the assumption is not load-bearing.")
derived(
    "duty_intravitreal_weekly", "fraction of the dosing interval", Role.DUTY,
    ("vitreous_concentration_24h_uM", "vitreous_half_life_hours",
     "antifolate_cytotoxic_threshold_uM", "hours_per_day"),
    lambda get: min(1.0, (24.0 + math.log2(get("vitreous_concentration_24h_uM")
                                          / get("antifolate_cytotoxic_threshold_uM"))
                          * get("vitreous_half_life_hours")) / (7 * get("hours_per_day"))),
    "How much of a weekly injection interval the vitreous spends above a killing concentration. "
    "From the measured concentration at 24 hours, falling at the measured half-life, down to the "
    "class-assumed threshold. The trial that measured the concentration dosed WEEKLY during "
    "induction, so the interval is the one the measurement was made under rather than one chosen "
    "here.")
convention(
    "access_eye_by_injection", 1.0, "fraction of the dose",
    "A drug injected into the vitreous is in the vitreous. One by route. It says nothing about the "
    "front of the eye, which is a separate compartment.",
    role=Role.ACCESS)
transferred(
    "systemic_cost_of_the_intravitreal_route", 0.0, "fraction of the systemic budget", Role.HARM,
    Species.HUMAN, Disease.NODAL_B, "the same 3 eyes", "PMID 20464643",
    "Serum concentration was unchanged by adding the intravitreal injection to the systemic dose, "
    "so the local route costs nothing against the whole-course toxicity budget.",
    Direction.CEILING,
    "Human, and the argument is physical rather than species-specific: the injected quantity is "
    "microgrammes into a closed compartment, orders below a systemic dose, so it cannot move a "
    "systemic exposure in any species. Read as a ceiling because the measurement is an absence of "
    "change in three eyes rather than a demonstration of zero. The LOCAL harms are charged "
    "separately and are not zero: corneal surface damage in 3 of 61 eyes and cataract in 6 of 61.")
transferred(
    "local_eye_harm_rate", 0.636, "share of eyes, once over a course", Role.HARM, Species.HUMAN, Disease.NODAL_B,
    "33 eyes of 22 people, split by injection schedule", "PMID 32397978",
    "Corneal damage in 21 of 33 eyes overall after an average of 8.2 injections, and THE RATE IS "
    "SET BY THE SCHEDULE: 86.4% on the intensive schedule -- twice weekly for four weeks, then "
    "weekly for eight, then monthly -- against 25.0% in the eyes switched straight to monthly "
    "injections once the eye was in remission, WITH NO OCULAR RECURRENCE in the reduced-frequency "
    "group during follow-up. Visual acuity improved on both.",
    Direction.UNSIGNED,
    "People, not dogs, and what transfers is a PROCEDURE harm on the same organ, which is why it "
    "transfers at all. Unsigned rather than signed, because two differences push opposite ways and "
    "neither is measured: a dog is anaesthetised for every injection and cannot report the "
    "surface discomfort that in a person brings the damage to attention early, which pushes the "
    "rate UP, while a dog's course is shorter than the twelve months here, which pushes the number "
    "of injections and therefore the rate DOWN. Only the harm transfers; nothing here licenses a "
    "kill against a canine blast.",
    qualifier="THIS IS WHAT A DOSE-RESPONSE FOR A LOCAL ROUTE SHOULD LOOK LIKE AND THIS LINE "
              "RARELY GETS ONE: both ends measured, in the same series, under two stated "
              "schedules, rather than a full-dose rate with the reduced-dose rate assumed. The "
              "range is therefore the SCHEDULE and not uncertainty about a single number, and a "
              "verdict reads the intensive end, because the schedule has not been chosen yet and "
              "choosing it is the optimiser's job rather than this entry's. All three numbers are "
              "measured: 21 of 33 eyes across the whole series is the central value, and the two "
              "schedule arms are its ends. Against it stands a "
              "measured efficacy cost in another series: twice-weekly induction cleared 36 of 36 "
              "eyes against 16 of 22 on weekly or less (PMID 36963600), so the eye carries a real "
              "trade between clearing and keratopathy that the dose search has to resolve.",
    lo=0.25, hi=0.864, spread=Spread.UNCERTAIN_CENTRE)
transferred(
    "local_eye_harm_rate_milder_series", (9, 61), "share of eyes", Role.HARM, Species.HUMAN,
    Disease.NODAL_B, "61 eyes of 40 people given seven injections", "PMID 34211136",
    "A second series of the same procedure on a lighter schedule, seven injections in all: corneal "
    "surface damage in 3 of 61 eyes and cataract in 6 of 61 over 12 to 73 months, with no "
    "maculopathy, no vitreous haemorrhage, no optic atrophy, no sterile endophthalmitis and no "
    "irreversible loss of vision attributable to the injections.",
    Direction.FLOOR,
    "Carried as the FLOOR of what the procedure costs, and kept as a separate entry rather than "
    "merged with the schedule range above, because merging two series on different schedules into "
    "one average would hide exactly the thing that decides this site. Same reasoning on species as "
    "the entry above.",
    lo=0.148, hi=0.23, dist="uniform", spread=Spread.UNCERTAIN_CENTRE)


# ---- what the treatment costs, charged to the organ it injures ----------------------------------
# Every entry below is a TREATMENT harm. The harm entries already above this block are harms of the
# DISEASE at presentation (anaemia in 34 of 50, platelets down in 43 of 50, neutrophils down in 11
# of 50), and the two must not be added: the disease's are the state the dog is in BEFORE anything
# is given, and they are the reason a marrow harm transferred from a dog with normal marrow is a
# FLOOR here.
#
# Each carries the EXPOSURE UNIT its rate is per -- once over a course, per cycle, or per dose --
# because a whole-course count compounded over its own cycles is how a 4% harm becomes 18%. The
# unit is the `unit` string, and blood_toxicity.py refuses an entry whose unit it cannot parse.

transferred(
    "heart_failure_doxorubicin", (20, 494), "share of dogs, once over a course", Role.HARM,
    DOG, Disease.MIXED_CANCER, "494 dogs given at least one dose of doxorubicin for any cancer",
    "PMID 30697816",
    "Clinical cardiotoxicity in 20 of 494 dogs (4.0%). Higher cumulative dose, higher body weight, "
    "a fall in fractional shortening after five doses and ventricular premature contractions were "
    "each associated with it. Breeds at high risk of dilated cardiomyopathy 15.4%, low-risk breeds "
    "3.0%. The duration of the infusion was NOT associated with clinical cardiotoxicity in this "
    "series.",
    EQUAL,
    "The largest canine cardiotoxicity series there is, and the transfer is EQUAL rather than "
    "signed because the heart does not know what the marrow holds: the organ injured is not the "
    "organ diseased, the drug is the same drug at the same dose, and nothing about an acute "
    "leukaemia changes the myocardium's handling of an anthracycline. What does differ between "
    "dogs is breed and weight, and that is the range, not uncertainty about the centre.",
    qualifier="The range is the BREED SPLIT measured in this same series, so it is variation "
              "between dogs and not doubt about the figure. It is still read at the unflattering "
              "end for a verdict, by the same rule that reads a kill at its floor: a programme has "
              "to be survivable in every dog, not in the median one, and this line's case does not "
              "specify a breed.",
    lo=0.030, hi=0.154, spread=Spread.BETWEEN_INDIVIDUALS)

transferred(
    "heart_failure_doxorubicin_given_over_an_hour", (3, 133), "share of dogs, once over a course",
    Role.HARM, DOG, Disease.MIXED_CANCER,
    "133 dogs given at least three doses of doxorubicin as a one-hour infusion, median cumulative "
    "dose 120 mg/m2", "PMID 19742448",
    "Congestive heart failure in 3 of 133 (2%). Electrocardiographic abnormality during or after "
    "treatment in 16 of 133 (12%), against a historical 31 of 175 (17.7%) on a bolus; only 7 of "
    "133 (5.3%) developed an abnormality during the course itself.",
    CEILING,
    "A CEILING for the heart cost of a one-hour infusion, because these dogs reached a median "
    "cumulative 120 mg/m2 and the harm rises with cumulative dose, so a programme that stops "
    "earlier pays less. Kept beside the 494-dog figure rather than replacing it: the larger series "
    "found infusion duration NOT associated with clinical cardiotoxicity, so the two disagree, and "
    "a line that quoted only the lower one would be choosing the flattering half of a real "
    "disagreement.",
    qualifier="THE DELIVERY LEVER, MEASURED AND THEN CONTRADICTED. This is the shape the project's "
              "standing instruction looks for -- same drug, same dose, different route of giving "
              "it, harm measured at both ends. The 12% against 17.7% is the lever; the larger "
              "series finding no association is the reason it cannot be banked. A verdict reads "
              "the 494-dog entry; this one is why the schedule module records infusion duration "
              "at all.")

transferred(
    "gut_harm_cytarabine_infusion_severe", (5, 26), "share of dogs, once over a course", Role.HARM,
    DOG, Disease.MIXED_HAEMATOPOIETIC,
    "26 dogs with high-grade non-Hodgkin lymphoma with marrow or central-nervous involvement, one "
    "cytarabine dose as a constant-rate infusion inside a four-drug protocol", "PMID 31769013",
    "Gastrointestinal toxicity in 17 of 26 (65.3%), of which 5 (19.2%) were grade III or IV. "
    "Neutropenia in 9 of 26 (34.6%), grade I or II in most. Thrombocytopenia in 3 of 26 (11.5%): "
    "one grade III, two grade IV. Alanine aminotransferase rose in 4 of 26 (15.3%), two of them "
    "grade III. Five of 26 (19.2%) needed hospitalising after the infusion, and haematological "
    "toxicity delayed treatment in five, by a median of 4 days.",
    FLOOR,
    "The CLOSEST COHORT ON THE LINE to this disease that is not this disease: dogs whose marrow is "
    "already invaded. A FLOOR rather than an equal transfer because the leukaemia case starts with "
    "the marrow failing -- 43 of 50 low on platelets and 34 of 50 anaemic before a drug is given "
    "-- so the same dose lands on less reserve. The gut argument runs the same way: the gut is not "
    "the diseased organ, but a dog with a failing marrow has a thinner mucosal turnover reserve.",
    qualifier="THE GUT, NOT THE MARROW, IS THE DOSE-LIMITING ORGAN FOR THIS DRUG IN DOGS, which is "
              "the opposite of the human expectation and is the paper's own conclusion. The line "
              "had cytarabine's cost filed against marrow alone. Any-grade 65.3% is in the "
              "statement and the GATED figure is grade III/IV, because a self-limiting upset is "
              "not what a survivability gate is about. The RANGE is the two grades measured in this "
              "same series: 5 of 26 severe at the bottom and 17 of 26 of any grade at the top, "
              "because what a thinner mucosal reserve does is convert mild into severe, and nobody "
              "has measured by how much. A verdict is computed at the top of that range.",
    lo=0.192, hi=0.654, spread=Spread.UNCERTAIN_CENTRE)

transferred(
    "marrow_harm_cytarabine_infusion_severe", (3, 26), "share of dogs, once over a course",
    Role.HARM, DOG, Disease.MIXED_HAEMATOPOIETIC,
    "the same 26 dogs", "PMID 31769013",
    "Thrombocytopenia in 3 of 26 (11.5%), of which all three were grade III or IV (one III, two "
    "IV). Neutropenia was commoner at 9 of 26 but grade I or II in most.",
    FLOOR,
    "Same cohort and same reasoning as the gut entry: a marrow already carrying the disease has "
    "less reserve than these dogs had, so their rate is the floor of what this line should expect.",
    qualifier="Charged to MARROW, which on this line is both a disease site and a budget organ. "
              "That double role is the thing to watch: the kill term wants the marrow emptied and "
              "the budget term wants it intact. Range as for the gut entry and from the same "
              "series: 3 of 26 severe low platelets at the bottom, 9 of 26 neutropenic of any "
              "grade at the top.",
    lo=0.115, hi=0.346, spread=Spread.UNCERTAIN_CENTRE)

transferred(
    "liver_harm_cytarabine_infusion", (2, 26), "share of dogs, once over a course", Role.HARM,
    DOG, Disease.MIXED_HAEMATOPOIETIC, "the same 26 dogs", "PMID 31769013",
    "Alanine aminotransferase rose in 4 of 26; two of the four were grade III.",
    FLOOR,
    "Same cohort and the same reasoning as the gut and marrow entries above: a dog whose marrow is "
    "already failing has less reserve than these dogs had, so their rate is a floor for this line. "
    "The gated figure is the grade III count, 2 of 26.",
    qualifier="Range from the same series: 2 of 26 at grade III, 4 of 26 at any grade.",
    lo=0.077, hi=0.154, spread=Spread.UNCERTAIN_CENTRE)

transferred(
    "hospitalised_on_the_four_drug_backbone", (3, 23), "share of dogs, once over a course",
    Role.HARM, DOG, Disease.NODAL_MIXED,
    "23 dogs on a 15-week four-drug protocol whose doses were ESCALATED above standard wherever a "
    "dose caused no limiting adverse effect", "PMID 37787577",
    "Three of 23 (13%) were hospitalised at least once for a drug-induced adverse effect. "
    "Neutropenia was the dose-limiting toxicosis for every one of the drugs. Vincristine was "
    "escalated to 0.8 mg/m2 or above in 11 dogs, cyclophosphamide to 300 mg/m2 or above in 16, and "
    "doxorubicin to 35 mg/m2 or 1.4 mg/kg or above in 9. Response rate 100%, median progression-"
    "free interval 171 days, median survival 254 days.",
    CEILING,
    "A CEILING for the backbone at STANDARD doses, because these doses were deliberately pushed "
    "above standard until something limited them. That makes it the right shape for a gate: the "
    "cost of the backbone is at most this, and a programme that fits under it at escalated doses "
    "fits at standard ones.",
    qualifier="ALSO THE ONLY MEASURED HEADROOM ON THE LINE. Three drugs were escalated in most "
              "dogs with 13% hospitalisation, so the backbone is not at its ceiling at standard "
              "dose -- which is what an optimiser needs to know before it is allowed to raise a "
              "dose. The disease is nodal, so this is a transfer, and the direction above is why "
              "it is usable anyway.")

transferred(
    "bladder_harm_cyclophosphamide_one_day", (24, 219), "share of dogs, once over a course",
    Role.HARM, DOG, Disease.NODAL_MIXED,
    "219 dogs given the maximum tolerated dose as a single day's dose with no diuretic, pooled as "
    "the historical comparison in PMID 24050570", "PMID 24050570",
    "Sterile haemorrhagic cystitis in 24 of 219 (11.0%) given the single-day maximum tolerated "
    "dose without furosemide.",
    EQUAL,
    "The injured organ is the bladder and the injuring agent is acrolein in the urine, neither of "
    "which has anything to do with which white cell is malignant, so the transfer is equal. Dose "
    "and schedule are what move it, and those are in the two entries below.",
    qualifier="THE BASELINE OF THE CLEAREST DELIVERY LEVER IN THIS LINE'S WHOLE RECORD.")

transferred(
    "bladder_harm_cyclophosphamide_divided_over_three_days", (0, 57),
    "share of dogs, once over a course", Role.HARM, DOG, Disease.NODAL_MIXED,
    "57 dogs given the same single-day maximum tolerated dose DIVIDED over three days, with no "
    "furosemide", "PMID 24050570",
    "NONE of the 57 dogs developed sterile haemorrhagic cystitis. No dog had myelosuppression and "
    "only five had mild, self-limiting gastrointestinal effects. Complete remission in 47 of 57 "
    "(82%). Significantly lower than the 24 of 219 given the same dose in one day without a "
    "diuretic, and no different from the historical cohorts given a diuretic.",
    EQUAL,
    "The same organ-and-agent argument as the entry above: the bladder is injured by a metabolite "
    "in the urine, which is a fact about excretion and not about the tumour.",
    qualifier="SAME DRUG, SAME TOTAL DOSE, ZERO OF 57 INSTEAD OF 24 OF 219, AND THE REMISSION RATE "
              "HELD AT 82%. This is what the project means by searching the delivery axis rather "
              "than the drug axis: the harm is a property of the SCHEDULE, not of the molecule, "
              "because peak urinary acrolein is what injures the bladder and dividing the dose "
              "lowers the peak without lowering the area under the curve that does the killing. "
              "A count at the edge of its support, so the honest reading is the rule-of-three "
              "bound, 3 of 57 = 5.3%, which is what a verdict uses, not zero.")

transferred(
    "bladder_harm_cyclophosphamide_one_day_with_furosemide", (2, 81),
    "share of dogs, once over a course", Role.HARM, DOG, Disease.NODAL_MIXED,
    "81 dogs, 252 doses, single-day maximum tolerated oral dose with oral furosemide at about "
    "1 mg/kg", "PMID 35195711",
    "Sterile haemorrhagic cystitis suspected in 2 of 81 dogs (2.46%) across 252 doses. Median "
    "cyclophosphamide dose 239.3 mg/m2, median furosemide dose 1.08 mg/kg.",
    EQUAL,
    "The same organ-and-agent argument as the two entries above: acrolein in the urine injures the "
    "bladder lining, and which white cell is malignant has no bearing on that.",
    qualifier="THE DENOMINATOR IS DOGS, NOT DOSES, and that matters here more than anywhere else "
              "on the line: 252 doses went into 81 dogs, so a model that charged 2.46% per dose "
              "would charge about three times the measured whole-course harm. This entry is why "
              "every harm in this block carries its exposure unit on its face.")

transferred(
    "death_once_febrile_and_neutropenic", (6, 70), "share of dogs that reach this state",
    Role.MORTALITY, DOG, Disease.MIXED_CANCER,
    "70 dogs hospitalised for febrile neutropenia after chemotherapy, two thirds of them with "
    "lymphoma; 70% had had vincristine or doxorubicin", "PMID 22998454",
    "Mortality 8.5% among dogs treated for chemotherapy-induced febrile neutropenia. Low blood "
    "pressure at admission and the use of a colony-stimulating factor were each associated with "
    "dying in hospital. The mean interval from chemotherapy to admission was 7 days.",
    FLOOR,
    "A FLOOR, because these dogs were hospitalised in a referral centre and reached one; a dog "
    "whose owner does not get it admitted inside the week this takes does worse, not better.",
    qualifier="CONDITIONED, NEVER AVERAGED -- this is the rate of dying ONCE A DOG IS ALREADY "
              "FEBRILE AND NEUTROPENIC, so the programme's death risk from this route is the "
              "chance of reaching that state times this number, and the chance of reaching it "
              "belongs to the marrow harm entries. Charging 8.5% to every dog on a programme "
              "would be wrong by whatever factor the neutropenia rate is below one. The top of "
              "the range is the SAMPLING limit on 70 dogs rather than a measured subgroup: low "
              "blood pressure at admission predicted dying, but the paper gives no rate for the "
              "hypotensive dogs, so there is nothing better to put there and inventing a "
              "multiplier would be worse than saying so.",
    lo=0.085, hi=0.177, spread=Spread.UNCERTAIN_CENTRE)

transferred(
    "hypersensitivity_asparaginase_weekly", (0, 32), "share of dogs, once over a course",
    Role.HARM, DOG, Disease.NODAL_MIXED,
    "32 dogs given weekly l-asparaginase continuously, median seven injections, range 1 to 30",
    "PMID 34213084",
    "NO dog of the 32 developed a hypersensitivity reaction. Two of 32 had grade 3 or worse "
    "gastrointestinal toxicity. Response 18 of 32 by imaging and 30 of 32 by clinical signs.",
    EQUAL,
    "Hypersensitivity to a foreign enzyme is an immune reaction to the protein, and nothing about "
    "which white cell is malignant changes the protein. Equal, with the caveat below.",
    qualifier="Read with the antibody entry already in this ledger: antibodies appeared in 3 of 10 "
              "dogs after ONE dose and 4 of 7 on repeat dosing, and they bind the PEGylated form "
              "LESS. So no reaction in 32 dogs is not the same as no antibodies -- the antibodies "
              "cost the drug its effect rather than costing the dog a reaction, which is why that "
              "figure sits against the KILL and this one against the HARM. Edge of support: the "
              "rule-of-three bound is 3 of 32 = 9.4%.")

transferred(
    "death_from_tumour_breakdown_or_clotting_asparaginase", (3, 37),
    "share of dogs, once over a course", Role.MORTALITY, DOG, Disease.NODAL_MIXED,
    "37 dogs given PEGylated asparaginase, 20 of them as a single agent and 17 with one cycle of "
    "four-drug chemotherapy", "PMID 3567863",
    "Toxicity consisted of death from massive tumour breakdown in two dogs, disseminated "
    "intravascular coagulation in one, a hypersensitivity reaction in one, vomiting in three and "
    "soft stools in three. Four normal dogs given 200 and 1200 IU/kg weekly for two treatments had "
    "no significant toxicity.",
    FLOOR,
    "A FLOOR for this line, and the reason is the disease itself rather than the drug: death from "
    "massive tumour breakdown scales with how much tumour dissolves at once and how much of it is "
    "in the circulation. A leukaemia carries its burden IN THE BLOOD AND MARROW, which a nodal "
    "lymphoma does not, so the same first dose releases more. The four healthy dogs given thirty "
    "to forty times the dose with no toxicity are the other half of the argument: what kills here "
    "is the tumour coming apart, not the enzyme.",
    qualifier="A HARM THAT IS WORSE WHEN THE DRUG WORKS BETTER, which no flat per-agent harm rate "
              "can express and which the schedule module has to carry as a FIRST-DOSE cost rather "
              "than a per-course one. It is also an argument for a lead-in: the human practice of "
              "starting below full dose exists for exactly this. The top of the range is the "
              "SAMPLING limit on 37 dogs: the burden argument says the true figure is higher but "
              "gives no size, and a made-up multiplier would be worse than admitting that.",
    lo=0.081, hi=0.221, spread=Spread.UNCERTAIN_CENTRE)

# ---- how long each agent is actually given ------------------------------------------------------
convention(
    "course_weeks_measured_backbone", 15.0, "weeks",
    "The length of the four-drug protocol the canine dose-escalation cohort was given (PMID "
    "37787577). Used as the SOURCED length of a backbone course in place of the provisional 180 "
    "days, which said on its face that it was a stand-in. 15 weeks is 105 days.")

derived(
    "course_days_measured_backbone", "days", Role.METHOD, ("course_weeks_measured_backbone",),
    lambda get: get("course_weeks_measured_backbone") * 7.0,
    "The backbone course in days: 15 weeks at 7 days a week.")

transferred(
    "doxorubicin_cumulative_dose_at_the_measured_harm", 120.0, "mg/m2 cumulative", Role.THRESHOLD,
    DOG, Disease.MIXED_CANCER, "the 133-dog one-hour-infusion cohort's median cumulative dose",
    "PMID 19742448",
    "Median cumulative doxorubicin dose 120 mg/m2 in the cohort whose heart harm was 3 of 133. At "
    "the usual canine dose of 30 mg/m2 that is four doses.",
    EQUAL,
    "A dose is a dose; nothing about the disease changes what 120 mg/m2 is. Carried so that the "
    "heart harm and the number of doses it was measured at travel together, instead of a harm rate "
    "floating free of the exposure that produced it.",
    qualifier="THE POINT OF THIS ENTRY IS THE PAIRING. A cumulative-dose-dependent harm quoted "
              "without the cumulative dose it was measured at is the commonest way a toxicity "
              "figure gets reused at the wrong exposure.")

convention(
    "doxorubicin_dose_per_administration", 30.0, "mg/m2",
    "The standard canine dose per administration, the denominator that turns a cumulative cap into "
    "a number of doses. The escalation cohort pushed 9 of 23 dogs to 35 mg/m2 or 1.4 mg/kg (PMID "
    "37787577), so 30 is standard and not a ceiling.")

derived(
    "doxorubicin_doses_before_its_cap", "doses",
    Role.METHOD,
    ("doxorubicin_cumulative_dose_at_the_measured_harm", "doxorubicin_dose_per_administration"),
    lambda get: get("doxorubicin_cumulative_dose_at_the_measured_harm")
    / get("doxorubicin_dose_per_administration"),
    "How many doses of doxorubicin the measured heart harm covers. Beyond this the harm rate in "
    "the ledger no longer applies, because it rises with cumulative dose -- so an agent with a "
    "cumulative cap STOPS inside a course while the rest of the programme carries on, and the "
    "schedule module credits it with no kill after that point.")

convention(
    "cycle_days_weekly", 7.0, "days",
    "The interval between doses of an agent given once a week, which is how the canine four-drug "
    "protocols give vincristine and the oral alkylating agent.")

convention(
    "cycle_days_three_weekly", 21.0, "days",
    "The interval between doses of an agent given every third week, which is how the canine "
    "protocols give the anthracycline.")

transferred(
    "seizure_after_intrathecal_cytarabine", (1, 112), "share of dogs, once over a course",
    Role.HARM, DOG, Disease.NODAL_MIXED,
    "112 dogs given cytarabine with or without methotrexate into the spinal fluid", "PMID 25041580",
    "One seizure in 112 dogs given intrathecal cytarabine, with or without methotrexate.",
    UNSIGNED,
    "Unsigned, because two differences push opposite ways and neither has been measured. In this "
    "disease the spinal fluid itself carries blasts, so the needle passes through diseased fluid "
    "and a dog whose fluid is already inflamed may tolerate the drug worse, which pushes the rate "
    "UP; against that, these dogs were given the drug for suspected nervous-system disease, which "
    "selects for dogs already having neurological trouble and so pushes the measured rate up in "
    "the SOURCE cohort rather than in this one. Carrying it as unsigned is the honest reading, and "
    "the entry is read at the unflattering end of its own interval anyway.",
    qualifier="The lowest serious-harm rate of any delivery route on this line, and the reason "
              "the spinal fluid is reachable at all. One event in 112 dogs cannot pin a rate, so "
              "the range is that count's own exact interval and a verdict reads its top: 3.9% "
              "rather than 0.9%.",
    lo=0.0089, hi=0.0387, spread=Spread.UNCERTAIN_CENTRE)

transferred(
    "death_from_the_transplant_itself", (2, 15), "share of dogs, once over a course",
    Role.MORTALITY, DOG, Disease.NODAL_B,
    "15 dogs given a tissue-matched littermate graft after 2 x 4 Gy whole-body irradiation",
    "PMID 35789057",
    "Two of the fifteen died of the transplant rather than of the disease. BOTH WERE DOGS NOT IN "
    "REMISSION AT TRANSPLANT. Of the nine grafted in first remission, one died of its disease and "
    "eight were alive past four years; the series records no transplant death among them.",
    UNSIGNED,
    "Unsigned on species and disease grounds -- this is a dog series, and the procedure's risk is "
    "a property of the procedure rather than of which white cell is malignant -- but it is "
    "transferred rather than measured because the disease is nodal. What makes it usable is the "
    "CONDITION, not the transfer.",
    qualifier="CONDITIONED, NEVER AVERAGED, AND RE-READ FROM THE PAPER AFTER THIS LINE GOT THE "
              "DENOMINATOR WRONG TWICE. The series is 15 dogs; FIVE had relapsed before transplant "
              "and so were not in remission, and TWO OF THOSE FIVE died in hospital. The group "
              "every programme here transplants under is therefore THE TEN WHO HAD NOT RELAPSED, "
              "among whom nobody died in hospital. One of the ten died soon after discharge of a "
              "presumed gastric dilatation-volvulus, which is why the paper's own cure rate of 89% "
              "is 8 of 9 rather than 8 of 10. "
              "THE THREE DEFENSIBLE READINGS, all worse than the 2-in-15 average: counting no "
              "treatment death in the ten gives the rule-of-three ceiling 3/10 = 0.300 (exact "
              "upper bound 0.309); counting the volvulus as a treatment death gives a POINT "
              "ESTIMATE of 1/10 = 0.100 with an exact upper bound of 0.445. This line reads 0.300, "
              "the zero-event ceiling, because a volvulus days after discharge is not obviously "
              "the transplant's doing and the ceiling is the honest reading of a cohort with no "
              "in-hospital deaths. The earlier figures, 3 of 9 and before that 2 of 15, were both "
              "wrong: nine removes the dog who died, and fifteen averages over the five who were "
              "never in the condition. DEFINING A COHORT BY REMOVING ITS EVENTS GUARANTEES ZERO "
              "EVENTS AND UNDERSTATES THE CEILING.",
    lo=0.100, hi=0.300, spread=Spread.UNCERTAIN_CENTRE)

class_assumption(
    "class_serious_harm_systemic_agent", 0.242, 0.130, 0.346, "share of dogs, once over a course",
    Role.HARM, "PMIDs 37787577 and 31769013",
    "A CLASS ASSUMPTION, not a measurement, for an agent given into the blood or by mouth that has "
    "no canine harm figure of its own. Set at the measured whole-course serious-event rate of the "
    "canine four-drug protocol at ESCALATED doses -- 3 of 23 dogs hospitalised, read at the "
    "unflattering end of its own interval -- with the range running from that cohort's point "
    "estimate to the highest whole-course haematological rate measured on this line, 9 of 26 "
    "neutropenic. The project's standing rule is that an unmeasured side-effect rate is never "
    "swept flat, because a flat prior is generous and not neutral, and that where no anchor exists "
    "the drug class at its maximum tolerated dose is used and LABELLED as a class assumption. This "
    "is that label. Fourteen of twenty agents in this catalogue have no canine harm figure, and "
    "before this entry existed every one of them contributed nothing to the budget -- which is the "
    "most generous assumption available and would have made the gate meaningless.")

class_assumption(
    "class_serious_harm_cell_therapy", 0.333, 0.133, 0.462, "share of dogs, once over a course",
    Role.HARM, "PMID 35789057",
    "A CLASS ASSUMPTION for a living-cell product with no canine harm figure of its own, set at "
    "the transplant series' own rule-of-three bound for a dog grafted in first remission. The "
    "range runs from the whole series' 2 of 15 to the measured graft-versus-host rate another line "
    "of this project carries for the same procedure. Labelled a class assumption because a "
    "chimeric-receptor T cell is not a marrow graft: it shares the infusion and the immune "
    "activation, not the conditioning or the donor marrow.")

class_assumption(
    "class_serious_harm_targeted_radionuclide", 0.242, 0.130, 0.346,
    "share of dogs, once over a course", Role.HARM, "PMID 22134165",
    "A CLASS ASSUMPTION for the targeted radio-antibody, charged to the LIVER because that is the "
    "organ the canine dose-finding study found failing: liver failure above 405 microcuries per "
    "kilogram. The rate itself is the systemic-agent class figure, because the canine study "
    "reports the dose at which the organ fails rather than a rate at a usable dose. Labelled an "
    "assumption for exactly that reason -- a threshold is not a rate, and this line has no rate.")

convention(
    "attribution_sweep_points", 11.0, "points",
    "How many shares the attribution sweep tests between the two readings of where the comparator "
    "arm's own effect went. A sweep over part of a range is a claim and not a sweep, so this runs "
    "the whole range rather than a flattering part of it.")

convention(
    "attribution_share_highest", 0.9, "share of true growth",
    "The top of the attribution sweep: the largest share of the true growth rate that the "
    "four-drug backbone might have been cancelling. Stops short of one because at one the implied "
    "true growth is infinite -- a backbone that exactly cancelled growth would make the observed "
    "regrowth zero, and it was 56 days, so one is excluded by the observation itself.")

convention(
    "horizons_days", 0.0, "days",
    "Placeholder key so that the horizon list has a home in the ledger; the list itself is "
    "HORIZONS in blood_mortality.py, built from the entries below.")

convention(
    "horizon_one_month_days", 30.0, "days",
    "The first horizon the net-survival gate is read at. Chosen because it is where a programme "
    "that front-loads its procedures is behind: another line of this project was 8 points behind "
    "standard care at 30 days while being far ahead at 540, and had only ever been scored at 540.")

convention(
    "horizon_three_months_days", 90.0, "days",
    "Second horizon. Also roughly where this disease's own treated median sits for the lymphoid "
    "strata, so a programme level with standard care here has bought nothing yet.")

convention(
    "horizon_six_months_days", 180.0, "days",
    "Third horizon, past the longest survival recorded in the myeloid cohorts (121 days).")

convention(
    "horizon_two_years_days", 730.0, "days",
    "Fourth horizon. The transplant series' own statement is that every dog alive past two years "
    "was alive past four, so two years is where that evidence begins to speak.")

convention(
    "horizon_four_years_days", 1460.0, "days",
    "Fifth horizon, and the one the transplant evidence is actually measured at: eight of nine "
    "dogs grafted in first remission were alive past four years.")

convention(
    "exponential_from_a_median", 0.6931471805599453, "natural logs",
    "The natural log of two. A median survival pins one point of a curve; with nothing else "
    "reported, the curve a median alone supports is an exponential with rate ln(2) divided by the "
    "median. Named here rather than written as a literal so that the assumption is visible: it is "
    "an ASSUMPTION ABOUT THE COMPARATOR, and a comparator must be scrutinised as hard as the "
    "programme, because an understated comparator makes any gate too easy to pass.")

convention(
    "serious_event_budget", 0.3333333333333333, "share of dogs",
    "One dog in three: the whole-course serious-event budget this project has used on every line, "
    "stated as the owner's hard gate rather than a preference. Over the WHOLE COURSE and not per "
    "phase, because a budget renewed each phase is not a budget.")

convention(
    "monte_carlo_samples", 4000.0, "samples",
    "How many joint draws the unknown sweep takes. Enough that a share of the space is quoted to "
    "about a percentage point, which is finer than any input here deserves.")

measured(
    "soc_cohort_size_lymphoid", 36.0, "dogs", Role.COMPARATOR,
    Disease.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED, "the treated arm of the comparator cohort",
    "PMID 27402031",
    "Thirty-six dogs treated, which is the denominator behind the 55-day median survival and the "
    "300-day longest survival. Carried as a number in its own right because the one check "
    "available on the assumed survival curve is whether it puts more dogs past the longest "
    "recorded dog than a cohort of this size could hide.")

measured(
    "soc_cohort_size_myeloid", 35.0, "dogs", Role.COMPARATOR, Disease.ACUTE_MYELOID,
    "the treated arm of the myeloid comparator cohort", "PMID 29239119",
    "Thirty-five dogs, the denominator behind the 19-day median and the 121-day longest survival.")

convention(
    "reported_tail_share", 0.05, "share of the samples",
    "Which tail of a swept quantity is reported as its ends: the 5th and 95th of the draws. A "
    "swept figure is always reported as median AND both ends, never as the median alone, because "
    "a number from the middle of a four-order-of-magnitude prior reads as a result when it is a "
    "point in a space.")

transferred(
    "arrest_share_of_growth_kinase_inhibitor", 0.483, "share of the growth rate removed",
    Role.KILL, DOG, Disease.MIXED_CANCER,
    "36 dogs with apocrine gland anal sac carcinoma, and read against four further canine series "
    "of the same drug", "PMID 31977135",
    "Clinical benefit in 69% of dogs, of which PARTIAL RESPONSE 20.7% and STABLE DISEASE 48.3%, "
    "with responders living significantly longer. Across the canine record the same shape repeats: "
    "63 of 85 dogs benefited with stable disease outnumbering response in every tumour type (PMID "
    "22236194); 89% benefited with a median survival of 478 days in heart-base tumours (PMID "
    "33614771); and in inflammatory mammary carcinoma there were NO complete or partial responses "
    "AT ALL with 60% stable disease (PMID 39330809). Against that, a measured negative: in "
    "measurable metastatic osteosarcoma only 3 of 17 dogs were stable and the rest progressed "
    "(PMID 28621057).",
    UNSIGNED,
    "This is an ARREST figure and not a kill, which is the whole point of the entry. The "
    "measurable proxy for arrest is the one the record actually carries: STABLE DISEASE in a large "
    "share of dogs with survival far longer than any volume change predicts, and in one tumour "
    "type stabilisation in 60% of dogs with the response rate at ZERO -- an agent that holds "
    "tumours still while shrinking none is cytostatic, and no amount of it is cytotoxic. Unsigned "
    "because the tumours are not this disease and the direction is not determinable: a blast in "
    "the marrow divides far faster than a carcinoma, which could make the same signalling blockade "
    "worth less, while a liquid tumour needs no new vessels, which is most of what this drug "
    "blocks, and could make it worth less again.",
    qualifier="WHY IT IS CARRIED AT ALL, GIVEN IT CANNOT HELP THE VERDICT. Arrest multiplies the "
              "growth rate; killing subtracts from it. A multiplier can never take a rate below "
              "zero, so on a line whose question is explicitly whether the disease goes below one "
              "cell, this agent contributes NOTHING to closure however well it performs. What it "
              "does do is lower a bar that every route and every site share, so it improves every "
              "margin at once -- and it was previously scored as a KILL, which credited it with "
              "something it cannot do and is the fault another line found when an agent that "
              "removed most of a growth rate came out credited with nothing.",
    lo=0.0, hi=0.60, dist="uniform", spread=Spread.UNCERTAIN_CENTRE)

transferred(
    "increment_from_the_enzyme_over_the_backbone", 0.4231, "multiples of the growth bar",
    Role.KILL, DOG, Disease.NODAL_MIXED,
    "115 dogs with previously untreated lymphoma on an IDENTICAL CHOP backbone, 84 given the "
    "enzyme and 31 not", "PMID 16231719",
    "First remission duration 206 days with the enzyme against 217 days without it (p=0.67); "
    "overall survival 310 against 308 days (p=0.84); overall response 89.3% against 87.1% "
    "(p=0.75); complete response 83.3% against 77.4% (p=0.59); prevalence of neutropenia, "
    "diarrhoea and vomiting and the rate of treatment delays similar (p=0.80). The authors' own "
    "conclusion is that excluding the enzyme from this multidrug protocol does not significantly "
    "affect outcome and that it may be more appropriate to reserve it for relapse.",
    CEILING,
    "A CEILING AND NOT A NIL, WHICH IS A CORRECTION TO HOW THIS ENTRY FIRST READ. It was written "
    "as a measured increment of ZERO, carried as a floor. That confused 'nothing significant in 31 "
    "dogs against 84' with 'no effect', and only the first is supported. At those numbers, with "
    "essentially every dog relapsing so that events are about 115, a log-rank comparison can only "
    "resolve a hazard ratio of about 1.80 (Schoenfeld, two-sided 0.05, 80% power, allocation "
    "0.73/0.27). The backbone cancels 0.4723 of the growth rate, so its net growth is 0.5277g, and "
    "an increment only becomes detectable once removing it raises net growth by that factor -- "
    "which needs an increment of 0.4231 of growth. SO THE STUDY BOUNDS THE ENZYME'S CONTRIBUTION "
    "AT 0.4231 OF GROWTH AND SAYS NOTHING BELOW IT. What survives, and it is still decisive, is "
    "that this line's model credits the agent at 0.64 of the bar on the route a verdict reads -- "
    "ABOVE the bound, in the range where the study did have power. So the model's figure is "
    "contradicted; the increment is not zero and must never be reported as zero. "
    "THE CLEANEST REMOVAL EXPERIMENT IN THE CANINE RECORD, AND IT WAS AN ACCIDENT: the 31 dogs "
    "went without the enzyme because the MANUFACTURER RATIONED IT AT RANDOM, not because anyone "
    "chose who would receive it, so the comparison is quasi-randomised and free of the "
    "indication bias that ruins retrospective drug comparisons. Carried as a FLOOR rather than an "
    "equality for one stated reason: this is multicentric LYMPHOMA, and the asparagine auxotrophy "
    "the enzyme exploits is more pronounced in lymphoBLASTS than in mature lymphoma cells, which "
    "is why the enzyme is a cornerstone of human acute lymphoid leukaemia and an optional extra "
    "in lymphoma. So in the disease this line models the increment could be larger than zero -- "
    "but it cannot be assumed to be, and the only measurement of the increment that exists in "
    "this species puts it at nothing.",
    qualifier="WHAT THIS CONTRADICTS, AND IT IS THIS LINE'S OWN MODEL. The enzyme carried the "
              "catalogue's shared potency multiple, pinned to the whole backbone's remission "
              "rate -- so the model credited it with a kill that no measurement had ever "
              "attributed to it individually. Here is the measurement, and it is a NEGATIVE. "
              "Under the project's own grading that is not an absence of data, it is a number "
              "whose basis is CONTRADICTED, which is one of the two things that is genuinely "
              "open. The consequence is not academic: this one agent carries 0.221 of the "
              "backbone's whole-course mortality, read at the unflattering end of 3 deaths in 37 "
              "dogs, which is more than half the programme's entire death risk. Removing it takes "
              "whole-course treatment death from 0.269 to 0.061 and the worst net-survival gap "
              "from -0.184 to -0.042, both at day 30.",
    lo=0.0, hi=0.4231, dist="uniform", spread=Spread.UNCERTAIN_CENTRE)

transferred(
    "clinical_tumour_lysis_on_the_enzyme", 2.0 / 24.0, "share of dogs once over a course",
    Role.HARM,
    DOG, Disease.NODAL_B, "24 dogs with B-cell high-grade multicentric lymphoma, sampled before "
    "treatment and on days 3, 5 and 8", "PMID 41742550",
    "Laboratory tumour lysis in 5 of 24 dogs (20.8%) and CLINICAL tumour lysis in 2 of 24 (8.3%) "
    "by the Cairo-Bishop criteria. Development of either was STRONGLY ASSOCIATED WITH THE INITIAL "
    "ADMINISTRATION OF THE ASPARAGINE-DEPLETING ENZYME, along with pre-existing kidney disease, "
    "weight loss and metabolic acidosis. No significant difference in clinical outcomes between "
    "the affected and unaffected dogs.",
    CEILING,
    "Transferred to the acute disease as a CEILING ON THE DEATH FIGURE and not as a harm rate of "
    "its own. The mechanism is identical (rapid lysis of a bulky lymphoid burden by the same "
    "agent) and the cell of origin is the same lineage, but the burden in acute leukaemia sits in "
    "the marrow and the blood rather than in nodes, and a marrow burden lyses into the circulation "
    "directly -- which could make the syndrome worse, not better. So nothing here lowers the "
    "expected rate in this disease; what it bounds is the DEATH, because 2 clinical events in 24 "
    "dogs with no attributable death cannot sit beneath a claim that the syndrome kills a fifth "
    "of the dogs it touches.",
    qualifier="GRADED TRANSFERRED FOR THE HARM AND READ ONLY AS A BOUND ON THE DEATH. It is the modern "
              "supportive-care counterpart of the 1987 series this line carries at 3 deaths in 37 "
              "dogs: same mechanism, same agent, 2 clinical events in 24 dogs and NO attributable "
              "death. It therefore bounds the older figure from above rather than replacing it, "
              "and the direction of the difference is supportive care, not biology. The "
              "association with the FIRST administration is what makes this a schedule question "
              "and not only a drug question -- the same shape as this line's bladder finding, "
              "where the same total dose divided over three days took the harm from 24 of 219 to "
              "0 of 57.",
    lo=0.0104, hi=0.2700, dist="uniform", spread=Spread.BETWEEN_INDIVIDUALS)

transferred(
    "aqueous_access_relative_to_spinal_fluid", 1.0, "ratio of the two access fractions",
    Role.ACCESS, DOG, Disease.HEALTHY,
    "5 healthy dogs given 6 mg/kg orally once daily for 2 weeks, with CEREBROSPINAL FLUID, AQUEOUS "
    "HUMOUR AND SYNOVIAL FLUID ASSAYED IN THE SAME DOGS AGAINST CONCURRENT PLASMA",
    "PMID 25691353",
    "Voriconazole concentrations in the CSF, the aqueous humour and the synovial fluid were all "
    "13-30% of the concurrent plasma concentration. The three compartments are reported together "
    "and inside one band: the front of the eye is NOT a tighter compartment than the spinal fluid "
    "in this species.",
    UNSIGNED,
    "THIS IS THE MEASURABLE PROXY FOR A QUESTION THAT WAS BEING TREATED AS UNANSWERABLE. The "
    "front of the eye had NO THERAPEUTIC AGENT on this line -- only radiation reached it, and "
    "radiation is conditioning, so it carries no kill. The reason the site was open is that no "
    "cytotoxic has an anterior-chamber measurement in a dog with this disease, which under this "
    "project's own rule is not a gap but a search that stopped at the concept instead of its "
    "proxy. The operational question is whether the BLOOD-AQUEOUS barrier is tighter than the "
    "BLOOD-BRAIN barrier in a dog, and the way to answer it is to measure both in the same "
    "animals. Someone did, for another drug class. "
    "WHAT IS TRANSFERRED IS THE RATIO BETWEEN TWO COMPARTMENTS AND NOT AN ABSOLUTE FRACTION, "
    "because an absolute fraction is a property of the molecule while the ratio is closer to a "
    "property of the barriers. Voriconazole is small, lipophilic and designed to penetrate, so its "
    "absolute 13-30% says nothing about a hydrophilic cytotoxic; what it does say is that the two "
    "barriers hold the same drug at the same fraction. UNSIGNED, and read for a verdict at the "
    "unflattering end of the band the series itself permits (13/30 = 0.43), because nothing "
    "establishes that a different molecule class divides between the two compartments the same "
    "way -- an actively effluxed cytotoxic could do worse in the eye, and the ciliary epithelium "
    "is a secretory barrier where the choroid plexus is too.",
    qualifier="ANOTHER SPECIES' ROUTE WOULD HAVE BEEN WORSE AND IS NOT USED. The rodent "
              "literature has far more anterior-chamber ratios, but this line's rule is to prefer "
              "a measurement in the compartment at issue, in the species at issue, over any "
              "inference into it -- and this is a measurement in the dog, in both compartments, "
              "in the same dogs, which is the strongest form available for a cross-class "
              "transfer. It remains a TRANSFER and is never graded as a measurement of a "
              "cytotoxic's reach.",
    lo=0.4333, hi=2.3077, dist="uniform", spread=Spread.UNCERTAIN_CENTRE)

derived(
    "access_aqueous_cytarabine_infusion", "fraction of the plasma concentration", Role.ACCESS,
    ("access_csf_cytarabine_infusion", "aqueous_access_relative_to_spinal_fluid"),
    lambda get: (get("access_csf_cytarabine_infusion")
                 * get("aqueous_access_relative_to_spinal_fluid")),
    "The one agent on this line with a MEASURED canine spinal-fluid access, carried into the front "
    "of the eye by the ratio the voriconazole series measured between those two compartments in "
    "the same dogs. Read for a verdict this is 0.62 times 0.4333, because the spinal-fluid figure "
    "is itself measured and the ratio is read at the unflattering end of its band. It is a DERIVED "
    "access and not a measured one, and the site it opens is reported as such.")

convention(
    "rule_of_three_numerator", 3.0, "events",
    "The numerator of the rule-of-three bound: with no events in n subjects the upper 95% bound on "
    "the rate is approximately 3/n. It is why a cohort with no events does not score zero.")

convention(
    "transplant_cohort_grafted_in_first_remission", 10.0, "dogs",
    "The dogs in the transplant series who HAD NOT RELAPSED before transplant, which is the "
    "condition every programme on this line transplants under: 15 dogs in all, 5 of whom had "
    "relapsed, so TEN. Nobody in the ten died in hospital; one died soon after discharge of a "
    "presumed gastric dilatation-volvulus, which is why the paper's own 89% cure rate is 8 of 9 "
    "(PMID 35789057). Against this denominator the directly reported outcome is EIGHT OF TEN ALIVE "
    "PAST FOUR YEARS. Corrected from 9, which removed the dog who died and so defined the cohort "
    "by excluding an event.")

convention(
    "transplant_cohort_minus_the_deaths_NOT_ADMISSIBLE", 9.0, "dogs",
    "CARRIED ONLY TO BE REFUTED, and a verdict must never read it. It is the ten dogs who had not "
    "relapsed with the one who died after discharge removed -- the denominator THIS LINE ITSELF "
    "used for one commit, and the denominator behind the paper's own headline 89%. Defining a "
    "cohort by taking its event out is circular: it guarantees zero events and understates the "
    "ceiling, giving 3 of 9 = 0.333 as a zero-event bound where the honest ten-dog cohort gives "
    "either 3 of 10 = 0.300 with no in-hospital death counted or a 1-of-10 point estimate with the "
    "volvulus counted. A sibling line made the same move one step further, to 15 minus 2 = 13. The "
    "only reason this number is in the ledger is so the comparison can be computed, not asserted.")

convention(
    "stratum_check_swing_factor", 6.7, "multiples",
    "The factor by which a stratum-restricted input is swung to test whether a stratum check is "
    "load-bearing or decorative. Taken from the swing that exposed a sibling line's inert check, so "
    "that the two lines' checks are comparable. A check that does not move under this swing is "
    "registered as inert, with its numbers, rather than reported as a tested stratum.")

transferred(
    "immune_competence_fraction", 1.0, "fraction of a young dog's effector capacity",
    Role.KILL, DOG, Disease.HEALTHY,
    "young against aged beagles, peripheral blood mononuclear cells by multi-colour flow cytometry",
    "PMID 29859828",
    "Aged dogs showed DECREASED PROLIFERATIVE CAPACITY in both CD4+ and CD8+ T lymphocytes, "
    "decreased frequencies of naive-like CD4+ and CD8+ cells, and an increased frequency of "
    "terminal effector-like CD8+ cells, with increased cytokine production. The authors' own "
    "conclusion is that aged dogs display features of immunosenescence similar to other species.",
    CEILING,
    "A PROPERTY OF THE PATIENT, NOT AN ESCAPE ROUTE, which is why it is a single shared term drawn "
    "once per dog rather than one mechanism among thirty-odd. Two sibling lines had it as one "
    "escape of sixteen and absent from a thirty-nine-route list respectively; moved into the "
    "patient model it cost one of them seventeen points of its primary site. A CEILING at 1.0: "
    "full competence reproduces this line's previous answer EXACTLY, so the sweep from half to full "
    "cannot flatter anything, and it is named a dominant unknown because no study in any species "
    "converts an immunosenescence phenotype into a fraction of a clinical kill. "
    "THE READING ERROR TO AVOID, which a sibling line made and corrected: the INCREASED frequency "
    "of terminal effector-like CD8+ cells is not extra capacity. A terminal effector cell is by "
    "definition poorly proliferative, and the same paper reports decreased proliferation in both "
    "subsets, so that rise IS the exhausted phenotype. Increased cytokine production is "
    "inflammaging, not function, and must not be read as a gain either.",
    qualifier="WHICH END A VERDICT READS, AND WHY IT IS NOT THE HEALTHY ONE. The user's standing "
              "instruction is to assume an otherwise healthy dog and to DERIVE rather than "
              "discount, and this disease is not confined to aged dogs -- the cohorts this line "
              "calibrates against carry whatever age distribution they had, which is not an aged "
              "beagle colony. That instruction is honoured by the CEILING being 1.0, so a fully "
              "competent dog stays admissible and is what the reproduction guard checks. It is NOT "
              "honoured by reading the verdict there: this is Role.KILL, and on this line an agent "
              "property is read at its unflattering end because a programme must work in every "
              "dog and not the median one. So a verdict reads 0.5 and the full-competence answer "
              "is reported beside it. Reading a ceiling at its ceiling would be the same fault as "
              "reading a between-dog kill at its centre.",
    lo=0.5, hi=1.0, dist="uniform", spread=Spread.UNCERTAIN_CENTRE)

convention(
    "share_of_the_penalty_for_a_scavenger_cell_agent", 0.5,
    "share of the immune-competence penalty",
    "HALF, and the reason is the EFFECTOR and not the agent's novelty. The canine ageing evidence "
    "behind immune_competence_fraction is T-lymphocyte proliferation, naive-cell frequency and "
    "terminal-effector frequency. It says nothing whatever about macrophages, so an agent that "
    "works by taking a brake off a tissue scavenger cell is charged half the penalty rather than "
    "all of it or none of it: half because the evidence does not reach its effector, not zero "
    "because an aged animal is not plausibly unaffected across every arm of its immune system. "
    "A sibling line found the same split and exempted its own tissue-scavenger activator. "
    "This is a CONVENTION: it is a stated rule for reading evidence onto an effector class, and "
    "no study measures it.",
    role=Role.METHOD)

convention(
    "bisection_steps_for_a_crossover", 60.0, "halvings",
    "How many halvings a crossover search takes. Sixty halvings of any range in [0, 1] resolves it "
    "far below any figure this line reports, so the search is exact for every purpose here and the "
    "number is a method convention rather than a quantity about dogs.",
    role=Role.METHOD)
convention(
    "course_length_tolerance_fraction", 0.25, "fraction of the measured course",
    "How far a requested course length may sit from the one the harm figures were measured over "
    "before the toxicity layer refuses to price it. A CONVENTION bounding what counts as the same "
    "protocol, not an inference about dogs: every harm on this line is a whole-course count with "
    "no exposure dimension, so a figure asked for a materially different length would not move at "
    "all while the kill grew with the days. A quarter is chosen because the measured protocol's "
    "own phases differ by about that much; nothing is claimed about a course outside it, which is "
    "exactly why the layer raises rather than answers there.",
    role=Role.METHOD)
convention(
    "sensitivity_ladder_rungs", 6.0, "readings",
    "How many evenly spaced readings a reported sensitivity ladder shows between zero and the "
    "input's own unflattering end. A ladder exists to show that a margin moves MONOTONICALLY in an "
    "input -- the signature a sibling line told this one to grep for is a worse input giving a "
    "better answer -- so the rungs are spaced from the input's own range and never typed, which "
    "also stops a ladder being drawn over a range the input does not have.",
    role=Role.METHOD)

derived(
    "graft_clears_the_marrow_in_first_remission_point_estimate",
    "share of dogs", Role.RESPONSE,
    ("transplant_cohort_grafted_in_first_remission",),
    lambda get: 8.0 / get("transplant_cohort_grafted_in_first_remission"),
    "The POINT ESTIMATE of the graft's benefit, eight of the ten dogs that had not relapsed alive "
    "past four years. Derived from the cohort size rather than typed, so it cannot drift from the "
    "denominator the risk is read on. It exists because a threshold computed against the benefit's "
    "LOWER BOUND is not the same threshold as one computed against its point estimate, and quoting "
    "either alone claims a precision ten dogs cannot support: a bound belongs against a bound and a "
    "point against a point.")
