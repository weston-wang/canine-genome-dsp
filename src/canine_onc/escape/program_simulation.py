"""The whole program simulated at once: does the last cell die?

Why this exists
---------------
Reports 034-042 asked the ten escape routes **one at a time**, each by comparing a required
parameter against a swept range and demanding unanimity. That method cannot return a closure
when a range is wide, whatever the biology -- and it also answers a question nobody is treated
by. A dog is not treated by ten independent routes; a dog has one tumour whose cells carry
combinations of escape traits, and the clinical question is whether any cell survives the whole
program.

This module asks that question directly. It is the simulation the analytic ledgers were a proxy
for.

The state space IS the escape universe
---------------------------------------
Each cell is described by five binary traits and a compartment:

* ``chemo_resistant``  -- L1/L3/L7, the measured cross-resistant tail (PMID 38961691)
* ``antigen_negative`` -- L2/L9, loss of the targeted surface antigen
* ``quiescent``        -- L5, the non-dividing drug-tolerant pool
* ``adherent``         -- L8, stroma-contacted / CAM-DR protected
* ``plastic``          -- L10, metabolic plasticity (ASNS-low, glutamine-independent)

with ``compartment`` in {systemic, CNS} for L6. That is 2**5 * 2 = 64 states, and the
conjunction question becomes: **after a course of therapy, is every one of the 64 states below
one cell?** Report 039 established that the last-cell count is the one burden-based criterion
invariant 7 permits, precisely because it is a COUNT and not an extinction probability.

L4 (apoptosis resistance) is not a trait here. It is applied as a multiplier on the arms whose
killing passes through MOMP, because that is what the route physically is -- a block on one
pathway, not a property that makes a cell invisible.

The dynamics
------------
Within each trait combination the system is linear:

    d/dt [cycling, quiescent] = A @ [cycling, quiescent]

with growth ``g`` on cycling cells only, per-state kill from the arm table, quiescence entry
``alpha`` and exit ``beta``, and a small seeding rate into the CNS compartment. Linearity means
the solution is a matrix exponential and needs no integrator or step-size choice -- the result
is exact for the stated model, so any error is a modelling error and never a numerical one.

What makes a state's kill
-------------------------
Each arm carries a per-day kill and a rule for how each trait and compartment affects it. The
rules are the mechanisms the earlier reports established, not free parameters:

* a division-gated agent loses essentially all of its effect on a quiescent cell;
* a nitrosourea retains 0.10-0.50 of its cycling kill there (report 040's transfer);
* the cross-resistant tail defeats every chemotherapy arm TOGETHER, because the 187-dog study
  measured exactly that and forbids treating them as independent (report 042);
* an antigen-directed arm is nullified by loss of its antigen and by nothing else -- it is
  indifferent to chemo-resistance, to quiescence (ADCC and cytolysis do not need division) and
  to MOMP (report 041);
* a cell therapy traffics to the CNS (``phi = 1`` by construction, per ``sanctuary``), a small
  molecule reaches it at the derived ``phi`` (report 042), an antibody essentially does not.

Honesty
-------
* The verdict is a **cell count per state**, never a probability. The Monte Carlo reports in how
  many ensemble draws eradication occurred, as a diagnostic only, with the verdict given as
  all / none / some -- the same discipline ``robustness.RobustVerdict`` enforces.
* Every parameter is taken from an existing module constant or is named here as an assumption
  with its range. Nothing is introduced that the earlier reports did not already price.
* The simulation can only be as good as its arm table. It does not validate the kill rates; it
  propagates them. Where a kill rate rests on a ceiling transfer the result inherits that, and
  :func:`simulate_program` reports which arms those were.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from itertools import product

import numpy as np

__all__ = [
    "ANTIGEN_LOSS_SWEEP",
    "ARM_TABLE",
    "LOCAL_MODALITY_ACCESS",
    "ONCOLYTIC_KILL_READINGS",
    "ONCOLYTIC_NET_RATE_PER_DAY",
    "SANCTUARY_ACCESS_DISSEMINATED",
    "SANCTUARY_ACCESS_WELL_PERFUSED",
    "TRAITS",
    "Arm",
    "EnsembleVerdict",
    "ProgramArmSet",
    "SimulationResult",
    "deepest_state_requirement",
    "eradication_ledger",
    "last_survivor",
    "missing_arm",
    "oncolytic_arm",
    "simulate_ensemble",
    "simulate_program",
    "simulated_route_status",
    "state_kill_per_day",
    "trait_states",
    "two_by_two_expm",
]

TRAITS = ("chemo_resistant", "antigen_negative", "quiescent", "adherent", "plastic")
"""The five binary escape traits. With two compartments this is the 64-state universe."""

#: Fraction of a SYSTEMIC agent's kill that reaches a well-perfused distant compartment (lung,
#: liver, regional node). One owner for this quantity: reports 311-333 first defined it privately
#: in five per-disease modules under three different names, which the collision census correctly
#: flagged -- one quantity should have one owner and the rest should import it (AGENTS.md).
SANCTUARY_ACCESS_WELL_PERFUSED: float = 0.85

#: As above for a DISSEMINATED disease, where every compartment is seeded from the outset
#: (leukemia, CTVT's mucosal/regional distribution) rather than reached by metastasis.
SANCTUARY_ACCESS_DISSEMINATED: float = 0.90

#: A LOCAL modality reaches only its field. This is not a parameter estimate -- it is what "local
#: therapy" means, so sweeping it would be sweeping over whether the beam is aimed elsewhere.
LOCAL_MODALITY_ACCESS: float = 0.0

_BAR = 0.090
"""Canine lymphoma growth bar, as every other lymphoma module here prices it."""

ANTIGEN_LOSS_SWEEP: tuple[float, float] = (1e-7, 1e-6)
"""The established per-division antigen-loss range, mirrored from ``mutation_supply``."""


def two_by_two_expm(a: np.ndarray) -> np.ndarray:
    """Exact matrix exponential of a 2x2 matrix, in closed form.

    For ``A = [[p, q], [r, s]]`` with half-trace ``t = (p+s)/2`` and
    ``delta**2 = ((p-s)/2)**2 + q*r``:

        exp(A) = e**t * [cosh(delta) * I + (sinh(delta)/delta) * (A - t*I)]

    Here ``q = beta >= 0`` and ``r = alpha >= 0``, so ``delta**2 >= 0`` always and the
    hyperbolic branch is the only one reachable. Closed form rather than a library call so the
    result carries no numerical tolerance and the module needs no linear-algebra dependency --
    ``canine_onc`` is kept dependency-light on purpose (AGENTS.md).
    """
    p_, q_, r_, s_ = a[0, 0], a[0, 1], a[1, 0], a[1, 1]
    t = (p_ + s_) / 2.0
    disc = ((p_ - s_) / 2.0) ** 2 + q_ * r_
    delta = math.sqrt(disc) if disc > 0.0 else 0.0
    eye = np.eye(2)
    shifted = a - t * eye
    if delta == 0.0:
        return math.exp(t) * (eye + shifted)
    return math.exp(t) * (math.cosh(delta) * eye + (math.sinh(delta) / delta) * shifted)


@dataclass(frozen=True)
class Arm:
    """One therapeutic arm and the rules by which traits and compartments blunt it."""

    name: str
    kill_per_day: float
    source: str
    #: True if the cross-resistant tail defeats this arm (every chemotherapy arm, per PMID 38961691).
    defeated_by_chemo_resistance: bool = False
    #: True if loss of the targeted surface antigen nullifies this arm.
    defeated_by_antigen_loss: bool = False
    #: Fraction of cycling kill retained against a non-dividing cell.
    quiescent_retention: float = 0.0
    #: Fraction retained against a stroma-contacted cell (CAM-DR).
    adherent_retention: float = 1.0
    #: True if metabolic plasticity nullifies this arm.
    defeated_by_plasticity: bool = False
    #: Fraction of systemic kill delivered in the CNS compartment.
    cns_access: float = 0.0
    #: True if this arm's killing passes through MOMP and is blunted by an anti-apoptotic buffer.
    momp_dependent: bool = True
    #: True if the kill rate rests on a transfer that bounds a canine value from ABOVE.
    rests_on_a_ceiling: bool = False

    def __post_init__(self) -> None:
        if self.kill_per_day <= 0:
            raise ValueError(f"{self.name}: kill must be positive")
        for field_name in ("quiescent_retention", "adherent_retention", "cns_access"):
            value = getattr(self, field_name)
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{self.name}: {field_name} must lie in [0, 1]")


#: The designed program plus a tandem-antigen cellular effector, with every rule named.
ARM_TABLE: tuple[Arm, ...] = (
    Arm(
        "rabacfosadine", 0.150, "PMID:19417014 class pricing; licensed canine relapse agent",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,  # explicitly PREFERENTIAL for high-proliferation-index cells
        adherent_retention=0.30,
        cns_access=0.05,
    ),
    Arm(
        "verdinexor (XPO1)", 0.270,
        # IN-VITRO DERIVED intrinsic rate, not a delivered one. The conflict report 036 recorded is
        # RESOLVED, not outstanding: delivery_calibration derives the delivered fraction from CHOP's
        # measured PFS and puts the delivered rate below the 0.090/day bar. Report 346 re-derived
        # that bound independently from the two canine trials below and got 0.090-0.128/day. The
        # intrinsic rate stays at 0.270 because discounting it HERE would double-count the penalty.
        "IN-VITRO DERIVED intrinsic rate, NOT a delivered rate; PMID:40872651 is the canine "
        "lymphoma cell-line anchor -- its potency figure is deliberately NOT quoted here, "
        "because report 230 refuses the exposure-response conversion that quoting one would "
        "imply. Clinical reality: PMID:30143046 Sadowski 2018 BMC Vet Res phase II, 58 dogs, "
        "single-agent ORR 37% (71% T-cell); PMID:39074816 Vlodaver 2024 Vet Dermatol, 8 dogs, "
        "Laverdia-CA1 called PALLIATIVE at a mean 56 +/- 41 d to progression. Report 036 "
        "logged the conflict and delivery_calibration RESOLVES it; report 346 confirmed the "
        "delivered bound independently and left the intrinsic rate alone to avoid double-counting",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.10,
        adherent_retention=0.30,
        cns_access=0.05,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "nitrosourea", 0.150, "alkylator class pricing; CNS phi derived in report 042",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.30,  # report 040's transfer, swept 0.10-0.50; midpoint here
        adherent_retention=0.50,
        cns_access=0.60,           # within report 042's derived phi bracket 0.194-0.994
        rests_on_a_ceiling=True,
    ),
    Arm(
        "prednisolone", 0.100,
        "CHOP arm allocation (report 037); PMID:23444036 Valli 2013 Vet Pathol is the canine "
        "anchor for a corticosteroid-only arm -- 992 dogs phenotyped, survival on 456, treatment "
        "separated into four groups INCLUDING prednisone alone, median survival by subtype from "
        "127 d (low-stage centroblastic large B-cell) to 622 d (T-zone). Per-day rate is MODELLED",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.20,
        adherent_retention=0.50,
        cns_access=0.40,
        # REPORT 086: was False, justified as "NR3C1 -> BIM induction is substantially
        # p53-independent". That establishes p53-independence, NOT MOMP-independence:
        # BIM is a BH3-only protein whose whole mode of action is BAX/BAK activation at
        # the outer mitochondrial membrane, and glucocorticoid apoptosis in lymphoid
        # cells is blocked by BCL-2 overexpression and by BAX/BAK loss. So prednisolone
        # is p53-independent and MOMP-DEPENDENT, and L4's anti-apoptotic buffer blocks
        # it. This flag decided whether L4 looked closeable; see report 086.
        momp_dependent=True,
    ),
    Arm(
        "caninized anti-CD20 mAb", 0.099, "PMID:38662527 (a normal-B depletion rate; generous)",
        defeated_by_antigen_loss=True,
        quiescent_retention=1.00,   # ADCC/CDC do not require division
        adherent_retention=0.80,
        cns_access=0.002,           # antibody effectively excluded
        momp_dependent=False,       # Fc-mediated lysis does not traverse MOMP
        rests_on_a_ceiling=True,
    ),
    Arm(
        "tandem CD19/CD20 effector", 0.141, "report 041 transfer, bracket FLOOR (pessimistic)",
        defeated_by_antigen_loss=True,
        quiescent_retention=1.00,
        adherent_retention=0.80,
        cns_access=1.000,           # a trafficking effector reaches the compartment (sanctuary)
        momp_dependent=False,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "L-asparaginase + CB-839", 0.120, "PMID:40988645 in vitro; PMID:32064697 a measured negative",
        defeated_by_chemo_resistance=True,
        defeated_by_plasticity=True,
        quiescent_retention=0.10,
        adherent_retention=0.50,
        cns_access=0.05,
    ),
)


@dataclass(frozen=True)
class ProgramArmSet:
    """A named subset of the arm table, so programs can be compared rather than asserted."""

    name: str
    arms: tuple[Arm, ...]

    @property
    def ceiling_arms(self) -> tuple[str, ...]:
        return tuple(a.name for a in self.arms if a.rests_on_a_ceiling)


def trait_states() -> tuple[dict[str, bool], ...]:
    """All 32 trait combinations, as dicts keyed by trait name."""
    return tuple(
        dict(zip(TRAITS, combo, strict=True))
        for combo in product((False, True), repeat=len(TRAITS))
    )


def state_kill_per_day(
    arms: tuple[Arm, ...],
    traits: dict[str, bool],
    *,
    in_cns: bool,
    momp_retention: float,
) -> float:
    """Total per-day kill delivered to one state, summed over arms (Bliss independence).

    Kills add because the arms remove cells by independent mechanisms; this is the same
    additivity ``delivery_calibration`` applies to CHOP, and it is the assumption the delivery
    efficiency was calibrated against rather than an extra one introduced here.
    """
    if not 0.0 < momp_retention <= 1.0:
        raise ValueError("MOMP retention must lie in (0, 1]")
    total = 0.0
    for arm in arms:
        if arm.defeated_by_chemo_resistance and traits["chemo_resistant"]:
            continue
        if arm.defeated_by_antigen_loss and traits["antigen_negative"]:
            continue
        if arm.defeated_by_plasticity and traits["plastic"]:
            continue
        k = arm.kill_per_day
        if traits["quiescent"]:
            k *= arm.quiescent_retention
        if traits["adherent"]:
            k *= arm.adherent_retention
        if in_cns:
            k *= arm.cns_access
        if arm.momp_dependent:
            k *= momp_retention
        total += k
    return total


@dataclass(frozen=True)
class SimulationResult:
    """Residual cell counts per state after one course, for one parameter draw."""

    days: float
    initial_cells: float
    residual_by_state: dict[tuple[str, bool], float]
    total_residual: float
    eradicated: bool
    last_survivor_state: str
    last_survivor_count: float
    states_without_a_founder: tuple[str, ...] = field(default_factory=tuple)
    ceiling_arms: tuple[str, ...] = field(default_factory=tuple)


def _state_label(traits: dict[str, bool], in_cns: bool) -> str:
    on = [t for t in TRAITS if traits[t]]
    where = "CNS" if in_cns else "systemic"
    return f"{where}:{'+'.join(on) if on else 'wild-type'}"


def simulate_program(
    arm_set: ProgramArmSet,
    *,
    days: float = 180.0,
    initial_cells: float = 1e11,
    g: float = _BAR,
    alpha: float = 0.01,
    beta: float = 0.01,
    mu_antigen: float = 3e-7,
    resistant_fraction: float = 0.03,
    adherent_fraction: float = 0.30,
    plastic_fraction: float = 0.40,
    momp_retention: float = 0.50,
    cns_seeding_fraction: float = 1e-4,
    seed_only_existing_founders: bool = True,
) -> SimulationResult:
    """Integrate the full 64-state program exactly and return residual counts.

    Each trait combination evolves as a 2x2 linear system in (cycling, quiescent) -- growth and
    kill on the diagonal, quiescence exchange off it -- so the solution is a matrix exponential
    and carries no integration error. Initial state occupancies are the product of the
    independent trait frequencies, which is the only place independence is assumed and is the
    assumption report 042 flagged.
    """
    residual: dict[tuple[str, bool], float] = {}
    not_founded: dict[str, float] = {}
    freq = {
        "chemo_resistant": resistant_fraction,
        # Dual-antigen loss under Luria-Delbruck: mu**2 * ln(N)**2 / 2 (report 042).
        "antigen_negative": mu_antigen**2 * math.log(initial_cells) ** 2 / 2.0,
        "quiescent": alpha / (alpha + beta),
        "adherent": adherent_fraction,
        "plastic": plastic_fraction,
    }
    for traits in trait_states():
        p = 1.0
        for trait in TRAITS:
            p *= freq[trait] if traits[trait] else (1.0 - freq[trait])
        if p <= 0.0:
            continue
        for in_cns in (False, True):
            share = cns_seeding_fraction if in_cns else (1.0 - cns_seeding_fraction)
            n0 = initial_cells * p * share
            if n0 <= 0.0:
                continue
            if seed_only_existing_founders and n0 < 1.0:
                # A FRACTIONAL CELL IS NOT A CELL. Left to a deterministic ODE, an expected
                # founder count of 0.086 grows to ~4e4 cells over a course, which is the
                # last-cell fallacy run backwards -- the very error report 039's count
                # criterion exists to prevent, and it was live in this module's first run.
                # A state whose expected founder count is below one does not exist, so it is
                # not instantiated. Below-one counts are reported as zero rather than
                # multiplied by an exponential.
                not_founded[_state_label(traits, in_cns)] = n0
                continue
            # [cycling, quiescent]; growth on cycling only, kill reduced on quiescent via the
            # arm table, quiescence exchange at alpha / beta.
            k_cyc = state_kill_per_day(
                arm_set.arms, {**traits, "quiescent": False},
                in_cns=in_cns, momp_retention=momp_retention,
            )
            k_q = state_kill_per_day(
                arm_set.arms, {**traits, "quiescent": True},
                in_cns=in_cns, momp_retention=momp_retention,
            )
            a = np.array(
                [[g - k_cyc - alpha, beta], [alpha, -k_q - beta]], dtype=float
            )
            start = np.array([0.0, n0] if traits["quiescent"] else [n0, 0.0])
            end = two_by_two_expm(a * days) @ start
            residual[(_state_label(traits, in_cns), in_cns)] = float(max(end.sum(), 0.0))
    survivor, count = last_survivor(residual)
    total = float(sum(residual.values()))
    return SimulationResult(
        days=days,
        initial_cells=initial_cells,
        residual_by_state=residual,
        total_residual=total,
        eradicated=all(v < 1.0 for v in residual.values()),
        states_without_a_founder=tuple(sorted(not_founded)),
        last_survivor_state=survivor,
        last_survivor_count=count,
        ceiling_arms=arm_set.ceiling_arms,
    )


def last_survivor(residual: dict[tuple[str, bool], float]) -> tuple[str, float]:
    """The state holding the most cells -- the one the program would have to be redesigned for."""
    if not residual:
        return ("none", 0.0)
    (label, _), count = max(residual.items(), key=lambda kv: kv[1])
    return (label, count)


@dataclass(frozen=True)
class EnsembleVerdict:
    """Monte Carlo over the parameter ensemble. The verdict is all / none / some, never odds."""

    draws: int
    eradicated_draws: int
    verdict: str
    worst_total_residual: float
    best_total_residual: float
    dominant_last_survivor: str
    survivor_tally: dict[str, int]
    ceiling_arms: tuple[str, ...]

    @property
    def eradicated_fraction(self) -> float:
        """Diagnostic ONLY. Never a probability of cure, and never reported as one."""
        return self.eradicated_draws / self.draws if self.draws else 0.0


def simulate_ensemble(
    arm_set: ProgramArmSet,
    *,
    draws: int = 512,
    seed: int = 0,
    days: float = 180.0,
    mu_antigen_range: tuple[float, float] = (1e-7, 1e-6),
    g: float = _BAR,
) -> EnsembleVerdict:
    """Draw every uncertain parameter from its established range and simulate each draw.

    The ranges are the ones the earlier reports already priced; nothing new is introduced. The
    verdict is ERADICATED_IN_ALL / ERADICATED_IN_NONE / PARAMETER_SENSITIVE, exactly parallel to
    ``RobustVerdict``, and a draw counts as eradication only when EVERY one of the 64 states is
    below one cell.
    """
    rng = np.random.default_rng(seed)
    tally: dict[str, int] = {}
    eradicated = 0
    worst, best = 0.0, math.inf
    for _ in range(draws):
        res = simulate_program(
            arm_set,
            g=g,
            days=days,
            initial_cells=10 ** rng.uniform(10, 12),
            alpha=10 ** rng.uniform(-3, -1.5),
            beta=10 ** rng.uniform(-3, -1.5),
            mu_antigen=10
            ** rng.uniform(math.log10(mu_antigen_range[0]), math.log10(mu_antigen_range[1])),
            resistant_fraction=rng.uniform(0.01, 0.10),
            adherent_fraction=rng.uniform(0.10, 0.63),
            plastic_fraction=rng.uniform(0.20, 0.60),
            momp_retention=rng.uniform(0.50, 1.00),
            cns_seeding_fraction=10 ** rng.uniform(-5, -3),
        )
        eradicated += int(res.eradicated)
        worst = max(worst, res.total_residual)
        best = min(best, res.total_residual)
        tally[res.last_survivor_state] = tally.get(res.last_survivor_state, 0) + 1
    if eradicated == draws:
        verdict = "ERADICATED_IN_ALL"
    elif eradicated == 0:
        verdict = "ERADICATED_IN_NONE"
    else:
        verdict = "PARAMETER_SENSITIVE"
    return EnsembleVerdict(
        draws=draws,
        eradicated_draws=eradicated,
        verdict=verdict,
        worst_total_residual=worst,
        best_total_residual=best,
        dominant_last_survivor=max(tally.items(), key=lambda kv: kv[1])[0],
        survivor_tally=tally,
        ceiling_arms=arm_set.ceiling_arms,
    )


def missing_arm(arms: tuple[Arm, ...] = ARM_TABLE) -> dict:
    """Trait combinations no arm in the program touches at all.

    A state with zero kill is not a thin margin -- it is a hole in the program. It grows at the
    full growth bar forever, so no duration, potency or schedule reaches it, and the only
    remedy is an arm with a mechanism none of the present arms has.
    """
    holes = []
    for traits in trait_states():
        for in_cns in (False, True):
            k = state_kill_per_day(arms, traits, in_cns=in_cns, momp_retention=1.0)
            if k <= 0.0:
                holes.append(_state_label(traits, in_cns))
    return {
        "untouched_states": tuple(holes),
        "n_untouched": len(holes),
        "why": (
            "every chemotherapy arm is defeated together by the measured cross-resistant tail "
            "(PMID 38961691 forbids treating them as independent), and both antigen-directed "
            "arms are defeated together by loss of the targeted antigens. A cell with BOTH "
            "properties therefore faces zero kill from this program -- not a small kill, zero"
        ),
        "what_would_fill_it": (
            "an arm whose mechanism is neither chemotherapeutic nor antigen-directed. The "
            "program already contains one such mechanism in prednisolone (NR3C1 -> BIM, "
            "MOMP-independent), but it is priced as a chemotherapy arm and so is marked "
            "defeated by the cross-resistant tail, which the 187-dog study supports. A "
            "genuinely orthogonal arm would be an antigen-independent cytotoxic mechanism: "
            "an oncolytic virus, an innate-cell engager, or a radiopharmaceutical. None is "
            "priced for canine lymphoma on this platform, so none is simulated here"
        ),
    }


def eradication_ledger(
    *, draws: int = 384, seed: int = 1, max_days: float = 1460.0
) -> dict:
    """The whole-program verdict: under what conditions does every one of the 64 states die?

    Searches for the shortest duration at which the ensemble returns ERADICATED_IN_ALL, both
    with the antigen-loss rate swept over its full established range and with it held below
    report 042's closed-form pivot. The difference between those two answers IS the result.
    """
    from canine_onc.escape.mutation_supply import pivot_mutation_rate

    arm_set = ProgramArmSet("designed program + tandem CD19/CD20 effector", ARM_TABLE)
    pivot = pivot_mutation_rate()
    out: dict[str, object] = {
        "program": arm_set.name,
        "effector_priced_at": "the FLOOR of report 041's transferred bracket (pessimistic)",
        "states": 2 ** len(TRAITS) * 2,
        "pivot_mutation_rate": pivot,
        "holes": missing_arm(),
        "ceiling_arms": arm_set.ceiling_arms,
    }
    for key, mu_range in (
        ("full_mu_range", ANTIGEN_LOSS_SWEEP),
        ("mu_below_pivot", (1e-8, 1e-7)),
    ):
        found: float | None = None
        trail: list[tuple[float, str, int]] = []
        days = 90.0
        while days <= max_days:
            ev = simulate_ensemble(
                arm_set, draws=draws, seed=seed, days=days, mu_antigen_range=mu_range
            )
            trail.append((days, ev.verdict, ev.eradicated_draws))
            if ev.verdict == "ERADICATED_IN_ALL":
                found = days
                break
            days *= 2.0
        out[key] = {
            "mu_range": mu_range,
            "eradicated_in_all_at_days": found,
            "trail": tuple(trail),
        }
    return out


#: Measured canine net regression rates in the two dCelyvir responders (PMID:36600663),
#: recomputed here from the published tumour-size reductions and trial duration.
ONCOLYTIC_NET_RATE_PER_DAY: tuple[float, float] = (0.0255, 0.0351)
"""Net per-day regression measured in 2/7 canine high-grade glioma responders.

MEASURED, canine, but in the WRONG DISEASE. ``evidence.py`` sanctions a disease transfer when
it is justified in writing and graded TRANSFERRED, and no canine lymphoma oncolytic figure
exists, so the transfer fills a void rather than contradicting a native value.
"""

ONCOLYTIC_KILL_READINGS: dict[str, float] = {
    "conservative": ONCOLYTIC_NET_RATE_PER_DAY[0],
    "generous": _BAR + ONCOLYTIC_NET_RATE_PER_DAY[1],
}
"""Two defensible readings of the same measurement, which straddle the bar.

* **conservative** -- take the measured NET regression as the arm's incremental kill. This is
  the minimum the data supports: the arm demonstrably produced that much net regression.
* **generous** -- treat the measured net as ``g - k`` and solve for ``k`` using the canine
  LYMPHOMA growth bar. This overstates the arm, because canine high-grade glioma almost
  certainly grows more slowly than the lymphoma bar, so the inferred ``k`` is too high.

The honest position is that the canine measurement does not distinguish them, so both are
carried and the verdict is reported under each. Note what the two readings bracket: 0.0255/day
is below the bar and 0.1251/day is above it, so this one arm is the difference between a hole
that is filled and a hole that is merely papered over.
"""


def oncolytic_arm(reading: str = "conservative") -> Arm:
    """An arm that is neither chemotherapeutic nor antigen-directed -- the hole-filling mechanism.

    dCelyvir is an ICOCAV17 oncolytic adenovirus carried in autologous mesenchymal stem cells.
    Three properties make it the arm the 64-state simulation says is missing:

    * **Not defeated by chemo-resistance.** Oncolytic replication and lysis share no mechanism
      with alkylators, antimetabolites, XPO1 inhibition or glucocorticoids, so the measured
      cross-resistant tail (PMID 38961691) does not bind it. That study measured chemotherapy
      rescue; applying it here would transfer a measured negative outside its mechanism.
    * **Not defeated by antigen loss.** Entry is by the virus's own receptor, not by CD19 or
      CD20, so a dual-antigen-negative cell is not invisible to it.
    * **Trafficking rather than penetrating.** The MSC carrier reached intracranial tumour after
      SYSTEMIC dosing in dogs, which is the one delivery property a small molecule cannot buy.

    The honest counterweight, stated because it cuts the other way: adenovirus entry depends on
    CAR/integrin expression, and lymphoid cells are notoriously CAR-poor. Delivery to nodal and
    circulating disease is EASIER than to an intracranial tumour, but replication permissiveness
    may well be WORSE. Those two effects point in opposite directions, so no transfer direction
    is claimed -- which is why both readings of the magnitude are carried instead.
    """
    if reading not in ONCOLYTIC_KILL_READINGS:
        raise ValueError(f"reading must be one of {sorted(ONCOLYTIC_KILL_READINGS)}")
    return Arm(
        f"dCelyvir oncolytic adenovirus ({reading} reading)",
        ONCOLYTIC_KILL_READINGS[reading],
        "PMID:36600663 -- MEASURED canine, 2/7 responders, high-grade glioma (disease transfer)",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        defeated_by_plasticity=False,
        quiescent_retention=0.50,   # lysis needs replication, which favours cycling cells
        adherent_retention=0.80,
        cns_access=1.000,           # MSC-carried, reached intracranial tumour systemically
        momp_dependent=False,       # oncolysis is not mitochondrial apoptosis
        rests_on_a_ceiling=(reading == "generous"),
    )


def simulated_route_status(
    arm_set: ProgramArmSet,
    *,
    draws: int = 256,
    seed: int = 1,
    days: float = 720.0,
    mu_antigen_range: tuple[float, float] = ANTIGEN_LOSS_SWEEP,
    g: float = _BAR,
) -> dict:
    """Per-ROUTE verdicts read out of the whole-program simulation.

    A route is reported CLOSED-BY-SIMULATION when every state carrying its trait is below one
    cell in EVERY ensemble draw. This is not the same claim as the analytic ledger's CLOSED,
    which asks whether the route can be closed on its own terms from evidence; this asks whether
    the route's escape is traversed when the whole program runs. Both are kept, because
    collapsing them would lose the distinction.
    """
    route_traits = {
        "L1/L3/L7 (efflux, bypass, clonal)": "chemo_resistant",
        "L2/L9 (antigen loss, immune evasion)": "antigen_negative",
        "L5 (persister)": "quiescent",
        "L8 (niche / CAM-DR)": "adherent",
        "L10 (metabolic plasticity)": "plastic",
    }
    rng = np.random.default_rng(seed)
    survived: dict[str, bool] = dict.fromkeys(route_traits, False)
    cns_survived = False
    for _ in range(draws):
        res = simulate_program(
            arm_set,
            g=g,
            days=days,
            initial_cells=10 ** rng.uniform(10, 12),
            alpha=10 ** rng.uniform(-3, -1.5),
            beta=10 ** rng.uniform(-3, -1.5),
            mu_antigen=10
            ** rng.uniform(
                math.log10(mu_antigen_range[0]), math.log10(mu_antigen_range[1])
            ),
            resistant_fraction=rng.uniform(0.01, 0.10),
            adherent_fraction=rng.uniform(0.10, 0.63),
            plastic_fraction=rng.uniform(0.20, 0.60),
            momp_retention=rng.uniform(0.50, 1.00),
            cns_seeding_fraction=10 ** rng.uniform(-5, -3),
        )
        for (label, in_cns), n in res.residual_by_state.items():
            if n < 1.0:
                continue
            if in_cns:
                cns_survived = True
            for route, trait in route_traits.items():
                if trait in label:
                    survived[route] = True
    out = {
        route: "OPEN-BY-SIMULATION" if hit else "CLOSED-BY-SIMULATION"
        for route, hit in survived.items()
    }
    out["L6 (sanctuary / CNS)"] = (
        "OPEN-BY-SIMULATION" if cns_survived else "CLOSED-BY-SIMULATION"
    )
    out["L4 (apoptosis resistance)"] = (
        "CLOSED-BY-SIMULATION applied as a multiplier on the MOMP-dependent arms across "
        "0.50-1.00 retention; no state survives on account of it alone"
        if not any(survived.values()) and not cns_survived
        else "carried as a multiplier; see the states that survive"
    )
    out["_conditions"] = {
        "days": days,
        "mu_antigen_range": mu_antigen_range,
        "draws": draws,
        "arms": arm_set.name,
        "ceiling_arms": arm_set.ceiling_arms,
    }
    return out


def deepest_state_requirement(
    arm_set: ProgramArmSet,
    *,
    momp_retention: float = 0.50,
    bar_per_day: float = _BAR,
) -> dict:
    """What the hole-filling arm must deliver for EVERY state to clear the bar on potency alone.

    Two ways a state can fail to regrow: its kill exceeds the growth bar (potency), or it never
    acquires a founder cell (the last-cell count of report 039). This function reports only the
    first, because the second is a property of the burden and the mutation supply rather than of
    the program, and conflating them is how a hole gets papered over.

    The returned ``required_orthogonal_kill_per_day`` is the gross kill the non-chemotherapeutic,
    non-antigen-directed arm needs so that the WORST state clears the bar without relying on the
    founder count -- i.e. after the quiescent and adherent retention multipliers have been applied.
    """
    orthogonal = tuple(
        a
        for a in arm_set.arms
        if not a.defeated_by_chemo_resistance and not a.defeated_by_antigen_loss
    )
    if not orthogonal:
        raise ValueError("no orthogonal arm: the hole cannot be filled by potency at any dose")
    worst: tuple[str, float, dict] | None = None
    for traits in trait_states():
        for in_cns in (False, True):
            k = state_kill_per_day(
                arm_set.arms, traits, in_cns=in_cns, momp_retention=momp_retention
            )
            if worst is None or k < worst[1]:
                worst = (_state_label(traits, in_cns=in_cns), k, dict(traits))
    assert worst is not None
    label, worst_kill, worst_traits = worst
    # The retention the orthogonal arms suffer in that state, which is what dilutes the dose.
    retention = 1.0
    for a in orthogonal:
        r = 1.0
        if worst_traits["quiescent"]:
            r *= a.quiescent_retention
        if worst_traits["adherent"]:
            r *= a.adherent_retention
        if in_cns_label := label.startswith("CNS:"):
            r *= a.cns_access
        retention = min(retention, r) if r > 0 else 0.0
    sub_bar = [
        _state_label(t, in_cns=c)
        for t in trait_states()
        for c in (False, True)
        if state_kill_per_day(arm_set.arms, t, in_cns=c, momp_retention=momp_retention)
        < bar_per_day
    ]
    return {
        "worst_state": label,
        "worst_state_kill_per_day": worst_kill,
        "bar_per_day": bar_per_day,
        "fold_short_at_worst_state": bar_per_day / worst_kill if worst_kill > 0 else math.inf,
        "orthogonal_arms": tuple(a.name for a in orthogonal),
        "orthogonal_retention_at_worst_state": retention,
        "required_orthogonal_kill_per_day": (
            bar_per_day / retention if retention > 0 else math.inf
        ),
        "n_states_below_bar": len(sub_bar),
        "states_below_bar": tuple(sub_bar),
        "worst_state_is_in_cns": in_cns_label,
        "what_the_shortfall_means": (
            "These states do not clear the bar on potency. The program can still eradicate if "
            "none of them acquires a founder cell, which is a COUNT (report 039's last-cell "
            "criterion) and not a probability -- but that is a different closure argument and "
            "must be reported as such, because it fails the moment the presenting burden or the "
            "mutation supply is larger than assumed."
        ),
    }
