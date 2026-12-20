"""Report 193. The non-focal field exists, and the dose budget was never the constraint.

Report 192 refused L6 for a reason it called structural: the only marking node that reaches the
required fraction is radiation, radiation's reach is a field, and a field is focal, while canine
neurolymphomatosis is characteristically not
(``FIELD_ENCLOSABLE_CANINE_REPORTS = 1`` of four reports). That refusal is wrong twice over, and
this module withdraws it.

**A non-focal field exists, and this platform already held the canine evidence.** Total-body
irradiation is a field that encloses the whole peripheral nervous system by construction.
:mod:`canine_onc.escape.l6_marking_completeness` already owns the canine dose constants, and
:mod:`canine_onc.escape.l6_mobilisation_arm` already owns the graft that makes the dose
survivable. Neither module's numbers are re-derived here; both are imported.

**The budget constant was an engraftment threshold read as a tolerance ceiling.** The disseminated
stratum of :func:`~canine_onc.escape.l6_marking_completeness.marking_strata` is given a dose budget
of ``CANINE_TBI_BARELY_LETHAL_GY = 4.5``, sourced to PMID 10360586. In that paper 450 cGy is the
dose at which *almost 60% of DLA-identical marrow grafts failed* -- the failure mode is host-
versus-graft rejection, not host death, and the authors call 450 cGy "a relatively nontoxic but
otherwise suboptimal dose". The same abstract states that "to accomplish a comparable rate of
engraftment in the absence of anti-TCRalphabeta antibody, 920 cGy TBI were needed". The platform
took the dose below which a graft is *rejected* and used it as the dose above which a dog *dies*.

This is a defect of a class report 190 named but did not generalise. Report 190 found a quantity
enforced in the wrong **unit** class (an optical fluence policing an acoustic arm). This is a
quantity enforced in the wrong **endpoint** class: graft rejection standing in for host lethality.
Neither the dimensional kind detector (:mod:`canine_onc.escape.kind_agreement_audit`) nor the
bound-enforcement census can see it, because 4.5 Gy and 9.2 Gy are both doses, in the same unit,
of the same dimension, differing only in what event they are the dose *for*.

**With haematopoietic rescue the measured canine budget is 9.2 Gy, and 10 Gy was survived.**
PMID 16105977 gave nine dogs 920 cGy TBI followed by AMD3100-mobilised autologous (4) or
DLA-identical allogeneic (5) peripheral-blood mononuclear cells: neutrophil recovery at a median
of 9 and 8 days, platelets at 25 and 26 days, normal marrow function at one year, and 97-100%
donor chimerism at a median of 53 weeks. PMID 9039935 conditioned dogs with 10 Gy -- "a uniformly
lethal dose in dogs" without rescue -- and with marrow six of nine became persistent chimeras,
two of them surviving to donor lymphocyte transfusions at 2 and 4.5 years. So the rescue arm is
not a marking node at all. It contributes no marked cells. It raises the dose budget of the node
that does, which is a term the programme's arithmetic has no slot for, exactly as report 121
observed of the mobiliser that changes a transport coefficient instead of a kill rate.

**And correcting it does not move the route.** That is the finding, and it is negative. Carrying
the budget from 4.5 Gy to 9.2 Gy takes the disseminated stratum from 2 marking fractions to 4, and
the per-fraction marking probability the eradication criterion demands falls from 0.99998 to
0.99553 -- a relief of 0.004. The criterion
``(1 - p)**n * burden < 1`` inverts to ``p = 1 - burden ** (-1/n)``, which approaches 1 so fast in
``n`` that doubling a two-fraction course is worth almost nothing. Even composing report 191's
rescoping of the burden to the compartment with report 192's two-node composition, exactly one
corner of the grid closes, and it sits at the favourable end of *every* axis at once: the 10 Gy
budget, five fractions, a seeding share of 1e-6 at the bottom of the declared range, the widest
flow-cytometry overlap, and independence between nodes. Report 120's least-accessible rule puts
the binding corner at the other end of all five.

So the obstruction is neither the focality report 192 blamed nor the dose budget this module
corrects. It is the per-fraction marking probability itself, which must approach unity because a
compartment of 1e6 to 1e9 cells cannot be emptied by a handful of exposures at any smaller value.
:func:`additional_nodes_required` prices what that would take in the currency the platform has:
about ten further nodes of the measured ultrasound node's strength, which is not a programme.

Credit
------
Dose constants and the two-stratum geometry are imported from
:mod:`canine_onc.escape.l6_marking_completeness` (report 134, withdrawn in part by report 137).
The graft evidence is imported from :mod:`canine_onc.escape.l6_mobilisation_arm` (report 121). The
per-fraction eradication criterion is
:func:`canine_onc.escape.l6_target_marking_term.required_per_fraction_marking_probability`. The
node composition is :func:`canine_onc.escape.l6_marking_composition.composed_marked_fraction`
(report 192). The marked-fraction floors are report 137's
:func:`canine_onc.escape.l6_marking_identifiability.overlap_raises_the_floor`. The measured
ultrasound node is report 190's. Nothing in this module re-derives any of them.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_marking_completeness import (
    CANINE_TBI_BARELY_LETHAL_GY,
    CANINE_TBI_CONDITIONING_GY,
    CANINE_TBI_GRAFT_FAILURE_COHORT,
    CANINE_TBI_UNIFORMLY_LETHAL_GY,
)
from canine_onc.escape.l6_marking_composition import composed_marked_fraction
from canine_onc.escape.l6_marking_identifiability import overlap_raises_the_floor
from canine_onc.escape.l6_measured_marking_fraction import decide_measured_marking_fraction
from canine_onc.escape.l6_target_marking_term import (
    MAX_TOLERATED_CANINE_FRACTION_GY,
    required_per_fraction_marking_probability,
)
from canine_onc.escape.reversible_antigen_loss import FLUX_SWEEP_RANGES
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BARELY_LETHAL_GRAFT_FAILURE_FRACTION",
    "RESCUED_TBI_DOSE_CGY",
    "RESCUE_ALLOGENEIC_DOGS",
    "RESCUE_AUTOLOGOUS_DOGS",
    "RESCUE_CHIMERISM_FRACTION",
    "RESCUE_FOLLOW_UP_WEEKS",
    "RESCUE_NEUTROPHIL_RECOVERY_DAYS",
    "RESCUE_PLATELET_RECOVERY_DAYS",
    "SEEDING_SHARE_GRID",
    "RescuedBudget",
    "additional_nodes_required",
    "available_per_fraction",
    "decide_nonfocal_field",
    "endpoint_class_of_the_barely_lethal_dose",
    "nonfocal_closure_grid",
    "nonfocal_field_claim",
    "required_at_compartment_burden",
    "rescued_field_budget",
    "sweep_nonfocal_corners",
    "the_budget_is_not_the_binding_constraint",
    "what_the_nonfocal_field_does_not_establish",
]


# --------------------------------------------------------------------------------------
# The graft that makes the field survivable. PMID 16105977, canine, in species, measured.
# --------------------------------------------------------------------------------------

#: Total-body dose given before the mobilised graft, in cGy. PMID 16105977. Agrees with
#: ``CANINE_TBI_CONDITIONING_GY`` imported above, which is the same dose in Gy from PMID 10360586.
RESCUED_TBI_DOSE_CGY: float = 920.0

#: Dogs given autologous and DLA-identical allogeneic AMD3100-mobilised PBMCs after that dose.
#: PMID 16105977.
RESCUE_AUTOLOGOUS_DOGS: int = 4
RESCUE_ALLOGENEIC_DOGS: int = 5

#: Median days to neutrophils above 0.5e9/L (autologous, allogeneic). PMID 16105977.
RESCUE_NEUTROPHIL_RECOVERY_DAYS: tuple[float, float] = (9.0, 8.0)

#: Median days to platelets above 20e9/L (autologous, allogeneic). PMID 16105977.
RESCUE_PLATELET_RECOVERY_DAYS: tuple[float, float] = (25.0, 26.0)

#: Blood donor chimerism in the allogeneic recipients at last follow-up. PMID 16105977.
RESCUE_CHIMERISM_FRACTION: tuple[float, float] = (0.97, 1.00)

#: Follow-up range in weeks over which marrow function stayed normal. PMID 16105977.
RESCUE_FOLLOW_UP_WEEKS: tuple[float, float] = (33.0, 61.0)

#: Share of DLA-identical marrow grafts that FAILED at 450 cGy: "almost 60%". PMID 10360586.
#: This is the event the 4.5 Gy constant actually measures -- graft rejection, not host death.
BARELY_LETHAL_GRAFT_FAILURE_FRACTION: float = 0.60

#: Seeding shares at which the compartment burden is evaluated. The two compartment shares are
#: IMPORTED from the platform's declared range rather than retyped, so this module owns no copy
#: of them; report 191 established that range as the scope of the sanctuary burden. The leading
#: 1.0 is the whole animal, carried only to reproduce the uncorrected number.
_DECLARED_SHARE_RANGE: tuple[float, float] = (
    float(FLUX_SWEEP_RANGES["cns_seeding_fraction"][1]),
    float(FLUX_SWEEP_RANGES["cns_seeding_fraction"][0]),
)
SEEDING_SHARE_GRID: tuple[float, ...] = (1.0,) + _DECLARED_SHARE_RANGE


@dataclass(frozen=True)
class RescuedBudget:
    """A total-body dose budget, its endpoint, and the marking fractions it buys."""

    name: str
    dose_gy: float
    endpoint: str
    requires_graft: bool
    source: str

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.endpoint.strip() or not self.source.strip():
            raise ValueError("a budget needs a name, an endpoint and a source")
        if self.dose_gy <= 0:
            raise ValueError("a budget needs a positive dose")

    @property
    def fractions_available(self) -> int:
        """Fractions of the imported marking fraction size the budget allows, rounded down."""
        return int(self.dose_gy // MAX_TOLERATED_CANINE_FRACTION_GY)


def rescued_field_budget() -> tuple[RescuedBudget, ...]:
    """The three canine total-body doses the platform holds, by what each one measures."""
    return (
        RescuedBudget(
            name="barely lethal, no graft",
            dose_gy=CANINE_TBI_BARELY_LETHAL_GY,
            endpoint=(
                f"{BARELY_LETHAL_GRAFT_FAILURE_FRACTION:.0%} of DLA-identical marrow grafts "
                f"REJECTED in {CANINE_TBI_GRAFT_FAILURE_COHORT} dogs; the authors call the dose "
                "relatively nontoxic"
            ),
            requires_graft=False,
            source="PMID 10360586",
        ),
        RescuedBudget(
            name="conditioning dose with mobilised graft",
            dose_gy=CANINE_TBI_CONDITIONING_GY,
            endpoint=(
                "sustained engraftment; neutrophils at a median of "
                f"{RESCUE_NEUTROPHIL_RECOVERY_DAYS[1]:.0f}-"
                f"{RESCUE_NEUTROPHIL_RECOVERY_DAYS[0]:.0f} d, normal marrow function at 1 year, "
                f"{RESCUE_CHIMERISM_FRACTION[0]:.0%}-{RESCUE_CHIMERISM_FRACTION[1]:.0%} donor "
                f"chimerism to {RESCUE_FOLLOW_UP_WEEKS[1]:.0f} weeks in "
                f"{RESCUE_AUTOLOGOUS_DOGS + RESCUE_ALLOGENEIC_DOGS} dogs"
            ),
            requires_graft=True,
            source="PMID 16105977; PMID 10360586",
        ),
        RescuedBudget(
            name="uniformly lethal without rescue, survived with marrow",
            dose_gy=CANINE_TBI_UNIFORMLY_LETHAL_GY,
            endpoint=(
                "lethal without a graft; with marrow, 6 of 9 dogs became persistent chimeras and "
                "two survived to donor lymphocyte transfusion at 2 and 4.5 years"
            ),
            requires_graft=True,
            source="PMID 9039935",
        ),
    )


def endpoint_class_of_the_barely_lethal_dose() -> dict[str, object]:
    """The defect: a graft-rejection threshold used as a host-tolerance ceiling."""
    budgets = rescued_field_budget()
    return {
        "constant": "CANINE_TBI_BARELY_LETHAL_GY",
        "value_gy": CANINE_TBI_BARELY_LETHAL_GY,
        "used_as": "the ceiling on any field approaching whole body",
        "actually_measures": "the dose below which an allogeneic marrow graft is rejected",
        "failing_party": "the graft, not the dog",
        "paper_calls_it": "a relatively nontoxic but otherwise suboptimal dose",
        "corrected_value_gy": CANINE_TBI_CONDITIONING_GY,
        "corrected_endpoint": budgets[1].endpoint,
        "fractions_before": budgets[0].fractions_available,
        "fractions_after": budgets[1].fractions_available,
        "defect_class": "endpoint class",
        "sibling": (
            "report 190's unit class: an optical fluence enforced on an acoustic arm. Here both "
            "numbers are doses in Gy of the same dimension; only the event they are the dose for "
            "differs, so no dimensional detector can see it"
        ),
        "detectors_that_cannot_see_it": (
            "kind_agreement_audit (dimensional only)",
            "bound_enforcement_audit (counts whether a bound is enforced, not against what)",
            "defect_class_audit (ownership and drift, not semantics)",
        ),
        "in_species": True,
    }


def required_at_compartment_burden(seeding_share: float, fractions: int) -> float:
    """Per-fraction marking probability demanded at a compartment burden and fraction count.

    Reuses the platform's eradication criterion unchanged; only the burden is rescoped, exactly
    as report 191 rescoped the clearance requirement.
    """
    if not 0.0 < seeding_share <= 1.0:
        raise ValueError("a seeding share lies in (0, 1]")
    burden = LETHAL_BURDEN_SWEEP[1] * seeding_share
    if burden <= 1.0:
        raise ValueError("a compartment of one cell or fewer makes the question vacuous")
    return required_per_fraction_marking_probability(fractions=fractions, burden=burden)


def available_per_fraction(marked_spread: float) -> tuple[float, float, float]:
    """``(radiation alone, worst correlation, independent)`` marked fraction for one fraction."""
    rows = {float(r["marked_spread"]): float(r["implied_fraction"]) for r in overlap_raises_the_floor()["rows"]}  # type: ignore[index,union-attr]
    if marked_spread not in rows:
        raise ValueError(f"report 137 reports no floor at a spread of {marked_spread}")
    radiation = rows[marked_spread]
    ultrasound = float(decide_measured_marking_fraction()["highest_without_a_transfection"])
    worst, independent = composed_marked_fraction(radiation, ultrasound)
    return (radiation, worst, independent)


def nonfocal_closure_grid() -> tuple[dict[str, object], ...]:
    """Every corner of budget x seeding share x overlap x correlation, with its ratio."""
    out: list[dict[str, object]] = []
    for budget in rescued_field_budget():
        for share in SEEDING_SHARE_GRID:
            needed = required_at_compartment_burden(share, budget.fractions_available)
            for spread in (1.0, 1.8, 3.5):
                radiation, worst, independent = available_per_fraction(spread)
                out.append(
                    {
                        "budget": budget.name,
                        "dose_gy": budget.dose_gy,
                        "fractions": budget.fractions_available,
                        "seeding_share": share,
                        "marked_spread": spread,
                        "required_per_fraction": round(needed, 4),
                        "radiation_alone": round(radiation, 4),
                        "worst_correlation": round(worst, 4),
                        "independent": round(independent, 4),
                        "ratio_at_worst_correlation": round(worst / needed, 3),
                        "ratio_at_independence": round(independent / needed, 3),
                        "closes_at_independence": independent >= needed,
                        "closes_at_worst_correlation": worst >= needed,
                    }
                )
    return tuple(out)


def the_budget_is_not_the_binding_constraint() -> dict[str, object]:
    """Why carrying 4.5 Gy to 9.2 Gy buys almost nothing."""
    before = rescued_field_budget()[0].fractions_available
    after = rescued_field_budget()[1].fractions_available
    whole = {n: required_at_compartment_burden(1.0, n) for n in (before, after)}
    closing = [row for row in nonfocal_closure_grid() if row["closes_at_independence"]]
    return {
        "criterion": "(1 - p)**n * burden < 1, inverted to p = 1 - burden ** (-1 / n)",
        "fractions_before": before,
        "fractions_after": after,
        "required_before": round(whole[before], 5),
        "required_after": round(whole[after], 5),
        "relief_bought_by_doubling_the_course": round(whole[before] - whole[after], 5),
        "why": (
            "the inverse of a large logarithm divided by a small integer is still a large "
            "logarithm, so p sits against 1 until n grows by an order of magnitude, which no "
            "canine total-body budget supplies at a 2 Gy fraction size"
        ),
        "corners_that_close": len(closing),
        "corners_total": len(nonfocal_closure_grid()),
        "the_one_that_closes": closing[0] if closing else None,
        "every_axis_at_its_favourable_end": bool(closing) and all(
            row["seeding_share"] == min(SEEDING_SHARE_GRID)
            and row["marked_spread"] == 3.5
            and row["dose_gy"] == CANINE_TBI_UNIFORMLY_LETHAL_GY
            and not row["closes_at_worst_correlation"]
            for row in closing
        ),
        "report_120_puts_the_binding_corner_at": (
            "the largest seeding share, the cleanest separation, the smallest budget and worst "
            "correlation -- the opposite end of all four"
        ),
    }


def additional_nodes_required(
    seeding_share: float = 1e-3, *, fractions: int | None = None, marked_spread: float = 1.0
) -> dict[str, object]:
    """How many further nodes of the measured ultrasound node's strength would be needed."""
    if fractions is None:
        fractions = rescued_field_budget()[1].fractions_available
    needed = required_at_compartment_burden(seeding_share, fractions)
    radiation, _worst, independent = available_per_fraction(marked_spread)
    ultrasound = float(decide_measured_marking_fraction()["highest_without_a_transfection"])
    residue_now = 1.0 - independent
    residue_target = 1.0 - needed
    if residue_now <= residue_target:
        extra = 0.0
    else:
        extra = math.log(residue_target / residue_now) / math.log(1.0 - ultrasound)
    return {
        "seeding_share": seeding_share,
        "fractions": fractions,
        "required_per_fraction": round(needed, 4),
        "two_node_per_fraction": round(independent, 4),
        "per_fraction_residue_now": round(residue_now, 5),
        "per_fraction_residue_tolerable": round(residue_target, 5),
        "residue_fold_too_large": round(residue_now / residue_target, 2),
        "node_strength_assumed": ultrasound,
        "extra_nodes_required": math.ceil(extra),
        "extra_nodes_exact": round(extra, 2),
        "radiation_floor_used": radiation,
        "is_a_programme": False,
        "why_not": (
            "the platform has priced four marking nodes in eighty-three reports and two of them "
            "deliver to this compartment; ten more at the measured strength is not a shortfall "
            "that further composition closes"
        ),
    }


def sweep_nonfocal_corners() -> tuple[RobustnessResult, ...]:
    """Monte Carlo over the seeding share at each budget, overlap and correlation."""
    results: list[RobustnessResult] = []
    low, high = min(SEEDING_SHARE_GRID[1:]), max(SEEDING_SHARE_GRID[1:])
    for budget in rescued_field_budget()[1:]:
        fractions = budget.fractions_available
        for spread in (1.0, 3.5):
            _radiation, worst, independent = available_per_fraction(spread)
            for label, have in (("worst_correlation", worst), ("independent", independent)):
                name = (
                    f"{budget.dose_gy:.1f}gy_{fractions}fx__spread_"
                    f"{str(spread).replace('.', '_')}__{label}"
                )
                results.append(
                    sweep(
                        name,
                        low,
                        high,
                        lambda share, _n=fractions, _have=have: (
                            _have >= required_at_compartment_burden(share, _n)
                        ),
                    )
                )
    return tuple(results)


def decide_nonfocal_field() -> dict[str, object]:
    """The verdict: report 192's structural refusal is withdrawn, the route does not move."""
    endpoint = endpoint_class_of_the_barely_lethal_dose()
    budget = the_budget_is_not_the_binding_constraint()
    nodes = additional_nodes_required()
    sweeps = sweep_nonfocal_corners()
    binding = min(
        (row for row in nonfocal_closure_grid() if row["dose_gy"] == CANINE_TBI_CONDITIONING_GY),
        key=lambda row: float(row["ratio_at_worst_correlation"]),  # type: ignore[arg-type]
    )
    return {
        "report_192_said": (
            "radiation reach is a field and a field is focal, so the sufficient marking node "
            "cannot reach disseminated disease"
        ),
        "that_is_withdrawn": True,
        "why": (
            "total-body irradiation is a field that encloses the peripheral nervous system by "
            "construction, and this platform already held nine dogs given 920 cGy with a "
            "mobilised graft who recovered counts and kept normal marrow function for a year"
        ),
        "defect_found": endpoint["defect_class"],
        "fractions_before": endpoint["fractions_before"],
        "fractions_after": endpoint["fractions_after"],
        "relief_bought": budget["relief_bought_by_doubling_the_course"],
        "corners_that_close": budget["corners_that_close"],
        "corners_total": budget["corners_total"],
        "every_closing_corner_is_favourable_on_every_axis": budget[
            "every_axis_at_its_favourable_end"
        ],
        "binding_corner": binding["budget"],
        "binding_ratio": binding["ratio_at_worst_correlation"],
        "extra_nodes_required": nodes["extra_nodes_required"],
        "sweep_verdicts": {res.parameter: res.verdict.name for res in sweeps},
        "unanimous_in_the_closing_direction": all(res.closed_fraction == 1.0 for res in sweeps),
        "route_moved": False,
        "status": "BUDGET CORRECTED, OBSTRUCTION RELOCATED, ROUTE STILL OPEN",
        "the_obstruction_now": (
            "the per-fraction marking probability itself, which the eradication criterion drives "
            "to unity for any compartment burden the platform declares"
        ),
        "what_would_settle_it": (
            "one flow-cytometry readout of per-cent surface-calreticulin-positive canine lymphoma "
            "cells after a 2 Gy fraction. Every study in hand reports median fluorescence "
            "intensity, which is why report 137's estimator is censored at 0.5 and why the floor "
            "is a floor. A per-cent positive above 0.975 closes the disseminated stratum at four "
            "fractions and a seeding share of 1e-3; below 0.94 it is refuted at five"
        ),
    }


def what_the_nonfocal_field_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before the claim."""
    return (
        (
            "The nine dogs of PMID 16105977 were healthy transplant models, not lymphoma-bearing "
            "animals. Marrow reserve, prior cytotoxic exposure and tumour burden all differ in "
            "the patient this arm would treat, and none of them is priced here."
        ),
        (
            "Autologous rescue in a dog with lymphoma risks reinfusing disease with the graft. "
            "Four of the nine dogs were autologous and five allogeneic DLA-identical; only the "
            "allogeneic arm is clean on that point, and it requires a littermate donor."
        ),
        (
            "The 2 Gy fraction size is imported from canine BRAIN tolerance "
            "(MAX_TOLERATED_CANINE_FRACTION_GY, PMID 8532974). With marrow rescue the limiting "
            "organ of a total-body course is lung, not brain, and no canine total-body "
            "fractionation schedule at 2 Gy is cited here. The fraction count is therefore a "
            "budget division, not a delivered schedule."
        ),
        (
            "Shrinking the fraction size would buy more fractions arithmetically and is not done, "
            "because a smaller dose per fraction delivers less surface calreticulin per fraction "
            "and the criterion would be gamed rather than met."
        ),
        (
            "The radiation node's marked fraction is still a FLOOR inverted from a median "
            "fluorescence shift in four human carcinoma lines (PMID 31807524), censored at 0.5 by "
            "report 137's estimator. No study in hand reports per-cent positive, in any species."
        ),
        (
            "Independence between the radiation and ultrasound nodes is independence of pathways, "
            "not of cells. The worst-correlation column is the honest one and it closes nothing."
        ),
        (
            "Graft-versus-host disease is not priced. PMID 9039935 records that dogs transfused "
            "with donor lymphocytes on days 1-2 or 21-22 developed GVHD and died."
        ),
        (
            "Total-body irradiation is immunosuppressive, and every closed L6 route in this "
            "programme that depends on a resident effector population would need re-pricing "
            "against a conditioned animal. That coupling is not computed."
        ),
        (
            "CANINE_TBI_BARELY_LETHAL_GY is left as written in l6_marking_completeness, whose "
            "docstring declares it an audit trail. This module corrects the reading, not the "
            "file, in the manner of reports 129, 161 and 190."
        ),
    )


def nonfocal_field_claim() -> Claim:
    """The claim, graded on what the canine transplant data support and no further."""
    decision = decide_nonfocal_field()
    return Claim(
        name="L6 non-focal marking field with haematopoietic rescue",
        statement=(
            "A field enclosing disseminated canine peripheral-nerve lymphoma exists: total-body "
            f"irradiation at {CANINE_TBI_CONDITIONING_GY} Gy, survived with normal marrow "
            f"function for a year by {RESCUE_AUTOLOGOUS_DOGS + RESCUE_ALLOGENEIC_DOGS} dogs given "
            "a mobilised graft (PMID 16105977). Report 192's refusal of the route on field "
            "focality is therefore withdrawn, and the 4.5 Gy budget it relied on is a "
            "graft-rejection threshold, not a tolerance ceiling (PMID 10360586). Correcting it "
            f"carries the disseminated stratum from {decision['fractions_before']} marking "
            f"fractions to {decision['fractions_after']} and relieves the required per-fraction "
            f"marking probability by {decision['relief_bought']}, which does not move the route: "
            f"{decision['corners_that_close']} of {decision['corners_total']} corners close, that "
            "one at the favourable end of every axis, and the binding corner sits at a ratio of "
            f"{decision['binding_ratio']}. The obstruction is the per-fraction marking "
            "probability, not the dose budget and not field geometry."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 16105977; PMID 10360586; PMID 9039935; PMID 31807524; PMID 34589605",
            note=(
                "The dose and survival are canine and in species. The marked fraction is "
                "transferred from human carcinoma lines and human/murine cell lines, and is a "
                "floor from a median shift rather than a per-cent positive."
            ),
            transfer_direction="human carcinoma and cell-line marking fractions -> canine lymphoma",
            scope="stratum",
            scope_fraction=0.75,
            scope_basis=(
                "three of the four canine neurolymphomatosis reports l6_site_resolution owns are "
                "not enclosable by a focal field and fall in the disseminated stratum this "
                "module prices"
            ),
            transferred_value=available_per_fraction(1.0)[2],
            transferred_from="l6_marking_identifiability floor; l6_measured_marking_fraction",
            stipulated_inputs=(
                "2 Gy fraction size imported from canine brain tolerance",
                "independence of pathways reported alongside worst correlation",
                "healthy transplant dogs standing for lymphoma-bearing dogs",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-193", "non-focal-field", "negative-result", "endpoint-class"),
    )
