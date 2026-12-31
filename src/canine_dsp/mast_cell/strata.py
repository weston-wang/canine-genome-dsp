"""The strata this disease comes in, answered with a verdict at BOTH ends and never as a test to run.

Wes's rule, in his words: "I don't want test based module." So KIT status is not a gate that decides whether a dog
gets a kinase inhibitor. It is a stratum, with a prior over which stratum a dog is in and a verdict reported for
each -- the share of the prior where each verdict holds, not an instruction to run an assay.

WHY THE KINASE DEPTH IS A BLEND, AND WHAT CAN BE DONE ABOUT IT WITHOUT INVENTING A NUMBER.

The published canine response rates were measured in UNSELECTED dogs. Only about a quarter of these tumours carry
an alteration in KIT at all, and the drug's whole mechanism against the tumour cell is that lesion. So the 37% in
the blinded arm is p * (the rate in dogs who carry it) + (1-p) * (the rate in dogs who do not), and the model has
been reading the blend as though it applied to every dog.

The stratified rate is not in the pivotal trial's abstract -- searched, not found -- so it is NOT written here.
What IS written is the identity above, which constrains the two unknowns to one degree of freedom. Sweeping the
mutation-bearing rate from the blend itself up to certainty and solving for the other gives a verdict at each end,
and the range covers every split the trial's own total allows.
"""

from __future__ import annotations

from .evidence import value

#: The prevalence facts, which are measured, and what each one counts.
PREVALENCE = {
    "any KIT alteration": "kit_altered",
    "exon 11 duplication, the lesion the canine drugs are matched to": "kit_exon11_altered",
    "exon 8": "kit_exon8_altered",
    "exon 9": "kit_exon9_altered",
}


def split_a_blended_response(blended_fact: str, prevalence_fact: str = "kit_altered",
                             steps: int = 9) -> list:
    """Every split of a blended response rate the trial's own total allows, with no new number written.

    Returns a list of (rate in dogs carrying the lesion, rate in dogs not carrying it) pairs. The first entry is
    the degenerate one where the lesion makes no difference, which is the model's current reading; the last is the
    one where every responder carried it.
    """
    blend = value(blended_fact)
    p = value(prevalence_fact)
    out = []
    highest = min(1.0, blend / p) if p > 0 else 1.0
    for i in range(steps):
        r_mut = blend + (highest - blend) * i / (steps - 1)
        r_wt = (blend - p * r_mut) / (1.0 - p)
        if r_wt < 0.0:
            continue
        out.append((round(r_mut, 4), round(r_wt, 4)))
    return out


def verdict_at_each_end(blended_fact: str = "toceranib_response_blinded",
                        prevalence_fact: str = "kit_altered") -> dict:
    """What the split means for the two kinds of dog, said plainly and without an assay anywhere in it."""
    splits = split_a_blended_response(blended_fact, prevalence_fact)
    lesion_free_floor = min(r_wt for _r_mut, r_wt in splits)
    lesion_bearing_ceiling = max(r_mut for r_mut, _r_wt in splits)
    return {"blended_rate_the_model_reads_today": value(blended_fact),
            "share_of_dogs_carrying_the_lesion": value(prevalence_fact),
            "splits_the_trial_total_allows": splits,
            "highest_rate_the_lesion_bearing_dogs_could_have": lesion_bearing_ceiling,
            "lowest_rate_the_lesion_free_dogs_could_have": lesion_free_floor,
            "reading": "At one end the lesion makes no difference and the model's present reading is right. At the "
                       "other every responder carried it, the lesion-bearing dogs respond at %.0f%% and the rest at "
                       "%.0f%%. The truth is somewhere between and the trial's abstract does not say where, so "
                       "both ends are carried and the verdict is reported for each kind of dog."
                       % (lesion_bearing_ceiling * 100.0, lesion_free_floor * 100.0),
            "why_this_is_not_a_test": "Nothing here says to run an assay. It says the answer differs between two "
                                      "kinds of dog and gives both, with the measured prevalence as the prior over "
                                      "which kind is in front of you."}
