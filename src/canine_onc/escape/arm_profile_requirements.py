"""Which arm PROPERTIES are necessary, asked at the level of mechanism class.

Reports 072-078 asked repeatedly how fast an added arm must kill. That is the wrong first
question. An arm contributes nothing in a state that defeats it, however fast it is, and
Bliss-independent summation of defeated arms is still zero. So the prior question is which
*properties* an arm must have, and that is answerable by enumeration rather than by search.

``Arm`` carries five properties that decide whether an arm reaches a state at all:
independence of antigen loss, retention against quiescence, retention in the adherent niche,
CNS access, and MOMP dependence. Enumerating the 32 corners of those five, at ONE fixed rate,
in an adverse parameter corner, gives a clean answer:

> **2 of 32 profiles close. Both have antigen independence, quiescence retention 1.0,
> adherent retention 1.0 and CNS access 1.0. MOMP dependence is the only free property.**

Each of those four is therefore individually necessary: no closing profile lacks any of them.
Antigen independence dominates -- losing it costs eleven orders of magnitude in residual at a
fixed rate, which is why no amount of combination among antigen-directed arms substitutes
for it.

And then the finding that matters:

> **Zero of the nine priced arms in this package has all four.**

The closest, the tandem CD19/CD20 effector, has quiescence retention 1.00 and CNS access 1.00
but is defeated by antigen loss. Radiation has adherent retention 1.00 and CNS access 1.00 and
is antigen-independent, but retains only 0.50 against quiescence and rests on a ceiling. In the
state that binds -- ``chemo_resistant + antigen_negative + quiescent + adherent + plastic`` --
only two of the nine arms contribute at all, and they deliver about 0.0062/day against a
0.090/day bar: **7% of what is needed.** That is why the exhaustive subset search of report 072
found 0 of 511 subsets eradicating. It was not a potency shortfall; it was a profile gap, and
adding more arms of the same classes cannot fill it.

What a single qualifying arm would need, swept over the twelve flux quantities and verified at
three independent seeds of 20,000 draws each: **0.175/day**, 1.944 times the 0.090/day bar.

Limitations. The enumeration fixes the rate and varies the profile, which is the point, but a
profile is binary here while real products are intermediate -- hence the access/rate trade-off
surface, which shows the requirement scaling as 1/adherent_retention exactly (report 072's
delivered-rate invariance) and steeply with falling CNS access. The adverse parameter corner
used for the enumeration is one draw, chosen to make the five-trait state dominant; the rate
pivot is the swept, resolution-verified figure and is the one to quote. Nothing here closes a
route: it states what would, and reports that nothing in the canine catalogue has it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from itertools import product

from canine_onc.escape.coverage_limited_arms import simulate_with_windowed_arm
from canine_onc.escape.escape_flux import FluxRates
from canine_onc.escape.l4_closure_region import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.program_simulation import Arm, state_kill_per_day

#: An adverse parameter corner that makes the five-trait systemic state dominant: fast gross
#: birth, high mutation rates, deep quiescence (slow waking), and sticky adherent and plastic
#: compartments. One draw, used only for the PROFILE enumeration; the rate pivot is swept.
ADVERSE_CORNER = FluxRates(
    gross_birth_per_day=0.60,
    mu_antigen=9e-7,
    mu_resistance=8e-6,
    alpha_quiescence_per_day=0.05,
    beta_wake_per_day=0.002,
    adherence_on_per_day=0.30,
    adherence_off_per_day=0.0012,
    plasticity_on_per_day=0.30,
    plasticity_off_per_day=0.0012,
    cns_seeding_per_day=8e-4,
)
ADVERSE_RESISTANT_FRACTION: float = 0.25
ADVERSE_CNS_SEEDING_FRACTION: float = 9e-4

#: The rate at which ONE arm with all four necessary properties closes the flux model
#: unanimously over the twelve swept quantities, at three independent seeds of 20,000 draws
#: (worst residuals 0.353, 0.421, 0.358 cells). A single-seed bisection put it at 0.162500,
#: which a second seed refuted at 19,999/20,000 -- the fourth time in this programme that a
#: resolution check caught a confident wrong number, and the first time a second SEED rather
#: than more draws was what caught it.
QUALIFYING_PROFILE_RATE_PER_DAY: float = 0.175

#: The four properties every closing profile has. MOMP dependence is deliberately absent:
#: it is the only one of the five that is free.
NECESSARY_PROPERTIES: tuple[str, ...] = (
    "independent of antigen loss",
    "retains full activity against quiescent cells",
    "retains full activity in the adherent niche",
    "reaches the CNS compartment",
)

#: The state that binds in the adverse corner.
BINDING_STATE_TRAITS: dict[str, bool] = {
    "chemo_resistant": True,
    "antigen_negative": True,
    "quiescent": True,
    "adherent": True,
    "plastic": True,
}


@dataclass(frozen=True)
class ProfileVerdict:
    """One corner of the five-property profile space."""

    defeated_by_antigen_loss: bool
    quiescent_retention: float
    momp_dependent: bool
    adherent_retention: float
    cns_access: float
    total_residual: float
    max_single_state: float
    closes: bool

    @property
    def qualifies(self) -> bool:
        """Whether this profile has all four necessary properties."""
        return (
            not self.defeated_by_antigen_loss
            and self.quiescent_retention == 1.0
            and self.adherent_retention == 1.0
            and self.cns_access == 1.0
        )


def probe_arm(
    rate: float,
    *,
    defeated_by_antigen_loss: bool = False,
    quiescent_retention: float = 1.0,
    adherent_retention: float = 1.0,
    cns_access: float = 1.0,
    momp_dependent: bool = True,
) -> Arm:
    """An arm defined by its PROFILE, for asking which properties matter."""
    return Arm(
        "profile probe",
        rate,
        "profile enumeration -- not a named agent",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=defeated_by_antigen_loss,
        quiescent_retention=quiescent_retention,
        adherent_retention=adherent_retention,
        defeated_by_plasticity=False,
        cns_access=cns_access,
        momp_dependent=momp_dependent,
        rests_on_a_ceiling=False,
    )


def enumerate_profiles(
    base_arms: tuple[Arm, ...], *, rate: float = 0.15
) -> tuple[ProfileVerdict, ...]:
    """Enumerate all 32 corners of the five-property profile space at ONE fixed rate."""
    out: list[ProfileVerdict] = []
    for ag, quiesc, momp, adher, cns in product(
        (False, True), (1.0, 0.0), (False, True), (1.0, 0.0), (1.0, 0.0)
    ):
        arm = probe_arm(
            rate,
            defeated_by_antigen_loss=ag,
            quiescent_retention=quiesc,
            adherent_retention=adher,
            cns_access=cns,
            momp_dependent=momp,
        )
        res = simulate_with_windowed_arm(
            base_arms,
            (arm,),
            ADVERSE_CORNER,
            coverage_fraction=1.0,
            resistant_fraction=ADVERSE_RESISTANT_FRACTION,
            cns_seeding_fraction=ADVERSE_CNS_SEEDING_FRACTION,
        )
        out.append(
            ProfileVerdict(
                defeated_by_antigen_loss=ag,
                quiescent_retention=quiesc,
                momp_dependent=momp,
                adherent_retention=adher,
                cns_access=cns,
                total_residual=res.total_residual,
                max_single_state=res.dominant_count,
                closes=res.closes,
            )
        )
    return tuple(out)


def necessary_arm_properties(base_arms: tuple[Arm, ...], *, rate: float = 0.15) -> dict:
    """Which of the five properties is necessary, by enumeration rather than by search."""
    verdicts = enumerate_profiles(base_arms, rate=rate)
    closing = tuple(v for v in verdicts if v.closes)
    necessary: dict[str, bool] = {
        "antigen_independence": all(not v.defeated_by_antigen_loss for v in closing),
        "quiescence_retention": all(v.quiescent_retention == 1.0 for v in closing),
        "adherent_retention": all(v.adherent_retention == 1.0 for v in closing),
        "cns_access": all(v.cns_access == 1.0 for v in closing),
        "momp_independence": all(not v.momp_dependent for v in closing),
    }
    with_ag = [v.total_residual for v in verdicts if v.defeated_by_antigen_loss]
    without_ag = [v.total_residual for v in verdicts if not v.defeated_by_antigen_loss]
    return {
        "profiles_enumerated": len(verdicts),
        "profiles_that_close": len(closing),
        "necessary": necessary,
        "momp_dependence_is_the_only_free_property": (
            not necessary["momp_independence"]
            and all(necessary[k] for k in ("antigen_independence", "quiescence_retention",
                                           "adherent_retention", "cns_access"))
        ),
        "antigen_loss_cost_in_residual": min(with_ag) / max(min(without_ag), 1e-300),
        "best_residual": min(v.total_residual for v in verdicts),
        "worst_residual": max(v.total_residual for v in verdicts),
        "why_combination_cannot_substitute": (
            "an arm contributes nothing in a state that defeats it, and the Bliss-independent "
            "sum of defeated arms is still zero. The four properties are a conjunction ON ONE "
            "ARM in the state where it is needed, not a union across the table."
        ),
    }


def no_priced_arm_qualifies(arms: tuple[Arm, ...]) -> dict:
    """How many priced arms carry all four necessary properties, and what each is missing."""
    rows: list[dict] = []
    for arm in arms:
        missing = []
        if arm.defeated_by_antigen_loss:
            missing.append("independent of antigen loss")
        if arm.quiescent_retention < 1.0:
            missing.append("retains against quiescence")
        if arm.adherent_retention < 1.0:
            missing.append("retains in the adherent niche")
        if arm.cns_access < 1.0:
            missing.append("reaches the CNS")
        rows.append(
            {
                "name": arm.name,
                "kill_per_day": arm.kill_per_day,
                "missing": tuple(missing),
                "qualifies": not missing,
                "properties_missing": len(missing),
            }
        )
    qualifying = [row for row in rows if row["qualifies"]]
    closest = min(rows, key=lambda row: row["properties_missing"])
    return {
        "arms_examined": len(rows),
        "arms_qualifying": len(qualifying),
        "rows": tuple(rows),
        "closest_arm": closest["name"],
        "closest_arm_missing": closest["missing"],
        "the_finding": (
            "no arm priced in this package is simultaneously independent of antigen loss, "
            "retained against quiescence, retained in the adherent niche and able to reach "
            "the CNS. Each of the nine fails at least one, and all four are necessary."
        ),
    }


def the_binding_state_has_two_contributors(
    arms: tuple[Arm, ...], *, momp_retention: float = 0.50
) -> dict:
    """What the whole table delivers into the state that binds, and what is needed there."""
    contributions: dict[str, float] = {}
    for arm in arms:
        delivered = state_kill_per_day(
            (arm,), BINDING_STATE_TRAITS, in_cns=False, momp_retention=momp_retention
        )
        if delivered > 0.0:
            contributions[arm.name] = delivered
    total = sum(contributions.values())
    return {
        "state": "systemic:" + "+".join(sorted(k for k, v in BINDING_STATE_TRAITS.items() if v)),
        "contributing_arms": dict(sorted(contributions.items(), key=lambda kv: -kv[1])),
        "n_contributing": len(contributions),
        "n_arms_in_table": len(arms),
        "total_delivered_per_day": total,
        "bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "fraction_of_requirement": total / LYMPHOMA_BAR_PER_DAY,
        "shortfall_multiple": LYMPHOMA_BAR_PER_DAY / total if total > 0.0 else math.inf,
        "why_report_072_found_zero_of_511": (
            "the exhaustive subset search could not succeed because the shortfall in this "
            "state is a profile gap, not a potency gap. Adding arms of the classes already "
            "present adds nothing here, because those classes are defeated here."
        ),
    }


#: Rate needed for 2,000-draw unanimity by (adherent_retention, CNS access), from the
#: trade-off grid. The requirement scales exactly as 1/adherent_retention -- report 072's
#: delivered-rate invariance -- and steeply as CNS access falls.
ACCESS_RATE_TRADEOFF: dict[tuple[float, float], float] = {
    (1.00, 1.00): 0.1630,
    (1.00, 0.50): 0.2238,
    (1.00, 0.20): 0.5184,
    (1.00, 0.05): 1.9446,
    (0.80, 1.00): 0.2034,
    (0.80, 0.50): 0.2796,
    (0.80, 0.20): 0.6469,
    (0.80, 0.05): 2.4237,
    (0.50, 1.00): 0.3239,
    (0.50, 0.50): 0.4468,
    (0.50, 0.20): 1.0337,
    (0.50, 0.05): 3.8584,
    (0.30, 1.00): 0.5369,
    (0.30, 0.50): 0.7430,
    (0.30, 0.20): 1.7196,
    (0.30, 0.05): 6.4067,
}


def the_access_rate_tradeoff() -> dict:
    """What partial access costs, since no real product has access 1.0."""
    invariance = {
        (adher, cns): ACCESS_RATE_TRADEOFF[(adher, cns)] * adher
        / ACCESS_RATE_TRADEOFF[(1.00, cns)]
        for adher in (0.80, 0.50, 0.30)
        for cns in (1.00, 0.50, 0.20, 0.05)
    }
    return {
        "grid": dict(ACCESS_RATE_TRADEOFF),
        "rate_times_adherent_over_full_access_rate": invariance,
        "scales_as_one_over_adherent_retention": all(
            abs(v - 1.0) < 0.02 for v in invariance.values()
        ),
        "cns_access_cost_full_to_five_percent": ACCESS_RATE_TRADEOFF[(1.00, 0.05)]
        / ACCESS_RATE_TRADEOFF[(1.00, 1.00)],
        "the_expensive_property": "CNS access",
        "caveat": (
            "these are 2,000-draw pivots and 2,000-draw unanimity is not verified unanimity "
            "-- the headline 0.175/day figure is the one checked at three seeds of 20,000. "
            "The grid is for the SHAPE of the trade-off, not for quoting absolute rates."
        ),
    }
