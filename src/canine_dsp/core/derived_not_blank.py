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


#: HOW MUCH OF THE TABLETS' EFFECT IS CELL DEATH: what the source says on a full re-read
#: (PMID 40568681, DOI 10.1093/noajnl/vdaf066, read in full 2027-01-01), and a back-test.
#: Two things in it bear on the split and neither was used when the 0.58-0.82 range was set from
#: the height of a viability curve:
#:  - a pan-caspase inhibitor RESTORED proliferation in cells exposed for 24 h (its Figure 3E). A
#:    cell that is merely held in division is not released by blocking caspases, so the loss it
#:    reverses is death. The paper gives the result as a figure with no number in the text.
#:  - in mice, the drug with ONE 5 Gy fraction left 6 of 11 brains alive past 290 days with no
#:    tumour on histology, against 1 of 11 on either alone, from 3 x 10^5 implanted cells. That is
#:    cells reaching zero, observed, for this drug paired with radiation, in brain.
#: The second is back-tested below against this line's own additive arithmetic. It is at mouse
#: exposure, which is higher than the dog's, so it tests the SPLIT and not the dog's depth.
MOUSE_IMPLANTED_CELLS = 3e5
MOUSE_UNTREATED_MEDIAN_DAYS = 100.0
MOUSE_TREATED_DAYS = 165.0
MOUSE_FRACTION_GY = 5.0
MOUSE_FREE_LEVEL_OVER_IC50 = (0.25, 1.75)   # free brain level over the line's own IC50, swept


def the_split_back_tested_on_the_cleared_mice() -> dict:
    """The smallest cells-lost reading at which this line's arithmetic reproduces the cleared brains.

    If the answer is above 1.0 the additive model cannot produce the observation at any split, which
    means the drug also deepens the radiation's own kill (the paper's mechanism: unrepaired DNA
    damage); if it is below 0.58 the observation does not constrain the range."""
    from . import the_marrow_graft_restored as graft

    growth = math.log(1e9 / MOUSE_IMPLANTED_CELLS) / MOUSE_UNTREATED_MEDIAN_DAYS
    start_logs = math.log10(MOUSE_IMPLANTED_CELLS) + growth * 10.0 / LN10      # ten days to radiation
    out = {"tumour_growth_per_day_in_the_model": round(growth, 3), "logs_at_radiation": round(start_logs, 2),
           "rows": {}}
    for alpha in graft.ALPHA_PER_GY:
        rt_logs = (alpha * MOUSE_FRACTION_GY + alpha / 10.0 * MOUSE_FRACTION_GY ** 2) / LN10
        for ratio in MOUSE_FREE_LEVEL_OVER_IC50:
            rate = math.log(1.0 + ratio) / 3.0
            needed = (growth + (start_logs - rt_logs) * LN10 / MOUSE_TREATED_DAYS) / rate
            out["rows"][f"radiosensitivity {alpha}/Gy, free level {ratio} x IC50"] = {
                "logs_from_the_one_fraction": round(rt_logs, 2),
                "cells_lost_reading_needed": round(needed, 2),
                "reading": ("additive model cannot do it: the drug must also deepen the radiation's kill"
                            if needed > 1.0 else "consistent with a reading at or above this")}
    needs = [r["cells_lost_reading_needed"] for r in out["rows"].values()]
    out["lowest_reading_consistent_with_the_cleared_mice"] = min(needs)
    out["what_it_settles"] = (
        "Not the number. Across the swept exposure the cleared brains need a reading from "
        f"{min(needs)} upward, and at the low-exposure end more than the additive model can give at "
        "any split. So either the split is high or the drug and radiation are more than additive; "
        "both move every irradiated row this line's way, and neither is credited. What would turn "
        "the direction into a number is the values behind the paper's Figure 3E.")
    return out


#: THE DONOR EFFECT, FROM THE SEATTLE CANINE SERIES. Whether the donor cells are primed to the
#: recipient is a CHOICE OF THE PROGRAMME, not a property of the dog, so it is not a stratum: the
#: programme primes. What each source is and how deep it was read:
#:   PMID 10807798 (Blood 2000; ABSTRACT ONLY, publisher page refused the fetch): unprimed donor
#:     lymphocytes changed nothing in 8 of 8 mixed chimeras over 10-47 weeks; donors primed by skin
#:     grafts took 8 of 8 to more than 98% donor in 2-12 weeks; graft-versus-host disease 2, aplasia 1.
#:   PMID 12774055 (abstract): interleukin-2 with unprimed cells left 6 of 6 mixed. Priming is required.
#:   Graves et al., kidney grafts in trichimeric dogs (READ IN FULL, repository copy): cells the donor
#:     was primed against fell from 49-68% to 0-6% in a median 14 days (range 9-28); ALL 3 dogs got
#:     graft-versus-host disease of liver, skin and gut and ALL 3 were euthanised 3.5-8 weeks later.
#:     It cites an earlier kidney-primed series with graft-versus-host disease in 2 of 5.
#: THE HARM IS THE MECHANISM: the cells that clear host blood cells are the cells that attack host
#: skin, gut and liver, through the same shared antigens. It cannot be engineered away at this target.
CELLS_PRIMED_AGAINST_BEFORE_AFTER = ((0.68, 0.01), (0.49, 0.05), (0.62, 0.04))   # Graves, per dog
GRAVES_DAYS = (9.0, 28.0)
HOST_SHARE_BEFORE = 0.5          # Georges: a stable mixed chimera
HOST_SHARE_AFTER = 0.02          # "greater than 98% donor": where the assay stopped, so a floor
GEORGES_WEEKS = (2.0, 12.0)
PRIMED_DONOR_GVHD = (2 + 3 + 2, 8 + 3 + 5)
PRIMED_DONOR_DEATHS_KNOWN = (3, 16)          # the three euthanised dogs
PRIMED_DONOR_DEATHS_IF_EVERY_EVENT_IS_FATAL = (2 + 1 + 3 + 2, 16)   # outcomes not read for 5 events


def the_primed_donor_on_the_marrow_row(n: int = 8_000, seed: int = 67) -> dict:
    """The marrow row with a primed donor: rate against growth, and the harm charged in the same run.

    Route to the bar = a mechanism that keeps killing after dosing. FORWARD: measured against normal
    blood cells the donor was primed to, not against this tumour.
    """
    import dataclasses
    import random

    from . import net_survival as ns
    from . import sites
    from . import the_marrow_graft_restored as graft

    bar = sites.growth_bar(sites.MARROW_SITE)
    logs = [math.log10(b / a) for b, a in CELLS_PRIMED_AGAINST_BEFORE_AFTER]
    graves = (min(logs) * LN10 / GRAVES_DAYS[1], max(logs) * LN10 / GRAVES_DAYS[0])
    g_logs = math.log10(HOST_SHARE_BEFORE / HOST_SHARE_AFTER)
    georges = (g_logs * LN10 / (GEORGES_WEEKS[1] * 7), g_logs * LN10 / (GEORGES_WEEKS[0] * 7))
    lo, hi = min(graves[0], georges[0]), max(graves[1], georges[1])
    robust = (math.log(hi / bar) / math.log(hi / lo)) if lo < bar < hi else float(lo >= bar)

    base = graft.BY_DISEASE_STATE["in remission at transplant"]
    keep = {"mebendazole", "checkpoint antibody"}
    body = tuple(e for e in ns.PROGRAMME_OF_RECORD if e.name in keep) + (base,)
    price = {}
    for label, (k, m) in (("deaths known", PRIMED_DONOR_DEATHS_KNOWN),
                          ("every event fatal", PRIMED_DONOR_DEATHS_IF_EVERY_EVENT_IS_FATAL)):
        primed = dataclasses.replace(base, name=f"primed donor cells, {label}", deaths=k, cohort=m)
        row = {}
        for h in ns.WITHIN_A_YEAR_GRID:
            rng = random.Random(seed)
            ours = soc = 0.0
            for _ in range(n):
                ours += 1.0 - ns.treatment_death(body + (primed,), rng, True, h)
                soc += ns.standard_of_care_survival(rng, h)
            row[int(h)] = {"alive_if_it_clears": round(ours / n, 3),
                           "net_against_standard_care": round((ours - soc) / n, 3)}
        price[label] = {"by_horizon_days": row,
                        "passes_at_every_horizon": all(v["net_against_standard_care"] > 0 for v in row.values())}
    return {
        "track": "FORWARD",
        "unprimed_donor_cells": "ZERO effect in 8 of 8, and in 6 of 6 with interleukin-2: never the plan",
        "rate_per_day": {"directly primed against, read in full": tuple(round(x, 3) for x in graves),
                         "host cells, abstract, a floor": tuple(round(x, 3) for x in georges)},
        "marrow_growth_bar_per_day": round(bar, 4),
        "beats_growth_on_the_full_text_series_at_both_ends": graves[0] > bar,
        "robustness_across_both_series": round(robust, 3),
        "graft_versus_host_disease": PRIMED_DONOR_GVHD,
        "the_harm_is_the_mechanism": True,
        "treatment_death_charged": price,
        "not_shown": "that the tumour keeps the antigens the donor is primed to; a cell that drops its "
                     "presenting molecules escapes this and is the recorded antigen-loss route",
    }


#: THE ENTRY PRIOR REPLACED BY A MEASUREMENT OF THE SAME CLASS (2027-01-01). ENTRY_TO_THE_FLUID above
#: was a declared prior, 0.1 to 1.0 of the free level in blood. Venetoclax, the licensed BCL-2
#: inhibitor of the same chemical class and the same protein-binding problem, has been measured in the
#: fluid beside plasma in the same people: median 16.7 ng/mL in the fluid against 2,030 in plasma, a
#: ratio of 0.74%, in 13 patients with paired samples (PMID 39286959, full text); a separate case
#: reported the fluid level near the in-dish IC50 (PMID 34590164, abstract). The figure is of TOTAL
#: drug on both sides, so it already carries the binding. A class transfer, labelled, and it replaces
#: a prior rather than adding a claim.
FLUID_OVER_PLASMA_MEASURED = 0.0074
FLUID_OVER_PLASMA_SOURCE = "13 paired samples, median 16.7 against 2,030 ng/mL (PMID 39286959)"


def the_second_drug_reaches_the_fluid_or_not() -> dict:
    """Does an oral BCL-2-family drug reach, in the fluid, what it needs in a dish? Solved, not sampled."""
    need_lo = DISH_TOTAL_UM[0] * SERUM_DILUTION_IN_THE_DISH
    need_hi = DISH_TOTAL_UM[1] * SERUM_DILUTION_IN_THE_DISH
    got_lo = PLASMA_TOTAL_UM[0] * FLUID_OVER_PLASMA_MEASURED
    got_hi = PLASMA_TOTAL_UM[1] * FLUID_OVER_PLASMA_MEASURED
    return {
        "track": "FORWARD",
        "what_it_replaces": "the declared prior ENTRY_TO_THE_FLUID, which spanned a factor of ten",
        "measured_ratio_total_drug": FLUID_OVER_PLASMA_MEASURED,
        "source": FLUID_OVER_PLASMA_SOURCE,
        "level_in_the_fluid_um": (round(got_lo, 4), round(got_hi, 4)),
        "level_the_dish_effect_needs_um": (need_lo, need_hi),
        "short_by_a_factor_of": (round(need_lo / got_hi, 1), round(need_hi / got_lo, 1)),
        "reaches_it_anywhere_in_the_range": got_hi >= need_lo,
        "what_this_settles": (
            "By mouth this drug class does not reach the fluid at the level its own dish effect was "
            "measured at, by a factor of 27 to 1,350. So the senolytic pairing cannot be credited in the "
            "fluid from oral dosing at any tablet dose, and the fluid row's senolytic answer is only "
            "available by injecting into the fluid, which no product of this class is made for."),
    }
