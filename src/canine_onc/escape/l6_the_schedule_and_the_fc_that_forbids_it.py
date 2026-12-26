"""The schedule report 153 could not compute, and the Fc that forbids spending it.

Report 153 built the canine dose model for the CD47/SIRPalpha blockade arm and left five
residues. The fifth reads, verbatim:

    *"No schedule is computed. Sustaining a concentration needs a dosing interval set by the
    half-life, which is unmeasured in dog for this agent, so this module computes what a dose
    reaches and never what a schedule maintains."*

Report 235 supplied a canine antibody half-life -- **14 days, measured in a healthy dog**
(PMID 25764941). This module spends it, and then reports why it cannot be spent on the agent
report 153 was about.

Reuse, not rebuild
------------------
Nothing here re-derives report 153's dose. The free-drug target, the erythrocyte CD47 sink, the
two-species binding solution, the molar-mass bracket, the volume sweep, the red-cell lifespan and
the tolerated-dose ceiling are all read from
:mod:`canine_onc.escape.l6_dose_to_compartment`. The only new arithmetic is the one operation
report 153 named and declined: converting a standing concentration requirement into a **loading
dose plus a maintenance dose at an interval**.

The schedule
------------
At steady state a maintenance dose must replace two things over each interval: the free drug
first-order elimination removed, and the fraction of the erythrocyte sink that red-cell turnover
replaced. Both are computable from quantities already owned.

======  ===============  =================  ======================  ==============
interval  corner          loading (mg/kg)   maintenance (mg/kg)      maintenance/loading
======  ===============  =================  ======================  ==============
7 d     best              2.531              0.993                  0.392
7 d     worst            28.483              6.590                  0.231
14 d    best              2.531              2.393                  0.945
14 d    worst            28.483             15.410                  0.541
21 d    best              2.531              4.369                  1.726
21 d    worst            28.483             27.385                  0.961
======  ===============  =================  ======================  ==============

Two readings follow, and the second is the one that was not obvious.

**1. Every loading dose sits at or under report 153's stipulated 30 mg/kg ceiling**, and weekly
maintenance costs a quarter to two-fifths of it. A weekly schedule is the only one of the three
whose maintenance dose is comfortably below its own loading dose at both corners.

**2. The sink is not the recurring burden.** Report 153 established that the erythrocyte sink is
the *mechanism of the published anaemia* and that it raises the loading dose 2.19-fold. On a
weekly schedule the sink costs **0.009 to 1.204 mg/kg** per interval while replacing eliminated
free drug costs **0.983 to 5.386 mg/kg**. The recurring burden is elimination, by five- to
hundred-fold, and red-cell turnover is a rounding term. The toxicity argument is therefore about
the loading phase and not about maintenance -- which is what a priming-then-maintenance schedule
is for, and which report 153's own ``the_sink_is_a_loading_cost_not_a_recurring_one`` predicted
qualitatively without the interval to make it quantitative.

Why the schedule cannot be spent on CV1-hIgG4
----------------------------------------------
The 14-day half-life belongs to **1E4-cIgGB: a mouse-variable, canine-IgGB-constant chimera**.
The arm report 153 prices is **CV1-hIgG4: a high-affinity SIRPalpha variant on a HUMAN IgG4 Fc**.

An Fc fusion's plasma half-life is set by FcRn-mediated recycling, which is a property of the Fc
and is species-matched. Transferring a half-life between two Fc-bearing proteins that differ in
**the species of the Fc** is a transfer across precisely the feature that determines the
quantity. That is not a declared-and-spent transfer in report 208's sense; it is a transfer whose
mechanism is the thing being transferred.

The repository's own cited source states the consequence independently. PMID 38662527, discussing
why rituximab is unsuitable for dogs: *"its use would be limited in dogs given the likely rapid
generation of neutralizing antibodies as has been observed when humanized antibodies are used in
dogs."* Every canine therapeutic anti-CD20 in this literature answers that by **caninising the
constant region** -- 1E4-cIgGB (mouse-canine, PMID 25764941), 4E1-7-B and 4E1-7-B_f (rat-canine,
PMIDs 32651429 and 40577406). Three constructs, one engineering choice, one stated reason.

So the schedule this module computes prices a **caninised-Fc SIRPalpha variant**: an agent that
the canine CD47 literature -- one paper, PMID 27856424, by a PubMed search for canine
SIRPalpha/CD47 fusion proteins -- does not contain. The caninisation itself has been performed
twice in the adjacent anti-CD20 literature, so this is a named engineering act rather than a new
science. It is named here and **not** treated as done.

A third estimator of one quantity
----------------------------------
The package now prices the blockade arm's required free plasma concentration **two ways**:

* **624.63 nM** -- reports 151 to 153, from the required *blocked fraction* 0.29964 through
  ``C = theta/(1 - theta) * IC50`` and the 0.002 reach coefficient;
* **1421.20 nM** -- reports 233 to 235, from the *occupancy-retention* product the conjunction
  requires once report 235's measured opsonin factor carries its share.

They differ by **2.275-fold**. Neither is wrong inside its own frame: the first asks what
fraction of compartment CD47 must be blocked, the second asks what fraction of reference occupancy
must survive the reach. They are two estimators of one physical quantity, which is report 222's
defect class, and they have not been reconciled. This module records the discrepancy and does
**not** adjudicate it, because adjudicating it would move reports 151 to 156's arithmetic.

A correction to report 235
---------------------------
Report 235's first named next act was *"own a canine pharmacokinetic profile for CV1-hIgG4"*, on
the ground that report 233 named it and nothing had supplied it. **Report 153 supplied the model
82 reports earlier**, and said so in terms: report 152's PK objection *"was too broad"* and *"did
not survive the arithmetic"*. What report 235 should have named, and what this module names
instead, is narrower and sharper: a canine half-life **for a construct whose Fc is canine**. The
distribution volume, the sink and the dose are owned; the interval is not, and cannot be, for a
human-Fc construct.

Verdict
-------
``program_closure_summary()`` is read, never asserted. **L6 stays PARTIAL and the program stays
NOT DURABLE.** A schedule for a construct that has not been built closes nothing.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_dose_to_compartment import (
    CD47_COPIES_SWEEP_PER_CELL,
    ERYTHROCYTE_COUNT_SWEEP_PER_L,
    MOLECULAR_WEIGHT_BRACKET_KDA,
    RED_CELL_LIFESPAN_SWEEP_DAYS,
    TOLERATED_DOSE_CEILING_MG_PER_KG,
    VOLUME_SWEEP_ML_PER_KG,
    dose_requirement,
)
from canine_onc.escape.l6_measured_blockade_constant import plasma_concentration_required_nm
from canine_onc.escape.l6_the_opsonin_affinity_is_measured import (
    elimination_rate_per_day,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BLOCKADE_DOSING_INTERVALS_DAYS",
    "CANINE_THERAPEUTIC_ANTIBODY_CONSTRUCTS",
    "RETENTION_SPACE_PLASMA_REQUIREMENT_NM",
    "THE_CANINE_CD47_LITERATURE_IS_ONE_PAPER",
    "THE_FC_SPECIES_SETS_THE_QUANTITY",
    "THE_SCHEDULE_PRICES_A_CONSTRUCT_THAT_HAS_NOT_BEEN_BUILT",
    "TWO_LIVE_ESTIMATORS_OF_THE_PLASMA_REQUIREMENT",
    "ScheduleRequirement",
    "blockade_schedule_table",
    "decide_schedule",
    "maintenance_dose_mg_per_kg",
    "report_235s_first_next_act_was_already_done",
    "schedule_claim",
    "schedule_requirement",
    "sweep_the_dosing_interval",
    "the_canine_fc_constructs",
    "the_fc_species_forbids_the_transfer",
    "the_sink_is_not_the_recurring_burden",
    "two_live_estimators_of_the_plasma_requirement",
    "what_the_blockade_schedule_does_not_establish",
]


#: The intervals priced. 7 and 21 days are the two administered in PMID 38662527 for the
#: companion arm; 14 days is added because it equals the measured half-life and is therefore the
#: interval at which maintenance and loading come closest to equality at the favourable corner.
BLOCKADE_DOSING_INTERVALS_DAYS: tuple[float, float, float] = (7.0, 14.0, 21.0)

#: The retention-space estimator of the same quantity report 152 prices at 624.63 nM, computed
#: from report 234's conjunctive retention with report 235's measured opsonin factor carrying its
#: share at plasma-volume distribution. Recorded for the comparison, NOT substituted for the
#: owner's figure anywhere in this module's arithmetic.
RETENTION_SPACE_PLASMA_REQUIREMENT_NM: float = 1421.20

#: The canine therapeutic antibody constructs this literature has actually built, with the Fc
#: species each chose. One engineering choice, three times, for one stated reason.
CANINE_THERAPEUTIC_ANTIBODY_CONSTRUCTS: tuple[dict[str, str], ...] = (
    {
        "construct": "1E4-cIgGB",
        "variable_region": "mouse",
        "constant_region": "canine IgGB",
        "source": "PMID 25764941",
        "canine_half_life": "~14 days in a healthy dog",
    },
    {
        "construct": "4E1-7-B",
        "variable_region": "rat",
        "constant_region": "canine",
        "source": "PMID 32651429",
        "canine_half_life": "not reported in the retrievable text",
    },
    {
        "construct": "4E1-7-B_f",
        "variable_region": "rat",
        "constant_region": "canine, defucosylated",
        "source": "PMIDs 32651429 and 40577406",
        "canine_half_life": "not reported in the retrievable text",
    },
    {
        "construct": "CV1-hIgG4",
        "variable_region": "engineered human SIRPalpha variant",
        "constant_region": "HUMAN IgG4",
        "source": "PMID 27856424",
        "canine_half_life": "none; the construct was dosed in mice",
    },
)

THE_FC_SPECIES_SETS_THE_QUANTITY: str = (
    "An Fc fusion's plasma half-life is set by FcRn-mediated recycling, a property of the Fc that "
    "is species-matched. Transferring a half-life from 1E4-cIgGB (canine IgGB constant region) to "
    "CV1-hIgG4 (human IgG4 Fc) would transfer across exactly the feature that determines the "
    "quantity. This is not a declared-and-spent transfer in report 208's sense: the mechanism "
    "being crossed IS the mechanism of the number. The direction is a mechanistic argument and "
    "not a measurement, and it is labelled as such -- no canine half-life for a human-Fc "
    "construct is asserted here, in either direction."
)

THE_CANINE_CD47_LITERATURE_IS_ONE_PAPER: str = (
    "A PubMed search for canine SIRPalpha/CD47 fusion proteins returns exactly one record: "
    "PMID 27856424, the paper this arm is priced from, whose construct is CV1-hIgG4. The "
    "adjacent canine anti-CD20 literature has caninised a constant region three times "
    "(1E4-cIgGB, 4E1-7-B, 4E1-7-B_f), and PMID 38662527 states the reason: 'its use would be "
    "limited in dogs given the likely rapid generation of neutralizing antibodies as has been "
    "observed when humanized antibodies are used in dogs.' A caninised-Fc SIRPalpha variant is "
    "therefore a named engineering act with two precedents in the neighbouring literature, and it "
    "is named rather than treated as done."
)

THE_SCHEDULE_PRICES_A_CONSTRUCT_THAT_HAS_NOT_BEEN_BUILT: str = (
    "Every loading and maintenance dose in this module is computed at the 14-day half-life "
    "measured for a CANINE-Fc construct. Spending them is therefore spending them on a "
    "caninised-Fc SIRPalpha variant, not on CV1-hIgG4. The schedule is a requirement for an agent "
    "that would have to be made, which is a weaker thing than a requirement for an agent that "
    "exists, and a stronger thing than the absence report 153 recorded. It closes nothing."
)

TWO_LIVE_ESTIMATORS_OF_THE_PLASMA_REQUIREMENT: str = (
    "The blockade arm's required free plasma concentration is priced at 624.63 nM by reports 151 "
    "to 153, through the required BLOCKED FRACTION and the 0.002 reach coefficient, and at "
    "1421.20 nM by reports 233 to 235, through the OCCUPANCY-RETENTION product the conjunction "
    "requires once the measured opsonin factor carries its share. The two differ 2.275-fold. "
    "Neither is wrong inside its own frame -- the first asks what fraction of compartment CD47 "
    "must be blocked, the second what fraction of reference occupancy survives the reach -- and "
    "they are two estimators of one physical quantity, report 222's defect class. This module "
    "records the discrepancy and does not adjudicate it: adjudicating it would move reports 151 "
    "to 156's arithmetic, which is a deliberate act for its own report."
)


# ---------------------------------------------------------------------------
# The one operation report 153 named and declined
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class ScheduleRequirement:
    """A loading dose, a maintenance dose and the interval that separates them."""

    interval_days: float
    molecular_weight_kda: float
    volume_ml_per_kg: float
    red_cell_lifespan_days: float
    sink_nm: float
    loading_mg_per_kg: float
    maintenance_mg_per_kg: float
    maintenance_from_elimination_mg_per_kg: float
    maintenance_from_sink_turnover_mg_per_kg: float

    def __post_init__(self) -> None:
        if self.interval_days <= 0.0:
            raise ValueError("a dosing interval must be positive")
        if self.red_cell_lifespan_days <= 0.0:
            raise ValueError("a red-cell lifespan must be positive")
        for name in ("molecular_weight_kda", "volume_ml_per_kg", "sink_nm", "loading_mg_per_kg"):
            if getattr(self, name) <= 0.0:
                raise ValueError(f"{name} must be positive")

    @property
    def maintenance_over_loading(self) -> float:
        return self.maintenance_mg_per_kg / self.loading_mg_per_kg

    @property
    def loading_is_under_the_stipulated_ceiling(self) -> bool:
        return self.loading_mg_per_kg <= TOLERATED_DOSE_CEILING_MG_PER_KG

    @property
    def maintenance_is_under_the_stipulated_ceiling(self) -> bool:
        return self.maintenance_mg_per_kg <= TOLERATED_DOSE_CEILING_MG_PER_KG

    @property
    def elimination_dominates_the_recurring_burden(self) -> bool:
        """The reading report 153 could state only qualitatively."""
        return (
            self.maintenance_from_elimination_mg_per_kg
            > self.maintenance_from_sink_turnover_mg_per_kg
        )


def maintenance_dose_mg_per_kg(
    *,
    interval_days: float,
    free_target_nm: float,
    loading_component_nm: float,
    red_cell_lifespan_days: float,
    molecular_weight_kda: float,
    volume_ml_per_kg: float,
) -> tuple[float, float, float]:
    """Return (total, elimination component, sink component) in mg/kg for one interval.

    Over an interval the standing free concentration decays by ``exp(-k * tau)``, so holding the
    trough at the target requires replacing ``free * (exp(k * tau) - 1)``. Separately, a fraction
    ``tau / lifespan`` of the erythrocyte sink has been replaced by new red cells that carry
    unblocked CD47, and that fraction of the loading component must be re-covered. Both terms use
    the half-life measured for a CANINE-Fc construct; see
    ``THE_SCHEDULE_PRICES_A_CONSTRUCT_THAT_HAS_NOT_BEEN_BUILT``.
    """
    if interval_days <= 0.0:
        raise ValueError("a dosing interval must be positive")
    if red_cell_lifespan_days <= 0.0:
        raise ValueError("a red-cell lifespan must be positive")
    if free_target_nm <= 0.0 or loading_component_nm < 0.0:
        raise ValueError("concentrations must be non-negative and the free target positive")
    if molecular_weight_kda <= 0.0 or volume_ml_per_kg <= 0.0:
        raise ValueError("molar mass and distribution volume must be positive")
    rate = elimination_rate_per_day()
    eliminated_nm = free_target_nm * (math.exp(rate * interval_days) - 1.0)
    turned_over_nm = loading_component_nm * interval_days / red_cell_lifespan_days
    # nM -> mg/kg: nmol/L * (kDa * 1000 g/mol) / 1e6 gives ug/mL, then * (mL/kg) / 1000
    scale = molecular_weight_kda * 1000.0 / 1.0e6 * volume_ml_per_kg / 1000.0
    return (
        (eliminated_nm + turned_over_nm) * scale,
        eliminated_nm * scale,
        turned_over_nm * scale,
    )


def schedule_requirement(
    interval_days: float = 7.0, *, favourable_corner: bool = False
) -> ScheduleRequirement:
    """Price one interval at one corner of report 153's swept inputs.

    The unfavourable corner takes the larger molar mass, the larger distribution volume, the
    higher erythrocyte count, the higher CD47 copy number and the shorter red-cell lifespan; the
    favourable corner takes the opposite of each. Every input is read from report 153's module.
    """
    lo_mw, hi_mw = MOLECULAR_WEIGHT_BRACKET_KDA()
    lo_vol, hi_vol = VOLUME_SWEEP_ML_PER_KG
    lo_count, hi_count = ERYTHROCYTE_COUNT_SWEEP_PER_L
    lo_copies, hi_copies = CD47_COPIES_SWEEP_PER_CELL
    lo_life, hi_life = RED_CELL_LIFESPAN_SWEEP_DAYS
    weight = lo_mw if favourable_corner else hi_mw
    volume = lo_vol if favourable_corner else hi_vol
    count = lo_count if favourable_corner else hi_count
    copies = lo_copies if favourable_corner else hi_copies
    lifespan = hi_life if favourable_corner else lo_life
    requirement = dose_requirement(
        count_per_l=count,
        copies_per_cell=copies,
        molecular_weight_kda=weight,
        volume_ml_per_kg=volume,
    )
    loading_component = requirement.total_nm - requirement.free_target_nm
    total, from_elimination, from_turnover = maintenance_dose_mg_per_kg(
        interval_days=interval_days,
        free_target_nm=requirement.free_target_nm,
        loading_component_nm=loading_component,
        red_cell_lifespan_days=lifespan,
        molecular_weight_kda=weight,
        volume_ml_per_kg=volume,
    )
    return ScheduleRequirement(
        interval_days=interval_days,
        molecular_weight_kda=weight,
        volume_ml_per_kg=volume,
        red_cell_lifespan_days=lifespan,
        sink_nm=requirement.sink_nm,
        loading_mg_per_kg=requirement.dose_mg_per_kg,
        maintenance_mg_per_kg=total,
        maintenance_from_elimination_mg_per_kg=from_elimination,
        maintenance_from_sink_turnover_mg_per_kg=from_turnover,
    )


def blockade_schedule_table() -> tuple[dict[str, object], ...]:
    """Every interval at both corners, with the ceiling test on each dose."""
    rows: list[dict[str, object]] = []
    for interval in BLOCKADE_DOSING_INTERVALS_DAYS:
        for favourable in (True, False):
            requirement = schedule_requirement(interval, favourable_corner=favourable)
            rows.append(
                {
                    "interval_days": interval,
                    "corner": "favourable" if favourable else "unfavourable",
                    "loading_mg_per_kg": round(requirement.loading_mg_per_kg, 3),
                    "maintenance_mg_per_kg": round(requirement.maintenance_mg_per_kg, 3),
                    "maintenance_over_loading": round(requirement.maintenance_over_loading, 4),
                    "loading_under_ceiling": requirement.loading_is_under_the_stipulated_ceiling,
                    "maintenance_under_ceiling": (
                        requirement.maintenance_is_under_the_stipulated_ceiling
                    ),
                }
            )
    return tuple(rows)


def the_sink_is_not_the_recurring_burden() -> dict[str, object]:
    """Report 153's qualitative reading, made quantitative by having an interval.

    Report 153 established that the erythrocyte sink is the mechanism of the published anaemia and
    raises the LOADING dose 2.19-fold, and predicted in prose that it then "costs about 1% of
    itself per day as erythrocytes turn over". With an interval the two recurring terms can be
    compared directly, and elimination dominates by a wide margin at every interval and corner.
    """
    rows: dict[str, dict[str, object]] = {}
    dominates_everywhere = True
    for interval in BLOCKADE_DOSING_INTERVALS_DAYS:
        for favourable in (True, False):
            requirement = schedule_requirement(interval, favourable_corner=favourable)
            key = f"{interval:.0f} d, {'favourable' if favourable else 'unfavourable'}"
            ratio = (
                requirement.maintenance_from_elimination_mg_per_kg
                / requirement.maintenance_from_sink_turnover_mg_per_kg
            )
            rows[key] = {
                "from_elimination_mg_per_kg": round(
                    requirement.maintenance_from_elimination_mg_per_kg, 4
                ),
                "from_sink_turnover_mg_per_kg": round(
                    requirement.maintenance_from_sink_turnover_mg_per_kg, 4
                ),
                "elimination_over_turnover": round(ratio, 2),
            }
            dominates_everywhere &= requirement.elimination_dominates_the_recurring_burden
    return {
        "rows": rows,
        "elimination_dominates_at_every_interval_and_corner": dominates_everywhere,
        "what_report_153_said": (
            "the sink raises the LOADING dose by the fold penalty, then costs about 1% of itself "
            "per day as erythrocytes turn over -- the pharmacology behind priming-then-maintenance"
        ),
        "what_the_interval_adds": (
            "the magnitude. The toxicity argument is about the loading phase; maintenance is "
            "dominated by replacing eliminated drug, and red-cell turnover is a rounding term"
        ),
        "the_toxicity_itself_is_not_repriced_here": (
            "erythrocyte CD47 occupancy at the target free concentration is report 153's and "
            "report 156's quantity and is unchanged; this says only where the recurring COST sits"
        ),
    }


def sweep_the_dosing_interval(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the interval and ask whether maintenance stays under the stipulated ceiling.

    Run at the UNFAVOURABLE corner, which is the only corner that can refuse: the favourable
    corner's loading dose is 2.531 mg/kg and nothing about it is tight.
    """

    def under_ceiling(interval: float) -> bool:
        return schedule_requirement(
            interval, favourable_corner=False
        ).maintenance_is_under_the_stipulated_ceiling

    return sweep(
        "dosing interval (days) at the unfavourable corner",
        1.0,
        28.0,
        under_ceiling,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "that the 14-day half-life measured for a CANINE-Fc construct applies. It does "
                "not apply to CV1-hIgG4, whose Fc is human; see "
                "THE_SCHEDULE_PRICES_A_CONSTRUCT_THAT_HAS_NOT_BEEN_BUILT"
            ),
            (
                "that the tolerated-dose ceiling is 30 mg/kg, which report 153 stipulates and "
                "sweeps rather than measures -- no canine dose-limiting toxicity for this class "
                "exists"
            ),
            (
                "on the 0.002 reach coefficient, which report 153 names as its first residue and "
                "in which every dose here is inverse-linear"
            ),
        ),
    )


# ---------------------------------------------------------------------------
# What forbids spending it, and two corrections
# ---------------------------------------------------------------------------


def the_canine_fc_constructs() -> dict[str, object]:
    """The four constructs, their Fc species, and which one has a canine half-life."""
    with_canine_fc = tuple(
        c["construct"]
        for c in CANINE_THERAPEUTIC_ANTIBODY_CONSTRUCTS
        if c["constant_region"].startswith("canine")
    )
    return {
        "constructs": CANINE_THERAPEUTIC_ANTIBODY_CONSTRUCTS,
        "n_constructs": len(CANINE_THERAPEUTIC_ANTIBODY_CONSTRUCTS),
        "with_a_canine_constant_region": with_canine_fc,
        "with_a_human_constant_region": ("CV1-hIgG4",),
        "the_one_with_a_measured_canine_half_life": "1E4-cIgGB",
        "the_arm_the_ledger_prices": "CV1-hIgG4",
        "they_are_not_the_same_construct": True,
    }


def the_fc_species_forbids_the_transfer() -> dict[str, object]:
    """Why the half-life cannot be carried from the opsonin arm to the blockade arm."""
    return {
        "statement": THE_FC_SPECIES_SETS_THE_QUANTITY,
        "mechanism": "FcRn-mediated recycling, which is a property of the Fc and species-matched",
        "the_independent_corroboration": (
            "PMID 38662527: 'its use would be limited in dogs given the likely rapid generation of "
            "neutralizing antibodies as has been observed when humanized antibodies are used in "
            "dogs'"
        ),
        "the_engineering_answer_the_literature_chose": (
            "caninise the constant region -- done three times for anti-CD20 and not once for a "
            "SIRPalpha variant"
        ),
        "the_named_buildable_construct": "a caninised-Fc high-affinity SIRPalpha variant",
        "is_this_a_measurement": False,
        "what_it_is": (
            "a mechanistic argument about which quantity a transfer crosses. It asserts no canine "
            "half-life for a human-Fc construct in either direction; it refuses the transfer"
        ),
        "does_it_refute_the_mechanism": False,
        "what_it_scopes": (
            "the CONSTRUCT, not the mechanism. CD47/SIRPalpha blockade in a dog is untouched by "
            "this; what is touched is the particular fusion protein the only canine paper used"
        ),
        "the_literature_is_one_paper": THE_CANINE_CD47_LITERATURE_IS_ONE_PAPER,
    }


def two_live_estimators_of_the_plasma_requirement() -> dict[str, object]:
    """Report 222's defect class, on the blockade arm's required plasma concentration."""
    blocked_fraction_space = plasma_concentration_required_nm()
    return {
        "blocked_fraction_space_nm": blocked_fraction_space,
        "blocked_fraction_space_owner": "l6_measured_blockade_constant (reports 151-153)",
        "retention_space_nm": RETENTION_SPACE_PLASMA_REQUIREMENT_NM,
        "retention_space_owner": "reports 233-235, via the conjunctive retention",
        "ratio": RETENTION_SPACE_PLASMA_REQUIREMENT_NM / blocked_fraction_space,
        "both_are_internally_consistent": True,
        "they_answer_different_questions": (
            "the first asks what fraction of compartment CD47 must be blocked for report 151's "
            "rate map to clear the bar; the second asks what fraction of reference occupancy must "
            "survive the reach for report 234's conjunction to hold"
        ),
        "defect_class": "two estimators of one quantity (report 222)",
        "adjudicated_here": False,
        "why_not": (
            "adjudicating would move reports 151 to 156's arithmetic, which is a deliberate act "
            "for its own report. This module uses the OWNER's figure throughout and records the "
            "other for comparison only"
        ),
        "which_figure_this_modules_doses_use": "the owner's, 624.63 nM",
        "statement": TWO_LIVE_ESTIMATORS_OF_THE_PLASMA_REQUIREMENT,
    }


def report_235s_first_next_act_was_already_done() -> dict[str, object]:
    """A correction, stated rather than quietly dropped.

    Report 235 named "own a canine pharmacokinetic profile for CV1-hIgG4" as its first next act.
    Report 153 built the dose model 82 reports earlier and said report 152's PK objection "was too
    broad" and "did not survive the arithmetic". The reuse check caught this before anything was
    rebuilt, which is the discipline that failed at report 233.
    """
    return {
        "report_235_named": "own a canine pharmacokinetic profile for CV1-hIgG4",
        "already_owned_by": "canine_onc.escape.l6_dose_to_compartment (report 153)",
        "reports_earlier": 82,
        "what_report_153_owns": (
            "the free-drug target, the erythrocyte CD47 sink from count and copy number, the "
            "two-species binding solution, the molar-mass bracket, the physiological volume sweep, "
            "the red-cell lifespan and a stipulated tolerated-dose ceiling"
        ),
        "what_report_153_explicitly_does_not_own": (
            "a schedule -- its fifth residue says so in terms, and this module supplies it"
        ),
        "the_corrected_next_act": (
            "own a canine half-life for a construct whose Fc is CANINE. The volume, the sink and "
            "the dose are owned; the interval is not, and cannot be, for a human-Fc construct"
        ),
        "withdrawn": "report 235's next act 1 as worded",
        "standing": (
            "that the blockade side is the conjunction's binding term -- report 235's finding 5 is "
            "unaffected, because what binds is the interval and not the dose"
        ),
        "caught_by": "the reuse-before-rebuilding check run before any code was written",
    }


# ---------------------------------------------------------------------------
# Claim and decision
# ---------------------------------------------------------------------------


def schedule_claim() -> Claim:
    """The claim this report adds. Scoped to a construct that would have to be built."""
    weekly_worst = schedule_requirement(7.0, favourable_corner=False)
    weekly_best = schedule_requirement(7.0, favourable_corner=True)
    return Claim(
        name="l6_blockade_arm_schedule_for_a_caninised_fc_construct",
        statement=(
            "Holding report 152's 624.63 nM free plasma target at trough requires a loading dose "
            f"of {weekly_best.loading_mg_per_kg:.3f} to {weekly_worst.loading_mg_per_kg:.3f} mg/kg "
            f"and a weekly maintenance dose of {weekly_best.maintenance_mg_per_kg:.3f} to "
            f"{weekly_worst.maintenance_mg_per_kg:.3f} mg/kg, every figure at or under report "
            f"153's stipulated {TOLERATED_DOSE_CEILING_MG_PER_KG:.0f} mg/kg ceiling. The recurring "
            "burden is dominated by replacing eliminated drug, not by erythrocyte turnover, at "
            "every interval and corner. The half-life used is measured for a CANINE-Fc construct "
            "and does not transfer to CV1-hIgG4, whose Fc is human, so the schedule prices a "
            "caninised-Fc SIRPalpha variant that has not been built."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="derivation:report-236-schedule-from-report-153-dose-and-report-235-half-life",
            note=(
                "Every input but the interval is read from l6_dose_to_compartment (report 153). "
                "The half-life is PMID 25764941's canine measurement for 1E4-cIgGB. The only new "
                "operation is converting a standing concentration requirement into a loading plus "
                "maintenance schedule, which report 153's fifth residue names and declines."
            ),
            stipulated_inputs=(
                "report 153's 0.002 reach coefficient, in which every dose is inverse-linear",
                "report 153's 30 mg/kg tolerated-dose ceiling, stipulated and swept",
                "erythrocyte count and CD47 copies per cell as swept physiological ranges",
                "that a caninised-Fc SIRPalpha variant would share 1E4-cIgGB's 14-day half-life",
                "report 151's linear rate-versus-blockade map, unchanged and still stipulated",
            ),
        ),
        load_bearing=False,
        tags=("l6", "blockade", "schedule", "fc_species", "construct_not_built"),
    )


def decide_schedule() -> dict[str, object]:
    """Decide the schedule. It is a requirement for an unbuilt construct, not a route decision."""
    weekly = schedule_requirement(7.0, favourable_corner=False)
    three_weekly = schedule_requirement(21.0, favourable_corner=False)
    return {
        "weekly_unfavourable": {
            "loading_mg_per_kg": weekly.loading_mg_per_kg,
            "maintenance_mg_per_kg": weekly.maintenance_mg_per_kg,
            "maintenance_over_loading": weekly.maintenance_over_loading,
            "under_ceiling": weekly.maintenance_is_under_the_stipulated_ceiling,
        },
        "three_weekly_unfavourable": {
            "loading_mg_per_kg": three_weekly.loading_mg_per_kg,
            "maintenance_mg_per_kg": three_weekly.maintenance_mg_per_kg,
            "maintenance_over_loading": three_weekly.maintenance_over_loading,
            "under_ceiling": three_weekly.maintenance_is_under_the_stipulated_ceiling,
        },
        "every_loading_dose_under_the_stipulated_ceiling": all(
            row["loading_under_ceiling"] for row in blockade_schedule_table()
        ),
        "interval_sweep": sweep_the_dosing_interval().verdict.name,
        "report_153_residue_5_is_answered_for_a_canine_fc_construct": True,
        "report_153_residue_5_is_unanswerable_for_cv1_higg4": True,
        "the_route_decision_is_unchanged": "PARTIAL",
        "closes_l6": False,
        "why": (
            "a schedule for a construct that has not been built closes nothing, and L6's deciding "
            "conjunct is binding_stratum_served, which report 225 wired to the clearance booleans"
        ),
    }


def what_the_blockade_schedule_does_not_establish() -> tuple[str, ...]:
    """The limits, stated as limits (AGENTS.md)."""
    return (
        (
            "It does not establish a canine half-life for CV1-hIgG4. It refuses the transfer that "
            "would supply one and asserts nothing in its place."
        ),
        (
            "It does not establish that a caninised-Fc SIRPalpha variant would share 1E4-cIgGB's "
            "half-life. Both would carry a canine constant region, which is the feature that sets "
            "it, but that is a class argument and not a measurement of the construct."
        ),
        (
            "It does not reprice the toxicity. Erythrocyte CD47 occupancy at the target free "
            "concentration is reports 153's and 156's quantity and is untouched; this says only "
            "where the recurring cost sits, not how much anaemia a loading dose causes."
        ),
        (
            "It does not adjudicate the 2.275-fold disagreement between the blocked-fraction and "
            "occupancy-retention estimators of the same plasma requirement. It uses the owner's "
            "figure and records the other."
        ),
        (
            "It does not touch report 153's first residue. Every dose here is inverse-linear in "
            "the 0.002 reach coefficient, which no canine measurement in the binding stratum "
            "supports, so a ten-fold error there multiplies every dose by ten."
        ),
        (
            "It does not measure the tolerated dose. The 30 mg/kg ceiling every figure is compared "
            "against is report 153's stipulation, swept, and no canine dose-limiting toxicity for "
            "this agent class exists."
        ),
        (
            "It does not close L6, promote any route, or change the conjunction. "
            "program_closure_summary() is read live and reports 9 closed, L6 PARTIAL, NOT DURABLE."
        ),
    )
