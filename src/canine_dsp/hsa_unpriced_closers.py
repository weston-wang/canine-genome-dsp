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


def audit() -> dict:
    return {
        "closers": len({m for r in D.ROUTES for m in r.closed_by}),
        "unpriced_and_undeclared": unpriced_closers(),
        "unpriced_but_declared_out_of_the_programme": sorted(NOT_IN_THE_PROGRAMME),
        "my_own_instance_committed_tonight": "temozolomide, made a closer at routes 4, 8, 12b and 14 "
                                             "hours earlier and charged nothing. Now two rows.",
        "zeros_enter_as_priors": True,
    }
