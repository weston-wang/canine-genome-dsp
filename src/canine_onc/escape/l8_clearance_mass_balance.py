"""The effector capacity does not need counting. It is fixed by a conservation law.

Report 099 reduced the phagocytic arm to ``k = rho * lambda * epsilon`` and stated the blocker
as a count: macrophages per hundred tumour cells, published only as a figure. That framing was
one step short. **``rho`` and ``lambda`` never need to be known separately, and their product
does not need to be counted at all -- it is fixed by cell-loss mass balance.**

The identity
------------
``rho * lambda`` is (macrophages per tumour cell) times (engulfment events per macrophage per
day), which is **engulfment events per tumour cell per day**. At steady state that is exactly
the rate at which tumour cells are being cleared, and in a lymph node full of tingible body
macrophages the thing being cleared is lymphoma cells. So

    rho * lambda = d = b - g

where ``b`` is the tumour's birth rate and ``g`` its net growth rate. Not a model of the
effector compartment: an accounting identity on the tumour. The effector density and the
per-macrophage throughput cancel, and with them the count report 099 could not read.

Both inputs are canine
----------------------
* ``g = 0.090/day`` -- the untreated net growth rate, which is this ledger's own bar, derived in
  report 094 from PMID 9839202's untreated canine survival.
* ``b`` -- from PMID 33816589, which reports a Ki-67 index in canine high-grade B-cell lymphoma
  of 32.8% and then says the figure was *"severely affected by the presence of macrophages and,
  when recalculating the index excluding these cells, the index increased to 84%"*. 84% is the
  growth fraction of the neoplastic population. ``b = 0.84 / T_c``, with the cell cycle time
  swept over 16-48 h rather than chosen.

The same paper supplies an independent check. It measures an apoptotic index -- *"the percentage
of apoptotic cells and apoptotic bodies on the total number of tumor cells"* -- of **23.5 to
68.5% (median 39.5%)**, and reports *"numerous tingible body macrophages, phagocytizing abundant
apoptotic debris and creating a starry-sky pattern, observed diffusely"*. Dividing that index by
the mass-balance loss rate gives the time apoptotic material stays visible, and the answer lands
at roughly half a day -- which is what digestion of a whole lymphocyte inside a macrophage takes,
and is flatly inconsistent with reading the index as the few-hour lifetime of a *free* apoptotic
cell. The two measurements agree on the picture the histology shows: the counted apoptotic
material is mostly already inside macrophages.

CORRECTED in report 101: "capacity" is the wrong word
-------------------------------------------------------
``b - g`` is the clearance the compartment **performs**, not the clearance it *can* perform. The
performed flux bounds capacity from below, so every number below is a floor and the ``epsilon``
threshold derived from it is an upper bound on what is required -- the conclusions stand. But the
distinction is load-bearing elsewhere: report 101 derives a blockade response ratio above 1.0,
which is coherent only because the spontaneous flux was not capacity-limited. Read "capacity" in
this module as "performed clearance flux" throughout.

What this leaves
----------------
``rho * lambda`` measured, the bar is met iff ``epsilon >= bar / (b - g)``, where ``epsilon`` is
how engulfable CD47 blockade makes a *viable* lymphoma cell relative to an apoptotic one. The
threshold is a few tenths, not a count nobody has made.

And ``epsilon``'s mechanism is specific rather than opaque. An apoptotic cell is eaten because it
(a) exposes phosphatidylserine and (b) loses its CD47 "don't eat me" display. **CD47 blockade on
a viable cell reproduces (b) exactly -- the same molecular change -- and not (a).** So
``epsilon`` is the share of engulfment that loss of the inhibitory signal supplies without the
PS signal. PMID 27856424's monotherapy arm demonstrates it is not zero: viable CLBL-1, no
opsonin, no PS exposure, eradicated in half the animals.

The scope limit, which is real
-------------------------------
PMID 33816589 is **Burkitt-like lymphoma**, which it reports as about 2% of nodal canine
lymphomas, and the paper explicitly proposes the high apoptotic index as *"a valid feature to
differentiate canine B-LL from DLBCL"*. The apoptotic index therefore cannot be carried to
DLBCL, and neither can the growth fraction without argument. This module scopes its claim to the
histotype it was measured in and declares the fraction, rather than quietly reading a 2% stratum
as the whole disease -- which is what invariant 2 and ``Provenance.scope`` exist to prevent.

So the route does not close here either. What changes is which half is open: the effector
capacity half is now **measured and exceeded by roughly 4 to 13 times**, in the right species,
disease class and compartment, and the open half is a single relative efficiency with a stated
threshold.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY

__all__ = [
    "APOPTOTIC_INDEX_RANGE",
    "BURKITT_LIKE_SHARE_OF_NODAL_LYMPHOMA",
    "CELL_CYCLE_SWEEP_HOURS",
    "KI67_EXCLUDING_MACROPHAGES",
    "KI67_INCLUDING_MACROPHAGES",
    "ClearanceCapacity",
    "clearance_capacity",
    "implied_debris_persistence_hours",
    "required_relative_engulfability",
    "the_count_cancels",
    "the_scope_limit_is_the_histotype",
    "what_the_mass_balance_moves",
    "why_epsilon_is_not_opaque",
]

#: PMID 33816589: Ki-67 index as counted, with macrophages in the denominator.
KI67_INCLUDING_MACROPHAGES: float = 0.328

#: PMID 33816589: "when recalculating the index excluding these cells, the index increased to
#: 84%" -- the growth fraction of the neoplastic population itself.
KI67_EXCLUDING_MACROPHAGES: float = 0.84

#: PMID 33816589: apoptotic cells and apoptotic bodies as a percentage of tumour cells,
#: 23.5-68.5% (mean 42.5%, median 39.5%). Hot-spot selected ("areas of highest apoptotic
#: activity were selected"), so the low end is the conservative anchor.
APOPTOTIC_INDEX_RANGE: tuple[float, float] = (0.235, 0.685)

#: Cell cycle time for an aggressive lymphoma, in hours. Swept, not chosen: 16 h is near the
#: fastest any mammalian tumour cell cycles, 48 h near the slowest for a high-grade lymphoma.
CELL_CYCLE_SWEEP_HOURS: tuple[float, float] = (16.0, 48.0)

#: PMID 33816589: canine Burkitt-like lymphoma "accounting for 2% of nodal canine lymphomas".
BURKITT_LIKE_SHARE_OF_NODAL_LYMPHOMA: float = 0.02


@dataclass(frozen=True)
class ClearanceCapacity:
    """Engulfment events per tumour cell per day, from cell-loss mass balance."""

    cell_cycle_hours: float
    growth_fraction: float
    birth_per_day: float
    net_growth_per_day: float
    loss_per_day: float
    multiple_of_bar: float

    def __post_init__(self) -> None:
        if self.cell_cycle_hours <= 0:
            raise ValueError("cell cycle time must be positive")
        if not 0.0 < self.growth_fraction <= 1.0:
            raise ValueError("growth fraction must lie in (0, 1]")
        if self.loss_per_day <= 0:
            raise ValueError(
                f"a cell cycle of {self.cell_cycle_hours} h at growth fraction "
                f"{self.growth_fraction} gives a birth rate of {self.birth_per_day:.4f}/day, "
                f"at or below the measured net growth of {self.net_growth_per_day}/day. That "
                "leaves no cell loss to clear, which contradicts the tingible body macrophages "
                "the same section shows; the cycle time is too slow to be consistent with the "
                "measured growth."
            )


def clearance_capacity(
    *,
    cell_cycle_hours: float,
    growth_fraction: float = KI67_EXCLUDING_MACROPHAGES,
    net_growth_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> ClearanceCapacity:
    """``rho * lambda = b - g``: engulfment events per tumour cell per day.

    The effector density and the per-macrophage throughput appear nowhere. Their product is an
    accounting consequence of the tumour's own birth and net growth rates, and the histology
    says what is doing the clearing.
    """
    birth = growth_fraction / (cell_cycle_hours / 24.0)
    loss = birth - net_growth_per_day
    return ClearanceCapacity(
        cell_cycle_hours=cell_cycle_hours,
        growth_fraction=growth_fraction,
        birth_per_day=birth,
        net_growth_per_day=net_growth_per_day,
        loss_per_day=loss,
        multiple_of_bar=loss / LYMPHOMA_BAR_PER_DAY,
    )


def required_relative_engulfability(
    *, cell_cycle_hours: float, growth_fraction: float = KI67_EXCLUDING_MACROPHAGES
) -> dict[str, float | bool]:
    """``epsilon >= bar / (b - g)``: how edible blockade must make a viable cell.

    Relative to an apoptotic one, because the measured capacity was generated by clearing
    apoptotic cells. A value above 1 would mean blockade must make a viable cell *more*
    engulfable than an apoptotic one, which the mechanism cannot deliver -- CD47 loss is one of
    the two signals an apoptotic cell carries, not both.
    """
    capacity = clearance_capacity(
        cell_cycle_hours=cell_cycle_hours, growth_fraction=growth_fraction
    )
    epsilon = LYMPHOMA_BAR_PER_DAY / capacity.loss_per_day
    return {
        "cell_cycle_hours": cell_cycle_hours,
        "clearance_capacity_per_day": capacity.loss_per_day,
        "capacity_multiple_of_bar": capacity.multiple_of_bar,
        "required_relative_engulfability": epsilon,
        "reachable_in_principle": epsilon <= 1.0,
    }


def implied_debris_persistence_hours(
    *, cell_cycle_hours: float, apoptotic_index: float
) -> dict[str, float | str]:
    """Cross-check: two independent canine measurements agree on a digestion time.

    The apoptotic index is a standing fraction; the mass balance gives a flux. Their quotient is
    how long apoptotic material stays countable. If the index were free apoptotic cells, that
    quotient should land near the few hours such cells survive before clearance. It does not --
    it lands near half a day, which is digestion of a whole lymphocyte inside a macrophage, and
    is what the starry-sky histology shows.
    """
    if not 0.0 < apoptotic_index <= 1.0:
        raise ValueError("apoptotic index must lie in (0, 1]")
    capacity = clearance_capacity(cell_cycle_hours=cell_cycle_hours)
    hours = 24.0 * apoptotic_index / capacity.loss_per_day
    return {
        "apoptotic_index": apoptotic_index,
        "clearance_capacity_per_day": capacity.loss_per_day,
        "implied_persistence_hours": hours,
        "reading_it_supports": (
            "engulfed debris inside a tingible body macrophage, digestion-limited"
            if hours > 6.0
            else "a free apoptotic cell awaiting clearance"
        ),
    }


def the_count_cancels() -> dict[str, object]:
    """Why report 099's blocker was one step short of the identity that removes it."""
    return {
        "report_099_blocker": (
            "macrophages per hundred tumour cells, measured in 25 dogs but published only as a "
            "figure"
        ),
        "why_it_cancels": (
            "rho * lambda is (macrophages per tumour cell) x (engulfment events per macrophage "
            "per day) = engulfment events per tumour cell per day. At steady state that is the "
            "clearance flux, which equals the tumour's cell loss rate b - g. Neither factor is "
            "needed separately and neither has to be counted."
        ),
        "what_makes_it_an_identity_not_a_model": (
            "it is accounting on the tumour population, not a description of the effector. The "
            "histology supplies the only substantive premise -- that what clears the loss is "
            "macrophages -- and tingible body macrophages phagocytosing apoptotic debris are "
            "reported diffusely in exactly these sections."
        ),
        "the_inputs": {
            "net_growth_per_day": LYMPHOMA_BAR_PER_DAY,
            "net_growth_source": "report 094, derived from PMID 9839202 untreated canine survival",
            "growth_fraction": KI67_EXCLUDING_MACROPHAGES,
            "growth_fraction_source": (
                "PMID 33816589: Ki-67 'severely affected by the presence of macrophages and, "
                "when recalculating the index excluding these cells, the index increased to 84%'"
            ),
            "cell_cycle_hours_swept": CELL_CYCLE_SWEEP_HOURS,
        },
        "what_is_still_open": (
            "epsilon -- how engulfable CD47 blockade makes a viable lymphoma cell relative to an "
            "apoptotic one. The capacity half of report 099's requirement is answered; the "
            "efficiency half is not."
        ),
    }


def why_epsilon_is_not_opaque() -> dict[str, object]:
    """The remaining quantity has a named mechanism and a measured lower bound above zero."""
    return {
        "what_an_apoptotic_cell_carries": (
            "two signals: exposed phosphatidylserine ('eat me') and loss of CD47 display "
            "('don't eat me' removed)"
        ),
        "what_blockade_reproduces": (
            "the second, exactly -- the same molecular change at the same receptor -- and not "
            "the first"
        ),
        "so_what_epsilon_is": (
            "the share of engulfment that removal of the inhibitory signal supplies on its own, "
            "without the PS signal. Not an unknown constant: a decomposition of a two-signal "
            "decision into its measured halves."
        ),
        "measured_lower_bound": (
            "above zero. PMID 27856424's monotherapy arm gave viable CLBL-1 -- no opsonin, no PS "
            "exposure -- and left 50% of animals with no evidence of disease at 200 days while "
            "every control died."
        ),
        "what_is_not_measured": (
            "the magnitude. The in-vitro canine assay that would give it reports percent of "
            "macrophages positive at a single 2-hour timepoint, in a figure, and in any case "
            "measures the absolute rather than the relative efficiency."
        ),
        "why_this_is_a_better_gap_than_report_099s": (
            "a count nobody published as a number has become a ratio between two arms of an "
            "assay that has already been run on canine cells, with one arm's effect demonstrated "
            "in vivo"
        ),
    }


def the_scope_limit_is_the_histotype() -> dict[str, object]:
    """The measurement is in a 2% histotype, and the source says this variable differs."""
    return {
        "histotype_measured": "canine Burkitt-like lymphoma (B-LL)",
        "share_of_nodal_canine_lymphoma": BURKITT_LIKE_SHARE_OF_NODAL_LYMPHOMA,
        "the_ledgers_disease": "multicentric B-cell lymphoma, DLBCL-dominant",
        "why_the_apoptotic_index_cannot_be_carried": (
            "PMID 33816589 proposes the high apoptotic index as 'a valid feature to "
            "differentiate canine B-LL from DLBCL'. A variable the source offers as a "
            "discriminator between two histotypes is the last thing to transfer between them."
        ),
        "what_this_module_does_about_it": (
            "scopes the claim to the histotype and declares the fraction, rather than reading a "
            "2% stratum as the whole disease. The apoptotic index is used only as a consistency "
            "check on the digestion time, never as an input to the capacity."
        ),
        "what_would_lift_the_scope": (
            "a macrophage-excluded Ki-67 index in canine DLBCL. The correction PMID 33816589 "
            "performed -- recounting with macrophages out of the denominator -- is a "
            "recalculation of an index already reported for DLBCL in several series, not a new "
            "experiment."
        ),
        "the_honest_reading": (
            "the capacity derivation is MEASURED in 2% of nodal canine lymphoma and TRANSFERRED "
            "to the rest. That is a transfer with a written direction, not a measurement of the "
            "ledger's disease."
        ),
    }


def what_the_mass_balance_moves() -> tuple[Claim, ...]:
    """Graded claims. The capacity half closes; the efficiency half does not."""
    slow = required_relative_engulfability(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[1])
    fast = required_relative_engulfability(cell_cycle_hours=CELL_CYCLE_SWEEP_HOURS[0])
    return (
        Claim(
            name="the_effector_capacity_is_an_accounting_identity_not_a_count",
            statement=(
                f"rho * lambda = b - g, so the effector density and per-macrophage throughput "
                f"cancel. With the macrophage-excluded growth fraction of 0.84 and the measured "
                f"untreated net growth of {LYMPHOMA_BAR_PER_DAY}/day, the clearance capacity is "
                f"{float(slow['clearance_capacity_per_day']):.4f} to "
                f"{float(fast['clearance_capacity_per_day']):.4f} engulfment events per tumour "
                f"cell per day across the swept cycle time -- "
                f"{float(slow['capacity_multiple_of_bar']):.2f}x to "
                f"{float(fast['capacity_multiple_of_bar']):.2f}x the bar. Report 099's "
                f"unreadable count is not needed."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source=(
                    "PMID 33816589 (Aresu et al., Front Vet Sci 2021) growth fraction; report "
                    "094 net growth from PMID 9839202"
                ),
                note=(
                    "An accounting identity on the tumour population, not a model of the "
                    "effector. Its one substantive premise -- that macrophages clear the loss -- "
                    "is what the same sections show as tingible body macrophages phagocytosing "
                    "apoptotic debris diffusely. The cell cycle time is swept, not chosen."
                ),
            ),
            tags=("L8", "capacity", "phagocytosis"),
        ),
        Claim(
            name="two_canine_measurements_agree_on_a_digestion_time",
            statement=(
                "Dividing the measured apoptotic index by the mass-balance flux gives the time "
                "apoptotic material stays countable, and it lands near half a day rather than "
                "the few hours a free apoptotic cell survives. The counted material is mostly "
                "already inside macrophages, which is what the starry-sky histology shows. Two "
                "independently measured quantities agree on one picture."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="PMID 33816589 apoptotic index and Ki-67, same 13 dogs",
                note=(
                    "A consistency check, not an input. The apoptotic index is hot-spot selected "
                    "('areas of highest apoptotic activity were selected'), so it is biased "
                    "upward and its low end is used."
                ),
            ),
            tags=("L8", "consistency"),
        ),
        Claim(
            name="the_capacity_is_measured_in_a_two_percent_histotype",
            statement=(
                "The growth fraction comes from canine Burkitt-like lymphoma, which the source "
                "reports as about 2% of nodal canine lymphomas, and the same paper proposes the "
                "high apoptotic index as a feature differentiating B-LL from DLBCL. Carrying the "
                "capacity to this ledger's DLBCL-dominant disease is a transfer across histotype."
            ),
            provenance=Provenance(
                grade=Grade.TRANSFERRED,
                source="PMID 33816589 (Aresu et al., Front Vet Sci 2021)",
                note=(
                    "Scoped and declared rather than read as the whole disease. What would lift "
                    "it is a recalculation, not a new experiment: a macrophage-excluded Ki-67 "
                    "index in canine DLBCL, where the uncorrected index is already reported."
                ),
                transfer_direction="canine B-LL -> canine DLBCL, same species and compartment",
                scope="stratum",
                scope_fraction=BURKITT_LIKE_SHARE_OF_NODAL_LYMPHOMA,
                scope_basis="PMID 33816589: B-LL 'accounting for 2% of nodal canine lymphomas'",
                transferred_value=KI67_EXCLUDING_MACROPHAGES,
                transferred_from=(
                    "13 dogs with histologically confirmed B-LL, Ki-67 recounted with "
                    "macrophages excluded from the denominator"
                ),
            ),
            tags=("L8", "scope"),
        ),
        Claim(
            name="the_open_half_is_one_relative_efficiency",
            statement=(
                f"With the capacity measured, the bar is met iff CD47 blockade makes a viable "
                f"lymphoma cell at least "
                f"{float(slow['required_relative_engulfability']):.3f} to "
                f"{float(fast['required_relative_engulfability']):.3f} as engulfable as an "
                f"apoptotic one. Blockade reproduces exactly one of the two signals an apoptotic "
                f"cell carries -- loss of CD47 display, not phosphatidylserine exposure -- so "
                f"this ratio is a decomposition rather than an unknown constant. It is "
                f"demonstrably above zero and its magnitude is unmeasured."
            ),
            provenance=Provenance(
                grade=Grade.ASSUMED,
                source="canine_onc.escape.l8_clearance_mass_balance",
                note=(
                    "Deliberately ASSUMED and load-bearing, so the route reads OPEN. The "
                    "monotherapy eradication in PMID 27856424 puts it above zero on viable cells "
                    "with no opsonin and no PS signal; nothing measures how far above."
                ),
            ),
            tags=("L4", "L5", "L6", "L7", "L8", "open"),
        ),
    )
