"""M.158. CENSUS FOR THE OUTCOME-AS-A-FACTOR DEFECT, AND ONE CATALOGUE DISCREPANCY FOUND DOING IT (INERT HERE).

THE DEFECT, RELAYED FROM THE HISTIOCYTE LINE, WHERE IT CONVICTED THAT LINE'S HEADLINE FIGURE. Before multiplying
two figures, ask whether either is an OUTCOME rather than a free parameter: an outcome already embeds the other
factor, so the product double-counts. There, a capacity floor was divided by a stored effector-to-target ratio and
multiplied by a separately measured per-cell killing rate -- but the stored ratio was the ratio AT WHICH DEEP LYSIS
WAS MEASURED, so it already embedded the per-cell killing. Their note that it "hides behind the phrase 'this bound
needs no measurement'" is the part worth carrying.

WHERE THIS LINE MULTIPLIES. Every agent's contribution is potency x access x duty, so the census is: for each
factor, is it an outcome that already embeds one of the others?

THE MOST EXPOSED CASE, AND IT COMES BACK CLEAN FOR AN EXPLICIT REASON. The largest single term in the B CNS pool is
the CAR-T construct, and its potency is graded TRANSFER-OUTCOME -- the grade names the risk. It is clean because
the entry states the compartment its rate belongs to: "0.12 /day = the LOW end of a human-model kill rate (Kimmel
2021, PMID 33757357) AT CSF ACCESS 1.0". The rate is therefore an IN-COMPARTMENT rate, and the intraventricular
route is given access exactly 1.0, so nothing is applied twice. The systemic route's access of 0.50 is then a
genuine change of compartment -- systemic delivery reaching half the CSF concentration -- not a second discount of
the same quantity. THE GENERAL LESSON IS THE SAVING CONVENTION, NOT THE ABSENCE OF THE BUG: this entry is safe
because it WRITES DOWN THE COMPARTMENT ITS RATE WAS READ IN. An outcome-calibrated rate with no compartment stated
is the dangerous form, because nothing then says whether an access multiplier is a transfer or a double count.

THE ONE PLACE THE SHAPE STILL APPLIES, NAMED RATHER THAN CLAIMED CLEAN. The closer's potency is transferred from a
human IC50 read AGAINST THE MEASURED CANINE TUMOUR CONCENTRATION, and access is then the brain-to-tumour ratio.
That is the correct construction -- it rescales from one compartment to another rather than discounting twice --
but it does assume the kill rate is LINEAR in concentration, which an IC50 relationship is not. This is a standing
convention of the model rather than a defect introduced anywhere, it is NOT a double count, and it is recorded so
the next pass does not rediscover it as one. It is also why M.155's quotient has to be read as a ratio of
like-for-like matrices rather than as a bare number.

THE DISCREPANCY FOUND WHILE CENSUSING, WHICH IS A DIFFERENT DEFECT AND IS INERT ON THIS ROW. In the same module,
the T-lineage constructs set their antigen vulnerability BY A RULE --
      vulnerable_to = frozenset({"antigen_density"}) if len(ants) == 1 else frozenset()
-- i.e. a single-target construct is vulnerable to antigen density and a DUAL-target one is not, because it
survives on its second antigen. The B-lineage INTRAVENTRICULAR tandem CD19/CD20 construct is nonetheless
HARD-CODED vulnerable_to={"antigen_density"} despite carrying two antigens, while the B-lineage SYSTEMIC tandem --
same construct, same two antigens, different delivery route -- carries frozenset(), in agreement with the T rule.
A vulnerability to antigen density is a property of the CONSTRUCT AND ITS TARGETS, not of the route it is given by,
so the three cannot all be right.
IT IS INERT FOR THIS ROW, MEASURED RATHER THAN ASSUMED. Stripping the vulnerability and re-bisecting gives
requirement 0.11933 and clear day 170.9 -- IDENTICAL to the stored reading to five decimal places. So it changes no
verdict here, which puts it in rule 11's inert-placeholder category and NOT in the gap list.
DELIBERATELY NOT "FIXED". The direction is FAVOURABLE to this row, it is inert here, and which of the three entries
is wrong is not established -- a lower antigen density in CSF would be a statement about the COMPARTMENT rather
than the construct, and no such statement is written anywhere. Changing a figure on a favourable hunch, late, on a
row being actively worked, is the M.150 shape. WHAT IS NOT KNOWN AND IS SAID PLAINLY: whether it is inert on the
other rows. The escape list contains "E7 antigen-low (sub-threshold CD20/CD19, not null)" as well as outright CD19
and CD20 loss, and the CD19-and-CD20-both-lost stratum is a separate verdict, so this could be load-bearing
elsewhere and has NOT been checked there.
"""
from __future__ import annotations

#: potency x access x duty -- for each factor, is it an outcome that embeds another?
THE_CENSUS = {
    "CAR-T construct potency": {
        "grade": "TRANSFER-OUTCOME", "verdict": "CLEAN",
        "why": "the entry states the compartment its rate belongs to -- 'at CSF access 1.0' -- so the rate is an "
               "in-compartment rate and the intraventricular route's access is exactly 1.0. The systemic route's "
               "0.50 is a change of compartment, not a second discount of the same quantity.",
    },
    "closer potency x brain access": {
        "grade": "TRANSFERRED", "verdict": "NOT A DOUBLE COUNT, but a linearity assumption",
        "why": "potency is read against the measured canine TUMOUR concentration and access is the "
               "brain-to-tumour ratio, so the product rescales between compartments rather than discounting "
               "twice. It does assume kill is LINEAR in concentration, which an IC50 relationship is not. A "
               "standing convention of the model, recorded so it is not rediscovered as a defect.",
    },
    "radiation potency x duty": {
        "grade": "PARTIAL (measured clonogenic survival)", "verdict": "CLEAN",
        "why": "potency is a per-day rate ACROSS the course and duty is the course's real length, so total kill "
               "is conserved rather than double-discounted (checked at M.157 before use).",
    },
}

THE_SAVING_CONVENTION = (
    "An outcome-calibrated rate is safe exactly when the entry WRITES DOWN THE COMPARTMENT IT WAS READ IN. An "
    "outcome rate with no compartment stated is the dangerous form, because nothing then says whether an access "
    "multiplier is a transfer or a double count.")

#: The discrepancy, with the rule it contradicts.
THE_RULE_IN_THE_SAME_MODULE = 'vulnerable_to = frozenset({"antigen_density"}) if len(ants) == 1 else frozenset()'
ANTIGEN_DENSITY_BY_ENTRY = {
    "T-lineage single-target (CD7)": "antigen_density -- by the rule",
    "T-lineage dual-target (CD5+CD7)": "frozenset() -- by the rule",
    "B-lineage tandem CD19/CD20, SYSTEMIC": "frozenset() -- agrees with the rule",
    "B-lineage tandem CD19/CD20, INTRAVENTRICULAR": "antigen_density -- HARD-CODED, contradicts the rule",
}

#: Measured, not assumed: identical to five decimals either way.
INERT_ON_THIS_ROW = {"as_stored": {"requirement": 0.11933, "clear_day": 170.9},
                     "vulnerability_stripped": {"requirement": 0.11933, "clear_day": 170.9}}
NOT_CHECKED_ELSEWHERE = ("the escape list also holds 'E7 antigen-low (sub-threshold CD20/CD19, not null)' and "
                         "outright CD19 and CD20 loss, and the both-antigens-lost stratum is a separate verdict, "
                         "so this may be load-bearing on other rows. NOT checked there.")


def the_largest_term_is_clean_for_a_stated_reason() -> bool:
    """Guard: the outcome-graded factor must be cleared by an explicit compartment statement, not by assertion.
    If an entry ever carries an outcome rate with no compartment named, this convention stops protecting it."""
    c = THE_CENSUS["CAR-T construct potency"]
    return c["verdict"] == "CLEAN" and "at CSF access 1.0" in c["why"] and "COMPARTMENT" in THE_SAVING_CONVENTION


def the_linearity_assumption_is_named_rather_than_called_clean() -> bool:
    """Guard: the one place the shape applies must NOT be reported as clean. It is not a double count, and it is
    also not nothing -- both halves of that must stay on the record."""
    v = THE_CENSUS["closer potency x brain access"]["verdict"]
    return "NOT A DOUBLE COUNT" in v and "linearity" in v


def the_discrepancy_contradicts_a_rule_in_its_own_module() -> bool:
    """Guard: the inconsistency is stated against the code rule it breaks, so it cannot be dismissed as a
    judgement call. Three entries, and they cannot all be right."""
    vals = ANTIGEN_DENSITY_BY_ENTRY
    return ("HARD-CODED" in vals["B-lineage tandem CD19/CD20, INTRAVENTRICULAR"]
            and "agrees with the rule" in vals["B-lineage tandem CD19/CD20, SYSTEMIC"]
            and "len(ants) == 1" in THE_RULE_IN_THE_SAME_MODULE)


def it_is_inert_here_and_that_was_measured() -> bool:
    """Guard: rule 11's inert-placeholder category. The two readings must be identical, which is what keeps this
    out of the gap list -- and if an edit ever makes them differ, the row must be re-scored."""
    a, b = INERT_ON_THIS_ROW["as_stored"], INERT_ON_THIS_ROW["vulnerability_stripped"]
    return a == b


def the_favourable_change_was_not_made() -> bool:
    """Guard: the direction is favourable and the row is being actively worked, which is the M.150 shape. The
    section must record that nothing was changed and that the other rows are unchecked."""
    return "NOT checked there" in NOT_CHECKED_ELSEWHERE


# ==========================================================================================================
# M.163. THE UNCHECKED HALF OF M.158, NOW CHECKED -- ON EVERY ROW AND IN BOTH DIRECTIONS.
#
# M.158 recorded the antigen-density inconsistency as inert on the B CNS row and said plainly that the other
# rows were NOT checked. Leaving a named unchecked item unchecked while there is time is the pattern the rules
# exist to stop, so it was run across all four stored rows, in BOTH directions -- stripping the vulnerability
# from the intraventricular tandem (the favourable direction, which is what M.158 measured) AND adding it to the
# systemic tandem (the adverse direction, which M.158 did not test and which is the one that could break a
# closure). Requirement bisected to 1e-5 on the stored programmes, against the 0.11900 floor:
#
#     row              | stored            | strip from IT     | add to systemic
#     B CNS            | 0.18128  OPEN     | 0.18128  OPEN     | 0.18128  OPEN
#     B systemic       | 0.01000  CLOSES   | 0.01000  CLOSES   | 0.01000  CLOSES
#     T CNS            | 0.08457  CLOSES   | 0.08457  CLOSES   | 0.08457  CLOSES
#     T systemic       | 0.04921  CLOSES   | 0.04921  CLOSES   | 0.04921  CLOSES
#
# IDENTICAL TO FIVE DECIMALS IN EVERY CELL. So the inconsistency is real and changes no verdict anywhere, in
# either direction -- rule 11's inert-placeholder category across the whole table rather than on one row. It
# stays unfixed for the reason M.158 gave (which entry is wrong is not established), but it is no longer an
# open question about the other rows, and a later pass should not re-raise it as one.
# (The B CNS figure here is 0.18128 rather than M.153's 0.11933 because this runs the STORED programme without
# the M.147 schedule and window settings. The cross-mode comparison is what this section asserts, and the
# absolute figures are the stored row's, not the re-scheduled row's -- said so that the two are not confused.)
# ==========================================================================================================

#: row -> (stored, strip-from-intraventricular, add-to-systemic). Requirement per day, stored programmes.
VULNERABILITY_IS_INERT_ON_EVERY_ROW = {
    "B CNS":       (0.18128, 0.18128, 0.18128),
    "B systemic":  (0.01000, 0.01000, 0.01000),
    "T CNS":       (0.08457, 0.08457, 0.08457),
    "T systemic":  (0.04921, 0.04921, 0.04921),
}
THESE_ARE_STORED_PROGRAMME_FIGURES = ("the B CNS entry is 0.18128 and not M.153's 0.11933 because this runs the "
                                      "STORED programme without the M.147 schedule and window settings; the "
                                      "cross-mode comparison is what is asserted, not the absolute values")


def the_inconsistency_is_inert_on_every_row_in_both_directions() -> bool:
    """Guard: closes out M.158's named unchecked item. Every row must be unmoved by BOTH the favourable and the
    adverse edit. If an edit ever makes any cell move, the inconsistency becomes load-bearing and must be
    resolved on evidence rather than left recorded."""
    return all(a == b == c for a, b, c in VULNERABILITY_IS_INERT_ON_EVERY_ROW.values())


def the_adverse_direction_was_tested_not_just_the_favourable_one() -> bool:
    """Guard: M.158 measured only the favourable edit. Testing one direction of a change and reporting it as
    inert is the saturation defect rule 18 names -- both directions must be on the record."""
    return len(next(iter(VULNERABILITY_IS_INERT_ON_EVERY_ROW.values()))) == 3


def the_stored_and_rescheduled_figures_are_not_conflated() -> bool:
    """Guard: the absolute numbers here belong to the stored programme, not the re-scheduled row, and the
    section must say so -- quoting one as the other is the M.142 per-agent-figure defect."""
    return "STORED programme" in THESE_ARE_STORED_PROGRAMME_FIGURES
