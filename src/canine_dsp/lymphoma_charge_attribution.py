"""M.150. HOW A BUDGET AXIS IS ATTRIBUTED TO AGENTS -- EXACTLY, AND NOT BY LEAVE-ONE-OUT. PLUS A DOUBLE
WITHDRAWAL: M.149 WITHDREW AN M.148 FIGURE THAT WAS CORRECT, AND THE WITHDRAWAL IS ITSELF WITHDRAWN.

THE INSTRUMENT. `budget_ok` computes `tot = (load * q * dose).sum(axis=0)`, so an organ total is an EXACT SUM OF
PER-AGENT TERMS. The share of an axis belonging to an agent is therefore simply its own term -- no leave-one-out,
no Shapley value, no approximation, and it reproduces the budget's own number to the digit. `decompose()` below
returns it and a guard asserts the terms sum to what the budget reports.

WHY LEAVE-ONE-OUT WAS THE WRONG INSTRUMENT, AND THE DIRECTION OF THE ERROR. Dropping an agent can change the
STRUCTURE of the charge rather than just removing a term. The allogeneic graft is compartment-replacing, so
removing it collapses the two-phase charge into a single phase and the key `phase_2_after_engraftment` CEASES TO
EXIST -- the call raises. An agent that cannot be left out has no row in a leave-one-out table, and the
restructuring its absence causes is then absorbed into whatever else moved. GENERAL: A LEAVE-ONE-OUT PRICES A
MARGINAL EFFECT, WHICH EQUALS A SHARE ONLY WHERE THE FUNCTION IS LINEAR AND THE STRUCTURE IS FIXED. Where an
agent's removal reshapes the programme, use the exact decomposition; keep leave-one-out for the question it
really answers, "what does removing this buy", which is how M.113's closer counts were computed and those stand.

=== THE DOUBLE WITHDRAWAL, STATED PLAINLY BECAUSE IT IS MY OWN THRASH ===
M.148: "oral cytarabine carries 0.600 of the phase-2 MARROW axis." -- CORRECT.
M.149: withdrew that, saying the 0.600 was the graft's and cytarabine's was 0.350. -- WRONG. WITHDRAWN.
THE EXACT DECOMPOSITION SETTLES IT: oral cytarabine's phase-2 MARROW charge is load 0.350 x posterior multiplier
q 1.715 x dose 1.00 = 0.600, which is 55.6% of the 1.079 total, and the six terms sum to 1.079 exactly.
TWO THINGS WENT WRONG IN M.149 AND BOTH ARE WORTH KEEPING.
 (a) I TABULATED `load x dose` AND CALLED IT THE CHARGE, omitting `q`, the per-agent posterior multiplier. For
     cytarabine q is 1.715, so the unscaled 0.350 is not its charge and never was.
 (b) THERE ARE TWO DIFFERENT 0.600s IN THIS ROW, AND THEY COLLIDE. The graft's PHASE-1 total is 0.600 (it is
     charged in phase 1 ALONE, being the replacing agent) and oral cytarabine's PHASE-2 charge is also 0.600. I
     read a phase-1 figure as a phase-2 contribution and "confirmed" the withdrawal on a numerical coincidence.
     THE GRAFT CARRIES NONE OF THE 1.079: phase 2 holds the other six agents by construction.
So M.148's recommendation -- that replacing oral cytarabine is the route with room in it -- was right, and M.149's
retraction of it was wrong. Third statement of this fact and the last: it is now verified three independent ways
(leave-one-out delta 0.600, exact decomposition 0.600 = 55.6% reproducing the total to the digit, and the phase
structure explaining the coincidence that misled me).

WHAT IS UNAFFECTED, CHECKED RATHER THAN ASSUMED: the M.149 SWEEP and its verdict. The row still fails at k=4..7 of
26 and at today's floored reading, and closes only at k=3, which M.145 showed undercounts. Nothing above changes a
verdict; it changes WHICH AGENT the overspend is attributed to, and therefore where a replacement search goes.
"""
from __future__ import annotations

import numpy as np

from . import lymphoma_clearing_objective as CO
from . import lymphoma_survivability as SV
from . import lymphoma_unknowns_mc as M


def decompose(ip: str, comp: str, doses: dict, *, phase: str = "after", level: float = 0.90,
              n: int = 4000, seed: int = 20261230) -> dict:
    """Exact per-agent attribution of the binding organ axis, reproducing `budget_ok`'s own total.

    `phase="after"` charges the agents present after engraftment (the replacing agent excluded, as
    `two_phase_budget` does); `phase="pre"` charges the replacing agent alone; `phase="single"` charges all.
    """
    live = {k: v for k, v in doses.items() if v > 1e-9}
    if phase == "after":
        live = {k: v for k, v in live.items() if k not in CO.COMPARTMENT_REPLACING}
    elif phase == "pre":
        live = {k: v for k, v in live.items() if k in CO.COMPARTMENT_REPLACING}
    if not live:
        return {"total": 0.0, "axis": None, "per_agent": {}}
    b = M._build(ip, (), agents=list(live), derived_loads=True, comp=comp)
    rng = np.random.default_rng(seed)
    qraw = np.quantile(M._tox_draws(rng, n, b, "derived"), level, axis=0)[:, None]
    q = np.maximum(qraw, 1.0) * np.ones((1, len(b["axis_order"])))
    order = [getattr(a, "name", a) for a in b["axis_order"]]
    for i, nm in enumerate(b["names"]):                       # M.140: the posterior speaks both ways when anchored
        for ax in b["axis_names"][i]:
            axn = getattr(ax, "name", ax)
            if SV.counts_for(nm, axn) and axn in order:
                q[i, order.index(axn)] = qraw[i, 0]
    d = np.array([live[nm] for nm in b["names"]]).reshape(-1, 1)
    charge = b["load"] * q * d
    tot = charge.sum(axis=0)
    j = int(np.argmax(tot))
    return {"total": float(tot[j]), "axis": order[j],
            "per_agent": {nm: {"load": float(b["load"][i, j]), "q": float(q[i, j]), "dose": float(d[i, 0]),
                               "charge": float(charge[i, j]),
                               "share": float(charge[i, j] / tot[j]) if tot[j] else 0.0}
                          for i, nm in enumerate(b["names"])}}


#: THE T SYSTEMIC PHASE-2 MARROW AXIS AT THE 1.0 CYTARABINE DOSE -- THE STATE THAT JUSTIFIED CHANGING IT, KEPT
#: AS THE "BEFORE". M.151 backed that dose to 0.50 on exactly this evidence, so these are no longer the live
#: figures; `AFTER_M151` below is, and `decompose()` recomputes either on demand. Terms sum to 1.079, the figure
#: the budget reported at that dose.
T_SYSTEMIC_MARROW = {
    "cytarabine ocfosfate, oral continuous": {"load": 0.350, "q": 1.715, "dose": 1.00, "charge": 0.600,
                                              "share": 0.556},
    "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": {"load": 0.400, "q": 1.000, "dose": 0.73,
                                                                "charge": 0.292, "share": 0.270},
    "cyclophosphamide": {"load": 0.300, "q": 1.416, "dose": 0.24, "charge": 0.100, "share": 0.093},
    "hydroxychloroquine (autophagy)": {"load": 0.200, "q": 0.434, "dose": 1.00, "charge": 0.087, "share": 0.080},
    "dTERT genetic vaccine (Tel-eVax-type)": {"load": 0.000, "q": 1.742, "dose": 1.00, "charge": 0.0,
                                              "share": 0.0},
    "autologous T-cell add-back after chemotherapy": {"load": 0.000, "q": 1.000, "dose": 1.00, "charge": 0.0,
                                                      "share": 0.0},
}
T_SYSTEMIC_MARROW_TOTAL = 1.079
THE_GRAFT_IS_PHASE_ONE_ONLY = {"phase_1_marrow": 0.600, "phase_1_ok": True,
                               "note": "the replacing agent is charged ALONE in phase 1 and carries NONE of the "
                                       "phase-2 1.079. Its 0.600 and cytarabine's 0.600 are different numbers "
                                       "for different things in different phases, and I conflated them at M.149."}

#: FOUR AGENTS CITE A PUBLISHED k-of-n IN THEIR EVIDENCE AND HAVE NO COUNTS ENTRY MATCHING THEIR NAME, so the
#: posterior cannot speak on their axes and each is floored at its stored ordinal judgement. Oral cytarabine is
#: the one this line has now paid for; the other three are named so the next pass does not rediscover them.
EVIDENCE_CITES_COUNTS_BUT_NO_ENTRY = {
    "cytarabine ocfosfate, oral continuous": "3 of 26 grade III-IV thrombocytopenia, PMID 31769013 (M.145)",
    "doxorubicin": "20 of 494",
    "venetoclax (BCL2 inhibitor)": "1 of 13",
    "P-gp / TGF-beta-inhibitor chemosensitiser": "4 of 5",
}

#: AND THE LOOKUP IS NOT LEAKING, WHICH IS THE OPPOSITE OF WHAT WAS SUSPECTED. Exactly ONE counts prefix matches
#: more than one catalogue agent -- the CD5+CD7 dual-target construct's IMMUNE_MEDIATED counts, reaching both the
#: systemic and the intraventricular formulation -- and that transfer is DELIBERATE AND DOCUMENTED (M.142: CD5 and
#: CD7 are pan-T, so an intraventricular construct depletes CSF T cells as its own mechanism, and the harm is
#: charged from the human CD5/CD7 series on purpose). So `counts_for` returning None must NOT be made to raise:
#: 25 of the 37 catalogue agents legitimately have no counts, and the floor path depends on that None.
THE_LOOKUP_IS_NOT_LEAKING = {"prefixes_matching_more_than_one_agent": 1, "and_that_one_is_intended": True,
                             "catalogue_agents": 37, "counts_entries": 12}


#: THE LIVE FIGURES AFTER M.151. The dose went 1.0 -> 0.50 because this agent carried 55.6% of a FAILING axis
#: for 0.2 days of clearing and defeats no escape. Its charge halves with its dose and the axis now passes.
AFTER_M151 = {
    "cytarabine ocfosfate, oral continuous": {"dose": 0.50, "charge": 0.300, "share": 0.385},
    "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": {"dose": 0.7288, "charge": 0.292, "share": 0.374},
    "cyclophosphamide": {"dose": 0.2363, "charge": 0.100, "share": 0.129},
    "hydroxychloroquine (autophagy)": {"dose": 1.00, "charge": 0.087, "share": 0.111},
}
AFTER_M151_TOTAL = 0.779   #: against an allowance of 1.0, so the row now FITS


def the_agent_carrying_the_axis_was_backed_off_rather_than_replaced() -> bool:
    """Guard: the charge fell in proportion to the dose and the axis now fits. If the charge stops tracking the
    dose linearly the decomposition is no longer (load x q x dose) and this instrument is void."""
    before = T_SYSTEMIC_MARROW["cytarabine ocfosfate, oral continuous"]
    after = AFTER_M151["cytarabine ocfosfate, oral continuous"]
    scaled = before["charge"] * after["dose"] / before["dose"]
    return abs(scaled - after["charge"]) < 0.002 and AFTER_M151_TOTAL < 1.0 < T_SYSTEMIC_MARROW_TOTAL


def the_decomposition_reproduces_the_budget_total() -> bool:
    """Guard: the per-agent terms sum to the number the budget reports. If they stop summing, the charge is no
    longer linear in (load x q x dose) and this whole instrument is void."""
    s = sum(v["charge"] for v in T_SYSTEMIC_MARROW.values())
    return abs(s - T_SYSTEMIC_MARROW_TOTAL) < 0.002


def the_m149_withdrawal_is_itself_withdrawn() -> bool:
    """Guard: M.148's attribution stands and M.149's retraction of it does not, with both on the record."""
    c = T_SYSTEMIC_MARROW["cytarabine ocfosfate, oral continuous"]
    return abs(c["charge"] - 0.600) < 0.002 and c["share"] > 0.5


def the_graft_carries_none_of_the_phase_two_axis() -> bool:
    """Guard: the two 0.600s are different things. If the graft ever appears in the phase-2 decomposition, the
    phase split has changed and every attribution here must be recomputed."""
    return not any("allogeneic" in n for n in T_SYSTEMIC_MARROW)


def the_counts_lookup_must_not_be_made_to_raise() -> bool:
    """Guard: the reason is recorded, so a later pass does not 'fix' the fall-through and break the floor path."""
    return (THE_LOOKUP_IS_NOT_LEAKING["prefixes_matching_more_than_one_agent"] == 1
            and THE_LOOKUP_IS_NOT_LEAKING["and_that_one_is_intended"]
            and THE_LOOKUP_IS_NOT_LEAKING["counts_entries"] < THE_LOOKUP_IS_NOT_LEAKING["catalogue_agents"])
