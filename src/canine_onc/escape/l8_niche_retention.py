"""L8 decided on the experiment that was run in the niche, not on an assumed retention.

``_decide_l8``'s requirement text says this route "has NO canine mechanistic data at all", which
is why report 069 refused both to promote it and to demote it: ``pi`` had no canine value in
either direction. That statement was true of the arms then priced. It is not true of the
phagocytic arm, and the reason is in the methods section of the arm's own source.

**The load-bearing experiment was run in a disseminated model, and a second arm of it was run
against confirmed-established disease.** According to PubMed, Weiskopf et al. (*Cancer Immunol
Res* 2016, PMID 27856424) describe three models, not one:

* **Disseminated.** 100,000 CLBL-1 cells intravenously by retro-orbital injection; the cells
  "efficiently engrafted and disseminated throughout the body". Treatment from 24 h, daily for
  two weeks. Every control progressed to euthanasia; 50% of treated animals had no evidence of
  disease at 200 days (P = 0.002). **This is the arm reports 098-102 price.**
* **Advanced disease.** The same engraftment, with treatment initiated **6 days**
  post-engraftment, "when bioluminescence imaging confirmed lymphoma cells had disseminated
  throughout the body". One week of CV1-hIgG4 gave significantly less tumour burden than
  control, but "did not significantly enhance survival in this model (data not shown)".
* **Localized.** 40,000 cells subcutaneously -- the model used for the anti-CD20 combination
  that cured 10/10, and the one arm that is useless to an antigen-loss route.

Two consequences follow, and they point in opposite directions, so both are recorded.

**The priced rate is not a suspension rate.** The quantity reports 098 and 101 derive comes from
cells that had homed and seeded in tissue, not from a dish. L8 asks what fraction of an arm's
kill survives when the target is niche-held; for this arm the measured rate already contains
whatever that fraction is. Applying a further ``adherent_retention`` discount to it
double-discounts -- the same class of error report 101 checked for when it confirmed the ADDED
clearance is not double-counted against a bar that already contains spontaneous clearance.

**The day-6 survival null is the obvious objection, and it has no power at the effect size this
route needs.** Report 098 recorded it as a measured negative, correctly. What it does not
establish is quantified here: a 7-day course against a tumour whose murine net growth is
0.373-0.811/day (inverted from the control cohort's 21-day morbidity over report 098's own
seeding and lethal-burden sweeps, i.e. a 20-45 h doubling) delivers a survival delay of
``k*rho*7/g_m`` days. At the retention L8 requires and the measured rate floor that is
**0.8-1.8 days on a ~21-day control survival, a 4-9% extension**, in cohorts of 7-10 animals.
The null is a statement about the length of the course, not about the niche. It becomes
informative only at the top corner -- full retention at the rate ceiling implies a 34-74%
extension -- so it is weak evidence against *that*, and none against the corner that decides
the route (``the_day6_null_is_uninformative_at_the_required_retention``).

**Why CAM-DR cannot take the arm's retention down.** The protection ``pi = 0.99`` models
cell-adhesion-mediated drug resistance, whose mechanism is integrin engagement raising the
apoptotic threshold -- beta1-integrin to PI3K/AKT, BCL-2/BCL-XL induction, p27 induction. That is
an **anti-apoptotic** mechanism, and a phagocytic arm asks the target to run no apoptotic
programme: it is engulfed and digested. The same argument that closed L4 in report 102 applies
unchanged to the protection term here, which is not a coincidence but the point -- one mechanism
answers both routes because both routes are built on the target's death machinery.

**The requirement, compartment-resolved.** Report 069 established that the averaged model is the
wrong object for a conjunction, and that the shielded stratum closes iff its own kill clears
``bar*(1+G) = 0.099/day``. With ``pi = 0.99`` the priced drug arms contribute
``0.270*0.01 = 0.0027/day`` there, short by 36.7x -- that is report 069's figure and it stands.
The phagocytic arm contributes its rate, and the floor of the more conservative of the two
derivations is 0.3289/day, so the shielded stratum reaches 0.3316/day: **3.35x the guarded
requirement**.

**What is transferred, and what is not.** The niche in which the rate was measured is a
disseminated murine one, not a canine lymph node. That is a transfer and it is graded as one.
Three things argue the direction is conservative rather than optimistic: NSG macrophages are
functionally impaired and the host has no T, B or NK help; macrophages are measured present in
all 25 dogs of PMID 34438760 and densest in the deciding high-grade B-cell stratum, with
tingible-body macrophages reported there in large amounts (report 099); and report 100's
mass-balance puts the canine in-node clearance flux at 0.330-1.170/day, 3.67-13.0x the bar, so
the compartment demonstrably operates at the required scale inside the canine node. None of
those three is a measurement of this arm in a dog, and none is presented as one.

Limitations are in LIMITATIONS.md. The sharpest is recorded here because it bears on the
transfer: the dog's spontaneous in-node clearance is largely engulfment of cells that have
ALREADY died, whereas CD47 blockade enables engulfment of VIABLE cells. The substrate differs
even though the compartment does not, so report 100's flux supports the compartment's capacity
and NOT the identity of the two processes. This route is decided on the direct in-vivo
disseminated rate, where no such substitution is needed; report 100's figure is used only as a
scale check.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import (
    CD47_ENGRAFTED_CELLS,
    CONTROL_MORBIDITY_DAYS,
    LETHAL_BURDEN_SWEEP,
    SEEDING_FRACTION_SWEEP,
    cd47_arm,
    net_rate_bracket,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

LYMPHOMA_BAR_PER_DAY: float = 0.090
MARGIN_GUARD: float = 0.10

#: Report 069's compartment-resolved condition: the SHIELDED stratum must clear this itself.
L8_GUARDED_REQUIREMENT_PER_DAY: float = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)

#: What the priced drug arms deliver in the shielded stratum at the sweep top and pi = 0.99.
#: Report 069's own figure; short of the requirement by 36.7x.
SHIELDED_DRUG_KILL_PER_DAY: float = 0.270 * (1.0 - 0.99)

#: The advanced-disease arm: treatment from day 6, when BLI had CONFIRMED dissemination.
DAY6_TREATMENT_DAYS: float = 7.0

#: Cohort size in the in vivo experiments, from the methods section.
COHORT_SIZE_RANGE: tuple[int, int] = (7, 10)

DAY6_RESULT: dict[str, str] = {
    "design": (
        "100,000 GFP-luciferase+ CLBL-1 cells intravenously; treatment initiated 6 days "
        "post-engraftment, when bioluminescence imaging confirmed the cells had disseminated "
        "throughout the body; 250 ug CV1-hIgG4 daily for one week"
    ),
    "positive": (
        "significantly less tumour burden than the control group by bioluminescence imaging "
        "after the one-week course"
    ),
    "negative": (
        "did not significantly enhance survival in this model, reported as data not shown"
    ),
    "what_the_positive_establishes": (
        "that macrophage engulfment under CD47 blockade acts on established, tissue-resident, "
        "VIABLE canine lymphoma cells in vivo. It is the direct test of L8's question and it is "
        "positive on the burden endpoint."
    ),
    "what_the_negative_does_not_establish": (
        "that the niche defeats the arm. The effect size implied by L8's required retention "
        "moves survival by about a day on a three-week control course, which cohorts of 7-10 "
        "cannot resolve. The null constrains the top corner, not the deciding one."
    ),
    "what_is_not_extractable": (
        "the fold burden reduction itself, which is in Fig. 4F. A figure is not a number here, "
        "and this module does not invent one."
    ),
}

CAMDR_IS_ANTI_APOPTOTIC: str = (
    "cell-adhesion-mediated drug resistance raises the apoptotic threshold -- beta1-integrin to "
    "PI3K/AKT, BCL-2/BCL-XL induction, p27 induction. A phagocytic arm asks the target to run no "
    "apoptotic programme, so the protection term pi cannot discount it. This is report 102's L4 "
    "argument applied unchanged, because both routes are built on the target's death machinery."
)


def murine_net_growth_bracket() -> tuple[float, ...]:
    """Invert the control cohort's 21-day morbidity over report 098's own sweeps.

    No new parameter: the seeding fraction and the lethal burden are the two report 098 already
    sweeps, and the morbidity time is the control cohort's observed one.
    """
    rates: list[float] = []
    for fraction in SEEDING_FRACTION_SWEEP:
        seeded = CD47_ENGRAFTED_CELLS * fraction
        for lethal in LETHAL_BURDEN_SWEEP:
            rates.append(math.log(lethal / seeded) / CONTROL_MORBIDITY_DAYS)
    return tuple(sorted(set(rates)))


def required_retention(arm_rate_per_day: float) -> float:
    """The fraction of the arm's rate the shielded stratum needs, given the drug arms' share."""
    if arm_rate_per_day <= 0.0:
        raise ValueError("the arm's rate must be positive")
    deficit = L8_GUARDED_REQUIREMENT_PER_DAY - SHIELDED_DRUG_KILL_PER_DAY
    return max(0.0, deficit) / arm_rate_per_day


def implied_survival_delay_days(retention: float, arm_rate_per_day: float) -> tuple[float, float]:
    """Days of survival delay a 7-day course at this retention would produce.

    A treated cohort is displaced downward in log-burden by ``k*rho*T`` and then regrows at the
    host's own net rate, so the delay is that displacement divided by the net rate.
    """
    if not 0.0 <= retention <= 1.0:
        raise ValueError("retention must lie in [0, 1]")
    if arm_rate_per_day <= 0.0:
        raise ValueError("the arm's rate must be positive")
    displacement = arm_rate_per_day * retention * DAY6_TREATMENT_DAYS
    delays = [displacement / g for g in murine_net_growth_bracket()]
    return min(delays), max(delays)


@dataclass(frozen=True)
class NullPower:
    """What survival difference a given corner implies, against the control course."""

    corner: str
    retention: float
    arm_rate_per_day: float
    delay_days_lo: float
    delay_days_hi: float
    fraction_of_control_survival_lo: float
    fraction_of_control_survival_hi: float

    def __post_init__(self) -> None:
        if self.delay_days_lo > self.delay_days_hi:
            raise ValueError("the delay bracket is inverted")
        if not self.corner.strip():
            raise ValueError("a corner must be named")

    @property
    def plausibly_undetectable(self) -> bool:
        """A delay under a tenth of the control course is not resolvable at n = 7-10.

        The threshold is a stated convention, not a measurement, and it is used only to
        classify -- never to close a route.
        """
        return self.fraction_of_control_survival_hi < 0.10


def the_day6_null_is_uninformative_at_the_required_retention() -> dict:
    """Quantify what the day-6 survival null can and cannot exclude."""
    bracket = net_rate_bracket()
    floor = min(b.net_rate_per_day for b in bracket)
    ceiling = max(b.net_rate_per_day for b in bracket)
    corners: list[NullPower] = []
    for label, rho, rate in (
        ("the deciding corner: required retention at the rate floor", required_retention(floor),
         floor),
        ("mid: half retention at the rate floor", 0.50, floor),
        ("the top corner: full retention at the rate ceiling", 1.00, ceiling),
    ):
        lo, hi = implied_survival_delay_days(rho, rate)
        corners.append(NullPower(
            corner=label,
            retention=rho,
            arm_rate_per_day=rate,
            delay_days_lo=lo,
            delay_days_hi=hi,
            fraction_of_control_survival_lo=lo / CONTROL_MORBIDITY_DAYS,
            fraction_of_control_survival_hi=hi / CONTROL_MORBIDITY_DAYS,
        ))
    deciding = corners[0]
    top = corners[-1]
    return {
        "murine_net_growth_bracket_per_day": murine_net_growth_bracket(),
        "doubling_time_bracket_hours": tuple(
            round(math.log(2.0) / g * 24.0, 1) for g in murine_net_growth_bracket()
        ),
        "treatment_days": DAY6_TREATMENT_DAYS,
        "cohort_size_range": COHORT_SIZE_RANGE,
        "corners": tuple(corners),
        "deciding_corner_delay_days": (deciding.delay_days_lo, deciding.delay_days_hi),
        "deciding_corner_is_plausibly_undetectable": deciding.plausibly_undetectable,
        "top_corner_is_plausibly_undetectable": top.plausibly_undetectable,
        "reading": (
            f"At the retention this route requires and the measured rate floor, one week of "
            f"treatment moves survival by {deciding.delay_days_lo:.1f}-{deciding.delay_days_hi:.1f} "
            f"days on a {CONTROL_MORBIDITY_DAYS:.0f}-day control course "
            f"({deciding.fraction_of_control_survival_lo:.0%}-"
            f"{deciding.fraction_of_control_survival_hi:.0%}), in cohorts of "
            f"{COHORT_SIZE_RANGE[0]}-{COHORT_SIZE_RANGE[1]}. The null has no power there. At the "
            f"top corner it implies "
            f"{top.fraction_of_control_survival_lo:.0%}-{top.fraction_of_control_survival_hi:.0%}, "
            f"which is the corner the null does constrain."
        ),
        "what_this_is_not": (
            "a power calculation. The day-6 cohort's survival distribution is not published, so "
            "no alpha or beta is computed. What is computed is the EFFECT SIZE the route's "
            "requirement implies, which is the quantity a reader needs to judge the null."
        ),
    }


def applying_retention_to_the_measured_rate_double_counts() -> dict:
    """Why the arm's rate is not discounted again for being in a niche."""
    return {
        "the_model_was_disseminated": (
            "100,000 CLBL-1 cells intravenously by retro-orbital injection; the source states "
            "the cells efficiently engrafted and disseminated throughout the body. The paper "
            "contrasts this explicitly with the SUBCUTANEOUS model used for the anti-CD20 "
            "combination, so the distinction is the authors' own, not an inference."
        ),
        "therefore": (
            "the measured clearance acted on cells that had homed and seeded in tissue. "
            "Whatever retention a niche imposes on a phagocytic arm is already inside the "
            "number, and multiplying by adherent_retention < 1 subtracts it twice."
        ),
        "the_parallel_check": (
            "report 101 made the same check in the other direction and confirmed the ADDED "
            "clearance is not double-counted against a bar that already contains the dog's "
            "spontaneous clearance. The error class is the same; only the sign differs."
        ),
        "where_this_could_fail": (
            "if the clearance happened in circulation before homing. Treatment began at 24 h in "
            "the priced arm, so homing and clearance overlap and the split is not resolved. The "
            "day-6 arm settles the direction -- there, dissemination was CONFIRMED by imaging "
            "BEFORE treatment began, and the burden endpoint was still significantly reduced -- "
            "but its magnitude is in a figure."
        ),
        "what_is_still_transferred": (
            "the niche itself. A disseminated NSG mouse is not a canine lymph node, so the "
            "claim is graded TRANSFERRED and never MEASURED."
        ),
    }


def shielded_stratum_kill_per_day(arm_rate_per_day: float, *, retention: float = 1.00) -> float:
    """What the whole program delivers in the shielded stratum."""
    arm = cd47_arm(net_rate_per_day=arm_rate_per_day, adherent_retention=retention)
    return SHIELDED_DRUG_KILL_PER_DAY + arm.kill_per_day * arm.adherent_retention


def l8_closes_at(arm_rate_per_day: float, *, retention: float = 1.00) -> bool:
    """Does the shielded stratum clear the guarded bar on its own?"""
    return shielded_stratum_kill_per_day(arm_rate_per_day, retention=retention) > (
        L8_GUARDED_REQUIREMENT_PER_DAY
    )


def sweep_l8_niche_retention(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the arm's rate over its measured in-vivo bracket, testing the SHIELDED stratum.

    The swept parameter is the rate, not the retention: the retention is set to 1.00 because the
    rate was measured in a disseminated model and discounting it again double-counts
    (``applying_retention_to_the_measured_rate_double_counts``). The retention is examined
    separately, as a threshold, in ``what_the_niche_retention_moves``.
    """
    bracket = net_rate_bracket()
    lo = min(b.net_rate_per_day for b in bracket)
    hi = max(b.net_rate_per_day for b in bracket)
    return sweep(
        "phagocytic arm net clearance rate (per day) in the SHIELDED stratum",
        lo,
        hi,
        l8_closes_at,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "a niche transfer from a disseminated NSG mouse to a canine lymph node. The "
                "rate is TRANSFERRED, never MEASURED, and the direction is argued conservative "
                "(impaired NSG macrophages, no T/B/NK help) rather than demonstrated."
            ),
            (
                "CAM-DR's protection term being inapplicable to engulfment, which follows from "
                "the mechanism being anti-apoptotic and is the same argument report 102 used "
                "for L4 -- an argument from mechanism, not a canine measurement"
            ),
            (
                "the day-6 arm's burden reduction establishing that the arm acts on confirmed "
                "established disease, with its magnitude unextractable from Fig. 4F"
            ),
        ),
    )


def l8_niche_claim() -> Claim:
    """The claim L8's closure rests on, graded with its transfer recorded."""
    bracket = net_rate_bracket()
    floor = min(b.net_rate_per_day for b in bracket)
    delivered = shielded_stratum_kill_per_day(floor)
    return Claim(
        name="phagocytic clearance of niche-held canine DLBCL",
        statement=(
            f"Macrophage engulfment under CD47 blockade cleared canine DLBCL at "
            f"{floor:.4f}/day or better in a DISSEMINATED model, i.e. against cells that had "
            f"homed into tissue, and reduced burden significantly in a second arm begun once "
            f"imaging had confirmed dissemination. CAM-DR's protection is anti-apoptotic and so "
            f"cannot discount an arm that requires no apoptosis, leaving the shielded stratum at "
            f"{delivered:.4f}/day against a requirement of "
            f"{L8_GUARDED_REQUIREMENT_PER_DAY:.4f}/day "
            f"({delivered / L8_GUARDED_REQUIREMENT_PER_DAY:.2f}x)."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 27856424 (disseminated and advanced-disease arms); report 069's "
            "compartment-resolved condition; report 098's rate inversion",
            note=(
                "The niche is transferred from a disseminated NSG mouse to a canine lymph node. "
                "Supporting canine context, none of it a measurement of this arm in a dog: "
                "macrophages present in all 25 dogs of PMID 34438760 and densest in the "
                "deciding high-grade B-cell stratum, with tingible-body macrophages reported "
                "there in large amounts; report 100's mass balance putting canine in-node "
                "clearance at 0.330-1.170/day, 3.67-13.0x the bar. Report 100's flux is used as "
                "a SCALE CHECK only: the dog's spontaneous clearance is largely engulfment of "
                "cells that have already died, while blockade enables engulfment of viable "
                "cells, so the compartment is shared but the substrate is not."
            ),
            transfer_direction=(
                "argued conservative and priced as given. NSG macrophages are functionally "
                "impaired and the host lacks T, B and NK help, so the murine figure plausibly "
                "understates a dog's; that is an argument, so no floor is claimed."
            ),
            transferred_value=floor,
            transferred_from=(
                "NSG disseminated xenograft of canine CLBL-1 under single-agent CV1-hIgG4, "
                "inverted over report 098's seeding-fraction sweep"
            ),
            stipulated_inputs=(
                (
                    "that CAM-DR's anti-apoptotic protection does not reduce engulfment, which "
                    "follows from the mechanism and is not measured in dogs"
                ),
                "that engulfment has no cell-cycle gate (argued from mechanism, swept)",
            ),
        ),
    )


def what_the_niche_retention_moves() -> dict:
    """The route-level result, computed end to end."""
    bracket = net_rate_bracket()
    floor = min(b.net_rate_per_day for b in bracket)
    ceiling = max(b.net_rate_per_day for b in bracket)
    res = sweep_l8_niche_retention()
    claim = l8_niche_claim()
    null = the_day6_null_is_uninformative_at_the_required_retention()
    # The retention threshold, for a reader who rejects the double-count argument outright.
    threshold = required_retention(floor)
    return {
        "guarded_requirement_per_day": L8_GUARDED_REQUIREMENT_PER_DAY,
        "shielded_drug_kill_per_day": SHIELDED_DRUG_KILL_PER_DAY,
        "drug_arms_short_by_factor": L8_GUARDED_REQUIREMENT_PER_DAY / SHIELDED_DRUG_KILL_PER_DAY,
        "shielded_kill_with_the_arm_per_day": shielded_stratum_kill_per_day(floor),
        "multiple_of_requirement_at_the_floor": (
            shielded_stratum_kill_per_day(floor) / L8_GUARDED_REQUIREMENT_PER_DAY
        ),
        "admissible_rate_floor_per_day": floor,
        "admissible_rate_ceiling_per_day": ceiling,
        "sweep_verdict": res.verdict.name,
        "closing_share": res.closed_fraction,
        "retention_threshold_if_a_discount_is_insisted_on": threshold,
        "claim_grade": claim.provenance.grade.name,
        "claim_is_open": claim.is_open,
        "day6_null_reading": null["reading"],
        "fails_only_if": (
            f"a reader rejects the double-count argument AND the true canine in-niche retention "
            f"of a phagocytic arm is below {threshold:.4f} -- that is, only if a macrophage "
            f"loses more than {1.0 - threshold:.1%} of its engulfment to a niche that is the "
            f"compartment it natively works in, in the face of an in-vivo result obtained in a "
            f"disseminated model"
        ),
        "what_this_does_not_move": (
            "the program verdict. L5, L6, L7 and L10 stay PARTIAL and the conjunction still "
            "fails. It also does not supply the quantity report 069 asked for -- the "
            "adherent/stroma-contacted fraction of canine nodal lymphoma -- which remains a "
            "flow-cytometry question; the compartment-resolved condition simply does not need it."
        ),
    }


__all__ = [
    "CAMDR_IS_ANTI_APOPTOTIC",
    "COHORT_SIZE_RANGE",
    "DAY6_RESULT",
    "DAY6_TREATMENT_DAYS",
    "L8_GUARDED_REQUIREMENT_PER_DAY",
    "LYMPHOMA_BAR_PER_DAY",
    "MARGIN_GUARD",
    "SHIELDED_DRUG_KILL_PER_DAY",
    "NullPower",
    "applying_retention_to_the_measured_rate_double_counts",
    "implied_survival_delay_days",
    "l8_closes_at",
    "l8_niche_claim",
    "murine_net_growth_bracket",
    "required_retention",
    "shielded_stratum_kill_per_day",
    "sweep_l8_niche_retention",
    "the_day6_null_is_uninformative_at_the_required_retention",
    "what_the_niche_retention_moves",
]
