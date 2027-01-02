"""M.149. THE T SYSTEMIC MARROW ROW, DECIDED ACROSS THE RANGE ITS OWN SOURCE SUPPORTS -- AND TWO OF MY OWN
M.148 CLAIMS WITHDRAWN.

Wes's standing rule is that where an answer would otherwise rest on a measurement, the model is upgraded and RUN
over the admissible range. Done here, and the row is OPEN across that range except at a single extreme point which
this line's own M.145 reading refutes. That is a verdict as an inequality, not a share.

TWO WITHDRAWALS FIRST, BOTH MINE, BOTH FROM M.148 EARLIER TONIGHT.
(1) "`posterior_bound_scale` has no path into `two_phase_budget`, so the line cannot apply its own harm posteriors
    where verdicts are made" -- WRONG, WITHDRAWN. `budget_ok` has ALWAYS read each agent's own posterior, via
    `lymphoma_unknowns_mc._tox_draws(..., "derived")` at its `level` quantile, and M.140 already un-floors it on
    the anchored axis and on every axis ORGAN_OF_INJURY copied from it. The wiring exists and has existed since
    M.140. What is true is much narrower: `lymphoma_corner_search`'s SEPARATE 97.5th-percentile vector is not what
    the budget consumes, and the budget floors the posterior at the stored judgement on every UNANCHORED axis --
    which M.140 argued for explicitly, because one multiplier per agent applied to a whole profile would otherwise
    let an axis with no evidence be scaled down by another axis's posterior. I read a second, parallel piece of
    machinery as the only one and reported the capability as missing.
(2) "oral cytarabine carries 0.600 of the phase-2 MARROW axis" -- WITHDRAWN AS AN ATTRIBUTION. Its unscaled charge
    is load 0.350 x dose 1.00 = 0.350. The 0.600 is the ALLOGENEIC GRAFT's. My M.148 decomposition was a
    leave-one-out, and the graft could not be left out (it is compartment-replacing, so dropping it removes the
    phase-2 structure and the call raised), while dropping oral cytarabine moved the total by 0.600 for reasons
    including the restructuring rather than its own charge. A LEAVE-ONE-OUT DELTA AND AN UNSCALED CHARGE ARE
    DIFFERENT QUANTITIES and I reported one as the other. Unscaled MARROW charges, for the record: graft 0.600,
    oral cytarabine 0.350, dual-target CAR-T 0.292 (at dose 0.73), hydroxychloroquine 0.200, cyclophosphamide
    0.071 (at 0.24), dTERT and T-cell add-back 0.000.
    WHAT SURVIVES, AND IT IS THE PART THAT MATTERED: a cheaper closer still cannot fix this row. Removing
    hydroxychloroquine leaves 0.999 against 1.0, so that conclusion stands on the leave-one-out, which is the
    right instrument for it.

THE REAL DEFECT, AND IT IS THE ONE WORTH HAVING. `counts_for("cytarabine ocfosfate, oral continuous", "MARROW")`
returns None, so that axis is floored at the stored judgement and the posterior cannot speak on it -- even though
the stored 0.346 IS (3/26)/(1/3) from PMID 31769013, as M.145 verified at source. The counts for the SAME 26-dog
cohort ARE wired for the CRI forms, as (9, 26) on MARROW and (5, 26) on GI; the oral form matches neither prefix,
so one paper's evidence reaches two of its three formulations. That is the lookup-by-name defect this project
names: `counts_for` does prefix matching and a name that matches nothing returns None instead of raising.
"""
from __future__ import annotations

#: THE SWEEP. Phase-2 worst axis and value for the stored T systemic programme with the closer, as the grade >=3
#: marrow event count for the oral form is varied over the range PMID 31769013 supports. M.145 read that paper at
#: source: 3 of 26 grade III-IV thrombocytopenia CONFIRMED, plus nine dogs with neutropenia "grade I or II in most
#: cases" so UP TO FOUR more could be grade III-IV -- hence 3 to 7 of 26, and nothing in the paper excludes any
#: value in it. Above k=5 the binding axis moves to GI, because one multiplier per agent scales its whole profile.
SWEEP = {
    3: ("MARROW", 0.914, True),    # 11.5% -- the ONLY passing point, and it is the extreme low end
    4: ("MARROW", 1.007, False),   # 15.4%
    5: ("MARROW", 1.096, False),   # 19.2%
    6: ("GI", 1.207, False),       # 23.1%
    7: ("GI", 1.326, False),       # 26.9% -- M.145's fuller grade >=3 reading
}
UNWIRED_TODAY = ("MARROW", 1.079, False)  #: what the row reads now, floored at the stored judgement
ADMISSIBLE_RANGE = (3, 7)
DENOMINATOR = 26

#: THE VERDICT, AS AN INEQUALITY. The row closes if and only if the grade >=3 marrow event count is EXACTLY the
#: minimum of its admissible range. It fails at every other value, and it fails as it stands today. So the row is
#: OPEN, and wiring the missing counts does not rescue it -- it only moves WHERE it fails. Reading it at k=3 would
#: be reading a bound at its flattering end against this line's own source reading, which the standing rules bar.
#: SUPERSEDED AT M.151, AND THE CONCERN IS RESOLVED RATHER THAN MOVED. Everything below was computed at the
#: then-stored oral cytarabine dose of 1.0. M.151 backed that dose to 0.50 -- because the agent carried 55.6% of
#: the failing axis for 0.2 days of clearing and defeats no escape -- and AT 0.50 THE ROW PASSES ACROSS THE WHOLE
#: COUNTS RANGE: k=3 -> 0.696, k=4 -> 0.742, k=5 -> 0.787, k=6 -> 0.830, k=7 -> 0.872, unwired 0.779, every one
#: inside 1.0. So the verdict no longer turns on the counts question in EITHER direction, and the decision below
#: not to wire a single value stands for the reason given rather than because it would decide anything.
SWEEP_AT_THE_M151_DOSE = {3: 0.696, 4: 0.742, 5: 0.787, 6: 0.830, 7: 0.872}
SUPERSEDED_AT_M151 = True

THE_VERDICT = (
    "OPEN. Closes only at k=3 of 26, the extreme low end of the range its own source supports, and fails at k=4 "
    "through 7 as well as at today's floored reading. M.145 established that k=3 UNDERCOUNTS, because grade "
    "III-IV neutropenia is uncharged, so the passing point is the one the evidence argues against. The failure "
    "is therefore not sensitive to the wiring question at all, which is why the wiring is reported as a defect "
    "to repair rather than as a route to closing the row."
)

#: DELIBERATELY NOT WIRED TO A SINGLE VALUE. Writing (3, 26) into TRIAL_COUNTS would flip this row to PASSING on
#: the reading M.145 refuted; writing (7, 26) would assert the top of a range whose upper half is inferred from
#: "most cases". Neither is a measurement. So the counts stay out of the verdict path and the range is carried
#: here with the swept verdict, which is the form the standing rules ask for: a prior whose mass sits where the
#: evidence does not exclude, and a verdict computed at both ends at once.
WHY_NO_SINGLE_VALUE_IS_WIRED = True


def the_row_was_open_across_its_admissible_range_at_the_old_dose() -> bool:
    """Guard on the SUPERSEDED state: at the 1.0 dose at most one point passed and it was the minimum. Kept
    because it is the evidence that justified changing the dose, not because it is the live verdict."""
    passing = [k for k, (_, _, ok) in SWEEP.items() if ok]
    return passing == [ADMISSIBLE_RANGE[0]] and not UNWIRED_TODAY[2]


def the_counts_question_no_longer_decides_the_row() -> bool:
    """Guard on the LIVE state: at the M.151 dose every point in the range is inside the allowance, so the
    closure is robust to the whole admissible range of the evidence that used to decide it. If any point
    returns above 1.0 the closure is no longer range-robust and must be re-reported."""
    return (SUPERSEDED_AT_M151 and set(SWEEP_AT_THE_M151_DOSE) == set(SWEEP)
            and max(SWEEP_AT_THE_M151_DOSE.values()) < 1.0)


def the_sweep_covers_exactly_the_range_the_source_supports() -> bool:
    """Guard against a sweep that stops short of the unfavourable end -- the defect M.141 found in the window."""
    return set(SWEEP) == set(range(ADMISSIBLE_RANGE[0], ADMISSIBLE_RANGE[1] + 1))


def the_binding_axis_migrates_rather_than_simply_rising() -> bool:
    """Guard: above k=5 the worst axis becomes GI, which is the documented one-multiplier-per-agent behaviour and
    not an error. Asserted so that a later reader does not treat the MARROW figure as the whole story."""
    return {v[0] for v in SWEEP.values()} == {"MARROW", "GI"} and SWEEP[7][0] == "GI"


def my_two_m148_claims_are_withdrawn_rather_than_edited_away() -> bool:
    """Guard: both withdrawals stay on the record with their reasons, per the standing rule that a withdrawn
    claim is recorded and not deleted."""
    d = __doc__ or ""
    return ("WRONG, WITHDRAWN" in d and "WITHDRAWN AS AN ATTRIBUTION" in d
            and "A LEAVE-ONE-OUT DELTA AND AN UNSCALED CHARGE ARE" in d)


def the_closer_conclusion_survives_both_withdrawals() -> bool:
    """Guard: the part of M.148 that mattered is unaffected. Removing the closer leaves 0.999 against 1.0, so a
    cheaper closer cannot fix the row, and that rests on the leave-one-out, which is the right instrument."""
    return "a cheaper closer still cannot fix this row" in (__doc__ or "")
