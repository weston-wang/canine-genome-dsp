"""What the Soft tissue line covers, decided on the face of the record.

The line is a GROUP, not one disease. Three questions had to be answered before any rate was
entered, and the answers are data here so that the tests and the page read the same text.
"""
from __future__ import annotations

from dataclasses import dataclass

from . import evidence as ev

GRADE_STRATA = ("I", "II", "III")

# The case every figure is read against (project rule: derive, do not discount).
BASE_CASE = {
    "dog": "otherwise healthy, neutered",
    "age_years": ev.figure("median_age_years"),
    "disease": "one tumour of the group in the skin, subcutis or underlying muscle of trunk or limb",
}

# How the dog arrives. The verdict is reported across these, never at one mixture.
INTACT = "mass in place, no operation yet"
SCAR = "scar after an unplanned or incomplete excision"
PRESENTATIONS_SCORED = (INTACT, SCAR)
PRESENTATIONS_NOT_SCORED = {
    "gross local recurrence": "scored as SCAR with the residual certain; its own measured series were not found",
    "bulk that cannot be resected": "macroscopic disease; reported as its own state with measured control times, not closed",
    "lung nodules at presentation": "the spread routes are already expressed; reported as its own state",
}

THE_THREE_ANSWERS = {
    "what_the_line_covers": (
        "Tumours of the connective-tissue group arising in the skin, subcutis and underlying muscle "
        "or fascia of the trunk and limbs. This is the population the three-grade scheme was built "
        "for, and the population every group-level figure in evidence.py was measured in."),
    "can_one_ledger_span_it": (
        "One ledger of ROUTES, yes: every tissue type in the group fails the same ways. One set of "
        "RATES, no. Rates are held per grade, two tissue types whose measured behaviour departs from "
        "the pooled rate are carried as their own departures, and evidence.consume() raises if a "
        "figure from one tissue type is used for the group without a declared transfer."),
    "grade_is_a_stratum_not_a_line": (
        "A stratum. First, grade is not known before the first operation: biopsy grade matched the "
        "excision grade in 59% of dogs and underestimated it in 29%, so a separate line per grade "
        "would have to assign the dog by a test, which this project forbids. Second, the routes are "
        "identical in every grade and only the rates move."),
}


@dataclass(frozen=True)
class Departure:
    """A tissue type inside the group whose measured behaviour departs from the pooled rate."""
    entity: str
    what_departs: str
    figures: tuple[str, ...]


TYPE_DEPARTURES = (
    Departure(ev.MUCINOUS,
              "recurs in about four dogs in ten at a median of about four months, and spreads to "
              "node or lung in one in four, so the node row and the growth rate are its own",
              ("mucinous_recurrence", "mucinous_days_to_recurrence_median", "mucinous_node_or_lung_spread")),
    Departure(ev.VESSEL_WALL,
              "recurs late and rarely spreads, and its behaviour is tied less to grade, so the "
              "horizon has to be long and the spread rows carry its own lower rate",
              ("vessel_wall_local_relapse", "vessel_wall_spread")),
)

POOLED_WITHOUT_A_RATE_OF_THEIR_OWN = (
    ev.FIBROUS, ev.FAT, ev.NERVE_SHEATH_LIMB, "undifferentiated type", "smooth-muscle type of the skin")
POOLING_STATEMENT = (
    "No type-specific rate that departs from the pooled figure was found for these, so they are "
    "scored at the grade rate. That is a pooling, stated as one, not a finding that they behave alike.")


@dataclass(frozen=True)
class Exclusion:
    """A presentation that is a different disease. Its own mark: OUT OF SCOPE, not 'not applicable'."""
    entity: str
    why_a_different_disease: str
    figures: tuple[str, ...]
    cost_of_excluding_it: str


OUT_OF_SCOPE = (
    Exclusion(ev.ORAL,
              "recurs in up to 57%, sits on bone, and its radiation harm is bone necrosis or fistula in 28%",
              ("oral_recurrence_upper", "oral_spread", "oral_stereotactic_bone_necrosis_or_fistula"),
              "a tumour of these tissue types in the mouth is not covered by any line"),
    Exclusion(ev.JOINT,
              "has already spread in 22% at diagnosis and in 41% ultimately",
              ("joint_spread_at_diagnosis", "joint_spread_ultimately"),
              "not covered by any line"),
    Exclusion(ev.VISCERAL,
              "has the opposite shape: local recurrence 5%, spread 40%",
              ("visceral_recurrence", "visceral_spread"),
              "not covered by any line; the platform had filed one of its studies under this group"),
    Exclusion(ev.RETROPERITONEAL,
              "three in four tumours here are the Spleen line's disease",
              ("retroperitoneal_share_owned_by_the_spleen_line",),
              "the remaining quarter is not covered by any line"),
    Exclusion(ev.BONE_FORMING,
              "median survival 26 days in its series, and it lands in the skeleton",
              ("bone_forming_median_survival_days",),
              "not covered by any line"),
    Exclusion(ev.NERVE_TRUNK,
              "recurs in 46% after amputation, two-year survival 22%, and reaches the canal or brainstem",
              ("nerve_trunk_recurrence", "nerve_trunk_two_year_survival"),
              "not covered by any line; the in-scope limb tumour that grows toward a trunk IS covered, as a route"),
    Exclusion("skin and subcutis presentations of the Spleen and Histiocyte lines' diseases",
              "they are owned by those lines and do not follow this group's grade scheme",
              (),
              "none: covered elsewhere"),
)


def scope_record() -> dict[str, object]:
    """The scope decision with every figure resolved, for the page and the status document."""
    return {
        "answers": dict(THE_THREE_ANSWERS),
        "strata": GRADE_STRATA,
        "presentations_scored": PRESENTATIONS_SCORED,
        "presentations_not_scored": dict(PRESENTATIONS_NOT_SCORED),
        "departures": [{"entity": d.entity, "what": d.what_departs,
                        "figures": {n: ev.figure(n).central() for n in d.figures}} for d in TYPE_DEPARTURES],
        "pooled": POOLED_WITHOUT_A_RATE_OF_THEIR_OWN,
        "pooling_statement": POOLING_STATEMENT,
        "out_of_scope": [{"entity": x.entity, "why": x.why_a_different_disease,
                          "figures": {n: ev.figure(n).central() for n in x.figures},
                          "cost": x.cost_of_excluding_it} for x in OUT_OF_SCOPE],
        "grade_evidence": {
            "biopsy_concordant": ev.figure("biopsy_grade_concordant").central(),
            "biopsy_underestimated": ev.figure("biopsy_grade_underestimated").central(),
            "recurrence_after_marginal_excision_by_grade": [
                ev.figure(f"recurrence_marginal_grade{g}").central() for g in (1, 2, 3)],
            "lung_nodules_at_presentation_by_grade": [
                ev.figure(f"lung_nodules_at_presentation_grade{g}").central() for g in (1, 2, 3)],
        },
    }
