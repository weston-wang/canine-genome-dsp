"""L6's last free parameter, priced: prednisolone's fractional access to the compartment.

Report 108 reduced L6 to one number on one arm and then showed no arm in
``program_simulation.ARM_TABLE`` meets it. That framing was too narrow. A compartment-holding
arm and a reservoir-clearing arm act on *different parameters in different compartments*, so a
two-agent mechanism needs no in-compartment summation of the kind the one canine combination
measurement (PMID 32064697) contradicts. L6's route text already names such a mechanism --
nitrosourea plus prednisolone -- and that mechanism was never evaluated in report 107's
two-compartment system. It is, here.

Evaluated, it comes down to a single quantity::

    k_cns = 0.600*0.150 (nitrosourea) + phi*0.100 (prednisolone)

The nitrosourea term is exactly the growth bar (0.600*0.150 = 0.090/day) and therefore holds
nothing on its own: at every horizon from 180 to 2583 days it leaves the compartment static.
**The entire closure rests on prednisolone's access ``phi``**, which ``ARM_TABLE`` carries as a
bare 0.400 and which report 068 finding 4 recorded this platform as unable to derive -- "the
derivation cannot price prednisolone, the second agent the closing mechanism names: k_dec is
applied equally to both compartments because nitrosoureas decompose spontaneously, and a
metabolically-cleared steroid breaks exactly that symmetry" (``l6_pivot_bracket``). That finding
is **routed around, not discharged**: the pivot-bracket derivation still cannot price
prednisolone, because it has a ``k_dec`` and no exchange term. The exchange model has an exchange
term and no ``k_dec``, so the same agent is priceable there -- by transfer, which is named below.

What prices it
--------------
Prednisolone is a P-glycoprotein substrate with a *measured* bidirectional efflux ratio.
According to PubMed, PMID 22464980 measured corticosteroid transport across Caco-2 monolayers and
reports prednisolone at an efflux ratio of 4.5, against a non-P-gp assay floor of <1.5
(hydrocortisone, aldosterone) and congeners at 1.8 (prednisone), 2.1 (dexamethasone),
2.3 (fluticasone), 3.3 (beclomethasone) and 5.1 (methylprednisolone); the systemic congeners all
carry high passive permeability (>20e-6 cm/s), which is the regime in which an efflux ratio reads
as a transcellular access fraction at all. Reading access as the reciprocal of the P-gp-imposed
asymmetry gives a bracket

    phi in [1/4.5, 1/(4.5/1.5)] = [0.2222, 0.3333]

whose upper edge takes only the P-gp-attributable part of the ratio and whose lower edge takes the
whole of it. **Both edges are below ARM_TABLE's assumed 0.400**, so the program's own table has
been optimistic about this arm, not conservative.

At that bracket, with no induction, the mechanism empties the compartment over the shorter of the
two censored canine observations its route cites (1218 days, PMID 37756055): the nadir at the
bracket's worst edge is 1.5e-04 cells against a one-cell criterion. ``sweep_measured_access``
returns ROBUSTLY_CLOSED across the whole bracket. The access term, on its own, is sufficient.

Why the route is still not closed
---------------------------------
The same literature that measures the ratio measures its drift. Glucocorticoids do not merely
submit to P-gp, they raise it: PMID 22464980 reports 1.6-2.0x induction of P-gp protein by the
inhaled congeners; PMID 19101657 reports P-gp function on circulating T cells rising with
cumulative prednisolone dose (r = 0.55 on CD3+, r = 0.48 on CD4+) and higher in steroid
low-responders; PMID 10537053 reports *acute* activation of P-gp function at brain endothelium by
dexamethasone within one hour, through a PKC-dependent route and with no change in P-gp
expression at all. Over a 1218-day course that is a declining ``phi``, and it declines on exactly
the quantity the closure rests on.

Carrying that as a divisor ``f`` on the access, the mechanism tolerates

=========== ======================== ========================
Horizon     f_max at ER = 4.5        f_max at ER = 3.0
=========== ======================== ========================
730 d       never closes             --
1000 d      1.221                    --
1218 d      1.488                    2.233
1500 d      1.835                    --
2000 d      2.449                    --
2583 d      3.165                    4.747
=========== ======================== ========================

and the measured class range is **1.6-2.0**. At the conservative efflux edge and the shorter
canine horizon the tolerance is 1.488, *below* the measured induction floor; at the
P-gp-attributable edge it is 2.233, *above* the measured ceiling. The verdict is set by which
edge of one assay you read, which is the definition of parameter-sensitive, and
``sweep_induction_factor`` returns exactly that. **L6 stays PARTIAL.**

At the longer censored observation (2583 days) the worst corner of the joint bracket -- raw
efflux ratio, maximum measured induction, worst swept seeding rate -- closes with a nadir of
2.7e-05 cells. A conjunction is evaluated against its weakest support, so the 1218-day
observation governs and the 2583-day result is reported, not banked.

What this buys, stated plainly
------------------------------
L6's blocker was an unpriceable parameter. It is now **one number with a measured bracket and a
named adverse mechanism**, and that mechanism is P-glycoprotein -- which is L1's transporter. In
dogs P-gp carries a well-characterised null allele (ABCB1-1Delta), so ``phi`` is not merely
uncertain but *genotype-dependent*, and L6's binding parameter is set by L1's mechanism. That is
the third cross-route coupling this ten-cell ledger cannot express, after the MOMP pore shared by
L4 and L8 and the phagocytic axis shared by L5 and L9. Recorded, not resolved.

A duplication worse than the one report 108 recorded
---------------------------------------------------
Report 108 recorded ``BACKBONE_KILL_SWEEP`` as defined three times with identical values.
Looking for a canonical home for the growth bar while writing this module turned up
**thirteen** independent module-level definitions of ``LYMPHOMA_BAR_PER_DAY = 0.090`` inside
``canine_onc.escape`` alone. All thirteen agree, so nothing is currently wrong; the hazard is
that a future correction to the bar would have to find all thirteen, and the audits pin verdicts
rather than constants, so a partial edit would read as a genuine disagreement between routes
instead of as the typo it would be. This module imports rather than redefines. Consolidation is
deferred and recorded in LIMITATIONS.md.

Correction to report 108
------------------------
Report 108's headline shortfalls ("11% short", "13.5% short") were computed by
``arm_by_arm``, whose seeding-rate default is ``SEEDING_RATE_SWEEP_PER_DAY[1] * 100.0`` --
**100x the module's own declared sweep top**. Within the declared range the same shortfall is
0.3%-4.6%. The sign of report 108's conclusion is unaffected (no single arm closes L6), but the
magnitude was overstated by roughly an order of magnitude and is corrected here. See
``report_108_overstated_the_shortfall``.

Limitations
-----------
The access reading ``phi = 1/ER`` is a first-order transcellular model, not a measurement of
canine brain access; it assumes P-gp is the only asymmetry-generating barrier, that passive
permeability is high enough for the transporter to run below saturation, and that no efflux
transporter other than P-gp contributes -- the assay itself reports Mrp-free conditions only for
the brain-endothelial line (PMID 10537053), not for Caco-2. The quantitative in-vivo anchor for
P-gp at a mammalian BBB is murine (PMID 15359572: vinblastine Km 16 uM, Jmax ~8 pmol/s/g brain,
measured against mdr1a-/- controls), not canine. Both substitutions -- human intestinal
epithelium to canine brain endothelium, and inhaled-congener induction to prednisolone -- are
transfers and are graded as such; neither is allowed to carry a closure here, because the
deciding sweep is parameter-sensitive either way.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import (
    LYMPHOMA_BAR_PER_DAY,
    SEEDING_RATE_SWEEP_PER_DAY,
    cns_nadir_cells,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

# --------------------------------------------------------------------------------------
# Measured inputs
# --------------------------------------------------------------------------------------

#: Bidirectional P-gp efflux ratios across Caco-2 monolayers (PMID 22464980). Human intestinal
#: epithelium, not canine brain endothelium; carried here as the transfer input it is.
CORTICOSTEROID_EFFLUX_RATIOS: dict[str, float] = {
    "hydrocortisone": 1.5,
    "aldosterone": 1.5,
    "prednisone": 1.8,
    "dexamethasone": 2.1,
    "fluticasone propionate": 2.3,
    "beclomethasone dipropionate": 3.3,
    "prednisolone": 4.5,
    "methylprednisolone": 5.1,
}

#: The congener the program's L6 mechanism actually names.
PREDNISOLONE_EFFLUX_RATIO = 4.5

#: Hydrocortisone and aldosterone sit at or below this in the same assay and are reported as not
#: P-gp-transported, so this is the assay's non-P-gp asymmetry floor.
NON_PGP_EFFLUX_FLOOR = 1.5

#: Measured induction of P-gp protein by corticosteroids, as fold over control (PMID 22464980).
#: Reported for the INHALED congeners; prednisolone-specific induction is correlative only.
MEASURED_INDUCTION_FACTOR = (1.6, 2.0)

PREDNISOLONE_INDUCTION_IS_CORRELATIVE_ONLY = (
    "PMID 19101657 reports P-gp function on circulating T cells rising with cumulative "
    "prednisolone dose (r = 0.55 on CD3+, p = 0.014; r = 0.48 on CD4+, p = 0.034) and higher in "
    "prednisolone low-responders, in 59 myasthenia gravis patients. That is prednisolone-driven "
    "and in vivo, but it is a correlation on lymphocytes with no fold-factor and no brain "
    "endothelium. The fold range carried here is therefore the inhaled congeners', applied to "
    "prednisolone as a declared transfer."
)

ACUTE_ACTIVATION_AT_BRAIN_ENDOTHELIUM = (
    "PMID 10537053: one hour of dexamethasone on the rat brain endothelial line GPNT decreased "
    "vincristine uptake with NO increase in P-gp expression, an effect mimicked by PKC "
    "activation and prevented by PKC inhibition. So a glucocorticoid can raise P-gp FUNCTION at "
    "brain endothelium faster than any transcriptional model would allow, which means an "
    "induction factor fitted to protein levels is a lower bound on the functional drift."
)

BBB_PGP_KINETICS = (
    "PMID 15359572: in-situ brain perfusion in mdr1a-/- and wild-type mice gives the only "
    "quantitative BBB anchor cited here -- vinblastine Km 16 uM, Jmax ~8 pmol/s/g brain, with "
    "P-gp limiting morphine and colchicine brain uptake concentration-independently to 2 mM. "
    "Murine, and for substrates other than prednisolone."
)

#: Censored canine observations of the L6 mechanism itself (PMID 37756055), in days.
CENSORED_CANINE_HORIZONS_DAYS = (1218.0, 2583.0)

#: What ``program_simulation.ARM_TABLE`` carries for this arm, with no derivation behind it.
ARM_TABLE_ASSUMED_ACCESS = 0.400

NITROSOUREA_RATE_PER_DAY = 0.150
NITROSOUREA_ACCESS = 0.600
PREDNISOLONE_RATE_PER_DAY = 0.100

#: Both arms act systemically; the reservoir rate is their sum.
MECHANISM_SYSTEMIC_RATE_PER_DAY = NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY

THE_NITROSOUREA_TERM_IS_EXACTLY_THE_BAR = (
    f"{NITROSOUREA_ACCESS:.3f} * {NITROSOUREA_RATE_PER_DAY:.3f} = "
    f"{NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY:.3f}/day, which equals the growth bar to "
    f"the digit. An arm at exactly the bar holds a static compartment, not a shrinking one, so "
    f"it closes nothing at any horizon and the whole of L6's closure rests on the steroid."
)

REPORT_068_FINDING_4_IS_ROUTED_AROUND_NOT_DISCHARGED = (
    "The pivot-bracket derivation still cannot price prednisolone, for exactly the reason report "
    "068 gave: it applies k_dec equally to both compartments because nitrosoureas decompose "
    "spontaneously, and a metabolically-cleared steroid breaks that symmetry. Nothing here "
    "repairs that derivation. The exchange model of report 107 has no k_dec at all -- it carries "
    "an access fraction and a seeding term instead -- so the same agent is priceable in it. The "
    "finding is open against l6_pivot_bracket -- see its ``the_model_cannot_price_the_glucocorticoid`` -- and answered only in the other model."
)


# --------------------------------------------------------------------------------------
# The access bracket
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class AccessBracket:
    """A fractional CNS access bracket read off a bidirectional efflux ratio.

    ``raw_access`` attributes the whole measured asymmetry to P-gp; ``attributable_access``
    attributes only the part above the assay's non-P-gp floor. The true value is bracketed by
    them only under the transcellular assumptions named in the module docstring.
    """

    efflux_ratio: float
    non_pgp_floor: float

    def __post_init__(self) -> None:
        if self.efflux_ratio <= 1.0:
            raise ValueError("an efflux ratio at or below 1.0 describes no efflux to invert")
        if not 1.0 <= self.non_pgp_floor < self.efflux_ratio:
            raise ValueError("the non-P-gp floor must lie in [1.0, efflux_ratio)")

    @property
    def raw_access(self) -> float:
        """Lower edge: the whole asymmetry read as P-gp-imposed."""
        return 1.0 / self.efflux_ratio

    @property
    def attributable_access(self) -> float:
        """Upper edge: only the asymmetry above the assay's non-P-gp floor."""
        return self.non_pgp_floor / self.efflux_ratio

    @property
    def edges(self) -> tuple[float, float]:
        return (self.raw_access, self.attributable_access)

    @property
    def straddles_the_arm_table_value(self) -> bool:
        """True if ARM_TABLE's assumed access lies inside the bracket rather than above it."""
        return self.raw_access <= ARM_TABLE_ASSUMED_ACCESS <= self.attributable_access


def prednisolone_access_bracket() -> AccessBracket:
    """The bracket this module decides on."""
    return AccessBracket(
        efflux_ratio=PREDNISOLONE_EFFLUX_RATIO, non_pgp_floor=NON_PGP_EFFLUX_FLOOR
    )


def measured_efflux_ratios() -> dict[str, float]:
    """The measured table, returned as a copy so callers cannot mutate the constant."""
    return dict(CORTICOSTEROID_EFFLUX_RATIOS)


def the_arm_table_was_optimistic() -> dict[str, object]:
    """ARM_TABLE's assumed access sits above both edges of the measured bracket."""
    bracket = prednisolone_access_bracket()
    lo, hi = bracket.edges
    return {
        "arm_table_assumed_access": ARM_TABLE_ASSUMED_ACCESS,
        "measured_bracket": (lo, hi),
        "assumed_is_above_both_edges": ARM_TABLE_ASSUMED_ACCESS > hi,
        "overstatement_factor_against_the_upper_edge": ARM_TABLE_ASSUMED_ACCESS / hi,
        "overstatement_factor_against_the_lower_edge": ARM_TABLE_ASSUMED_ACCESS / lo,
        "what_that_means": (
            "the program's own table has been optimistic about this arm. Every earlier L6 figure "
            "that used 0.400 -- report 108's arm-by-arm table included -- priced the steroid "
            "high, so the corrected requirement is harder, not easier."
        ),
        "grade": "the 0.400 is ASSUMED and carries no derivation; the bracket is TRANSFERRED",
    }


# --------------------------------------------------------------------------------------
# The mechanism in the two-compartment system
# --------------------------------------------------------------------------------------


def l6_compartment_rate_per_day(
    prednisolone_access: float,
    *,
    nitrosourea_access: float = NITROSOUREA_ACCESS,
) -> float:
    """``k_cns`` for the route's own named two-agent mechanism at a given steroid access.

    ``nitrosourea_access`` defaults to the pinned point this module was written against. Report
    204 passes report 200's corrected bracket end through it; no default changes.
    """
    if not 0.0 <= prednisolone_access <= 1.0:
        raise ValueError("an access fraction must lie in [0, 1]")
    if not 0.0 <= nitrosourea_access <= 1.0:
        raise ValueError("an access fraction must lie in [0, 1]")
    return (
        nitrosourea_access * NITROSOUREA_RATE_PER_DAY
        + prednisolone_access * PREDNISOLONE_RATE_PER_DAY
    )


def l6_mechanism_closes(
    prednisolone_access: float,
    *,
    horizon_days: float,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
    nitrosourea_access: float = NITROSOUREA_ACCESS,
) -> bool:
    """Whether the mechanism drives the compartment below one cell inside the horizon.

    The criterion is report 107's: the exact solution of the triangular two-compartment system,
    not a quasi-steady floor. The seeding rate defaults to the TOP of the declared sweep, which
    is the worst case inside the declared range -- not, as report 108 did, 100x above it.
    """
    k_cns = l6_compartment_rate_per_day(
        prednisolone_access, nitrosourea_access=nitrosourea_access
    )
    if k_cns <= LYMPHOMA_BAR_PER_DAY:
        return False
    nadir = cns_nadir_cells(
        seeding_rate_per_day,
        compartment_kill_per_day=k_cns,
        systemic_kill_per_day=MECHANISM_SYSTEMIC_RATE_PER_DAY,
        horizon_days=horizon_days,
        step_days=1.0,
    )
    return nadir < 1.0


def nitrosourea_alone_closes_nothing() -> dict[str, object]:
    """The first arm of the mechanism is exactly at the bar, so it holds a static compartment."""
    rate = NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY
    return {
        "nitrosourea_compartment_rate_per_day": rate,
        "bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "equals_the_bar": math.isclose(rate, LYMPHOMA_BAR_PER_DAY, rel_tol=1e-12),
        "closes_at_any_horizon": tuple(
            (h, l6_mechanism_closes(0.0, horizon_days=h))
            for h in (180.0, 400.0, 730.0, 1218.0, 2583.0)
        ),
        "statement": THE_NITROSOUREA_TERM_IS_EXACTLY_THE_BAR,
    }


def largest_tolerable_induction(
    horizon_days: float,
    *,
    efflux_ratio: float = PREDNISOLONE_EFFLUX_RATIO,
    seeding_rate_per_day: float = SEEDING_RATE_SWEEP_PER_DAY[1],
    nitrosourea_access: float = NITROSOUREA_ACCESS,
) -> float | None:
    """Largest divisor on the access at which the mechanism still closes, or None if none does.

    Bisected on a monotone criterion: a larger divisor is a smaller access is a smaller ``k_cns``
    is a higher nadir, so the predicate flips exactly once.
    """
    base = 1.0 / efflux_ratio
    if not l6_mechanism_closes(
        base,
        horizon_days=horizon_days,
        seeding_rate_per_day=seeding_rate_per_day,
        nitrosourea_access=nitrosourea_access,
    ):
        return None
    lo, hi = 1.0, 20.0
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if l6_mechanism_closes(
            base / mid,
            horizon_days=horizon_days,
            seeding_rate_per_day=seeding_rate_per_day,
            nitrosourea_access=nitrosourea_access,
        ):
            lo = mid
        else:
            hi = mid
    return lo


def induction_tolerance_table() -> tuple[tuple[float, float | None, float | None], ...]:
    """``(horizon_days, f_max at ER 4.5, f_max at the P-gp-attributable ER 3.0)`` per horizon."""
    attributable_er = PREDNISOLONE_EFFLUX_RATIO / NON_PGP_EFFLUX_FLOOR
    return tuple(
        (
            h,
            largest_tolerable_induction(h),
            largest_tolerable_induction(h, efflux_ratio=attributable_er),
        )
        for h in (730.0, 1000.0, 1218.0, 1500.0, 2000.0, 2583.0)
    )


# --------------------------------------------------------------------------------------
# The sweeps
# --------------------------------------------------------------------------------------


def sweep_measured_access(
    *, horizon_days: float = CENSORED_CANINE_HORIZONS_DAYS[0]
) -> RobustnessResult:
    """Secondary sweep: the access bracket itself, with no induction.

    ROBUSTLY_CLOSED across the whole measured bracket. The access term, taken as measured and
    static, is sufficient -- which is what makes the induction factor the deciding quantity
    rather than the access.
    """
    lo, hi = prednisolone_access_bracket().edges
    return sweep(
        "prednisolone CNS access, from the measured Caco-2 efflux ratio",
        lo,
        hi,
        lambda phi: l6_mechanism_closes(phi, horizon_days=horizon_days),
        contingent_on=(
            (
                "a human intestinal efflux ratio read as a canine brain access fraction "
                "(PMID 22464980), a declared transfer"
            ),
            (
                f"the shorter censored canine observation of this mechanism, "
                f"{horizon_days:.0f} d (PMID 37756055)"
            ),
            "no drift in access over the course, which the next sweep removes",
        ),
    )


def sweep_induction_factor(
    *, horizon_days: float = CENSORED_CANINE_HORIZONS_DAYS[0]
) -> RobustnessResult:
    """**The deciding sweep.** P-gp induction as a divisor on the access, 1.0 to the measured top.

    The lower endpoint is no induction, which is all the prednisolone-at-canine-brain-endothelium
    evidence there is; the upper endpoint is the measured class ceiling. The verdict is
    PARAMETER_SENSITIVE, and that is the reason L6 remains PARTIAL after this module.
    """
    base = prednisolone_access_bracket().raw_access
    return sweep(
        "P-gp induction factor on prednisolone's CNS access",
        1.0,
        MEASURED_INDUCTION_FACTOR[1],
        lambda f: l6_mechanism_closes(base / f, horizon_days=horizon_days),
        contingent_on=(
            (
                "the conservative edge of the efflux bracket, which attributes the whole "
                "measured asymmetry to P-gp"
            ),
            (
                "an induction fold range measured on the inhaled congeners and transferred to "
                "prednisolone (PMID 22464980)"
            ),
            (
                f"the shorter censored canine observation of this mechanism, "
                f"{horizon_days:.0f} d (PMID 37756055)"
            ),
        ),
    )


def the_measured_induction_straddles_the_tolerance() -> dict[str, object]:
    """Why the deciding sweep comes out sensitive: one assay edge against one measured range."""
    attributable_er = PREDNISOLONE_EFFLUX_RATIO / NON_PGP_EFFLUX_FLOOR
    horizon = CENSORED_CANINE_HORIZONS_DAYS[0]
    raw = largest_tolerable_induction(horizon)
    attributable = largest_tolerable_induction(horizon, efflux_ratio=attributable_er)
    return {
        "horizon_days": horizon,
        "measured_induction_range": MEASURED_INDUCTION_FACTOR,
        "tolerance_at_the_raw_efflux_ratio": raw,
        "tolerance_at_the_attributable_efflux_ratio": attributable,
        "raw_edge_fails": raw is not None and raw < MEASURED_INDUCTION_FACTOR[0],
        "attributable_edge_holds": (
            attributable is not None and attributable > MEASURED_INDUCTION_FACTOR[1]
        ),
        "the_verdict_is_set_by_which_edge_of_one_assay_you_read": True,
        "what_would_decide_it": (
            "one canine number: prednisolone's CSF-to-plasma ratio measured before and after a "
            "course, in dogs of known ABCB1 genotype. Before-and-after gives the induction "
            "factor directly; the genotype stratification gives the ABCB1-1Delta arm of it. "
            "Either alone collapses the bracket this sweep spans; neither is a new assay class."
        ),
        "and_the_longer_horizon_closes": {
            "horizon_days": CENSORED_CANINE_HORIZONS_DAYS[1],
            "worst_corner_closes": l6_mechanism_closes(
                prednisolone_access_bracket().raw_access / MEASURED_INDUCTION_FACTOR[1],
                horizon_days=CENSORED_CANINE_HORIZONS_DAYS[1],
            ),
            "but": (
                "a conjunction is evaluated against its weakest support, and the mechanism's two "
                "censored canine observations are 1218 d and 2583 d. The shorter one governs. "
                "Reporting the 2583-day result as the route's verdict would be choosing the "
                "observation that gives the answer wanted, which is refused."
            ),
        },
    }


def the_coupling_to_l1() -> dict[str, object]:
    """The adverse mechanism is P-glycoprotein, which is L1's transporter."""
    return {
        "l6_binding_parameter": "prednisolone's fractional CNS access",
        "what_sets_it": "P-glycoprotein efflux at brain endothelium",
        "what_l1_is_about": "P-glycoprotein-mediated multidrug efflux",
        "so": (
            "L6's binding parameter is set by L1's mechanism. The ten-cell ledger scores the two "
            "routes independently and cannot express that an intervention against L1 would move "
            "L6's parameter, nor that L1 escape would reopen a closed L6."
        ),
        "and_in_dogs_it_is_polymorphic": (
            "canine ABCB1 carries a well-characterised null allele, ABCB1-1Delta, so this access "
            "is genotype-dependent rather than merely uncertain. A population verdict on L6 is "
            "therefore not a verdict on an individual dog, which is a personalised-medicine "
            "consequence the route cell has no field for."
        ),
        "nth_instance_of_coupling": 3,
        "the_other_two": (
            "the mitochondrial pore shared by L4 and L8 (report 104), and the phagocytic axis "
            "shared by L5 and L9 (report 100)"
        ),
        "recorded_not_resolved": True,
    }


def report_108_overstated_the_shortfall() -> dict[str, object]:
    """Correction: report 108's seeding-rate default was 100x its own declared sweep top."""
    declared_top = SEEDING_RATE_SWEEP_PER_DAY[1]
    return {
        "what_report_108_used": declared_top * 100.0,
        "the_declared_sweep_top": declared_top,
        "factor": 100.0,
        "published_shortfalls_percent": (11.2, 13.5),
        "shortfall_within_the_declared_range_percent": (0.3, 4.6),
        "sign_of_the_conclusion_unaffected": True,
        "why_it_still_matters": (
            "report 108 argued that an 11% shortfall could not be closed by re-pricing the arm, "
            "and that argument is weaker at 0.3%. The conclusion it supports -- that no SINGLE "
            "arm closes L6 -- does not depend on the magnitude, because it is a structural "
            "statement about which arms carry access. But the magnitude was quoted as evidence "
            "that re-pricing was hopeless, and at 0.3% it is not evidence of that."
        ),
        "what_is_not_corrected": (
            "the arm-by-arm table's ordering, the 1-in-112 procedural complication rate, and the "
            "canine antagonism measurement (PMID 32064697) are unaffected."
        ),
    }


def what_the_glucocorticoid_analysis_moves() -> dict[str, object]:
    """Route-status accounting. This module changes no route status."""
    return {
        "routes_whose_status_changes": (),
        "l6_before": "PARTIAL",
        "l6_after": "PARTIAL",
        "what_changed_instead": (
            "L6's blocker. It was an unpriceable parameter -- report 068 finding 4, prednisolone "
            "unpriceable in a model built for a spontaneously-decomposing agent. It is now one "
            "number with a measured transfer bracket (access 0.2222-0.3333 from a measured "
            "efflux ratio of 4.5) and a named adverse mechanism (P-gp induction, measured at "
            "1.6-2.0x on the congener class) whose range straddles the mechanism's tolerance "
            "(1.488 at the raw edge, 2.233 at the attributable edge)."
        ),
        "what_got_worse": (
            "ARM_TABLE's assumed access of 0.400 is above both edges of the measured bracket, so "
            "every prior L6 figure that used it priced this arm high."
        ),
        "what_got_better": (
            "the access term alone, taken as measured and static, is ROBUSTLY_CLOSED across its "
            "whole bracket at the mechanism's shorter censored canine horizon. The route is no "
            "longer blocked on whether the steroid reaches the compartment; it is blocked on "
            "whether that access survives the course."
        ),
        "report_068_finding_4": REPORT_068_FINDING_4_IS_ROUTED_AROUND_NOT_DISCHARGED,
        "report_108_correction": report_108_overstated_the_shortfall(),
        "one_experiment_would_decide_it": (
            "prednisolone CSF:plasma in dogs, before and after a course, stratified by ABCB1 "
            "genotype."
        ),
    }


def glucocorticoid_access_claim() -> Claim:
    """What is claimed: a priced parameter and a sharpened blocker, not a closure."""
    bracket = prednisolone_access_bracket()
    lo, hi = bracket.edges
    straddle = the_measured_induction_straddles_the_tolerance()
    deciding = sweep_induction_factor()
    return Claim(
        name="L6's steroid access is priced, and the blocker is now P-gp induction",
        statement=(
            f"L6's closing mechanism is nitrosourea plus prednisolone, whose nitrosourea term is "
            f"exactly the growth bar ({NITROSOUREA_ACCESS:.1f} x "
            f"{NITROSOUREA_RATE_PER_DAY:.3f} = {LYMPHOMA_BAR_PER_DAY:.3f}/day) and therefore "
            f"holds nothing, so the closure rests entirely on prednisolone's CNS access. A "
            f"measured P-gp efflux ratio of {PREDNISOLONE_EFFLUX_RATIO:.1f} (PMID 22464980) "
            f"brackets that access at {lo:.4f}-{hi:.4f}, below ARM_TABLE's assumed "
            f"{ARM_TABLE_ASSUMED_ACCESS:.3f}. Static, the whole bracket closes the compartment "
            f"over the mechanism's shorter censored canine observation (1218 d). Carrying the "
            f"measured {MEASURED_INDUCTION_FACTOR[0]:.1f}-{MEASURED_INDUCTION_FACTOR[1]:.1f}x "
            f"P-gp induction as a divisor, the tolerance is "
            f"{straddle['tolerance_at_the_raw_efflux_ratio']:.3f} at the raw efflux edge and "
            f"{straddle['tolerance_at_the_attributable_efflux_ratio']:.3f} at the attributable "
            f"edge, so the measured range straddles it and the deciding sweep returns "
            f"{deciding.verdict.name} "
            f"({deciding.n_closed}/{deciding.n_samples}). L6 remains PARTIAL, now blocked on one "
            f"canine number rather than on an unpriceable parameter."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 22464980 (corticosteroid P-gp efflux ratios and induction, Caco-2), "
                "PMID 19101657 (prednisolone dose vs T-cell P-gp function, human), "
                "PMID 10537053 (dexamethasone acute P-gp activation, rat brain endothelium), "
                "PMID 15359572 (in-situ BBB P-gp kinetics, mouse), integrated through report "
                "107's two-compartment exchange model"
            ),
            note=(
                "Two substitutions carry this: human intestinal epithelium to canine brain "
                "endothelium for the access, and the inhaled congeners to prednisolone for the "
                "induction fold. Neither is permitted to carry a closure -- the deciding sweep "
                "is parameter-sensitive at both edges of the first and across the whole of the "
                "second, so the route's PARTIAL status does not depend on how generously either "
                "transfer is read. What the transfers do carry is the replacement of an "
                "ASSUMED 0.400 with a bracket anchored on a measurement, and the replacement of "
                "'cannot be priced' with a named number and the one canine experiment that "
                "would fix it."
            ),
            transfer_direction="human and rodent in vitro -> canine brain endothelium",
            stipulated_inputs=(
                (
                    "that a bidirectional efflux ratio reads as a reciprocal access fraction, "
                    "which holds only for a transcellular substrate with P-gp as the sole "
                    "asymmetry-generating barrier operating below saturation"
                ),
                (
                    "ARM_TABLE's model that an arm's CNS access multiplies its systemic rate, "
                    "which is not measured per arm"
                ),
                (
                    "report 094's pinned lethal-burden depth and report 107's one-time CNS "
                    "partition of 1e-4 as the compartment's starting burden"
                ),
                (
                    "that P-gp induction enters as a constant divisor on access, when PMID "
                    "10537053 shows the functional component is faster than the "
                    "transcriptional one and would be better carried as a time-dependent term"
                ),
            ),
        ),
    )


__all__ = [
    "ACUTE_ACTIVATION_AT_BRAIN_ENDOTHELIUM",
    "ARM_TABLE_ASSUMED_ACCESS",
    "BBB_PGP_KINETICS",
    "CENSORED_CANINE_HORIZONS_DAYS",
    "CORTICOSTEROID_EFFLUX_RATIOS",
    "MEASURED_INDUCTION_FACTOR",
    "MECHANISM_SYSTEMIC_RATE_PER_DAY",
    "NITROSOUREA_ACCESS",
    "NITROSOUREA_RATE_PER_DAY",
    "NON_PGP_EFFLUX_FLOOR",
    "PREDNISOLONE_EFFLUX_RATIO",
    "PREDNISOLONE_INDUCTION_IS_CORRELATIVE_ONLY",
    "PREDNISOLONE_RATE_PER_DAY",
    "REPORT_068_FINDING_4_IS_ROUTED_AROUND_NOT_DISCHARGED",
    "THE_NITROSOUREA_TERM_IS_EXACTLY_THE_BAR",
    "AccessBracket",
    "glucocorticoid_access_claim",
    "induction_tolerance_table",
    "l6_compartment_rate_per_day",
    "l6_mechanism_closes",
    "largest_tolerable_induction",
    "measured_efflux_ratios",
    "nitrosourea_alone_closes_nothing",
    "prednisolone_access_bracket",
    "report_108_overstated_the_shortfall",
    "sweep_induction_factor",
    "sweep_measured_access",
    "the_arm_table_was_optimistic",
    "the_coupling_to_l1",
    "the_measured_induction_straddles_the_tolerance",
    "what_the_glucocorticoid_analysis_moves",
]
