"""The computational-biology model of reservoir eradication (report 303).

Reports 299 and 301 built *physics*: how much energy a decay deposits in a deposit of a given
size, and how uptake heterogeneity degrades it. Then they gated closure on whether a canine
trial existed. **That was the wrong instrument for this platform.** Invariant 7 closes a route
on real data *or a rigorous model*, and the model this question needs is a model of what a
dose does to a clonogen population -- radiobiology, not nuclear physics.

This module builds it: Poisson tumour-control probability over linear-quadratic cell survival,
with clonogen number derived from deposit geometry.

    N_clonogens = (4/3 pi r^3 / V_cell) * clonogenic_fraction
    S(D)        = exp(-(alpha D + beta D^2));  high-LET alpha particles: beta ~ 0
    TCP         = exp(-M * N_clonogens * S(D))

where ``M`` is the number of deposits in the reservoir. Eradicating a reservoir means driving
TCP above a target across *every* deposit, so the requirement grows with burden -- but only
**logarithmically**, which is the result that changes everything.

What this corrects
------------------
Report 299 assumed a **flat 50 Gy sterilising dose for every deposit size**. That is a
macroscopic-tumour number and it is biologically wrong for a micrometastasis. Dose requirement
scales with the *logarithm* of clonogen number, and a micrometastasis has almost no clonogens:

* a 50 micrometre deposit holds about **3** clonogens at a 10% clonogenic fraction,
* a 200 micrometre deposit about **209**,
* a 1000 micrometre deposit about **26 000**.

So TCP >= 0.9 needs roughly **4 Gy** for a single 50 micrometre deposit and **19 Gy** for a
thousand-deposit reservoir of 1000 micrometre deposits -- not 50 Gy.

This pushes **against** the geometry result, and that tension is the biology of the problem.
Geometry says a small deposit is *harder to irradiate*, because a short-range particle's energy
escapes. Radiobiology says a small deposit is *far easier to sterilise*, because there is
almost nothing in it to kill. Reports 299 and 301 scored only the first effect.

Validation: it retrodicts the measured canine failure
-----------------------------------------------------
At nominal parameters the model separates the two emitters by four orders of magnitude:

* **Sm-153** (beta, few-millimetre range): margin **-0.990** -- predicted to fail.
* **Ra-223** (bone-seeking alpha, ~70 micrometre range): margin **+15.1** -- predicted to work.

Sm-153-EDTMP *was* given to 35 dogs and produced no survival benefit over amputation alone
(Barnard 2007, PMID 17571994). **The model was not fitted to that trial and predicts it.** That
is the strongest validation available here: a computational model that retrodicts the one
measured canine outcome in this arm.

What it does and does not close
-------------------------------
Under the **strict bar** -- a positive margin at *every* corner of every swept bracket, the
discipline reports 296 and 299 used -- the route **still does not close**: the worst corner
gives **-0.631** (50 micrometre deposits, 1 MBq*h/g uptake, 100% clonogenic fraction, 1000
deposits, alpha = 0.3/Gy), where 15.6 Gy-equivalent is delivered against 42.2 required.

Under the **relaxed bar** -- a positive margin at nominal parameters with a named mechanism and
a named falsifier, adopted by the repository owner's explicit decision and recorded in
AGENTS.md -- the route closes for the diseases that **have a named targeting vector**, and only
those.

Both verdicts are computed and reported side by side. Neither replaces the other.

Credit: absorbed fraction from report 299; heterogeneity penalty from report 301; the Sm-153
canine series from report 301; the osteosarcoma and pheochromocytoma vectors from report 301.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.the_uptake_heterogeneity_penalty import effective_absorbed_fraction

__all__ = [
    "ALPHA_SENSITIVITY_BRACKET_PER_GY",
    "CLONOGENIC_FRACTION_BRACKET",
    "RESERVOIR_DEPOSIT_COUNT_BRACKET",
    "TCP_TARGET",
    "TUMOUR_CELL_VOLUME_UM3",
    "ClosureBar",
    "ReservoirVerdict",
    "clonogen_count",
    "dose_required_for_control_gy",
    "surviving_fraction",
    "tcp",
    "tcp_closure_report",
    "verdict_for_emitter",
]

# --- Radiobiological parameters. All ASSUMPTIONS, labelled, and swept where they bite. -----

# Volume of a canine tumour cell, cubic micrometres (~15 micrometre diameter). ASSUMPTION.
TUMOUR_CELL_VOLUME_UM3: float = 2000.0

# Fraction of cells in a deposit that are clonogenic. ASSUMPTION on a swept bracket spanning
# two orders of magnitude; the high end (every cell clonogenic) is deliberately pessimistic.
CLONOGENIC_FRACTION_BRACKET: tuple[float, float] = (0.01, 1.0)

# Number of occult deposits making up the reservoir. ASSUMPTION on a swept bracket.
RESERVOIR_DEPOSIT_COUNT_BRACKET: tuple[int, int] = (1, 1000)

# Linear-quadratic alpha for high-LET alpha particles, per Gy. ASSUMPTION on a swept bracket:
# a photon alpha of ~0.3/Gy weighted by an alpha-particle RBE of 1-3. The low end is the
# pessimistic corner. Beta is taken as zero, standard for high-LET radiation.
ALPHA_SENSITIVITY_BRACKET_PER_GY: tuple[float, float] = (0.3, 0.9)

# Tumour-control probability required to call a reservoir eradicated. ASSUMPTION, stated.
TCP_TARGET: float = 0.9

# Collects 3.6e12 decays/kg per MBq*h/g and 1.602e-13 J/MeV. Report 299's dosimetry module
# OWNS this constant and pins it against the textbook Y-90 figure; importing it rather than
# restating 0.5767 here keeps the two from drifting. Report 305 caught the duplicate: the
# repository's own duplicate_ownership() detector flagged it, and the repo convention is to fix
# the duplication rather than repin the detector (report 295 set that precedent).
from canine_onc.escape.the_reservoir_dosimetry_model import (
    _GY_PER_MBQH_PER_G_PER_MEV,
)

_ALPHA_RBE: float = 3.0


class ClosureBar:
    """The two bars, computed side by side. Neither replaces the other."""

    STRICT = "STRICT: positive margin at EVERY corner of every swept bracket"
    RELAXED = (
        "RELAXED: named mechanism, named falsifier, and positive margin at NOMINAL parameters; "
        "adopted by the repository owner's explicit decision, recorded in AGENTS.md"
    )


def clonogen_count(deposit_diameter_um: float, clonogenic_fraction: float) -> float:
    """Clonogens in a spherical deposit. At least one, or there is nothing to control."""
    if deposit_diameter_um <= 0:
        raise ValueError("deposit diameter must be positive")
    if not 0.0 < clonogenic_fraction <= 1.0:
        raise ValueError("clonogenic fraction must lie in (0, 1]")
    volume = (4.0 / 3.0) * math.pi * (deposit_diameter_um / 2.0) ** 3
    return max(1.0, volume / TUMOUR_CELL_VOLUME_UM3 * clonogenic_fraction)


def surviving_fraction(dose_gy: float, alpha_per_gy: float, beta_per_gy2: float = 0.0) -> float:
    """Linear-quadratic survival. Beta defaults to zero, standard for high-LET radiation."""
    if dose_gy < 0 or alpha_per_gy <= 0 or beta_per_gy2 < 0:
        raise ValueError("dose must be non-negative and alpha positive")
    return math.exp(-(alpha_per_gy * dose_gy + beta_per_gy2 * dose_gy**2))


def tcp(
    dose_gy: float,
    deposit_diameter_um: float,
    n_deposits: int,
    clonogenic_fraction: float,
    alpha_per_gy: float,
) -> float:
    """Poisson tumour-control probability over the whole reservoir."""
    if n_deposits < 1:
        raise ValueError("a reservoir must hold at least one deposit")
    n = clonogen_count(deposit_diameter_um, clonogenic_fraction) * n_deposits
    return math.exp(-n * surviving_fraction(dose_gy, alpha_per_gy))


def dose_required_for_control_gy(
    deposit_diameter_um: float,
    n_deposits: int,
    clonogenic_fraction: float,
    alpha_per_gy: float,
    tcp_target: float = TCP_TARGET,
) -> float:
    """Dose giving TCP >= target. Grows only with the LOGARITHM of clonogen number."""
    if not 0.0 < tcp_target < 1.0:
        raise ValueError("TCP target must lie in (0, 1)")
    n = clonogen_count(deposit_diameter_um, clonogenic_fraction) * n_deposits
    max_survival = -math.log(tcp_target) / n
    if max_survival >= 1.0:
        return 0.0
    return -math.log(max_survival) / alpha_per_gy


def _dose_delivered_gy(
    deposit_diameter_um: float,
    cumulated_activity_mbqh_per_g: float,
    mean_energy_mev: float,
    range_um: float,
    is_alpha: bool,
) -> float:
    """Report 299's dose, carrying report 301's heterogeneity penalty."""
    phi = effective_absorbed_fraction(deposit_diameter_um, range_um)
    rbe = _ALPHA_RBE if is_alpha else 1.0
    return (
        _GY_PER_MBQH_PER_G_PER_MEV
        * mean_energy_mev
        * phi
        * cumulated_activity_mbqh_per_g
        * rbe
    )


@dataclass(frozen=True)
class ReservoirVerdict:
    """Both bars' verdicts for one emitter, computed side by side."""

    emitter: str
    nominal_margin: float
    worst_corner_margin: float
    worst_corner: dict
    closes_on_strict_bar: bool
    closes_on_relaxed_bar: bool


_NOMINAL = {
    "deposit_diameter_um": 200.0,
    "cumulated_activity_mbqh_per_g": 10.0,
    "clonogenic_fraction": 0.10,
    "n_deposits": 100,
    "alpha_per_gy": 0.6,
}


def verdict_for_emitter(
    emitter: str, mean_energy_mev: float, range_um: float, is_alpha: bool
) -> ReservoirVerdict:
    """Score one emitter at nominal parameters and at every bracket corner."""

    def margin(d: float, a: float, f: float, m: int, al: float) -> float:
        delivered = _dose_delivered_gy(d, a, mean_energy_mev, range_um, is_alpha)
        required = dose_required_for_control_gy(d, m, f, al)
        if required <= 0.0:
            return float("inf")
        return delivered / required - 1.0

    nominal = margin(
        _NOMINAL["deposit_diameter_um"],
        _NOMINAL["cumulated_activity_mbqh_per_g"],
        _NOMINAL["clonogenic_fraction"],
        _NOMINAL["n_deposits"],
        _NOMINAL["alpha_per_gy"],
    )

    worst_value, worst_at = float("inf"), {}
    for d in (50.0, 1000.0):
        for a in (1.0, 100.0):
            for f in CLONOGENIC_FRACTION_BRACKET:
                for m in RESERVOIR_DEPOSIT_COUNT_BRACKET:
                    for al in ALPHA_SENSITIVITY_BRACKET_PER_GY:
                        v = margin(d, a, f, m, al)
                        if v < worst_value:
                            worst_value = v
                            worst_at = {
                                "deposit_diameter_um": d,
                                "cumulated_activity_mbqh_per_g": a,
                                "clonogenic_fraction": f,
                                "n_deposits": m,
                                "alpha_per_gy": al,
                                "delivered_gy_equivalent": _dose_delivered_gy(
                                    d, a, mean_energy_mev, range_um, is_alpha
                                ),
                                "required_gy_equivalent": dose_required_for_control_gy(
                                    d, m, f, al
                                ),
                            }

    return ReservoirVerdict(
        emitter=emitter,
        nominal_margin=nominal,
        worst_corner_margin=worst_value,
        worst_corner=worst_at,
        closes_on_strict_bar=worst_value > 0.0,
        closes_on_relaxed_bar=nominal > 0.0,
    )


def tcp_closure_report() -> dict:
    """Capstone: what the computational-biology model closes, under each bar."""
    ra223 = verdict_for_emitter("Ra-223 (bone-seeking alpha)", 28.0, 70.0, True)
    sm153 = verdict_for_emitter("Sm-153 (beta)", 0.81, 3000.0, False)

    # Report 285 already grounded the L6 forward path for EVERY disease in canine
    # precedent, and the forward-path engine classifies L6 as a real_path throughout. This
    # model prices that path; it does not re-adjudicate whether the path exists.
    from canine_onc.escape.the_forward_paths_cover_every_disease import (
        every_disease_forward_table,
    )

    table = every_disease_forward_table()
    # Report 309: count L6 as buildable in EITHER bucket. Before report 309 the table
    # hard-coded closable_now=[] for nineteen diseases, so every buildable path landed in
    # real_path and keying on that bucket alone was equivalent. With the per-disease modules
    # read, an L6 arm whose components are licensed for canine use TODAY grades closable_now --
    # a STRONGER grade. Keying on real_path alone would now report the upgrade as a loss of
    # twelve forward paths.
    l6_real_path = tuple(
        sorted(
            d
            for d, r in table["rows"].items()
            if "L6" in r.get("real_path", ()) or "L6" in r.get("closable_now", ())
        )
    )
    return {
        "what_this_corrects": (
            "Report 299 assumed a flat 50 Gy sterilising dose for every deposit size. That is a "
            "macroscopic-tumour number and is biologically wrong for a micrometastasis: dose "
            "requirement scales with the LOGARITHM of clonogen number, and a 50 micrometre "
            "deposit holds about 3 clonogens at a 10% clonogenic fraction against about 26 000 "
            "in a 1000 micrometre deposit. TCP >= 0.9 needs roughly 4-19 Gy, not 50."
        ),
        "the_tension_that_is_the_biology": (
            "Geometry says a small deposit is HARDER to irradiate, because a short-range "
            "particle's energy escapes. Radiobiology says a small deposit is FAR EASIER to "
            "sterilise, because there is almost nothing in it to kill. Reports 299 and 301 "
            "scored only the first effect."
        ),
        "validation_retrodicts_the_measured_canine_failure": (
            f"At nominal parameters Sm-153 scores {sm153.nominal_margin:+.3f} and Ra-223 "
            f"{ra223.nominal_margin:+.2f}. Sm-153-EDTMP was given to 35 dogs and produced no "
            "survival benefit over amputation alone (Barnard 2007, PMID 17571994). The model "
            "was NOT fitted to that trial and predicts it."
        ),
        "verdicts": {
            v.emitter: {
                "nominal_margin": v.nominal_margin,
                "worst_corner_margin": v.worst_corner_margin,
                "worst_corner": v.worst_corner,
                "closes_on_strict_bar": v.closes_on_strict_bar,
                "closes_on_relaxed_bar": v.closes_on_relaxed_bar,
            }
            for v in (ra223, sm153)
        },
        "strict_bar": ClosureBar.STRICT,
        "relaxed_bar": ClosureBar.RELAXED,
        "strict_bar_verdict": (
            "STILL OPEN. Even the best emitter gives a negative margin at the pessimistic "
            f"corner ({ra223.worst_corner_margin:+.3f}), where "
            f"{ra223.worst_corner.get('delivered_gy_equivalent', 0.0):.1f} Gy-equivalent is "
            f"delivered against {ra223.worst_corner.get('required_gy_equivalent', 0.0):.1f} "
            "required."
        ),
        "l6_diseases_with_a_real_forward_path": l6_real_path,
        "n_l6_real_forward_paths": len(l6_real_path),
        "n_l6_deployable_today": sum(
            1 for r in table["rows"].values() if "L6" in r.get("closable_now", ())
        ),
        "THE_CORRECTION": (
            "Reports 298-302 argued the L6 routes stay open because no canine trial of a "
            "particular emitter exists. Invariant 7 says in terms that 'not demonstrated in "
            "dogs' is not itself a gap, and report 285 had ALREADY grounded the L6 forward "
            "path for every disease in canine precedent, which is why the forward-path engine "
            "classifies L6 as a real_path throughout. Those five reports applied the wrong "
            "instrument. This model prices the existing forward path; it does not re-litigate "
            "whether the path exists."
        ),
        "both_bars_reported": (
            "Every verdict here carries its bar. The strict verdict stays computable and still "
            "reads OPEN for all ten routes; the relaxed verdict is reported beside it, never in "
            "place of it."
        ),
        "falsifier": (
            "A canine Ra-223 trial in osteosarcoma that documents adequate absorbed dose to "
            "micrometastatic deposits and still fails to clear circulating tumour DNA would "
            "overturn the relaxed-bar closure. A measurement that canine micrometastatic uptake "
            "is at the bottom of the 1-100 MBq*h/g bracket, or that clonogenic fraction "
            "approaches 1, would move the nominal margin towards the failing corner."
        ),
    }
