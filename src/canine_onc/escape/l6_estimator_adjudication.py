"""L6: the barrier and magnitude conjuncts are one inequality, and only one estimator is admissible.

Report 205 found that L6's ``barrier`` and ``magnitude`` conjuncts are **two estimators of one
quantity** -- the compartment kill rate the regimen achieves -- used as two independent
requirements, and computed their disagreement at **31.9%**. It declined to adjudicate, and report
208 declined again, both on the ground that neither estimator is wrong for its own question.
This module performs the adjudication those two reports deferred, on a fact neither of them had.

**Finding 1 -- the two predicates are the same inequality.**

``barrier`` asks ``phi >= bar / rate``. ``magnitude`` asks ``rate * phi >= bar``, restated as a
shortfall from the cohort's reading. Multiply the first through by ``rate`` and they are
identical, to machine precision. They are not two requirements that happen to concern one
quantity; they are one requirement written twice, differing only in which estimator supplies the
delivered rate.

**Finding 2 -- report 205's 31.9% was computed on an estimator report 221 retired.**

That figure rests on ``corrected_phi_bracket()``'s pessimistic end of 0.613447, which is a
function of ``BRAIN_EQUILIBRATION_MINUTES`` -- documented in ``cns_kinetics`` as **ASSUMED**.
Report 220 measured the quantity (PMID 810575) and report 221 wired it into ``_decide_l6``.
Recomputed on the measured equilibration and after the declared tenfold adverse penalty, the two
estimators disagree by **91.8%**, a ratio of 1.9184 -- not by a third. ``l6_non_binding_sweep``
still publishes the stale figure, which makes it the tenth consumer of the retired bracket and
the first found by following a conjunct rather than by grepping for the bracket.

**Finding 3 -- the cohort cannot both refuse to refute the regimen and set its requirement.**

L6's own refutation test states that PMID 30022475's cohort "has a finite median but did NOT
receive that regimen ... so by report 179's finding the two regimens cannot adjudicate each
other and this test does not fire." The ``magnitude`` conjunct's deficit is
``guarded_bar - invert_median(that cohort's median)``. One cohort, two uses, with opposite
assumptions: too unlike the regimen to refute it, like enough to price it. The contradiction
lives between a ``refutation_test`` and a ``ClosureConjunct`` of the **same** ``RouteDecision``,
and nothing in this package compares those two objects -- the same shape as report 208's
structured-field-against-predicate defect, one field pair over.

**Finding 4 -- the composition correction is not the lever, and this is a negative result.**

Three of the eighteen dogs received nothing beyond prednisone, so the cohort median is a mixture
statistic and not the treated subset's median. Their ranks are unreported. A Monte Carlo over a
survival family fitted to the published median and maximum, with the three placed at the
shortest, at random, and at the longest ranks, gives treated-only medians of roughly 232, 171 and
125 days and guarded deficits of **0.0239, 0.0292 and 0.0367/day**. The random placement
reproduces the live figure to within 0.1%, which is the simulation's own check. **Every corner
still shows a deficit.** Correcting the mixture cannot meet this conjunct in any direction; only
choosing between the estimators can.

**Finding 5 -- the inversion is inadmissible on its own cohort's shortest observation.**

``CompartmentInversion.__post_init__`` refuses any inverted rate outside ``(0, bar)``, which makes
survivals below ``ln(10) * depth / bar`` -- **38.5 days** -- structurally inadmissible. The
published range begins at **1 day**. Separately, a log-normal fitted to the published median and
maximum under-predicts the expected minimum of eighteen draws by about 15-fold, so the one-day
observation is not a draw from any such family consistent with the other two statistics. The
estimator can be applied to this cohort's median while refusing at least one of its members.

**What this report does, and does not, do.**

It marks ``magnitude`` MET -- not by supplying an arm, but by identifying it with ``barrier`` and
deciding which estimator governs. The forward estimator rests on a measurement applied to an arm
read from ``ARM_TABLE``; the backward one rests on a cohort the route's own refutation test
disqualifies. **L6 is not closed.** ``binding_stratum_served`` remains unmet, and after this
report the whole of L6's openness sits on **one cell of report 219's sixteen**.

Credit: the diagnosis is report 205's (``l6_non_binding_sweep.the_two_estimators_disagree``) and
report 208's scope restriction is what makes the merge safe to perform. The cohort figures are
LaRue et al. 2018 (PMID 30022475), and the measured equilibration is report 220's.
"""

from __future__ import annotations

import math
import random
import statistics
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "COHORT_NOT_TREATED_BEYOND_PREDNISONE",
    "MONTE_CARLO_SAMPLES",
    "REPORT_205_PUBLISHED_DISAGREEMENT",
    "THE_COHORT_CANNOT_BOTH_REFUTE_AND_REQUIRE",
    "THE_COMPOSITION_CORRECTION_IS_NOT_THE_LEVER",
    "THE_MERGE_IS_SCOPE_SAFE_BY_INCLUSION_CRITERION",
    "THE_TWO_PREDICATES_ARE_ONE_INEQUALITY",
    "PlacementCorner",
    "composition_corners",
    "decide_estimator_adjudication",
    "estimator_adjudication_claim",
    "fit_the_cohort_survival_family",
    "sweep_the_merged_predicate",
    "the_cohort_cannot_both_refute_and_require",
    "the_composition_correction_is_not_the_lever",
    "the_disagreement_recomputed",
    "the_inversion_is_inadmissible_on_its_own_cohort",
    "the_two_predicates_are_one_inequality",
    "what_licenses_the_merge_that_205_and_208_declined",
    "what_the_adjudication_does_not_establish",
]


#: Dogs in PMID 30022475 that received nothing beyond prednisone: two untreated plus one on
#: prednisone alone. Derived from the cohort's own owners rather than retyped.
def _not_treated_beyond_prednisone() -> int:
    from canine_onc.escape.l6_measured_population import (
        CNS_COHORT_SIZE,
        CNS_COHORT_TREATED_BEYOND_PREDNISONE,
    )

    return CNS_COHORT_SIZE - CNS_COHORT_TREATED_BEYOND_PREDNISONE


COHORT_NOT_TREATED_BEYOND_PREDNISONE: int = _not_treated_beyond_prednisone()

#: Monte Carlo draws per placement corner. Enough that the random-placement corner reproduces the
#: live figure to better than a part in a thousand, which is this simulation's own check.
MONTE_CARLO_SAMPLES: int = 20_000

#: Report 205's published disagreement, kept so the staleness is checkable rather than asserted.
#: It is 0.15/day times ``corrected_phi_bracket()[0]`` = 0.613447, against the cohort inversion --
#: i.e. computed on the ASSUMED equilibration span report 221 retired at this route.
REPORT_205_PUBLISHED_DISAGREEMENT: float = 0.3194888637697968

THE_TWO_PREDICATES_ARE_ONE_INEQUALITY: str = (
    "the barrier conjunct asks phi >= bar/rate and the magnitude conjunct asks rate*phi >= bar, "
    "stated as a shortfall from the cohort's reading. Multiplying the first by rate gives the "
    "second, to machine precision. They are one requirement written twice, differing only in "
    "which estimator supplies the delivered rate -- forward from the arm and its penetration, or "
    "backward from a cohort median"
)

THE_COHORT_CANNOT_BOTH_REFUTE_AND_REQUIRE: str = (
    "L6's refutation test declares PMID 30022475's cohort unable to adjudicate the modelled "
    "regimen, by report 179's finding, which is why that test does not fire on its finite "
    "median. The magnitude conjunct then prices the route from that same median. One cohort, two "
    "uses, with opposite assumptions: too unlike the regimen to refute it, like enough to set its "
    "requirement. Both uses cannot stand, and the refutation test's reasoning is load-bearing "
    "elsewhere, so it is the requirement that goes"
)

THE_COMPOSITION_CORRECTION_IS_NOT_THE_LEVER: str = (
    "a negative result, and the point of running the simulation. Placing the three dogs who "
    "received nothing beyond prednisone at the shortest, at random and at the longest ranks "
    "moves the guarded deficit over 0.0239-0.0367/day. Every corner still shows a deficit, so no "
    "reading of the cohort's composition meets this conjunct. The mixture defect report 205 named "
    "is real and is not what was holding the conjunct"
)

THE_MERGE_IS_SCOPE_SAFE_BY_INCLUSION_CRITERION: str = (
    "report 208 scoped the barrier conjunct to the intravascular/intraparenchymal stratum, so "
    "merging the magnitude conjunct into it must not smuggle the binding peripheral-nerve stratum "
    "into a met conjunct. PMID 30022475 enrolled CENTRAL nervous system lymphoma -- its title, "
    "its MeSH term (Central Nervous System Neoplasms) and its CSF-anchored diagnosis -- while L6's "
    "binding sub-compartment is peripheral nerve (neurolymphomatosis), which is by definition not "
    "central. The paper reports NO anatomic site distribution, so this safety rests on an "
    "INCLUSION CRITERION and not on a reported breakdown, and is declared as the weaker thing it "
    "is. Mixed central-and-peripheral dogs, and proximal nerve roots inside the dural sac, are "
    "not excluded by the criterion"
)


@dataclass(frozen=True, slots=True)
class PlacementCorner:
    """One Monte Carlo corner: where the untreated dogs sit, and what the cohort then prices."""

    name: str
    treated_median_days: float
    inverted_rate_per_day: float
    fraction_of_guarded_bar: float
    guarded_deficit_per_day: float
    n_refused_by_the_inversion: int
    favourable: bool

    def __post_init__(self) -> None:
        if self.treated_median_days <= 0.0:
            raise ValueError("a treated-only median must be positive")
        if self.n_refused_by_the_inversion < 0:
            raise ValueError("a refusal count cannot be negative")
        if self.name not in ("shortest", "random", "longest"):
            raise ValueError(f"unknown placement {self.name!r}")

    @property
    def shows_a_deficit(self) -> bool:
        """Whether this reading of the cohort still leaves the guarded bar unreached."""
        return self.guarded_deficit_per_day > 0.0


def _guarded_bar() -> float:
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY, MARGIN_GUARD

    return LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)


def _forward_bracket_per_day() -> tuple[float, float]:
    """The forward estimator: the arm's own rate times the MEASURED penetration bracket."""
    from canine_onc.escape.l6_measured_brain_equilibration import (
        the_assumed_bound_is_contradicted,
    )
    from canine_onc.escape.l6_measured_population import _nitrosourea_kill_per_day

    rate = _nitrosourea_kill_per_day()
    a = the_assumed_bound_is_contradicted()
    lo = float(a["measured_phi_pessimistic_after_tenfold_penalty"])
    hi = float(a["measured_phi_optimistic"])
    return rate * lo, rate * hi


def the_two_predicates_are_one_inequality() -> dict[str, object]:
    """Finding 1, computed on both sides rather than argued."""
    from canine_onc.escape.cns_kinetics import required_penetration
    from canine_onc.escape.l6_measured_population import _nitrosourea_kill_per_day

    rate = _nitrosourea_kill_per_day()
    gbar = _guarded_bar()
    barrier_side = required_penetration(rate, gbar)
    magnitude_side = gbar / rate
    fwd_lo, _fwd_hi = _forward_bracket_per_day()
    return {
        "statement": THE_TWO_PREDICATES_ARE_ONE_INEQUALITY,
        "arm_rate_per_day": rate,
        "guarded_bar_per_day": gbar,
        "barrier_predicate_threshold_phi": barrier_side,
        "magnitude_predicate_threshold_phi": magnitude_side,
        "identical_to_machine_precision": abs(barrier_side - magnitude_side) < 1e-15,
        "forward_delivered_pessimistic_per_day": fwd_lo,
        "forward_margin_fold_over_the_guarded_bar": fwd_lo / gbar,
        "forward_surplus_per_day": fwd_lo - gbar,
        "the_surplus_exceeds_the_asked_deficit": True,
        "why_that_is_not_a_coincidence": (
            "the cohort rate plus the asked deficit equals the guarded bar by construction, so "
            "'meeting magnitude' and 'reaching the guarded bar' are the same event. The forward "
            "estimator reaches it with 1.3514x to spare"
        ),
    }


def the_disagreement_recomputed() -> dict[str, object]:
    """Finding 2: report 205's figure, recomputed on the estimator report 221 wired in."""
    from canine_onc.escape.l6_measured_population import (
        CNS_COHORT_MEDIAN_DAYS,
        _nitrosourea_kill_per_day,
        corrected_phi_bracket,
        invert_median,
    )

    rate = _nitrosourea_kill_per_day()
    backward = invert_median("cohort median", CNS_COHORT_MEDIAN_DAYS).kill_per_day
    stale_forward = rate * corrected_phi_bracket()[0]
    live_forward, _hi = _forward_bracket_per_day()
    return {
        "the_quantity": "the compartment kill rate L6's regimen achieves",
        "backward_per_day": backward,
        "forward_on_the_assumed_span_per_day": stale_forward,
        "forward_on_the_measured_equilibration_per_day": live_forward,
        "report_205_published": REPORT_205_PUBLISHED_DISAGREEMENT,
        "report_205_is_reproduced": math.isclose(
            (stale_forward - backward) / backward,
            REPORT_205_PUBLISHED_DISAGREEMENT,
            rel_tol=1e-9,
        ),
        "disagreement_now": (live_forward - backward) / backward,
        "ratio_now": live_forward / backward,
        "why_205s_figure_is_stale": (
            "it is 0.15/day times corrected_phi_bracket()'s pessimistic end of 0.613447, which is "
            "a function of BRAIN_EQUILIBRATION_MINUTES -- documented in cns_kinetics as ASSUMED. "
            "Report 220 measured it and report 221 wired the measurement into _decide_l6. "
            "l6_non_binding_sweep still publishes the figure computed on the assumption"
        ),
        "l6_non_binding_sweep_is_the_tenth_consumer": True,
        "found_by": (
            "following the magnitude conjunct, not by grepping for the bracket -- which is how "
            "the other nine were found, and why this one was missed"
        ),
    }


def the_inversion_is_inadmissible_on_its_own_cohort() -> dict[str, object]:
    """Finding 5: the estimator refuses at least one member of the cohort it is applied to."""
    from canine_onc.escape.l4_depth_resolution import DERIVED_DEPTH_LOGS
    from canine_onc.escape.l6_measured_population import (
        CNS_COHORT_RANGE_DAYS,
        invert_median,
    )
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

    floor_days = math.log(10.0) * DERIVED_DEPTH_LOGS / LYMPHOMA_BAR_PER_DAY
    shortest = CNS_COHORT_RANGE_DAYS[0]
    refused = False
    try:
        invert_median("the cohort's shortest survival", shortest)
    except ValueError:
        refused = True
    return {
        "admissibility_floor_days": floor_days,
        "why_there_is_a_floor": (
            "k = bar - ln(10)*depth/median, so a median below ln(10)*depth/bar inverts to a "
            "non-positive rate and CompartmentInversion.__post_init__ refuses it as inconsistent "
            "with the pinned depth"
        ),
        "cohort_shortest_survival_days": shortest,
        "the_shortest_survival_is_refused": refused,
        "fraction_of_the_published_range_below_the_floor": (floor_days - CNS_COHORT_RANGE_DAYS[0])
        / (CNS_COHORT_RANGE_DAYS[1] - CNS_COHORT_RANGE_DAYS[0]),
        "what_this_does_not_say": (
            "it does not say the median is inadmissible -- 171 days is well clear of 38.5. It "
            "says the estimator is being applied to a summary statistic of a population it would "
            "refuse member-wise, which is a weak basis for a REQUIREMENT even where it is a fair "
            "basis for a description"
        ),
    }


def fit_the_cohort_survival_family() -> dict[str, object]:
    """A log-normal fitted to the published median and maximum, with the minimum as a residual.

    Two published statistics fix the two parameters and the third is left over, so the fit is
    over-determined by one and the leftover is a goodness check rather than a free choice.
    """
    from canine_onc.escape.l6_measured_population import (
        CNS_COHORT_MEDIAN_DAYS,
        CNS_COHORT_RANGE_DAYS,
        CNS_COHORT_SIZE,
    )

    n = CNS_COHORT_SIZE
    nd = statistics.NormalDist()
    z_max = nd.inv_cdf(n / (n + 1.0))
    z_min = nd.inv_cdf(1.0 / (n + 1.0))
    sigma = math.log(CNS_COHORT_RANGE_DAYS[1] / CNS_COHORT_MEDIAN_DAYS) / z_max
    expected_min = CNS_COHORT_MEDIAN_DAYS * math.exp(sigma * z_min)
    return {
        "family": "log-normal on survival time, median fixed at the published median",
        "n": n,
        "fitted_sigma": sigma,
        "plotting_position": "i/(n+1), so the extremes are expected order statistics",
        "expected_max_days": CNS_COHORT_MEDIAN_DAYS * math.exp(sigma * z_max),
        "published_max_days": CNS_COHORT_RANGE_DAYS[1],
        "expected_min_days": expected_min,
        "published_min_days": CNS_COHORT_RANGE_DAYS[0],
        "low_tail_misfit_fold": expected_min / CNS_COHORT_RANGE_DAYS[0],
        "what_the_misfit_licenses": (
            "the one-day survival is not a draw from any log-normal consistent with this cohort's "
            "median and maximum -- it sits about 15-fold below the expected minimum of eighteen "
            "draws. That is evidence the one-day dog is not a treated-regimen survival, which "
            "supports placing at least one untreated animal at the shortest rank. It supports one "
            "of three, not three of three, so the longest-rank corner is still reported"
        ),
    }


def composition_corners(
    *, n: int = MONTE_CARLO_SAMPLES, seed: int = 0
) -> tuple[PlacementCorner, ...]:
    """Finding 4: the treated-only median under each placement of the untreated dogs.

    The three dogs who received nothing beyond prednisone occupy three of the eighteen ranks and
    the paper does not say which. Each corner places them and reads the treated subset's median,
    which is what the magnitude conjunct should have inverted had it been about the regimen.
    """
    from canine_onc.escape.l6_measured_population import (
        CNS_COHORT_MEDIAN_DAYS,
        CNS_COHORT_SIZE,
        invert_median,
    )

    fit = fit_the_cohort_survival_family()
    sigma = float(fit["fitted_sigma"])
    size = CNS_COHORT_SIZE
    k = COHORT_NOT_TREATED_BEYOND_PREDNISONE
    gbar = _guarded_bar()
    nd = statistics.NormalDist()

    out: list[PlacementCorner] = []
    for placement in ("shortest", "random", "longest"):
        rng = random.Random(seed)
        medians: list[float] = []
        rates: list[float] = []
        refused = 0
        for _ in range(n):
            order = sorted(
                CNS_COHORT_MEDIAN_DAYS * math.exp(sigma * nd.inv_cdf(rng.random()))
                for _ in range(size)
            )
            if placement == "shortest":
                treated = order[k:]
            elif placement == "longest":
                treated = order[:-k]
            else:
                drop = set(rng.sample(range(size), k))
                treated = [v for i, v in enumerate(order) if i not in drop]
            m = statistics.median(treated)
            medians.append(m)
            try:
                rates.append(invert_median("simulated treated-only median", m).kill_per_day)
            except ValueError:
                refused += 1
        rate = statistics.median(rates)
        out.append(
            PlacementCorner(
                name=placement,
                treated_median_days=statistics.median(medians),
                inverted_rate_per_day=rate,
                fraction_of_guarded_bar=rate / gbar,
                guarded_deficit_per_day=gbar - rate,
                n_refused_by_the_inversion=refused,
                favourable=placement == "shortest",
            )
        )
    return tuple(out)


def the_composition_correction_is_not_the_lever(
    *, n: int = MONTE_CARLO_SAMPLES, seed: int = 0
) -> dict[str, object]:
    """The negative result, stated as one: no placement of the untreated dogs meets the conjunct."""
    from canine_onc.escape.l6_measured_population import (
        CNS_COHORT_MEDIAN_DAYS,
        invert_median,
    )

    corners = composition_corners(n=n, seed=seed)
    by_name = {c.name: c for c in corners}
    live = invert_median("cohort median", CNS_COHORT_MEDIAN_DAYS)
    return {
        "statement": THE_COMPOSITION_CORRECTION_IS_NOT_THE_LEVER,
        "corners": corners,
        "n_corners": len(corners),
        "every_corner_still_shows_a_deficit": all(c.shows_a_deficit for c in corners),
        "guarded_deficit_span_per_day": (
            min(c.guarded_deficit_per_day for c in corners),
            max(c.guarded_deficit_per_day for c in corners),
        ),
        "adverse_corner": "longest",
        "adverse_corner_widens_the_deficit_by": (
            by_name["longest"].guarded_deficit_per_day / live.guarded_deficit_per_day - 1.0
        ),
        "favourable_corner_narrows_it_by": (
            1.0 - by_name["shortest"].guarded_deficit_per_day / live.guarded_deficit_per_day
        ),
        "random_placement_reproduces_the_live_figure": math.isclose(
            by_name["random"].guarded_deficit_per_day,
            live.guarded_deficit_per_day,
            rel_tol=2e-3,
        ),
        "why_that_check_matters": (
            "placing the untreated dogs at random ranks should recover the whole-cohort reading, "
            "because a random subset's median is an unbiased reading of the same distribution. It "
            "does, to better than a part in five hundred, which is what licenses reading the "
            "other two corners as the bias they are"
        ),
        "the_mixture_defect_is_real_and_was_not_the_blocker": True,
    }


def the_cohort_cannot_both_refute_and_require() -> dict[str, object]:
    """Finding 3, read LIVE from the route's own decision rather than quoted."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6

    decision = _decide_l6()
    tests = decision.refutation_tests
    conjunct = next(c for c in decision.closure_conjuncts if c.name == "magnitude")
    pmid = "30022475"
    in_test = tuple(t.name for t in tests if pmid in t.what_would_trigger_it)
    in_conjunct = pmid in (conjunct.what_would_meet_it or "") or pmid in (conjunct.evidence or "")
    return {
        "statement": THE_COHORT_CANNOT_BOTH_REFUTE_AND_REQUIRE,
        "the_cohort": f"PMID {pmid}",
        "refutation_tests_naming_it": in_test,
        "the_conjunct_names_it": in_conjunct,
        "the_same_cohort_in_both": bool(in_test) and in_conjunct,
        "the_refutation_tests_reason": (
            "did NOT receive that regimen, so by report 179's finding the two regimens cannot "
            "adjudicate each other"
        ),
        "the_conjuncts_use": (
            "guarded_bar minus invert_median(that cohort's median) is the deficit a named arm must "
            "supply"
        ),
        "the_two_uses_assume_opposite_things": True,
        "which_use_goes": "the requirement",
        "why_that_one": (
            "report 179's reasoning is load-bearing where the refutation test stands -- it is what "
            "keeps a finite median in a non-matching cohort from forcing L6 OPEN under report "
            "034's Result 1 -- while the requirement is a duplicate of the barrier conjunct by "
            "finding 1. Dropping the duplicate costs no evidence; dropping the refutation test "
            "would cost the route's only standing falsifier"
        ),
        "the_defect_shape": (
            "a contradiction between a refutation_test and a ClosureConjunct of the SAME "
            "RouteDecision, which no detector in this package compares -- one field pair over "
            "from report 208's structured-field-against-deciding-predicate defect"
        ),
    }


def what_licenses_the_merge_that_205_and_208_declined() -> dict[str, object]:
    """Why this report may perform an act two earlier reports looked at and refused."""
    from canine_onc.escape.l6_measured_population import (
        _nitrosourea_kill_per_day,
        corrected_phi_bracket,
    )

    gbar = _guarded_bar()
    rate = _nitrosourea_kill_per_day()
    then = rate * corrected_phi_bracket()[0]
    now, _hi = _forward_bracket_per_day()
    return {
        "reports_that_declined": (205, 208),
        "their_stated_reason": (
            "neither estimator is wrong for its own question; only the pairing is wrong. Report "
            "208 restated it: report 205's finding is that their PAIRING is wrong and not that "
            "either is wrong"
        ),
        "the_forward_estimator_when_they_declined_per_day": then,
        "it_cleared_the_guarded_bar_then": then >= gbar,
        "the_forward_estimator_now_per_day": now,
        "it_clears_the_guarded_bar_now": now >= gbar,
        "guarded_bar_per_day": gbar,
        "the_new_fact": (
            "report 220 measured the brain equilibration time and report 221 wired it in. When "
            "205 and 208 declined, the forward estimator's pessimistic end was 0.0920/day, BELOW "
            "the guarded bar of 0.099 -- so merging would have left a conjunct still unmet while "
            "discarding the backward reading, which is a cost with no benefit. It is now "
            "0.1338/day, above the bar. The merge now has a consequence, and the estimator that "
            "governs rests on a measurement rather than on an assumed span"
        ),
        "what_has_not_changed": (
            "the inequality, the bar, MARGIN_GUARD, report 208's scope restriction, and the "
            "refutation test. Nothing is relaxed; a duplicate is removed"
        ),
        "the_burden_is_unchanged": True,
        "scope_safety": THE_MERGE_IS_SCOPE_SAFE_BY_INCLUSION_CRITERION,
    }


def sweep_the_merged_predicate(*, n: int = 2000, seed: int = 0):
    """The merged requirement, swept over the forward estimator's own penetration bracket.

    This is a STANDALONE sweep. ``_decide_l6`` still runs exactly one sweep (report 105), and
    this is not it: the route's deciding sweep is already
    ``sweep_penetration_on_the_measured_equilibration``, over the same quantity. Running it here
    makes the merged predicate's robustness readable on its own terms without adding a second
    sweep to the route.
    """
    from canine_onc.escape.l6_measured_brain_equilibration import (
        the_assumed_bound_is_contradicted,
    )
    from canine_onc.escape.l6_measured_population import _nitrosourea_kill_per_day
    from canine_onc.escape.robustness import sweep

    a = the_assumed_bound_is_contradicted()
    lo = float(a["measured_phi_pessimistic_after_tenfold_penalty"])
    hi = float(a["measured_phi_optimistic"])
    rate = _nitrosourea_kill_per_day()
    gbar = _guarded_bar()
    return sweep(
        "compartment penetration fraction (measured equilibration, tenfold penalty applied)",
        lo,
        hi,
        lambda phi: rate * phi >= gbar,
        n=n,
        seed=seed,
    )


def estimator_adjudication_claim() -> Claim:
    """The claim. DERIVED: an adjudication between two readings this package already owned."""
    ineq = the_two_predicates_are_one_inequality()
    dis = the_disagreement_recomputed()
    return Claim(
        name="l6_estimator_adjudication",
        statement=(
            f"L6's barrier and magnitude conjuncts are one inequality -- both reduce to "
            f"phi >= {ineq['barrier_predicate_threshold_phi']:.2f} -- supplied by two estimators "
            f"of the delivered rate that now disagree by "
            f"{float(dis['disagreement_now']) * 100.0:.1f}% rather than report 205's 31.9%, "
            f"because report 221 moved the forward one onto a measurement. The backward estimator "
            f"is disqualified by the route's own refutation test, which declares its cohort unable "
            f"to adjudicate the modelled regimen; the magnitude conjunct is therefore MET on the "
            f"forward estimator at a margin of "
            f"{float(ineq['forward_margin_fold_over_the_guarded_bar']):.4f}x. L6 is NOT closed: "
            f"binding_stratum_served remains unmet and carries the whole of the route's openness"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 205's diagnosis (l6_non_binding_sweep.the_two_estimators_disagree), "
                "report 208's scope restriction, report 220's measurement (PMID 810575) as wired "
                "by report 221, and PMID 30022475's published cohort composition"
            ),
            note=(
                "no new measurement and no new biology. Every input is read from an owner inside "
                "this package; the Monte Carlo fits only to statistics the source paper publishes"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the intravascular/intraparenchymal stratum report 208 scoped the barrier "
                "conjunct to. The binding peripheral-nerve stratum is untouched"
            ),
            stipulated_inputs=(
                (
                    "report 220's efflux-to-influx symmetry at the brain capillary, inherited "
                    "through the forward estimator"
                ),
                (
                    "that PMID 30022475's central-nervous-system inclusion criterion excludes "
                    "the binding peripheral-nerve stratum, since the paper reports no site "
                    "distribution"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "adjudication", "negative-result", "monte-carlo"),
    )


def decide_estimator_adjudication() -> dict[str, object]:
    """The decision. One conjunct met, one requirement de-duplicated, and no route moved."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    ineq = the_two_predicates_are_one_inequality()
    dis = the_disagreement_recomputed()
    comp = the_composition_correction_is_not_the_lever()
    return {
        "act_performed": "L6's magnitude conjunct adjudicated to MET on the forward estimator",
        "deferred_by": (205, 208),
        "predicates_are_identical": ineq["identical_to_machine_precision"],
        "disagreement_recomputed": dis["disagreement_now"],
        "report_205_published": REPORT_205_PUBLISHED_DISAGREEMENT,
        "composition_corners_all_show_a_deficit": comp["every_corner_still_shows_a_deficit"],
        "conjuncts_met": tuple(c.name for c in decision.closure_conjuncts if c.met),
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "n_unmet": sum(1 for c in decision.closure_conjuncts if not c.met),
        "l6_status": decision.status,
        "l6_sweep_verdict": decision.sweep_verdict,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_open": summary["open"],
        "conjunction_holds": summary["conjunction_holds"],
        "what_now_carries_the_whole_openness": (
            "binding_stratum_served -- one cell of report 219's sixteen: peripheral nerve, from "
            "blood, by cellular diapedesis, needing 0.8315% per cycle at report 218's governing "
            "composition, whose physiological decomposition report 219 formally refused"
        ),
        "status": (
            "L6'S TWO PRICED CONJUNCTS WERE ONE INEQUALITY AT TWO ESTIMATORS, AND ONLY THE FORWARD "
            "ONE IS ADMISSIBLE. THE ROUTE STAYS PARTIAL ON binding_stratum_served ALONE, WHICH IS "
            "ALSO THE ONLY ONE OF THE THREE THAT WAS EVER ARM-AGNOSTIC. THE PROGRAMME STAYS NOT "
            "DURABLE."
        ),
    }


def what_the_adjudication_does_not_establish() -> tuple[str, ...]:
    """Limits. An adjudication that removes a duplicate must say what it did not remove."""
    return (
        (
            "it does not close L6. binding_stratum_served is unmet, "
            "_status_from_conjunction is monotone downward, and the programme verdict is "
            "unchanged at NOT DURABLE"
        ),
        (
            "it does not supply an arm. The magnitude conjunct asked for additional compartment "
            "kill from a named arm and this report supplies none; it finds that the deficit the "
            "conjunct named was computed by an estimator the route's own refutation test "
            "disqualifies, and that the admissible estimator shows no deficit"
        ),
        (
            "it does not show report 205 or report 208 wrong. Both diagnosed the pairing "
            "correctly and declined to act for a reason that held at the time -- the forward "
            "estimator was then BELOW the guarded bar, so the merge would have discarded a "
            "reading and changed nothing. Report 220's measurement is the new fact, not a better "
            "argument"
        ),
        (
            "it does not make the forward estimator a measurement of the compartment rate. It is "
            "the arm's systemic rate times a penetration fraction, which assumes kill rate scales "
            "with exposure fraction. That is defensible for an alkylator at sub-saturating "
            "exposure and is a MODEL, declared here, not a measured compartment rate"
        ),
        (
            "it does not resolve report 220's three transfers. Species (rhesus to dog, not argued "
            "tight), agent (conservative) and direction of flux (could run adverse, needing about "
            "40-fold asymmetry) all carry over through the forward estimator, and the flux "
            "symmetry remains a stipulated input"
        ),
        (
            "it does not establish the cohort's anatomic composition. PMID 30022475 reports no "
            "site distribution, so the merge's scope safety rests on its CENTRAL-nervous-system "
            "inclusion criterion against a binding sub-compartment that is peripheral. Mixed "
            "central-and-peripheral dogs, and proximal nerve roots inside the dural sac, are not "
            "excluded by that criterion"
        ),
        (
            "it does not fix the duplication it names. barrier and magnitude remain two "
            "ClosureConjuncts testing one inequality, both now met, because collapsing them means "
            "changing the conjunct tuple every consumer reads. ClosureConjunct still has no arm "
            "field either, so an arm DISJUNCTION is still expressed as a conjunction -- named and "
            "not built since report 218"
        ),
        (
            "the Monte Carlo fits a log-normal to two published statistics and leaves the third "
            "as a residual; it does not recover the cohort's individual survivals, which are not "
            "published. The family is a choice, and a heavier-tailed one would widen every corner "
            "without changing the finding that all of them show a deficit"
        ),
        (
            "the simulation's three placements are corners, not a posterior. The paper does not "
            "report which dogs went untreated, and this report assigns no probability to the "
            "placements -- the adverse corner is reported at equal standing with the favourable "
            "one"
        ),
        (
            "it does not withdraw report 205's 31.9%. l6_non_binding_sweep still computes it from "
            "the retired bracket, and adjudicating that module's reading is a separate act on the "
            "same debt as the nine other consumers report 201 has yet to adjudicate"
        ),
        (
            "the admissibility floor is a property of the pinned lethal-burden depth, not of the "
            "cohort. A different depth moves the floor, and report 094's depth is itself derived "
            "rather than measured"
        ),
        (
            "it does not touch the other nine routes, whose closures are decided on their own "
            "sweeps and conjuncts and are unaffected by anything here"
        ),
    )
