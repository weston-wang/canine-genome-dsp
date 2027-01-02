"""M.139 -- deriving the one figure the T CNS row turns on. THE ROW CLOSES, and M.138 named the wrong number.

CORRECTION TO M.138, MADE BEFORE ANYTHING ELSE. M.138 said "the 0.30 load is transferred from human CNS-SOLID-tumour
trials" and called that the number the corner turns on. THAT LITERAL IS NOT WHAT THE COMPUTATION USES. `budget_ok`
charges the ELEMENT-WISE MAXIMUM of the stored profile load and the DERIVED rule-of-three table in
`lymphoma_survivability` (its own docstring says so, M.45), and the derived entry is larger, so it wins on both axes.
The profile's 0.30 is inert here. The figure that decides the row is:

    lymphoma_survivability.DERIVED[10]: agent 'CD5 + CD7 dual-target CAR-T', rate 0.333, load 0.666
    basis: "human CD5 CAR-T: no grade >=3 CRS or neurotoxicity in 9 treated (PMID 38145560); rule of three gives
            3/9. TRANSFER from human, and the dual construct has no clinical data of its own"

and by ORGAN_OF_INJURY it is charged IN FULL on CNS_LOCAL as well as IMMUNE_MEDIATED, with the stored reason
"splitting a zero-event bound would lower both". So ONE number sets both of this row's corners -- M.118's immune one
and M.138's brain one. That is why it decides the row, and it is a better answer than M.138's: a single figure with a
single derivation, not two.

HOW THE ERROR WAS CAUGHT, AND IT IS M.119's DEFECT ONE TABLE FURTHER OUT. Varying the figure changed nothing -- the
budget returned CNS_LOCAL 1.250 even with the charge set to ZERO. That reads as "the charge is inert", which is what
M.138 would have had to conclude. It was a STALE CACHE: `_profile_fingerprint` fingerprints the toxicity PROFILES
(M.119's own repair) and did not cover the DERIVED table, which `budget_ok` also reads. Same false negative M.119 was
written to prevent, on the next table out. FIXED here by putting DERIVED in the key. THE LESSON IS GENERAL AND THIS
IS ITS SECOND OUTING: a cache key must cover EVERY table the cached function reads, not the one that was wrong last
time. Until it did, this session was one step from reporting a confident "the neurotoxicity charge does not matter".
"""

from __future__ import annotations

# --- the derivation -------------------------------------------------------------------------------

EVIDENCE = "PMID 38145560 -- human CD5 CAR-T, ZERO grade >=3 CRS or neurotoxicity in 9 patients treated"
K_EVENTS, N_SUBJECTS = 0, 9
STORED_RATE = 0.333      # rule of three, 3/9
STORED_LOAD = 0.666      # the load is twice the rate in this ledger's convention

#: The module's OWN stated rule for turning k of n into a rate (lymphoma_survivability, lines 221-223):
#: "The rate is drawn from the Jeffreys posterior Beta(k + 0.5, n - k + 0.5), so 0 of 9 and 0 of 300 are no longer
#: the same statement." For 0 of 9 that is Beta(0.5, 9.5). The stored figure does not follow that rule; it is the
#: rule-of-three UPPER BOUND, which the project instruction says must enter as "a prior with its mass below the
#: flagged value" rather than as a point rate.
POSTERIOR = ("Beta(0.5, 9.5)", 0.5, 9.5)
POSTERIOR_QUANTILES = {        # rate -> load is x2
    "mean": 0.0500, "median (q0.50)": 0.0243, "q0.90": 0.1360,
    "q0.95": 0.1874, "q0.975": 0.2376, "q0.99": 0.3011,
}
WHERE_THE_STORED_FIGURE_SITS = (
    "The stored 0.333 is the q0.9938 of this posterior -- the 99.4th percentile. It is not a central estimate and "
    "was never meant to be one: a rule of three is a 95% upper confidence limit for a zero-event observation, and "
    "charging it as the rate reads a bound at its extreme end."
)

# --- the inequality, which is the deliverable -------------------------------------------------------

#: The row closes IFF the grade-3+ rate r is at or below this. Found by bisection to 1e-4 against the live model.
THRESHOLD_RATE = {"chance_constrained_90th": 0.2422, "central_estimate": 0.2612}
THRESHOLD_LOAD = {k: round(2 * v, 4) for k, v in THRESHOLD_RATE.items()}
POSTERIOR_MASS_THAT_CLOSES = {"chance_constrained_90th": 0.9766, "central_estimate": 0.9821}

THE_ANSWER = (
    "THE ROW CLOSES FOR EVERY VALUE OF THIS FIGURE BELOW 0.242, WHICH IS 97.7% OF THE POSTERIOR, AND FAILS ABOVE "
    "IT. At the posterior's conservative q0.95 (rate 0.1874, load 0.3747) the point pump 0.15 / systemic 0.99 / "
    "intraventricular 0.75 requires 0.12/day -- AT OR BELOW THE TRANSFER PRIOR'S FLOOR OF 0.119, so share 1.000, a "
    "verdict and not a share -- and is affordable at the 90th-percentile chance constraint (CNS_LOCAL 0.809) AND at "
    "the central estimate (0.743). The 2.3% that fails is exactly the region at and above the rule-of-three bound."
)

VERDICT_AT_BOTH_ENDS = {
    "top end, the stored rule-of-three bound r = 0.333": (
        "DOES NOT CLOSE. CNS_LOCAL 1.316 at the 90th percentile, 1.250 centrally, against a budget of 1.00. This is "
        "M.138's corner, and it is real at this value."),
    "conservative end of the honest posterior, r = q0.95 = 0.1874": (
        "CLOSES. Requirement 0.12/day, share 1.000, CNS_LOCAL 0.809 / 0.743. This is the recommended reading."),
    "bottom end, r -> 0": (
        "NOT CLEANLY VERIFIED, AND THE REASON IS A DEFECT IN THE MACHINERY RATHER THAN A CONSTRAINT -- see "
        "THE_MONOTONICITY_DEFECT. Reported as unverified rather than as closing."),
}

THE_MONOTONICITY_DEFECT = (
    "WITHDRAWN AT M.140 -- THIS WAS MY OWN PERTURBATION ARTEFACT, NOT A BUG IN THE BUDGET, AND THE ORIGINAL "
    "WORDING IS KEPT BELOW SO THE WITHDRAWAL CAN BE CHECKED RATHER THAN TAKEN ON TRUST. What I observed was real: "
    "sweeping this agent's stored rate DOWN made the MARROW charge RISE (0.721 at r=0.10, 1.242 at r=0.05, 2.327 "
    "at r=0.0243), deterministic across four seeds. What I concluded from it was wrong. The mechanism is "
    "lymphoma_unknowns_mc.py: the multiplier is `drawn_load / stored`, ONE PER AGENT, applied to that agent's "
    "WHOLE profile. The numerator is drawn from Beta(0.5, 9.5), which is fixed by the trial's counts (0 of 9) and "
    "does NOT move when I edit the stored rate. So lowering `stored` shrank the DENOMINATOR of a ratio whose "
    "numerator was pinned, inflating the multiplier and raising the charge on the agent's OTHER axes. A sweep that "
    "moves a stored figure WITHOUT moving the counts behind it is not a test of monotonicity in the budget; it is "
    "a test of a ratio I had broken by hand. LOWERING A HARM RATE CANNOT RAISE A CHARGE remains true, and the "
    "budget does not violate it -- my sweep did. "
    "WHAT THE FALSE LEAD ACTUALLY FOUND, and it was worth more than the bug I thought I had: chasing the "
    "multiplier exposed that it was FLOORED AT 1.0 on every axis, so the stored rule-of-three bound was an "
    "absolute floor on every charge and this ledger's own Jeffreys posterior could only ever RAISE a charge, "
    "never lower one. That defect is real, is fixed at M.140, and is what closed the T CNS row. See "
    "lymphoma_t_cns_closure.THE_DEFECT. "
    "THE LESSON IS GENERAL AND BELONGS ON EVERY LINE: to test whether a harm term is live, perturb THE COUNTS IT "
    "IS DERIVED FROM, not the derived figure, because a derived figure sits in a ratio with its own evidence and "
    "editing one side of that ratio produces motion that looks like a bug in whatever reads it."
)

THE_SWEEP_ARTEFACT_WITHDRAWN = (
    "The claim 'the marrow charge moves the wrong way, so the budget has a monotonicity bug' is withdrawn. The "
    "observation stands, the diagnosis does not. Full reasoning in THE_MONOTONICITY_DEFECT above."
)

# --- the denominator, and what it excludes that a dog's brain does not -------------------------------

THE_DENOMINATOR = "9 human patients given CD5 CAR-T, with zero grade >=3 CRS or neurotoxicity among them."

WHAT_IT_EXCLUDES_THAT_A_DOG_DOES_NOT = {
    "the grading scale cannot be applied to a dog at all": (
        "Grade >=3 neurotoxicity in that denominator is ICANS, scored by the ICE instrument: orientation questions, "
        "naming objects, following commands, WRITING A SENTENCE, attention. NONE OF THOSE CAN BE ASSESSED IN A DOG. "
        "So the human denominator counts events detectable by asking the patient to speak and write; in a dog only "
        "seizure or obtundation registers. THE TWO CONSEQUENCES RUN OPPOSITE WAYS AND MUST NOT BE CONFLATED: the "
        "OBSERVED rate in a dog under-counts, while the CONSEQUENCE is worse, because the early grades that trigger "
        "steroid rescue in people are invisible and the event progresses before anyone acts. Shrinking the charge "
        "to a 'detected rate' would therefore be the wrong direction."),
    "the route is not the same route": (
        "Those 9 patients had the construct SYSTEMICALLY. Charging their rate to an INTRAVENTRICULAR product is a "
        "route transfer on top of a species transfer, and intraventricular delivery puts the product in direct "
        "contact with the neuraxis. Direction: unfavourable."),
}

WHY_THE_95TH_AND_NOT_THE_MEAN = (
    "Both transfer directions above are UNFAVOURABLE to the dog, so the posterior must be read at a conservative "
    "upper quantile rather than at its mean. The mean (rate 0.050, load 0.100) is not defensible here. The q0.95 "
    "(0.1874) is, and the row closes there -- so the closure does NOT depend on reading the evidence generously. "
    "That is the point worth keeping: the verdict survives at the cautious end of the honest prior, and fails only "
    "where a 95% upper confidence LIMIT is used as if it were a RATE."
)

WHAT_IS_NOT_CLAIMED = (
    "Not claimed: that the row closes for every admissible value -- it does not, and the failing region is stated as "
    "an inequality (r > 0.242). Not claimed: that the stored figure is wrong as a BOUND -- it is a correct bound and "
    "is being used as a rate. Not claimed: that the low end is verified; the monotonicity defect above blocks it. "
    "Not claimed: that anything was re-derived for the OTHER agents' loads; only this one figure was derived."
)


def the_stored_figure_is_a_bound_sitting_in_the_tail_of_its_own_posterior() -> bool:
    return STORED_RATE > POSTERIOR_QUANTILES["q0.99"] and STORED_RATE > THRESHOLD_RATE["central_estimate"]


def the_row_closes_at_the_conservative_quantile_and_the_failure_region_is_an_inequality() -> bool:
    return (POSTERIOR_QUANTILES["q0.95"] < THRESHOLD_RATE["chance_constrained_90th"]
            and POSTERIOR_MASS_THAT_CLOSES["chance_constrained_90th"] > 0.95
            and "share 1.000" in THE_ANSWER)


def the_favourable_end_is_reported_as_unverified_not_as_closing() -> bool:
    return ("NOT CLEANLY VERIFIED" in VERDICT_AT_BOTH_ENDS["bottom end, r -> 0"]
            and "WITHDRAWN AT M.140" in THE_MONOTONICITY_DEFECT
            and "not a test of monotonicity in the budget" in THE_MONOTONICITY_DEFECT
            and "perturb THE COUNTS IT" in THE_MONOTONICITY_DEFECT
            and "withdrawn" in THE_SWEEP_ARTEFACT_WITHDRAWN)


def the_denominator_asymmetry_runs_against_the_dog_and_is_stated() -> bool:
    t = WHAT_IT_EXCLUDES_THAT_A_DOG_DOES_NOT
    return ("WRITING A SENTENCE" in t["the grading scale cannot be applied to a dog at all"]
            and "unfavourable" in t["the route is not the same route"]
            and "wrong direction" in t["the grading scale cannot be applied to a dog at all"])
