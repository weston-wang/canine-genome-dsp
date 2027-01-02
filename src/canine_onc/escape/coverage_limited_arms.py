"""Arms that move cells out of a compartment, and arms that are only active in windows.

Report 078 ended with the binding failure in `CNS:chemo_resistant+adherent+plastic` rather
than in an antigen-loss corner, and with `adherence_off_per_day` as the fourth-strongest
discriminator between closing and failing draws. Every arm priced in this package up to that
point is a **kill-rate** arm: it changes the diagonal of the generator. A residual sheltering
in a compartment is not obviously a potency problem, so this module adds the two things the
arm table lacked.

**1. Transition-modifying arms.** A CXCR4 antagonist does not kill; it raises the rate at
which cells leave the niche. That is an *off-diagonal* intervention, and `escape_flux` is the
first model in this package that can express it, because it carries explicit transition rates.
According to PubMed, AMD3100 (plerixafor) mobilises haematopoietic cells in dogs with measured
CD34 yields -- median 3.9e6/kg autologous and 4.7e6/kg allogeneic, with durable engraftment
after 920 cGy TBI (PMID 16105977). That is a canine, in-vivo, measured pharmacodynamic effect
on the CXCR4/SDF-1 axis -- the same axis that holds cells in the marrow niche and the same
biology `adherent_retention` and CAM-DR stand for in this package.

It is **not** a measurement of lymphoma mobilisation. The cells mobilised were normal CD34+
progenitors. Transferring the effect to adherent lymphoma is a same-species, same-receptor,
different-cell-type inference, which this package grades TRANSFERRED and never MEASURED. The
*magnitude* of the off-rate increase is therefore not taken from the paper -- no fold change
is asserted -- it is swept, and this module reports the fold increase that would be needed.

**2. Window-limited arms.** Intrathecal chemotherapy reaches canine CNS lymphoma: in a
4-year-old dog with meningeal and spinal-cord infiltration, intrathecal cytarabine plus
methotrexate resolved clinical signs within 24 hours and the dog remained asymptomatic for
3.5 weeks before CNS relapse (PMID 37732143, a single case). So the arm's CNS access is high
and its duration of effect is short and measured. Repeat administration is capped by
toxicity: cytarabine constant-rate infusion in 26 dogs with bone-marrow or CNS involvement
gave gastrointestinal toxicity in 65.3%, grade III/IV in 19.2%, neutropenia in 34.6%, and
treatment delays in 5 of 26 (PMID 31769013).

A window-limited arm is modelled with its own generator: the solve switches between an
"active" and an "inactive" generator rather than time-averaging, because report 078's whole
finding was that an unopposed window is what lets a clone regrow -- averaging it away would
assume the answer.

Limitations. The mobilisation multiplier is swept, not measured, and a canine lymphoma
mobilisation study would be needed to ground it; the transfer from CD34+ progenitors is
explicit and graded, not silent. The intrathecal arm's kill rate is NOT derived from the case
report -- a 3.5-week remission bounds durability, not rate -- so its rate is swept too, and
what the case supports is the ACCESS coefficient. One case report is one case report. The
time-averaging approximation is used for transition modifiers only, where the modifier's
window is short against the transition's own timescale, and is stated at each use.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, replace

from canine_onc.escape.escape_flux import (
    FLUX_SWEEP_RANGES,
    FluxRates,
    build_flux_generator,
    flux_initial_condition,
    flux_state_labels,
)
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import Arm

#: Canine AMD3100 mobilisation, PMID 16105977: median CD34 cells per kg mobilised with the
#: CXCR4 antagonist alone, autologous and allogeneic. Recorded for provenance; the
#: off-rate multiplier is NOT derived from these and is swept.
CANINE_AMD3100_CD34_PER_KG: dict[str, float] = {
    "autologous (PMID 16105977)": 3.9e6,
    "allogeneic DLA-identical (PMID 16105977)": 4.7e6,
}

#: Canine intrathecal cytarabine + methotrexate, PMID 37732143 (single case): clinical signs
#: resolved within 24 h and the dog was asymptomatic for 3.5 weeks before CNS relapse.
INTRATHECAL_ONSET_DAYS: float = 1.0
INTRATHECAL_REMISSION_DAYS: float = 3.5 * 7.0

#: Canine cytarabine CRI toxicity in 26 dogs with BM or CNS involvement, PMID 31769013.
CYTARABINE_TOXICITY_FRACTIONS: dict[str, float] = {
    "gastrointestinal any grade": 17.0 / 26.0,
    "gastrointestinal grade III-IV": 5.0 / 26.0,
    "neutropenia any grade": 9.0 / 26.0,
    "thrombocytopenia": 3.0 / 26.0,
    "hospitalised for toxicity": 5.0 / 26.0,
    "treatment delayed": 5.0 / 26.0,
}

#: Fold increase in the rate at which cells LEAVE the adherent compartment. Swept, not
#: measured: no canine study reports lymphoma mobilisation by a CXCR4 antagonist.
MOBILISATION_FOLD_SWEEP: tuple[float, float] = (1.0, 100.0)

#: Fraction of the 180-day course during which a window-limited CNS arm is active. The
#: measured canine window is 3.5 weeks per administration (PMID 37732143); how often that
#: can be repeated is capped by toxicity (PMID 31769013), so the fraction is swept.
CNS_COVERAGE_FRACTION_SWEEP: tuple[float, float] = (0.10, 1.0)


@dataclass(frozen=True)
class TransitionModifier:
    """An arm that changes transition rates instead of killing.

    ``rate_multipliers`` maps ``FluxRates`` field names to multiplicative factors. A CXCR4
    antagonist is ``{"adherence_off_per_day": f}`` with ``f > 1``; a niche-blocking agent
    would also carry ``{"adherence_on_per_day": g}`` with ``g < 1``.

    ``active_fraction`` time-averages the multiplier over the course. That is an
    approximation, legitimate only where the modifier's dosing window is short against the
    transition's own timescale; it is NOT used for kill arms, where report 078 showed an
    unopposed window is the thing that matters.
    """

    name: str
    rate_multipliers: dict[str, float]
    source: str
    active_fraction: float = 1.0

    def __post_init__(self) -> None:
        if not 0.0 < self.active_fraction <= 1.0:
            raise ValueError("active fraction must lie in (0, 1]")
        if not self.rate_multipliers:
            raise ValueError("a transition modifier must change at least one rate")
        for field, factor in self.rate_multipliers.items():
            if not hasattr(FluxRates(), field):
                raise ValueError(f"{field} is not a FluxRates field")
            if factor <= 0.0:
                raise ValueError("multipliers must be positive")

    def apply(self, rates: FluxRates) -> FluxRates:
        """Return the rates with this modifier's time-averaged multipliers applied."""
        changes: dict[str, float] = {}
        for field, factor in self.rate_multipliers.items():
            effective = 1.0 + self.active_fraction * (factor - 1.0)
            changes[field] = getattr(rates, field) * effective
        return replace(rates, **changes)


def cxcr4_mobilisation(fold: float, *, active_fraction: float = 1.0) -> TransitionModifier:
    """A CXCR4 antagonist, as an off-rate multiplier of swept magnitude."""
    return TransitionModifier(
        name=f"CXCR4 antagonist (off-rate x{fold:g})",
        rate_multipliers={"adherence_off_per_day": fold},
        source=(
            "canine AMD3100 mobilisation of CD34+ cells, PMID 16105977 -- TRANSFERRED to "
            "adherent lymphoma (same species, same receptor axis, different cell type); the "
            "fold increase is swept, not measured"
        ),
        active_fraction=active_fraction,
    )


def intrathecal_cns_arm(kill_per_day: float) -> Arm:
    """A CNS-accessing arm whose access is supported by a canine case, rate swept.

    What PMID 37732143 supports is the ACCESS: intrathecal cytarabine plus methotrexate
    resolved the clinical signs of meningeal and spinal-cord lymphoma in a dog within 24
    hours. It does not support a kill rate -- a 3.5-week remission bounds durability, not
    rate -- so the rate is a parameter here.
    """
    return Arm(
        "intrathecal cytarabine + methotrexate",
        kill_per_day,
        "PMID 37732143 (single canine case) -- access only; rate swept",
        defeated_by_chemo_resistance=True,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.0,
        adherent_retention=1.0,
        defeated_by_plasticity=False,
        cns_access=1.0,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    )


@dataclass(frozen=True)
class CoverageResult:
    """Outcome of a solve with window-limited arms."""

    residual_by_state: dict[str, float]
    total_residual: float
    all_states_below_one_cell: bool
    integrated_divisions: float
    expected_double_escapees_generated: float
    closes: bool
    dominant_state: str
    dominant_count: float
    active_days: float


def simulate_with_windowed_arm(
    base_arms: tuple[Arm, ...],
    windowed_arms: tuple[Arm, ...],
    rates: FluxRates | None = None,
    *,
    modifiers: tuple[TransitionModifier, ...] = (),
    coverage_fraction: float = 1.0,
    window_days: float = INTRATHECAL_REMISSION_DAYS,
    days: float = 180.0,
    initial_cells: float = 1e11,
    growth_per_day: float = LYMPHOMA_BAR_PER_DAY,
    momp_retention: float = 0.50,
    resistant_fraction: float = 0.03,
    cns_seeding_fraction: float = 1e-4,
) -> CoverageResult:
    """Solve with an arm that is active only during repeating windows.

    The course is cut into cycles of ``window_days / coverage_fraction``; the windowed arms
    are active for ``window_days`` of each and absent for the rest. Two generators are built
    once and the solve alternates matrix exponentials between them, which is exact within
    each piece -- no averaging, because an unopposed window is precisely what report 078
    showed to be decisive.
    """
    from scipy.linalg import expm

    if not 0.0 < coverage_fraction <= 1.0:
        raise ValueError("coverage fraction must lie in (0, 1]")
    if window_days <= 0.0:
        raise ValueError("window must be positive")
    r = rates or FluxRates()
    for modifier in modifiers:
        r = modifier.apply(r)
    a_off = build_flux_generator(
        base_arms, r, growth_per_day=growth_per_day, momp_retention=momp_retention
    )
    a_on = build_flux_generator(
        base_arms + windowed_arms,
        r,
        growth_per_day=growth_per_day,
        momp_retention=momp_retention,
    )
    n = a_off.shape[0] - 1
    x, _ = flux_initial_condition(
        r,
        initial_cells=initial_cells,
        resistant_fraction=resistant_fraction,
        cns_seeding_fraction=cns_seeding_fraction,
    )
    cycle = window_days / coverage_fraction
    gap = cycle - window_days
    on_step = expm(a_on * window_days)
    off_step = expm(a_off * gap) if gap > 0.0 else None
    elapsed = 0.0
    active = 0.0
    while elapsed < days:
        on_for = min(window_days, days - elapsed)
        x = (expm(a_on * on_for) if on_for < window_days else on_step) @ x
        elapsed += on_for
        active += on_for
        if elapsed >= days or off_step is None:
            if off_step is None:
                continue
            break
        off_for = min(gap, days - elapsed)
        x = (expm(a_off * off_for) if off_for < gap else off_step) @ x
        elapsed += off_for

    residual = {label: float(max(x[i], 0.0)) for i, label in enumerate(flux_state_labels())}
    divisions = float(max(x[n], 0.0))
    generated = divisions * (r.mu_antigen**2) * r.mu_resistance
    total = float(sum(residual.values()))
    dominant = max(residual.items(), key=lambda kv: kv[1])
    below_one = all(v < 1.0 for v in residual.values())
    return CoverageResult(
        residual_by_state=residual,
        total_residual=total,
        all_states_below_one_cell=below_one,
        integrated_divisions=divisions,
        expected_double_escapees_generated=generated,
        closes=below_one and generated < 1.0,
        dominant_state=dominant[0],
        dominant_count=dominant[1],
        active_days=active,
    )


#: The two quantities this module adds on top of ``FLUX_SWEEP_RANGES``.
COVERAGE_SWEEP_RANGES: dict[str, tuple[float, float, str]] = {
    "mobilisation_fold": (MOBILISATION_FOLD_SWEEP[0], MOBILISATION_FOLD_SWEEP[1], "log"),
    "coverage_fraction": (
        CNS_COVERAGE_FRACTION_SWEEP[0],
        CNS_COVERAGE_FRACTION_SWEEP[1],
        "linear",
    ),
}


def sweep_coverage_closure(
    base_arms: tuple[Arm, ...],
    *,
    cns_kill_per_day: float,
    draws: int = 2000,
    seed: int = 0,
    days: float = 180.0,
    conditions: dict[str, float] | None = None,
) -> dict:
    """Sweep the twelve flux quantities plus mobilisation fold and CNS coverage."""
    ranges = {**FLUX_SWEEP_RANGES, **COVERAGE_SWEEP_RANGES}
    pinned = dict(conditions or {})
    unknown = set(pinned) - set(ranges)
    if unknown:
        raise ValueError(f"not swept quantities: {sorted(unknown)}")
    rng = random.Random(seed)
    closing = 0
    worst_residual = 0.0
    worst_state = ""
    for _ in range(draws):
        drawn: dict[str, float] = {}
        for name, (lo, hi, scale) in ranges.items():
            if name in pinned:
                drawn[name] = pinned[name]
                continue
            drawn[name] = (
                math.exp(rng.uniform(math.log(lo), math.log(hi)))
                if scale == "log"
                else rng.uniform(lo, hi)
            )
        rates = FluxRates(
            **{
                k: v
                for k, v in drawn.items()
                if k in FLUX_SWEEP_RANGES
                and k not in {"resistant_fraction", "cns_seeding_fraction"}
            }
        )
        result = simulate_with_windowed_arm(
            base_arms,
            (intrathecal_cns_arm(cns_kill_per_day),),
            rates,
            modifiers=(cxcr4_mobilisation(drawn["mobilisation_fold"]),),
            coverage_fraction=drawn["coverage_fraction"],
            days=days,
            resistant_fraction=drawn["resistant_fraction"],
            cns_seeding_fraction=drawn["cns_seeding_fraction"],
        )
        closing += int(result.closes)
        if result.total_residual > worst_residual:
            worst_residual = result.total_residual
            worst_state = result.dominant_state
    verdict = (
        "ROBUSTLY_CLOSED"
        if closing == draws
        else "ROBUSTLY_OPEN"
        if closing == 0
        else "PARAMETER_SENSITIVE"
    )
    return {
        "conditions": pinned,
        "draws": draws,
        "n_closing": closing,
        "closing_fraction": closing / draws,
        "verdict": verdict,
        "worst_residual": worst_residual,
        "worst_state": worst_state,
        "swept_quantities": tuple(ranges),
    }


def mobilisation_alone_does_not_help(
    base_arms: tuple[Arm, ...], *, folds: tuple[float, ...] = (1.0, 3.0, 10.0, 30.0, 100.0)
) -> dict:
    """Does emptying the adherent compartment, with no new killing, change the residual?

    This is the question the arm table could not previously ask. Mobilisation moves cells
    from a sheltered state to an exposed one; whether that helps depends on whether the
    arms that reach the exposed state can kill what arrives.
    """
    rows: list[dict] = []
    for fold in folds:
        res = simulate_with_windowed_arm(
            base_arms,
            (),
            modifiers=(cxcr4_mobilisation(fold),),
            coverage_fraction=1.0,
        )
        rows.append(
            {
                "mobilisation_fold": fold,
                "total_residual": res.total_residual,
                "dominant_state": res.dominant_state,
                "dominant_count": res.dominant_count,
                "closes": res.closes,
            }
        )
    residuals = [row["total_residual"] for row in rows]
    return {
        "rows": tuple(rows),
        "residual_falls_with_mobilisation": residuals[-1] < residuals[0],
        "fold_reduction_at_hundredfold": residuals[0] / residuals[-1]
        if residuals[-1] > 0.0
        else math.inf,
        "what_it_cannot_do": (
            "mobilisation adds no killing. It can only move cells to where an existing arm "
            "reaches them, so its ceiling is set by the arms already in the table."
        ),
    }
