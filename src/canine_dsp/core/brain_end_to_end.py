"""The brain site scored as one programme, end to end, with every one-time cost in the ledger.

Operation, then radiation in three nested fields (the bed, the whole brain, the spine), then the
tablets at the current 100 mg/kg, with and without a marrow graft. Every brain row is read at once
and the verdict is on the whole thing.

WHICH ROUTE TO THE BAR: every row here closes, where it closes, by cells reaching zero on or before
the last dose. The radiation and the graft are paid once at the start and the tablets run on behind
them. Nothing is credited to a mechanism that keeps killing after dosing: the graft's immune effect
is that kind of mechanism and has no measurement in this disease, so it is carried at zero.

THE WHOLE-BRAIN DOSE IS PRICED, NOT CAVEATED. In 105 dogs given 10 x 4 Gy for brain tumours, a
whole-brain equivalent dose above 30 Gy went with a hazard of death 1.72 to 2.22 times higher
(median 12.2 against 24.1 months; PMID 41420297, DOI 10.1111/vco.70038, read in full). The paper did
not record causes of death, so this is an association and is charged in full as if it were all harm:
an upper bound on the charge. Those dogs had other tumours; the brain is the same organ, so the harm
transfers and is labelled a transfer.
"""
from __future__ import annotations

import math
import random

from . import escape_by_escape as ebe
from . import net_survival as ns
from . import radiation_depth as rd
from . import the_marrow_graft_restored as graft

LN10 = math.log(10.0)
#: Equivalent uniform dose exponent and threshold, from the 105-dog analysis.
GEUD_EXPONENT = 4.0
WHOLE_BRAIN_GEUD_THRESHOLD_GY = 30.0
HAZARD_RATIO_ABOVE_THE_THRESHOLD = (1.72, 2.22)
MEDIAN_DAYS_BELOW_THE_THRESHOLD = 24.1 * 30.44
#: Share of the brain inside the full-dose bed field. Not a measurement of this dog; swept.
BED_SHARE_OF_THE_BRAIN = (0.05, 0.10, 0.15)
#: Whole-brain sessions out of the ten. Five is the course measured in dogs; ten is the whole axis.
WHOLE_BRAIN_SESSIONS = (5, 6, 10)
DOSE_PER_SESSION_GY = 4.0
TABLETS_MG_PER_KG = 100


def whole_brain_equivalent_dose(sessions: int, bed_share: float) -> float:
    """Equivalent uniform dose to the brain when the bed takes ten sessions and the rest `sessions`."""
    bed, rest = 10 * DOSE_PER_SESSION_GY, sessions * DOSE_PER_SESSION_GY
    a = GEUD_EXPONENT
    return (bed_share * bed ** a + (1.0 - bed_share) * rest ** a) ** (1.0 / a)


def _excess_death_from_the_brain_dose(sessions: int, horizon: float, rng: random.Random) -> float:
    worst = max(whole_brain_equivalent_dose(sessions, v) for v in BED_SHARE_OF_THE_BRAIN)
    if worst <= WHOLE_BRAIN_GEUD_THRESHOLD_GY:
        return 0.0
    base = math.log(2.0) / MEDIAN_DAYS_BELOW_THE_THRESHOLD
    hr = rng.uniform(*HAZARD_RATIO_ABOVE_THE_THRESHOLD)
    return 1.0 - math.exp(-(hr - 1.0) * base * horizon)


def _alive(sessions: int, with_graft: bool, n: int = 8_000, seed: int = 53) -> dict:
    """Alive at each horizon IF the programme clears, against standard care. The price, not the kill."""
    episodes = tuple(ns.PROGRAMME_OF_RECORD)
    if with_graft:
        episodes += (graft.BY_DISEASE_STATE["in remission at transplant"],)
    out = {}
    for h in ns.WITHIN_A_YEAR_GRID:
        rng = random.Random(seed)
        ours = soc = dead = 0.0
        for _ in range(n):
            d = ns.treatment_death(episodes, rng, True, h)
            d = 1.0 - (1.0 - d) * (1.0 - _excess_death_from_the_brain_dose(sessions, h, rng))
            ours += 1.0 - d
            dead += d
            soc += ns.standard_of_care_survival(rng, h)
        out[int(h)] = {"alive_if_it_clears": round(ours / n, 3), "treatment_death": round(dead / n, 3),
                       "net_against_standard_care": round((ours - soc) / n, 3)}
    return out


def the_whole_programme() -> dict:
    """Every brain row at once, per whole-brain option, with and without the graft."""
    from . import optimise as op
    from . import the_dose_lever as lever
    from .survivable import Organ

    lo, hi = graft.ALPHA_PER_GY
    central = (lo + hi) / 2.0
    regrown = rd.GROWTH_PER_DAY * 6.0 / LN10
    tablets = {s: rd.the_spine_on_the_tablets_alone()[
        f"tablets {TABLETS_MG_PER_KG} mg/kg, cells-lost share {s}"]["largest_burden_taken_to_zero_logs"]
        for s in ebe.SHARES}
    marrow_from_drugs = op.organ_loads(lever._x(TABLETS_MG_PER_KG / 200.0))[Organ.MARROW]
    room = 1.0 - marrow_from_drugs

    def clears_up_to(sessions: int) -> dict:
        field = rd.logs_removed(central, ((sessions, DOSE_PER_SESSION_GY),))
        return {s: round(field + t - regrown, 2) for s, t in tablets.items()}

    tissue = rd.brain_tissue()
    out = {"tablets_mg_per_kg": TABLETS_MG_PER_KG,
           "route_to_the_bar": "every row: cells reach zero on or before the last dose",
           "brain_tissue": {"field": "the bed, 10 sessions", "logs_to_remove": ebe.LOGS_AFTER_THE_OPERATION,
                            "clears_up_to_logs_by_cells_lost_reading": clears_up_to(10),
                            "detail": {k: v for k, v in tissue.items() if isinstance(v, (int, float, bool))}},
           "the_spine": {"field": "the spine, 10 sessions",
                         "clears_up_to_logs_by_cells_lost_reading": clears_up_to(10)},
           "marrow": {"load_from_the_drugs": round(marrow_from_drugs, 3),
                      "largest_fraction_of_marrow_in_the_spinal_field_that_fits": round(room, 3),
                      "fits_at_each_swept_marrow_fraction": {f: f <= room for f in rd.MARROW_IN_THE_SPINAL_FIELD},
                      "needs_the_graft": "ONLY IF the spine holds more than that share of the active "
                                         "marrow; below it the programme closes without a graft."},
           "by_whole_brain_sessions": {}}
    for k in WHOLE_BRAIN_SESSIONS:
        doses = [round(whole_brain_equivalent_dose(k, v), 1) for v in BED_SHARE_OF_THE_BRAIN]
        out["by_whole_brain_sessions"][k] = {
            "whole_brain_equivalent_dose_gy_across_bed_fractions": doses,
            "above_the_threshold": max(doses) > WHOLE_BRAIN_GEUD_THRESHOLD_GY,
            "fluid_inside_the_skull_clears_up_to_logs_by_cells_lost_reading": clears_up_to(k),
            "without_the_graft": _alive(k, False),
            "with_the_graft": _alive(k, True)}
    return out
