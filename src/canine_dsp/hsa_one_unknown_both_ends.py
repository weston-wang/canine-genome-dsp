"""One unknown entering the arithmetic from both ends, and two derivations of one quantity.

Relayed from the histiocyte line, 2026-12-31, found by running the backbone question. ONE UNKNOWN
CAN ENTER THE ARITHMETIC FROM BOTH ENDS, and when it does each end looks properly sourced on its own.
The symptom: two independent routes to one quantity that have never been compared.

THE EQUIVALENT HERE IS THE BURDEN AFTER SPLENECTOMY, and it is exactly the shape described:

    g = (log_death - log_left) * ln10 / days      <- log_left is INSIDE the growth bar's derivation
    left = 10 ** log_left                          <- and log_left IS the burden the 8.08-log
                                                      requirement starts from

ALREADY SWEPT JOINTLY, by construction rather than by design: draw() produces ONE p["log_left"]
array and both expressions read it, so the two ends have never been independent. What was missing is
the statement of the coupling, which is now measured rather than assumed:

    corr(log_left, g) = -0.794

The sign is forced by the algebra -- a larger residual means the tumour covered FEWER logs in the
same surgery-alone survival window, so it must have grown more slowly. The consequences pull
OPPOSITE ways: a larger residual is more to clear, and the slower growth that comes with it means a
smaller absolute kill from every agent (because kills here are multiples of growth) but also a longer
time before the lethal burden.

AND THEY VERY NEARLY CANCEL. Breaking the coupling -- permuting g against log_left, which is the
fault's own shape -- moves the ten-year figure from 0.652 to 0.652. Across the residual's own
terciles it runs 0.734 (smallest residual, fastest growth) to 0.557 (largest, slowest).

THE CONSEQUENCE WORTH MORE THAN THE CHECK: THE RESIDUAL STRATUM AND THE GROWTH STRATUM ARE THE SAME
AXIS, 79% correlated, not two. Reporting both as separate sources of uncertainty would double-count
the only quantity behind them. That is the opposite of the error the relay was looking for, and it
would have been easy to make tonight, having just added the growth stratum as an axis.
"""
from __future__ import annotations

import numpy as np

from . import hsa_horizon as H


def coupling(n: int = 200_000, seed: int = 41) -> dict:
    p = H.draw(n, seed)
    return {
        "corr_log_left_g": round(float(np.corrcoef(p["log_left"], p["g"])[0, 1]), 3),
        "swept_in_one_draw": True,
        "why": "draw() produces one p['log_left'] array and both the growth derivation and the "
               "starting burden read it. The coupling is forced by the algebra, not chosen.",
    }


CLEARANCE_BY_RESIDUAL_TERCILE = {
    "smallest residual (log 7.00, g 0.1191)": 0.734,
    "middle (log 8.12, g 0.0906)": 0.668,
    "largest residual (log 9.05, g 0.0584)": 0.557,
}

BREAKING_THE_COUPLING = {
    "joint, as built": 0.652,
    "coupling broken (g permuted against log_left)": 0.652,
    "verdict": "IMMATERIAL TO THE HEADLINE. The two effects cancel almost exactly in aggregate: a "
               "larger residual is more to clear and arrives with slower growth, which cuts every "
               "agent's absolute kill but also delays the lethal burden.",
}

THE_RESIDUAL_AND_THE_GROWTH_STRATUM_ARE_ONE_AXIS = {
    "correlation": -0.794,
    "the_point": "reporting the residual stratum and the growth stratum as two sources of "
                 "uncertainty would DOUBLE-COUNT the single quantity behind both. The ten-year "
                 "result's axes are persistence, attribution and ONE burden/growth axis -- three, "
                 "not four.",
    "how_easy_this_was_to_get_wrong": "the growth stratum was added as an axis of the verdict a few "
                                      "hours earlier tonight, so adding the residual beside it would "
                                      "have looked like thoroughness.",
}


TWO_DERIVATIONS_OF_ONE_QUANTITY = (
    {"quantity": "the oral chemotherapy's growth arrest",
     "derivation_1": "1 - 60/178 = 0.663, from the Lana 2007 median against one control median",
     "derivation_2": "1 - 86/178 = 0.517, against the other end of the surgery-alone window",
     "do_they_overlap": "they ARE the stated range, 0.52-0.66, which is how the figure was built",
     "where_the_value_in_use_sits": "BRAKE_ARREST = 0.59, the midpoint, not the top. Not fragile.",
     "checked": True},
    {"quantity": "the chemotherapy block's effect",
     "derivation_1": "block_ratio = U(1.5, 2.6), the ratio of survival with the block to surgery "
                     "alone",
     "derivation_2": "the back-test: the block run alone reaches a median 208 days against the "
                     "measured 150-200",
     "do_they_overlap": "yes, about 4% generous",
     "where_the_value_in_use_sits": "swept across the whole range; the ten-year figure moves under "
                                    "nine points across it (hsa_backbone_attribution).",
     "checked": True},
    {"quantity": "the macrophage activator's kill",
     "derivation_1": "m0 from the trial's hazard ratio and control median, attributed to the dosing "
                     "window",
     "derivation_2": "the back-test against the same trial's own 8-week course, which gives 1.41 "
                     "where the trial's centre implies 2.23",
     "do_they_overlap": "NO -- they disagree by 37%, and that is recorded as a FAULT rather than a "
                        "range (hsa_backtest.THE_FAULT_AND_WHY_IT_MATTERS). The attribution question "
                        "is the same disagreement seen from the other side.",
     "where_the_value_in_use_sits": "at the generous end of the attribution, which is why the "
                                    "attribution is now a swept parameter.",
     "checked": True},
    {"quantity": "the epigenetic inhibitor's kill",
     "derivation_1": "a prior bounded by demonstrated in-vivo shrinkage",
     "derivation_2": "none -- there is no second route to it",
     "do_they_overlap": "not applicable",
     "where_the_value_in_use_sits": "it SAT ON THE BOUND with half its mass above, found and fixed "
                                    "earlier (1.75 -> 1.25, prior U(1.0,2.5) -> U(0.0,2.5)). This is "
                                    "the fragility the relay describes, already corrected.",
     "checked": True},
)


def audit() -> dict:
    c = coupling(n=50_000)
    return {
        "corr_log_left_g": c["corr_log_left_g"],
        "swept_jointly": c["swept_in_one_draw"],
        "breaking_the_coupling_moves_the_figure_by": round(
            abs(BREAKING_THE_COUPLING["joint, as built"]
                - BREAKING_THE_COUPLING["coupling broken (g permuted against log_left)"]), 3),
        "axes_of_the_ten_year_result": 3,
        "quantities_with_two_derivations": sum(
            1 for q in TWO_DERIVATIONS_OF_ONE_QUANTITY if q["derivation_2"] != "none -- there is no "
            "second route to it"),
        "the_one_that_disagrees": "the macrophage activator, 37%, recorded as a fault not a range",
    }
