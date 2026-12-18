"""CSF clearance identity for lymphoma L6: what an intrathecal dose is actually worth.

Report 117. Reports 115 and 116 both swept the *compartment access* of a directly injected
alkylator as though it were a free parameter, report 116 going so far as to floor it at
``NITROSOUREA_ACCESS`` by a delivery argument. Access is not free. It is the ratio of achieved
CSF drug exposure to the exposure that priced the systemic rate, and that ratio is derivable
from compartment pharmacokinetics. Sweeping a derivable quantity is the sixth instance of the
defect class recorded in report 114, and this time it was in the module that recorded the fifth.

**The identity.** Let ``Vf`` be the rate of CSF formation (equivalently, bulk-flow clearance out
of the CSF) and ``PS`` the permeability-surface product of the blood-CSF barrier. Holding plasma
at a constant concentration, the compartment reaches
``C_csf / C_plasma = PS / (PS + Vf) = R``, which is the drug's CSF:plasma ratio. Inverting,
``PS = Vf * R / (1 - R)``. A bolus injected into the CSF leaves by both routes, so its clearance
is ``PS + Vf = Vf / (1 - R)`` and its exposure is

    AUC_intrathecal = Dose * (1 - R) / Vf

The barrier term cancels: no permeability and no CSF *volume* are needed, only the measured
formation rate and the drug's own CSF:plasma ratio. Both identities are verified against direct
integration in the test suite.

**The consequence, which is not the intuitive one.** The worth of the intrathecal route scales
with ``1 - R``. An agent that crosses the barrier freely has no separate CSF compartment to
inject into: at ``R`` near 1 the route confers no advantage at all, because the same exposure
arrives from a systemic dose. Intrathecal administration pays off for agents that are *excluded*
from the CSF, not for agents that penetrate it.

**What that does to reports 115 and 116.** According to PubMed, PMID 2491958 measured thiotepa
and its active metabolite tepa in the CSF and plasma of 19 children and found CSF:plasma AUC
ratios of 1.01 and 0.95 -- "lumbar and ventricular concentrations which were nearly identical to
simultaneous plasma concentrations". Reports 115 and 116 chose thiotepa *because* it is one of
the few agents in routine intrathecal use, and granted its intrathecal arm a compartment access
of 1.0. Its own pharmacokinetics refute that arm: at ``R`` of about 1 there is nothing for an
injection to add. Report 115's access grant and report 116's delivery floor were well-posed
questions about the wrong route for this agent.

**The replacement needs no grant.** The same measurement that refutes the injection supplies the
systemic arm for free. At CSF:plasma parity a *systemically* dosed thiotepa delivers its full
plasma exposure to the compartment, so its access factor is measured at about 1.0 rather than
assumed -- against ``NITROSOUREA_ACCESS = 0.600`` for the lomustine the repository priced. The
intrathecal procedure, its 1-in-112 complication rate, report 110's schedule question and report
112's radiotherapy-confounded clearance bracket all become irrelevant to this arm.

**Why the route still does not close.** The deciding parameter changes meaning rather than
disappearing. It is no longer "does an injection deliver" but "is thiotepa at least 81.8% as
potent, systemically, as the lomustine this repository priced" -- a potency transfer between two
named alkylators, with no canine measurement either way. That is a better-posed question than
report 116's and it is still open.

Limitations: ``Vf`` is measured in anaesthetised dogs and anaesthetics are known to change it,
which this module does not correct for; the identity treats the CSF as one well-mixed
compartment, which the source itself contradicts in reporting that 58.5% of formation is
extraventricular; the exposure-to-rate step is linear by the repository's own ``access``
convention and is not re-derived here; and the thiotepa ratio is a human measurement carried
across species as a physicochemical partition, not as a kill rate.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_glucocorticoid_access import (
    ARM_TABLE_ASSUMED_ACCESS,
    NITROSOUREA_ACCESS,
    NITROSOUREA_RATE_PER_DAY,
    PREDNISOLONE_RATE_PER_DAY,
)
from canine_onc.escape.l6_intrathecal_arm import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.l6_quadruple_intrathecal import required_non_cycle_specific_per_day
from canine_onc.escape.robustness import RobustnessResult, sweep

_MINUTES_PER_DAY = 1440.0
_ML_PER_L = 1000.0

#: PMID 1119314 (Sato et al.): total CSF formation measured by inulin bulk-flow clearance in
#: dogs of 12-17 kg, pressure-independent across the range studied.
CANINE_CSF_FORMATION_ML_PER_MIN: float = 0.065
CANINE_CSF_FORMATION_COHORT_KG: tuple[float, float] = (12.0, 17.0)

#: PMID 1119314: the fraction of total CSF formation arising outside the ventricles. Recorded
#: because it is the source's own evidence against the well-mixed single compartment this
#: identity assumes.
CANINE_EXTRAVENTRICULAR_FORMATION_FRACTION: float = 0.585

#: PMID 2491958 (Heideman et al.): CSF:plasma AUC ratios for thiotepa and its active metabolite
#: tepa, measured in a patient with a Rickham reservoir within a 19-child Phase I cohort.
THIOTEPA_CSF_PLASMA_AUC_RATIO: float = 1.01
TEPA_CSF_PLASMA_AUC_RATIO: float = 0.95
THIOTEPA_COHORT_N: int = 19

#: PMID 6496990: normal canine resistance to CSF reabsorption, cmH2O per mL per min. Not used in
#: the identity -- recorded because it is the other half of the same canine CSF dynamics and
#: would be needed to model pressure effects, which this module does not.
CANINE_CSF_REABSORPTION_RESISTANCE: tuple[float, float] = (220.0, 224.0)

ACCESS_WAS_NEVER_A_FREE_PARAMETER = (
    "Reports 115 and 116 swept the injected arm's compartment access as a free scalar, and "
    "report 116 floored it by a delivery argument. Access is the ratio of achieved CSF exposure "
    "to the exposure that priced the systemic rate, and compartment pharmacokinetics derive it. "
    "Sweeping a derivable quantity is the sixth instance of report 114's defect class, committed "
    "in the module that recorded the fifth."
)

THE_BARRIER_TERM_CANCELS = (
    "PS = Vf * R / (1 - R) from the steady-state ratio, so an intrathecal bolus is cleared by "
    "PS + Vf = Vf / (1 - R) and its exposure is Dose * (1 - R) / Vf. Neither the permeability nor "
    "the CSF volume survives, which is why this identity needs no canine CSF volume -- the "
    "quantity this repository has carried as unresolved debt since report 107."
)

THE_INTRATHECAL_ROUTE_PAYS_FOR_EXCLUDED_AGENTS = (
    "The worth of an injection scales with 1 - R. An agent that crosses the barrier freely has no "
    "separate compartment to inject into: the same exposure arrives from a systemic dose. "
    "Intrathecal administration pays off for agents EXCLUDED from the CSF, not for agents that "
    "penetrate it. Reports 115 and 116 selected their agent on the opposite reasoning."
)

THIOTEPAS_OWN_PK_REFUTES_ITS_INTRATHECAL_ARM = (
    f"PMID 2491958 measured a CSF:plasma AUC ratio of {THIOTEPA_CSF_PLASMA_AUC_RATIO:.2f} for "
    f"thiotepa and {TEPA_CSF_PLASMA_AUC_RATIO:.2f} for tepa. At R of about 1 the identity gives an "
    "intrathecal advantage of about nothing. Report 115's access grant of 1.0 and report 116's "
    "floor of 0.600 are not unproven, they are contradicted: both asked a well-posed question "
    "about the wrong route for this agent."
)

THE_SAME_MEASUREMENT_SUPPLIES_THE_REPLACEMENT = (
    "CSF:plasma parity refutes the injection and hands over the systemic arm. A systemically "
    f"dosed thiotepa delivers its full plasma exposure to the compartment, so its access factor "
    f"is measured at about 1.0 rather than granted, against NITROSOUREA_ACCESS = "
    f"{NITROSOUREA_ACCESS:.3f} for the lomustine this repository priced. The intrathecal "
    "procedure, its 1-in-112 complication rate, report 110's schedule question and report 112's "
    "radiotherapy-confounded clearance bracket all leave this arm's critical path."
)

THE_DECIDING_PARAMETER_CHANGES_MEANING_NOT_EXISTENCE = (
    "It is no longer 'does an injection deliver' but 'is thiotepa at least 81.8% as potent, "
    "systemically, as the lomustine this repository priced'. A potency transfer between two named "
    "alkylators, with no canine measurement either way. Better posed, and still open."
)

THE_SOURCE_CONTRADICTS_THE_WELL_MIXED_ASSUMPTION = (
    f"PMID 1119314 reports {CANINE_EXTRAVENTRICULAR_FORMATION_FRACTION:.1%} of CSF formation as "
    "extraventricular and performed separate spinal subarachnoid perfusions, so the CSF is not one "
    "well-mixed box. The index case injected at the cisterna magna for a lesion at L3. This "
    "identity does not model that gradient and would overstate exposure at a distant site."
)


def csf_formation_l_per_day() -> float:
    """Canine CSF formation (bulk-flow clearance), in litres per day."""
    return CANINE_CSF_FORMATION_ML_PER_MIN * _MINUTES_PER_DAY / _ML_PER_L


def barrier_exchange_l_per_day(csf_plasma_ratio: float) -> float:
    """``PS``, recovered from the drug's CSF:plasma ratio and the measured formation rate."""
    _check_ratio(csf_plasma_ratio)
    return csf_formation_l_per_day() * csf_plasma_ratio / (1.0 - csf_plasma_ratio)


def intrathecal_clearance_l_per_day(csf_plasma_ratio: float) -> float:
    """Clearance of a bolus injected into the CSF: ``Vf / (1 - R)``."""
    _check_ratio(csf_plasma_ratio)
    return csf_formation_l_per_day() / (1.0 - csf_plasma_ratio)


def intrathecal_auc(dose_mg: float, csf_plasma_ratio: float) -> float:
    """Compartment exposure of an injected bolus: ``Dose * (1 - R) / Vf``, mg*day/L."""
    if dose_mg <= 0.0:
        raise ValueError(f"dose_mg must be positive; got {dose_mg!r}")
    _check_ratio(csf_plasma_ratio)
    return dose_mg * (1.0 - csf_plasma_ratio) / csf_formation_l_per_day()


def systemic_csf_auc(dose_mg: float, csf_plasma_ratio: float, clearance_l_per_day: float) -> float:
    """Compartment exposure from a systemic dose: ``R * Dose / CL``, mg*day/L."""
    if dose_mg <= 0.0:
        raise ValueError(f"dose_mg must be positive; got {dose_mg!r}")
    if clearance_l_per_day <= 0.0:
        raise ValueError(f"clearance_l_per_day must be positive; got {clearance_l_per_day!r}")
    _check_ratio(csf_plasma_ratio, allow_unity=True)
    return csf_plasma_ratio * dose_mg / clearance_l_per_day


def intrathecal_advantage(
    csf_plasma_ratio: float, *, dose_ratio: float, clearance_over_formation: float
) -> float:
    """How many times an injection beats a systemic dose for compartment exposure.

    ``(D_it / D_sys) * (CL_sys / Vf) * (1 - R) / R``. Goes to zero as ``R`` approaches 1.
    """
    _check_ratio(csf_plasma_ratio)
    if dose_ratio <= 0.0:
        raise ValueError(f"dose_ratio must be positive; got {dose_ratio!r}")
    if clearance_over_formation <= 0.0:
        raise ValueError(
            f"clearance_over_formation must be positive; got {clearance_over_formation!r}"
        )
    return (
        dose_ratio
        * clearance_over_formation
        * (1.0 - csf_plasma_ratio)
        / csf_plasma_ratio
    )


def _check_ratio(csf_plasma_ratio: float, *, allow_unity: bool = False) -> None:
    if csf_plasma_ratio <= 0.0:
        raise ValueError(f"csf_plasma_ratio must be positive; got {csf_plasma_ratio!r}")
    ceiling = 1.0 + 1e-12 if allow_unity else 1.0
    if csf_plasma_ratio >= ceiling:
        raise ValueError(
            f"csf_plasma_ratio must be below 1 for an injection to have anything to add; got "
            f"{csf_plasma_ratio!r}. A measured ratio at or above 1, as PMID 2491958 reports for "
            f"thiotepa, means the CSF is not a distinct kinetic compartment for that agent and the "
            f"intrathecal route confers no advantage."
        )


@dataclass(frozen=True)
class SystemicCompartmentArm:
    """A non-cycle-specific arm dosed systemically, with a measured CSF:plasma access factor."""

    systemic_rate_per_day: float
    csf_plasma_ratio: float

    def __post_init__(self) -> None:
        if self.systemic_rate_per_day <= 0.0:
            raise ValueError("systemic_rate_per_day must be positive")
        if self.csf_plasma_ratio <= 0.0:
            raise ValueError("csf_plasma_ratio must be positive")

    @property
    def compartment_rate_per_day(self) -> float:
        """Compartment kill, capping access at parity: exposure cannot exceed the plasma's."""
        return self.systemic_rate_per_day * min(self.csf_plasma_ratio, 1.0)

    @property
    def clears_the_bar(self) -> bool:
        """Whether this arm alone exceeds the lymphoma growth bar in the compartment."""
        return self.compartment_rate_per_day > LYMPHOMA_BAR_PER_DAY


def thiotepa_systemic_arm() -> SystemicCompartmentArm:
    """Systemic thiotepa priced at the repository's alkylator-class rate, access measured."""
    return SystemicCompartmentArm(
        systemic_rate_per_day=NITROSOUREA_RATE_PER_DAY,
        csf_plasma_ratio=THIOTEPA_CSF_PLASMA_AUC_RATIO,
    )


def the_injection_adds_nothing_for_this_agent() -> dict[str, object]:
    """Why the intrathecal arm of reports 115 and 116 is refuted rather than merely unproven."""
    probe = 0.60
    return {
        "measured_ratio": THIOTEPA_CSF_PLASMA_AUC_RATIO,
        "cohort_n": THIOTEPA_COHORT_N,
        "identity": "AUC_intrathecal = Dose * (1 - R) / Vf",
        "advantage_at_measured_ratio": (
            "undefined in the favourable direction: 1 - R is zero or negative at a measured "
            "ratio of 1.01, so the identity refuses the calculation rather than returning a "
            "number that would flatter the route"
        ),
        "advantage_at_an_excluded_agent": intrathecal_advantage(
            probe, dose_ratio=0.25, clearance_over_formation=100.0
        ),
        "reading": THE_INTRATHECAL_ROUTE_PAYS_FOR_EXCLUDED_AGENTS,
        "what_reports_115_and_116_assumed": (
            "report 115 granted compartment access 1.0; report 116 floored it at "
            f"{NITROSOUREA_ACCESS:.3f} by a delivery argument and required "
            f"{required_relative_potency():.4f}"
        ),
    }


def route_free_supply_per_day() -> float:
    """Non-cycle-specific compartment supply with both arms dosed systemically."""
    return (
        thiotepa_systemic_arm().compartment_rate_per_day
        + PREDNISOLONE_RATE_PER_DAY * ARM_TABLE_ASSUMED_ACCESS
    )


def required_relative_potency() -> float:
    """Thiotepa's systemic potency, as a fraction of the priced lomustine rate, needed to close."""
    steroid = PREDNISOLONE_RATE_PER_DAY * ARM_TABLE_ASSUMED_ACCESS
    deficit = required_non_cycle_specific_per_day() - steroid
    return deficit / NITROSOUREA_RATE_PER_DAY


def sweep_relative_potency() -> RobustnessResult:
    """The deciding sweep: thiotepa's systemic potency relative to the priced lomustine rate."""
    steroid = PREDNISOLONE_RATE_PER_DAY * ARM_TABLE_ASSUMED_ACCESS
    requirement = required_non_cycle_specific_per_day()
    ratio = min(THIOTEPA_CSF_PLASMA_AUC_RATIO, 1.0)

    def closes(relative_potency: float) -> bool:
        arm = NITROSOUREA_RATE_PER_DAY * relative_potency * ratio
        return arm + steroid >= requirement

    return sweep(
        "thiotepa systemic potency relative to the priced canine lomustine rate",
        0.1,
        1.0,
        closes,
        contingent_on=(
            "CSF:plasma parity carried from PMID 2491958 as a physicochemical partition, human to canine",
            (
                f"systemic glucocorticoid access held at {ARM_TABLE_ASSUMED_ACCESS:.3f}, which "
                "l6_glucocorticoid_access records as carrying no derivation"
            ),
        ),
    )


def sweep_csf_plasma_ratio_of_the_injected_arm() -> RobustnessResult:
    """What CSF:plasma ratio an agent would need for report 116's injected arm to be worth using.

    A magnitude probe, not a closure test: it prices the route rather than deciding L6.
    """
    dose_ratio = 0.25
    clearance_over_formation = 100.0

    def closes(ratio: float) -> bool:
        return (
            intrathecal_advantage(
                ratio,
                dose_ratio=dose_ratio,
                clearance_over_formation=clearance_over_formation,
            )
            >= 2.0
        )

    return sweep(
        "CSF:plasma ratio at which an injection beats a systemic dose twofold",
        0.01,
        0.99,
        closes,
        contingent_on=(
            f"an injected-to-systemic dose ratio of {dose_ratio:.2f}",
            f"a systemic clearance of {clearance_over_formation:.0f} times CSF formation",
        ),
    )


def what_the_identity_moves() -> dict[str, str]:
    """One-line summary of each change this identity forces."""
    arm = thiotepa_systemic_arm()
    return {
        "refuted": (
            "the injected alkylator arm of reports 115 and 116. Thiotepa's measured CSF:plasma "
            f"AUC ratio of {THIOTEPA_CSF_PLASMA_AUC_RATIO:.2f} leaves an injection nothing to add"
        ),
        "retired": (
            "report 115's access grant, report 116's delivery floor, and with them the "
            "intrathecal procedure, its 1-in-112 complication rate, report 110's schedule "
            "question and report 112's radiotherapy-confounded bracket, none of which bear on a "
            "systemically dosed arm"
        ),
        "discharged": (
            "the canine CSF volume this repository has carried as debt since report 107. The "
            "identity needs formation rate, not volume, and PMID 1119314 measured it at "
            f"{CANINE_CSF_FORMATION_ML_PER_MIN} mL/min in dogs of "
            f"{CANINE_CSF_FORMATION_COHORT_KG[0]:.0f}-{CANINE_CSF_FORMATION_COHORT_KG[1]:.0f} kg"
        ),
        "replaced": (
            f"the injected arm by a systemic one at measured parity: "
            f"{arm.compartment_rate_per_day:.5f}/day with no access grant, against "
            f"{NITROSOUREA_ACCESS * NITROSOUREA_RATE_PER_DAY:.5f}/day for the priced lomustine"
        ),
        "narrowed": (
            f"the deciding parameter, from a delivery assumption to a potency transfer between "
            f"two named alkylators, needing {required_relative_potency():.4f}"
        ),
        "unchanged": "the verdict. L6 stays PARTIAL and the lymphoma program stays NOT DURABLE.",
    }


def the_experiment_that_settles_the_potency() -> str:
    """The one measurement that would decide what remains."""
    return (
        "A systemic thiotepa dose-response in canine lymphoma, read against the lomustine rate "
        "this repository already carries: single-agent response durations at a defined dose, "
        "inverted into a kill rate the way report 107 inverted the relapse interval. No CSF "
        "sampling and no intrathecal procedure are needed, because PMID 2491958 has already "
        "measured that the compartment tracks plasma. What is missing is not delivery but "
        "potency, and it is a systemic question in the species of interest."
    )


def csf_clearance_identity_claim() -> Claim:
    """The graded claim this module supports."""
    arm = thiotepa_systemic_arm()
    return Claim(
        name="L6 CSF clearance identity and the systemic alkylator arm (lymphoma)",
        statement=(
            "An intrathecal bolus is cleared at Vf/(1-R) and so has exposure Dose*(1-R)/Vf, the "
            "barrier permeability and the CSF volume both cancelling, with Vf measured in the dog "
            f"at {CANINE_CSF_FORMATION_ML_PER_MIN} mL/min. The worth of the intrathecal route "
            "therefore scales with 1-R, and thiotepa's measured CSF:plasma AUC ratio of "
            f"{THIOTEPA_CSF_PLASMA_AUC_RATIO:.2f} refutes the injected arm of reports 115 and 116 "
            "rather than leaving it unproven. The same measurement supplies a systemic arm at "
            f"parity needing no access grant: {arm.compartment_rate_per_day:.5f}/day, which with "
            f"the systemic glucocorticoid gives {route_free_supply_per_day():.5f}/day against a "
            f"requirement of {required_non_cycle_specific_per_day():.5f}/day. The route does not "
            "close: thiotepa must be at least "
            f"{required_relative_potency():.1%} as potent systemically as the priced canine "
            "lomustine, and no canine measurement exists either way."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID:1119314 for canine CSF formation; PMID:2491958 for the thiotepa CSF:plasma "
                "AUC ratio; PMID:6496990 for canine reabsorption resistance"
            ),
            note=(
                "Vf is measured in anaesthetised dogs and anaesthetics are known to change it; "
                "the identity treats the CSF as one well-mixed compartment, which PMID 1119314 "
                "itself contradicts in reporting 58.5% of formation as extraventricular; and the "
                "exposure-to-rate step is linear by this repository's own access convention, not "
                "re-derived here."
            ),
            transfer_direction=(
                "SPECIES transfer, human to canine, of a PHYSICOCHEMICAL PARTITION rather than a "
                "kill rate: thiotepa's CSF:plasma AUC ratio is set by lipophilicity and the "
                "absence of efflux affinity, which transfer better than potency does. The canine "
                "CSF formation rate is measured in dogs and transfers nothing."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "the alkylator-class systemic rate of "
                    f"{NITROSOUREA_RATE_PER_DAY:.4f}/day, carried from canine lomustine to "
                    "thiotepa and swept by sweep_relative_potency"
                ),
                (
                    f"systemic glucocorticoid access of {ARM_TABLE_ASSUMED_ACCESS:.3f}, which "
                    "l6_glucocorticoid_access records as carrying no derivation"
                ),
            ),
        ),
        tags=("L6", "lymphoma", "sanctuary", "pharmacokinetics", "correction"),
    )


__all__ = [
    "ACCESS_WAS_NEVER_A_FREE_PARAMETER",
    "CANINE_CSF_FORMATION_COHORT_KG",
    "CANINE_CSF_FORMATION_ML_PER_MIN",
    "CANINE_CSF_REABSORPTION_RESISTANCE",
    "CANINE_EXTRAVENTRICULAR_FORMATION_FRACTION",
    "TEPA_CSF_PLASMA_AUC_RATIO",
    "THE_BARRIER_TERM_CANCELS",
    "THE_DECIDING_PARAMETER_CHANGES_MEANING_NOT_EXISTENCE",
    "THE_INTRATHECAL_ROUTE_PAYS_FOR_EXCLUDED_AGENTS",
    "THE_SAME_MEASUREMENT_SUPPLIES_THE_REPLACEMENT",
    "THE_SOURCE_CONTRADICTS_THE_WELL_MIXED_ASSUMPTION",
    "THIOTEPAS_OWN_PK_REFUTES_ITS_INTRATHECAL_ARM",
    "THIOTEPA_COHORT_N",
    "THIOTEPA_CSF_PLASMA_AUC_RATIO",
    "SystemicCompartmentArm",
    "barrier_exchange_l_per_day",
    "csf_clearance_identity_claim",
    "csf_formation_l_per_day",
    "intrathecal_advantage",
    "intrathecal_auc",
    "intrathecal_clearance_l_per_day",
    "required_relative_potency",
    "route_free_supply_per_day",
    "sweep_csf_plasma_ratio_of_the_injected_arm",
    "sweep_relative_potency",
    "systemic_csf_auc",
    "the_experiment_that_settles_the_potency",
    "the_injection_adds_nothing_for_this_agent",
    "thiotepa_systemic_arm",
    "what_the_identity_moves",
]
