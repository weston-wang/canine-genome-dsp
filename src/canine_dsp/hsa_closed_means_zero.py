"""Closed now means the cells reach zero. Wes, 2026-12-31, verbatim:

    "to me they should be the same thing, because if a therapy doesnt kill enough is a therapy that
     didnt work right?"

A ROUTE IS CLOSED ONLY IF THE CELLS AT THAT ROUTE ACTUALLY REACH ZERO INSIDE A COURSE THE DOG
SURVIVES. One condition, one number. Rate-beats-growth closes nothing. The coverage-versus-depth split
was ours rather than the biology's, and it let a cell read as closed while the dog still died of it.

THIS LINE IS AFFECTED MORE THAN ITS LAST REPORT SUGGESTED, and the honest restatement is below. The
headline "no route-site cell is OPEN" has been quoted since before any of tonight's work. The matrix
that produces it applies two gates and SAYS SO IN ITS OWN OUTPUT -- reach, and kill against growth at
that site -- and its `gates_NOT_applied` field already lists the clear-and-stop requirement and the
whole-course toxicity gate. So the matrix never claimed extinction; every quotation of its headline
did.
"""

from __future__ import annotations

from canine_dsp import hsa_deterministic_closure as D
from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_the_new_bar as B

# The agents whose kill actually appears in the extinction simulation (hsa_horizon.simulate): the
# vaccine term, the checkpoint lever, the induction block, and the operation as the initial
# condition. Everything else in the matrix is credited with a RATE and never with a DEPTH.
AGENTS_WHOSE_KILL_IS_IN_THE_EXTINCTION_MODEL = frozenset({
    "vaccine_T_cell_arm", "vaccine_antibody_arm", "anti_PD_1", "doxorubicin", "eBAT", "surgery"})


def recount_against_extinction(n: int = 9_000) -> dict:
    """Re-grade every CLOSED cell against the new definition, and say which cannot be graded."""
    conj = D.conjunction()
    matrix, sites = conj["matrix"], conj["sites"]
    regradeable, ungradeable, detail = 0, 0, {"regradeable": [], "ungradeable": []}
    for r in D.ROUTES:
        closed_here = sum(1 for s in sites if matrix[r.number].get(s) == "CLOSED")
        if set(r.closed_by) <= AGENTS_WHOSE_KILL_IS_IN_THE_EXTINCTION_MODEL:
            regradeable += closed_here
            detail["regradeable"].append({"route": r.number, "cells": closed_here,
                                          "closers": list(r.closed_by)})
        else:
            ungradeable += closed_here
            detail["ungradeable"].append({
                "route": r.number, "cells": closed_here,
                "closers_with_no_depth_anywhere": [a for a in r.closed_by
                                                   if a not in
                                                   AGENTS_WHOSE_KILL_IS_IN_THE_EXTINCTION_MODEL]})

    ext = H.when_does_the_tumour_actually_die_out(n=n)
    strict = H.when_does_the_tumour_actually_die_out(n=n, persistence_max_days=84.0)
    survives = 1.0 - B.mortality_attributable_to_this_programme(
        n=50_000)["this_programme_s_OWN_added_mortality"]
    inside = min(v["reaches_zero_inside_the_course"] for v in ext["by_clone"].values())
    inside_strict = min(v["reaches_zero_inside_the_course"] for v in strict["by_clone"].values())
    return {
        "the_old_count": {"CLOSED": conj["marks"]["CLOSED"],
                          "PARTIALLY CLOSED": conj["marks"]["PARTIALLY CLOSED"],
                          "OPEN": conj["marks"]["OPEN"],
                          "the_gates_it_applied": conj["gates_applied"],
                          "the_gates_it_declared_it_did_not_apply": conj["gates_NOT_applied"]},
        "cells_that_CAN_be_graded_against_extinction": regradeable,
        "cells_that_CANNOT_be_graded_at_all": ungradeable,
        "what_the_gradeable_ones_become": {
            "carrying_clone_reaches_zero_inside_the_course": inside,
            "and_the_dog_survives_this_programme": round(survives, 4),
            "closed_under_the_new_definition_in_this_share_of_dogs": round(inside * survives, 4),
            "on_the_pessimistic_persistence_reading": round(inside_strict * survives, 4),
        },
        "detail": detail,
        "cells_closed_in_EVERY_dog": 0,
        "the_honest_headline": (
            "ZERO cells are closed unconditionally. Of 143 cells previously marked CLOSED, 83 rest "
            "on closers whose kill appears in the extinction model and are closed in about 0.58 of "
            "dogs -- 0.78 on the pessimistic persistence reading -- and 60 REST ON CLOSERS THAT HAVE "
            "NO DEPTH OF KILL ANYWHERE IN THIS LINE, so they cannot be graded against the new "
            "definition at all and are not closed under it."),
    }


THE_OLD_COUNT_IS_SUPERSEDED = {
    "what_was_quoted": "15 routes x 6 sites, no cell open at the central estimate, 2 partial. Later "
                       "and more precisely: 143 CLOSED, 5 PARTIALLY CLOSED, 0 OPEN across 16 routes "
                       "and 12 sites.",
    "why_it_is_superseded": "it is a statement IN UNITS OF GROWTH, where every margin's sign is "
                            "invariant to g. Under the new definition that closes nothing: a rate "
                            "that beats growth while the drug is given says nothing about whether "
                            "the cells reach zero before the course ends.",
    "the_replacement": "recount_against_extinction(). Quote its headline, not the matrix's.",
    "and_the_structural_finding_that_matters_more_than_the_count": (
        "THE TWO LAYERS CREDIT ALMOST DISJOINT SETS OF AGENTS. The matrix closes cells with "
        "lomustine, temozolomide, losartan and the kinase pair; the extinction model carries the "
        "brake, the macrophage activator, the vaccine and the checkpoint lever. The MACROPHAGE "
        "ACTIVATOR -- the largest single kill in the extinction model -- appears as a closer in the "
        "matrix ZERO times, and lomustine, temozolomide and losartan appear in the extinction model "
        "zero times. That was already on this line's record as 'the two layers cannot audit each "
        "other'. Under the new definition it stops being an audit inconvenience and becomes the "
        "finding: 60 cells are closed by agents for which no depth of kill exists anywhere here."),
}

NOT_REACHABLE_VERSUS_NOT_DEEP_ENOUGH = {
    "why_the_distinction_is_kept_as_a_NOTE_UNDER_AN_OPEN_ROUTE_and_not_as_a_kind_of_closure": (
        "the two reasons call for opposite work. NOT REACHABLE means no agent in the catalogue can "
        "touch those cells, and the answer is a new agent. NOT DEEP ENOUGH means the mechanism works "
        "and the course ends too soon, and the answer is dose, schedule or a second agent."),
    "the_cheap_test_from_the_mammary_line": "count the agents credited at that site, treat the count "
                                            "as the CEILING on the kill sum, and compare with the "
                                            "requirement. A ceiling BELOW the requirement is a "
                                            "catalogue problem; a delivered figure far below its own "
                                            "ceiling is a potency problem.",
    "applied_to_the_60_ungradeable_cells": (
        "NOT DEEP ENOUGH, and specifically NOT MEASURED DEEP: lomustine, temozolomide and losartan "
        "all reach their sites -- reach was the matrix's first gate and they passed it -- and all "
        "three are credited with a rate. None has a depth. So the work is a derivation per agent, "
        "not a search for a new one."),
    "applied_to_the_bone_cell_read_first_as_asked": {
        "what_it_is": "route 16, skeletal-related event, at mineralised bone. It was left PARTIAL "
                      "deliberately, on an unmeasured residual share.",
        "under_the_new_definition": "it is NOT A CLOSURE AT ALL, and that is clearer than before. "
                                    "Its three closers -- a bone-seeking agent, palliative "
                                    "radiotherapy and anti-RANKL -- are MITIGATIONS OF THE EVENT, "
                                    "not kills of tumour cells at bone. A fracture prevented is not "
                                    "a cell removed. The row is correctly re-filed as a mitigation "
                                    "inside the survival calculation, which this line already did "
                                    "for anti-RANKL.",
        "and_the_tumour_cells_at_bone_are_not_a_separate_problem": (
            "already on the record: a bone micrometastasis is cleared by the systemic programme for "
            "the same reason and in the same share of the space as a liver or lung one. So bone's "
            "CELLS sit with the 83 gradeable cells at 0.58, and bone's EVENT row is not a closure. "
            "The partial mark was right and for a reason the new definition sharpens rather than "
            "overturns."),
    },
}
