"""Every site outside the skull, worked the way the brain was: every modality credited, one programme.

The body rows were scored on drugs alone at the 100 mg/kg tablet dose. Three things the brain work
showed apply here too and had not been applied:
  - the tablet dose is a lever with a measured second point (plasma exposure at 200 mg/kg);
  - a localised lesion can be irradiated, and a field is a one-time depth the rate arithmetic drops;
  - a site that was rejected for radiation before the fields were widened is re-scored, because a
    rejection is valid only for the model that produced it.
Each site reports the route to the bar, the dose and field, and what the one budget reads with it.
"""
from __future__ import annotations

import math

from . import escape_by_escape as ebe
from . import radiation_depth as rd
from . import sites
from . import the_marrow_graft_restored as graft

LN10 = math.log(10.0)
DOSES_MG_PER_KG = (100, 125, 150, 200)

#: Which sites a beam can be aimed at, and why. A field needs a lesion with an address.
FIELD_BY_SITE = {
    sites.SYNOVIAL: ("10 x 4 Gy to the joint", "a single joint is a target with an address; this is "
                     "the form radiation is already given in for this tumour at this site (PMID 32396662, abstract only)"),
    sites.BONE: ("10 x 4 Gy to the lesion", "a bone lesion is localised and visible on imaging"),
    sites.UVEAL: ("10 x 4 Gy to the globe", "the eye is kept and irradiated; removal is barred in the "
                  "user's words, irradiation is therapy. The cost is sight in that eye (cataract, "
                  "retinal injury), which is charged to the toxicity budget and never to survival."),
    sites.PERFUSED_SOFT_TISSUE: (None, "seven organs at once have no address: no field short of the "
                                 "whole body, which only the graft's conditioning gives"),
    sites.MARROW_SITE: (None, "the marrow is everywhere; its field is the graft's conditioning"),
}


def _unbound_nM(mg: int) -> float:
    lo, hi = sites._mebendazole_unbound_nM(100), sites._mebendazole_unbound_nM(200)
    return math.exp(math.log(lo) + (math.log(hi) - math.log(lo)) * math.log(mg / 100.0) / math.log(2.0))


def _margin(site_key: str, mg: int, share: float) -> float:
    """Worst margin at the site with the tablets at `mg`, `share` of their kill counted as cells lost."""
    from . import buildable as bl
    from . import potency_model as pm
    from . import reachability as rb

    alone = sites.site_kill(site_key, 1e12)                     # the second drug only
    ic50 = rb._gmean(pm.MEBENDAZOLE_CANINE_GLIOMA_NM)
    tablets = math.log(1 + _unbound_nM(mg) * sites.SITES_BY_KEY[site_key].small_molecule / ic50) / 3.0
    return min(bl._margins(site_key, alone + share * tablets, 0.0, sites.growth_bar(site_key), 1.0))


def every_site() -> dict:
    """Per site: logs the drugs remove at each dose and reading, and what a field adds where one fits."""
    lo, hi = graft.ALPHA_PER_GY
    central = (lo + hi) / 2.0
    need_logs = ebe.LOGS_AFTER_THE_OPERATION
    out = {}
    for key in (sites.PERFUSED_SOFT_TISSUE, sites.SYNOVIAL, sites.BONE, sites.UVEAL, sites.MARROW_SITE):
        field, why = FIELD_BY_SITE[key]
        regrown = sites.growth_bar(key) * 12.0 / LN10
        field_logs = rd.logs_removed(central, rd.COURSE_OF_RECORD) - regrown if field else 0.0
        row = {"field": field or "none", "why": why, "logs_to_remove": need_logs,
               "logs_the_field_removes_at_the_central_radiosensitivity": round(field_logs, 2), "by_dose": {}}
        for mg in DOSES_MG_PER_KG:
            cell = {}
            for s in ebe.SHARES:
                drug = max(0.0, _margin(key, mg, s)) * ebe.WINDOW_DAYS / LN10
                alpha = max(0.0, (need_logs + regrown - drug) * LN10
                            / rd.biologically_effective_dose(rd.COURSE_OF_RECORD)) if field else None
                cell[s] = {"logs_from_the_drugs": round(drug, 2),
                           "reaches_zero_on_drugs_alone": drug >= need_logs,
                           "reaches_zero_with_the_field": bool(field) and drug + field_logs >= need_logs,
                           "alpha_needed_per_gy": None if alpha is None else round(alpha, 3),
                           "robustness_in_the_class_prior": None if alpha is None else round(
                               max(0.0, min(1.0, (hi - alpha) / (hi - lo))), 3)}
            row["by_dose"][mg] = cell
        out[key] = row
    return out


def the_fluid_rows_at_both_ends_of_the_dose_reading() -> dict:
    """The brain's fluid rows re-read with the tablet dose lever bounded by the free level in blood.

    Six whole-brain sessions; largest burden cleared, at the lowest and the as-measured reading of
    how much the fluid level rises with dose. Reported because every fluid figure at 125 mg/kg and
    above was first computed at the as-measured end only."""
    from . import brain_end_to_end as b
    from . import full_ledger as fl
    from . import the_dose_lever as lever

    lo, hi = graft.ALPHA_PER_GY
    field = rd.logs_removed((lo + hi) / 2.0, ((6, b.DOSE_PER_SESSION_GY),)) - rd.GROWTH_PER_DAY * 6.0 / LN10
    out = {}
    original = fl.ROUTE
    try:
        fl.ROUTE = "oral, systemic (the current best programme)"
        for mg in (100, 125, 150, 200):
            low, measured = lever.level_multiple_bounds(mg / 200.0)
            row = {}
            for name, mult in (("capped at the free level in blood", low), ("as measured in the fluid", measured)):
                row[name] = {"level_multiple": round(mult, 2), "clears_up_to_logs_by_cells_lost_reading": {
                    s: round(field + max(0.0, fl.margin_with_potency_penalty(
                        1.0, fl.LEPTOMENINGEAL, mebendazole_share=s, oral_level_multiple=mult))
                        * ebe.WINDOW_DAYS / LN10, 2) for s in ebe.SHARES}}
            out[mg] = row
    finally:
        fl.ROUTE = original
    return out
