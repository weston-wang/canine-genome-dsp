"""L6: the persistence report 162 asked for is bounded below by resident-myeloid biology.

Report 163. Prices the single quantity report 162 reduced the route's residue to, and finds that
every channel that could make it too short is slower than the requirement.

Report 162 showed that the quantity carrying priming between dosing cycles is on the **effector**,
not the target: recruitment is refused by measurement (F4/80+ numbers unchanged) while activation is
supported in direction (Iba1+ activated cells rose). It reduced the route's residue to one number --
the decay half-life of that activated state -- and computed the threshold the governing
MGMT-proficient stratum needs, between about seven and twenty-two days depending on how fast
induction runs. It declared the number unmeasured and stopped there.

It is not unmeasured. It is bounded, from two directions, by published measurements on exactly this
cell type.

The ceiling set by the cells themselves
---------------------------------------
No state can outlast the cells that carry it. PMID 28076784 measured mouse microglial dynamics by
repeated two-photon imaging of the same cells: resident microglia die at 1.23% per day and divide at
0.79% per day, with the whole population renewing about every 96 days; the human proliferation index
is about 2%. Those rates are the *fastest* way an activated state could be erased by cell biology
alone, and each converts to a half-life:

=========================================  =================  ==================
channel                                    rate per day       implied half-life
=========================================  =================  ==================
resident death (mouse, two-photon)         0.0123             56.3 d
division, if the state resets (mouse)      0.0079             87.7 d
division, if the state resets (human)      0.0200             34.7 d
=========================================  =================  ==================

The slowest-permitting of those, the human proliferation index, still gives 34.7 days against a
worst-case requirement of 22.2. **No cellular channel refuses the requirement**, and that is the
first half of this report.

The floor set by what has been observed to persist
--------------------------------------------------
Four independent observations bracket the state itself:

* **PMID 29643512**: peripheral inflammatory stimuli produce "differential epigenetic reprogramming
  of brain-resident macrophages (microglia) that **persists for at least six months**" in vivo. The
  same cell type report 162's effector pool is made of, in the same organ.
* **PMID 39043180**: "persistent pro-inflammatory changes in monocytes/macrophages in multiple
  organs **up to 3 months** after brain injury", transplantable into naive recipients.
* **PMID 24192057**: human monocyte cytokine responses elevated at two weeks and three months after
  BCG, "less pronounced 1 year after vaccination", with receptor expression still raised at one year.
* **PMID 30794653**: in **calves**, a large domestic mammal, the trained phenotype of circulating
  mononuclear cells "can last for at least 3 months".

``residual_fraction_that_would_refuse`` inverts those: for a state still detectable at 180 days to be
compatible with failing the requirement, it would have to have fallen below 0.4% of its initial
increment; at 90 days, below 6.0%. A study that reports a statistically significant elevation at
those times has not fallen that far.

Why the pool that cannot grow is the pool that can remember
-----------------------------------------------------------
Report 162 read the unchanged F4/80 count as bad news -- no extra effectors. It is also what removes
the dilution term. A pool fed by influx from a naive source dilutes any state it holds at the influx
rate. A pool held at constant number by *local* coupled proliferation and apoptosis, which is what
PMID 28076784 demonstrates, replaces a dying cell by dividing a neighbour drawn from the same pool,
so in expectation the activated fraction is unchanged by replacement. The measurement that refuses
accumulation-by-recruitment is the measurement that licenses accumulation-by-activation.

What this does not do
---------------------
It does not close the route, and the reason is a readout mismatch this report names rather than
hides. What persists for six months in PMID 29643512 is epigenetic reprogramming and an inflammatory
transcriptional phenotype. What report 162's ``A`` has to be is the fraction of effectors at which a
measured *phagocytic index* increase against an opsonised target is realised. Those are different
assays on the same cells, and no published work connects their decay constants. Worse, the one
large-animal study that tested a *resident* pool at a site other than brain -- bovine alveolar
macrophages after aerosol BCG -- found it **not** trained while the circulating pool was. Site does
not transfer freely inside the resident myeloid compartment, and report 126's corollary puts the
index disease in meningeal and parenchymal vessels and report 133's arm in the endoneurium of a nerve
trunk, neither of which is brain parenchyma.

So what moves is narrower than closure and larger than nothing: **report 161's schedule refusal of
the governing stratum no longer binds.** Report 161 refused MGMT-proficient because a 14.3% duty
cycle fell 3.5-fold short; report 162 showed memory could cover that gap; this report shows the
memory term is bounded above the requirement by every cellular channel and by four persistence
observations. What is left standing against the arm is report 159's regional minimum in space, which
report 162 item 7 explicitly declined to combine with the time average, and which is now the only
remaining objection of the three.

Limitations
-----------
Every figure is transferred: mouse two-photon imaging, mouse microglial epigenetics, human monocytes,
bovine mononuclear cells. There is no canine microglial turnover rate and no canine innate-memory
duration here. The induction half-time remains unmeasured, so the requirement is a surface and not a
point. The bovine alveolar-macrophage refusal is reported as a refusal and not explained away. And a
mean activation in time still has to be reconciled with a minimum over space before the arm can be
priced as a whole.

Source credit: report 162 for the requirement surface and the activation model, report 161 for the
duty cycle and interval, report 160 for the index magnitudes, report 159 for the regional minimum,
report 133 for the resident phagocytic bracket, report 126 for the compartment's anatomy.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_activation_memory import (
    mean_activation,
    required_decay_half_life_days,
    requirement_grid,
)
from canine_onc.escape.l6_priming_term import (
    ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
    KINETIC_TRANSFER_FLOOR,
    required_primed_fraction,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "HUMAN_MICROGLIAL_PROLIFERATION_INDEX",
    "NO_CELLULAR_CHANNEL_REFUSES_THE_REQUIREMENT",
    "RESIDENT_MICROGLIAL_DEATH_RATE_PER_DAY",
    "RESIDENT_MICROGLIAL_PROLIFERATION_RATE_PER_DAY",
    "STATE_HALF_LIFE_SWEEP_DAYS",
    "THE_POOL_THAT_CANNOT_GROW_IS_THE_POOL_THAT_CAN_REMEMBER",
    "THE_READOUT_THAT_PERSISTS_IS_NOT_THE_READOUT_THAT_KILLS",
    "TRAINED_STATE_OBSERVATIONS",
    "PersistenceChannel",
    "PersistenceObservation",
    "cellular_channels",
    "decide_persistence_ceiling",
    "no_cellular_channel_refuses",
    "observation_audit",
    "persistence_ceiling_claim",
    "persistence_monte_carlo",
    "replacement_does_not_dilute_a_self_renewing_pool",
    "requirement_bracket_days",
    "residual_fraction_that_would_refuse",
    "sweep_state_half_life",
    "the_only_resident_pool_tested_at_another_site_was_not_trained",
    "the_steady_state_pool_size_leaves_report_133_untouched",
    "what_the_persistence_ceiling_does_not_show",
    "worst_cellular_ceiling_days",
]

# --------------------------------------------------------------------------------------
# Measured resident-myeloid dynamics (PMID 28076784, Askew et al., Cell Rep 18:391-405).
# Repeated two-photon imaging of identified microglia in CX3CR1-GFP mouse olfactory bulb,
# plus Iba1/BrdU staining; the human figure is that paper's human proliferation index.
# --------------------------------------------------------------------------------------

RESIDENT_MICROGLIAL_DEATH_RATE_PER_DAY: float = 0.0123
"""Death rate of resident (not recently divided) mouse microglia, per day, by live imaging."""

RESIDENT_MICROGLIAL_PROLIFERATION_RATE_PER_DAY: float = 0.0079
"""Division rate of mouse microglia, per day, by live imaging of identified cells."""

HUMAN_MICROGLIAL_PROLIFERATION_INDEX: float = 0.0200
"""Average fraction of human microglia in cycle at a given time; the fastest division channel."""

STATE_HALF_LIFE_SWEEP_DAYS: tuple[float, float] = (1.0, 365.0)
"""Bracket for the activated state's half-life: one day to one year."""

THE_POOL_THAT_CANNOT_GROW_IS_THE_POOL_THAT_CAN_REMEMBER: str = (
    "Report 162 read the unchanged F4/80+ count as a refusal of accumulation. It is also what "
    "removes the dilution term. A pool fed by influx from a naive source loses an activated state "
    "at the influx rate; a pool held at constant number by local coupled proliferation and "
    "apoptosis (PMID 28076784) replaces a dying cell by dividing a neighbour from the same pool, "
    "leaving the activated fraction unchanged in expectation. The same measurement does both jobs."
)

NO_CELLULAR_CHANNEL_REFUSES_THE_REQUIREMENT: str = (
    "Three cell-biological channels could erase an activated state on their own: resident death, "
    "division with the state reset in mouse, and division with the state reset in human. Their "
    "implied half-lives are 56.3, 87.7 and 34.7 days. Report 162's worst-case requirement on the "
    "governing stratum is 22.2 days. The slowest-permitting channel still leaves 1.56x headroom, "
    "so nothing about the cells themselves refuses the requirement."
)

THE_READOUT_THAT_PERSISTS_IS_NOT_THE_READOUT_THAT_KILLS: str = (
    "PMID 29643512 measures epigenetic reprogramming and an inflammatory transcriptional phenotype "
    "persisting at least six months in brain-resident macrophages. Report 162's A is the fraction "
    "of effectors at which a measured phagocytic-index increase against an opsonised target is "
    "realised. Those are different assays on the same cells and no published work ties their decay "
    "constants together. This report does not assume they share one."
)

# --------------------------------------------------------------------------------------
# Persistence observations
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class PersistenceObservation:
    """One published observation that a myeloid activation state was still present at a time.

    ``observed_days`` is the latest time at which the paper reports the state still present, not a
    fitted half-life -- none of these papers fits one. ``readout`` names what was measured, which is
    how the readout mismatch stays visible instead of being averaged away.
    """

    compartment: str
    species: str
    observed_days: float
    readout: str
    pmid: str
    is_resident_pool: bool

    def __post_init__(self) -> None:
        if self.observed_days <= 0.0:
            raise ValueError("observed_days must be positive")
        if not self.compartment or not self.species or not self.readout:
            raise ValueError("compartment, species and readout must all be named")
        if not self.pmid.isdigit():
            raise ValueError("pmid must be digits")

    def implied_half_life_days(self, residual_fraction: float) -> float:
        """Half-life implied if a fraction ``residual_fraction`` of the increment remained.

        A paper that reports the state present at ``observed_days`` without quantifying how much
        remains leaves this underdetermined. Reading a *small* residual gives the *shortest*
        half-life compatible with the observation, which is the conservative direction.
        """
        if not 0.0 < residual_fraction < 1.0:
            raise ValueError("residual_fraction must lie strictly in (0, 1)")
        return self.observed_days * math.log(2.0) / math.log(1.0 / residual_fraction)


TRAINED_STATE_OBSERVATIONS: tuple[PersistenceObservation, ...] = (
    PersistenceObservation(
        compartment="brain parenchyma, resident macrophages (microglia)",
        species="mouse",
        observed_days=180.0,
        readout="epigenetic reprogramming and inflammatory transcriptional phenotype, in vivo",
        pmid="29643512",
        is_resident_pool=True,
    ),
    PersistenceObservation(
        compartment="multiple organs, tissue monocytes and macrophages, after brain injury",
        species="mouse and human",
        observed_days=90.0,
        readout="pro-inflammatory single-cell transcriptional state, transplantable to naive mice",
        pmid="39043180",
        is_resident_pool=True,
    ),
    PersistenceObservation(
        compartment="peripheral blood, circulating monocytes",
        species="human",
        observed_days=90.0,
        readout="TNF-alpha and IL-1beta production to heterologous stimuli",
        pmid="24192057",
        is_resident_pool=False,
    ),
    PersistenceObservation(
        compartment="peripheral blood, circulating mononuclear cells",
        species="bovine (calf)",
        observed_days=90.0,
        readout="TLR-induced pro-inflammatory cytokine response and cellular metabolism",
        pmid="30794653",
        is_resident_pool=False,
    ),
)
"""Observations of myeloid activation-state persistence, nearest compartment first."""


# --------------------------------------------------------------------------------------
# The cellular ceiling
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class PersistenceChannel:
    """A cell-biological route by which an activated state could be erased."""

    channel: str
    rate_per_day: float
    species: str
    resets_the_state: str

    def __post_init__(self) -> None:
        if self.rate_per_day <= 0.0:
            raise ValueError("rate_per_day must be positive")
        if not self.channel or not self.species or not self.resets_the_state:
            raise ValueError("channel, species and resets_the_state must all be named")

    @property
    def half_life_days(self) -> float:
        """Half-life of the state if this channel alone erased it."""
        return math.log(2.0) / self.rate_per_day

    def clears(self, requirement_days: float) -> bool:
        """Whether this channel alone leaves the state persisting long enough."""
        return self.half_life_days >= requirement_days


def cellular_channels() -> tuple[PersistenceChannel, ...]:
    """Every channel by which resident-myeloid cell biology could erase the state."""
    return (
        PersistenceChannel(
            channel="resident cell death",
            rate_per_day=RESIDENT_MICROGLIAL_DEATH_RATE_PER_DAY,
            species="mouse",
            resets_the_state="always -- the carrier is gone",
        ),
        PersistenceChannel(
            channel="division, assuming the state is not inherited",
            rate_per_day=RESIDENT_MICROGLIAL_PROLIFERATION_RATE_PER_DAY,
            species="mouse",
            resets_the_state="only if mitosis erases the marks",
        ),
        PersistenceChannel(
            channel="division, assuming the state is not inherited",
            rate_per_day=HUMAN_MICROGLIAL_PROLIFERATION_INDEX,
            species="human",
            resets_the_state="only if mitosis erases the marks",
        ),
    )


def worst_cellular_ceiling_days() -> float:
    """The shortest half-life any cellular channel permits -- the binding ceiling."""
    return min(c.half_life_days for c in cellular_channels())


@cache
def requirement_bracket_days() -> tuple[float, float]:
    """Report 162's requirement on the governing stratum, read from its own grid.

    Returns ``(best case, worst case)`` over report 162's induction half-time grid. Read rather than
    restated, so that a change there propagates here instead of drifting.
    """
    required = [
        r.required_decay_half_life_days
        for r in requirement_grid()
        if r.stratum == "MGMT-proficient" and r.required_decay_half_life_days is not None
    ]
    if not required:
        raise RuntimeError("report 162's grid returned no reachable MGMT-proficient requirement")
    return (min(required), max(required))


def no_cellular_channel_refuses() -> dict[str, object]:
    """Compare every cellular ceiling against report 162's worst-case requirement."""
    _, worst_requirement = requirement_bracket_days()
    rows = tuple(
        {
            "channel": f"{c.channel} ({c.species})",
            "rate_per_day": c.rate_per_day,
            "half_life_days": c.half_life_days,
            "clears_the_worst_case_requirement": c.clears(worst_requirement),
            "headroom": c.half_life_days / worst_requirement,
        }
        for c in cellular_channels()
    )
    return {
        "worst_case_requirement_days": worst_requirement,
        "channels": rows,
        "binding_ceiling_days": worst_cellular_ceiling_days(),
        "every_channel_clears": all(r["clears_the_worst_case_requirement"] for r in rows),
        "smallest_headroom": min(float(r["headroom"]) for r in rows),
        "finding": NO_CELLULAR_CHANNEL_REFUSES_THE_REQUIREMENT,
    }


def replacement_does_not_dilute_a_self_renewing_pool() -> dict[str, object]:
    """Why constant pool size under local self-renewal is neutral for the activated fraction.

    If cells die at rate ``d`` and are replaced by division of a cell drawn from the surviving pool,
    the expected change in the activated fraction ``A`` is ``-d*A + d*A = 0``. Dilution needs an
    influx from outside the pool, and that influx is what PMID 32198351's unchanged F4/80+ count
    refuses. The argument is a mean-field one and is labelled as such.
    """
    d = RESIDENT_MICROGLIAL_DEATH_RATE_PER_DAY
    activated = 0.5
    removed = d * activated
    added = d * activated
    return {
        "death_rate_per_day": d,
        "activated_fraction_used_for_the_illustration": activated,
        "activated_cells_removed_per_day": removed,
        "activated_cells_added_per_day_by_local_replacement": added,
        "net_change_in_activated_fraction_per_day": added - removed,
        "replacement_is_neutral": math.isclose(added, removed),
        "what_would_make_it_dilute": (
            "influx of naive cells from outside the pool, i.e. monocyte recruitment, which is the "
            "very thing PMID 32198351's unchanged F4/80+ count refuses"
        ),
        "this_is_a_mean_field_argument": (
            "it holds in expectation over the pool, not cell by cell, and it assumes the dividing "
            "neighbour is drawn from the same pool with the same activated fraction, which PMID "
            "28076784's spatial coupling of death and proliferation supports but does not prove"
        ),
        "finding": THE_POOL_THAT_CANNOT_GROW_IS_THE_POOL_THAT_CAN_REMEMBER,
    }


# --------------------------------------------------------------------------------------
# The observational floor
# --------------------------------------------------------------------------------------


def residual_fraction_that_would_refuse(observed_days: float) -> float:
    """Residual fraction at which an observation at ``observed_days`` still fails the requirement.

    A state present at ``observed_days`` is compatible with failing report 162's worst-case
    requirement only if what remained at that time was below this fraction of the initial increment.
    """
    if observed_days <= 0.0:
        raise ValueError("observed_days must be positive")
    _, worst_requirement = requirement_bracket_days()
    return 2.0 ** (-observed_days / worst_requirement)


def observation_audit(residual_fraction: float = 0.1) -> dict[str, object]:
    """What each persistence observation implies, read conservatively.

    ``residual_fraction`` is how much of the initial increment is assumed still present at the
    observation time. Reading it low is conservative: it gives the shortest half-life the
    observation permits.
    """
    best_requirement, worst_requirement = requirement_bracket_days()
    rows = tuple(
        {
            "compartment": o.compartment,
            "species": o.species,
            "pmid": o.pmid,
            "observed_days": o.observed_days,
            "is_resident_pool": o.is_resident_pool,
            "implied_half_life_days": o.implied_half_life_days(residual_fraction),
            "clears_the_worst_case": o.implied_half_life_days(residual_fraction) >= worst_requirement,
            "refusing_residual_fraction": residual_fraction_that_would_refuse(o.observed_days),
            "readout": o.readout,
        }
        for o in TRAINED_STATE_OBSERVATIONS
    )
    return {
        "residual_fraction_assumed": residual_fraction,
        "best_case_requirement_days": best_requirement,
        "worst_case_requirement_days": worst_requirement,
        "observations": rows,
        "all_clear_the_worst_case": all(r["clears_the_worst_case"] for r in rows),
        "resident_pool_observations": tuple(r["pmid"] for r in rows if r["is_resident_pool"]),
        "nearest_compartment_pmid": TRAINED_STATE_OBSERVATIONS[0].pmid,
    }


def the_only_resident_pool_tested_at_another_site_was_not_trained() -> dict[str, object]:
    """The counter-finding, reported as a refusal and not explained away.

    PMID 30794653 vaccinated calves by aerosol and found circulating mononuclear cells trained for
    at least three months while **alveolar macrophages -- the resident pool at the exposed mucosal
    site -- were not**. That is the only large-animal study here that separated a resident pool from
    a circulating one, and it separated them in the direction that hurts.
    """
    return {
        "pmid": "30794653",
        "species": "bovine (calf)",
        "circulating_pool": "trained, for at least three months",
        "resident_pool_at_the_exposed_site": "not trained; no enhanced response to secondary stimulation",
        "why_it_matters_here": (
            "report 162's effector pool is resident, and report 126's corollary puts the index "
            "disease in meningeal and parenchymal vessels while report 133's arm sits in the "
            "endoneurium of a nerve trunk. Neither is brain parenchyma, which is where the "
            "six-month resident-pool persistence was measured."
        ),
        "why_it_is_not_decisive_either": (
            "the calf stimulus was remote from the alveolus in the sense that matters -- aerosol BCG "
            "trains via the bone marrow progenitor compartment that feeds blood, not via a local "
            "signal on the resident cell -- whereas report 162's stimulus is a drug acting on "
            "tumour cells inside the same compartment as the effector. Remote induction failing at a "
            "resident pool does not establish that local induction fails there."
        ),
        "how_it_is_carried": "as an OPEN counter-finding, not as a closed objection and not as noise",
    }


def the_steady_state_pool_size_leaves_report_133_untouched() -> dict[str, object]:
    """Check that microglial turnover does not move report 133's resident phagocytic bracket."""
    from canine_onc.escape.l6_receptor_carrying_effector import (
        RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
    )

    turnover = RESIDENT_MICROGLIAL_DEATH_RATE_PER_DAY
    return {
        "resident_phagocytic_bracket_per_day": RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
        "resident_turnover_per_day": turnover,
        "ratio_of_turnover_to_the_slowest_kill_rate": turnover / RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY[0],
        "pool_number_is_constant": (
            "PMID 28076784 shows microglial number steady from late postnatal stages until ageing, "
            "maintained by coupled proliferation and apoptosis. The kill rate is per-effector per "
            "day on a pool of constant size, so turnover at 1.23% per day neither raises nor lowers "
            "it."
        ),
        "report_133_is_unaffected": True,
    }


# --------------------------------------------------------------------------------------
# Robustness
# --------------------------------------------------------------------------------------


def _state_half_life_closes(half_life_days: float) -> bool:
    """Whether a given state half-life meets the governing stratum at a one-day induction."""
    required = required_decay_half_life_days(ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], 1.0)
    if required is None:
        return False
    return half_life_days >= required


def sweep_state_half_life() -> object:
    """Sweep the activated state's half-life from one day to one year.

    The bracket is chosen to be able to refuse: at the floor the state is gone between cycles and the
    governing stratum fails, at the ceiling it is effectively permanent and the stratum clears. A
    sweep over this range therefore measures the biology and not the range, which report 150's rule
    requires.
    """
    lo, hi = STATE_HALF_LIFE_SWEEP_DAYS
    return sweep(
        "activated state decay half-life (days)",
        lo,
        hi,
        _state_half_life_closes,
        contingent_on=(
            "a one-day induction half-time",
            "report 162's activation model and its A = 1 normalisation",
            "the MGMT-proficient stratum, which report 120's rule makes governing",
        ),
    )


def persistence_monte_carlo(
    n: int = 20000,
    seed: int = 163,
) -> dict[str, object]:
    """Sample the two unmeasured rate constants, over a range that can refuse.

    The induction half-time is drawn uniformly over report 162's grid range, which is a stipulation.
    The state half-life is drawn log-uniformly from one day -- a state gone between cycles -- to the
    longest persistence observed in the nearest compartment. That floor is deliberately *below* the
    cellular ceiling, because a prior whose floor already clears the requirement measures the choice
    of prior and not the biology, which report 150's rule forbids reporting.

    The result also reports the sub-range above the cellular ceiling separately. That sub-range is
    unanimous **by construction**, since the ceiling exceeds the requirement, so it is published as a
    restatement of ``no_cellular_channel_refuses`` and never as independent support for it.
    """
    rng = random.Random(seed)
    floor = STATE_HALF_LIFE_SWEEP_DAYS[0]
    ceiling = max(o.observed_days for o in TRAINED_STATE_OBSERVATIONS)
    cellular = worst_cellular_ceiling_days()
    log_lo, log_hi = math.log(floor), math.log(ceiling)
    met = {"MGMT-proficient": 0, "MGMT-deficient": 0}
    above_ceiling = 0
    above_ceiling_met = 0
    activations: list[float] = []
    for _ in range(n):
        induction = rng.uniform(0.25, 3.0)
        half_life = math.exp(rng.uniform(log_lo, log_hi))
        achieved = mean_activation(induction, half_life)
        activations.append(achieved)
        governing_met = False
        for label, increase in (
            ("MGMT-proficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]),
            ("MGMT-deficient", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1]),
        ):
            if achieved >= required_primed_fraction(increase, KINETIC_TRANSFER_FLOOR):
                met[label] += 1
                if label == "MGMT-proficient":
                    governing_met = True
        if half_life >= cellular:
            above_ceiling += 1
            if governing_met:
                above_ceiling_met += 1
    activations.sort()
    return {
        "n_samples": n,
        "half_life_prior_floor_days": floor,
        "half_life_prior_ceiling_days": ceiling,
        "the_prior_floor_is_below_the_requirement_so_the_draw_can_refuse": floor
        < requirement_bracket_days()[0],
        "fraction_meeting_the_governing_stratum": met["MGMT-proficient"] / n,
        "fraction_meeting_the_permissive_stratum": met["MGMT-deficient"] / n,
        "median_mean_activation": activations[n // 2],
        "minimum_mean_activation": activations[0],
        "cellular_ceiling_days": cellular,
        "samples_above_the_cellular_ceiling": above_ceiling,
        "fraction_of_those_meeting_the_governing_stratum": (
            above_ceiling_met / above_ceiling if above_ceiling else float("nan")
        ),
        "that_sub_range_is_unanimous_by_construction": (
            "the cellular ceiling exceeds report 162's worst-case requirement, so every draw above "
            "it must meet the requirement. This figure restates no_cellular_channel_refuses and is "
            "not independent support for it; it is reported so the restatement is visible rather "
            "than mistaken for a second line of evidence."
        ),
        "what_the_refusing_part_of_the_range_shows": (
            "below the cellular ceiling the draw does refuse, and the fraction that meets the "
            "governing stratum is the share of that range which is long enough. The informative "
            "content of this Monte Carlo is that share, not the unanimity above the ceiling."
        ),
        "the_prior_sensitive_input": (
            "the uniform draw on induction half-time over report 162's grid range. Nothing measures "
            "it, and the requirement on decay depends on it."
        ),
    }


# --------------------------------------------------------------------------------------
# Decision
# --------------------------------------------------------------------------------------


def what_the_persistence_ceiling_does_not_show() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "That L6 is closed. It lifts one of the three standing objections to the priming arm -- "
            "report 161's schedule refusal of the governing stratum. The route remains PARTIAL and "
            "the programme NOT DURABLE. AMENDED BY REPORT 164: this report also named report 159's "
            "regional minimum as a standing objection and ranked it first. That is withdrawn. "
            "Report 157's surviving corner already takes the permeability bracket at its low end, "
            "which is the same worst region report 159 identified, so the minimum was never "
            "standing outside this chain. See l6_space_time_composition."
        ),
        (
            "That the persisting readout is the killing readout. Six-month persistence in PMID "
            "29643512 is of epigenetic reprogramming and an inflammatory transcriptional phenotype; "
            "report 162's A is the fraction at which a phagocytic-index increase against an "
            "opsonised target is realised. No work here connects their decay constants."
        ),
        (
            "That site transfers inside the resident myeloid compartment. PMID 30794653 found "
            "circulating bovine cells trained and resident alveolar macrophages not. That is the "
            "only large-animal study here that separated the two, and it separated them against "
            "this argument."
        ),
        (
            "Any canine number. Microglial turnover is mouse and human, innate-memory duration is "
            "mouse, human and bovine. There is no canine microglial proliferation index and no "
            "canine innate-memory duration in this report."
        ),
        (
            "That the induction half-time is known. It is still unmeasured, so what is published is "
            "a requirement surface over two constants, one of which this report bounds and the "
            "other of which it does not."
        ),
        (
            "That the persistence observations have fitted decay constants. None of the four papers "
            "fits one; each reports the state still present at a time. The implied half-lives here "
            "come from assuming a residual fraction, which is a stipulation, and the audit reports "
            "the refusing residual instead of hiding behind the assumed one."
        ),
        (
            "That mean-field replacement neutrality holds cell by cell. It holds in expectation, "
            "and it assumes the dividing neighbour carries the pool's average activated fraction. "
            "PMID 28076784's spatial coupling of death and proliferation supports that and does not "
            "prove it."
        ),
    )


def decide_persistence_ceiling() -> dict[str, object]:
    """Decide what report 163 moves, and say plainly what it does not."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    cellular = no_cellular_channel_refuses()
    observations = observation_audit()
    monte = persistence_monte_carlo()
    summary = program_closure_summary()
    return {
        "term_priced": "the decay half-life report 162 reduced the route's residue to",
        "cellular_ceiling_days": cellular["binding_ceiling_days"],
        "worst_case_requirement_days": cellular["worst_case_requirement_days"],
        "every_cellular_channel_clears": cellular["every_channel_clears"],
        "smallest_cellular_headroom": cellular["smallest_headroom"],
        "nearest_compartment_persistence_days": TRAINED_STATE_OBSERVATIONS[0].observed_days,
        "residual_that_would_refuse_at_that_time": residual_fraction_that_would_refuse(
            TRAINED_STATE_OBSERVATIONS[0].observed_days
        ),
        "all_observations_clear_the_worst_case": observations["all_clear_the_worst_case"],
        "monte_carlo_fraction_meeting_the_governing_stratum": monte[
            "fraction_meeting_the_governing_stratum"
        ],
        "sweep_verdict": sweep_state_half_life().verdict.name,
        "counter_finding": the_only_resident_pool_tested_at_another_site_was_not_trained()["pmid"],
        "report_133_is_unaffected": the_steady_state_pool_size_leaves_report_133_untouched()[
            "report_133_is_unaffected"
        ],
        "objection_lifted": (
            "report 161's schedule refusal of the MGMT-proficient stratum: the memory term needed "
            "to cover a 3.5-fold duty-cycle shortfall is bounded above the requirement by every "
            "cellular channel and by four persistence observations"
        ),
        "objections_remaining": (
            (
                "report 159's regional minimum in space, which report 162 item 7 declined to "
                "combine with the time average"
            ),
            "the readout mismatch between a persisting inflammatory phenotype and a phagocytic index",
            "site transfer inside the resident myeloid compartment, which PMID 30794653 refuses once",
        ),
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL" if "L6" in summary["partial"] else "MOVED",
        "programme_verdict": summary["verdict"],
        "what_changed": (
            "report 162 called the residue unmeasured; it is bounded. Every cell-biological channel "
            "that could erase the activated state is slower than the requirement, the nearest "
            "compartment's state has been observed to persist for at least six months, and the "
            "measurement that refused accumulation-by-recruitment is what removes the dilution term. "
            "Report 161's schedule refusal no longer binds."
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, the readout that persists is not the "
            "readout that kills, and the one large-animal study that separated a resident pool from "
            "a circulating one found the resident pool untrained"
        ),
    }


def persistence_ceiling_claim() -> Claim:
    """The graded claim."""
    cellular = no_cellular_channel_refuses()
    ceiling = float(cellular["binding_ceiling_days"])
    requirement = float(cellular["worst_case_requirement_days"])
    nearest = TRAINED_STATE_OBSERVATIONS[0]
    refusing = residual_fraction_that_would_refuse(nearest.observed_days)
    return Claim(
        name="L6 effector persistence is bounded above report 162's requirement",
        statement=(
            "Report 162 reduced this route's residue to the decay half-life of an activated "
            "resident-effector state and called it unmeasured. It is bounded from both sides. From "
            "above, no state outlasts its carrier: PMID 28076784's live imaging gives resident "
            "microglial death at 1.23% and division at 0.79% per day in mouse with a human "
            "proliferation index near 2%, so the fastest cellular erasure channel implies a "
            f"half-life of {ceiling:.1f} days against report 162's worst-case requirement of "
            f"{requirement:.1f} -- {ceiling / requirement:.2f}x headroom, with no channel refusing. "
            "From below, PMID 29643512 reports epigenetic reprogramming of brain-resident "
            "macrophages persisting at least six months in vivo, PMID 39043180 reports "
            "transplantable pro-inflammatory tissue-macrophage states at three months, and PMID "
            "24192057 and PMID 30794653 report three-month circulating persistence in human and in "
            "calf; for the nearest observation to be compatible with failing, its residual would "
            f"have to be below {refusing:.2%} of the initial increment. Separately, the unchanged "
            "F4/80+ count that refused accumulation-by-recruitment is what removes the dilution "
            "term, since a pool held at constant number by local coupled proliferation and "
            "apoptosis replaces a dying cell from its own activated fraction. Report 161's schedule "
            "refusal of the governing stratum therefore no longer binds. The route does not close: "
            "the readout that persists is an inflammatory phenotype and not a phagocytic index, and "
            "the one large-animal study separating a resident pool from a circulating one found the "
            "resident pool untrained."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 28076784 (mouse two-photon resident death 1.23%/day, division 0.79%/day, "
                "population renewal ~96 days, human proliferation index ~2%); PMID 29643512 "
                "(microglial epigenetic reprogramming persisting at least six months in vivo); PMID "
                "39043180 (transplantable pro-inflammatory tissue-macrophage states to 3 months); "
                "PMID 24192057 (human monocyte training at 2 weeks and 3 months, less pronounced at "
                "1 year); PMID 30794653 (bovine circulating training to at least 3 months, alveolar "
                "macrophages NOT trained); report 162's requirement surface"
            ),
            note=(
                "Bounds a quantity report 162 declared unmeasured, and lifts report 161's schedule "
                "objection without closing the route. The binding limitation is a readout mismatch, "
                "not a missing number: six-month persistence is of an inflammatory transcriptional "
                "state while the requirement is on a phagocytic index. The bovine alveolar-"
                "macrophage result is carried as an open counter-finding."
            ),
            transfer_direction=(
                "mouse olfactory-bulb and cortical microglial dynamics to canine CNS resident "
                "myeloid cells; mouse brain-resident macrophage epigenetics and murine and human "
                "tissue-macrophage states to the same; human and bovine circulating monocyte "
                "training to a canine resident pool; brain parenchyma to meningeal and parenchymal "
                "vessels and to the endoneurium of a nerve trunk"
            ),
            scope="stratum",
            scope_fraction=0.5,
            scope_basis=(
                "the MGMT-proficient stratum, whose fraction of canine lymphoma is unmeasured and "
                "which report 120's rule makes governing at any non-zero size"
            ),
            transferred_value=RESIDENT_MICROGLIAL_DEATH_RATE_PER_DAY,
            transferred_from=(
                "resident mouse microglial death rate by repeated two-photon imaging of identified "
                "cells in CX3CR1-GFP olfactory bulb"
            ),
            stipulated_inputs=(
                (
                    "that the decay constant of a persisting inflammatory or epigenetic state is "
                    "the decay constant of the phagocytic-index increase report 162 normalises on"
                ),
                (
                    "that a resident myeloid pool in canine meninges, perivascular space or "
                    "endoneurium behaves like mouse brain parenchymal microglia, which PMID "
                    "30794653 refuses once at a mucosal site"
                ),
                (
                    "that local coupled proliferation and apoptosis draws the dividing neighbour "
                    "from a pool carrying the average activated fraction"
                ),
                (
                    "that the residual fraction assumed in the observation audit, 10% of the "
                    "initial increment at the observation time, is not generous; the refusing "
                    "residual is published alongside it so the reader can substitute their own"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "effector-memory", "trained-immunity", "report-163"),
    )
