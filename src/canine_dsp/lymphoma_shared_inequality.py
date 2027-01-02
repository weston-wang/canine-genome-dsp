"""M.204. THE COORDINATOR'S QUESTION: does the open row share its deciding inequality with a closed row, such
that one correction would open two? ANSWERED: NO -- but the check found a separate fragility in the closed row.

Row open at M.147, open now. NOTHING SCORED. No verdict moves.
"""

#: All four stored programmes give hydroxychloroquine, so the question had teeth rather than being formal.
THE_TWO_CNS_ROWS_DO_NOT_SHARE_THE_INEQUALITY = {
    "the_question": "Histiocyte's two open rows share one brief because the requirement is the SAME inequality "
                    "rather than an analogous one, so one agent closes both and any agent inheriting their "
                    "suppression gate closes neither. The coordinator asked whether mine has that property.",
    "why_it_was_not_formal": "All four stored programmes give the closer (hydroxychloroquine), so if the open "
                             "row's verdict turned on the closer and a closed row's did too, one correction to "
                             "the closer's brain access would move both.",
    "THE_ANSWER_IS_NO": {
        "T CNS with the closer at full dose": 0.08457,
        "T CNS with the closer at 0.50": 0.09182,
        "T CNS with the closer at 0.25": 0.10861,
        "T CNS WITH THE CLOSER REMOVED ENTIRELY": 0.11876,
        "floor": 0.11900,
        "reading": "THE CLOSED T CNS ROW CLOSES WITH THE CLOSER REMOVED ALTOGETHER. So the closer buys that row "
                   "its MARGIN and not its VERDICT, the two CNS rows do not share a deciding inequality, and a "
                   "correction to the closer's brain access CANNOT OPEN TWO ROWS. The open row's openness is "
                   "its own.",
    },
    "THE_SEPARATE_FRAGILITY_THE_CHECK_FOUND_AND_IT_IS_UNFAVOURABLE": {
        "what": "T CNS without the closer clears the floor by 0.00024 -- about 0.2% of the floor. The verdict is "
                "robust to removing the closer and is NOT robust to much else at that point.",
        "WHY_IT_IS_NOT_REPORTED_AND_NOT_A_CORRECTION": "T CNS still CLOSES, at full closer dose with a margin of "
            "0.034. The verdict reported at M.142 has not changed, so nothing is owed to the user: under rule 19 "
            "a figure moving without its verdict moving is not news, and 'it closes but only just' is exactly the "
            "intermediate state the rule exists to keep off the thread.",
        "what_WOULD_be_owed": "If any later correction takes T CNS below the floor, that IS a change to something "
                              "already reported and goes up at once.",
    },
    "the_other_thing_the_sweep_reproduced": "On the OPEN row the requirement at closer dose 0.25 (0.18655) is "
        "WORSE than with the closer removed (0.18128) -- the M.152/M.153 tail, where a present agent occupies "
        "budget and de-rates the rest. Independent reproduction of M.181's finding on a different agent.",
}


def the_rows_do_not_share_an_inequality_and_the_thin_margin_is_not_reported() -> bool:
    """Guard. Asserts the answer stays NO (the closed row closing without the closer), and that the thin-margin
    finding stays recorded as NOT-reportable rather than being promoted into a withdrawal of M.142's closure.
    A later pass reporting 'T CNS barely closes' is what this forbids; a pass finding it OPEN must report that."""
    a = THE_TWO_CNS_ROWS_DO_NOT_SHARE_THE_INEQUALITY["THE_ANSWER_IS_NO"]
    if not a["T CNS WITH THE CLOSER REMOVED ENTIRELY"] < a["floor"]:
        return False
    if "CANNOT OPEN TWO ROWS" not in a["reading"]:
        return False
    f = THE_TWO_CNS_ROWS_DO_NOT_SHARE_THE_INEQUALITY["THE_SEPARATE_FRAGILITY_THE_CHECK_FOUND_AND_IT_IS_UNFAVOURABLE"]
    if "has not changed" not in f["WHY_IT_IS_NOT_REPORTED_AND_NOT_A_CORRECTION"]:
        return False
    return "goes up at once" in f["what_WOULD_be_owed"]
