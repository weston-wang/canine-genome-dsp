"""What is genuinely open, what has already been graded closed, and whether each caveat changes a number.

RULE 11, WHICH THIS MODULE EXISTS TO ENFORCE. Any question of the form "is it covered / what is still open / is
the goal met" is answered by running `failing()` and `wrongly_reported_as_gaps()` and quoting them. Only two
things are genuinely open: a number with NO basis at all, and a number whose basis is circular, tuned or
contradicted. "Nobody has measured this in a dog" is not an open gap on this project; a written transfer or a
derivation standing behind a number closes it, graded TRANSFERRED or DERIVED.

The bar, in Wes's own words, quoted so this module grades against exactly it and not something stricter:
  - "make sure every mechanism and every escape is closed by either real data or rigorous model, potency,
     toxicity etc all need to be considered"
  - "looking for 10+ years of durability", "assuming early detection"
  - "I'm not asking if it's been demonstrated, I know it's not."
  - "I'm okay with no specific data but if scientifically sound"
"""

from __future__ import annotations

from . import agents, closure, escapes, evidence, harm, sites

#: Routes that defeat no treatment class and therefore cannot move a cell of the conjunction. Each must be
#: consumed somewhere else or it is decoration. The value names the code path that reads it; an empty value is
#: the finding, not an excuse.
WHERE_A_NON_KILL_ROUTE_IS_CONSUMED = {
    "mediator_release_at_rest": "harm.ORGANS['gut'] and ['circulation'], disease-owned entries",
    "release_when_cells_are_killed": "harm, disease-owned entries, scaled by disease_share",
    "release_triggered_by_other_drugs": "",
    "marrow_consumed": "harm.budget_left_for_treatment, which removes the disease's share before treatment",
    "pressure_from_fluid": "harm.ORGANS['circulation'], disease-owned",
    "chemotherapy_close_to_surgery": "",
    "shared_marrow_cost": "harm.organ_totals, the union inside an organ",
    "shared_gut_cost": "harm.organ_totals, the union inside an organ",
    "shared_liver_cost": "harm.organ_totals, the union inside an organ",
    "on_target_harm_to_normal_mast_cells": "",
}


def caveat_consumption() -> dict:
    """Not "is the caveat honest" but "does it change a number". The inert ones are the finding."""
    declared = set(escapes.escapes_that_defeat_nothing())
    undeclared = sorted(declared - set(WHERE_A_NON_KILL_ROUTE_IS_CONSUMED))
    inert = sorted(k for k in declared if not WHERE_A_NON_KILL_ROUTE_IS_CONSUMED.get(k, ""))
    return {"routes_that_defeat_no_class": sorted(declared),
            "not_yet_assigned_a_consumer": undeclared,
            "inert_no_code_path_reads_them": inert,
            "reading": "A route that defeats no class and is read by no code path cannot change any verdict. "
                       "Three are inert: the drug-triggered release of mediators, the interval between "
                       "chemotherapy and surgery, and the loss of normal mast cells to an on-target agent. The "
                       "first two want a scheduling constraint this model does not have; the third wants a harm "
                       "entry for the anti-KIT antibody, which the ledger does not carry because no figure for it "
                       "was found in this disease."}


def _programme() -> dict:
    """The programme this line reports. Kept here so the audit grades the reported thing and not a convenient one."""
    return {"excision": 1.0, "bed_radiation": 1.0, "node_radiation": 0.75, "spinal_radiation": 0.25,
            "masitinib": 1.0, "toceranib": 1.0, "vinblastine": 0.75, "lomustine": 0.75, "chlorambucil": 1.0,
            "natural_killer_cells": 1.0}


def failing() -> list:
    """Exactly what is open. An answer about coverage lists these and nothing else."""
    out = []
    table = closure.conjunction(_programme())
    open_sites = sorted({site for _route, site, _c in table["open"]})
    if open_sites:
        out.append({
            "item": "The blood-borne compartment does not close, and neither does the one site inside the "
                    "covering of the cord or the front of the eye",
            "why_it_is_open": "Not because anything is unmeasured. The founder count comes from a cohort, every "
                              "drug's depth comes from a published response rate, and the arithmetic says the body "
                              "needs about one log of kill surviving every route against the %0.2f logs the "
                              "calibrated catalogue supplies. It is a shortfall, not an absence."
                              % _surviving_depth(),
            "sites": open_sites,
            "what_would_change_it": "A depth for one of the two candidate agents already named -- the canine "
                                    "SIRP-alpha fusion against the do-not-eat-me route, or a pan-Bcl-2 blocker "
                                    "against raised survival proteins -- or splitting the kinase depth by KIT "
                                    "status, since the published response rates are blends over dogs most of whose "
                                    "tumours do not carry the target."})
    assumed = [a.key for a in agents.AGENTS.values() if a.kill_is_assumed]
    if assumed:
        out.append({
            "item": "Three agents have no derivable depth of kill at all",
            "why_it_is_open": "A number with no basis is the one thing this project counts as genuinely open. Each "
                              "has a mechanism shown in canine cells or in a mouse carrying canine cells, and none "
                              "has a figure that can be turned into logs per day in a dog.",
            "agents": assumed,
            "what_would_change_it": "A response or clearance readout in any species for that mechanism in a mast "
                                    "cell neoplasm. The avapritinib trial is the shape of what would do it."})
    inert = caveat_consumption()["inert_no_code_path_reads_them"]
    if inert:
        out.append({
            "item": "Three enumerated routes are read by no code path",
            "why_it_is_open": "They cannot change a verdict as the model stands, so listing them as covered would "
                              "be false.",
            "routes": inert,
            "what_would_change_it": "A scheduling constraint for the first two and a harm entry for the third."})
    return out


def _surviving_depth() -> float:
    """The depth that survives the worst route at a blood-borne site, which is what the shortfall is measured in."""
    programme = _programme()
    worst = None
    for route_key in escapes.ESCAPES:
        c = closure.score(programme, route_key, "spleen")
        if c.mark in (closure.CLOSED, closure.OPEN) and (worst is None or c.chance < worst[0]):
            worst = (c.chance, c.agents_left)
    if worst is None:
        return 0.0
    import math
    return -math.log10(max(-math.log(worst[0]) / closure.founders("blood_borne"), 1e-12))


def wrongly_reported_as_gaps() -> list:
    """Graded CLOSED. None of these may be presented as open under any phrasing, however softened."""
    return [
        {"item": "No serial-imaging doubling time exists for this tumour in dogs",
         "grade": "PASSES / DERIVED",
         "reason": "Searched and not found, and it does not need to exist. Growth is derived twice -- forward from "
                   "the mitotic count through the length of mitosis, and backward from survival in six cohorts -- "
                   "and the two agree inside a factor of 2.4. The model takes the faster of the two. Saying this is "
                   "open is grading against demonstration, which Wes disclaimed twice."},
        {"item": "The residual burden left in the bed after an operation is only a prior",
         "grade": "PASSES / NOT READ BY ANY VERDICT",
         "reason": "True, and it is inert where it would matter. No compartment's verdict reads it: each founder "
                   "count comes from that compartment's own failure rate in a cohort. The prior is read only by "
                   "the operation's depth, which is a difference between two burdens and not a closure."},
        {"item": "No canine figure exists for drug concentration in the front of the eye",
         "grade": "PASSES / TRANSFERRED",
         "reason": "The proxy was named and searched. Voriconazole in five dogs reached 13-30% of plasma in "
                   "aqueous humour, and since the plasma figure is total while aqueous is protein-poor, the barrier "
                   "passes a small unbound molecule at roughly its free fraction. Carried as a ceiling, with the "
                   "direction written, and not applied to antibodies."},
        {"item": "The spinal site has no access figure",
         "grade": "PASSES / MEASURED, AND THE SITE WAS MISCLASSIFIED",
         "reason": "All four reported canine spinal tumours of this kind are extradural, which is outside the "
                   "barrier, and the dog with a primary low-grade one was clinically normal four years after "
                   "surgery with lomustine. The site needs no access figure because there is no barrier to cross; "
                   "the intradural half is a separate row and is in failing()."},
        {"item": "No canine measurement of how much of the innate killing radiation gives back",
         "grade": "PASSES / PRIOR WITH A SWEEP",
         "reason": "Radiation raised natural-killer cytotoxicity dose-dependently to about 80% at an "
                   "effector-to-target ratio of ten and increased homing in living dogs. How much of it carries to "
                   "this disease is a stated range, swept, reported on the face of the verdict, and switchable so "
                   "a test fails if the credit stops being consulted."},
        {"item": "The toxicity figures for most agents come from small cohorts",
         "grade": "PASSES / MEASURED, AT THE CHANCE-CONSTRAINED QUANTILE",
         "reason": "Each rate is read at the upper quantile of its own posterior, so a small denominator makes the "
                   "charge HARSHER rather than softer. A reduced dose is derived through a probit from the "
                   "measured full-dose point, never swept flat."},
        {"item": "A response rate over-states clearance",
         "grade": "PASSES / DERIVED, AND IT IS THE CORRECTION THIS LINE IS BUILT ON",
         "reason": "Measured here, not asserted: the model predicted 90% cleared where 46% of twelve dogs were "
                   "merely alive at one year. Every response-derived depth is scaled by 0.179 accordingly, which "
                   "reopened 387 cells. Re-raising it as an open caveat would be re-raising a correction that is "
                   "already applied and tested both ways."},
    ]


def census() -> dict:
    """One call that answers 'where does this line stand'."""
    table = closure.conjunction(_programme())
    return {"sites": sites.check_partition(),
            "routes": escapes.check()["routes"],
            "agents": agents.check(),
            "facts": evidence.census(),
            "conjunction": table["counts"],
            "survivable": table["survivable"],
            "tier_mix": table["tier_mix"],
            "failing": len(failing()),
            "wrongly_reported_as_gaps": len(wrongly_reported_as_gaps()),
            "neutralised_routes": escapes.neutralised_routes(),
            "calibration": closure.calibration()["largest_over_prediction"]}
