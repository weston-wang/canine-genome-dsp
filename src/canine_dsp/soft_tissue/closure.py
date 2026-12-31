"""Whether each escape route is closed at each site, computed rather than stored.

The quantity is the probability that a compartment still holds live tumour once the programme has
finished. It is NOT a kill rate against a growth rate, which is what the other lines compute; the
two are answers to different questions and must not be compared.

How a cell is decided:

1. Take the programme's failure probability in this state.
2. Delete every element whose dependency this route DEFEATS. That is the worst case for the route,
   and it is what stops an element closing a route that would disable it.
3. Recompute. The cell is CLOSED when the failure probability is at or below the threshold, PARTIAL
   when something undefeated still acts but the probability stays above it, OPEN when nothing acts.

Effects compose on the cumulative-incidence scale, not by multiplying probabilities: a ratio `r`
takes failure `F` to `1 - (1 - F) ** r`. Multiplying probabilities would overstate every benefit
where the baseline is high, and the hardest state here has a baseline of about nine in ten.

Where two or more elements act, only the strongest is given its full ratio and the rest are raised
to the power THETA, a single additivity parameter swept from 0 (no gain beyond the best one) to 1
(each acts independently of the others). One parameter, not a matrix: the interaction coefficients
for sixteen elements would be 120 numbers and not one of them is measured.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from . import agents as ag
from . import evidence as ev
from . import routes as rt
from .routes import Route
from .scope import GRADE_STRATA, INTACT, SCAR
from .sites import (ABSENT_IN_PATIENT, DISTANT, NOT_SHOWN, OUT_OF_SCOPE, REGIONAL, SITE_OCCUPANCY,
                    SITE_ORDER, Site)

# Margin states of the primary site, which decide which measured endpoint the programme starts from.
ROOM_FOR_A_MARGIN = "a wide margin is anatomically available"
NO_ROOM = "no room for a wide margin without removing the limb"
MARGIN_STATES = (ROOM_FOR_A_MARGIN, NO_ROOM)

# Marks. Each row carries exactly one, and the enumeration test checks they cover every row once.
CLOSED = "CLOSED"
PARTIAL = "PARTIALLY CLOSED"
OPEN = "OPEN"
NOT_OCCUPIED = "NOT SHOWN OCCUPIED"
NOT_APPLICABLE = "NOT APPLICABLE"
OUT_OF_SCOPE_MARK = "OUT OF SCOPE"
MARKS = (CLOSED, PARTIAL, OPEN, NOT_OCCUPIED, NOT_APPLICABLE, OUT_OF_SCOPE_MARK)

# The closure threshold, tied to the measured closed case rather than chosen.
THRESHOLD_ANCHOR = "residual_planned_wide_or_complete"
THRESHOLD = 0.038
THRESHOLD_WHY = (
    "the measured closed case is 0 of 49 dogs after an operation that took a margin on purpose "
    "(0/30 complete, 0/19 planned wide). Its Jeffreys posterior puts 95% of the mass below 0.038, "
    "so 0.038 is the tightest figure the evidence can call closed. Anything stricter would call the "
    "measured closed case open")
THRESHOLD_SENSITIVITY = (0.02, 0.05, 0.10)
HOW_LONG_THE_CLOSED_CASE_WAS_WATCHED = (
    "CORRECTED on 2026-12-31, against the programme, after the curve was computed instead of argued "
    "about. The threshold rests on 0 of 49 dogs, and the half that records its follow-up records 24 "
    "months (0 of 19, 30 mm of lateral margin and one fascial plane). The first version of this note "
    "argued that 24 months covers most of the hazard because local failure in this disease is early, "
    "citing the 55 of 55 contemporary control dogs who recurred at a median of 211 days. THAT "
    "ARGUMENT WAS WRONG IN THE SAME WAY TWO OTHER THINGS WERE WRONG TONIGHT: the 211-day median "
    "belongs to the UNTREATED arm, and reading it against a treated programme's follow-up window "
    "compares a quantity from one arm with a window from another. Under the recommended programme "
    "the model's own median time to local failure is 778 days, because pushing failure later is "
    "most of what the treatment does, and survival.when_failure_shows() puts 47.8 per cent of the "
    "eventual local failure as having appeared by 730 days and 80.3 per cent by 1825. So the honest "
    "statement is the uncomfortable one: a zero at 24 months in a TREATED cohort is consistent with "
    "about half the eventual failures being still to come, and the closed case is weaker evidence "
    "than the count 0 of 49 makes it look. What the 211 days does establish is that failure is early "
    "WITHOUT treatment, which is a fact about the comparator and not about the programme. The "
    "failure mode this caveat usually describes, a remission read off an image standing in for "
    "clearance, is a different thing and is absent here: calibration_audit confirms no element takes "
    "its depth from a response rate, and readout_audit classifies all of them."
)


THETA_RANGE = (0.0, 1.0)
THETA_COEFFICIENTS = 1
def _pairwise_coefficients() -> int:
    """How many interaction coefficients a pairwise model would need, counted from the catalogue.

    Written as a function rather than typed as a number: the count has to move when an element is
    added, and a sentence carrying a stale figure is the defect this project keeps finding.
    """
    k = len(ag.AGENT_ORDER)
    return k * (k - 1) // 2


THETA_WHY = (
    f"one parameter. The {len(ag.AGENT_ORDER)} elements in this catalogue would need "
    f"{_pairwise_coefficients()} pairwise interaction coefficients and not one of them is measured "
    "in this disease, so the whole question of how elements add is carried as a single exponent and "
    "swept end to end")


class UnknownState(ValueError):
    """A state outside the declared strata."""


@dataclass(frozen=True)
class State:
    grade: str                      # I, II or III
    presentation: str               # INTACT or SCAR
    margin: str                     # ROOM_FOR_A_MARGIN or NO_ROOM

    def __post_init__(self) -> None:
        if self.grade not in GRADE_STRATA:
            raise UnknownState(f"grade {self.grade!r}")
        if self.presentation not in (INTACT, SCAR):
            raise UnknownState(f"presentation {self.presentation!r}")
        if self.margin not in MARGIN_STATES:
            raise UnknownState(f"margin state {self.margin!r}")

    def label(self) -> str:
        room = "room for a margin" if self.margin == ROOM_FOR_A_MARGIN else "no room for a margin"
        where = "mass in place" if self.presentation == INTACT else "scar after an earlier operation"
        return f"grade {self.grade}, {where}, {room}"


ALL_STATES: tuple[State, ...] = tuple(
    State(g, p, m) for g in GRADE_STRATA for p in (INTACT, SCAR) for m in MARGIN_STATES)


@dataclass(frozen=True)
class Programme:
    key: str
    name: str
    elements: tuple[str, ...]
    doses: dict[str, float] = field(default_factory=dict)
    conditioned_on_grade: bool = False
    conditional_elements: tuple[str, ...] = ()   # added only when the grade is read as high
    note: str = ""

    def for_state(self, state: State) -> tuple[str, ...]:
        """The elements actually given in this state."""
        els = list(self.elements)
        if "limb_removal" in els and state.margin == ROOM_FOR_A_MARGIN:
            els.remove("limb_removal")          # never taken when a margin is available
        if state.presentation == SCAR:
            if "planned_wide_excision" in els:
                els[els.index("planned_wide_excision")] = "scar_reexcision"
            if "marginal_excision" in els:
                els[els.index("marginal_excision")] = "scar_reexcision"
        if "compartmental_excision" in els:
            if state.margin == ROOM_FOR_A_MARGIN or state.grade == "III" or state.presentation == SCAR:
                els.remove("compartmental_excision")   # see GRADE_CAP_ON_THE_BARRIER
            else:
                for operation in ("planned_wide_excision", "marginal_excision", "scar_reexcision"):
                    if operation in els:
                        els.remove(operation)          # ONE operation, not two: it is the margin
        if self.conditioned_on_grade and state.grade in ("II", "III"):
            els.extend(e for e in self.conditional_elements if e not in els)
        return tuple(dict.fromkeys(els))


# ---------------------------------------------------------------------------------------------
# The measured starting point: the share of dogs whose local compartment still held live tumour.
# ---------------------------------------------------------------------------------------------
def base_local_failure(state: State, elements: tuple[str, ...], rng: np.random.Generator,
                       n: int, long_follow_up: bool = False) -> tuple[np.ndarray, str]:
    """Draws of the failure probability of the OPERATION in this state, and which figure it is."""
    took_a_margin = any(k in elements for k in
                        ("planned_wide_excision", "scar_reexcision", "limb_removal"))
    if "compartmental_excision" in elements:
        # for_state only leaves it in place where it applies, and it replaces the operation it
        # stands in for, so this branch IS the operation endpoint here
        fallback = ev.figure("residual_cut_through_alone_long_follow_up" if long_follow_up
                             else "residual_cut_through_alone").draw(rng, n)
        return (_compartment_instead_of_a_width(fallback, state, rng, n),
                "a mixture: the eligible share on the compartmental endpoint, the rest cutting through")
    if "root_resection_with_laminectomy" in elements:
        # the only element that removes tissue at the nerve root, and its endpoint is measured
        # across every margin status, so it stands wherever it is the operation being done
        fig = ev.figure("residual_after_root_resection")
    elif "limb_removal" in elements:
        fig = ev.figure("residual_planned_wide_or_complete")
    elif state.presentation == SCAR and took_a_margin:
        fig = ev.figure("residual_after_scar_reexcision_programme")
    elif state.margin == NO_ROOM and took_a_margin:
        # a margin was intended but the anatomy does not allow it: the measured cut-through case
        fig = ev.figure("residual_cut_through_alone_long_follow_up" if long_follow_up
                        else "residual_cut_through_alone")
    elif took_a_margin:
        fig = ev.figure("residual_planned_wide_or_complete")
    elif "marginal_excision" in elements and state.margin == NO_ROOM:
        # A marginal excision where no width was available IS the cut-through case, and that is
        # measured: 15 of 22 in the controlled comparison's surgery-alone arm, against 14 of 41 for
        # first-opinion marginal excisions in general. Reading the general figure here understated
        # the state by two-fold. Found by asking whether the model reproduces each measured endpoint
        # for the operation actually performed; every other anchor reproduced to within noise.
        fig = ev.figure("residual_cut_through_alone_long_follow_up" if long_follow_up
                        else "residual_cut_through_alone")
    elif "marginal_excision" in elements:
        fig = ev.figure(f"recurrence_marginal_grade{GRADE_STRATA.index(state.grade) + 1}")
    else:
        # No measured operation endpoint applies here. That is not the same as certainty: when a
        # route deletes the operation, what is left is microscopic disease at the rate it runs at
        # when nobody cuts it out, and that rate is MEASURED - 15 of 22 dogs in the one controlled
        # canine comparison. Reading it as 1.0 was asserting that an untreated microscopic deposit
        # always becomes a recurrence, which no series shows. The mass being still there is a
        # different case and it is the one the marginal arm covers.
        fig = ev.figure("residual_cut_through_alone_long_follow_up" if long_follow_up
                        else "residual_cut_through_alone")
        return fig.draw(rng, n), fig.name + " (no operation endpoint applies at this site)"
    return fig.draw(rng, n), fig.name


# ---------------------------------------------------------------------------------------------
# Ratios. Each is derived from measured arms; none is asserted.
# ---------------------------------------------------------------------------------------------
def _ratio_from_two_arms(treated: str, control: str, rng: np.random.Generator,
                         n: int) -> np.ndarray:
    """A ratio on the cumulative-incidence scale, from two measured arms, as ln(1-F) ratio."""
    t = np.clip(ev.figure(treated).draw(rng, n), 1e-4, 1 - 1e-4)
    c = np.clip(ev.figure(control).draw(rng, n), 1e-4, 1 - 1e-4)
    return np.clip(np.log1p(-t) / np.log1p(-c), 0.0, 3.0)


# An uncontrolled adjuvant series reports only its own endpoint, so the ratio it implies depends on
# which baseline its dogs came from. Both ends of that are measured, and the ratio is carried as a
# prior between them rather than as a single number picked from the more flattering end.
UNCONTROLLED_BASELINES = ("residual_cut_through_alone",        # entry stated as incomplete margins
                          "marginal_excision_mix")             # the first-opinion marginal mix
UNCONTROLLED_BASELINE_WHY = (
    "a series that reports 'after an incomplete excision, X% recurred' is a ratio only once you say "
    "what those dogs would have done untreated. The dogs are described as incompletely excised, "
    "which is the cut-through case (15 of 22 in the one controlled comparison), but they are also "
    "referral dogs and some may have had margins no worse than the first-opinion marginal mix "
    "(20 of 86). Both ends are measured, so the ratio spans them")


def _marginal_mix(rng: np.random.Generator, n: int) -> np.ndarray:
    """The first-opinion marginal case over its own grade mix: 20 of 86 dogs."""
    return rng.beta(20 + 0.5, 86 - 20 + 0.5, n)


def _ratio_from_an_endpoint(endpoint: str, rng: np.random.Generator, n: int) -> np.ndarray:
    """The ratio an uncontrolled endpoint implies, spanning both measured baselines."""
    f = np.clip(ev.figure(endpoint).draw(rng, n), 1e-4, 1 - 1e-4)
    hard = np.clip(ev.figure("residual_cut_through_alone").draw(rng, n), 1e-4, 1 - 1e-4)
    soft = np.clip(_marginal_mix(rng, n), 1e-4, 1 - 1e-4)
    lo = np.log1p(-f) / np.log1p(-hard)          # the flattering end
    hi = np.log1p(-f) / np.log1p(-soft)          # the unflattering end
    u = rng.uniform(0.0, 1.0, n)
    return np.clip(lo + u * (hi - lo), 0.0, 3.0)


def local_ratios(elements: tuple[str, ...], grade: str, rng: np.random.Generator,
                 n: int) -> dict[str, np.ndarray]:
    """What each element multiplies the local failure exponent by. 1.0 means it does nothing."""
    out: dict[str, np.ndarray] = {}
    if "electrochemotherapy" in elements:
        # the one controlled canine comparison: both arms measured in the same cohort
        out["electrochemotherapy"] = _ratio_from_two_arms(
            "residual_cut_through_plus_electrochemotherapy", "residual_cut_through_alone", rng, n)
    for key, endpoint in (("definitive_radiation", "residual_after_operation_and_definitive_radiation"),
                          ("hypofractionated_radiation", "residual_after_operation_and_definitive_radiation"),
                          ("platinum_beads", "residual_after_platinum_beads"),
                          ("light_heat_and_local_drug", "residual_after_light_heat_and_local_drug")):
        if key in elements:
            name = ("residual_after_radiation_grade3"
                    if grade == "III" and key.endswith("radiation") else endpoint)
            drawn = _ratio_from_an_endpoint(name, rng, n)
            if key in FLOORED_BECAUSE_ONE_SMALL_ARM:
                # A ten-dog arm must not clear a compartment by itself at the tail of its own
                # Beta. Without this floor this element drew 0.0284, which alone takes the
                # no-treatment base of 0.679 to 0.032, below the 0.038 threshold.
                drawn = np.maximum(drawn, RATIO_FLOOR)
            out[key] = drawn
    if "metronomic_oral_chemotherapy" in elements:
        # The measured quantity is a TIME ratio, 1.943: recurrence came later, against 55 matched
        # controls every one of whom recurred. A time ratio is not a failure ratio, and converting
        # one to the other needs an assumption about the hazard's shape. The ceiling, 1/1.943, is
        # what a proportional hazard would give; the floor is half that benefit, which is the
        # conservative end because a drug that only DELAYS failure buys less than the time ratio
        # suggests over a long horizon. The span is declared rather than tuned: the top is the
        # measurement, the bottom is the direction the uncertainty points.
        tr = ev.figure("time_ratio_metronomic_on_local_failure").central()
        ceiling = 1.0 / tr
        out["metronomic_oral_chemotherapy"] = rng.uniform(ceiling, 1.0 - (1.0 - ceiling) * 0.5, n)
    if "checkpoint_antibody" in elements:
        fig = ev.figure("checkpoint_disease_free_hazard_ratio_human")
        # transferred from people with its direction stated: no stronger in the dog
        # The span already runs from the measured human ratio to no effect at all, which is the
        # stated direction. The lognormal factor widens it symmetrically in log space for the
        # species transfer itself; it is declared here because an undeclared jitter is an input,
        # and its 0.2 floor cuts benefit rather than granting it.
        out["checkpoint_antibody"] = np.clip(
            rng.uniform(fig.value, 1.0, n) * np.exp(rng.normal(0.0, TRANSFERRED_RATIO_JITTER, n)),
            RATIO_FLOOR, 1.0)
    return out


# The anthracycline's effect on blood-borne spread in this group: a PRIOR, centred on no effect.
# Ends: the two canine nulls exclude nothing inside this range (power 12 per cent at 0.5 and 8 per
# cent at 1.4), so the range is not drawn from them; it is bounded instead by what would have shown
# elsewhere. A true halving of metastasis by an anthracycline in this family would not have been
# missed by the much larger human literature on these tumours, and a true increase has no
# mechanism, so the band stops at half and at one and a half. Centred on 1.0, swept uniformly,
# graded PRIOR.
ANTHRACYCLINE_PRIOR = (0.5, 1.5)

# The width put on a ratio transferred from people. A tenth on the log scale, so the 95 per cent
# band is about 0.82 to 1.22 of the transferred value. Named rather than typed: it is a chosen
# width, not a measurement, and the choice is that a cross-species transfer of a RATIO carries less
# uncertainty than a transfer of a rate, because the two arms share the species.
TRANSFERRED_RATIO_JITTER = 0.10

# The floor under an INFERRED element ratio: no such element may take the failure exponent below a
# fifth of what it was. Chosen, and in the conservative direction, because the alternative is a draw
# in which one agent alone clears the compartment on a number nobody measured.
RATIO_FLOOR = 0.2

# WHICH RATIOS CARRY THE FLOOR AND WHICH DO NOT, declared because the distinction is the point. A
# ratio computed from TWO MEASURED ARMS of one controlled comparison is a measurement, and flooring
# it would overrule the data; a ratio inferred from a single arm, transferred from people, or
# converted from a time is not, and it is floored. The test that matters is not the floor itself but
# that NO element, floored or not, can close a compartment alone at its most extreme draw.
FLOORED_BECAUSE_ONE_SMALL_ARM = {
    "light_heat_and_local_drug": (
        "its endpoint is 3 of 10 dogs, a single arm, and the low tail of a Beta on that denominator "
        "produced a ratio of 0.0284 which ALONE closes the compartment, 0.679 taken to 0.032 against "
        "a threshold of 0.038. A ten-dog series does not get to clear a compartment on its own at "
        "the tail of its own uncertainty, so this one is floored"),
}

UNFLOORED_BECAUSE_MEASURED_IN_TWO_ARMS = {
    "macrophage_activator": (
        "two arms of one randomised comparison, 8 of 11 against 13 of 14, so its low draws are the "
        "difference the trial measured"),
    "definitive_radiation": (
        "90 of 429 dogs against the two measured comparator arms this line divides every adjuvant "
        "endpoint by; the denominator is the largest in the catalogue"),
    "hypofractionated_radiation": ("the same endpoint as the full course, same denominator"),
    "platinum_beads": (
        "15 of 51 against the same comparator arms; a real denominator rather than a single handful"),
    "electrochemotherapy": (
        "the only controlled canine comparison of an adjuvant in this group, 7 of 21 against 15 of "
        "22 with the operation alone, both arms in the same cohort with cut-through margins. Its "
        "ratio is computed from those two arms, so its low draws are what the trial measured"),
}

# What share of dogs with the comparator tumour are free of metastasis without the killer cells.
# The paper's own comparator is "roughly nine in ten" developing metastasis, i.e. about a tenth
# free; the range spans a twentieth to a fifth because the comparator is a historical statement in
# the discussion rather than a counted arm. THIS IS LOAD-BEARING: the killer cells carry most of
# the spread result, and this is the denominator their calibration divides by.
KILLER_CELL_BASELINE_FREE_SHARE = (0.05, 0.20)

def distant_ratios(elements: tuple[str, ...], grade: str, rng: np.random.Generator,
                   n: int) -> dict[str, np.ndarray]:
    """What each element multiplies the spread exponent by."""
    out: dict[str, np.ndarray] = {}
    if "anthracycline" in elements:
        # A SWEEP OVER PART OF A RANGE IS A CLAIM. This was rng.uniform(0.95, 1.05) with the comment
        # "measured: no gain in this group" and no figure behind it, which asserts the effect is
        # known to within five per cent. It is not. The evidence is two NULL results, 21 against 18
        # dogs (Selting 2005) and 16 against 25 (Crownshaw 2020), and a null in those denominators
        # excludes almost nothing: simulated against the observed 10-of-41 metastasis rate, a true
        # halving of metastasis would have reached p<0.05 in 12 per cent of such trials and a true
        # 40 per cent increase in 8 per cent. So the ratio is a PRIOR, not a measurement, and the
        # honest statement is that the anthracycline's effect on spread is UNMEASURED in this group
        # rather than measured at one. The range is declared in ANTHRACYCLINE_PRIOR.
        out["anthracycline"] = rng.uniform(*ANTHRACYCLINE_PRIOR, n)
    if "checkpoint_antibody" in elements:
        # A DISEASE-FREE survival ratio counts local and distant failures alike, so only the distant
        # share of those failures belongs in this compartment. See WHERE_THE_DEPTH_WAS_READ.
        fig = ev.figure("checkpoint_disease_free_hazard_ratio_human")
        raw = np.clip(rng.uniform(fig.value, 1.0, n), 0.2, 1.0)
        share = distant_share_of_failures(grade, rng, n)
        out["checkpoint_antibody"] = 1.0 - share * (1.0 - raw)
    if "macrophage_activator" in elements:
        out["macrophage_activator"] = _ratio_from_two_arms(
            "macrophage_activator_metastasis_treated", "macrophage_activator_metastasis_control",
            rng, n)
    if "tumour_vessel_vaccine" in elements:
        # derived from one-year survival 44% against 14% in the only canine trial of the modality
        out["tumour_vessel_vaccine"] = np.clip(
            np.log(rng.beta(10 + 0.5, 13 + 0.5, n)) / np.log(rng.beta(2 + 0.5, 12 + 0.5, n)),
            0.2, 1.3)
    if "killer_cell_transfer" in elements:
        # single arm: 5 of 10 free of metastasis where about one in ten is, outcome-calibrated
        out["killer_cell_transfer"] = np.clip(
            np.log(rng.beta(5 + 0.5, 5 + 0.5, n))
            / np.log(rng.uniform(*KILLER_CELL_BASELINE_FREE_SHARE, n)),
            RATIO_FLOOR, 1.3)
    if "metronomic_oral_chemotherapy" in elements:
        # NO EFFECT ON SPREAD. This read rng.uniform(0.75, 1.0) until 2026-12-31: a bare literal
        # granting up to a quarter less spread, with no source behind it, which survived because it
        # only ever helped the programme. Neither canine source measures a spread endpoint for this
        # drug: one measures time to LOCAL recurrence against matched controls, the other measures
        # vessel density and regulatory T cells at 28 days. Those are mechanisms, not an effect
        # size on spread, so the element is carried at no effect here and keeps its measured local
        # effect. If a spread endpoint is ever published the figure replaces this line.
        out["metronomic_oral_chemotherapy"] = np.ones(n)
    return out


# Where each agent's depth of kill was MEASURED, against where it is CREDITED. A blanket discount on
# distant credit is the wrong test: where a kill is calibrated at the WHOLE DOG against an arm whose
# failure mode IS distant disease, the discount is already inside the calibration, and applying it
# again charges it twice. So the question is resolved one agent at a time.
WHOLE_DOG, DISTANT_SITE, BOTH_COMPARTMENTS = "whole dog", "distant site", "both compartments"
WHERE_THE_DEPTH_WAS_READ = {
    "tumour_vessel_vaccine": (WHOLE_DOG,
        "one-year survival, 44 per cent against 14. In this group a dog dies of spread, so the "
        "readout is already an answer about the distant compartment; no cross-site step is taken and "
        "no discount is owed"),
    "killer_cell_transfer": (DISTANT_SITE,
        "5 of 10 free of METASTASIS against about one in ten. Measured at the site it is credited "
        "at, so there is no transfer here either; what is open about it is the single arm, not the "
        "site"),
    "macrophage_activator": (DISTANT_SITE,
        "a metastasis endpoint in both arms of the same randomised comparison"),
    "anthracycline": (DISTANT_SITE, "measured at no gain against spread, twice, in this group"),
    "metronomic_oral_chemotherapy": (BOTH_COMPARTMENTS,
        "a time ratio to LOCAL recurrence, which is why it carries no effect on spread at all"),
    "checkpoint_antibody": (BOTH_COMPARTMENTS,
        "a DISEASE-FREE survival hazard ratio, which counts a local recurrence and a distant deposit "
        "alike. Crediting the whole of it against spread gives the distant compartment a benefit part "
        "of which was earned locally. It is discounted by the measured LOCAL share of first failures "
        "at that grade, which is the one mismatch this resolution found, and it runs against the "
        "programme"),
}


def distant_share_of_failures(grade: str, rng: np.random.Generator, n: int) -> np.ndarray:
    """Of the failures a disease-free endpoint counts, the share that are distant. Two measured figures."""
    i = GRADE_STRATA.index(grade) + 1
    local = ev.figure(f"recurrence_marginal_grade{i}").draw(rng, n)
    distant = ev.figure(f"spread_ever_grade{i}").draw(rng, n)
    return np.clip(distant / np.clip(local + distant, 1e-6, None), 0.0, 1.0)


def site_resolution() -> dict[str, object]:
    """Every element with an effect against spread, and whether its depth was read where it is credited."""
    credited = tuple(k for k in ag.AGENT_ORDER
                     if ag.DISTANT_COMPARTMENT in ag.AGENTS[k].compartments)
    missing = [k for k in credited if k not in WHERE_THE_DEPTH_WAS_READ]
    if missing:
        raise ValueError(f"these elements are credited at a distant site with no site named: {missing}")
    return {
        "credited_against_spread": list(credited),
        "where_the_depth_was_read": {k: WHERE_THE_DEPTH_WAS_READ[k][0] for k in credited},
        "why": {k: WHERE_THE_DEPTH_WAS_READ[k][1] for k in credited},
        "discounted_for_a_site_mismatch": [k for k in credited
                                           if WHERE_THE_DEPTH_WAS_READ[k][0] == BOTH_COMPARTMENTS
                                           and k in ("checkpoint_antibody",)],
        "reading": (
            "A blanket halving of distant credit was run first and is WITHDRAWN: for an agent "
            "calibrated at the whole dog against an arm that fails by spreading, the discount is "
            "already inside the calibration, so halving it charges the same discount twice. Resolved "
            "per agent, four of the five need no discount and one does"),
    }


def _compose(base: np.ndarray, ratios: dict[str, np.ndarray], theta: np.ndarray) -> np.ndarray:
    """Apply the ratios to a failure probability on the cumulative-incidence scale."""
    if not ratios:
        return base
    stack = np.stack(list(ratios.values()))
    best = stack.min(axis=0)
    others = np.prod(stack, axis=0) / np.maximum(best, 1e-9)
    exponent = best * np.power(np.maximum(others, 1e-9), theta)
    return 1.0 - np.power(np.clip(1.0 - base, 1e-9, 1.0), np.clip(exponent, 0.0, 5.0))


# A programme whose exact combination was MEASURED uses that measurement, not a composition of
# ratios. Rule: a measurement in the compartment at issue outranks any inference into it.
LOCAL_ANCHORS: dict[frozenset, tuple[str, str]] = {
    frozenset({"marginal_excision", "definitive_radiation"}): (
        "residual_after_operation_and_definitive_radiation",
        "429 dogs over six series: operation then radiation"),
    frozenset({"marginal_excision", "hypofractionated_radiation"}): (
        "residual_after_operation_and_definitive_radiation",
        "the few-large-fraction series are inside the same pool"),
    frozenset({"marginal_excision", "electrochemotherapy"}): (
        "residual_cut_through_plus_electrochemotherapy",
        "the treated arm of the one controlled canine comparison"),
    frozenset({"marginal_excision", "platinum_beads"}): (
        "residual_after_platinum_beads", "62 dogs, beads left in the wound"),
    frozenset({"marginal_excision", "light_heat_and_local_drug"}): (
        "residual_after_light_heat_and_local_drug",
        "10 dogs, light and heat and a drug into the bed after an insufficient margin"),
}
LOCAL_ACTING = tuple(k for k, a in ag.AGENTS.items() if ag.LOCAL_COMPARTMENT in a.compartments)


def _anchor_for(elements: tuple[str, ...], grade: str) -> tuple[str, str] | None:
    local = frozenset(e for e in elements if e in LOCAL_ACTING)
    hit = LOCAL_ANCHORS.get(local)
    if hit and grade == "III" and "radiation" in " ".join(local):
        return ("residual_after_radiation_grade3", hit[1] + ", grade III rows only")
    return hit


GRADE_CAP_ON_THE_BARRIER = (
    "Taking an intact fascia counts as a margin only at LOW and INTERMEDIATE grade. That cap is not "
    "a judgement: it is the finding of the margin system the element's own mechanism comes from, "
    "measured over 901 operations (Kawaguchi 2004), which accepts a barrier in place of width at low "
    "grade and requires more than 3 cm at high grade when nothing effective preceded the operation. "
    "Olimpo 2023 give the mechanism, perforating vessels crossing the fascia in high-grade and "
    "infiltrative tumours. So this element does NOTHING at grade III, which is exactly the state "
    "that does not close, and the search cannot be rescued by relaxing it."
)


def _compartment_instead_of_a_width(base: np.ndarray, state: State, rng: np.random.Generator,
                                    n: int) -> np.ndarray:
    """Move the eligible share of dogs onto the compartmental endpoint. See GRADE_CAP_ON_THE_BARRIER."""
    if state.grade == "III":
        return base
    if state.margin != NO_ROOM:
        # where a width IS available the planned wide excision already measures this case; taking the
        # compartment as well would credit one operation twice
        return base
    eligible = ev.figure("compartment_eligible_share").draw(rng, n)
    taken = ev.figure("residual_after_compartmental_resection").draw(rng, n)
    return eligible * np.minimum(taken, base) + (1.0 - eligible) * base


def local_failure(prog: Programme, state: State, rng: np.random.Generator, n: int,
                  theta: np.ndarray, drop: tuple[str, ...] = (),
                  long_follow_up: bool = False) -> np.ndarray:
    """Probability the local compartment still holds live tumour, with `drop` removed."""
    elements = tuple(e for e in prog.for_state(state) if e not in drop)
    anchored = _anchor_for(elements, state.grade)
    if anchored is not None and state.presentation == INTACT:
        return ev.figure(anchored[0]).draw(rng, n)
    base, _ = base_local_failure(state, elements, rng, n, long_follow_up)
    if "intra_operative_bed_reading" in elements:
        # It kills nothing: it moves the dog whose bed reads clear onto the measured clear endpoint,
        # and prompts more tissue in the dog whose bed does not. The clear endpoint is 0 of 10 dogs,
        # so its Jeffreys bound is about 4.5% however good it really is; where the operation's own
        # endpoint is already tighter than that bound, the operation's figure stands. A weaker
        # measurement does not get to make a stronger one worse.
        p_signal = ev.figure("bed_reading_finds_residual").draw(rng, n)
        f_clear = np.minimum(ev.figure("residual_after_a_clear_bed_reading").draw(rng, n), base)
        base = (1.0 - p_signal) * f_clear + p_signal * base
    return _compose(base, local_ratios(elements, state.grade, rng, n), theta)


def distant_failure(prog: Programme, state: State, rng: np.random.Generator, n: int,
                    theta: np.ndarray, drop: tuple[str, ...] = ()) -> np.ndarray:
    """Probability of spread, from the measured share by grade and the elements that act on it."""
    elements = tuple(e for e in prog.for_state(state) if e not in drop)
    grade_index = GRADE_STRATA.index(state.grade) + 1
    base = ev.figure(f"spread_ever_grade{grade_index}").draw(rng, n)
    ratios = distant_ratios(elements, state.grade, rng, n)
    if "macrophage_activator" in ratios and "anthracycline" not in elements:
        # its own randomised trials show the benefit only when it FOLLOWS the chemotherapy
        ratios.pop("macrophage_activator")
    return _compose(base, ratios, theta)


# ---------------------------------------------------------------------------------------------
# One cell.
# ---------------------------------------------------------------------------------------------
SITE_ONLY: dict[Site, tuple[str, ...]] = {
    Site.NERVE_ROOT_AND_CANAL: ("root_resection_with_laminectomy",),
}
SITE_ONLY_WHY = (
    "an operation at the nerve root is indicated for a tumour AT the nerve root and nowhere else. "
    "It joins the programme only on that row, and the toxicity it costs is reported in a ledger of "
    "its own rather than added to every dog's budget, because a dog whose tumour sits on the trunk "
    "never has it. Charging it to all of them would make the programme look unaffordable for a "
    "presentation it is not part of")


def elements_at(prog: "Programme", state: "State", site: Site) -> tuple[str, ...]:
    """The programme's elements as they stand at one site, site-only elements included."""
    extra = tuple(k for k in SITE_ONLY.get(site, ()) if k not in prog.for_state(state))
    return prog.for_state(state) + extra


def defeated_elements(route: Route, prog: Programme, state: State, site: Site) -> tuple[str, ...]:
    """Which elements this route removes, the worst case for the route."""
    rec = rt.ROUTES[route]
    out: list[str] = []
    here = elements_at(prog, state, site)
    for key in here:
        a = ag.agent(key)
        if ag.reaches(a, site) != ag.REACHES:
            out.append(key)
            continue
        if route.name in {r for r, _ in a.counters}:
            continue            # the element's own mechanism is to reverse this route
        if any(d in rec.defeats for d in a.depends_on):
            out.append(key)
    if route is Route.GEOGRAPHIC_MISS:
        # a volume that has to be aimed can miss ONE field; a second, differently aimed element is
        # not missed by the same error, so only the strongest field-limited element is removed
        field_limited = [k for k in here
                         if rt.FIELD_LIMITED in ag.agent(k).depends_on]
        out = [k for k in out if k not in field_limited]
        if field_limited:
            out.append(field_limited[0])
    if route is Route.GRADE_UNDERESTIMATED and prog.conditioned_on_grade:
        out.extend(e for e in prog.conditional_elements if e in prog.for_state(state))
    return tuple(dict.fromkeys(out))


def cell(route: Route, site: Site, prog: Programme, state: State, rng: np.random.Generator,
         n: int = 6000, threshold: float = THRESHOLD,
         theta: float | None = None) -> dict[str, object]:
    """The mark for one route at one site, under one programme in one state."""
    letter = rt.operates(route, site)
    occ = SITE_OCCUPANCY[site]
    if letter == rt.SITE_OUT_OF_SCOPE:
        return {"mark": OUT_OF_SCOPE_MARK, "why": "the presentation is a different disease"}
    if letter == rt.DOES_NOT:
        return {"mark": NOT_APPLICABLE, "why": "this mechanism does not operate at this site"}
    if occ.status == NOT_SHOWN:
        return {"mark": NOT_OCCUPIED, "why": occ.note or "searched; nothing found in this group"}
    if occ.status == ABSENT_IN_PATIENT:
        return {"mark": NOT_APPLICABLE, "why": "the compartment is absent in this patient"}

    th = np.full(n, 1.0 if theta is None else theta) if theta is not None else \
        np.random.default_rng(1).uniform(*THETA_RANGE, n)
    drop = defeated_elements(route, prog, state, site)
    here = elements_at(prog, state, site)
    if here != prog.for_state(state):
        prog = Programme(prog.name, prog.note, here,
                         conditional_elements=(), conditioned_on_grade=False)
    base_rec = rt.ROUTES[route]
    long_follow = route is Route.LATE_REGROWTH
    # The SITE decides which compartment the base comes from where the two disagree. A route whose
    # default base is the local compartment still describes a blood-borne deposit when it is being
    # scored at the lung or at an abdominal organ: late regrowth in the lung is regrowth of a
    # deposit that arrived through the blood, and charging it the local baseline read it as though
    # a primary tumour were sitting there untreated, which is why that row came out at 0.99.
    base = base_rec.base
    if occ.kind == DISTANT and base in (rt.BASE_LOCAL, rt.BASE_FROM_LOCAL):
        base = rt.BASE_DISTANT
    elif occ.kind == REGIONAL and base in (rt.BASE_LOCAL, rt.BASE_FROM_LOCAL):
        base = rt.BASE_NODE
    if base == rt.BASE_DISTANT:
        f = distant_failure(prog, state, rng, n, th, drop)
    elif base == rt.BASE_FROM_LOCAL:
        local = local_failure(prog, state, rng, n, th, drop, long_follow)
        f = local * ev.figure("spread_after_scar_reexcision").draw(rng, n)
    elif base == rt.BASE_NODE:
        f = ev.figure("mucinous_node_or_lung_spread").draw(rng, n) * 0.5 + \
            distant_failure(prog, state, rng, n, th, drop) * 0.5
    else:
        f = local_failure(prog, state, rng, n, th, drop, long_follow)
    central = float(np.median(f))
    acting = [k for k in prog.for_state(state) if k not in drop
              and ag.reaches(ag.agent(k), site) == ag.REACHES]
    if central <= threshold:
        mark = CLOSED
    elif acting:
        mark = PARTIAL
    else:
        mark = OPEN
    return {"mark": mark, "failure": central, "acting": acting, "removed": list(drop),
            "share_below_threshold": float(np.mean(f <= threshold))}


# ---------------------------------------------------------------------------------------------
# The programmes that are scored. Standard care is what practice does today and is the comparator;
# the rest are candidates. Every element in all of them exists today or is near-future.
# ---------------------------------------------------------------------------------------------
STANDARD_WITH_ROOM = Programme(
    "standard_room", "standard care where a margin is available: a planned wide excision",
    ("planned_wide_excision",),
    note="0 of 19 recurred at two years in the prospective series, and 0 of 30 after a complete "
         "excision in first-opinion practice. This is the comparator, not a candidate")
STANDARD_NO_ROOM = Programme(
    "standard_no_room", "standard care where there is no room: an operation and full-course radiation",
    ("marginal_excision", "definitive_radiation"),
    note="the measured referral standard; 90 of 429 dogs still progressed locally")

# Heat sits in the local stack because it is the only element that acts ON the poorly oxygenated
# fraction instead of needing the blood supply to reach it, which is the one mechanism the two
# oxygen routes describe; it is randomised in 122 dogs of this group and costs no extra anaesthetic.
LOCAL_STACK = ("planned_wide_excision", "intra_operative_bed_reading", "definitive_radiation",
               "heat_with_radiation", "electrochemotherapy", "metronomic_oral_chemotherapy")
SYSTEMIC_STACK = ("anthracycline", "macrophage_activator", "checkpoint_antibody",
                  "tumour_vessel_vaccine", "killer_cell_transfer")

UNIFORM = Programme(
    "uniform", "one programme for every dog, with the grade never read",
    LOCAL_STACK + ("checkpoint_antibody",),
    note="the programme a dog gets when nothing is conditioned on a grade that the biopsy reads "
         "correctly in only 59% of dogs")
CONDITIONED = Programme(
    "conditioned", "the same core, with the systemic block added when the excision grade is high",
    LOCAL_STACK, conditioned_on_grade=True,
    conditional_elements=SYSTEMIC_STACK,
    note="the grade comes from the tumour the operation removes anyway, so nothing is gated on a "
         "test being run; but a dog whose grade is misread gets the core alone, which is why the "
         "uniform programme is scored beside this one")
LIMB_REMOVAL_ARM = Programme(
    "limb_removal", "removal of the limb, with the same adjuvants",
    ("limb_removal",) + LOCAL_STACK[2:] + SYSTEMIC_STACK,
    note="scored in the states where there is no room for a margin, and judged by what it buys")
EVERYTHING = Programme(
    "everything", "every element in the catalogue at once",
    LOCAL_STACK + SYSTEMIC_STACK,
    note="not a candidate: the programme the toxicity gate has to reject")

PROGRAMMES: dict[str, Programme] = {p.key: p for p in
                                    (STANDARD_WITH_ROOM, STANDARD_NO_ROOM, UNIFORM, CONDITIONED,
                                     LIMB_REMOVAL_ARM, EVERYTHING)}


def standard_care_for(state: State) -> Programme:
    return STANDARD_WITH_ROOM if state.margin == ROOM_FOR_A_MARGIN else STANDARD_NO_ROOM


def row_marks(prog: Programme, state: State, rng: np.random.Generator, n: int = 4000,
              threshold: float = THRESHOLD) -> dict[Site, dict[str, object]]:
    """One mark per site row: the worst mark of the routes that operate there."""
    order = {CLOSED: 0, PARTIAL: 1, OPEN: 2}
    rows: dict[Site, dict[str, object]] = {}
    for site in SITE_ORDER:
        occ = SITE_OCCUPANCY[site]
        # A row's structural mark is decided by the SITE, never by whichever route happens to come
        # first. "the compartment is absent in this patient", "nothing was ever shown in it" and
        # "this presentation is a different disease" are three different claims and three marks.
        if occ.status == OUT_OF_SCOPE:
            rows[site] = {"mark": OUT_OF_SCOPE_MARK, "deciding_route": None,
                          "why": "the presentation is a different disease"}
            continue
        if occ.status == NOT_SHOWN:
            rows[site] = {"mark": NOT_OCCUPIED, "deciding_route": None,
                          "why": occ.note or "searched; nothing found in this group"}
            continue
        if occ.status == ABSENT_IN_PATIENT:
            rows[site] = {"mark": NOT_APPLICABLE, "deciding_route": None,
                          "why": "the compartment is absent in this patient"}
            continue
        worst: dict[str, object] | None = None
        worst_route = None
        for route in rt.ROUTE_ORDER:
            c = cell(route, site, prog, state, rng, n, threshold)
            if c["mark"] not in order:
                continue                      # this mechanism does not operate here
            if worst is None or order[c["mark"]] > order[str(worst["mark"])]:
                worst, worst_route = c, route
        if worst is None:
            rows[site] = {"mark": NOT_APPLICABLE, "deciding_route": None,
                          "why": "no enumerated mechanism operates at this site"}
            continue
        rows[site] = {**worst, "deciding_route": worst_route.name if worst_route else None}
    return rows


def conjunction(prog: Programme, state: State, rng: np.random.Generator,
                n: int = 4000, threshold: float = THRESHOLD) -> dict[str, object]:
    """Every route at every site, as a decidable conjunction rather than a probability."""
    counts = {m: 0 for m in MARKS}
    cells: dict[str, dict[str, object]] = {}
    for route in rt.ROUTE_ORDER:
        for site in SITE_ORDER:
            c = cell(route, site, prog, state, rng, n, threshold)
            counts[c["mark"]] += 1
            cells[f"{route.name}|{site.name}"] = c
    rows = row_marks(prog, state, rng, n, threshold)
    row_counts = {m: sum(1 for r in rows.values() if r["mark"] == m) for m in MARKS}
    if sum(row_counts.values()) != len(SITE_ORDER):
        raise ValueError("the row marks do not cover every site exactly once")
    live = [k for k, c in cells.items() if c["mark"] in (OPEN, PARTIAL)]
    return {
        "state": state.label(),
        "programme": prog.name,
        "cells": counts,
        "rows": row_counts,
        "every_cell_closed": counts[OPEN] == 0 and counts[PARTIAL] == 0,
        "open_cells": [k for k, c in cells.items() if c["mark"] == OPEN],
        "partial_cells": [k for k, c in cells.items() if c["mark"] == PARTIAL],
        "worst_cells": sorted(((float(cells[k].get("failure", 0.0)), k) for k in live),
                              reverse=True)[:6],
        "row_marks": {s.name: rows[s]["mark"] for s in SITE_ORDER},
    }


# ---------------------------------------------------------------------------------------------
# Calibration versus evidence of closure. A sibling line's model took a drug's depth of kill from a
# published RESPONSE rate and predicted that 90% of high-grade dogs cleared, where 46% of the real
# twelve were merely alive at a year: about five and a half times too deep, and correcting it moved
# their closed cells from 820 of 832 to 467. A response is not a cleared site. So every figure that
# carries an effect here is classified, and a response rate feeding an effect raises.
# ---------------------------------------------------------------------------------------------
CONTROLLED = "CONTROLLED: two measured arms, in this group, in dogs"
OUTCOME_CALIBRATED = ("OUTCOME-CALIBRATED: one measured arm against a stated baseline. This is "
                      "calibration, not evidence of closure")
CROSS_TRANSFER = "TRANSFER: measured outside this group, carried with a direction"
MEASURED_NO_GAIN = "MEASURED AT NO GAIN: the ratio is about 1, which is itself a result"

EFFECT_BASIS = {
    "planned_wide_excision": (CONTROLLED, "0 of 49 against the cut-through arm of the same series"),
    "compartmental_excision": (CROSS_TRANSFER,
        "16 dogs with the compartment taken and the limb kept, one tissue type of the group, "
        "carried as a FLOOR with a three-fold spread because the series reports survival rather "
        "than a recurrence count, and because a nerve-sheath tumour has an epineurium of its own "
        "that another tissue type does not. Three more dogs confirm the margin and the function "
        "but three is not a depth of kill. The eligible SHARE is a separate transfer, a ceiling "
        "from 143 human tumours"),
    "marginal_excision": (CONTROLLED, "recurrence by grade across 350 dogs"),
    "scar_reexcision": (CONTROLLED, "6 of 39 after a planned re-excision of the scar"),
    "root_resection_with_laminectomy": (CONTROLLED, "13 of 28 recurred, across all margin statuses"),
    "limb_removal": (CONTROLLED, "it is scored on the planned-wide endpoint, 0 of 49, because "
                                 "taking the limb takes a margin in every direction by definition"),
    "intra_operative_bed_reading": (CONTROLLED, "the 10 dogs whose bed read clear against the 5 whose did not"),
    "definitive_radiation": (CONTROLLED, "90 of 429 progressed locally, pooled over six series"),
    "hypofractionated_radiation": (CONTROLLED, "the same pooled endpoint"),
    "electrochemotherapy": (CONTROLLED, "7 of 21 against 15 of 22 with the operation alone"),
    "heat_with_radiation": (CONTROLLED, "randomised thermal dose, 122 dogs, local control 0.74 v 0.57"),
    "platinum_beads": (CONTROLLED, "15 of 51 RECURRED, verified against the paper's own wording"),
    "light_heat_and_local_drug": (CONTROLLED,
                                  "no recurrence in 7 of 10 dogs, so 3 of 10 residual; verified as a "
                                  "recurrence endpoint and not a response rate"),
    "metronomic_oral_chemotherapy": (CONTROLLED, "time to recurrence against 55 matched controls"),
    "anthracycline": (MEASURED_NO_GAIN, "no gain twice in this group"),
    "checkpoint_antibody": (CROSS_TRANSFER, "randomised disease-free hazard ratio in people, 0.61, "
                                            "carried as a floor"),
    "macrophage_activator": (CONTROLLED, "8 of 11 against 13 of 14, randomised, another tumour"),
    "tumour_vessel_vaccine": (OUTCOME_CALIBRATED,
                              "one-year survival 44% against 14% in the only canine trial of the "
                              "modality, in another tumour"),
    "killer_cell_transfer": (OUTCOME_CALIBRATED,
                             "5 of 10 free of spread at six months against the roughly one in ten "
                             "that is, in another tumour. Single arm"),
}

# Words that mark a RESPONSE endpoint. A figure carrying one of these may be in the record as
# evidence about a mechanism, but it may not carry an element's effect.
RESPONSE_WORDS = ("response", "responded", "partial remission", "complete remission", "shrank",
                  "shrinkage", "regression")


# What KIND of number each element's effect is read from. This is a separate axis from the basis
# (how many arms) and from the site (where it was read): it is what the trial counted.
PROPORTION_RECURRED = "a PROPORTION that recurred or still held tumour"
PROPORTION_SPREAD = "a PROPORTION free of metastasis"
TIME_RATIO = "a TIME RATIO: failure came later, not less often"
HAZARD_RATIO = "a HAZARD RATIO over a disease-free endpoint"
SURVIVAL_SHARE = "a SHARE ALIVE at a fixed time"
NO_MEASURED_READOUT = "no readout of this endpoint exists; carried at no effect"
PROPORTION_RESPONDED = "a RESPONSE rate: the tumour shrank, which is not a site cleared"
# The two LABORATORY kinds. Neither is used today: every element in this line takes its effect from
# a clinical endpoint in dogs. They are declared anyway, because the route that would bring one in
# is already being offered -- derive an element from a laboratory potency against the free drug
# level reachable in a dog -- and the two kinds are not interchangeable.
LAB_CYTOSTATIC = "a LABORATORY concentration that halves PROLIFERATION, a cytostatic endpoint"
LAB_CYTOTOXIC = "a LABORATORY concentration that KILLS: clonogenic survival or an LC50"
# The vocabulary is closed on purpose: an unrecognised readout RAISES rather than passing as fine.
READOUT_KINDS = (PROPORTION_RECURRED, PROPORTION_SPREAD, TIME_RATIO, HAZARD_RATIO, SURVIVAL_SHARE,
                 NO_MEASURED_READOUT, PROPORTION_RESPONDED, LAB_CYTOSTATIC, LAB_CYTOTOXIC)
FORBIDDEN_READOUTS = (PROPORTION_RESPONDED, LAB_CYTOSTATIC)
WHY_A_GROWTH_INHIBITION_ASSAY_IS_REFUSED = (
    "The maximum effect of a cytostatic endpoint is TOTAL ARREST, so an element derived from a "
    "concentration that halves proliferation cannot clear a compartment however favourable its "
    "pharmacokinetics are: pushed to its ceiling it holds the tumour still, which is the same thing "
    "the time-ratio readout can state and no more. A growth-inhibition figure therefore enters here "
    "at the HOLDING reading and never at the CLEARING one. Only a cytotoxic laboratory endpoint -- "
    "clonogenic survival or an LC50 -- escapes that ceiling, because its maximum effect is a dead "
    "cell. Consequence for the one place it could bite in this line: a RADIATION survival curve IS "
    "clonogenic, so absorbed dose against a dose-versus-kill relation would qualify on readout "
    "grounds. It is barred for a different reason, which is the budget -- radiation's own serious "
    "local rate, 0.054, already exceeds the 0.046 of headroom the wound has left once the operation "
    "and the bed reading are paid, so neither a second course nor an escalated one can be afforded. "
    "The photodynamic option is admissible on readout grounds for the opposite reason: 7 of 10 dogs "
    "with no recurrence is an OUTCOME, not a growth-inhibition assay.")

READOUT = {
    "planned_wide_excision": PROPORTION_RECURRED,
    "compartmental_excision": PROPORTION_RECURRED,
    "marginal_excision": PROPORTION_RECURRED,
    "scar_reexcision": PROPORTION_RECURRED,
    "limb_removal": PROPORTION_RECURRED,
    "root_resection_with_laminectomy": PROPORTION_RECURRED,
    "intra_operative_bed_reading": PROPORTION_RECURRED,
    "definitive_radiation": PROPORTION_RECURRED,
    "hypofractionated_radiation": PROPORTION_RECURRED,
    "heat_with_radiation": PROPORTION_RECURRED,
    "electrochemotherapy": PROPORTION_RECURRED,
    "platinum_beads": PROPORTION_RECURRED,
    "light_heat_and_local_drug": PROPORTION_RECURRED,
    "metronomic_oral_chemotherapy": TIME_RATIO,
    "anthracycline": PROPORTION_SPREAD,
    "macrophage_activator": PROPORTION_SPREAD,
    "killer_cell_transfer": PROPORTION_SPREAD,
    "checkpoint_antibody": HAZARD_RATIO,
    "tumour_vessel_vaccine": SURVIVAL_SHARE,
}
# ---------------------------------------------------------------------------------------------
# Every swept share this line reports, with the axis it sweeps, kept apart on purpose.
# Three axes, and the twelve state counts are not a share at all.
# ---------------------------------------------------------------------------------------------
THE_SHARES_AND_THEIR_AXES = {
    "share_local_closed":
        "PARAMETER uncertainty on the TUMOUR axis: the share of drawn worlds in which the residual "
        "probability at this state sits under the threshold. Computed in report.py per state.",
    "share_distant_closed": "the same, for the blood-borne compartment.",
    "share_below_threshold":
        "PARAMETER uncertainty on the TUMOUR axis, per SITE ROW rather than per state: the share of "
        "drawn worlds in which that row sits under the threshold with the acting elements given.",
    "share_of_the_space_closed":
        "PARAMETER uncertainty on the TUMOUR axis, for the one compartment that does not close.",
    "share_local_below":
        "PARAMETER uncertainty on the TUMOUR axis, recomputed at each threshold in the sensitivity "
        "list rather than at 0.038 alone.",
    "share_distant_below": "the same, for the blood-borne compartment.",
    "share_of_the_space_inside_the_budget":
        "PARAMETER uncertainty on the TOXICITY axis: the share of drawn worlds in which every organ "
        "load stays under 0.33. A DIFFERENT AXIS from the one above, not its other half.",
    "share_inside_the_budget":
        "the same quantity as the line below, read AT THE BINDING STATE rather than as a maximum "
        "over the twelve, because a maximum over twelve noisy estimates is biased upward. It is the "
        "figure the record's own sentence is about. TOXICITY axis.",
    "share_of_the_space_where_the_programme_is_ahead":
        "PARAMETER uncertainty on the SURVIVAL axis: the share of drawn worlds in which the "
        "programme is ahead of standard care at that point of the curve.",
    "the twelve state counts":
        "NOT a share at all. A discrete verdict per state at the CENTRAL parameter estimate, which "
        "is what Wes asked for in place of odds. The quantity thresholded is itself a PER-DOG "
        "probability, so within a world that closes, up to 3.8 per cent of dogs still hold tumour.",
}
WHY_THEY_ARE_NEVER_MULTIPLIED = (
    "Clearing is binary, so the two kinds of uncertainty decompose exactly and a product of them "
    "describes no world that exists. The parameter draw decides WHETHER A WORLD CLOSES AT ALL; the "
    "per-dog probability inside it decides WHICH DOGS the operation failed to cure. A third of the "
    "parameter space times a fifth of the dogs is not a fifteenth of anything. Two further traps "
    "this line does not fall into and states so it stays that way: the toxicity share and the "
    "closure share are DIFFERENT AXES rather than two halves of one pair, so they do not multiply "
    "either; and a share must never be read as the chance for one dog, because a dog is in one "
    "world, not spread across the parameter space.")

WEAK_READOUTS = (TIME_RATIO, NO_MEASURED_READOUT)
READOUT_WHY = (
    "A delay is the weakest readout a closure can rest on. Converting a published survival or "
    "progression TIME into a reduction in how OFTEN failure happens needs an assumption about the "
    "hazard's shape that no trial supplies, and a slowed tumour is still a growing one. This line "
    "cannot state that as strongly as a line whose quantity is a rate against a growth bar, because "
    "here the quantity is a probability and a time ratio can in principle map onto any ratio of "
    "probabilities. What CAN be stated, and is tested, is that no closure in this line rests on one: "
    "the single time-ratio element is the daily tablets, and removing them leaves all nine local "
    "closures standing. Their spread readout is the other half of the point, and it is "
    "NO_MEASURED_READOUT rather than a weak one: no canine paper measures a spread endpoint for that "
    "drug, so it is carried at no effect on spread, which runs against the programme."
)


# Each measured endpoint, paired with the element set it was measured in. A calibration test that
# compares a prediction with a figure from a DIFFERENT arm can pass on a coincidence, so the pairing
# is declared here and `calibration_arms` raises on a set it does not recognise.
CALIBRATION_ARMS: dict[tuple[str, ...], str] = {
    ("marginal_excision",): "recurrence_marginal_grade{grade}",
    ("marginal_excision", "definitive_radiation"): "residual_after_operation_and_definitive_radiation",
    ("planned_wide_excision",): "residual_planned_wide_or_complete",
    ("compartmental_excision",): "residual_after_compartmental_resection",
    ("root_resection_with_laminectomy",): "residual_after_root_resection",
}
CALIBRATION_ARMS_WHY = (
    "A calibration check is only a check while the arm matches. Comparing a planned wide excision's "
    "prediction with a marginal excision's measured rate compares two operations, and the first run "
    "of this test did exactly that and read as a four-fold failure. The inverse is worse: two "
    "unrelated quantities that happen to agree make a broken model look calibrated. So the pairing "
    "is declared, and asking for an arm that is not in this table RAISES rather than returning a "
    "figure that might coincide."
)


class UnknownCalibrationArm(KeyError):
    """A prediction was compared with a figure that was not measured in that arm."""


def calibration_arm(elements: tuple[str, ...], grade: str) -> str:
    """The figure this element set was measured in. Raises rather than guessing."""
    key = tuple(sorted(elements))
    for arm, figure_name in CALIBRATION_ARMS.items():
        if tuple(sorted(arm)) == key:
            return figure_name.format(grade=GRADE_STRATA.index(grade) + 1)
    raise UnknownCalibrationArm(
        f"no measured arm is declared for {sorted(elements)}; a calibration check against any "
        f"figure would be comparing a prediction with something measured in a different arm")


def readout_audit() -> dict[str, object]:
    """What each element's effect is read from, and which closures rest on a weak readout."""
    from . import agents as _ag
    missing = [k for k in _ag.AGENT_ORDER if k not in READOUT]
    if missing:
        raise ValueError(f"these elements carry an effect with no readout type: {missing}")
    weak = [k for k, v in READOUT.items() if v in WEAK_READOUTS]
    counts: dict[str, int] = {}
    for v in READOUT.values():
        counts[v] = counts.get(v, 0) + 1
    return {
        "by_readout": counts,
        "weak_readouts": weak,
        "why": READOUT_WHY,
        "spread_carried_at_no_effect": ["metronomic_oral_chemotherapy"],
    }


def closures_without_a_weak_readout(prog: "Programme", n: int = 4000) -> dict[str, object]:
    """Every state's local verdict with the time-ratio element removed."""
    import dataclasses as _dc
    weak = tuple(k for k in prog.elements if READOUT.get(k) in WEAK_READOUTS)
    stripped = _dc.replace(prog, elements=tuple(e for e in prog.elements if e not in weak))
    out, kept, lost = {}, 0, 0
    for state in ALL_STATES:
        rng = np.random.default_rng(1301)
        theta = rng.uniform(*THETA_RANGE, n)
        full = float(np.median(local_failure(prog, state, np.random.default_rng(1301), n, theta)))
        bare = float(np.median(local_failure(stripped, state, np.random.default_rng(1301), n, theta)))
        closed_full, closed_bare = full <= THRESHOLD, bare <= THRESHOLD
        if closed_full:
            kept += int(closed_bare)
            lost += int(not closed_bare)
        out[state.label()] = {"with": full, "without": bare,
                              "closed_with": closed_full, "closed_without": closed_bare}
    return {"removed": list(weak), "by_state": out,
            "closures_that_survive": kept, "closures_that_depend_on_it": lost}


def calibration_audit() -> dict[str, object]:
    """Classify every effect-bearing figure, and refuse a response rate as a depth of kill."""
    from . import agents as _ag
    missing = [k for k in _ag.AGENT_ORDER if k not in EFFECT_BASIS]
    if missing:
        raise ValueError(f"these elements carry an effect with no stated basis: {missing}")
    offenders = []
    for key, (basis, _why) in EFFECT_BASIS.items():
        a = _ag.agent(key)
        if not a.effect:
            continue
        # KEYED ON THE DECLARED FIELD, not on wording. The first version of this guard read
        # f"{fig.name} {fig.note}" and matched RESPONSE_WORDS against it, which fails in both
        # directions: a response rate named without one of those words passes, and a recurrence
        # figure whose note happens to discuss response is flagged though the pairing is correct.
        # READOUT is the element's own declaration of what its endpoint IS.
        fig = ev.figure(a.effect)
        if key not in READOUT:
            raise ValueError(f"{key} carries an effect and declares no readout kind")
        kind = READOUT[key]
        if kind not in READOUT_KINDS:
            raise ValueError(
                f"{key} declares the readout {kind!r}, which is not one of the kinds this line "
                f"recognises: {READOUT_KINDS}. An unrecognised kind raises rather than passing")
        if kind in FORBIDDEN_READOUTS:
            offenders.append(f"{key} -> {fig.name} ({kind})")
    if offenders:
        raise ValueError(
            "a response rate is carrying an element's depth of kill, which overstates clearing: "
            f"{offenders}. A response is not a cleared site")
    by_basis: dict[str, list[str]] = {}
    for key, (basis, _why) in EFFECT_BASIS.items():
        by_basis.setdefault(basis, []).append(key)
    return {
        "by_basis": {k: sorted(v) for k, v in by_basis.items()},
        "outcome_calibrated": sorted(by_basis.get(OUTCOME_CALIBRATED, [])),
        "no_effect_is_taken_from_a_response_rate": True,
        "where_the_wording_disagrees_with_the_declaration": _wording_disagrees(),
        "reading": (
            "nothing here takes a depth of kill from a response rate; every endpoint is recurrence, "
            "residual, disease-free interval or survival, and the two local-adjuvant endpoints that "
            "could have been responses were checked against their papers' own wording. The two "
            "OUTCOME-CALIBRATED agents are the analogue of that fault one level up: a single arm "
            "divided by a stated baseline is calibration, not evidence of closure, so what the "
            "verdict does when they are set to no effect is reported beside it"),
    }


def _wording_disagrees() -> list[str]:
    """Where a figure's prose says response and its declared readout does not, or the reverse.

    REPORTED, never raised. The wording is the unreliable half: this is a list of declarations
    worth re-reading, not a verdict, because deciding on the words is the fault the declared
    field exists to avoid.
    """
    from . import agents as _ag
    out = []
    for key, kind in READOUT.items():
        a = _ag.agent(key)
        if not a.effect:
            continue
        fig = ev.figure(a.effect)
        words_say_response = any(w in f"{fig.name} {fig.note}".lower() for w in RESPONSE_WORDS)
        if words_say_response and kind not in FORBIDDEN_READOUTS:
            out.append(f"{key}: prose mentions a response, declared as {kind}")
    return out


def without_the_calibrated_agents(prog: "Programme", state: "State",
                                  rng: np.random.Generator, n: int = 6000) -> dict[str, object]:
    """The verdict with every OUTCOME-CALIBRATED agent set to no effect at all.

    This is the correction the mast cell line had to make, applied here before anyone asks: if the
    single-arm calibrations are worth nothing, what is left standing is only what two measured arms
    support.
    """
    calibrated = set(calibration_audit()["outcome_calibrated"])
    kept = tuple(k for k in prog.for_state(state) if k not in calibrated)
    stripped = Programme(prog.key + "_without_calibrations",
                         prog.name + ", with every single-arm calibration set to no effect", kept)
    th = rng.uniform(*THETA_RANGE, n)
    full_local = local_failure(prog, state, rng, n, th)
    full_distant = distant_failure(prog, state, rng, n, th)
    th = rng.uniform(*THETA_RANGE, n)
    bare_local = local_failure(stripped, state, rng, n, th)
    bare_distant = distant_failure(stripped, state, rng, n, th)
    return {
        "removed": sorted(calibrated),
        "local_as_reported": float(np.median(full_local)),
        "local_without_them": float(np.median(bare_local)),
        "distant_as_reported": float(np.median(full_distant)),
        "distant_without_them": float(np.median(bare_distant)),
        "local_still_closes": bool(np.median(bare_local) <= THRESHOLD),
        "distant_still_closes": bool(np.median(bare_distant) <= THRESHOLD),
    }


HOLDING_AND_CLEARING_WHY = (
    "Holding and clearing come apart; they are not a strong and a weak version of one verdict. An "
    "agent whose evidence is that FAILURE CAME LATER cannot carry a cure claim however long the "
    "delay, because a delay says nothing about how many dogs eventually fail. This line has no kill "
    "rate and no growth rate, so the distinction does not arrive here as arithmetic about cells left "
    "when dosing stops; it arrives as a question about ONE element. The daily tablets are the only "
    "element in the catalogue whose readout is a time ratio, so the two readings are: HOLDING, which "
    "credits them the conservative half of the proportional-hazard conversion of that time ratio, "
    "and CLEARING, which credits them nothing toward the eventual proportion and lets them move only "
    "WHEN failure shows. Both are reported per cell, never one instead of the other.")


def holding_and_clearing(prog: "Programme", n: int = 4000) -> dict[str, object]:
    """Both readings of every cell, side by side, and which cells differ.

    Reported together because the six cells that separate are the six that this programme's local
    closure rests on, and reporting only the holding figure would state a cure claim on a delay.
    """
    rng = np.random.default_rng(1301)
    theta = rng.uniform(*THETA_RANGE, n)
    out: dict[str, dict[str, object]] = {}
    for state in (State(g, p, m) for g in GRADE_STRATA
                  for p in (INTACT, SCAR) for m in (ROOM_FOR_A_MARGIN, NO_ROOM)):
        holding = float(np.median(local_failure(prog, state, np.random.default_rng(3), n, theta)))
        clearing = float(np.median(local_failure(prog, state, np.random.default_rng(3), n, theta,
                                                 drop=("metronomic_oral_chemotherapy",))))
        out[str(state)] = {
            "holding": holding, "clearing": clearing,
            "holding_closes": holding <= THRESHOLD, "clearing_closes": clearing <= THRESHOLD,
        }
    separate = sorted(k for k, v in out.items() if v["holding_closes"] and not v["clearing_closes"])
    return {
        "by_state": out,
        "cells_that_close_on_holding_and_not_on_clearing": separate,
        "holding_closures": sum(1 for v in out.values() if v["holding_closes"]),
        "clearing_closures": sum(1 for v in out.values() if v["clearing_closes"]),
        "why": HOLDING_AND_CLEARING_WHY,
        "reading": (
            "where the two differ, the honest statement of that cell is that failure is DELAYED "
            "below the threshold and not shown to be rarer than it. The catalogue is short of an "
            "agent in this compartment whose evidence is a reduced PROPORTION rather than a longer "
            "time, and the one such agent it has, the electric-pulse drug, cannot be afforded "
            "alongside the rest: it fails the toxicity gate at 0.407 against the 0.33 budget. So "
            "this is a gap in the catalogue, not a shortage of dose."),
    }


THE_FOUR_SHARES = THE_SHARES_AND_THEIR_AXES   # the earlier name, kept so nothing breaks
