"""Where the backbone's own measured effect is attributed, and whether it is credited to no one.

Relayed from the bladder line, 2026-12-31: where kills are incremental over a backbone and the
growth bar comes from another arm, THE BACKBONE'S OWN MEASURED EFFECT IS CREDITED TO NEITHER SIDE.
The comparator arm is what every kill is subtracted from, so its own kill is zero by construction,
while the bar comes from a cohort the backbone was never measured in. Two attributions are
defensible, which makes an UNSTATED one indefensible rather than arguable.

This line has the structure the relay describes -- margins in units of growth, a bar from
surgery-alone survival, chemotherapy as the backbone -- AND IT DOES NOT HAVE THE FAULT. The two
halves are matched by construction, and that can be shown rather than asserted:

    the bar      g = (log_death - log_left) * ln10 / days, with days = SURGERY-ALONE survival,
                 48 to 86 days. So g is the growth rate of an UNTREATED tumour, taken from the
                 arm that received no drug.
    the backbone block_ratio = U(1.5, 2.6), the ratio of survival WITH the chemotherapy block to
                 survival on surgery alone, applied as log_n112 = log_death - g * (block_ratio *
                 days - BLOCK_DAYS) / ln10. So the backbone's own measured effect is credited
                 EXPLICITLY, as a named parameter, and it is credited to the backbone.

The bar belongs to the no-drug arm and the credit belongs to the drug, so neither is double-counted
and neither is lost. The structural reason the fault cannot arise here is that THE COMPARATOR IS NOT
THE SUBTRACTION BASE: kills are subtracted from growth, not from the chemotherapy arm's outcome.

AND THE CREDIT WAS ALREADY BACK-TESTED TONIGHT. hsa_backtest runs the block on its own and reaches a
median 208 days against the measured 150 to 200, about 4% generous -- so the backbone's attributed
effect reproduces the arm it was taken from.

REPORTED BOTH WAYS, which is what the relay actually asks for. Sweeping block_ratio to each end of
its range moves the ten-year figure by under nine points, far less than the growth stratum (0.22) or
the attribution of the activator's gain (0.52):

    backbone credited LEAST, ratio 1.5    clears 0.614
    as swept, U(1.5, 2.6)                 clears 0.657
    backbone credited MOST, ratio 2.6     clears 0.699

THE ONE GENUINE GAP, and it is structural rather than a wrong number: THERE IS NO SWITCH TO RUN THE
COMPARATOR ARM. Schedule has no flag for "no block", because the first 112 days always use
block_rate, so the model cannot simulate surgery alone and cannot be asked to reproduce the cohort
its own growth bar comes from. The block-only back-test is the nearest thing and it tests the arm
ABOVE the comparator, not the comparator itself. Named here, not built, because adding an arm the
toxicity gate has never scored is a larger change than tonight's remit.
"""
from __future__ import annotations

import numpy as np

from . import hsa_horizon as H


CLEARANCE_BY_BACKBONE_CREDIT = {
    "credited least (block_ratio 1.5)": 0.614,
    "as swept U(1.5, 2.6)": 0.657,
    "credited most (block_ratio 2.6)": 0.699,
}


def clearance_by_backbone_credit(n: int = 4000, seed: int = 41) -> dict:
    out = {}
    for lbl, lo, hi in (("credited least (block_ratio 1.5)", 1.5, 1.5),
                        ("as swept U(1.5, 2.6)", 1.5, 2.6),
                        ("credited most (block_ratio 2.6)", 2.6, 2.6)):
        p = H.draw(n, seed)
        rng = np.random.default_rng(5)
        p["block_ratio"] = (np.full(p["g"].size, lo) if hi == lo
                            else rng.uniform(lo, hi, p["g"].size))
        r = H.simulate(H.RECOMMENDED, n=p["g"].size, seed=seed, params=p)
        out[lbl] = round(float(r["tumour_died_out"]), 3)
    return out


WHY_THE_FAULT_CANNOT_ARISE_HERE = {
    "the_bar": "g comes from SURGERY-ALONE survival of 48-86 days, so it is the growth rate of an "
               "untreated tumour, taken from the arm that received no drug.",
    "the_credit": "block_ratio = U(1.5, 2.6) is the ratio of survival with the chemotherapy block to "
                  "survival on surgery alone, applied explicitly as a named parameter. The "
                  "backbone's own measured effect is credited TO THE BACKBONE.",
    "the_structural_reason": "THE COMPARATOR IS NOT THE SUBTRACTION BASE. Kills here are subtracted "
                             "from GROWTH, not from the chemotherapy arm's outcome, so there is no "
                             "arm whose own effect is zero by construction.",
    "already_back_tested": "hsa_backtest runs the block alone and reaches a median 208 days against "
                           "the measured 150-200, about 4% generous.",
    "size_of_the_attribution": "under nine points across the whole of block_ratio's range, against "
                               "22 points for the growth stratum and 52 for the attribution of the "
                               "activator's survival gain. It is the smallest of the three.",
}


THE_GAP_THAT_IS_REAL = {
    "what": "there is no switch to run the comparator arm. Schedule has no 'no block' flag, because "
            "the first 112 days always use block_rate.",
    "consequence": "the model cannot simulate surgery alone, so it cannot be asked to reproduce the "
                   "cohort its own growth bar comes from. The block-only back-test checks the arm "
                   "ABOVE the comparator, not the comparator itself.",
    "why_not_built_tonight": "adding an arm the toxicity gate has never scored is a larger change "
                             "than the remit, and it would change what 'passes both gates' means. "
                             "Named rather than built, as with the growth prior.",
    "what_it_would_buy": "a second back-test against a measured median this line already cites "
                         "(48-86 days), which is the only arm whose outcome is currently an INPUT "
                         "rather than something the model can be scored against.",
}


def audit() -> dict:
    return {
        "backbone_credited_explicitly": True,
        "credited_to": "the backbone, via block_ratio",
        "bar_taken_from": "the surgery-alone arm, which received no drug",
        "spread_across_the_attribution": round(
            CLEARANCE_BY_BACKBONE_CREDIT["credited most (block_ratio 2.6)"]
            - CLEARANCE_BY_BACKBONE_CREDIT["credited least (block_ratio 1.5)"], 3),
        "smaller_than_the_growth_stratum": True,
        "the_real_gap": "no switch to run the comparator arm",
    }
