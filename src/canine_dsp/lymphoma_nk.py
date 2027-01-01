"""The NK kill rate DERIVED from its measured parts, never assumed (section M.90).

Section M.89 established that an NK product is the closer the B-cell rows need: it is antigen-independent, so it survives
CD19/CD20 loss, and it is LICENSED by MHC class I loss rather than defeated by it, which is the one escape that stops the
best antigen-free programme.  What M.89 deliberately did not do is catalogue a kill rate, because there is none for canine
lymphoma -- the dog trials are osteosarcoma and melanoma -- and this line's standing lesson is that an assumed rate instantly
becomes the best answer to every route and displaces every measured one.

This module derives the rate instead, from parts that ARE measured, and sweeps it.  Nothing here enters the catalogue: the
output is a prior over a forward-track agent's rate, reported as a share of the requirement it meets across the whole prior
rather than at a point.

MEASURED INPUTS, each with the compartment and the state it was measured in (rule 14):
  * infused dose 7.5e6 NK cells/kg, two intra-lesional injections a week apart after radiotherapy (PMID 29254507, the
    first-in-dog osteosarcoma trial);
  * cytotoxicity about 80% at effector:target >= 10:1 in a 12-16 h assay, dose-dependent, canine NK against canine
    osteosarcoma lines pretreated with radiation; the cytokine-activated variant reached 60 +/- 3% at 12.5:1 and much less
    at 1.6:1, which is what fixes the SHAPE of the ratio dependence (same paper);
  * expansion 19-fold, yield 259e6 cells (same paper), which bounds what a single product can contain.

THE TRANSFER, AND ITS DIRECTION (rule 15).  The lysis figure is canine NK cells -- so no species transfer -- but against
OSTEOSARCOMA targets in vitro, and an in-vitro lysis fraction is a forbidden readout for an in-vivo rate on this line's own
rules.  It is therefore taken as a CEILING at its own effector:target ratio, and the derivation's whole weight falls on the
ratio actually achievable, which is far lower: a 10 kg dog in remission carries about 1e8 tumour cells against 7.5e7 infused
cells, so the best conceivable ratio is under 1:1 even before trafficking, against the 10:1 the 80% was measured at.  The
trial injected INTRA-LESIONALLY, which concentrates the cells; disseminated nodal disease cannot be injected node by node,
so systemic delivery applies and only a fraction arrives.

THE DOMINANT UNKNOWN IS TRAFFICKING, not potency.  That is the opposite of where this line's other agents sit, and it is the
thing to measure first.
"""
from __future__ import annotations

import numpy as np

#: Measured, PMID 29254507 (doi 10.1186/s40425-017-0305-7).
DOSE_PER_KG = 7.5e6
ASSAY_HOURS = 14.0                      # the paper's 12-16 h killing assay, midpoint
REFERENCE_LYSIS = 0.80                  # at effector:target >= 10:1, radiation-pretreated canine OSA targets
REFERENCE_ET = 10.0
YIELD_CEILING = 259e6                   # one product's measured yield, so a dose cannot exceed it

#: Wes, 2027-01-01: the patient is a non-large breed, which narrows this rather than leaving it swept wide.
WEIGHT_KG = (5.0, 15.0)
#: Burden in remission (the induction arm, M.87).
BURDEN = 1e8
#: MEASURED (section M.91), so this is no longer a bare prior. PMID 32034075 (doi 10.1158/1078-0432.CCR-19-2897) labelled ex
#: vivo expanded rhesus macaque NK cells with 89Zr-oxine and tracked them by serial PET/CT after infusing 23.5 +/- 2.0e6
#: cells/kg -- the same order as the dog trial's 7.5e6/kg. Cells localised to the LUNG FIRST, then liver and spleen, and
#: reached marrow only at low levels: AT DAY 1, 3.4% OF INFUSED NK CELLS WERE IN MARROW, against 22.1% for haematopoietic
#: stem and progenitor cells infused the same way. So marrow is one of the WORST compartments for an infused NK cell, not
#: one of the best, and the intuition that "in marrow the blood is the tissue" is measured to be wrong.
#: DIRECTION (rule 15): measured in a tumour-free, non-lymphodepleted animal, and both tumour inflammation and
#: lymphodepletion raise homing, so 3.4% is a FLOOR. The HSPC figure is carried as the generous ceiling -- what marrow would
#: get if NK cells homed like progenitors, which they demonstrably do not.
TRAFFICKING_MARROW_MEASURED = 0.034
TRAFFICKING_CEILING_IF_THEY_HOMED_LIKE_PROGENITORS = 0.221
#: The prior kept for compartments the imaging study does not resolve separately (peripheral and deep nodes). Its geometric
#: mean is 0.030, essentially the measured marrow value, so the measurement CONFIRMS the prior rather than moving it.
TRAFFICKING = (0.003, 0.30)
#: How lysis scales with effector:target below the reference ratio. 1.0 is linear, 0.5 strongly sub-linear. The paper's own
#: 12.5:1 -> 60% against 1.6:1 -> "much less" is consistent with this range and rules out a flat (exponent 0) reading.
ET_EXPONENT = (0.5, 1.0)


def reference_rate_per_day() -> float:
    """The measured lysis turned into a rate AT ITS OWN RATIO. A ceiling, not a transferable figure."""
    return float(-np.log(1.0 - REFERENCE_LYSIS) / (ASSAY_HOURS / 24.0))


def derive(n: int = 200_000, seed: int = 20270101, *, burden: float = BURDEN, intra_lesional: bool = False) -> dict:
    """Sweep the derived NK kill rate over the joint prior. `intra_lesional=True` scores the trial's own delivery, where the
    cells are placed in the lesion and trafficking is not the limiting step."""
    rng = np.random.default_rng(seed)
    w = rng.uniform(*WEIGHT_KG, n)
    dose = np.minimum(DOSE_PER_KG * w, YIELD_CEILING)
    traffic = np.ones(n) if intra_lesional else np.exp(rng.uniform(np.log(TRAFFICKING[0]), np.log(TRAFFICKING[1]), n))
    et = dose * traffic / burden
    expo = rng.uniform(*ET_EXPONENT, n)
    rate = reference_rate_per_day() * (et / REFERENCE_ET) ** expo
    q = np.quantile(rate, [0.05, 0.25, 0.50, 0.75, 0.95])
    return {"reference_rate_per_day_at_10to1": round(reference_rate_per_day(), 3),
            "effector_to_target_median": round(float(np.median(et)), 4),
            "derived_rate_per_day": {"p5": round(float(q[0]), 4), "p25": round(float(q[1]), 4),
                                     "median": round(float(q[2]), 4), "p75": round(float(q[3]), 4),
                                     "p95": round(float(q[4]), 4)},
            "delivery": "intra-lesional (the trial's own)" if intra_lesional else "systemic",
            "n": n}


def share_meeting(requirement: float, n: int = 200_000, seed: int = 20270101, **kw) -> float:
    """What share of the prior reaches a stated requirement in kill per day. Reported across the whole prior, never at a
    point, because a point estimate of an unmeasured rate is the thing this line keeps being burned by."""
    rng = np.random.default_rng(seed)
    w = rng.uniform(*WEIGHT_KG, n)
    dose = np.minimum(DOSE_PER_KG * w, YIELD_CEILING)
    traffic = np.ones(n) if kw.get("intra_lesional") else np.exp(rng.uniform(np.log(TRAFFICKING[0]), np.log(TRAFFICKING[1]), n))
    et = dose * traffic / kw.get("burden", BURDEN)
    rate = reference_rate_per_day() * (et / REFERENCE_ET) ** rng.uniform(*ET_EXPONENT, n)
    return float((rate >= requirement).mean())


def what_dominates(n: int = 60_000, seed: int = 20270101) -> dict:
    """Which input the spread is actually made of, by freezing each at its median in turn."""
    base = np.log(derive(n, seed)["derived_rate_per_day"]["p95"] / derive(n, seed)["derived_rate_per_day"]["p5"])
    out = {}
    for frozen in ("trafficking", "weight", "exponent"):
        rng = np.random.default_rng(seed)
        w = rng.uniform(*WEIGHT_KG, n) if frozen != "weight" else np.full(n, np.mean(WEIGHT_KG))
        traffic = (np.exp(rng.uniform(np.log(TRAFFICKING[0]), np.log(TRAFFICKING[1]), n)) if frozen != "trafficking"
                   else np.full(n, np.exp(np.mean([np.log(TRAFFICKING[0]), np.log(TRAFFICKING[1])]))))
        expo = rng.uniform(*ET_EXPONENT, n) if frozen != "exponent" else np.full(n, np.mean(ET_EXPONENT))
        et = np.minimum(DOSE_PER_KG * w, YIELD_CEILING) * traffic / BURDEN
        rate = reference_rate_per_day() * (et / REFERENCE_ET) ** expo
        q = np.quantile(rate, [0.05, 0.95])
        out["spread_with_%s_frozen" % frozen] = round(float(np.log(q[1] / q[0]) / base), 3)
    out["note"] = "fraction of the log spread that REMAINS when that input is frozen; the smallest number names the dominant unknown"
    return out
