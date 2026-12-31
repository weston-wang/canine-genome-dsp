"""What the kind of dog actually decides, asked over a programme that contains the agent the stratum scales.

WHY THIS MODULE EXISTS. `closure.by_kit_stratum` scales the depth of the `kit_inhibitor` class by which kind of dog
is in front of you, and it does so inside `_log_kill`, which every route and every site reads -- the right shape,
because a dog whose tumour lacks the activating lesion must lose that agent EVERYWHERE, not on one row of an escape
table. But the reported programme contains NO kinase inhibitor (it carries an anti-KIT ANTIBODY, a different class
on a different scale), so the function returned three identical rows while reading exactly like a stratum that had
been tested. Swinging the depth 6.7 fold, from 0.402 to 2.688 of the blended rate, moved not one cell. An inert
check is worse than a missing one, because it answers.

WHAT HAPPENS WHEN THE AGENT IS PUT IN, and the two halves point opposite ways:

    at the blended rate       closes NOTHING and opens 58 new routes. The deepest kinase inhibitor in the
                              catalogue, added to the reported programme, makes the table strictly worse.
    in a lesion-bearing dog   closes 288 cells and takes the blood-borne compartment from 0.7593 to 0.9101,
                              which is past the 0.90 bar. That is THE ONE COMPARTMENT THAT HAS BEEN OPEN ALL
                              ALONG, and a kinase inhibitor closes it in that dog and only in that dog.
    in a lesion-free dog      closes nothing, and the body cell falls to 0.7909.

TWO THINGS KEEP THAT FROM BEING A CLOSURE, and both are on the face of `the_answer()`:

    1. THE MARGIN IS 0.0101 OVER THE BAR, at the MOST FAVOURABLE split the trial's own total permits. The trial
       did not select for the lesion, so the split is a decomposition of one blended rate, not two measurements;
       the favourable end is the largest share of that rate the lesion-bearing quarter could be carrying.
    2. ABOUT A QUARTER OF DOGS ARE IN THAT ARM. Which arm a given dog is in is not observable here -- this line
       takes no assay, on the user's instruction -- so the answer is reported as a verdict in each kind of dog
       with the measured prevalence as the prior over them, never as one blended number and never as a test.

AND A COUNTING TRAP FOUND IN THE SAME RUN, which matters for every comparison of this kind: ADDING AN AGENT
CHANGES THE NUMBER OF CELLS. A route is a cell only when some agent in the programme can be struck by it, so
putting a kinase inhibitor in adds the six kit-inhibitor routes to the table: 957 cells become 1,015. Closed counts
across programmes with different agent sets are therefore counts over DIFFERENT DENOMINATORS, and comparing them
directly is the same error as comparing two response rates over different arms. `the_answer()` reports the shared
denominator, the cells common to both, and the binding cell's own value, which is denominator-free.
"""

from __future__ import annotations

from . import closure
from .agents import AGENTS, agent
from .evidence import value


def _cells(programme: dict) -> dict:
    t = closure.conjunction(programme)
    return {"closed": t["counts"][closure.CLOSED], "open": t["counts"][closure.OPEN],
            "total": t["counts"][closure.CLOSED] + t["counts"][closure.OPEN]}


def the_answer(programme: dict, add: str = "masitinib") -> dict:
    """The verdict in each kind of dog, over a programme that contains the agent the stratum scales."""
    from .strata import verdict_at_each_end
    v = verdict_at_each_end()
    blend = v["blended_rate_the_model_reads_today"]
    bar = value("durability_bar_chance_of_no_survivor")
    ends = {
        "every dog alike, the blended reading": 1.0,
        "a dog carrying the lesion": v["highest_rate_the_lesion_bearing_dogs_could_have"] / blend,
        "a dog not carrying it": v["lowest_rate_the_lesion_free_dogs_could_have"] / blend,
    }
    without = dict(programme)
    with_it = dict(programme)
    with_it[add] = 1.0
    base_cells = _cells(without)
    base_body = closure.score(without, "death_threshold_raised", "spleen")

    rows, was = {}, closure.KINASE_STRATUM_SCALE
    try:
        for name, scale in ends.items():
            closure.KINASE_STRATUM_SCALE = scale
            c = _cells(with_it)
            body = closure.score(with_it, "death_threshold_raised", "spleen")
            rows[name] = {
                "kinase_depth_as_a_multiple_of_the_blend": round(scale, 3),
                "closed": c["closed"], "open": c["open"], "cells_in_the_table": c["total"],
                "cells_closed_that_were_not_closed_before": c["closed"] - base_cells["closed"],
                "the_blood_borne_cell": round(body.chance, 4),
                "it_moved_the_blood_borne_cell_by": round(body.chance - base_body.chance, 4),
                "the_blood_borne_cell_closes": body.chance >= bar,
                "margin_over_the_bar": round(body.chance - bar, 4),
            }
    finally:
        closure.KINASE_STRATUM_SCALE = was

    closes_in = sorted(k for k, r in rows.items() if r["the_blood_borne_cell_closes"])
    share = v["share_of_dogs_carrying_the_lesion"]
    return {
        "agent_added": add,
        "its_class": agent(add).treatment_class,
        "the_programme_had_none_of_that_class": not [k for k in programme
                                                     if programme[k] > 0
                                                     and AGENTS[k].treatment_class == agent(add).treatment_class],
        "without_it": {"closed": base_cells["closed"], "open": base_cells["open"],
                       "cells_in_the_table": base_cells["total"],
                       "the_blood_borne_cell": round(base_body.chance, 4)},
        "by_kind_of_dog": rows,
        "bar": bar,
        "the_blood_borne_compartment_closes_in": closes_in,
        "share_of_dogs_in_that_arm": round(share, 4) if closes_in else 0.0,
        "denominator_warning": (
            "The table holds %d cells without this agent and %d with it, because a route becomes a cell only when "
            "some agent in the programme can be struck by it. Closed counts across the two are counts over "
            "different denominators; the blood-borne cell's own value is the comparison that does not depend on "
            "the denominator." % (base_cells["total"], max(r["cells_in_the_table"] for r in rows.values()))),
        "verdict": _verdict(rows, closes_in, share, bar, base_cells["open"]),
    }


def _verdict(rows: dict, closes_in: list, share: float, bar: float, open_before: int) -> str:
    if not closes_in:
        return ("Adding this agent closes the blood-borne compartment in no kind of dog, so the kind of dog is not "
                "what is holding this programme back.")
    best = max((rows[k]["margin_over_the_bar"], k) for k in closes_in)
    blend = rows["every dog alike, the blended reading"]
    return (
        "THE KIND OF DOG DECIDES THIS COMPARTMENT, and only for one kind. In %s the blood-borne cell reaches %.4f "
        "against a bar of %.2f, a margin of %+.4f, and that is the compartment this line has had open from the "
        "start. In every other kind of dog it closes nothing: at the blended rate the same agent closes %d cells "
        "and OPENS %d new routes, which is strictly worse. About %.0f%% of dogs are in the arm where it works, "
        "which is a prior and not a test, so both verdicts are reported and neither is averaged into the other. "
        "The margin is %+.4f at the most favourable split the trial's own total allows, so it is a hair's breadth "
        "on a decomposition rather than a measurement, and it is not reported as a closure."
        % (best[1], rows[best[1]]["the_blood_borne_cell"], bar, best[0],
           blend["cells_closed_that_were_not_closed_before"],
           blend["open"] - open_before, share * 100.0, best[0]))
