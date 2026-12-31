"""NO VERDICT IS A SHARE OF DOGS, AND THE PATIENT IS FIXED.

Wes, 2026-12-31: "57% of dogs is still too conditional, the whole point about looking at all escapes is
to remove the stastical aspect to all this", and "you can assume this is for non-large breeds and fixed
dogs if that helps for all".

A share of dogs is an unnamed stratum with an open route in it. So every share this line has reported
is classified here as one of four things, and only the first may carry a verdict:

  STRATUM, NAMED      variation between dogs with a property that says which dog; scored on its own
  STRATUM, UNNAMED    variation between dogs with NO property that says which dog; THAT IS THE FINDING,
                      and the verdict that holds for every dog is the worse stratum's
  INPUT UNCERTAINTY   one number we do not know; robustness, reported beside a verdict and never as one
  CHANCE PER EVENT    neither: a risk paid once per procedure that no property of the dog removes

SEARCHED for what distinguishes a dog that responds to the standard drug, in English (PubMed), Japanese,
Chinese and Korean, across the axes of genotype, presentation, breed and clinical pathology. Nothing
does. The TP53 two-base insertion was tested in 64 dogs and is NOT associated with response to lomustine
or nimustine (PMID 30852355); a 17-dog combination series found no prognostic factor (PMID 25828786);
a 19-dog single-breed series found none (PMID 26155931). And after debulking there is no mass left to
watch shrink, so the state cannot be read off the dog either.
"""

from __future__ import annotations

import math
from statistics import NormalDist

from . import derived_rates as dr
from . import which_kill_carries_the_day as wk

_N = NormalDist()

SHARES: dict[str, dict] = {
    "46% of 59 dogs respond to the standard drug (PMID 17338159)": {
        "kind": "STRATUM, UNNAMED",
        "property_that_decides": None,
        "ruling": "No property names a responder in advance and none can be observed after "
                  "debulking. So the responder rows are NOT a verdict for any dog that can be "
                  "pointed at. Every dog is scored as a non-responder; the responder rows are kept as "
                  "what happens if the dog turns out to be one, and counted nowhere.",
    },
    "36 to 51% of dogs clear (log_kill.share_of_dogs_that_clear)": {
        "kind": "WITHDRAWN AS A VERDICT",
        "property_that_decides": None,
        "ruling": "It multiplied the unnamed responder stratum by a per-dog draw of the residual "
                  "burden. The first is not nameable and the second is an input nobody measured, so "
                  "the figure was a share of dogs built from two things that are not strata.",
    },
    "residual burden after resection, one million to a hundred million cells": {
        "kind": "INPUT UNCERTAINTY",
        "property_that_decides": None,
        "ruling": "One unmeasured number about the operation. Robustness only: the strict count is "
                  "2, 0, 0, 0, 0 across it and that row of numbers is not a share of anything.",
    },
    "resistance at one, four and twenty fold": {
        "kind": "INPUT UNCERTAINTY",
        "property_that_decides": None,
        "ruling": "A potency transferred between cell types. Reported as discrete rows.",
    },
    "56.7% arrive with low platelets (PMID 36136714)": {
        "kind": "STRATUM, NAMED",
        "property_that_decides": "platelet count at presentation, which stands for how much marrow "
                                 "the tumour has consumed",
        "ruling": "Already scored across marrow reserve rather than at one mixture. The share itself "
                  "is from two large breeds and is not this patient's; the verdict never used it.",
    },
    "4.3% have lost both copies of the co-deleted gene (2 of 46, PMID 21615919)": {
        "kind": "STRATUM, NAMED",
        "property_that_decides": "both copies gone",
        "ruling": "Its own reserve agent applies to that stratum only, and that agent's figure is a "
                  "viability reading, so the stratum is OPEN like the rest.",
    },
    "the dog survives the treatment, 0.692": {
        "kind": "CHANCE PER EVENT",
        "property_that_decides": None,
        "ruling": "Neither a stratum nor an unknown input. The largest term is the craniotomy, 21 of "
                  "160 by day 30 (PMID 30668253), whose published risk factors are the tumour's own "
                  "neurological signs and the surgical approach, so the otherwise-healthy fixed "
                  "patient does not remove it. It is reported as what it is and is the one share on "
                  "this line that cannot be split further.",
    },
}


def the_verdict_for_every_dog() -> dict:
    """One patient, scored as a non-responder because no property names a responder."""
    r = wk.both_readings()
    rows = {k: v["margin_from_CELLS_LOST_endpoints_only"] for k, v in r["detail"].items()}
    need = r["clearing_threshold_per_day"]
    closed = [k for k, m in rows.items() if m >= need]
    return {
        "rows_per_patient": len(rows),
        "rows_closed_for_every_dog": len(closed),
        "threshold_per_day": need,
        "why_it_was_24_before": (
            "Twelve site-and-resistance rows were being counted twice, once per response state. With "
            "the response state unnameable there is one patient and twelve rows."),
        "what_changes": (
            "No count moves, because the strict reading had already refused the standard drug's "
            "response-derived kill. What goes is the PERMISSIVE count of six: all six were responder "
            "rows, so it described a dog nobody can identify."),
    }


#: The fixed patient. Non-large breed and neutered, otherwise healthy.
REFERENCE_WEIGHT_KG = (30.0, 40.0)     # the large breeds the dosing cohorts are dominated by
PATIENT_WEIGHT_KG = (5.0, 20.0)        # non-large


def exposure_multiple_at_a_surface_area_dose() -> dict:
    """How much more drug per kilogram a small dog receives at the same dose per square metre.

    Surface area goes as weight to the two-thirds, so milligrams per kilogram go as weight to the
    minus one-third. Whether marrow harm follows the per-kilogram dose or the per-area dose is
    MEASURED in dogs and it follows weight: 7 of 8 dogs under 14 kg had severe marrow suppression at a
    surface-area dose of an alkylator against 3 of 13 above (PMID 3335006), and weight predicted harm
    better than surface area. So the upper end is the live one.
    """
    lo = (REFERENCE_WEIGHT_KG[0] / PATIENT_WEIGHT_KG[1]) ** (1 / 3)
    hi = (REFERENCE_WEIGHT_KG[1] / PATIENT_WEIGHT_KG[0]) ** (1 / 3)
    return {"low": round(lo, 3), "high": round(hi, 3)}


def what_the_small_dog_does_to_the_marrow_charge(beta: float | None = None) -> dict:
    """The standard drug's marrow rate in the fixed patient, by this line's own probit on dose."""
    d = dr.LOMUSTINE_MARROW
    beta = sum(dr.BETA_RANGE) / 2 if beta is None else beta
    p_ref = d.numerator / d.denominator
    m = exposure_multiple_at_a_surface_area_dose()
    rate = {k: round(dr.rate_at_dose(p_ref, d.dose_ratio * v, beta), 3)
            for k, v in {"as_dosed_in_large_dogs": 1.0, "low": m["low"], "high": m["high"]}.items()}
    # Exact crossover: the exposure multiple at which this agent ALONE spends the one-in-three budget.
    crossover = 2 ** ((_N.inv_cdf(1 / 3) - _N.inv_cdf(p_ref)) / beta) / d.dose_ratio
    return {
        "marrow_rate": rate,
        "exposure_multiple_range": m,
        "multiple_at_which_this_agent_alone_spends_the_budget": round(crossover, 3),
        "inside_the_patient_range": m["low"] <= crossover <= m["high"] or crossover < m["low"],
        "what_it_means": (
            "At the same dose per square metre the fixed patient is over the marrow budget on this "
            "agent alone across its whole weight range at the central dose-response slope, and "
            "from a multiple of 1.26 upward at the steepest slope declared. So in this patient the drug is dosed BY "
            "WEIGHT to the exposure the large-dog cohort had, which leaves both its kill and its "
            "charge where they were measured. The sweep over body size is removed by the dosing "
            "rule rather than carried."),
        "moves_a_verdict": False,
    }


WHAT_THE_FIXED_PATIENT_REMOVES: dict[str, str] = {
    "the testis site": "REMOVED. The compartment is absent in a neutered dog; NOT APPLICABLE stands. "
                       "The prostate, once bundled into that row, is present and stays.",
    "body size as a swept quantity": "REMOVED by dosing to weight; see the function above.",
    "the two-large-breed site table as this patient's prevalence": (
        "REMOVED. In non-large breeds the characteristic presentations are the lung (24 of 29 imaged "
        "miniature schnauzers, PMID 32323304; 19 corgis, PMID 26155931) and the brain (corgi and "
        "miniature schnauzer predisposed among 186 intracranial tumours, PMID 31801930). Both are "
        "rows this line already scores, so no verdict was ever weighted by the old table."),
    "the delivery evidence as a transfer between body sizes": (
        "REMOVED. The transcranial barrier opening was demonstrated in 10 beagles of 10.1 to 13.8 kg "
        "(PMID 28912896), which IS the fixed patient."),
}

WHAT_IT_DOES_NOT_REMOVE: dict[str, str] = {
    "any site other than the testis": "Disease was disseminated in 4 of 14 miniature schnauzers "
                                      "(PMID 28543363), so every other site stays enumerated.",
    "the second primary from an inherited predisposition": (
        "NOT removed. Pedigree analysis in miniature schnauzers supports an inherited risk "
        "(PMID 28543363), so leaving the large breeds does not leave the predisposition."),
    "any hormone-dependent route": "There is none on this line to remove.",
    "the craniotomy's mortality": "Its risk factors are the tumour's, not the dog's.",
}

def mortality_by_presentation(n: int = 20_000, seed: int = 31) -> dict:
    """Treatment mortality split by WHERE THE DISEASE PRESENTS, which is a property of the dog.

    The single figure this line carried prices a craniotomy, ten radiation anaesthetics and six
    sonications: the brain presentation. The fixed patient presents in the lung as often as the brain,
    and that dog has no skull to open and no barrier to open, so it pays one lung operation and the
    drugs. Thoracoscopic resection of lung masses: 61 of 61 dogs survived to discharge and 1 of 57 had
    died by one month (PMID 38335731). Conditioned upward 1.0 to 1.5, as the craniotomy row is,
    because that cohort was 81% carcinomas selected as resectable through a scope, while this
    disease in these breeds usually involves the mediastinum as well (24 of 29, PMID 32323304).
    """
    import random

    from . import net_survival as nsv

    keep = {"mebendazole", "checkpoint antibody"}
    lung = (nsv.Episode(
        "lung lobectomy, 30-day death", 1, 57, times=1, conditioning=(1.0, 1.5), paid_by_day=30.0,
        species="dog", stratified="none",
        why="see mortality_by_presentation",
        source="61 dogs, thoracoscopic lung lobectomy, 1 of 57 dead at one month (PMID 38335731)"),
    ) + tuple(e for e in nsv.PROGRAMME_OF_RECORD if e.name in keep)
    out = {}
    for label, episodes in (("brain", nsv.PROGRAMME_OF_RECORD), ("lung", lung)):
        rng = random.Random(seed)
        draws = sorted(nsv.treatment_death(episodes, rng) for _ in range(n))
        out[label] = {"survives_the_treatment": round(1 - sum(draws) / n, 3),
                      "treatment_death_5th_to_95th": (round(draws[n // 20], 3),
                                                      round(draws[-n // 20], 3)),
                      "episodes": [e.name for e in episodes]}
    out["what_it_changes"] = (
        "The share that could not be split is split one level: presentation site is observable, so "
        "it is a NAMED stratum with its own figure. What remains inside each stratum is still a "
        "chance per procedure. It moves no closure, because no row closes in either stratum; it "
        "moves what a closure would cost the dog once one exists.")
    return out


STILL_OWED = (
    "Re-score the antibody constructs outside the skull, where the reason they were rejected does "
    "not apply.")
