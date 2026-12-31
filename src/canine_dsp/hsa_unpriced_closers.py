"""Every agent credited with a kill must carry a sourced harm entry; absent must not read as zero.

Relayed from the mast cell line, 2026-12-31, where it reversed a headline: its natural killer cells
carried almost all the depth of the programme and had NO harm entry at all, and the figures were in
THE SAME PAPER as the kill, with toxicity as that trial's primary endpoint. Charged, treatment
mortality went from 0.8% to 13% and the programme fell behind standard care.

AN ABSENT HARM LOOKS LIKE A SAFE AGENT RATHER THAN A MISSING NUMBER, which is why it never triggers
the instinct a flattering figure does. It is the exact complement of this line's monotone-input rule:
a monotone input announces its direction, and an absent row announces nothing at all.

I COMMITTED THIS DEFECT TONIGHT. Repairing the brain closure at routes 4 and 14 a few hours ago, I
made temozolomide a closer at four routes and charged it nothing, because no harm figure was ever
sought. Now charged, and the zero is a PRIOR rather than a zero:

    temozolomide, gut     0 of 12 dogs, 60 mg/m2 x 5 days q28d after radiotherapy, well tolerated
                          (Cancedda 2016, PMID 25382434). Beta(1, 13) enters at about 7%.
    temozolomide, marrow  1 of 21 dogs, given WITH an anthracycline and causing significantly fewer
                          high-grade haematologic toxicoses than dacarbazine in the same design
                          (Dervisis 2007, PMID 17696856). A CEILING for temozolomide alone, so the
                          smaller of the two readings is used and the anthracycline keeps its own row.

THE OTHER FOUR UNPRICED CLOSERS ARE DECLARED, NOT DISCOVERED. Each is an agent this line evaluated
and then left out of the programme while leaving it in a route's closed_by list, which is its own
smaller fault and is recorded below rather than quietly fixed.
"""
from __future__ import annotations

from . import hsa_deterministic_closure as D
from . import hsa_horizon as H
from . import hsa_net_survival as N


# A closer's name in the route matrix against its name in the harm tables.
HARM_NAME = {
    "doxorubicin": "doxorubicin",
    "eBAT": "eBAT",
    "lomustine": "lomustine",
    "temozolomide": "temozolomide",
    "anti_PD_1": "checkpoint antibody",
    "vaccine_T_cell_arm": "vaccine",
    "vaccine_antibody_arm": "vaccine",
    "surgery": "splenectomy for a ruptured splenic mass",
    "palliative_bone_radiotherapy": "palliative bone radiotherapy (conditional, NOT in the programme)",
    "bone_seeking_agent": "radioligand",
}

# Closers with no harm entry, each with the reason it is out of the programme. A DECLARED
# exemption, so that a NEW unpriced closer fails the suite instead of joining a known list.
NOT_IN_THE_PROGRAMME = {
    "MEK_plus_TORC1_2": "the kinase pair, REPLACED by programme D. It still appears in route 12b's "
                        "closed_by and has no row in the live harm table; it does have two rows in "
                        "the audit table, which is the duplicate-table fault from the other "
                        "direction (hsa_duplicate_tables).",
    "losartan": "dropped from programme D. Still a closer at routes 6 and 15, where it is one of "
                "two and three closers respectively, so nothing rests on it alone.",
    "anti_RANKL": "re-filed as a MITIGATION inside the survival calculation rather than a route "
                  "closure, and still listed at route 16, which is already only PARTIALLY CLOSED.",
}


def priced_agents() -> set:
    return ({k[0] for k in H.LOADS} | {r["agent"] for r in N.DEATH_RISKS}
            | {r["agent"].split(" (")[0].split(",")[0] for r in N.DEATH_RISKS})


def unpriced_closers() -> list[str]:
    """Closers with no harm entry and no declared reason to be without one."""
    priced = priced_agents()
    out = []
    for closer in sorted({m for r in D.ROUTES for m in r.closed_by}):
        if closer in NOT_IN_THE_PROGRAMME:
            continue
        name = HARM_NAME.get(closer, closer)
        if name not in priced and not any(name in p for p in priced):
            out.append(closer)
    return out


ZEROS_ARE_CARRIED_AS_PRIORS = {
    "the_rule": "a zero-event count is carried as a prior with its mass where the denominator "
                "allows, never as a zero.",
    "already_true_on_this_line": "every zero-event harm row goes through a Beta or Gamma posterior "
                                 "with a +1 prior, so 0 of 23 enters at about 2% and 0 of 12 at "
                                 "about 7%. The machinery predates tonight and was built after an "
                                 "earlier correction on the mortality rows.",
    "the_new_row_uses_it": "temozolomide's 0 of 12 enters at Beta(1, 13), mean 0.071.",
    "the_one_place_a_zero_still_means_zero": "an agent with no row at all, which is the defect this "
                                             "module exists to catch. A missing row is not a zero "
                                             "count; it is no count.",
}


# =================================================================================================
# THE COUNT OVER THE WHOLE CATALOGUE, not over the route closers alone.
#
# Relayed 2026-12-31 after the oral line found 23 of its 29 kill-carrying agents charged NO side
# effects at all, and the mast cell line's headline reversed on one such agent. THE COUNT IS THE
# FINDING, so it is reported as a count.
#
# Running it over the closers alone found one defect (temozolomide, mine). Running it over the whole
# catalogue -- hsa_agent_tiers.PROGRAM_AGENTS as well as the route matrix and the optimiser --
# found a SECOND, and it is the second PROCEDURE on this line to be credited without being charged.

CATALOGUE_SYNONYMS = {
    "surgery": "splenectomy",
    "vaccine_T_cell_arm": "vaccine", "vaccine_antibody_arm": "vaccine", "ERstrePs vaccine": "vaccine",
    "anti_PD_1": "checkpoint antibody", "caninized anti-PD-1 / anti-PD-L1": "checkpoint antibody",
    "MEK_plus_TORC1_2": "kinase pair", "trametinib (MEK)": "kinase pair",
    "dual TORC1/2 inhibitor": "kinase pair",
    "bone_seeking_agent": "radioligand",
    "palliative_bone_radiotherapy": "palliative bone radiotherapy",
    "craniotomy and resection of a solitary intracranial deposit": "craniotomy",
}

THE_CATALOGUE_COUNT = {
    "kill_carrying_agents_after_merging_synonyms": 19,
    "charged_a_sourced_harm_figure": 15,
    "unpriced": 4,
    "unpriced_and_in_the_programme_as_a_contingency": ["craniotomy", "brain stereotactic "
                                                       "radiosurgery"],
    "unpriced_and_declared_out_of_the_programme": ["kinase pair", "losartan", "anti-RANKL"],
    "the_second_procedure_found": "craniotomy with resection of a solitary intracranial deposit. It "
                                  "sits in hsa_agent_tiers.PROGRAM_AGENTS as an exists-today agent "
                                  "and had NO harm entry of any kind. Now charged 16 of 125 "
                                  "procedures as the grade-3-plus neurologic event rate (Parker "
                                  "2022, PMID 35170074: 88 dogs, 125 intracranial surgeries, early "
                                  "postoperative seizures after 16, and those dogs were less likely "
                                  "to survive to discharge). Episodes 0 in the recommended "
                                  "programme, conditional on an operable solitary deposit. Rule 15 "
                                  "direction: a metastatic deposit in a dog already carrying "
                                  "disseminated disease is the harder case, so 16 of 125 is a FLOOR.",
    "the_pattern_in_both_procedure_misses": "palliative bone radiotherapy and craniotomy were missed "
                                            "the same way -- each is in NEITHER the drug programme "
                                            "list NOR the exclusion list, which is how a charge "
                                            "reaches zero with nobody setting it to zero. The "
                                            "catalogue's own structure, drugs in one place and "
                                            "procedures in another, is what hides them.",
    "the_result_stated_the_right_way": "15 of 19 priced, 2 unpriced contingencies now reduced to 1, "
                                       "3 declared out of the programme, and the verdict unchanged. "
                                       "That is a different statement from never having looked, "
                                       "which is what the count exists to distinguish.",
    "still_unpriced": "brain stereotactic radiosurgery. Named rather than guessed: no canine series "
                      "of radiosurgery for a secondary deposit of this tumour was retrievable "
                      "tonight, and the anaesthetic episodes it needs are already charged under "
                      "palliative radiotherapy's row at the same per-session rate.",
}


# =================================================================================================
# EVERY KILL-CARRYING ITEM IN EXACTLY ONE LIST.
#
# The mechanism behind both procedure misses, relayed onward as its own shape: A CHARGE REACHES ZERO
# WITH NOBODY DECIDING IT WHEN AN ITEM SITS IN NEITHER THE DRUG LIST NOR THE EXCLUSION LIST. That is
# the GAP BETWEEN TWO LISTS rather than a wrong entry in either, which is why no check of either list
# found it. Same structure as the lymph node line's marks covering every row exactly once.
#
# The repair is a PARTITION, not a search: every agent credited with a kill belongs to exactly one of
# three declared sets, and the suite fails on an agent in none of them OR in two.

CATALOGUE = (
    "splenectomy", "pericardectomy", "vaccine", "doxorubicin", "eBAT", "checkpoint antibody",
    "lomustine", "temozolomide", "cyclophosphamide tablets with furosemide", "chlorambucil tablets",
    "macrophage activator", "epigenetic inhibitor", "radioligand",
    "palliative bone radiotherapy", "craniotomy",
    "brain stereotactic radiosurgery", "kinase pair", "losartan", "anti-RANKL",
)

# 1. GIVEN IN THE RECOMMENDED PROGRAMME, and therefore charged every course.
IN_THE_PROGRAMME = (
    "splenectomy", "vaccine", "doxorubicin", "eBAT", "checkpoint antibody",
    "cyclophosphamide tablets with furosemide", "chlorambucil tablets", "macrophage activator",
    "epigenetic inhibitor", "radioligand",
)

# 2. GIVEN ONLY ON A CONDITION, charged with episodes 0 in the recommended programme and a real
#    per-session rate when the condition holds. THIS IS THE LIST THAT DID NOT EXIST, and its absence
#    is what let two procedures fall between the other two.
CONDITIONAL = {
    "lomustine": "brain disease only; moved out of the routine block",
    "temozolomide": "brain disease only; added as a closer at routes 4, 8, 12b and 14",
    "pericardectomy": "pericardial involvement only, about 8.7% of dogs",
    "palliative bone radiotherapy": "a load-bearing skeletal deposit only",
    "craniotomy": "an operable solitary intracranial deposit only",
    "brain stereotactic radiosurgery": "intracranial disease not amenable to resection; STILL "
                                       "UNPRICED, named rather than guessed, and its anaesthetic "
                                       "episodes are charged under palliative radiotherapy's row",
}

# 3. ASSESSED AND LEFT OUT, each with the reason, which is NOT_IN_THE_PROGRAMME above.


def partition() -> dict:
    """Every catalogue agent must appear in exactly one of the three lists."""
    # The exclusion list is keyed by the ROUTE MATRIX's names and the catalogue by the harm
    # tables', which is the same two-vocabularies problem as the duplicate tables. Normalised here
    # rather than renamed, because renaming a closed_by entry changes the matrix.
    left_out = {CATALOGUE_SYNONYMS.get(a, a.replace("_", "-")) for a in NOT_IN_THE_PROGRAMME}
    lists = {"in the programme": set(IN_THE_PROGRAMME),
             "conditional": set(CONDITIONAL),
             "assessed and left out": left_out}
    counts = {a: sum(1 for s in lists.values() if a in s) for a in CATALOGUE}
    stray = sorted(a for s in lists.values() for a in s if a not in CATALOGUE)
    return {
        "catalogue": len(CATALOGUE),
        "in_no_list": sorted(a for a, c in counts.items() if c == 0),
        "in_more_than_one_list": sorted(a for a, c in counts.items() if c > 1),
        "not_in_the_catalogue_at_all": stray,
        "partitions": all(c == 1 for c in counts.values()) and not stray,
    }


def planted_gap_is_caught() -> dict:
    """Ship the partition with a case proving it fails: an agent removed from every list."""
    global IN_THE_PROGRAMME
    saved = IN_THE_PROGRAMME
    try:
        IN_THE_PROGRAMME = tuple(a for a in saved if a != "doxorubicin")
        caught = partition()
    finally:
        IN_THE_PROGRAMME = saved
    return {"planted": "doxorubicin removed from every list",
            "in_no_list": caught["in_no_list"],
            "partitions_while_planted": caught["partitions"],
            "the_check_bites": "doxorubicin" in caught["in_no_list"]
                               and caught["partitions"] is False}


def audit() -> dict:
    return {
        "closers": len({m for r in D.ROUTES for m in r.closed_by}),
        "unpriced_and_undeclared": unpriced_closers(),
        "unpriced_but_declared_out_of_the_programme": sorted(NOT_IN_THE_PROGRAMME),
        "my_own_instance_committed_tonight": "temozolomide, made a closer at routes 4, 8, 12b and 14 "
                                             "hours earlier and charged nothing. Now two rows.",
        "zeros_enter_as_priors": True,
        "catalogue_count": {k: THE_CATALOGUE_COUNT[k] for k in
                            ("kill_carrying_agents_after_merging_synonyms",
                             "charged_a_sourced_harm_figure", "unpriced")},
        "procedures_credited_without_being_charged_tonight": 2,
        "partition": partition()["partitions"],
        "the_list_that_did_not_exist": "conditional -- given only on a condition. Its absence is what "
                                       "let two procedures fall between the drug list and the "
                                       "exclusion list.",
        "partition_check_bites": planted_gap_is_caught()["the_check_bites"],
    }
