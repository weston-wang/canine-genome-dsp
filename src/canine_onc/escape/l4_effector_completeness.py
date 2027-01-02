"""Is L4's dependence on the lethal-burden depth an artifact of MY enumeration, or irreducible?

Report 060 left lymphoma route L4 turning on one number: the route closes if and only if the
lethal-burden depth is at most 0.7058 logs. That conclusion is only as good as the arm list it
rests on, and reports 058-060 enumerated arms ad hoc -- glucocorticoid, BH3-mimetic, oncolytic,
radiation, complement -- rather than against a NAMED taxonomy, which AGENTS.md invariant 7
requires before completeness may be claimed. This module does that check, and it changes the
character of the verdict without changing the verdict.

**The question is sharper than "are there other arms".** Two of L4's arms are priced by inverting
measured canine medians, so their rates are functions of the depth itself: as the depth grows the
glucocorticoid arm weakens and the vaccine arm strengthens, and the sum
``0.1155 - 0.03613*L`` per day falls to ``0.0449/day`` at the derived depth ceiling. An arm whose
rate is NOT survival-derived is depth-INDEPENDENT and lifts the floor at every depth at once. So
there is one way to close L4 without ever determining the depth: find depth-independent, eligible
arms totalling the ``0.0451/day`` that the worst depth leaves missing. That is what a cellular or
immune effector would be, and it is the class reports 058-060 never checked.

**The repository already names that taxonomy.** ``cell_therapy.LYMPHOMA_EFFECTORS`` is the
catalogue of canine-lymphoma immune effectors with a measured potency, and its docstring
documents every arm deliberately absent, with reasons. Checked against it:

* The catalogue holds **exactly one** arm -- the caninized anti-CD20 monoclonal at 0.099/day,
  ``Grade.MEASURED`` -- and it is ``antigen_targeted``. It therefore fails L4's second filter for
  the same reason report 051 had to reject complement-dependent cytotoxicity, which is in fact
  this very antibody's MOMP-independent component. The escaping cell drops CD20.
* Anti-CD20 CAR-T is a measured canine NEGATIVE (no persistence, CD20-negative outgrowth,
  PMID 41376156) and is antigen-targeted besides.
* A tandem CD19/CD20 CAR has in vitro data only, and is antigen-targeted.
* Checkpoint antibodies are not effectors at all -- they relieve a cap on one, so they carry no
  stand-alone kill rate -- and ``immune_coupling`` grades canine lymphoma ``DISEASE_REFUTED`` on
  exactly the antigen axis this route needs robustness on.
* Bendamustine lymphodepletion is preconditioning, not an effector.
* The oncolytic is already counted, at 0.0255/day.
* **Natural-killer effectors appear nowhere in this repository.** An NK arm would pass both of
  L4's filters on mechanism -- missing-self recognition is antigen-independent and granzyme B
  cleaves caspase-3 directly -- and that is precisely why pricing one here would be the
  fabrication invariant 1 forbids. Its eligibility is not the problem; its potency is absent.

So the depth-independent deficit cannot be filled from this repository's named effector catalogue,
and L4's dependence on the lethal-burden depth is **irreducible given that catalogue** rather than
an artifact of an ad-hoc arm list. The verdict stays OPEN and is now better founded: it rests on a
named taxonomy with every absence documented, which is the standard invariant 7 sets.

The honest residual is stated in LIMITATIONS.md: a catalogue of one measured effector is a thin
taxonomy, and the NK gap is a real hole in it rather than a closed question.
"""

from __future__ import annotations

from canine_onc.escape.cell_therapy import LYMPHOMA_EFFECTORS
from canine_onc.escape.glucocorticoid_p53_independence import RESOLVED_P53_INDEPENDENT_SHARE
from canine_onc.escape.immune_coupling import ImmuneEvidence, immune_evidence_for
from canine_onc.escape.l4_closure_region import (
    LYMPHOMA_BAR_PER_DAY,
    combined_floor,
    lethal_burden_upper_bound_logs,
)

#: Arms the effector catalogue documents as deliberately absent, with why each is still
#: ineligible for L4 even if a potency arrived. Keyed as in that catalogue's docstring.
DOCUMENTED_ABSENCES: dict[str, dict[str, str]] = {
    "anti-CD20 CAR-T (canine)": {
        "catalogue_reason": "measured canine NEGATIVE: no persistence, CD20-negative outgrowth",
        "source": "PMID:41376156",
        "l4_filter_failed": "antigen-independence",
    },
    "tandem CD19/CD20 CAR": {
        "catalogue_reason": "in vitro only, no canine patient data",
        "source": "PMID:42480604",
        "l4_filter_failed": "antigen-independence",
    },
    "gilvetmab / c4G12 checkpoint antibodies": {
        "catalogue_reason": (
            "not an effector -- relieves a cap on one, so carries no stand-alone kill rate; and "
            "no canine lymphoma data at all"
        ),
        "source": "immune_coupling grades lymphoma DISEASE_REFUTED",
        "l4_filter_failed": "has no rate to contribute",
    },
    "bendamustine lymphodepletion": {
        "catalogue_reason": "a preconditioning step, not an effector",
        "source": "PMID:42969556",
        "l4_filter_failed": "has no rate to contribute",
    },
    "natural-killer effectors": {
        "catalogue_reason": (
            "ABSENT FROM THIS REPOSITORY ENTIRELY -- not listed even among the catalogue's "
            "documented absences"
        ),
        "source": "none",
        "l4_filter_failed": (
            "none: an NK arm would PASS both filters on mechanism, since missing-self recognition "
            "is antigen-independent and granzyme B cleaves caspase-3 directly. Its eligibility is "
            "not the problem; its canine potency is absent, and inventing one is what invariant 1 "
            "forbids"
        ),
    },
}


def depth_independent_deficit(*, bar_per_day: float = LYMPHOMA_BAR_PER_DAY) -> float:
    """Rate a depth-INDEPENDENT arm must supply to close L4 at every admissible depth.

    Evaluated at the depth that minimises the joint floor, which is the derived ceiling: there
    the glucocorticoid arm has fallen to zero and only the oncolytic point and the vaccine's
    added rate remain.
    """
    worst = combined_floor(lethal_burden_upper_bound_logs(), RESOLVED_P53_INDEPENDENT_SHARE)
    return bar_per_day - worst


def eligible_catalogue_effectors() -> tuple[str, ...]:
    """Members of the named effector catalogue that pass L4's antigen-independence filter."""
    return tuple(arm.name for arm in LYMPHOMA_EFFECTORS if not arm.antigen_targeted)


def l4_depth_dependence_is_irreducible() -> dict:
    """The completeness check: against a named taxonomy, no depth-independent arm is available."""
    eligible = eligible_catalogue_effectors()
    evidence, note = immune_evidence_for("lymphoma")
    return {
        "named_taxonomy": "cell_therapy.LYMPHOMA_EFFECTORS, plus its documented absences",
        "catalogue_size": len(LYMPHOMA_EFFECTORS),
        "catalogue_members": tuple(
            f"{a.name} ({a.peak_kill_per_day}/day, {a.grade.name}, "
            f"antigen_targeted={a.antigen_targeted})"
            for a in LYMPHOMA_EFFECTORS
        ),
        "members_passing_the_antigen_filter": eligible,
        "documented_absences": tuple(DOCUMENTED_ABSENCES),
        "lymphoma_immune_evidence_grade": evidence.name,
        "lymphoma_immune_evidence_note": note,
        "depth_independent_deficit_per_day": depth_independent_deficit(),
        "can_the_deficit_be_filled_from_the_catalogue": bool(eligible),
        "verdict": "OPEN",
        "finding": (
            f"The catalogue holds {len(LYMPHOMA_EFFECTORS)} canine-lymphoma effector with a "
            f"measured potency, and it is antigen-targeted, so {len(eligible)} of its members pass "
            f"L4's antigen-independence filter. Closing L4 without ever determining the "
            f"lethal-burden depth would take depth-independent eligible arms totalling "
            f"{depth_independent_deficit():.4f}/day, and none is available: every documented "
            f"absence fails a filter, carries no stand-alone rate, or -- in the case of "
            f"natural-killer effectors -- would pass on mechanism but has no canine potency "
            f"anywhere in this repository."
        ),
        "what_changed": (
            "Not the verdict. Reports 058-060 enumerated L4's arms ad hoc and could claim only "
            "that the set was complete against their own list. Checked against the repository's "
            "NAMED effector catalogue, with every deliberate absence documented, the conclusion "
            "holds: L4's dependence on the lethal-burden depth is irreducible given this "
            "catalogue, not an artifact of the enumeration. That is the standard invariant 7 sets "
            "for a completeness claim, and it is now met."
        ),
        "the_one_real_hole": (
            "A natural-killer effector is the single candidate that would pass both of L4's "
            "filters on mechanism and supply a depth-independent rate. No canine NK potency "
            "exists in this repository -- the arm is not even among the catalogue's documented "
            "absences -- so this is a genuine gap in the taxonomy rather than a closed question, "
            "and it is the one addition that could close L4 without resolving the depth."
        ),
    }


def why_the_immune_route_fails_this_disease_specifically() -> dict:
    """Lymphoma is DISEASE_REFUTED on the immune axis, and refuted on L4's own filter.

    Worth separating from "unmeasured": the canine evidence does not merely fail to support an
    immune closure here, it documents the antigen-loss escape that L4's second filter exists for.
    """
    evidence, note = immune_evidence_for("lymphoma")
    return {
        "grade": evidence.name,
        "is_refuted_not_merely_unmeasured": evidence is ImmuneEvidence.DISEASE_REFUTED,
        "note": note,
        "why_it_bears_on_L4": (
            "The refutation is on exactly the axis L4's second filter tests. The first-in-canine "
            "anti-CD20 CAR-T did not persist and drove CD20-NEGATIVE outgrowth, and CD20 loss "
            "with exons 4-5 absent is observed in dogs. So the canine record does not merely lack "
            "support for an antigen-directed immune closure in this disease -- it documents the "
            "escape. An immune arm closes L4 only if it is antigen-INDEPENDENT, which is why the "
            "polyclonal vaccine arm of report 059 was admitted and every CAR was not."
        ),
    }
