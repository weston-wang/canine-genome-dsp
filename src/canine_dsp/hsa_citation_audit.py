"""Two sweeps prompted by a defect class found on another line (2026-12-31).

The defect, as it was described: a citation can point at a completely unrelated subject -- one
PubMed ID resolved to a molecular-dynamics study of graphene sheets on carbon nanotubes -- while
the NUMBER it carries is correct and traceable to a real paper, so nothing looks wrong. Reference
passes check that a source EXISTS and is ON TOPIC, never that it is about the same thing as the
claim. The second half: a figure labelled a BOUND was about nine times the quantity it was being
used for, which is how it passed as a value.

Both sweeps were run on this line. Neither moves any verdict. Both found something.

WHAT WAS DONE
-------------
Every PMID cited anywhere in src/canine_dsp/ and in the two SPLEEN_* documents was collected:
207 unique ids. 182 were re-resolved through PubMed on this pass and their titles read against
the claim each one carries; the other 25 were re-fetched at source in the 2026-12-30 reference
check or the 2026-12-31 import pass, where their content, not just their title, was read.

RESULT OF THE SUBJECT SWEEP: no pointer on this line resolves to an unrelated subject. There is
no graphene case here. Every id resolves to a paper about the tumour, the species, the agent, the
organ or the mechanism it is cited for.

That is the cheap half, and it is the half the other line's defect would have been caught by. The
expensive half is below, and it is where this line does have a defect: a citation can be on
topic, about the right class, carrying the right number, and still not be about the subject of
the claim it is attached to.
"""

from __future__ import annotations

# =============================================================================================
# FINDING 1. The one subject-of-claim mismatch, which a title check cannot see.
# =============================================================================================

THE_SCHEDULE_LEVER_CITES_A_CLASS_THIS_MODULE_EXCLUDED = {
    "where": "hsa_conditions.LEVERS_ON_THE_MARROW_BUDGET[0], the intermittent 14-on/7-off "
             "schedule; the same two ids also appear in hsa_routes.py:399 and "
             "hsa_inhibitors.py:84-87.",
    "the_citations_are_correct_and_on_topic": (
        "Amorim 2016, PMID 27063978, 10.1016/S2352-3026(16)00021-1 -- OTX015 in 45 patients "
        "with lymphoma or myeloma; the recommended phase-I dose was reachable only on a "
        "14-on/7-off schedule, dose-limiting at 2 of 4 continuous and 5 of 6 at 40 mg twice "
        "daily. Ameratunga 2020, PMID 32989226, 10.1038/s41416-020-01077-z -- ODM-207 in 35 "
        "patients; platelets fell in proportion to exposure and recovered rapidly on "
        "discontinuation. Both titles, cohorts and numbers are exactly as this line states "
        "them. Nothing is misquoted."),
    "the_mismatch": (
        "both papers are about BET BROMODOMAIN inhibitors, which are chromatin READERS. The "
        "agent the lever is applied to is the closing agent, which this line's own record names "
        "as a histone DEMETHYLASE inhibitor (KDM2B/KDM6, GSK-J4, Ueda 2021, PMID 34023294). "
        "The two are both 'epigenetic' -- which is the word the optimiser uses for the axis, "
        "EPI_RATE_AT_FULL_DOSE and epigenetic_axis -- but 'epigenetic' is a category, not a "
        "pharmacological class. A reader inhibitor and a demethylase inhibitor do not share a "
        "marrow mechanism by belonging to it."),
    "which_sentence_is_the_claim": (
        "'the thrombocytopenia of this class is a mechanism-based block on megakaryocyte "
        "differentiation, not cumulative marrow injury, so the recovery between courses is a "
        "real biological reset and not an accounting one.' That sentence is what makes the "
        "lever a lever rather than an accounting trick, and it is a statement about BET "
        "inhibitors being used about the closing agent."),
    "what_the_search_found": (
        "no in-vivo haematological toxicity record exists for the demethylase class to put in "
        "its place: PubMed returns nothing for KDM6 inhibitor marrow suppression in mice, and "
        "the single GSK-J4 toxicity hit is not haematological. And the one retrievable paper on "
        "BET inhibitors and megakaryocytes points the OTHER WAY -- the BET inhibitor CPI203 "
        "EXPANDS cord-blood megakaryocytes and long-term repopulating stem cells ex vivo (Hua "
        "2020, Blood 136(21):2410-2415, PMID 32599615, 10.1182/blood.2020005357). So even "
        "within BET the differentiation-block mechanism is not a settled class property."),
    "correct_grade": "the SCHEDULE is exists-today and measured (OTX015 reached its recommended "
                     "dose only intermittently: that is a fact about dosing this axis and it "
                     "stands). The BIOLOGICAL RESET is a CROSS-CLASS TRANSFER with no written "
                     "comparison, which rule 15 forbids using until the comparison exists. "
                     "Direction, written now: unknown. Not a floor, not a ceiling.",
    "effect_on_the_verdict": "NONE, and that is why this is a reporting correction and not a "
                             "re-grade. The lever was already priced and already nearly "
                             "worthless: it buys the allowed dose fraction 0.436 -> 0.476, "
                             "about 9%, and moves closure 0.9636 -> 0.9527 if the kill is "
                             "strictly dose x time or -> 0.9675 if the mark persists (figures "
                             "restated after the closing agent's kill prior was re-centred "
                             "onto its own bound later the same day; they were 0.9929 -> "
                             "0.9877 / 0.9952 before). Both "
                             "sides of that sweep remain correct because both were computed "
                             "from the model, not from the transferred mechanism.",
    "what_changes_in_the_text": "the lever keeps its schedule evidence and loses its mechanism "
                                "claim. It is taken on the grounds hsa_conditions already gives "
                                "it -- 'it is free' -- and not on the grounds that the marrow "
                                "resets between courses.",
    "why_no_reference_pass_caught_it": "every pass asked whether the source exists, is on topic "
                                       "and says what is quoted. All three are yes. The "
                                       "question none of them asked is whether the source is "
                                       "about the same AGENT as the claim. A class-level word "
                                       "that spans two mechanisms -- 'epigenetic' here, and in "
                                       "general any axis named after a field rather than a "
                                       "target -- is where that question has to be asked.",
}

# =============================================================================================
# FINDING 2. Every figure labelled a bound, against the quantity it actually bounds.
# =============================================================================================
#
# The ratio only matters with a DIRECTION. A toxicity upper bound used AS a load over-charges
# the programme, so a loose bound there is conservative and harmless. An efficacy ceiling used
# AS a kill flatters the programme. The audit below records, for each live bound, what it
# bounds and which way a loose bound would push the verdict.

BOUND_AUDIT = (
    {"bound": "treatment mortality, 0.0933",
     "where": "hsa_optimize.mortality()",
     "what_it_bounds": "the line's own MORTALITY_CAP of 0.05 (hsa_delivery.py:28)",
     "ratio": 1.87,
     "direction": "AGAINST the programme",
     "status": "THE DEFECT. See MORTALITY_BOUND_IS_NEVER_PUT_AGAINST_ITS_CAP below."},
    {"bound": "macrophage activator inflammation load, 20 of 204 dog-equivalents",
     "where": "hsa_horizon.LOADS",
     "what_it_bounds": "that agent's whole inflammation load, 0.192 after re-filing, against a "
                       "0.33 budget",
     "ratio": 0.58,
     "direction": "AGAINST the programme (83% of those people were on chemotherapy too, so the "
                  "bound over-charges)",
     "status": "SOUND. A loose bound here only makes the gate harder to pass."},
    {"bound": "oncolytic virus, median 12% and 95% upper 38% moved into the long-term tail",
     "where": "hsa_horizon.oncolytic_virus_bound()",
     "what_it_bounds": "the corner's requirement of 90%",
     "ratio": 0.42,
     "direction": "FOR the agent, and it still fails",
     "status": "SOUND, and the right use of a bound: the agent is given its most generous "
               "reading and is excluded anyway, so no tightening can change the exclusion."},
    {"bound": "chemoembolization fatal rate, 0.103 per session, recorded as a CEILING",
     "where": "hsa_delivery.py:159, hsa_conditions.py:496",
     "what_it_bounds": "the per-session mortality of the delivery route; both deaths followed "
                       "embolizing a large non-resectable liver tumour, not an adjuvant bed",
     "ratio": 2.06,
     "direction": "AGAINST the route",
     "status": "SOUND AND ALREADY QUALIFIED. The route is excluded on geometry and exposure as "
               "well, so the ceiling is not carrying the exclusion alone."},
    {"bound": "cytarabine spinal-fluid ratio 0.62, recorded as a CEILING",
     "where": "hsa_platform_imports.CYTARABINE_CNS_ACCESS",
     "what_it_bounds": "access into the brain compartment for route 8's open leg",
     "ratio": None,
     "direction": "FOR access",
     "status": "SOUND BECAUSE IT IS INERT. It is imported as an access CALIBRATION and never as "
               "a kill -- no cytarabine kill exists in this tumour in any species -- so no "
               "closure rests on it. Under rule 11 an inert figure is not a gap; it is also not "
               "a risk."},
    {"bound": "romiplostim's canine platelet effect, recorded as a CEILING",
     "where": "hsa_conditions.LEVERS_ON_THE_MARROW_BUDGET[1]",
     "what_it_bounds": "what marrow protection could buy",
     "ratio": None,
     "direction": "FOR protection, and protection still scores low",
     "status": "SOUND. Same shape as the oncolytic virus: most generous reading, still not "
               "decisive."},
    {"bound": "marrow protection delivers at most about 0.37 of the budget",
     "where": "hsa_marrow_axis.reprice_marrow_protection()",
     "what_it_bounds": "the margin that protection could add, against the 1.11 the programme "
                       "already has",
     "ratio": None,
     "direction": "FOR protection",
     "status": "SOUND. Generous reading, and the conclusion is that protection is not needed."},
    {"bound": "activator persistence at most 12 weeks",
     "where": "hsa_horizon.py:305",
     "what_it_bounds": "how long the activator's effect is charged for after dosing",
     "ratio": None,
     "direction": "AGAINST the programme",
     "status": "SOUND. The shorter reading is the one that is charged; the sweep reports both."},
    {"bound": "sensitive-clone kill ceiling, swept x0.5 to x2",
     "where": "hsa_input_ledger",
     "what_it_bounds": "nothing: it is listed in RESULT_IGNORES",
     "ratio": None,
     "direction": "none",
     "status": "INERT BY DECLARATION. Named here so it is not re-raised as an unsourced input."},
    {"bound": "lomustine marrow count, 'no count found; swept 0 to 0.5'",
     "where": "hsa_horizon.LOADS",
     "what_it_bounds": "that drug's marrow load",
     "ratio": None,
     "direction": "AGAINST the programme",
     "status": "SOUND IN DIRECTION BUT WRONG IN METHOD, and already known: a flat sweep over an "
               "unmeasured rate is generous, not neutral. The drug is out of the routine block "
               "(brain disease only), so the flat sweep is not load-bearing. If it is ever "
               "brought back it must be derived from the class at MTD like the others."},
)

MORTALITY_BOUND_IS_NEVER_PUT_AGAINST_ITS_CAP = {
    "the_two_numbers": "hsa_optimize.mortality() returns an upper bound on treatment death of "
                       "0.0933 for the programme as given. hsa_delivery.py:28 sets "
                       "MORTALITY_CAP = 0.05, on the stated reasoning that 'a treatment-caused "
                       "DEATH is not a grade >=3 event, so it gets its own ledger'. The bound "
                       "is 1.87 times the cap.",
    "nothing_compares_them": "MORTALITY_CAP is imported by one function, "
                             "hsa_delivery.chemoembolization_budget(), and is applied only to "
                             "the delivery route's per-session rate. mortality() is called by "
                             "exactly one caller in the whole tree, tests/test_hsa_optimize.py, "
                             "which asserts the dictionary's shape. No code path on this line "
                             "puts the programme's own mortality bound against the cap this "
                             "line set for it.",
    "why_it_reads_as_harmless": "the function's own 'reading' field says every component "
                                "recorded ZERO deaths, which is true and is the first thing an "
                                "eye lands on. 'No deaths were observed in 23 dogs and 16 dogs' "
                                "and 'the bound exceeds our cap by 87%' are the same sentence, "
                                "and only the first one is written down.",
    "what_the_bound_actually_is": "1/(23+2) + 1/(16+2) combined as independent hazards. It is a "
                                  "statement about COHORT SIZE, not about harm: with 23 and 16 "
                                  "dogs behind it the bound cannot fall below about 9% whatever "
                                  "the agents do. So the cap cannot be met by any programme "
                                  "built from canine trials of this size, which is the real "
                                  "finding and is a property of veterinary trial sizes rather "
                                  "than of this programme.",
    "and_it_excludes_the_two_agents_that_carry_the_corner": "the epigenetic inhibitor and the "
                                                            "radioligand have no canine "
                                                            "exposure, so they are recorded as "
                                                            "unknown and left out of the 0.0933 "
                                                            "entirely. The bound is therefore a "
                                                            "bound on PART of the programme "
                                                            "being compared, when it is "
                                                            "compared at all, with a cap meant "
                                                            "for the whole of it.",
    "is_this_an_open_gap": "NO, under rule 11, and the distinction matters. The number exists, "
                           "has a derivation, and is correctly labelled. What is missing is a "
                           "comparison, which is a code path, not a measurement. Saying 'canine "
                           "mortality is unmeasured for two agents' would be grading against "
                           "demonstration; saying 'mortality() has no caller that gates "
                           "anything' is a statement about this repository.",
    "the_right_repair": "make the cap a function of the ledger rather than a constant in "
                        "another module, and report the bound WITH its cap and with the "
                        "cohort-size reading attached, so that 9.3% is never read as an "
                        "estimate of risk. Deliberately NOT done silently in this commit: "
                        "turning mortality into a gate would change which programmes pass, and "
                        "that is a verdict change, which belongs in its own pass with the "
                        "arithmetic shown.",
}

# =============================================================================================

WHAT_THIS_SWEEP_DOES_NOT_COVER = (
    "the 25 ids re-fetched in earlier passes were checked at source then and only by title now. "
    "Their content was read in the 2026-12-30 reference check and the 2026-12-31 import pass, "
    "which is a stronger check than this one, so they are not re-opened here.",
    "a correct id attached to a correct claim whose NUMBER was transcribed wrongly is a "
    "different defect and is what the 2026-12-30 reference check covered: 121 of 131 supported, "
    "5 differing and corrected, 3 misattributed.",
    "the subject sweep reads titles and abstracts. A paper whose title matches the claim but "
    "whose cohort does not -- a figure from the wrong arm, or from the wrong species inside the "
    "same paper -- is caught only by reading the paper, which the reference pass did.",
)

LANGUAGES_SEARCHED_THIS_PASS = (
    "English only, and deliberately: both sweeps are internal audits of ids already in this "
    "record, not a search for new evidence. The one outward search -- for a haematological "
    "toxicity record for the demethylase class, to replace the transferred mechanism -- was run "
    "in English and returned nothing; it is recorded as searched-and-empty, and a "
    "Japanese/Chinese pass on that specific question is the next thing to try, since the "
    "closing agent itself came from a Hokkaido group publishing in a Chinese journal."
)


def findings() -> dict:
    """The two sweeps, with what each one changes."""
    defects = [b for b in BOUND_AUDIT if b["status"].startswith("THE DEFECT")]
    return {
        "pmids_on_this_line": 207,
        "resolved_and_subject_checked_this_pass": 182,
        "checked_at_source_in_an_earlier_pass": 25,
        "pointers_resolving_to_an_unrelated_subject": 0,
        "subject_of_claim_mismatches": 1,
        "the_mismatch": "the intermittent-schedule lever's mechanism, transferred from BET "
                        "bromodomain inhibitors to a histone demethylase inhibitor",
        "bounds_audited": len(BOUND_AUDIT),
        "bounds_used_in_the_favourable_direction_and_load_bearing": 0,
        "bound_defects": [b["bound"] for b in defects],
        "verdict_changes": "none. One mechanism claim is withdrawn from a lever already priced "
                           "at about 9% of allowed dose, and one comparison is named as absent "
                           "without being wired in.",
    }


# =================================================================================================
# THE UNCITED-FIGURE SWEEP (2026-12-31). Run after another line found a measured potency it had been
# carrying for which PubMed returns nothing at all. This line's own field census had already noted
# that the FREE-PROSE fields have never been audited against anything, so this is the same hole from
# the other direction: not "does the PMID resolve" but "does this figure have a PMID at all".
# =================================================================================================

UNCITED_FIGURE_SWEEP = {
    "method": "every string literal over 60 characters in all 41 hsa_* modules, filtered to those "
              "carrying a quantity attached to measurement vocabulary (n of N dogs or patients, "
              "median survival, IC50, Cmax, a trial), then filtered again to those with no PMID, "
              "DOI or PMC within 45 lines. 420 prose strings carry a quantity; 196 survived the "
              "measurement filter with no citation nearby. Each of those was read.",
    "result": "NO FIGURE ON THIS LINE IS CARRIED AS A MEASUREMENT WITH NO CITATION ANYWHERE. The "
              "196 are almost all model OUTPUTS -- margins, grid values, swept shares -- which "
              "legitimately have no citation because they are computed, plus prose using the words "
              "'measured' or 'trial' without quoting a figure. Two candidates looked real and both "
              "resolved: the liquid-biopsy sensitivity (0.854, 95% CI 0.784-0.909, 1,100 dogs "
              "analysed) is cited at its primary source in hsa_open_route_closure.CANDID_SCREENING "
              "(PMID 35471999), and the rupture-presentation share is cited in "
              "hsa_open_item_closures (PMID 40334697).",
    "the_one_real_defect_and_it_is_an_attribution": "hsa_condition_closure line 113 attached the "
        "name 'Ruffoni 2025' to PMID 36322487, which is Schick & Grimes 2022. The number beside it "
        "(1,150 dogs) is that paper's and is correct; the NAME is not. Ruffoni 2025 is a different "
        "and real paper (PMID 40334697, 345 dogs, 56.2%) cited correctly elsewhere in the same "
        "package, so the two had been merged into one source in this module alone.",
    "and_this_is_the_generalisable_part": "docs/SPLEEN_STATUS.md ALREADY RECORDED THIS EXACT "
        "CORRECTION on 2026-10-31 -- 'PMID 36322487 is Schick 2022 (was Ruffoni 2025). Numbers "
        "unchanged.' -- and it was applied to the prose and never to the code. A correction written "
        "in a status document is not a correction applied. Same shape as the lesson that writing a "
        "guard is not running a guard: the record can be right while the artefact it describes is "
        "wrong, and an audit that reads the record will pass.",
    "the_two_cohorts_disagree_and_the_conservative_one_is_kept": "the 1,150-dog review implies "
        "63.7% of ruptured splenic masses are this tumour (73.0% malignant x 87.3% of malignancies) "
        "against the 345-dog prospective cohort's 56.2%. Both are used as CEILINGS on the "
        "post-remission rupture hazard, so the LOWER is the tighter bound; 0.562 is kept, which is "
        "the conservative choice, and the disagreement is now written down rather than hidden by "
        "the two having been one source.",
    "load_bearing": "no. The condition it serves (C7) closes on the BREAKING POINT -- the hazard at "
        "which ten-year durability fails, 26-73% against a swept plausible range of 2-10% -- not on "
        "this ceiling. Correcting the attribution moves no number.",
}


# =============================================================================================
# WHY THE SUBJECT SWEEP PASSED A WRONG POINTER (2026-12-31). Passed on from another line and
# confirmed here: the CNS figure "51 of 177" was carried under PMID 33302811 in one record.
# =============================================================================================

THE_SUBJECT_SWEEP_COULD_NOT_SEE_THIS = {
    "what_was_wrong": "hsa_site_enumeration's CNS row stated two claims -- that this tumour is the "
                      "largest single source of secondary brain tumours in dogs at 51 of 177, and "
                      "that the deposits are invariably multifocal -- under one pointer, PMID "
                      "33302811. The multifocality is that paper's (Marr 2021, a REVIEW of "
                      "proliferative vascular disorders of the animal CNS, which says 'highly "
                      "malignant and invariably multifocal metastatic hemangiosarcoma'). The count "
                      "is not: it is Snyder 2008, PMID 18289306, 177 dogs at post-mortem, 51 (29%) "
                      "this tumour, ahead of pituitary tumours at 25%.",
    "what_was_NOT_wrong": "the figure itself, and the line's primary records. hsa_escape_audit, "
                          "docs/SPLEEN_STATUS.md and docs/SPLEEN_DURABLE_RESPONSE.md all cite "
                          "Snyder 2008 with the journal, volume and pages. Nothing downstream read "
                          "the wrong pointer, and no number moves.",
    "why_the_sweep_passed_it": (
        "two reasons, and both are properties of the sweep rather than of the record. "
        "(1) THE SWEEP ASKED A SUBJECT QUESTION. It resolved each PMID and asked whether the paper "
        "is on topic. Marr 2021 is squarely on topic -- canine CNS hemangiosarcoma -- so a subject "
        "check cannot fail here. This is the SUBJECT-OF-CLAIM mismatch already recorded on this "
        "line for the BET-versus-demethylase case, not the wrong-subject kind found elsewhere. The "
        "sweep's own conclusion said so: zero pointers resolve to an unrelated subject, which "
        "remains true. "
        "(2) THE RECORD DID NOT EXIST WHEN THE SWEEP RAN. hsa_site_enumeration was written later "
        "the same night, in a later commit. A sweep is a pass over the record as it stood; it "
        "cannot cover a record written after it, and nothing re-ran it."
    ),
    "the_structural_cause": "a field holding TWO claims and ONE pointer. Where a field states a "
                            "count and a mechanism together, the pointer attaches to whichever "
                            "claim the reader happens to check. Split the claims or carry both "
                            "pointers; this is the same bundling fault as a ledger row holding two "
                            "organs under one mark.",
    "the_fix_is_a_test_not_another_sweep": "FIGURE_TO_ITS_SOURCE below pins each figure that "
                                           "travels between records to the PMID that reports it, "
                                           "and a test fails if any module states the figure "
                                           "without that PMID nearby. Unlike a sweep it covers "
                                           "records written after it.",
    "also_worth_saying": "Marr 2021 is a REVIEW, so even the multifocality claim rests on a "
                         "secondary source stating it as the authors' characterisation. It is "
                         "load-bearing for route 9's geometry argument (no focal measure applies), "
                         "so it is labelled as a review rather than as a series.",
}

# A CLAIM that travels between records: the figure, a word from the claim's own sentence that
# must appear near it, and the PMID of the paper that reports it.
#
# Keying on the digits alone is useless, and the first version of this registry did exactly that:
# "8.7%" and "18.2" mean different things in different modules, so a digits-only test either fires
# on unrelated numbers or is loosened until it fires on nothing. The claim's own words are what
# make a figure identifiable. (Build note from the histiocyte line, 2026-12-31.)
FIGURE_TO_ITS_SOURCE = {
    "51 of 177": {"pmid": "18289306", "claim": "secondary brain"},
    "51/177": {"pmid": "18289306", "claim": "secondary brain"},
    "8.7%": {"pmid": "21852509", "claim": "atrial"},
    "18.2 +/- 16.1": {"pmid": "41209004", "claim": "cytotoxicity"},
    "0.0066": {"pmid": None, "claim": "skeletal"},
}

# A pointer that was found to be attached to the wrong claim. It may appear only where it is named
# as wrong, or where it carries the claim it really does support.
RETRACTED_POINTERS = {
    "33302811": {
        "supports": "invariably multifocal",
        "does_not_support": "51 of 177",
        "why": "Marr 2021 is a review of proliferative vascular disorders of the animal CNS and "
               "reports no series of 177 dogs. The count is Snyder 2008, PMID 18289306.",
    },
}

# Corrections made on this line, and the wording each one retires. The point of this table is that
# a fix lands where the defect was FOUND, not where the figure TRAVELLED: every one of the entries
# below was corrected in one module and left live in at least one other, until the propagation
# check of 2026-12-31 went looking. Add a row whenever a figure or a claim is corrected.
CORRECTIONS_AND_WHAT_THEY_RETIRE = {
    "the kill prior was re-centred off its own bound": {
        "retired": "EPI_KILL_AT_FULL_DOSE = 1.75",
        "found_live_in": ("hsa_buildable (the corner table's docstring)",
                          "hsa_delivery (its reuse of 0.962)"),
        "replacement": "1.25, prior U(0.0, 2.5); the stored corner table was never re-run and is "
                       "now labelled as being at the old prior",
    },
    "the route matrix went to 16 routes at 12 sites with a third mark": {
        "retired": "15 routes at 6 sites, two partially closed",
        "found_live_in": ("hsa_deterministic_closure.VERDICT (the module that was changed)",
                          "hsa_routes.CENTRAL_ESTIMATE_MATRIX (the one rule 11 sends people to)",
                          "hsa_coverage_verification.VERDICT", "hsa_condition_closure"),
        "replacement": "all four now read the ledger or say they are superseded; the two counts "
                       "are computed rather than stored",
    },
    "harms re-filed to the organ injured": {
        "retired": "the checkpoint antibody charged to an axis named 'immune'",
        "found_live_in": ("hsa_horizon.HARM", "hsa_optimize's budget dict"),
        "replacement": "marked in place, with the re-filing applied through the reduced marrow "
                       "room; the keys are not renamed because that would move stored solutions",
    },
    "the megakaryocyte mechanism was withdrawn as a cross-class transfer": {
        "retired": "the demethylase inhibitor's thrombocytopenia is a mechanism-based block on "
                   "megakaryocyte differentiation",
        "found_live_in": ("hsa_marrow_axis",),
        "replacement": "the conclusion stands on the weaker, sufficient argument (no systemic "
                       "route spares the marrow of a systemic small molecule)",
    },
    "the mortality cap was replaced by net survival": {
        "retired": "MORTALITY_CAP = 0.05 as the line's gate",
        "found_live_in": ("hsa_delivery (where the constant is defined and defaulted)",),
        "replacement": "a computed whole-course 0.3463 scored as net survival; the constant "
                       "survives only as the chemoembolization screen's own threshold",
    },
    "failing_conditions() was made to raise": {
        "retired": "failing_conditions() returns an empty list",
        "found_live_in": ("hsa_routes.STALE_LAYER",),
        "replacement": "it raises StaleLedger unless the caller acknowledges the supersession",
    },
}

THE_LESSON_IS_PROPAGATION_NOT_SWEEPS = (
    "Sharper than the citation lesson, and it supersedes the framing in "
    "THE_SUBJECT_SWEEP_COULD_NOT_SEE_THIS: the recurring defect is not that a sweep misses a "
    "pointer, it is that A FIX LANDS WHERE THE DEFECT WAS FOUND AND NOT WHERE THE FIGURE "
    "TRAVELLED. Six corrections were checked on this line and EVERY ONE of them had been left "
    "live somewhere else -- including in the module the fixing pass itself edited, and including "
    "in the one CLAUDE.md rule 11 tells the next thread to read instead of the stale layer. "
    "The durable form of the check is not a better sweep but (a) deriving a headline from what it "
    "reports instead of storing it beside it, and (b) a table of corrections tested against the "
    "whole line, which is what CORRECTIONS_AND_WHAT_THEY_RETIRE is."
)
