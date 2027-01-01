"""M.134 -- the four structural questions relayed from the other two lines, answered against this line's code.

Two are absent here, one is present and bounded, one is present and is the same single-door defect. Nothing was
taken on trust from the other lines: each was re-derived from this package.

(1) DOES ANY HARM OR KILL TERM SCALE WITH AN AGENT'S OWN COURSE LENGTH? NO, IN BOTH DIRECTIONS, AND THAT IS THE
ANSWER RATHER THAN A CLEAN BILL. Histiocyte discounts a vaccine given on three days by 92.7-fold, because its kill
is a rate times a duty over the WHOLE window -- and the discount lands on exactly the property that qualifies the
agent, that the killing continues after dosing stops; its budget has no duration term either, so the same agent is
over-charged in the same motion. NEITHER HALF EXISTS HERE. Of the agents the universe modules serve, exactly ONE
carries duty != 1.0 -- the allogeneic graft at 0.4548, where the duty is a real delivery figure and not a course
length. All three vaccines carry duty 1.0, so they take no short-course discount. And on the harm side,
`core/lymphoma_model._build` takes NO LENGTH ARGUMENT AT ALL and organ loads are fixed per-agent fractions, so no
organ charge anywhere in this model scales with course length. THE MODEL IS DURATION-BLIND IN BOTH DIRECTIONS:
duration enters only as a HARD WINDOW through `cure_inside_window`, never as a graded cost or a graded credit. The
consequence to state rather than celebrate: no limiter can switch as a course grows, and neither marrow phase was
gated at its own length because no gate knows any length.

(2) DOES division_gated HAVE A DEFAULT, AND DOES ANY AGENT CARRY IT BY OMISSION? THE DEFAULT IS TRUE -- confirmed,
`core/regimen.Agent.division_gated: bool = True` -- which is the worse shape histiocyte names, because a default
silently gates anything nobody thought about. BUT THE EXPOSURE HERE IS SMALL AND THE REAL GAP IS ELSEWHERE. Of 27
Agent() constructions in the two catalogue modules, 26 pass the flag explicitly (10 of 11 in
`core/lymphoma_grounded`, 16 of 16 in `core/lymphoma_universe`), so almost nothing inherits it. What IS wrong is
that of the six gated agents the universe modules serve, NONE RECORDS A REASON in its potency evidence: four HDAC
inhibitors (vorinostat, romidepsin, belinostat, panobinostat), bortezomib, and oral continuous cytarabine. Under
rule 13 a class is excluded only for a stated scientific reason, and six agents are gated with none. FLAGGED, NOT
FIXED: an HDAC or proteasome inhibitor acting only on dividing cells is a substantive claim that is not obviously
true, and correcting six agents needs the same proxy search M.129 did for one class.

(3) ARE THE FIVE CAPPED POTENCIES IN A RATE OR IN A DIVISOR? ALL FIVE ARE RATES, which is the unfavourable kind.
Every `outcome_kill()` call in the catalogue lands in the POTENCY position, the first positional argument of
`Agent`. None appears in a divisor. Histiocyte's distinction is real -- a ratio of times in a DIVISOR moves the
target and its direction has to be read case by case -- but it does not apply here: on this line the cap is
uniformly the rate kind, so the M.130 conclusion stands unqualified. The agent is bounded below growth by
construction and can never close anything alone.

(4) IS THE PERSISTENCE MACHINERY REACHABLE BY ANYTHING OTHER THAN A CATALOGUE ENTRY? NO -- SAME SINGLE DOOR, AND
HERE IT IS WORSE, BECAUSE THERE ARE TWO PERSISTENCE NOTIONS AND THE LEDGER ONE HAS NO CONSUMER AT ALL.
  * The LIVE notion is `sustainable_days` / `hard_cap_days` on the toxicity profiles, keyed by AGENT NAME through
    `TX.profile_for`. So a candidate that is not a catalogue entry has no window and cannot be scored -- the
    catalogue is the only door, exactly as histiocyte found.
  * The LEDGER notion is `lymphoma_persistence.FORWARD_TRACK`, which holds the non-catalogue candidates. Its only
    importers in this package are TESTS. Nothing in the computation path reads it. So the forward track is a
    record kept for the guards rather than a list the search can reach, and `forward_track_is_intact()` checks that
    the ledger has not lost an entry, not that anything was ever scored from it.
  THE CONSEQUENCE, STATED PLAINLY: every candidate this line has filed as forward-looking is unscored BY
  CONSTRUCTION, not by judgement, and moving one into the search means hand-writing a catalogue entry with a
  window. That is a defect in the machinery and not a verdict about any candidate.
"""

from __future__ import annotations

QUESTION_1 = {
    "asked": "do harm and kill scale by each agent's own course, or flat across the programme?",
    "answer": "FLAT, in both directions -- the model is duration-blind",
    "kill_side": "exactly one served agent carries duty != 1.0 (the allogeneic graft, 0.4548, a delivery figure "
                 "and not a course length); all three vaccines carry duty 1.0, so no short-course discount exists",
    "harm_side": "core/lymphoma_model._build takes NO length argument and organ loads are fixed per-agent "
                 "fractions, so no organ charge scales with course length",
    "how_duration_enters": "only as a HARD WINDOW via cure_inside_window, never as a graded cost or credit",
    "consequence": "no limiter can switch as a course grows, and neither marrow phase was gated at its own length "
                   "because no gate knows any length",
    "histiocyte_defect_present_here": False,
}

QUESTION_2 = {
    "asked": "does division_gated have a default, and does any agent carry it by omission?",
    "default": True,
    "default_site": "core/regimen.Agent.division_gated: bool = True",
    "explicit_of_total": "26 of 27 Agent() constructions pass it explicitly (10/11 grounded, 16/16 universe)",
    "the_real_gap": "of the six gated agents the universe modules serve, NONE records a reason: vorinostat, "
                    "romidepsin, belinostat, panobinostat, bortezomib, oral continuous cytarabine",
    "status": "FLAGGED, NOT FIXED -- an HDAC or proteasome inhibitor acting only on dividing cells is a "
              "substantive claim that is not obviously true, and six agents need the proxy search M.129 ran once",
}

QUESTION_3 = {
    "asked": "are the capped potencies in a rate or in a divisor?",
    "answer": "ALL FIVE ARE RATES -- every outcome_kill() call lands in Agent's potency position, none in a divisor",
    "consequence": "histiocyte's divisor case is real but does not apply here, so M.130 stands unqualified: the "
                   "agent is bounded below growth by construction and can never close anything alone",
}

QUESTION_4 = {
    "asked": "is the persistence machinery reachable by anything other than a catalogue entry?",
    "answer": "NO, and it is worse here: two persistence notions, and the ledger one has no consumer at all",
    "live_notion": "sustainable_days / hard_cap_days on the toxicity profiles, keyed by AGENT NAME through "
                   "TX.profile_for -- so a non-catalogue candidate has no window and cannot be scored",
    "ledger_notion": "lymphoma_persistence.FORWARD_TRACK, whose only importers in this package are TESTS; nothing "
                     "in the computation path reads it",
    "consequence": "every forward-looking candidate on this line is unscored BY CONSTRUCTION rather than by "
                   "judgement, and moving one into the search means hand-writing a catalogue entry with a window",
}

ANSWERS = (QUESTION_1, QUESTION_2, QUESTION_3, QUESTION_4)


def two_defects_are_absent_and_two_are_present() -> bool:
    return (QUESTION_1["histiocyte_defect_present_here"] is False
            and QUESTION_2["default"] is True
            and QUESTION_3["answer"].startswith("ALL FIVE ARE RATES")
            and QUESTION_4["answer"].startswith("NO"))


def nothing_here_is_claimed_as_fixed() -> bool:
    """The two present defects are recorded as open, so a later session cannot read this as a clean bill."""
    return ("NOT FIXED" in QUESTION_2["status"]
            and "BY CONSTRUCTION" in QUESTION_4["consequence"])
