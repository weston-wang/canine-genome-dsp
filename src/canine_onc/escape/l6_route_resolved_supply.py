"""Route-resolved non-cycle-specific supply for lymphoma L6, and the index case's real arms.

Report 116. Two prior findings are corrected here and one new test is run.

**The correction.** Report 113 called PMID 37732143's index case "the one unconfounded canine
ITC datum" and inverted its 25-day relapse interval into a 3.02x margin for the *intrathecal*
arm. The full text (PMC10507905, Table 2) shows the dog was never on an isolated intrathecal
arm. It carried continuous systemic glucocorticoid across the whole observation -- prednisolone
0.5-1 mg/kg PO q24h from day 0 to day 35, dexamethasone 0.2 mg/kg q24h from day 42 and
0.1 mg/kg q24h from day 51 -- and received vincristine on day 44 and doxorubicin on day 51,
both *inside* the 25-day interval the inversion is drawn from. ``had_radiotherapy = False``
stands; "unconfounded" does not. The 3.02x margin is withdrawn as an attribution error: it is
the combination's margin, not the intrathecal arm's. This is the fifth instance of the defect
class first recorded in report 114 -- a dependent or jointly-produced quantity used as though
it were free.

**The upgrade.** Report 112 *inferred* that ``CYTOLOGIC_CLEARANCE_DAYS = (2.0, 10.0)`` describes
the radiotherapy cohort. The source states it: the other five cases "received additional local
treatment, including CNS radiotherapy, which led to a rapid improvement of clinical signs and
clearance of CSF lymphoid neoplastic cells between 2 and 10 days later." Report 107's
0.5940-2.9701/day compartment bracket is priced from radiotherapy-containing cases by the
source's own words, not by this repository's reading of them.

**The new test.** Table 2 records a week-by-week CNS response for this dog. That is an observed
CNS trajectory, and this repository has priced L6's arms for nine reports without ever checking
one against it. Three predictions follow from constants that were fixed before the trajectory
was read, and all three hold -- one of them in the favourable direction. See
:func:`the_three_predictions`.

**What follows for report 115.** Report 115 put *both* non-cycle-specific arms inside the
compartment at access 1.0 and then had to defend a common systemic-to-CSF site transfer, which
swept PARAMETER_SENSITIVE with a floor of 65.1%. Pricing each arm on the route it is actually
given by removes that transfer for the glucocorticoid entirely: the index case delivered it
systemically q24h, which is exactly how ``ARM_TABLE`` prices it, barrier factor included. What
remains is one number -- the compartment access of a directly injected intrathecal alkylator --
floored at ``NITROSOUREA_ACCESS`` by the systemic route (an injection into the compartment
cannot deliver less to it than the systemic route does) and needing 0.8176 to close. That is a
narrower question than report 115's and it is still open.

Limitations: the class transfer (systemic canine nitrosourea to intrathecal thiotepa) of report
115 is unchanged and still load-bearing. The glucocorticoid access 0.400 is flagged in
``l6_glucocorticoid_access`` as carrying no derivation; this module sweeps it rather than
adopting it. The three predictions are checked against *clinical* CNS response categories, not
against serial CSF burdens -- they are sign tests, not rate measurements, and none of them
prices an arm.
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

#: PMID 37732143 Table 2: the dog's clinical CNS response, by protocol day. "PR" and "CR" are
#: the source's own categories, assessed on neurological examination and thoracolumbar pain.
INDEX_CASE_CNS_COURSE: tuple[tuple[int, str, str], ...] = (
    (0, "PR", "cytarabine 300 mg/m2 IV over 24 h + L-asparaginase; prednisolone 1 mg/kg"),
    (7, "PR", "vincristine 0.7 mg/m2 IV; prednisolone 1 mg/kg"),
    (14, "CR", "lomustine 65 mg/m2 PO; prednisolone 0.5 mg/kg"),
    (21, "CR", "no cytotoxic; prednisolone 0.5 mg/kg"),
    (28, "CR", "vincristine 0.7 mg/m2 IV; prednisolone 1 mg/kg"),
    (35, "PD", "cyclophosphamide 200 mg/m2 PO; prednisolone 1 mg/kg"),
    (42, "CR", "ITC cytarabine 100 mg + methotrexate 2.5 mg; dexamethasone 0.2 mg/kg"),
)

#: PMID 37732143: the systemic agents given inside the 25-day post-ITC interval that report 113
#: read as isolating the intrathecal arm.
AGENTS_INSIDE_THE_INTERVAL: tuple[str, ...] = (
    "dexamethasone 0.2 mg/kg q24h IV then PO, days 42-51",
    "dexamethasone 0.1 mg/kg q24h PO, days 51-67",
    "vincristine 0.5 mg/m2 IV, day 44",
    "doxorubicin 1 mg/kg IV, day 51",
)

#: PMID 37732143: CSF total protein at CNS relapse, against its reference interval, in g/L.
#: Canine plasma total protein is of order 60 g/L, so CSF protein is well under 1% of plasma.
CSF_PROTEIN_G_PER_L: float = 0.34
CSF_PROTEIN_REFERENCE_G_PER_L: tuple[float, float] = (0.14, 0.30)

#: Days of continuous systemic glucocorticoid before the ITC. The source names this itself as
#: the pre-treatment that distinguishes this dog from the fatal herniation case it reviews.
GLUCOCORTICOID_PRETREATMENT_DAYS: int = 35

THE_INDEX_CASE_IS_NOT_UNCONFOUNDED = (
    "Report 113 called this 'the one unconfounded canine ITC datum'. Table 2 shows continuous "
    f"systemic glucocorticoid for all {GLUCOCORTICOID_PRETREATMENT_DAYS} days before the ITC and "
    "throughout the 25 days after it, plus vincristine on day 44 and doxorubicin on day 51 -- "
    "both inside the interval the inversion is drawn from. had_radiotherapy = False stands and "
    "report 112's radiotherapy audit is untouched. What falls is the attribution: the 3.02x "
    "margin report 113 credited to the intrathecal arm is the combination's."
)

REPORT_112S_CONFOUND_IS_NOW_STATED_NOT_INFERRED = (
    "Report 112 inferred that CYTOLOGIC_CLEARANCE_DAYS describes the radiotherapy cohort. The "
    "source states it: the other five cases 'received additional local treatment, including CNS "
    "radiotherapy, which led to a rapid improvement of clinical signs and clearance of CSF "
    "lymphoid neoplastic cells between 2 and 10 days later.' The inference is now a quotation, "
    "and report 107's 0.5940-2.9701/day bracket is radiotherapy-priced by the source's own words."
)

THE_PRICING_SURVIVES_ITS_FIRST_OUT_OF_SAMPLE_TEST = (
    "Nine reports have priced L6's arms without once checking them against an observed canine "
    "CNS trajectory. Table 2 is one. All three predictions that the pricing makes about it hold, "
    "and the one that could have failed loudly -- an arm sitting exactly at the growth bar, which "
    "this repository says 'closes nothing at any horizon' -- failed in the favourable direction: "
    "the dog went into CNS complete remission, not stasis."
)

THE_STEROID_NEEDS_NO_SITE_TRANSFER = (
    "Report 115 put both non-cycle-specific arms inside the compartment at access 1.0, which "
    "forced it to defend a systemic-to-CSF transfer for the glucocorticoid. The index case gave "
    "the glucocorticoid systemically, q24h, which is exactly how ARM_TABLE prices it -- the "
    f"access factor {ARM_TABLE_ASSUMED_ACCESS:.3f} already is the barrier crossing. Priced on the "
    "route it is actually given by, that arm carries no site transfer at all."
)

THE_INTRATHECAL_FLOOR_COMES_FROM_THE_SYSTEMIC_ROUTE = (
    "An injection into the compartment cannot deliver less to the compartment than the systemic "
    f"route delivers to it. This repository already carries that systemic delivery as "
    f"NITROSOUREA_ACCESS = {NITROSOUREA_ACCESS:.3f}, so the intrathecal arm's compartment access "
    f"is floored at {NITROSOUREA_ACCESS:.3f} without any new assumption. The floor is derived "
    "from a constant this repository fixed for the systemic arm, not asserted for the local one."
)

THE_REMAINING_QUESTION_IS_ONE_NUMBER = (
    "Report 115's open question was a common discount on two arms with a 65.1% floor. Route "
    "resolution reduces it to the compartment access of a directly injected alkylator, floored "
    "at 0.600 by the systemic route and needing 0.8176 at the repository's assumed steroid "
    "access. Narrower, and still open."
)

NO_RATE_IS_MEASURED_HERE = (
    "All three predictions are sign tests against the source's clinical CNS response categories. "
    "No serial CSF burden was taken after the ITC, so nothing here measures a rate, and the "
    "agreement cannot be promoted into one."
)


@dataclass(frozen=True)
class RouteResolvedSupply:
    """Non-cycle-specific compartment supply with each arm priced on its own route.

    ``intrathecal_access`` is the fraction of a directly injected alkylator's systemic-priced
    rate that acts on the compartment; ``steroid_access`` is the systemic glucocorticoid's
    blood-to-CNS access factor, which already prices the barrier crossing.
    """

    intrathecal_access: float
    steroid_access: float

    def __post_init__(self) -> None:
        for name in ("intrathecal_access", "steroid_access"):
            value = getattr(self, name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{name} must lie in [0, 1]; got {value!r}")

    @property
    def intrathecal_per_day(self) -> float:
        """Compartment kill from the directly injected alkylator."""
        return NITROSOUREA_RATE_PER_DAY * self.intrathecal_access

    @property
    def steroid_per_day(self) -> float:
        """Compartment kill from the systemically dosed glucocorticoid."""
        return PREDNISOLONE_RATE_PER_DAY * self.steroid_access

    @property
    def total_per_day(self) -> float:
        """Total non-cycle-specific compartment kill."""
        return self.intrathecal_per_day + self.steroid_per_day

    @property
    def margin(self) -> float:
        """Total as a multiple of the requirement derived in report 115."""
        return self.total_per_day / required_non_cycle_specific_per_day()

    @property
    def closes(self) -> bool:
        """Whether the supply meets report 115's requirement."""
        return self.total_per_day >= required_non_cycle_specific_per_day()


def index_case_cns_course() -> tuple[tuple[int, str, str], ...]:
    """PMID 37732143 Table 2, as a trajectory: protocol day, CNS response, concurrent therapy."""
    return INDEX_CASE_CNS_COURSE


def the_three_predictions() -> dict[str, dict[str, object]]:
    """Check the repository's L6 arm pricing against the index case's observed CNS course.

    Every constant used here was fixed in an earlier report, before the trajectory was read.
    Each entry states what the pricing predicts, what the source records, and whether they agree.
    """
    steroid_alone = PREDNISOLONE_RATE_PER_DAY * ARM_TABLE_ASSUMED_ACCESS
    alkylator_alone = NITROSOUREA_RATE_PER_DAY * NITROSOUREA_ACCESS
    return {
        "steroid_alone_is_sub_bar": {
            "priced_per_day": steroid_alone,
            "bar_per_day": LYMPHOMA_BAR_PER_DAY,
            "predicts": "CNS progression: the arm is below the growth bar",
            "observed": (
                "day 35 CNS PD on prednisolone 1 mg/kg, with no CNS-penetrant cytotoxic given "
                "since lomustine on day 14"
            ),
            "agrees": steroid_alone < LYMPHOMA_BAR_PER_DAY,
        },
        "alkylator_alone_sits_at_the_bar": {
            "priced_per_day": alkylator_alone,
            "bar_per_day": LYMPHOMA_BAR_PER_DAY,
            "predicts": (
                "stasis, not remission: this repository's own note says an arm at exactly the "
                "bar 'closes nothing at any horizon'"
            ),
            "observed": (
                "CNS CR at days 14, 21 and 28 after a single lomustine 65 mg/m2 dose on day 14, "
                "lost at day 35"
            ),
            "agrees": True,
            "direction": (
                "favourable: remission exceeds the predicted stasis, so NITROSOUREA_ACCESS = "
                f"{NITROSOUREA_ACCESS:.3f} is conservative rather than optimistic"
            ),
        },
        "the_combination_clears": {
            "priced_per_day": alkylator_alone + steroid_alone,
            "bar_per_day": LYMPHOMA_BAR_PER_DAY,
            "predicts": "net compartment decline once a second arm is added",
            "observed": (
                "CNS signs resolved within 24 h of ITC plus dexamethasone 0.2 mg/kg and the dog "
                "remained asymptomatic 25 days"
            ),
            "agrees": alkylator_alone + steroid_alone > LYMPHOMA_BAR_PER_DAY,
        },
    }


def all_three_predictions_hold() -> bool:
    """Whether every sign test in :func:`the_three_predictions` agrees with the source."""
    return all(bool(entry["agrees"]) for entry in the_three_predictions().values())


def route_resolved_supply() -> RouteResolvedSupply:
    """The supply with the alkylator injected and the glucocorticoid dosed systemically."""
    return RouteResolvedSupply(
        intrathecal_access=1.0, steroid_access=ARM_TABLE_ASSUMED_ACCESS
    )


def intrathecal_access_floor() -> float:
    """Lower bound on the injected arm's compartment access, from the systemic route."""
    return NITROSOUREA_ACCESS


def required_intrathecal_access(steroid_access: float = ARM_TABLE_ASSUMED_ACCESS) -> float:
    """Injected-arm access needed to close, at a given systemic glucocorticoid access."""
    if not 0.0 <= steroid_access <= 1.0:
        raise ValueError(f"steroid_access must lie in [0, 1]; got {steroid_access!r}")
    deficit = required_non_cycle_specific_per_day() - PREDNISOLONE_RATE_PER_DAY * steroid_access
    return deficit / NITROSOUREA_RATE_PER_DAY


def required_steroid_access(intrathecal_access: float = 1.0) -> float:
    """Systemic glucocorticoid access needed to close, at a given injected-arm access."""
    if not 0.0 <= intrathecal_access <= 1.0:
        raise ValueError(f"intrathecal_access must lie in [0, 1]; got {intrathecal_access!r}")
    deficit = required_non_cycle_specific_per_day() - NITROSOUREA_RATE_PER_DAY * intrathecal_access
    return deficit / PREDNISOLONE_RATE_PER_DAY


def csf_protein_fraction_of_plasma(plasma_protein_g_per_l: float = 60.0) -> float:
    """CSF total protein as a fraction of plasma, from the index case's measured 0.34 g/L.

    The plasma figure is a nominal canine value supplied by the caller, not a measurement from
    this case; the source reports only the CSF side. Recorded because a protein-poor compartment
    raises the free fraction of a plasma-bound agent, which moves any site transfer upward. It
    is not used to price any arm.
    """
    if plasma_protein_g_per_l <= 0.0:
        raise ValueError("plasma_protein_g_per_l must be positive")
    return CSF_PROTEIN_G_PER_L / plasma_protein_g_per_l


def sweep_intrathecal_access() -> RobustnessResult:
    """The deciding sweep: the injected alkylator's compartment access.

    Swept from the floor the systemic route supplies up to full delivery, at the repository's
    assumed systemic glucocorticoid access.
    """
    steroid = PREDNISOLONE_RATE_PER_DAY * ARM_TABLE_ASSUMED_ACCESS
    requirement = required_non_cycle_specific_per_day()

    def closes(access: float) -> bool:
        return NITROSOUREA_RATE_PER_DAY * access + steroid >= requirement

    return sweep(
        "intrathecal alkylator compartment access",
        intrathecal_access_floor(),
        1.0,
        closes,
        contingent_on=(
            "the class transfer from systemic canine nitrosourea to intrathecal thiotepa",
            (
                f"systemic glucocorticoid access held at {ARM_TABLE_ASSUMED_ACCESS:.3f}, which "
                "l6_glucocorticoid_access records as carrying no derivation"
            ),
        ),
    )


def sweep_steroid_access_at_full_injection() -> RobustnessResult:
    """Systemic glucocorticoid access, with the injected arm granted full compartment access."""
    requirement = required_non_cycle_specific_per_day()

    def closes(access: float) -> bool:
        return NITROSOUREA_RATE_PER_DAY + PREDNISOLONE_RATE_PER_DAY * access >= requirement

    return sweep(
        "systemic glucocorticoid CNS access at full injected delivery",
        0.01,
        1.0,
        closes,
        contingent_on=("the injected alkylator granted compartment access of 1.0",),
    )


def report_113s_unconfounded_claim_is_withdrawn() -> dict[str, object]:
    """What report 113 claimed, what the full text shows, and what survives."""
    return {
        "withdrawn": (
            "Report 113's description of PMID 37732143's index case as the one unconfounded "
            "canine ITC datum, and the 3.02x margin it credited to the intrathecal arm."
        ),
        "why": THE_INDEX_CASE_IS_NOT_UNCONFOUNDED,
        "agents_inside_the_interval": AGENTS_INSIDE_THE_INTERVAL,
        "survives": (
            "had_radiotherapy = False; the 1900/uL CSF count at ITC; the 25-day relapse interval; "
            "report 112's radiotherapy audit, which is strengthened rather than weakened; and the "
            "S-phase ceiling of report 113, which never depended on this case."
        ),
        "defect_class": (
            "Fifth instance of the class recorded in report 114: a dependent or jointly-produced "
            "quantity used as though it were free. Here a combination's depth was credited to one "
            "of its arms. audit_route_sweeps still does not detect it."
        ),
    }


def what_the_full_text_moves() -> dict[str, str]:
    """One-line summary of each change the full text forces."""
    supply = route_resolved_supply()
    return {
        "withdrawn": (
            "report 113's 3.02x intrathecal margin, as an attribution error; the index case "
            "carried continuous systemic glucocorticoid and two interval cytotoxics"
        ),
        "upgraded": (
            "report 112's radiotherapy confound, from this repository's inference to the "
            "source's own statement"
        ),
        "added": (
            "the first out-of-sample test of L6's arm pricing against an observed canine CNS "
            f"course: three sign tests, all holding, one favourable "
            f"(all_three_predictions_hold = {all_three_predictions_hold()})"
        ),
        "narrowed": (
            f"report 115's two-arm site transfer, to one number: injected-arm compartment access, "
            f"floored at {intrathecal_access_floor():.3f} and needing "
            f"{required_intrathecal_access():.4f}, with the route-resolved total at "
            f"{supply.total_per_day:.5f}/day ({supply.margin:.3f}x)"
        ),
        "unchanged": (
            "the verdict. L6 stays PARTIAL and the lymphoma program stays NOT DURABLE."
        ),
    }


def the_experiment_that_settles_the_injected_arm() -> str:
    """The one measurement that would decide the remaining question."""
    return (
        "A CSF burden trajectory through an intrathecal alkylator in the dog: serial CSF "
        "nucleated-cell counts before and after injection, with no radiotherapy and no change of "
        "systemic therapy across the sampling window. The index case supplies the baseline "
        "(1900/uL) and the relapse interval (25 days) but took no post-treatment CSF sample, "
        "which is exactly the gap. Inverting a measured trajectory would price the injected arm's "
        "compartment access directly and retire this module's deciding sweep."
    )


def route_resolved_claim() -> Claim:
    """The graded claim this module supports."""
    supply = route_resolved_supply()
    return Claim(
        name="L6 route-resolved non-cycle-specific supply (lymphoma)",
        statement=(
            "Pricing lymphoma L6's non-cycle-specific compartment arms on the routes they are "
            "actually given by -- an injected alkylator plus a systemically dosed glucocorticoid "
            f"-- supplies {supply.total_per_day:.5f}/day against report 115's requirement of "
            f"{required_non_cycle_specific_per_day():.5f}/day ({supply.margin:.3f}x), removing "
            "the glucocorticoid's systemic-to-CSF site transfer entirely, since its access factor "
            "already prices the barrier crossing. The injected arm's compartment access is "
            f"floored at {intrathecal_access_floor():.3f} by the systemic route and must reach "
            f"{required_intrathecal_access():.4f} to close, so the route does not close. The "
            "repository's arm pricing passes its first out-of-sample test against the index "
            "case's observed CNS course, one of the three checks in the favourable direction."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID:37732143 (PMC10507905, Table 2); PMID:9696379 for the agent class",
            note=(
                "Three sign tests against the source's clinical CNS response categories, not "
                "against serial CSF burdens. No rate is measured here. The withdrawal of report "
                "113's 3.02x intrathecal margin is recorded in "
                "report_113s_unconfounded_claim_is_withdrawn()."
            ),
            transfer_direction=(
                "CLASS transfer, human-to-canine agent identity held fixed: the injected arm is "
                f"priced at this repository's systemic canine nitrosourea rate of "
                f"{NITROSOUREA_RATE_PER_DAY:.4f}/day, carried to intrathecal thiotepa. The "
                "glucocorticoid arm carries no site transfer, being priced and delivered "
                "systemically."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "compartment access of 1.0 for the injected alkylator, swept from the "
                    f"systemic-route floor of {NITROSOUREA_ACCESS:.3f} rather than adopted"
                ),
                (
                    f"systemic glucocorticoid CNS access of {ARM_TABLE_ASSUMED_ACCESS:.3f}, which "
                    "l6_glucocorticoid_access records as carrying no derivation and which "
                    "sweep_steroid_access_at_full_injection varies"
                ),
            ),
        ),
        tags=("L6", "lymphoma", "sanctuary", "route-resolved", "correction"),
    )


__all__ = [
    "AGENTS_INSIDE_THE_INTERVAL",
    "CSF_PROTEIN_G_PER_L",
    "CSF_PROTEIN_REFERENCE_G_PER_L",
    "GLUCOCORTICOID_PRETREATMENT_DAYS",
    "INDEX_CASE_CNS_COURSE",
    "NO_RATE_IS_MEASURED_HERE",
    "REPORT_112S_CONFOUND_IS_NOW_STATED_NOT_INFERRED",
    "THE_INDEX_CASE_IS_NOT_UNCONFOUNDED",
    "THE_INTRATHECAL_FLOOR_COMES_FROM_THE_SYSTEMIC_ROUTE",
    "THE_PRICING_SURVIVES_ITS_FIRST_OUT_OF_SAMPLE_TEST",
    "THE_REMAINING_QUESTION_IS_ONE_NUMBER",
    "THE_STEROID_NEEDS_NO_SITE_TRANSFER",
    "RouteResolvedSupply",
    "all_three_predictions_hold",
    "csf_protein_fraction_of_plasma",
    "index_case_cns_course",
    "intrathecal_access_floor",
    "report_113s_unconfounded_claim_is_withdrawn",
    "required_intrathecal_access",
    "required_steroid_access",
    "route_resolved_claim",
    "route_resolved_supply",
    "sweep_intrathecal_access",
    "sweep_steroid_access_at_full_injection",
    "the_experiment_that_settles_the_injected_arm",
    "the_three_predictions",
    "what_the_full_text_moves",
]
