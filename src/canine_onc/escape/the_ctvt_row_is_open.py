"""Two of my own claims about CTVT are withdrawn, and the row is reported OPEN.

Report 362 closed CTVT on "evidence of absence", reasoning that a systematic review's statement that
extensive cohort studies ARE REQUIRED establishes that no such cohort exists. That reasoning does not
hold. "Required to confirm efficacy" states that the evidence base is INSUFFICIENT; it does not state
that no cohort study with a time-to-event endpoint was among the 42 eligible studies, and the review
does not enumerate its studies' endpoints. The inference from insufficiency to absence is mine, not
the review's, and it is withdrawn here.

Report 359's mechanism narrative is also corrected
---------------------------------------------------
Report 359 argued that CTVT lacks a progression window because the disease "regresses spontaneously
in immunocompetent dogs after a progressive phase". PMID 35240476 (do Prado Duzanski 2022) studied 22
dogs with NATURALLY ACQUIRED CTVT across the progression and regression phases and asks in its own
title whether complete spontaneous regression exists OUTSIDE the experimental setting. Its conclusion:
"no immunological evidence to support the theory of the immune-induced complete spontaneous
regression in CTVT". Greater MHC class I (18.6 +/- 5.8%) and class II (38.5 +/- 6.5%) expression was
seen in the regression phase, but flow cytometry found no significant effect of clinical phase on
cellular immune response.

So the progressive-static-regression pattern is an EXPERIMENTAL observation, documented after
deliberate transplantation (PMID 14535580), and its extension to natural disease is contested by the
only study that looked for the immunology behind it. Report 359 stated it as a property of the
disease. That overstated what the natural-history literature supports, and is corrected here.

What survives the correction: report 359's delivered-kill anchor of at least 0.16/day rests on
Ignatenko's twelve dogs reaching complete remission ON VINCRISTINE, which is a treatment effect and
not spontaneous regression. The anchor is untouched; only the narrative around it needed fixing.

The progressing population, named properly at last
---------------------------------------------------
Reports 359 and 362 framed the missing cohort as "vincristine-resistant dogs". PMID 14535580
(Mukaratirwa 2003) names the population the biology actually points to: transplantation immunity
follows regression in immunocompetent adults, while METASTASIS OCCURS IN PUPPIES AND IMMUNOSUPPRESSED
DOGS. That is a sharper specification than chemoresistance, and it follows from the mechanism rather
than from treatment failure: a host that cannot mount the MHC-restricted response is the host in whom
the tumour progresses.

A search for a cohort series in that population returns only the review itself. So the experiment is
now specified more precisely than before and still has no published cohort behind it that this work
could find.

The terminal position
---------------------
Twenty-one of twenty-two diseases carry a cohort median progression interval. CTVT does not. After
roughly twelve searches across seven reports -- vincristine trials, untreated controls, resistant
cohorts, immunosuppressed hosts, metastatic cases, experimental transplantation, a systematic review,
in vitro chemosensitivity, regional series, extragenital forms, recurrence timing, and the natural
versus experimental course -- no cohort median was found, and this work cannot establish that none
exists. THE ROW IS OPEN, and is reported open, which is what the escape methodology requires of a
route that is not closed.

Limitations
-----------
This module withdraws claims rather than adding evidence, which is its purpose. The 22-dog study
contesting spontaneous regression is itself one study, and its finding is the absence of an
immunological correlate rather than the absence of regression; it does not prove natural CTVT never
regresses, only that the immune mechanism usually invoked was not found. PMID 14535580 is a review
and its statement about puppies and immunosuppressed dogs is a synthesis of earlier work rather than a
cohort finding. Abstracts were read, not full texts. No closure verdict changes.
"""

from __future__ import annotations

__all__ = [
    "SPONTANEOUS_REGRESSION_IS_EXPERIMENTAL_NOT_NATURAL",
    "THE_ABSENCE_CLAIM_IS_WITHDRAWN",
    "THE_ACCESSIBLE_INSTRUMENTS_ARE_EXHAUSTED",
    "THE_ANGLES_ALREADY_SEARCHED",
    "THE_CTVT_ROW_IS_OPEN",
    "THE_PROGRESSING_POPULATION_NAMED_PROPERLY",
    "the_terminal_position_on_ctvt",
]

THE_ABSENCE_CLAIM_IS_WITHDRAWN: str = (
    "Report 362 closed CTVT on evidence of absence, reasoning that PMID 39805316's statement that "
    "extensive cohort studies ARE REQUIRED establishes that no such cohort exists. THAT REASONING "
    "DOES NOT HOLD and the claim is withdrawn. Required to confirm efficacy states that the evidence "
    "base is INSUFFICIENT; it does not state that no cohort study with a time-to-event endpoint was "
    "among the 42 eligible studies, and the review does not enumerate its studies' endpoints. The "
    "inference from insufficiency to absence was mine, not the review's."
)

SPONTANEOUS_REGRESSION_IS_EXPERIMENTAL_NOT_NATURAL: str = (
    "Report 359 argued CTVT lacks a progression window because it regresses spontaneously in "
    "immunocompetent dogs after a progressive phase. PMID 35240476 (do Prado Duzanski 2022) studied "
    "22 dogs with NATURALLY ACQUIRED CTVT across progression and regression and asks in its title "
    "whether complete spontaneous regression exists OUTSIDE the experimental setting, concluding "
    "there is no immunological evidence to support immune-induced complete spontaneous regression. "
    "Greater MHC class I (18.6 +/- 5.8%) and class II (38.5 +/- 6.5%) expression appeared in the "
    "regression phase, but flow cytometry found no significant effect of clinical phase on cellular "
    "immune response. So the progressive-static-regression pattern is an EXPERIMENTAL observation "
    "after deliberate transplantation (PMID 14535580) whose extension to natural disease is "
    "contested. Report 359 stated it as a property of the disease, which overstated the "
    "natural-history literature. WHAT SURVIVES: report 359's delivered-kill anchor of at least "
    "0.16/day rests on twelve dogs reaching complete remission ON VINCRISTINE, a treatment effect and "
    "not spontaneous regression, so the anchor is untouched and only its narrative needed fixing."
)

THE_PROGRESSING_POPULATION_NAMED_PROPERLY: str = (
    "Reports 359 and 362 framed the missing cohort as vincristine-resistant dogs. PMID 14535580 "
    "(Mukaratirwa 2003) names the population the biology points to: transplantation immunity follows "
    "regression in immunocompetent adults, while METASTASIS OCCURS IN PUPPIES AND IMMUNOSUPPRESSED "
    "DOGS. That is sharper than chemoresistance and follows from the mechanism rather than from "
    "treatment failure -- a host that cannot mount the MHC-restricted response is the host in whom "
    "the tumour progresses. A search for a cohort series in that population returns only the review "
    "itself, so the experiment is specified more precisely than before and still has no published "
    "cohort behind it that this work could find."
)

#: Every distinct angle tried across reports 356 to 363, so the next reader does not repeat them.
THE_ANGLES_ALREADY_SEARCHED: tuple[str, ...] = (
    "vincristine monotherapy trials and their response rates",
    "untreated control arms (PMID 2366223: 6 of 6 progressed)",
    "vincristine-resistant and second-line cohorts",
    "immunosuppressed hosts and puppies",
    "metastatic and extragenital presentations",
    "experimental transplantation and the progressive-static-regression pattern",
    "a systematic review and meta-analysis of 3633 studies (PMID 39805316)",
    "in vitro chemosensitivity across ten agents (PMID 36061122)",
    "regional series from Nigeria, Brazil and Ukraine",
    "the nasal form (PMID 32557494) and uterine-stump recurrence (PMID 38952767)",
    "time to recurrence after complete remission",
    "the natural versus experimental clinical course (PMID 35240476)",
    (
        "a WEB SEARCH rather than PubMed, whose two leads both FAILED VERIFICATION against the "
        "record and whose figures are recorded nowhere (report 364)"
    ),
    (
        "the FULL TEXT of the systematic review, whose table of 42 eligible studies would settle the "
        "question directly: PMID 39805316 has NO PMC identifier, so it is not open access and the "
        "table cannot be read from here"
    ),
    (
        "bioRxiv and medRxiv preprints, which this session can query only by DATE RANGE AND SUBJECT "
        "CATEGORY with no keyword, author or full-text search, so CTVT cannot be looked up in them "
        "at all"
    ),
)

#: Why the list above is now closed rather than merely long.
THE_ACCESSIBLE_INSTRUMENTS_ARE_EXHAUSTED: str = (
    "Fifteen angles across eight reports, using every retrieval instrument this session has. PubMed "
    "is searched out across twelve formulations. A web search produced two leads and both failed "
    "verification. The systematic review that already did the exhaustive search has no PMC "
    "identifier, so its table of 42 eligible studies -- the one document that would settle whether a "
    "cohort median exists in the 1950 to 2023 literature -- cannot be read from here. The preprint "
    "servers cannot be queried by keyword. SO THIS WORK CANNOT DECIDE THE QUESTION EITHER WAY, and "
    "says so rather than continuing to generate reports that add no evidence. What would decide it: "
    "reading PMID 39805316's study table, or running the cohort study it calls for. The row stays "
    "OPEN."
)

THE_CTVT_ROW_IS_OPEN: str = (
    "Twenty-one of twenty-two diseases carry a cohort median progression interval. CTVT does not. "
    "After roughly twelve distinct searches across seven reports no cohort median was found, and this "
    "work CANNOT ESTABLISH THAT NONE EXISTS. The row is OPEN and is reported open, which is what the "
    "escape methodology requires of a route that is not closed. The experiment that would close it: a "
    "cohort of puppies or immunosuppressed dogs with CTVT followed to progression, with time-to-event "
    "rather than fixed-horizon response as the endpoint."
)


def the_terminal_position_on_ctvt() -> dict:
    """State the position plainly, with both withdrawn claims recorded."""
    return {
        "diseases_with_a_cohort_median": 21,
        "total": 22,
        "open_rows": ("ctvt",),
        "withdrawn_here": (
            "report 362's evidence-of-absence closure",
            "report 359's claim that natural CTVT regresses spontaneously",
        ),
        "surviving_from_report_359": "the delivered-kill anchor of at least 0.16/day, a treatment effect",
        "angles_searched": len(THE_ANGLES_ALREADY_SEARCHED),
        "instruments_exhausted": True,
        "the_experiment": (
            "a cohort of puppies or immunosuppressed dogs with CTVT followed to progression, with "
            "time-to-event rather than fixed-horizon response as the endpoint"
        ),
        "the_finding": (
            "21 of 22 carry a cohort median progression interval; CTVT's row is OPEN and reported "
            "open. Two of this package's own claims are withdrawn: report 362's inference from a "
            "review's call for cohort studies to the absence of any, and report 359's statement that "
            "natural CTVT regresses spontaneously, which PMID 35240476 contests in 22 naturally "
            "infected dogs. The progressing population is named properly for the first time -- "
            "puppies and immunosuppressed dogs, per PMID 14535580 -- and has no published cohort."
        ),
    }
