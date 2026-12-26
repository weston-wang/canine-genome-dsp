"""Personalized medicine: what per-patient data changes in an escape ledger, and what it does not.

This module exists because the question "did you consider personalized medicine?" exposed a
gap, and because the gap turned out to be a *different shape* from the immunotherapy gap
that report 029 closed. Immunotherapy was a missing **modality**: agents that exist and
reach an axis the catalogue could not reach. Personalization is not that. It adds no agent.
It changes the **scope of a claim**, and the platform had no way to express scope at all.

The structural gap
------------------
``escape.evidence.Grade.MEASURED`` already reads *"measured in the case under analysis"* --
the vocabulary anticipates patient scope. But ``Provenance`` carries ``grade``, ``source``,
``note`` and ``transfer_direction`` and **no scope field**, so every one of the 250 ledger
cells silently reads "the case" as *the disease*. A closure measured in one dog and a
closure measured across a population are graded identically today. That is the defect.

What canine personalization actually is, in evidence
----------------------------------------------------
It is not speculative. ImpriMed's platform (PMID:33025640) took fresh fine-needle aspirates
from **261** canine lymphoma patients, ran ex vivo chemosensitivity plus immunophenotyping,
and trained per-drug random forests to predict VCOG response for doxorubicin, vincristine,
cyclophosphamide, lomustine and rabacfosadine.

**Use the test-set number.** The paper reports *"most models showed a test set ROC-AUC >
0.65, and all models had overall ROC-AUC > 0.95"*. The 0.95 figure is computed over the
training data as well, so it does not estimate out-of-sample discrimination; only the
**0.65** bears on a new dog. Per AGENTS.md invariant 6, 0.65 is the number that must face a
baseline. It is modest discrimination, not a solved selection problem.

The result that matters for durability
--------------------------------------
Personalization is documented to improve **response**, and there is a canine case showing it
did not deliver **durability**: in PMID:41929729 ex vivo drug sensitivity testing selected
lomustine as rescue, a second complete remission followed, and the dog relapsed **38 days**
after the first lomustine dose and died.

That is this platform's entire thesis in one case. A better-chosen agent moves the dog
*within* the existing axis coverage; it does not close an escape route. Hence:

**Selection invariance.** Personalization is a *selection operator on an existing agent
set*, so the axes that set can reach are invariant under it. The ImpriMed panel is five
cytotoxics already in ``THERAPY_CATALOG.json``; choosing better among them cannot make L1
(efflux) or L5 (persisters) anything other than ABSENT, because no member of the set is an
efflux inhibitor or a persister-directed agent. Compare ``combination_exhaustion``: coverage
is a property of the *set*, and personalization does not enlarge the set.

Where personalization genuinely bites
-------------------------------------
It dissolves the sampling limitation that report 030 hit. There, the finding was that Monte
Carlo cannot repair "2 of 7 dogs responded", because that is a fact about which dogs were
observed, not about a parameter. Re-scoping the claim to one dog dissolves it -- and
replaces it with a **selection** problem: can you tell in advance which dog? ROC-AUC 0.65 is
the measured answer: barely. The problem is not removed, it is converted into one that is
measurable, which is progress, not closure.

The honest negative on summary statistics
-----------------------------------------
Canine lymphoma is predominantly B-cell, and the venetoclax L4 lead is refused on a
population figure: non-indolent B-cell EC50 **288 +/- 700 uM** against T-cell **0.023 +/-
0.018 uM** (PMID:36433867, 18 dogs). An SD 2.4x the mean of a non-negative quantity is the
signature of heavy right skew, so the reported summary is compatible with a sensitive
subset. :func:`admissible_sensitive_fraction` bounds this distribution-free, and the answer
is that the summary permits **anywhere from 0% to ~85%** of B-cell dogs to sit below a
reachable concentration.

Note the direction carefully: that is an **upper** bound, so it cannot prove a sensitive
subset exists. It proves only that the summary statistics do not settle the question --
in either direction. The individual EC50s were measured per dog and then compressed away in
reporting, which is precisely the information personalization needs. **No route moves on
this.** It is a statement about what the published summary can and cannot support.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

__all__ = [
    "ASSAY_GUIDED_RESCUE",
    "EX_VIVO_PLATFORM",
    "PatientScope",
    "PersonalizationEffect",
    "admissible_sensitive_fraction",
    "personalization_effect",
    "scope_is_expressible",
]


class PatientScope(str, Enum):
    """The missing axis: who a claim is about. Today every ledger cell is POPULATION."""

    POPULATION = "the disease as a class"
    STRATUM = "a named sub-class (e.g. B- vs T-lineage)"
    INDIVIDUAL = "one dog, measured in that dog"


@dataclass(frozen=True)
class _Study:
    pmid: str
    n: int
    finding: str


#: MEASURED, PMID:33025640 -- ex vivo chemosensitivity + immunophenotyping -> response model.
EX_VIVO_PLATFORM = _Study(
    pmid="PMID:33025640",
    n=261,
    finding=(
        "per-drug random forests over ex vivo chemosensitivity and immunophenotype predict "
        "VCOG response for doxorubicin, vincristine, cyclophosphamide, lomustine and "
        "rabacfosadine; TEST-set ROC-AUC > 0.65 for most models (the >0.95 'overall' figure "
        "includes training data and does not estimate out-of-sample discrimination)"
    ),
)

#: MEASURED, PMID:41929729 -- assay-guided rescue achieved response but not durability.
ASSAY_GUIDED_RESCUE = _Study(
    pmid="PMID:41929729",
    n=1,
    finding=(
        "ex vivo drug sensitivity testing selected lomustine as rescue in a T-cell "
        "mediastinal-to-multicentric lymphoma; a second complete remission followed, then "
        "relapse 38 days after the first lomustine dose, and the dog died"
    ),
)


def admissible_sensitive_fraction(mean: float, sd: float, threshold: float) -> float:
    """Largest fraction of a non-negative population that could lie below ``threshold``.

    Distribution-free, from the first two moments alone. For ``X >= 0`` with ``E[X] = mu``
    and ``E[X^2] = sd^2 + mu^2``, writing ``p = P(X <= t)``::

        E[X . 1{X>t}] >= mu - t*p                     (the low part contributes at most t*p)
        E[X . 1{X>t}]^2 <= E[X^2] . P(X>t)            (Cauchy-Schwarz)
        =>  (mu - t*p)^2 <= (sd^2 + mu^2) . (1 - p)

    The largest ``p`` satisfying that is returned. This is an **upper** bound: it can show a
    summary is *consistent* with a sensitive subset, never that one exists.
    """
    if mean <= 0 or sd < 0 or threshold < 0:
        raise ValueError("mean must be positive; sd and threshold non-negative")
    if threshold >= mean:
        return 1.0
    m2 = sd * sd + mean * mean
    lo, hi = 0.0, 1.0
    for _ in range(200):  # bisection on a monotone feasibility test
        p = (lo + hi) / 2.0
        if (mean - threshold * p) ** 2 <= m2 * (1.0 - p):
            lo = p
        else:
            hi = p
    return lo


def scope_is_expressible() -> bool:
    """Whether ``Provenance`` can record WHO a claim is about. Currently it cannot."""
    from canine_onc.escape.evidence import Provenance

    return any(
        f in Provenance.__dataclass_fields__ for f in ("scope", "patient_scope", "cohort")
    )


@dataclass(frozen=True)
class PersonalizationEffect:
    """What personalization does and does not do to an escape ledger."""

    adds_mechanism_class: bool
    enlarges_agent_set: bool
    changes_claim_scope: bool
    closes_any_route: bool
    scope_currently_expressible: bool
    selection_discrimination_auc: float
    durability_counterexample: str
    verdict: str


def personalization_effect() -> PersonalizationEffect:
    """The analysis. Nothing closes; the gap is in scope, not in coverage."""
    return PersonalizationEffect(
        adds_mechanism_class=False,
        enlarges_agent_set=False,
        changes_claim_scope=True,
        closes_any_route=False,
        scope_currently_expressible=scope_is_expressible(),
        selection_discrimination_auc=0.65,
        durability_counterexample=ASSAY_GUIDED_RESCUE.finding,
        verdict=(
            "Personalization is a SELECTION OPERATOR on an existing agent set, not a "
            "mechanism class. Axis coverage is invariant under it, so L1 and L5 stay ABSENT "
            "however well the five-cytotoxic panel is chosen among. It is nevertheless a "
            "real gap: it re-scopes a claim from the disease to the dog, and Provenance has "
            "no scope field, so a closure measured in one dog grades identically to one "
            "measured across a population. It improves RESPONSE (test ROC-AUC > 0.65, "
            "PMID:33025640) with a documented canine case of response WITHOUT durability "
            "(relapse 38 d after assay-guided complete remission, PMID:41929729). No route "
            "moves."
        ),
    )
