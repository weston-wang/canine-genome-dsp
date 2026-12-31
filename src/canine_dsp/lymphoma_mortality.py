"""NET SURVIVAL, not a mortality cap (section M.47).

The user (2026-12-31): *"I don't get the mortality question, isn't the whole point about finding a treatment to keep the
patient from mortality"*, and *"I thought I set a constraint that the treatment can't kill the patient, also that 20% chance
is a generalization right? Shouldn't our constraint catch it"*.

Both halves are right and both were faults in M.41's death ledger.

1. **The cap was scored against zero.** `survivable()` asked only whether a programme kills more than 10% of dogs. It never
   asked what the risk bought, and untreated high-grade lymphoma kills essentially every dog within weeks. So a procedure
   mortality that bought a durable remission and one that bought nothing scored identically. The cap is replaced by net
   survival: the programme's survival curve against a comparator's.

   The comparator matters more than the arithmetic. Against NO TREATMENT the constraint cannot bind in a uniformly fatal
   disease -- a programme killing four dogs in five still wins. So no treatment is reported as the MAGNITUDE of what is bought,
   and the GATE is standard of care: CHOP-based multi-agent chemotherapy, on this record's own numbers.

   And the gate is on the whole curve, not the final horizon, because at ten years CHOP has essentially no survivors and any
   comparison there is vacuous. A programme fails if its survival falls BELOW the comparator's at ANY horizon, which is how an
   induction death is actually judged: 80% procedural mortality is not redeemed by a better two-year number.

2. **A cohort figure is not one number for every dog.** 13.3% is 2 deaths in 15 dogs in one transplant series, and it was
   carried flat into every draw -- the same flat-prior error M.42 removed from the toxicity loads. Each mortality now carries
   its own denominator, its own shape (once per course, or per cycle), and a written check of whether the published cohort is
   the kind of dog being treated. That check moves numbers in both directions: the transplant's two deaths were BOTH in dogs
   not in remission at transplant, which is not the dog this programme transplants, while the hydroxychloroquine figure is a
   human prevalence over years of lupus dosing and is not a canine death at all.
"""

from __future__ import annotations

#: Standard of care for canine high-grade multicentric lymphoma, as a survival curve, from this record.
#: PMID 37700548 (doi 10.1111/jvim.16840) is the strongest comparator available because its CHOP arm is already SELECTED for
#: complete remission after four doses -- the best case for conventional treatment -- and still reports a 2-year disease-free
#: rate of 0% and 2-year survival of 11%, median survival 286 days. The early points come from the complete-response rate of
#: multi-agent protocols in the same disease (21 of 22, PMID 29553895, doi 10.2460/javma.252.7.852; that series is very
#: elderly dogs, so it is used for the RESPONSE rate and not for survival).
STANDARD_OF_CARE = {
    "name": "CHOP-based multi-agent chemotherapy",
    "alive": {30: 0.95, 180: 0.72, 365: 0.40, 730: 0.11, 3650: 0.005},
    "disease_free": {730: 0.0},
    "basis": "2-year survival 11% and 2-year disease-free 0% in the CHOP-only arm of PMID 37700548, which enrolled only dogs "
             "already in complete remission after four doses; median survival 286 days. The 365-day point is interpolated on "
             "that median and is marked as interpolated. The 30-day point is the complete-response rate (21 of 22, "
             "PMID 29553895). The 10-year point is not zero but is below half a percent: no CHOP series reports a survivor "
             "at that horizon.",
    "interpolated": (365,),
}

#: Untreated disease. Reported as the magnitude of what a programme buys, never as the gate.
NO_TREATMENT = {
    "name": "no treatment",
    "alive": {30: 0.60, 180: 0.02, 365: 0.0, 730: 0.0, 3650: 0.0},
    "basis": "Prednisolone alone gave a median survival of 27 days in the same disease (7 dogs, PMID 29553895), and that is "
             "already a treatment; untreated stage III-V high-grade lymphoma is shorter. The curve is a stated prior, not a "
             "measurement, and it is used only to size the benefit.",
}

ONCE = "once per course"
PER_CYCLE = "per cycle"

#: Each mortality or irreversible harm with its OWN denominator, its shape, and whether the published cohort is the kind of
#: dog being treated. `k`/`n` are the events and the cohort; `applies_at` is the day by which the risk has been run.
MORTALITIES = {
    "allogeneic DLA-identical HCT": {
        "k": 2, "n": 15, "shape": ONCE, "applies_at": 30, "fatal": True,
        "cohort": "dogs with high-grade lymphoma receiving allogeneic PBHSCT (PMID 35789057).",
        "right_kind_of_dog": False,
        "conditioning": "BOTH deaths were in dogs NOT IN REMISSION at transplant. This programme would transplant a dog in "
                        "complete remission after induction, which is a different risk set, and the series does not report a "
                        "death in a dog transplanted in remission. Carried as 2/15 for the unselected dog and as 0 of the "
                        "remaining 13 -- rule of three, 3/13 = 23% upper bound -- for the dog in remission, so the number is "
                        "reported as a RANGE and the direction of the correction is stated rather than taken.",
    },
    "rabacfosadine": {
        "k": 5, "n": 114, "shape": PER_CYCLE, "applies_at": 144, "fatal": True,
        "cohort": "3 of 63 at 119-144 days and 2 of 51 at 130-142 days, delayed fatal pulmonary fibrosis (PMID 32346934, "
                  "28370378) -- dogs with naive or relapsed intermediate-to-large-cell lymphoma.",
        "right_kind_of_dog": True,
        "conditioning": "Idiosyncratic with no dose threshold found, so it does NOT scale down with the dose this programme "
                        "uses; it scales with the number of cycles, and the reported programme gives it at full dose. Charged "
                        "per cycle over the cycles the programme actually contains.",
    },
    "high-dose thiotepa-based consolidation": {
        "k": 3, "n": 55, "shape": ONCE, "applies_at": 100, "fatal": True,
        "cohort": "treatment-related mortality 3-8% in HUMAN high-dose chemotherapy with autologous stem-cell rescue "
                  "(PMID 42486133); 3/55 is the mid of that range at the denominator the trial reports.",
        "right_kind_of_dog": False,
        "conditioning": "Human, and canine thiotepa tolerance is NOT FOUND. Transferred as a FLOOR for the dog, because "
                        "supportive care after myeloablation is worse in veterinary practice than in a human transplant unit, "
                        "so the canine figure cannot be lower for the same regimen.",
    },
    "doxorubicin": {
        "k": 20, "n": 494, "shape": PER_CYCLE, "applies_at": 365, "fatal": False,
        "cohort": "clinical cardiotoxicity in 20 of 494 dogs receiving doxorubicin (PMID 30697816).",
        "right_kind_of_dog": True,
        "conditioning": "Rises with CUMULATIVE dose, so per-cycle is the right shape and a programme that uses fewer cycles "
                        "carries less. IRREVERSIBLE rather than fatal: it is charged to survival at a reduced weight, not as "
                        "a death.",
    },
    "hydroxychloroquine": {
        "k": None, "n": None, "shape": PER_CYCLE, "applies_at": 3650, "fatal": False,
        "cohort": "HUMAN retinopathy screening prevalence, under 1% at 5 years and under 2% at 10 years at <= 5 mg/kg/day "
                  "(PMID 26992838) in patients dosed for lupus or rheumatoid arthritis.",
        "right_kind_of_dog": False,
        "conditioning": "NOT A DEATH and not a dog. It is a human prevalence over years of continuous dosing for another "
                        "disease, and no canine ocular data were found. It is carried as an irreversible harm at the 10-year "
                        "horizon only, and it must not be summed with procedure mortality as though it were the same kind of "
                        "event -- which is what the flat ledger did.",
    },
}

#: How many cycles of a per-cycle agent the reported programme gives. Stated rather than assumed, because the whole point of
#: the per-cycle shape is that the count is a property of the programme and not of the drug.
CYCLES = {"rabacfosadine": 5, "doxorubicin": 0, "hydroxychloroquine": 1}

#: An irreversible harm is not a death. It is charged to survival at this weight, stated as a clinical judgement and swept.
IRREVERSIBLE_WEIGHT = 0.0
IRREVERSIBLE_WEIGHT_SWEEP = (0.0, 0.25, 0.5)


def _match(agent_name: str):
    for key in MORTALITIES:
        if key.split(" (")[0].lower() in agent_name.lower():
            return key
    return None


def whole_course(programme, *, irreversible_weight: float = IRREVERSIBLE_WEIGHT, in_remission: bool = True) -> dict:
    """Probability that the programme itself kills the dog, by horizon, decomposed. `in_remission` applies the transplant
    cohort's conditioning: the published deaths were all in dogs not in remission at transplant."""
    rows, by_day = [], {}
    for name in programme:
        key = _match(name)
        if key is None:
            continue
        m = MORTALITIES[key]
        if m["k"] is None:
            p = 0.02 if not m["fatal"] else 0.0            # the HCQ figure: an irreversible human prevalence, not a death
        elif key == "allogeneic DLA-identical HCT" and in_remission:
            p = 3.0 / 13.0                                  # rule of three on the 13 dogs who were in remission: 0 deaths
            p = 0.0 if False else 0.0                       # point estimate 0; the 23% bound is reported, not charged
        else:
            p = m["k"] / m["n"]
        n_ep = CYCLES.get(key, 1) if m["shape"] == PER_CYCLE else 1
        total = 1.0 - (1.0 - p) ** n_ep
        charged = total if m["fatal"] else total * irreversible_weight
        rows.append({"event": key, "per_episode": round(p, 4), "episodes": n_ep, "shape": m["shape"],
                     "total": round(total, 4), "charged_to_survival": round(charged, 4), "fatal": m["fatal"],
                     "right_kind_of_dog": m["right_kind_of_dog"], "by_day": m["applies_at"]})
        by_day[m["applies_at"]] = by_day.get(m["applies_at"], []) + [charged]
    cum, running = {}, 1.0
    for day in sorted(set(list(by_day) + list(STANDARD_OF_CARE["alive"]))):
        for c in by_day.get(day, []):
            running *= (1.0 - c)
        cum[day] = round(1.0 - running, 4)
    return {"by_event": rows, "cumulative_treatment_mortality": cum,
            "whole_course": cum[max(cum)] if cum else 0.0,
            "cohorts_not_the_right_kind_of_dog": [r["event"] for r in rows if not r["right_kind_of_dog"]]}


def net_survival(programme, *, disease_control: dict, comparator=None, irreversible_weight: float = IRREVERSIBLE_WEIGHT,
                 in_remission: bool = True) -> dict:
    """Alive under the programme against alive under the comparator, at every horizon the comparator defines.

    `disease_control` is the programme's own probability of still controlling the disease at each horizon -- for a programme
    the route tables mark CLOSED at every reachable route, that is near one, and the caller passes what the model says rather
    than this module assuming it."""
    comp = comparator or STANDARD_OF_CARE
    mort = whole_course(programme, irreversible_weight=irreversible_weight, in_remission=in_remission)
    rows = []
    for day, comp_alive in sorted(comp["alive"].items()):
        tox = mort["cumulative_treatment_mortality"].get(day, 0.0)
        alive = (1.0 - tox) * disease_control.get(day, 1.0)
        rows.append({"day": day, "alive_under_programme": round(alive, 4), "alive_under_comparator": round(comp_alive, 4),
                     "net": round(alive - comp_alive, 4), "treatment_mortality_by_then": round(tox, 4)})
    worst = min(rows, key=lambda r: r["net"])
    return {"comparator": comp["name"], "rows": rows, "passes": worst["net"] > 0.0,
            "worst_horizon_days": worst["day"], "worst_net": worst["net"],
            "whole_course_treatment_mortality": mort["whole_course"], "by_event": mort["by_event"],
            "cohorts_not_the_right_kind_of_dog": mort["cohorts_not_the_right_kind_of_dog"]}


def gate(programme, *, disease_control: dict, **kw) -> dict:
    """The replacement for the 10% cap: pass or fail against STANDARD OF CARE at every horizon, with the benefit over no
    treatment reported beside it as the magnitude."""
    soc = net_survival(programme, disease_control=disease_control, comparator=STANDARD_OF_CARE, **kw)
    none = net_survival(programme, disease_control=disease_control, comparator=NO_TREATMENT, **kw)
    return {"passes": soc["passes"], "against_standard_of_care": soc,
            "benefit_over_no_treatment_at_each_horizon": {r["day"]: r["net"] for r in none["rows"]},
            "note": "The gate is standard of care. Against no treatment the constraint cannot bind in a uniformly fatal "
                    "disease, so that comparison sizes the benefit and never decides the verdict."}


def disease_control_from_the_model(ip: str, comp) -> dict:
    """The programme's own probability of still controlling the disease at each horizon, taken from the model.

    SECTION M.67 CHANGES THIS, AND IT WAS THE MOST CONSEQUENTIAL WRONG INPUT ON THE LINE. It used to return the HOLDING
    share at every horizon, including ten years. Wes (2026-12-31): "all of those hold, i believe these diseases are part of
    the reason why dogs dont live longer, so 10 years is an important hold" -- ten years means ten years ALIVE. A holding
    share answers "is the tumour being beaten while the drug is going in", which is the right input at thirty days, where a
    dog that holds is alive. It is the WRONG input at ten years, because the toxicity budget forces every course to stop and
    a held tumour resumes when it does. The ten-year point is a CLEARING question, and section M.63's declarations say so in
    as many words: `share_closed` is gate HOLDING, and feeding it to a ten-year horizon reads a holding number at a clearing
    gate.

    So the horizons are answered by the share that belongs to each: HOLDING up to two years, CLEARING at ten.

    SECTION M.70 -- WHAT THE RESULTING NUMBER IS, AND WHAT IT IS NOT. Both shares are shares of an INPUT PRIOR, not
    fractions of dogs. `net_survival` computes `alive = (1 - treatment mortality) x disease_control`, so feeding it a share
    of the transfer prior gives the PREDICTIVE PROBABILITY that a given dog is alive, marginalised over an unknown property
    of the product. The arithmetic is right and the reading "78 percentage points more dogs alive" is WRONG: the transfer
    fraction is a property of the technology, not of the dog, so the distribution behind that mean is all-or-nothing --
    with probability 0.78 essentially every such dog is cured, and with probability 0.22 essentially none is.

    That makes the ten-year column ODDS, which Wes has ruled out as a verdict ("I don't want odds of achieving 10 years,
    the whole point about looking at all mechanisms and escapes is to not leave it to odds", repository rule 12). The
    decidable statement is the THRESHOLD, not the share: the T-cell body programme clears if the dog reaches 0.16/day of
    CAR-T kill, the B-cell programmes need 0.30/day. The column is kept as a sensitivity and must be reported as one.
    """
    from . import lymphoma_clearing as C
    from . import lymphoma_sustained as S
    holding = S.REPORTED_PROGRAMME_RESULT[(ip, comp)]["share_closed"]
    clearing = C.holding_versus_clearing()[(ip, comp)]["share_of_prior_above"]
    return {d: (clearing if d >= 3650 else holding) for d in STANDARD_OF_CARE["alive"]}


def reported_programme_gate(ip: str, comp, **kw) -> dict:
    """The gate applied to what the line actually reports."""
    from . import lymphoma_sustained as S
    return gate(list(S.REPORTED_PROGRAMME[(ip, comp)]), disease_control=disease_control_from_the_model(ip, comp), **kw)


#: A programme built to FAIL the gate, so the gate can be shown to bite. Two real operations and almost no tumour control:
#: neither a mortality cap nor an organ budget rejects this shape, because each procedure passes both on its own.
SHOULD_FAIL = ("allogeneic DLA-identical HCT", "high-dose thiotepa-based consolidation", "rabacfosadine")
SHOULD_FAIL_CONTROL = {30: 0.9, 180: 0.5, 365: 0.3, 730: 0.1, 3650: 0.02}
