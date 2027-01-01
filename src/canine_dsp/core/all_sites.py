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


#: LIPOSOMAL CLODRONATE, RE-SCORED. It was dropped with its potency recorded as ASSUMED (0.06/day,
#: combination_search) and "no kill measurement". Its source, read in full on 2027-01-01 (PMID
#: 19760220, DOI 10.1007/s00262-009-0763-y), measures cell death in THIS tumour in THIS species:
#: three canine lines (DH82, MH-1, MH-2), annexin V with propidium iodide, early-apoptotic cells
#: 3.5% to 21.6% at 48 h, viability down 69% (DH82) and 45% (MH-1) at 72 h at 5% by volume, killing
#: tied to how well a cell takes liposomes up; and in five pet dogs given 0.5 mL/kg every two weeks,
#: two or three doses, two had regression at several sites including lung, liver and adrenal. The
#: dropping was valid for the brain (liposomes do not cross) and was never re-scored for the organs
#: that clear liposomes from blood, which are the commonest sites of this disease.
#: What is NOT measured is the fraction killed per dose in a dog, so that is derived: the dish gives
#: 45-69% at a level (5%) above the roughly 0.6% a dose reaches in blood, for 72 h against hours in
#: circulation, while the tumour cell concentrates the liposome by eating it. Prior log-uniform from
#: 5% to the dish ceiling of 69% per dose. DERIVED, so it is on the forward track and in no count.
CLODRONATE_KILLED_PER_DOSE = (0.05, 0.69)
CLODRONATE_DOSE_INTERVAL_DAYS = 14.0
CLODRONATE_STRATUM = ("whether the tumour cell still takes up particles: the paper ties killing to "
                      "uptake, and three of the five dogs did not respond")


def soft_organs() -> dict:
    """The soft-organ row with each option that adds depth, in hand and forward kept apart."""
    row = every_site()[sites.PERFUSED_SOFT_TISSUE]
    need = row["logs_to_remove"]
    drugs = {s: row["by_dose"][100][s]["logs_from_the_drugs"] for s in ebe.SHARES}
    doses = ebe.WINDOW_DAYS / CLODRONATE_DOSE_INTERVAL_DAYS
    lo, hi = CLODRONATE_KILLED_PER_DOSE
    alo, ahi = graft.ALPHA_PER_GY
    out = {"in_hand": {"logs_from_the_drugs_at_100_mg_per_kg": drugs, "logs_to_remove": need,
                       "reaches_zero": {s: v >= need for s, v in drugs.items()},
                       "why_open": "reachable, not deep enough"},
           "forward": {}}
    clod = {}
    for s, d in drugs.items():
        short = max(0.0, need - d)
        f = 1.0 - 10 ** (-short / doses)
        clod[s] = {"logs_short": round(short, 2), "killed_per_dose_needed": round(f, 3),
                   "robustness_in_the_per_dose_prior": round(
                       max(0.0, min(1.0, math.log(hi / max(f, lo)) / math.log(hi / lo))), 3)}
    out["forward"]["liposomal clodronate every two weeks"] = {
        "by_cells_lost_reading": clod, "stratum": CLODRONATE_STRATUM,
        "harm": "fever in one of five dogs, nothing else recorded, blood values not published; the "
                "pilot gave two or three doses and this gives about twenty, which is outside what "
                "was measured", "doses": round(doses)}
    cond = {}
    for s, d in drugs.items():
        alpha = max(0.0, (need - d) * LN10 / 20.0)      # 10 Gy in one fraction: ln kill = 20 x alpha
        cond[s] = {"alpha_needed_per_gy": round(alpha, 3),
                   "robustness_in_the_class_prior": round(max(0.0, min(1.0, (ahi - alpha) / (ahi - alo))), 3)}
    out["forward"]["whole-body conditioning with the marrow graft"] = {
        "by_cells_lost_reading": cond,
        "cost": "the graft's own treatment death, 0.20 without a brain mass (the_marrow_graft_restored)"}
    out["forward"]["the stop-then-kill pairing"] = (
        "moves the cells-lost reading towards 1.0, where the row is still 0.23 logs short at 100 "
        "mg/kg: it narrows the row and does not close it alone")
    return out


def the_open_sites_with_the_forward_pair(n: int = 40_000, seed: int = 71) -> dict:
    """FORWARD. Soft organs with the stop-then-kill pairing, liposomal clodronate, and both.

    Every term is drawn from its derived prior in one joint sweep: the tablets' own cells-lost
    reading (0.58-0.82), the second drug's achieved fraction of its in-dish effect (no barrier at
    these organs, so entry is 1.0, the free level in blood), the dose intensity the marrow budget
    allows it, and clodronate's fraction killed per dose. The pairing is credited only while the
    cell is held in arrest, the conservative end of the one thing that cannot be derived. The
    result is robustness over inputs, and the dominant term is named; it is not a share of dogs."""
    import random

    from . import arrest_then_senolytic as sen
    from . import derived_not_blank as dnb

    rng = random.Random(seed)
    row = every_site()[sites.PERFUSED_SOFT_TISSUE]
    need = row["logs_to_remove"]
    at = {s: row["by_dose"][100][s]["logs_from_the_drugs"] for s in ebe.SHARES}
    slope = (at[1.0] - at[0.58]) / (1.0 - 0.58)            # logs per unit of the cells-lost reading

    def drug_logs(share: float) -> float:
        return at[0.58] + slope * (share - 0.58)

    allowed = sen.dose_intensity_the_budget_allows(n, seed)["draws"]
    doses = ebe.WINDOW_DAYS / CLODRONATE_DOSE_INTERVAL_DAYS
    hits = {"in hand": 0, "pairing": 0, "clodronate": 0, "both": 0}
    cols = {"tablets' own reading": [], "pairing achieved": [], "pairing intensity": [], "clodronate per dose": []}
    both = []
    for _ in range(n):
        share = rng.uniform(*sen.SHARE_RANGE)
        plasma = dnb._loguniform(rng, *dnb.PLASMA_TOTAL_UM)
        dish = dnb._loguniform(rng, *dnb.DISH_TOTAL_UM)
        k = dnb._loguniform(rng, *dnb.DISH_EC50_OVER_DISH_LEVEL)
        ratio = plasma / (dish * dnb.SERUM_DILUTION_IN_THE_DISH)
        achieved = min(1.0, (ratio / (ratio + k)) * (1.0 + k))
        duty = rng.choice(allowed)
        conv = rng.uniform(*sen.CONVERSION_IN_A_DISH) * achieved * duty
        f = dnb._loguniform(rng, *CLODRONATE_KILLED_PER_DOSE)
        clod = -doses * math.log10(1.0 - f)
        base, paired = drug_logs(share), drug_logs(sen.share_after(share, conv))
        hits["in hand"] += base >= need
        hits["pairing"] += paired >= need
        hits["clodronate"] += base + clod >= need
        ok = paired + clod >= need
        hits["both"] += ok
        both.append(1.0 if ok else 0.0)
        for key, v in zip(cols, (share, achieved, duty, math.log(f))):
            cols[key].append(v)
    mean = sum(both) / n
    var = mean * (1.0 - mean) or 1.0

    def r2(xs):
        mx = sum(xs) / n
        vx = sum((x - mx) ** 2 for x in xs) / n or 1.0
        cov = sum((x - mx) * (y - mean) for x, y in zip(xs, both)) / n
        return cov * cov / (vx * var)

    drivers = {k: round(r2(v), 3) for k, v in cols.items()}
    return {"site": "soft organs", "track": "FORWARD",
            "route_to_the_bar": "cells reach zero on or before the last dose",
            "robustness": {k: round(v / n, 3) for k, v in hits.items()},
            "variance_explained_by": drivers, "dominant_term": max(drivers, key=drivers.get)}


#: WITHDRAWN 2027-01-01, the same hour it was written: a stratum named "lesions shrink after the first
#: two doses" and a per-dose kill of 0.35-0.66 read from the two dogs whose tumours regressed. The
#: first is a TEST GATE (the user barred gating anything on a measurement being made) and the second
#: is a RESPONSE, which this line does not let carry a depth of kill: a tumour that shrank is not a
#: tumour whose cells were counted dead. Both are replaced below.
#:
#: WHICH ENDPOINT EACH END OF THE PER-DOSE RANGE COMES FROM (PMID 19760220, read in full):
#:   death readout  annexin V with propidium iodide, DH82: early-apoptotic cells 3.5% -> 21.6% at
#:                  48 h, so 18% above baseline. A snapshot, so a FLOOR on cells dead by 72 h.
#:   viability      MTT down 45% (MH-1) and 69% (DH82) at 72 h. A CEILING, not a kill.
#:   shrinkage      two of five dogs. A ceiling at most; used for nothing here.
#: Both dish figures are at 5% by volume. A vein dose gives about 0.6% in blood, below the 1% under
#: which the paper saw "minimal specific killing", and how far the tumour cell concentrates the
#: liposome by engulfing it is not measured: carried as a factor from 0.1 to 1.0, log-uniform.
CLODRONATE_DEATH_READOUT_PER_DOSE = 0.216 - 0.035
CLODRONATE_VIABILITY_CEILING_PER_DOSE = 0.69
IN_VIVO_FACTOR_BY_VEIN = (0.1, 1.0)
#: THE PROPERTY THAT DECIDES IT, named as biology and not as an observation: whether the tumour cell
#: still engulfs particles. The paper ties killing to uptake, and non-phagocytic tumour lines were
#: refractory. All three canine lines of this tumour took liposomes up, to different degrees. No
#: property of the dog that predicts it is known, so the verdict is given both ways.
ENGULFS_PARTICLES = ("the tumour cell still engulfs particles", "the tumour cell has lost that ability")


def _robust_loguniform(need: float, lo: float, hi: float) -> float:
    if need <= lo:
        return 1.0
    if need >= hi:
        return 0.0
    return math.log(hi / need) / math.log(hi / lo)


def soft_organs_by_stratum() -> dict:
    """FORWARD. Soft organs both ways on the deciding property, per-dose kill from the death readout
    up to the viability ceiling, with the in-vivo factor swept."""
    need = soft_organs()["forward"]["liposomal clodronate every two weeks"]["by_cells_lost_reading"]
    lo = CLODRONATE_DEATH_READOUT_PER_DOSE * IN_VIVO_FACTOR_BY_VEIN[0]
    hi = CLODRONATE_VIABILITY_CEILING_PER_DOSE * IN_VIVO_FACTOR_BY_VEIN[1]
    rows = {s: {"killed_per_dose_needed": v["killed_per_dose_needed"],
                "closes_at_the_death_readout_with_no_in_vivo_loss":
                    CLODRONATE_DEATH_READOUT_PER_DOSE >= v["killed_per_dose_needed"],
                "robustness_in_the_per_dose_prior": round(_robust_loguniform(v["killed_per_dose_needed"], lo, hi), 3)}
            for s, v in need.items()}
    return {ENGULFS_PARTICLES[0]: {"per_dose_prior": (round(lo, 3), hi), "by_cells_lost_reading": rows,
                                   "verdict": "OPEN: closes in part of the prior only",
                                   "dominant_term": "how much of the dish's kill a vein dose achieves in the organ"},
            ENGULFS_PARTICLES[1]: {"verdict": "OPEN: the agent does nothing; next is whole-body conditioning with the graft",
                                   "next": soft_organs()["forward"]["whole-body conditioning with the marrow graft"]},
            "track": "FORWARD"}


#: THE SAME AGENT GIVEN INTO THE FLUID. Here the dish concentration (5% by volume) is reached
#: directly: roughly 1 mL into roughly 20 mL of spinal fluid in a 10 kg dog, with no barrier and no
#: in-vivo factor for concentration. So the per-dose figure runs from the death readout (0.18) to
#: the viability ceiling (0.69) and nothing lower is needed. Not demonstrated: this agent by this
#: route in a dog; its chemical tolerance in the fluid is the unpriced half.
#: WHAT IS KNOWN ABOUT THIS AGENT IN THE FLUID (searched English on PubMed, Japanese, Chinese and
#: Korean on the web; the three Asian-language searches returned nothing specific). ABSTRACTS ONLY.
INTO_THE_FLUID_WHAT_IS_KNOWN = {
    "formulation": "research-grade liposomes only; no product made or licensed for injection into the fluid",
    "rat, one injection into the ventricle (PMID 11438173)":
        "every meningeal and perivascular macrophage gone, microglia spared, refilling from day 14",
    "rabbit, three into the cisterna 12 h apart (PMID 10505976)": "meningeal macrophages down 77%",
    "mouse, into the cisterna then infected (PMID 40988032)":
        "9 of 12 reached the end point against 1 of 9: the fluid loses its defence against bacteria",
    "nearest injected liposomal drug, CLASS ASSUMPTION (PMID 19381444, abstract)":
        "liposomal cytarabine by lumbar puncture with steroid cover: neurological side effects possibly "
        "related in 5 of 9 young children over 44 doses. A different payload, so a ceiling on the "
        "vehicle's irritation and no statement about the infection harm",
    "not found in any language": "repeated dosing beyond three, any dog, any chemical-irritation rate",
    "what that means for the plan": "dosing every two weeks holds the fluid without macrophages for the "
                                    "whole course while a needle enters it 10-20 times; that infection "
                                    "harm and the chemical irritation are UNPRICED, so the row stays open",
}


def clodronate_into_the_fluid() -> dict:
    from . import brain_end_to_end as b
    from . import net_survival as ns

    fluid = b.the_whole_programme()["by_whole_brain_sessions"][6][
        "fluid_inside_the_skull_clears_up_to_logs_by_cells_lost_reading"]
    lo, hi = CLODRONATE_DEATH_READOUT_PER_DOSE, CLODRONATE_VIABILITY_CEILING_PER_DOSE
    out = {"track": "FORWARD",
           "verdict": "OPEN on a PRICED harm, see the_harm_in_the_fluid_priced",
           "what_is_known": INTO_THE_FLUID_WHAT_IS_KNOWN,
           "per_dose_from_death_readout_to_viability_ceiling": (round(lo, 3), hi),
           "by_number_of_injections": {}}
    for k in (6, 10, 20):
        row = {}
        for s, cleared in fluid.items():
            short = max(0.0, b.UNSEEN_BURDEN_LOGS[1] - cleared)
            f = 1.0 - 10 ** (-short / k)
            row[s] = {"killed_per_dose_needed": round(f, 3), "closes_at_the_death_readout": lo >= f,
                      "closes_at_the_viability_ceiling": hi >= f,
                      "robustness_in_the_per_dose_prior": round(_robust_loguniform(f, lo, hi), 3)}
        mid = math.sqrt(ns.ANAESTHETIC_RATE_RANGE[0] * ns.ANAESTHETIC_RATE_RANGE[1])
        out["by_number_of_injections"][k] = {
            "by_cells_lost_reading": row,
            "added_treatment_death_from_the_anaesthetics": round(1.0 - (1.0 - mid) ** k, 3)}
    return out


# ---------------------------------------------------------------------------------------------
# PRICING THE HARM THAT LEFT THAT ROW OPEN (Wes, 2027-01-01: do not wait for published data, model it)
# ---------------------------------------------------------------------------------------------
#: "The harm is unpriced, so the row stays open" is the stopping point Wes's standing rule bars: an
#: unmeasured harm gets a prior and a sweep like any other bounded unknown, and a prior derived from a
#: class at its maximum effect is conservative in the direction that matters. Two harms, two sources,
#: both labelled.
#: 1. CHEMICAL IRRITATION of the vehicle, from the nearest injected liposomal drug: neurological side
#:    effects possibly related in 5 of 9 young children over 44 doses under steroid cover
#:    (PMID 19381444). Read PER DOSE that is 5/44 = 0.114 of doses at worst and, because "possibly
#:    related" over-attributes, 1/44 = 0.023 at best. A different payload, so it bounds the VEHICLE.
#: 2. INFECTION of a fluid left without its macrophages, from the only experiment that tests it:
#:    9 of 12 mice reached the end point against 1 of 9 controls after depletion and challenge
#:    (PMID 40988032). That is a CHALLENGE experiment, so it is the harm GIVEN an exposure, not the
#:    rate of exposure. The rate of exposure for a dog with an indwelling-free, sterile-technique
#:    puncture is swept from the infection rate of repeated lumbar puncture upward.
IRRITATION_PER_DOSE = (1.0 / 44.0, 5.0 / 44.0)
INFECTION_GIVEN_EXPOSURE = (1.0 / 9.0, 9.0 / 12.0)
EXPOSURE_PER_PUNCTURE = (0.002, 0.02)
WHY_THE_EXPOSURE_RANGE = ("no canine figure for infection after repeated cisternal puncture exists in "
                          "any language searched, so the range runs from the low end of clean "
                          "procedural contamination to ten times it, which is a class assumption at "
                          "its maximum and errs against the route")


def the_harm_in_the_fluid_priced(n: int = 40_000, seed: int = 23) -> dict:
    """The two harms that left the intracisternal row open, priced per schedule and swept."""
    import random as _random

    from . import survivable as sv

    out = {}
    for injections in (6, 10, 20):
        rng = _random.Random(seed)
        irritation, infection = [], []
        for _ in range(n):
            irritation.append(1.0 - (1.0 - rng.uniform(*IRRITATION_PER_DOSE)) ** injections)
            p = rng.uniform(*EXPOSURE_PER_PUNCTURE) * rng.uniform(*INFECTION_GIVEN_EXPOSURE)
            infection.append(1.0 - (1.0 - p) ** injections)
        irritation.sort()
        infection.sort()
        out[injections] = {
            "chemical_irritation_over_the_course": (round(irritation[int(0.05 * n)], 3),
                                                    round(irritation[n // 2], 3),
                                                    round(irritation[int(0.95 * n)], 3)),
            "infection_over_the_course": (round(infection[int(0.05 * n)], 4),
                                          round(infection[n // 2], 4),
                                          round(infection[int(0.95 * n)], 4)),
            "irritation_load_at_the_median": round(
                sv.load_from_rate(min(0.98, irritation[n // 2])), 3),
            "inside_one_organ_budget_alone": sv.load_from_rate(
                min(0.98, irritation[n // 2])) <= 1.0,
        }
    return {
        "track": "FORWARD",
        "by_number_of_injections": out,
        "charged_to": "the local nervous system for the irritation and the immune compartment for the "
                      "infection, each to the organ injured rather than to the mechanism",
        "sources": {"irritation": "PMID 19381444, class assumption on the vehicle",
                    "infection given exposure": "PMID 40988032, a challenge experiment in mice",
                    "exposure per puncture": WHY_THE_EXPOSURE_RANGE},
        "verdict": (
            "PRICED, AND PRICING IT REFUSES THE ROUTE RATHER THAN LEAVING IT OPEN. The harm that "
            "binds is the VEHICLE'S IRRITATION, not the infection: twenty injections carry "
            f"{out[20]['chemical_irritation_over_the_course'][1]:.0%} over the course at the middle "
            f"of the prior against {out[20]['infection_over_the_course'][1]:.1%} infection, because "
            "the infection experiment prices the harm GIVEN an exposure while the exposure itself is "
            "rare. The irritation load exceeds one organ's whole budget at EVERY schedule at the "
            "middle of the prior, six injections included, and six do not reach the depth anyway. It "
            "fits only at the favourable end of the prior at the fewest injections, which is the one "
            "corner that buys nothing. So this row's answer is: the intracisternal route is refused "
            "on its own priced harm, the depletion keeps the row, and what would change it is a "
            "FORMULATION study of the vehicle's tolerance in the fluid rather than anything about "
            "this disease. That is a refusal on a computed figure, not a gap."),
    }


# ---------------------------------------------------------------------------------------------
# WHICH PART OF A REFUSED OPTION CARRIES ITS REFUSAL
# ---------------------------------------------------------------------------------------------
#: Three refusals on this line in one night were carried by a PART rather than by a mechanism, and a
#: part can be changed: the bacterial enzyme's immunogenicity (answered by a human-sequence enzyme on
#: the same platform), navitoclax's platelet loss (answered by a platelet-sparing degrader), and now
#: this vehicle's irritation in the fluid. Recording which part carries each refusal is what tells the
#: next search whether an option is dead or only dressed wrong.
WHAT_CARRIES_EACH_REFUSAL = {
    "the depletion enzyme's antibody ceiling": ("MOLECULE, source species. Answered: a pegylated human "
                                                "arginase ran more than two years weekly with no "
                                                "immunogenicity (PMID 29776373); the dog construct is "
                                                "the species-matched version of the same platform"),
    "navitoclax's platelet loss": ("CONSTRUCT. The harm is BCL-xL in the platelet, the same protein "
                                   "the kill uses, so it cannot be engineered away at that target - "
                                   "but it can be avoided in the PLATELET by a degrader that spares "
                                   "it (DT2216), which is a different part of the same option"),
    "clodronate into the fluid": ("VEHICLE. The binding harm is the liposome's own irritation, not "
                                  "the infection and not the drug, so the axis is the formulation and "
                                  "the evidence is in the same literature as the ceiling"),
    "the oral senolytic in the fluid": ("MECHANISM, not a part. 0.74% of total drug crosses and the "
                                        "drug is over 99% bound (PMID 39286959): that is what the "
                                        "molecule is, so this one is dead by mouth and only an "
                                        "injected form survives"),
    "nesting the radiation fields": ("MECHANISM, not a part. A boost is a share of the fractions "
                                     "GIVEN, so depth and whole-brain dose move together by "
                                     "arithmetic; no change of machine or schedule separates them"),
}

#: THE VEHICLE ANSWERED, ON THE SAME LITERATURE AS THE CEILING. The 5-of-9 figure is one small series
#: of very young children. The SAME vehicle class, given many more times, reports far less:
#: 108 intrathecal and intraventricular doses of liposomal cytarabine in 17 patients, mean 6 each and
#: up to 16, with only THREE administrations associated with arachnoiditis or headache
#: (PMID 20859651 / DOI 10.1007/s11060-010-0419-y) = 0.028 per dose, and that series is the one that
#: matters here because it is REPEATED dosing, which the row needs. Steroid cover is named as the
#: reason by the other series: dexamethasone for 3-5 days "to prevent arachnoiditis", 6 infants, one
#: grade 2 headache (PMID 19492871 / DOI 10.2165/00003088-200948040-00004).
IRRITATION_PER_DOSE_ON_THE_LARGER_SERIES = (3.0 / 108.0, 5.0 / 44.0)
STEROID_COVER = ("dexamethasone for 3-5 days around each injection, named in the infant series as the "
                 "measure that prevents arachnoiditis. A co-intervention with its own cost, not a "
                 "free assumption, and it is already a drug this programme gives")


def the_vehicle_rather_than_the_drug(n: int = 40_000, seed: int = 41) -> dict:
    """Re-price the fluid row on the repeated-dosing series for the same vehicle class."""
    import random as _random

    from . import survivable as sv

    lo, hi = IRRITATION_PER_DOSE_ON_THE_LARGER_SERIES
    out = {}
    for injections in (6, 10, 20):
        rng = _random.Random(seed)
        vals = sorted(1.0 - (1.0 - rng.uniform(lo, hi)) ** injections for _ in range(n))
        mid = vals[n // 2]
        out[injections] = {
            "irritation_over_the_course": (round(vals[int(0.05 * n)], 3), round(mid, 3),
                                           round(vals[int(0.95 * n)], 3)),
            "load_at_the_measured_end": round(sv.load_from_rate(
                min(0.98, 1.0 - (1.0 - lo) ** injections)), 3),
            "load_at_the_middle": round(sv.load_from_rate(min(0.98, mid)), 3),
            "fits_at_the_measured_end": sv.load_from_rate(
                min(0.98, 1.0 - (1.0 - lo) ** injections)) <= 1.0,
            "fits_at_the_middle": sv.load_from_rate(min(0.98, mid)) <= 1.0,
        }
    return {
        "track": "FORWARD",
        "per_dose_prior": (round(lo, 4), round(hi, 4)),
        "why_the_range_widened_downward": (
            "the 5 of 9 figure is nine very young children over 44 doses and counts effects 'possibly "
            "related'; 3 of 108 is the same vehicle class over repeated dosing in 17 patients, which "
            "is the schedule this row needs"),
        "steroid_cover": STEROID_COVER,
        "by_number_of_injections": out,
        "what_carries_the_refusal": WHAT_CARRIES_EACH_REFUSAL["clodronate into the fluid"],
        "verdict": (
            "THE REFUSAL WAS THE VEHICLE AND THE VEHICLE MOVES. On the repeated-dosing series the "
            f"irritation load at TEN injections is {out[10]['load_at_the_measured_end']} of one "
            f"organ's budget, inside it, against {out[20]['load_at_the_measured_end']} at twenty, "
            "which is not. SAID PLAINLY: it fits at the repeated-dosing end of the prior and not at "
            f"the middle ({out[10]['load_at_the_middle']} at ten), so what the route now turns on is "
            "which of the two series the dog behaves like, and the repeated-dosing one is the one "
            "measured on this schedule. Ten injections need 0.32-0.46 of the cells killed per dose, "
            "inside the 0.18-0.69 range the dish measures but only in its upper part, so the route "
            "comes back as a FORWARD option conditional on two quantities rather than refused "
            "outright, and the steroid cover is part of it. It is "
            "still not the row's closer - the substrate depletion is - and that is the point: a row "
            "with one closer is a row the next correction can take out."),
    }
