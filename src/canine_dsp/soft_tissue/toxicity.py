"""The toxicity gate: a hard limit per organ over the WHOLE course, and a death ledger beside it.

Four project rules are executable here.

1. The budget is over the whole course, not per phase. A programme that passes every phase and
   breaks the limit added up is rejected.
2. An unmeasured side-effect rate is never swept flat, because a flat prior is generous rather than
   neutral. Where no count exists in any species the drug CLASS AT ITS MAXIMUM TOLERATED DOSE is
   the anchor: one dose-limiting event in six dogs, the 3+3 rule's own definition, drawn from its
   Jeffreys posterior and labelled a class assumption in `CLASS_ASSUMPTIONS`.
3. A reduced dose does not get a guessed rate either. It is derived from the measured rate at full
   dose through a probit on log dose, with only the slope swept.
4. A procedure is charged exactly as a drug is, and a DEATH is charged as a death. A cut dose
   cannot undo a death, so mortality has its own ledger and enters the survival calculation
   instead of being netted against a severe-event budget.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy import stats

from . import agents as ag
from . import evidence as ev

BUDGET = 0.33
BUDGET_WHY = (
    "one serious event in three over the entire course, per organ. The same limit the other lines "
    "use, so that a programme here is not held to a looser standard than one there.")

# (element, organ) pairs whose rate is not counted in ANY species. The class-at-MTD anchor is used
# and named, rather than a flat sweep.
CLASS_ASSUMPTIONS = {
    ("macrophage_activator", ag.SYSTEMIC_INFLAMMATION):
        "the two randomised canine trials report only mild fever of 1-2 C lasting 2-6 hours and no "
        "adverse-event table at all",
    ("tumour_vessel_vaccine", ag.SYSTEMIC_INFLAMMATION):
        "no systemic vaccine-related toxicity was reported in the 23 dogs, with no table behind it",
    ("anthracycline", ag.MARROW):
        "no counted marrow-event rate for this group; the low-dose oral figure named in the "
        "catalogue understates a full-dose anthracycline, so the class anchor replaces it",
}
CLASS_ANCHOR_K, CLASS_ANCHOR_N = 1, 6
CLASS_ANCHOR_WHY = (
    "one dose-limiting event in six dogs is what a 3+3 design calls a tolerated dose, so it is the "
    "most favourable rate a drug at its maximum tolerated dose can honestly be given")

# Elements whose dose can be scaled. Everything else is a procedure with a fixed schedule.
DOSE_SCALABLE = ("metronomic_oral_chemotherapy", "anthracycline", "checkpoint_antibody")
SLOPE_PER_HALVING = (0.5, 2.0)


class OrganNotBudgeted(KeyError):
    """A harm was charged to an organ with no budget line."""


@dataclass(frozen=True)
class Course:
    """One programme as it is actually given, with the dose of each scalable element."""
    elements: tuple[str, ...]
    doses: dict[str, float]          # element -> fraction of the full dose, 0 < f <= 1
    head_or_neck_field: bool = False  # charges the eye line when radiation is aimed near the eye

    def dose(self, key: str) -> float:
        return float(self.doses.get(key, 1.0))


def _probit_reduced(full_rate: np.ndarray, fraction: np.ndarray, slope: np.ndarray) -> np.ndarray:
    """The rate at a reduced dose, derived from the measured rate at full dose.

    A probit on log dose through the measured point: z(rate) falls by `slope` for every halving of
    the dose. Nothing is invented; at fraction 1 it returns the measured rate exactly.
    """
    z_full = stats.norm.ppf(np.clip(full_rate, 1e-6, 1 - 1e-6))
    halvings = -np.log2(np.clip(fraction, 1e-3, 1.0))
    return stats.norm.cdf(z_full - slope * halvings)


def harm_draws(a: ag.Agent, h: ag.Harm, course: Course, rng: np.random.Generator,
               n: int) -> np.ndarray:
    """Draws of the chance that this element causes this kind of event in this organ, whole course."""
    if (a.key, h.organ) in CLASS_ASSUMPTIONS:
        base = rng.beta(CLASS_ANCHOR_K + 0.5, CLASS_ANCHOR_N - CLASS_ANCHOR_K + 0.5, n)
    else:
        fig = ev.figure(h.figure)
        base = fig.draw(rng, n)
    if h.chronic:
        # a counted rate over dog-days becomes a hazard, then a whole-course probability
        fig = ev.figure(h.figure)
        hazard = rng.gamma((fig.k or 0) + 1, 1.0 / h.dog_days, n)
        base = 1.0 - np.exp(-hazard * COURSE_DAYS[a.key])
    frac = course.dose(a.key)
    if a.key in DOSE_SCALABLE and frac < 1.0:
        slope = rng.uniform(*SLOPE_PER_HALVING, n)
        base = _probit_reduced(base, np.full(n, frac), slope)
    return np.clip(base, 0.0, 1.0)


# How long each element is given for, in days. Used only for the rates that are per dog-day.
COURSE_DAYS = {
    "metronomic_oral_chemotherapy": 365.0,
    "anthracycline": 105.0,
    "checkpoint_antibody": 168.0,
    "macrophage_activator": 56.0,
    "tumour_vessel_vaccine": 365.0,
    "killer_cell_transfer": 42.0,
    "planned_wide_excision": 1.0,
    "compartmental_excision": 1.0,
    "root_resection_with_laminectomy": 1.0,
    "heat_with_radiation": 28.0,
    "marginal_excision": 1.0,
    "scar_reexcision": 1.0,
    "limb_removal": 1.0,
    "intra_operative_bed_reading": 1.0,
    "definitive_radiation": 28.0,
    "hypofractionated_radiation": 28.0,
    "electrochemotherapy": 14.0,
    "platinum_beads": 56.0,
    "light_heat_and_local_drug": 84.0,
}


def whole_course_load(course: Course, rng: np.random.Generator, n: int,
                      serious_only: bool = True) -> dict[str, np.ndarray]:
    """The chance of a serious event per organ over the entire course, as draws.

    `serious_only` is the budget's own definition: a mild, transient event is recorded on the
    element and reported, but one dog in three with transient local inflammation is not what the
    limit is about. Passing False charges everything, which is what the mild-event report uses.
    """
    loads = {organ: np.zeros(n) for organ in ag.ORGANS}
    for key in course.elements:
        a = ag.agent(key)
        for h in a.harms:
            if h.organ == ag.EYE_IN_FIELD and not course.head_or_neck_field:
                continue
            if serious_only and not h.serious:
                continue
            if h.organ not in loads:
                raise OrganNotBudgeted(f"{key} charges {h.organ!r}, which has no budget line")
            p = harm_draws(a, h, course, rng, n)
            loads[h.organ] = 1.0 - (1.0 - loads[h.organ]) * (1.0 - p)
    return loads


def passes(course: Course, rng: np.random.Generator, n: int = 20000) -> dict[str, object]:
    """Does the programme stay inside the budget on every organ, at the central estimate?"""
    loads = whole_course_load(course, rng, n)
    central = {organ: float(np.median(v)) for organ, v in loads.items() if float(np.median(v)) > 0}
    worst = max(central.items(), key=lambda kv: kv[1]) if central else ("none", 0.0)
    return {
        "per_organ": central,
        "worst_organ": worst[0],
        "worst_load": worst[1],
        "passes": worst[1] <= BUDGET,
        "share_of_the_space_inside_the_budget": float(np.mean(
            np.all(np.stack([v for v in loads.values()]) <= BUDGET, axis=0))),
    }


# ---------------------------------------------------------------------------------------------
# The death ledger. Separate from the budget on purpose: a reduced dose cannot undo a death.
# ---------------------------------------------------------------------------------------------
TREATMENT_DEATHS = {
    "checkpoint_antibody": ("checkpoint_fatal_event",
                            "one grade 5 pneumonitis in 30 dogs given an anti-PD-1 antibody"),
}


def treatment_mortality(course: Course, rng: np.random.Generator, n: int) -> np.ndarray:
    """Probability the treatment itself kills the dog, per episode and per agent, own denominators.

    Anaesthesia is charged per episode, so a 21-fraction radiation course is charged 21 times, and
    an element given without anaesthesia is charged nothing for it.
    """
    alive = np.ones(n)
    episodes = ag.anaesthetic_episodes(course.elements)
    per_episode = ev.figure(ag.PER_EPISODE_MORTALITY)
    rate = rng.uniform(per_episode.lo, per_episode.hi, n)
    alive *= (1.0 - rate) ** episodes
    for key in course.elements:
        if key in TREATMENT_DEATHS:
            fig = ev.figure(TREATMENT_DEATHS[key][0])
            alive *= 1.0 - fig.draw(rng, n)
    return 1.0 - alive


WHY_MORTALITY_DOES_NOT_VARY_BY_STATE = (
    "It is decomposed, not averaged: an anaesthetic risk charged once per episode with its own "
    "denominator, times each agent's own fatal-event figure. It comes out the same in all twelve "
    "states because the two things that would move it do not move. The episode count is the same "
    "in every state, since the operation that changes with the state is one operation either way, "
    "and the only agent carrying a fatal event of its own is given in every state. Two conditionings "
    "are therefore absent for reasons, not by omission. Conditioning on how sick the dog is would "
    "contradict this line's own stated assumption of an otherwise-healthy neutered dog, which is "
    "what makes a stage-conditioned figure out of scope here rather than missing. Conditioning on "
    "WHICH operation is performed cannot be done from the evidence: not one of the canine series "
    "behind these operations reports an operative death, 0 of 3, 0 of 16 and 0 of 30, so there is "
    "nothing to charge beyond the per-episode figure and those denominators cannot resolve a rate "
    "below a few per cent whatever the operation does. Both are stated so that a flat figure is "
    "read as a finding about the evidence rather than as a cohort average standing in for a dog."
)


def charges_are_declared() -> dict[str, object]:
    """Three assertions about how each harm is charged, in place of reading the table and judging.

    1. A harm compounds over the course if and only if its figure is counted over DOG-DAYS. A rate
       per dog-day becomes a probability by compounding; a figure already stated for the whole course
       would be raised to the power of its own cycles, which is how a 3.9 per cent rate becomes 22.
    2. A harm may not name an EFFECT figure. Three slots named one, including an efficacy endpoint,
       and were inert only because a class assumption overrode the name at draw time.
    3. No agent with a measured rate of its own may be charged a class assumption, and every pair
       that IS a class assumption must name the anchor rather than an unrelated figure.
    """
    from . import closure as _cl
    effect_figures = {a.effect for a in ag.AGENTS.values() if a.effect}
    compounding, named_an_effect, class_charged = [], [], []
    for key, agent in ag.AGENTS.items():
        for harm in agent.harms:
            if harm.chronic != (harm.dog_days > 0.0):
                raise ValueError(
                    f"{key}/{harm.figure}: compounding is {harm.chronic} but the exposure behind it "
                    f"is {harm.dog_days} dog-days; a harm compounds if and only if its figure is "
                    "counted over dog-days")
            if harm.chronic:
                compounding.append(f"{key}/{harm.figure}")
            if harm.figure in effect_figures:
                named_an_effect.append(f"{key}/{harm.figure}")
            if (key, harm.organ) in CLASS_ASSUMPTIONS:
                fig = ev.figure(harm.figure)
                if fig.grade != ev.CLASS:
                    raise ValueError(
                        f"{key}/{harm.organ} is a declared class assumption but its harm names "
                        f"{harm.figure}, graded {fig.grade!r}; it must name the anchor")
                class_charged.append(f"{key}/{harm.organ}")
    if named_an_effect:
        raise ValueError(f"these harms name an effect figure: {named_an_effect}")
    measured_of_its_own = sorted(
        key for key, agent in ag.AGENTS.items()
        if any((key, h.organ) not in CLASS_ASSUMPTIONS and ev.figure(h.figure).grade == ev.MEASURED
               for h in agent.harms))
    overlap = [k for k in measured_of_its_own if any(k == a for a, _ in CLASS_ASSUMPTIONS)]
    return {
        "compounded_over_dog_days": compounding,
        "charged_at_the_class_anchor": class_charged,
        "agents_with_a_measured_harm_of_their_own": measured_of_its_own,
        "agents_charged_a_class_figure_over_their_own_measurement": overlap,
        "reading": ("the overlap list names an agent that has a measured harm AND a class assumption "
                    "on some organ. That is legitimate only when the two are different organs, which "
                    "is why the list is reported rather than raised on: the anthracycline has a "
                    "measured heart-failure rate of its own and a class anchor on the marrow, where "
                    "it has none"),
    }


def windows_are_declared() -> dict[str, float]:
    """Every element's own treatment window. An effect may not outlast the agent that causes it."""
    missing = [k for k in ag.AGENT_ORDER if k not in COURSE_DAYS]
    if missing:
        raise ValueError(f"these elements are charged over no declared window: {missing}")
    return dict(COURSE_DAYS)


def ledger(course: Course, rng: np.random.Generator, n: int = 20000) -> dict[str, object]:
    """Everything the gate decides, in one record."""
    gate = passes(course, rng, n)
    death = treatment_mortality(course, rng, n)
    return {
        **gate,
        "anaesthetic_episodes": ag.anaesthetic_episodes(course.elements),
        "treatment_mortality_central": float(np.median(death)),
        "treatment_mortality_90": float(np.quantile(death, 0.9)),
        "class_assumptions_used": sorted(
            f"{k[0]} / {k[1]}" for k in CLASS_ASSUMPTIONS if k[0] in course.elements),
    }
