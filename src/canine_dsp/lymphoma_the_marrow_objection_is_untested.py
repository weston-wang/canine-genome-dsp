"""M.224. THE MARROW OBJECTION I NAMED IN ADVANCE CANNOT BE TESTED WITH THE MACHINERY I HAVE, AND NAMING WHICH
GATE DID NOT EXECUTE IS THE ANSWER.

Row open at M.147, open now. Nothing scored. M.223's repair is UNTESTED, not refused and not admitted.
"""

#: WHAT WAS TO BE TESTED, named before searching per the habit that has saved three potency searches.
THE_OBJECTION = (
    "M.223 found a third repair for M.222's MCL-1 escape -- a CDK inhibitor -- and named its likely killer in "
    "advance: a pan-CDK inhibitor is myelosuppressive, and this row's MARROW axis stands at 0.9801 at the "
    "conservative quantile (M.211). The predicted outcome was an axis refusal of the kind M.207 delivered for "
    "marizomib."
)

#: WHAT THE CLEARING PATH RETURNS, AND WHY IT IS NOT AN ANSWER.
WHAT_WAS_RUN = {
    "the_run": "Degrader at M.222's derived central clonogenic kill (0.098/day) on the intrathecal route, plus a "
        "repair agent charged on MARROW, its load swept. At degrader CNS_LOCAL charges of both 0.00 and 0.60, "
        "the row clears with a repair MARROW load **up to and beyond 200**.",
    "WHY_200_IS_ABSURD_AND_THEREFORE_INFORMATIVE": "On this line's convention a load is a serious-event rate "
        "divided by the one-in-three budget, so **load 3.0 already means a 100% serious-event rate**. A row that "
        "tolerates 200 is not tolerating a drug; it is not pricing the axis at all. Any figure read off that "
        "sweep would be meaningless.",
}

#: A CORRECTION TO MY OWN REASONING, MADE IN THE SAME PASS.
THE_RIGGING_TEST_DID_NOT_TEST_WHAT_I_SAID = {
    "what_I_claimed_mid_pass": "On seeing the 200, I suspected the check could not fail, then ran a rig test -- "
        "setting each PROGRAMME agent's load to 99 -- found that it DID break the row, and concluded 'the check "
        "can fail, my suspicion was wrong and I tested too narrow a range'.",
    "WHY_THAT_CONCLUSION_WAS_WRONG": "The rig changed each agent's **AXIS as well as its load** (pump "
        "CNS_LOCAL -> MARROW, antibody CNS_LOCAL -> MARROW, and so on). Moving the pump off CNS_LOCAL REMOVES "
        "its CNS_LOCAL charge and changes the compartment derate, which is a different perturbation entirely. "
        "**SO THE RIG TEST SHOWED THAT MOVING AN AXIS BITES, NOT THAT A MARROW LOAD BITES**, and it does not "
        "license the sweep. The tell is in its own output: rigging an agent TO CNS_LOCAL was catastrophic while "
        "rigging the same agent TO MARROW was mild -- an axis asymmetry, which is the thing being questioned, "
        "not evidence about it.",
    "the_defect_class": "A check that cannot fail, validated by a check that tested something else. Both halves "
        "are rule 20(f)'s shape, and the second is the more dangerous because it manufactures a clean bill.",
}

#: THE ACTUAL ANSWER, AND IT IS A STATEMENT ABOUT WHICH GATE RAN.
WHICH_GATE_DID_NOT_EXECUTE = {
    "the_resolution": "The two behaviours are both CORRECT and they are different gates. The clearing/derate "
        "path prices harm that reduces DELIVERY INTO THE COMPARTMENT, which is why M.221's CNS_LOCAL curve is "
        "real: harm in the CNS compartment de-rates CNS delivery. **MARROW HARM DOES NOT REDUCE DELIVERY INTO "
        "THE BRAIN, so the clearing path rightly ignores it** -- its non-response is physiologically sound, not "
        "a bug.",
    "SO_THE_GATE_THAT_WOULD_REFUSE_A_MYELOSUPPRESSIVE_REPAIR_IS_THE_BUDGET_GATE": "And per M.221 the budget gate "
        "**does not execute for an injected candidate at all**: it prices agents through a second harm registry "
        "that `core.lymphoma_toxicity.PROFILES` does not reach, and returns ok=False with worst_axis 'no harm "
        "entry' and value inf at every load. **THE ONLY GATE THAT PRICES MARROW FOR A CANDIDATE IS THE ONE THAT "
        "DID NOT RUN.**",
    "THE_VERDICT": "**M.223's marrow objection is UNTESTED -- not refuted, and not survived.** The repair is "
        "neither admitted nor refused. Saying which gate did not execute is the answer the standing instruction "
        "asks for: 'say which guards did not execute rather than letting a count of the ones that did stand in "
        "for the suite'. A count of the clearing runs that passed would have stood in for exactly that.",
    "what_would_settle_it, and it is code rather than literature": "Populate the budget gate's own harm registry "
        "for an injected candidate, then re-run. That is a one-off repair to the machinery which every later "
        "candidate on every row of this line inherits, and it is now the highest-value thing owed here -- it "
        "blocks the marrow question, the M.221 curve's budget half, and any future candidate's affordability.",
}


def the_marrow_objection_is_untested_and_the_rig_test_was_invalid() -> bool:
    """Guard. Asserts the absurd tolerance is recorded with the convention that makes it absurd; that the
    mid-pass rig test is recorded as INVALID with the axis-change cause and its own self-contradicting
    output; that the clearing path's non-response is graded CORRECT rather than a bug; and that the verdict
    is UNTESTED with the non-executing gate named. A later pass reading the sweep as 'a marrow-charged repair
    fits', or the rig test as validating it, is what this forbids."""
    w = WHAT_WAS_RUN
    if "200" not in w["the_run"]:
        return False
    if "100% serious-event rate" not in w["WHY_200_IS_ABSURD_AND_THEREFORE_INFORMATIVE"]:
        return False
    r = THE_RIGGING_TEST_DID_NOT_TEST_WHAT_I_SAID
    if "AXIS as well as its load" not in r["WHY_THAT_CONCLUSION_WAS_WRONG"]:
        return False
    if "axis asymmetry" not in r["WHY_THAT_CONCLUSION_WAS_WRONG"]:
        return False
    if "tested something else" not in r["the_defect_class"]:
        return False
    g = WHICH_GATE_DID_NOT_EXECUTE
    if "physiologically sound, not" not in g["the_resolution"]:
        return False
    if "DID NOT RUN" not in g["SO_THE_GATE_THAT_WOULD_REFUSE_A_MYELOSUPPRESSIVE_REPAIR_IS_THE_BUDGET_GATE"]:
        return False
    if "UNTESTED" not in g["THE_VERDICT"]:
        return False
    if "neither admitted nor refused" not in g["THE_VERDICT"]:
        return False
    return "0.9801" in THE_OBJECTION
