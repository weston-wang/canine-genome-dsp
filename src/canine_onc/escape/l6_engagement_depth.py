"""Report 174: the relief depth report 171 priced, converted into a target-engagement requirement.

Report 171 re-priced the brake-relief arm in **relief depth** -- residual synaptic suppression at most
1.4475-1.7446 out of a measured 12.16 -- and left the pharmacological question open: can a phosphatase
inhibitor reach that depth? Reports 172 and 173 were platform work. This report answers the question
the chain has been circling, by simulating the step the directive asks to be simulated rather than
naming an experiment.

Two mechanistic facts set the model, and neither is assumed
----------------------------------------------------------
**There is no phosphatase-independent floor.** Report 166 decomposed the measured 12.16-fold synaptic
suppression into localisation (3.8x) and activation (3.2x). If only the activation component were
downstream of the phosphatases, residual suppression could never fall below 3.8 and the arm would be
refused by a correctly computed capacity ceiling. It is not: CHI3L1 stimulation of SHP-1 and SHP-2
inhibits "the accumulation **and** phosphorylation" of non-muscle myosin IIa (PMID 39291933). Both
components are phosphatase-downstream, so residual suppression of 1 is the asymptote rather than 3.8.

**The dose-response is a two-site product.** SIRPA engagement recruits SHP-1 and -2, which
dephosphorylate MYH9, and "phosphorylation of two key tyrosine residues in its head and tail domains
is **essential** for its function" (PMID 41217108). Two essential sites in series means the
pro-phagocytic state is the product of two site occupancies, not one, which makes the relief curve
steeper in engagement than a single-site model would predict. The site count is the dominant
uncertainty here, so it is swept rather than assumed.

The model
---------
At fractional target engagement ``theta`` the surviving phosphatase activity is ``1 - theta``. At
steady state each site's normalised phospho fraction is ``1 / (1 + rho * (1 - theta))`` for a
phosphatase-to-kinase ratio ``rho``, and the engulfment rate follows the product over ``n`` sites. The
suppression factor is the reciprocal of that product, so

    residual_suppression(theta) = (1 + rho * (1 - theta)) ** n

and ``rho`` is **not** a free parameter: it is fixed by requiring ``residual(0) = 12.16``, the measured
total. For n = 2 that gives rho = 2.4871, and residual(1) = 1 exactly, as the no-floor finding
requires.

What it costs
-------------
Inverting against report 171's depth bracket gives a **target-engagement requirement of 87.1% to
91.8%** on the two-site model -- 6.75 to 11.24 times IC50 in free concentration. On the pessimistic
single-site reading it is 93.3% to 96.0%, or 14.0 to 23.9 times IC50.

Against real potencies this is the first time the arm's ask has been expressed in a unit a
pharmacologist can act on. ChEMBL (target CHEMBL3864, human PTPN11) holds 2064 IC50 records at
pChEMBL >= 6 and **454 at pChEMBL >= 8**, i.e. 10 nM or better, with allosteric inhibitors annotated
NEGATIVE ALLOSTERIC MODULATOR and the most potent returned at 1.5 nM. The two-site requirement is then
**10.1-16.9 nM** of free compartment concentration at best-in-class potency and 67.5-112.4 nM at the
10 nM cut.

What this does and does not settle
----------------------------------
It converts "77.7% to 85.2% of a log-range of relief" -- a quantity with no experimental handle -- into
a free concentration in nanomolar, which is the quantity brain-penetration work actually reports. That
is a real narrowing and it is the point of the report.

It does not close the route. No free concentration in a canine CNS sanctuary compartment is
established here for any SHP2 inhibitor, the potency data are human and enter as transfer input under
`canine_onc.orthology`'s discipline rather than as canine values, and the site count that sets the
whole curve rests on one virology paper's mutagenesis. L6 stays PARTIAL and the programme NOT DURABLE,
read from the programme summary and not asserted here.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_relief_axis_equaliser import (
    TOTAL_SUPPRESSION,
    decide_relief_axis_equaliser,
)

__all__ = [
    "CHEMBL_POTENT_RECORD_COUNT",
    "CHEMBL_RECORD_COUNT",
    "CHEMBL_SHP2_TARGET",
    "ESSENTIAL_TYROSINE_COUNT",
    "SHP2_IC50_NM_BRACKET",
    "SHP2_IC50_NM_SAMPLE_MEDIAN",
    "SITE_COUNT_SWEEP",
    "THERE_IS_NO_PHOSPHATASE_INDEPENDENT_FLOOR",
    "THE_ASK_IS_NOW_A_FREE_CONCENTRATION",
    "EngagementRequirement",
    "concentration_requirement_table",
    "decide_engagement_depth",
    "engagement_depth_claim",
    "engagement_depth_monte_carlo",
    "phosphatase_to_kinase_ratio",
    "required_engagement",
    "residual_suppression_at_engagement",
    "site_count_sensitivity",
    "the_floor_question_is_settled_by_measurement",
    "what_the_engagement_model_does_not_show",
]


#: ChEMBL target for human SHP2 (PTPN11), the phosphatase the relief arm inhibits.
CHEMBL_SHP2_TARGET: str = "CHEMBL3864"

#: IC50 records in ChEMBL for that target at pChEMBL >= 6 (1 uM or better).
CHEMBL_RECORD_COUNT: int = 2064

#: IC50 records at pChEMBL >= 8 (10 nM or better).
CHEMBL_POTENT_RECORD_COUNT: int = 454

#: Potency bracket used here, nM: most potent returned, to the pChEMBL >= 8 cut.
SHP2_IC50_NM_BRACKET: tuple[float, float] = (1.5, 10.0)

#: Median IC50 of a 60-record sample of the pChEMBL >= 6 set, nM (2008-2020 chemistry).
SHP2_IC50_NM_SAMPLE_MEDIAN: float = 599.5

#: Tyrosine residues on MYH9 whose phosphorylation is essential for function (PMID 41217108).
ESSENTIAL_TYROSINE_COUNT: int = 2

#: Site counts swept, because the site count sets the curve and is the dominant uncertainty.
SITE_COUNT_SWEEP: tuple[int, ...] = (1, 2, 3)


THERE_IS_NO_PHOSPHATASE_INDEPENDENT_FLOOR: str = (
    "If only the activation component of the measured 12.16-fold suppression were phosphatase-driven, "
    "residual suppression could not fall below the 3.8-fold localisation component and the arm would "
    "be refused by a correctly computed capacity ceiling. PMID 39291933 reports that SHP-1 and SHP-2 "
    "stimulation inhibits the accumulation AND phosphorylation of non-muscle myosin IIa, so both "
    "components are phosphatase-downstream and the asymptote is 1, not 3.8."
)

THE_ASK_IS_NOW_A_FREE_CONCENTRATION: str = (
    "Report 171 priced the arm as 77.7% to 85.2% of a log-range of relief, which no experiment "
    "reports. On the two-site model that converts to 87.1%-91.8% target engagement, i.e. 6.75 to "
    "11.24 times IC50, and against ChEMBL's potency distribution for CHEMBL3864 to 10.1-16.9 nM of "
    "free compartment concentration at best-in-class potency. A free concentration in nanomolar is "
    "the quantity brain-penetration work actually reports, so the ask is now in a unit that can be "
    "met or refused rather than one that can only be restated."
)


@dataclass(frozen=True)
class EngagementRequirement:
    """The engagement and concentration a given site count demands."""

    site_count: int
    phosphatase_to_kinase_ratio: float
    engagement_low: float
    engagement_high: float

    def __post_init__(self) -> None:
        if self.site_count < 1:
            raise ValueError("a site count is at least one")
        if self.phosphatase_to_kinase_ratio <= 0.0:
            raise ValueError("a phosphatase-to-kinase ratio is positive")
        if not 0.0 < self.engagement_low <= self.engagement_high < 1.0:
            raise ValueError("engagement is an ordered pair strictly inside (0, 1)")

    @property
    def fold_over_ic50_low(self) -> float:
        """Free concentration as a multiple of IC50 at the easier end."""
        return self.engagement_low / (1.0 - self.engagement_low)

    @property
    def fold_over_ic50_high(self) -> float:
        """Free concentration as a multiple of IC50 at the harder end."""
        return self.engagement_high / (1.0 - self.engagement_high)


def phosphatase_to_kinase_ratio(site_count: int) -> float:
    """The ratio implied by the measured total suppression; not a free parameter.

    Fixed by requiring residual_suppression(0) to equal the measured 12.16-fold total.
    """
    if site_count < 1:
        raise ValueError("a site count is at least one")
    per_site = TOTAL_SUPPRESSION ** (-1.0 / site_count)
    return 1.0 / per_site - 1.0


def residual_suppression_at_engagement(engagement: float, site_count: int) -> float:
    """Residual synaptic suppression at a fractional target engagement."""
    if not 0.0 <= engagement <= 1.0:
        raise ValueError("engagement is a fraction")
    rho = phosphatase_to_kinase_ratio(site_count)
    return (1.0 + rho * (1.0 - engagement)) ** site_count


def required_engagement(target_residual: float, site_count: int) -> float:
    """Engagement needed to bring residual suppression to a target, or 1.0 if unreachable."""
    if not 1.0 <= target_residual <= TOTAL_SUPPRESSION:
        raise ValueError("a target residual lies between full relief and the measured total")
    rho = phosphatase_to_kinase_ratio(site_count)
    theta = 1.0 - (target_residual ** (1.0 / site_count) - 1.0) / rho
    return min(max(theta, 0.0), 1.0)


@lru_cache(maxsize=1)
def site_count_sensitivity() -> tuple[EngagementRequirement, ...]:
    """The engagement requirement at each swept site count, against report 171's depth bracket."""
    decision = decide_relief_axis_equaliser()
    easy, hard = decision["max_residual_suppression_bracket"]
    out: list[EngagementRequirement] = []
    for n in SITE_COUNT_SWEEP:
        out.append(
            EngagementRequirement(
                site_count=n,
                phosphatase_to_kinase_ratio=phosphatase_to_kinase_ratio(n),
                engagement_low=required_engagement(float(hard), n),
                engagement_high=required_engagement(float(easy), n),
            )
        )
    return tuple(out)


@lru_cache(maxsize=1)
def concentration_requirement_table() -> tuple[dict[str, object], ...]:
    """Free compartment concentration required, by potency and site count."""
    rows: list[dict[str, object]] = []
    potencies = (
        (SHP2_IC50_NM_BRACKET[0], "most potent returned (pChEMBL 8.82)"),
        (SHP2_IC50_NM_BRACKET[1], "the pChEMBL >= 8 cut"),
        (SHP2_IC50_NM_SAMPLE_MEDIAN, "median of a 60-record sample of the pChEMBL >= 6 set"),
    )
    for requirement in site_count_sensitivity():
        for ic50, label in potencies:
            rows.append(
                {
                    "site_count": requirement.site_count,
                    "ic50_nm": ic50,
                    "potency_basis": label,
                    "free_concentration_nm_low": ic50 * requirement.fold_over_ic50_low,
                    "free_concentration_nm_high": ic50 * requirement.fold_over_ic50_high,
                }
            )
    return tuple(rows)


@lru_cache(maxsize=1)
def the_floor_question_is_settled_by_measurement() -> dict[str, object]:
    """Whether a phosphatase-independent floor exists, and what settles it."""
    localisation_only_floor = 3.8
    easy, _hard = decide_relief_axis_equaliser()["max_residual_suppression_bracket"]
    return {
        "hypothetical_floor_if_only_activation_were_driven": localisation_only_floor,
        "required_residual_at_the_easier_end": easy,
        "a_localisation_floor_would_refuse_the_arm": localisation_only_floor > easy,
        "both_components_are_phosphatase_downstream": True,
        "evidence_pmid": "39291933",
        "evidence_phrase": "the accumulation and phosphorylation of nonmuscle myosin IIa",
        "asymptote_is_one_not_the_localisation_component": math.isclose(
            residual_suppression_at_engagement(1.0, ESSENTIAL_TYROSINE_COUNT), 1.0, rel_tol=1e-12
        ),
        "finding": THERE_IS_NO_PHOSPHATASE_INDEPENDENT_FLOOR,
    }


def engagement_depth_monte_carlo(*, n: int = 20000, seed: int = 174) -> dict[str, object]:
    """Sample potency log-uniformly and the site count uniformly, against the depth requirement."""
    if n <= 0:
        raise ValueError("a sample count is positive")
    decision = decide_relief_axis_equaliser()
    easy, hard = decision["max_residual_suppression_bracket"]
    rng = random.Random(seed)
    lo_ic50, hi_ic50 = SHP2_IC50_NM_BRACKET
    reachable_at_100nm = 0
    reachable_at_1um = 0
    concentrations: list[float] = []
    for _ in range(n):
        ic50 = math.exp(rng.uniform(math.log(lo_ic50), math.log(hi_ic50)))
        sites = rng.choice(SITE_COUNT_SWEEP)
        target = math.exp(rng.uniform(math.log(float(hard)), math.log(float(easy))))
        theta = required_engagement(target, sites)
        needed = ic50 * theta / (1.0 - theta)
        concentrations.append(needed)
        if needed <= 100.0:
            reachable_at_100nm += 1
        if needed <= 1000.0:
            reachable_at_1um += 1
    concentrations.sort()
    return {
        "n_samples": n,
        "median_free_concentration_nm": concentrations[n // 2],
        "min_free_concentration_nm": concentrations[0],
        "max_free_concentration_nm": concentrations[-1],
        "fraction_met_below_100_nm": reachable_at_100nm / n,
        "fraction_met_below_1_micromolar": reachable_at_1um / n,
    }


@lru_cache(maxsize=1)
def decide_engagement_depth() -> dict[str, object]:
    """Decide what the engagement model establishes, and read the route verdict."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    two_site = next(r for r in site_count_sensitivity() if r.site_count == ESSENTIAL_TYROSINE_COUNT)
    monte_carlo = engagement_depth_monte_carlo()
    return {
        "no_phosphatase_independent_floor": the_floor_question_is_settled_by_measurement()[
            "both_components_are_phosphatase_downstream"
        ],
        "site_count_from_mutagenesis": ESSENTIAL_TYROSINE_COUNT,
        "two_site_engagement_requirement": (two_site.engagement_low, two_site.engagement_high),
        "two_site_fold_over_ic50": (
            two_site.fold_over_ic50_low,
            two_site.fold_over_ic50_high,
        ),
        "free_concentration_nm_at_best_in_class": (
            SHP2_IC50_NM_BRACKET[0] * two_site.fold_over_ic50_low,
            SHP2_IC50_NM_BRACKET[0] * two_site.fold_over_ic50_high,
        ),
        "chembl_potent_records": CHEMBL_POTENT_RECORD_COUNT,
        "median_required_free_concentration_nm": monte_carlo["median_free_concentration_nm"],
        "fraction_met_below_100_nm": monte_carlo["fraction_met_below_100_nm"],
        "canine_free_concentration_established": False,
        "arm_closes": False,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "The arm's ask moved from a fraction of a log-range of relief, which no experiment "
            "reports, to a free compartment concentration in nanomolar, which brain-penetration work "
            "does report. Two measured facts set the model and neither is assumed: both suppression "
            "components are phosphatase-downstream, so there is no capacity floor at 3.8; and MYH9 "
            "has two essential tyrosines, so the curve is a two-site product. The route does not "
            "move, because no canine CNS free concentration is established for any SHP2 inhibitor."
        ),
    }


def engagement_depth_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    decision = decide_engagement_depth()
    lo, hi = decision["two_site_engagement_requirement"]
    c_lo, c_hi = decision["free_concentration_nm_at_best_in_class"]
    return Claim(
        name="the relief depth is a target-engagement requirement of 87 to 92 per cent",
        statement=(
            "Report 171's relief-depth requirement converts to a fractional SHP2 engagement of "
            f"{lo:.4f}-{hi:.4f} on a two-site model, i.e. {decision['two_site_fold_over_ic50'][0]:.2f} "
            f"to {decision['two_site_fold_over_ic50'][1]:.2f} times IC50, which at the most potent "
            f"ChEMBL record for CHEMBL3864 is {c_lo:.1f}-{c_hi:.1f} nM of free compartment "
            "concentration. The phosphatase-to-kinase ratio is fixed by the measured 12.16-fold "
            "total and is not a free parameter. Two measured facts set the model: SHP-1/SHP-2 "
            "stimulation inhibits both the accumulation and the phosphorylation of NMM IIA "
            "(PMID 39291933), so no capacity floor sits at the 3.8-fold localisation component; and "
            "two MYH9 tyrosines are essential (PMID 41217108), so the dose-response is a two-site "
            "product. Nothing closes: no canine CNS free concentration is established for any SHP2 "
            "inhibitor, and the potency data are human transfer input, not canine values."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            transfer_direction="human SHP2 inhibitor potency and human/mouse brake mechanism to dog",
            transferred_value=SHP2_IC50_NM_BRACKET[0],
            transferred_from="ChEMBL CHEMBL3864, most potent IC50 record returned (1.5 nM)",
            source=(
                "ChEMBL target CHEMBL3864 (human PTPN11): 2064 IC50 records at pChEMBL >= 6 and 454 "
                "at pChEMBL >= 8; PMID 39291933 for both-component phosphatase dependence; "
                "PMID 41217108 for the two essential tyrosines; report 166 for the 12.16-fold total; "
                "report 171 for the depth bracket"
            ),
            note=(
                "The site count sets the whole curve and rests on one mutagenesis study, so it is "
                "swept over 1 to 3 rather than assumed. Free compartment concentration is what the "
                "model REQUIRES, not what any compound achieves in a dog. Load-bearing for the "
                "re-expression of the ask and for no closure."
            ),
            scope="population",
            stipulated_inputs=(
                "that surviving phosphatase activity scales as one minus fractional engagement",
                "that site phospho fractions combine multiplicatively into the engulfment rate",
                "that inhibitor binding follows a one-to-one isotherm at the allosteric site",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-174", "relief", "engagement", "pharmacology"),
    )


def what_the_engagement_model_does_not_show() -> tuple[str, ...]:
    """The limits of this conversion, stated before anyone reads a concentration as achievable."""
    return (
        (
            "It does not show any compound reaches the concentration. The table reports what the "
            "model REQUIRES in free compartment concentration; no canine CNS free concentration is "
            "established here for any SHP2 inhibitor, and that is now the binding question."
        ),
        (
            "It does not use canine potency data. ChEMBL CHEMBL3864 is human PTPN11, so every "
            "potency here is TRANSFERRED input under the orthology discipline, never a canine value."
        ),
        (
            "It does not establish the site count. Two essential tyrosines come from one virology "
            "mutagenesis study, and the site count sets the entire curve -- the single-site reading "
            "needs 93.3%-96.0% engagement instead of 87.1%-91.8%, roughly doubling the "
            "concentration. That is why it is swept."
        ),
        (
            "It does not measure the phosphatase-to-kinase ratio. The ratio is DERIVED by forcing "
            "the model through the measured 12.16-fold total, which makes it consistent with that "
            "measurement and not independently observed."
        ),
        (
            "It assumes a one-to-one binding isotherm and steady state. A cooperative allosteric "
            "inhibitor, or engagement that has not equilibrated, would move the engagement-to-"
            "concentration step without touching the engagement requirement itself."
        ),
        (
            "It says nothing about selectivity or tolerability at these concentrations, which a "
            "phosphatase with the signalling breadth of SHP2 makes a real question."
        ),
        (
            "It closes nothing. L6 stays PARTIAL and the programme NOT DURABLE, read from "
            "program_closure_summary rather than asserted here."
        ),
    )
