"""M.120: THE MULTIPLIER AXIS ON THE T CNS CORNER -- searched, it produced a closure, and the closure is WITHDRAWN.

WHY IT WAS SEARCHED.  Every candidate M.118 enumerated against the T CNS corner ADDS ITS OWN KILL, and therefore
adds immune or organ load; that is why closure needed the dual-target construct at >= 0.95 while the central immune
budget needed it at <= 0.70, and why those intervals are disjoint.  A relayed note asked the obvious next question:
an agent that MULTIPLIES another agent's kill contributes no kill of its own, so it is charged on different axes
entirely and may sit OUTSIDE the disjoint interval.  The catalogue holds exactly one such object --
`P-gp / TGF-beta-inhibitor chemosensitiser`, POTENCY 0.0, a pure multiplier -- and the corner search had never
offered it, because a search ranked on kill cannot rank an agent whose kill is zero.  (Same shape as M.81, where a
margin objective could not see an agent valued on the clock.  A selector blind to a value it does not score.)

WHAT IT PRODUCED, AND IT LOOKED DECISIVE.  The row's binding lineage is E5, the quiescent efflux-high lymphoid
progenitor, and the closer (hydroxychloroquine) is a pump substrate, which is exactly why M.118 proved the row
SATURATES in the closer's brain access -- no access revision reaches a lineage the pump excludes.  Block the pump
and that premise falls.  Scored with the pump blocked: the row clears at 0.11/day on day 94.0, the argmax moves off
E5 to the drug-sensitive bulk, and it clears at EVERY dual-target dose down to 0.50 with the organ budget passing
throughout.  The corner's disjoint interval dissolves.

WHY IT IS WITHDRAWN, AND THE EVIDENCE WAS ALREADY IN THE STORE.  E5's own `evidence` field in
core/lymphoma_universe.py records two measurements against this precise population:

    "side-population cells efflux-high, NOT SHIFTED BY VERAPAMIL (PMID 23167606, 23820219);
     VALSPODAR DID NOT CHANGE PROGENITOR COUNTS (PMID 28357033)"

Verapamil and valspodar are the two classic P-gp inhibitors -- the chemosensitiser's own class.  So the proposition
"block the pump and the closer reaches E5" is not unmeasured; it is MEASURED AND NEGATIVE, in the right cell
population, by two independent reports.  The closure above rests on a mechanic those papers contradict.  It is
withdrawn, and the corner stands OPEN at 0.17/day, share 0.694.

THIS STRENGTHENS THE SATURATION PROOF RATHER THAN WEAKENING IT.  M.118 justified E5's unreachability by a MODELLING
CHOICE (`efflux_substrate=True`, so the agent never reaches the lineage).  A modelling choice can be revised.  What
is now on the record is that the one intervention which would overturn that choice HAS BEEN TRIED AGAINST THIS
POPULATION AND DID NOT WORK.  The premise is upgraded from a flag to a measurement.

THE ONE DEFECT THAT SURVIVES, AND IT IS REAL.  `core/lymphoma_grounded._effective_agents_for` applies the reverser
by OBJECT IDENTITY -- `if escape is PGP` -- while THREE escapes in this ledger set `effluxes_substrates=True`:
P-glycoprotein/ABCB1, BCRP/ABCG2, and E5.  For E5 the exclusion is correct and now has its reason written down
above.  FOR BCRP IT HAS NO REASON AT ALL: it is excluded because it is not the same Python object.  The exclusion
is probably right on the science -- ABCG2 is a different transporter and a P-gp inhibitor is not a BCRP inhibitor --
but "probably right for a reason nobody wrote" is the shape this project keeps finding, so the reason is recorded
here and asserted by a guard.  A class excluded by a code path rather than by a measurement is the defect; a class
excluded by a measurement, with the measurement cited, is an answer.

A TRAP WORTH CARRYING TO EVERY LINE.  `efflux_substrate` DOES TWO JOBS: it decides coverage (in `covers`) and it
decides the harm charge (`regimen_profiles` multiplies a substrate's load by the co-dose multiplier).  Flipping it
to model a blocked pump therefore grants the benefit AND silently removes the harm charge, in the same edit, both
in the flattering direction.  My first run did exactly that.  It was saved only by an accident of plumbing --
`budget_ok` rebuilds agents from NAMES, so the in-memory flip never reached the budget and the 2.5x was still
charged.  Had the budget been computed from the modified agent objects it would have returned a confident pass that
was partly an artefact of my own edit.  ANY FLAG THAT DRIVES BOTH AN EFFICACY TERM AND A HARM TERM CANNOT BE USED
TO MODEL AN INTERVENTION; the intervention needs its own field.
"""

from __future__ import annotations

#: The catalogue's only pure multiplier: contributes no kill, so a kill-ranked search cannot surface it.
THE_MULTIPLIER = "P-gp / TGF-beta-inhibitor chemosensitiser"

#: What the mechanic produced on the T CNS row before it was withdrawn.  Kept because deleting it would delete the
#: comparison that shows what the withdrawal costs (the M.81 rule: never overwrite the contrast).
WITHDRAWN_CLOSURE = {
    "row": ("T", "CNS sanctuary (behind the blood-brain barrier)"),
    "stored_today": {"rate": 0.17, "clear_day": 176.9, "binding_lineage": "E5 quiescent efflux-high lymphoid progenitor"},
    "with_the_pump_blocked": {"rate": 0.11, "clear_day": 94.0, "binding_lineage": "drug-sensitive bulk"},
    "dual_target_sweep_with_pump_blocked": {1.00: 0.11, 0.90: 0.12, 0.80: 0.13, 0.70: 0.15, 0.60: 0.17, 0.50: 0.20},
    "budget_passed_at_every_dose": True,
    "the_corner_would_dissolve": "closure no longer needs >= 0.95, so the disjoint interval would vanish",
    "status": "WITHDRAWN -- contradicted by E5's own cited measurements, below",
}

#: The measurements that withdraw it.  Both are interventions of the chemosensitiser's OWN CLASS, against E5's
#: population, and both are negative.  Quoted from the escape's `evidence` field, not re-derived.
WHY_WITHDRAWN = (
    ("PMID 23167606", "side-population cells efflux-high, NOT shifted by verapamil"),
    ("PMID 23820219", "same finding, independent report"),
    ("PMID 28357033", "valspodar did not change progenitor counts"),
)

#: Every escape in this ledger that effluxes substrates, and whether the reverser reaches it -- WITH THE REASON.
#: Before M.120 this was decided by `escape is PGP` and no reason was recorded for either exclusion.
REVERSER_SCOPE = {
    "P-glycoprotein / ABCB1 efflux": {
        "reverser_applies": True,
        "reason": "the reverser is a P-gp inhibitor and this escape IS the P-gp pump; same transporter",
    },
    "BCRP / ABCG2 efflux": {
        "reverser_applies": False,
        "reason": "ABCG2 is a DIFFERENT transporter with a different inhibitor pharmacology; a P-gp inhibitor is "
                  "not a BCRP inhibitor, so the reverser has no claim on this escape. Recorded as a scientific "
                  "reason in M.120; before that it was excluded only by not being the same Python object.",
    },
    "E5 quiescent efflux-high lymphoid progenitor": {
        "reverser_applies": False,
        "reason": "MEASURED AND NEGATIVE against this population: side-population efflux not shifted by verapamil "
                  "(PMID 23167606, 23820219) and valspodar did not change progenitor counts (PMID 28357033). "
                  "Both are P-gp inhibitors, i.e. the reverser's own class. This is the strongest of the three "
                  "entries -- an exclusion by measurement rather than by pharmacological inference.",
    },
}

#: The flag that does two jobs.  Named so a guard can assert the trap is still documented.
DOUBLE_DUTY_FLAG = {
    "field": "efflux_substrate",
    "job_1_efficacy": "core/regimen.covers -- a substrate is not effective against an effluxing escape",
    "job_2_harm": "core/lymphoma_grounded.regimen_profiles -- a substrate's organ load is multiplied by the "
                  "co-dose multiplier when a reverser is present",
    "consequence": "flipping it to model a blocked pump grants the benefit and removes the harm charge in one "
                   "edit, both flattering. An intervention needs its own field, never a reuse of this one.",
}


def the_multiplier_axis_was_searched_and_closed_then_withdrawn() -> dict:
    """The verdict on the relayed question: does a pure multiplier sit outside the corner's disjoint interval?"""
    return {
        "question": "an agent that multiplies another's kill is charged on different axes -- does it escape the "
                    "corner's immune budget?",
        "answer": "YES on the charging, NO on the biology. The chemosensitiser loads no immune axis, so it does sit "
                  "outside the disjoint interval, and with the pump blocked the corner dissolves. But the pump is "
                  "not blockable in THIS population: two P-gp inhibitors were tried against it and neither shifted "
                  "it. So the axis is correctly searched and correctly yields nothing here.",
        "corner_status": "OPEN, unchanged, 0.17/day share 0.694",
        "what_would_move_it": "a reverser acting on a transporter OTHER than P-gp, since the negative results are "
                             "P-gp-specific and E5 is characterised only as 'efflux-high'. That is a different "
                             "agent class, not a revision of this one.",
        "withdrawn": WITHDRAWN_CLOSURE,
        "why": WHY_WITHDRAWN,
    }


def every_effluxing_escape_has_a_recorded_reason() -> bool:
    """The repair: no escape is excluded from the reverser by object identity alone."""
    return all(len(v["reason"]) > 80 for v in REVERSER_SCOPE.values())
