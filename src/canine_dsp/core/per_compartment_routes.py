"""Two brain compartments need two delivery routes, and the route table was read as a choice of one.

WHY THIS EXISTS

On 2026-12-31 the bundling fault in the brain rows was corrected: one kill had been computed from the
delivery route's PARENCHYMAL gain and credited in the spinal fluid as well, so a transcranial focused
beam was being given credit for a tissue gain it does not deliver there. Correcting it left the
leptomeningeal and spinal-fluid compartment OPEN at every resistance fold -- a compartment seeded in
19 of 19 dogs, so not a corner.

The answer was already in the route table and had never been read, because the table was treated as a
MENU: `full_ledger.ROUTE` names one route and every verdict is computed under it. The two compartments
do not have the same problem, so they do not have the same answer.

  * `transcranial focused ultrasound, volumetric, no implant` gives a parenchymal gain of 4.95 and a
    fluid gain of 0.74. It closes the invading edge and leaves the fluid open.
  * `intrathecal bolus into the cisterna magna` gives a fluid gain of 10.5 and a parenchymal gain of
    0.89, because penetration from fluid into tissue is a few millimetres. It closes the fluid at no
    resistance (+0.2418/day) and at fourfold (+0.0719), and leaves the invading edge open.

So the programme carries BOTH, each against the compartment it is for. That is not a new device or a
new agent: both routes are obtainable for a dog today, the intrathecal one is routine in dogs at about
one complication in 112, and it matches meningeal enhancement in 19 of 19 dogs by being diffuse.

WHAT IT COSTS, AND WHERE THE COST GOES. One bolus per drug cycle is roughly six over the drug phase,
which is six more anaesthetic episodes in the net-survival ledger -- the contributor a single cohort
percentage misses entirely, because it scales with the SCHEDULE and not with the drugs. The
complication rate itself is a COMPLICATION and not a death, so it belongs on the toxicity budget and
not in the mortality ledger; putting it in the mortality ledger would be the category error this line
already caught once with the endophthalmitis rate, which is sight loss and not death.

WHAT IS NOT CLAIMED. No agent in this programme has canine intrathecal safety data, which is stated in
the route's own record and is not fixed by using the route. And at twentyfold resistance the fluid
still does not close on the intrathecal route alone (-0.0138/day); it closes there on low-dose
lomustine in a dog that responds, as the extracranial sites do.
"""

from __future__ import annotations

from . import delivery_budget as db
from . import net_survival as ns
from .catalogue import LEPTOMENINGEAL, PARENCHYMA

PARENCHYMAL_ROUTE = "transcranial focused ultrasound, volumetric, no implant"
FLUID_ROUTE = "intrathecal bolus into the cisterna magna"

#: One bolus per drug cycle over the drug phase, the same count and the same reasoning as the
#: sonications it sits beside.
INTRATHECAL_SESSIONS = 6

INTRATHECAL_ANAESTHESIA = ns.Episode(
    "anaesthesia, per intrathecal bolus", 0, 0, times=INTRATHECAL_SESSIONS,
    conditioning=(1.0, 1.0), paid_by_day=180.0, species="dog",
    stratified="published, not separable",
    why="One bolus per drug cycle, spread across the drug phase, alongside the sonications. The "
        "procedure's own complication rate, about 1 in 112 in dogs, is a COMPLICATION and not a "
        "death, so it is charged on the toxicity budget and deliberately not here: charging a "
        "non-fatal harm as mortality is the category error this line already caught with the "
        "endophthalmitis rate, which is sight loss and not death.",
    source="rate drawn from the anaesthetic range in net_survival, not from a cohort of its own")


def by_compartment(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    """Each compartment's margin under BOTH routes, so the mismatch is visible rather than averaged."""
    from . import full_ledger as fl

    out = {}
    original = fl.ROUTE
    try:
        for route in (PARENCHYMAL_ROUTE, FLUID_ROUTE):
            r = db.ROUTES_BY_NAME[route]
            fl.ROUTE = route
            out[route] = {
                "parenchymal_gain": round(r.central_parenchymal_gain(), 3),
                "fluid_gain": round(r.central_fluid_gain(), 3),
                "margins": {
                    f"{f:g}x": {
                        "invading edge": round(fl.margin_with_potency_penalty(f, PARENCHYMA), 4),
                        "leptomeninges and fluid": round(
                            fl.margin_with_potency_penalty(f, LEPTOMENINGEAL), 4)}
                    for f in folds},
            }
    finally:
        fl.ROUTE = original
    out["the_programme"] = (
        f"BOTH. {PARENCHYMAL_ROUTE} for the invading edge and {FLUID_ROUTE} for the leptomeninges "
        f"and spinal fluid. The route table was being read as a choice of one, and the two "
        f"compartments do not have the same problem.")
    return out


def the_gate_with_both_routes(control_share: float = 1.0) -> dict:
    """Net survival once the extra anaesthetic episodes the second route needs are charged."""
    before = ns.score_curve("programme of record", control_share,
                            episodes=tuple(ns.PROGRAMME_OF_RECORD),
                            grid=ns.WITHIN_A_YEAR_GRID)
    after = ns.score_curve("programme of record with both delivery routes", control_share,
                           episodes=tuple(ns.PROGRAMME_OF_RECORD) + (INTRATHECAL_ANAESTHESIA,),
                           grid=ns.WITHIN_A_YEAR_GRID)
    return {
        "passes": after.passes,
        "failing_horizons": after.failing_horizons,
        "extra_anaesthetic_episodes": INTRATHECAL_SESSIONS,
        "by_horizon": {
            f"{b.horizon_days:g} days": {
                "alive_with_one_route": round(b.alive_under_the_programme, 4),
                "alive_with_both": round(a.alive_under_the_programme, 4),
                "net_against_standard_of_care": round(
                    a.alive_under_the_programme - a.alive_under_standard_of_care, 4)}
            for b, a in zip(before.points, after.points)},
    }
