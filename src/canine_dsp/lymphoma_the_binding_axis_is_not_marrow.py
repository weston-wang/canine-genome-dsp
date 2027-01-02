"""M.229: THE HARM BAR FOR A REPAIR ON THIS ROW, MEASURED PROPERLY -- AND M.225's BAR IS WITHDRAWN.

Row open at M.147, open now. This withdraws a figure of my own that was never reported outside the branch, and it
replaces a search brief with a different and mostly EASIER one. Possible only because M.227 made the gate able to
price an agent at all.

=== WHAT M.225 SAID, AND WHY IT WAS WRONG ON BOTH HALVES ===

M.225: "a myelosuppressive repair fits iff its serious marrow-event rate is below ~18.3-23.3% at the conservative
quantile". TWO DEFECTS, and they compound.

  (a) THE DOSE WAS NOT NAMED. A load is charged as load x dose, so a bar quoted without its dose is not a bar. That
      is the M.211 defect (a nominal sum is not a charged load) reproduced ONE STRETCH AFTER RECORDING IT.
  (b) THE AXIS WAS WRONG, which matters more. The figure was read off the SINGLE-PHASE charge, where the thiotepa
      consolidation's MARROW 0.5707 is on the books and the axis sits at 0.9801. But this programme contains a
      COMPARTMENT-REPLACING agent, so `two_phase_budget` governs: phase 1 is the conditioning with the marrow
      allowance genuinely spent, phase 2 is AFTER ENGRAFTMENT with the marrow limit RE-DERIVED. A repair given after
      engraftment is in phase 2, where MARROW STARTS AT ZERO.

=== THE METHOD DEFECT I CAUGHT IN MYSELF BEFORE REPORTING, AND IT IS THE TRANSFERABLE PART ===

The first run of this table showed the verdict IDENTICAL at marrow loads 0.10, 0.55, 1.00 and 2.00 -- invariance
across a twenty-fold range, which M.220 records as the tell for a swept quantity that is not reaching the
computation. M.224 then made it worse by "explaining" such an invariance without measuring it.

So this time the per-axis totals were read instead of the verdict. MARROW WAS RISING, EXACTLY LINEARLY: 0.0200,
0.1100, 0.2000, 0.4000 at dose 0.20, i.e. load x 0.20 to four decimals. THE GATE WAS WORKING PERFECTLY.

**THE GATE REPORTS ONLY ITS WORST AXIS, SO A CHARGE THAT NEVER OVERTAKES THE BINDING AXIS IS INVISIBLE IN ITS
OUTPUT AND LOOKS EXACTLY LIKE A CHARGE THAT IS NOT APPLIED.** An invariant verdict is therefore NOT sufficient
evidence of a broken sweep -- it is equally the signature of a sweep on a non-binding axis. Read the axis vector,
never the argmax, before concluding anything about whether a gate bites.
"""

from __future__ import annotations

#: PHASE 2 AFTER ENGRAFTMENT gives three agents, not four: the thiotepa consolidation is the replacing agent and
#: sits in phase 1. Read from COMPARTMENT_REPLACING and the stored programme, not assumed.
PHASE_2_IS_A_DIFFERENT_PROGRAMME = {
    "phase_1": "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen], alone, "
        "worst axis MARROW 0.9900 at level 0.90 -- the replaced organ's allowance genuinely spent.",
    "phase_2": "the continuous intrathecal cytarabine pump, the tandem CD19/CD20 CAR-T and the intraventricular "
        "anti-CD20 antibody. Worst axis IMMUNE_MEDIATED 0.9560. **NOMINAL MARROW IN PHASE 2 IS 0.0000.**",
    "consequence": "a repair given after engraftment is charged against a FRESH marrow allowance, so marrow is the "
        "cheap axis on this row and not the expensive one.",
}

#: THE MEASURED BARS, all at candidate dose 0.20 and level 0.90, computed through `two_phase_budget` with
#: `agent_objs=` so the candidate is actually priced. Convention: load = serious-event rate / (one-in-three budget),
#: i.e. rate x 3, so load 0.15 is a 5.0% rate.
THE_BAR_IS_SET_BY_AXIS_NOT_BY_MAGNITUDE = {
    "IMMUNE_MEDIATED": {
        "passes_at": "load 0.12 (a 4.0% serious-event rate), phase 2 value 0.9980",
        "fails_at": "load 0.15 (a 5.0% rate), phase 2 value 1.0080",
        "bar": "BETWEEN A 4.0% AND A 5.0% SERIOUS IMMUNE-MEDIATED EVENT RATE. This is the binding axis and the bar "
            "is brutal: the axis is already at 0.9560 of its allowance before the repair is added.",
    },
    "MARROW": {
        "passes_at": "load 1.00 (a 33.3% rate) -- MARROW 0.2000 nominal, still not the worst axis",
        "fails_at": "it becomes the worst axis only above load ~1.73 (a ~58% rate), where 0.20 x load exceeds the "
            "phase-2 IMMUNE_MEDIATED nominal of 0.3465",
        "bar": "ABOUT A 58% SERIOUS MARROW-EVENT RATE. **M.225 said 18.3-23.3%. THE TRUE FIGURE IS ROUGHLY THREE "
            "TIMES MORE PERMISSIVE, and M.225's is WITHDRAWN.** Direction: FAVOURABLE, so it is applied at once and "
            "labelled as a correction to a bound rather than reported as progress in the medicine.",
    },
    "HEPATIC_or_any_free_axis": {
        "passes_at": "load 2.00 (a 66.7% rate) with the worst axis UNCHANGED at IMMUNE_MEDIATED 0.9560 throughout",
        "bar": "EFFECTIVELY UNCONSTRAINED AT THIS DOSE. Ten axes carry zero here (HEPATIC, CARDIAC, RENAL, "
            "PULMONARY, BLADDER, PERIPHERAL_NERVE, STEROID_CLASS, SKIN, ENDOCRINE, PROCEDURAL). Not a licence: the "
            "sweep stops at 2.00 because a rate above 67% is not a state a treated dog is in, and the MORTALITY "
            "gate is a separate computation this table does not touch.",
    },
}

#: WHAT THIS DOES TO THE SEARCH, AND IT REDIRECTS TWO CANDIDATES THE BRANCH WAS ABOUT TO PRICE WRONGLY.
IT_CHANGES_WHICH_CANDIDATES_ARE_AFFORDABLE = {
    "the_CDK_inhibitor (M.223's third repair for the MCL-1 escape)": "its dose-limiting toxicity is MYELOSUPPRESSION, "
        "which M.225 made the disqualifying property and which is now the CHEAP axis at ~58%. **The question 'is its "
        "grade 3/4 marrow rate under 18-23%' was the WRONG QUESTION.** The right one is its immune-mediated event "
        "rate against a 4-5% bar, and a kinase inhibitor is not characteristically immune-toxic. STILL UNREAD, and "
        "now worth reading for a different reason than M.225 gave.",
    "the_HDAC_inducer (M.228)": "valproate's harms are HEPATIC and sedation. HEPATIC carries zero here and tolerates "
        "a 66.7% rate without moving the worst axis, so the inducer is affordable on the harm side. It still buys "
        "nothing on this row, for the two structural reasons M.228 measured -- affordability was never its problem.",
    "the_general_rule": "ON THIS ROW AFFORDABILITY IS DECIDED BY WHICH ORGAN AN AGENT INJURES AND ALMOST NOT AT ALL "
        "BY HOW BADLY. A 4% immune harm refuses and a 58% marrow harm passes. That is M.203's axis-first filter "
        "confirmed by measurement rather than by the nominal sums M.203 used, and it inverts the brief M.225 left.",
}

#: WHAT IS NOT CLAIMED.
NOT_CLAIMED = (
    "That the row closes, or moves. It is open on CLEARING -- reaching zero inside every agent's window -- and this "
    "table is about the harm gate only. No candidate has been scored. "
    "That the 4-5% immune bar is soft because the axis is 'only' at 0.956: that 0.956 is itself the conservative "
    "quantile of the stored programme and is not a figure this section revised. "
    "That a free axis is free of consequence: the toxicity budget is one of two gates and the mortality gate is the "
    "other, computed elsewhere and NOT exercised here. "
    "That phase 2's fresh marrow allowance is a finding about biology. It is this model's stated rule for a "
    "compartment-replacing agent, and whether a newly engrafted marrow really tolerates a fresh full allowance of "
    "suppression is a question the rule ASSUMES rather than answers. Recorded as the assumption it is."
)


def the_binding_axis_is_immune_not_marrow_and_m225_is_withdrawn() -> bool:
    """Guard. Asserts that M.225's marrow bar is recorded as WITHDRAWN with both of its defects named; that phase 2
    is recorded as a different agent set with nominal marrow zero; that the three measured bars carry their
    pass/fail points; that the redirection of the CDK candidate is written down with the old question named as
    wrong; and that the worst-axis-versus-axis-vector lesson is kept, since an invariant verdict is equally the
    signature of a non-binding axis and of a broken sweep. A later pass quoting 18.3-23.3%, or concluding a gate is
    vacuous from an invariant verdict alone, is what this forbids."""
    if "0.0000" not in PHASE_2_IS_A_DIFFERENT_PROGRAMME["phase_2"]:
        return False
    if "cheap axis" not in PHASE_2_IS_A_DIFFERENT_PROGRAMME["consequence"]:
        return False
    b = THE_BAR_IS_SET_BY_AXIS_NOT_BY_MAGNITUDE
    if "4.0%" not in b["IMMUNE_MEDIATED"]["passes_at"] or "5.0%" not in b["IMMUNE_MEDIATED"]["fails_at"]:
        return False
    if "WITHDRAWN" not in b["MARROW"]["bar"] or "18.3-23.3%" not in b["MARROW"]["bar"]:
        return False
    if "FAVOURABLE" not in b["MARROW"]["bar"]:
        return False
    if "UNCONSTRAINED" not in b["HEPATIC_or_any_free_axis"]["bar"]:
        return False
    r = IT_CHANGES_WHICH_CANDIDATES_ARE_AFFORDABLE
    if "WRONG QUESTION" not in r["the_CDK_inhibitor (M.223's third repair for the MCL-1 escape)"]:
        return False
    if "WHICH ORGAN AN AGENT INJURES" not in r["the_general_rule"]:
        return False
    if "ASSUMES rather than answers" not in NOT_CLAIMED:
        return False
    return "mortality gate" in NOT_CLAIMED
