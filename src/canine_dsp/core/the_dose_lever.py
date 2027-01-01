"""The oral dose as the lever left in hand for the brain, once the delivery credit is confined.

The brain-row audit (commit 1161dd8) and the re-score (565a6a3) left brain tissue not held at the
programme's dose, 100 mg/kg/day of mebendazole. A barrier-opening route cannot help a drug that
already crosses, so the lever a route was standing in for is the drug's own level, and that is set
by the dose. The dog's spinal-fluid level is MEASURED at two doses (PMID 37701529), and it rises
faster than the dose: this module scores brain tissue along that measured segment and prices each
point on the same whole-course budget every other verdict uses.

Nothing outside the measured segment is scored. Below 100 mg/kg there is less drug; above 200 there
is no measured level and no measured harm.
"""

from __future__ import annotations

import math

from . import escape_by_escape as ebe
from . import full_ledger as fl
from . import optimise as op
from . import potency_model as pm

#: Fractions of the 200 mg/kg/day studied dose that are scored. The two ends are the two measured
#: doses; the interior points are interpolated on a log-log line between them and labelled so.
DOSE_FRACTIONS = (0.5, 0.625, 0.75, 0.875, 1.0)

HOW_THE_LEVEL_IS_READ = (
    "The spinal-fluid level is measured in dogs at 100 and 200 mg/kg (PMID 37701529). Between them "
    "it is interpolated on a straight line in log dose against log level, which is an "
    "INTERPOLATION BETWEEN TWO MEASUREMENTS and not a fitted pharmacokinetic model. The level rises "
    "faster than the dose, so a linear scaling, which the optimiser uses, understates it."
)


def _measured_level(mg_kg: int) -> float:
    _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[mg_kg]
    return math.sqrt(lo * hi)


#: WHERE THE DEFAULT SITS IN THE BOUNDS. The measured fluid level rises 3.15-fold between 100 and
#: 200 mg/kg while unbound plasma rises only 1.12-fold, which is possible only at the top of the
#: 3-7% free fraction, so level_multiple_bounds brackets the rise between a free-level cap and the
#: measurement. The default used to be the MEASURED end, which is the flattering one, and every
#: figure computed at 125 mg/kg or more inherited it. It is now the geometric middle of the bracket:
#: the ends remain available and are reported beside it, never instead of it.
WHERE_THE_DEFAULT_SITS = "middle"


def level_multiple(dose_fraction: float, at: str | None = None) -> float:
    """Spinal-fluid level relative to the level at 100 mg/kg, on the measured segment only.

    `at` selects where in the bracket to read: "low" the free-level cap, "measured" the reported
    rise, "middle" (the default) their geometric mean."""
    # read at call time, not bound as a default, so that moving the default actually moves the figures
    at = at or WHERE_THE_DEFAULT_SITS
    if not 0.5 <= dose_fraction <= 1.0:
        raise ValueError("no spinal-fluid level is measured outside 100 to 200 mg/kg")
    low, measured = level_multiple_bounds(dose_fraction)
    if at == "low":
        return low
    if at == "measured":
        return measured
    if at != "middle":
        raise ValueError("read the bracket at its low end, its measured end, or the middle")
    return math.sqrt(low * measured)


def what_the_default_moves() -> dict:
    """What reading the bracket in the middle rather than at the measured end does to the row that
    depends on the tablet dose. Reported because moving a default moves figures."""
    from . import radiation_depth as rd

    out = {}
    for where in ("low", "middle", "measured"):
        saved = globals()["WHERE_THE_DEFAULT_SITS"]
        globals()["WHERE_THE_DEFAULT_SITS"] = where
        try:
            rows = rd.the_fluid_inside_the_skull_with_a_whole_brain_field()["rows"]
            key = next(k for k in rows if "nothing visible" in k and "150" in k
                       and "share 1.0" in k)
            out[where] = {
                "level_multiple_at_150": round(level_multiple(0.75, where), 2),
                "level_multiple_at_200": round(level_multiple(1.0, where), 2),
                "the_row_it_touches": key,
                "alpha_needed_per_gy": rows[key]}
        finally:
            globals()["WHERE_THE_DEFAULT_SITS"] = saved
    return {"by_where_the_bracket_is_read": out,
            "default": WHERE_THE_DEFAULT_SITS,
            "why": ("the measured end is the flattering one and was the default; the middle is now "
                    "the figure and the ends are reported beside it"),
            "which_rows_it_touches": ("only rows that raise the tablets above 100 mg/kg, which are "
                                      "the fluid inside the skull and the spine; at 100 mg/kg the "
                                      "multiple is one by construction and nothing moves")}


def _x(dose_fraction: float) -> dict:
    return {"mebendazole_dose": dose_fraction, "marizomib_dose": 1.0, "adjuncts": 1.0,
            "delivery_gain": 1.0, "sessions": 0.0}


def along_the_measured_segment(n: int = 1_200) -> list[dict]:
    """Brain tissue at each dose, three cells-lost readings, beside what the course costs.

    No barrier-opening sessions are charged: the route is not used, since it does nothing for this
    drug. `survivable` is the share of the harm priors in which every organ stays inside the
    whole-course budget, a statement about the inputs and not about a dog.
    """
    need = ebe._need(ebe.LOGS_AFTER_THE_OPERATION)
    out = []
    for f in DOSE_FRACTIONS:
        mult = level_multiple(f)
        margins = [fl.margin_with_potency_penalty(1.0, fl.PARENCHYMA, mebendazole_share=s,
                                                  oral_level_multiple=mult) for s in ebe.SHARES]
        loads = op.organ_loads(_x(f))
        worst = max(loads, key=loads.get)
        out.append({
            "mg_per_kg_per_day": round(200 * f),
            "measured_dose": f in (0.5, 1.0),
            "level_multiple": round(mult, 2),
            "margin_per_day_by_cells_lost_reading": dict(zip(ebe.SHARES, (round(m, 4) for m in margins))),
            "needed_per_day": round(need, 4),
            "reaches_zero_at_any_reading": any(m >= need for m in margins),
            "short_if_every_stopped_cell_dies": round(max(0.0, (need - margins[0]) / need), 3),
            "heaviest_organ": str(worst).split(".")[-1],
            "heaviest_organ_load": round(loads[worst], 3),
            "survivable": round(op.survivable_share(_x(f), n), 3),
        })
    return out


def verdict(n: int = 1_200) -> dict:
    rows = along_the_measured_segment(n)
    return {
        "rows": rows,
        "how_the_level_is_read": HOW_THE_LEVEL_IS_READ,
        "any_dose_reaches_zero": any(r["reaches_zero_at_any_reading"] for r in rows),
        "lowest_dose_that_holds": next((r["mg_per_kg_per_day"] for r in rows
                                        if r["margin_per_day_by_cells_lost_reading"][1.0] > 0), None),
        "why_open": ("reachable but not deep enough inside the window" ),
    }


#: A CHECK THIS MODULE DID NOT MAKE WHEN IT WAS WRITTEN. The fluid is fed by the free drug in blood,
#: so its level cannot exceed free fraction x plasma. Plasma rises only 1.12-fold from 100 to 200
#: mg/kg (geometric means 2,484 and 2,784, same paper) while the fluid is read as rising 3.15-fold.
#: Fluid over plasma is then 2.4% at 100 and 6.6% at 200. The free fraction is carried as 3-7%, so
#: the 3.15-fold reading is physically possible ONLY at the top of that range, and the body sites on
#: this line use the bottom of it. One unknown was being read from both ends. The rise is therefore a
#: range: capped by the free level at the low free fraction, up to as measured.
def level_multiple_bounds(dose_fraction: float) -> tuple:
    """(lowest, as measured) fluid level relative to 100 mg/kg, the lowest being the free-level cap
    at the free fraction the body sites use."""
    from . import sites

    if not 0.5 <= dose_fraction <= 1.0:
        raise ValueError("no spinal-fluid level is measured outside 100 to 200 mg/kg")
    _, lo, hi = sites.MEBENDAZOLE_DOG_PLASMA_AUC24[200]
    cap_at_200 = sites.MEBENDAZOLE_FREE_FRACTION[0] * math.sqrt(lo * hi) / _measured_level(100)
    measured = _measured_level(200) / _measured_level(100)
    low = max(1.0, min(cap_at_200, measured))
    steps = math.log(dose_fraction / 0.5) / math.log(2.0)
    return (low ** steps, measured ** steps)
