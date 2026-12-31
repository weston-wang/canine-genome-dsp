"""The search over programmes, and the sweeps that say how much of the answer rests on what.

Three things live here.

1. **The search.** Every combination of the systemic block is built, put through the whole-course
   toxicity gate and the net-survival comparison, and only then scored on the compartment it is
   there to close. A programme that fails either gate is reported as failing, never as a closure.
2. **The sweeps.** The additivity exponent from 0 to 1, the closure threshold at four values, and
   the joint Monte Carlo over every input. The share of the space is reported as ROBUSTNESS of a
   verdict and never as the verdict itself.
3. **The dominant unknown**, by how much of the variance in the answer each input carries, so that
   the thing the answer actually rests on is named rather than guessed at.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations

import numpy as np

from . import agents as ag
from . import closure as cl
from . import survival as sv
from . import toxicity as tx

N_DRAWS = 20000


@dataclass(frozen=True)
class Scored:
    key: str
    elements: tuple[str, ...]
    local: float
    distant: float
    passes_toxicity: bool
    worst_organ: str
    worst_load: float
    treatment_death: float
    episodes: int
    behind_standard_care_at: tuple[int, ...]
    tiers: tuple[str, ...]

    def verdict(self) -> str:
        if not self.passes_toxicity:
            return f"REJECTED: {self.worst_organ} over the budget at {self.worst_load:.2f}"
        if self.behind_standard_care_at:
            return ("REJECTED: behind standard care at "
                    + ", ".join(f"{d} days" for d in self.behind_standard_care_at))
        return "PASSES both gates"


def score(elements: tuple[str, ...], state: cl.State, rng: np.random.Generator,
          n: int = 6000, threshold: float = cl.THRESHOLD, key: str = "") -> Scored:
    """One candidate: both gates first, then the compartments."""
    prog = cl.Programme(key or "+".join(elements), key or "+".join(elements), elements)
    els = prog.for_state(state)
    course = tx.Course(els, {})
    gate = tx.ledger(course, rng, n)
    theta = rng.uniform(*cl.THETA_RANGE, n)
    local = cl.local_failure(prog, state, rng, n, theta)
    distant = cl.distant_failure(prog, state, rng, n, theta)

    std = cl.standard_care_for(state)
    std_els = std.for_state(state)
    std_course = tx.Course(std_els, {})
    std_local = cl.local_failure(std, state, rng, n, theta)
    std_distant = cl.distant_failure(std, state, rng, n, theta)
    radiated = any("radiation" in e for e in els)
    std_radiated = any("radiation" in e for e in std_els)
    net = sv.net_survival(
        sv.outcome(local, distant, course, state.grade, rng, radiated),
        sv.outcome(std_local, std_distant, std_course, state.grade, rng, std_radiated), rng)
    return Scored(
        key=prog.key, elements=els, local=float(np.median(local)),
        distant=float(np.median(distant)), passes_toxicity=bool(gate["passes"]),
        worst_organ=str(gate["worst_organ"]), worst_load=float(gate["worst_load"]),
        treatment_death=float(gate["treatment_mortality_central"]),
        episodes=int(gate["anaesthetic_episodes"]),
        behind_standard_care_at=tuple(net["behind_at"]),
        tiers=tuple(sorted({ag.agent(e).tier for e in els})))


def search_the_systemic_block(state: cl.State, rng: np.random.Generator, n: int = 6000,
                              core: tuple[str, ...] = cl.LOCAL_STACK) -> list[Scored]:
    """Every subset of the agents aimed at spread, on top of the local core, both gates applied."""
    out: list[Scored] = []
    pool = cl.SYSTEMIC_STACK
    for size in range(len(pool) + 1):
        for combo in combinations(pool, size):
            if "macrophage_activator" in combo and "anthracycline" not in combo:
                continue        # its own randomised trials show nothing when it does not follow chemo
            label = "core alone" if not combo else "core + " + ", ".join(combo)
            out.append(score(core + combo, state, rng, n, key=label))
    return sorted(out, key=lambda s: (not s.passes_toxicity, bool(s.behind_standard_care_at),
                                      s.distant))


# The local adjuvants that can be left out. The operation, the bed reading and full-course
# radiation stay in every candidate: they are the measured backbone, and dropping them is the
# standard-care arm, which is scored separately.
LOCAL_BACKBONE = ("planned_wide_excision", "intra_operative_bed_reading", "definitive_radiation")
# heat_with_radiation was here until 2026-12-31 and is now barred: it changes no number in any
# state, so every combination containing it was strictly worse than the same one without it, and
# the search was spending half its candidates on that. See agents.CHANGES_NO_NUMBER.
LOCAL_OPTIONAL = ("electrochemotherapy", "metronomic_oral_chemotherapy")


def search_both_blocks(state: cl.State, rng: np.random.Generator, n: int = 4000) -> list[Scored]:
    """Every subset of the local adjuvants AND of the systemic agents, both gates applied.

    The local adjuvants have to be searched, not fixed, because they compete for one organ: the
    electric-pulse drug, the bed reading and the operation all charge the skin-and-wound budget, so
    stacking every local agent that works can fail the gate while a smaller stack passes it.
    """
    out: list[Scored] = []
    for lsize in range(len(LOCAL_OPTIONAL) + 1):
        for local in combinations(LOCAL_OPTIONAL, lsize):
            core = LOCAL_BACKBONE + local
            for ssize in range(len(cl.SYSTEMIC_STACK) + 1):
                for combo in combinations(cl.SYSTEMIC_STACK, ssize):
                    if "macrophage_activator" in combo and "anthracycline" not in combo:
                        continue
                    parts = local + combo
                    label = "backbone alone" if not parts else "backbone + " + ", ".join(parts)
                    out.append(score(core + combo, state, rng, n, key=label))
    return sorted(out, key=lambda s: (not s.passes_toxicity, bool(s.behind_standard_care_at),
                                      s.distant, s.local))


def additivity_sweep(prog: cl.Programme, state: cl.State, rng: np.random.Generator,
                     n: int = 8000) -> dict[str, object]:
    """How the verdict moves as the elements go from 'only the best one counts' to independent."""
    out = {}
    for theta in (0.0, 0.25, 0.5, 0.75, 1.0):
        th = np.full(n, theta)
        local = cl.local_failure(prog, state, rng, n, th)
        distant = cl.distant_failure(prog, state, rng, n, th)
        out[theta] = {"local": float(np.median(local)), "distant": float(np.median(distant)),
                      "local_closed": bool(np.median(local) <= cl.THRESHOLD),
                      "distant_closed": bool(np.median(distant) <= cl.THRESHOLD)}
    return {"coefficients": cl.THETA_COEFFICIENTS, "why": cl.THETA_WHY, "by_theta": out}


def threshold_sweep(prog: cl.Programme, state: cl.State, rng: np.random.Generator,
                    n: int = 8000) -> dict[float, dict[str, bool]]:
    """The same programme judged at four thresholds, the anchored one among them."""
    th = rng.uniform(*cl.THETA_RANGE, n)
    local = cl.local_failure(prog, state, rng, n, th)
    distant = cl.distant_failure(prog, state, rng, n, th)
    out = {}
    for eps in sorted({cl.THRESHOLD, *cl.THRESHOLD_SENSITIVITY}):
        out[eps] = {"local_closed": bool(float(np.median(local)) <= eps),
                    "distant_closed": bool(float(np.median(distant)) <= eps),
                    "share_local_below": float(np.mean(local <= eps)),
                    "share_distant_below": float(np.mean(distant <= eps))}
    return out


def dominant_unknown(prog: cl.Programme, state: cl.State, seed: int = 21,
                     n: int = 20000) -> dict[str, object]:
    """Which input carries the answer, by how much of the variance it accounts for.

    Each input is frozen at its central value in turn; the drop in variance is that input's share.
    """
    def draw(freeze: str | None) -> np.ndarray:
        rng = np.random.default_rng(seed)
        th = (np.full(n, 0.5) if freeze == "how the elements add"
              else rng.uniform(*cl.THETA_RANGE, n))
        if freeze == "the spread rate at this grade":
            base = np.full(n, _central_spread(state))
            return _distant_with_base(prog, state, base, rng, n, th)
        if freeze == "the ratio each agent against spread carries":
            return _distant_frozen_ratios(prog, state, rng, n, th)
        return cl.distant_failure(prog, state, rng, n, th)

    total = float(np.var(draw(None)))
    shares = {}
    for name in ("how the elements add", "the spread rate at this grade",
                 "the ratio each agent against spread carries"):
        v = float(np.var(draw(name)))
        shares[name] = max(0.0, (total - v) / total) if total > 0 else 0.0
    worst = max(shares.items(), key=lambda kv: kv[1])
    return {"variance_share": shares, "dominant": worst[0], "share": worst[1]}


def _central_spread(state: cl.State) -> float:
    from . import evidence as ev
    from .scope import GRADE_STRATA
    return ev.figure(f"spread_ever_grade{GRADE_STRATA.index(state.grade) + 1}").central()


def _distant_with_base(prog, state, base, rng, n, th):
    ratios = cl.distant_ratios(prog.for_state(state), state.grade, rng, n)
    if "macrophage_activator" in ratios and "anthracycline" not in prog.for_state(state):
        ratios.pop("macrophage_activator")
    return cl._compose(base, ratios, th)


def _distant_frozen_ratios(prog, state, rng, n, th):
    from . import evidence as ev
    from .scope import GRADE_STRATA
    base = ev.figure(f"spread_ever_grade{GRADE_STRATA.index(state.grade) + 1}").draw(rng, n)
    ratios = cl.distant_ratios(prog.for_state(state), state.grade, rng, n)
    if "macrophage_activator" in ratios and "anthracycline" not in prog.for_state(state):
        ratios.pop("macrophage_activator")
    frozen = {k: np.full(n, float(np.median(v))) for k, v in ratios.items()}
    return cl._compose(base, frozen, th)
