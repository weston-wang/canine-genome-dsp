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
    # 3 -> 4 on 2026-12-31. The fourth is hsa_site_enumeration.findings(), which filters
    # WHERE_THE_DISEASE_PRESENTS on status_before to count the sites that were ABSENT. It is a
    # TALLY like the other three and discounts nothing, so the headline finding below stands --
    # but see THE_FIRST_READER_THAT_ACTUALLY_CHANGES_AN_OUTPUT, which this guard MISSED.
    # 6 -> 7 on 2027-01-01. The seventh is hsa_site_enumeration.py:225, a second filter over the
    # SAME status_before field the fourth reads, counting the entries that were ABSENT. A TALLY, and
    # it discounts nothing, so the headline finding stands. Audited, not waved through: the guard
    # fired because a line was added to a module whose reader was already censused, which is the
    # cheapest kind of drift to miss.
    # 7 -> 8 on 2027-01-02, AND THE EIGHTH IS A FALSE POSITIVE THAT IS BEING RECORDED RATHER THAN
    # PATCHED AWAY. hsa_proofs.py reads RADIOPARP_MEASURED["grade_3_or_worse"], which matches the
    # pattern because the key name begins "grade" -- but the field holds A COUNT OF EVENTS AT A
    # CTCAE SEVERITY, not a grade assigned to a figure by this line's own grading vocabulary. It is
    # not a reader of a grade field in the sense this census is about.
    # THE FIX IS NOT TO RENAME THE KEY. Renaming it would make the guard pass while leaving the
    # census wrong, which is the defect this module exists to record; and "grade_3_or_worse" is the
    # right name for what it holds. So the hit is counted, classified, and the two numbers are kept
    # apart: the pattern matches 8 lines, 7 of which read a grade FIELD.
    # This is the guard's THIRD false positive (after the "import hsa_delivery" self-match and the
    # syntax-versus-consumer miss recorded below), and all three have the same cause: A GREP FOR A
    # SYNTAX IS NOT A CENSUS OF CONSUMERS. The guard is kept anyway, because a guard that fires on
    # the night the line is written and has to be argued with is doing its job; one that passes
    # silently is not.
    "readers_of_any_grade_field_in_41_modules": 8,   # 3 -> 4 -> 5 -> 6 -> 7 -> 8, each audited
    "of_those_that_actually_read_a_grade_FIELD": 7,  # the eighth is a count keyed by severity
    "readers_that_DISCOUNT_a_number_from_a_grade": 0,  # still zero, which is the headline

    "the_three": (
        "hsa_routes.py:487 -- groups the eight conditions by their status field to produce "
        "conditions_by_grade. A TALLY. Changing a status changes which bucket it is counted in "
        "and changes no number anywhere else.",
        "hsa_routes.py:489 -- selects conditions that are not MET and whose if_it_fails field "
        "says 'nothing found', producing with_no_answer_at_all. A REPORTING FILTER. It decides "
        "what is listed as unanswered; it does not enter any margin.",
        "hsa_citation_audit.py:254 -- counts records whose status begins 'THE DEFECT'. A TALLY, "
        "and my own, added tonight.",
        "hsa_site_enumeration.py:225 -- a tally over the site rows' status fields.",
        "hsa_proofs.py (P62) -- reads RADIOPARP_MEASURED['grade_3_or_worse'], A COUNT OF EVENTS "
        "AT A CTCAE SEVERITY and not a grade field at all. Counted by the pattern, classified as "
        "NOT a grade reader, and deliberately not renamed: renaming a key to make a guard pass is "
        "the defect this module records.",
        "hsa_monotone_inputs.py:280 -- FIFTH READER, 2026-12-31, caught by this module's own guard "
        "firing on the same night the reader was written, which is the behaviour the guard exists "
        "for. monotone() filters the input census by its direction_on_the_verdict field to answer "
        "'which inputs are monotone and which way'. A REPORTING FILTER over a census this line "
        "wrote about itself; it reads no model input and enters no margin. Audited rather than "
        "waved through: re-grade any row's direction and every model output is byte-identical, "
        "because the census is a description of the priors and not one of them.",
        "hsa_log_kill.py:184 -- SIXTH READER, 2026-12-31, the SECOND time this guard fired on code "
        "written the same night, which is the strongest evidence yet that it works. audit() splits "
        "the compounding check's stored status string on ' (' to shorten it for the summary. A "
        "STRING FORMATTER, not even a filter: it selects no record and reads no model input. "
        "Audited: change that status text and the only thing that changes is the word in a summary "
        "dict.",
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
    "what_the_code_does_with_it": "SUPERSEDED, and this field is the before-column: it was "
                                  "EPI_KILL_AT_FULL_DOSE = 1.75, commented 'median of U(1.0, "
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
    "DONE_LATER_THE_SAME_DAY": "this was first reported and deliberately not wired in, because "
                               "re-centring moves every margin in the record. That was then "
                               "overruled on the correct ground: a bound with half its mass above "
                               "it is not a modelling preference, it is a defect. The prior is now "
                               "uniform(0.0, 2.5) in hsa_conditions.sweep() and "
                               "EPI_KILL_AT_FULL_DOSE is 1.25. Every figure below the line is the "
                               "live value; the table above is kept as the before-and-after.",
}


# =============================================================================================
# WHAT THE RE-CENTRING ACTUALLY MOVED (recomputed, not asserted).
# =============================================================================================

RECENTRING = {
    "the_change": "EPI_KILL_AT_FULL_DOSE 1.75 -> 1.25, and the sweep's prior U(1.0, 2.5) -> "
                  "U(0.0, 2.5). Nothing else was touched.",
    "closure": {"corner_before": 0.9929, "corner_after": 0.9636},
    "margins_that_moved": {
        "worst clone at the chance-constrained dose": (0.8502, 0.7582),
        "worst clone across the feasible dose range": ("0.703 to 2.278", "0.653 to 1.778"),
        "programme margin after the harms were re-filed": (1.1142, 0.9307),
        "margin at the four marrow-room settings": ("1.114 / 1.186 / 1.261 / 1.321",
                                                    "0.931 / 0.989 / 1.049 / 1.098"),
        "margin after the checkpoint antibody's platelet charge": (1.1536, 0.9626),
        "margin after the alpha-carrier swap": (1.1825, 0.9861),
        "marrow shadow price, then and now": (1.13, 0.91),
        "the clone the vaccine cannot see": (0.8896, 0.7976),
    },
    "nothing_crosses_zero": "the lowest margin anywhere in the re-run is 0.653, at a tenth of the "
                            "maximum tolerated dose. No cell, route or condition changes grade.",
    "the_clone_that_sets_the_verdict_is_unaffected": "it shrinks at +0.568 with NONE of the "
                                                     "closing agent, so the figure that carries "
                                                     "the verdict never contained this kill at "
                                                     "all. That is why closure falls three points "
                                                     "and no grade moves.",
    "THE_SUBSTANTIVE_FINDING_THE_RE_CENTRING_EXPOSED": (
        "the ranking of what separates a failing draw from a passing one CHANGES, and an earlier "
        "conclusion of this line is overturned by it. The closing agent's own potency was ranked "
        "LAST of the five inputs at a standardised separation of 0.57, and the probit slope of "
        "the dose-response first at 1.34. Re-centred, the closing agent's kill rises to 1.15 and "
        "the probit slope collapses to 0.44. So 'the closing agent's own potency barely "
        "discriminates' was an ARTEFACT of a prior centred on the agent's own upper bound: with "
        "half the mass above the bound, almost every draw had enough kill, so the kill could not "
        "separate anything and the variation had to come from elsewhere. The activator's effect "
        "is still first at 1.41, so the decisive condition does not change -- but the second "
        "most important input is now the closing agent itself and not the dose-response slope. "
        "Anything that was de-prioritised because the kill ranked last should be re-read."),
    "what_is_still_true_after_the_re_centring": (
        "the dose is still not the binding constraint: the margin is positive at every feasible "
        "dose and still never crosses zero, which was the C3/C4 finding.",
        "marrow protection is still worth under half a point on closure, and its trigger -- a "
        "margin below about 0.4 -- has still not fired, though at 0.93 it is closer than at 1.11.",
        "the assay gate is still pointless both ways, because the clone it cannot see still "
        "shrinks without it.",
        "the alpha-carrier swap still moves the floor up, by 0.055 of margin instead of 0.068.",
    ),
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
        "closure_before_the_flag_was_honoured": k[
            "as_recorded, U(1.0, 2.5) centred on the demonstrated shrinkage"]["corner_closes"],
        "closure_now_that_it_is": k[
            "demonstrated shrinkage treated as the MAXIMUM, U(0, 2.5)"]["corner_closes"],
        "cost_of_honouring_it": 0.0293,
        "wired_in": True,
        "verdict_depends_on_it": False,
        "why_not": "with no closing agent at all the corner still closes in 0.785; the activator, "
                   "the brake and the vaccine carry the result and the closing agent carries the "
                   "margin.",
        "correction_applied": "the margins quoted on this line were about 0.2 of a growth unit "
                              "optimistic because their mean sat on a bound. They are not any "
                              "more: the prior was re-centred and every margin re-run. See "
                              "RECENTRING.",
        "pipeline_headline_cannot_be_rerun": "the diagram's corner and whole-space figures are "
                                             "a stored lookup whose generator was never "
                                             "committed. Propagated, not simulated: corner "
                                             "0.780 -> about 0.56, whole space 0.964 -> about "
                                             "0.92. See THE_PIPELINE_HEADLINE_IS_A_STORED_"
                                             "LOOKUP_WITH_NO_GENERATOR.",
        "what_the_re_centring_exposed": "the ranking of binding inputs changes -- the closing "
                                        "agent's own potency goes from last to second and the "
                                        "dose-response slope from first to fourth. An earlier "
                                        "conclusion of this line is overturned by it.",
    }


# =============================================================================================
# THE HEADLINE FIGURES CANNOT BE RE-RUN. Found while re-centring, and it is the more serious
# defect of the two.
# =============================================================================================

THE_PIPELINE_HEADLINE_IS_A_STORED_LOOKUP_WITH_NO_GENERATOR = {
    "what_was_looked_for": "the re-centring had to reach every figure that quotes a margin or a "
                           "closure, which includes the pipeline headline the diagram shows: "
                           "corner 0.675 cleared and whole space 0.946 at the derived load, "
                           "0.780 and 0.964 once the radioligand is added.",
    "what_is_actually_there": "hsa_buildable.corner_with_kdm2b() is a dictionary literal, "
                              "`stored = {180: (...), 365: (...), 540: (0.951, 0.962, 0.994), "
                              "730: (...)}`. Its docstring says the numbers were 'computed over "
                              "the same 40,000 draws as hsa_horizon.simulate(RECOMMENDED, "
                              "persistence_max_days=84), with k ~ U(1.0, 2.5)'. That combining "
                              "code is NOT in the repository: hsa_horizon has no epigenetic "
                              "agent and draws no k, and hsa_regenerate_stored regenerates other "
                              "figures, not these.",
    "why_this_is_worse_than_the_ceiling": "a ceiling read as a value is a wrong number that can "
                                          "be recomputed once the flag is honoured, which is what "
                                          "the rest of this pass did. A headline with no "
                                          "generator cannot be recomputed at all, by anyone, for "
                                          "any later correction. Every audit tonight could have "
                                          "run forever without finding it, because the figure is "
                                          "present, traceable in prose, and internally "
                                          "consistent.",
    "what_was_done_instead": "the stored run's own implied threshold was recovered and re-read "
                             "against the new prior. If 0.951 of draws from U(1.0, 2.5) met the "
                             "requirement, the requirement sits at k = 1.0735; under U(0.0, 2.5) "
                             "the share meeting it is 0.5706. Propagating that through the same "
                             "stored transfer the chain implies gives, at FULL dose, corner "
                             "0.666 against 0.962 and whole space 0.942 against 0.994.",
    "the_same_propagation_at_the_derived_load_and_with_the_radioligand": {
        "derived load, corner": (0.675, 0.494),
        "derived load, whole space": (0.946, 0.912),
        "plus the radioligand, corner": (0.780, 0.557),
        "plus the radioligand, whole space": (0.964, 0.924),
    },
    "how_much_of_this_to_believe": "the propagation assumes the only input that varies is the "
                                   "kill and that the share meeting the requirement maps linearly "
                                   "onto closure, which is what the stored chain's own arithmetic "
                                   "implies but is not a simulation. These figures are therefore "
                                   "graded DERIVED-BY-PROPAGATION, and they are the reason the "
                                   "pipeline headline is now reported as a RANGE rather than a "
                                   "point until the generator is rebuilt.",
    "why_the_drop_is_so_much_larger_here_than_in_the_reduced_form": "the reduced-form sweep lost "
                                                                    "three points because its "
                                                                    "margin carries slack from "
                                                                    "the activator, the brake and "
                                                                    "the vaccine. The pipeline "
                                                                    "gates the corner on a "
                                                                    "THRESHOLD the kill has to "
                                                                    "clear largely on its own, so "
                                                                    "removing the mass that sat "
                                                                    "above the bound bites hard. "
                                                                    "Both are correct about their "
                                                                    "own question; the pipeline's "
                                                                    "is the one the diagram "
                                                                    "quotes.",
    "what_this_does_NOT_change": "no route, cell or condition changes grade, because none of them "
                                 "is a function of this share: the verdict is the conjunction in "
                                 "hsa_routes, and the clone that sets it shrinks at +0.568 with "
                                 "none of this agent. What changes is the robustness figure "
                                 "quoted beside the verdict, which rule 12 already says is a "
                                 "sensitivity statement and never the verdict.",
    "the_repair_that_is_owed": "rebuild the generator so corner_with_kdm2b computes rather than "
                               "looks up, with the kill prior as an argument. That is a day's "
                               "work on the simulation side and it is the single most valuable "
                               "unbuilt thing on this line, because without it no future "
                               "correction can reach the headline.",
}


# =================================================================================================
# 2026-12-31. THE HEADLINE OF THIS MODULE IS NOW PARTLY SUPERSEDED, AND BY A CASE ITS OWN GUARD
# DID NOT CATCH.
# =================================================================================================

THE_FIRST_READER_THAT_ACTUALLY_CHANGES_AN_OUTPUT = {
    "the_finding_this_module_published": "three code paths in 41 modules read a grade, all three "
        "are TALLIES, and ZERO discount a number: re-grade any input MEASURED -> ASSUMED and every "
        "output is byte-identical.",
    "what_changed_today": "hsa_deterministic_closure.occupied() reads SITE_OCCUPANCY -- a judgement "
        "about whether the literature puts this disease at a site IN ITS OWN RIGHT -- and route_"
        "status() consults it BEFORE anything else. Flip one site's flag and 15 route-site cells "
        "change mark. That is the first evidence judgement on this line that is an ARGUMENT TO A "
        "FUNCTION rather than decoration, which is exactly what this module said did not exist "
        "here. 30 cells currently carry NOT SHOWN OCCUPIED because of it.",
    "and_the_guard_missed_it": "test_the_three_readers_are_still_the_only_ones greps for a "
        "string-keyed lookup, `[\"grade\"]` and its relatives. SITE_OCCUPANCY is keyed by a Site "
        "enum member and read through a named function, so the pattern never matched. The guard "
        "fired instead on a BENIGN tally added the same day. So it produced a false positive and a "
        "false negative in the same run, which is worth more than either on its own: A GREP FOR A "
        "SYNTAX IS NOT A CENSUS OF CONSUMERS. The durable check is the one this module already "
        "recommends -- recompute the output with the flag flipped -- and it is now cheap to run "
        "here, because flipping a site's occupancy visibly moves 15 cells.",
    "what_the_old_finding_still_says_correctly": "every grade attached to a POTENCY, an EXPOSURE or "
        "a TOXICITY on this line is still inert: re-grading those changes no number, and the three "
        "original readers are still tallies. What has appeared is a grade on OCCUPANCY, which is a "
        "different kind of claim -- about whether a cell should be scored at all rather than how "
        "large its margin is -- and it is the kind that can be wired in without tuning anything.",
}
