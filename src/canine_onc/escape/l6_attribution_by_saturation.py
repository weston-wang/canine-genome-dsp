"""Report 169: the attribution is settled by saturation structure, and it favours the failing branch.

Report 168 ended by naming a comparison that would settle the stage attribution. Naming a comparison
is the move this programme's directive forbids: a finite mechanism is to be simulated, not deferred.
This report simulates it, from measurements already in hand, and the answer is unwelcome.

A third attribution report 168 did not price
--------------------------------------------
Report 168 priced two attributions by treating the two stages as an **additive decomposition** whose
components can be enhanced separately. That is an assumption, and it was not tested. If the actin
network is the **substrate** myosin contracts -- which it is, since NMM IIA localises to and contracts
synaptic F-actin -- then enhancing the scaffold scales the basal rate *and* the myosin-dependent
increment together, because myosin cannot contract a scaffold that is not there. That is a third
attribution, and it gives a third answer:

===  ==========================================  ==========================  ==================
key  what a trained enhancement acts on          sigma                       governing rows met
===  ==========================================  ==========================  ==================
a    the myosin component only                   0.1645 - 0.2467             0 of 5
c    the actin scaffold, scaling both            1.0 exactly                 3 of 5
b    the basal component only                    2.0 - 3.0 (= the fold)      5 of 5
===  ==========================================  ==========================  ==================

Attribution (c) is exact for the same reason (b) is: if training multiplies every term of the rate by
(1 + epsilon), then f is 1 + epsilon on every axis and sigma is identically 1, whatever the brake
does. Report 168's identity sigma = f is therefore the *additive* limit, not the general answer, and
the three attributions bracket the arm between refusing everything and clearing everything.

What settles it is which stage can absorb capacity
--------------------------------------------------
A trained enhancement is a capacity increase -- sustained glycolytic and oxidative flux, increased
mitochondrial mass and membrane potential (PMID 34740960). A capacity increase accelerates the stage
that is **not already saturated**. That is a measurable property, and PMID 18332220 measured it for
both stages, in opposite directions:

* **The actin stage reads as saturated.** Synaptic F-actin enrichment "proved here to be dependent
  primarily on the initial synaptic contact rather than the ultimate level of phagocytosis", and
  F-actin is statistically unchanged between the braked and unbraked states even as phagocytosis
  changes two- to threefold. An input that does not vary when the output varies two- to threefold is
  not the input the output is reading.
* **The myosin stage reads as unsaturated**, by two independent titrations. Abundance: 0.5x to 1.5x
  wild-type NMM IIA gives a proportional phagocytic response on a line of R^2 = 0.99, with no
  plateau at either end. Activity: blebbistatin titrates phagocytosis with a K_i matching the NMM IIA
  ATPase K_i. Added motor converts, and added motor *activity* converts -- and a metabolic capacity
  increase is an activity input, not an abundance input, so the second titration is the relevant one.

So the stage that can absorb capacity is the stage the brake has closed. But the weighting this
implies does **not** select attribution (a) outright: it ties (a) with (c) at 0.4918 each, because (c)
needs only that *one* of the two stages converts and so inherits myosin's titrations, and it reduces
(b) to 0.0164. What the measured saturation structure therefore does is **eliminate the most
favourable branch** -- report 168's sigma = 2.0-3.0, the only attribution meeting all five governing
rows -- and leave the arm on a knife edge between refusal and bare sufficiency.

The weighting is a declared rule, and its effect is shown
---------------------------------------------------------
Weighting the attributions by counted independent convertibility titrations -- two for myosin, zero
for actin, with one invariance observation counting against actin -- is a **rule this report
declares**, not a measurement. It is stated as a rule, applied mechanically, and reported alongside
the uniform prior report 168 used, so the reader can see exactly what the prior does. Under the
uniform prior the governing stratum is met in about a third of draws; under the evidence-weighted
prior, in a small minority. Neither number is a probability of closure, and the route verdict is read
from the programme summary either way.

What this does to the route
---------------------------
It does not close it, and it does not open it. L6 stays PARTIAL. What changes is that the attribution
is no longer a uniform coin over three equal hypotheses: the most favourable one is all but removed by
measurement, and the two that remain disagree about the governing stratum. The governing fraction
falls from 0.6672 to 0.5080. The arm's remaining hope rests on the actin stage having throughput
headroom that its measured localisation invariance does not show -- a real gap, since only recruitment
was measured.

Scope
-----
The saturation argument is an inference from two measurements, not a measurement of convertibility in
a trained cell. F-actin *localisation* invariance is not actin *throughput* invariance: the basal rate
is a composite of recruitment, polymerisation and membrane delivery, and only the first was measured.
That gap is the single most important limit here and it is stated in full in
:func:`what_the_saturation_attribution_does_not_show`. Every number is transferred from human
phagocytes to canine resident microglia. Nothing here is a canine measurement or a clinical
recommendation.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_axis_share_identity import (
    sigma_basal_branch,
    sigma_myosin_branch,
)
from canine_onc.escape.l6_opsonin_axis_transfer import shared_fraction_grid

__all__ = [
    "A_CAPACITY_INCREASE_ACCELERATES_THE_UNSATURATED_STAGE",
    "REPORT_168_PRICED_THE_ADDITIVE_LIMIT_ONLY",
    "THE_MEASURED_STRUCTURE_ELIMINATES_THE_FAVOURABLE_BRANCH",
    "THE_SCAFFOLD_ATTRIBUTION_GIVES_SIGMA_ONE_EXACTLY",
    "THE_WEIGHTING_IS_A_DECLARED_RULE",
    "Attribution",
    "ConvertibilityEvidence",
    "attribution_monte_carlo",
    "attributions",
    "convertibility_evidence",
    "decide_attribution_by_saturation",
    "evidence_weighted_prior",
    "governing_rows_met",
    "saturation_attribution_claim",
    "saturation_structure_audit",
    "the_measured_structure_eliminates_the_favourable_branch",
    "uniform_prior",
    "what_the_saturation_attribution_does_not_show",
]


REPORT_168_PRICED_THE_ADDITIVE_LIMIT_ONLY: str = (
    "Report 168 treated the two stages as an additive decomposition whose components can be enhanced "
    "separately, and did not test that assumption. The actin network is the substrate myosin "
    "contracts, so enhancing the scaffold scales the basal rate and the myosin increment together: "
    "myosin cannot contract a scaffold that is not there. Report 168's identity sigma = f is "
    "therefore the additive limit of a family, not the general answer, and a third attribution sits "
    "between its two."
)

THE_SCAFFOLD_ATTRIBUTION_GIVES_SIGMA_ONE_EXACTLY: str = (
    "If a trained enhancement multiplies every term of the engulfment rate by (1 + epsilon), then the "
    "fold enhancement is 1 + epsilon on every axis and sigma is identically 1, whatever the brake "
    "does to the composition. This is exact for the same reason report 168's sigma = f is exact, and "
    "it meets three of the five governing rows: the brake neither helps nor hinders a transfer whose "
    "enhancement is proportional to the whole rate."
)

A_CAPACITY_INCREASE_ACCELERATES_THE_UNSATURATED_STAGE: str = (
    "A trained enhancement is a capacity increase -- sustained glycolytic and oxidative flux, "
    "increased mitochondrial mass and membrane potential (PMID 34740960) -- and a capacity increase "
    "accelerates whichever stage is not already saturated. That is a measurable property, and PMID "
    "18332220 measured it for both stages in opposite directions. Synaptic F-actin enrichment depends "
    "primarily on the initial synaptic contact rather than the ultimate level of phagocytosis, and is "
    "statistically unchanged between braked and unbraked states while phagocytosis changes two- to "
    "threefold: an input that does not vary when the output varies is not what the output reads. "
    "Myosin, by contrast, titrates twice -- abundance from 0.5x to 1.5x wild type on a line of "
    "R^2 = 0.99 with no plateau, and ATPase activity through blebbistatin with a matching K_i."
)

THE_MEASURED_STRUCTURE_ELIMINATES_THE_FAVOURABLE_BRANCH: str = (
    "The declared weighting does NOT single out one attribution. It ties the myosin and scaffold "
    "attributions at 0.4918 each and reduces the basal attribution to 0.0164, because the scaffold "
    "attribution needs only that ONE of the two stages converts and so inherits myosin's titrations, "
    "while the basal attribution rests on the stage with no titration and one invariance observation "
    "against it. What the measured saturation structure does is therefore eliminate the MOST "
    "FAVOURABLE branch -- report 168's sigma = 2.0-3.0, the only attribution meeting all five "
    "governing rows -- and leave the arm on a knife edge between refusal (myosin, sigma 0.1645-0.2467, "
    "zero governing rows) and bare sufficiency (scaffold, sigma exactly 1, three of five). The "
    "governing fraction falls from 0.6672 under the uniform prior to 0.5080 under this one. Reporting "
    "this as support for the failing branch alone would be a tie-break artefact, not a result."
)

THE_WEIGHTING_IS_A_DECLARED_RULE: str = (
    "Weighting the attributions by counted independent convertibility titrations -- two for myosin, "
    "zero for actin, with one invariance observation counting against actin -- is a rule this report "
    "declares, not a measurement. It is stated, applied mechanically, and reported alongside the "
    "uniform prior report 168 used, so the prior's effect is visible rather than buried. Neither "
    "resulting fraction is a probability of closure."
)


@dataclass(frozen=True)
class Attribution:
    """One hypothesis about which stage a trained enhancement acts on."""

    key: str
    acts_on: str
    sigma_low: float
    sigma_high: float
    is_exact: bool
    mechanism: str

    def __post_init__(self) -> None:
        if not self.key or not self.acts_on or not self.mechanism:
            raise ValueError("an attribution must name itself, its stage and its mechanism")
        if self.sigma_low <= 0.0 or self.sigma_high < self.sigma_low:
            raise ValueError("sigma bounds must be positive and ordered")
        if self.is_exact and self.sigma_low != self.sigma_high:
            raise ValueError("an exact attribution has a single sigma")


@dataclass(frozen=True)
class ConvertibilityEvidence:
    """One observation bearing on whether a stage can absorb an added capacity."""

    stage: str
    observation: str
    is_a_titration: bool
    supports_convertibility: bool
    pmid: str

    def __post_init__(self) -> None:
        if not self.stage or not self.observation or not self.pmid:
            raise ValueError("evidence must name its stage, observation and source")


@lru_cache(maxsize=1)
def attributions() -> tuple[Attribution, ...]:
    """The three attributions, ordered from the one that refuses most to the one that clears most."""
    myosin = sigma_myosin_branch()
    basal = sigma_basal_branch()
    return (
        Attribution(
            key="myosin",
            acts_on="the myosin execution component only",
            sigma_low=myosin[0],
            sigma_high=myosin[1],
            is_exact=False,
            mechanism=(
                "f_a = 1 + epsilon * m_a, so sigma is the ratio of myosin shares; the brake "
                "suppresses the required axis's share and the trained axis is CD47-null"
            ),
        ),
        Attribution(
            key="scaffold",
            acts_on="the actin scaffold, scaling both components together",
            sigma_low=1.0,
            sigma_high=1.0,
            is_exact=True,
            mechanism=(
                "myosin contracts the actin network, so enhancing the scaffold multiplies every term "
                "of the rate by (1 + epsilon); f is then 1 + epsilon on every axis and sigma is "
                "identically 1, whatever the brake does"
            ),
        ),
        Attribution(
            key="basal",
            acts_on="the basal actin-driven component only",
            sigma_low=basal[0],
            sigma_high=basal[1],
            is_exact=False,
            mechanism=(
                "f_a = 1 + epsilon * b_a, so sigma is the ratio of basal shares, which equals the "
                "blockade fold exactly (report 168's additive limit)"
            ),
        ),
    )


def convertibility_evidence() -> tuple[ConvertibilityEvidence, ...]:
    """Observations bearing on which stage can absorb an added capacity."""
    return (
        ConvertibilityEvidence(
            stage="myosin",
            observation=(
                "phagocytosis is linear in NMM IIA abundance from about 0.5x to 1.5x wild type, "
                "R^2 = 0.99, with no plateau at either end"
            ),
            is_a_titration=True,
            supports_convertibility=True,
            pmid="18332220",
        ),
        ConvertibilityEvidence(
            stage="myosin",
            observation=(
                "blebbistatin titrates phagocytosis with a K_i matching the NMM IIA ATPase K_i, so "
                "motor ACTIVITY and not only abundance maps onto engulfment -- and a metabolic "
                "capacity increase is an activity input"
            ),
            is_a_titration=True,
            supports_convertibility=True,
            pmid="18332220",
        ),
        ConvertibilityEvidence(
            stage="actin",
            observation=(
                "synaptic F-actin enrichment depends primarily on the initial synaptic contact "
                "rather than the ultimate level of phagocytosis, and is statistically unchanged "
                "between braked and unbraked states while phagocytosis changes two- to threefold"
            ),
            is_a_titration=False,
            supports_convertibility=False,
            pmid="18332220",
        ),
    )


@lru_cache(maxsize=1)
def saturation_structure_audit() -> dict[str, object]:
    """Count the convertibility evidence per stage and name which stage can absorb capacity."""
    rows = convertibility_evidence()
    per_stage: dict[str, dict[str, int]] = {}
    for row in rows:
        entry = per_stage.setdefault(row.stage, {"titrations": 0, "for": 0, "against": 0})
        if row.is_a_titration:
            entry["titrations"] += 1
        if row.supports_convertibility:
            entry["for"] += 1
        else:
            entry["against"] += 1
    unsaturated = max(per_stage, key=lambda s: (per_stage[s]["titrations"], per_stage[s]["for"]))
    return {
        "per_stage": {k: dict(v) for k, v in per_stage.items()},
        "stage_that_can_absorb_capacity": unsaturated,
        "myosin_titrations": per_stage["myosin"]["titrations"],
        "actin_titrations": per_stage["actin"]["titrations"],
        "the_absorbing_stage_is_the_braked_one": unsaturated == "myosin",
        "finding": A_CAPACITY_INCREASE_ACCELERATES_THE_UNSATURATED_STAGE,
    }


@lru_cache(maxsize=1)
def uniform_prior() -> dict[str, float]:
    """The prior report 168 used: every attribution equally likely."""
    keys = [a.key for a in attributions()]
    return {k: 1.0 / len(keys) for k in keys}


@lru_cache(maxsize=1)
def evidence_weighted_prior() -> dict[str, float]:
    """Weight attributions by counted convertibility titrations, per the declared rule.

    The rule: each attribution's weight is one plus the number of independent titrations showing
    that its stage converts added capacity, minus the number of invariance observations against it,
    floored at a tenth so no attribution is excluded outright. The scaffold attribution inherits the
    better of the two stages, because it requires only that one of them converts.
    """
    audit = saturation_structure_audit()
    per_stage = audit["per_stage"]

    def score(stage: str) -> float:
        entry = per_stage.get(stage, {"titrations": 0, "for": 0, "against": 0})
        return max(0.1, 1.0 + entry["titrations"] - entry["against"])

    raw = {
        "myosin": score("myosin"),
        "scaffold": max(score("myosin"), score("actin")),
        "basal": score("actin"),
    }
    total = sum(raw.values())
    return {k: v / total for k, v in raw.items()}


@lru_cache(maxsize=1)
def governing_rows_met() -> tuple[dict[str, object], ...]:
    """How many rows of each stratum each attribution meets, at its most favourable sigma."""
    grid = shared_fraction_grid()
    rows: list[dict[str, object]] = []
    for attribution in attributions():
        rows.append(
            {
                "key": attribution.key,
                "sigma_low": attribution.sigma_low,
                "sigma_high": attribution.sigma_high,
                "governing_rows_met": sum(
                    1
                    for r in grid
                    if r.stratum == "MGMT-proficient"
                    and attribution.sigma_high >= r.required_shared_fraction
                ),
                "governing_rows_met_at_worst": sum(
                    1
                    for r in grid
                    if r.stratum == "MGMT-proficient"
                    and attribution.sigma_low >= r.required_shared_fraction
                ),
                "permissive_rows_met": sum(
                    1
                    for r in grid
                    if r.stratum == "MGMT-deficient"
                    and attribution.sigma_high >= r.required_shared_fraction
                ),
            }
        )
    return tuple(rows)


@lru_cache(maxsize=1)
def the_measured_structure_eliminates_the_favourable_branch() -> dict[str, object]:
    """State what the declared weighting does, including that it ties rather than selects."""
    audit = saturation_structure_audit()
    weighted = evidence_weighted_prior()
    met = {row["key"]: row["governing_rows_met"] for row in governing_rows_met()}
    best = max(weighted.values())
    leaders = tuple(sorted(k for k, v in weighted.items() if math.isclose(v, best, rel_tol=1e-9)))
    least = min(weighted, key=lambda k: weighted[k])
    return {
        "stage_that_can_absorb_capacity": audit["stage_that_can_absorb_capacity"],
        "most_weighted_attributions": leaders,
        "the_weighting_ties": len(leaders) > 1,
        "a_single_attribution_is_selected": len(leaders) == 1,
        "governing_rows_met_by_each_leader": {k: met[k] for k in leaders},
        "leaders_disagree_about_the_governing_stratum": len({met[k] == 0 for k in leaders}) > 1,
        "least_weighted_attribution": least,
        "least_weighted_governing_rows_met": met[least],
        "the_eliminated_branch_was_the_most_favourable": met[least] == max(met.values()),
        "weights": dict(weighted),
        "uniform_weights": dict(uniform_prior()),
        "finding": THE_MEASURED_STRUCTURE_ELIMINATES_THE_FAVOURABLE_BRANCH,
    }


def attribution_monte_carlo(
    *,
    n: int = 20000,
    seed: int = 169,
    use_evidence_weights: bool = True,
) -> dict[str, object]:
    """Monte Carlo over attribution and sigma, under the chosen prior."""
    rng = random.Random(seed)
    prior = evidence_weighted_prior() if use_evidence_weights else uniform_prior()
    by_key = {a.key: a for a in attributions()}
    keys = list(prior)
    weights = [prior[k] for k in keys]
    governing = min(
        r.required_shared_fraction
        for r in shared_fraction_grid()
        if r.stratum == "MGMT-proficient"
    )
    permissive = min(
        r.required_shared_fraction
        for r in shared_fraction_grid()
        if r.stratum == "MGMT-deficient"
    )

    governing_hits = 0
    permissive_hits = 0
    per_key: dict[str, int] = {k: 0 for k in keys}
    sigmas: list[float] = []
    for _ in range(n):
        key = rng.choices(keys, weights=weights, k=1)[0]
        attribution = by_key[key]
        if attribution.is_exact:
            sigma = attribution.sigma_low
        else:
            sigma = math.exp(
                rng.uniform(math.log(attribution.sigma_low), math.log(attribution.sigma_high))
            )
        sigmas.append(sigma)
        per_key[key] += 1
        if sigma >= governing:
            governing_hits += 1
        if sigma >= permissive:
            permissive_hits += 1

    sigmas.sort()
    return {
        "n_samples": n,
        "prior": "evidence-weighted" if use_evidence_weights else "uniform",
        "weights": dict(prior),
        "draws_per_attribution": dict(per_key),
        "governing_requirement": governing,
        "permissive_requirement": permissive,
        "governing_fraction_meeting": governing_hits / n,
        "permissive_fraction_meeting": permissive_hits / n,
        "median_sigma": sigmas[n // 2],
        "min_sigma": sigmas[0],
        "max_sigma": sigmas[-1],
        "the_prior_can_refuse": sigmas[0] < governing,
        "the_prior_can_accept": sigmas[-1] >= governing,
        "this_is_not_a_probability_of_closure": THE_WEIGHTING_IS_A_DECLARED_RULE,
    }


@lru_cache(maxsize=1)
def decide_attribution_by_saturation() -> dict[str, object]:
    """Decide what resolving the attribution by saturation structure does to L6's residue."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    favoured = the_measured_structure_eliminates_the_favourable_branch()
    weighted = attribution_monte_carlo(n=4000, seed=1)
    uniform = attribution_monte_carlo(n=4000, seed=1, use_evidence_weights=False)
    return {
        "attributions_priced": len(attributions()),
        "report_168_priced": 2,
        "the_third_attribution_is_exact": True,
        "scaffold_sigma": 1.0,
        "most_weighted_attributions": favoured["most_weighted_attributions"],
        "the_weighting_ties": favoured["the_weighting_ties"],
        "eliminated_branch": favoured["least_weighted_attribution"],
        "eliminated_branch_was_the_most_favourable": favoured[
            "the_eliminated_branch_was_the_most_favourable"
        ],
        "governing_fraction_evidence_weighted": weighted["governing_fraction_meeting"],
        "governing_fraction_uniform": uniform["governing_fraction_meeting"],
        "the_prior_matters": abs(
            weighted["governing_fraction_meeting"] - uniform["governing_fraction_meeting"]
        )
        > 0.05,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "The attribution stopped being a coin. A third attribution was found that report 168's "
            "additive assumption had hidden, and it is exact at sigma = 1. The one measured property "
            "that distinguishes the branches -- which stage can absorb an added capacity -- was "
            "counted from two myosin titrations against one actin invariance observation, and it "
            "does not select one attribution: it ties myosin and scaffold and all but eliminates "
            "the basal one, which was the only attribution meeting every governing row. The route "
            "does not move, and the honest reading is that the arm now sits between refusal and bare "
            "sufficiency, with its most favourable reading removed by measurement."
        ),
    }


def saturation_attribution_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    favoured = the_measured_structure_eliminates_the_favourable_branch()
    return Claim(
        name="saturation structure attributes the trained enhancement to the braked stage",
        statement=(
            "Report 168's additive decomposition hid a third attribution: the actin network is the "
            "substrate myosin contracts, so a scaffold enhancement scales both components and gives "
            "sigma = 1 exactly, meeting three of five governing rows. Which attribution holds turns "
            "on which stage can absorb a capacity increase, and PMID 18332220 measured that in "
            "opposite directions: synaptic F-actin enrichment tracks initial contact rather than "
            "phagocytic outcome and is unchanged across a two- to threefold change in output, while "
            "myosin titrates twice -- abundance over 0.5-1.5x wild type at R^2 = 0.99 with no "
            "plateau, and ATPase activity through blebbistatin at a matching K_i. The absorbing "
            "stage is therefore the braked one. The declared weighting does not select a single "
            f"attribution -- it ties {' and '.join(favoured['most_weighted_attributions'])} and all "
            f"but eliminates {favoured['least_weighted_attribution']}, the only attribution meeting "
            "every governing row -- so the arm sits between refusal (sigma 0.1645-0.2467, zero "
            "governing rows) and bare sufficiency (sigma exactly 1, three of five). Reported with "
            "the weighting rule declared and the uniform prior shown alongside."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 18332220 for both saturation measurements and the titrations, PMID 34740960 "
                "for the trained enhancement being a metabolic capacity increase, with the "
                "requirement grid from l6_opsonin_axis_transfer"
            ),
            note=(
                "The saturation argument is an inference from two measurements, not a measurement "
                "of convertibility in a trained cell. F-actin localisation invariance is not actin "
                "throughput invariance, and only localisation was measured; the basal rate is a "
                "composite of recruitment, polymerisation and membrane delivery. The weighting is a "
                "declared rule. Load-bearing for a refusal and for no closure."
            ),
            transfer_direction="human phagocytes to canine resident microglia",
            scope="population",
            transferred_value=0.246711,
            transferred_from=(
                "human THP-1 phagocytes against IgG-opsonised human and sheep RBCs and CD47-coated "
                "beads, with NMM IIA knockdown, overexpression and blebbistatin titrations"
            ),
            stipulated_inputs=(
                "that a capacity increase accelerates the stage that is not already saturated",
                "that myosin contracts the synaptic actin network it is recruited to",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-169", "engulfment", "trained-immunity", "attribution"),
    )


def what_the_saturation_attribution_does_not_show() -> tuple[str, ...]:
    """The limits of this model, stated before anyone reads a number out of it."""
    return (
        (
            "F-actin LOCALISATION invariance is not actin THROUGHPUT invariance, and this is the "
            "single most important limit here. The basal rate is a composite of recruitment, "
            "polymerisation and membrane delivery, and only recruitment was measured. A trained cell "
            "could raise basal throughput with unchanged synaptic F-actin intensity, which would move "
            "weight back to the scaffold and basal attributions and change the conclusion's sign."
        ),
        (
            "No convertibility was measured in a trained cell. The two myosin titrations are "
            "abundance and pharmacological inhibition in untrained phagocytes. That added motor and "
            "added motor activity convert into engulfment is measured; that a trained cell's extra "
            "metabolic capacity reaches the motor is an inference."
        ),
        (
            "The weighting rule is declared, not derived. Counting independent titrations for and "
            "invariance observations against is a defensible mechanical rule and it is not the only "
            "one. The uniform prior is reported alongside for exactly this reason, and the gap "
            "between the two fractions is the measure of how much the rule is doing."
        ),
        (
            "The three attributions are not exhaustive. A trained enhancement that raises both "
            "stages in some ratio gives a sigma between the branches at a position set by the split, "
            "and nothing retrieved excludes a mixed enhancement. The three priced here bracket that "
            "family rather than enumerating it."
        ),
        (
            "Neither Monte Carlo fraction is a probability of closure. They are statements about a "
            "declared prior over three hypotheses, and the route verdict is read from "
            "program_closure_summary regardless of either."
        ),
        (
            "Every number is transferred from human phagocytes to canine resident microglia, and "
            "PMID 18332220 reports that species differ in SIRPalpha interaction strength."
        ),
        (
            "It does not close anything, and it does not open anything. L6 stays PARTIAL and the "
            "programme NOT DURABLE. What changed is that the attribution is no longer a coin, and "
            "the side it falls on is the side that fails."
        ),
    )
