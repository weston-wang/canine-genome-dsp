"""THE PATHWAY BELOW KIT, searched 2026-12-31. The one class whose mechanism is not defeated by the route that
defeats both of this programme's KIT agents.

WHY THIS CLASS AND NOT ANOTHER. `signal_below_kit` is the only escape in this line's table that defeats BOTH
`kit_inhibitor` and `kit_antibody`: the receptor is blocked and the pathway is switched on anyway, from beneath it.
An agent acting AT that node cannot be defeated by that node being switched on, which is a structural reason rather
than a hopeful one. And the target is confirmed in the dog, not inferred: phosphorylated STAT5 in neoplastic cells
of 9 of 9 canine tumours by immunohistochemistry, at every grade, with phosphorylated JAK2 in two canine lines and
growth inhibition in primary cells from three separate dogs (Keller 2018, doi 10.1111/vco.12311).

THE CHECK THAT DECIDED IT, and it is rule 14's: prefer a measurement in the compartment at issue over an inference
into it. The same table reports each drug's IC50 against canine mast cell tumour cells AND its peak plasma
concentration at a clinical dose, so whether a drug can reach its own working concentration in a patient is a
division, not a judgement. THE ANSWER INVERTS THE PAPER'S OWN RANK-ORDER OF POTENCY: the two LICENSED agents,
ruxolitinib and pimozide, cannot reach their canine IC50 at any approved dose -- ruxolitinib by 4 to 9 fold,
pimozide by 70 to 700 fold. Every synergistic combination the paper reports involves pimozide, so the headline
synergy is unreachable in a dog whatever the combination index says. The authors state the same limit in one
sentence of their discussion, and it is the sentence that matters: all the drugs showed effects at a
pharmacologically relevant range "except for pimozide, piceatannol and ruxolitinib".

WHAT IS LEFT, and what it is worth. Fedratinib (TG101348) is licensed in people for myelofibrosis, reaches 2.8 uM
at 500 mg a day, and inhibits proliferation of canine primary tumour cells at 0.1 to 2 uM -- a margin of 1.4 to 28
fold. It also INDUCES APOPTOSIS in both canine lines, which matters because an agent that only arrests cannot
change this line's clearance arithmetic: a measured apoptosis signal is what separates a kill from a stall, and the
same paper supplies it. Its dose-limiting toxicities in people are thiamine deficiency with encephalopathy,
myelosuppression and gastrointestinal effects -- NONE of which falls on the two organs this programme has already
spent (immune at 0.5835 and skin at 0.4957 against a budget of 0.33), while marrow sits at 0.007 and gut at 0.0654.
An agent whose harm lands in a different organ from the binding one is worth more than a stronger agent that lands
on the same organ.

WHAT IS NOT CLAIMED. A 48-hour thymidine IC50 is not a kill rate per day, and this project has already been bitten
once by an assumed rate becoming the best answer to almost every route the moment it was catalogued. So no rate for
this class enters the catalogue: it is swept, and the report says what would have to be measured to replace the
sweep -- a response or a freedom-from-disease figure in dogs given the drug, which is a trial and not an assay.
"""

from __future__ import annotations

from .evidence import value

#: Each agent as the source reports it: (IC50 range in canine tumour cells, peak plasma concentration at a clinical
#: dose, the dose that concentration comes from, what stage it has reached in people).
#: IC50 ranges are the widest across the two lines AND the three dogs' primary cells, so they are not the best case.
AGENTS_TESTED = {
    "R763": ("r763", "85.3 mg/day", "phase 1 only",
             "also blocks Aurora kinases A and B, FLT3 and KIT, so its effect is not attributable to JAK2"),
    "fedratinib (TG101348)": ("fedratinib", "500 mg/day", "licensed for myelofibrosis",
                              "apoptosis induction measured in both canine lines, so not a pure arrest"),
    "AZD1480": ("azd1480", "30 mg/day", "phase 1 only",
                "development stopped in people; the lower end of its reach is marginal"),
    "ruxolitinib": ("ruxolitinib", "50 mg/day", "licensed for myelofibrosis and polycythaemia vera",
                    "no effect on survival, cell cycle or proliferation at reachable concentrations"),
    "pimozide": ("pimozide", "2 mg/day", "licensed for Tourette's syndrome",
                 "every synergy the paper reports uses this drug, and it cannot be reached"),
    "piceatannol": ("piceatannol", "80.7 mg/kg/day in rats", "animal model only",
                    "no clinical dose in any species, so the comparison is to a rodent exposure"),
}

#: Where each one's dose-limiting harm falls, which is what decides whether it can be afforded here.
WHERE_THE_HARM_FALLS = {
    "fedratinib (TG101348)": ("marrow", "nervous system", "gut"),
    "R763": ("marrow",),
    "AZD1480": ("nervous system",),
    "ruxolitinib": ("marrow",),
    "pimozide": ("heart",),
    "piceatannol": (),
}


def can_it_reach_its_own_concentration() -> dict:
    """Peak plasma concentration against the concentration that worked, for every agent the source tested."""
    rows = []
    for name, (stem, dose, stage, note) in AGENTS_TESTED.items():
        lo = value("%s_ic50_low_micromolar" % stem)
        hi = value("%s_ic50_high_micromolar" % stem)
        cmax = value("%s_peak_plasma_micromolar" % stem)
        rows.append({
            "agent": name, "stage_in_people": stage,
            "canine_ic50_micromolar": "%g to %g" % (lo, hi),
            "peak_plasma_micromolar": cmax, "at_dose": dose,
            # Against the HARDER end of its own IC50 range, so the margin is not read at the best case.
            "fold_over_the_hardest_ic50": round(cmax / hi, 4),
            "fold_over_the_easiest_ic50": round(cmax / lo, 4),
            "reaches_it": cmax >= hi,
            "limiting_organ": WHERE_THE_HARM_FALLS.get(name, ()),
            "note": note})
    rows.sort(key=lambda r: -r["fold_over_the_hardest_ic50"])
    reach = [r["agent"] for r in rows if r["reaches_it"]]
    licensed = [r["agent"] for r in rows if "licensed" in r["stage_in_people"]]
    return {
        "agents": rows,
        "reach_their_own_concentration": reach,
        "licensed_in_people": licensed,
        "licensed_and_reaching": sorted(set(reach) & set(licensed)),
        "the_inversion": "The paper's rank-order of potency is R763 > TG101348 > AZD1480 > pimozide > ruxolitinib > "
                         "piceatannol, which ranks pimozide ABOVE ruxolitinib. Divided by what a patient can "
                         "actually be given, the order changes and both licensed agents fall out: pimozide misses "
                         "its own concentration by 70 to 700 fold and ruxolitinib by 4 to 9. Potency in a dish and "
                         "reach in a patient are different quantities and this class is where they disagree most.",
        "why_the_synergy_does_not_help": "Every synergistic pair the source reports contains pimozide, and pimozide "
                                         "cannot be reached. A combination index below one says the two drugs "
                                         "cooperate at the concentrations tested, not that those concentrations "
                                         "occur in an animal.",
        "the_lead": "fedratinib (TG101348)",
        "why_it_is_the_lead": "Licensed, reaches 1.4 to 28 fold over its canine IC50 including against primary "
                              "cells from three dogs, APOPTOSIS measured rather than growth inhibition alone, and "
                              "its limiting organs (marrow, nervous system, gut) are not the two this programme "
                              "has already spent.",
        "the_endpoint_this_margin_is_measured_against": (
            "CYTOSTATIC. The IC50 is tritiated thymidine uptake over 48 hours, by the paper's own footnote, and "
            "its table is titled 'Effects ... on proliferation'. So this margin says the drug can reach a "
            "concentration at which the tumour STOPS GROWING, not one at which it is cleared -- and `arrest.py` "
            "has already shown that an arrest multiplies the growth rate and can never drive it below zero, so it "
            "cannot reach a goal read off clearance. See `endpoints.py`."),
        "the_cytotoxic_position": (
            "Apoptosis was a SEPARATE experiment reporting only the interval tested, 0.1 to 7.5 micromolar for the "
            "JAK2 drugs. Fedratinib's peak plasma of 2.8 sits INSIDE that interval, so killing was observed "
            "somewhere in a range it reaches. That is not a margin and must not be read as one."),
        "what_is_not_claimed": "No kill rate. A 48-hour thymidine IC50 is not logs per day, and a rate entering "
                               "this catalogue on an assumption became the best answer to almost every route the "
                               "one time it was tried. It is swept, and what would replace the sweep is a response "
                               "or freedom-from-disease figure in dogs given the drug -- a trial, not an assay.",
    }
