"""Dosing windows that bound the EVIDENCE rather than the drug, carried as priors instead of points.

M.105 censused every divisor on this line and found that of the six windows in the B-body closing
programme, two limit a drug in a dog and four do not. M.106 said the worst of them was "applied, not
merely recorded". IT WAS NOT. The correction was applied inside a throwaway computation and the stored
profile still reads 50.0 days, so M.106(c)'s closure of the B brain row was computed against a value
this repository does not hold. That is the defect this module exists to stop: A COMPUTATION IS NOT A
CHANGE, and saying "applied" when only the computation ran is the same class as writing a guard and
not running it.

WHY A PRIOR AND NOT A NEW POINT. Replacing 50 days with a more generous point would be the same error
in the other direction -- a reading at a bound, chosen because it flatters the answer. The project
rule is explicit: a figure that bounds the evidence gets a prior with its mass on the side the evidence
does not exclude, and every verdict is reported across it. So the stored scalar is LEFT AT ITS FLOOR,
which is the conservative reading, and the prior lives here, beside the reason, where a verdict that
depends on it has to name it.

THE ITEM. The tandem CD19/CD20 CAR-T carries sustainable_days = hard_cap_days = 50.0. Its own fields
read "in vitro only (PMID 42480604); toxicity and persistence in vivo NOT FOUND" and "Assumed to share
the single-antigen CAR's class profile INCLUDING THE MOUSE-BINDER PERSISTENCE CAP; nothing here is
measured." It is the shortest hard cap in the B-body closing programme and in both brain programmes and
gates all three. It is also the `sustainable_days = None` item owed since M.76 -- never missing, only
inherited.

DIRECTION, STATED. A window read too SHORT makes clearing harder, so the floor over-states every
requirement and cannot flatter a closure. A window read too LONG is the dangerous direction, which is
why the ceiling is the longest window any agent on this line carries rather than anything larger.
"""
from __future__ import annotations

import math
from typing import Dict

#: The floor is the inherited in-vitro cap itself. The evidence excludes nothing above it: it stops
#: there. The ceiling is 365 days, the longest window any agent on this line carries (the two
#: vaccines), so the prior cannot reach beyond what this catalogue already tolerates elsewhere.
TANDEM_CART_WINDOW_PRIOR = (50.0, 365.0)
TANDEM_CART_WINDOW_STORED = 50.0
TANDEM_CART_PROFILE_KEY = "tandem CD19/CD20 CAR-T"

EVIDENCE_KIND = "where the reports stop"   # not documented harm, not a dose ceiling
WHY = (
    "in vitro only (PMID 42480604); persistence in vivo NOT FOUND; inherited from the single-antigen "
    "CAR's class profile INCLUDING ITS MOUSE-BINDER PERSISTENCE CAP, and nothing in it is measured"
)


def window_points() -> Dict[str, float]:
    """The three points every verdict depending on this window must be reported at."""
    lo, hi = TANDEM_CART_WINDOW_PRIOR
    return {"floor (stored, conservative)": lo,
            "geometric mean": round(math.sqrt(lo * hi), 1),
            "ceiling": hi}


def the_stored_value_is_the_floor_not_a_measurement() -> Dict[str, object]:
    """Guard data: the scalar in the toxicity profile is a FLOOR, and nothing may read it as measured."""
    from canine_dsp.core import lymphoma_toxicity as TX

    prof = TX.profile_for("tandem CD19/CD20 CAR-T (canine binder) [buildable]")
    lo, hi = TANDEM_CART_WINDOW_PRIOR
    return {
        "stored_sustainable_days": prof.sustainable_days,
        "stored_hard_cap_days": prof.hard_cap_days,
        "stored_equals_the_prior_floor": prof.sustainable_days == lo,
        "measured_in_dogs": prof.measured_in_dogs,
        "evidence_kind": EVIDENCE_KIND,
        "why": WHY,
        "a_verdict_that_depends_on_this_must_be_reported_at": window_points(),
        "direction": (
            "Too SHORT over-states every requirement and cannot flatter a closure, so the floor is the "
            "conservative reading and is what the repository stores. Too LONG is the dangerous "
            "direction, so the ceiling is the longest window this catalogue already tolerates."
        ),
    }
