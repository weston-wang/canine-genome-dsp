"""L6: in-situ effector expansion, the one gap two modules declared and neither priced.

Report 206. Report 205 relocated L6's openness to the peripheral-nerve stratum. The first
attempt to price that stratum by delivery arithmetic failed, and failed decisively: achieving
the lowest effector-to-target ratio at which canine cytotoxicity has been measured requires
between 3.50% and 38.6% of an infused dose to be present in the endoneurium, and at the
localisation fractions a small barrier-protected tissue actually receives that is 39-fold to
3,863-fold more cells than the measured canine manufacturing yield. A delivery arm cannot close
this stratum.

This module prices the mechanism that is not a delivery arm.

**The gap was declared twice, by two modules, and never discharged.**

``effector_burden_coupling`` states in its own limitations: "Effector proliferation in vivo is
not modelled; only decay and re-dosing are, so a product that expands in the host would be
under-priced here." ``cell_therapy`` states in its own assumptions: "Real kinetics have an
expansion phase first; adding it would RAISE early kill and shorten the window". Neither module
prices it. ``l6_axis_exhaustion`` prices every axis of the marking operator -- the marked
fraction, the resident effector rate, the net growth rate and the starting burden -- and an
expanding effector population is not among them, because the operator has no term for one.

**What changes when the effector expands: the seed stops mattering.**

A delivered, non-expanding effector population must arrive at killing stoichiometry. An
expanding one only has to *reach* it. Write the two populations in the compartment as
exponentials -- effectors at ``rho_e``, targets at the margin-guarded growth bar ``g`` -- and
the ratio ``E/T`` grows at ``rho_e - g`` from wherever it starts. Solving for the time to reach
a target ratio gives

    t = ln(ET_target * B / seed) / (rho_e - g)

in which the seed appears **inside a logarithm** while the rates appear in the denominator. A
hundred-fold worse delivery costs ``ln(100)/(rho_e - g)`` days and nothing else. That is the
structural reason this arm is not a delivery arm in the sense report 126's corollary forbids:
its requirement is a rate comparison, not a geometric intersection, and no fixed region is
missed on every pass.

**The rate comparison, on a measured canine quantity.**

The 14-day autologous canine NK expansion of PMID 29254507 is 19.0 +/- 8.6 fold. That fold was
carried in ``effector_burden_coupling``'s prose and owned by no constant; this module owns it.
It converts to an expansion rate, against which the compartment's margin-guarded growth is the
thing to beat. The fold at which the race ties is ``exp(g * window)``, and the measured mean sits
well above it.

**Why this does not close the route.**

The reported spread is a mean and a standard deviation, and the repository's own convention for
this measurement -- ``effector_burden_coupling``'s manufactured-dose bracket -- is mean +/- 2 SD.
At the bottom of that span the fold falls below the tie and the effector loses the race. The
sweep over that span is therefore **PARAMETER_SENSITIVE, not unanimous**, and a route is not
closed on a sweep that is not unanimous.

It would be easy to make it unanimous. A fold is a positive quantity and a normal
parameterisation of it admits negative values, which are impossible; matching a lognormal to the
same mean and SD puts the whole central 95% interval above the tie. That reparameterisation is
reported here *and is not used as the sweep span*, because choosing the span that clears is the
defect reports 150 and 189 named -- a bracket that could not refuse. Both are given; the
conservative one decides.

**The load-bearing assumption, named so it can be attacked.**

The expansion was measured *ex vivo*, under optimised cytokine and feeder conditions, over 14
days. Applying it to expansion *in vivo, in the endoneurium* is a declared transfer and it is the
single quantity this module rests on. In-vivo expansion is plausibly slower; it is also
antigen-driven, and the antigen is in the compartment by construction, which is the one respect
in which the transfer is favourable rather than merely assumed. Nothing cited measures it.

Sources credited: the expansion fold and the manufactured dose are PMID 29254507 (Canter et al.,
J Immunother Cancer 2017) via ``effector_burden_coupling``; the compartment burden and the growth
bar are ``l6_intrathecal_arm``'s; the margin guard reaches this module through ``l6_non_binding_sweep``, which owns the
guarded-bar helper rather than it being restated here; the
measured canine cytotoxicity points and the reach factorisation are report 203's; the
delivery-arm exemption for a self-amplifying effector extends report 203's exemption for a
circulating one.

Limitations: exponential expansion without a contraction phase, exhaustion term or carrying
capacity -- real kinetics contract, and this module does not model when. Mass-action killing with
no saturation; ``immune_dynamics`` models a suppressive ceiling this ignores. The compartment
burden is the program's partition, not a measurement of endoneurial burden. Nothing here closes
L6.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from statistics import NormalDist

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import CNS_BURDEN_CELLS
from canine_onc.escape.l6_non_binding_sweep import guarded_bar_per_day
from canine_onc.escape.robustness import RobustnessResult, sweep

# --------------------------------------------------------------------------------------
# The declared gap
# --------------------------------------------------------------------------------------

TWO_MODULES_DECLARED_THIS_GAP = (
    "effector_burden_coupling, in its own limitations: 'Effector proliferation in vivo is not "
    "modelled; only decay and re-dosing are, so a product that expands in the host would be "
    "under-priced here.' cell_therapy, in its own assumptions: 'Real kinetics have an expansion "
    "phase first; adding it would RAISE early kill and shorten the window'. Neither prices it, "
    "and l6_axis_exhaustion's four operator axes do not include one."
)

#: 14-day autologous canine NK expansion, mean and SD of the fold (PMID 29254507). Carried in
#: ``effector_burden_coupling``'s prose and owned by no constant before this module.
MEASURED_CANINE_EXPANSION_FOLD: tuple[float, float] = (19.0, 8.6)

#: The window over which that fold was measured, in days (PMID 29254507).
EXPANSION_WINDOW_DAYS: float = 14.0

#: The lowest effector-to-target ratio at which canine cytotoxicity has been measured
#: (report 203: CIK 10:1, PMID 42526683). Reading below it would be an out-of-range extrapolation.
LOWEST_MEASURED_EFFECTOR_TO_TARGET: float = 10.0

THE_SPAN_CONVENTION = (
    "effector_burden_coupling brackets this same measurement as mean +/- 2 SD. This module uses "
    "that convention for its sweep span rather than one chosen after seeing which span clears."
)


def expansion_rate_per_day(
    fold: float, *, window_days: float = EXPANSION_WINDOW_DAYS
) -> float:
    """Convert a measured fold expansion over a window into a continuous rate."""
    if fold <= 0.0:
        raise ValueError("an expansion fold is positive")
    if window_days <= 0.0:
        raise ValueError("an expansion window is positive")
    return math.log(fold) / window_days


def tie_fold(*, window_days: float = EXPANSION_WINDOW_DAYS) -> float:
    """The fold at which effector expansion exactly matches the guarded compartment growth."""
    return math.exp(guarded_bar_per_day() * window_days)


# --------------------------------------------------------------------------------------
# The race
# --------------------------------------------------------------------------------------


@dataclass(frozen=True)
class ExpansionRace:
    """Two exponentials in one compartment: expanding effectors against growing targets."""

    __slots__ = ("burden_cells", "fold", "seed_cells", "window_days")

    fold: float
    seed_cells: float
    burden_cells: float
    window_days: float

    def __post_init__(self) -> None:
        if self.fold <= 0.0:
            raise ValueError("an expansion fold is positive")
        if self.seed_cells <= 0.0:
            raise ValueError("a seed is positive; an absent effector is not a slow one")
        if self.burden_cells <= 0.0:
            raise ValueError("a compartment burden is positive")
        if self.window_days <= 0.0:
            raise ValueError("an expansion window is positive")

    @property
    def effector_rate_per_day(self) -> float:
        return expansion_rate_per_day(self.fold, window_days=self.window_days)

    @property
    def net_rate_per_day(self) -> float:
        """How fast the effector-to-target ratio itself grows."""
        return self.effector_rate_per_day - guarded_bar_per_day()

    @property
    def effector_wins_the_race(self) -> bool:
        return self.net_rate_per_day > 0.0

    def days_to_stoichiometry(
        self, *, effector_to_target: float = LOWEST_MEASURED_EFFECTOR_TO_TARGET
    ) -> float | None:
        """Days until the ratio reaches ``effector_to_target``; None if it never does."""
        if effector_to_target <= 0.0:
            raise ValueError("an effector-to-target ratio is positive")
        if not self.effector_wins_the_race:
            return None
        starting_ratio = self.seed_cells / self.burden_cells
        if starting_ratio >= effector_to_target:
            return 0.0
        return math.log(effector_to_target / starting_ratio) / self.net_rate_per_day


def days_to_stoichiometry(
    seed_fraction: float,
    *,
    fold: float = MEASURED_CANINE_EXPANSION_FOLD[0],
    dose_cells: float | None = None,
    burden_cells: float = CNS_BURDEN_CELLS,
) -> float | None:
    """Time to killing stoichiometry from a delivered fraction of the manufactured dose."""
    from canine_onc.escape.effector_burden_coupling import MANUFACTURED_DOSE_MEAN_CELLS

    if not 0.0 < seed_fraction <= 1.0:
        raise ValueError("a delivered fraction lies in (0, 1]")
    dose = MANUFACTURED_DOSE_MEAN_CELLS if dose_cells is None else dose_cells
    race = ExpansionRace(
        fold=fold,
        seed_cells=seed_fraction * dose,
        burden_cells=burden_cells,
        window_days=EXPANSION_WINDOW_DAYS,
    )
    return race.days_to_stoichiometry()


def the_seed_enters_logarithmically() -> dict[str, object]:
    """The structural result: delivery enters as a logarithm, so the rates decide."""
    rows = []
    for fraction in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        days = days_to_stoichiometry(fraction)
        rows.append(
            {
                "delivered_fraction_of_the_dose": fraction,
                "days_to_stoichiometry": days,
                "inside_the_governing_censored_horizon": days is not None and days < 1218.0,
            }
        )
    race = ExpansionRace(
        fold=MEASURED_CANINE_EXPANSION_FOLD[0],
        seed_cells=1.0,
        burden_cells=CNS_BURDEN_CELLS,
        window_days=EXPANSION_WINDOW_DAYS,
    )
    return {
        "table": tuple(rows),
        "net_rate_per_day": race.net_rate_per_day,
        "cost_of_a_hundredfold_worse_delivery_days": math.log(100.0) / race.net_rate_per_day,
        "the_delivery_fraction_enters_inside_a_logarithm": True,
        "what_the_failed_delivery_arithmetic_required": (
            "between 3.50% and 38.6% of the infused dose present in the endoneurium, which at "
            "realistic localisation fractions is 39-fold to 3,863-fold more cells than the "
            "measured canine manufacturing yield"
        ),
        "why_expansion_dissolves_it": (
            "a non-expanding population must ARRIVE at killing stoichiometry; an expanding one "
            "only has to reach it. The ratio grows at rho_e - g from wherever it starts, so the "
            "seed sets the time and not the outcome."
        ),
        "why_this_is_not_a_delivery_arm": (
            "report 126's corollary refuses arms whose coverage is a ball of tissue and whose "
            "missed region is fixed, so repeats do not stack. A self-amplifying population's "
            "requirement is a rate comparison, not a geometric intersection; this extends report "
            "203's exemption for a circulating cellular effector to a self-amplifying one."
        ),
    }


# --------------------------------------------------------------------------------------
# The rate comparison and its two parameterisations
# --------------------------------------------------------------------------------------


def lognormal_share_clearing() -> dict[str, object]:
    """Both parameterisations of the measured fold, with the conservative one named as such."""
    mean, sd = MEASURED_CANINE_EXPANSION_FOLD
    tie = tie_fold()
    normal_share = 1.0 - NormalDist(mean, sd).cdf(tie)
    mu = math.log(mean**2 / math.sqrt(sd**2 + mean**2))
    sigma = math.sqrt(math.log(1.0 + sd**2 / mean**2))
    lognormal_share = 1.0 - NormalDist(mu, sigma).cdf(math.log(tie))
    return {
        "measured_fold_mean": mean,
        "measured_fold_sd": sd,
        "tie_fold": tie,
        "standard_deviations_from_the_mean_to_the_tie": (mean - tie) / sd,
        "normal_parameterisation_share_clearing": normal_share,
        "lognormal_matched_mu": mu,
        "lognormal_matched_sigma": sigma,
        "lognormal_parameterisation_share_clearing": lognormal_share,
        "the_lognormal_is_the_better_model": (
            "a fold is a positive quantity and a normal parameterisation of it admits negative "
            "values, which are impossible"
        ),
        "and_it_is_deliberately_not_used_as_the_sweep_span": (
            "its central interval lies entirely above the tie, so adopting it would make the "
            "sweep unanimous by the choice of span. That is the defect reports 150 and 189 "
            "named. Both parameterisations are reported; the conservative one decides."
        ),
        "span_convention": THE_SPAN_CONVENTION,
    }


def the_load_bearing_transfer() -> dict[str, object]:
    """The single assumption the whole module rests on, stated so it can be attacked."""
    return {
        "the_measurement": (
            "14-day autologous canine NK expansion, 19.0 +/- 8.6 fold, PMID 29254507"
        ),
        "measured_where": "ex vivo, under optimised cytokine and feeder conditions",
        "applied_where": "in vivo, in the endoneurium",
        "this_is_a_declared_transfer": True,
        "direction_of_the_likely_error": (
            "in-vivo expansion is plausibly slower than optimised ex-vivo expansion, so the "
            "transfer is optimistic in magnitude"
        ),
        "the_one_respect_in_which_it_is_favourable": (
            "expansion is antigen-driven and the antigen is in the compartment by construction, "
            "so the stimulus is present where the expansion is required. That is a mechanistic "
            "argument, not a measurement."
        ),
        "nothing_cited_measures_it": True,
        "what_would_own_it": (
            "serial quantification of an infused canine effector product in peripheral nerve, or "
            "any in-vivo canine expansion rate for the same product. Either collapses the span "
            "this module sweeps."
        ),
    }


# --------------------------------------------------------------------------------------
# The sweeps
# --------------------------------------------------------------------------------------


def _fold_closes(fold: float) -> bool:
    return expansion_rate_per_day(fold) > guarded_bar_per_day()


def sweep_expansion_fold(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """**The deciding sweep.** The measured fold over the repository's own mean +/- 2 SD span.

    PARAMETER_SENSITIVE. At the bottom of that span the effector loses the race, and a route is
    not closed on a sweep that is not unanimous. The span is the convention
    ``effector_burden_coupling`` already uses for this measurement, chosen before seeing the
    result rather than after.
    """
    mean, sd = MEASURED_CANINE_EXPANSION_FOLD
    lo = max(1.000001, mean - 2.0 * sd)
    return sweep(
        "14-day canine NK expansion fold, applied in vivo",
        lo,
        mean + 2.0 * sd,
        _fold_closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "an ex-vivo expansion fold applied to in-vivo endoneurial expansion, a declared "
                "transfer and the single quantity this module rests on"
            ),
            (
                "exponential expansion with no contraction phase, exhaustion term or carrying "
                "capacity"
            ),
            (
                "the margin-guarded growth bar, which L6 has been judged against since report 202"
            ),
            (
                "mean +/- 2 SD as the span, which is effector_burden_coupling's own convention "
                "for this measurement and not a span chosen because it clears"
            ),
        ),
    )


def monte_carlo_the_race(*, n: int = 20000, seed: int = 0) -> dict[str, object]:
    """Joint sampling over fold, delivered fraction and compartment burden."""
    import random

    rng = random.Random(seed)
    mean, sd = MEASURED_CANINE_EXPANSION_FOLD
    wins = 0
    reached = 0
    times: list[float] = []
    for _ in range(n):
        fold = max(1.000001, rng.gauss(mean, sd))
        fraction = 10.0 ** rng.uniform(-6.0, -1.0)
        burden = 10.0 ** rng.uniform(6.0, 8.0)
        days = days_to_stoichiometry(fraction, fold=fold, burden_cells=burden)
        if days is not None:
            wins += 1
            if days < 1218.0:
                reached += 1
                times.append(days)
    times.sort()
    return {
        "n_samples": n,
        "share_where_the_effector_wins_the_race": wins / n,
        "share_reaching_stoichiometry_inside_the_governing_horizon": reached / n,
        "median_days_to_stoichiometry": times[len(times) // 2] if times else None,
        "worst_case_days_among_winners": times[-1] if times else None,
        "unanimous": reached == n,
        "why_it_is_not_unanimous": (
            "the fold is sampled on the reported normal parameterisation, whose lower tail falls "
            "below the tie. Those samples lose the race at any seed."
        ),
        "swept_over": {
            "fold": "normal(mean, sd) as reported, truncated above unity",
            "delivered_fraction": "log-uniform 1e-6 to 1e-1",
            "compartment_burden": "log-uniform 1e6 to 1e8 cells",
        },
    }


# --------------------------------------------------------------------------------------
# Decision, limits, claim
# --------------------------------------------------------------------------------------


def decide_in_situ_expansion() -> dict[str, object]:
    """What report 206 settles. L6 stays PARTIAL."""
    seedlog = the_seed_enters_logarithmically()
    shares = lognormal_share_clearing()
    result = sweep_expansion_fold()
    mc = monte_carlo_the_race()
    mean, _sd = MEASURED_CANINE_EXPANSION_FOLD
    return {
        "the_gap_was_declared_twice_and_never_priced": True,
        "measured_expansion_rate_per_day": expansion_rate_per_day(mean),
        "guarded_bar_per_day": guarded_bar_per_day(),
        "net_rate_per_day": seedlog["net_rate_per_day"],
        "tie_fold": shares["tie_fold"],
        "the_seed_enters_logarithmically": seedlog[
            "the_delivery_fraction_enters_inside_a_logarithm"
        ],
        "cost_of_a_hundredfold_worse_delivery_days": seedlog[
            "cost_of_a_hundredfold_worse_delivery_days"
        ],
        "sweep_verdict": result.verdict.name,
        "closed_fraction": result.closed_fraction,
        "monte_carlo_share_reaching_stoichiometry": mc[
            "share_reaching_stoichiometry_inside_the_governing_horizon"
        ],
        "unanimous": result.closed_fraction == 1.0,
        "route_status": "PARTIAL",
        "status": (
            f"An effector that expands in the host turns L6's peripheral-nerve requirement from a "
            f"delivery fraction into a rate comparison. The measured 14-day canine NK expansion of "
            f"{mean:.1f}-fold (PMID 29254507) is "
            f"{expansion_rate_per_day(mean):.6f}/day against a margin-guarded compartment growth of "
            f"{guarded_bar_per_day():.6f}/day, a net {float(seedlog['net_rate_per_day']):.6f}/day in "
            f"the effector's favour, and the race ties only at a fold of "
            f"{float(shares['tie_fold']):.4f}. Because the delivered seed enters inside a "
            f"logarithm, a hundred-fold worse delivery costs "
            f"{float(seedlog['cost_of_a_hundredfold_worse_delivery_days']):.1f} days and nothing "
            f"else -- which dissolves the 39-fold to 3,863-fold manufacturing gap that refuses a "
            f"delivery arm. The route is NOT closed: on the repository's own mean +/- 2 SD span "
            f"for this measurement the sweep is {result.verdict.name} at "
            f"{result.closed_fraction:.4f}, because the bottom of that span loses the race. A "
            f"lognormal matched to the same mean and SD would put the whole central interval "
            f"above the tie, and is reported but deliberately not used as the span. The single "
            f"load-bearing assumption is an ex-vivo expansion fold applied in vivo. L6 stays "
            f"PARTIAL."
        ),
    }


def what_the_expansion_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before anything is claimed."""
    return (
        (
            "It does not close L6. The deciding sweep over the repository's own span for this "
            "measurement is not unanimous, and a route is not closed on a sweep that is not."
        ),
        (
            "The lognormal reparameterisation, under which the central interval clears, is "
            "reported and NOT used as the sweep span. Adopting it would make the result unanimous "
            "by the choice of span, which is the defect reports 150 and 189 named."
        ),
        (
            "The expansion fold is measured ex vivo under optimised cytokine and feeder "
            "conditions and applied in vivo in the endoneurium. That transfer is the single "
            "quantity the module rests on and nothing cited measures it."
        ),
        (
            "Expansion is modelled as a pure exponential with no contraction phase, exhaustion "
            "term or carrying capacity. Real kinetics contract, and this module does not model "
            "when they do."
        ),
        (
            "Killing is mass-action with no saturation. ``immune_dynamics`` models a suppressive "
            "ceiling that this ignores, and including it would lower the kill."
        ),
        (
            "The compartment burden is the program's partition of the systemic burden, not a "
            "measurement of endoneurial burden."
        ),
        (
            "Reaching killing stoichiometry is not the same as clearing the compartment. The time "
            "reported is the time to reach the lowest ratio at which canine cytotoxicity has been "
            "measured, not a time to eradication."
        ),
        (
            "Nothing here identifies a canine product that expands in vivo at the measured "
            "ex-vivo rate. The arm is priced, not demonstrated."
        ),
        (
            "The antigen-driven argument for expansion occurring where it is needed is a "
            "mechanistic argument, not a measurement, and is labelled as such."
        ),
    )


def in_situ_expansion_claim() -> Claim:
    """The claim, graded at what the transfer supports and no higher."""
    decided = decide_in_situ_expansion()
    return Claim(
        name="l6_in_situ_expansion",
        statement=str(decided["status"]),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "The 14-day autologous canine NK expansion fold of 19.0 +/- 8.6 and the "
                "manufactured dose are PMID 29254507 (Canter et al., J Immunother Cancer 2017), "
                "carried via effector_burden_coupling; the compartment burden and growth bar are "
                "l6_intrathecal_arm's; the margin guard is lymphoma_closure_program's; the "
                "lowest measured canine effector-to-target ratio and the reach factorisation are "
                "report 203's (PMID 42526683)."
            ),
            note=(
                "Prices the in-vivo expansion gap that effector_burden_coupling and cell_therapy "
                "each declared and neither discharged. It does not close the route: the deciding "
                "sweep over the repository's own span for this measurement is not unanimous, and "
                "the lognormal span under which it would be is reported but not used."
            ),
            transfer_direction="ex vivo canine to in vivo canine",
            scope="population",
            transferred_value=MEASURED_CANINE_EXPANSION_FOLD[0],
            transferred_from="14-day ex-vivo autologous canine NK expansion (PMID 29254507)",
            stipulated_inputs=(
                (
                    "an ex-vivo expansion fold applied to in-vivo endoneurial expansion, the "
                    "single load-bearing assumption"
                ),
                (
                    "exponential expansion with no contraction phase, exhaustion term or "
                    "carrying capacity"
                ),
                "mass-action killing with no suppressive ceiling",
                (
                    "the program's partition of the systemic burden as the compartment burden"
                ),
                (
                    "mean +/- 2 SD as the sweep span, effector_burden_coupling's own convention "
                    "for this measurement"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "sanctuary", "report_206", "expansion"),
    )


__all__ = [
    "EXPANSION_WINDOW_DAYS",
    "LOWEST_MEASURED_EFFECTOR_TO_TARGET",
    "MEASURED_CANINE_EXPANSION_FOLD",
    "THE_SPAN_CONVENTION",
    "TWO_MODULES_DECLARED_THIS_GAP",
    "ExpansionRace",
    "days_to_stoichiometry",
    "decide_in_situ_expansion",
    "expansion_rate_per_day",
    "in_situ_expansion_claim",
    "lognormal_share_clearing",
    "monte_carlo_the_race",
    "sweep_expansion_fold",
    "the_load_bearing_transfer",
    "the_seed_enters_logarithmically",
    "tie_fold",
    "what_the_expansion_does_not_establish",
]
