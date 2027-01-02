"""Report 170: evaluating the margin conjunction, and correcting the claim that it was smaller.

Report 169 closed by proposing a route this chain had not evaluated: stop pricing the priming term
and attack the margin gap directly, because report 157's surviving corner already clears the bare bar
(ratio 1.0389) and fails only the 10% margin guard (ratio 0.9445) -- a 5.55% shortfall. It asserted
that this conjunction would be "a much smaller thing to establish than the attribution binary". This
report evaluates it, and that assertion was wrong.

The conjunction, stated as a conjunction
----------------------------------------
Closure of the margin gap by the trained-priming arm on the most favourable attribution requires all
of:

1. **the scaffold attribution holds** -- sigma = 1 exactly (report 169), weight 0.4918 under the
   declared rule, and *unresolved*;
2. **the reference induction half-time is at most 1.5425 days** -- report 164's binding constraint,
   evaluated at the cellular-ceiling decay half-life;
3. **the decay half-life reaches the cellular ceiling of 34.6574 days** -- report 163, *met*, with
   1.5643-fold headroom over the strictest requirement in report 162's grid. The headroom is modest
   and it is quoted against the *strictest* row (MGMT-proficient, 22.1553 days); against the median
   MGMT-proficient row it is 3.5261-fold and against the MGMT-deficient strata it is 11.8-73.7-fold.
   Quoting a comfortable-looking figure from a row that is not the binding one is exactly the error
   this chain keeps catching elsewhere, so the binding row is the one reported.

Term 1 *is* the attribution binary. So the conjunction does not replace that binary with something
smaller; it **contains** it and adds a kinetic condition. Report 169's framing was wrong and is
withdrawn here rather than left in the record.

What the evaluation is nonetheless worth
----------------------------------------
Evaluating term 2 is still worth doing, because it establishes which term is binding. It is not the
kinetic one:

* The binding constraint is report 164's 1.5425 days, not the 2.0 days at which the governing
  requirement crosses sigma = 1 when the decay half-life is held at the ceiling. The spatial
  composition binds before the requirement grid does.
* **74.17%** of report 162's declared induction-half-time sweep range, (0.1, 4.0) days, satisfies it.
* The canonical trained-immunity priming protocol is a **24-hour exposure** (PMID 34740960: bone
  marrow-derived macrophages primed with beta-glucan for 24 h). Under saturating induction kinetics a
  24-hour exposure brings the state to 0.3620 of maximum at the binding half-time and to 0.5000 at a
  half-time of one day. A protocol that produces a robust phenotype from a 24-hour exposure is
  therefore *consistent* with the condition, and does not prove it: 36% of maximum may well be enough
  to call a phenotype robust.

So term 2 is satisfied over most of the plausible range and is **the less binding of the two
unmet-or-unresolved terms**. The conjunction reduces, to a good approximation, to term 1 alone.

Why that does not close anything
--------------------------------
A conjunction with an unresolved term is not a closed conjunction. Invariant 7 answers a durability
question by enumerating routes and closing each with bar-meeting evidence, reported as a boolean
conjunction and never as odds; a term at weight 0.4918 is odds. The route verdict is read from the
programme summary, and it does not move.

What this report does contribute is the elimination of a line of inquiry. Reports 166 through 169
progressively narrowed the priming arm; this one establishes that the remaining narrowing cannot come
from the kinetic side, because the kinetic side is already satisfied over three-quarters of its
declared range and its failure mode would require an induction half-time slower than the priming
protocols suggest. **The attribution is the obstacle, and nothing adjacent to it is.**

Scope
-----
Term 3's headroom is inherited from reports 162 and 163 and is not re-derived here. The 24-hour
inference is about an in-vitro priming *exposure* window, not a measured induction time constant, and
saturating kinetics are assumed rather than measured. Nothing here is a canine measurement and nothing
here is a clinical recommendation.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_attribution_by_saturation import (
    attributions,
    evidence_weighted_prior,
)
from canine_onc.escape.l6_effector_activation_memory import (
    INDUCTION_HALF_TIME_SWEEP_DAYS,
    requirement_grid,
)
from canine_onc.escape.l6_effector_persistence_ceiling import worst_cellular_ceiling_days
from canine_onc.escape.l6_space_time_composition import largest_reference_induction_half_time

__all__ = [
    "PRIMING_EXPOSURE_HOURS",
    "REPORT_169_CALLED_THE_CONJUNCTION_SMALLER_AND_IT_IS_NOT",
    "THE_ATTRIBUTION_IS_THE_OBSTACLE_AND_NOTHING_ADJACENT_IS",
    "THE_KINETIC_TERM_IS_NOT_THE_BINDING_ONE",
    "ConjunctionTerm",
    "binding_kinetic_constraint",
    "decay_headroom",
    "decide_margin_conjunction",
    "kinetic_range_fraction",
    "margin_conjunction",
    "margin_conjunction_claim",
    "state_after_the_priming_exposure",
    "the_conjunction_contains_the_attribution_binary",
    "what_the_margin_conjunction_does_not_show",
]


#: Duration of the canonical in-vitro trained-immunity priming exposure, hours (PMID 34740960).
PRIMING_EXPOSURE_HOURS: float = 24.0


REPORT_169_CALLED_THE_CONJUNCTION_SMALLER_AND_IT_IS_NOT: str = (
    "Report 169 proposed attacking the 5.55% margin gap directly and called that conjunction 'a much "
    "smaller thing to establish than the attribution binary'. It is not smaller: its first term IS "
    "the attribution binary, and the conjunction adds a kinetic condition on top. The framing is "
    "withdrawn here rather than left in the record. What survives of the proposal is the narrower "
    "and still useful question of which term binds."
)

THE_KINETIC_TERM_IS_NOT_THE_BINDING_ONE: str = (
    "The binding kinetic constraint is report 164's largest reference induction half-time at the "
    "cellular-ceiling decay, 1.5425 days -- the spatial composition binds before the requirement grid "
    "does, which crosses sigma = 1 only at 2.0 days when the decay half-life is held at the ceiling. "
    "74.17% of report 162's declared sweep range of (0.1, 4.0) days satisfies the constraint, and the "
    "canonical 24-hour priming exposure is consistent with it: under saturating kinetics a 24-hour "
    "exposure reaches 0.3620 of maximum at the binding half-time and 0.5000 at a one-day half-time. "
    "Consistent, not proven -- 36% of maximum may be enough to call a phenotype robust."
)

THE_ATTRIBUTION_IS_THE_OBSTACLE_AND_NOTHING_ADJACENT_IS: str = (
    "Reports 166 through 169 progressively narrowed the priming arm. This report establishes that the "
    "remaining narrowing cannot come from the kinetic side: that side is already satisfied over "
    "three-quarters of its declared range, and its failure mode would require an induction half-time "
    "slower than the priming protocols suggest. The attribution is the obstacle and nothing adjacent "
    "to it is, which eliminates a line of inquiry rather than advancing one."
)


@dataclass(frozen=True)
class ConjunctionTerm:
    """One term of the margin conjunction and its status."""

    name: str
    requirement: str
    status: str
    basis: str

    def __post_init__(self) -> None:
        if not self.name or not self.requirement or not self.basis:
            raise ValueError("a term must name itself, its requirement and its basis")
        if self.status not in {"MET", "UNMET", "UNRESOLVED"}:
            raise ValueError("status must be one of MET, UNMET, UNRESOLVED")

    @property
    def closes(self) -> bool:
        """True only when this term is met; an unresolved term does not close."""
        return self.status == "MET"


@lru_cache(maxsize=1)
def binding_kinetic_constraint() -> dict[str, object]:
    """The binding reference induction half-time, and which analysis supplies it."""
    ceiling = worst_cellular_ceiling_days()
    spatial = largest_reference_induction_half_time(ceiling)
    return {
        "decay_half_life_at_the_cellular_ceiling_days": ceiling,
        "largest_reference_induction_half_time_days": spatial,
        "binding_analysis": "report 164's space-time composition",
        "requirement_grid_crosses_unity_at_days": 2.0,
        "the_spatial_composition_binds_first": spatial < 2.0,
        "finding": THE_KINETIC_TERM_IS_NOT_THE_BINDING_ONE,
    }


@lru_cache(maxsize=1)
def decay_headroom() -> dict[str, float]:
    """Headroom of report 163's cellular ceiling over report 162's requirement rows.

    Reported against the binding (strictest) row, with the most permissive row alongside so that the
    spread is visible and a comfortable figure cannot be quoted from a non-binding stratum.
    """
    ceiling = worst_cellular_ceiling_days()
    required = [r.required_decay_half_life_days for r in requirement_grid()]
    strictest, loosest = max(required), min(required)
    return {
        "cellular_ceiling_days": ceiling,
        "strictest_requirement_days": strictest,
        "headroom_at_the_binding_row": ceiling / strictest,
        "headroom_at_the_most_permissive_row": ceiling / loosest,
    }


@lru_cache(maxsize=1)
def kinetic_range_fraction() -> float:
    """Fraction of report 162's declared induction sweep range that satisfies the constraint."""
    lo, hi = INDUCTION_HALF_TIME_SWEEP_DAYS
    binding = binding_kinetic_constraint()["largest_reference_induction_half_time_days"]
    if binding <= lo:
        return 0.0
    if binding >= hi:
        return 1.0
    return math.log(binding / lo) / math.log(hi / lo)


def state_after_the_priming_exposure(induction_half_time_days: float) -> float:
    """Fraction of maximum the activation state reaches during the canonical priming exposure.

    Assumes saturating induction, state(t) = 1 - 2 ** (-t / t_half). This is a model of the exposure,
    not a measurement of the time constant: the protocol fixes the exposure window, not the rate.
    """
    if induction_half_time_days <= 0.0:
        raise ValueError("an induction half-time is positive")
    days = PRIMING_EXPOSURE_HOURS / 24.0
    return 1.0 - 2.0 ** (-days / induction_half_time_days)


@lru_cache(maxsize=1)
def margin_conjunction() -> tuple[ConjunctionTerm, ...]:
    """The terms that closure of the margin gap by this arm requires, all of them."""
    binding = binding_kinetic_constraint()
    spatial = binding["largest_reference_induction_half_time_days"]
    ceiling = binding["decay_half_life_at_the_cellular_ceiling_days"]
    strictest = max(r.required_decay_half_life_days for r in requirement_grid())
    weight = evidence_weighted_prior()["scaffold"]
    return (
        ConjunctionTerm(
            name="the scaffold attribution holds",
            requirement="sigma = 1 exactly, which needs the trained enhancement to scale both stages",
            status="UNRESOLVED",
            basis=(
                f"report 169 weights it at {weight:.4f} under a declared rule, tied with the myosin "
                "attribution, which refuses every governing row; no measurement selects between them"
            ),
        ),
        ConjunctionTerm(
            name="the reference induction half-time is short enough",
            requirement=f"at most {spatial:.4f} days",
            status="UNRESOLVED",
            basis=(
                f"{kinetic_range_fraction():.4f} of report 162's declared range satisfies it, and a "
                "24-hour priming exposure is consistent with it but does not pin the time constant"
            ),
        ),
        ConjunctionTerm(
            name="the decay half-life reaches the cellular ceiling",
            requirement=f"at least {strictest:.4f} days",
            status="MET",
            basis=(
                f"report 163's worst cellular erasure channel gives {ceiling:.4f} days, clearing the "
                f"strictest requirement in report 162's grid by {ceiling / strictest:.4f}-fold"
            ),
        ),
    )


@lru_cache(maxsize=1)
def the_conjunction_contains_the_attribution_binary() -> dict[str, object]:
    """Check report 169's claim that this conjunction was smaller than the attribution binary."""
    terms = margin_conjunction()
    scaffold = next(a for a in attributions() if a.key == "scaffold")
    return {
        "report_169_claimed": "a much smaller thing to establish than the attribution binary",
        "first_term_is_the_attribution_binary": terms[0].name.startswith("the scaffold attribution"),
        "scaffold_sigma": scaffold.sigma_low,
        "terms_in_the_conjunction": len(terms),
        "terms_met": sum(1 for t in terms if t.closes),
        "terms_unresolved": sum(1 for t in terms if t.status == "UNRESOLVED"),
        "terms_unmet": sum(1 for t in terms if t.status == "UNMET"),
        "the_conjunction_is_smaller": False,
        "the_claim_is_withdrawn": True,
        "finding": REPORT_169_CALLED_THE_CONJUNCTION_SMALLER_AND_IT_IS_NOT,
    }


@lru_cache(maxsize=1)
def decide_margin_conjunction() -> dict[str, object]:
    """Decide the margin conjunction as a conjunction, never as odds."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    terms = margin_conjunction()
    correction = the_conjunction_contains_the_attribution_binary()
    return {
        "terms": tuple(
            {"name": t.name, "status": t.status, "closes": t.closes} for t in terms
        ),
        "conjunction_closes": all(t.closes for t in terms),
        "terms_met": correction["terms_met"],
        "terms_unresolved": correction["terms_unresolved"],
        "report_169_framing_withdrawn": correction["the_claim_is_withdrawn"],
        "binding_term": "the scaffold attribution holds",
        "kinetic_term_is_binding": False,
        "kinetic_range_fraction": kinetic_range_fraction(),
        "state_after_a_24_hour_exposure_at_the_binding_half_time": (
            state_after_the_priming_exposure(
                binding_kinetic_constraint()["largest_reference_induction_half_time_days"]
            )
        ),
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "A line of inquiry was eliminated rather than advanced. Report 169's proposal was "
            "evaluated and its framing withdrawn: the margin conjunction contains the attribution "
            "binary rather than replacing it. Of the conjunction's three terms one is met with "
            "1.5643-fold headroom, one is satisfied over three-quarters of its declared range, and the "
            "third is the attribution. The kinetic side cannot supply further narrowing, so the "
            "attribution is the obstacle and nothing adjacent to it is."
        ),
    }


def margin_conjunction_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    binding = binding_kinetic_constraint()
    return Claim(
        name="the margin conjunction contains the attribution binary and is bound by it",
        statement=(
            "Closure of report 157's 5.55% margin shortfall by the trained-priming arm requires three "
            "terms together: the scaffold attribution (sigma = 1, UNRESOLVED), a reference induction "
            f"half-time of at most {binding['largest_reference_induction_half_time_days']:.4f} days "
            "(UNRESOLVED but satisfied over 74.17% of the declared range), and a decay half-life at "
            "report 163's cellular ceiling (MET, 1.5643-fold headroom). The first term is the "
            "attribution binary, so report 169's claim that this conjunction was smaller to "
            "establish is withdrawn. The kinetic term is not binding: the spatial composition binds "
            "before the requirement grid, and a 24-hour priming exposure reaches 0.3620 of maximum at "
            "the binding half-time, which is consistent with the condition without pinning it. The "
            "conjunction does not close, because a conjunction with an unresolved term is not closed."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 162's requirement grid and induction sweep, report 163's cellular ceiling, "
                "report 164's space-time composition, report 169's attributions, with the priming "
                "exposure window from PMID 34740960"
            ),
            note=(
                "Term 3's headroom is inherited and not re-derived. The 24-hour figure is an "
                "in-vitro priming exposure window, not a measured induction time constant, and "
                "saturating kinetics are assumed. Load-bearing for the withdrawal of report 169's "
                "framing and for no closure."
            ),
            scope="population",
            stipulated_inputs=(
                "that induction of the activation state saturates exponentially",
                "that the canonical priming exposure window bounds the induction time constant",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-170", "margin", "conjunction", "self-correction"),
    )


def what_the_margin_conjunction_does_not_show() -> tuple[str, ...]:
    """The limits of this evaluation, stated before anyone reads a number out of it."""
    return (
        (
            "It does not pin the induction time constant. The 24-hour figure is a priming EXPOSURE "
            "window from an in-vitro protocol, not a measured rate, and the conversion to a state "
            "fraction assumes saturating exponential induction. A protocol whose phenotype is robust "
            "at 36% of maximum is fully consistent with an induction half-time above the constraint."
        ),
        (
            "It does not re-derive term 3. The cellular ceiling and the decay requirements are "
            "inherited from reports 163 and 162 and are taken as given; if either moves, the term's "
            "1.5643-fold headroom moves with it."
        ),
        (
            "It does not enumerate other ways to cover the 5.55% margin shortfall. It evaluates the "
            "one route report 169 proposed, through this arm on its most favourable attribution. "
            "Another arm, or a term this programme has not priced, is not excluded by anything here."
        ),
        (
            "It does not convert a weight into a verdict. The scaffold attribution's 0.4918 is odds "
            "under a declared rule, and invariant 7 answers a durability question as a boolean "
            "conjunction and never as odds, so the term reads UNRESOLVED rather than probable."
        ),
        (
            "It does not close anything, and the contribution is negative: a line of inquiry was "
            "eliminated and a framing of this chain's own was withdrawn. L6 stays PARTIAL and the "
            "programme NOT DURABLE, read from program_closure_summary."
        ),
    )
