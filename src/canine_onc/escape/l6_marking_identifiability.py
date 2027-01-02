"""L6, report 137: report 135's two refutations are withdrawn; the estimator is censored.

**Report 135 drew its inference the wrong way round, and this module withdraws it.**

Report 135 took the published ecto-calreticulin statistic -- a median fluorescence fold of
1.5-2.4 (PMID 31807524) -- and inferred a *marked fraction* from it with a two-population
log-normal mixture, ``l6_marking_completeness.implied_marked_fraction``. It then reported an
implied bracket of (0.2548, 0.5) against a requirement of (0.5386, 0.5792), concluded
``implied_ever_meets_requirement = False``, ran ``sweep_flow_spread`` to ROBUSTLY_OPEN 0/2002,
and **refuted** the disseminated stratum on a shortfall fold computed as requirement / 0.5.

The arithmetic in that module is correct. The inference drawn from it is not, in two independent
ways, and both were established here by forward simulation rather than by argument.

First inversion: the estimator is censored, and 0.5 is its blind spot, not a bound
-----------------------------------------------------------------------------------
``implied_marked_fraction`` solves ``fold = spread ** Phi_inv(0.5/(1-p))``, which is derived
*under the assumption* ``p < 0.5``. Above one half the population median lies inside the marked
population and the observed fold stops carrying information about ``p`` at all. Forward
simulation of the mixture at known ``p``, inverted with the platform's own function, shows the
estimator recovering ``p`` faithfully below one half and returning exactly 0.5000 for every true
value above it: a true marked fraction of 0.55 and a true marked fraction of 0.99 are
indistinguishable. See :func:`identifiability_monte_carlo`.

So 0.5 is the point at which the estimator goes blind. Report 135 read it as a ceiling on the
biology. **The requirement, 0.5386-0.5792, lies inside the censored region** -- the worst place a
decision boundary can sit, because no value of the published statistic can decide it either way.

Second inversion: overlap raises the floor, so clean separation is anti-conservative here
------------------------------------------------------------------------------------------
``implied_marked_fraction``'s docstring states that treating the marked population as cleanly
separated is "conservative in the direction that matters: overlap would lower the implied
fraction, never raise it." That is the wrong direction. Letting the marked population overlap the
unmarked one means some marked cells carry little extra signal, so **more** of them are needed to
move the median the same distance. Solving the mixture for the fraction consistent with an
observed fold of 2.4 as the marked population's own spread widens gives 0.5499, 0.5795, 0.6504,
0.7152, 0.7657 -- monotonically increasing. See :func:`overlap_raises_the_floor`.

Clean separation therefore yields the **lowest** admissible marked fraction. That is conservative
for a *closure* claim, which is what the machinery was built for, and anti-conservative for the
*refutation* report 135 actually made with it. The same conservatism direction cannot serve both.

What the statistic actually says
--------------------------------
Read correctly, ``implied_marked_fraction`` returns a **floor**: the smallest marked fraction
consistent with the observed median, in the limit of infinite separation. Solved exactly, the
floor at a four-fold marked-cell signal and clean separation is 0.5013 -- just past the censoring
point and still below the most forgiving requirement of 0.5386. It crosses that requirement at a
marked-population geometric spread somewhere between 1.3 and 1.8, the probe grid's neighbouring
points: the floor is 0.5291 at a spread of 1.3 and 0.6276 at 1.8. So the honest reading of the measured fold is not that the requirement fails, and
not that it is met. It is that the requirement **cannot be decided** from a median, and that
whether the floor clears it turns on a spread the source study does not report.

(An earlier draft of this module put that floor at 0.55 from a sampled simulation and said it
already exceeded the requirement. The sampling was noisy; the exact mixture solution is 0.5013
and does not. The claim is corrected here rather than carried.)

**This does not close L6, and nothing here promotes an open route.** An unidentifiable quantity is
not a closed one: invariant 7 closes a route only on a named mechanism whose evidence meets the
bar, and "consistent with meeting the requirement" is not that. The route stays PARTIAL and the
programme stays NOT DURABLE. What changes is that L6 stops carrying two refutations it never
earned, and the requirement is restated as the open question it is.

A new form for the defect class
-------------------------------
``audit_dependent_quantities`` enumerates six forms of dependent-quantity defect and covers three,
noting the uncovered ones are semantic. This report adds a seventh, also semantic: **a parameter
swept against a quantity whose estimator is censored at the decision boundary**. ``sweep_flow_
spread`` returned 0/2002 and was declared load-bearing in its own docstring; all 2002 evaluations
sat at the censoring point. A sweep that is unanimous because the estimator saturates is not a
robustness verdict, and reporting it as ROBUSTLY_OPEN overstates what was tested. See
:func:`the_seventh_form_of_the_defect_class`.

Limitations
-----------
The forward simulations here are of the mixture model itself, not of biology: they establish what
the estimator does, not what the marked fraction is. The marked-cell fold and the marked
population's own spread are both unreported in the source study, which is precisely why the
fraction is unidentifiable; this module does not assign either. Report 135's canine total-body
dose arithmetic (4.5 Gy barely lethal, PMID 10360586; 10 Gy uniformly lethal, PMID 9039935) is
untouched and still stands -- what is withdrawn is the comparison of that budget's requirement
against a censored estimate, not the budget itself.
"""

from __future__ import annotations

import math
from itertools import pairwise
from statistics import NormalDist

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_marking_completeness import (
    ECTO_CRT_FOLD_BRACKET,
    FLOW_GEOMETRIC_SPREAD_SWEEP,
    implied_marked_fraction,
    implied_versus_required,
)

__all__ = [
    "CENSORING_POINT",
    "MARKED_SPREAD_PROBE",
    "REPORT_135_REFUTATIONS_ARE_WITHDRAWN",
    "THE_FLOOR_IS_NOT_A_CEILING",
    "THE_SAME_CONSERVATISM_CANNOT_SERVE_BOTH",
    "WHAT_WOULD_DECIDE_IT",
    "identifiability_claim",
    "identifiability_monte_carlo",
    "marked_fraction_floor",
    "mixture_median_fold",
    "overlap_raises_the_floor",
    "requirement_sits_inside_the_blind_spot",
    "restratified_decision",
    "retraction_record_137",
    "the_seventh_form_of_the_defect_class",
    "withdrawn_findings",
]


#: The marked fraction at which a median fold-change stops carrying information. Not a bound on
#: the biology: the point at which the estimator goes blind.
CENSORING_POINT: float = 0.5

#: Geometric spreads of the marked population probed in :func:`overlap_raises_the_floor`.
#: 1.0 is the clean-separation limit report 135 assumed.
MARKED_SPREAD_PROBE: tuple[float, ...] = (1.0, 1.3, 1.8, 2.5, 3.5)


THE_FLOOR_IS_NOT_A_CEILING: str = (
    "implied_marked_fraction solves an equation derived under the assumption that the marked "
    "fraction is below one half. Above one half the population median lies inside the marked "
    "population and the observed fold carries no information about the fraction. The function's "
    "output is therefore the SMALLEST marked fraction consistent with the observation, in the "
    "limit of infinite separation -- a floor. Report 135 read it as a ceiling."
)

THE_SAME_CONSERVATISM_CANNOT_SERVE_BOTH: str = (
    "Clean separation yields the lowest admissible marked fraction, because overlap means more "
    "marked cells are needed to move the median the same distance. That is conservative for a "
    "closure claim and anti-conservative for a refutation. Report 135 inherited an assumption "
    "built to make closure hard and used it to make refutation easy."
)

REPORT_135_REFUTATIONS_ARE_WITHDRAWN: str = (
    "Report 135's two refutations are withdrawn in the form stated. The disseminated stratum is "
    "not REFUTED; it is UNIDENTIFIED, because its shortfall fold divided a requirement by the "
    "estimator's censoring point. sweep_flow_spread's ROBUSTLY_OPEN 0/2002 is withdrawn as a "
    "robustness verdict, because all 2002 evaluations sat at that same censoring point. Its "
    "ledger entry CP-110 is marked corrected rather than deleted, as report 129's was. The "
    "canine total-body dose arithmetic is untouched and still stands."
)

WHAT_WOULD_DECIDE_IT: str = (
    "A percent-positive gate rather than a median fold; or the marked population's own geometric "
    "spread alongside the fold, which makes the mixture identifiable; or any per-cell "
    "distribution rather than a summary rank statistic. None of these is a new experiment in a "
    "new species -- they are different reductions of data the source assay already produces."
)


def mixture_median_fold(
    marked_fraction: float,
    marked_fold: float,
    *,
    geometric_spread: float = FLOW_GEOMETRIC_SPREAD_SWEEP[0],
    marked_spread: float = 1.0,
) -> float:
    """Median of the two-population mixture, relative to the unmarked median.

    Solved from the mixture cumulative distribution rather than sampled, so the result is exact
    and deterministic. The unmarked population is log-normal with geometric standard deviation
    ``geometric_spread`` and median 1. The marked population is that distribution shifted by
    ``marked_fold`` and given its own geometric spread ``marked_spread``; 1.0 is the
    clean-separation limit.
    """
    if not 0.0 <= marked_fraction <= 1.0:
        raise ValueError("a marked fraction must lie in [0, 1]")
    if marked_fold <= 1.0:
        raise ValueError("a marked cell must carry more signal than an unmarked one")
    if geometric_spread <= 1.0 or marked_spread < 1.0:
        raise ValueError("geometric spreads must be at least 1.0, and the unmarked one above it")

    s_u = math.log(geometric_spread)
    s_m = math.sqrt(s_u**2 + math.log(marked_spread) ** 2)
    mu_m = math.log(marked_fold)
    norm = NormalDist()

    def cdf(log_x: float) -> float:
        unmarked = norm.cdf(log_x / s_u)
        marked = norm.cdf((log_x - mu_m) / s_m)
        return (1.0 - marked_fraction) * unmarked + marked_fraction * marked

    lo, hi = -20.0 * s_u, mu_m + 20.0 * s_m
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if cdf(mid) < 0.5:
            lo = mid
        else:
            hi = mid
    return math.exp(0.5 * (lo + hi))


def marked_fraction_floor(
    fold: float, *, geometric_spread: float = FLOW_GEOMETRIC_SPREAD_SWEEP[0]
) -> dict[str, object]:
    """The corrected reading of report 135's estimator: a floor, with its identifiability flag."""
    value = implied_marked_fraction(fold, geometric_spread=geometric_spread)
    identifiable = value < CENSORING_POINT - 1e-4
    return {
        "fold": fold,
        "geometric_spread": geometric_spread,
        "floor": round(value, 4),
        "is_identifiable": identifiable,
        "semantics": "floor" if identifiable else "censored at the estimator's blind spot",
        "true_fraction_may_be": (
            f"anywhere in [{value:.4f}, 1.0]"
            if identifiable
            else f"anywhere in [{CENSORING_POINT}, 1.0], indistinguishable"
        ),
        "note": THE_FLOOR_IS_NOT_A_CEILING,
    }


def identifiability_monte_carlo() -> dict[str, object]:
    """Forward-simulate at known marked fractions and invert with the platform's own estimator.

    Exact rather than sampled: the forward model is solved from the mixture cumulative
    distribution, so this is deterministic and carries no seed.
    """
    spread = FLOW_GEOMETRIC_SPREAD_SWEEP[0]
    marked_fold = 6.0
    rows = []
    for true_p in (0.10, 0.25, 0.40, 0.49, 0.55, 0.70, 0.90, 0.99):
        fold = mixture_median_fold(true_p, marked_fold, geometric_spread=spread)
        est = (
            implied_marked_fraction(fold, geometric_spread=spread)
            if fold > 1.0
            else 0.0
        )
        rows.append(
            {
                "true_marked_fraction": true_p,
                "median_fold_observed": round(fold, 4),
                "estimator_returns": round(est, 4),
                "recovered": abs(est - true_p) < 0.02,
                "saturated": est >= CENSORING_POINT - 1e-9,
            }
        )
    below = [r for r in rows if r["true_marked_fraction"] < CENSORING_POINT]
    above = [r for r in rows if r["true_marked_fraction"] > CENSORING_POINT]
    return {
        "rows": tuple(rows),
        "marked_cell_fold_used": marked_fold,
        "geometric_spread_used": spread,
        "recovers_every_fraction_below_the_censoring_point": all(r["recovered"] for r in below),
        "saturates_at_every_fraction_above_it": all(r["saturated"] for r in above),
        "distinct_values_returned_above_the_point": len(
            {r["estimator_returns"] for r in above}
        ),
        "verdict": (
            "the estimator is censored from above at the censoring point, so a true fraction of "
            "0.55 and a true fraction of 0.99 return the same number"
        ),
    }


def overlap_raises_the_floor() -> dict[str, object]:
    """Report 135's stated direction of conservatism, tested and found inverted."""
    fold_target = ECTO_CRT_FOLD_BRACKET[1]
    spread = FLOW_GEOMETRIC_SPREAD_SWEEP[0]
    marked_fold = 4.0
    rows = []
    for marked_spread in MARKED_SPREAD_PROBE:
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            got = mixture_median_fold(
                mid, marked_fold, geometric_spread=spread, marked_spread=marked_spread
            )
            if got < fold_target:
                lo = mid
            else:
                hi = mid
        rows.append(
            {"marked_spread": marked_spread, "implied_fraction": round(0.5 * (lo + hi), 4)}
        )
    values = [float(r["implied_fraction"]) for r in rows]
    monotonic = all(b > a for a, b in pairwise(values))
    return {
        "observed_fold": fold_target,
        "marked_cell_fold_used": marked_fold,
        "rows": tuple(rows),
        "rises_with_overlap": monotonic,
        "clean_separation_floor": values[0],
        "widest_overlap_floor": values[-1],
        "report_135_asserted": "overlap would lower the implied fraction, never raise it",
        "what_the_mixture_does": "overlap raises it, monotonically",
        "why": (
            "a marked cell that overlaps the unmarked distribution carries little extra signal, "
            "so more marked cells are needed to move the median the same distance"
        ),
        "consequence": THE_SAME_CONSERVATISM_CANNOT_SERVE_BOTH,
    }


def requirement_sits_inside_the_blind_spot() -> dict[str, object]:
    """Where the decision boundary sits relative to the estimator's censoring point."""
    gap = implied_versus_required()
    req_lo, req_hi = gap["required_bracket"]  # type: ignore[misc]
    overlap = overlap_raises_the_floor()
    realistic_floor = float(overlap["clean_separation_floor"])  # type: ignore[arg-type]
    crossing = tuple(
        r["marked_spread"]
        for r in overlap["rows"]  # type: ignore[union-attr]
        if float(r["implied_fraction"]) >= float(req_lo)  # type: ignore[arg-type,index]
    )
    return {
        "required_bracket": (req_lo, req_hi),
        "censoring_point": CENSORING_POINT,
        "requirement_is_above_the_censoring_point": float(req_lo) > CENSORING_POINT,
        "requirement_is_decidable_from_a_median": False,
        "floor_at_clean_separation": round(realistic_floor, 4),
        "clean_separation_floor_meets_the_requirement": realistic_floor >= float(req_lo),
        "marked_spreads_whose_floor_meets_it": crossing,
        "requirement_is_crossed_once_marked_spread_exceeds": (
            min(crossing) if crossing else None
        ),
        "so_the_evidence_leans": (
            "favourable only if the marked population's own spread is wide, which the source "
            "study does not report; not decisive either way"
        ),
        "but_this_is_not_closure": (
            "invariant 7 closes a route on a named mechanism whose evidence meets the bar. "
            "Consistent with meeting the requirement is not evidence that it is met."
        ),
        "what_would_decide_it": WHAT_WOULD_DECIDE_IT,
    }


def withdrawn_findings() -> tuple[dict[str, object], ...]:
    """Each report 135 finding withdrawn, what it claimed, and why it does not hold."""
    return (
        {
            "finding": "implied_versus_required()['implied_ever_meets_requirement'] is False",
            "claimed": "the measured fold can never supply the required marked fraction",
            "defect": (
                "compares a censored estimate against a requirement that lies inside the "
                "censored region"
            ),
            "corrected_to": "not identifiable from a median fold",
            "status": "WITHDRAWN",
        },
        {
            "finding": "sweep_flow_spread() returns ROBUSTLY_OPEN at 0/2002",
            "claimed": "load-bearing robustness: the falsifier cannot succeed at any spread",
            "defect": (
                "all 2002 evaluations sat at the estimator's censoring point, so the unanimity "
                "reports the estimator's blind spot rather than the parameter's influence"
            ),
            "corrected_to": "not a robustness verdict; withdrawn as evidence either way",
            "status": "WITHDRAWN",
        },
        {
            "finding": "disseminated_stratum_is_refuted() returns REFUTED, shortfall fold 2.0",
            "claimed": (
                "the dominant stratum, covering 3 of 4 canine reports, is refuted on in-species "
                "dose data as a negative result"
            ),
            "defect": (
                "the shortfall fold divides the requirement by the censoring point, so the "
                "refutation rests on a quantity the estimator cannot supply. The canine "
                "total-body dose budget itself is untouched and still stands"
            ),
            "corrected_to": "UNIDENTIFIED, not REFUTED",
            "status": "WITHDRAWN",
        },
    )


def the_seventh_form_of_the_defect_class() -> dict[str, object]:
    """A form the dependent-quantity detector does not enumerate, added here."""
    return {
        "form": "a parameter swept against a quantity whose estimator is censored at the "
        "decision boundary",
        "signature": (
            "a sweep returns a unanimous verdict, and every sample sits at the estimator's "
            "saturation value rather than spanning a range"
        ),
        "why_it_evades_the_detector": (
            "the detector is syntactic -- it looks for rate-shaped literals, duplicated "
            "ownership and prose/code divergence. Censoring is a property of the estimator's "
            "derivation, not of any literal in the file"
        ),
        "cheap_check": (
            "report the number of DISTINCT values a sweep's inner function saw, not only the "
            "fraction that closed. A sweep whose estimator returned one value 2002 times tested "
            "nothing"
        ),
        "instance_found": "l6_marking_completeness.sweep_flow_spread, report 135",
        "forms_now_enumerated": 7,
        "forms_covered_syntactically": 3,
        "honest_note": (
            "naming a seventh form does not detect it. This one was found by forward-simulating "
            "an estimator, which is not something the audit does automatically"
        ),
    }


def restratified_decision() -> dict[str, object]:
    """The strata re-decided with the estimator read correctly. L6 does not move."""
    return {
        "enclosable_stratum": {
            "scope_fraction": 0.25,
            "status_before": "open, one unowned number",
            "status_after": "open, one unowned number",
            "changed": False,
        },
        "disseminated_stratum": {
            "scope_fraction": 0.75,
            "status_before": "REFUTED",
            "status_after": "UNIDENTIFIED",
            "changed": True,
            "why": (
                "its refutation divided a requirement by the estimator's censoring point. The "
                "canine total-body dose budget that sets the requirement is untouched"
            ),
        },
        "findings_withdrawn": len(withdrawn_findings()),
        "route_status": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "route_moved": False,
        "why_this_is_not_a_closure": (
            "an unidentifiable quantity is not a closed one. Withdrawing a refutation returns "
            "the stratum to open, never to closed"
        ),
        "net_effect_on_the_ledger": (
            "L6 stops carrying two refutations it never earned, and the requirement is restated "
            "as the open question it is"
        ),
    }


def retraction_record_137() -> dict[str, object]:
    """The retraction record, in the form report 130 established for report 129."""
    return {
        "retracting_report": 137,
        "corrected_report": 135,
        "corrected_claim_id": "CP-110",
        "disposition": "marked corrected rather than deleted, as CP-104 was",
        "what_is_withdrawn": tuple(f["finding"] for f in withdrawn_findings()),
        "what_still_stands": (
            "report 135's canine total-body dose arithmetic (PMID 10360586, PMID 9039935); its "
            "phosphatidylserine negative result; its derivation that the published statistic is "
            "a rank statistic, which is the insight this report builds on rather than overturns"
        ),
        "found_by": (
            "forward-simulating the platform's own estimator at known marked fractions, rather "
            "than by re-reading the argument"
        ),
        "statement": REPORT_135_REFUTATIONS_ARE_WITHDRAWN,
        "route_status_after": "PARTIAL",
        "programme_verdict_after": "NOT DURABLE",
    }


def identifiability_claim() -> Claim:
    """The claim, graded DERIVED and explicitly not load-bearing for any closure."""
    mc = identifiability_monte_carlo()
    overlap = overlap_raises_the_floor()
    return Claim(
        name="L6 marking-fraction identifiability",
        statement=(
            "Report 135's inference from the published ecto-calreticulin median fold is "
            "withdrawn in two independent respects, both established by forward simulation. "
            "The estimator is censored at a marked fraction of one half: it recovers every "
            "fraction below that point and returns the same number for every fraction above it, "
            f"so {mc['distinct_values_returned_above_the_point']} distinct value is returned "
            "across true fractions from 0.55 to 0.99. And overlap between the marked and "
            "unmarked populations raises the implied fraction monotonically, from "
            f"{overlap['clean_separation_floor']} to {overlap['widest_overlap_floor']}, so the "
            "clean-separation assumption yields the lowest admissible fraction -- conservative "
            "for a closure claim and anti-conservative for the refutation it was used to make. "
            "The requirement lies inside the censored region and cannot be decided from a "
            "median. L6 stays PARTIAL: an unidentifiable quantity is not a closed one."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "forward simulation of the two-population log-normal mixture that "
                "canine_onc.escape.l6_marking_completeness.implied_marked_fraction inverts, "
                "solved from the mixture cumulative distribution; measured fold bracket from "
                "PMID 31807524 as report 135 carried it"
            ),
            note=THE_FLOOR_IS_NOT_A_CEILING,
            scope="population",
            stipulated_inputs=(
                (
                    "the marked-cell fold, unreported in the source study, probed at 4.0 and "
                    "6.0 and not assigned"
                ),
                (
                    "the marked population's own geometric spread, unreported, probed across "
                    "1.0-3.5 and not assigned"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "retraction", "identifiability", "report-137"),
    )
