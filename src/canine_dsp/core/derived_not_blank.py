"""Rows that rested on "no measurement exists", derived instead of left blank.

The user's rule (2027-01-01): "Make sure you don't drop the computational aspect of options that
don't have direct numbers, even borrowed." An unmeasured quantity gets a derivation from the molecule
and from physics, a stated prior, a joint sweep, the verdict across it and the term that dominates.
Everything here is FORWARD or an input-uncertainty statement: it moves no in-hand count.

1. THE SECOND DRUG (navitoclax) IN THE FLUID. Calculated properties (ChEMBL CHEMBL443684): weight
   974.6, ALogP 8.83, polar surface 128 A2, two donors. Far outside what diffuses across the barrier
   into tissue. The fluid is different: it is secreted from plasma and sees the FREE level, which is
   its physical ceiling. The free fraction is tiny for a molecule like this, BUT THE IN-DISH EFFECT
   WAS ALSO MEASURED IN SERUM (10%), where the same binding applies. Under the free-drug rule the
   ratio of free level in the fluid to free level in the dish is
       (plasma total x entry) / (dish total x serum dilution)
   and the free fraction cancels. So the answer does not turn on the binding at all; it turns on the
   plasma level reached, the dish level used, and efflux at the fluid barrier.
2. THE DONOR IMMUNE EFFECT AFTER A GRAFT. This tumour is a cell of the blood-forming lineage, and a
   full graft replaces the recipient's blood-forming cells: that replacement IS donor cells killing
   host cells of this lineage, and its depth is what a chimerism assay reads. That gives a rate with
   a floor (the assay's sensitivity) rather than a blank.
"""
from __future__ import annotations

import math
import random

LN10 = math.log(10.0)

#: Priors. Each is a class range, labelled; none is a measurement in this disease.
PLASMA_TOTAL_UM = (1.0, 5.0)        # clinical phase 1 range for the class at tolerated doses, log-uniform
DISH_TOTAL_UM = (0.1, 1.0)          # range used for the pairing with an antimitotic in culture
SERUM_DILUTION_IN_THE_DISH = 10.0   # 10% serum
ENTRY_TO_THE_FLUID = (0.1, 1.0)     # 1.0 is the physical ceiling (free level in blood); efflux lowers it
DISH_EC50_OVER_DISH_LEVEL = (0.05, 1.0)   # how far up its curve the dish experiment sat


def _loguniform(rng: random.Random, lo: float, hi: float) -> float:
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def second_drug_in_the_fluid(n: int = 40_000, seed: int = 61) -> dict:
    """Fraction of the in-dish effect achieved in the fluid, as a distribution, and what drives it."""
    rng = random.Random(seed)
    draws, inputs = [], {"plasma level": [], "dish level": [], "entry to the fluid": [], "dish position on its curve": []}
    for _ in range(n):
        plasma = _loguniform(rng, *PLASMA_TOTAL_UM)
        dish = _loguniform(rng, *DISH_TOTAL_UM)
        entry = _loguniform(rng, *ENTRY_TO_THE_FLUID)
        k = _loguniform(rng, *DISH_EC50_OVER_DISH_LEVEL)
        ratio = plasma * entry / (dish * SERUM_DILUTION_IN_THE_DISH)
        achieved = min(1.0, (ratio / (ratio + k)) / (1.0 / (1.0 + k)))
        draws.append(achieved)
        for key, v in zip(inputs, (plasma, dish, entry, k)):
            inputs[key].append(math.log(v))
    draws_sorted = sorted(draws)
    mean = sum(draws) / n
    var = sum((d - mean) ** 2 for d in draws) / n

    def r2(xs):
        mx = sum(xs) / n
        cov = sum((x - mx) * (d - mean) for x, d in zip(xs, draws)) / n
        vx = sum((x - mx) ** 2 for x in xs) / n
        return cov * cov / (vx * var)

    drivers = {k: round(r2(v), 3) for k, v in inputs.items()}
    return {"achieved_fraction_percentiles": {p: round(draws_sorted[int(n * p / 100)], 3) for p in (5, 25, 50, 75, 95)},
            "variance_explained_by": drivers, "dominant_term": max(drivers, key=drivers.get),
            "free_fraction_cancels": True, "draws": draws_sorted}


def the_fluid_row_across_the_derivation() -> dict:
    """The senolytic row read over the derived distribution instead of marked unmeasured."""
    from . import brain_end_to_end as b

    d = second_drug_in_the_fluid()
    draws, n = d["draws"], len(d["draws"])
    out = {"derived_from": "molecular properties, the free-drug rule, 10% serum in the dish",
           "dominant_term": d["dominant_term"], "rows": {}}
    for dose, row in b.the_senolytic_on_the_fluid_row().items():
        if not isinstance(row, dict):
            continue
        if not row["closes_at_this_axis_ceiling"]:
            out["rows"][dose] = {"closes": "at no level of the second drug", "robustness": 0.0}
            continue
        out["rows"][dose] = {
            f"first drug's own cells-lost reading {s}": {
                "needed_fraction_of_in_dish_effect": need,
                "robustness_across_the_derivation": round(sum(x >= need for x in draws) / n, 3)}
            for s, need in row["in_dish_effect_needed_in_the_fluid"].items()}
    return out


#: Depth at which a chimerism assay stops seeing host blood-forming cells (1% for routine typing,
#: down to 1 in 100,000 for sequence-based assays), and the time by which full donor type is reached.
#: Class figures from transplant practice, a transfer; the floor end is the conservative one.
HOST_CELLS_REMOVED_LOGS = (2.0, 5.0)
DAYS_TO_FULL_DONOR_TYPE = 100.0


def donor_immune_effect_on_the_marrow_row() -> dict:
    """The graft's continuing kill as a rate, against the marrow's own growth bar.

    This is the second way to meet the bar (a mechanism that keeps killing after dosing), so it is
    scored as a rate that must beat growth on its own, not as logs inside the dosing window."""
    from . import sites

    bar = sites.growth_bar(sites.MARROW_SITE)      # the marrow site's own growth bar, per day
    lo = HOST_CELLS_REMOVED_LOGS[0] * LN10 / DAYS_TO_FULL_DONOR_TYPE
    hi = HOST_CELLS_REMOVED_LOGS[1] * LN10 / DAYS_TO_FULL_DONOR_TYPE
    return {"route_to_the_bar": "a mechanism that keeps killing after dosing stops",
            "derived_rate_per_day": (round(lo, 4), round(hi, 4)),
            "marrow_growth_bar_per_day": round(bar, 4),
            "beats_growth_at_the_floor": lo > bar, "beats_growth_at_the_top": hi > bar,
            "robustness_across_the_derived_range": round(max(0.0, min(1.0, (hi - bar) / (hi - lo))), 3),
            "dominant_term": "how deep the replacement of host blood-forming cells goes",
            "what_it_assumes": "that a tumour cell of this lineage is removed as a normal host cell of "
                               "the lineage is; a tumour that hides its transplant antigens is not, "
                               "and that is the escape this row would then carry",
            "harm_still_charged": "the graft's own treatment death and graft-versus-host disease"}


#: A quantity that cannot be derived from anything in hand, said explicitly.
GENUINELY_NOT_DERIVABLE = {
    "whether a cell that has slipped out of arrest stays vulnerable to the second drug":
        "no mechanism fixes it (it depends on whether the slip ends in true senescence, which is a "
        "p53-dependent property of the individual tumour); it is a named stratum, swept at 0, 0.5 "
        "and 1 in arrest_then_senolytic, and what would settle it is the tumour's p53 status.",
}
