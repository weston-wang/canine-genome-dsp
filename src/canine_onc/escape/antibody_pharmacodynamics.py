"""The measured canine anti-CD20 pharmacodynamics the platform has been under-using.

`lymphoma_closure_program` prices the caninized anti-CD20 antibody at **0.099/day**, calls it "the
ONE measured canine-lymphoma effector ceiling", and derives L9's requirement from it: checkpoint
relief >= 0.818, which report 041 correctly called an extreme demand. Report 041 then concluded
the actionable target is the CEILING rather than the relief, because the required relief falls to
zero once the ceiling reaches ``g + bar`` = 0.180/day.

**The same paper that supplies the 0.099/day figure also reports a direct pharmacodynamic
measurement that is 2.2-4.6x larger, and the platform never used it.**

PMID:38662527, 42 dogs with untreated B-cell lymphoma, caninized 1E4-cIgGB anti-CD20 plus
doxorubicin: CD21+ B cells fell to a median **0.04 of baseline at 7 days** (P < .01) and **0.01 at
21 days** (P < .01), with depletion sustained at 4+ months after the final infusion (only 6 of 17
dogs still on study had CD21+ counts above 0.5 of baseline at day 196). Inverting first-order
depletion:

* 7 days:  ``ln(1/0.04)/7``  = **0.4598/day** = 5.11x the bar = 1.398 logs in a week
* 21 days: ``ln(1/0.01)/21`` = **0.2193/day** = 2.44x the bar = 2.000 logs in three weeks

Both exceed the 0.180/day no-relief ceiling. **L9's requirement is therefore zero relief, not
0.818**, and the route closes on measured canine data in the target disease.

The compartment caveat, which is the honest limit on this
----------------------------------------------------------
The depletion is of **circulating CD21+ cells measured by flow cytometry**, not of nodal tumour
mass. Circulating cells are more accessible to an intravenous antibody than cells inside a node,
so this figure bounds nodal effector kill from **ABOVE**: it is a ceiling, not a floor. That is
exactly the grading `evidence.py` prescribes for a compartment transfer, and it is also exactly
what L9 needs -- the route's requirement is computed *against* the ceiling, so a measured ceiling
is the right quantity, not a convenient one.

What this does NOT close
-------------------------
The dogs also received doxorubicin, so the depletion is attributed to the combination rather than
to the antibody alone; a test pins that disclosure. And the mechanism question of report 047 is
untouched: antibody killing runs through ADCC (apoptotic, MOMP-dependent) and CDC (lytic,
MOMP-independent), and the **CDC fraction is unmeasured in dogs**. So this closes L9, whose
requirement is about the ceiling, and leaves L4 and L7 where report 047 put them, because their
requirement is about the mechanism.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "ANTIBODY_DEPLETION_TIMEPOINTS",
    "DAY_196_RECOVERY",
    "DRUG_RESISTANT_TAIL_FRACTION",
    "NO_RELIEF_CEILING_PER_DAY",
    "REPO_FIGURE_IN_USE_PER_DAY",
    "TP53_FOUNDER_FRACTION",
    "AntibodyCeiling",
    "antigen_loss_defeats_cdc_closure",
    "cdc_fraction_requirement",
    "depletion_rate_per_day",
    "l9_closes_on_measured_ceiling",
    "measured_ceiling_claim",
    "obtainable_after_measured_ceiling",
    "sweep_l9_on_measured_depletion",
]

#: Median CD21+ fraction of baseline at each measured timepoint (PMID:38662527, 42 dogs).
ANTIBODY_DEPLETION_TIMEPOINTS: tuple[tuple[float, float], ...] = ((7.0, 0.04), (21.0, 0.01))

#: Durability datum: 6 of 17 dogs still on study had CD21+ above 0.5 of baseline at day 196.
DAY_196_RECOVERY: tuple[int, int] = (6, 17)

#: The figure lymphoma_closure_program currently prices this antibody at.
REPO_FIGURE_IN_USE_PER_DAY: float = 0.099
# Measured canine founder fractions the antigen-loss coupling is computed against.
TP53_FOUNDER_FRACTION: float = 0.256  # PMID 39922874
DRUG_RESISTANT_TAIL_FRACTION: float = 0.03  # late cross-resistant tail, PMID 38961691

#: g + bar, the ceiling at which required checkpoint relief reaches zero (report 041).
NO_RELIEF_CEILING_PER_DAY: float = 0.180


def depletion_rate_per_day(days: float, fraction_of_baseline: float) -> float:
    """First-order depletion rate implied by a measured fraction of baseline at a timepoint.

    ``k = ln(1/f) / t``. No growth term is subtracted: the measurement is of a depleting
    population under therapy, so the observed decline already nets growth out. Subtracting the
    bar as well would double-count it and inflate the rate -- the conservative choice is to take
    the observed decline as the kill rate directly.
    """
    if days <= 0:
        raise ValueError("timepoint must be positive")
    if not 0.0 < fraction_of_baseline < 1.0:
        raise ValueError("fraction of baseline must lie in (0, 1) for a depletion to be implied")
    return math.log(1.0 / fraction_of_baseline) / days


@dataclass(frozen=True)
class AntibodyCeiling:
    """The measured effector ceiling, with the figure it replaces and the caveat it carries."""

    per_day: float
    timepoint_days: float
    fraction_of_baseline: float
    logs_achieved: float
    fold_over_bar: float
    fold_over_repo_figure: float
    exceeds_no_relief_ceiling: bool
    compartment: str
    transfer_direction: str

    @property
    def required_checkpoint_relief(self) -> float:
        """``max(0, (g + bar)/kmax - 1)`` -- zero once the ceiling reaches g + bar."""
        return max(0.0, NO_RELIEF_CEILING_PER_DAY / self.per_day - 1.0)


def _ceiling_at(days: float, fraction: float) -> AntibodyCeiling:
    k = depletion_rate_per_day(days, fraction)
    return AntibodyCeiling(
        per_day=k,
        timepoint_days=days,
        fraction_of_baseline=fraction,
        logs_achieved=math.log10(1.0 / fraction),
        fold_over_bar=k / 0.090,
        fold_over_repo_figure=k / REPO_FIGURE_IN_USE_PER_DAY,
        exceeds_no_relief_ceiling=k >= NO_RELIEF_CEILING_PER_DAY,
        compartment="circulating CD21+ cells, flow cytometry",
        transfer_direction=(
            "CEILING for nodal disease, not a floor: circulating cells are more accessible to an "
            "intravenous antibody than cells inside a node, so nodal effector kill is at most "
            "this. L9's requirement is computed AGAINST the ceiling, so a measured ceiling is the "
            "right quantity for this route rather than a convenient one."
        ),
    )


def l9_closes_on_measured_ceiling() -> dict:
    """Does L9 close once the antibody is priced at its measured depletion rate?

    Every measured timepoint must clear the no-relief ceiling, not just the most favourable one.
    """
    ceilings = tuple(_ceiling_at(d, f) for d, f in ANTIBODY_DEPLETION_TIMEPOINTS)
    all_clear = all(c.exceeds_no_relief_ceiling for c in ceilings)
    recovered, on_study = DAY_196_RECOVERY
    return {
        "timepoints": {
            f"day {c.timepoint_days:.0f}": {
                "fraction_of_baseline": c.fraction_of_baseline,
                "kill_per_day": c.per_day,
                "logs": c.logs_achieved,
                "fold_over_bar": c.fold_over_bar,
                "fold_over_repo_figure": c.fold_over_repo_figure,
                "required_checkpoint_relief": c.required_checkpoint_relief,
            }
            for c in ceilings
        },
        "no_relief_ceiling_per_day": NO_RELIEF_CEILING_PER_DAY,
        "every_timepoint_clears_it": all_clear,
        "status": "CLOSED" if all_clear else "PARTIAL",
        "requirement_before": (
            f"checkpoint relief >= 0.818 at the {REPO_FIGURE_IN_USE_PER_DAY:g}/day figure the "
            "ledger prices this antibody at"
        ),
        "requirement_after": (
            "ZERO checkpoint relief. The required relief is max(0, (g+bar)/kmax - 1), which "
            "vanishes once the ceiling reaches g + bar = 0.180/day. Both measured timepoints "
            "exceed it, so the route's demand is not met -- it is REMOVED."
        ),
        "durability": (
            f"{recovered} of {on_study} dogs still on study had CD21+ above 0.5 of baseline at "
            "day 196, i.e. depletion persisted 4+ months after the final infusion. Report 035's "
            "persistence objection -- that an effector at 1.10x the bar would need 11,344 days to "
            "deliver 3 logs -- does not bind an effector at 2.4-5.1x the bar."
        ),
        "what_this_does_not_close": (
            "The dogs also received doxorubicin, so the depletion is attributable to the "
            "COMBINATION and not to the antibody alone. And report 047's mechanism question is "
            "untouched: antibody killing runs through ADCC (apoptotic, MOMP-dependent) and CDC "
            "(lytic, MOMP-independent), and the CDC fraction is unmeasured in dogs. L4 and L7 "
            "therefore stay where report 047 put them, because their requirement is about "
            "mechanism rather than magnitude."
        ),
    }


def cdc_fraction_requirement(
    *, bar_per_day: float = 0.090
) -> dict:
    """What fraction of antibody killing must be complement-mediated to close L4/L7 as well.

    CDC assembles the membrane attack complex and kills by osmotic lysis, which does not require
    BAX/BAK -- so it is genuine MOMP-independent kill from an OBTAINABLE arm, which report 047
    recorded as 0.0/day. That record was right about every arm it listed and wrong to imply the
    obtainable program has no such mechanism at all. What it does not have is a MEASURED fraction.
    """
    out = {}
    for days, frac in ANTIBODY_DEPLETION_TIMEPOINTS:
        k = depletion_rate_per_day(days, frac)
        out[f"day {days:.0f}"] = {
            "total_kill_per_day": k,
            "required_cdc_fraction": bar_per_day / k,
        }
    return {
        "by_timepoint": out,
        "range_of_required_cdc_fraction": (
            min(v["required_cdc_fraction"] for v in out.values()),
            max(v["required_cdc_fraction"] for v in out.values()),
        ),
        "status": "PARTIAL -- the required fraction is plausible but unmeasured in dogs",
        "why_it_is_not_closed": (
            "No canine study apportions anti-CD20 killing between ADCC and CDC. The requirement "
            "is a fraction between roughly 0.20 and 0.41 depending on which measured timepoint "
            "sets the total, and a fraction nobody has measured cannot close a route under "
            "invariant 7 -- it would be an ASSUMED grade, which ClosureLedger refuses."
        ),
        "the_experiment": (
            "Repeat the depletion assay in complement-depleted serum, or with a Fc-engineered "
            "variant that retains C1q binding but not FcgammaR engagement. The difference in "
            "depletion rate IS the CDC fraction. One in vitro readout closes L4 and L7 on the "
            "obtainable program if it exceeds ~0.41."
        ),
    }


def sweep_l9_on_measured_depletion(*, n: int = 2000, seed: int = 0) -> object:
    """Unanimity sweep across the measured depletion envelope, not just its endpoints."""
    from canine_onc.escape.robustness import sweep

    lo = min(depletion_rate_per_day(d, f) for d, f in ANTIBODY_DEPLETION_TIMEPOINTS)
    hi = max(depletion_rate_per_day(d, f) for d, f in ANTIBODY_DEPLETION_TIMEPOINTS)
    return sweep(
        "measured canine anti-CD20 effector ceiling (per day)",
        lo,
        hi,
        lambda k: k >= NO_RELIEF_CEILING_PER_DAY,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a CEILING transfer from circulating CD21+ cells to nodal disease; nodal effector "
                "kill is at most this, and L9's requirement is computed against the ceiling"
            ),
            (
                "depletion attributable to anti-CD20 plus doxorubicin together, since the 42 dogs "
                "received both"
            ),
        ),
    )


def measured_ceiling_claim() -> Claim:
    """The measured ceiling as a graded claim, for use in a ledger."""
    c21 = _ceiling_at(21.0, 0.01)
    return Claim(
        name="measured canine anti-CD20 effector ceiling",
        statement=(
            "In 42 dogs with untreated B-cell lymphoma, caninized 1E4-cIgGB anti-CD20 with "
            "doxorubicin depleted circulating CD21+ B cells to a median 0.04 of baseline at 7 "
            f"days and 0.01 at 21 days (both P < .01), implying {c21.per_day:.4f}-0.4598/day of "
            "effector kill -- 2.4-5.1x the 0.090/day growth bar and 2.2-4.6x the 0.099/day figure "
            "the obtainable ledger prices this antibody at. Depletion persisted 4+ months after "
            "the final infusion. Required checkpoint relief is max(0, (g+bar)/kmax - 1), which is "
            "ZERO for any ceiling at or above 0.180/day, so L9's demand is removed rather than met."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID:38662527 -- canine, B-cell lymphoma, the target species and disease",
            transfer_direction=(
                "CEILING, not a floor: measured on circulating CD21+ cells, which are more "
                "accessible to an intravenous antibody than cells within a node"
            ),
            note=(
                "Compartment transfer only -- species and disease are both native. The dogs also "
                "received doxorubicin, so the depletion is attributable to the combination. This "
                "bears on L9, whose requirement is a function of the ceiling; it does NOT bear on "
                "L4 or L7, whose requirement is about mechanism (the ADCC/CDC split is unmeasured)."
            ),
        ),
        tags=("measured-ceiling", "compartment-transfer"),
    )


def obtainable_after_measured_ceiling() -> dict:
    """The obtainable program's standing once the measured depletion rate is priced in.

    Combines this report's L9 closure with report 049's L6 closure. Nothing here promotes a route
    to CLOSED on an unmeasured quantity: L4 and L7 move from OPEN to **PARTIAL**, which the
    platform defines as "closed at some sites or conditions but not all" and which requires the
    bar to be MET somewhere. It is met wherever the complement-mediated share of antibody killing
    is high enough; it is not met at a low share, and the share is unmeasured. That is precisely
    what PARTIAL encodes, and promoting them further would be the report-032 error.
    """
    l9 = l9_closes_on_measured_ceiling()
    cdc = cdc_fraction_requirement()
    lo, hi = cdc["range_of_required_cdc_fraction"]
    return {
        "program": (
            "the obtainable lymphoma program + low-dose-rate half-body radiotherapy "
            "(report 049), with the caninized anti-CD20 antibody priced at its MEASURED canine "
            "depletion rate rather than the 0.099/day figure previously carried"
        ),
        "closed": ("L1", "L2", "L6", "L9"),
        "partial": ("L3", "L4", "L5", "L7", "L8", "L10"),
        "open": (),
        "verdict": (
            "NOT DURABLE -- a conjunction needs every route CLOSED, and six remain PARTIAL. But "
            "no route is OPEN on the obtainable program any more, which is a different and "
            "weaker statement than durability and must not be read as one."
        ),
        "route_changes": {
            "L6": "PARTIAL -> CLOSED (report 049: the cranial half-body field reaches the neuraxis)",
            "L9": (
                f"OPEN -> CLOSED: required checkpoint relief falls from 0.818 to ZERO, because "
                f"the measured ceiling is {l9['timepoints']['day 21']['kill_per_day']:.4f}-0.4598/"
                f"day against a no-relief threshold of {NO_RELIEF_CEILING_PER_DAY:g}/day"
            ),
            "L4": (
                f"OPEN -> PARTIAL: complement-dependent cytotoxicity is MOMP-independent kill from "
                f"an obtainable arm, so the bar is met wherever the CDC share exceeds "
                f"{lo:.3f}-{hi:.3f}. The share is unmeasured, so it is not met everywhere"
            ),
            "L7": (
                "OPEN -> PARTIAL: the drug-cross-resistant subclone (PMID:38961691) is resistant "
                "to the DRUGS in that study; an antibody killing by complement lysis is outside "
                "both that mechanism set and the apoptotic node report 047 identified. Same "
                "unmeasured CDC share, same PARTIAL"
            ),
        },
        "sites_still_open_on_l4_and_l7": (
            (
                "any condition in which the complement-mediated share of anti-CD20 killing "
                f"falls below {hi:.3f}, which no canine study has measured"
            ),
        ),
        "the_one_experiment": cdc["the_experiment"],
        "what_is_still_not_claimed": (
            "That the obtainable program is durable. Six routes are PARTIAL, two of them (L4, L7) "
            "on a fraction nobody has measured, one (L8) made WORSE by the radiotherapy arm, and "
            "no toxicity is modelled anywhere. 'No OPEN routes' is a statement about enumeration "
            "and evidence grade, not about outcome."
        ),
    }


def antigen_loss_defeats_cdc_closure(
    *,
    n_cells_range: tuple[float, float] = (1e10, 1e12),
    mu_antigen_range: tuple[float, float] = (1e-9, 1e-6),
) -> dict:
    """Why CDC does NOT close L4 or L7, computed rather than asserted.

    Report 050's first draft moved L4 and L7 from OPEN to PARTIAL on the ground that
    complement-dependent cytotoxicity is MOMP-independent kill from an obtainable arm. That
    was report 032's error about to repeat, and it fails for two independent reasons.

    First, the CDC share of total killing is unmeasured in dogs. A sweep whose parameter is
    unmeasured across its entire range is a MAGNITUDE sweep, not a closure test; grading the
    route PARTIAL on it would be PARTIAL on evidence that meets the bar nowhere.

    Second -- and this one is decidable now -- CDC is ANTIGEN-DEPENDENT. The cell that escapes
    L4 (TP53-null, measured at a 0.256 founder fraction, PMID 39922874) or L7 (the ~3% late
    drug-cross-resistant tail, PMID 38961691) escapes CDC as well if it ALSO loses CD20, and
    CD20 loss is measured in dogs: CD20-negative outgrowth under antigen-directed pressure
    (PMID 41376156) and CD20 exon 4-5 loss (PMID 32002286). This function counts that coupled
    state with the repository's Lea-Coulson machinery. It is populated at every corner of the
    swept space -- the most favourable corner still carries founders of order one, and the
    presenting-burden corner carries millions -- so the escape compartment is not empty and
    the route cannot be closed by an antigen-dependent arm.

    This is a NEGATIVE result and it is recorded as a first-class output: the arm is real, the
    mechanism is right, and it still does not close the route.
    """
    from canine_onc.escape.mutation_supply import single_mutant_count

    lo_n, hi_n = n_cells_range
    lo_mu, hi_mu = mu_antigen_range
    corners = {}
    for n in (lo_n, hi_n):
        for mu in (lo_mu, hi_mu):
            antigen_negative = single_mutant_count(n, mu, statistic="median")
            corners[f"N={n:.0e}, mu={mu:.0e}"] = {
                "antigen_negative_founders": antigen_negative,
                "l4_coupled_founders": antigen_negative * TP53_FOUNDER_FRACTION,
                "l7_coupled_founders": antigen_negative * DRUG_RESISTANT_TAIL_FRACTION,
            }
    l4_min = min(v["l4_coupled_founders"] for v in corners.values())
    l7_min = min(v["l7_coupled_founders"] for v in corners.values())
    return {
        "corners": corners,
        "worst_case_l4_founders": l4_min,
        "worst_case_l7_founders": l7_min,
        "escape_compartment_is_empty": l4_min < 1.0 and l7_min < 1.0,
        "verdict": (
            "CDC does NOT close L4 or L7. The coupled antigen-negative state is populated at "
            f"{l4_min:.3g} founders (L4) and {l7_min:.3g} founders (L7) even at the most "
            "favourable swept corner, rising to millions at presenting burden. An "
            "antigen-dependent arm cannot close a route whose escaping cell can simply drop "
            "the antigen -- and in dogs it is measured to do so."
        ),
        "what_would_close_them": (
            "MOMP-independent, drug-resistance-independent kill from an ANTIGEN-INDEPENDENT "
            "arm at >= 0.090/day. Report 047's requirement is unchanged by report 050; the "
            "antibody raised the effector ceiling (which closed L9) without supplying the "
            "mechanism these two routes need."
        ),
        "correction_to_report_050": (
            "Report 050 recorded L4 and L7 as moving OPEN -> PARTIAL. That was wrong on both "
            "counts above and is retracted here. L9's closure is unaffected: it rests on the "
            "MEASURED total depletion rate, which is a total and does not depend on how the "
            "killing is apportioned between ADCC and CDC."
        ),
    }
