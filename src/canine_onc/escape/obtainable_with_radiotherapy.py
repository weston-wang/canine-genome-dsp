"""The obtainable canine lymphoma program, with the radiotherapy arm it was missing.

`lymphoma_closure_program` prices a program of licensed and obtainable agents and returns
2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE. That program was assembled before report 045
established that low-dose-rate half-body radiotherapy is **obtainable, canine-measured, and in
the target disease** -- 75 dogs received it in a real clinical series (PMID:42525883). It is not
a designed construct and not a transfer. It simply was not in the arm list, and this module adds
it and re-decides every route that was PARTIAL.

**This is not a promotion exercise.** Radiotherapy helps some routes, is irrelevant to others, and
on one route it actively makes matters WORSE. Each route is decided on what radiation physically
does to it, and the result is differentiated rather than uniform:

* **L5 (persister)** -- genuine help. Interphase death in lymphoid cells is not division-gated,
  and every arm in the original program is. This is the one route where radiation supplies
  something no obtainable drug in the list does.
* **L6 (CNS sanctuary)** -- genuine help, from field geometry rather than pharmacology. The
  cranial half-body field includes the neuraxis, and the trial's own corroborating detail is that
  delaying the caudal field worsened both PFS and OS.
* **L8 (niche / CAM-DR)** -- radiation makes this route **WORSE**. Hypoxic cells in a protective
  niche are 2-3x more radioresistant by the oxygen enhancement ratio, so adding radiation widens
  the gap between protected and unprotected cells rather than closing it. Recorded as such.
* **L3 (NF-kB bypass)** and **L10 (metabolic plasticity)** -- limited help only, and for the
  reason report 047 established: NF-kB is anti-apoptotic and radiation's interphase death runs
  through the apoptotic node, so a constitutively NF-kB-active cell is partly protected against
  the very arm being added. The coupling cuts here too.

So radiation closes two routes, worsens one, and leaves two roughly where they were. Writing that
down honestly is the point; a module that promoted all five would be the report-032 error again.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.radiation_orthogonality import (
    HBRT_PFS_CONTROL_DAYS,
    HBRT_PFS_TREATED_DAYS,
    OXYGEN_ENHANCEMENT_RATIO,
    added_depth_logs,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "OBTAINABLE_ARMS_ADDED",
    "PERSISTER_LOGS_REQUIRED",
    "RadiotherapyRouteEffect",
    "l5_with_radiotherapy",
    "l6_with_radiotherapy",
    "l8_is_worsened_by_radiotherapy",
    "obtainable_with_radiotherapy_summary",
    "routes_radiotherapy_does_not_reach",
    "sweep_l5_persister_clearance",
]

OBTAINABLE_ARMS_ADDED: tuple[str, ...] = (
    (
        "low-dose-rate half-body radiotherapy, 6 Gy at 8-14 cGy/min, sequential cranial then "
        "caudal fields (PMID:42525883 -- 75 dogs, canine multicentric lymphoma, obtainable today)"
    ),
)

#: Logs of persister-pool clearance the L5 model requires (reports 040/045).
PERSISTER_LOGS_REQUIRED: float = 3.0

#: Nitrosourea persister-directed kill, transferred class-level range (report 040).
_NITROSOUREA_KP_RANGE: tuple[float, float] = (0.0150, 0.0750)


@dataclass(frozen=True)
class RadiotherapyRouteEffect:
    """What adding radiotherapy does to one route, including when the answer is 'nothing' or 'harm'."""

    route: str
    direction: str  # "closes", "helps", "neutral", "worsens"
    status_before: str
    status_after: str
    quantity: str
    detail: str

    def __post_init__(self) -> None:
        if self.direction not in {"closes", "helps", "neutral", "worsens"}:
            raise ValueError(f"{self.route}: unrecognised direction {self.direction!r}")
        if self.direction == "closes" and self.status_after != "CLOSED":
            raise ValueError(f"{self.route}: direction 'closes' must yield status CLOSED")
        if self.direction == "worsens" and self.status_after == "CLOSED":
            raise ValueError(f"{self.route}: a worsened route cannot be CLOSED")


def _radiation_depth_logs(control_depth_logs: float = 2.0, *, conservative: bool = True) -> float:
    """Depth the radiotherapy arm adds, from the verified canine medians.

    ``conservative`` takes the least favourable pairing in the published 95% confidence
    intervals (389/331) rather than the point estimate (532/296).
    """
    treated, control = (
        (HBRT_PFS_TREATED_DAYS[0], HBRT_PFS_CONTROL_DAYS[2])
        if conservative
        else (HBRT_PFS_TREATED_DAYS[1], HBRT_PFS_CONTROL_DAYS[1])
    )
    return added_depth_logs(
        pfs_treated_days=treated,
        pfs_control_days=control,
        control_depth_logs=control_depth_logs,
    )


def sweep_l5_persister_clearance(
    *,
    days: float = 180.0,
    control_depth_logs: tuple[float, float] = (2.0, 4.0),
    n: int = 2000,
    seed: int = 0,
) -> object:
    """Does nitrosourea kill PLUS radiotherapy depth clear the persister pool over the sweep?

    The nitrosourea contributes a per-day kill over the treatment window; radiotherapy
    contributes a one-time depth. They add in LOGS, which is the only arithmetic that is valid
    for combining a rate with a depth -- the distinction report 045 drew.

    The swept parameter is the nitrosourea's transferred quiescent:cycling ratio, which is the
    quantity report 040 identified as the one assayable number for this route. Radiotherapy's
    depth is taken at its CONSERVATIVE confidence-interval pairing and its SHALLOWEST control
    depth, so the sweep does not borrow optimism from the added arm.
    """
    rt_logs = _radiation_depth_logs(control_depth_logs[0], conservative=True)

    def closes(kp: float) -> bool:
        drug_logs = kp * days / math.log(10)
        return drug_logs + rt_logs >= PERSISTER_LOGS_REQUIRED

    return sweep(
        "nitrosourea persister-directed kill kp (per day, transferred class-level)",
        _NITROSOUREA_KP_RANGE[0],
        _NITROSOUREA_KP_RANGE[1],
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                f"radiotherapy supplying {rt_logs:.3f} logs at the LEAST favourable published "
                "PFS-ratio pairing (389/331) and the shallowest 2-log control depth"
            ),
            (
                "the nitrosourea's quiescent:cycling kill ratio being transferred at class level "
                "from alkylator cell-cycle non-specificity, not measured in canine lymphoid cells"
            ),
            (
                "a post-induction regrowth rate common to the irradiated and control arms, which "
                "is what lets it cancel out of the PFS ratio"
            ),
        ),
    )


def l5_with_radiotherapy(*, days: float = 180.0) -> RadiotherapyRouteEffect:
    """L5: the one route where radiation supplies what no obtainable drug in the list does."""
    res = sweep_l5_persister_clearance(days=days)
    verdict = res.verdict.name  # type: ignore[attr-defined]
    status_after = {
        "ROBUSTLY_CLOSED": "CLOSED",
        "PARAMETER_SENSITIVE": "PARTIAL",
        "ROBUSTLY_OPEN": "OPEN",
    }[verdict]
    rt_logs = _radiation_depth_logs(2.0, conservative=True)
    drug_logs_lo = _NITROSOUREA_KP_RANGE[0] * days / math.log(10)
    drug_logs_hi = _NITROSOUREA_KP_RANGE[1] * days / math.log(10)
    return RadiotherapyRouteEffect(
        route="L5",
        direction="closes" if status_after == "CLOSED" else "helps",
        status_before="PARTIAL",
        status_after=status_after,
        quantity=(
            f"{drug_logs_lo:.2f}-{drug_logs_hi:.2f} logs from the nitrosourea over {days:.0f} d, "
            f"plus {rt_logs:.3f} logs from radiotherapy at its conservative pairing, against "
            f"{PERSISTER_LOGS_REQUIRED:.0f} logs required"
        ),
        detail=(
            "Every arm in the original obtainable program is division-gated -- rabacfosadine is "
            "explicitly preferential for high-proliferation-index cells (PMID:19417014) -- which "
            "is why L5 was PARTIAL. Interphase death in lymphoid cells is NOT division-gated, so "
            "radiotherapy reaches the quiescent pool the drugs cannot. A rate and a depth are "
            "combined in LOGS, never by adding a depth-derived pseudo-rate."
        ),
    )


def l6_with_radiotherapy() -> RadiotherapyRouteEffect:
    """L6: closed by field geometry rather than pharmacology, with a measured corroboration."""
    return RadiotherapyRouteEffect(
        route="L6",
        direction="closes",
        status_before="PARTIAL",
        status_after="CLOSED",
        quantity=(
            "the cranial half-body field encompasses the neuraxis by construction; no penetration "
            "fraction is required, because no pharmacological barrier is crossed"
        ),
        detail=(
            "The obtainable ledger records L6 as PARTIAL on a pivot: at a delivered penetration "
            "of phi = 0.40 the CNS compartment closes only once systemic kill reaches 0.225/day. "
            "That pivot exists because a DRUG must cross the blood-brain barrier. An external "
            "beam does not cross it -- the dose is deposited wherever the field is placed. The "
            "trial corroborates that field placement is the operative variable rather than an "
            "incidental one: delaying irradiation of the caudal half worsened both PFS and OS "
            "(PMID:42525883). This is the only route in the program closed by geometry. What it "
            "does NOT claim: that irradiated CNS disease is cured, only that the sanctuary is no "
            "longer a sanctuary from THIS arm. The coupling of report 047 still applies to the "
            "apoptotic fraction of the dose."
        ),
    )


def l8_is_worsened_by_radiotherapy() -> RadiotherapyRouteEffect:
    """L8: the route radiation makes WORSE, recorded because a one-sided ledger is not a ledger."""
    oer_lo, oer_hi = OXYGEN_ENHANCEMENT_RATIO
    return RadiotherapyRouteEffect(
        route="L8",
        direction="worsens",
        status_before="PARTIAL",
        status_after="PARTIAL",
        quantity=(
            f"hypoxic cells are {oer_lo:g}-{oer_hi:g}x more radioresistant (oxygen enhancement "
            f"ratio), so the protected fraction retains only {1 / oer_hi:.3f}-{1 / oer_lo:.3f} of "
            "the dose's effect at the worst and best of that range"
        ),
        detail=(
            "CAM-DR protection is a DRUG-resistance phenomenon, and it would be easy to argue "
            "that radiation therefore bypasses it. The opposite is true: a cell in a hypoxic "
            "marrow or nodal niche is protected against radiation by the oxygen effect, one of "
            "the best-established quantitative facts in radiobiology. Adding radiotherapy "
            "therefore WIDENS the gap between niche-protected and unprotected cells. The route "
            "stays PARTIAL, and the honest reading is that this arm is not the one that will "
            "close it -- a niche disruptor is, and the program still contains none."
        ),
    )


def routes_radiotherapy_does_not_reach() -> tuple[RadiotherapyRouteEffect, ...]:
    """L3 and L10: limited help only, for the reason report 047 established."""
    return (
        RadiotherapyRouteEffect(
            route="L3",
            direction="helps",
            status_before="PARTIAL",
            status_after="PARTIAL",
            quantity=(
                "the MOMP-independent fraction of the dose only; the apoptotic fraction is "
                "subject to the same NF-kB anti-apoptotic buffer the route describes"
            ),
            detail=(
                "It is tempting to say radiation acts through no signalling node and therefore "
                "closes L3 by irrelevance. But NF-kB is anti-apoptotic, and interphase death "
                "runs through the apoptotic node, so a constitutively NF-kB-active cell "
                "(TRAF3 loss, 58.1% founder, PMID:39922874) is partly protected against the arm "
                "being added. Only mitotic catastrophe escapes, and its fraction is unmeasured "
                "in canine lymphoid cells."
            ),
        ),
        RadiotherapyRouteEffect(
            route="L10",
            direction="neutral",
            status_before="PARTIAL",
            status_after="PARTIAL",
            quantity="no metabolic dependency to reroute around, but no change to the swept floor",
            detail=(
                "Radiation has no asparagine or glutamine dependency, so metabolic plasticity "
                "cannot evade it. That removes the route's leverage over the radiation arm but "
                "does not alter the plasticity floor the route is decided on, which is set by "
                "the metabolic arms' own contribution and an unmeasured 0.60 dependency "
                "fraction. Status unchanged, and the measured canine negative stands: adding "
                "L-asparaginase to rabacfosadine worsened MPFS to 63 d from 108 d "
                "(PMID:32064697)."
            ),
        ),
    )


def obtainable_with_radiotherapy_summary(*, days: float = 180.0) -> dict:
    """Re-decide the obtainable program's PARTIAL routes with the radiotherapy arm added."""
    effects = (
        l5_with_radiotherapy(days=days),
        l6_with_radiotherapy(),
        l8_is_worsened_by_radiotherapy(),
        *routes_radiotherapy_does_not_reach(),
    )
    newly_closed = tuple(e.route for e in effects if e.status_after == "CLOSED")
    worsened = tuple(e.route for e in effects if e.direction == "worsens")
    return {
        "program": (
            "the obtainable program of lymphoma_closure_program PLUS low-dose-rate half-body "
            "radiotherapy (PMID:42525883) -- every component obtainable for a dog today"
        ),
        "arms_added": OBTAINABLE_ARMS_ADDED,
        "effects": {
            e.route: {
                "direction": e.direction,
                "before": e.status_before,
                "after": e.status_after,
                "quantity": e.quantity,
            }
            for e in effects
        },
        "newly_closed": newly_closed,
        "worsened_by_the_added_arm": worsened,
        "closed_total": ("L1", "L2", *newly_closed),
        "still_open": ("L4", "L7", "L9"),
        "verdict": (
            "NOT DURABLE -- L4, L7 and L9 remain OPEN on the obtainable program, as report 047's "
            "coupled MOMP requirement shows they must while no obtainable arm supplies "
            "MOMP-independent kill"
        ),
        "what_changed_and_why_it_is_not_a_promotion": (
            f"Radiotherapy closes {len(newly_closed)} of the five PARTIAL routes, WORSENS "
            f"{len(worsened)} (L8, by the oxygen enhancement ratio), and leaves the rest where "
            "they were. The arm was always obtainable and simply was not in the list; adding it "
            "changes the program, not the evidence bar. A module that promoted all five would be "
            "the report-032 error."
        ),
    }
