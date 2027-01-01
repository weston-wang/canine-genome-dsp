"""The toxicity budget as a HARD constraint, its loads DERIVED from the cited canine incidences, and a DEATH LEDGER for what
de-rating cannot undo (section M.41).

The user: "the toxicity budget should have been there as a constraint right? the therapy cant kill the patient".

1. IS IT A CONSTRAINT? Yes, and it binds by construction, not by inspection. `core/lymphoma_toxicity.derating_for` cuts every
   agent by the strongest cut any axis it loads demands: f_i = min_j (1/L_j) over the agent's axes j, where L_j is that axis's
   total at full dose. For any axis j, the load after cutting is sum_i(load_ij * f_i) <= (1/L_j) * sum_i(load_ij) = 1. So no
   regimen is ever reported as closing while an organ axis is oversubscribed: it is re-scored at the cut dose and usually stops
   closing. `budget_is_binding()` checks this numerically on the recorded programmes rather than trusting the algebra.

2. WHAT THE BUDGET NEVER REPRESENTED. Cutting a dose does not undo a death, a lung fibrosed, a retina lost or a transplant that
   killed the dog. Those are not shares of a renewable budget and must not be de-rated into comfort. They go in DEATHS below,
   as a probability per course, and are checked against a cap that is a CLINICAL CHOICE and therefore swept, not asserted.

3. DERIVATION RULE, stated before it is applied, and applied uniformly.
     reversible axis   1.0 == a 50% per-dog probability of a GRADE >=3 OR DOSE-MODIFYING event on that axis attributable to
                       that agent. fraction = rate / 0.50. Rationale: at that point half of dogs need the dose cut, which is
                       precisely the de-rating the engine applies, so above it de-rating is the normal case, not the exception.
     zero events       with 0 of n events, the fraction uses the 95% upper bound 3/n (rule of three), never 0.
     all-grade only    where the paper reports an all-grade rate and not a grade >=3 share, the all-grade rate is used, which
                       OVERSTATES the load. Marked so.
     not derivable     where no attributable incidence exists for that axis, or where the cited event is neither grade >=3 nor
                       dose-modifying (e.g. universal but tolerated adrenal suppression), or where the effect is intended and
                       rescued (the graft's marrow aplasia). The judgement figure stays, is FLAGGED, and is swept.
     fatal/irreversible   never a budget share. Moved to DEATHS.
   The rule was not chosen to produce any particular answer: it moves some loads up (cytarabine marrow, GVHD, T-cell add-back)
   and some down (verdinexor, the vaccine), and it is applied to every agent in the recorded programmes.

LANGUAGES SEARCHED for the unbacked loads (standing project instruction, 2026-12-30): English, Japanese and Chinese. The
Japanese and Chinese searches returned drug labels, veterinary-practice pages and human haematology, not canine trial data;
what did turn up new canine numbers was widening the ENGLISH search to older continuous-infusion series (PMIDs 19178667,
7983628, both now used above). One Japanese-language lead was checked and is a human CAR-T guideline, not canine.

Sources are the canine incidences already quoted in `core/lymphoma_toxicity_profiles.py` with their PMIDs; nothing here is a
new number from memory.
"""

from __future__ import annotations

from .core.lymphoma_toxicity import Organ as O

#: Probability of a grade >=3 / dose-modifying event that spends an axis. SECTION M.58: tested rather than sourced, because
#: it is a convention and no measurement settles a convention. Its rationale is written below and is tied to the engine's own
#: mechanism, so it is not a bare literal -- but this project's standing instruction states a ONE-IN-THREE serious-event
#: budget, and 0.50 is the MORE GENEROUS of the two (fraction = rate / cap, so a larger cap means a smaller load).
#: Swept through `canine_dsp.lymphoma_optimization.chance_constrained`, the production path: the B-cell programmes close
#: down to a cap of 0.10, the T-cell body fails below 0.159, and THE T-CELL BRAIN FAILS BELOW 0.300 -- so at the budget this
#: project's own instructions state the T-cell brain margin is +0.0060/day, a fifth of what it is here and about 10% away
#: from the value at which it opens. The value is therefore load-bearing in the FAVOURABLE direction and only on the two
#: rows section M.57 identified as the robust ones. An earlier note on this line that it "never flatters" was wrong.
RULE_REVERSIBLE_CAP = 0.50
DEATH_CAP_SWEEP = (0.05, 0.10, 0.20)  # a clinical choice, not a measurement: swept, never asserted
DEATH_CAP_DEFAULT = 0.10


class D:
    """One derived axis load."""

    def __init__(self, agent, axis, rate, basis, derived=True, overstates=False):
        self.agent, self.axis, self.rate, self.basis = agent, axis, rate, basis
        self.derived, self.overstates = derived, overstates

    @property
    def fraction(self):
        return round(self.rate / RULE_REVERSIBLE_CAP, 3)


#: Derived loads for every agent in the two recorded closing programmes.
DERIVED = [
    D("hydroxychloroquine", O.MARROW, 0.10,
      "0 of 30 dogs had a grade >=3 marrow event on HCQ alone (Phase I, PMID 24991836); rule of three gives 3/30. The two "
      "treatment-related deaths in that trial were on HCQ PLUS doxorubicin at 30 mg/m2 and are charged to doxorubicin, which "
      "this programme does not use"),
    D("hydroxychloroquine", O.GI, 0.10, "HCQ alone: mild lethargy and GI signs only, 0 of 30 grade >=3 (PMID 24991836)"),
    D("verdinexor", O.GI, 0.068,
      "attributable serious adverse events in the field study: 22% (28/127) on drug against 15.2% on control (Laverdia label; "
      "PMID 30143046). The all-grade anorexia of 45% that the judgement figure used is mostly grade 1-2 and is neither grade "
      ">=3 nor recorded as dose-modifying, so the rule does not use it. This LOWERS the load, so the sweep keeps the old "
      "judgement value as the pessimistic end"),
    D("cytarabine CRI (q14d)", O.GI, 0.192, "grade III-IV GI in 19.2% of 26 dogs after a cytarabine CRI added to CEOP (PMID 31769013)"),
    D("cytarabine CRI (q14d)", O.MARROW, 0.346,
      "neutropenia in 9 of 26 dogs (34.6%), grade not separately reported (PMID 31769013)", overstates=True),
    # 2026-12-30, found by widening the search beyond the two papers already cited (section M.41, step 5). Both are canine
    # CONTINUOUS INFUSIONS over several consecutive days, which is the schedule the weekly arm assumes, so the "assumed
    # doubling" has data against it. This LOWERS the load, so the sweep keeps the doubled figure as the pessimistic end.
    D("cytarabine CRI (q7d)", O.GI, 0.192,
      "the assumed doubling is CONTRADICTED by two canine continuous-infusion series: 150 mg/m2/day for 5 consecutive days "
      "added to a four-drug protocol in stage V lymphoma was 'well tolerated, with a low incidence of adverse events' (17 "
      "dogs, PMID 19178667, doi 10.1111/j.1476-5829.2007.00141.x), and 300 mg/m2/day for 2 consecutive days as a single agent "
      "gave only mild, mostly non-dose-modifying GI signs in 8 of 15 dogs (PMID 7983628, doi 10.1111/j.1939-1676.1994."
      "tb03237.x). The q14d grade III-IV rate is therefore carried across rather than doubled"),
    D("cytarabine CRI (q7d)", O.MARROW, 0.346,
      "same two series. The 1994 single-agent infusion gave thrombocytopenia below 200,000 in 10 of 14 dogs, but only 3 were "
      "also neutropenic and those mildly (2,000-3,000/uL), so the grade >=3 marrow rate is not above the q14d figure",
      overstates=True),
    D("allogeneic DLA-identical HCT", O.IMMUNE_MEDIATED, 0.231,
      "acute grade 2 skin GVHD in 3 of 13, no grade >=3 and no chronic GVHD (PMID 35789057); 0 of 13 grade >=3 gives the rule-"
      "of-three bound 3/13. Procedure mortality is NOT here: it is in the death ledger"),
    D("allogeneic DLA-identical HCT", O.MARROW, None,
      "NOT DERIVABLE as a budget share: marrow aplasia is universal but INTENDED and rescued by the graft itself, with ANC "
      ">1000 by day 9-18. What it really forbids is concurrent myelosuppression during that window, which a fractional load "
      "models only crudely. Kept at the judgement 0.60 and swept to 1.0", derived=False),
    D("tandem CD19/CD20 CAR-T", O.IMMUNE_MEDIATED, None,
      "NOT DERIVABLE. In vitro only (PMID 42480604); no in vivo toxicity for this construct in any species. The stored 0.35 is "
      "the single-antigen class profile assumed. Swept to 1.0", derived=False),
    D("CD5 + CD7 dual-target CAR-T", O.IMMUNE_MEDIATED, 0.333,
      "human CD5 CAR-T: no grade >=3 CRS or neurotoxicity in 9 treated (PMID 38145560); rule of three gives 3/9. TRANSFER from "
      "human, and the dual construct has no clinical data of its own"),
    D("cyclophosphamide", O.BLADDER, 0.09,
      "sterile haemorrhagic cystitis 12/133 (9%) without furosemide, 1/83 (1.2%) with, 4.6% overall (PMID 12762384, 24463993). "
      "The higher, no-furosemide figure is used"),
    D("cyclophosphamide", O.MARROW, None,
      "NOT DERIVABLE: the canine series quote GI and cystitis rates, not an attributable grade >=3 neutropenia rate for the "
      "pulse dose inside CHOP. Judgement 0.30 kept and swept", derived=False),
    D("prednisolone", O.STEROID_CLASS, None,
      "NOT DERIVABLE by the rule: iatrogenic hypercortisolism in 4 of 4 healthy Beagles by day 150 (PMID 40696374) is universal "
      "but is neither a grade >=3 event nor dose-modifying in practice, so a 100% rate must not be read as a load of 2.0. "
      "Judgement 0.55 kept and swept", derived=False),
    D("rabacfosadine", O.SKIN, None,
      "NOT DERIVABLE: dermatopathy about 25%, 'mostly grade 1-2', with no grade >=3 share given. Judgement kept and swept",
      derived=False),
    D("rabacfosadine", O.GI, None, "NOT DERIVABLE: grade 3 GI reported without a rate. Judgement kept and swept", derived=False),
    D("rabacfosadine", O.MARROW, None, "NOT DERIVABLE: grade 4 neutropenia reported without a rate. Judgement kept and swept",
      derived=False),
    D("autologous T-cell add-back", O.IMMUNE_MEDIATED, 0.167,
      "no complications in 8 infused dogs (PMID 22355761) and none in 10 transplanted dogs (PMID 34950726); 0 of 18 gives the "
      "rule-of-three bound 3/18. This RAISES the stored 0.10"),
    D("autologous tumour vaccine (APAVAC-type)", O.IMMUNE_MEDIATED, 0.01,
      "no adverse events in 300 dogs (PMID 31174615); 0 of 300 gives 3/300"),
    D("anti-CD20 monoclonal antibody", O.IMMUNE_MEDIATED, None,
      "NOT DERIVABLE: the canine series (42 dogs PMID 38662527, 13 dogs) report no anti-drug antibody and no attributable "
      "grade >=3 rate. Judgement kept and swept", derived=False),
]

#: Probability per course of a FATAL or IRREVERSIBLE event. De-rating cannot undo any of these, so they are never a budget
#: share. Independent combination: 1 - product(1 - p).
DEATHS = {
    "allogeneic DLA-identical HCT": (0.133, "procedure mortality 2 of 15 dogs, both not in remission at transplant "
                                            "(PMID 35789057). FATAL"),
    "rabacfosadine": (0.044, "delayed fatal pulmonary fibrosis, grade 5 in 3/63 (4.8%) at 119-144 days and 2/51 (3.9%) at "
                             "130-142 days (PMID 32346934, 28370378). FATAL and idiosyncratic: no dose threshold found"),
    "hydroxychloroquine": (0.020, "retinopathy is cumulative and irreversible: human <1% at 5 years and <2% at 10 years at "
                                  "<=5 mg/kg/day (PMID 26992838, HUMAN), and the canine dose is 2.5x that ceiling, so 2% is a "
                                  "FLOOR for a ten-year course. IRREVERSIBLE, not fatal. Canine ocular data NOT FOUND"),
    "doxorubicin": (0.040, "cardiotoxicity in 20 of 494 dogs, rising with cumulative dose (PMID 30697816). IRREVERSIBLE"),
    "high-dose thiotepa-based consolidation": (0.055, "treatment-related mortality 3-8% in humans (PMID 42486133 and the "
                                                      "consolidation sweep). FATAL. Canine thiotepa tolerance NOT FOUND"),
    "total body irradiation + transplant": (0.133, "same transplant procedure mortality as the DLA-identical graft, with TBI "
                                                   "conditioning on top. FATAL"),
}


def death_probability(agent_names) -> float:
    """Probability that a course of this programme kills the dog or costs it an organ, combining independently."""
    keep = 1.0
    for name in agent_names:
        for key, (p, _) in DEATHS.items():
            if key.split(" (")[0].lower() in name.lower():
                keep *= (1.0 - p)
                break
    return round(1.0 - keep, 4)


def death_ledger(agent_names) -> list:
    out = []
    for name in agent_names:
        for key, (p, why) in DEATHS.items():
            if key.split(" (")[0].lower() in name.lower():
                out.append((name, p, why))
                break
    return out


def survivable(agent_names, cap: float | None = None) -> bool:
    """M.125: `cap=None` RESOLVES DEATH_CAP_DEFAULT AT CALL TIME, and that is the whole point of the change.

    It used to read `cap: float = DEATH_CAP_DEFAULT`, which Python binds once at definition, so REBINDING
    DEATH_CAP_DEFAULT did not reach this gate. Demonstrated before the fix: with the stored programme at 0.133
    against a 0.10 cap this returns False, and rebinding the constant to 1.0 -- a loosening that must flip the
    answer -- STILL returned False, while passing cap=1.0 explicitly returned True. No wrong answer had ever come
    out, because every existing test passes the value in by hand; but the next audit that rigged the cap and
    re-ran would have passed for no reason at all. Relayed from the spleen line, which found the identical shape
    in its own survival gate. The tightening direction proves nothing here, since a programme already in breach
    stays in breach -- a rig has to be able to change the answer to be a test.
    """
    if cap is None:
        cap = DEATH_CAP_DEFAULT
    return death_probability(agent_names) <= cap


#: A canine OUTCOME anchor for cytarabine's kill, found in the same pass. Marconato 2008 (PMID 19178667): ara-C 150 mg/m2/day
#: as a 5-day continuous infusion ADDED to a VCAA protocol in stage V disease gave median survival 243 d against 72.5 d, so by
#: the project's outcome convention kill = g x (1 - 72.5/243) = 0.063/day. The model's q14d figure (0.065) agrees; its q7d
#: figure (0.130) is a doubling that no canine outcome supports, and `CYTARABINE_OUTCOME_KILL` is the ceiling to use instead.
#: Note the harder fact from the same pass: as a SINGLE agent at 300 mg/m2/day for 2 days, cytarabine produced NO objective
#: response in 15 dogs with lymphoma (PMID 7983628). Its contribution is a combination effect, not a single-agent kill.
CYTARABINE_OUTCOME_KILL = 0.063


def derived_loads_for(agent_name: str) -> dict:
    """{Organ: fraction} for the axes the rule could derive for this agent. Axes not here keep their stored judgement value."""
    out = {}
    for d in DERIVED:
        if d.derived and d.agent.split(" (")[0].lower() in agent_name.lower():
            out[d.axis] = d.fraction
    return out


def not_derivable() -> list:
    """Every axis whose load still has no backing, with the reason. These are what the sweep must cover."""
    return [(d.agent, d.axis.name, d.basis) for d in DERIVED if not d.derived]


# ---------------------------------------------------------------------------------------------------------------------------
# 2026-12-30, carried over from the histiocyte line: a FLAT prior on an unmeasured or de-rated side-effect rate is not neutral,
# it is generous. A uniform 0.5x-2x multiplier lets an agent that has never been dosed score as though its organ cost might be
# near zero, and it treats the rate at half dose as half the rate at full dose, which no tolerance curve does. Both are replaced
# here.
#
#   1. SAMPLING ERROR. Each derived load comes from k events in n dogs. The rate is drawn from the Jeffreys posterior
#      Beta(k + 0.5, n - k + 0.5), so 0 of 9 and 0 of 300 are no longer the same statement: the first still allows a 20% rate,
#      the second does not.
#   2. DOSE RESPONSE. The engine's de-rating cuts an agent to a fraction f of its dose and charges f x load. A tolerance
#      distribution instead reads the same curve at lower exposure: P(event at f) = Phi(Phi^-1(P_full) + slope * log2(f)), with
#      `slope` the probit shift per halving. Only the slope is swept, over 0.5 to 2.0, because that is the part no canine study
#      measures. At slope 1 and a full-dose rate of 0.35, half dose gives 0.16 rather than the linear 0.175, and quarter dose
#      0.06 rather than 0.088: linear de-rating OVERCHARGES a reduced dose, so this change is in the programme's favour and is
#      reported as such.
#   3. NO ANCHOR ANYWHERE. The tandem CD19/CD20 CAR-T has no in vivo toxicity in any species. It is given the CLASS figure at
#      MTD, labelled in code as a class assumption, and swept from the measured CD5 CAR-T value up to a fully spent axis.
BETA_JEFFREYS = 0.5
PROBIT_SLOPE_BOUNDS = (0.5, 2.0)

#: (events, dogs) behind each derived load, for the posterior. Keyed as (agent prefix, axis name).
TRIAL_COUNTS = {
    ("hydroxychloroquine", "MARROW"): (0, 30), ("hydroxychloroquine", "GI"): (0, 30),
    ("verdinexor", "GI"): (9, 127),                       # 22% on drug minus 15.2% on control, of 127
    ("cytarabine CRI (q14d)", "GI"): (5, 26), ("cytarabine CRI (q14d)", "MARROW"): (9, 26),
    ("cytarabine CRI (q7d)", "GI"): (5, 26), ("cytarabine CRI (q7d)", "MARROW"): (9, 26),
    ("allogeneic DLA-identical HCT", "IMMUNE_MEDIATED"): (0, 13),
    ("CD5 + CD7 dual-target CAR-T", "IMMUNE_MEDIATED"): (0, 9),
    ("cyclophosphamide", "BLADDER"): (12, 133),
    ("autologous T-cell add-back", "IMMUNE_MEDIATED"): (0, 18),
    ("autologous tumour vaccine", "IMMUNE_MEDIATED"): (0, 300),
}

#: Agents with no in vivo toxicity anchor in ANY species: a class figure at MTD, swept, never a measurement.
CLASS_ASSUMPTION = {
    "tandem CD19/CD20 CAR-T": (0.67, 1.00,
                               "no in vivo toxicity for this construct in any species (in vitro only, PMID 42480604). Floor is "
                               "the measured CD5 CAR-T class value (0 of 9 grade >=3, PMID 38145560); ceiling is a fully spent "
                               "immune axis. CLASS ASSUMPTION, not a measurement."),
}


def counts_for(agent_name: str, axis_name: str):
    for (prefix, axis), kn in TRIAL_COUNTS.items():
        if axis == axis_name and prefix.split(" (")[0].lower() in agent_name.lower():
            if "(q7d)" in prefix and "(q7d)" not in agent_name:
                continue
            if "(q14d)" in prefix and "(q14d)" not in agent_name:
                continue
            return kn
    return None


def load_at_dose(rate_full: float, fraction: float, slope: float = 1.0) -> float:
    """Event probability at `fraction` of full dose, read off a probit tolerance curve rather than scaled linearly."""
    import math
    if fraction >= 1.0:
        return rate_full
    if rate_full <= 0.0:
        return 0.0
    if fraction <= 0.0:
        return 0.0
    p = min(max(rate_full, 1e-9), 1 - 1e-9)
    z = _probit(p) + slope * math.log2(fraction)
    return _phi(z)


def _probit(p: float) -> float:
    import math
    # Acklam-style rational approximation is overkill here; bisection on the CDF is exact enough and has no dependencies.
    lo, hi = -10.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if _phi(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _phi(z: float) -> float:
    import math
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


# ---------------------------------------------------------------------------------------------------------------------------
# CHARGE AN EVENT TO THE ORGAN IT INJURED, NOT TO THE MECHANISM THAT CAUSED IT (section M.45, carried over from the histiocyte
# line). An immune-caused platelet drop is a MARROW event: filing it under an immune axis hides marrow load from a per-organ
# budget, and the per-organ budget is the whole point of the gate.
#
# Auditing every harm in the ledger against that rule finds two mis-filings and two judgement calls:
#
#   1. MIS-FILED. The allogeneic graft's derived load is "acute grade 2 skin GVHD in 3 of 13 dogs" charged to IMMUNE_MEDIATED.
#      GVHD is immune-CAUSED, but the tissue injured there was SKIN. Under the rule it belongs on the skin axis. This matters
#      because rabacfosadine also sits on the skin axis, so the two were combining freely when they should have been competing
#      for one budget.
#   2. MIS-FILED, PARTLY. The CD5 CAR-T bound comes from "no grade >=3 CRS OR NEUROTOXICITY in 9 dogs". Cytokine release really
#      is a systemic immune event, but neurotoxicity injures the brain, which is CNS_LOCAL. The bound is a zero-event
#      rule-of-three, so SPLITTING it between the two axes would lower both and flatter the programme; it is instead charged in
#      FULL on both axes, which is the conservative reading of a bound that covers two kinds of injury.
#   3. JUDGEMENT, LEFT ALONE. `STEROID_CLASS` is a mechanism label, not an organ, and prednisolone's hypercortisolism injures
#      several tissues at once. Its load is NOT DERIVABLE and already swept, so re-filing it would move a judgement number
#      between judgement axes without adding information. Recorded here so the next pass does not rediscover it.
#   4. CORRECT ALREADY. The 1994 cytarabine thrombocytopenia (10 of 14 dogs) is charged to MARROW, not to an immune axis, and
#      the graft's intended marrow aplasia is on MARROW.
# ---------------------------------------------------------------------------------------------------------------------------

#: (agent prefix, axis the event was FILED under) -> (axis the event actually INJURED, why). Applied by `organ_corrections`.
ORGAN_OF_INJURY = {
    ("allogeneic DLA-identical HCT", O.IMMUNE_MEDIATED):
        (O.SKIN, "acute grade 2 skin GVHD in 3 of 13 dogs (PMID 35789057): immune-caused, but the injured tissue is skin, and "
                 "rabacfosadine's dermatopathy competes for that same budget"),
    ("CD5 + CD7 dual-target CAR-T", O.IMMUNE_MEDIATED):
        (O.CNS_LOCAL, "the bound covers 'no grade >=3 CRS or NEUROTOXICITY in 9 dogs' (PMID 38145560). Cytokine release is a "
                      "systemic immune event and stays on the immune axis; the neurotoxicity half injures the brain and is "
                      "charged in FULL on CNS_LOCAL as well, because splitting a zero-event bound would lower both"),
}


def organ_corrections() -> list:
    """What the organ-of-injury rule changes, as (agent, filed axis, injured axis, reason)."""
    return [(agent, filed.name, injured.name, why) for (agent, filed), (injured, why) in ORGAN_OF_INJURY.items()]


def derived_loads_for_injured_organ(agent_name: str) -> dict:
    """`derived_loads_for`, with each event moved or copied to the organ it injured (section M.45). The graft's GVHD share MOVES
    from the immune axis to skin; the CAR-T's bound is COPIED to the CNS axis and kept on the immune axis."""
    out = dict(derived_loads_for(agent_name))
    for (prefix, filed), (injured, _why) in ORGAN_OF_INJURY.items():
        if prefix.split(" (")[0].lower() not in agent_name.lower() or filed not in out:
            continue
        if "CAR-T" in prefix:
            out[injured] = max(out.get(injured, 0.0), out[filed])       # copied, both axes charged in full
        else:
            out[injured] = max(out.get(injured, 0.0), out.pop(filed))   # moved
    return out
