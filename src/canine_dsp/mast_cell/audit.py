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


#: The programme this line reports, after the net-survival gate. The three agents the model reads as inert are
#: KEPT, with the reason stated, and the reason is not sentiment: the radiation's depth is derived from recurrence
#: measured in THIS disease in dogs (3 of 45 irradiated beds against 9 of 49 unirradiated), while the agent that
#: makes it look inert carries a transfer from another tumour against a comparator that is a stated prior. Rule 14
#: prefers the measurement in the compartment at issue over an inference into it, so dropping the measured agent
#: because a transferred one reads deeper is backwards. The virus is a different case and is marked as such.
REPORTED_PROGRAMME = {
    "excision": 1.0,
    "bed_radiation": 0.5,
    "node_radiation": 0.25,
    "natural_killer_cells": 1.0,
    "checkpoint_antibody": 1.0,
    "kit_antibody": 1.0,
}

#: Evaluated, in the catalogue, and deliberately NOT in the reported programme, each with its reason.
CARRIED_BUT_NOT_REPORTED = {
    "virus": "The two-gate search adds it while 42 cells are still open and never revisits it; with the innate arm "
             "in place it changes no cell and no horizon. Its 5-of-6 complete responses are the strongest-looking "
             "number in the catalogue and the weakest-supported (uncontrolled, six dogs), so an inert agent on "
             "that evidence is a course of treatment for nothing.",
    "lomustine": "Contributes NO kill to the computed model at any dose and carries the largest single mortality "
                 "charge on the line (7 of 179 put down for liver failure). Removing it took the gate from failing "
                 "three comparators to failing one, and the ten-year net against the hardest comparator from "
                 "+0.0148 to +0.0368.",
    "vinblastine": "Response-derived, so its depth is cut by the outcome calibration, while its marrow load is "
                   "measured at full strength. It cannot pay for itself once mortality is in the same calculation.",
    "masitinib and toceranib": "Same shape as vinblastine. The kinase arm's depth is a blend over a stratum and "
                               "survives the calibration no better.",
}


def what_the_net_survival_gate_changed() -> dict:
    """The faults building the gate exposed, each with the number it moved. None was found by reading the record."""
    return {
        "the operation was credited twice": {
            "what": "Every founder count is read off failures AFTER a complete excision, and the excision's six "
                    "logs were then applied on top of them.",
            "direction": "flattering",
            "what_it_did": "The bed closed on the operation alone, which made the radiation read inert although "
                           "the measured recurrence rate falls from 9 of 49 to 3 of 45 when a bed is irradiated.",
            "now": "The operation contributes no kill and `score` REFUSES a programme that lacks it, rather than "
                   "reading a post-excision burden for a dog that never had the operation.",
        },
        "one anaesthetic for thirty-one": {
            "what": "A canine radiation course is given under general anaesthesia once per fraction, and the "
                    "cohort this line's radiation kill comes from used fifteen of them.",
            "direction": "flattering",
            "what_it_did": "A programme with an excision and two radiation plans was charged one anaesthetic.",
            "now": "Derived from the programme's own procedures, so it cannot fall out of step with the agents.",
        },
        "a whole-course death compounded over its own cycles": {
            "what": "A seven-in-179 whole-course liver-failure death was raised to the power of four cycles.",
            "direction": "against the programme",
            "what_it_did": "3.9% became 22.4% and every programme failed every horizon, which looks like a "
                           "finding and is a bug. Audit the inputs that run against the programme too.",
            "now": "The rule lives in ONE place, `harm.charge_over_episodes`, called by the organ budget and the "
                   "mortality ledger alike.",
        },
        "a cut dose bought tolerance and no mortality relief": {
            "what": "The organ budget read a reduced dose through a probit; the mortality ledger did not.",
            "direction": "against the programme",
            "what_it_did": "Lomustine at a quarter dose carried its full-dose death rate.",
            "now": "Both read the same probit.",
        },
    }


def net_survival_census() -> dict:
    """Where the line stands under BOTH gates, computed, never stored."""
    from . import mortality
    p = dict(REPORTED_PROGRAMME)
    r = mortality.across_the_comparators(p)
    n = mortality.net_survival(p)
    return {"programme": p,
            "share_cleared": n["share_cleared"],
            "whole_course_treatment_mortality": n["whole_course_treatment_mortality"],
            "anaesthetics": n["anaesthetics"]["anaesthetics"],
            "passes_every_comparator": r["passes_everywhere"],
            "net_at_each_horizon_against_the_hardest": [(h["days"], h["net"]) for h in n["horizons"]],
            "fails_against": r["fails_against"],
            "load_bearing": mortality.agents_that_are_not_load_bearing(p)}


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


def routes_that_only_weaken() -> dict:
    """Which routes weaken an agent rather than removing it, which still remove it, and what that decided.

    A route in this table strikes out every agent of every class it defeats. That is right for a SPATIAL mechanism
    -- a cell outside the field is not partly irradiated -- and wrong for a QUANTITATIVE one: a pump lowers the
    concentration inside the cell and leaves the target in place, a barrier lowers it behind the barrier, and a
    stratum describes a dog in whom the measured response was lower rather than absent. An all-or-nothing wiring is
    also what makes a class read as unable to close at any dose, so it decides this line's structural claim.

    Three attenuations are derivable from what is already recorded, and each is a CORRECTION OF A DOUBLE CHARGE
    rather than a credit. The rest of the table stays all-or-nothing, which is the harsher reading, and this
    function names every one of them so the residue is visible rather than implied.
    """
    from . import closure as closure_module
    from .escapes import ESCAPES
    from .evidence import fact
    weakening, still_whole = [], []
    for key, e in ESCAPES.items():
        if e.level in closure_module.NOT_KILL_LEVELS or not e.defeats:
            continue
        attenuated = dict(e.leaves_behind)
        for cls in e.defeats:
            row = {"route": key, "level": e.level, "class": cls, "mechanism": e.mechanism}
            if cls in attenuated:
                f = fact(attenuated[cls])
                row.update({"leaves_behind": f.value, "grade": f.grade, "fact": attenuated[cls],
                            "why": f.note})
                weakening.append(row)
            else:
                still_whole.append(row)
    return {"weakening": weakening,
            "still_all_or_nothing": still_whole,
            "counts": {"class-route pairs that only weaken": len(weakening),
                       "class-route pairs still struck out whole": len(still_whole)},
            "why_the_rest_stay_whole": "No figure and no derivation stands behind an attenuation for them. A "
                                       "prevalence is not an attenuation: that 14 of 54 tumours carry a pump says "
                                       "how many dogs the route applies to, not how much drug the pump removes "
                                       "from a cell that has one. Leaving them whole over-charges, which is the "
                                       "safe direction, and it is stated rather than implied.",
            "what_it_changed": "The reported programme's marks do not move: 561 closed and 396 open either way, "
                               "worst cell 0.6671 to 0.6778. What it changed is the structural claim -- see "
                               "closure.the_structural_claim, where the route column for the innate cells, the "
                               "kinase inhibitors and vinblastine came out of the wiring rather than the depth."}


#: The three agents that can be added to the operation and the two radiation fields, which are fixed: the
#: operation because every burden in this model is measured after one, the fields because their depth comes from
#: bed recurrence rather than from a response rate.
THE_SYSTEMIC_ARM = ("natural_killer_cells", "checkpoint_antibody", "kit_antibody")
THE_FIXED_PART = {"excision": 1.0, "bed_radiation": 0.5, "node_radiation": 0.25}


def what_charging_the_innate_arm_changed() -> dict:
    """Every combination of the systemic arm under both gates, after the harm corrections of 2026-12-31.

    WHY THIS FUNCTION EXISTS. Until these corrections the agent this line's verdict rested on was charged NOTHING,
    in the organ budget and in the mortality ledger alike, because no figure had been sought for it. A missing
    charge is a charge of zero, the most flattering value available. The figures were in the paper already cited
    for its kill -- toxicity was that trial's primary endpoint, graded prospectively and reported dog by dog.

    WHAT THE TABLE SHOWS, and it reverses the reported answer. Every programme with a systemic arm now fails a
    gate. The only one that passes both passes BY NOT TREATING THE BODY: it reaches 565 of the cells not at all,
    which is why the two kinds of empty cell had to be told apart first. Read with one mark for both, that row
    would show 42 open against 396 and look like the best answer in the table.
    """
    import itertools

    from . import mortality
    rows = []
    for r in range(len(THE_SYSTEMIC_ARM) + 1):
        for combo in itertools.combinations(THE_SYSTEMIC_ARM, r):
            programme = dict(THE_FIXED_PART, **{k: 1.0 for k in combo})
            c = closure.conjunction(programme)
            s = closure.survivable(programme)
            n = mortality.net_survival(programme)
            rows.append({
                "added": combo,
                "worst_cell": round(min((x[2] for x in c["open"]), default=float("nan")), 4),
                "open": c["counts"][closure.OPEN],
                "cells_no_agent_reaches": (c["counts"][closure.NOTHING_REACHES]
                                           + c["counts"][closure.NOT_REACHABLE]),
                "treatment_mortality": round(n["whole_course_treatment_mortality"], 4),
                "mortality_gate": n["passes"],
                "organ_budget": s["passes"],
                "over_budget": {k: round(v, 3) for k, v in s["totals"].items()
                                if v > evidence.value("whole_course_organ_budget")},
                "passes_both": bool(n["passes"] and s["passes"]),
            })
    passing = [r for r in rows if r["passes_both"]]
    return {"rows": rows,
            "programmes_that_pass_both_gates": [r["added"] for r in passing],
            "the_only_passing_programme_has_no_systemic_arm":
                all(not r["added"] for r in passing),
            "cells_it_does_not_reach": max((r["cells_no_agent_reaches"] for r in passing), default=0),
            "reading": "Every programme with a systemic arm fails a gate. The one that passes both reaches %d "
                       "cells not at all, so it passes by not treating the body rather than by treating it "
                       "safely." % max((r["cells_no_agent_reaches"] for r in passing), default=0)}


# =====================================================================================================================
# HOW MANY AGENTS COST NOTHING, as a count. Written after four of them turned out to carry a kill and no harm at all,
# with every missing figure sitting in a paper this catalogue already cited -- in one case the same table as the kill,
# in a trial whose PRIMARY ENDPOINT was toxicity. The count is the finding: agent by agent it reads as an oversight,
# counted it reads as a property of how the catalogue was built.
# =====================================================================================================================


def how_many_agents_cost_nothing() -> dict:
    """The unpriced-harm count over the whole catalogue, and what the four repairs changed."""
    from .agents import AGENTS
    from . import closure, harm
    from .evidence import fact
    # SCOPE IS EVERY AGENT THAT REACHES A VERDICT, not every agent carrying a kill. An ARRESTING agent credited
    # with zero kill would be invisible to a kill-keyed count -- which is precisely the hole, since arrest is
    # carried here in a kill term whose share is set on no agent, so an arrest agent's kill IS zero by
    # construction. So the set is: anything with a kill, anything declaring reach into a compartment, and anything
    # named in a reported programme, whatever its kill.
    carries_a_kill = {k: a for k, a in AGENTS.items()
                      if closure._log_kill(a) > 0.0 or a.reaches or k in REPORTED_PROGRAMME}
    charged = {k for k, a in AGENTS.items() if a.harm_agent and any(h.agent == a.harm_agent for h in harm._LEDGER)}
    assumed = {k for k, a in AGENTS.items() if a.kill_is_assumed}
    # Which of the charged ones are charged on a class assumption rather than a count in a dog.
    on_an_assumption = set()
    for k, a in AGENTS.items():
        if not a.harm_agent:
            continue
        for h in harm._LEDGER:
            if h.agent == a.harm_agent and fact(h.fact_name).grade == "CONVENTION":
                on_an_assumption.add(k)
    return {
        "agents_in_the_catalogue": len(AGENTS),
        "agents_carrying_a_kill": len(carries_a_kill),
        "of_those_now_charged_a_harm": len([k for k in carries_a_kill if k in charged]),
        "of_those_still_charged_nothing_and_not_excused": sorted(
            k for k in carries_a_kill if k not in charged and k not in harm.UNCHARGED_ON_PURPOSE),
        "charged_nothing_but_excused_with_a_stated_reason": {
            k: harm.UNCHARGED_ON_PURPOSE[k] for k in sorted(carries_a_kill)
            if k not in charged and k in harm.UNCHARGED_ON_PURPOSE},
        "scope": "every agent with a kill, with declared reach, or named in a reported programme -- so an "
                 "arresting agent whose kill reads as zero is inside the count rather than invisible to it",
        "agents_whose_kill_reads_as_zero_but_are_still_counted": sorted(
            k for k, a in carries_a_kill.items() if closure._log_kill(a) <= 0.0),
        "charged_on_a_class_assumption_not_a_count": sorted(on_an_assumption),
        "kill_is_assumed_so_never_enters_a_closure": sorted(assumed),
        "repaired_on_2026_12_31": {
            "natural_killer_cells": "0 of 10 deaths, 2 of 10 needing debridement, 1 of 10 grade 3 cytokine event -- "
                                    "Canter 2017, whose PRIMARY ENDPOINT was toxicity, already cited for the kill",
            "kit_antibody": "Tables 2a and 2b of London 2017, already cited for the kill: 2 of 7 grade 3 marrow, "
                            "2 of 7 grade 3 liver, 0 of 13 deaths -- and the same paper caps the schedule at ONE dose",
            "chlorambucil": "'No toxicity was detected' in 21 dogs -- Taylor 2009, already cited for the kill",
            "virus": "'well tolerated, with minor transitory side effects' in 6 dogs -- Ilyinskaya 2018, same",
            "imatinib": "the one paper that yielded no event count, so it takes the class assumption at the "
                        "tolerated dose, which is harsher than every measured rate here"},
        "what_the_count_says": "Four of the catalogue's kill-carrying agents were charged nothing at all, two of "
                               "them in the reported programme, and every figure was already inside a cited source. "
                               "An absent harm reads as a safe agent rather than as a missing number, which is why "
                               "no reference check caught it: each citation existed and was on topic, and only half "
                               "of each was read.",
        "two_schedules_were_also_wrong": "Reading the harm half fixed the DOSING of two agents: the antibody ran "
                                         "6 cycles over 168 days against a maximum tolerated dose of one dose, and "
                                         "imatinib ran 180 days against a trial that dosed for one to nine weeks. "
                                         "A harm table is where a schedule gets checked, so skipping it leaves the "
                                         "schedule unchecked too."}


# =====================================================================================================================
# WHERE EACH AGENT'S SCHEDULE CAME FROM. The firewall exempts `cycles=` and `days=` from the no-literals rule, on the
# stated grounds that "these come from the protocol as published". For the anti-KIT antibody that was FALSE: six
# cycles over 168 days, against a source whose maximum tolerated dose is one dose. For imatinib it was false too:
# 180 days against a trial that dosed for one to nine weeks. An exemption whose justification is never checked is
# not an exemption, it is a blind spot -- so each schedule now names the source that states it, or says plainly
# that no source was read for it.
# =====================================================================================================================

#: agent -> (source key, what that source's protocol says). An empty source means NOT CONFIRMED against any paper.
SCHEDULE_PROVENANCE = {
    "kit_antibody": ("london2017", "maximum tolerated dose 10 mg/kg as a SINGLE dose; anti-drug antibodies in 11 of "
                                   "12 dogs within three weeks make a second dose both neutralised and the "
                                   "dose-limiting toxicity. Corrected 2026-12-31 from 6 cycles over 168 days."),
    "imatinib": ("isotani2008", "10 mg/kg daily for ONE TO NINE WEEKS, so 63 days is the longest the trial dosed. "
                                "Corrected 2026-12-31 from 180 days."),
    "virus": ("ilyinskaya2018", "two or more applications weekly or biweekly, so four over eight weeks is inside "
                                "what was given."),
    "chlorambucil": ("", "NOT CONFIRMED. 180 days exceeds the cohort's own 140-day median survival, so the course "
                         "as modelled outlasts the dogs it was measured in."),
    "toceranib": ("", "NOT CONFIRMED. 6 cycles over 180 days; the blinded phase of its trial was six WEEKS."),
    "masitinib": ("", "NOT CONFIRMED. Shares 6/180 with toceranib and chlorambucil, which is the signature of a "
                      "default rather than a protocol."),
    "checkpoint_antibody": ("chon2026", "CONFIRMED, and the 'shared default' hypothesis was wrong for this one: "
                                        "the published protocol is 6 mg/kg every 28 days, so six cycles over 168 "
                                        "days is exactly it. Its harm is charged too, at the trial's own 3 of 51 "
                                        "serious events (anaphylaxis, hypotension or tumour haemorrhage)."),
    "phagocyte_checkpoint_blocker": ("", "NOT CONFIRMED, and inert: this agent's kill is assumed and swept, so it "
                                         "never enters a closure."),
    "prednisolone": ("", "NOT CONFIRMED. 14 days, while the cohort it is measured in gave it alongside chlorambucil "
                         "for months."),
    "lomustine": ("", "NOT CONFIRMED. 4 cycles over 84 days is a conventional canine lomustine course."),
    "vinblastine": ("", "NOT CONFIRMED. 4 cycles over 84 days, likewise conventional."),
    "chaperone_inhibitor": ("", "NOT CONFIRMED, and inert: kill assumed and swept."),
    "natural_killer_cells": ("canter2017", "the transfer and its interleukin-2 given once over the trial's window."),
    "injected_agent": ("deridder2021", "a single intratumoral treatment, which is what the randomised trial gave."),
    "electrochemotherapy": ("", "NOT CONFIRMED. One session over 28 days."),
    "cytokine_local": ("", "NOT CONFIRMED."),
    "excision": ("", "one operation; not a protocol figure."),
    "node_removal": ("", "one operation; not a protocol figure."),
    "bed_radiation": ("poirier2006", "the fraction count behind the kill, one anaesthetic per fraction."),
    "bcl2_blocker": ("", "NOT CONFIRMED, and inert: this agent's kill is assumed and swept, so it never enters a "
                         "closure."),
    "coarse_radiation": ("poirier2006", "the fraction count behind the kill, one anaesthetic per fraction."),
    "node_radiation": ("poirier2006", "same plan."),
    "ocular_radiation": ("poirier2006", "same plan."),
    "spinal_radiation": ("poirier2006", "same plan."),
}


def where_each_schedule_came_from() -> dict:
    """How many agents' schedules are confirmed against a paper, and which are not."""
    from .agents import AGENTS
    from .sources import SOURCES
    missing = sorted(k for k in AGENTS if k not in SCHEDULE_PROVENANCE)
    confirmed, unconfirmed = [], []
    for key, (src, _what) in sorted(SCHEDULE_PROVENANCE.items()):
        if src:
            assert src in SOURCES, "schedule for %s cites unknown source %r" % (key, src)
            confirmed.append(key)
        else:
            unconfirmed.append(key)
    # Which of the unconfirmed ones can still move a verdict: in a reported programme, or carrying a real kill.
    from . import closure
    live = [k for k in unconfirmed if k in REPORTED_PROGRAMME
            or (k in AGENTS and not AGENTS[k].kill_is_assumed and closure._log_kill(AGENTS[k]) > 0.0)]
    return {"agents": len(AGENTS), "no_entry_at_all": missing,
            "confirmed_against_a_paper": confirmed, "not_confirmed": unconfirmed,
            "not_confirmed_and_still_able_to_move_a_verdict": sorted(live),
            "two_were_wrong_and_both_flattered_the_programme":
                {"kit_antibody": "6 cycles over 168 days against a one-dose maximum tolerated dose",
                 "imatinib": "180 days against a trial that dosed for one to nine weeks"},
            "why_this_is_not_an_absence_of_demonstration": "A schedule with no source is a NUMBER WITH NO BASIS, "
                                                           "which is one of the two things this project counts as "
                                                           "genuinely open. It is not 'undemonstrated in dogs': the "
                                                           "protocols exist and were simply not read.",
            "what_the_pattern_looks_like": "Four agents share 6 cycles over 180 or 168 days. A schedule repeated "
                                           "across unrelated drug classes is a default, not a protocol, and the "
                                           "firewall cannot see it because `cycles=` and `days=` are exempt from "
                                           "the no-literals rule on the grounds that they come from a protocol."}


def agents_sharing_one_measurement(programme: dict = None) -> dict:
    """Do any two agents in a programme trace their DEPTH to a single measurement, and if so, are they added?

    Kills combine as (sum k^q)^(1/q), so two agents reading one derivation would state one measurement twice. The
    check has to run on the code path rather than on the declared fields, because `closure._log_kill` branches on
    treatment class before it ever reads an agent's outcome facts: an operation returns zero, radiation returns a
    single shared derivation, and the transferred cells come from a swept cache. Auditing the three fact fields
    alone reports four of the six reported agents as carrying no provenance at all, which is the enumerate-the-
    fields lesson this project already recorded.

    WHAT IT FINDS HERE, and the answer is not a double count. Both radiation agents read
    `kinetics.radiation_log_kill_on_a_bed()`, one function, derived from 3 of 45 irradiated beds against 7 of 30
    left with a steroid. They are not summed, for a structural reason: the model takes ONE KILL PER CLASS, the
    maximum within the class, and both are class `radiation`. So in any compartment where both reach, the shared
    figure is counted once. In this programme they never meet at all, because the bed field reaches primary and
    bed while the node field reaches node and basin.

    What IS undeclared is the other half, and it is a compartment transfer rather than a compound one: a depth
    DERIVED ON A BED is applied at a node with nothing written about the move. Its direction is at least knowable
    from the derivation's own caveat -- the figure is small because the bed it was measured on already held very
    few cells, so carrying it to a compartment that holds more UNDERSTATES what radiation does there. It errs
    against the programme, which is why it is recorded here rather than corrected.
    """
    from . import closure, kinetics
    from .agents import AGENTS

    prog = dict(programme if programme is not None else REPORTED_PROGRAMME)
    live = sorted(k for k, d in prog.items() if d > 0)

    # Where each agent's depth actually comes from, named by the code path rather than by a field.
    def provenance(key: str) -> str:
        cls = AGENTS[key].treatment_class
        if cls in ("surgery", "node_surgery"):
            return "none: an operation contributes no kill here, because every founder count is read AFTER it"
        if cls == "radiation":
            return "kinetics.radiation_log_kill_on_a_bed"
        if cls == "innate_cells":
            return "Agent.outcome_derived_log_kill, swept through the scale cache"
        # KEY ON THE MEASUREMENT, NOT ON THE CODE PATH. The first version grouped every response-derived agent
        # under one label and reported the checkpoint antibody and the anti-KIT antibody as sharing a measurement.
        # They share a FUNCTION; they read different trials (chon2026 and london2017). A check that cries wolf on
        # the reported programme is worse than none, so the provenance string carries the sources themselves.
        from .evidence import fact as _fact
        srcs = set()
        a = AGENTS[key]
        for f in ("complete_response_fact", "partial_or_overall_fact", "stable_fact"):
            name = getattr(a, f, None)
            if not name:
                continue
            try:
                srcs.update(_fact(name).sources or ())
            except Exception:
                srcs.add("<unreadable:%s>" % name)
        return "Agent.log_kill on %s" % (", ".join(sorted(srcs)) if srcs else "NO SOURCE")

    by_prov: dict = {}
    for k in live:
        by_prov.setdefault(provenance(k), []).append(k)

    shared = {p: sorted(v) for p, v in by_prov.items() if len(v) > 1 and not p.startswith("none")}

    # For each shared derivation, does the model ever ADD the two, or does one-kill-per-class take the max?
    verdicts = {}
    for prov, keys in sorted(shared.items()):
        classes = sorted({AGENTS[k].treatment_class for k in keys})
        overlap = sorted(set.intersection(*[set(AGENTS[k].reaches) for k in keys]))
        verdicts[prov] = {
            "agents": keys,
            "classes": classes,
            "one_class_so_the_model_takes_the_max": len(classes) == 1,
            "compartments_where_both_reach": overlap,
            "counted_twice": bool(overlap) and len(classes) > 1,
        }

    return {
        "programme": live,
        "depth_provenance": {k: provenance(k) for k in live},
        "derivations_read_by_more_than_one_agent": verdicts,
        "any_measurement_counted_twice": any(v["counted_twice"] for v in verdicts.values()),
        "the_undeclared_transfer_that_remains": (
            "kinetics.radiation_log_kill_on_a_bed is derived on a BED and applied at the NODE with no written "
            "comparison. Direction is knowable from the derivation's own caveat: the figure is small because the "
            "bed already held very few cells, so applying it where more cells sit understates radiation. It errs "
            "against the programme." if "kinetics.radiation_log_kill_on_a_bed" in shared else ""),
        "the_shared_value": (kinetics.radiation_log_kill_on_a_bed()["log_kill"]
                             if any(AGENTS[k].treatment_class == "radiation" for k in live) else None),
        "fields_this_check_does_not_read": sorted(
            f for f in ("cycles", "days", "harm_agent", "kill_is_assumed", "note") ),
    }
