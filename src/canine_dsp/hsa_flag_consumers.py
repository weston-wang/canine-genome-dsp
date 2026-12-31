"""Does a caveat change a number, or only get reported? (2026-12-31)

Prompted by the general form of the night's defects, found on the platform branch: 57 of 63
treatment arms there carry an honestly justified flag saying the kill rate is a ceiling rather
than an expectation, referenced in fifteen places, and every reference reports or copies the
flag while none discounts anything -- so the computed result rests on reading ceilings as
values. Every audit came back clean because each checked that the labels were present and
honest, which they are, and none checked whether anything downstream reads them. This line's own
mortality cap, found earlier tonight, is the same shape: present, honest, connected to nothing.

So the test is run here, against this line.

FIELDS ENUMERATED BEFORE AUDITING, as asked, because the platform's defect count fell from 21 to
5 once it turned out its audit read two of each claim's five fields.
"""

from __future__ import annotations

FIELD_CENSUS = {
    "modules_scanned": 41,
    "flag_bearing_records": 251,
    "total_fields_in_them": 1483,
    "mean_fields_per_record": 5.9,
    "field_count_range": "3 to 14; the modal record has 5",
    "records_carrying_a_PMID": 113,
    "fields_whose_NAME_is_a_grade": 176,
    "method": "every dict exported by a module whose name starts hsa_, where either a key or a "
              "value matches grade/tier/status/direction/flag/confidence/basis/provenance/"
              "ceiling/bound/assumed/transferred/measured/derived.",
}

WHAT_MY_OWN_CITATION_SWEEP_READ = {
    "disclosure": "the citation-subject sweep run earlier tonight read ONE FIELD per record: the "
                  "string carrying the PMID. That is roughly 113 fields of 1483, and only the "
                  "113 records that cite anything at all.",
    "what_it_therefore_could_and_could_not_find": "it could find a pointer aimed at the wrong "
                                                  "subject, which is what it was asked for, and "
                                                  "it did find the one agent-level mismatch. It "
                                                  "could NOT find a claim whose rate, gate or "
                                                  "status field disagrees with its own citation, "
                                                  "because it never opened those fields.",
    "which_fields_are_still_unread_by_any_audit": "the rate, corner_gate and toxicity_gate "
                                                  "fields of the catalogue records were read in "
                                                  "the 2026-12-30 reference check against their "
                                                  "sources. The free-prose fields -- "
                                                  "why_it_is_a_real_lever, honest_gap, "
                                                  "the_catch, and the dozens like them -- have "
                                                  "never been audited against anything, and the "
                                                  "mismatch found tonight was in one of them.",
    "so_the_count_to_quote": "1 mismatch in 113 citation fields. NOT 1 in 1483, and not a clean "
                             "bill for the record as a whole.",
}

# =============================================================================================
# THE TRACE. Which code reads a grade, and what it does with it.
# =============================================================================================

CONSUMERS = {
    "readers_of_any_grade_field_in_41_modules": 3,
    "the_three": (
        "hsa_routes.py:487 -- groups the eight conditions by their status field to produce "
        "conditions_by_grade. A TALLY. Changing a status changes which bucket it is counted in "
        "and changes no number anywhere else.",
        "hsa_routes.py:489 -- selects conditions that are not MET and whose if_it_fails field "
        "says 'nothing found', producing with_no_answer_at_all. A REPORTING FILTER. It decides "
        "what is listed as unanswered; it does not enter any margin.",
        "hsa_citation_audit.py:254 -- counts records whose status begins 'THE DEFECT'. A TALLY, "
        "and my own, added tonight.",
    ),
    "readers_that_discount_a_number_on_the_strength_of_a_grade": 0,
    "the_finding": "no grade on this line is consumed arithmetically. Every number that enters "
                   "the model is a bare float in a constant or a prior, and its grade lives in a "
                   "neighbouring string. Re-grade any input from MEASURED to ASSUMED, or from an "
                   "expectation to a ceiling, and every output is byte-identical.",
}

# ---------------------------------------------------------------------------------------------
# The distinction that makes this diagnosable rather than a blanket complaint.
# ---------------------------------------------------------------------------------------------

CAVEATS_THAT_DO_MOVE_NUMBERS = {
    "the_pattern": "several caveats on this line DO change outputs, and they are exactly the "
                   "ones that were converted into a PARAMETER instead of being written as prose. "
                   "The grade field is never the mechanism; the parameter is.",
    "examples": (
        "the radioligand's overlap with the other agent: the caveat 'discounted 50-100% for "
        "overlap and pro-rated over its 36-week window' (hsa_buildable) became "
        "independence ~ U(0,1) multiplying its kill in hsa_conditions.sweep() and in the "
        "optimiser. It is honoured in every draw.",
        "the unmeasured side-effect rate: 'a flat sweep is generous, not neutral' became the "
        "probit derivation through a Beta(2,6) class-at-MTD anchor with only the slope swept. "
        "Honoured.",
        "the activator's persistence: 'at most 12 weeks' became a branch of the schedule sweep "
        "reported both ways. Honoured.",
        "losartan at a quarter of its conservative effect, and the 40% de-rating for toxicity: "
        "both are literal multipliers in the data. Honoured, though hand-applied.",
    ),
    "why_that_is_not_the_same_as_the_grade_being_read": "in every case above a human read the "
                                                        "caveat once and typed a number. The "
                                                        "grade field beside it is still inert: "
                                                        "if someone re-grades the input, the "
                                                        "multiplier does not follow, and nothing "
                                                        "detects the disagreement. The honouring "
                                                        "is a historical act, not a live link.",
}

# =============================================================================================
# THE ONE INERT FLAG THAT IS LOAD-BEARING, AND WHAT THE NUMBER WOULD BE IF IT WERE HONOURED.
# =============================================================================================

THE_CLOSING_AGENT_KILL_IS_A_BOUND_READ_AS_A_DISTRIBUTION = {
    "the_flag_in_the_line_s_own_words": "hsa_buildable.FINAL_VERDICT: 'Its kill is a prior "
                                        "BOUNDED BY DEMONSTRATED SHRINKAGE, not a measured "
                                        "rate'. Honest, prominent, and correct.",
    "what_the_code_does_with_it": "EPI_KILL_AT_FULL_DOSE = 1.75, commented 'median of U(1.0, "
                                  "2.5), from demonstrated shrinkage', and hsa_conditions draws "
                                  "kill_full = uniform(1.0, 2.5). So the quantity the flag calls "
                                  "a BOUND is used as a distribution CENTRED on that bound, with "
                                  "half its mass above it. A bound with mass above it is not a "
                                  "bound.",
    "why_this_is_the_one_that_matters": "it is the closing agent's kill. It is what takes the "
                                        "corner from 22% to 96% cleared, so of every inert flag "
                                        "on this line it is the one carrying the most weight.",
    "what_the_numbers_are_if_the_flag_is_honoured": {
        "as_recorded, U(1.0, 2.5) centred on the demonstrated shrinkage":
            {"corner_closes": 0.9929, "median_margin": 1.0168},
        "demonstrated shrinkage treated as the MAXIMUM, U(0, 2.5)":
            {"corner_closes": 0.9636, "median_margin": 0.7839},
        "demonstrated shrinkage halved for the species step, U(0.5, 1.25)":
            {"corner_closes": 0.9727, "median_margin": 0.6594},
        "the bottom of the recorded range, k = 1.0 flat":
            {"corner_closes": 0.9817, "median_margin": 0.7158},
        "no closing agent at all, k = 0":
            {"corner_closes": 0.7852, "median_margin": 0.2847},
    },
    "the_answer": "honouring the flag costs under THREE POINTS of closure, 0.9929 -> 0.9636 at "
                  "the most generous honouring, and the median margin falls from 1.02 to 0.78 "
                  "while staying comfortably positive. So this line reads a ceiling as a value "
                  "in exactly the platform's way, and the verdict does not depend on it. The "
                  "reason is visible in the last row: with NO closing agent at all the corner "
                  "still closes in 0.785, because the activator, the brake and the vaccine carry "
                  "most of it. The closing agent is the margin, not the result.",
    "what_this_does_not_excuse": "the margin figures quoted in the record are computed from a "
                                 "mean that sits on a bound, so every margin on this line is "
                                 "about 0.25 of a growth unit optimistic. That is a correction "
                                 "to how the margins are QUOTED, and it is the honest reading to "
                                 "carry forward.",
    "deliberately_not_changed": "re-centring the prior would move every margin in the record, "
                                "which is a verdict change and was explicitly excluded from this "
                                "pass. Reported, not wired in.",
}

# ---------------------------------------------------------------------------------------------

THE_OTHER_INERT_FLAGS_AND_WHY_NONE_OF_THEM_BITES = (
    {"flag": "treatment mortality bounded at 0.0933 against a 0.05 cap",
     "inert_how": "no code path compares them; found earlier tonight, see hsa_citation_audit",
     "if_honoured": "the programme as given would FAIL a mortality gate, and so would every "
                    "programme buildable from canine trials of 16 to 25 dogs, because the bound "
                    "is a statement about cohort size. The gate would be unmeetable rather than "
                    "discriminating, which is why wiring it in is a design question and not a "
                    "fix."},
    {"flag": "cytarabine spinal-fluid ratio 0.62, graded a CEILING",
     "inert_how": "imported as an access calibration, never multiplied into a kill",
     "if_honoured": "nothing moves. There is no cytarabine kill in this tumour in any species, "
                    "so the figure bounds a route's brain leg and feeds no arithmetic."},
    {"flag": "romiplostim's canine effect, graded a CEILING with the direction against it",
     "inert_how": "the lever was priced from the budget side, not from the drug's effect",
     "if_honoured": "protection scores lower still, and it already scores too low to matter: "
                    "the margin is 1.11 and protection can deliver at most about 0.37."},
    {"flag": "the macrophage activator's 20-of-204 inflammation count, graded an upper bound "
             "because 83% were co-treated",
     "inert_how": "used AS the load, undiscounted",
     "if_honoured": "the load would FALL and the programme would pass more easily. An inert "
                    "bound in the conservative direction is the one case where leaving it inert "
                    "is the right call."},
    {"flag": "the whole catalogue's exists-today / NEAR-FUTURE / THEORETICAL tiers",
     "inert_how": "read by no function; THEORETICAL agents were excluded by hand when the "
                  "catalogue was written",
     "if_honoured": "nothing moves, because the exclusion already happened upstream. The risk is "
                    "prospective: a future agent added with a THEORETICAL tier would enter the "
                    "arithmetic unimpeded, exactly as the histiocyte line's assumed kill rate "
                    "did before it was caught."},
)

THE_GENERAL_RULE_THIS_PASS_ESTABLISHES = (
    "A grade that is not an argument to a function is decoration. The audit question is not "
    "'is the caveat written down and honest' -- on this line and on the platform the answer is "
    "yes both times -- but 'name the line of code that reads it'. Where the answer is 'none', "
    "the caveat is inert, and the only thing that tells you whether that matters is recomputing "
    "the output with the caveat honoured. Do that rather than argue about the label. Two "
    "consequences worth carrying: a caveat becomes live only by becoming a PARAMETER, and a "
    "bound used as the centre of a distribution has half its mass above the bound, which is the "
    "specific arithmetic error behind reading a ceiling as a value."
)


def report() -> dict:
    """The answer to the question, with the counterfactual attached."""
    k = THE_CLOSING_AGENT_KILL_IS_A_BOUND_READ_AS_A_DISTRIBUTION[
        "what_the_numbers_are_if_the_flag_is_honoured"]
    return {
        "flag_bearing_records": FIELD_CENSUS["flag_bearing_records"],
        "fields_in_them": FIELD_CENSUS["total_fields_in_them"],
        "fields_my_citation_sweep_read": FIELD_CENSUS["records_carrying_a_PMID"],
        "code_paths_reading_a_grade": CONSUMERS["readers_of_any_grade_field_in_41_modules"],
        "code_paths_discounting_a_number_from_a_grade": 0,
        "load_bearing_inert_flags": 1,
        "which": "the closing agent's kill, a bound used as the centre of its own prior",
        "closure_as_recorded": k[
            "as_recorded, U(1.0, 2.5) centred on the demonstrated shrinkage"]["corner_closes"],
        "closure_with_the_flag_honoured": k[
            "demonstrated shrinkage treated as the MAXIMUM, U(0, 2.5)"]["corner_closes"],
        "cost_of_honouring_it": 0.0293,
        "verdict_depends_on_it": False,
        "why_not": "with no closing agent at all the corner still closes in 0.785; the activator, "
                   "the brake and the vaccine carry the result and the closing agent carries the "
                   "margin.",
        "correction_to_carry": "every margin quoted on this line is about 0.25 of a growth unit "
                               "optimistic, because its mean sits on a bound.",
    }
