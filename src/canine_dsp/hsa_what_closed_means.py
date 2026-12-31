"""What CLOSED means on this line, stated once, plainly. Wes, 2026-12-31: "clearly state what closed
means".

    A ROUTE IS CLOSED AT A SITE IF, AND ONLY IF, THE TUMOUR CELLS AT THAT ROUTE AND THAT SITE REACH
    ZERO INSIDE A COURSE THE DOG SURVIVES.

Three parts, all of which must hold, and nothing else counts:

  1. ZERO CELLS. Not shrinking, not held, not outpaced. The population reaches zero and stays there.
     On this line that is an absorbing state by arithmetic -- the count is multiplied each day, so a
     zero stays zero even after the course ends and the full untreated growth rate returns.
  2. INSIDE THE COURSE. The day the cells reach zero must fall on or before the day of the last dose.
     Anything after that is a kill credited past its own course.
  3. THE DOG SURVIVES THE TREATMENT. Treatment mortality is part of the verdict, not a side note.

WHAT IS NOT A CLOSURE, however well evidenced:

  * A KILL RATE THAT BEATS THE GROWTH RATE. This is the one that cost this line 143 cells. A rate
    that beats growth while the drug is given says nothing about whether the cells ever reach zero,
    because the course ends.
  * AN ARREST. Multiplying the growth rate down cannot reach zero from any starting burden.
  * A MITIGATION OF THE CONSEQUENCE. A fracture prevented is not a cell removed.
  * A LONGER SURVIVAL OR A BETTER RESPONSE SHARE. Those are time-derived and response-derived
    readouts; neither licenses a depth of kill. See the forbidden-readout list in
    hsa_holding_and_clearing.
  * REACH. Getting to the site is a precondition, not an achievement.

WHY ONE CONDITION AND NOT TWO. Wes: "to me they should be the same thing, because if a therapy doesnt
kill enough is a therapy that didnt work right?" The coverage-versus-depth split was ours, not the
biology's, and it let a cell read as closed while the dog still died of that route.

WHAT MAY STILL BE RECORDED UNDER AN OPEN ROUTE, because it directs the next work:
  NOT REACHABLE -- no agent in the catalogue can touch those cells. The answer is a new agent.
  NOT DEEP ENOUGH -- the mechanism works and the course ends too soon, or no depth was ever derived.
                     The answer is a derivation, a dose, a schedule or a second agent.
These are notes under an open route. They are not kinds of closure.
"""

from __future__ import annotations

THE_DEFINITION = (
    "A route is CLOSED at a site if and only if the tumour cells at that route and site reach ZERO, "
    "on or before the day of the last dose, in a dog that survives the treatment.")

THE_THREE_PARTS = ("zero cells", "inside the course", "the dog survives the treatment")

NOT_A_CLOSURE = (
    "a kill rate that beats the growth rate",
    "an arrest",
    "a mitigation of the consequence",
    "a longer survival time or a better response share",
    "reach",
)

NOTES_PERMITTED_UNDER_AN_OPEN_ROUTE = ("NOT REACHABLE", "NOT DEEP ENOUGH")


def state_it() -> dict:
    return {"definition": THE_DEFINITION, "all_three_must_hold": THE_THREE_PARTS,
            "not_a_closure": NOT_A_CLOSURE,
            "notes_under_an_open_route_not_kinds_of_closure":
                NOTES_PERMITTED_UNDER_AN_OPEN_ROUTE,
            "what_it_cost_this_line": "143 cells previously marked CLOSED. 83 become 'closed in 0.568 "
                                      "of dogs' and 60 cannot be graded at all. Zero are closed "
                                      "unconditionally."}
