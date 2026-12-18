"""L10 audited: the metabolic route is one product, and its model has no glutamine term.

L10 sits at PARTIAL on a thin margin -- at the assumed dependency fraction 0.60 and
worst-case plasticity 0.99 the plasticity floor is 0.08946/day, which clears the raw
0.090/day bar by only **0.6%** and misses the guard-discounted 0.081818/day bar by
**9.3%** (0.007642/day). Both figures matter: the first is why the route looks all but
closed, the second is the shortfall an arm must actually cover. Reports 057 and 065 established that a verdict decided
by a point value of an unmeasured scalar deserves a joint sweep, not a slice. This
module applies that to L10 and finds three things, the third of them structural.

**1. Both rates cancel; L10 is a one-parameter route.** The closure test is
``plasticity_floor < bar/(1+G)`` with ``g0`` set equal to the bar, so

    g0*(1 - p*(1 - phi)) < g0/(1 + G)   <=>   p*(1 - phi) > G/(1 + G)

``g0`` and the bar both drop out. L10 does not depend on the growth rate, the bar, or
the two parameters separately -- only on the **product** ``p*(1 - phi)``, which must
exceed ``G/(1+G) = 1/11 = 0.090909``. This is the same collapse found in L4 (depth
``L`` cancels in ``k = g*(1 - T_b/T_t)``) and L3 (``floor = 1 + (c-1)*p``). The live
sweep varies ``phi`` with ``p`` frozen at 0.60, which is half of the only quantity
that matters.

**2. Each parameter carries a necessary condition the other cannot rescue.** Because
``p <= 1``, closure requires ``phi < 1 - G/(1+G) = 0.9091`` *whatever* the dependency
fraction. The sweep's upper endpoint, 0.99, lies above that ceiling, so the
PARAMETER_SENSITIVE verdict is produced by a corner no value of ``p`` can save --
the verdict is correct, and it is not evidence about ``p``. Symmetrically, closure
requires ``p > 0.0909`` even at zero plasticity.

**3. The co-inhibition requirement is modest, and unpriced.** With the glutaminase
arm the composite becomes ``p*(1 - phi*(1 - s)) > G/(1+G)``. At the assumed
``(p, phi) = (0.60, 0.99)`` the arm needs only ``s > 0.1429`` -- a 14.3% suppression
of compensatory flux covers that whole 0.007642/day shortfall. The reason L10 is not closed is therefore
**not** that the requirement is demanding. It is that ``s`` has no rate anywhere in
this repository: CB-839 in canine large-cell alimentary lymphoma lines is recorded
as "dose-dependent growth suppression, G0/G1 arrest and apoptosis" (PMID 40988645),
which is qualitatively far more than 14.3% and quantitatively nothing.

**CORRECTED in report 096's successor, report 097: "quantitatively nothing" was an
under-reading of this module's own citation.** PMID 40988645 section 3.2 reports three
canine IC50 values -- CLC 2.5e-1 uM, Ema > 10 uM, Nody-1 3.0e-2 uM. The conclusion
nevertheless stands, for two reasons the correction makes sharper rather than weaker.
An IC50 is a CONCENTRATION and ``s`` is a FRACTION, so the numbers still do not supply
``s``; and Ema is refractory (IC50 above the highest concentration tested, no significant
cycle or apoptosis change at 1 uM), so the worst corner of the conjunction is now MEASURED
and does not respond. See ``l10_cb839_canine_potency``.

**The structural finding.** ``s`` only ever multiplies ``g0*p*phi``, the
*compensatory re-routing of asparagine flux*. The model gives glutamine no term of
its own. Two consequences. (a) As ``p -> 0`` -- the ASNS-high stratum, where
asparagine is not limiting -- every arm becomes useless by construction, even at
``s = 1``, because there is no flux for either agent to act on. (b) CB-839's canine
effect was observed as **monotherapy**, a mode this model cannot represent at all: a
glutaminase inhibitor can only ever be a rescue-blocker here. So the model
structurally understates the one agent with canine in-vitro evidence, and the dead
``p -> 0`` stratum is partly an artifact of that understatement rather than biology.

Finally, ``p`` is treated as a population scalar but is an **ASNS stratum**
quantity -- the route's own requirement text already asks for "the ASNS-low fraction
in canine multicentric B-cell lymphoma". That is the third instance of one defect:
report 057 found a per-dog prevalence standing in for a cell fraction (L4), report
065 found a per-dog prevalence standing in for a signalling-flux fraction (L3), and
here a stratum membership stands in for a per-cell flux share.

L10 remains PARTIAL. This module does not change it, and says why: fixing the
structure requires an independent glutamine-dependency parameter whose canine value
is not reported, and inventing one would violate invariant 1.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.lymphoma_closure_program import (
    LYMPHOMA_BAR_PER_DAY,
    MARGIN_GUARD,
)
from canine_onc.escape.metabolic_dependency import (
    MetabolicDependency,
    growth_under_starvation,
    plasticity_floor,
)

__all__ = [
    "ASSUMED_PLASTICITY_WORST_CASE",
    "ASSUMED_PRIMARY_FRACTION",
    "CB839_CANINE_READOUT",
    "REQUIRED_PRODUCT",
    "JointDraw",
    "closure_requires_one_product",
    "l10_audited",
    "necessary_conditions",
    "plasticity_ceiling",
    "required_coinhibition",
    "required_dependency_fraction",
    "sample_joint_dependency_space",
    "the_dependency_fraction_is_a_stratum_not_a_scalar",
    "the_model_has_no_glutamine_term",
]

#: The whole of L10's closure test, after ``g0`` and the bar cancel out.
REQUIRED_PRODUCT: float = MARGIN_GUARD / (1.0 + MARGIN_GUARD)  # = 1/11 = 0.090909...

#: The value frozen in the live sweep. Not measured in any dog.
ASSUMED_PRIMARY_FRACTION: float = 0.60

#: The sweep's upper endpoint, which is what produces the PARAMETER_SENSITIVE verdict.
ASSUMED_PLASTICITY_WORST_CASE: float = 0.99

#: What the canine glutaminase evidence actually records. Qualitative by nature:
#: an arrest/apoptosis readout is not a per-day suppression fraction.
CB839_CANINE_READOUT: dict = {
    "pmid": "40988645",
    "agent": "CB-839 (telaglenastat), glutaminase inhibitor",
    "system": "canine large-cell ALIMENTARY lymphoma cell lines, in vitro",
    "reported": "dose-dependent growth suppression, G0/G1 arrest, apoptosis",
    "reported_as_a_rate": False,
    "anatomic_form_mismatch": (
        "alimentary, not the multicentric B-cell disease this program targets"
    ),
    "why_it_cannot_be_graded_as_s": (
        "s is a fraction of compensatory FLUX removed per unit time. An arrest "
        "fraction and an apoptosis fraction at an unstated exposure do not determine "
        "it, and assigning one would be invention, not transfer."
    ),
}


def _basis() -> Claim:
    """The honest grade for a dependency fraction nobody has measured in a dog."""
    return Claim(
        name="L10 metabolic dependency parameters",
        statement=(
            "primary dependency fraction p and plasticity phi for canine multicentric "
            "B-cell lymphoma are not reported in any species-matched source"
        ),
        provenance=Provenance(
            grade=Grade.ASSUMED,
            source="derivation:illustrative",
            note=(
                "p=0.60 is a placeholder. Its direction of effect is not neutral: "
                "higher p makes closure EASIER, so 0.60 is optimistic against any "
                "lower true value and pessimistic against any higher one."
            ),
        ),
    )


def closure_requires_one_product() -> dict:
    """Show that ``g0`` and the bar cancel, leaving a single product to satisfy."""
    basis = _basis()
    p, phi = ASSUMED_PRIMARY_FRACTION, ASSUMED_PLASTICITY_WORST_CASE
    dep = MetabolicDependency(g0=LYMPHOMA_BAR_PER_DAY, primary_fraction=p,
                              plasticity=phi, basis=basis)
    floor = plasticity_floor(dep)
    discounted = LYMPHOMA_BAR_PER_DAY / (1.0 + MARGIN_GUARD)
    return {
        "closure_test_as_written": "plasticity_floor(dep) < bar / (1 + MARGIN_GUARD)",
        "substituting_g0_equals_bar": "g0*(1 - p*(1-phi)) < g0/(1+G)",
        "after_cancelling": "p*(1 - phi) > G/(1+G)",
        "required_product": REQUIRED_PRODUCT,
        "what_cancels": ("g0 (growth rate)", "the growth bar itself"),
        "consequence": (
            "L10 is a ONE-parameter route in the product p*(1-phi). Sweeping phi with "
            "p frozen explores one axis of a problem that has one axis, but freezes "
            "half of the quantity that defines it."
        ),
        "at_the_assumed_point": {
            "p": p,
            "phi": phi,
            "product": p * (1.0 - phi),
            "floor_per_day": floor,
            "discounted_bar_per_day": discounted,
            "gap_per_day": floor - discounted,
            "closes": floor < discounted,
            "shortfall_in_product": REQUIRED_PRODUCT - p * (1.0 - phi),
        },
        "basis_meets_bar": not basis.is_open,
    }


def plasticity_ceiling(primary_fraction: float) -> float:
    """Largest plasticity that still closes L10, at a given dependency fraction.

    Returns a value <= 0 when no plasticity closes it (``p <= REQUIRED_PRODUCT``).
    """
    if not 0.0 < primary_fraction <= 1.0:
        raise ValueError("primary_fraction must lie in (0, 1]")
    return 1.0 - REQUIRED_PRODUCT / primary_fraction


def required_dependency_fraction(plasticity: float) -> float:
    """Smallest dependency fraction that closes L10 at a given plasticity.

    Returns a value > 1 when no admissible fraction closes it.
    """
    if not 0.0 <= plasticity < 1.0:
        raise ValueError("plasticity must lie in [0, 1)")
    return REQUIRED_PRODUCT / (1.0 - plasticity)


def necessary_conditions() -> dict:
    """The one-sided bounds each parameter carries that the other cannot rescue."""
    return {
        "on_plasticity": {
            "bound": 1.0 - REQUIRED_PRODUCT,
            "statement": (
                f"because p <= 1, closure requires phi < {1.0 - REQUIRED_PRODUCT:.6f} "
                f"whatever the dependency fraction"
            ),
            "the_sweep_endpoint": ASSUMED_PLASTICITY_WORST_CASE,
            "endpoint_is_above_the_ceiling": ASSUMED_PLASTICITY_WORST_CASE > 1.0 - REQUIRED_PRODUCT,
            "what_this_means_for_the_verdict": (
                "the PARAMETER_SENSITIVE verdict is produced by a corner that no value "
                "of p can rescue. The verdict is right, and it carries no information "
                "about p -- which is why freezing p at 0.60 went unnoticed."
            ),
        },
        "on_dependency_fraction": {
            "bound": REQUIRED_PRODUCT,
            "statement": (
                f"closure requires p > {REQUIRED_PRODUCT:.6f} even at zero plasticity; "
                f"below ~9% dependency, asparagine starvation cannot close L10 at all"
            ),
        },
        "ceiling_at_assumed_p": plasticity_ceiling(ASSUMED_PRIMARY_FRACTION),
        "ceiling_at_total_dependency": plasticity_ceiling(1.0),
        "required_p_at_worst_case_phi": required_dependency_fraction(
            ASSUMED_PLASTICITY_WORST_CASE
        ),
        "required_p_at_worst_case_is_infeasible": (
            required_dependency_fraction(ASSUMED_PLASTICITY_WORST_CASE) > 1.0
        ),
    }


def required_coinhibition(
    primary_fraction: float = ASSUMED_PRIMARY_FRACTION,
    plasticity: float = ASSUMED_PLASTICITY_WORST_CASE,
) -> float:
    """Smallest glutaminase co-inhibition ``s`` that closes L10 at ``(p, phi)``.

    From ``p*(1 - phi*(1-s)) > G/(1+G)``. Returns 0.0 when the route already closes
    without any co-inhibition, and ``inf`` when even ``s = 1`` cannot close it.
    """
    if not 0.0 < primary_fraction <= 1.0:
        raise ValueError("primary_fraction must lie in (0, 1]")
    if not 0.0 < plasticity <= 1.0:
        raise ValueError("plasticity must lie in (0, 1]")
    if primary_fraction <= REQUIRED_PRODUCT:
        return math.inf  # even total starvation of the primary node leaves too much
    if primary_fraction * (1.0 - plasticity) > REQUIRED_PRODUCT:
        return 0.0
    return 1.0 - (1.0 - REQUIRED_PRODUCT / primary_fraction) / plasticity


@dataclass(frozen=True)
class JointDraw:
    """One sample of the three unmeasured L10 parameters."""

    primary_fraction: float
    plasticity: float
    coinhibition: float

    def __post_init__(self) -> None:
        for field_name, value in (
            ("primary_fraction", self.primary_fraction),
            ("plasticity", self.plasticity),
            ("coinhibition", self.coinhibition),
        ):
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{field_name} must lie in [0, 1]; got {value}")

    @property
    def composite(self) -> float:
        """``p*(1 - phi*(1-s))`` -- the quantity the closure test compares to 1/11."""
        return self.primary_fraction * (
            1.0 - self.plasticity * (1.0 - self.coinhibition)
        )

    @property
    def closes(self) -> bool:
        return self.composite > REQUIRED_PRODUCT


def sample_joint_dependency_space(
    *,
    n: int = 20000,
    seed: int = 0,
    coinhibition_hi: float = 0.0,
) -> dict:
    """Joint Monte Carlo over ``(p, phi, s)`` instead of a slice at ``p = 0.60``.

    ``coinhibition_hi`` is the upper bound on the glutaminase arm: 0.0 reproduces the
    live model's worst case (no co-inhibition), 1.0 allows a fully effective arm.

    Both corners of the box are included, as :func:`canine_onc.escape.robustness.sweep`
    includes its endpoints -- report 058 found that omitting them let a prior return a
    closing fraction of exactly 1.000 as a finite-sample artifact.
    """
    if n < 2:
        raise ValueError("n must be at least 2 so both corners can be drawn")
    if not 0.0 <= coinhibition_hi <= 1.0:
        raise ValueError("coinhibition_hi must lie in [0, 1]")
    rng = random.Random(seed)

    # Worst corner (lowest composite) and best corner (highest).
    draws: list[JointDraw] = [
        JointDraw(primary_fraction=0.0, plasticity=1.0, coinhibition=0.0),
        JointDraw(primary_fraction=1.0, plasticity=0.0, coinhibition=coinhibition_hi),
    ]
    draws.extend(
        JointDraw(
            primary_fraction=rng.uniform(0.0, 1.0),
            plasticity=rng.uniform(0.0, 1.0),
            coinhibition=rng.uniform(0.0, coinhibition_hi) if coinhibition_hi else 0.0,
        )
        for _ in range(n)
    )
    closing = [d for d in draws if d.closes]
    composites = sorted(d.composite for d in draws)
    return {
        "n_draws": len(draws),
        "corners_included": True,
        "coinhibition_hi": coinhibition_hi,
        "closing_fraction": len(closing) / len(draws),
        "unanimous": len(closing) in (0, len(draws)),
        "min_composite": composites[0],
        "max_composite": composites[-1],
        "required_product": REQUIRED_PRODUCT,
        "verdict": (
            "ROBUSTLY_CLOSED" if len(closing) == len(draws)
            else "ROBUSTLY_OPEN" if not closing
            else "PARAMETER_SENSITIVE"
        ),
    }


def the_dependency_fraction_is_a_stratum_not_a_scalar() -> dict:
    """``p`` is ASNS stratum membership, not a per-cell flux share. Third instance."""
    return {
        "what_p_is_used_as": "the fraction of growth flux carried by the asparagine node",
        "what_p_actually_indexes": (
            "ASNS expression stratum. An ASNS-low cell cannot synthesise asparagine and "
            "is near-totally dependent on the extracellular pool (p high); an ASNS-high "
            "cell synthesises its own and is barely dependent (p ~ 0). The route's own "
            "requirement text asks for 'the ASNS-low fraction in canine multicentric "
            "B-cell lymphoma' -- so the model already knows p is a stratum."
        ),
        "why_the_average_is_the_wrong_object": (
            "closure is a conjunction over sites and strata, so the governing stratum is "
            "the worst one, not the mean. A population mean p = 0.60 can be built from a "
            "60/40 mix of p~1 and p~0 cells, and the p~0 stratum never closes."
        ),
        "asns_high_stratum": {
            "primary_fraction": 0.0,
            "plasticity_ceiling": "undefined -- p <= REQUIRED_PRODUCT, so no phi closes it",
            "required_coinhibition": required_coinhibition(1e-9, 0.99),
            "closes_at_any_s": False,
        },
        "the_same_defect_three_times": {
            "report_057_L4": "per-dog TP53 prevalence (11/43) standing in for a cell fraction",
            "report_065_L3": "per-dog TRAF3 prevalence (25/43) standing in for a flux fraction",
            "report_067_this_L10": "ASNS stratum membership standing in for a per-cell flux share",
            "common_shape": (
                "a quantity measured per DOG is substituted for a quantity that must be "
                "per CELL, and the substitution is invisible because both are fractions "
                "in [0,1] with plausible magnitudes."
            ),
        },
        "but_see": (
            "the ASNS-high stratum's immunity is partly an artifact of the model's "
            "structure, not biology -- see the_model_has_no_glutamine_term()."
        ),
    }


def the_model_has_no_glutamine_term() -> dict:
    """The structural finding: ``s`` can only ever act on re-routed asparagine flux."""
    basis = _basis()
    dep = MetabolicDependency(g0=LYMPHOMA_BAR_PER_DAY, primary_fraction=1e-9,
                              plasticity=0.99, basis=basis)
    return {
        "where_s_appears": "growth(m,s) = g0*(1 - p*m) + g0*p*m*phi*(1 - s)",
        "what_s_multiplies": "g0*p*m*phi -- the compensatory RE-ROUTING of asparagine flux",
        "what_is_missing": (
            "a term for glutamine as a primary carbon/nitrogen dependency in its own "
            "right. In this model a glutaminase inhibitor can only ever be a "
            "rescue-blocker; it cannot have an effect when the asparagine node is not "
            "carrying flux."
        ),
        "consequence_a_dead_stratum": {
            "at_p_approaching_zero": growth_under_starvation(dep, 1.0, 1.0),
            "bar_per_day": LYMPHOMA_BAR_PER_DAY,
            "statement": (
                "as p -> 0 the growth rate under total inhibition of BOTH arms converges "
                "to g0 = the bar. Every arm is useless by construction, because there is "
                "no flux for either to act on."
            ),
        },
        "consequence_b_the_evidence_does_not_fit": {
            "observed_mode": "CB-839 suppressed growth as MONOTHERAPY in canine lines",
            "mode_the_model_allows": "co-inhibition only, conditional on p*m*phi > 0",
            "statement": (
                "the one agent with canine in-vitro evidence acts in a mode this model "
                "cannot represent, so the model structurally understates it."
            ),
            "pmid": CB839_CANINE_READOUT["pmid"],
        },
        "what_a_corrected_model_needs": (
            "an independent glutamine-dependency fraction q, with growth(m,s) = "
            "g0*(1 - p*m - q*s) + g0*p*m*phi*(1-s), so a glutaminase inhibitor removes "
            "q*s of flux whether or not asparagine is being starved."
        ),
        "why_it_is_not_built_here": (
            "q has no reported value in canine multicentric B-cell lymphoma, in canine "
            "alimentary lymphoma, or transferred from a graded human source. Adding the "
            "term and choosing a number would be invention (invariant 1). The correction "
            "is specified so the next agent can build it against a real q."
        ),
        "identifiable": True,
        "what_would_determine_q": (
            "a glutamine-withdrawal or CB-839 dose-response growth-rate readout in canine "
            "MULTICENTRIC B-cell lymphoma cells, reported as a per-day rate rather than "
            "an arrest or apoptosis fraction"
        ),
    }


def l10_audited() -> dict:
    """The audit's verdict. L10 stayed PARTIAL here; the reasons are restated correctly.

    SUPERSEDED in report 104: L10 is CLOSED. Both findings below survive the closure rather than
    being answered by it -- the glutamine term is still missing and the one-parameter collapse is
    still real. The route stopped depending on this model; the model was not fixed.
    """
    product = closure_requires_one_product()
    conditions = necessary_conditions()
    no_arm = sample_joint_dependency_space(coinhibition_hi=0.0)
    full_arm = sample_joint_dependency_space(coinhibition_hi=1.0)
    s_req = required_coinhibition()
    return {
        "status": "PARTIAL",
        "status_unchanged_by_this_audit": True,
        "collapse": product["after_cancelling"],
        "required_product": REQUIRED_PRODUCT,
        "shortfall_at_the_assumed_point": product["at_the_assumed_point"]["shortfall_in_product"],
        "gap_per_day": product["at_the_assumed_point"]["gap_per_day"],
        "necessary_plasticity_ceiling": conditions["on_plasticity"]["bound"],
        "necessary_dependency_floor": conditions["on_dependency_fraction"]["bound"],
        "joint_sweep_no_coinhibition": no_arm,
        "joint_sweep_full_coinhibition": full_arm,
        "required_coinhibition_at_the_assumed_point": s_req,
        "why_still_partial": (
            f"not because the requirement is demanding. At the assumed (p, phi) the "
            f"glutaminase arm needs only s > {s_req:.4f} -- a {s_req * 100:.1f}% "
            f"suppression of compensatory flux -- to cover the whole 0.007642/day "
            f"shortfall against the guard-discounted bar. It stays PARTIAL "
            f"because s has no rate in any source: the canine CB-839 readout is an "
            f"arrest/apoptosis observation in the wrong anatomic form (PMID "
            f"{CB839_CANINE_READOUT['pmid']}, alimentary), and the one clinical test of "
            f"the asparaginase arm against this program's own backbone measured a WORSE "
            f"outcome (MPFS 63 d vs 108 d, PMID 32064697). Model and clinic point "
            f"opposite ways on the only combination the program would give."
        ),
        "and_the_model_is_mis_structured": (
            "s multiplies only re-routed asparagine flux, so a glutaminase inhibitor "
            "cannot act as the monotherapy it was observed to be, and the ASNS-high "
            "stratum is immune to every arm by construction. A corrected model needs an "
            "independent glutamine-dependency fraction q, which is identifiable and "
            "unreported."
        ),
        "not_promoted_because": (
            "a CLOSED verdict would need a graded value for s, and a PARTIAL that named "
            "the ASNS-high stratum as its open site would need a value for q to show the "
            "stratum is genuinely closable. Neither number exists; asserting either "
            "would pass the type guards and violate invariant 1 (report 066)."
        ),
    }
