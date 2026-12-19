"""L4's requirement, corrected: p53-INDEPENDENT induction, not MOMP-INDEPENDENT kill.

Report 047 reduced lymphoma routes L4, L7 and L9 to a single requirement and named it
"MOMP-independent kill". For L7 and L9 that framing is right. For **L4 it is too strong**, and
the over-tightening is a criterion error of the same family as the two already caught in this
program (licensure where the bar is evidence, report 048/052; a response rate where the model
means a death rate, report 051).

L4's route, as enumerated in ``lymphoma_escapes.ESCAPE_UNIVERSE``, is *"TP53 loss-of-function
(25.6% founder, PMID 39922874) blunts the intrinsic apoptotic response that cytotoxics rely
on."* The escaping cell is **TP53-null**. It is *not* MOMP-blocked. TP53 loss removes the
**transcriptional induction** of BAX, PUMA and NOXA; it does not delete BAX/BAK, and it does not
close the pore. Any BH3-only protein induced through a p53-independent route still engages
BAX/BAK and still executes MOMP in that cell.

So the class of arms eligible to close L4 is **wider** than report 047 allowed: it is every arm
whose pro-apoptotic induction is p53-independent, which includes MOMP-independent arms as a
subset but is not limited to them. The glucocorticoid axis is the obvious member --
NR3C1 -> BIM induction is substantially p53-independent, and prednisolone is already in the
program.

**And the widened class still fails, now measurably.** The decisive datum is a prospective
multi-institution canine trial of prednisone MONOTHERAPY in exactly this disease: the Canine
Lymphoma Steroid Only trial, 109 dogs across 15 institutions, median overall survival **50 days**
(95% CI 41-59) on prednisone alone (PMID 34125606). Dogs progressed to death. A finite median
survival means the net growth rate stayed POSITIVE, so the kill delivered is strictly below the
0.090/day bar -- and that conclusion needs no inversion, no assumed untreated baseline and no
assumed lethal-burden logs. The repository's own ``survival_margin.survival_margin_status``
encodes the same guard and returns OPEN on survival data alone, "however large the slowing".

The gain is not a closure. It is that L4's prednisolone candidate moves from *"no canine
fractional-neutralisation figure exists"* to *a measured canine negative in the target species
and disease*, which is a strictly better ledger entry and a worse outlook.
"""

from __future__ import annotations

__all__ = [
    "CLSO_TRIAL",
    "PREDNISONE_MONOTHERAPY_MST_DAYS",
    "l4_requirement_correction",
    "p53_independent_arms_for_l4",
    "prednisolone_is_a_measured_canine_negative",
    "why_a_finite_median_survival_refutes_a_bar_clearing_arm",
]

#: Median overall survival on prednisone monotherapy, with its 95% CI (PMID 34125606).
PREDNISONE_MONOTHERAPY_MST_DAYS: tuple[float, float, float] = (41.0, 50.0, 59.0)

#: The trial supplying it, recorded so the datum is never detached from its design.
CLSO_TRIAL: dict = {
    "pmid": "34125606",
    "name": "Canine Lymphoma Steroid Only (CLSO) trial",
    "design": "prospective, 15 institutions, previously untreated dogs",
    "n_dogs": 109,
    "disease": "peripheral nodal, intermediate- or large-cell lymphoma",
    "regimen": "prednisone 40 mg/m2 PO daily x 7 d, then 20 mg/m2 PO daily",
    "median_overall_survival_days": 50.0,
    "ci95_days": (41.0, 59.0),
    "why_it_is_the_right_datum": (
        "It is monotherapy, prospective, in the target species, in the target disease, in "
        "previously untreated dogs, with survival as the primary endpoint. There is no "
        "combination to apportion and no cross-species or cross-disease transfer to justify. "
        "For a question about what the glucocorticoid axis delivers on its own, no better "
        "canine datum exists."
    ),
}


def l4_requirement_correction() -> dict:
    """Why L4's requirement is p53-independence, and why report 047 over-tightened it."""
    return {
        "report_047_said": "MOMP-independent kill",
        "the_route_actually_says": (
            "TP53 loss-of-function blunts the intrinsic apoptotic response that cytotoxics rely "
            "on (lymphoma_escapes.ESCAPE_UNIVERSE). The escaping cell is TP53-null, not "
            "MOMP-blocked."
        ),
        "the_mechanistic_difference": (
            "TP53 loss removes the TRANSCRIPTIONAL induction of BAX, PUMA and NOXA. It does not "
            "delete BAX or BAK, and it does not close the pore. A BH3-only protein induced "
            "through any p53-independent route still engages BAX/BAK and still executes MOMP in "
            "a TP53-null cell. MOMP-independence is therefore SUFFICIENT but not NECESSARY."
        ),
        "what_this_widens": (
            "The eligible class for L4 becomes every arm with p53-independent pro-apoptotic "
            "induction, of which MOMP-independent arms are a subset. The glucocorticoid axis "
            "(NR3C1 -> BIM) is the obvious addition, and prednisolone is already in the program."
        ),
        "what_it_does_not_widen": (
            "L7 and L9 are untouched. L7's escaping cell is defined by drug cross-resistance and "
            "L9's by immune evasion, and neither requirement was ever about p53 specifically. "
            "The correction is local to L4."
        ),
        "the_error_family": (
            "Third of its kind in this program: licensure substituted for the evidence bar "
            "(reports 048, 052), a response rate substituted for a death rate (report 051), and "
            "now a sufficient condition substituted for a necessary one. All three were caught "
            "by re-reading a definition rather than by any test."
        ),
    }


def why_a_finite_median_survival_refutes_a_bar_clearing_arm() -> dict:
    """The inequality that needs no inversion, no baseline and no assumed burden."""
    return {
        "argument": (
            "An arm delivering kill at or above the growth bar produces non-progression: burden "
            "does not increase, so there is no time-to-death to measure. The CLSO trial measured "
            "one -- a median of 50 days in 109 previously untreated dogs -- so burden increased "
            "to a lethal threshold on treatment, so the net rate was POSITIVE, so the kill "
            "delivered was strictly below the 0.090/day bar."
        ),
        "what_it_does_not_require": (
            "No survival inversion, because the sign of the net rate is read off the existence "
            "of a finite median, not off its value. No untreated baseline, which this program "
            "has no grounded canine figure for. No assumed number of logs between presentation "
            "and death, which is the quantity report 034 notes cancels only in RATIOS."
        ),
        "what_it_cannot_give": (
            "A magnitude. Converting 50 days into a per-day kill rate would need both an "
            "untreated baseline and a lethal-burden log count, neither of which is grounded "
            "here, so this module reports the INEQUALITY and refuses the point estimate. "
            "Quoting a figure like '0.027/day' would be a number chosen, not derived."
        ),
        "the_repository_already_agrees": (
            "survival_margin.survival_margin_status returns OPEN on survival data alone and "
            "documents why: 'a positive net rate is not durable control, however large the "
            "slowing.' That guard was written before this datum was looked up and it decides "
            "this case without amendment."
        ),
        "bound": "prednisolone monotherapy kill < 0.090/day (strict)",
    }


def prednisolone_is_a_measured_canine_negative() -> dict:
    """L4's prednisolone candidate, upgraded from unmeasured to measured and insufficient."""
    return {
        "candidate": "glucocorticoid-induced apoptosis via NR3C1 -> BIM (p53-independent)",
        "mechanism_is_correct": (
            "BIM induction through the glucocorticoid receptor is substantially p53-independent, "
            "so it does engage BAX/BAK in a TP53-null cell. The mechanism is not the problem."
        ),
        "status_before": (
            "'Prednisolone contributes p53-INDEPENDENT apoptosis through the glucocorticoid "
            "receptor ... but no canine fractional-neutralisation figure exists for it either.' "
            "An unmeasured quantity."
        ),
        "status_after": (
            "A measured canine negative. 109 previously untreated dogs, 15 institutions, "
            "prednisone monotherapy, median overall survival 50 days (95% CI 41-59), "
            "PMID 34125606. The arm is real, the mechanism is right, and the magnitude is "
            "strictly below the bar."
        ),
        "effect_on_the_ledger": (
            "L4 stays OPEN and its entry gets strictly better. Two of its three candidate "
            "mechanisms now carry measured canine refutations rather than silence: the "
            "complement route was refuted by founder count in report 051, and the glucocorticoid "
            "route is refuted by this trial. One candidate survives -- the BH3-mimetic -- whose "
            "adjudicating datum is 18 already-collected per-dog EC50 values published only as a "
            "mean and an SD (PMID 36433867)."
        ),
        "why_this_is_progress": (
            "An OPEN route backed by measured negatives is a different object from an OPEN route "
            "backed by absent data. The first says the obvious arms have been tried and priced; "
            "the second says nobody looked. Recording negatives is the point -- AGENTS.md makes "
            "them first-class outputs -- and it is what stops a fifth framing from re-proposing "
            "prednisolone."
        ),
    }


def p53_independent_arms_for_l4() -> dict:
    """Every arm eligible under the CORRECTED requirement, with its measured status."""
    return {
        "glucocorticoid (NR3C1 -> BIM)": {
            "p53_independent": True,
            "in_the_program": True,
            "measured_canine_magnitude": "median OS 50 d as monotherapy (PMID 34125606)",
            "clears_the_bar": False,
            "verdict": "MEASURED NEGATIVE -- a finite median survival means a positive net rate",
        },
        "complement-dependent cytotoxicity (anti-CD20)": {
            "p53_independent": True,
            "in_the_program": True,
            "measured_canine_magnitude": "share of a 0.2193-0.4598/day total is unmeasured",
            "clears_the_bar": False,
            "verdict": (
                "REFUTED in report 051 -- antigen-dependent, and the coupled CD20-negative "
                "escape state is populated at every swept corner"
            ),
        },
        "oncolytic adenoviral lysis": {
            "p53_independent": True,
            "in_the_program": False,
            "measured_canine_magnitude": "0.0255/day (PMID 36600663, glioma transfer)",
            "clears_the_bar": False,
            "verdict": "28% of the bar -- real, obtainable, and insufficient alone",
        },
        "BH3-mimetic at MOMP": {
            "p53_independent": True,
            "in_the_program": False,
            "measured_canine_magnitude": (
                "canine B-cell venetoclax EC50 mean ~288 uM (SD ~700, 18 dogs, PMID 36433867) "
                "against ~0.023 uM in T cells; the summary statistics admit a sensitive subset "
                "of 0-85.5% and cannot adjudicate it"
            ),
            "clears_the_bar": None,
            "verdict": (
                "THE ONE SURVIVING CANDIDATE. Undecided, and decidable without a new trial: the "
                "18 individual EC50 values already exist and were published only as a mean and "
                "an SD."
            ),
        },
    }
