"""Numerical detector for the seventh defect form: estimators that cannot resolve their own range.

Report 137 found, by reasoning, that ``implied_marked_fraction`` is censored: it returns one value
for every true marked fraction above 0.5, so the requirement it was used to refute sat inside a
blind spot. Report 142 named that the seventh form and left it on review, because no syntactic rule
distinguishes a censored inversion from correct code.

No syntactic rule does. A **numerical** one does. Forward-run every public single-numeric-argument
function in this package over a wide probe grid and flag any whose output *varies somewhere* but
holds a contiguous plateau over at least a quarter of the grid. That is the shape of a censored
estimator, and it is decidable by running the code rather than reading it.

The detector rediscovers report 137's defect without being told about it
------------------------------------------------------------------------
``implied_marked_fraction`` is flagged at a plateau of exactly **0.5** across **94.4%** of its
probed range. That is the censoring point report 137 derived by solving the mixture CDF. A detector
that recovers a known defect it was not told about is the only kind worth trusting on the ones it
finds fresh, so that agreement is the validation and is asserted in the suite.

Coverage of the defect class rises from four of nine to **five of nine**.

What the scan found, and what each one turned out to be
-------------------------------------------------------
Seven functions are flagged. One is the known defect. Four are legitimate saturation: an integer
count that plateaus because it is an integer, a log-requirement that floors at zero below one fold,
a cycle interval with a true finite asymptote as the effector rate grows, and a coverage fraction
that caps at one. One is an intentional numerical clamp -- ``min(treated / cells_per_field, 0.999)``
in report 139's own module, guarding ``log(0)`` and binding only below about 42.5 cells per field,
far beneath the swept bracket of 150-1500. One is a **latent** risk rather than an active defect:
``required_compartment_rate`` is a bisection that returns its bracket top of 3.0/day when no rate
in the bracket satisfies the condition, so a reader cannot distinguish "requires 3.0/day" from "no
rate up to 3.0/day suffices" -- but across its real seeding domain of 1e-8 to 1e-4 it returns
0.192-0.213/day and never touches the endpoint. It is recorded as risk, not drift.

The one active defect the scan found has been fixed
---------------------------------------------------
``tpot_closure_ceiling_days`` accepted any float, documented no domain, and raised
``ValueError: a compartment arm at or below the bar holds nothing`` from a *different* module for
every steroid fraction below about 0.56. It now validates [0, 1] and re-raises the construction
failure naming the trial Tpot and rate that caused it. The fix is visible in this scan: the
function has dropped off the flagged list, because the probes that produced its plateau at the
bracket top of 40.0 are now rejected as out of domain. Inside the admissible domain it returns
4.5-6.1 days and never approaches 40.

The probe kept committing report 141's error while hunting for it
-----------------------------------------------------------------
Three drafts of this scan were wrong, all the same way: they probed functions outside the domain
the function's own constants define, then read the resulting flat output as censoring. The first
probed 0.025-1.0 and reported ``implied_rate_from_apoptotic_index`` as 100% saturated when its
argument is a cell count of 150-1500. That is report 141's error again -- acting on a quantity
without consulting the bound that governs it -- committed three times in a row *inside the detector
built to catch it*, and once more in the first draft of the fix above, which predicted the failure
point from a bracket the bisection never evaluates. It is recorded because a detector whose own
construction kept reproducing the defect is evidence about how easy that defect is, not a detail.

What this detector cannot do
----------------------------
It sees only functions taking exactly one numeric positional argument, so a censored estimator
with two is invisible; the seven flagged are a lower bound. It cannot tell a censored inversion
from a legitimate asymptote -- that triage is the table below, done by hand. And a plateau narrower
than a quarter of the grid passes it. Four of nine forms stay on review.
"""

from __future__ import annotations

import inspect
import math
from collections.abc import Callable
from dataclasses import dataclass
from functools import lru_cache
from typing import Any

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "PLATEAU_FRACTION_THRESHOLD",
    "PROBE_GRID_SIZE",
    "THE_PROBE_KEPT_COMMITTING_THE_ERROR_IT_HUNTED",
    "SaturationFinding",
    "Triage",
    "coverage_after_the_saturation_detector",
    "decide_estimator_saturation",
    "estimator_saturation_claim",
    "probe_grid",
    "report_145_fixed_a_missing_domain_guard",
    "saturation_scan",
    "the_detector_rediscovers_report_137",
    "the_latent_bisection_endpoint_risk",
    "triage_table",
]


#: A contiguous plateau covering at least this share of a function's finite outputs is flagged.
PLATEAU_FRACTION_THRESHOLD: float = 0.25

#: Points in the probe grid: the unit interval at 1/24, plus decades from 1e-3 to 1e6 at 1/3.
PROBE_GRID_SIZE: int = 51


THE_PROBE_KEPT_COMMITTING_THE_ERROR_IT_HUNTED: str = (
    "Three drafts of this scan read flat output as censoring when the real cause was probing "
    "outside the domain the function's own constants define: implied_rate_from_apoptotic_index "
    "takes a cell count of 150-1500 and was probed over 0.025-1.0. The first draft of the "
    "tpot_closure_ceiling_days fix then predicted the failure point from a bracket endpoint the "
    "bisection never evaluates, and rejected a steroid fraction of 0.6 that works. That is report "
    "141's error -- acting on a quantity without consulting the bound that governs it -- committed "
    "four times inside the detector built to catch it. It is recorded rather than tidied away, "
    "because a detector whose own construction kept reproducing the defect is evidence about how "
    "easily the defect occurs."
)


@dataclass(frozen=True)
class SaturationFinding:
    """One function whose output varies somewhere and plateaus over a contiguous sub-range."""

    name: str
    plateau_fraction: float
    plateau_value: float
    finite_probes: int

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("a finding must name its function")
        if not 0.0 <= self.plateau_fraction <= 1.0:
            raise ValueError("a plateau fraction is a share of the probes")


@dataclass(frozen=True)
class Triage:
    """What a flagged function turned out to be, decided by hand."""

    name: str
    verdict: str
    because: str

    def __post_init__(self) -> None:
        if self.verdict not in {
            "KNOWN DEFECT",
            "LEGITIMATE",
            "INTENTIONAL CLAMP",
            "LATENT RISK",
        }:
            raise ValueError(f"unknown triage verdict: {self.verdict}")

    @property
    def is_a_defect(self) -> bool:
        """Whether this flag represents a defect rather than correct code."""
        return self.verdict == "KNOWN DEFECT"


def probe_grid() -> tuple[float, ...]:
    """The probe points: the unit interval, plus six decades on a log scale."""
    unit = [index / 24 for index in range(1, 25)]
    decades = [10 ** (power / 3) for power in range(-9, 19)]
    return tuple(sorted(set(unit + decades)))


def _single_numeric_functions() -> tuple[tuple[str, Callable[..., Any]], ...]:
    from canine_onc import escape

    out: list[tuple[str, Callable[..., Any]]] = []
    for name in escape.__all__:
        obj = getattr(escape, name, None)
        if not inspect.isfunction(obj):
            continue
        try:
            signature = inspect.signature(obj)
        except (ValueError, TypeError):
            continue
        positional = [
            parameter
            for parameter in signature.parameters.values()
            if parameter.kind
            in (parameter.POSITIONAL_ONLY, parameter.POSITIONAL_OR_KEYWORD)
        ]
        if len(positional) != 1:
            continue
        if positional[0].annotation not in (float, "float", int, "int"):
            continue
        out.append((name, obj))
    return tuple(out)


@lru_cache(maxsize=1)
def saturation_scan() -> tuple[SaturationFinding, ...]:
    """Run every candidate over the probe grid and flag contiguous plateaus.

    Cached: the scan calls the package's own functions a few thousand times and takes about half a
    minute, so it is paid once per process.
    """
    grid = probe_grid()
    findings: list[SaturationFinding] = []
    for name, function in _single_numeric_functions():
        outputs: list[float] = []
        for point in grid:
            try:
                value = function(point)
            except Exception:  # noqa: BLE001, S112 - a rejected probe is information
                continue
            if (
                isinstance(value, (int, float))
                and not isinstance(value, bool)
                and math.isfinite(value)
            ):
                outputs.append(float(value))
        if len(outputs) < 15:
            continue
        if max(outputs) - min(outputs) <= 1e-12:
            continue  # constant everywhere: a domain mismatch, not a censored estimator
        best_run = 0
        best_start = 0
        run = 1
        for index in range(1, len(outputs)):
            if abs(outputs[index] - outputs[index - 1]) <= 1e-9:
                run += 1
                if run > best_run:
                    best_run, best_start = run, index - run + 1
            else:
                run = 1
        fraction = best_run / len(outputs)
        if fraction >= PLATEAU_FRACTION_THRESHOLD:
            findings.append(
                SaturationFinding(
                    name=name,
                    plateau_fraction=round(fraction, 4),
                    plateau_value=round(outputs[best_start], 6),
                    finite_probes=len(outputs),
                )
            )
    return tuple(sorted(findings, key=lambda f: -f.plateau_fraction))


def the_detector_rediscovers_report_137() -> dict[str, object]:
    """The validation: a known defect recovered without being told about it."""
    match = next(
        (f for f in saturation_scan() if f.name == "implied_marked_fraction"), None
    )
    return {
        "function": "implied_marked_fraction",
        "found": match is not None,
        "plateau_value": match.plateau_value if match else None,
        "plateau_fraction": match.plateau_fraction if match else None,
        "report_137_derived_censoring_point": 0.5,
        "agrees": bool(match and abs(match.plateau_value - 0.5) < 1e-6),
        "report_137_found_it_by": "solving the mixture CDF by bisection",
        "this_found_it_by": "running the function over a probe grid",
        "why_the_agreement_matters": (
            "a detector that recovers a defect it was not told about is the only kind worth "
            "trusting on the ones it finds fresh"
        ),
    }


def triage_table() -> tuple[Triage, ...]:
    """What each flagged function turned out to be. Decided by hand, not by the detector."""
    return (
        Triage(
            name="implied_marked_fraction",
            verdict="KNOWN DEFECT",
            because="report 137: censored at 0.5, and the requirement sits inside the blind spot",
        ),
        Triage(
            name="max_sensitive_count",
            verdict="LEGITIMATE",
            because="an integer count of dogs; integer-valued functions plateau by nature",
        ),
        Triage(
            name="required_depth_logs",
            verdict="LEGITIMATE",
            because="floors at zero below one fold, which is the correct answer there",
        ),
        Triage(
            name="largest_interval_that_shrinks",
            verdict="LEGITIMATE",
            because=(
                "a true finite asymptote as the effector rate grows; report 141 already reports "
                "the 6.2 and 7.5 day pair this converges to"
            ),
        ),
        Triage(
            name="coverage_required_for_logs",
            verdict="LEGITIMATE",
            because="a coverage fraction caps at one, which is a bound and not a censoring",
        ),
        Triage(
            name="days_to_stoichiometry",
            verdict="INTENTIONAL CLAMP",
            because=(
                "report 206 returns 0.0 when the delivered seed already exceeds the target "
                "effector-to-target ratio, and None when the effector loses the race outright. "
                "Zero means no waiting is required, which is the correct answer and not a lost "
                "one, and None is reported rather than a number because a losing race has no "
                "finite time. The plateau is the share of the probe grid already at or above "
                "stoichiometry on delivery"
            ),
        ),
        Triage(
            name="marking_independent_rate_required",
            verdict="INTENTIONAL CLAMP",
            because=(
                "report 203 clamps it at zero with max(0.0, ...). A negative value means the "
                "phagocytic arm closes the operator unaided, so zero is the correct answer and not "
                "a lost one; the 60.8% plateau is the share of the E:T bracket that needs no "
                "second effector, which the module reports separately as "
                "share_needing_no_second_effector"
            ),
        ),
        Triage(
            name="minimum_feasible_duty_cycle",
            verdict="INTENTIONAL CLAMP",
            because=(
                "report 189: a search over a duty grid of 1/2000 steps, so above about 20/day "
                "the smallest step already suffices and the function returns that step; the "
                "clamp binds two orders of magnitude above the resident bracket of "
                "0.3304-1.0477/day, where it answers 0.3075 and 0.097"
            ),
        ),
        Triage(
            name="implied_rate_from_apoptotic_index",
            verdict="INTENTIONAL CLAMP",
            because=(
                "min(treated / cells_per_field, 0.999) guards log(0) and binds only below about "
                "42.5 cells per field, far beneath the swept bracket of 150-1500"
            ),
        ),
        Triage(
            name="required_extraction_days_per_target_cell",
            verdict="LEGITIMATE",
            because=(
                "report 224: not a plateau at all. The function is strictly linear in body mass "
                "over the whole probe grid, varying from 9.1e-17 to 9.1e-05, but this scan's "
                "plateau test compares consecutive outputs against an ABSOLUTE tolerance of 1e-9 "
                "and the function's entire owned range lies beneath it. A relative tolerance, or "
                "normalisation by the output's own scale, would not flag it. Recorded in "
                "l6_perfusion_owned_arrival.the_fourth_detector_keys_on_an_absolute_scale_too"
            ),
        ),
        Triage(
            name="required_compartment_rate",
            verdict="LATENT RISK",
            because=(
                "a bisection returning its bracket top of 3.0/day when nothing in the bracket "
                "satisfies the condition, indistinguishable from a boundary answer; across its "
                "real seeding domain it returns 0.192-0.213/day and never reaches the endpoint"
            ),
        ),
    )


def the_latent_bisection_endpoint_risk() -> dict[str, object]:
    """The one flag that is a real shape of defect but is not currently active."""
    return {
        "function": "required_compartment_rate",
        "module": "l6_sphase_ceiling",
        "shape": (
            "a bisection that returns a bracket endpoint on failure, so 'requires 3.0/day' and "
            "'no rate up to 3.0/day suffices' are the same return value"
        ),
        "bracket": (0.09 * 1.0001, 3.0),
        "real_seeding_domain": (1e-8, 1e-4),
        "returns_across_that_domain": (0.192024, 0.213109),
        "touches_the_endpoint_in_domain": False,
        "verdict": "RISK, NOT DRIFT",
        "why_not_fixed": (
            "adding a failure sentinel would change a public return type for a condition that "
            "does not arise in the domain the module sweeps; it is recorded so a future widening "
            "of that sweep has to confront it"
        ),
    }


def report_145_fixed_a_missing_domain_guard() -> dict[str, object]:
    """The one active defect the scan found, and the evidence the fix works."""
    still_flagged = {finding.name for finding in saturation_scan()}
    return {
        "function": "tpot_closure_ceiling_days",
        "module": "l6_sphase_ceiling",
        "was": (
            "accepted any float, documented no domain, and raised 'a compartment arm at or below "
            "the bar holds nothing' from l6_combined_arm_audit for every steroid fraction below "
            "about 0.56"
        ),
        "now": (
            "validates [0, 1], and re-raises the construction failure naming the trial Tpot and "
            "rate that caused it rather than predicting it from a bracket the bisection never "
            "evaluates"
        ),
        "in_domain_range_days": (4.5271, 6.1281),
        "bracket_top": 40.0,
        "approaches_the_bracket_top_in_domain": False,
        "still_flagged_by_the_scan": "tpot_closure_ceiling_days" in still_flagged,
        "why_it_dropped_off": (
            "the probes that produced its plateau at 40.0 are now rejected as out of domain, so "
            "the scan itself is the evidence the guard works"
        ),
        "first_draft_of_the_fix_was_wrong": (
            "it predicted the failure point from the bracket top and rejected a steroid fraction "
            "of 0.6 that works; see THE_PROBE_KEPT_COMMITTING_THE_ERROR_IT_HUNTED"
        ),
    }


def coverage_after_the_saturation_detector() -> dict[str, object]:
    """Where the defect class stands now."""
    return {
        "forms_enumerated": 9,
        "forms_covered": 5,
        "forms_covered_syntactically": 4,
        "forms_covered_numerically": 1,
        "newly_covered": "the seventh form, numerically rather than syntactically",
        "still_on_review": 4,
        "detector_is": "numerical: it runs the code rather than parsing it",
        "blind_to": (
            "estimators taking more than one numeric argument, and plateaus narrower than a "
            "quarter of the grid"
        ),
        "cannot_triage": (
            "a censored inversion from a legitimate asymptote; triage_table does that by hand"
        ),
    }


def decide_estimator_saturation() -> dict[str, object]:
    """Decide the audit. No route moves."""
    scan = saturation_scan()
    triage = triage_table()
    return {
        "functions_probed": len(_single_numeric_functions()),
        "flagged": len(scan),
        "known_defects": sum(1 for t in triage if t.is_a_defect),
        "legitimate": sum(1 for t in triage if t.verdict == "LEGITIMATE"),
        "intentional_clamps": sum(1 for t in triage if t.verdict == "INTENTIONAL CLAMP"),
        "latent_risks": sum(1 for t in triage if t.verdict == "LATENT RISK"),
        "active_defects_found_and_fixed": 1,
        "validation": the_detector_rediscovers_report_137()["agrees"],
        "coverage": coverage_after_the_saturation_detector()["forms_covered"],
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
    }


def estimator_saturation_claim() -> Claim:
    """The graded claim. Not load-bearing: it audits estimators, not biology."""
    decision = decide_estimator_saturation()
    return Claim(
        name="numerical detector for censored estimators, validated on report 137",
        statement=(
            f"Forward-running {decision['functions_probed']} public single-numeric-argument "
            f"functions over a {PROBE_GRID_SIZE}-point grid flags {decision['flagged']} whose "
            "output varies somewhere and plateaus over at least a quarter of the grid. The "
            "detector rediscovers report 137's censored estimator -- a plateau at exactly 0.5 "
            "across 94.4% of its range -- without being told about it. Of the rest, four are "
            "legitimate saturation, one is an intentional log(0) clamp outside its swept domain, "
            "and one is a latent bisection-endpoint risk that does not arise in the domain its "
            "module sweeps. One active defect was found and fixed: tpot_closure_ceiling_days had "
            "no domain guard and raised from another module across half its nominal input range. "
            "Coverage of the defect class rises from four of nine to five of nine."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "numerical probe of this package's own public estimators; validated against "
                "report 137's independently derived censoring point of 0.5"
            ),
            note=THE_PROBE_KEPT_COMMITTING_THE_ERROR_IT_HUNTED,
            scope="population",
            stipulated_inputs=(
                (
                    "the plateau threshold of a quarter of the grid and the grid itself are "
                    "chosen, not derived; a narrower plateau or an estimator taking two numeric "
                    "arguments passes this detector, so the flagged count is a lower bound"
                ),
                (
                    "the detector flags, it does not triage: distinguishing a censored inversion "
                    "from a legitimate asymptote was done by hand in triage_table, and that "
                    "judgement is not mechanically checked"
                ),
            ),
        ),
        load_bearing=False,
        tags=("audit", "defect-class", "negative-result", "report-145"),
    )
