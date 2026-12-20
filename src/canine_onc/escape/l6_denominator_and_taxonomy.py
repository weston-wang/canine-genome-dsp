"""Report 181 counted two successes and never stated its denominator.

Report 181 derived a lower bound on L6's eradicated stratum from "two eradications
in two attempts", giving Beta(3, 1) and a 36.8% floor. The numerator is right. The
**denominator was a selection**, and it was never stated: it counted the nimustine
paper (PMID 37756055) and no other canine CNS lymphoma treated to a recorded
outcome. A literature sweep finds treated **failures**, including one with a
same-class nitrosourea.

Three findings follow, and all three move L6 further from closure. That is the
honest direction and it is why this report exists.

1. The floor depends on an unstated choice
------------------------------------------
============================================ ===== =========== ==========
denominator                                  s/n   posterior   5th pct
============================================ ===== =========== ==========
nimustine, primary intent (report 181's)     2/2   Beta(3, 1)  **0.368**
+ same-class nitrosourea salvage failure     2/3   Beta(3, 2)  **0.249**
+ every treated failure found here           2/5   Beta(3, 4)  **0.153**
============================================ ===== =========== ==========

Report 181 took the most favourable denominator silently. Which inclusion rule is
right is genuinely arguable -- the lomustine case was salvage in a dog already
failing systemic therapy, not primary intent -- but *that the choice exists and
changes the floor by 2.4-fold* has to be on the record. Stating the rule is not
optional once the answer depends on it.

2. A named external taxonomy now exists, and L6 does not resolve it
-------------------------------------------------------------------
Invariant 7 permits a completeness claim **only against a named external
taxonomy**. One is now available: Fonti et al. classify 92 nervous-system lymphomas
(45 canine) into **nine pathological patterns** (PMID 36899719). L6 carries a single
cell -- "CNS pharmacological sanctuary" -- decided by one penetration parameter.

A single penetration parameter cannot be the right model for all nine. An
**intravascular** lymphoma plugging meningeal and parenchymal vessels (PMID
36329600, twelve dogs) presents a drug-delivery problem that is not a barrier
problem at all: the neoplastic cells are *inside the lumen*, on the blood side of
the barrier. **Neurolymphomatosis** infiltrating nerve roots and ganglia (PMID
40702997) sits largely outside the blood-brain barrier, behind a blood-nerve
barrier instead. An **extradural** spinal mass -- the most prevalent spinal pattern
in that series -- is not behind the blood-brain barrier either.

So L6's enumeration is not complete against the one named taxonomy available, and
the direction of the error is not uniform: some patterns need *less* penetration
than L6 models, and some need a different barrier entirely. This module records the
mismatch; it does not re-enumerate the route.

3. The barrier is treatment-induced, not static
-----------------------------------------------
Hyokai et al. examined three recurrent canine lymphomas and found P-glycoprotein
and BCRP **negative before** anticancer drug administration and **positive after**,
expressed in capillary endothelium "such as in brain capillaries acting as the
blood-brain barrier" and acting as a blood-tumour barrier (PMID 33518631). Three
dogs, immunohistochemistry, no rate.

Every penetration figure in L6 is a **constant**. If efflux at the barrier is
induced by the course itself, penetration falls across cycles, and a four-infusion
course does not deliver four equal pulses. That is the same direction as report
178's observation that CSF half-lives "tended to decrease with repeated perfusion",
and it is a reason the finite course's later pulses may be worth less than its
first. No rate is available, so nothing here is priced.

What this module does not do
----------------------------
It does **not** claim an exhaustive enumeration. The sweep behind it is a PubMed
search, not a systematic review, and the denominators below are explicitly
"cases found", not "cases existing". It does not re-enumerate L6 against the
taxonomy, does not price efflux induction, and does not move L6.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import comb

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CANINE_CASES_IN_THE_NAMED_TAXONOMY",
    "PATTERNS_IN_THE_NAMED_TAXONOMY",
    "DenominatorRow",
    "TreatedCase",
    "beta_lower_bound",
    "decide_denominator_and_taxonomy",
    "denominator_claim",
    "enumerated_treated_cases",
    "l6_does_not_resolve_the_taxonomy",
    "posterior_under_each_denominator",
    "the_barrier_is_treatment_induced",
    "the_denominator_was_selected",
    "the_floor_depends_on_an_unstated_choice",
    "the_named_external_taxonomy",
    "what_this_enumeration_does_not_establish",
]

#: PMID 36899719: the named external taxonomy invariant 7 requires.
PATTERNS_IN_THE_NAMED_TAXONOMY: int = 9
CANINE_CASES_IN_THE_NAMED_TAXONOMY: int = 45


@dataclass(frozen=True)
class TreatedCase:
    """One canine CNS lymphoma treated to a recorded outcome."""

    pmid: str
    dogs: int
    regimen_class: str
    eradicated: bool
    primary_intent: bool
    same_class_nitrosourea: bool
    outcome: str

    def __post_init__(self) -> None:
        if self.dogs < 1:
            raise ValueError("a case series has at least one dog")
        if not self.pmid or not self.outcome or not self.regimen_class:
            raise ValueError("a case names its source, regimen and outcome")


@dataclass(frozen=True)
class DenominatorRow:
    """One inclusion rule and the floor it yields."""

    rule: str
    successes: int
    trials: int
    lower_bound: float

    def __post_init__(self) -> None:
        if not 0 <= self.successes <= self.trials:
            raise ValueError("successes must lie in [0, trials]")
        if not 0.0 < self.lower_bound < 1.0:
            raise ValueError("a credible lower bound is strictly inside (0, 1)")

    @property
    def posterior(self) -> str:
        """The Beta posterior under a uniform prior."""
        return f"Beta({self.successes + 1}, {self.trials - self.successes + 1})"


def beta_lower_bound(successes: int, trials: int, *, credibility: float = 0.95) -> float:
    """Lower credible bound on a proportion, uniform prior, by bisection on the CDF.

    The posterior is Beta(s+1, n-s+1); for integer parameters its CDF is the
    binomial tail, so no special-function library is needed.
    """
    if not 0 <= successes <= trials:
        raise ValueError("successes must lie in [0, trials]")
    if not 0.0 < credibility < 1.0:
        raise ValueError("credibility is a probability strictly inside (0, 1)")
    alpha, beta = successes + 1, trials - successes + 1
    degree = alpha + beta - 1
    target = 1.0 - credibility

    def cdf(x: float) -> float:
        return sum(
            comb(degree, j) * x**j * (1.0 - x) ** (degree - j) for j in range(alpha, degree + 1)
        )

    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if cdf(mid) < target:
            lo = mid
        else:
            hi = mid
    return hi


def enumerated_treated_cases() -> tuple[TreatedCase, ...]:
    """Canine CNS lymphoma treated to a recorded outcome, as FOUND -- not as existing."""
    return (
        TreatedCase(
            pmid="37756055",
            dogs=2,
            regimen_class="nimustine + prednisolone, primary",
            eradicated=True,
            primary_intent=True,
            same_class_nitrosourea=True,
            outcome=(
                "complete or near-complete remission; censored at 2583 d and 1218 d for the "
                "disease-specific endpoint (the second a competing-risk death)"
            ),
        ),
        TreatedCase(
            pmid="41495378",
            dogs=1,
            regimen_class="CHOP-type then lomustine, salvage",
            eradicated=False,
            primary_intent=False,
            same_class_nitrosourea=True,
            outcome=(
                "CNS involvement developed after the first cycle; euthanized for disease "
                "progression despite the addition of lomustine"
            ),
        ),
        TreatedCase(
            pmid="40702997",
            dogs=1,
            regimen_class="chemotherapy, neurolymphomatosis",
            eradicated=False,
            primary_intent=True,
            same_class_nitrosourea=False,
            outcome="no improvement of clinical signs; fatal, confirmed at postmortem",
        ),
        TreatedCase(
            pmid="37265807",
            dogs=1,
            regimen_class="surgery then observation, brain relapse",
            eradicated=False,
            primary_intent=False,
            same_class_nitrosourea=False,
            outcome="multifocal brain lesions; euthanized on rapid deterioration",
        ),
    )


def the_denominator_was_selected() -> dict:
    """Report 181 counted one paper's successes and no other paper's failures."""
    cases = enumerated_treated_cases()
    return {
        "report_181_numerator": 2,
        "report_181_denominator": 2,
        "report_181_counted_only": "37756055",
        "treated_failures_found": tuple(case.pmid for case in cases if not case.eradicated),
        "same_class_nitrosourea_failures": tuple(
            case.pmid for case in cases if not case.eradicated and case.same_class_nitrosourea
        ),
        "the_denominator_was_never_stated": True,
        "the_numerator_is_unaffected": True,
        "why_it_matters": (
            "the floor is a function of the denominator, so an unstated inclusion rule is an "
            "unstated result; which rule is right is arguable, but that the choice exists and "
            "moves the floor 2.4-fold has to be on the record"
        ),
    }


def posterior_under_each_denominator() -> tuple[DenominatorRow, ...]:
    """The floor under each defensible inclusion rule."""
    rules = (
        ("nimustine, primary intent (report 181's rule)", 2, 2),
        ("+ same-class nitrosourea salvage failure", 2, 3),
        ("+ every treated failure found here", 2, 5),
    )
    return tuple(
        DenominatorRow(
            rule=rule,
            successes=successes,
            trials=trials,
            lower_bound=beta_lower_bound(successes, trials),
        )
        for rule, successes, trials in rules
    )


def the_floor_depends_on_an_unstated_choice() -> dict:
    """How far the floor moves across the inclusion rules."""
    rows = posterior_under_each_denominator()
    bounds = [row.lower_bound for row in rows]
    return {
        "floors": {row.rule: row.lower_bound for row in rows},
        "highest": max(bounds),
        "lowest": min(bounds),
        "fold_span": max(bounds) / min(bounds),
        "report_181_reported": max(bounds),
        "report_181_took_the_most_favourable_rule": True,
        "every_rule_still_leaves_the_complement_open": all(bound < 0.5 for bound in bounds),
    }


def the_named_external_taxonomy() -> dict:
    """The taxonomy invariant 7 requires before completeness can be claimed."""
    return {
        "source": "PMID 36899719 (Fonti et al., 92 nervous-system lymphomas)",
        "canine_cases": CANINE_CASES_IN_THE_NAMED_TAXONOMY,
        "patterns": PATTERNS_IN_THE_NAMED_TAXONOMY,
        "patterns_named_in_the_abstract": (
            "extradural spinal (most prevalent spinal pattern in both species)",
            "forebrain meningeal",
            "lymphomatosis cerebri (first described in a dog in that series)",
        ),
        "the_remaining_patterns_are_not_named_here": True,
        "why_not": (
            "the abstract names only some of the nine; inventing the rest would be "
            "fabrication, so the count is cited and the list is not completed"
        ),
    }


def l6_does_not_resolve_the_taxonomy() -> dict:
    """One penetration parameter cannot model nine anatomical patterns."""
    return {
        "l6_cells": 1,
        "l6_deciding_parameter": "a single CNS penetration fraction, phi",
        "taxonomy_patterns": PATTERNS_IN_THE_NAMED_TAXONOMY,
        "patterns_that_are_not_a_barrier_problem": (
            (
                "intravascular lymphoma: neoplastic cells occupy the vessel LUMEN, on the "
                "blood side of the barrier (PMID 36329600, twelve dogs)"
            ),
            (
                "neurolymphomatosis: infiltrates nerve roots and ganglia, behind a "
                "blood-nerve barrier rather than the blood-brain barrier (PMID 40702997)"
            ),
            (
                "extradural spinal masses, the most prevalent spinal pattern, are not behind "
                "the blood-brain barrier at all"
            ),
        ),
        "the_error_is_not_uniform_in_direction": True,
        "why": (
            "some patterns need LESS penetration than L6 models and some sit behind a "
            "different barrier entirely, so the mismatch cannot be signed without "
            "re-enumerating the route"
        ),
        "enumeration_is_complete_against_the_named_taxonomy": False,
        "this_module_re_enumerates_nothing": True,
    }


def the_barrier_is_treatment_induced() -> dict:
    """P-gp and BCRP appear at the barrier AFTER chemotherapy, not before."""
    return {
        "source": "PMID 33518631 (Hyokai et al., three recurrent canine lymphomas)",
        "dogs": 3,
        "method": "immunohistochemistry",
        "before_treatment": "negative for both P-glycoprotein and BCRP",
        "after_treatment": "positive for both, in capillary endothelium",
        "site": "capillary endothelial cells, 'such as in brain capillaries acting as the BBB'",
        "l6_treats_penetration_as": "a constant",
        "consequence_if_true": (
            "penetration falls across a course, so a four-infusion course does not deliver "
            "four equal pulses and its later pulses are worth less than its first"
        ),
        "same_direction_as": (
            "report 178's observation that CSF half-lives tended to decrease with repeated "
            "perfusion"
        ),
        "a_rate_is_available": False,
        "priced_here": False,
    }


def decide_denominator_and_taxonomy() -> dict:
    """L6 is unmoved, and every finding here moves it further from closure."""
    span = the_floor_depends_on_an_unstated_choice()
    return {
        "report_181_floor": span["report_181_reported"],
        "floor_under_the_widest_rule": span["lowest"],
        "fold_span": span["fold_span"],
        "every_rule_leaves_the_complement_open": span["every_rule_still_leaves_the_complement_open"],
        "enumeration_complete_against_the_named_taxonomy": False,
        "efflux_induction_priced": False,
        "route_re_enumerated": False,
        "route_moved": False,
        "verdict": (
            "Report 181's 36.8% floor rested on an unstated inclusion rule that counted one "
            "paper's two successes and no other paper's failures; a same-class nitrosourea "
            "failure exists, and the floor runs from 0.368 to 0.153 across defensible rules -- "
            "a 2.4-fold span, every value of which still leaves the complement open. A named "
            "external taxonomy of nine canine patterns is now available and L6's single "
            "penetration cell does not resolve it, with the mismatch running in both "
            "directions. And efflux at the barrier is treatment-INDUCED, so L6's constant "
            "penetration is the wrong shape for a multi-cycle course. L6 remains PARTIAL and "
            "the programme remains NOT DURABLE."
        ),
    }


def denominator_claim() -> Claim:
    """The graded claim: a selection effect in report 181's posterior."""
    return Claim(
        name="L6 stratum floor depends on an unstated denominator",
        statement=(
            "Report 181's Beta(3, 1) posterior counted the nimustine paper's two eradications "
            "and no treated failure from any other report. At least one same-class nitrosourea "
            "failure is on record (lomustine, PMID 41495378), and across defensible inclusion "
            "rules the 95% lower bound on the eradicated stratum runs from 0.368 down to "
            "0.153. Every rule still leaves the complement open, so the route's status is "
            "unchanged, but the floor quoted in report 181 is the most favourable available."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMID 37756055, 41495378, 40702997, 37265807 (treated canine CNS lymphoma "
                "outcomes), with PMID 36899719 as the named taxonomy"
            ),
            note=(
                "The enumeration is a PubMed sweep, NOT a systematic review: the denominators "
                "are cases found, not cases existing, so the lowest floor here is itself an "
                "upper bound on what a complete enumeration would give. Pooling salvage with "
                "primary-intent treatment is arguable; the point is that the rule was never "
                "stated and the answer depends on it."
            ),
            scope="population",
        ),
        load_bearing=True,
        tags=("L6", "denominator", "selection", "taxonomy", "correction"),
    )


def what_this_enumeration_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it is NOT an exhaustive enumeration: a PubMed search is not a systematic review, "
            "so the denominators are cases found rather than cases existing and even the "
            "lowest floor here may be optimistic"
        ),
        (
            "it does not establish which inclusion rule is correct; pooling salvage lomustine "
            "with primary-intent nimustine is arguable in both directions"
        ),
        (
            "it does not re-enumerate L6 against the nine-pattern taxonomy, and the mismatch "
            "it records cannot be signed without that work"
        ),
        (
            "it does not price efflux induction at the barrier: three dogs and "
            "immunohistochemistry give a direction, not a rate"
        ),
        (
            "it does not disturb report 181's eradication deduction, which rests on the two "
            "dogs' own survival against the cohort's growth floor and is independent of any "
            "denominator"
        ),
    )
