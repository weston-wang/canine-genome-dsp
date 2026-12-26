"""Burden-coupled effector killing: why a constant-rate cell-therapy arm overstates it.

Reports 072-077 priced the added antigen- and resistance-independent arm as a **constant**
rate per day, taken from canine cytotoxicity assays at effector-to-target ratios of 40:1,
20:1 and 10:1 (``nk_effector_arm``). That pricing carries an assumption nobody in this
repository had checked: that the assay's effector-to-target ratio is deliverable in a dog.

It is not. The measured 14-day autologous canine NK expansion yields 258.9 (+/- 76.1)
x 10^6 cells (PMID 29254507, mean 19.0 +/- 8.6 fold expansion). Against the presenting
burden this package uses for canine multicentric lymphoma, 1e11 cells, that is an
effector-to-target ratio of **0.00259 : 1** -- about **3,862-fold below the lowest ratio
any of the measurements was made at**. A rate read off a 40:1 assay and applied at
0.0026:1 is not an extrapolation, it is a category error.

What replaces it is a two-regime rate law that is bounded by the same measurements at both
ends:

* **Effector-limited** (many targets per effector, i.e. at presentation). The total kill
  flux is ``capacity * E`` cells per day, where ``capacity`` is the *serial killing
  capacity* -- targets killed per effector per day -- obtained from the same assays by
  dividing specific lysis by the effector-to-target ratio and the assay duration. The
  flux does not depend on the burden, so the **per-capita** rate falls as 1/burden.
* **Target-limited** (few targets per effector, i.e. at minimal residual disease). The
  per-capita rate saturates at the assay's own peak rate, ``nk_effector_arm.peak_kill_per_day``,
  because a target cell cannot be killed faster than the assay saw it killed.

The two combine as ``F = (c E)(p W) / (c E + p W)``, which tends to ``c E`` for large
accessible burden ``W`` and to ``p W`` for small, is bounded above by both, and is smooth.

The consequence is structural and it is not a nicety: **the effector arm is a consolidation
arm, not an induction arm.** It supplies the required rate only below a crossover burden of
2.58e7 to 5.98e9 cells, depending on which measurement and which manufactured dose, so
between **1.22 and 3.59 logs of debulking must come from somewhere else first**. And the
coupling runs the wrong way in exactly the corners that were already failing: where the
other arms are defeated (antigen loss), the burden grows, so the effector's per-capita rate
*falls*. The constant-rate model could not express that feedback at all.

Credit: the serial-killing-capacity construction is the standard reading of a chromium- or
flow-based lysis assay; the canine numbers are this package's own
``nk_effector_arm.CANINE_NK_KILL_FRACTIONS`` (PMIDs 41761154, 42526683) and the
manufacturing yield is PMID 29254507 (Canter et al., J Immunother Cancer 2017).

Limitations. The serial capacity is derived, not measured: no canine study reports targets
killed per effector per day directly, and the derivation assumes the assay was in effector
excess, which makes the derived capacity a *lower* bound (idle effectors deflate it). In-vivo
effector trafficking to nodal and extranodal sites is not modelled beyond a single access
coefficient. Effector proliferation in vivo is not modelled; only decay and re-dosing are,
so a product that expands in the host would be under-priced here. The number of doses is
capped and swept (1 to 26 over a 180-day course) because manufacture is finite -- a 14-day
expansion per dose means 26 weekly doses need either 26 collections or a cryopreserved bank,
and no canine study reports post-thaw recovery for this product, so the cap is swept rather
than assumed away. Per-encounter lethality is held at the assay's peak for the whole course:
effector EXHAUSTION is not modelled, which is the clearest remaining optimism in this module. The saturation form is a
modelling choice, not a measured rate law.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

import numpy as np

from canine_onc.escape.escape_flux import (
    FLUX_SWEEP_RANGES,
    FluxRates,
    build_flux_generator,
    flux_initial_condition,
    flux_state_labels,
)
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.nk_effector_arm import (
    CANINE_NK_KILL_FRACTIONS,
    peak_kill_per_day,
)
from canine_onc.escape.program_simulation import Arm

#: Mean and SD of the 14-day autologous canine NK expansion yield, PMID 29254507.
MANUFACTURED_DOSE_MEAN_CELLS: float = 258.9e6
MANUFACTURED_DOSE_SD_CELLS: float = 76.1e6
#: Mean and SD of the fold expansion over the same 14 days, same source.
EXPANSION_FOLD_MEAN: float = 19.0
EXPANSION_FOLD_SD: float = 8.6
EXPANSION_DAYS: float = 14.0

#: Manufactured dose swept over mean +/- 2 SD.
DOSE_SWEEP_CELLS: tuple[float, float] = (
    MANUFACTURED_DOSE_MEAN_CELLS - 2.0 * MANUFACTURED_DOSE_SD_CELLS,
    MANUFACTURED_DOSE_MEAN_CELLS + 2.0 * MANUFACTURED_DOSE_SD_CELLS,
)

#: Effector-to-target ratios the canine kill fractions were measured at.
MEASURED_RATIOS: dict[str, float] = {
    "NK 40:1 (PMID 41761154)": 40.0,
    "NK 20:1 (PMID 41761154)": 20.0,
    "CIK 10:1 (PMID 42526683)": 10.0,
}

#: Assay durations the lysis fractions are read over, as elsewhere in this package.
ASSAY_DURATION_SWEEP_DAYS: tuple[float, float] = (1.0 / 24.0, 1.0)

#: Presenting burden this package uses for canine multicentric lymphoma.
PRESENTING_BURDEN_CELLS: float = 1e11


def serial_killing_capacity(
    *, kill_fraction: float, effector_target_ratio: float, assay_days: float
) -> float:
    """Targets killed per effector per day, from a specific-lysis measurement.

    At effector-to-target ratio ``R`` over ``t`` days, specific lysis ``f`` means ``f*T``
    targets died while ``R*T`` effectors were present, so each effector killed ``f/R``
    targets, i.e. ``f/(R*t)`` per day. This is a LOWER bound on capacity whenever the
    assay was in effector excess, because effectors with no target left to engage deflate
    the quotient -- which is why the 10:1 measurement yields a higher capacity than the
    40:1 one.
    """
    if not 0.0 <= kill_fraction < 1.0:
        raise ValueError("kill fraction must lie in [0, 1)")
    if effector_target_ratio <= 0.0 or assay_days <= 0.0:
        raise ValueError("ratio and assay duration must be positive")
    return kill_fraction / (effector_target_ratio * assay_days)


def measured_serial_capacities() -> dict[str, dict[str, float]]:
    """Serial capacity for every canine measurement, at both ends of the duration sweep."""
    out: dict[str, dict[str, float]] = {}
    for name, fraction in CANINE_NK_KILL_FRACTIONS.items():
        ratio = MEASURED_RATIOS[name]
        out[name] = {
            "kill_fraction": fraction,
            "effector_target_ratio": ratio,
            "capacity_at_one_day": serial_killing_capacity(
                kill_fraction=fraction,
                effector_target_ratio=ratio,
                assay_days=ASSAY_DURATION_SWEEP_DAYS[1],
            ),
            "capacity_at_one_hour": serial_killing_capacity(
                kill_fraction=fraction,
                effector_target_ratio=ratio,
                assay_days=ASSAY_DURATION_SWEEP_DAYS[0],
            ),
        }
    return out


#: Range of derived serial capacities across all three measurements and the duration sweep.
CAPACITY_SWEEP_PER_DAY: tuple[float, float] = (0.0245, 1.476)


def the_in_vitro_ratio_is_unreachable_in_vivo(
    *, burden: float = PRESENTING_BURDEN_CELLS, dose: float = MANUFACTURED_DOSE_MEAN_CELLS
) -> dict:
    """The arithmetic that invalidates a constant-rate reading of the assays."""
    achievable = dose / burden
    lowest_measured = min(MEASURED_RATIOS.values())
    return {
        "manufactured_dose_cells": dose,
        "presenting_burden_cells": burden,
        "achievable_effector_target_ratio": achievable,
        "lowest_measured_ratio": lowest_measured,
        "fold_below_lowest_measured_ratio": lowest_measured / achievable,
        "the_error": (
            "reports 072-077 priced the added arm at a constant rate read off a 40:1 assay "
            "and applied it at 0.0026:1. A rate measured in effector excess does not "
            "transfer to effector scarcity, because the quantity that is conserved is the "
            "kill FLUX (capacity times effector number), not the per-capita rate."
        ),
        "what_replaces_it": (
            "a two-regime law bounded by the same measurements: effector-limited flux "
            "capacity*E at high burden, per-capita saturation at the assay's own peak rate "
            "at low burden."
        ),
    }


def crossover_burden(
    *, capacity_per_day: float, effector_cells: float, required_rate_per_day: float
) -> float:
    """Burden below which an effector-limited arm supplies the required per-capita rate."""
    if required_rate_per_day <= 0.0:
        raise ValueError("required rate must be positive")
    return capacity_per_day * effector_cells / required_rate_per_day


def debulking_logs_required(
    *,
    required_rate_per_day: float,
    burden: float = PRESENTING_BURDEN_CELLS,
) -> dict:
    """How many logs the other arms must supply before the effector arm can take over."""
    rows: list[dict] = []
    for cap_label, capacity in (
        ("slowest_derived", CAPACITY_SWEEP_PER_DAY[0]),
        ("fastest_derived", CAPACITY_SWEEP_PER_DAY[1]),
    ):
        for dose_label, dose in (
            ("mean_minus_2sd", DOSE_SWEEP_CELLS[0]),
            ("mean", MANUFACTURED_DOSE_MEAN_CELLS),
            ("mean_plus_2sd", DOSE_SWEEP_CELLS[1]),
        ):
            cross = crossover_burden(
                capacity_per_day=capacity,
                effector_cells=dose,
                required_rate_per_day=required_rate_per_day,
            )
            rows.append(
                {
                    "capacity": cap_label,
                    "dose": dose_label,
                    "kill_flux_cells_per_day": capacity * dose,
                    "crossover_burden_cells": cross,
                    "logs_of_debulking_required": math.log10(max(burden / cross, 1.0)),
                }
            )
    logs = [row["logs_of_debulking_required"] for row in rows]
    return {
        "rows": tuple(rows),
        "min_logs_required": min(logs),
        "max_logs_required": max(logs),
        "the_arm_is_consolidation_not_induction": min(logs) > 0.0,
        "the_coupling_runs_the_wrong_way": (
            "in the corners that were already failing -- antigen loss, where the other arms "
            "are defeated -- the burden GROWS, so the effector's per-capita rate FALLS. The "
            "constant-rate model could not express that feedback."
        ),
    }


@dataclass(frozen=True)
class EffectorProduct:
    """A repeat-dosed cell-therapy product, priced by manufacture rather than by assay ratio.

    ``serial_capacity_per_day`` is targets killed per effector per day (derived, see
    ``serial_killing_capacity``); ``peak_per_capita_per_day`` is the assay's own maximum
    per-capita kill rate, which bounds the target-limited regime.
    """

    name: str
    dose_cells: float
    serial_capacity_per_day: float
    peak_per_capita_per_day: float
    dosing_interval_days: float = 7.0
    in_vivo_half_life_days: float = 7.0
    per_dose_engraftment: float = 1.0
    cns_access: float = 1.0
    adherent_retention: float = 0.80
    max_doses: int = 26

    def __post_init__(self) -> None:
        if self.max_doses < 1:
            raise ValueError("at least one dose must be given")
        if self.dose_cells <= 0.0:
            raise ValueError("dose must be positive")
        if self.serial_capacity_per_day <= 0.0 or self.peak_per_capita_per_day <= 0.0:
            raise ValueError("capacity and peak rate must be positive")
        if self.dosing_interval_days <= 0.0 or self.in_vivo_half_life_days <= 0.0:
            raise ValueError("interval and half-life must be positive")
        if not 0.0 < self.per_dose_engraftment <= 1.0:
            raise ValueError("per-dose engraftment must lie in (0, 1]")
        if not 0.0 <= self.cns_access <= 1.0:
            raise ValueError("CNS access must lie in [0, 1]")
        if not 0.0 <= self.adherent_retention <= 1.0:
            raise ValueError("adherent retention must lie in [0, 1]")

    def effector_cells_at(self, t_days: float) -> float:
        """Effector number at time t: pulsed doses, geometric attenuation, exponential decay."""
        if t_days < 0.0:
            return 0.0
        total = 0.0
        decay = math.log(2.0) / self.in_vivo_half_life_days
        k = 0
        while k * self.dosing_interval_days <= t_days and k < self.max_doses:
            age = t_days - k * self.dosing_interval_days
            total += (
                self.dose_cells * self.per_dose_engraftment**k * math.exp(-decay * age)
            )
            k += 1
        return total


def effector_kill_flux(
    *,
    capacity_per_day: float,
    effector_cells: float,
    peak_per_capita_per_day: float,
    accessible_burden: float,
) -> float:
    """Two-regime kill flux in cells per day, bounded by both measurements.

    ``F = (cE)(pW) / (cE + pW)``. For large accessible burden ``W`` this tends to the
    effector-limited flux ``cE``, which is burden-independent; for small ``W`` it tends to
    ``pW``, i.e. a per-capita rate saturating at the assay's own peak. It is bounded above
    by both, which is what keeps the per-capita rate finite as the burden vanishes.
    """
    if effector_cells <= 0.0 or accessible_burden <= 0.0:
        return 0.0
    effector_limited = capacity_per_day * effector_cells
    target_limited = peak_per_capita_per_day * accessible_burden
    return effector_limited * target_limited / (effector_limited + target_limited)


@dataclass(frozen=True)
class CoupledResult:
    """Outcome of a burden-coupled solve."""

    states_seeded: int
    residual_by_state: dict[str, float]
    total_residual: float
    all_states_below_one_cell: bool
    integrated_divisions: float
    expected_double_escapees_generated: float
    generated_escapees_below_one: bool
    closes: bool
    dominant_state: str
    dominant_count: float
    peak_effector_cells: float
    min_effector_per_capita_rate: float
    max_effector_per_capita_rate: float


def _access_weights(product: EffectorProduct) -> np.ndarray:
    """Per-state accessibility of the effector: CNS penetration and adherent shelter only.

    The effector is antigen-independent, resistance-independent, MOMP-independent and
    kills non-cycling cells, so none of those traits attenuate it -- the same profile
    ``combination_closure_search.nk_arm_at_persistence`` uses.
    """
    weights = []
    for label in flux_state_labels():
        w = 1.0
        if label.startswith("CNS:"):
            w *= product.cns_access
        if "adherent" in label:
            w *= product.adherent_retention
        weights.append(w)
    return np.asarray(weights, dtype=float)


def simulate_with_coupled_effector(
    arms: tuple[Arm, ...],
    product: EffectorProduct,
    rates: FluxRates | None = None,
    *,
    days: float = 180.0,
    initial_cells: float = PRESENTING_BURDEN_CELLS,
    growth_per_day: float = LYMPHOMA_BAR_PER_DAY,
    momp_retention: float = 0.50,
    resistant_fraction: float = 0.03,
    cns_seeding_fraction: float = 1e-4,
    step_days: float = 0.02,
) -> CoupledResult:
    """Solve the 64-state flux system with a burden-coupled effector term.

    The constant-rate arms go into the linear generator exactly as in ``simulate_with_flux``.
    The effector is NOT an arm: its removal is a total flux distributed over the states it
    can reach, in proportion to their abundance, so the per-capita rate it imposes is an
    output of the solve rather than an input to it. That makes the system nonlinear, so a
    matrix exponential no longer applies and the integration is explicit RK4.
    """
    r = rates or FluxRates()
    a = build_flux_generator(
        arms, r, growth_per_day=growth_per_day, momp_retention=momp_retention
    )
    n = a.shape[0] - 1
    x, seeded = flux_initial_condition(
        r,
        initial_cells=initial_cells,
        resistant_fraction=resistant_fraction,
        cns_seeding_fraction=cns_seeding_fraction,
    )
    weights = _access_weights(product)
    peak_effectors = 0.0
    min_rate = math.inf
    max_rate = 0.0

    def deriv(t: float, state: np.ndarray) -> np.ndarray:
        nonlocal peak_effectors, min_rate, max_rate
        out = a @ state
        cells = np.maximum(state[:n], 0.0)
        accessible = float(cells @ weights)
        effectors = product.effector_cells_at(t)
        peak_effectors = max(peak_effectors, effectors)
        flux = effector_kill_flux(
            capacity_per_day=product.serial_capacity_per_day,
            effector_cells=effectors,
            peak_per_capita_per_day=product.peak_per_capita_per_day,
            accessible_burden=accessible,
        )
        if flux > 0.0 and accessible > 0.0:
            per_capita = flux / accessible
            min_rate = min(min_rate, per_capita)
            max_rate = max(max_rate, per_capita)
            out[:n] -= cells * weights * per_capita
        return out

    steps = max(1, round(days / step_days))
    h = days / steps
    t = 0.0
    for _ in range(steps):
        k1 = deriv(t, x)
        k2 = deriv(t + 0.5 * h, x + 0.5 * h * k1)
        k3 = deriv(t + 0.5 * h, x + 0.5 * h * k2)
        k4 = deriv(t + h, x + h * k3)
        x = x + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        x = np.maximum(x, 0.0)
        t += h

    residual = {label: float(x[i]) for i, label in enumerate(flux_state_labels())}
    divisions = float(max(x[n], 0.0))
    generated = divisions * (r.mu_antigen**2) * r.mu_resistance
    total = float(sum(residual.values()))
    dominant = max(residual.items(), key=lambda kv: kv[1])
    below_one = all(v < 1.0 for v in residual.values())
    generated_ok = generated < 1.0
    return CoupledResult(
        states_seeded=seeded,
        residual_by_state=residual,
        total_residual=total,
        all_states_below_one_cell=below_one,
        integrated_divisions=divisions,
        expected_double_escapees_generated=generated,
        generated_escapees_below_one=generated_ok,
        closes=below_one and generated_ok,
        dominant_state=dominant[0],
        dominant_count=dominant[1],
        peak_effector_cells=peak_effectors,
        min_effector_per_capita_rate=0.0 if min_rate is math.inf else min_rate,
        max_effector_per_capita_rate=max_rate,
    )


def measured_product(
    *,
    which: str = "CIK 10:1 (PMID 42526683)",
    assay_days: float = 1.0,
    dose_cells: float = MANUFACTURED_DOSE_MEAN_CELLS,
    **kwargs: float,
) -> EffectorProduct:
    """Build the product from a named canine measurement and the measured manufacturing yield."""
    fraction = CANINE_NK_KILL_FRACTIONS[which]
    return EffectorProduct(
        name=f"{which}@{assay_days}d",
        dose_cells=dose_cells,
        serial_capacity_per_day=serial_killing_capacity(
            kill_fraction=fraction,
            effector_target_ratio=MEASURED_RATIOS[which],
            assay_days=assay_days,
        ),
        peak_per_capita_per_day=peak_kill_per_day(fraction, assay_days),
        **kwargs,  # type: ignore[arg-type]
    )


#: The four quantities the coupled model adds on top of ``FLUX_SWEEP_RANGES``.
COUPLING_SWEEP_RANGES: dict[str, tuple[float, float, str]] = {
    "dose_cells": (DOSE_SWEEP_CELLS[0], DOSE_SWEEP_CELLS[1], "linear"),
    "serial_capacity_per_day": (CAPACITY_SWEEP_PER_DAY[0], CAPACITY_SWEEP_PER_DAY[1], "log"),
    "in_vivo_half_life_days": (1.0, 30.0, "log"),
    "per_dose_engraftment": (0.50, 1.0, "linear"),
    "max_doses": (1.0, 26.0, "linear"),
}


def sweep_coupled_closure(
    arms: tuple[Arm, ...],
    *,
    draws: int = 200,
    seed: int = 0,
    days: float = 180.0,
    step_days: float = 0.05,
    assay_days: float = 1.0,
    which: str = "CIK 10:1 (PMID 42526683)",
) -> dict:
    """Sweep the twelve flux quantities AND the four coupling quantities together."""
    rng = random.Random(seed)
    closing = 0
    worst_residual = 0.0
    worst_state = ""
    for _ in range(draws):
        drawn: dict[str, float] = {}
        for name, (lo, hi, scale) in {**FLUX_SWEEP_RANGES, **COUPLING_SWEEP_RANGES}.items():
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
        product = EffectorProduct(
            name=which,
            dose_cells=drawn["dose_cells"],
            serial_capacity_per_day=drawn["serial_capacity_per_day"],
            peak_per_capita_per_day=peak_kill_per_day(
                CANINE_NK_KILL_FRACTIONS[which], assay_days
            ),
            in_vivo_half_life_days=drawn["in_vivo_half_life_days"],
            per_dose_engraftment=drawn["per_dose_engraftment"],
            max_doses=max(1, int(drawn["max_doses"])),
        )
        result = simulate_with_coupled_effector(
            arms,
            product,
            rates,
            days=days,
            step_days=step_days,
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
        "draws": draws,
        "n_closing": closing,
        "closing_fraction": closing / draws,
        "verdict": verdict,
        "worst_residual": worst_residual,
        "worst_state": worst_state,
        "swept_quantities": tuple({**FLUX_SWEEP_RANGES, **COUPLING_SWEEP_RANGES}),
    }

def sweep_coupled_closure_conditioned(
    arms: tuple[Arm, ...],
    *,
    conditions: dict[str, float],
    draws: int = 2000,
    seed: int = 0,
    days: float = 180.0,
    step_days: float = 0.05,
    assay_days: float = 1.0,
    which: str = "CIK 10:1 (PMID 42526683)",
) -> dict:
    """Sweep every quantity EXCEPT the ones pinned in ``conditions``.

    Conditioning is how a sensitive cell is turned into a conditional statement: a cell
    that closes unanimously once a quantity is pinned says what would have to be true,
    which is the useful form of a non-unanimous result.
    """
    ranges = {**FLUX_SWEEP_RANGES, **COUPLING_SWEEP_RANGES}
    unknown = set(conditions) - set(ranges)
    if unknown:
        raise ValueError(f"not swept quantities: {sorted(unknown)}")
    rng = random.Random(seed)
    closing = 0
    worst_residual = 0.0
    worst_state = ""
    for _ in range(draws):
        drawn: dict[str, float] = {}
        for name, (lo, hi, scale) in ranges.items():
            if name in conditions:
                drawn[name] = conditions[name]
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
        product = EffectorProduct(
            name=which,
            dose_cells=drawn["dose_cells"],
            serial_capacity_per_day=drawn["serial_capacity_per_day"],
            peak_per_capita_per_day=peak_kill_per_day(
                CANINE_NK_KILL_FRACTIONS[which], assay_days
            ),
            in_vivo_half_life_days=drawn["in_vivo_half_life_days"],
            per_dose_engraftment=drawn["per_dose_engraftment"],
            max_doses=max(1, int(drawn["max_doses"])),
        )
        result = simulate_with_coupled_effector(
            arms,
            product,
            rates,
            days=days,
            step_days=step_days,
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
        "conditions": dict(conditions),
        "draws": draws,
        "n_closing": closing,
        "closing_fraction": closing / draws,
        "verdict": verdict,
        "worst_residual": worst_residual,
        "worst_state": worst_state,
    }


#: Closing fraction of the burden-coupled model over all seventeen swept quantities,
#: at 2,000 draws. The constant-rate model of report 076 closed 20,000/20,000; pricing the
#: same measured product by manufacture rather than by assay ratio makes it sensitive.
COUPLED_CLOSING_FRACTION: float = 0.94050

#: Closing fraction with the FULL 26-dose weekly course AND a 7-day in-vivo half-life
#: pinned, every other quantity swept, verified at 20,000 draws: 19,997/20,000. At 2,000
#: draws the same cell read 2,000/2,000 -- the rule-of-three failure report 077 documented,
#: caught a second time in a new module. No condition tested here closes at verified
#: resolution, and the residual that survives sits in the CNS adherent compartment.
COUPLED_BEST_CASE_CLOSING_FRACTION: float = 0.999850
COUPLED_BEST_CASE_WORST_RESIDUAL_CELLS: float = 67807.98575972981


def the_constant_rate_arm_was_an_overstatement() -> dict:
    """State the correction to reports 072-077 plainly, with both numbers.

    Not a retraction of the flux model -- that model closes 20,000/20,000 and still does.
    A correction to how its added arm was PRICED: a constant per-capita rate read off a
    40:1 assay is not deliverable at the 0.0026:1 ratio a dog's manufactured dose affords,
    and it silently assumed the effector was present for the whole 180-day course.
    """
    return {
        "constant_rate_verdict": "ROBUSTLY_CLOSED (20000/20000, report 076)",
        "burden_coupled_verdict": "PARAMETER_SENSITIVE",
        "burden_coupled_closing_fraction": COUPLED_CLOSING_FRACTION,
        "what_changed": (
            "the arm is no longer a constant per-capita rate. Its kill FLUX is "
            "capacity times effector number, so the per-capita rate it imposes falls as "
            "1/burden in the effector-limited regime and saturates at the assay's peak "
            "only once the burden is small."
        ),
        "the_dominant_discriminator": "max_doses",
        "dose_size_barely_discriminates": (
            "median manufactured dose is 2.57e8 in closing draws and 2.52e8 in failing "
            "ones, a ratio of 0.98 -- the size of each dose is nearly irrelevant, because "
            "in the saturated regime the rate is capped by the assay peak and in the "
            "effector-limited regime a four-fold dose change does not bridge a 3.6-log gap."
        ),
        "what_does_discriminate": (
            "temporal coverage. Median doses given is 13.6 in closing draws against 3.7 in "
            "failing ones (ratio 0.27), in-vivo half-life 5.72 d against 1.84 d (0.32), and "
            "derived serial capacity 0.198 against 0.058 per day (0.29). An unopposed window "
            "is what lets the antigen-negative clone regrow: it nets +0.0597/day against the "
            "two arms independent of both antigen loss and resistance."
        ),
        "the_failing_corner": "systemic:chemo_resistant+antigen_negative+adherent",
        "best_case_closing_fraction": COUPLED_BEST_CASE_CLOSING_FRACTION,
        "best_case_worst_residual_cells": COUPLED_BEST_CASE_WORST_RESIDUAL_CELLS,
        "even_the_best_case_is_not_unanimous": (
            "pinning the full 26-dose weekly course AND a 7-day in-vivo half-life and "
            "sweeping everything else gives 19,997/20,000 at verified resolution, with "
            "67,808 cells left in CNS:chemo_resistant+adherent+plastic. At 2,000 draws the "
            "same cell read 2,000/2,000, which is the rule-of-three failure report 077 "
            "documented, caught a second time here. NO condition tested in this module "
            "closes at verified resolution."
        ),
        "the_surviving_residual_moved": (
            "from the antigen-loss corner to the CNS adherent compartment -- report 072's "
            "delivery problem, not report 073's escape problem. Full temporal coverage "
            "converts an escape failure into a compartment failure; it does not remove it."
        ),
        "ledger_effect": "none -- L4 was OPEN and stays OPEN; this makes it harder, not easier",
    }
