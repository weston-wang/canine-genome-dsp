"""Report 166: sigma is derived from engulfment stage structure, and the derivation refuses.

Report 165 closed by naming an assay: "one assay would settle sigma", the fraction of a trained
phagocyte's enhancement that survives a change of opsonin axis. Naming an assay is the move the
programme's standing directive forbids -- a finite mechanism should be simulated, not deferred. This
report simulates it, and the simulation does not return the answer report 165 hoped for.

The mechanism that fixes sigma
------------------------------
Engulfment is not one step. Tsai and Discher (PMID 18332220, J Cell Biol 180:989-1003, 2008) resolve
it into two, in human phagocytes against IgG-opsonised targets -- which is *exactly* the axis this
chain requires, not a transfer from a microbial one:

* a **basal stage**: actin-driven pseudopod extension, which the authors show "is independent of
  myosin" and which proceeds at a low but nonzero rate (~0.2-0.3 RBC per phagocyte);
* an **execution stage**: non-muscle myosin IIA contractility, which multiplies that basal rate.

CD47 acts on the second stage only. With CD47 functional, SIRPalpha is enriched fivefold at the
synapse, synaptic phosphotyrosine falls 3.2-fold, synaptic NMM IIA falls 3.8-fold and phospho-paxillin
falls 3.0-fold -- while **F-actin is statistically unchanged**. Receptor-proximal signalling is barely
touched: FcgammaR phosphorylation changes 1.1-fold and Cbl 1.5-fold. The brake is distal.

That structure determines sigma without any new assay. If a trained phagocyte's enhancement acts on
one stage, then on axis *a* the measured fold enhancement is

    f_a  =  1 + epsilon * s_a

where ``s_a`` is that stage's share of axis *a*'s engulfment rate. Report 165's transfer fraction is
``sigma = (f_required - 1) / (f_measured - 1)``, so

    **sigma  =  s_required / s_measured**

-- a ratio of stage shares, not a free parameter on (0, 1]. The shares are measurable, and one of
them is measured here.

Why the derivation refuses
--------------------------
The share depends on whether the CD47 brake is off. Three readings of the paper's numbers were
computed; the blebbistatin equivalence selects between them. CD47 and blebbistatin "block synaptic
localization of NMM IIA and phagocytosis to the same extent", and blebbistatin inhibits myosin
*ATPase activity* (K_i ~5 uM, matching K_i-ATPase) rather than localisation -- so CD47's functional
output is equivalent to near-complete inhibition of synaptic myosin *activity*, not merely a 3.8-fold
dilution of its abundance. The paper states the conclusion directly: the linear fit's "nonzero
intercept at 'zero' myosin activity ... is nearly the same as the low rate for 'actin only'
engulfment of human RBCs". **CD47-intact is the zero-effective-myosin state.**

The index compartment has no relief arm. ``l6_brake_not_signal`` prices CD47-axis CNS access at
0.002. Report 133's phagocytic bracket is an *antibody-directed* clearance rate measured with the
brake intact (PMID 29153611). So the myosin share available to a trained enhancement in this
compartment is small -- 0.0896 to 0.1792 on the governing reading -- against a requirement of 0.6144
to 0.8308 at the governing stratum. The arm misses by three- to sevenfold. It meets only the
permissive (MGMT-deficient) stratum's two fastest induction half-times, and only at the favourable
end of the bracket.

The honest residue is a sign, not a number
------------------------------------------
There is a second branch, and it points the other way. If the trained enhancement acts on the
**basal** actin stage rather than the myosin stage, then sigma is a ratio of *basal* shares, and the
basal share is large exactly where the myosin share is small -- so the same CD47 brake that refuses
the myosin branch would *license* the basal branch. The two branches give opposite answers from the
same measurements, and nothing retrieved here attributes trained enhancement to a stage: PMID
34740960's sustained glycolytic and oxidative enhancement feeds both actin polymerisation and the
myosin ATPase, so metabolism does not discriminate. This report therefore reports a **bimodal
sigma** and names the single discriminating quantity, rather than averaging the branches into a
number that no measurement supports.

Relation to the rest of the chain
---------------------------------
* Report 165 swept sigma log-uniformly on (0.1, 1.0). **Its floor sat above the governing branch**,
  so the sweep could not see it: the myosin branch at this compartment's brake state is 0.0896-0.1792.
  Its ceiling of 1.0 is also wrong in principle, because sigma is a ratio of shares rather than a
  fraction and exceeds 1 whenever the trained axis uses the motor more than this compartment does,
  though it stays below 1 under the conservative assumption used here. Report 165's
  PARAMETER_SENSITIVE verdict is not withdrawn; its range is now known to be the wrong range.
* The execution stage is **not saturated** at the operating point: +50% NMM IIA gave ~50% more
  phagocytosis, on a line of R^2 = 0.99 spanning knockdown through overexpression. The
  sub-additivity worry that a shared stage would cap the CD47 and priming arms is therefore refused
  by measurement, within +/-50% of wild-type motor abundance. That is a point *for* the arm, and it
  does not rescue it, because the brake removes the substrate the headroom would act on.
* Report 126's corollary stands untouched: this is not a delivery problem that a better-penetrating
  opsonin solves. The missing mechanism is relief of a signalling brake inside the compartment.

Credit and scope
----------------
All engulfment-stage numbers are from PMID 18332220 (human phagocytes, human and sheep RBCs,
IgG-opsonised, and CD47-coated microbeads). They are **transferred** to canine resident microglia:
the paper itself notes that species differ in SIRPalpha interaction strength, with human RBCs showing
the strongest interaction with human SIRPalpha of the species tested, so a canine pair may sit
elsewhere on that scale. Nothing here is a canine measurement, and the transfer direction is recorded
on every claim. Nothing here is a clinical recommendation.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_opsonin_axis_transfer import (
    SHARED_MACHINERY_SWEEP,
    shared_fraction_grid,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BASAL_ENGULFMENT_RBC_PER_PHAGOCYTE_BRACKET",
    "BLEBBISTATIN_EQUIVALENCE_SELECTS_THE_ACTIVITY_READING",
    "BLEBBISTATIN_KI_MICROMOLAR",
    "CD47_BLOCKADE_FOLD_BRACKET",
    "CD47_INHIBITION_KI_PER_SQUARE_MICRON",
    "MEASURED_AXIS_STAGE_SHARE_SWEEP",
    "MYOSIN_LINEAR_FIT_R_SQUARED",
    "MYOSIN_OVEREXPRESSION_FACTOR",
    "RECEPTOR_PROXIMAL_PHOSPHO_CHANGE_BRACKET",
    "SIGMA_IS_A_RATIO_OF_STAGE_SHARES",
    "SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION",
    "SYNAPTIC_PHOSPHOTYROSINE_SUPPRESSION",
    "THE_BRAKE_IS_DISTAL_NOT_PROXIMAL",
    "THE_COMPARTMENT_HAS_NO_RELIEF_ARM",
    "THE_STAGE_ATTRIBUTION_FLIPS_THE_SIGN",
    "StageShares",
    "SuppressionReading",
    "SynapticMeasurement",
    "decide_engulfment_stage_model",
    "derived_sigma",
    "distal_brake_audit",
    "engulfment_stage_claim",
    "engulfment_stage_monte_carlo",
    "execution_headroom_is_measured",
    "governing_myosin_share_bracket",
    "relieved_myosin_share_bracket",
    "report_165_swept_the_wrong_range",
    "requirement_comparison",
    "sigma_branch_comparison",
    "stage_shares",
    "suppression_readings",
    "sweep_measured_axis_stage_share",
    "synaptic_measurements",
    "the_compartment_has_no_relief_arm",
    "what_the_engulfment_stage_model_does_not_show",
]


#: Fold increase in engulfment of IgG-opsonised human RBCs when CD47 is blocked (PMID 18332220).
CD47_BLOCKADE_FOLD_BRACKET: tuple[float, float] = (2.0, 3.0)

#: The "actin only" engulfment rate, RBC per phagocyte: the linear fit's zero-myosin intercept.
BASAL_ENGULFMENT_RBC_PER_PHAGOCYTE_BRACKET: tuple[float, float] = (0.2, 0.3)

#: Fold reduction in synaptic NMM IIA when the target presents functional CD47 (PMID 18332220).
SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION: float = 3.8

#: Fold reduction in synaptic phosphotyrosine under the same condition (PMID 18332220).
SYNAPTIC_PHOSPHOTYROSINE_SUPPRESSION: float = 3.2

#: Fold changes in receptor-proximal phospho-signalling: FcgammaR 1.1, Cbl 1.5 (PMID 18332220).
RECEPTOR_PROXIMAL_PHOSPHO_CHANGE_BRACKET: tuple[float, float] = (1.1, 1.5)

#: Extra NMM IIA from GFP-NMM IIA transfection, as a multiple of wild type (PMID 18332220).
MYOSIN_OVEREXPRESSION_FACTOR: float = 1.5

#: Goodness of fit of phagocytosis against myosin level across knockdown and overexpression.
MYOSIN_LINEAR_FIT_R_SQUARED: float = 0.99

#: Blebbistatin K_i for inhibition of phagocytosis, matching its K_i-ATPase (PMID 18332220).
BLEBBISTATIN_KI_MICROMOLAR: float = 5.0

#: CD47 surface density at which inhibition is half-maximal, molecules per square micron.
CD47_INHIBITION_KI_PER_SQUARE_MICRON: float = 20.0

#: Sweep range for the trained (microbial) axis's share of its rate in the enhanced stage.
MEASURED_AXIS_STAGE_SHARE_SWEEP: tuple[float, float] = (0.05, 1.0)


THE_BRAKE_IS_DISTAL_NOT_PROXIMAL: str = (
    "CD47 does not act where the axes differ. With functional CD47 the synapse loses 3.8-fold of its "
    "NMM IIA, 3.2-fold of its phosphotyrosine and 3.0-fold of its phospho-paxillin, while F-actin is "
    "statistically unchanged -- and receptor-proximal phosphorylation moves only 1.1-fold at "
    "FcgammaR and 1.5-fold at Cbl. A brake that spares the receptor and stops the motor is a brake "
    "on execution. This is what makes a stage decomposition the right model of sigma: the axes "
    "differ in recognition, and the quantity that varies is downstream of recognition."
)

BLEBBISTATIN_EQUIVALENCE_SELECTS_THE_ACTIVITY_READING: str = (
    "Three readings of the suppression are arithmetically available: CD47-intact as the "
    "zero-myosin intercept, as a 3.8-fold dilution of myosin abundance, or as the product of the "
    "abundance and phospho-activation suppressions. The blebbistatin equivalence decides between "
    "them. CD47 and blebbistatin block synaptic NMM IIA localisation and phagocytosis to the same "
    "extent, and blebbistatin acts on the myosin ATPase (K_i ~5 uM, matching K_i-ATPase) rather "
    "than on localisation. CD47's functional output is therefore equivalent to inhibition of myosin "
    "*activity*, and the paper states the consequence directly: the zero-myosin intercept is nearly "
    "the actin-only rate for CD47-intact human RBCs. The abundance-only reading is refused."
)

SIGMA_IS_A_RATIO_OF_STAGE_SHARES: str = (
    "If a trained phagocyte's enhancement multiplies one stage's contribution by (1 + epsilon), the "
    "fold enhancement measured on axis a is f_a = 1 + epsilon * s_a, where s_a is that stage's share "
    "of axis a's engulfment rate. Report 165 defines sigma = (f_required - 1)/(f_measured - 1), so "
    "sigma = s_required / s_measured exactly, with epsilon cancelling. Sigma is therefore not a free "
    "transfer coefficient to be swept: it is a ratio of two shares, one of which is measured on the "
    "required axis in PMID 18332220."
)

THE_STAGE_ATTRIBUTION_FLIPS_THE_SIGN: str = (
    "The derivation is bimodal, and the two branches disagree in direction. On the myosin branch "
    "sigma = m_required/m_measured, and the CD47 brake makes m_required small, so sigma is small. On "
    "the basal branch sigma = (1 - m_required)/(1 - m_measured), and the same brake makes the basal "
    "share large, so sigma is large. One brake, two opposite conclusions, decided entirely by which "
    "stage trained immunity enhances. Nothing retrieved here attributes it: the sustained glycolytic "
    "and oxidative enhancement of PMID 34740960 supplies ATP to actin polymerisation and to the "
    "myosin ATPase alike. This report reports the bimodality rather than averaging it away."
)

THE_COMPARTMENT_HAS_NO_RELIEF_ARM: str = (
    "The myosin branch's requirement could be met by relieving the brake, but not in this "
    "compartment: l6_brake_not_signal prices CD47-axis CNS access at 0.002, and report 133's "
    "phagocytic bracket is an antibody-directed clearance rate measured with the brake intact. The "
    "missing mechanism is not a better-penetrating opsonin -- report 126's corollary already refuses "
    "a delivery arm -- but relief of a signalling brake inside the compartment, which no arm priced "
    "in this programme supplies."
)


@dataclass(frozen=True)
class SynapticMeasurement:
    """One synaptic quantity and how functional CD47 moves it."""

    quantity: str
    fold_change: float
    direction: str
    is_receptor_proximal: bool
    pmid: str

    def __post_init__(self) -> None:
        if not self.quantity or not self.pmid:
            raise ValueError("a synaptic measurement must name its quantity and its source")
        if self.direction not in {"up", "down", "unchanged"}:
            raise ValueError("direction must be one of up, down, unchanged")
        if self.fold_change < 1.0:
            raise ValueError("fold_change is a magnitude and is at least 1.0")

    @property
    def is_suppressed(self) -> bool:
        """True when functional CD47 reduces this quantity."""
        return self.direction == "down"

    @property
    def supports_a_distal_brake(self) -> bool:
        """True when this measurement is evidence the brake spares recognition.

        A distal quantity supports the model when it moves at least twofold in either direction:
        effector quantities are suppressed, and the brake receptor itself is enriched. A
        receptor-proximal quantity supports it when it barely moves.
        """
        if self.is_receptor_proximal:
            return self.fold_change < 2.0
        return self.fold_change >= 2.0


@dataclass(frozen=True)
class StageShares:
    """The stage decomposition implied by one blockade fold and one suppression factor."""

    cd47_blockade_fold: float
    suppression_factor: float

    def __post_init__(self) -> None:
        if self.cd47_blockade_fold <= 1.0:
            raise ValueError("a blockade fold below 1.0 is not an increase")
        if self.suppression_factor <= self.cd47_blockade_fold:
            raise ValueError(
                "the suppression factor must exceed the blockade fold, or the implied "
                "myosin increment is negative"
            )

    @property
    def myosin_increment_in_basal_units(self) -> float:
        """The myosin-dependent increment at full relief, in units of the basal rate."""
        return (self.cd47_blockade_fold - 1.0) / (
            1.0 - self.cd47_blockade_fold / self.suppression_factor
        )

    @property
    def myosin_share_when_relieved(self) -> float:
        """Myosin-dependent share of the engulfment rate with the brake off."""
        x = self.myosin_increment_in_basal_units
        return x / (1.0 + x)

    @property
    def myosin_share_when_intact(self) -> float:
        """Myosin-dependent share of the engulfment rate with the brake on."""
        x = self.myosin_increment_in_basal_units / self.suppression_factor
        return x / (1.0 + x)

    @property
    def basal_share_when_intact(self) -> float:
        """Actin-driven share of the engulfment rate with the brake on."""
        return 1.0 - self.myosin_share_when_intact


@dataclass(frozen=True)
class SuppressionReading:
    """One arithmetic reading of how far functional CD47 suppresses synaptic myosin."""

    name: str
    suppression_factor: float
    basis: str
    governs: bool
    why: str

    def __post_init__(self) -> None:
        if not self.name or not self.basis or not self.why:
            raise ValueError("a reading must name itself, its basis and its disposition")
        if self.suppression_factor <= 1.0:
            raise ValueError("a suppression factor is greater than 1.0")


def synaptic_measurements() -> tuple[SynapticMeasurement, ...]:
    """The synaptic quantities PMID 18332220 reports under functional CD47."""
    return (
        SynapticMeasurement("SIRPalpha", 5.0, "up", False, "18332220"),
        SynapticMeasurement("synaptic phosphotyrosine", 3.2, "down", False, "18332220"),
        SynapticMeasurement("synaptic NMM IIA", 3.8, "down", False, "18332220"),
        SynapticMeasurement("phospho-paxillin", 3.0, "down", False, "18332220"),
        SynapticMeasurement("synaptic F-actin", 1.0, "unchanged", False, "18332220"),
        SynapticMeasurement("phospho-FcgammaR", 1.1, "down", True, "18332220"),
        SynapticMeasurement("phospho-Cbl", 1.5, "down", True, "18332220"),
    )


@lru_cache(maxsize=1)
def distal_brake_audit() -> dict[str, object]:
    """Check that the brake moves distal quantities far more than proximal ones."""
    rows = synaptic_measurements()
    proximal = tuple(m for m in rows if m.is_receptor_proximal)
    distal = tuple(m for m in rows if not m.is_receptor_proximal and m.is_suppressed)
    largest_proximal = max(m.fold_change for m in proximal)
    smallest_distal = min(m.fold_change for m in distal)
    return {
        "n_measurements": len(rows),
        "largest_proximal_fold_change": largest_proximal,
        "smallest_distal_suppression": smallest_distal,
        "separation": smallest_distal / largest_proximal,
        "actin_is_unchanged": any(
            m.quantity == "synaptic F-actin" and m.direction == "unchanged" for m in rows
        ),
        "every_measurement_supports_a_distal_brake": all(
            m.supports_a_distal_brake for m in rows if m.direction != "unchanged"
        ),
        "finding": THE_BRAKE_IS_DISTAL_NOT_PROXIMAL,
    }


def stage_shares(cd47_blockade_fold: float, suppression_factor: float) -> StageShares:
    """Build the stage decomposition for one blockade fold and suppression factor."""
    return StageShares(cd47_blockade_fold, suppression_factor)


@lru_cache(maxsize=1)
def suppression_readings() -> tuple[SuppressionReading, ...]:
    """The three arithmetic readings of the suppression, and which one governs."""
    product = SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION * SYNAPTIC_PHOSPHOTYROSINE_SUPPRESSION
    return (
        SuppressionReading(
            name="intercept",
            suppression_factor=math.inf,
            basis="the linear fit's zero-myosin intercept is nearly the CD47-intact rate",
            governs=False,
            why=(
                "This is the paper's own statement and it is the most favourable to the brake, but "
                "an infinite suppression cannot be composed with a finite blockade fold, so it is "
                "carried as the limit the product reading approaches, not as the governing value."
            ),
        ),
        SuppressionReading(
            name="localisation only",
            suppression_factor=SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION,
            basis="synaptic NMM IIA abundance falls 3.8-fold",
            governs=False,
            why=(
                "Refused by the blebbistatin equivalence: CD47 and blebbistatin suppress "
                "phagocytosis to the same extent, and blebbistatin acts on ATPase activity rather "
                "than abundance, so abundance alone understates the functional suppression."
            ),
        ),
        SuppressionReading(
            name="localisation and activation",
            suppression_factor=product,
            basis="3.8-fold less synaptic NMM IIA and 3.2-fold less synaptic phosphotyrosine",
            governs=True,
            why=(
                "Governs: it is the only finite reading consistent with the blebbistatin "
                "equivalence, and it approaches the paper's own intercept statement from the "
                "conservative side -- it leaves the brake slightly leakier than the paper says, "
                "which is the direction that favours the arm under test."
            ),
        ),
    )


@lru_cache(maxsize=1)
def governing_myosin_share_bracket() -> tuple[float, float]:
    """Myosin-dependent share of engulfment in this compartment, brake intact."""
    reading = next(r for r in suppression_readings() if r.governs)
    shares = tuple(
        stage_shares(f, reading.suppression_factor).myosin_share_when_intact
        for f in CD47_BLOCKADE_FOLD_BRACKET
    )
    return (min(shares), max(shares))


@lru_cache(maxsize=1)
def relieved_myosin_share_bracket() -> tuple[float, float]:
    """Myosin-dependent share with the brake off: the counterfactual a relief arm would buy."""
    reading = next(r for r in suppression_readings() if r.governs)
    shares = tuple(
        stage_shares(f, reading.suppression_factor).myosin_share_when_relieved
        for f in CD47_BLOCKADE_FOLD_BRACKET
    )
    return (min(shares), max(shares))


def derived_sigma(
    required_axis_share: float,
    measured_axis_share: float,
) -> float:
    """Sigma as the ratio of one stage's share on the required axis to its share on the measured one."""
    if not 0.0 < measured_axis_share <= 1.0:
        raise ValueError("the measured axis's stage share lies in (0, 1]")
    if not 0.0 <= required_axis_share <= 1.0:
        raise ValueError("the required axis's stage share lies in [0, 1]")
    return required_axis_share / measured_axis_share


@lru_cache(maxsize=1)
def execution_headroom_is_measured() -> dict[str, object]:
    """Whether the execution stage is saturated at the operating point."""
    return {
        "myosin_increase_tested": MYOSIN_OVEREXPRESSION_FACTOR,
        "phagocytosis_response": MYOSIN_OVEREXPRESSION_FACTOR,
        "linear_fit_r_squared": MYOSIN_LINEAR_FIT_R_SQUARED,
        "range_spanned": "knockdown to overexpression, about 0.5x to 1.5x wild-type NMM IIA",
        "stage_is_saturated": False,
        "what_this_refuses": (
            "The worry that CD47 blockade and a trained priming term, acting on the same execution "
            "stage, must be sub-additive. Within +/-50% of wild-type motor abundance the response is "
            "linear with R^2 = 0.99, so a further increase in execution capacity is not wasted. "
            "This is a point for the arm."
        ),
        "why_it_does_not_rescue_the_arm": (
            "Headroom in the motor is useless where the brake keeps the motor off. The measured "
            "linearity says an increase in execution capacity would be converted efficiently; the "
            "brake says there is almost no myosin-dependent rate in this compartment to increase."
        ),
    }


@lru_cache(maxsize=1)
def the_compartment_has_no_relief_arm() -> dict[str, object]:
    """Read the CD47-axis CNS access this programme has already priced."""
    access = cd47_arm_cns_access()
    relieved = relieved_myosin_share_bracket()
    intact = governing_myosin_share_bracket()
    return {
        "cd47_arm_cns_access": access,
        "myosin_share_with_the_brake_intact": intact,
        "myosin_share_the_relief_would_buy": relieved,
        "fold_the_relief_would_buy": tuple(r / i for r, i in zip(relieved, intact, strict=True)),
        "access_is_negligible": access < 0.01,
        "report_133_bracket_was_measured_with_the_brake_intact": True,
        "finding": THE_COMPARTMENT_HAS_NO_RELIEF_ARM,
    }


@lru_cache(maxsize=1)
def sigma_branch_comparison() -> dict[str, object]:
    """Sigma on both stage-attribution branches, at the worst and best measured-axis share."""
    intact_lo, intact_hi = governing_myosin_share_bracket()
    worst_case_measured = 1.0
    branches = {
        "myosin": {
            "sigma_low": derived_sigma(intact_lo, worst_case_measured),
            "sigma_high": derived_sigma(intact_hi, worst_case_measured),
            "mechanism": "trained enhancement raises myosin-dependent contractile engulfment",
            "the_brake": "suppresses it",
        },
        "basal": {
            "sigma_low": derived_sigma(1.0 - intact_hi, worst_case_measured),
            "sigma_high": derived_sigma(1.0 - intact_lo, worst_case_measured),
            "mechanism": "trained enhancement raises basal actin-driven pseudopod engulfment",
            "the_brake": "does not touch it, and so leaves it as the dominant share",
        },
    }
    return {
        "branches": branches,
        "measured_axis_share_assumed": worst_case_measured,
        "the_branches_disagree_in_direction": (
            branches["myosin"]["sigma_high"] < branches["basal"]["sigma_low"]
        ),
        "span": (
            branches["myosin"]["sigma_low"],
            branches["basal"]["sigma_high"],
        ),
        "discriminating_quantity": (
            "which engulfment stage a trained phagocyte's enhancement acts on, measured as the "
            "ratio of its fold enhancement against a myosin-dependent target to its fold "
            "enhancement against a myosin-independent one, in the same cells"
        ),
        "finding": THE_STAGE_ATTRIBUTION_FLIPS_THE_SIGN,
    }


@lru_cache(maxsize=1)
def requirement_comparison() -> tuple[dict[str, object], ...]:
    """Compare the derived sigma on each branch against report 165's requirement grid."""
    comparison = sigma_branch_comparison()
    branches = comparison["branches"]
    rows: list[dict[str, object]] = []
    for row in shared_fraction_grid():
        need = row.required_shared_fraction
        rows.append(
            {
                "stratum": row.stratum,
                "reference_induction_half_time_days": row.reference_induction_half_time_days,
                "required_shared_fraction": need,
                "myosin_branch_meets_at_best": branches["myosin"]["sigma_high"] >= need,
                "basal_branch_meets_at_worst": branches["basal"]["sigma_low"] >= need,
                "requirement_is_reachable": need <= 1.0,
            }
        )
    return tuple(rows)


@lru_cache(maxsize=1)
def report_165_swept_the_wrong_range() -> dict[str, object]:
    """Compare report 165's sigma sweep range against the range the mechanism allows."""
    comparison = sigma_branch_comparison()
    lo, hi = comparison["span"]
    swept_lo, swept_hi = SHARED_MACHINERY_SWEEP
    _, intact_hi = governing_myosin_share_bracket()
    # The basal branch exceeds 1.0 as soon as the trained axis is itself myosin-dependent: with the
    # measured axis's basal share equal to this compartment's, sigma_basal is exactly 1.0, and it
    # rises above 1.0 for any measured axis that leans harder on the motor than this one does.
    basal_at_a_myosin_dependent_measured_axis = derived_sigma(
        1.0 - intact_hi, 1.0 - relieved_myosin_share_bracket()[1]
    )
    return {
        "report_165_swept": SHARED_MACHINERY_SWEEP,
        "mechanism_allows_at_the_conservative_measured_axis": (lo, hi),
        "floor_is_below_the_swept_floor": lo < swept_lo,
        "ceiling_is_above_the_swept_ceiling_at_the_conservative_assumption": hi > swept_hi,
        "basal_branch_at_a_myosin_dependent_measured_axis": (
            basal_at_a_myosin_dependent_measured_axis
        ),
        "ceiling_is_exceeded_once_the_measured_axis_uses_the_motor": (
            basal_at_a_myosin_dependent_measured_axis > swept_hi
        ),
        "what_this_does_to_report_165": (
            "Report 165's PARAMETER_SENSITIVE verdict is not withdrawn -- the sweep was honestly "
            "reported over the range it declared. What changes is that the range is now known to be "
            "the wrong one. Its floor of 0.1 sits above the myosin branch's value in this "
            "compartment, so the sweep could not see the governing branch at all. Its ceiling of "
            "1.0 is not exceeded while the trained axis is assumed purely basal, but sigma is a "
            "ratio of shares and exceeds 1.0 as soon as the trained axis uses the motor more than "
            "this compartment does. Sweeping a transfer *fraction* on (0, 1] presumes transfer "
            "cannot amplify, and a ratio of shares can."
        ),
    }


def sweep_measured_axis_stage_share(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the trained axis's stage share, on the governing (myosin) branch."""
    intact_lo, _ = governing_myosin_share_bracket()
    need = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )

    def closes(measured_axis_share: float) -> bool:
        return derived_sigma(intact_lo, measured_axis_share) >= need

    return sweep(
        "measured axis stage share",
        MEASURED_AXIS_STAGE_SHARE_SWEEP[0],
        MEASURED_AXIS_STAGE_SHARE_SWEEP[1],
        closes,
        n=n,
        seed=seed,
    )


def engulfment_stage_monte_carlo(
    *,
    n: int = 20000,
    seed: int = 166,
) -> dict[str, object]:
    """Monte Carlo over the blockade fold, the measured axis's share, and the stage attribution."""
    rng = random.Random(seed)
    reading = next(r for r in suppression_readings() if r.governs)
    governing_need = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )
    permissive_need = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-deficient"
    )
    lo_f, hi_f = CD47_BLOCKADE_FOLD_BRACKET
    lo_s, hi_s = MEASURED_AXIS_STAGE_SHARE_SWEEP

    governing_hits = 0
    permissive_hits = 0
    myosin_hits = 0
    myosin_draws = 0
    sigmas: list[float] = []
    for _ in range(n):
        fold = math.exp(rng.uniform(math.log(lo_f), math.log(hi_f)))
        measured = math.exp(rng.uniform(math.log(lo_s), math.log(hi_s)))
        shares = stage_shares(fold, reading.suppression_factor)
        on_myosin = rng.random() < 0.5
        if on_myosin:
            required = shares.myosin_share_when_intact
            myosin_draws += 1
        else:
            required = shares.basal_share_when_intact
        sigma = derived_sigma(required, measured)
        sigmas.append(sigma)
        if sigma >= governing_need:
            governing_hits += 1
            if on_myosin:
                myosin_hits += 1
        if sigma >= permissive_need:
            permissive_hits += 1

    sigmas.sort()
    return {
        "n_samples": n,
        "governing_requirement": governing_need,
        "permissive_requirement": permissive_need,
        "governing_fraction_meeting": governing_hits / n,
        "permissive_fraction_meeting": permissive_hits / n,
        "myosin_branch_fraction_meeting": myosin_hits / max(myosin_draws, 1),
        "median_sigma": sigmas[n // 2],
        "min_sigma": sigmas[0],
        "max_sigma": sigmas[-1],
        "the_prior_can_refuse": sigmas[0] < governing_need,
        "the_prior_dominates_the_answer": (
            "The stage attribution is drawn as a coin flip because no measurement attributes it, and "
            "it is the single largest determinant of the result -- so this fraction is a statement "
            "about that coin, not about the biology. The governing output of this report is the "
            "deterministic bracket in governing_myosin_share_bracket, which needs no prior. This "
            "Monte Carlo is reported to show the spread, and because its floor sits below the "
            "requirement it is not the kind of sweep report 150 forbids, but it must not be read as "
            "a probability of closure."
        ),
    }


@lru_cache(maxsize=1)
def decide_engulfment_stage_model() -> dict[str, object]:
    """Decide what the stage model does to L6's residue."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    comparison = sigma_branch_comparison()
    intact = governing_myosin_share_bracket()
    governing_need = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )
    permissive = tuple(
        row
        for row in requirement_comparison()
        if row["stratum"] == "MGMT-deficient" and row["myosin_branch_meets_at_best"]
    )
    return {
        "sigma_is_derived_not_swept": True,
        "myosin_share_with_the_brake_intact": intact,
        "governing_requirement": governing_need,
        "shortfall_fold_at_the_governing_stratum": (
            governing_need / intact[1],
            governing_need / intact[0],
        ),
        "myosin_branch_verdict": "REFUSES THE GOVERNING STRATUM",
        "basal_branch_verdict": "WOULD MEET IT, AND IS UNATTRIBUTED",
        "permissive_strata_met_on_the_myosin_branch": len(permissive),
        "the_branches_disagree_in_direction": comparison["the_branches_disagree_in_direction"],
        "execution_headroom_exists": not execution_headroom_is_measured()["stage_is_saturated"],
        "relief_arm_access": the_compartment_has_no_relief_arm()["cd47_arm_cns_access"],
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "Sigma stopped being a free parameter. Report 165 swept it over (0.1, 1.0) and reported "
            "PARAMETER_SENSITIVE; this report derives it as a ratio of engulfment-stage shares, "
            "measures one of those shares on the required axis, and finds the governing branch short "
            "of the governing stratum by three- to sevenfold. That is a narrowing and a refusal, not "
            "a closure, and it replaces an assay with a mechanism."
        ),
    }


def engulfment_stage_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    lo, hi = governing_myosin_share_bracket()
    return Claim(
        name="engulfment stage structure bounds the opsonin-axis transfer fraction",
        statement=(
            "Engulfment resolves into a basal actin-driven stage and a myosin-IIA execution stage, "
            "and CD47 brakes only the second (PMID 18332220: synaptic NMM IIA down 3.8-fold, "
            "phosphotyrosine down 3.2-fold, F-actin unchanged, receptor-proximal phosphorylation "
            "moved 1.1-1.5-fold). Report 165's transfer fraction sigma is therefore a ratio of stage "
            f"shares, and on the governing reading the myosin share available in this compartment is "
            f"{lo:.4f}-{hi:.4f} with the brake intact, against a governing-stratum requirement of "
            "0.6144-0.8308. The myosin branch refuses the governing stratum; the basal branch would "
            "meet it but no retrieved measurement attributes trained enhancement to a stage. "
            "Reported as a bimodal derivation with a named discriminating quantity."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 18332220 (Tsai and Discher, J Cell Biol 180:989-1003, 2008), with the "
                "requirement grid from l6_opsonin_axis_transfer and CD47-axis CNS access from "
                "l6_brake_not_signal"
            ),
            note=(
                "The stage decomposition, the blockade fold bracket, the suppression factors, the "
                "linearity of phagocytosis in myosin and the blebbistatin equivalence are all from "
                "one human-cell study. Sigma is derived from them, not measured. The stage "
                "attribution of trained enhancement is unmeasured and flips the conclusion's sign, "
                "so this claim is load-bearing for the refusal and not for any closure."
            ),
            transfer_direction="human phagocytes to canine resident microglia",
            scope="population",
            transferred_value=hi,
            transferred_from=(
                "human THP-1 phagocytes and peripheral blood monocytes against IgG-opsonised "
                "human and sheep RBCs and CD47-coated microbeads"
            ),
            stipulated_inputs=(
                "that a trained phagocyte's enhancement multiplies a single stage's contribution",
                "that the canine SIRPalpha-CD47 pair suppresses synaptic myosin as the human pair does",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-166", "engulfment", "cd47", "trained-immunity"),
    )


def what_the_engulfment_stage_model_does_not_show() -> tuple[str, ...]:
    """The limits of this model, stated before anyone reads a number out of it."""
    return (
        (
            "It does not attribute trained enhancement to a stage. That single binary is the "
            "largest term in the result and it flips the sign: the myosin branch refuses the "
            "governing stratum and the basal branch would meet it. Every number here is reported "
            "per branch for that reason, and the Monte Carlo's coin flip over branches is a "
            "statement about the coin."
        ),
        (
            "It transfers every engulfment number from human cells. PMID 18332220 itself reports "
            "that species differ in SIRPalpha interaction strength, with human RBCs binding human "
            "SIRPalpha most strongly of the species tested, so the canine microglia-lymphoma pair "
            "may brake harder or more weakly than the bracket here assumes."
        ),
        (
            "It assumes the two stages compose additively -- a basal rate plus a myosin-dependent "
            "increment. The linear fit of R^2 = 0.99 supports that over the range tested, but the "
            "fit is against myosin abundance in one cell line against one target, and additivity "
            "outside that range is an extrapolation."
        ),
        (
            "It treats the blockade fold and the suppression factor as independent when they are "
            "measured in the same system and are arithmetically linked through the intercept. The "
            "product reading was chosen because the blebbistatin equivalence selects it, not "
            "because the two factors were independently established."
        ),
        (
            "It does not price a brake-relief arm that reaches the compartment. It establishes that "
            "the programme has none -- CD47-axis CNS access is 0.002 -- and that relief would buy a "
            "sixfold-to-fourfold larger myosin share, but a SIRPalpha-axis or SHP-phosphatase agent "
            "with compartment access is not enumerated, dosed or priced anywhere in this package."
        ),
        (
            "It does not revisit report 133's bracket. That bracket is taken as the measured "
            "antibody-directed clearance rate with the brake intact, which is what makes the "
            "brake-intact share the right one to use; if any part of that measurement was made "
            "under conditions that relieved the brake, the share here is too small."
        ),
        (
            "It does not close anything. The route verdict is read from program_closure_summary, "
            "which still reports L6 as PARTIAL and the programme as NOT DURABLE. The contribution "
            "is that sigma is now derived rather than assayed, and that the derivation refuses on "
            "its governing branch."
        ),
    )
