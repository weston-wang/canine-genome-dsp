"""The residual is one arm short by 0.020/day, and the program's own data shows that rate is reachable.

Reports 373 to 377 established that histiocytic sarcoma is the program's last open row, that its bar is
the only honest reading available, and that no conventional cohort can replace it. None of them asked
the narrower question: WHICH ARM WOULD EACH OPEN ROUTE NEED, AND BY HOW MUCH DOES THE PROGRAM MISS?

Enumerating the arms against the bar answers it in one line.

Exactly one arm clears the bar, and it is the one that cannot travel
-------------------------------------------------------------------
Of twelve arms in the extended programme -- six priced plus six forward candidates -- EXACTLY ONE sits
above the 0.190 bar:

    0.200  OVER   radiation to a localised lesion
    0.170         lomustine (CCNU)
    0.150         doxorubicin
    0.130         FORWARD canine GPX4 inhibitor (ferroptosis inducer)
    0.120         MEK inhibitor against a MAPK driver (trametinib class)
    0.110         FORWARD non-substrate cytotoxic
    0.100         liposomal clodronate (macrophage-directed)
    0.100         FORWARD alpha-emitter radioimmunotherapy
    0.100         FORWARD CNS-penetrant small molecule
    0.100         FORWARD quadruple checkpoint blockade
    0.090         FORWARD autophagy blocker
    0.080         FORWARD triple adhesion blocker

RADIATION TO A LOCALISED LESION IS GEOMETRICALLY RESTRICTED BY DEFINITION. It cannot reach a central
nervous system deposit, an efflux-competent clone seeded elsewhere, or a disseminated niche-adherent
population. SO THE ONE ARM THAT OUT-PACES THE BAR IS EXACTLY THE ONE THAT CANNOT FOLLOW THE TUMOUR.

Which is precisely the pattern in the open set
------------------------------------------------
Three routes CLOSE: L2 and L9 (antigen loss, immune evasion) and L5 (persister) -- the routes the
forward immunological and persister-directed arms address, none of which require out-pacing growth at a
single site.

Six routes STAY OPEN, and every one is about drug ACCESS or drug-independent survival somewhere the beam
is not: L1, L3 and L7 (efflux, bypass, clonal selection), L6 (sanctuary / CNS), L8 (niche / CAM-DR), and
L10 (metabolic plasticity).

THE OPEN SET IS NOT A RANDOM REMAINDER. It is the complement of what a localised beam can cover.

The shortfall is a number
--------------------------
The fastest SYSTEMIC arm is lomustine at 0.170/day against a bar of 0.190. THE PROGRAMME MISSES BY
0.020/DAY -- about twelve per cent on CCNU. Every forward candidate lands in the 0.08 to 0.13 band, so
THE FORWARD LAYER AS PRICED CANNOT CLOSE THIS ROW however many candidates are added, unless one of them
is priced above the bar.

That is the whole residual, stated as a falsifiable requirement: A SYSTEMIC HISTIOCYTIC SARCOMA ARM
DELIVERING AT LEAST 0.190/DAY. Not more evidence in general. One number.

And the number is reachable
----------------------------
The programme's own anchored data settles whether 0.190/day is beyond systemic therapy. It is not. Five
distinct program arm rates sit at or above it (0.20, 0.21, 0.23, 0.26, 0.27), and more tellingly, report
370's measured canine cohorts deliver above it with a 1960s vinca alkaloid:

    vincristine alone                              5.11 weeks -> 0.16/day   below the HS bar
    vincristine after three interferon injections   3.50 weeks -> 0.21/day   ABOVE the HS bar
    interferon alpha-2a and vincristine combined    3.17 weeks -> 0.23/day   ABOVE the HS bar

TWO OF THREE REAL CANINE COHORTS EXCEED THE HISTIOCYTIC SARCOMA BAR, with a systemic drug, in dogs. So
the gap is AGENT-SPECIFIC AND DISEASE-SPECIFIC, NOT PHYSICAL. A rate of 0.19/day is ordinary for
vincristine in a vincristine-sensitive tumour; it is simply not what lomustine does in histiocytic
sarcoma.

What this does and does not change
------------------------------------
IT CLOSES NO ROUTE. Six routes remain open and the bar is untouched. What it supplies is the SHAPE of
the remaining work: not a literature gap and not an impossibility, but a named shortfall of 0.020/day in
a single systemic arm, against a magnitude the programme has already measured elsewhere.

HISTIOCYTIC SARCOMA'S SIX ROUTES REMAIN OPEN AT THE ASSIGNED BAR. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import (
    FORWARD_CANDIDATE_ARMS,
    extend_with_forward_candidates,
)
from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS
from canine_onc.escape.three_instruments_converge_on_presentation import THE_THREE_ARM_TRIAL

__all__ = [
    "IT_CLOSES_NO_ROUTE",
    "THE_ONLY_SUPRA_BAR_ARM_IS_GEOMETRICALLY_RESTRICTED",
    "THE_OPEN_SET_IS_THE_COMPLEMENT_OF_A_BEAM",
    "THE_REQUIREMENT_IS_ONE_NUMBER",
    "TWO_REAL_COHORTS_ALREADY_EXCEED_THIS_BAR",
    "ArmAgainstTheBar",
    "the_only_supra_bar_arm_cannot_follow_the_tumour",
]

#: The one arm whose reach is restricted by geometry rather than by biology.
_LOCALISED = "radiation to a localised lesion"


@dataclass(frozen=True)
class ArmAgainstTheBar:
    """One arm of the extended programme, measured against the growth bar it must out-pace."""

    name: str
    kill_per_day: float
    bar: float

    def __post_init__(self) -> None:
        if self.kill_per_day <= 0:
            raise ValueError(f"{self.name}: an arm must kill at a positive rate")
        if self.bar <= 0:
            raise ValueError(f"{self.name}: the bar must be positive to be out-paced")

    @property
    def clears_the_bar(self) -> bool:
        """Whether this arm out-paces growth at all."""
        return self.kill_per_day > self.bar

    @property
    def can_follow_the_tumour(self) -> bool:
        """Whether this arm reaches wherever the tumour goes, or only where it is aimed."""
        return _LOCALISED not in self.name

    @property
    def shortfall(self) -> float:
        """How far short of the bar this arm falls, zero if it clears."""
        return 0.0 if self.clears_the_bar else round(self.bar - self.kill_per_day, 4)


def _arms() -> tuple[ArmAgainstTheBar, ...]:
    bar = growth_bar_for("histiocytic_sarcoma")
    extended = extend_with_forward_candidates(PROGRAM_ARM_SETS["histiocytic_sarcoma"]())
    return tuple(
        sorted(
            (ArmAgainstTheBar(a.name, a.kill_per_day, bar) for a in extended.arms),
            key=lambda a: -a.kill_per_day,
        )
    )


#: Why the one supra-bar arm does not help.
THE_ONLY_SUPRA_BAR_ARM_IS_GEOMETRICALLY_RESTRICTED: str = (
    "Of twelve arms in the extended programme -- six priced plus six forward candidates -- EXACTLY ONE "
    "sits above the 0.190 bar: RADIATION TO A LOCALISED LESION at 0.200/day. That arm is GEOMETRICALLY "
    "RESTRICTED BY DEFINITION: it cannot reach a central nervous system deposit, an efflux-competent "
    "clone seeded elsewhere, or a disseminated niche-adherent population. THE ONE ARM THAT OUT-PACES THE "
    "BAR IS EXACTLY THE ONE THAT CANNOT FOLLOW THE TUMOUR."
)

#: The open set is structured, not residual.
THE_OPEN_SET_IS_THE_COMPLEMENT_OF_A_BEAM: str = (
    "Three routes CLOSE -- L2 and L9 (antigen loss, immune evasion) and L5 (persister) -- the routes "
    "addressed by forward immunological and persister-directed arms, none of which require out-pacing "
    "growth at a single site. Six routes STAY OPEN and EVERY ONE IS ABOUT DRUG ACCESS OR "
    "DRUG-INDEPENDENT SURVIVAL SOMEWHERE THE BEAM IS NOT: L1, L3 and L7 (efflux, bypass, clonal "
    "selection), L6 (sanctuary / CNS), L8 (niche / CAM-DR) and L10 (metabolic plasticity). THE OPEN SET "
    "IS NOT A RANDOM REMAINDER; it is the complement of what a localised beam can cover."
)

#: The residual, stated as a requirement.
THE_REQUIREMENT_IS_ONE_NUMBER: str = (
    "The fastest SYSTEMIC arm is lomustine at 0.170/day against a bar of 0.190, so THE PROGRAMME MISSES "
    "BY 0.020/DAY -- about twelve per cent on CCNU. Every forward candidate lands in the 0.08 to 0.13 "
    "band, so THE FORWARD LAYER AS PRICED CANNOT CLOSE THIS ROW however many candidates are added, "
    "unless one is priced above the bar. That is the whole residual, as a falsifiable requirement: A "
    "SYSTEMIC HISTIOCYTIC SARCOMA ARM DELIVERING AT LEAST 0.190/DAY. Not more evidence in general. ONE "
    "NUMBER."
)

#: Whether that number is beyond systemic therapy.
TWO_REAL_COHORTS_ALREADY_EXCEED_THIS_BAR: str = (
    "The programme's own anchored data settles whether 0.190/day is beyond systemic therapy, AND IT IS "
    "NOT. Five distinct program arm rates sit at or above it, and report 370's MEASURED CANINE COHORTS "
    "deliver above it with a 1960s vinca alkaloid: vincristine alone at 5.11 weeks gives 0.16/day, below "
    "the bar; vincristine after three interferon injections at 3.50 weeks gives 0.21/day, ABOVE it; and "
    "interferon alpha-2a with vincristine at 3.17 weeks gives 0.23/day, ABOVE it. TWO OF THREE REAL "
    "CANINE COHORTS EXCEED THE HISTIOCYTIC SARCOMA BAR, with a systemic drug, in dogs. The gap is "
    "AGENT-SPECIFIC AND DISEASE-SPECIFIC, NOT PHYSICAL: 0.19/day is ordinary for vincristine in a "
    "vincristine-sensitive tumour; it is simply not what lomustine does in histiocytic sarcoma."
)

#: What this report does not do.
IT_CLOSES_NO_ROUTE: str = (
    "IT CLOSES NO ROUTE. Six routes remain open and the bar is untouched. What it supplies is THE SHAPE "
    "OF THE REMAINING WORK: not a literature gap and not an impossibility, but A NAMED SHORTFALL OF "
    "0.020/DAY IN A SINGLE SYSTEMIC ARM, against a magnitude the programme has already measured "
    "elsewhere. HISTIOCYTIC SARCOMA'S SIX ROUTES REMAIN OPEN AT THE ASSIGNED BAR, twenty-one of "
    "twenty-two."
)


def the_only_supra_bar_arm_cannot_follow_the_tumour() -> dict[str, object]:
    """Enumerate the extended arms against the bar and report the shortfall."""
    bar = growth_bar_for("histiocytic_sarcoma")
    arms = _arms()
    clearing = tuple(a for a in arms if a.clears_the_bar)
    systemic = tuple(a for a in arms if a.can_follow_the_tumour)
    status = derived_route_status(
        extend_with_forward_candidates(PROGRAM_ARM_SETS["histiocytic_sarcoma"]()),
        disease="histiocytic_sarcoma",
    )
    fastest_systemic = max(a.kill_per_day for a in systemic)
    return {
        "bar": bar,
        "arms_in_the_extended_programme": len(arms),
        "arms_clearing_the_bar": len(clearing),
        "the_clearing_arm": tuple(a.name for a in clearing),
        "the_clearing_arm_can_follow_the_tumour": all(a.can_follow_the_tumour for a in clearing),
        "fastest_systemic_arm": fastest_systemic,
        "systemic_shortfall": round(bar - fastest_systemic, 4),
        "every_forward_arm_is_below_the_bar": all(
            a.kill_per_day < bar for a in FORWARD_CANDIDATE_ARMS
        ),
        "routes_open": tuple(sorted(k for k, v in status.items() if v.traversed_in_simulation)),
        "routes_closed": tuple(
            sorted(k for k, v in status.items() if not v.traversed_in_simulation)
        ),
        "measured_cohorts_exceeding_this_bar": sum(
            1 for a in THE_THREE_ARM_TRIAL if a.delivered_kill_floor > bar
        ),
        "the_rate_is_reachable_systemically": any(
            a.delivered_kill_floor > bar for a in THE_THREE_ARM_TRIAL
        ),
        "bar_was_changed": False,
        "routes_closed_by_this_report": 0,
    }
