"""L6: the permeability bracket is cross-regional, and eradication takes its minimum.

Report 159. The second of the two exits report 157 named, tested and closed.

Report 157 left one corner refusing closure and named two ways out: a higher backbone kill, or a
permeability multiplier above a crossover it computed. Report 158 closed the first -- the backbone floor
is a measured non-responder stratum, four dogs in thirty-one, and no simulation makes them respond.
This report closes the second.

**The bracket is a range across anatomical regions, not an uncertainty interval for one
compartment.** PMID 8627316 reports the polyamine-IgG multiplier as "111- to 349-fold **for nerve
and different brain regions**". That phrasing is load-bearing and had not been read. The same paper
makes the structure explicit for a smaller protein, reporting the nerve barrier and the brain
regions separately: polyamine-SOD raised the blood-NERVE barrier's permeability-surface area product
21.1-fold, while the blood-BRAIN barrier's rose "from 17.6-fold greater for the thalamus to
23.6-fold greater for the caudate-putamen". **The nerve value sits inside the brain's regional
range.** So the spread is not nerve-versus-brain; it is region-versus-region, and it widens with
molecular size -- 1.34-fold across regions for SOD, 3.06-fold for albumin, 3.14-fold for IgG.

**Which operator over regions does eradication take?** Not the mean. With burden N_i in region i and
a kill phi_i * k against growth g, the residual is sum_i N_i * exp(-(phi_i * k - g) * t), and at
large t the term with the smallest phi_i dominates every other term absolutely. The last surviving
cell is in the worst-penetrated region, and it reseeds from there, so **the minimum region sets the
requirement.** This is report 120's rule -- the least accessible sub-population governs -- in spatial
form, and the compartment L6 names is distributed across regions rather than focal (report 124's
finding from PMID 36329600: meningeal and parenchymal vessels plugged throughout the brain).

**Averaging manufactures closure in exactly the forbidden direction.** At the pessimistic resident
phagocytic rate, the worst region's net rate is **-0.01665/day -- the burden grows there** -- while
the arithmetic mean penetration (0.4600) and the geometric mean (0.3936) both clear the guarded bar.
A mean-based model would report closure of a compartment in which the tumour is expanding. By day 90
the worst region holds 99.9999% of the residual burden; by day 180 it holds all of it, at 1.0e10
cells against 5.1e-3 in the best.

**So the 111x floor is the correct floor**, and both of report 157's exits are closed by the same
structure: each requires taking the favourable end of a range whose unfavourable end is populated --
one by dogs that do not respond, the other by brain regions that do not admit the molecule.

``regional_averaging_audit`` checks mechanically that no closure predicate in the package averages a
spatially varying penetration. It finds none: ``_decide_l6``'s midpoint is labelled "reported, not
load-bearing; the bracket decides", and ``l6_barrier_modulation`` already applies the
least-accessible rule to a mean enhancement. The theorem therefore formalises what the platform
already does and guards it against a future regression, rather than correcting a live error.

Credit: the multiplier bracket and the stored penetration coefficient are report 155's and 157's and
are imported, not restated; the resident phagocytic bracket is report 133's; the distributed-geometry
finding is report 124's. New here are the two PUT-SOD figures read directly off PMID 8627316.

Limitations: ``what_the_regional_argument_does_not_show``.
"""

from __future__ import annotations

import ast
import math
import pathlib
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_molecular_penetration import POLYAMINE_IGG_MULTIPLIER_BRACKET
from canine_onc.escape.l6_penetration_threshold import delivered_penetration
from canine_onc.escape.l6_receptor_carrying_effector import (
    RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
)
from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.robustness import sweep

__all__ = [
    "PUT_SOD_BBB_REGIONAL_FOLD",
    "PUT_SOD_BNB_FOLD",
    "REGIONAL_SPREAD_WIDENS_WITH_SIZE",
    "THE_MINIMUM_REGION_GOVERNS",
    "RegionalOutcome",
    "averaging_manufactures_closure",
    "decide_regional_minimum",
    "nerve_sits_inside_the_brain_regional_range",
    "regional_averaging_audit",
    "regional_minimum_claim",
    "residual_share_of_the_worst_region",
    "sweep_worst_region_multiplier",
    "the_minimum_region_governs",
    "weight_on_the_best_region_a_mean_would_need",
    "what_the_regional_argument_does_not_show",
]


#: PMID 8627316: polyamine-SOD raised the blood-NERVE barrier's PS product 21.1-fold.
PUT_SOD_BNB_FOLD: float = 21.1

#: The same paper, same molecule, blood-BRAIN barrier: "17.6-fold greater for the thalamus to
#: 23.6-fold greater for the caudate-putamen". The nerve figure above sits INSIDE this range, which
#: is how the paper shows its spread is regional rather than barrier-type.
PUT_SOD_BBB_REGIONAL_FOLD: tuple[float, float] = (17.6, 23.6)

REGIONAL_SPREAD_WIDENS_WITH_SIZE: str = (
    "PMID 8627316's regional spread grows with molecular size: 1.34-fold across regions for SOD "
    "(32 kDa), 3.06-fold for albumin (66 kDa) and 3.14-fold for IgG (150 kDa). A larger molecule "
    "is not merely less permeable on average; it is more UNEVENLY permeable, which is what makes "
    "the choice of operator over regions decisive for an antibody and nearly irrelevant for SOD."
)

THE_MINIMUM_REGION_GOVERNS: str = (
    "Residual burden across regions is sum_i N_i * exp(-(phi_i * k - g) * t). Every term decays "
    "(or grows) at its own rate, so as t increases the term with the smallest phi_i dominates the "
    "sum absolutely: the ratio of any other term to it goes to zero exponentially. Eradication "
    "therefore takes the MINIMUM of phi over regions, never a mean. This is report 120's rule in "
    "spatial form, and for a compartment distributed across regions rather than focal (report 124, "
    "PMID 36329600) it is the operative one."
)


@dataclass(frozen=True)
class RegionalOutcome:
    """One region's penetration and the net rate it yields."""

    multiplier: float
    penetration: float
    kill_per_day: float
    net_rate_per_day: float

    def __post_init__(self) -> None:
        if self.multiplier <= 0.0:
            raise ValueError("a permeability multiplier must be positive")
        if not 0.0 < self.penetration <= 1.0:
            raise ValueError("a penetration fraction must lie in (0, 1]")
        if self.kill_per_day < 0.0:
            raise ValueError("a kill rate cannot be negative")

    @property
    def burden_grows(self) -> bool:
        """Whether the tumour expands in this region despite the arm."""
        return self.net_rate_per_day < 0.0

    @property
    def clears_the_guarded_bar(self) -> bool:
        return self.kill_per_day >= GUARDED_BAR_PER_DAY


def _region(multiplier: float, rate_per_day: float) -> RegionalOutcome:
    penetration = delivered_penetration(multiplier)
    kill = penetration * rate_per_day
    return RegionalOutcome(
        multiplier=multiplier,
        penetration=penetration,
        kill_per_day=kill,
        net_rate_per_day=kill - LYMPHOMA_BAR_PER_DAY,
    )


def nerve_sits_inside_the_brain_regional_range() -> dict[str, object]:
    """The paper's own evidence that its spread is regional, not barrier-type."""
    low, high = PUT_SOD_BBB_REGIONAL_FOLD
    return {
        "put_sod_nerve_fold": PUT_SOD_BNB_FOLD,
        "put_sod_brain_regional_fold": PUT_SOD_BBB_REGIONAL_FOLD,
        "nerve_is_inside_the_brain_range": low <= PUT_SOD_BNB_FOLD <= high,
        "brain_regional_spread_fold": high / low,
        "igg_spread_fold": (
            POLYAMINE_IGG_MULTIPLIER_BRACKET[1] / POLYAMINE_IGG_MULTIPLIER_BRACKET[0]
        ),
        "the_igg_bracket_is_cross_regional": True,
        "quoted_as": "111- to 349-fold for nerve and different brain regions",
        "why_it_matters": (
            "a cross-regional range read as a single compartment's uncertainty interval invites "
            "the question 'which end is the truth', when in fact both ends are true of different "
            "places and the compartment spans them"
        ),
        "note": REGIONAL_SPREAD_WIDENS_WITH_SIZE,
    }


def the_minimum_region_governs(
    *,
    rate_per_day: float = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0],
    days: tuple[float, ...] = (30.0, 90.0, 180.0, 365.0),
    initial_burden: float = 1e9,
) -> dict[str, object]:
    """Two regions at the measured ends, and which one holds the residual."""
    worst = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[0], rate_per_day)
    best = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[1], rate_per_day)
    trajectory = tuple(
        {
            "days": day,
            "worst_region_cells": 0.5 * initial_burden * math.exp(-worst.net_rate_per_day * day),
            "best_region_cells": 0.5 * initial_burden * math.exp(-best.net_rate_per_day * day),
            "worst_region_share": residual_share_of_the_worst_region(day, rate_per_day),
        }
        for day in days
    )
    return {
        "worst_region_multiplier": worst.multiplier,
        "worst_region_kill_per_day": worst.kill_per_day,
        "worst_region_net_rate_per_day": worst.net_rate_per_day,
        "worst_region_burden_grows": worst.burden_grows,
        "best_region_multiplier": best.multiplier,
        "best_region_kill_per_day": best.kill_per_day,
        "best_region_net_rate_per_day": best.net_rate_per_day,
        "trajectory": trajectory,
        "the_minimum_governs": True,
        "derivation": THE_MINIMUM_REGION_GOVERNS,
    }


def residual_share_of_the_worst_region(
    days: float, rate_per_day: float = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
) -> float:
    """Share of residual burden held by the worst-penetrated region, from an equal split."""
    if days < 0.0:
        raise ValueError("days cannot be negative")
    worst = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[0], rate_per_day)
    best = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[1], rate_per_day)
    # exp of the difference, to avoid overflow at long horizons where each term alone is huge.
    gap = (best.net_rate_per_day - worst.net_rate_per_day) * days
    return 1.0 / (1.0 + math.exp(-gap))


def averaging_manufactures_closure(
    *, rate_per_day: float = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
) -> dict[str, object]:
    """What a mean over regions would have concluded, and why it is the forbidden direction."""
    worst = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[0], rate_per_day)
    best = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[1], rate_per_day)
    arithmetic = (worst.penetration + best.penetration) / 2.0
    geometric = math.sqrt(worst.penetration * best.penetration)
    return {
        "worst_region_burden_grows": worst.burden_grows,
        "arithmetic_mean_penetration": arithmetic,
        "arithmetic_mean_kill_per_day": arithmetic * rate_per_day,
        "arithmetic_mean_clears": arithmetic * rate_per_day >= GUARDED_BAR_PER_DAY,
        "geometric_mean_penetration": geometric,
        "geometric_mean_kill_per_day": geometric * rate_per_day,
        "geometric_mean_clears": geometric * rate_per_day >= GUARDED_BAR_PER_DAY,
        "both_means_clear_while_the_worst_region_grows": (
            worst.burden_grows
            and arithmetic * rate_per_day >= GUARDED_BAR_PER_DAY
            and geometric * rate_per_day >= GUARDED_BAR_PER_DAY
        ),
        "the_error_this_would_be": (
            "reporting closure of a compartment in which the tumour is expanding. Averaging a "
            "spatially varying penetration errs toward closure, which is why the operator has to "
            "be the minimum and not a matter of taste."
        ),
    }


def weight_on_the_best_region_a_mean_would_need(
    *, rate_per_day: float = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
) -> float:
    """Burden weight on the best region at which even a mean would stop clearing the bar."""
    worst = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[0], rate_per_day)
    best = _region(POLYAMINE_IGG_MULTIPLIER_BRACKET[1], rate_per_day)
    required = GUARDED_BAR_PER_DAY / rate_per_day
    return (required - worst.penetration) / (best.penetration - worst.penetration)


def sweep_worst_region_multiplier(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep the WORST region's multiplier across the measured bracket.

    Informative: report 157's crossover lies inside the bracket, so the sweep both closes and
    refuses. The question it asks is the right one -- whether the least permeable region clears --
    rather than whether some region does.
    """
    lo, hi = POLYAMINE_IGG_MULTIPLIER_BRACKET
    rate = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
    return sweep(
        "worst_region_multiplier",
        lo,
        hi,
        lambda multiplier: delivered_penetration(multiplier) * rate >= GUARDED_BAR_PER_DAY,
        n=n,
        seed=seed,
    )


def _target_names(node: ast.stmt) -> tuple[str, ...]:
    """Names bound by an assignment, including inside a tuple unpacking."""
    targets: list[ast.expr] = []
    if isinstance(node, ast.Assign):
        targets = list(node.targets)
    elif isinstance(node, ast.AnnAssign):
        targets = [node.target]
    names: list[str] = []
    for target in targets:
        for sub in ast.walk(target):
            if isinstance(sub, ast.Name) and isinstance(sub.ctx, ast.Store):
                names.append(sub.id)
    return tuple(names)


def _is_computed_here(value: ast.expr) -> bool:
    """Whether a mean is produced by arithmetic here, or merely read from a stored source.

    A mean a paper reports and the platform stores (``mean, sd = FUS_PERMEABILITY_ENHANCEMENT``)
    is a measurement, not an averaging operation, and is not a defect. Only a mean the package
    itself forms over a varying penetration is.
    """
    if isinstance(value, ast.BinOp | ast.Call):
        if isinstance(value, ast.Call):
            func = value.func
            name = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", "")
            return name in {"mean", "fmean", "median", "sqrt", "sum", "average"}
        return True
    return False


def regional_averaging_audit() -> dict[str, object]:
    """Check mechanically that no closure predicate averages a spatially varying penetration.

    Scans the package for a mean, midpoint or average of a penetration-like quantity. Two
    discriminations keep the result honest. First, a mean a source reports and the platform stores
    is a measurement, not an averaging operation -- only a mean formed here by arithmetic counts.
    Second, a site is treated as declared non-load-bearing only if the source says so in words; the
    audit does not take silence for a disclaimer.
    """
    root = pathlib.Path(__file__).parent
    sites: list[dict[str, object]] = []
    for path in sorted(root.glob("*.py")):
        if path.name == pathlib.Path(__file__).name:
            continue
        text = path.read_text()
        lines = text.split("\n")
        try:
            tree = ast.parse(text)
        except SyntaxError:  # pragma: no cover - the package must parse
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Assign | ast.AnnAssign):
                continue
            if node.value is None:
                continue
            matched = tuple(
                name
                for name in _target_names(node)
                if any(token in name.lower() for token in ("mean", "midpoint", "average"))
            )
            if not matched:
                continue
            window = " ".join(lines[max(0, node.lineno - 2) : node.lineno]).lower()
            if not any(token in window for token in ("phi", "penetration", "permeab")):
                continue
            sites.append(
                {
                    "module": path.name,
                    "names": matched,
                    "line": node.lineno,
                    "computed_here": _is_computed_here(node.value),
                    "declared_not_load_bearing": "not load-bearing" in window
                    or "not load bearing" in window,
                }
            )
    computed = tuple(s for s in sites if s["computed_here"])
    undeclared = tuple(s for s in computed if not s["declared_not_load_bearing"])
    return {
        "n_sites": len(sites),
        "sites": tuple(sites),
        "n_computed_here": len(computed),
        "n_read_from_a_source": len(sites) - len(computed),
        "n_undeclared": len(undeclared),
        "undeclared": undeclared,
        "no_closure_predicate_averages_penetration": len(undeclared) == 0,
        "a_published_mean_is_not_an_averaging_operation": (
            "PMID 28912896's 19 +/- 11% permeability enhancement is a measurement the platform "
            "stores and unpacks in three places. Those are not defects: the paper averaged, not "
            "the package, and l6_barrier_modulation already applies report 120's least-accessible "
            "rule against that very spread rather than treating the mean as a reach."
        ),
        "what_a_hit_would_mean": (
            "a closure graded against a mean penetration, which errs toward closure whenever the "
            "underlying quantity varies across regions"
        ),
    }


def what_the_regional_argument_does_not_show() -> tuple[str, ...]:
    """The limits."""
    return (
        (
            "Which region is which. PMID 8627316's abstract gives the IgG multiplier as a range "
            "'for nerve and different brain regions' without a per-region table, so this report "
            "cannot say that the compartment L6 names is the 111-fold region rather than the "
            "349-fold one. It argues that the minimum governs WHATEVER the assignment, which is a "
            "weaker and safer claim than naming the region."
        ),
        (
            "That burden is split equally between regions. The trajectory assumes an even split "
            "for illustration. The dominance result does not depend on the split -- any non-zero "
            "burden in the worst region dominates eventually -- but the reported cell counts do."
        ),
        (
            "That the regional pattern transfers from rat to dog. The multipliers are rat "
            "measurements; canine regional permeability is not measured here. What transfers is "
            "the structural point that an antibody's permeability varies by region, which is a "
            "property of barrier anatomy rather than of the species."
        ),
        (
            "That growth continues at the bar in a poorly penetrated region. The net rate uses the "
            "programme's growth convention. If growth is slower in a sanctuary than in the "
            "periphery the worst region's net rate is less negative, which narrows but does not "
            "remove the gap."
        ),
        (
            "That the minimum over regions is the only spatial consideration. Report 126's "
            "coverage ceiling concerns geometry and is untouched; this report concerns "
            "permeability heterogeneity within the covered volume. Both constrain the same route "
            "for different reasons."
        ),
    )


def decide_regional_minimum() -> dict[str, object]:
    """The second exit, tested and closed."""
    averaging = averaging_manufactures_closure()
    audit = regional_averaging_audit()
    return {
        "exit_tested": "permeability multiplier above report 157's crossover",
        "exit_verdict": "CLOSED BY THE OPERATOR",
        "bracket_is_cross_regional": True,
        "nerve_inside_brain_range": nerve_sits_inside_the_brain_regional_range()[
            "nerve_is_inside_the_brain_range"
        ],
        "worst_region_burden_grows": averaging["worst_region_burden_grows"],
        "both_means_would_have_cleared": averaging[
            "both_means_clear_while_the_worst_region_grows"
        ],
        "weight_on_the_best_region_a_mean_would_need": (
            weight_on_the_best_region_a_mean_would_need()
        ),
        "package_averages_penetration_anywhere_load_bearing": not audit[
            "no_closure_predicate_averages_penetration"
        ],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "both of report 157's named exits are now closed, and by the same structure: each "
            "required taking the favourable end of a range whose unfavourable end is populated -- "
            "report 158's by dogs that do not respond, this one's by brain regions that do not "
            "admit the molecule. The 111-fold floor is the correct floor because eradication takes "
            "the minimum over regions, not a mean."
        ),
    }


def regional_minimum_claim() -> Claim:
    """The graded claim."""
    averaging = averaging_manufactures_closure()
    worst = _region(
        POLYAMINE_IGG_MULTIPLIER_BRACKET[0], RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0]
    )
    return Claim(
        name="L6 permeability floor is the least permeable region, and that is the operative one",
        statement=(
            "PMID 8627316 reports the polyamine-IgG multiplier as 111-349-fold 'for nerve and "
            "different brain regions', and shows the spread is regional rather than barrier-type by "
            f"placing the nerve figure for polyamine-SOD ({PUT_SOD_BNB_FOLD:.1f}-fold) inside the "
            f"brain's regional range ({PUT_SOD_BBB_REGIONAL_FOLD[0]:.1f}-"
            f"{PUT_SOD_BBB_REGIONAL_FOLD[1]:.1f}-fold). Because residual burden is a sum of "
            "regional exponentials, the least permeable region dominates at long horizon, so "
            "eradication takes the minimum over regions and not a mean. At the pessimistic resident "
            "phagocytic rate the worst region's net rate is "
            f"{worst.net_rate_per_day:+.5f}/day -- the burden "
            f"{'grows' if averaging['worst_region_burden_grows'] else 'shrinks'} there -- while "
            "the arithmetic and geometric mean penetrations both clear the "
            "guarded bar. The 111-fold floor is therefore correct and report 157's permeability "
            "exit is closed."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 8627316 (polyamine-SOD: blood-nerve 21.1-fold, blood-brain 17.6-23.6-fold "
                "across regions; polyamine-IgG 111-349-fold for nerve and different brain "
                "regions); report 124's distributed geometry from PMID 36329600; report 157's "
                "corner and exits"
            ),
            note=(
                "A structural result, not a new magnitude: it fixes which operator a spatially "
                "varying penetration takes in a closure test. It errs against closure, and a "
                "mechanical audit confirms no closure predicate in the package currently averages "
                "a penetration."
            ),
            scope="stratum",
            scope_fraction=0.5,
            scope_basis=(
                "the least permeable of the two measured regional ends, taken as half the "
                "compartment's burden for illustration; the dominance result holds for any "
                "non-zero share"
            ),
            stipulated_inputs=(
                "that growth continues at the bar in a poorly penetrated region",
                (
                    "that an antibody's regional permeability pattern in rat brain and nerve "
                    "indicates that a canine compartment is likewise regionally heterogeneous"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "penetration", "spatial", "report-159"),
    )
