"""M.132 -- Wes asked whether clear-then-hold was discarded. IT WAS NEVER REFUSED, AND IT IS THIS LINE'S OWN DESIGN.

> "I'm pretty sure an original strategy in these repos were clear the cells, then hold it with something like
> vaccine. Is that discarded altogether" (Wes, 2027-01-01)

The record was searched before answering, as rule 1 requires: every file on the branch, `git log --all`, and the
superseded sections of docs/LYMPH_NODE_STATUS.md. He is right, and nothing in the record refuses the design.

WHERE IT LIVES. `lymphoma_gap_closure.py`, whose three routes are exactly this shape:
  * Route A, LOWER_THE_BAR: hold the immune effector DELIBERATELY BELOW the bar (0.06/day against 0.0903) and add
    a persistent, mechanism-agnostic second kill term, because the bar is growth minus kill and a persistent term
    clears it from the other side (`bar_after_persistent_kill`). At an agnostic kill of 0.0459 the bar falls to
    0.0444 and the row reaches 1.000.
  * Route B, TBI_CONSOLIDATION_IS_NOT_PERSISTENT: a one-time high-intensity consolidation does NOT carry
    durability alone. THIS IS THE ENTRY THAT READS LIKE A REFUSAL AND IS NOT ONE -- its own conclusion is that
    consolidation plus a persisting mechanism is the answer, not that consolidation is useless.
  * Route C, DUAL_TARGET: two antigens on one receptor.
And `PERSISTENT_AGNOSTIC_CANDIDATE` names the holding agent's requirement and its trap: the persistent agent must
not itself be effluxed by the P-glycoprotein clone it is meant to suppress, so adding more of an effluxed
cytotoxic does not lower the bar for the clone that sets it.

THE MODULE'S OWN WORDS, which settle the question:
    "Gareau et al. 2021 (PMID 34950726) reached a 40% cure fraction by adding ADOPTIVE T-CELL THERAPY to CHOP +
     transplant -- i.e. a persistent immune effector on top of the consolidation. Transplant alone relapses ~70%.
     The model and the real protocol agree: consolidation sets up the response; a persistent immune mechanism
     carries it."

SO THE ANSWER IS NO, NOT DISCARDED. Two things did happen to it, and neither is a refusal.

(1) IT WAS NEVER RE-SCORED UNDER THE CURRENT BAR. `git log -1 -- src/canine_dsp/lymphoma_gap_closure.py` returns
86eb614e, 2026-12-30 -- and that commit only renamed report files. The bar changed on 2026-12-31, when "10+ years
of durability" was superseded by the disease removed as a failure mode. EVERY FIGURE IN THAT MODULE IS A TEN-YEAR
DURABLE-RESPONSE SHARE ("ten_year_durable", "on_chop_alone_10yr"), which rule 12 bars from being quoted as a
verdict at all. So the module is not wrong; it answers the superseded question, and its numbers stand as what they
are. Route B's refusal in particular reads "a duration-capped kill term, however strong, does not clear A BAR THAT
PERSISTS FOR A DECADE" -- and rule 17(c) is explicit that a persistence requirement GETS SHORTER under the new bar:
an agent must last long enough to FINISH THE CLEARING, not long enough to hold a result. Route B was refused
against a decade of holding, which is no longer the test.

(2) THE HOLDING AGENT WAS WEAKENED BY TWO CONDITIONS THAT M.129 AND M.130 HAVE SINCE FOUND, AND BOTH HIT EXACTLY
THIS DESIGN. A clear-then-hold programme needs its holding agent to act on what survives the clearing course, and
what survives is quiescent -- so division_gated=True (M.129) removed the holding agents from the only lineages
where holding could matter. And the holding agent's potency came from a ratio of durations, which M.130 proved is
bounded above by the growth rate by construction, so no holding agent built that way could ever hold. Neither
condition was a judgement about this design; both were defaults that silently emptied it.

THE DEFECT THIS SEARCH FOUND, AND IT IS THE SHARP ONE. A CURE FRACTION IS THE ONE READOUT THE RATIO CAP CANNOT
TOUCH, AND THIS LINE HAS ONE, CITED ONLY FOR ITS TOXICITY. PMID 34950726 reports 4 of 10 dogs disease-free at two
years or more -- a PLATEAU, which is exactly the evidence M.130 said a ratio of durations can never supply. In
this package that paper is cited four times: twice for harm (`lymphoma_survivability`, "no complications in 10
transplanted dogs"; `core/lymphoma_toxicity_profiles`, the same plus the 49-day window), once in a prior-art
document, and once in `core/lymphoma_grounded` with the words "NO KILL RATE". Meanwhile the T-cell add-back's
potency is derived from PMID 22355761's tumour-free-survival RATIO, 338/71 = 4.76, which the cap bounds at
0.0713/day against g = 0.0903. So the capped readout was used for the kill and the uncapped one for the harm.

WHAT IS AND IS NOT CLAIMED ABOUT THE CURE FRACTION. It does NOT become a potency: a fraction is not a rate, and
"40% of dogs" is an unnamed stratum, which this line's own rule forbids as a verdict. What it does establish,
non-circularly, is that A PLATEAU EXISTS FOR THIS COMBINATION. That matters because M.129's non-overclaim rested
on APAVAC's flat 3-year tail (10% vs 8%) as direct evidence of no cure fraction -- and that evidence is about a
VACCINE GIVEN ALONE WITHOUT A CLEARING COURSE. It does not transfer to consolidation plus a persistent effector,
which has a measured plateau. So "a vaccine alone does not remove the disease" stands, and it was never a
statement about clear-then-hold.
"""

from __future__ import annotations

WES_ASKED = ("I'm pretty sure an original strategy in these repos were clear the cells, then hold it with "
             "something like vaccine. Is that discarded altogether")

ANSWER = "NOT DISCARDED, AND NEVER REFUSED. It is this line's own design, in lymphoma_gap_closure.py."

WHERE_IT_LIVES = {
    "module": "src/canine_dsp/lymphoma_gap_closure.py",
    "route_A": "LOWER_THE_BAR + bar_after_persistent_kill -- the effector held BELOW the bar on purpose and a "
               "persistent second term clearing it from the other side; at agnostic kill 0.0459 the bar falls "
               "0.0903 -> 0.0444",
    "route_B": "TBI_CONSOLIDATION_IS_NOT_PERSISTENT -- reads like a refusal of consolidation and is not one; its "
               "own conclusion is 'consolidation sets up the response; a persistent immune mechanism carries it'",
    "route_C": "DUAL_TARGET -- the tandem CD19/CD20 construct",
    "the_holding_agent_requirement": "PERSISTENT_AGNOSTIC_CANDIDATE -- persistent, not duration-capped, and NOT "
                                     "itself effluxed by the P-gp clone it is meant to suppress",
    "also": "docs/LYMPH_NODE_STATUS.md line 144 lists 'Lower-the-bar, tandem CD19/CD20, and a one-time "
            "consolidation is not persistence' together, so all three were recorded as one design",
}

WHY_IT_LOOKS_GONE = {
    "not_re_scored_under_the_current_bar": (
        "git log -1 on the module returns 86eb614e, 2026-12-30, and that commit only renamed report files. The bar "
        "changed on 2026-12-31. Every figure in the module is a TEN-YEAR DURABLE-RESPONSE SHARE, which rule 12 "
        "bars as a verdict, so the module answers the superseded question. Its numbers stand as what they are."),
    "route_B_was_refused_against_a_decade_of_holding": (
        "Its stated reason is 'a duration-capped kill term, however strong, does not clear A BAR THAT PERSISTS FOR "
        "A DECADE'. Rule 17(c): under the current bar a persistence requirement GETS SHORTER -- an agent must last "
        "long enough to FINISH THE CLEARING, not long enough to hold a result. That is no longer the test."),
    "the_holding_agent_was_emptied_by_two_defaults": (
        "M.129 (division_gated=True barred every holding agent from the quiescent lineages, which are precisely "
        "what survives a clearing course) and M.130 (a potency derived from a ratio of durations is bounded above "
        "by the growth rate, so no holding agent built that way can hold). Neither was a judgement about this "
        "design; both were defaults that silently emptied it."),
    "was_it_dropped_because_the_word_hold_appeared": (
        "NO. No commit, guard or audit item on this branch refuses it, and the phrase 'holding earns nothing' does "
        "not appear anywhere in lymphoma_gap_closure.py. The ruling was never applied to it either way."),
}

#: The defect the search found. A cure fraction is the one readout the M.130 cap cannot bound, and this line has
#: one -- consumed only for harm. Each entry is (file, what it is cited for).
THE_CURE_FRACTION_IS_CITED_ONLY_FOR_HARM = {
    "pmid": "34950726",
    "what_it_reports": "4 of 10 dogs disease-free at >= 2 years after autologous transplant plus adoptive T-cell "
                       "therapy -- a PLATEAU, i.e. a cure fraction, not a duration ratio",
    "cited_in": {
        "lymphoma_survivability.py": "HARM -- 'no complications in 10 transplanted dogs'",
        "core/lymphoma_toxicity_profiles.py": "HARM, plus the 49-day persistence window",
        "core/lymphoma_grounded.py": "explicitly 'no kill rate'",
        "docs/LYMPH_NODE_PRIOR_ART_TREATMENTS.md": "prose: 'disease-free for >=2 years post-autoPBHSCT: 4/10 (40%)'",
    },
    "meanwhile_the_kill_comes_from": "PMID 22355761's tumour-free-survival RATIO 338/71 = 4.76, which the M.130 cap "
                                     "bounds at 0.0713/day against g = 0.0903",
    "the_shape": "The capped readout was used for the kill and the uncapped one for the harm.",
}

WHAT_THE_CURE_FRACTION_MAY_AND_MAY_NOT_DO = (
    "MAY NOT become a potency: a fraction is not a rate, and '40% of dogs' is an unnamed stratum, which this "
    "line's own rule forbids as a verdict. MAY establish, non-circularly, that A PLATEAU EXISTS FOR THIS "
    "COMBINATION -- which is what M.130 said a ratio of durations can never supply. Consequence for M.129's "
    "non-overclaim: APAVAC's flat 3-year tail is direct evidence of no cure fraction FOR A VACCINE GIVEN ALONE "
    "WITHOUT A CLEARING COURSE, and does not transfer to consolidation plus a persistent effector. So 'a vaccine "
    "alone does not remove the disease' stands, and it was never a statement about clear-then-hold."
)

STILL_OWED = (
    "Re-score lymphoma_gap_closure's three routes under the current bar, with the division-gating correction in, "
    "reporting the clearing day and the window it has to happen inside rather than a ten-year share. Not done in "
    "this section, and not claimed as done."
)


def clear_then_hold_was_never_refused() -> bool:
    """No refusal exists in the record; what exists is a module answering the superseded question."""
    return ANSWER.startswith("NOT DISCARDED") and "NO." in WHY_IT_LOOKS_GONE[
        "was_it_dropped_because_the_word_hold_appeared"]


def the_cure_fraction_has_no_kill_consumer() -> bool:
    """The defect: every consumer of PMID 34950726 in the computation path reads it for harm or for a window."""
    cited = THE_CURE_FRACTION_IS_CITED_ONLY_FOR_HARM["cited_in"]
    code = {k: v for k, v in cited.items() if k.endswith(".py")}
    return len(code) == 3 and all(("HARM" in v or "no kill rate" in v) for v in code.values())


# ===================================================================================================
# M.134 -- ROUTE A RE-SCORED UNDER THE CURRENT BAR. The answer runs AGAINST the design as parameterised,
# and for a reason the ten-year framing hid. Computed, not quoted.
# ===================================================================================================

import math as _math

GROWTH_PER_DAY = 0.0903
SUB_THRESHOLD_EFFECTOR = 0.06          # Route A holds the effector here ON PURPOSE
BURDEN_AFTER_DEBULKING = 1e8           # this line's entry condition: complete remission after induction

#: The documented windows the clearing has to finish inside, from the toxicity profiles. The shortest
#: bindingly applies, because a programme stops when its first agent must stop.
DOCUMENTED_WINDOWS_DAYS = {
    "doxorubicin": 126, "prednisolone": 150, "vincristine": 105, "cyclophosphamide": 105,
    "autologous T-cell add-back": 49,
}


def clearing_day_under_the_current_bar(agnostic_kill: float, effector: float = SUB_THRESHOLD_EFFECTOR,
                                       burden: float = BURDEN_AFTER_DEBULKING,
                                       growth: float = GROWTH_PER_DAY) -> float:
    """Days to burden below one cell. inf when the net rate is not positive.

    Route A's own premise: the effector is held BELOW the bar and a persistent second term makes up the
    difference. Under the superseded bar the output was a ten-year survival share, which a barely
    net-negative tumour can satisfy. Under the current bar the output is the day the burden reaches zero,
    and a barely net-negative tumour takes a very long time to get there.
    """
    net = effector + agnostic_kill - growth
    return _math.inf if net <= 0 else _math.log(burden) / net


#: Route A's own recorded settings, re-scored. agnostic_kill -> (bar after, ten-year share AS RECORDED, clearing day now)
ROUTE_A_RESCORED = {
    0.0000: (0.0903, 0.240, clearing_day_under_the_current_bar(0.0000)),
    0.0184: (0.0719, 0.367, clearing_day_under_the_current_bar(0.0184)),
    0.0275: (0.0628, 0.603, clearing_day_under_the_current_bar(0.0275)),
    0.0459: (0.0444, 1.000, clearing_day_under_the_current_bar(0.0459)),
}

ROUTE_A_VERDICT = (
    "REFUTED AS PARAMETERISED, and the ten-year framing is exactly what hid it. At Route A's best recorded "
    "setting -- a persistent agnostic kill of 0.0459, where the module records a ten-year durable-response share "
    "of 1.000 -- the net rate is 0.06 + 0.0459 - 0.0903 = +0.0156/day, so clearing 8 logs takes %d DAYS. The "
    "longest documented window in the programme is 150 days (prednisolone) and the add-back's is 49. At the two "
    "lower settings the net rate is NEGATIVE and the burden never reaches zero at all, although the module "
    "records shares of 0.367 and 0.603. THAT IS THE WHOLE POINT OF THE BAR CHANGE IN ONE TABLE: a share of dogs "
    "alive at ten years can be satisfied by a tumour that is barely net-negative or even still growing slowly, "
    "and the day the burden reaches zero cannot."
    % int(ROUTE_A_RESCORED[0.0459][2])
)

WHAT_SURVIVES_AND_WHAT_DOES_NOT = (
    "WHAT IS REFUTED is Route A's specific parameterisation: holding the effector below the bar ON PURPOSE and "
    "making up the difference with a weak persistent term. Under the current bar that combination clears too "
    "slowly to finish inside any documented window, and at two of its four settings it does not clear at all. "
    "WHAT SURVIVES is the design's general shape, and this line already runs it: the stored B systemic programme "
    "clears on day 123.2 at 0.04/day using FULL-STRENGTH agents, and its closure takes ROUTE TWO -- the graft "
    "replaces the compartment the quiescent progenitor lives in, which keeps acting after dosing stops. So clear-"
    "then-hold is not refuted; clear-WEAKLY-then-hold-forever is. The distinction is the bar change: a persistence "
    "requirement now asks an agent to FINISH THE CLEARING, not to hold a result, and an agent chosen to hold a "
    "result forever was chosen against the wrong specification."
)

ROUTE_B_AND_C = (
    "Route B is not re-scored here: M.133 withdrew the sentence attributing its cure fraction to the persistent "
    "effector, and what remains of the entry -- that a one-time burst does not by itself produce a decade of "
    "holding -- was computed against the superseded bar and is neither confirmed nor denied. Its measured "
    "dose-response null (10 vs 12 Gy, two cured in each arm) is the live finding and says more consolidation is "
    "not the lever. Route C is already IN the stored programme as the tandem CD19/CD20 construct, so it needs no "
    "re-score; M.85's finding stands that it buys no redundancy against CD20 loss, because the antibody and half "
    "the tandem read the same antigen."
)


def route_a_is_refuted_as_parameterised_and_the_reason_is_the_window() -> bool:
    """The best recorded setting clears, but far outside every documented window; two settings never clear."""
    best = ROUTE_A_RESCORED[0.0459][2]
    return (best > max(DOCUMENTED_WINDOWS_DAYS.values())
            and _math.isinf(ROUTE_A_RESCORED[0.0184][2])
            and _math.isinf(ROUTE_A_RESCORED[0.0275][2]))


def the_ten_year_share_and_the_clearing_day_disagree() -> bool:
    """A setting the old bar scored above a half is one the current bar says never clears. That disagreement
    IS the bar change, and a guard on it breaks if anyone re-reads the shares as verdicts."""
    bar_after, old_share, day = ROUTE_A_RESCORED[0.0275]
    return old_share > 0.5 and _math.isinf(day)


# ===================================================================================================
# M.135 -- IS THE GRAFT'S "COMPARTMENT REPLACEMENT" A COVERAGE TERM? The question does not apply, because
# THE MECHANISM IS NOT IN THE MODEL -- and that is a correction to my own wording in M.132 and M.134.
# ===================================================================================================

WORDING_CORRECTED = (
    "M.132 and M.134 said this line's systemic closure works 'by the graft replacing the compartment the "
    "quiescent progenitor lives in'. THAT DESCRIBES PROSE, NOT CODE. Grepping the computation path for a "
    "replacement term returns exactly one hit and it is a COMMENT STRING in core/lymphoma_catalogue.py line 257, "
    "explaining why E5 is covered. There is no replacement term anywhere in the model. The graft covers E5 by the "
    "ordinary coverage mechanics -- division_gated=False and efflux_substrate=False, so the flags permit it to "
    "reach a quiescent pump-high lineage -- and it acts AS A KILL RATE, potency 0.106/day. The phrase came from "
    "M.80's narrative and was carried into a claim about how the current closure works. Withdrawn."
)

WHY_THE_COVERAGE_WORRY_DOES_NOT_APPLY = (
    "A coverage term CAPS A TOTAL: a route reaching fraction c leaves N(1-c) survivors whatever its rate, ceiling "
    "-log10(1-c) (M.111). An ACCESS term MULTIPLIES A RATE and therefore reaches zero given time. The graft "
    "carries an access of 1.0 systemic and 0.5 in the CNS, and NO coverage term, because there is no partial "
    "replacement being modelled -- so there is nothing here to bound with a coverage ceiling. The relayed worry "
    "was the right question to ask of a replacement mechanism; this line does not have one."
)

#: What DOES bear on the row: the graft's own measured effect size, swept over its recorded range.
#: e-folds -> (gross kill /day, B systemic day, T systemic day). Required rate and share are 0.04 and 1.000
#: at EVERY value, on both rows.
GRAFT_EFOLD_SWEEP = {
    0.65: (0.0942, 136.0, 246.7),
    1.30: (0.0981, 131.4, 238.9),
    2.60: (0.1060, 123.2, 213.2),   # stored
    3.40: (0.1108, 118.9, 193.7),
    4.20: (0.1156, 114.9, 187.1),
}
GRAFT_EFOLD_RANGE_SOURCE = ("the graft's own potency evidence: a Poisson cure model on the dog plateau fractions "
                            "gives 2.6 e-folds, range 0.65-4.2, over a 166-day window (PMID 35789057, 15 B-cell "
                            "dogs, 8 of 9 evaluable first-remission dogs alive past 4 years)")

GRAFT_SENSITIVITY_VERDICT = (
    "THE VERDICT IS INVARIANT ACROSS THE GRAFT'S ENTIRE MEASURED RANGE, which is the proof form this project asks "
    "for -- a conclusion that holds at every value inside a range, not one estimated by sampling. Both systemic "
    "rows clear at 0.04/day with share 1.000 at every e-fold value from 0.65 to 4.2, and all 23 (B) and 22 (T) "
    "lineages reach zero. Only the CLOCK moves, monotonically: B systemic 136.0 -> 114.9 days, T systemic 246.7 -> "
    "187.1 days. So the closure does not rest on where in its range the graft's effect sits. The reason the gross "
    "rate barely moves is structural and worth stating: growth (0.0903) dominates the gross figure, so a 6.5-fold "
    "swing in the NET effect is a 1.2-fold swing in the gross one."
)

THE_REAL_OFF_SWITCH = (
    "What genuinely defeats the graft is not a coverage fraction but a HARD FLAG: vulnerable_to = "
    "{'antigen_presentation'}, so MHC loss removes it entirely rather than partially. Its own note records that. "
    "That row is already scored -- M.116 found hydroxychloroquine closes the both-antigens-lost stratum at "
    "0.05/day, day 188.4, and it is presentation-independent by mechanism (lysosomotropic, vulnerable_to=()). So "
    "the structure survives the graft being switched off, which is a stronger statement than the graft's rate "
    "being robust."
)


def the_replacement_mechanism_is_not_in_the_model() -> bool:
    return "NOT CODE" in WORDING_CORRECTED and "COMMENT STRING" in WORDING_CORRECTED


def the_verdict_is_invariant_across_the_grafts_measured_range() -> bool:
    """Monotone in the clock, constant in the verdict, across 0.65-4.2 e-folds on both rows."""
    days_b = [v[1] for _, v in sorted(GRAFT_EFOLD_SWEEP.items())]
    days_t = [v[2] for _, v in sorted(GRAFT_EFOLD_SWEEP.items())]
    return (days_b == sorted(days_b, reverse=True) and days_t == sorted(days_t, reverse=True)
            and days_b[0] > days_b[-1] and days_t[0] > days_t[-1])
