"""The toxicity budget for the Mammary line: a hard gate over the whole course, per organ.

THE RULES THIS MODULE EXISTS TO ENFORCE.

1. The budget is over the WHOLE COURSE, not per phase. A programme that passes each block and
   fails the sum has not passed.
2. An unmeasured side-effect rate is never swept flat. A flat prior on a rate is generous, not
   neutral. Rates come from trial event counts where they exist, and from the drug class at its
   maximum tolerated dose where they do not, labelled as a class assumption in the ledger.
3. A reduced dose gets its rate DERIVED from the rate at full dose, through a probit on log dose
   anchored at the class figure, with only the slope swept. Kill falls linearly with dose, which
   is the conservative pairing: a halved dose keeps half the kill and more than half the risk.
4. A PROCEDURE is charged exactly as a drug is: per session, every session.
5. A DEATH IS NOT AN ORGAN LOAD. Rows whose organ is "the dog (death)" are excluded from the
   organ budget and handed to the net-survival calculation, where they are weighed against what
   the treatment buys. Putting a death in a 1-in-3 organ budget would let a programme kill one dog
   in four and still read as passing.
6. The marrow is both a tumour site and the dose-limiting organ, so the efficacy term and the
   budget term for the marrow are drawn TOGETHER. Scoring them as independent credits a
   combination that cannot occur.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from canine_dsp import mammary_catalogue as cat
from canine_dsp.mammary_evidence import DEATH, LEDGER, UnknownName

CYCLE_DAYS = 28.0
BUDGET_PER_ORGAN = 0.33          # one serious event in three dogs, over the whole course
DOSE_SLOPE_PER_HALVING = (0.5, 2.0)   # probit slope, swept


@dataclass(frozen=True)
class Programme:
    """A named set of agents with the dose fraction each is given at."""
    key: str
    doses: dict[str, float]          # agent key -> fraction of the full dose, 0 < f <= 1
    stage: str = ""
    note: str = ""

    def validate(self) -> None:
        for k, f in self.doses.items():
            cat.agent(k)
            if not 0.0 < f <= 1.0:
                raise ValueError(f"{self.key}: {k} at dose fraction {f}")

    def agents(self) -> tuple[cat.Agent, ...]:
        return tuple(cat.agent(k) for k in self.doses)


def _rate_at_dose(full_rate: np.ndarray, fraction: float, slope: np.ndarray) -> np.ndarray:
    """The per-cycle event rate at a reduced dose, derived from the rate at full dose.

    A probit in log2(dose) through the measured point: z(f) = z(1) + slope * log2(f), with slope
    positive so that a smaller dose gives a smaller rate. The slope is the only swept quantity,
    expressed per halving of the dose, so a slope of 1 means halving the dose moves the risk one
    probit unit.
    """
    from scipy.stats import norm
    full_rate = np.clip(full_rate, 1e-9, 1 - 1e-9)
    z = norm.ppf(full_rate) + slope * np.log2(max(fraction, 1e-6))
    return np.asarray(norm.cdf(z))


def _whole_course(rate: np.ndarray, days: int, period_days: int = 0) -> np.ndarray:
    """One minus the chance of getting through the whole course without the event.

    `period_days` is how long the PUBLISHED rate already covers; 0 means one 28-day cycle, which
    is the convention for a per-cycle figure. A RATE THAT ALREADY COVERS THE WHOLE COURSE MUST NOT
    BE COMPOUNDED OVER ITS OWN CYCLES -- a year-long withdrawal rate raised to the thirteenth
    power is not a two-year risk, it is the same risk counted thirteen times. Where the course is
    longer than the published period the rate is still compounded, but only over the number of
    PERIODS the course contains, which is the honest extrapolation.
    """
    per = period_days if period_days > 0 else CYCLE_DAYS
    periods = max(days, 1) / per
    return 1.0 - (1.0 - np.clip(rate, 0.0, 1.0)) ** periods


def organ_loads(programme: Programme, rng: np.random.Generator, n: int = 20000,
                ) -> dict[str, np.ndarray]:
    """Whole-course load on each organ, as draws. Death rows are NOT here; see death_rows."""
    programme.validate()
    slope = rng.uniform(*DOSE_SLOPE_PER_HALVING, n)
    loads: dict[str, np.ndarray] = {o: np.zeros(n) for o in cat.ORGANS if o != cat.WHOLE_DOG}
    for a in programme.agents():
        f = programme.doses[a.key]
        for row in a.harms:
            organ, key, *rest = row
            if organ == cat.WHOLE_DOG:
                continue
            inp = LEDGER.get(key, consumer=f"toxicity:{a.key}",
                             about=rest[0]) if rest else LEDGER.get(
                                 key, consumer=f"toxicity:{a.key}")
            if inp.event_kind == DEATH:
                raise ValueError(
                    f"{a.key}: {key} counts deaths and is charged to the organ {organ!r}. A death "
                    f"belongs in net survival, not in an organ budget.")
            full = inp.draw(rng, n)
            rate = full if f >= 1.0 else _rate_at_dose(full, f, slope)
            # survivors of one organ's insult compound across agents
            loads[organ] = 1.0 - (1.0 - loads[organ]) * (
                1.0 - _whole_course(rate, a.days, inp.period_days))
    return loads


def death_rows(programme: Programme) -> tuple[tuple[str, str, int], ...]:
    """Every row that counts a death, with the agent and how many times it is paid."""
    out = []
    for a in programme.agents():
        for row in a.harms:
            organ, key, *rest = row
            if organ != cat.WHOLE_DOG:
                continue
            inp = LEDGER.get(key, consumer=f"net survival:{a.key}",
                             about=rest[0]) if rest else LEDGER.get(
                                 key, consumer=f"net survival:{a.key}")
            if inp.event_kind != DEATH:
                raise ValueError(f"{a.key}: {key} is charged to the whole dog but does not count "
                                 f"deaths; its event kind is {inp.event_kind!r}")
            out.append((a.key, key, 1))
    return tuple(out)


def gate(programme: Programme, rng: np.random.Generator | None = None, n: int = 20000) -> dict:
    """Does the programme fit inside the budget on every organ, over the whole course?"""
    rng = rng or np.random.default_rng(20261231)
    loads = organ_loads(programme, rng, n)
    per_organ = {o: float(np.median(v)) for o, v in loads.items()}
    worst = max(per_organ, key=per_organ.get)
    share_inside = float(np.mean(np.max(np.stack(list(loads.values())), axis=0)
                                 <= BUDGET_PER_ORGAN))
    return {
        "programme": programme.key,
        "per organ (median)": per_organ,
        "binding organ": worst,
        "worst load": per_organ[worst],
        "passes at the central estimate": per_organ[worst] <= BUDGET_PER_ORGAN,
        "share of the swept space inside the budget": share_inside,
        "death rows (not in this budget)": death_rows(programme),
    }


def largest_dose_that_fits(programme: Programme, agent_key: str,
                           rng: np.random.Generator | None = None, n: int = 4000) -> float:
    """The largest dose fraction of one agent at which the whole programme still fits."""
    rng = rng or np.random.default_rng(7)
    cat.agent(agent_key)
    if agent_key not in programme.doses:
        raise UnknownName(f"{agent_key} is not in programme {programme.key!r}")
    best = 0.0
    for f in np.linspace(0.05, 1.0, 20):
        doses = dict(programme.doses)
        doses[agent_key] = float(f)
        trial = Programme(f"{programme.key}@{agent_key}={f:.2f}", doses, programme.stage)
        loads = organ_loads(trial, rng, n)
        if max(float(np.median(v)) for v in loads.values()) <= BUDGET_PER_ORGAN:
            best = float(f)
    return best
