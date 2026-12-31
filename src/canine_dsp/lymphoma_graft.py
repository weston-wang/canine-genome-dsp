"""Re-scoring the allogeneic graft with its risk and its benefit in the same currency.

**SUPERSEDED AS A CLOSURE, 2026-12-31 (section M.67). KEPT, NOT DELETED.** Wes's standing rule that a compartment may not
be removed to close a route -- "Eye removal is not an option, look for other therapy", and castration likewise -- extends to
REPLACING a compartment, and an allogeneic marrow transplant replaces the marrow. So nothing below may carry a closure mark
on this line. Everything below stands as a FINDING, in the way the enucleation results were kept: the arithmetic was wrong
twice, the corrections are real, and the question genuinely reduces to one number (the blood line's 11.5% threshold). It is
recorded so no later session re-derives it, and it is not to be spent on further.

THE FAULT. The graft entered this model with its benefit as a RATE (0.106/day gross, from a Poisson cure model on the dog
plateau fractions) and its risk as a POPULATION FIGURE (0.133, two deaths among fifteen dogs). A transplant is not a rate:
the donor marrow takes and holds, or it does not. Scoring it as a per-day kill lets the solver trade dose against it as
though a smaller transplant were a thing, and the shadow-price result that followed -- "the graft is not worth its
mortality at any cap" (section M.43) -- was obtained from that mismatched pair.

Two corrections, applied together because each alone is misleading.

(1) THE MORTALITY, CONDITIONED ON THE DOG THE PROGRAMME ACTUALLY TREATS. Both deaths in PMID 35789057 were dogs NOT in
remission at transplant, and every programme here transplants in remission. So the right denominator is the thirteen dogs
who were, among whom the count is ZERO. **This makes the graft look WORSE, not better**, and the reason is this line's own
rule rather than a judgement: a zero-event cohort never scores 0, it scores the rule-of-three bound, and 3/13 = 0.231
against the 0.133 it was carrying. Conditioning on the right dog shrank the denominator faster than it removed the deaths.
An earlier note on this line said the rejection "may not survive" the re-score; the opposite is true.

(2) THE BENEFIT, AS THE ONE-OFF IT IS. The record's own derivation is 2.6 e-folds, range 0.65-4.2, over a 166-day window.
Clearing a burden of 1e8 requires ln(1e8) = 18.42 e-folds. So the graft delivers **14% of the required log-kill at its
central estimate, 3.5% at the low end of its own range and 23% at the high end** -- for a 23% chance of killing the dog.

THE VERDICT IS UNCHANGED AND THE REASON IS STRONGER. The graft stays out, now because a one-off that removes a seventh of
what has to be removed cannot pay a near-one-in-four mortality, rather than because a shadow price computed from a rate
said so. The two agents affected are the DLA-identical graft and `total body irradiation + transplant`; the TBI component
is CONDITIONING, not therapy -- no kill of its own, access recorded, toxicity still charged -- which is how the blood line
files it, and its kind taxonomy (RATE / ONE_OFF_CLEARANCE / CONDITIONING) is the one to port here rather than invent a
second spelling of.
"""

from __future__ import annotations

import math

#: SECTION M.62 CORRECTS THIS. Reading the paper itself (PMID 35789057, doi 10.1111/vco.12847) rather than the figure this
#: line had copied from it: 15 dogs, of whom FIVE had relapsed before transplant and were not in remission -- "Two of five
#: dogs, not in remission at transplant, died in the hospital". So the in-remission cohort is the TEN "dogs who had not
#: relapsed", not thirteen. Thirteen was fifteen minus the two who died, a group constituted by excluding the events, which
#: guarantees zero deaths and flatters the risk. Nine is also wrong, for the same reason one step further on: it is ten
#: minus the dog that "died soon after discharge of presumed gastric-dilatation-volvulus".
DEATHS_IN_THE_WHOLE_SERIES = (2, 15)
DEATHS_AMONG_DOGS_NOT_IN_REMISSION = (2, 5)
DEATHS_AMONG_DOGS_TRANSPLANTED_IN_REMISSION = (0, 10)
#: The post-discharge death, counted in rather than excluded: presumed GDV, which the authors do not attribute to the
#: transplant, but a death days after a transplant is not obviously unrelated and excluding it is the very move above.
POST_DISCHARGE_DEATH_IN_THE_IN_REMISSION_COHORT = (1, 10)

#: THE BENEFIT, AS THE PAPER MEASURES IT RATHER THAN AS THIS MODEL CONVERTED IT. "Eight of nine remaining dogs lived >4 yrs
#: post-alloHCT, leading to a cure rate of 89%"; against the in-remission denominator of ten that is 8 of 10 past four
#: years. Standard care in this record's own comparator is 11% alive at two years.
LIVED_PAST_FOUR_YEARS = (8, 10)

#: The record's own derivation, in e-folds over a 166-day window, central and range.
EFOLDS = {"low": 0.65, "central": 2.6, "high": 4.2}
WINDOW_DAYS = 166

#: `core.lymphoma_catalogue.BURDEN_EARLY_DETECTED`, restated so this module's arithmetic is readable on its own.
BURDEN = 1e8


def conditioned_mortality() -> dict:
    """The graft's mortality for the dog the programme treats, under this line's own zero-event rule."""
    k, n = DEATHS_AMONG_DOGS_TRANSPLANTED_IN_REMISSION
    assert k == 0, "the rule-of-three bound applies only to a zero-event cohort"
    kp, _ = POST_DISCHARGE_DEATH_IN_THE_IN_REMISSION_COHORT
    return {"in_hospital_point_estimate": 0.0, "rule_of_three_bound": round(3.0 / n, 3),
            "counting_the_post_discharge_death": round(kp / n, 3),
            "as_carried_before": 0.133,
            "denominator": n,
            "direction": "WORSE than the 0.133 carried, and the denominator is ten: not thirteen (fifteen minus the dogs "
                         "who died, a group defined by excluding the events) and not nine (ten minus the post-discharge "
                         "death, the same move one step further)"}


def one_denominator() -> int:
    """ONE COHORT HAS ONE DENOMINATOR, USED ON BOTH SIDES OF THE LEDGER (section M.66).

    A denominator chosen per use gets chosen favourably every time, without anyone intending it, because the two choices
    are made in different places for different purposes. The blood line, holding this same series, was reading ten on the
    risk side and nine on the benefit side -- each the kinder choice. This asserts the two sides here agree.
    """
    n_risk = DEATHS_AMONG_DOGS_TRANSPLANTED_IN_REMISSION[1]
    n_benefit = LIVED_PAST_FOUR_YEARS[1]
    assert n_risk == n_benefit == POST_DISCHARGE_DEATH_IN_THE_IN_REMISSION_COHORT[1], (n_risk, n_benefit)
    return n_risk


def benefit_as_the_paper_measures_it() -> dict:
    """The paper's own all-or-nothing outcome, in the same cohort and the same currency as the mortality above.

    WITH ITS INTERVAL, because the mortality beside it is a zero-event CEILING: a bare 0.80 against a 0.30 bound compares a
    point estimate with a bound, which is the mismatch class this whole re-score exists to remove. The conservative pairing
    is the benefit's LOWER bound against the mortality's UPPER one.
    """
    from scipy.stats import beta
    k, n = LIVED_PAST_FOUR_YEARS
    assert n == one_denominator()
    lo = float(beta.ppf(0.025, k, n - k + 1))
    hi = float(beta.ppf(0.975, k + 1, n - k))
    return {"past_four_years": round(k / n, 3), "exact_interval": (round(lo, 4), round(hi, 4)), "cohort": n,
            "the_models_conversion_instead": share_of_the_required_log_kill()["central"],
            "note": "the 2.6 e-folds this model carries is a CONVERSION of plateau fractions, not the measurement; the "
                    "measurement is an outcome in ten dogs, which is also the limit on what it can settle"}


def share_of_the_required_log_kill(burden: float = BURDEN) -> dict:
    """What a one-off of this size is worth against the clearing requirement, rather than against a growth rate."""
    need = math.log(burden)
    return {"e_folds_required": round(need, 2),
            **{k: round(v / need, 3) for k, v in EFOLDS.items()}}


def verdict() -> dict:
    """Risk and benefit in the same currency and the SAME COHORT, which is what the re-score was for.

    SECTION M.62: taking the benefit as the paper's own outcome rather than as this model's e-fold conversion REVERSES the
    direction. Eight of ten in-remission dogs past four years, against a zero-event mortality ceiling of 30% and a point
    estimate of 0% in hospital (10% counting the post-discharge death). That is not a rejection. The graft becomes a
    candidate whose risk and whose benefit are measured in one retrospective cohort of ten dogs at four facilities -- which
    is also the whole of what it can settle, and why it is reported as a candidate rather than put in a programme here.
    """
    m = conditioned_mortality()
    b = benefit_as_the_paper_measures_it()
    s = share_of_the_required_log_kill()
    return {"conservative_pairing": "benefit at its lower bound %.3f against mortality at its upper bound %.3f"
                                    % (b["exact_interval"][0], m["rule_of_three_bound"]),
            "survives_the_conservative_pairing": b["exact_interval"][0] > m["rule_of_three_bound"],
            "denominator_on_both_sides": one_denominator(),
            "mortality_ceiling": m["rule_of_three_bound"],
            "mortality_counting_the_post_discharge_death": m["counting_the_post_discharge_death"],
            "benefit_past_four_years": b["past_four_years"],
            "cohort": b["cohort"],
            "stays_out": False,
            "disease": "high-grade B-CELL lymphoma only: the T-cell rows cannot use this evidence",
            "why": "%.0f%% of the in-remission dogs lived past four years against a mortality ceiling of %.0f%% and a point "
                   "estimate of 0%% in hospital, so risk and benefit in the same cohort do NOT reject the graft. The earlier "
                   "rejection rested on this model's conversion of the benefit into %.0f%% of a cure's log-kill, which is a "
                   "derived quantity, not the measurement."
                   % (100 * b["past_four_years"], 100 * m["rule_of_three_bound"], 100 * s["central"])}
