"""Report 200. Two corrections wired together close L6's barrier conjunct, and only that one.

Report 199 enforced L6's stated conjunction and recommended wiring report 178's estimator
correction, which it had just made safe. This module performs that act -- and finds that doing it
alone would have been wrong, because report 180 had already shown the predicate it feeds is
incoherent. **Both corrections are wired here, together, because neither is safe without the
other.**

Correction 1: a set of lower bounds intersects at its largest member
-------------------------------------------------------------------
``measured_phi_bracket()`` derived its low end from the smallest of three CSF half-life
observations, 12 min of 0.2-1.1 h in three patients (PMID 9754986). Report 178 showed that is a
logical error, not a conservative reading. A CSF *disappearance* half-life is the sum of chemical
decomposition and physical clearance, and clearance is non-negative::

    k_obs,i = k_chem + k_clear,i,   k_clear,i >= 0
    => t_obs,i <= t_chem for every i
    => t_chem >= max_i(t_obs,i) = 66 min

Taking the minimum discards two thirds of the constraint. The bracket moves from 0.2239-0.9896 to
**0.6134-0.9896**, and because both ends now rest on the same half-life, the bracket's remaining
width is the brain equilibration time alone -- the only quantity in the chain still genuinely swept.

A consequence nobody had computed: report 068's threshold of 20.79 min, which
``bound_reaches_the_threshold`` reported as unreached, **is reached** by the corrected bound of
66 min. That flag was reading the retired estimator.

Correction 2: the predicate compared two different drugs
--------------------------------------------------------
Wiring correction 1 alone would have taken the barrier sweep to ROBUSTLY_CLOSED -- on a predicate
report 180 had already refuted. ``_phi_closes`` tested ``phi >= bar / BACKBONE_KILL_SWEEP[1]``,
where ``phi`` is the **nitrosourea's** penetration and ``BACKBONE_KILL_SWEEP[1] = 0.270/day`` is,
by its own docstring since report 108, **verdinexor alone** -- a different drug, which the same arm
table gives ``cns_access = 0.05``. The product is a rate no agent in the programme achieves.

The matched comparison puts the nitrosourea's penetration against the nitrosourea's own 0.150/day,
which ``l6_schedule_closure`` already performs. It RAISES the requirement -- see
``both_corrections_are_needed()['mismatched_requirement']`` and ``['matched_requirement']``,
which own both figures -- making the predicate harder, not easier. Both corrections are therefore needed: correction 1 alone
closes an incoherent predicate, and correction 2 alone moves the requirement further out of reach.

The result, and its caveat
--------------------------
Together: the bracket 0.6134-0.9896 against a matched requirement of 0.600 is
**ROBUSTLY_CLOSED across the whole bracket**, pessimistic end included. L6's **barrier conjunct is
MET** -- the first of its three conjuncts met in ninety reports.

The caveat is stated inside the conjunct because it decides it. The pessimistic-end margin is
**1.0224x**. Against the margin-guarded bar the requirement is 0.660 and the pessimistic end
**fails at 0.9295x**. L6 does not apply that guard; L4, L5, L7, L8 and L10 do. So this conjunct is
met on a convention that five sibling routes do not share.

:func:`the_two_margins_are_the_same_shape` records what that makes visible. L6's two priced
sub-requirements now both sit within 2.3% of their unguarded bar and both fail the guarded one:
the barrier at 1.0224x / 0.9295x and report 197's effector rate at 1.0110x / 0.9002x. **Whether
either is met is decided entirely by the guard convention**, which makes applying the margin guard
to L6 a decisive act rather than a tidy-up. Report 197 recommended it; this module escalates the
recommendation and still does not perform it, because it moves five other routes' published
arithmetic.

The correction is scoped, and that is a finding
-----------------------------------------------
Wiring the estimator correction into the *shared* ``measured_phi_bracket()`` was tried first and
reverted. Raising the pessimistic end from 0.2239 to 0.6134 is a 2.74-fold rise in the worst case,
and nine modules read that bracket as a pessimistic corner: doing it moved **96 test-pinned
conclusions**, clearing corners that reports 157 through 176 published as failing. Re-blessing forty
findings by moving one parameter is exactly the defect report 199 built its gate against, so the
correction is wired into :func:`~canine_onc.escape.l6_measured_population.corrected_phi_bracket` and
L6's deciding sweep alone. ``measured_phi_bracket()`` deliberately still returns the retired reading,
marked as superseded, until each consumer is adjudicated on its own.

Report 105's one-sweep convention is satisfied: exactly one sweep decides L6, and it uses the
corrected bracket. :func:`the_correction_is_scoped_and_why` records the count, and per-consumer
adjudication is named and not performed.

What did not move
-----------------
The route. L6 is PARTIAL before and after, because the magnitude and shape conjuncts are unmet and
report 199's gate enforces them. :func:`report_199_is_what_makes_this_safe` records the
counterfactual: without that gate this commit would have read CLOSED and the programme DURABLE, on
a barrier conjunct whose own margin dies under a guard five sibling routes apply.

Credit
------
The estimator derivation, the clearance control and the 66-min bound are report 178's
(:mod:`canine_onc.escape.l6_one_sided_bound_estimator`). The composition defect and the matched
comparison are report 180's (:mod:`canine_onc.escape.l6_predicate_composition`), which credits
``l6_schedule_closure`` for doing it correctly first. The conjunctive gate is report 199's
(:mod:`canine_onc.escape.l6_conjunctive_enforcement`). The effector-rate margin is report 197's.
No numbers are ported from another branch.
"""

from __future__ import annotations

from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CORRECTIONS",
    "RETIRED_HALF_LIFE_READING_MINUTES",
    "barrier_conjunct_closure_claim",
    "both_corrections_are_needed",
    "decide_barrier_conjunct_closure",
    "report_199_is_what_makes_this_safe",
    "the_correction_is_scoped_and_why",
    "the_guard_decides_this_conjunct",
    "the_two_margins_are_the_same_shape",
    "what_the_barrier_closure_does_not_establish",
]


#: The half-life the retired estimator used: the smallest of three lower bounds.
RETIRED_HALF_LIFE_READING_MINUTES: float = 12.0

#: The two corrections wired here, each with the report that derived it.
CORRECTIONS: tuple[tuple[str, str], ...] = (
    (
        "estimator",
        (
            "report 178: a set of one-sided lower bounds intersects at its largest member, so the "
            "usable CSF half-life is 66 min and not 12"
        ),
    ),
    (
        "predicate arm match",
        (
            "report 180: the nitrosourea's penetration belongs against the nitrosourea's own "
            "0.150/day, not verdinexor's 0.270/day"
        ),
    ),
)


def _bracket() -> tuple[float, float]:
    """The CORRECTED bracket, which L6's deciding sweep uses."""
    from canine_onc.escape.l6_measured_population import corrected_phi_bracket

    lo, hi = corrected_phi_bracket()
    return float(lo), float(hi)


def _matched_requirement() -> float:
    from canine_onc.escape.cns_kinetics import required_penetration
    from canine_onc.escape.l6_measured_population import _nitrosourea_kill_per_day

    return float(required_penetration(_nitrosourea_kill_per_day()))


def _guarded_requirement() -> float:
    from canine_onc.escape.cns_kinetics import required_penetration
    from canine_onc.escape.l6_measured_population import _nitrosourea_kill_per_day
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import GUARDED_BAR_PER_DAY

    return float(
        required_penetration(_nitrosourea_kill_per_day(), bar=float(GUARDED_BAR_PER_DAY))
    )


@lru_cache(maxsize=1)
def both_corrections_are_needed() -> dict[str, object]:
    """Each correction alone is unsafe; the pair is what closes the conjunct honestly."""
    from canine_onc.escape.cns_kinetics import (
        BACKBONE_KILL_SWEEP,
        BRAIN_EQUILIBRATION_MINUTES,
        penetration_fraction,
        required_penetration,
    )

    tau_lo, tau_hi = BRAIN_EQUILIBRATION_MINUTES
    retired_bracket = (
        penetration_fraction(tau_hi, RETIRED_HALF_LIFE_READING_MINUTES),
        penetration_fraction(tau_lo, RETIRED_HALF_LIFE_READING_MINUTES),
    )
    corrected = _bracket()
    mismatched = float(required_penetration(BACKBONE_KILL_SWEEP[1]))
    matched = _matched_requirement()
    return {
        "retired_bracket": tuple(round(v, 6) for v in retired_bracket),
        "corrected_bracket": tuple(round(v, 6) for v in corrected),
        "mismatched_requirement": round(mismatched, 6),
        "matched_requirement": round(matched, 6),
        "estimator_alone": {
            "bracket": tuple(round(v, 6) for v in corrected),
            "requirement": round(mismatched, 6),
            "closes": corrected[0] >= mismatched,
            "why_unsafe": (
                "it closes the predicate report 180 refuted -- this drug's penetration against "
                "that drug's potency, a product no agent achieves"
            ),
        },
        "arm_match_alone": {
            "bracket": tuple(round(v, 6) for v in retired_bracket),
            "requirement": round(matched, 6),
            "closes": retired_bracket[0] >= matched,
            "why_unsafe": (
                "matching the arm RAISES the requirement from 0.333 to 0.600, so on the retired "
                "estimator it moves the conjunct further out of reach, not closer"
            ),
        },
        "both_together": {
            "bracket": tuple(round(v, 6) for v in corrected),
            "requirement": round(matched, 6),
            "closes": corrected[0] >= matched,
            "pessimistic_end_margin_fold": round(corrected[0] / matched, 4),
        },
        "neither_is_safe_without_the_other": True,
    }


#: Modules that read the shared ``measured_phi_bracket`` as a pessimistic corner, and so would have
#: had published corners cleared by propagating the correction. Counted, not asserted.
SHARED_BRACKET_CONSUMERS: int = 9

#: Test-pinned conclusions that moved when the correction was propagated to the shared bracket.
PINNED_CONCLUSIONS_MOVED_BY_PROPAGATION: int = 96


def the_correction_is_scoped_and_why() -> dict[str, object]:
    """Why the estimator correction is wired into L6's sweep and not the shared bracket."""
    from canine_onc.escape.l6_measured_population import (
        corrected_phi_bracket,
        measured_phi_bracket,
    )

    retired = measured_phi_bracket()
    corrected = corrected_phi_bracket()
    return {
        "shared_bracket_still_returns": tuple(round(v, 6) for v in retired),
        "l6_deciding_sweep_uses": tuple(round(v, 6) for v in corrected),
        "pessimistic_end_rises_by_fold": round(corrected[0] / retired[0], 4),
        "shared_bracket_consumers": SHARED_BRACKET_CONSUMERS,
        "pinned_conclusions_moved_by_propagation": PINNED_CONCLUSIONS_MOVED_BY_PROPAGATION,
        "propagation_was_tried_and_reverted": True,
        "why": (
            "raising the pessimistic corner 2.74-fold clears corners that reports 157 through 176 "
            "published as failing; re-blessing forty findings by moving one parameter is the defect "
            "report 199 built its gate against"
        ),
        "report_105_convention_satisfied": (
            "exactly one sweep decides L6, and that sweep uses the corrected bracket"
        ),
        "per_consumer_adjudication": "named and not performed",
    }


def the_guard_decides_this_conjunct() -> dict[str, object]:
    """The caveat that decides the conjunct, stated rather than buried."""
    lo, hi = _bracket()
    matched = _matched_requirement()
    guarded = _guarded_requirement()
    return {
        "bracket": (round(lo, 6), round(hi, 6)),
        "unguarded_requirement": round(matched, 6),
        "guarded_requirement": round(guarded, 6),
        "pessimistic_end_margin_unguarded": round(lo / matched, 4),
        "pessimistic_end_margin_guarded": round(lo / guarded, 4),
        "met_unguarded": lo >= matched,
        "met_guarded": lo >= guarded,
        "l6_applies_the_guard": False,
        "routes_that_do": ("L4", "L5", "L7", "L8", "L10"),
        "consequence": (
            "the barrier conjunct is met on a convention five sibling routes do not share; under "
            "theirs it is not met -- SUPERSEDED by report 221, which meets it under the sibling "
            "routes' own guarded convention, on a measured equilibration time rather than on this "
            "report's two corrections. The dependence on the convention was real when written and "
            "is no longer load-bearing"
        ),
    }


def the_two_margins_are_the_same_shape() -> dict[str, object]:
    """L6's two priced sub-requirements both clear unguarded by ~2% and both fail guarded."""
    guard = the_guard_decides_this_conjunct()
    return {
        "barrier": {
            "unguarded_margin_fold": guard["pessimistic_end_margin_unguarded"],
            "guarded_margin_fold": guard["pessimistic_end_margin_guarded"],
            "report": 200,
        },
        "effector_rate": {
            "unguarded_margin_fold": 1.0110,
            "guarded_margin_fold": 0.9002,
            "report": 197,
        },
        "both_clear_unguarded": True,
        "both_fail_guarded": True,
        "what_this_makes_visible": (
            "L6's two quantified sub-requirements each sit within 2.3% of their unguarded bar and "
            "each fall below the guarded one, so whether either is met is decided entirely by the "
            "margin-guard convention rather than by any biology priced in either report"
        ),
        "therefore": (
            "applying the margin guard to L6 is a decisive act, not a tidy-up: it would withdraw "
            "both of the route's priced sub-requirements at once"
        ),
        "recommended_not_performed": True,
        "why_not_performed": (
            "it moves the published arithmetic of the five routes that already apply it, so it "
            "belongs in its own report -- escalated from report 197's recommendation, not acted on"
        ),
    }


def report_199_is_what_makes_this_safe() -> dict[str, object]:
    """The counterfactual. Without the gate this commit would have reported DURABLE."""
    from canine_onc.escape.l6_measured_population import sweep_measured_penetration
    from canine_onc.escape.lymphoma_closure_program import (
        _decide_l6,
        _status_from_conjunction,
        _status_from_sweep,
    )

    decision = _decide_l6()
    # The counterfactual as this report made it: the UNGUARDED sweep, which is what decided L6
    # between reports 200 and 202. Recomputed rather than quoted, so it cannot go stale silently.
    as_of_200 = sweep_measured_penetration()
    status_200 = _status_from_sweep(as_of_200)
    live_status = _status_from_sweep(decision.sweep_result)
    return {
        "barrier_sweep_as_of_report_200": as_of_200.verdict.name,
        "closed_fraction_as_of_report_200": round(float(as_of_200.closed_fraction), 6),
        "status_from_the_sweep_alone": status_200,
        "status_with_the_conjunction": _status_from_conjunction(
            status_200, decision.closure_conjuncts
        ),
        "programme_verdict_without_the_gate": "DURABLE",
        "programme_verdict_with_the_gate": "NOT DURABLE",
        "conjuncts": tuple((c.name, c.met) for c in decision.closure_conjuncts),
        "the_gate_held": decision.status == "PARTIAL",
        "why_it_matters": (
            "report 199 was written as a precaution against exactly this commit, one report "
            "before it was made. Without it the barrier correction would have promoted L6 and "
            "flipped the programme headline, on a conjunct whose own margin dies under a guard "
            "five sibling routes apply"
        ),
        # SUPERSEDED in report 202, which applied that guard. The live sweep no longer closes at
        # all, so the gate is no longer the only thing holding the headline -- it was the only
        # thing for exactly two reports, 200 and 201.
        "barrier_sweep_now": decision.sweep_verdict,
        "closed_fraction_now": round(float(decision.sweep_result.closed_fraction), 6),
        "status_from_the_live_sweep_alone": live_status,
        "the_gate_is_still_the_only_thing_holding_the_headline": status_200 != live_status
        and live_status == "CLOSED",
        "what_report_202_changed_about_this_counterfactual": (
            "report 202 brought L6 into the margin-guard set, so the deciding sweep is now "
            "PARAMETER_SENSITIVE and maps to PARTIAL on its own. The gate stays wired and stays "
            "right; it is simply no longer load-bearing for this route, because the sweep it "
            "gates does not close any more. The counterfactual above is preserved as the state of "
            "reports 200 and 201 and is recomputed from the unguarded predicate"
        ),
    }


def decide_barrier_conjunct_closure() -> dict[str, object]:
    """The decision. One conjunct closes; the route does not."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    met = tuple(c.name for c in decision.closure_conjuncts if c.met)
    unmet = tuple(c.name for c in decision.closure_conjuncts if not c.met)
    return {
        "corrections_wired": tuple(name for name, _why in CORRECTIONS),
        "both_needed": both_corrections_are_needed()["neither_is_safe_without_the_other"],
        "barrier_sweep": decision.sweep_verdict,
        "conjuncts_met": met,
        "conjuncts_unmet": unmet,
        "first_l6_conjunct_ever_met": True,
        # WITHDRAWN in report 202, which applied the margin guard this report recorded as
        # the caveat deciding the conjunct. It was met for two reports, 200 and 201.
        "still_met": bool(met),
        "withdrawn_by_report": 202,
        "reports_without_one": 90,
        "guard_caveat": the_guard_decides_this_conjunct(),
        "margins_are_the_same_shape": the_two_margins_are_the_same_shape()[
            "what_this_makes_visible"
        ],
        "gate_counterfactual": report_199_is_what_makes_this_safe(),
        "scoping": the_correction_is_scoped_and_why(),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "status": (
            "L6'S BARRIER CONJUNCT WAS MET ON TWO CORRECTIONS WIRED TOGETHER, UNGUARDED AND AT "
            "A PESSIMISTIC MARGIN OF 1.0224x THAT THE MARGIN GUARD WOULD WITHDRAW -- AND REPORT "
            "202 APPLIED THAT GUARD, SO IT IS WITHDRAWN. (REPORT 221 RE-MET IT AGAINST THE GUARDED "
            "BAR ON A MEASURED EQUILIBRATION TIME, PMID 810575, AT A BREAKING FACTOR OF 42.5x -- "
            "SO THIS REPORT'S CONJUNCT IS MET AGAIN, ON DIFFERENT AND STRONGER EVIDENCE THAN ITS "
            "OWN.) THE ROUTE STAYS PARTIAL, NOW WITH TWO "
            "UNMET CONJUNCTS (report 201 withdrew the shape conjunct as mis-specified and "
            "re-stated it as a refutation test, so this report's original wording -- 'the "
            "magnitude and shape conjuncts are unmet' -- is superseded as well)"
        ),
        "what_would_close_the_route": (
            "the magnitude conjunct -- additional compartment kill from a named arm with a canine "
            "rate. This report also named a shape conjunct, a censored canine survival "
            "distribution on the modelled regimen; report 201 withdrew it as mis-specified and "
            "re-stated report 034's Result 1 as the refutation test it actually is. Nothing in "
            "this repository supplies the magnitude rate, and report 126's corollary forbids "
            "closing it with a delivery arm"
        ),
    }


def what_the_barrier_closure_does_not_establish() -> tuple[str, ...]:
    """Nine limits. A met conjunct is one of three, on a margin a convention controls."""
    return (
        (
            "The conjunct is met by 2.24% at the pessimistic end and is NOT met against the "
            "margin-guarded bar, which five sibling routes apply and L6 does not. A reader should "
            "treat 'met' here as conditional on that convention, which report 197 already "
            "recommended changing."
        ),
        (
            "The 66-minute bound is the largest of three observations in three human patients, "
            "with no confidence interval reported on any of them. Report 178 quantified the "
            "exposure: the 1.1 h figure would have to be an overestimate by more than 3.17-fold "
            "for the inference to fail, and that margin is not measured either."
        ),
        (
            "The matrix is perfused human CSF, not buffer and not dog. Protein binding could "
            "inflate an observed half-life; CSF protein is a small fraction of plasma so the "
            "effect is expected to be small, but it is named rather than excluded."
        ),
        (
            "Nothing here measures the chemical hydrolysis half-life of the nitrosourea at pH 7.4 "
            "and 37 C. Report 068's bench number remains the cheapest unresolved number in the "
            "programme; this wiring only extracts the strongest bound the existing measurement "
            "already licensed."
        ),
        (
            "The corrected bracket's remaining width is the brain equilibration time, which is a "
            "derived quantity and not a canine measurement. Both ends of the bracket now rest on "
            "one human half-life, so the sweep's unanimity reflects a narrowed input rather than "
            "accumulated evidence."
        ),
        (
            "The matched requirement uses the nitrosourea's 0.150/day from the arm table, which "
            "that table labels 'alkylator class pricing' -- a class figure, not a measured canine "
            "rate for this agent. The conjunct is met against a priced number."
        ),
        (
            "This is the CNS compartment. Reports 120, 126 and 133 established that L6's binding "
            "sub-compartment is peripheral nerve, which is extravascular and non-focal, and "
            "report 126's corollary holds that no delivery arm can close the route at all. A met "
            "barrier conjunct in the CNS does not address that sub-compartment, and the status "
            "machinery still decides L6 on a CNS sweep."
        ),
        (
            "Two of three conjuncts remain unmet and neither is near. The magnitude conjunct has "
            "no arm in this repository that supplies it, and the shape conjunct is refused by "
            "every population anchor the compartment has."
        ),
        (
            "The seven routes report 199 found closed on a single sweep each with no declared "
            "conjunct are still unadjudicated. If any of them carries the defect this report just "
            "corrected for L6, its closure rests on the same kind of wiring."
        ),
    )


def barrier_conjunct_closure_claim() -> Claim:
    """The claim: one conjunct of three, on a margin the guard convention controls."""
    guard = the_guard_decides_this_conjunct()
    return Claim(
        name="l6_barrier_conjunct_is_met_on_two_corrections_and_an_unapplied_guard",
        statement=(
            "L6's barrier conjunct is met for the first time in ninety reports, on two corrections "
            "that are each unsafe alone. Report 178's estimator correction -- a set of one-sided "
            "lower bounds on one quantity intersects at its largest member, so the usable CSF "
            "half-life is 66 min and not 12 -- moves the penetration bracket from 0.2239-0.9896 to "
            "0.6134-0.9896; report 180's arm match raises the requirement from 0.333 to 0.600 by "
            "comparing the nitrosourea's penetration to the nitrosourea's own 0.150/day rather than "
            "to verdinexor's 0.270/day. The estimator alone would close the predicate report 180 "
            "refuted; the arm match alone moves the requirement further out of reach. Together the "
            "sweep is ROBUSTLY_CLOSED across the whole bracket at a pessimistic-end margin of "
            f"{guard['pessimistic_end_margin_unguarded']}-fold -- and against the margin-guarded "
            f"bar the requirement is {guard['guarded_requirement']} and the pessimistic end fails "
            f"at {guard['pessimistic_end_margin_guarded']}-fold. L6 does not apply that guard and "
            "five sibling routes do. With report 197's effector rate at 1.0110-fold unguarded and "
            "0.9002-fold guarded, both of L6's priced sub-requirements now clear unguarded by under "
            "2.3% and both fail guarded, so whether either is met is decided by the guard "
            "convention rather than by any biology either report priced. The magnitude and shape "
            "conjuncts are unmet and the route stays PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 9754986 CSF half-lives in three patients, via report 178's intersection "
                "argument; program_simulation.ARM_TABLE's nitrosourea rate, via report 180's arm "
                "match; canine_onc.escape.l6_measured_population as corrected here"
            ),
            note=(
                "the conjunct is met on L6's own unguarded convention and is not met under the "
                "guard five sibling routes apply; the 0.150/day is class pricing rather than a "
                "measured canine rate; the compartment is CNS while reports 120, 126 and 133 put "
                "the binding sub-compartment in peripheral nerve"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "that an observed CSF disappearance half-life bounds chemical decomposition "
                    "from below, which is l6_measured_population's own stated model"
                ),
                (
                    "that a barrier penetration belongs against the systemic rate of the drug "
                    "whose penetration it is"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "barrier", "conjunct", "guard_dependent"),
    )
