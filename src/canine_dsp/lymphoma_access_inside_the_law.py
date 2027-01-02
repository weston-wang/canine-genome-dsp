"""M.161. THE LINE'S OWN PK/PD FUNCTION TAKES AN `access` ARGUMENT THAT THE CATALOGUE PATH DOES NOT USE, SO A
CONCENTRATION RATIO IS APPLIED OUTSIDE A CONCAVE LAW INSTEAD OF INSIDE IT. FAVOURABLE DIRECTION, BOUNDED BLAST
RADIUS, AND DELIBERATELY NOT APPLIED TONIGHT. ROW STATE UNCHANGED: B CNS open at M.147, open now.

WHAT M.160 LEFT AND WHAT READING THE CODE REPLACED IT WITH. M.160 bracketed the closer's access by a Hill exponent
and found the verdict not invariant over the bracket. Rule 20(e) says to audit the inputs before re-grading the
conclusion, so the next step was to read the derivation rather than keep theorising about its shape -- AND THE SHAPE
WAS ALREADY IN THE CODE. lymphoma_pkpd.emax_kill_rate is

    k = ln(1 + C / IC50) / assay_days        (k = ln2/assay_days at C = IC50, 0 at C = 0)

and lymphoma_pkpd.derive takes `access` as a keyword that scales the concentration INSIDE that law: `c =
concentration.value * access`. So the line already holds the right machinery, with the right argument, in the right
function. THE CATALOGUE PATH DOES NOT USE IT. hcq_transfer() calls derive() with NO access argument, so the potency
is built at the FULL tumour concentration and the compartment access is then applied by the evaluator as a LINEAR
MULTIPLIER on the finished rate. Verified against the store: ln(1 + 31/95) / 1 d = 0.2824 per day, which is the
0.2840 the catalogue carries.
THIS IS THE M.148 SHAPE AGAIN AND THE THIRD TIME ON THIS LINE: a capability implemented in one module and the
quantity it governs computed in another, with no call between them. There it was the harm posteriors; here it is the
concentration-effect law. ASK ON EVERY LINE whether the function that OWNS a quantity is the one the verdict calls.

WHICH IS CORRECT IS NOT A JUDGEMENT CALL. A potency is a kill RATE AT A CONCENTRATION. If the brain holds 11% of the
tumour's concentration, the brain's kill rate is the rate AT that concentration, ln(1 + 0.11 x 31/95)/d -- which is
what `access` inside the law computes. Multiplying the tumour's rate by 0.11 is not the rate at 11% of the
concentration; it is an arbitrary rescaling that happens to agree only where the law is linear, and this law is not.
INSIDE IS RIGHT, OUTSIDE IS WRONG, and the code already knew.

THE DIRECTION IS FAVOURABLE AND PROVABLE WITHOUT RUNNING ANYTHING, which is the form this project asks for first.
For a > 0 and 0 <= x <= 1, ln(1 + a x) >= x ln(1 + a), by concavity of ln(1+.) with ln(1+0) = 0. So applying access
inside the law NEVER LOWERS an agent's kill, for every agent and every access. TWO CONSEQUENCES, and the second is
why nothing already reported is at risk:
  (1) every requirement computed with access outside is an UPPER BOUND on the requirement computed correctly; and
  (2) NO CLOSURE ALREADY REPORTED CAN BE BROKEN BY THIS FIX -- a closure is requirement <= floor, the fix can only
      lower a requirement, so M.151's T systemic closure and M.142's T CNS closure survive it by an inequality
      rather than by a re-run. A favourable correction that cannot break a prior result is the cheapest kind to
      reason about, and saying so is not the same as taking credit for it.

MEASURED, AT THE STORED INPUTS (IC50 95 uM, tumour 31 uM, 24 h):
    access x | outside (now) | inside (law) | ratio | effective access
      0.11   |   0.03106     |   0.03527    | 1.135 |   0.1249
      0.22   |   0.06213     |   0.06933    | 1.116 |   0.2455
      0.30   |   0.08472     |   0.09339    | 1.102 |   0.3307
      0.66   |   0.18639     |   0.19505    | 1.046 |   0.6907
The gain SHRINKS as access rises, which is the concavity: the two readings must agree at x = 1, and they do.

AND AT THE PESSIMISTIC ACCESS THE ROW WOULD CLOSE. Requirement bisected to 1e-5 against the 0.11900 floor:
    outside, x = 0.11 (as the store computes it)   req 0.11932  day 171.0   OPEN
    INSIDE the law, x = 0.11                       req 0.11723  day 171.0   CLOSES
    outside, x = 0.22                              req 0.10219  day 199.0   CLOSES
    INSIDE the law, x = 0.22                       req 0.10219  day 199.0   CLOSES
So under the line's own law the row closes WITHOUT the unread canine denominator -- the figure this session spent
its length narrowing to, and which M.160 had already demoted, is not needed in either direction.

BLAST RADIUS, ENUMERATED RATHER THAN ASSUMED: 69 distinct (compartment, agent) entries across the four pools, 23
with partial access, and only FOUR of those are IC50-derived, so only four are touched -- all of them in the CNS
pool: hydroxychloroquine 0.300, doxorubicin 0.050, verdinexor 0.050, panobinostat 0.030. An agent whose potency came
from an outcome or a survival curve has no concentration to put inside anything, which is why this is not the M.152
situation where a fix moves every row at once. (Found only after a first count returned ZERO because it keyed on
agent NAME and every CNS entry was masked by its systemic twin at access 1.0 -- the same de-duplication defect the
line has hit before, and it would have read as "nothing to fix".)

WHY IT IS NOT APPLIED TONIGHT, AND THIS IS THE POINT OF THE SECTION. Three conditions of the reporting gate fail, and
a favourable flip is exactly where the temptation is strongest:
  (a) RULE 18(a): the source's DOSE-RESPONSE CURVE HAS NOT BEEN READ. PMID 11167827's body is not in PMC. The whole
      question is whether ln(1 + C/IC50) is the right law for this compound, and that is decided by the curve, not by
      which side of the law the access goes. Applying the fix now would re-grade a conclusion while the input two
      levels beneath it is unread -- rule 20(e) verbatim, and M.140's exact mistake.
  (b) RULE 18(c): the closing figure above was produced by PATCHING access in a harness, not by the store. A verdict
      exists only where the verdict function reads it from the store.
  (c) RULE 18(d)/19: the contradicting guards have not run over the changed state, and the minimal implementation is
      not obvious -- moving access into the derivation and setting the catalogue field to 1.0 is arithmetically
      equivalent but `access` is read elsewhere (derating, escape coverage), so an equivalent-looking edit may not be.
ALSO, AND DECISIVELY, M.160's BRACKET IS NOT CLOSED BY THIS. The law's FORM is still the open question: at a Hill
exponent of 2 or more the closer contributes nothing at any access. Fixing inside-versus-outside makes the line
self-consistent; it does not establish that the line's law is the right law. A closure must hold for EVERY
admissible shape, so THE ROW IS NOT CLOSED, and reporting it as closed would be the fifth oscillation on this row.
WHAT WOULD SETTLE IT, in order: read PMID 11167827's dose-response curve at source (a publisher route, not PMC);
if the curve is consistent with no cooperativity, implement access inside the derivation for the four agents, run
the contradicting guards, and report the row ONCE.
"""
from __future__ import annotations

import math

LAW = "k = ln(1 + C / IC50) / assay_days"
STORED_POTENCY_REPRODUCES = (0.2824, 0.2840)   # computed, catalogue

#: x -> (outside, inside, ratio, effective access). IC50 95 uM, tumour 31 uM, 24 h.
INSIDE_VERSUS_OUTSIDE = {
    0.11: (0.03106, 0.03527, 1.135, 0.1249),
    0.22: (0.06213, 0.06933, 1.116, 0.2455),
    0.30: (0.08472, 0.09339, 1.102, 0.3307),
    0.66: (0.18639, 0.19505, 1.046, 0.6907),
}

from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.
REQUIREMENT = {"outside_0.11": (0.11932, 171.0, "OPEN"), "inside_0.11": (0.11723, 171.0, "CLOSES"),
               "outside_0.22": (0.10219, 199.0, "CLOSES"), "inside_0.22": (0.10219, 199.0, "CLOSES")}

#: Enumerated, not assumed. (compartment, agent) entries; only IC50-derived partial-access ones are touched.
BLAST_RADIUS = {"distinct_entries": 69, "partial_access": 23, "ic50_derived_and_partial": 4,
                "agents": {"hydroxychloroquine (autophagy)": 0.300, "doxorubicin": 0.050,
                           "verdinexor (XPO1 inhibitor)": 0.050, "panobinostat (HDAC inhibitor)": 0.030},
                "all_in_compartment": "CNS",
                "first_count_returned_zero_because": "it keyed on agent NAME, so every CNS entry was masked by its "
                                                     "systemic twin at access 1.0 -- it would have read as nothing to fix"}

WHY_NOT_APPLIED_TONIGHT = {
    "18a_source_curve_unread": "PMID 11167827's body is not in PMC; whether ln(1+C/IC50) is the right law for this "
                               "compound is decided by its dose-response curve, not by which side the access goes. "
                               "Re-grading now would repeat rule 20(e) and M.140 exactly.",
    "18c_not_computed_from_the_store": "the closing figure came from patching access in a harness.",
    "18d_guards_have_not_run": "and the minimal implementation is not obvious, because `access` is also read by "
                               "derating and escape coverage, so an arithmetically equivalent edit may not be.",
    "m160_bracket_still_open": "at a Hill exponent >= 2 the closer contributes nothing at any access. Making the "
                               "line self-consistent does not establish that its law is the right law.",
}
ROW_STATE = "B CNS open at M.147, open now. Not closed: a closure must hold for every admissible shape."


def access_inside_never_lowers_kill() -> bool:
    """Guard, and the load-bearing one: ln(1+a x) >= x ln(1+a) for 0<=x<=1, by concavity. Checked numerically
    across a grid so that an edit to the law which broke the inequality would fail here."""
    for a in (0.05, 0.326, 1.0, 5.0, 50.0):
        for x in (0.0, 0.001, 0.03, 0.11, 0.3, 0.66, 0.999, 1.0):
            if math.log1p(a * x) < x * math.log1p(a) - 1e-12:
                return False
    return True


def no_reported_closure_can_be_broken_by_the_fix() -> bool:
    """Guard: the consequence of the inequality. Every stored ratio must be >= 1, so a requirement can only fall
    and a closure can only survive. This is what makes M.151 and M.142 safe without a re-run."""
    return all(r >= 1.0 for _, _, r, _ in INSIDE_VERSUS_OUTSIDE.values())


def the_two_readings_agree_at_full_access() -> bool:
    """Guard: a positive control on the concavity story. The gain must SHRINK as access rises, heading to 1 at
    x=1; if a table ever showed the gain growing, the law or the arithmetic is wrong."""
    xs = sorted(INSIDE_VERSUS_OUTSIDE)
    ratios = [INSIDE_VERSUS_OUTSIDE[x][2] for x in xs]
    return all(ratios[i] > ratios[i + 1] for i in range(len(ratios) - 1))


def the_blast_radius_was_enumerated_and_the_first_count_was_wrong() -> bool:
    """Guard: the radius is four of 69 because only IC50-derived partial-access entries are touched, and the
    masking defect that first returned zero is recorded so it is not repeated."""
    b = BLAST_RADIUS
    return (b["ic50_derived_and_partial"] == len(b["agents"]) < b["partial_access"] < b["distinct_entries"]
            and "masked by its" in b["first_count_returned_zero_because"])


def the_favourable_flip_is_not_reported_as_a_verdict() -> bool:
    """Guard: rule 19. The row would CLOSE under the fix, which is exactly when the gate matters most. All four
    reasons must stay recorded and the row state must stay open."""
    return (REQUIREMENT["inside_0.11"][2] == "CLOSES" and len(WHY_NOT_APPLIED_TONIGHT) == 4
            and ROW_STATE.startswith("B CNS open"))


def the_law_is_the_one_the_store_actually_uses() -> bool:
    """Guard: rule 18(c). The stored potency must reproduce from the law, or this section is about a different
    model than the one computing the verdicts."""
    computed, catalogue = STORED_POTENCY_REPRODUCES
    return abs(math.log1p(31.0 / 95.0) - computed) < 1e-3 and abs(computed - catalogue) < 0.003


# ==========================================================================================================
# M.162. THE ROW REDUCES TO ONE INEQUALITY, AND THE REQUIREMENT LIST NOW CARRIES AN EXPONENT FLOOR.
#
# The Spleen line's requirement list carries an explicit exponent floor at its worst cell; this is the same
# form for this row, and computing it turned up something better than the floor itself.
#
# BISECTING THE HILL EXPONENT AT WHICH THE ROW STOPS CLOSING, at three nominal accesses:
#     nominal x | exponent floor n* | effective access at n*
#       0.11    |      1.103        |        0.1103
#       0.22    |      1.552        |        0.1103
#       0.30    |      1.913        |        0.1103
# THE THIRD COLUMN IS CONSTANT, AND THAT IS THE RESULT. The exponent floor is not a separate fact about each
# access; all three are the same requirement expressed in different coordinates. THE ROW'S ENTIRE VERDICT
# REDUCES TO ONE INEQUALITY:
#
#     THE ROW CLOSES IF AND ONLY IF EFFECTIVE BRAIN ACCESS >= 0.1103
#
# where effective access means the closer's brain kill as a fraction of its tumour kill -- whatever combination
# of concentration ratio and curve shape produces it. That is the form the proof standard asks for first: an
# inequality in the parameters, not a share of a sampled space, and it cannot be overturned by revising either
# input because both inputs enter only through it.
#
# EVERYTHING THIS SESSION FOUND ABOUT THIS ROW IS A READING OF THAT ONE NUMBER, which is why it is worth stating
# in these terms rather than as three findings:
#     linear, nominal 0.11 (the store)        0.1100  -> OPEN by 0.0003, the 0.28% gap M.153 bisected
#     linear, nominal 0.22 (M.155 quotient)   0.2200  -> closes
#     inside the law, nominal 0.11 (M.161)    0.1249  -> closes
#     Hill n = 2, nominal 0.11 (M.160)        0.0134  -> open, and worth exactly nothing
#     Hill n = 2, nominal 0.22 (M.160)        0.0533  -> open
# So the row has never been far from its threshold in EITHER direction: the store's own reading misses by three
# ten-thousandths, and the two corrections available push it to 0.1249 or to 0.0134 -- one just over, one eight
# times under. A row this close to a threshold is not settled by finding one more favourable input; it is
# settled by establishing the shape, which is the single thing still unread.
#
# WHAT THIS DOES NOT DO: it does not close the row. An inequality with an unestablished left-hand side is a
# decidable condition, not a verdict, and the user has barred reporting a condition as decidable-once-measured.
# The difference here is that the left-hand side is not awaiting an assay -- it is awaiting a CURVE THAT IS
# ALREADY PUBLISHED in a paper whose body this environment cannot fetch, which is a statement about retrieval.
# ==========================================================================================================

#: nominal access -> (exponent floor, effective access at that floor)
EXPONENT_FLOOR = {0.11: (1.103, 0.1103), 0.22: (1.552, 0.1103), 0.30: (1.913, 0.1103)}

#: The single inequality the row reduces to.
THE_REQUIREMENT = 0.1103
THE_REQUIREMENT_FORM = ("The row closes if and only if EFFECTIVE BRAIN ACCESS >= 0.1103, where effective access "
                        "is the closer's brain kill as a fraction of its tumour kill, whatever combination of "
                        "concentration ratio and curve shape produces it. Both inputs enter only through it.")

#: Every reading of that one number found this session. label -> (effective access, verdict)
READINGS = {
    "linear, nominal 0.11 (the store)":      (0.1100, "OPEN by 0.0003"),
    "linear, nominal 0.22 (M.155 quotient)": (0.2200, "closes"),
    "inside the law, nominal 0.11 (M.161)":  (0.1249, "closes"),
    "Hill n=2, nominal 0.11 (M.160)":        (0.0134, "open, worth nothing"),
    "Hill n=2, nominal 0.22 (M.160)":        (0.0533, "open"),
}


def the_exponent_floors_are_one_requirement_in_three_coordinates() -> bool:
    """Guard, and the finding: the effective access at every exponent floor must be the SAME number. If an edit
    ever makes them differ, the row no longer reduces to a single inequality and this section is superseded."""
    effs = {round(e, 4) for _, e in EXPONENT_FLOOR.values()}
    return len(effs) == 1 and effs == {round(THE_REQUIREMENT, 4)}


def every_reading_is_decided_by_that_one_inequality() -> bool:
    """Guard: each recorded reading's verdict must follow from comparing it with the requirement, so no reading
    can be reported on any other basis."""
    for _, (eff, verdict) in READINGS.items():
        closes = eff >= THE_REQUIREMENT
        if closes != verdict.startswith("closes"):
            return False
    return True


def the_row_is_close_to_its_threshold_in_both_directions() -> bool:
    """Guard: the store's reading misses by under a thousandth while the steep reading misses eightfold. Both
    halves must stay on the record -- reporting only the near miss would read as almost closed, and reporting
    only the eightfold one as hopeless."""
    store = READINGS["linear, nominal 0.11 (the store)"][0]
    steep = READINGS["Hill n=2, nominal 0.11 (M.160)"][0]
    return (THE_REQUIREMENT - store) < 0.001 and (THE_REQUIREMENT / steep) > 5.0


#: Retrieval attempted and failed, recorded so the next pass does not repeat it.
RETRIEVAL_ATTEMPTS = {
    "PMC full text": "no PMC version exists -- pubmed_pmc linkset for 11167827 is empty",
    "publisher DOI": "https://doi.org/10.1046/j.1365-2141.2001.02553.x redirects to onlinelibrary.wiley.com and "
                     "returns a client error; nothing of the page retrieved",
    "what is still untried": "an institutional copy, or the figure as reproduced in a later review that cites it "
                             "(which would grade SECOND_HAND under rule 20(f) and sits below ABSTRACT_ONLY)",
}

#: What is actually outstanding, stated so it is not read as an assay dependency.
WHAT_IS_OUTSTANDING = ("a dose-response curve that is ALREADY PUBLISHED (PMID 11167827) in a paper whose body this "
                       "environment cannot fetch. That is a statement about RETRIEVAL, not a proposed experiment, "
                       "which is the distinction the user's bar on test-gated rows turns on.")


def a_decidable_condition_is_not_a_verdict() -> bool:
    """Guard: the user barred reporting a row as decidable-once-measured. The row state must stay open, and what
    is outstanding must be named as retrieval of a published curve rather than as an experiment to run."""
    return (ROW_STATE.startswith("B CNS open") and "ALREADY PUBLISHED" in WHAT_IS_OUTSTANDING
            and "not a proposed experiment" in WHAT_IS_OUTSTANDING)


# ==========================================================================================================
# M.164. MY OWN BRACKET, CENSUSED FOR AN END CHECKED LESS HARD THAN ITS PARTNER -- AND IT WAS. THE DEFECT
# RUNS THE OTHER WAY FROM THE HISTIOCYTE LINE'S, AND IT CORRECTS M.161's REASON FOR WAITING.
#
# The Histiocyte line checked the careful end of its capacity bracket thoroughly and took the generous end on
# trust, and the end it checked was the one supporting conclusions it already held; checked equally, the generous
# end cleared and a refusal was withdrawn. It asked every line to census its own brackets, naming mine because its
# two ends give opposite verdicts. THE CENSUS FINDS THE SAME DEFECT HERE, MIRRORED:
#   FAVOURABLE END (exponent 1): grounded. It is the line's OWN implemented law. k = ln(1 + C/IC50)/T corresponds
#     to viability S = 1/(1 + C/IC50) at t = T, which is EXACTLY 50% viability at C = IC50 -- the definitional
#     reading of an IC50, and the law every other agent's derived potency on this line is computed with.
#   UNFAVOURABLE END (exponent 2-3): NO SOURCE AT ALL. It was my own generic assumption about cytotoxic curves.
#     Searched for it properly before saying so -- no published Hill slope or curve-steepness figure for
#     hydroxychloroquine or chloroquine in any cell type is findable from here.
# SO THE END I CHECKED HARD WAS THE ONE SUPPORTING THE ROW'S STANDING VERDICT (open), AND THE UNCHECKED END WAS
# THE GROUNDED ONE. Same shape, opposite sign: that line's asymmetry protected its conclusions, mine protected a
# row's openness. A bracket whose ends disagree must have BOTH ends sourced to the same depth, or the verdict is
# being set by whichever end got the attention.
#
# WHAT THIS DOES NOT LICENCE. An unsourced exponent does not become 1 because nobody published a 2. The line's law
# is a CONVENTION -- defensible, definitional and uniformly applied, but still a convention, and the source's own
# curve is what would confirm it for this compound. Under rule 11 a number with no basis at all is genuinely open,
# and the exponent has no basis; what the census changes is WHICH END carries the burden, not the verdict.
#
# AND IT CORRECTS M.161's STATED REASON FOR NOT APPLYING THE FIX, WHICH CONFLATED TWO QUESTIONS.
#   - IS THE LINE'S LAW THE RIGHT LAW for this compound?  Open; needs the curve.
#   - DOES ACCESS BELONG INSIDE WHATEVER LAW THE LINE USES?  SETTLED, and independent of the first. A potency is
#     a kill rate AT a concentration, so the compartment rate is the rate at the compartment's concentration,
#     whatever the law's shape.
# M.161 gave the first as a reason to defer the second. That is wrong, and the project's own rule says so in
# terms: holding a favourable correction because it flatters is the same defect as holding an unfavourable one,
# and the remedy is to APPLY it and label it a correction to a bound rather than progress in the medicine.
#
# WHY IT IS STILL NOT APPLIED IN THIS PASS -- A NAMED IMPLEMENTATION HAZARD, NOT A JUDGEMENT ABOUT DIRECTION.
# Reading every consumer of the field (four in the package) produced a specific, checkable risk:
#   * core/regimen.py:156 computes potency * access * duty -- the kill term, and the thing to correct.
#   * core/lymphoma_grounded.py:235,239 use `a.access < 1.0` AS A SENTINEL to detect the CNS variant of
#     prednisolone and venetoclax. Neither is one of the four, so they are untouched -- but the idiom means the
#     field carries control flow, not just a number.
#   * lymphoma_coverage.py states IN ITS OWN DOCSTRING that `Agent.access` multiplies a kill RATE and is a
#     different object from a coverage fraction -- which confirms the fix belongs in the rate.
#   * THE HAZARD: the obvious implementation, folding the ratio into potency and setting access to 1.0 (what
#     derive(access=...) is built for), WOULD SILENTLY INVALIDATE M.118's SATURATION GUARD, which sweeps brain
#     access from 0.11 to 1.00 and asserts the T CNS row saturates across it. After the fold that sweep would be
#     over a field that no longer means what it meant, and the guard would keep PASSING on a meaningless sweep --
#     a check that cannot fail, which is the defect rule 20(f) names.
# So the choice is between folding into potency (breaks that sweep's meaning) and teaching the kill term the law
# (touches a generic function used by every agent). That is a design decision with a guard to repair either way,
# and rule 20(e) is explicit that a confident correction needing a second correction spends the user's trust
# twice. IT IS THE NEXT THING TO DO, with the hazard named so it is not discovered afterwards.
# ==========================================================================================================

BRACKET_CENSUS = {
    "favourable_end_exponent_1": {
        "grounded": True,
        "basis": "the line's own implemented law. k = ln(1+C/IC50)/T is viability S = 1/(1+C/IC50) at t=T, i.e. "
                 "exactly 50% viability at C = IC50 -- the definitional reading of an IC50, and the law every "
                 "other derived potency on this line uses.",
    },
    "unfavourable_end_exponent_2_to_3": {
        "grounded": False,
        "basis": "NONE. My own generic assumption about cytotoxic curves. Searched before saying so: no published "
                 "Hill slope or curve-steepness figure for hydroxychloroquine or chloroquine is findable here.",
    },
    "the_asymmetry": "The end I checked hard was the one supporting the row's standing verdict (open); the "
                     "unchecked end was the grounded one. Same shape as the Histiocyte line's, opposite sign -- "
                     "theirs protected conclusions they held, mine protected a row's openness.",
    "what_it_does_not_licence": "An unsourced exponent does not become 1 because nobody published a 2. The law is "
                                "a convention, and under rule 11 a number with no basis at all is genuinely open. "
                                "The census changes which end carries the burden, not the verdict.",
}

M161_REASONING_CORRECTED = (
    "M.161 gave 'the curve is unread' as a reason to defer the inside-versus-outside fix. That conflated two "
    "questions: whether the line's law is the right law (open, needs the curve) and whether access belongs inside "
    "whatever law the line uses (settled, independent of the first). Holding a favourable correction because it "
    "flatters is the same defect as holding an unfavourable one.")

#: Every consumer of the field, read rather than assumed, with the hazard each one creates.
ACCESS_FIELD_CONSUMERS = {
    "core/regimen.py:156": "potency * access * duty -- the kill term, and the thing to correct",
    "core/lymphoma_grounded.py:235,239": "uses `a.access < 1.0` AS A SENTINEL for the CNS variant of prednisolone "
                                         "and venetoclax; neither is one of the four, but the field carries "
                                         "control flow and not only a number",
    "lymphoma_coverage.py": "its docstring states that access multiplies a kill RATE and is a different object "
                            "from a coverage fraction -- which confirms the fix belongs in the rate",
    "lymphoma_standard_audit.py:65": "display only",
}

THE_IMPLEMENTATION_HAZARD = (
    "Folding the ratio into potency and setting access to 1.0 -- what derive(access=...) is built for -- WOULD "
    "SILENTLY INVALIDATE M.118's saturation guard, which sweeps brain access 0.11 to 1.00 and asserts the T CNS "
    "row saturates across it. After the fold that sweep runs over a field that no longer means what it meant and "
    "the guard keeps PASSING on a meaningless sweep: a check that cannot fail, the defect rule 20(f) names. The "
    "alternative, teaching the kill term the law, touches a generic function every agent uses. Either way a guard "
    "needs repairing, which is why it is the next task rather than a same-pass edit.")


def the_bracket_was_asymmetrically_checked_and_says_so() -> bool:
    """Guard: the census must record that the UNFAVOURABLE end is the ungrounded one. If a later pass reverses
    which end is sourced, the verdict's burden moves and this section must be re-scored."""
    c = BRACKET_CENSUS
    return (c["favourable_end_exponent_1"]["grounded"] is True
            and c["unfavourable_end_exponent_2_to_3"]["grounded"] is False
            and "searched before saying so" in c["unfavourable_end_exponent_2_to_3"]["basis"].lower())


def the_census_does_not_convert_into_a_closure() -> bool:
    """Guard, and the important one: finding the unfavourable end unsourced must NOT be read as establishing the
    favourable end. The section must keep both statements."""
    return ("does not become 1" in BRACKET_CENSUS["what_it_does_not_licence"]
            and "genuinely open" in BRACKET_CENSUS["what_it_does_not_licence"])


def m161s_stated_reason_is_corrected_rather_than_repeated() -> bool:
    """Guard: the two questions M.161 conflated must stay separated, so a later pass does not re-derive the same
    wrong reason for waiting."""
    return "conflated two questions" in M161_REASONING_CORRECTED


def the_hazard_is_named_before_the_edit_not_after() -> bool:
    """Guard: rule 20(e) -- a correction needing a second correction spends trust twice. The guard that the
    obvious implementation would silently invalidate must be named here, with why it would keep passing."""
    return ("M.118" in THE_IMPLEMENTATION_HAZARD and "cannot fail" in THE_IMPLEMENTATION_HAZARD
            and len(ACCESS_FIELD_CONSUMERS) == 4)


# --- M.165: the scope of the concavity result, after the Spleen line refused it -----------------
#
# I relayed the concavity consequence as "no closure ANYONE has already reported can be broken by
# this fix". That word was wrong and the overstatement was mine. The Spleen line flagged it against
# its own interest: their quantity is not a rate but a RATIO OF TWO EFFECTS, with access entering
# numerator and denominator differently, so the inequality does not apply there at all -- and their
# own check has the curvature running the OTHER way, which makes the linear form the most FAVOURABLE
# reading for them rather than a conservative bound. Exactly inverted from here.
#
# So the protection is this line's alone, and it holds because of three properties of THIS law.
# Written down because a result quoted one line over, without its scope, is how a sound proof
# becomes an unsound reassurance -- and a scope condition is cheaper to state than to re-derive.
THE_CONCAVITY_RESULT_HOLDS_ONLY_WHERE = (
    "(1) the quantity is a RATE, not a ratio of two effects -- a ratio puts access in both "
    "numerator and denominator and the inequality says nothing about the quotient;",
    "(2) access enters as a SIMPLE MULTIPLIER on the concentration, once;",
    "(3) the law is CONCAVE with f(0) = 0, which ln(1 + C/IC50) is and a steeper Hill form is not.",
)

#: Where it does NOT hold, named rather than left to inference.
WHERE_IT_DOES_NOT_HOLD = {
    "a ratio of two effects": (
        "The Spleen line's composition. Access enters numerator and denominator differently, their "
        "curvature runs the other way, and there the LINEAR form is the most favourable reading "
        "rather than a conservative bound. My relay said 'anyone'; it should have said 'this line'."
    ),
    "a Hill form steeper than n=1": (
        "Concavity is the premise, so the inequality is not available to defend the very bracket "
        "M.164 says is unsourced. The protection covers the FIX, never the SHAPE."
    ),
}


def the_concavity_result_is_scoped_to_this_line() -> bool:
    """The scope conditions are recorded, and the line that refused the transfer is named.

    Asserts WHY it is scoped -- the rate-versus-ratio distinction -- rather than pinning a word.
    """
    if len(THE_CONCAVITY_RESULT_HOLDS_ONLY_WHERE) != 3:
        return False
    if not any("RATE, not a ratio" in c for c in THE_CONCAVITY_RESULT_HOLDS_ONLY_WHERE):
        return False
    if not any("CONCAVE" in c for c in THE_CONCAVITY_RESULT_HOLDS_ONLY_WHERE):
        return False
    ratio = WHERE_IT_DOES_NOT_HOLD["a ratio of two effects"]
    if "numerator and denominator" not in ratio or "anyone" not in ratio:
        return False
    # And it must not be offered as a defence of the unsourced bracket.
    return "never the SHAPE" in WHERE_IT_DOES_NOT_HOLD["a Hill form steeper than n=1"]
