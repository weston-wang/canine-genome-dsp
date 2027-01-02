"""M.195. I WITHDRAW M.193'S GAP CLAIM AND M.194'S DISCOVERY FRAMING. BOTH WERE SETTLED WORK RE-DERIVED.

Then the one thing that is genuinely new, which is an inequality.
NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: THE WITHDRAWAL. This is CLAUDE.md failure 1 and failure 10, committed in the session that cites them.
WHAT_I_GOT_WRONG = {
    "what_M193_claimed": "That the vaccine class was a rule-9 candidate-universe gap on this line, invisible "
                         "for a structural reason, of the same kind as M.182's metabolic axis. I RELAYED THAT "
                         "TO THE HISTIOCYTE AND SPLEEN THREADS AS A FINDING.",
    "WHAT_THE_RECORD_ACTUALLY_HOLDS": {
        "M.129": "lymphoma_vaccines.py opens 'ARE VACCINES WEIGHED PROPERLY ON THIS LINE? Wes asked "
                 "(2027-01-01)' -- the same question, already put and already answered, with the "
                 "division_gated=True bar identified and removed.",
        "M.131": "lymphoma_vaccine_brain_access.py DERIVED the vaccines' brain access BY THE SAME RULE-14 PROXY "
                 "MOVE I PRESENTED AS NEW AT M.194, and did it better: it names the category error (access 0 "
                 "'charges a vaccine with a small molecule's pharmacokinetics'), uses a PAIRED CSF:blood "
                 "lymphocyte measurement in non-Hodgkin lymphoma patients selected for NO leptomeningeal "
                 "involvement (PMID 34150651), states the direction as a FLOOR pointing upward, and names the "
                 "ceiling with a primary-CNS-lymphoma CAR-T trafficking paper (PMID 35167655).",
        "core/lymphoma_universe.py": "Exists BECAUSE of this: its docstring says the first closing-combination "
                                     "was reported while the catalogue had no vaccine, quoting Wes. Both "
                                     "vaccines are catalogue agents with division_gated=False.",
        "the_sharper_refusal_already_stored": (
            "VACCINE_DTERT_PFS_K = 0.0, commented 'PFS 11.4 vs 11.3 weeks (PMID 23902422)'. THE LINE ALREADY "
            "HELD A STRONGER REFUTATION OF TEL-EVAX THAN THE ONE I REPORTED: the progression-free survival was "
            "FLAT. My '94% died of relapse over 277 weeks' is a weaker restatement of a figure already in the "
            "catalogue as a calibration."),
    },
    "WHY_IT_HAPPENED_AND_IT_IS_NOT_THE_SEARCH": (
        "I searched PubMed before I searched the branch. Rule 1 says the record is searched FIRST, and the "
        "record here is not obscure: three modules carry 'vaccine' in their filename. The trigger was the "
        "coordinator relaying Wes's vaccine question, and I treated a relayed question as evidence that the "
        "question was open instead of checking whether it had been answered. A QUESTION BEING ASKED AGAIN IS "
        "NOT EVIDENCE THAT IT IS UNANSWERED."),
    "WHAT_SURVIVES_AND_IT_IS_LESS_THAN_IT_LOOKED": [
        "M.192 stands entirely -- the CAR-T dose sweep and the conservative-quantile framing correction are "
        "computed, and nothing in the record holds them.",
        "The MARCONATO BODY, newly retrieved, which the line did not hold: 12 vaccine / 7 placebo at 2:1; "
        "vaccination is EIGHT doses at weeks 4,5,6,7,12,16,20,24, so it HAS A DEFINED END; molecular remission "
        "was defined at T1, two weeks after the protocol ended, as a lymph node negative for the clonal IgH "
        "rearrangement; of the six, THREE NEVER RELAPSED (two alive in CR, one died of unrelated causes) and "
        "one relapsed at 423 days WITH A T-CELL PHENOTYPE, i.e. not the same clone.",
        "THE CONTROL ARM IS COMPROMISED ON THE AUTHORS' OWN ACCOUNT, which cuts AGAINST the vaccine and is the "
        "half that matters: they call its 41-day TTP 'dramatically inferior to the published studies', note "
        "FOUR OF THE SEVEN placebo dogs had marrow infiltration above 3% (a negative prognostic factor), and "
        "say the protocol's 'long intervals and low dose intensity were likely harmful for chemotherapy-only "
        "dogs'. So the 304-vs-41 contrast is inflated by a weak comparator, not by a strong vaccine.",
        "AND THE DURABILITY IS NOT DOCUMENTED: no repeat IgH PCR after T1 is reported, so the molecular "
        "remission's persistence is inferred from clinical outcome alone.",
    ],
}

#: THE ONE GENUINELY NEW RESULT, AND IT IS THE SHAPE THE PROOF STANDARD ASKS FOR.
THE_ROW_REDUCES_TO_ONE_INEQUALITY_IN_ONE_MEASURED_QUANTITY = {
    "computed_from_the_store": (
        "Requirement bisected to 1e-5 on the stored B CNS programme with the closer added and APAVAC at dose "
        "1.0, sweeping VACCINE_BRAIN_ACCESS and reloading the catalogue at each point so the figure is read by "
        "the function that computes the verdict."),
    "THE_INEQUALITY": "THE ROW CLOSES IFF VACCINE BRAIN ACCESS >= 0.0625.",
    "requirement_at_that_access": 0.11899,
    "floor": 0.11900,
    "where_the_measured_range_sits": {
        "M.131 patrol floor (0.000926, the stored value)": "68x short, requirement 0.14617",
        "recruited median, SAME cohort (22x patrol = 0.020372)": "3.1x short, requirement 0.13759",
        "highest count observed, SAME cohort (35/uL = 0.032410)": "1.9x SHORT",
        "parity ceiling (1.0), NAMED BY M.131 AS UNMEASURED": "closes",
    },
    "THE_BUDGET_IS_NOT_THE_PROBLEM": (
        "two_phase_budget returns ok=True at EVERY access for APAVAC alone, so this is purely a kill question. "
        "Tel-eVax added on top returns ok=False, so the dTERT agent is refused on budget as well as on its flat "
        "PFS -- APAVAC is the member that fits."),
    "THE_HONEST_STATEMENT": (
        "OPEN. The whole MEASURED range of this quantity -- patrol floor to the highest count observed in the "
        "same paired cohort -- lies BELOW the threshold, so the row does not close for any measured value. But "
        "the gap at the top of that range is 1.9x, which is the closest this row has come, and the ceiling is "
        "genuinely unmeasured rather than absent: M.131 records that nobody has measured this ratio with an "
        "infused or expanded effector product, and that the CAR-T trafficking paper establishes the route is "
        "open in primary CNS lymphoma WITHOUT REPORTING A RATIO. A 1.9x gap against an unmeasured ceiling is "
        "not a closure and may not be reported as one."),
    "WHY_THIS_IS_NOT_A_RE_DERIVATION_TOO": (
        "M.131 derived the access and said the verdict should be reported at both ends of a sweep. IT DID NOT "
        "RUN THE SWEEP AGAINST THE CLEARING OBJECTIVE, so the threshold was never computed and the distance to "
        "it was never known. That is the M.148/M.161 shape a third time: the capability in one module, the "
        "quantity it governs computed in another, no call between them. The number 0.0625 is new; the access "
        "figure and its proxy are not, and are M.131's."),
}


def the_withdrawal_stands_and_the_inequality_is_not_read_as_a_closure() -> bool:
    """Guard: the gap claim must stay withdrawn with the record's own sections named, and the 1.9x gap must
    never be recorded as a closure. A later pass reaching for 'the vaccine nearly closes it' is what this
    forbids -- every measured value of the quantity leaves the row open."""
    w = WHAT_I_GOT_WRONG
    if "M.129" not in w["WHAT_THE_RECORD_ACTUALLY_HOLDS"] or "M.131" not in w["WHAT_THE_RECORD_ACTUALLY_HOLDS"]:
        return False
    if "NOT EVIDENCE THAT IT IS UNANSWERED" not in w["WHY_IT_HAPPENED_AND_IT_IS_NOT_THE_SEARCH"]:
        return False
    if len(w["WHAT_SURVIVES_AND_IT_IS_LESS_THAN_IT_LOOKED"]) < 4:
        return False
    t = THE_ROW_REDUCES_TO_ONE_INEQUALITY_IN_ONE_MEASURED_QUANTITY
    if t["requirement_at_that_access"] > t["floor"]:
        return False                      # the threshold must sit at or under the floor, or it is not one
    h = t["THE_HONEST_STATEMENT"]
    if not h.startswith("OPEN"):
        return False
    return "not a closure" in h and "below the threshold" in h.lower()
