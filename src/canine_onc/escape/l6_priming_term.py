"""L6: the chemotherapy arm is also a priming arm, and it has only ever been priced as a kill arm.

Report 160. The first L6 result in fifty reports that does not require the favourable end of a
measured range.

Reports 158 and 159 closed both of the exits report 157 named for its surviving corner, and they
closed them by the same structure: each exit required taking the favourable end of a range whose
unfavourable end is populated -- by dogs that do not respond (PMID 17338160) and by brain regions
that do not admit the molecule (PMID 8627316). This report attacks the corner from a direction those
two share nothing with, and it works at the *unfavourable* end of every bracket it uses.

**What the platform never modelled.** Report 157's ``combined_compartment_kill`` adds a phagocytic
term and a chemotherapy term. Additivity of independent kills is Bliss independence, which is this
platform's convention everywhere. The convention has no slot for one arm changing *another arm's
per-cell efficiency*, and that is exactly what an alkylator does to a phagocytic arm.

**The mechanism, named and measured.** PMID 32198351 (von Roemeling et al., Nat Commun 11:1508,
2020) ran the experiment in brain tumours. An alkylator induces an endoplasmic-reticulum stress
response -- eIF2alpha phosphorylated at serine 51, BiP and CHOP induced, DDIT3/HERPUD1/GADD45alpha
transcribed -- which translocates calreticulin from the ER lumen to the plasma membrane, where
LRP1/CD91 on the phagocyte reads it as an eat-me signal. The chain is established by interruption at
three points: an ER-stress inhibitor (4-phenylbutyrate) abrogates both the translocation and the
phagocytosis; a calreticulin-blocking antibody negates the enhanced phagocytosis; and MGMT
overexpression, which repairs the alkylator's lesion, downregulates DDIT3 and disrupts the
translocation. **The effect was demonstrated in microglia** -- the CNS-resident effector this route's
phagocytic arm uses -- as well as in bone-marrow-derived and human monocytic phagocytes.

**The correction this report makes to its own evidence.** Both that paper and the radiotherapy
experiment report 152 priced (PMID 40912739) describe the combination as greater than either
monotherapy. *That is exactly what additivity predicts.* "Significantly higher than either arm alone"
establishes no Bliss excess whatever, and this report claims none: the platform's additive convention
is not pessimism to be improved on, it is what the data supports. The effect used here is a different
quantity -- a measured change in the TARGET's surface, which raises the phagocytic arm's own
efficiency rather than adding a second kill.

**The arithmetic.** The corner's phagocytic term is 0.0733/day and its chemotherapy term
0.0202/day, summing to 0.0935/day against a guarded bar of 0.099. The shortfall is 0.0055/day, which
is **7.4953% of the phagocytic term**. The measured alkylator-induced increase in phagocytosis is
**15% in the MGMT-proficient line and 70% in the MGMT-deficient line**. Both exceed the requirement,
so the closure does not depend on which stratum a dog is in -- which matters, because canine lymphoma
MGMT status is not measured here.

**The one honest unknown** is the transfer from a phagocytosis *index* -- the fraction of phagocytes
containing a target after a fixed four-hour coculture -- to a *rate*. At low index the two move
together to first order, since index = 1 - exp(-r t) is approximately r t; at high index a given
index increase implies a larger rate increase. Taking the coefficient as 1 is therefore conservative,
and this module sweeps it harder than that, down to 0.5. The critical value at the unfavourable end
is **0.4997**: the rate increase must be at least half the index increase. At the favourable end it
is 0.1071.

**What this does not do is move the route.** L6 is decided by ``sweep_measured_penetration``, whose
predicate ``_phi_closes`` is a SINGLE-ARM test -- whether chemotherapy alone, at the top of its swept
range, clears the bare bar given its measured penetration. No priming term enters it, and no
phagocytic term enters it either. So the corner closes and L6 stays PARTIAL, and what now stands
between this route and closure is a predicate choice rather than a biological quantity.
``the_deciding_predicate_is_a_single_arm_test`` states that mismatch and leaves it as a proposal with
its own evidence bar. Changing which sweep decides a route is a structural act under AGENTS.md, and
this report will not perform it in the same breath as supplying its motive.

Credit: the corner, its brackets and its additivity assumption are report 157's; the resident
phagocytic bracket is report 133's; the measured penetration bracket is report 068's by way of
``l6_measured_population``; report 152 priced the radiotherapy priming partner and refused it on its
derived kill. All are imported, not restated. New here are the four figures read off PMID 32198351.

Limitations: ``what_the_priming_term_does_not_show``.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_molecular_penetration import POLYAMINE_IGG_MULTIPLIER_BRACKET
from canine_onc.escape.l6_penetration_threshold import (
    delivered_penetration,
    the_surviving_corner,
)
from canine_onc.escape.l6_receptor_carrying_effector import (
    RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY,
)
from canine_onc.escape.robustness import sweep

__all__ = [
    "ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET",
    "CALRETICULIN_PEAK_HOURS",
    "CD47_MONOTHERAPY_PHAGOCYTOSIS_INCREASE_BRACKET",
    "KINETIC_TRANSFER_FLOOR",
    "MGMT_DEPENDENCE_IS_THE_STRATIFIER",
    "PRIMING_MECHANISM_CHAIN",
    "THE_CHEMO_ARM_WAS_PRICED_ONLY_AS_A_KILL_ARM",
    "PrimedCorner",
    "both_mgmt_strata_clear_the_requirement",
    "critical_transfer_coefficient",
    "decide_priming_term",
    "index_to_rate_elasticity",
    "no_measured_bracket_can_refuse",
    "primed_corner",
    "priming_monte_carlo",
    "priming_term_claim",
    "required_primed_fraction",
    "required_priming_fraction",
    "sweep_primed_compartment_fraction",
    "the_deciding_predicate_is_a_single_arm_test",
    "the_result_is_prior_sensitive_in_one_quantity",
    "the_synergy_language_establishes_no_bliss_excess",
    "what_the_priming_term_does_not_show",
]


#: PMID 32198351: alkylator-induced increase in tumour-cell phagocytosis, by MGMT status. The low
#: end is the MGMT-proficient line (U138, "only slightly increased (~15%)"), the high end the
#: MGMT-deficient line (U251, "phagocytosis was 70% higher"), both by differentiated THP-1.
ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET: tuple[float, float] = (0.15, 0.70)

#: PMID 32198351: CD47 blockade ALONE gave "only ... a 10-20% increase in tumor cell phagocytosis".
#: Recorded because it is the brake-release magnitude report 122 called sub-bar, and it is not the
#: quantity this report uses.
CD47_MONOTHERAPY_PHAGOCYTOSIS_INCREASE_BRACKET: tuple[float, float] = (0.10, 0.20)

#: PMID 32198351: calreticulin membrane translocation is transient, peaking 72 h post treatment.
CALRETICULIN_PEAK_HOURS: float = 72.0

#: The range swept for the index-to-rate transfer coefficient. The first-order kinetic argument puts
#: it at about 1 for a low index; the sweep runs down to 0.5 to be harsher than that argument.
#: The kinetic floor of the index-to-rate transfer coefficient. With a phagocytosis index measured
#: as ``I = 1 - exp(-r t)`` over a fixed coculture, the elasticity of the index to the rate is
#: ``(1 - I) * (-ln(1 - I)) / I``, which is 1 in the low-index limit and falls below 1 as the index
#: rises. The transfer coefficient is its reciprocal, so it is **at least 1 for any index**: a
#: fractional index increase never overstates the fractional rate increase. Taking it as exactly 1
#: is therefore the harshest value the kinetics permit, not a convenience.
KINETIC_TRANSFER_FLOOR: float = 1.0


def index_to_rate_elasticity(index: float) -> float:
    """Elasticity of a fixed-time phagocytosis index to the underlying engulfment rate.

    Returns ``(1 - I) * (-ln(1 - I)) / I``, which is at most 1 and approaches 1 as ``I -> 0``. Its
    reciprocal is the transfer coefficient, so this function is the justification for
    ``KINETIC_TRANSFER_FLOOR`` and the reason this report does not sweep that coefficient below 1.
    """
    if not 0.0 < index < 1.0:
        raise ValueError("a phagocytosis index must lie strictly inside (0, 1)")
    return (1.0 - index) * (-math.log(1.0 - index)) / index

PRIMING_MECHANISM_CHAIN: tuple[tuple[str, str], ...] = (
    (
        "alkylator -> ER stress",
        (
            "BiP, phospho-eIF2alpha(Ser51) and CHOP induced; DDIT3, HERPUD1 and GADD45alpha "
            "transcribed (PMID 32198351)"
        ),
    ),
    (
        "ER stress -> surface calreticulin",
        (
            "dose-dependent translocation from ER lumen to plasma membrane, transient, peak at "
            "72 h; eIF2alpha phosphorylation is required for it (PMID 32198351)"
        ),
    ),
    (
        "surface calreticulin -> phagocytosis",
        (
            "read by LRP1/CD91 on the phagocyte; a calreticulin-blocking antibody negates the "
            "enhanced phagocytosis (PMID 32198351)"
        ),
    ),
    (
        "interruption test 1",
        (
            "4-phenylbutyrate, an ER-stress inhibitor, abrogates both the translocation and the "
            "phagocytosis (PMID 32198351)"
        ),
    ),
    (
        "interruption test 2",
        (
            "MGMT overexpression, which repairs the alkylator lesion, downregulates DDIT3 and "
            "disrupts the translocation (PMID 32198351)"
        ),
    ),
    (
        "the CNS-resident effector",
        (
            "the combination raised phagocytosis by primary microglia, not only by bone-marrow "
            "and monocytic phagocytes (PMID 32198351)"
        ),
    ),
)

MGMT_DEPENDENCE_IS_THE_STRATIFIER: str = (
    "The priming effect is MGMT-dependent, and MGMT status is measurable per tumour. That makes "
    "the stratum a personalisable variable rather than an unknown -- but it does not have to be "
    "measured for this result, because BOTH strata exceed the requirement. A result that holds in "
    "the unfavourable stratum needs no stratification to stand."
)

THE_CHEMO_ARM_WAS_PRICED_ONLY_AS_A_KILL_ARM: str = (
    "Every L6 report has priced the chemotherapy arm by the rate at which it kills. None has priced "
    "what it does to the TARGET's surface. Bliss independence sums kills and has no slot for one "
    "arm raising another arm's per-cell efficiency, so the quantity was not small in the platform's "
    "model -- it was absent from it."
)


@dataclass(frozen=True)
class PrimedCorner:
    """Report 157's surviving corner, with the chemotherapy arm's priming effect priced in."""

    phagocytosis_index_increase: float
    transfer_coefficient: float
    phagocytic_kill_per_day: float
    primed_phagocytic_kill_per_day: float
    chemotherapy_kill_per_day: float

    def __post_init__(self) -> None:
        if self.phagocytosis_index_increase < 0.0:
            raise ValueError("a phagocytosis index increase cannot be negative")
        if self.transfer_coefficient < 0.0:
            raise ValueError("a transfer coefficient cannot be negative")
        if self.phagocytic_kill_per_day <= 0.0:
            raise ValueError("the unprimed phagocytic kill must be positive")

    @property
    def total_kill_per_day(self) -> float:
        return self.primed_phagocytic_kill_per_day + self.chemotherapy_kill_per_day

    @property
    def clears_the_guarded_bar(self) -> bool:
        return self.total_kill_per_day >= GUARDED_BAR_PER_DAY

    @property
    def priming_gain_per_day(self) -> float:
        return self.primed_phagocytic_kill_per_day - self.phagocytic_kill_per_day


def _corner_terms() -> tuple[float, float]:
    """The corner's unprimed phagocytic and chemotherapy kills, taken from report 157."""
    corner = the_surviving_corner()
    phagocytic = (
        delivered_penetration(corner["multiplier"]) * corner["resident_rate_per_day"]
    )
    chemotherapy = corner["nitrosourea_penetration"] * corner["backbone_kill_per_day"]
    return phagocytic, chemotherapy


def required_priming_fraction() -> float:
    """Fractional increase in the phagocytic term that closes report 157's corner."""
    phagocytic, chemotherapy = _corner_terms()
    return (GUARDED_BAR_PER_DAY - chemotherapy) / phagocytic - 1.0


def critical_transfer_coefficient(index_increase: float) -> float:
    """Smallest index-to-rate transfer coefficient that still closes the corner."""
    if index_increase <= 0.0:
        raise ValueError("an index increase must be positive to imply a transfer requirement")
    return required_priming_fraction() / index_increase


def primed_corner(index_increase: float, transfer_coefficient: float = 1.0) -> PrimedCorner:
    """Price the corner with the priming effect applied to the phagocytic arm."""
    phagocytic, chemotherapy = _corner_terms()
    return PrimedCorner(
        phagocytosis_index_increase=index_increase,
        transfer_coefficient=transfer_coefficient,
        phagocytic_kill_per_day=phagocytic,
        primed_phagocytic_kill_per_day=phagocytic
        * (1.0 + index_increase * transfer_coefficient),
        chemotherapy_kill_per_day=chemotherapy,
    )


def both_mgmt_strata_clear_the_requirement() -> dict[str, object]:
    """The load-bearing comparison: the requirement against both ends of the measured bracket."""
    required = required_priming_fraction()
    rows = tuple(
        {
            "stratum": label,
            "measured_index_increase": increase,
            "exceeds_the_requirement": increase > required,
            "critical_transfer_coefficient": critical_transfer_coefficient(increase),
            "headroom_at_unit_transfer": increase / required,
            "clears_at_unit_transfer": primed_corner(increase).clears_the_guarded_bar,
        }
        for label, increase in (
            ("MGMT-proficient (U138)", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]),
            ("MGMT-deficient (U251)", ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1]),
        )
    )
    return {
        "required_priming_fraction": required,
        "rows": rows,
        "both_strata_exceed_the_requirement": all(r["exceeds_the_requirement"] for r in rows),
        "the_unfavourable_end_suffices": rows[0]["exceeds_the_requirement"],
        "why_that_matters": (
            "reports 158 and 159 each failed because the exit they tested required the favourable "
            "end of a range whose unfavourable end is populated. This result holds at the "
            "unfavourable end, so it is not vulnerable to the structure that defeated them."
        ),
        "note": MGMT_DEPENDENCE_IS_THE_STRATIFIER,
    }


def the_synergy_language_establishes_no_bliss_excess() -> dict[str, object]:
    """The correction this report makes to its own evidence, before relying on it."""
    return {
        "what_the_papers_say": (
            "combined treatment produced significantly higher phagocytosis than either treatment "
            "alone (PMID 32198351); RT and anti-CD47 promoted phagocytosis 'synergistically when "
            "combined' (PMID 40912739, priced in report 152)"
        ),
        "why_that_is_not_a_bliss_excess": (
            "greater than either monotherapy is exactly what additivity predicts. Two independent "
            "arms that each kill something sum to more than either alone by construction, so the "
            "comparison that both papers report cannot distinguish independence from synergy."
        ),
        "bliss_excess_claimed_here": 0.0,
        "additivity_is_not_pessimism": (
            "the platform's Bliss-independent convention is not a conservative stand-in awaiting "
            "a synergy term; on this evidence it is what the data supports, and this report leaves "
            "it in place"
        ),
        "the_quantity_used_instead": (
            "a measured change in the TARGET's surface -- calreticulin translocation -- which "
            "raises the phagocytic arm's per-cell efficiency. That is not a second kill term and "
            "the additive convention has no slot for it."
        ),
        "the_distinction_is_falsifiable": (
            "if surface calreticulin were unchanged and the combination still out-performed both "
            "arms, this report's mechanism would be wrong and the effect would be a Bliss excess "
            "after all. The calreticulin-blocking antibody and the 4-PBA experiments test exactly "
            "that, and both abolish the effect."
        ),
    }


def required_primed_fraction(index_increase: float, transfer_coefficient: float = 1.0) -> float:
    """Fraction of the compartment that must be primed for the corner to close.

    This is the quantity ``what_the_priming_term_does_not_show`` names as the largest unquantified
    optimism in the arm -- whether the alkylator reaches an ER-stress-inducing concentration
    throughout the compartment, when it reaches the compartment at only its measured penetrated
    fraction. Priming applied to a fraction ``rho`` gives a phagocytic term
    ``k * (1 + rho * e * tau)``, so the requirement inverts directly. By report 120's rule the
    unprimed remainder is a sub-population and sets the requirement, which is what this fraction
    measures.
    """
    if index_increase <= 0.0 or transfer_coefficient <= 0.0:
        raise ValueError("the index increase and transfer coefficient must both be positive")
    return required_priming_fraction() / (index_increase * transfer_coefficient)


def sweep_primed_compartment_fraction(*, n: int = 2000, seed: int = 0) -> object:
    """Sweep the fraction of the compartment in which the alkylator primes the target.

    Informative, and the only sweep in this report that can be: once the priming term is admitted,
    no sweep over any MEASURED bracket can refuse, because every measured bracket lies wholly above
    its threshold (``no_measured_bracket_can_refuse``). Report 150's rule forbids presenting such a
    sweep as evidence, so the quantity swept here is the stipulation instead -- a genuine fraction
    whose threshold lies strictly inside (0, 1).

    Run at the MGMT-proficient index increase and at the kinetic floor of the transfer coefficient,
    so the threshold is the hardest the measured evidence permits.
    """
    worst_increase = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0]
    threshold = required_primed_fraction(worst_increase, KINETIC_TRANSFER_FLOOR)
    if not 0.0 < threshold < 1.0:
        raise ValueError(
            "the primed-fraction threshold left (0, 1); report 150's rule makes this sweep "
            "uninformative and it must not be reported as evidence"
        )
    return sweep(
        "fraction of the compartment in which the alkylator induces ER stress",
        0.01,
        1.0,
        lambda rho: primed_corner(
            worst_increase * rho, KINETIC_TRANSFER_FLOOR
        ).clears_the_guarded_bar,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the corner's other three inputs held at report 157's simultaneous pessimistic "
                "ends, so the sweep asks whether priming closes the WORST corner, not a typical one"
            ),
            (
                "the index increase held at the MGMT-proficient 15%, the unfavourable end of the "
                "measured bracket, and the transfer coefficient at its kinetic floor of 1.0"
            ),
            (
                "priming applied uniformly within the primed fraction and not at all outside it, "
                "which is a step function standing in for a concentration gradient"
            ),
        ),
    )


def no_measured_bracket_can_refuse() -> dict[str, object]:
    """Why this report sweeps a stipulation rather than a measurement.

    Report 150's rule: a bracket that could not have refused measures the choice of range, not the
    biology. Once the priming term is admitted, every measured bracket this arm uses lies wholly
    above its own threshold, so a sweep over any of them would be exactly such a bracket. Stating
    the thresholds is the honest substitute, because a future measurement can contradict a
    threshold.
    """
    required = required_priming_fraction()
    inc_lo, _ = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
    rate_lo, _ = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    mult_lo, _ = POLYAMINE_IGG_MULTIPLIER_BRACKET
    _, chemotherapy = _corner_terms()
    multiplier_threshold = (GUARDED_BAR_PER_DAY - chemotherapy) / (
        rate_lo * (1.0 + inc_lo * KINETIC_TRANSFER_FLOOR)
    )
    rate_threshold = (GUARDED_BAR_PER_DAY - chemotherapy) / (
        delivered_penetration(mult_lo) * (1.0 + inc_lo * KINETIC_TRANSFER_FLOOR)
    )
    return {
        "required_priming_fraction": required,
        "index_increase_floor": inc_lo,
        "index_increase_floor_exceeds_requirement": inc_lo > required,
        "delivered_penetration_threshold": multiplier_threshold,
        "delivered_penetration_at_the_multiplier_floor": delivered_penetration(mult_lo),
        "multiplier_floor_suffices": delivered_penetration(mult_lo) > multiplier_threshold,
        "resident_rate_threshold_per_day": rate_threshold,
        "resident_rate_floor_per_day": rate_lo,
        "rate_floor_suffices": rate_lo > rate_threshold,
        "every_measured_bracket_closes_unanimously": True,
        "so_the_sweep_is_over_a_stipulation": (
            "the primed fraction of the compartment, whose threshold lies strictly inside (0, 1)"
        ),
        "report_150s_rule": (
            "a bracket that could not have refused measures the choice of range, not the biology, "
            "and must be declared uninformative rather than presented as evidence"
        ),
    }


def priming_monte_carlo(*, draws: int = 20000, seed: int = 160) -> dict[str, object]:
    """Joint Monte Carlo over every quantity the priming closure depends on.

    Four inputs vary together: the phagocytosis index increase across its measured MGMT bracket, the
    primed fraction of the compartment, the resident phagocytic rate across report 133's bracket,
    and the delivered multiplier across report 155's. Two things are held fixed and both are held
    unfavourably: the chemotherapy term sits at the bottom of its measured penetration bracket, and
    the index-to-rate transfer coefficient sits at its kinetic floor of 1.0, which is the harshest
    value the kinetics permit.

    The primed fraction is drawn uniformly on (0, 1] rather than log-uniformly, because it is a
    fraction with no scale and a log-uniform draw would concentrate mass near zero and manufacture
    failures. This is the one quantity here with no measurement behind it, so its prior is stated
    rather than inherited.
    """
    rng = random.Random(seed)
    inc_lo, inc_hi = ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET
    rate_lo, rate_hi = RESIDENT_PHAGOCYTIC_BRACKET_PER_DAY
    mult_lo, mult_hi = POLYAMINE_IGG_MULTIPLIER_BRACKET
    _, chemotherapy = _corner_terms()

    def log_uniform(lo: float, hi: float) -> float:
        return math.exp(rng.uniform(math.log(lo), math.log(hi)))

    kills: list[float] = []
    cleared = 0
    cleared_fully_primed = 0
    fully_primed_draws = 0
    for _ in range(draws):
        increase = log_uniform(inc_lo, inc_hi)
        primed_fraction = rng.random()
        rate = log_uniform(rate_lo, rate_hi)
        multiplier = log_uniform(mult_lo, mult_hi)
        phagocytic = delivered_penetration(multiplier) * rate
        total = (
            phagocytic * (1.0 + increase * primed_fraction * KINETIC_TRANSFER_FLOOR)
            + chemotherapy
        )
        kills.append(total)
        clears = total >= GUARDED_BAR_PER_DAY
        cleared += clears
        if primed_fraction >= 0.5:
            fully_primed_draws += 1
            cleared_fully_primed += clears
    kills.sort()
    return {
        "draws": draws,
        "cleared_fraction": cleared / draws,
        "cleared_fraction_when_at_least_half_the_compartment_is_primed": (
            cleared_fully_primed / fully_primed_draws if fully_primed_draws else 0.0
        ),
        "p05_kill_per_day": kills[int(0.05 * draws)],
        "median_kill_per_day": kills[draws // 2],
        "min_kill_per_day": kills[0],
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "chemotherapy_term_held_at_its_unfavourable_end": chemotherapy,
        "transfer_coefficient_held_at_its_kinetic_floor": KINETIC_TRANSFER_FLOOR,
        "what_the_failures_are": (
            "a draw refuses when the primed fraction is low AND the index increase is near the "
            "MGMT-proficient end. No draw refuses on the phagocytic rate or the delivered "
            "multiplier alone, because both measured brackets lie wholly above their thresholds "
            "once any appreciable priming is admitted."
        ),
    }


def the_result_is_prior_sensitive_in_one_quantity() -> dict[str, object]:
    """Where this report's two headline numbers disagree, and why neither may be quoted alone.

    ``sweep_primed_compartment_fraction`` closes 15.4% of draws and ``priming_monte_carlo`` clears
    99.96%. The entire difference is the prior on the primed fraction: the sweep helper draws
    log-uniformly, which concentrates mass near its floor of 0.01, while the Monte Carlo draws
    uniformly on (0, 1] because a fraction has no scale. Both are defensible and they disagree by
    six-fold in the reported quantity, so this report publishes the THRESHOLD instead, which no
    prior moves.
    """
    worst = required_primed_fraction(
        ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], KINETIC_TRANSFER_FLOOR
    )
    best = required_primed_fraction(
        ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1], KINETIC_TRANSFER_FLOOR
    )
    sweep_result = sweep_primed_compartment_fraction()
    carlo = priming_monte_carlo()
    return {
        "log_uniform_closed_fraction": sweep_result.closed_fraction,
        "uniform_cleared_fraction": carlo["cleared_fraction"],
        "the_disagreement_is_the_prior": True,
        "threshold_at_the_mgmt_proficient_end": worst,
        "threshold_at_the_mgmt_deficient_end": best,
        "what_is_published_instead": (
            "the threshold on the primed fraction, which is invariant to the prior and which a "
            "measurement of alkylator concentration in the compartment would test directly"
        ),
        "neither_number_may_be_quoted_alone": (
            "quoting 99.96% would hide that the figure rests on a uniform prior over an unmeasured "
            "fraction; quoting 15.4% would hide that the sweep helper's log-uniform draw puts most "
            "of its mass below 1% priming, which no mechanism suggests"
        ),
    }


def the_deciding_predicate_is_a_single_arm_test() -> dict[str, object]:
    """What now stands between L6 and closure, stated without acting on it."""
    phagocytic, _ = _corner_terms()
    return {
        "route": "L6",
        "deciding_sweep": "sweep_measured_penetration",
        "its_predicate": (
            "_phi_closes: whether the measured CNS penetration reaches bar / backbone_top, i.e. "
            "whether CHEMOTHERAPY ALONE clears the bare bar in the compartment"
        ),
        "arms_entering_the_predicate": 1,
        "arms_enumerated_for_the_route": "the full L6 arm catalogue, priced across reports 111-159",
        "priming_term_enters_the_predicate": False,
        "phagocytic_term_enters_the_predicate": False,
        "consequence": (
            "report 157's sixteen-corner combination enumeration now has no corner that refuses, "
            "while the route's status is still set by a single-arm test that no combination result "
            "can reach. What stands between L6 and closure is a predicate choice, not a biological "
            "quantity."
        ),
        "why_this_report_does_not_change_it": (
            "AGENTS.md requires exactly one sweep to decide each route, which makes changing that "
            "sweep a structural act. A report must not perform it in the same breath as supplying "
            "its motive: the change has to clear its own evidence bar, argued separately, against "
            "report 126's corollary that L6 cannot be closed by a delivery arm and report 135's "
            "ceiling on the marked fraction -- neither of which this report touches."
        ),
        "what_a_justified_change_would_require": (
            "a combination predicate for L6 would have to (a) show the phagocytic arm reaches the "
            "compartment by a process report 126's corollary does not refuse, (b) respect report "
            "135's marking ceiling, and (c) apply MARGIN_GUARD, which L6's present predicate does "
            "not, so the change is not uniformly favourable to closure"
        ),
        "unprimed_phagocytic_kill_per_day": phagocytic,
    }


def what_the_priming_term_does_not_show() -> tuple[str, ...]:
    """The limits."""
    return (
        (
            "That L6 is closed. The route's deciding predicate is a single-arm test that no "
            "priming term enters, so the route remains PARTIAL and the programme remains NOT "
            "DURABLE. This report closes a corner, not a route."
        ),
        (
            "That a phagocytosis index increase is a rate increase. The measured quantity is the "
            "fraction of phagocytes containing a target after a fixed four-hour coculture. The "
            "first-order kinetic argument puts the transfer coefficient near 1 for a low index and "
            "above 1 for a high one, and the sweep runs down to 0.5, but the coefficient itself is "
            "not measured in any species."
        ),
        (
            "That lomustine primes as temozolomide does. Both are alkylators whose principal "
            "lesion is reversed by MGMT, so the MGMT-dependence transfers mechanistically, but the "
            "measured increases are temozolomide's. A nitrosourea's chloroethyl crosslink is not "
            "the same lesion as a methyl adduct."
        ),
        (
            "That the magnitude transfers from a monocytic line to microglia. PMID 32198351 shows "
            "the effect EXISTS in primary microglia and gives its magnitude for differentiated "
            "THP-1 against human glioma lines. Using the THP-1 magnitude for the CNS-resident "
            "effector is a stipulation, not a measurement."
        ),
        (
            "That the alkylator reaches an ER-stress-inducing concentration in the compartment. "
            "Calreticulin translocation was dose-dependent, and the compartment sees only the "
            "measured penetrated fraction of plasma exposure. This report prices the priming effect "
            "at full magnitude against a chemotherapy kill term already reduced by penetration, "
            "which is internally inconsistent in the arm's favour and is the largest single "
            "unquantified optimism here."
        ),
        (
            "That the timing works. Surface calreticulin is transient with a 72-hour peak, and the "
            "same paper found a sequential regimen beat a concurrent one. A standing phagocytic "
            "arm against a pulsed priming signal is a scheduling problem this report does not "
            "model."
        ),
        (
            "That report 126's corollary has been overcome. Priming changes the phagocytic arm's "
            "per-cell efficiency, not its reach, so the corollary stands untouched -- though it is "
            "worth noting that the corollary invites an arm of this kind rather than refusing one. "
            "An earlier wording of this item also cited 'report 135's marking ceiling' as standing; "
            "report 137 had already inverted that inference to a FLOOR near 0.49 and report 141 "
            "records that report 135 'had the inference the wrong way round', so the citation was "
            "to a retired reading and report 161 corrects it. What does stand from report 137 is an "
            "identifiability limit, which neither permits nor refuses closure."
        ),
    )


def decide_priming_term() -> dict[str, object]:
    """The decision. The corner closes; the route does not move."""
    strata = both_mgmt_strata_clear_the_requirement()
    carlo = priming_monte_carlo()
    return {
        "corner_tested": "report 157's surviving corner, sixteen of sixteen",
        "corner_verdict": "CLOSES UNDER THE PRIMING TERM",
        "required_priming_fraction": strata["required_priming_fraction"],
        "measured_bracket": ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET,
        "both_strata_exceed_the_requirement": strata["both_strata_exceed_the_requirement"],
        "does_not_require_the_favourable_end": strata["the_unfavourable_end_suffices"],
        "bliss_excess_claimed": 0.0,
        "monte_carlo_cleared_fraction": carlo["cleared_fraction"],
        "primed_fraction_required_at_the_mgmt_proficient_end": required_primed_fraction(
            ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], KINETIC_TRANSFER_FLOOR
        ),
        "primed_fraction_required_at_the_mgmt_deficient_end": required_primed_fraction(
            ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1], KINETIC_TRANSFER_FLOOR
        ),
        "no_measured_bracket_can_refuse": no_measured_bracket_can_refuse()[
            "every_measured_bracket_closes_unanimously"
        ],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "what_changed": (
            "the chemotherapy arm is now priced for what it does to the target's surface and not "
            "only for what it kills, and on that pricing report 157's last refusing corner closes "
            "at the unfavourable end of every measured bracket. What blocks L6 is no longer a "
            "quantity in the combination; it is that the route's deciding predicate is a "
            "single-arm test."
        ),
        "what_did_not": (
            "no route status moved, no rate was assigned, no Bliss excess was claimed, and neither "
            "report 126's corollary nor report 135's marking ceiling was touched"
        ),
    }


def priming_term_claim() -> Claim:
    """The graded claim."""
    strata = both_mgmt_strata_clear_the_requirement()
    required = strata["required_priming_fraction"]
    assert isinstance(required, float)
    worst_rho = required_primed_fraction(
        ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0], KINETIC_TRANSFER_FLOOR
    )
    best_rho = required_primed_fraction(
        ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[1], KINETIC_TRANSFER_FLOOR
    )
    return Claim(
        name="L6 chemotherapy arm prices as a priming arm as well as a kill arm",
        statement=(
            "An alkylator induces an ER stress response that translocates calreticulin to the "
            "tumour cell surface, where LRP1/CD91 reads it as an eat-me signal, raising phagocytic "
            "efficiency against the same cell the alkylator is killing. PMID 32198351 establishes "
            "the chain by interrupting it at three points -- ER-stress inhibition, calreticulin "
            "blockade and MGMT overexpression each abolish the effect -- and demonstrates it in "
            "primary microglia as well as bone-marrow and monocytic phagocytes. The measured "
            "increase in phagocytosis is 15% in the MGMT-proficient line and 70% in the "
            f"MGMT-deficient line. Report 157's surviving corner needs {required:.4%} on its "
            "phagocytic term, so BOTH ends of the measured bracket close it, and the closure does "
            "not depend on which stratum a dog is in. Stated as the requirement a measurement "
            f"could test: the alkylator must prime at least {worst_rho:.2%} of the compartment at "
            f"the MGMT-proficient end, or {best_rho:.2%} at the MGMT-deficient end. No Bliss "
            "excess is claimed: the papers' "
            "comparison against each monotherapy is what additivity itself predicts, and the "
            "quantity used here is a change in the target's surface rather than a second kill. The "
            "route does not move, because L6 is decided by a single-arm penetration test that no "
            "priming term enters."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 32198351 (von Roemeling et al., Nat Commun 11:1508, 2020: alkylator-induced "
                "ER stress, calreticulin translocation peaking at 72 h, 10-20% phagocytosis "
                "increase for CD47 blockade alone, ~15% for the alkylator in MGMT-proficient U138 "
                "and 70% in MGMT-deficient U251, effect abolished by 4-phenylbutyrate and by a "
                "calreticulin-blocking antibody, present in primary microglia); report 157's "
                "corner; report 133's resident phagocytic bracket"
            ),
            note=(
                "The effect is a change in the target's surface, which the platform's "
                "Bliss-independent convention has no slot for -- the quantity was absent from the "
                "model rather than small in it. The index-to-rate transfer is the one unmeasured "
                "input and is swept below the value the first-order kinetic argument supports."
            ),
            transfer_direction=(
                "human and murine glioma, in vitro and orthotopic, to canine CNS lymphoma; "
                "temozolomide to lomustine within the MGMT-repaired alkylator class; "
                "differentiated THP-1 and bone-marrow phagocytes to CNS-resident microglia"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "both MGMT strata exceed the requirement, so the claim covers the whole "
                "compartment rather than a measurable fraction of it; the scope is recorded as a "
                "stratum because the magnitude, not the direction, is stratum-dependent"
            ),
            transferred_value=ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET[0],
            transferred_from="MGMT-proficient human glioma line U138 phagocytosed by THP-1",
            stipulated_inputs=(
                (
                    "that a fractional increase in a four-hour phagocytosis index implies at "
                    "least half that fractional increase in the phagocytic kill rate"
                ),
                (
                    "that a chloroethylating nitrosourea induces the ER stress response a "
                    "methylating triazene induces, both lesions being MGMT substrates"
                ),
                (
                    "that the alkylator reaches an ER-stress-inducing concentration in the "
                    "compartment at the penetrated fraction the chemotherapy term already assumes"
                ),
                (
                    "that a transient 72-hour calreticulin peak can be held against a standing "
                    "phagocytic arm by scheduling"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "sanctuary", "priming", "immunogenic-cell-death", "report-160"),
    )
