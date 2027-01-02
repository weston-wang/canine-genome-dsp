"""The emitted selectivity p-values are one correlated family, not independent confirmations (hatch M6).

Methodological route M6 (multiple-hypothesis inflation) is PARTIAL: report 271 controlled the selection-
inflation facet (the Pareto frontier is smaller than a randomized-label null), but the LATENT facet --
"p-value correction when tests are emitted" -- stayed open. The platform now emits hypothesis tests: report
271's one-sided tail probability and report 272's six cells. This module answers the correction question
directly, with the correct statistical instrument and an honest reading.

The complete family of emitted hypothesis-test p-values is seven numbers (271 plus 272's 2 null kinds x 3
seeds), and they are NOT seven distinct hypotheses: every one tests the single hypothesis "the observed
frontier (size 8) is smaller than its null". The three seeds per null kind are Monte-Carlo-noise replicates
of the SAME tail probability (they converge as the draw count grows), and the two null kinds (label-shuffle
and bootstrap) are correlated constructions of the same null conditioned on the identical observed frontier
and data matrix. So the number of DISTINCT hypotheses is one, realised through correlated re-tests.

Two consequences follow. (1) Family-wise correction for distinct hypotheses (Holm/Bonferroni over the
seven) is the WRONG instrument here -- it would treat replicates and corroborations as independent
discoveries and inflate the Type-II error; the correct report is a single marginal result, the primary
one-sided p about 0.026 (selective at 0.05). (2) A sobering honesty check: IF the seven were (wrongly)
treated as a distinct family, step-down Holm rejects none of them -- the smallest p (about 0.020) already
exceeds alpha/7. The claim survives ONLY under the correct one-hypothesis model, and even there it is
marginal. The platform must therefore report selectivity as a SINGLE marginal test, never stack the seven
as independent confirmations, and apply the Holm instrument provided here only to genuinely distinct
hypotheses it emits in future.

This resolves how the emitted p-values must be treated and supplies the correction instrument, but it does
NOT close M6: the single result is marginal and correction-fragile, so M6 stays PARTIAL and the honest
residual is named. It is a MEASURED methodological control that sets no clearance value and moves no escape
route. Reuses reports 271/272. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``. No PMID is cited.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "emitted_selectivity_pvalue_family",
    "holm_correction",
    "multiplicity_assessment",
    "the_multiplicity_claim",
    "what_this_multiplicity_analysis_does_not_establish",
]

_ALPHA: float = 0.05


def holm_correction(pvalues, alpha: float = _ALPHA) -> dict[str, object]:
    """Holm step-down family-wise correction. Reusable for any genuinely distinct hypothesis family.

    Sorts ascending and rejects p(k) only while every smaller p has already been rejected against its
    own threshold ``alpha / (n - k)`` (0-based k). Returns per-test rows and whether any is rejected.
    """
    ps = sorted(float(p) for p in pvalues)
    n = len(ps)
    rows = []
    still_rejecting = True
    for k, p in enumerate(ps):
        threshold = alpha / (n - k)
        reject = still_rejecting and p <= threshold
        if not reject:
            still_rejecting = False
        rows.append({"p": round(p, 4), "threshold": round(threshold, 4), "reject": reject})
    return {"n": n, "alpha": alpha, "rows": rows, "any_reject": any(r["reject"] for r in rows)}


def emitted_selectivity_pvalue_family() -> dict[str, object]:
    """Enumerate every hypothesis-test p-value the platform emits, with the one hypothesis they test."""
    from canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null import (
        label_shuffle_null,
    )
    from canine_onc.escape.the_frontier_selectivity_is_robust_across_nulls import (
        selectivity_is_robust_across_nulls,
    )

    primary = label_shuffle_null()
    robust = selectivity_is_robust_across_nulls()
    members = [
        {
            "source": "report-271",
            "null_kind": "permutation",
            "seed": primary["seed"],
            "p": float(primary["one_sided_lower_tail_p"]),
        }
    ]
    for cell in robust["cells"]:
        members.append(
            {
                "source": "report-272",
                "null_kind": cell["null_kind"],
                "seed": cell["seed"],
                "p": float(cell["one_sided_lower_tail_p"]),
            }
        )
    return {
        "hypothesis": "the observed Pareto frontier (size 8) is smaller than its null (selectivity)",
        "members": members,
        "n_pvalues": len(members),
        "null_kinds": sorted({m["null_kind"] for m in members}),
        "primary_p": float(primary["one_sided_lower_tail_p"]),
    }


def multiplicity_assessment() -> dict[str, object]:
    """Decide the correct treatment of the emitted p-value family and report the honest evidence."""
    family = emitted_selectivity_pvalue_family()
    members = family["members"]
    ps = [m["p"] for m in members]

    # seeds within one null kind are MC-noise replicates: their spread is small relative to the level.
    by_kind: dict[str, list[float]] = {}
    for m in members:
        by_kind.setdefault(m["null_kind"], []).append(m["p"])
    within_kind_spread = {k: round(max(v) - min(v), 4) for k, v in by_kind.items()}

    holm_as_if_distinct = holm_correction(ps)
    primary_p = family["primary_p"]
    return {
        "n_pvalues": family["n_pvalues"],
        "distinct_hypotheses": 1,
        "n_null_kinds": len(family["null_kinds"]),
        "within_null_kind_pvalue_spread": within_kind_spread,
        "seeds_are_monte_carlo_replicates": all(s <= 0.02 for s in within_kind_spread.values()),
        "correct_instrument": (
            "report a single marginal result; no distinct-hypothesis correction applies because only one "
            "hypothesis is tested"
        ),
        "primary_one_sided_p": round(primary_p, 4),
        "selective_under_correct_model": bool(primary_p < _ALPHA),
        "survives_holm_if_wrongly_treated_as_distinct": holm_as_if_distinct["any_reject"],
        "claim_is_marginal_and_correction_fragile": bool(
            primary_p < _ALPHA and not holm_as_if_distinct["any_reject"]
        ),
        "closes_m6": False,
    }


def the_multiplicity_claim() -> Claim:
    """The claim: the emitted p-values are one correlated family; the honest evidence is single + marginal."""
    result = multiplicity_assessment()
    return Claim(
        name="the_emitted_selectivity_pvalues_are_one_correlated_family",
        statement=(
            f"The platform emits {result['n_pvalues']} hypothesis-test p-values, but they test one "
            "hypothesis (frontier selectivity): seeds are Monte-Carlo replicates and the "
            f"{result['n_null_kinds']} null kinds are correlated. The correct report is a single marginal "
            f"result (one-sided p {result['primary_one_sided_p']}, selective at 0.05); distinct-hypothesis "
            "correction does not apply, and under a (wrong) distinct-family Holm none of the seven would be "
            "rejected -- so selectivity must be reported as a single marginal test, never stacked. This "
            "resolves how the emitted p-values are treated and supplies the Holm instrument, but it does "
            "NOT close M6 (the result is marginal and correction-fragile); M6 stays PARTIAL and moves no "
            "escape route."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "canine_onc.escape.the_emitted_pvalues_are_one_correlated_family::multiplicity_assessment"
            ),
            note=(
                "a passing in-repo control is a measurement of the software: the p-value family is read "
                "live from reports 271/272 and the Holm instrument is exercised on it; nothing is "
                "fabricated and no ledger grade is changed"
            ),
            scope="population",
            stipulated_inputs=(
                ("that the seven p-values test a single hypothesis -- justified because the seeds only "
                "change Monte-Carlo noise and the two null kinds re-test the same selectivity hypothesis on "
                "the same data and observed frontier"),
                ("that 'marginal' is judged at the conventional alpha=0.05; the primary p (~0.026) is "
                "below it but close, and fragile to any distinct-family correction"),
            ),
        ),
        tags=("report-278", "methodological", "M6", "multiplicity", "p-value-correction"),
    )


def what_this_multiplicity_analysis_does_not_establish() -> tuple[str, ...]:
    """Limits of the multiplicity analysis, stated before anything is read out of it."""
    return (
        ("That M6 is closed. It stays PARTIAL: the instrument now exists and the family is correctly "
        "characterised, but the single selectivity result is marginal (p~0.026) and would not survive a "
        "distinct-family correction, so the honest residual remains."),
        ("That the selectivity is strong. The correct one-hypothesis treatment leaves one marginal p just "
        "under 0.05; this analysis concerns multiplicity, not statistical power, which stays limited."),
        ("That the p-values are independent. They are positively correlated (shared observed frontier and "
        "data); the seeds are Monte-Carlo replicates. Treating them as independent would overstate "
        "confidence."),
        ("That no future correction is needed. The Holm instrument is provided precisely so that any "
        "genuinely distinct hypotheses the platform emits later are corrected; none exist yet."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
