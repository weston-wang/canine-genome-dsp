"""The arm the census could not see, because it enumerated ways to DIE.

Report 093's unpriced-arm census concluded:

    "**No unpriced arm class supplies the ~0.04/day of full-coverage MOMP-independent kill
    that L4, L6 and L7 need.** ... none is available to price now."

It reached that by enumerating MOMP-independent **death modalities** -- ferroptosis,
necroptosis, pyroptosis, complement/MAC, T-cell cytotoxicity, mitotic catastrophe,
hyperthermia, oncolytic lysis, lysosomal membrane permeabilisation -- and asking of each
whether it is coverage-complete and whether canine lymphoma data exist.

**Phagocytosis is not in that table, and it was never ruled out: it was never enumerated.**
The structural reason is worth stating, because it generalises. The census asked *"how can
this cell be made to die?"* A phagocyte does not make the target die. It **removes** the
target: engulfment, phagolysosomal acidification and proteolysis destroy a cell that never
runs a death programme of its own. A taxonomy of death modalities has no row for it, so no
amount of care inside that taxonomy would have found it.

Worse -- or better, as a lesson -- this platform already knew the axis existed. Report 007
inventoried the sibling branch's escape sweep and recorded **"CD47/SIRPalpha"** among the
enumerated escape routes. The escape taxonomy named the "don't eat me" checkpoint as a way
tumours survive; the arm catalogue never asked what blocking it would do. **The two lists
were never cross-walked.** Every escape that is an inhibitory signal has a blocking agent as
its therapeutic inverse, and an arm census built by drug class will miss all of them.

What is actually measured
-------------------------
Weiskopf, Anderson, Ito et al., *Cancer Immunol Res* 2016 (PMID 27856424) is not a transfer
candidate looking for a canine analogue. It is canine work:

* The **canine** CD47/SIRPalpha axis is conserved biochemically and functionally; high-affinity
  SIRPalpha variants were engineered to antagonise **canine** CD47.
* **Canine** macrophages, differentiated from the monocytes of three healthy dogs in autologous
  serum, phagocytose **canine** CLBL-1 DLBCL cells significantly more in the presence of
  CV1-hIgG4 than untreated. The effector is canine, not only the target.
* *In vivo*, NSG mice engrafted intravenously with 100,000 GFP-luciferase+ CLBL-1 cells and
  treated from 24 h with 250 ug CV1-hIgG4 daily for two weeks: **every control mouse progressed
  and required euthanasia, while 50% of treated mice had no evidence of disease at 200 days**
  (P = 0.002), with the other 50% showing delayed progression.

CLBL-1 is a canine **B-cell** lymphoma line, so unlike report 097's alimentary T-cell-like
lines this is the ledger's own disease rather than a lineage transfer.

The single-agent arm is what matters here
------------------------------------------
The paper's headline is the combination with caninised anti-CD20 (1E4-cIgGB), which cured
10/10 subcutaneous xenografts. **That result is useless to the route this module is aimed at**,
because an anti-CD20 opsonin is exactly what an antigen-negative escapee removes. The useful
experiment is the monotherapy arm: CV1-hIgG4 **alone**, no opsonising antibody, eradicating
disseminated canine lymphoma in half the animals. That is the arm whose coverage survives
``antigen_negative``.

The immunodeficient host cuts the opposite way from the usual complaint
------------------------------------------------------------------------
NSG mice lack T, B and NK cells. The reflex is to log that as a weakness. For *this* claim it
is the control: with no T-cell compartment, the measured effect **cannot** be the
antigen-presentation-then-T-cell-killing pathway that CD47 blockade also engages in
immunocompetent hosts -- and T-cell killing runs granzyme B through BID to MOMP, which is the
dependence L4 is defined by. The NSG result therefore isolates the macrophage-intrinsic,
MOMP-independent mechanism.

This is the exact mirror of what the census found for the second oncolytic: there, serial
sequencing suggested the canine VSV effect was *predominantly* a T-cell response, which would
have **removed** the arm from the coverage-complete column. Here the host's missing T cells
guarantee it cannot be.

What this module does and does not do
--------------------------------------
It derives a **net rate bracket**, not a point: the one quantity the experiment leaves free is
the fraction of the 100,000 intravenously injected cells that actually seeded, so the rate is
swept over that fraction rather than assigned. The end point is **extinction, not detection**:
treatment stopped at day 15 and no disease appeared by day 200, so in the cured animals no
clonogenic cell remained -- any survivor would have regrown within 200 days at the control
cohort's own observed pace.

It then reports **where the arm closes the corner that defeats five routes** (report 095's
``antigen_negative + quiescent + adherent``) as a boundary in the one trait retention that
mechanism does not pin -- how well a macrophage reaches a stroma-contacted lymphoma cell.

**It decides no route.** Route status is ``ClosureLedger``'s to set on graded evidence, and
the transfer axis here (canine target and canine effector in vitro, murine host in vivo) must
be graded, not waved past.
"""

from __future__ import annotations

import math
import random
import statistics
from dataclasses import dataclass

from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import TRAITS, Arm, state_kill_per_day
from canine_onc.escape.unpriced_arm_census import L4_GAP_PER_DAY, L6_L7_GAP_PER_DAY

__all__ = [
    "CD47_ENGRAFTED_CELLS",
    "CD47_FOLLOW_UP_DAYS",
    "CD47_TREATMENT_DAYS",
    "CENSUS_STATEMENT_CORRECTED",
    "CONTROL_MORBIDITY_DAYS",
    "CURED_FRACTION",
    "DISSEMINATION_DETECTION_FLOOR_CELLS",
    "DOUBLING_TIME_SWEEP_HOURS",
    "LETHAL_BURDEN_SWEEP",
    "SEEDING_FRACTION_SWEEP",
    "SHARED_CORNER_TRAITS",
    "SHARED_CORNER_WITHOUT_CD47_PER_DAY",
    "TAM_LOG_CONTRASTS",
    "CD47RateBracket",
    "cd47_arm",
    "corner_closes_above_adherent_retention",
    "joint_corner_monte_carlo",
    "net_rate_bracket",
    "phagocytosis_is_not_a_death_modality",
    "seeding_fraction_floor_from_control_kinetics",
    "the_census_enumerated_the_wrong_category",
    "the_deciding_quantity_is_now_named",
    "the_effector_is_measured_in_the_niche_and_polarised_the_wrong_way",
    "the_immunodeficient_host_is_the_control_not_the_flaw",
    "the_monotherapy_arm_is_the_load_bearing_one",
    "the_repolarising_partner_is_canine_tolerated_and_unpriceable",
    "what_the_arm_moves",
]

#: PMID 27856424: cells injected into the retro-orbital venous sinus in the disseminated model.
CD47_ENGRAFTED_CELLS: float = 100_000.0

#: Daily 250 ug CV1-hIgG4 from 24 h post-engraftment, continued for two weeks.
CD47_TREATMENT_DAYS: float = 14.0

#: "no evidence of disease even after 200 days" -- 185 days after treatment stopped.
CD47_FOLLOW_UP_DAYS: float = 200.0

#: 50% of CV1-hIgG4-treated mice; the remaining 50% showed delayed progression.
CURED_FRACTION: float = 0.50

#: The seeded fraction of the injected dose is the one quantity the experiment leaves free.
#: Swept over three orders of magnitude rather than assigned, in the platform's convention
#: that a sweep is the closure test and a picked value is not.
SEEDING_FRACTION_SWEEP: tuple[float, ...] = (1.0, 0.1, 0.01, 0.001)

#: Report 095: the corner at which L4, L5, L6, L7 and L8 all fail together.
SHARED_CORNER_TRAITS: tuple[str, ...] = ("antigen_negative", "quiescent", "adherent")

#: Report 095's measured value for the nine-arm program at that corner, MOMP retention 0.01.
SHARED_CORNER_WITHOUT_CD47_PER_DAY: float = 0.004339032633935281

#: "Three weeks post-engraftment, nearly all mice in the control group developed early
#: signs of morbidity" -- the control arm's own clock, which constrains the seeding fraction.
CONTROL_MORBIDITY_DAYS: float = 21.0

#: Physiologically admissible in-vivo doubling times for a lymphoma xenograft, in hours.
#: No mammalian tumour line doubles faster than about 12 h; canine lymphoma lines are
#: typically 24-48 h. Swept, not chosen.
DOUBLING_TIME_SWEEP_HOURS: tuple[float, float] = (12.0, 48.0)

#: Lethal systemic lymphoma burden in a ~25 g mouse, taken as 1-10% of body mass at
#: ~1e9 cells per gram. Swept, not chosen.
LETHAL_BURDEN_SWEEP: tuple[float, float] = (2.5e8, 2.5e9)

#: PMID 34438760, 25 dogs, canine NODAL lymphoma, macrophages counted in 10 high-power
#: fields per sample, Poisson GLM. Contrasts are on the LOG LINK, so exp() is a density ratio.
#: Only the contrasts are published as numbers; the absolute medians are in figures, so no
#: density per field is read off here.
TAM_LOG_CONTRASTS: dict[str, dict[str, float]] = {
    "Iba1_pan_macrophage": {"low_minus_high_grade": -0.399, "t_minus_b_cell": -0.370},
    "MAC387_recently_recruited": {"low_minus_high_grade": -0.782, "t_minus_b_cell": 0.877},
    "CD204_M2": {"low_minus_high_grade": -0.435, "t_minus_b_cell": -0.329},
    "CD163_M2": {"low_minus_high_grade": -0.557, "t_minus_b_cell": -0.190},
    "iNOS_M1": {"low_minus_high_grade": 0.383, "t_minus_b_cell": -0.892},
}

#: A burden below this is not the disseminated disease the experiment eradicated: in-vivo
#: luciferase detection needs on the order of 1e2 cells at a site, and bioluminescence
#: confirmed signal throughout the body. Below it the derived rate degenerates toward zero
#: -- report 067's unphysical lower-endpoint trap, which report 094 caught in report 059.
DISSEMINATION_DETECTION_FLOOR_CELLS: float = 100.0

#: The sentence this module corrects, quoted from ``unpriced_arm_census``.
CENSUS_STATEMENT_CORRECTED: str = (
    "No unpriced arm class supplies the ~0.04/day of full-coverage MOMP-independent kill "
    "that L4, L6 and L7 need."
)


@dataclass(frozen=True)
class CD47RateBracket:
    """One seeding fraction and the net rate the eradication implies at it."""

    seeding_fraction: float
    seeded_cells: float
    logs_cleared: float
    net_rate_per_day: float
    multiple_of_bar: float

    def __post_init__(self) -> None:
        if not 0.0 < self.seeding_fraction <= 1.0:
            raise ValueError("seeding fraction must lie in (0, 1]")
        if self.seeded_cells < 1.0:
            raise ValueError(
                f"seeding fraction {self.seeding_fraction} leaves {self.seeded_cells} cells, "
                "below one clonogenic cell; no eradication rate can be derived from a dose "
                "that did not establish disease"
            )
        if self.net_rate_per_day <= 0:
            raise ValueError("a derived net rate must be positive")


def net_rate_bracket(
    sweep: tuple[float, ...] = SEEDING_FRACTION_SWEEP,
) -> tuple[CD47RateBracket, ...]:
    """Net rate implied by eradication, swept over the unknown seeding fraction.

    The derivation is the platform's depth inversion run on an endpoint rather than a median:
    a burden of ``f * 100000`` cells reached **extinction** within the 14 treated days, so the
    net rate is at least ``ln(10) * log10(f * 100000) / 14``.

    Extinction, not detection, is the right end point here and the reason is the follow-up:
    treatment stopped on day 15 and no disease appeared by day 200, while every control animal
    progressed to euthanasia. A single surviving clonogenic cell would have regrown in 185
    untreated days at that pace.

    The result is a **net** rate -- kill minus the xenograft's own growth -- which is the same
    convention the oncolytic arm is priced in, and understates kill by exactly that growth.
    """
    out: list[CD47RateBracket] = []
    for f in sweep:
        seeded = f * CD47_ENGRAFTED_CELLS
        logs = math.log10(seeded)
        rate = math.log(10.0) * logs / CD47_TREATMENT_DAYS
        out.append(
            CD47RateBracket(
                seeding_fraction=f,
                seeded_cells=seeded,
                logs_cleared=logs,
                net_rate_per_day=rate,
                multiple_of_bar=rate / LYMPHOMA_BAR_PER_DAY,
            )
        )
    return tuple(out)


def seeding_fraction_floor_from_control_kinetics(
    *, doubling_time_hours: float, lethal_burden_cells: float
) -> dict[str, float | bool]:
    """The control arm constrains the one free parameter, so it is not free after all.

    The seeding fraction of an intravenous injection is unmeasured, and the derived net rate
    falls as it falls -- so a critic can always push the rate down by assuming almost nothing
    seeded. The control cohort forecloses that: **every untreated animal reached morbidity by
    about three weeks**, from the same 100,000-cell injection. A burden that never established
    cannot kill a mouse in 21 days.

    So for a given in-vivo doubling time and lethal burden,

    ``f * 100000 * exp(g * 21) >= N_lethal``

    which is a floor on ``f``. It is the opposite of a convenience: it is the control arm being
    used against the arm's own best case, and it removes the pessimistic corner rather than the
    optimistic one.
    """
    if doubling_time_hours <= 0:
        raise ValueError("doubling time must be positive")
    if lethal_burden_cells <= 0:
        raise ValueError("lethal burden must be positive")
    growth = math.log(2.0) / (doubling_time_hours / 24.0)
    expansion = math.exp(growth * CONTROL_MORBIDITY_DAYS)
    floor = lethal_burden_cells / (CD47_ENGRAFTED_CELLS * expansion)
    return {
        "growth_per_day": growth,
        "control_expansion_factor": expansion,
        "seeding_fraction_floor": floor,
        "admissible": floor <= 1.0,
        "why_inadmissible_matters": float(0.0 if floor <= 1.0 else 1.0),
    }


def joint_corner_monte_carlo(
    *,
    draws: int = 20_000,
    seed: int = 20261218,
    momp_retention: float = 0.01,
    minimum_seeded_cells: float = DISSEMINATION_DETECTION_FLOOR_CELLS,
) -> dict[str, object]:
    """Draw the admissible joint region and report where the five-route corner lands.

    Drawn per iteration: in-vivo doubling time (uniform over the admissible hours), lethal
    burden (log-uniform over the swept decade), the seeding fraction (log-uniform from its
    kinetic floor to 1.0), and both trait retentions **uniform on [0, 1]**, so no prior does
    the work the evidence is supposed to do.

    The derived rate is treated as a kill although it is a net rate, which understates the arm
    by exactly the growth term the same draw computes -- the conservative direction, kept
    conservative on purpose.

    **The returned fraction is not a probability of closure.** Invariant 7 makes durability a
    conjunction, and report 095 already refused the same move on an exact Beta tail: a region
    with positive mass below a threshold is not a closed route at any mass. What the draw
    establishes is narrower and is the useful part -- the boundary lies well inside the unit
    interval, so the quantity that decides is a decidable one, and the failing region requires
    conjoining pessimisms the control kinetics bound.

    ``minimum_seeded_cells`` exists because of a trap this platform has fallen into before.
    At the fast end of the doubling sweep the kinetic floor on the seeding fraction drops to
    ~1e-9, which admits draws where a *single* cell seeded -- and eradicating one cell is zero
    logs, so the derived rate collapses toward zero. That is report 067's unphysical
    lower-endpoint trap exactly, the one report 094 caught inflating a closure share in report
    059 by sampling depth from a dog dying at its presenting burden. A handful of cells is not
    the disseminated disease the experiment eradicated: bioluminescence confirmed signal
    throughout the body, and in-vivo luciferase detection needs on the order of 1e2 cells at a
    site. Pass ``minimum_seeded_cells=1.0`` to see the degenerate tail rather than hide it.
    """
    if draws < 1000:
        raise ValueError("too few draws to characterise the region")
    rng = random.Random(seed)
    traits = _corner_traits()
    base = state_kill_per_day(
        EXTENDED_ARM_TABLE, traits, in_cns=False, momp_retention=momp_retention
    )
    clears = 0
    inadmissible = 0
    rates: list[float] = []
    corner_values: list[float] = []
    for _ in range(draws):
        td = rng.uniform(*DOUBLING_TIME_SWEEP_HOURS)
        lethal = math.exp(
            rng.uniform(math.log(LETHAL_BURDEN_SWEEP[0]), math.log(LETHAL_BURDEN_SWEEP[1]))
        )
        kinetics = seeding_fraction_floor_from_control_kinetics(
            doubling_time_hours=td, lethal_burden_cells=lethal
        )
        floor = float(kinetics["seeding_fraction_floor"])
        if floor > 1.0:
            inadmissible += 1
            continue
        f = math.exp(rng.uniform(math.log(max(floor, 1e-12)), 0.0))
        seeded = f * CD47_ENGRAFTED_CELLS
        if seeded < minimum_seeded_cells:
            inadmissible += 1
            continue
        rate = math.log(10.0) * math.log10(seeded) / CD47_TREATMENT_DAYS
        q = rng.random()
        adh = rng.random()
        corner = base + rate * q * adh
        rates.append(rate)
        corner_values.append(corner)
        if corner >= LYMPHOMA_BAR_PER_DAY:
            clears += 1
    kept = len(corner_values)
    if kept == 0:
        raise ValueError("no admissible draws; the sweep bounds are inconsistent")
    return {
        "draws": draws,
        "minimum_seeded_cells": minimum_seeded_cells,
        "admissible_draws": kept,
        "inadmissible_draws": inadmissible,
        "program_without_the_arm_per_day": base,
        "median_derived_net_rate_per_day": statistics.median(rates),
        "minimum_derived_net_rate_per_day": min(rates),
        "median_corner_per_day": statistics.median(corner_values),
        "corner_draws_clearing_the_bar": clears,
        "fraction_clearing_the_bar": clears / kept,
        "this_fraction_is_not_a_closure": (
            "invariant 7: durability is a conjunction, never odds. A region with positive mass "
            "below the bar is an OPEN route whatever that mass is -- the same refusal report "
            "095 made against an exact Beta tail that underflowed to zero."
        ),
        "what_the_draw_does_establish": (
            "the deciding quantity is a stroma retention bounded in [0, 1] whose closure "
            "threshold lies well inside that interval, so it is decidable rather than "
            "unbounded; and the arm's derived rate clears the census's stated requirement by "
            "an order of magnitude across the whole admissible region."
        ),
    }


def cd47_arm(
    *,
    net_rate_per_day: float,
    quiescent_retention: float = 1.00,
    adherent_retention: float = 0.50,
) -> Arm:
    """The CD47-blockade arm at a stated rate and stroma retention.

    A constructor rather than a table entry, for the same reason the NK arm is one: two of its
    numbers are swept, not measured. Which two is the point -- the traits below are fixed from
    mechanism, and only the rate and the stroma retention are free.

    * ``defeated_by_antigen_loss=False`` -- demonstrated, not argued: the load-bearing
      experiment gave **no** opsonising antibody. CD47 is also not a lineage antigen, and
      losing it increases phagocytosis, so escape by target loss is counter-selected.
    * ``defeated_by_chemo_resistance=False`` -- an engineered SIRPalpha-Fc fusion shares no
      mechanism with efflux, nucleoside activation or DNA repair.
    * ``momp_dependent=False`` -- the target is engulfed and destroyed in a phagolysosome. It
      does not permeabilise its own mitochondria, so an anti-apoptotic buffer has nothing to
      block. The NSG host, lacking T cells, is what makes this the measured mechanism rather
      than an assumed one.
    * ``quiescent_retention`` defaults to 1.00 -- phagocytosis has no cell-cycle gate -- but it
      is an argument from mechanism and is swept.
    * ``cns_access=0.002`` -- an Fc-fusion protein, priced at the caninised anti-CD20 mAb's
      measured barrier penetration. It is NOT given the cellular effector's 1.000.
    * ``rests_on_a_ceiling=False`` -- NSG macrophages are functionally impaired and the host
      has no T, B or NK help, so the murine-host rate plausibly *under*states an
      immunocompetent dog's. That direction is an argument, not a measurement, so the flag is
      left off rather than claimed as a floor.
    """
    if net_rate_per_day <= 0:
        raise ValueError("net rate must be a positive per-day rate")
    for label, value in (
        ("quiescent_retention", quiescent_retention),
        ("adherent_retention", adherent_retention),
    ):
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"{label} must lie in [0, 1]")
    return Arm(
        "CD47 blockade (SIRPalpha-Fc, macrophage phagocytosis)",
        net_rate_per_day,
        "PMID 27856424 monotherapy arm; canine CLBL-1 DLBCL, canine macrophages in vitro, "
        "NSG host in vivo",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        defeated_by_plasticity=False,
        quiescent_retention=quiescent_retention,
        adherent_retention=adherent_retention,
        cns_access=0.002,
        momp_dependent=False,
        rests_on_a_ceiling=False,
    )


def _corner_traits() -> dict[str, bool]:
    traits = dict.fromkeys(TRAITS, False)
    for name in SHARED_CORNER_TRAITS:
        traits[name] = True
    return traits


def corner_closes_above_adherent_retention(
    *,
    net_rate_per_day: float,
    quiescent_retention: float = 1.00,
    momp_retention: float = 0.01,
) -> dict[str, float | bool | str]:
    """At what stroma retention does the five-route corner reach the bar?

    Report 095 found the nine-arm program delivers 0.004339/day at
    ``antigen_negative + quiescent + adherent`` -- 4.8% of the 0.090/day bar -- and that L4,
    L5, L6, L7 and L8 all fail at that one corner. Only one trait retention of the new arm is
    unpinned by mechanism, so the corner's fate reduces to a single threshold in it.
    """
    traits = _corner_traits()
    base = state_kill_per_day(
        EXTENDED_ARM_TABLE, traits, in_cns=False, momp_retention=momp_retention
    )
    deficit = LYMPHOMA_BAR_PER_DAY - base
    # The arm is MOMP-independent and antigen-independent, so at this corner it contributes
    # rate * quiescent_retention * adherent_retention with no further penalty.
    per_unit = net_rate_per_day * quiescent_retention
    threshold = deficit / per_unit if per_unit > 0 else math.inf
    closes_anywhere = threshold <= 1.0
    full = state_kill_per_day(
        (*EXTENDED_ARM_TABLE, cd47_arm(
            net_rate_per_day=net_rate_per_day,
            quiescent_retention=quiescent_retention,
            adherent_retention=1.0,
        )),
        traits,
        in_cns=False,
        momp_retention=momp_retention,
    )
    return {
        "program_without_the_arm_per_day": base,
        "bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "deficit_per_day": deficit,
        "adherent_retention_threshold": threshold,
        "corner_closes_somewhere_in_the_unit_interval": closes_anywhere,
        "program_with_the_arm_at_full_stroma_retention_per_day": full,
        "multiple_of_bar_at_full_stroma_retention": full / LYMPHOMA_BAR_PER_DAY,
        "the_one_remaining_unknown": (
            "how much of a macrophage's phagocytic rate survives against a lymphoma cell held "
            "in a stromal niche. The niche is macrophage-rich and the source paper reports "
            "'infiltrating granulocytes and macrophages were repeatedly seen in the tumors', "
            "but no canine measurement resolves the retention, so it is swept."
        ),
    }


def phagocytosis_is_not_a_death_modality() -> dict[str, object]:
    """Why a careful census of death modalities could not have contained this arm."""
    return {
        "census_question": "how can this cell be made to die?",
        "modalities_enumerated": (
            "ferroptosis",
            "necroptosis",
            "pyroptosis",
            "complement / MAC",
            "T-cell cytotoxicity",
            "mitotic catastrophe",
            "hyperthermia",
            "oncolytic lysis",
            "lysosomal membrane permeabilisation",
        ),
        "what_phagocytosis_does_instead": (
            "removes the cell. Engulfment, phagolysosomal acidification and proteolysis "
            "destroy a target that never runs a death programme of its own, so the target's "
            "apoptotic machinery is not in the causal path at all."
        ),
        "why_it_was_missed": (
            "a taxonomy of death modalities has no row for a clearance mechanism, so no "
            "amount of care inside that taxonomy would have surfaced it. The omission is "
            "categorical, not an oversight about any one agent."
        ),
        "the_generalisable_lesson": (
            "report 007 already inventoried 'CD47/SIRPalpha' among the sibling branch's "
            "ESCAPE routes. The escape taxonomy named the checkpoint; the arm catalogue never "
            "asked what blocking it would do. Every escape that is an inhibitory signal has a "
            "blocking agent as its therapeutic inverse, and an arm census organised by drug "
            "class will miss all of them. The two lists need cross-walking."
        ),
    }


def the_census_enumerated_the_wrong_category() -> dict[str, object]:
    """The correction to report 093's closing claim, stated as a correction."""
    return {
        "statement_corrected": CENSUS_STATEMENT_CORRECTED,
        "source_of_the_statement": "canine_onc.escape.unpriced_arm_census (report 093)",
        "why_it_was_wrong": (
            "the census swept MOMP-independent death modalities and declared itself empty "
            "without enumerating clearance. Phagocytosis is MOMP-independent by construction, "
            "coverage-complete in the sense the census required (no antigen dependence, no "
            "restricted enzyme, no cell-cycle gate), and has canine lymphoma evidence."
        ),
        "what_the_requirement_was": {
            "l4_full_coverage_momp_independent_gap_per_day": L4_GAP_PER_DAY,
            "l6_and_l7_program_rate_gap_per_day": L6_L7_GAP_PER_DAY,
        },
        "what_the_arm_supplies": (
            "a net rate of at least 0.3288/day even at the most conservative seeding fraction "
            "in the sweep -- an order of magnitude above both gaps, before any trait retention "
            "is applied"
        ),
        "what_is_still_not_settled": (
            "the gaps were stated for an arm's UNBLUNTED rate. At the corner that actually "
            "decides five routes the arm is multiplied by its stroma retention, which no "
            "canine measurement pins, so the census's requirement being exceeded is not the "
            "same as a route closing."
        ),
    }


def the_monotherapy_arm_is_the_load_bearing_one() -> dict[str, object]:
    """Why the paper's cure rate is the wrong number and its monotherapy arm the right one."""
    return {
        "headline_result": (
            "CV1 plus caninised anti-CD20 (1E4-cIgGB) cured 10/10 subcutaneous CLBL-1 "
            "xenografts with no microscopic tumour in any organ examined"
        ),
        "why_it_is_useless_here": (
            "the combination's pro-phagocytic signal is an anti-CD20 opsonin, which is exactly "
            "what an antigen-negative escapee removes. A cure that depends on CD20 cannot "
            "close a route defined by CD20 loss."
        ),
        "the_load_bearing_experiment": (
            "CV1-hIgG4 alone, no opsonising antibody, in the disseminated intravenous model: "
            "every control animal progressed to euthanasia; 50% of treated animals had no "
            "evidence of disease at 200 days (P = 0.002)"
        ),
        "why_monotherapy_works_at_all": (
            "removing the inhibitory CD47/SIRPalpha signal is sufficient on a haematopoietic "
            "target that already carries pro-phagocytic ligands, which is why the effect does "
            "not require an added opsonin on this lineage. The experiment demonstrates the "
            "sufficiency; this module does not assert the ligand."
        ),
        "the_measured_negative_recorded_with_it": (
            "in the advanced-disease variant -- treatment begun on day 6 against already "
            "disseminated burden -- one week of daily CV1-hIgG4 significantly reduced "
            "bioluminescent burden but did NOT significantly enhance survival. The arm's "
            "demonstrated eradication is at 1e5 cells, about six logs below a dog's presenting "
            "burden, which makes it a residual-disease arm on this evidence, not a debulking one."
        ),
    }


def the_immunodeficient_host_is_the_control_not_the_flaw() -> dict[str, object]:
    """The NSG host cuts the opposite way from the usual complaint, for this one claim."""
    return {
        "usual_complaint": "an NSG xenograft lacks the immune system the therapy is meant to use",
        "why_it_inverts_here": (
            "NSG mice lack T, B and NK cells, so the measured effect cannot be the "
            "antigen-presentation-then-T-cell-killing pathway CD47 blockade also engages in an "
            "immunocompetent host. T-cell killing runs granzyme B through BID to MOMP, which "
            "is the dependence L4 is defined by. The missing compartment is what makes the "
            "result macrophage-intrinsic and MOMP-independent as measured rather than assumed."
        ),
        "the_mirror_image_in_the_census": (
            "report 093 found the reverse for the second oncolytic: serial sequencing of a dog "
            "given VSV suggested the response was predominantly a T-cell transcriptional "
            "programme, which would REMOVE that arm from the coverage-complete column. Here "
            "the host's missing T cells guarantee it cannot be that."
        ),
        "what_it_does_not_establish": (
            "the magnitude an immunocompetent dog's macrophage compartment would deliver. NSG "
            "macrophages are functionally impaired, so the direction is plausibly upward, but "
            "no canine in-vivo measurement exists and none is asserted."
        ),
        "what_is_canine_in_vitro": (
            "macrophages differentiated from the monocytes of three healthy dogs in autologous "
            "serum phagocytosed canine CLBL-1 significantly more with CV1-hIgG4 than untreated, "
            "so the effector arm of the mechanism is demonstrated in canine cells."
        ),
    }


def the_effector_is_measured_in_the_niche_and_polarised_the_wrong_way() -> dict[str, object]:
    """The deciding unknown was effector access. Half of it is measured, and it cuts both ways.

    ``corner_closes_above_adherent_retention`` named one unknown: how much of a macrophage's
    phagocytic rate survives against a lymphoma cell held in a stromal niche. That question has
    two halves -- *is the effector there?* and *does it work there?* -- and the first is measured
    in this ledger's exact stratum.

    PMID 34438760 counted macrophages by immunohistochemistry in 25 dogs with **nodal**
    lymphoma. Because the model is Poisson on a log link, each published contrast exponentiates
    to a density ratio:

    * pan-macrophage (Iba1+): high grade carries ``exp(0.399) = 1.490x`` the density of low
      grade, and B-cell ``exp(0.370) = 1.448x`` the density of T-cell. **High-grade B-cell
      nodal lymphoma -- this ledger's disease -- is the stratum with the most macrophages**, and
      the within-B-cell grade contrast is itself significant (z = 10.08, p < 0.001).
    * the effector is not a visitor: "macrophages are commonly found scattered among the
      neoplastic lymphocytes", present in **all** 25 cases.

    So the geometric worry is answered: this is not a compartment a systemic effector has to
    reach. It is a compartment the effector lives in, at its highest density in exactly the
    disease and grade at issue. That is the strongest available argument that a phagocytic arm's
    stroma retention is *not* the drug-like penalty the simulator's ``adherent_retention``
    encodes for every other arm, because CAM-DR is a resistance of apoptosis and this arm does
    not use apoptosis.

    **And the same paper measures the other half against the arm.** In high-grade disease the
    excess is M2, not M1: CD204+ ``exp(0.435) = 1.545x`` and CD163+ ``exp(0.557) = 1.745x`` over
    low grade, while M1 (iNOS+) runs the other way -- low grade carries ``exp(0.383) = 1.467x``
    more of it -- and CD204 correlates *negatively* with iNOS (Spearman -0.449, p < 0.05). The
    macrophages crowding the high-grade niche are the pro-tumoral, phagocytosis-suppressed
    phenotype.

    Reported as found, in both directions, because a module that recorded only the density would
    be using half a paper.
    """
    return {
        "source": "PMID 34438760 (Vazquez et al., Animals 2021), 25 dogs, canine nodal lymphoma",
        "stratum_of_this_ledger": "high-grade, B-cell, nodal",
        "pan_macrophage_high_over_low_grade": math.exp(0.399),
        "pan_macrophage_b_over_t_cell": math.exp(0.370),
        "m2_cd204_high_over_low_grade": math.exp(0.435),
        "m2_cd163_high_over_low_grade": math.exp(0.557),
        "m1_inos_low_over_high_grade": math.exp(0.383),
        "cd204_vs_inos_spearman": -0.449,
        "what_it_settles": (
            "effector presence. Macrophages were found in all 25 cases, scattered among the "
            "neoplastic lymphocytes, and are densest in high-grade B-cell nodal disease. A "
            "phagocytic arm does not have to penetrate this niche; its effector is resident in "
            "it. CAM-DR, which is what adherent_retention encodes, is a resistance of apoptosis "
            "and has no purchase on engulfment."
        ),
        "what_it_argues_against": (
            "the resident macrophages in high-grade disease are M2-polarised, the phenotype "
            "associated with poor phagocytosis of tumour cells, and M1 density runs the "
            "opposite way across grade. Abundance in the right stratum is not the same as "
            "capability in it."
        ),
        "what_it_does_not_give": (
            "an absolute density. The published numbers are Poisson contrasts on a log link; "
            "the medians per high-power field appear only in figures, so no effector-to-target "
            "ratio is derived here and none is invented."
        ),
    }


def the_repolarising_partner_is_canine_tolerated_and_unpriceable() -> dict[str, object]:
    """The combination the M2 finding implies, and why the simulator cannot hold it.

    If the resident effector is abundant but M2-polarised, the arm's partner is not another
    killer -- it is an agent that repolarises. One exists with canine data.

    PMID 37223101 reports a chemically detoxified TLR4 agonist (MP-LPS) in a clinically
    approved liposomal formulation: a 200-fold decrease in proinflammatory cytokine induction
    against native LPS, retained antitumor activity and adjuvant effect, and **in vitro
    reversal of M2 polarisation towards an M1 phenotype**. It also reports **a phase 1 trial in
    healthy dogs validating tolerance of systemic administration up to 10 ug/kg**.

    That is a mechanistically exact partner for CD47 blockade: one agent removes the inhibitory
    "don't eat me" signal at SIRPalpha, the other restores the phagocytic competence of the cell
    that would act on it. Both have canine data. Neither needs the CD20 antigen an escapee drops.

    **It cannot be priced as an arm, and the reason is structural rather than evidential.**
    ``program_simulation`` adds arms' kills Bliss-additively and multiplies each by per-trait
    retentions. A repolarising agent kills nothing; it *multiplies another arm's retention*.
    The simulator has no term of that shape, so adding MP-LPS as an additive arm with a made-up
    rate would be a fabrication, and adding it with a zero rate would make it inert. The honest
    statement is that this platform's program model cannot express an effector-modifying agent
    at all -- a gap in the model's form, which is the same class of blocker report 095 reached
    on L7's retained sensitivity.
    """
    return {
        "agent": "liposomal MP-LPS, a detoxified TLR4 agonist",
        "source": "PMID 37223101 (Chettab et al., Front Immunol 2023)",
        "canine_evidence": (
            "phase 1 in HEALTHY dogs; tolerance of systemic administration up to 10 ug/kg. No "
            "canine lymphoma efficacy is reported and none is assumed."
        ),
        "mechanistic_fit": (
            "in vitro reversal of M2 polarisation towards M1 -- precisely the quantity PMID "
            "34438760 measures against the CD47 arm in high-grade canine B-cell nodal disease"
        ),
        "antigen_independence": (
            "a TLR4 agonist engages the effector, not a tumour antigen, so an antigen-negative "
            "escapee does not remove it"
        ),
        "why_it_is_not_priced": (
            "it kills nothing. It multiplies another arm's effectiveness, and "
            "program_simulation has only additive kills with multiplicative per-trait "
            "retentions -- no term for an agent that modifies an effector. Pricing it as an "
            "additive arm would require inventing a kill rate it does not have."
        ),
        "the_model_gap_this_exposes": (
            "the program model cannot express effector-modifying therapy of any kind: "
            "repolarisation, checkpoint relief acting on the effector rather than the target, "
            "or cytokine support. Every such agent is currently invisible to the simulator, so "
            "the census that ran on it could not have seen them either."
        ),
    }


def the_deciding_quantity_is_now_named() -> dict[str, object]:
    """What the route still needs, stated as one in-vitro number with a named assay."""
    return {
        "before_this_module": (
            "report 095: one arm that is MOMP-independent, antigen-independent, "
            "division-independent and delivers >= 0.090/day"
        ),
        "after_the_arm": (
            "the arm exists, is canine-measured in this ledger's disease, and its derived net "
            "rate clears the bar by 3.7-9.1x before retentions"
        ),
        "after_the_niche_measurement": (
            "effector presence in the adherent compartment is measured and maximal in this "
            "stratum, but the resident population is M2-polarised"
        ),
        "the_remaining_quantity": (
            "the fraction of an M2-polarised CANINE macrophage's phagocytic capacity that CD47 "
            "blockade restores against canine B-cell lymphoma"
        ),
        "the_assay_that_would_decide_it": (
            "PMID 27856424's own canine experiment, re-run on polarised cells: monocyte-derived "
            "canine macrophages from healthy donors, polarised to M2 and to M1, cocultured with "
            "CLBL-1 and CV1-hIgG4, phagocytosis scored by flow cytometry. The design exists and "
            "was run on unpolarised cells."
        ),
        "why_the_route_stays_open": (
            "invariant 7. The quantity is load-bearing, bounded in [0, 1] and unmeasured in any "
            "species for this pairing, so the conjunction is not closed by it. The arm moves "
            "the route's blocker from 'no such arm is available to price' -- report 093's "
            "claim -- to one named number in one named assay, which is a different and much "
            "smaller statement."
        ),
        "what_would_falsify_the_arm": (
            "M2-polarised canine macrophages showing no significant increase in CLBL-1 "
            "phagocytosis under CD47 blockade would defeat it in the compartment that decides, "
            "leaving the measured eradication a property of unpolarised effectors only"
        ),
    }


def what_the_arm_moves() -> tuple[Claim, ...]:
    """Graded claims. The transfer axis is named rather than waved past."""
    bracket = net_rate_bracket()
    floor = min(b.net_rate_per_day for b in bracket)
    return (
        Claim(
            name="cd47_blockade_is_a_canine_measured_momp_independent_arm",
            statement=(
                f"CD47 blockade by an engineered SIRPalpha-Fc fusion eradicated disseminated "
                f"canine CLBL-1 B-cell lymphoma as a single agent in 50% of animals, with no "
                f"disease at 200 days. Inverting the eradication over the unknown seeding "
                f"fraction gives a net rate of at least {floor:.6f}/day "
                f"({floor / LYMPHOMA_BAR_PER_DAY:.3f}x the {LYMPHOMA_BAR_PER_DAY}/day bar). "
                f"The target is canine and the disease is this ledger's; the in-vivo effector "
                f"compartment is murine."
            ),
            provenance=Provenance(
                grade=Grade.TRANSFERRED,
                source="PMID 27856424 (Weiskopf et al., Cancer Immunol Res 2016)",
                note=(
                    "Transfer is on the EFFECTOR axis only: canine CD47, canine SIRPalpha, "
                    "canine CLBL-1 target, canine macrophages in vitro, murine macrophages in "
                    "vivo. Direction is argued upward (NSG macrophages are impaired and the "
                    "host has no T, B or NK help) but not measured, so no floor is claimed."
                ),
                transfer_direction="murine host effector -> canine host effector, direction unresolved",
                transferred_value=floor,
                transferred_from=(
                    "NSG-host disseminated CLBL-1 xenograft, 100000 cells, 14 days of daily "
                    "250 ug CV1-hIgG4, 50% with no evidence of disease at 200 days"
                ),
            ),
            tags=("L4", "L5", "L6", "L7", "L8", "arm", "phagocytosis"),
        ),
        Claim(
            name="the_unpriced_arm_census_was_not_empty",
            statement=(
                "Report 093's census enumerated MOMP-independent DEATH modalities and declared "
                "no arm available to price. Phagocytosis removes the target rather than killing "
                "it, so it has no row in that taxonomy and was never ruled out. The escape "
                "taxonomy had already named CD47/SIRPalpha (report 007); the two lists were "
                "never cross-walked."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="canine_onc.escape.unpriced_arm_census compared with report 007",
                note=(
                    "A correction to this platform's own completeness claim, derived by "
                    "reading its census against its escape inventory. No biological value is "
                    "transferred here."
                ),
            ),
            tags=("methodology", "completeness"),
        ),
        Claim(
            name="the_effector_is_resident_in_the_compartment_that_decides",
            statement=(
                "Macrophages were found in all 25 dogs of a canine NODAL lymphoma series, "
                "scattered among the neoplastic lymphocytes, and are densest in high-grade "
                f"B-cell disease -- this ledger's stratum -- at {math.exp(0.399):.3f}x the "
                f"pan-macrophage density of low grade and {math.exp(0.370):.3f}x that of "
                "T-cell disease. A phagocytic arm therefore does not have to penetrate the "
                "adherent niche; its effector lives in it. CAM-DR, which is what the "
                "simulator's adherent_retention encodes, is a resistance of apoptosis and has "
                "no purchase on engulfment."
            ),
            provenance=Provenance(
                grade=Grade.MEASURED,
                source="PMID 34438760 (Vazquez et al., Animals 2021)",
                note=(
                    "Right species, right disease, right compartment: canine nodal lymphoma, "
                    "lymph node sections, immunohistochemistry. Density RATIOS only -- the "
                    "published values are Poisson contrasts on a log link and the absolute "
                    "medians per high-power field appear only in figures, so no "
                    "effector-to-target ratio is derived. Scope is left POPULATION because "
                    "the measured presence is population-wide -- macrophages in all 25 cases -- "
                    "and only the density ratios are stratified; no fraction of the disease is "
                    "invented to make it a stratum."
                ),
            ),
            tags=("L8", "niche", "arm"),
        ),
        Claim(
            name="the_resident_effector_is_m2_polarised_against_the_arm",
            statement=(
                "The same series measures the excess in high-grade disease as M2: CD204+ at "
                f"{math.exp(0.435):.3f}x and CD163+ at {math.exp(0.557):.3f}x low grade, while "
                f"M1 (iNOS+) runs the other way at {math.exp(0.383):.3f}x more in low grade, "
                "with CD204 negatively correlated to iNOS (Spearman -0.449, p < 0.05). The "
                "macrophages crowding the niche are the phenotype associated with poor "
                "phagocytosis of tumour cells."
            ),
            provenance=Provenance(
                grade=Grade.MEASURED,
                source="PMID 34438760 (Vazquez et al., Animals 2021)",
                note=(
                    "Recorded because it cuts against the arm. Abundance in the right stratum "
                    "is not capability in it, and a module that logged only the density would "
                    "be using half a paper."
                ),
            ),
            tags=("L8", "niche", "negative-result"),
        ),
        Claim(
            name="the_remaining_quantity_is_one_number_in_one_named_assay",
            statement=(
                "What the corner now turns on is the fraction of an M2-polarised CANINE "
                "macrophage's phagocytic capacity that CD47 blockade restores against canine "
                "B-cell lymphoma. It is bounded in [0, 1], load-bearing, and measured in no "
                "species for this pairing. PMID 27856424's own canine macrophage assay is the "
                "design that would answer it; it was run on unpolarised cells."
            ),
            provenance=Provenance(
                grade=Grade.ASSUMED,
                source="canine_onc.escape.cd47_phagocytic_arm.the_deciding_quantity_is_now_named",
                note=(
                    "Deliberately ASSUMED and load-bearing, so it reads as the open quantity "
                    "it is. The arm's rate clears report 093's stated requirement by an order "
                    "of magnitude; the corner's closure does not follow from that, and this "
                    "claim is what stops the inference. The blocker has moved from 'no such "
                    "arm is available to price' to one named number -- a smaller statement, "
                    "not a closure."
                ),
            ),
            tags=("L4", "L5", "L6", "L7", "L8", "open"),
        ),
        Claim(
            name="the_program_model_cannot_express_the_partner_this_implies",
            statement=(
                "The partner the M2 finding implies is a repolarising agent, and one has canine "
                "data: liposomal MP-LPS, a detoxified TLR4 agonist, reverses M2 polarisation "
                "towards M1 in vitro and was tolerated systemically in a phase 1 trial in "
                "healthy dogs to 10 ug/kg. It cannot be priced here because it kills nothing -- "
                "it multiplies another arm's effectiveness, and program_simulation has only "
                "additive kills with multiplicative per-trait retentions. Every "
                "effector-modifying therapy is invisible to that model, so the census run on it "
                "could not have seen them."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="PMID 37223101 (Chettab et al., Front Immunol 2023); program_simulation",
                note=(
                    "The canine evidence is tolerance in HEALTHY dogs only; no canine lymphoma "
                    "efficacy is reported and none is assumed. What is DERIVED here is the "
                    "model-form gap, not a biological value."
                ),
            ),
            tags=("methodology", "model-form", "L4", "L8"),
        ),
    )
