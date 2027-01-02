"""The three remaining open lymphoma routes collapse onto ONE transferred quantity.

What reports 036-040 left
-------------------------
After report 040 the designed lymphoma program stands at 2 CLOSED / 5 PARTIAL / 3 OPEN, and
the three open routes are L4 (apoptosis resistance), L7 (clonal heterogeneity) and L9 (immune
evasion). Each was reported with its own requirement, and each requirement was framed as if it
needed its own experiment. It does not. All three are satisfied -- or not -- by the same
number: **the per-day kill an antigen-directed cellular effector delivers in a dog.**

* **L4 by irrelevance.** An anti-apoptotic buffer is a block on the *intrinsic* pathway at
  MOMP. Effector-mediated cytolysis does not traverse it: granzyme B cleaves caspase-3 and
  BID directly, and complement MAC is frankly lytic. A BCL2-high clone is therefore not
  shielded from this arm the way it is shielded from a BH3-mimetic. This is the SAME closure
  pattern the program already uses for L1 and L2 -- closure by irrelevance, where the escape
  mechanism is simply not in the arm's causal path.
* **L7 by mechanism independence.** The measured canine cross-resistance (187 dogs,
  PMID 38961691) is cross-resistance to CHEMOTHERAPY rescue -- CCNU, L-asparaginase/prednisone
  and rabacfosadine. An antigen-directed effector shares no resistance mechanism with
  alkylators or antimetabolites, so the resistant tail is not cross-resistant to it. The
  condition that replaces potency here is ANTIGEN RETENTION in the tail, which report 035
  already quantified.
* **L9 by raising the ceiling.** Report 036 asked for checkpoint relief of 0.818 and report 035
  explained why that is hopeless: at 1.10x the bar the persistence needed for 3 logs is 11,344
  days, because the requirement scales as (x-1)^-2. The tractable target was never the
  checkpoint; it is the ceiling itself.

So the question is one question, and this module asks it once.

Why a transfer is available here and was refused for L4-in-B
------------------------------------------------------------
No canine CAR-T potency exists. The transfer therefore fills a void. It does NOT contradict
the one measured canine effector figure (caninized anti-CD20 mAb, 0.099/day, PMID 38662527),
because that is a different modality with a different mechanism -- Fc-mediated ADCC/CDC against
synapse-forming cytolysis -- and ``evidence.py`` is explicit that *"a transfer bounds a quantity
(floor or ceiling), it never contradicts the native number for another compound."* Contrast
report 040's refusal: transferring nanomolar human venetoclax potency onto a measured canine
288 uM B-cell mean would have overwritten a CONTRARY native number, which invariant 2 forbids.
The canine CAR-T pilot is *consistent* with a potent effector (8/11 nodal responses,
PMID 42969556), not contrary to one, so nothing native is being overwritten.

The transfer is a CEILING, and that is why nothing here closes
---------------------------------------------------------------
Human CD19 CAR-T products carry a decade of construct and manufacturing optimisation that
canine constructs do not. The transferred potency therefore bounds a canine construct from
ABOVE, not below. A closure resting on an optimistic bound is the report-032 error wearing a
different hat, so this module **structurally refuses CLOSED** (:func:`_status_capped_at_partial`)
and reports PARTIAL at best, however favourable the arithmetic. What it buys instead is
precision: three vague "unmeasured" routes become three numeric thresholds on one quantity,
and a named construct-quality discount with its own pivot.

The derivation
--------------
Kill is read off depth and time, exactly as ``delivery_calibration`` does for CHOP:

    k_gross = g + (CR depth in logs) * ln(10) / (time to CR in days)

with the growth bar ``g`` added because the clone grows while being killed. Both inputs are
swept rather than fixed: CR depth over the platform's existing 2-4 log bracket (never measured
in dogs, and the same unknown report 037 identified), and time to CR over 30-90 days.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cell_therapy import required_persistence_days
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.immune_dynamics import ImmuneControl, min_checkpoint_relief
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CONSTRUCT_QUALITY_SWEEP",
    "CR_DEPTH_LOGS",
    "MOMP_INDEPENDENT_RETENTION",
    "TIME_TO_CR_DAYS",
    "EffectorTransfer",
    "antigen_retention_requirement",
    "construct_discount_pivot",
    "effector_kill_bracket",
    "effector_route_ledger",
    "no_relief_ceiling_per_day",
    "sweep_l4_irrelevance",
    "sweep_l9_ceiling",
    "transferred_effector_kill",
]

_BAR = 0.090
"""The canine lymphoma growth bar, as every other lymphoma module here prices it."""

_MARGIN_GUARD = 0.10
"""The designed program's margin guard. A route does not close on a 1% margin."""

CR_DEPTH_LOGS: tuple[float, float] = (2.0, 4.0)
"""Logs of burden a complete response represents. NEVER measured in dogs; swept.

The same unknown ``delivery_calibration`` identified: canine lymphoma remission is scored by
palpation and imaging, not by log-burden, so the depth a "CR" represents is inferred. 2 logs is
roughly the limit of physical detectability and 4 logs is generous.
"""

TIME_TO_CR_DAYS: tuple[float, float] = (30.0, 90.0)
"""Days from infusion to complete response, swept.

The 90-day end is where a real-world CD19 CAR-T cohort reports its response assessment (260
patients across 8 US centres; day-90 CR 44% for axi-cel and 35% for tisa-cel,
PMID 35850429). The 30-day end is the earliest conventional restaging interval and is an
ASSUMPTION, not a cited figure -- it is the generous end and is swept for that reason. Trial
CR rates are higher than the real-world figures (ZUMA-1: ORR 83%, CR 58% of 108 patients,
PMID 31585984), which is a statement about response RATE and not about this module's timing.
"""

CONSTRUCT_QUALITY_SWEEP: tuple[float, float] = (0.10, 1.00)
"""Fraction of human per-cell potency a canine construct delivers. THE weakest input.

Reported as a pivot rather than folded into the closure sweeps, so that the thresholds below
are thresholds on a measurable canine quantity rather than on a product of three assumptions.
1.00 means a canine construct matches an optimised human product, which is the optimistic
extreme; 0.10 is an order of magnitude worse.
"""

MOMP_INDEPENDENT_RETENTION: tuple[float, float] = (0.50, 1.00)
"""Fraction of effector kill retained against a BCL2-high target. TRANSFERRED, class-level.

DIRECTION: bounds the retained fraction from BELOW at 0.50 and from ABOVE at 1.00. The
mechanistic basis is that granzyme B cleaves caspase-3 and BID directly and complement MAC is
lytic, so neither route requires the mitochondrial permeabilisation a BCL2-high cell resists;
BCL2 overexpression attenuates granzyme-mediated killing but does not abolish it. No canine
number exists for this fraction, so the transfer fills a void. The closure sweeps below use the
PESSIMISTIC end, 0.50, so the retention assumption cannot be what carries a verdict.
"""


_TRANSFER_BASIS = Claim(
    name="effector-potency transfer basis",
    statement=(
        "A model basis, carried so immune_dynamics and margin can be instantiated. It asserts "
        "no biological measurement of its own; the measured and transferred figures live on "
        "the claim returned by effector_route_ledger."
    ),
    provenance=Provenance(
        grade=Grade.DERIVED,
        source="derivation:effector-potency-transfer",
        note="Structural basis object only -- it closes nothing by itself.",
    ),
)


def transferred_effector_kill(cr_depth_logs: float, time_to_cr_days: float) -> float:
    """Per-day kill implied by clearing ``cr_depth_logs`` in ``time_to_cr_days``."""
    if cr_depth_logs <= 0:
        raise ValueError("CR depth must be positive")
    if time_to_cr_days <= 0:
        raise ValueError("time to CR must be positive")
    return _BAR + cr_depth_logs * math.log(10.0) / time_to_cr_days


def effector_kill_bracket() -> tuple[float, float]:
    """The transferred kill across both swept inputs: pessimistic and optimistic corners."""
    depth_lo, depth_hi = CR_DEPTH_LOGS
    t_lo, t_hi = TIME_TO_CR_DAYS
    return (
        transferred_effector_kill(depth_lo, t_hi),
        transferred_effector_kill(depth_hi, t_lo),
    )


def _status_capped_at_partial(res: RobustnessResult) -> str:
    """Map a sweep verdict to a status, with CLOSED structurally unavailable.

    The transferred potency is a CEILING on a canine construct, so even a unanimous sweep
    establishes only that the route closes *if a canine construct matches an optimised human
    product*. That is a conditional, and invariant 7 does not let a conditional be reported as
    a closure. PARTIAL is the honest ceiling on the verdict, and it is enforced here rather
    than left to a judgement call at each call site -- which is the lesson report 040's
    ``_status_from_sweep`` encoded for the same reason.
    """
    return {
        "ROBUSTLY_CLOSED": "PARTIAL",
        "PARAMETER_SENSITIVE": "PARTIAL",
        "ROBUSTLY_OPEN": "OPEN",
    }[res.verdict.name]


def sweep_l4_irrelevance(*, n: int = 2000) -> RobustnessResult:
    """Does the transferred effector clear the bar-with-margin AFTER the worst MOMP discount?"""
    lo, hi = effector_kill_bracket()
    retention_floor = MOMP_INDEPENDENT_RETENTION[0]
    threshold = _BAR * (1.0 + _MARGIN_GUARD)
    return sweep(
        "transferred effector kill (per day), discounted by the worst MOMP retention",
        lo, hi, lambda k: k * retention_floor >= threshold, n=n,
        contingent_on=(
            "human-CAR-T-potency-as-a-ceiling",
            "CR-depth-never-measured-in-dogs",
            "granzyme-and-complement-killing-is-MOMP-independent",
        ),
    )


def no_relief_ceiling_per_day(basis: Claim) -> float:
    """The effector ceiling at which required checkpoint relief first falls to zero.

    Read out of ``immune_dynamics`` rather than asserted as a multiple of the bar. The model is
    ``r_min = max(0, (g + bar)/kmax - 1)``, so relief reaches zero exactly at
    ``kmax = g + bar``. Report 035's prose put this at "0.30/day"; the model puts it at
    0.180/day, and 0.30/day is merely comfortably past it. Deriving it here keeps the threshold
    tied to the model that sets it instead of to a sentence about the model.
    """
    bar = GrowthBar(_BAR, basis)
    lo_k, hi_k = 1e-4, 10.0
    for _ in range(200):
        mid = (lo_k + hi_k) / 2.0
        ctrl = ImmuneControl(g=_BAR, kmax=mid, e_half=1.0, basis=basis)
        if min_checkpoint_relief(ctrl, bar) > 0.0:
            lo_k = mid
        else:
            hi_k = mid
    return (lo_k + hi_k) / 2.0


def sweep_l9_ceiling(*, n: int = 2000) -> RobustnessResult:
    """Does the transferred effector reach the ceiling at which NO checkpoint relief is needed?"""
    lo, hi = effector_kill_bracket()
    threshold = no_relief_ceiling_per_day(_TRANSFER_BASIS)
    return sweep(
        "transferred effector kill (per day) against the no-relief-needed ceiling",
        lo, hi, lambda k: k >= threshold, n=n,
        contingent_on=(
            "human-CAR-T-potency-as-a-ceiling",
            "CR-depth-never-measured-in-dogs",
        ),
    )


def construct_discount_pivot(threshold_per_day: float) -> tuple[float, float]:
    """Construct quality needed to reach ``threshold_per_day``, at the bracket's two corners.

    Returns ``(needed_at_the_optimistic_corner, needed_at_the_pessimistic_corner)``. A value
    above 1.0 means that corner cannot reach the threshold even if the canine construct matched
    an optimised human product exactly -- which is a more informative statement than "open".
    """
    if threshold_per_day <= 0:
        raise ValueError("threshold must be positive")
    lo, hi = effector_kill_bracket()
    return threshold_per_day / hi, threshold_per_day / lo


def antigen_retention_requirement(cr_depth_logs: float = 3.0) -> dict:
    """L7's replacement condition: the tail must still express the antigen.

    An antigen-directed effector is not cross-resistant to chemotherapy, so the measured canine
    cross-resistance (PMID 38961691) does not apply to it -- but antigen loss does. Report 035's
    result C gives the time an antigen-negative compartment needs to retake the disease,
    ``t_return = ln(1/f_neg)/g``, and that expression contains NEITHER potency NOR persistence.
    So potency does not buy out of this one: it is a separate, named condition, and a tandem
    CD19/CD20 construct is the design that addresses it (canine DLBCL expressing either antigen
    is killed in vitro, PMID 42480604).
    """
    lo, hi = effector_kill_bracket()
    return {
        "route": "L7",
        "condition": "antigen retention in the resistant tail, NOT potency",
        "why_cross_resistance_does_not_transfer": (
            "the 187-dog measured negative (PMID 38961691) is cross-resistance to CCNU, "
            "L-asparaginase/prednisone and rabacfosadine -- alkylator, enzyme-depletion and "
            "antimetabolite mechanisms. An antigen-directed effector shares no resistance "
            "mechanism with any of them, so that study bounds chemotherapy rescue and says "
            "nothing about this arm. Claiming otherwise would be transferring a measured "
            "negative outside the mechanism it was measured in"
        ),
        "takeover_days_by_negative_fraction": {
            f_neg: math.log(1.0 / f_neg) / _BAR for f_neg in (0.5, 0.1, 0.01, 1e-3, 1e-4)
        },
        "kill_bracket_per_day": (lo, hi),
        "depth_logs": cr_depth_logs,
        "named_design": (
            "tandem CD19/CD20 CAR -- kills canine DLBCL expressing either antigen in vitro "
            "(PMID 42480604), so single-antigen loss does not create a negative compartment. "
            "In vitro only, with no canine patient data"
        ),
    }


@dataclass(frozen=True)
class EffectorTransfer:
    """One route's verdict under the transferred effector potency."""

    route: str
    threshold_per_day: float
    threshold_basis: str
    status: str
    sweep_verdict: str
    kill_bracket_per_day: tuple[float, float]
    construct_quality_needed: tuple[float, float]
    persistence_days_needed: tuple[float, float]

    def __post_init__(self) -> None:
        if self.status == "CLOSED":
            raise ValueError(
                f"{self.route}: a ceiling transfer cannot produce CLOSED -- it establishes "
                f"only that the route closes IF a canine construct matches an optimised human "
                f"product, which is a conditional and not a closure"
            )


def _transfer_for(
    route: str, threshold_per_day: float, basis: str, res: RobustnessResult
) -> EffectorTransfer:
    lo, hi = effector_kill_bracket()
    return EffectorTransfer(
        route=route,
        threshold_per_day=threshold_per_day,
        threshold_basis=basis,
        status=_status_capped_at_partial(res),
        sweep_verdict=res.verdict.name,
        kill_bracket_per_day=(lo, hi),
        construct_quality_needed=construct_discount_pivot(threshold_per_day),
        persistence_days_needed=(
            required_persistence_days(hi, _BAR, 3.0),
            required_persistence_days(lo, _BAR, 3.0),
        ),
    )


def effector_route_ledger() -> dict:
    """All three remaining open routes, decided against the one transferred quantity."""
    lo, hi = effector_kill_bracket()
    l4 = _transfer_for(
        "L4",
        _BAR * (1.0 + _MARGIN_GUARD) / MOMP_INDEPENDENT_RETENTION[0],
        (
            "the bar plus the program's 10% margin guard, divided by the WORST transferred "
            "MOMP retention (0.50) -- i.e. what the effector must deliver gross so that the "
            "half of its killing that survives a BCL2-high target still clears the bar"
        ),
        sweep_l4_irrelevance(),
    )
    l9 = _transfer_for(
        "L9",
        no_relief_ceiling_per_day(_TRANSFER_BASIS),
        (
            "the ceiling at which immune_dynamics' required checkpoint relief first falls to "
            "zero, read out of the model (r_min = max(0, (g+bar)/kmax - 1), so relief hits "
            "zero at kmax = g + bar). The measured 1.10x canine effector needs relief of "
            "0.818 against it, and report 035 explains why no amount of persistence rescues "
            "that: the requirement scales as (x-1)^-2"
        ),
        sweep_l9_ceiling(),
    )
    return {
        "transferred_quantity": "per-day kill delivered by an antigen-directed cellular effector",
        "kill_bracket_per_day": (lo, hi),
        "bracket_corners": {
            "pessimistic": f"{CR_DEPTH_LOGS[0]:.0f} logs in {TIME_TO_CR_DAYS[1]:.0f} d",
            "optimistic": f"{CR_DEPTH_LOGS[1]:.0f} logs in {TIME_TO_CR_DAYS[0]:.0f} d",
        },
        "measured_canine_effector_per_day": 0.099,
        "l4": l4,
        "l9": l9,
        "l7": antigen_retention_requirement(),
        "dominant_unknown": {
            "quantity": "canine construct quality as a fraction of optimised human potency",
            "swept": CONSTRUCT_QUALITY_SWEEP,
            "needed_for_l4": l4.construct_quality_needed,
            "needed_for_l9": l9.construct_quality_needed,
            "status": (
                "ONE measurement decides all three routes: the per-day kill a canine "
                "antigen-directed effector actually delivers. That is the same discipline "
                "report 036's dominant_unknown applied to the backbone, now applied to the "
                "effector -- and it means the remaining openness of this program is one "
                "number wide, not three"
            ),
        },
        "why_nothing_here_closes": (
            "the transferred potency bounds a canine construct from ABOVE, so even a unanimous "
            "sweep establishes a conditional rather than a closure. EffectorTransfer refuses "
            "the CLOSED status outright. What the transfer buys is three numeric thresholds in "
            "place of three shrugs"
        ),
        "claim": Claim(
            name="per-day kill of an antigen-directed cellular effector in canine lymphoma",
            statement=(
                f"Reading kill off depth and time as delivery_calibration does for CHOP, "
                f"k = g + logs*ln(10)/T, a CD19-directed CAR-T clearing "
                f"{CR_DEPTH_LOGS[0]:.0f}-{CR_DEPTH_LOGS[1]:.0f} logs in "
                f"{TIME_TO_CR_DAYS[0]:.0f}-{TIME_TO_CR_DAYS[1]:.0f} days implies "
                f"{lo:.4f}-{hi:.4f}/day, i.e. {lo / _BAR:.1f}-{hi / _BAR:.1f}x the canine "
                f"lymphoma growth bar, against the one measured canine effector at 1.10x "
                f"(PMID 38662527). Report 035's decaying-effector model then puts the "
                f"persistence needed to deliver 3 logs at "
                f"{required_persistence_days(hi, _BAR, 3.0):.0f}-"
                f"{required_persistence_days(lo, _BAR, 3.0):.0f} days -- against 11,344 days "
                f"for the measured 1.10x effector, because the requirement scales as "
                f"(x-1)^-2. That is the whole value of raising the ceiling: it converts an "
                f"impossible persistence demand into a measurable one."
            ),
            provenance=Provenance(
                grade=Grade.TRANSFERRED,
                source="PMID:35850429+PMID:31585984+derivation:depth-over-time",
                note=(
                    "Legitimate because NO canine CAR-T potency exists, so the transfer fills "
                    "a void; and because it does not contradict the one measured canine "
                    "effector figure, which is a different modality (Fc-mediated ADCC/CDC "
                    "versus synapse-forming cytolysis). Contrast report 040's refusal to "
                    "transfer human venetoclax potency, where a CONTRARY measured canine "
                    "number exists. The CR depth is never measured in dogs and is swept; the "
                    "30-day end of the time bracket is an assumed restaging interval, not a "
                    "cited figure. Human response RATES are not transferred at all -- only "
                    "the depth-over-time arithmetic is."
                ),
                transfer_direction=(
                    "Bounds a canine construct's potency from ABOVE. Human CD19 CAR-T products "
                    "carry construct and manufacturing optimisation canine constructs do not, "
                    "so a canine construct may perform anywhere below this and the bracket "
                    "floor is NOT a floor on canine performance. Every verdict resting on it "
                    "is therefore capped at PARTIAL by construction."
                ),
            ),
        ),
    }


def effector_augmented_program() -> dict:
    """The designed program PLUS a tandem-antigen cellular effector arm, route by route.

    Reported as a SEPARATE program rather than by editing ``decide_all_routes``, because it is
    one: the designed program carries a caninized anti-CD20 mAb, and adding a cellular effector
    is a new arm, not a reinterpretation of an existing one. Keeping both on the record is also
    the only way to see what the arm buys, which is the point of the exercise.

    The seven routes this arm does not touch are carried over from the designed program
    verbatim. Only L4, L7 and L9 are re-decided, and all three are capped at PARTIAL because
    the potency behind them is a ceiling transfer -- capped, never forced: a route the base
    ledger already CLOSES keeps that status, since an added arm can improve a route or leave
    it alone but can never make it worse.
    """
    from canine_onc.escape.lymphoma_closure_program import decide_all_routes

    led = effector_route_ledger()
    base = {d.route: d for d in decide_all_routes()}
    revised: dict[str, str] = {r: d.status for r, d in base.items()}
    revised["L4"] = _not_a_downgrade(base["L4"].status, led["l4"].status)
    # Report 050 closed L9 in the base ledger on a corrected reading of PMID 38662527. This
    # arm's own L9 cell is capped at PARTIAL by a ceiling transfer, and a weaker argument for
    # the same route must never REPLACE a stronger one that already stands: adding an arm can
    # only ever improve a route or leave it alone. Before report 050 the two happened to
    # agree, so the overwrite was invisible; it is a guard now rather than a coincidence.
    revised["L9"] = _not_a_downgrade(base["L9"].status, led["l9"].status)
    # L7: the effector is not cross-resistant to chemotherapy, so the measured 187-dog negative
    # does not bind it -- but antigen loss does, and the takeover model contains no potency
    # term. The bar is met for the chemo-resistant, antigen-POSITIVE fraction and not for the
    # antigen-negative one, which is PARTIAL by definition and must not be rounded up.
    revised["L7"] = _not_a_downgrade(base["L7"].status, "PARTIAL")
    closed = tuple(sorted((r for r, s in revised.items() if s == "CLOSED"), key=_route_key))
    partial = tuple(sorted((r for r, s in revised.items() if s == "PARTIAL"), key=_route_key))
    open_ = tuple(sorted((r for r, s in revised.items() if s == "OPEN"), key=_route_key))
    return {
        "program": (
            "the designed lymphoma program (rabacfosadine + verdinexor + nitrosourea + "
            "prednisolone + caninized anti-CD20 mAb + L-asparaginase + CB-839) PLUS a tandem "
            "CD19/CD20 cellular effector arm with bendamustine lymphodepletion"
        ),
        "closed": closed,
        "partial": partial,
        "open": open_,
        "n_routes": len(revised),
        "conjunction_holds": len(closed) == len(revised),
        "verdict": "NOT DURABLE" if len(closed) != len(revised) else "DURABLE",
        "what_changed": (
            f"L4 and L7 move OPEN -> PARTIAL, so NO route in canine lymphoma is left OPEN "
            f"under this program. L9 is already CLOSED in the base ledger on the measured "
            f"depletion rate (report 050) and this arm does not and cannot weaken it. "
            f"The conjunction still FAILS: {len(partial)} routes are "
            f"PARTIAL and PARTIAL is not CLOSED. That is not a technicality -- a PARTIAL route "
            f"is one where the bar is met under some conditions and not others, and a dog is "
            f"not treated under 'some conditions'"
        ),
        "what_it_cost": (
            "three ceiling transfers and one assumed restaging interval. Every one of the "
            "three new PARTIALs rests on a potency that bounds a canine construct from ABOVE, "
            "which is why none of them is CLOSED and why EffectorTransfer refuses that status "
            "outright. The honest summary is that the program's remaining openness has been "
            "converted from 'unmeasured' into 'one measurement', not eliminated"
        ),
        "the_one_measurement": (
            "the per-day kill a canine antigen-directed cellular effector delivers, with its "
            "persistence. Thresholds: >= 0.198/day for L4 by irrelevance (the bar plus the "
            "margin guard, divided by the worst transferred MOMP retention), >= 0.180/day for "
            "L9 (where required checkpoint relief first falls to zero), and antigen retention "
            "in the resistant tail for L7. A single canine dose-finding study with a "
            "log-burden readout reports all of them"
        ),
        "effector_ledger": led,
    }


def _route_key(route: str) -> int:
    return int(route[1:])


_STATUS_RANK = {"OPEN": 0, "PARTIAL": 1, "CLOSED": 2}


def _not_a_downgrade(base_status: str, arm_status: str) -> str:
    """Keep the stronger of two statuses for the same route.

    Adding an arm cannot make a route worse. Without this, a cell whose own argument is
    capped at PARTIAL by a ceiling transfer would silently overwrite a CLOSED status that
    rests on measured data, and the augmented program would report a weaker conjunction than
    the program it augments -- which would be an artifact of assignment order, not biology.
    """
    return base_status if _STATUS_RANK[base_status] >= _STATUS_RANK[arm_status] else arm_status
