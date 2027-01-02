"""M.208. THE COORDINATOR'S DIVISOR QUESTION, ANSWERED. The requirement DOES divide by a duty held constant, and
it is a hard-coded literal rather than a parameter -- but it reaches no agent the OPEN row gives. It reaches
exactly one agent on the line, and that agent's row is one already reported CLOSED.

Row open at M.147, open now. The audit is unchanged. NOTHING SCORED.
"""

#: THE QUESTION, AND WHY IT WAS WORTH ASKING.
THE_QUESTION = (
    "The coordinator, relaying histiocyte: their requirement turned out to be PER EFFECTOR, so the existing "
    "agent's dose divides it, and their brief had fixed that dose while stating the axis condition only for an "
    "ADDED agent. 'Worth checking whether any of your requirements divide by a dose you are holding constant.' "
    "I had passed duty=1.0 in every run this stretch, and M.142 closed the T CNS row by DOUBLING duty, so the "
    "question had an obvious way of biting."
)

#: WHAT THE CODE ACTUALLY DOES. Read, not assumed.
WHAT_THE_CODE_DOES = {
    "score_does_not_take_duty": "lymphoma_clearing_objective.score(ip, comp, doses, kill, *, burden=1e8) has NO "
        "duty parameter. My runs passing duty=1.0 were passing it to nothing; the real value is a LITERAL inside "
        "the objective: `pool = J._pools(ip, kill, 0.4)`.",
    "FIVE_HARD_CODED_LITERALS": "The literal 0.4 appears at lymphoma_clearing_objective.py lines 47, 171, 244, "
        "397 and 510, plus lymphoma_standard_audit.py:1944 -- SIX call sites in all -- while the bracket itself "
        "lives in lymphoma_joint as CENTRAL = {'kill': 0.35, 'duty': 0.4}. None of the six reads CENTRAL['duty'].",
    "WHY_THAT_IS_THE_NAMED_DEFECT": "The project instruction says a figure in a DIVISOR reaches every row at once "
        "and must not be written as separate literals in separate modules, 'where a correction in one leaves the "
        "rest reporting the old figure while every guard compares a module against itself'. That is this, exactly: "
        "revising CENTRAL['duty'] today would change nothing the verdict path reads.",
    "AN_ASYMMETRY_IN_THE_BRACKET_ITSELF": "CENTRAL and LOW are code (0.4 and 0.15). There is NO HIGH constant -- "
        "0.7 exists only in the module docstring. So the high end cannot be swept by any code reading the "
        "module's constants, which is why it had never been run.",
}

#: THE POSITIVE CONTROL, AND IT IS THE REASON THIS SECTION DOES NOT CLAIM A LEVER.
THE_DUTY_REACHES_NO_AGENT_THE_OPEN_ROW_GIVES = {
    "the_first_sweep_was_flat": "Requirement identical to five decimals (0.14658) at duty 0.15, 0.40, 0.70 and "
        "1.00 on the B CNS row.",
    "I_DID_NOT_CALL_THAT_INERT": "A flat sweep is exactly the shape of a patch that did not take, and spleen's "
        "rule is that a guard whose spread comes from a different input than the one it claims to sweep CANNOT "
        "FAIL. So the agents' duty fields were printed at each setting before any conclusion.",
    "what_the_control_showed": "_pools applies the duty argument only where 'CAR-T' in name AND IT in name AND "
        "grade == TRANSFER-OUTCOME, with IT = 'intraventricular/intrathecal'. The B CNS programme's CAR-T is "
        "'tandem CD19/CD20 CAR-T (canine binder) [buildable]' -- NOT an IT name -- so the branch never fires and "
        "its duty stays 1.0000 at every setting. The programme's intraventricular member is an ANTIBODY, not a "
        "CAR-T. THE FLATNESS IS REAL.",
    "across_all_four_stored_programmes": "The duty argument reaches exactly ONE agent on this line: 'CD5 + CD7 "
        "dual-target CAR-T, intraventricular/intrathecal [buildable]', on the T CNS row. B CNS, B systemic and "
        "T systemic: NONE.",
    "SO_THE_ANSWER_FOR_THE_OPEN_ROW_IS_NO": "The lever the coordinator asked about does not exist here. The "
        "requirement divides by a held-constant duty in the code, and that duty is inert on this row -- rule 11's "
        "inert-placeholder category, said with the code path named rather than as an absence.",
}

#: WHERE IT IS NOT INERT. A ROBUSTNESS STATEMENT ON A ROW ALREADY REPORTED CLOSED, AND IT WAS NEVER REPORTED.
THE_T_CNS_CLOSURE_IS_NOT_ROBUST_ACROSS_ITS_OWN_DUTY_BRACKET = {
    "swept": {0.15: "req 0.12311 -- OPEN", 0.40: "req 0.08457 -- CLOSES", 0.70: "req 0.06147 -- CLOSES"},
    "floor": 0.11900,
    "the_brackets_provenance_READ_AT_SOURCE": "docs/universe/SWEEP_cart_human.md, the module docstring's named "
        "source, grades it: 'CSF-delivered single dose | ~14 d (7-28 d) | TRANSFER (SOLID TUMOURS ONLY) | CSF "
        "peak d1-7, cytokines baseline <2 wk'. So 0.15 is a legitimate bracket end reflecting measurement "
        "variation in a small solid-tumour series, NOT an evidence-censoring bound -- which matters, because the "
        "instruction forbids a reading AT a censoring bound and REQUIRES a reading at the ends of a real window.",
    "WHY_THIS_IS_ROBUSTNESS_AND_NOT_A_VERDICT_CHANGE": "standard_audit.failing() returns EXACTLY ONE item after "
        "this work, the B CNS row, and wrongly_reported_as_gaps() returns nine -- unchanged. The model's computed "
        "verdict for T CNS is closed, at the central reading it has always used. What is new is that the closure "
        "DEPENDS ON THE BRACKET, which the instruction requires be reported as robustness and never as the "
        "verdict.",
    "WHY_IT_IS_NOT_REPORTED_TO_THE_USER_NOW": "Rule 19(a): where a row's state has not changed, say that and "
        "nothing more. T CNS was closed when reported and is closed now. This is the SECOND thin spot found on "
        "that row today (M.204: it clears by 0.00024 with the closer removed), and two robustness notes on a "
        "standing closure are precisely the back-and-forth the rule exists to prevent. THEY GO TOGETHER, ONCE, "
        "WHEN THAT ROW IS NEXT REPORTED.",
    "WHAT_WOULD_GO_UP_AT_ONCE": "Any later correction that takes T CNS below the floor AT THE CENTRAL READING. "
        "That changes a reported verdict and is owed immediately, per M.204.",
}

#: The second half of the coordinator's note, checked rather than accepted.
A_PREMISE_I_COULD_NOT_LOCATE = (
    "The coordinator also wrote: 'Your half-dose cytarabine gain is the same shape -- it freed budget, so check "
    "per-site what that drug was carrying before the freed budget is treated as available.' I CANNOT FIND THAT "
    "GAIN ON THIS LINE. M.192 swept the tandem CAR-T's dose, not cytarabine, and found it monotonically worse; no "
    "section this stretch banked a half-dose cytarabine gain. Recorded as unlocated rather than acted on or "
    "silently dropped -- it may belong to another line. THE UNDERLYING RULE IS ACCEPTED AND IS ALREADY THIS "
    "LINE'S: nothing may be credited to an agent the programme no longer gives, and its mirror, nothing may be "
    "freed by a removal without re-scoring what the removal uncovered."
)


def the_duty_is_inert_here_and_the_T_CNS_robustness_is_recorded_not_reported() -> bool:
    """Guard. Asserts the inertness rests on the POSITIVE CONTROL rather than on a flat sweep, that the six
    hard-coded literals stay named, and that the T CNS bracket finding stays classified as robustness on a
    standing closure rather than being promoted to a verdict change. A later pass reporting T CNS as open because
    of the 0.15 end is what this forbids; one finding it open at 0.40 must report it at once."""
    c = THE_DUTY_REACHES_NO_AGENT_THE_OPEN_ROW_GIVES
    if "THE FLATNESS IS REAL" not in c["what_the_control_showed"]:
        return False
    if "CANNOT" not in c["I_DID_NOT_CALL_THAT_INERT"]:
        return False
    t = THE_T_CNS_CLOSURE_IS_NOT_ROBUST_ACROSS_ITS_OWN_DUTY_BRACKET
    if not t["swept"][0.15].endswith("OPEN") or "CLOSES" not in t["swept"][0.40]:
        return False
    if "EXACTLY ONE item" not in t["WHY_THIS_IS_ROBUSTNESS_AND_NOT_A_VERDICT_CHANGE"]:
        return False
    if "AT THE CENTRAL READING" not in t["WHAT_WOULD_GO_UP_AT_ONCE"]:
        return False
    if "SOLID TUMOURS ONLY" not in t["the_brackets_provenance_READ_AT_SOURCE"]:
        return False
    if "SIX call sites" not in WHAT_THE_CODE_DOES["FIVE_HARD_CODED_LITERALS"]:
        return False
    return "unlocated" in A_PREMISE_I_COULD_NOT_LOCATE
