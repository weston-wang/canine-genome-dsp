"""M.129: ARE VACCINES WEIGHED PROPERLY ON THIS LINE? Wes asked (2027-01-01): "Are you weighing vaccines properly?
I worry some of the conditions you set are ruling out vaccines." The answer is NO, TWO CONDITIONS WERE RULING THEM
OUT, and neither is the one the record had been discussing.

WHAT THIS LINE CARRIES: three active-immunotherapy agents -- the APAVAC-type autologous tumour vaccine, the dTERT
genetic vaccine, and the autologous T-cell add-back. All three on Axis.IMMUNE_EFFECTOR, all three with
vulnerable_to={'antigen_presentation'}.

=== THE CONDITION THE RECORD HAD BEEN DISCUSSING, AND IT IS SOUND ===

Antigen presentation. All three need MHC-I, which is why they were ruled out of the both-markers-lost case. CHECKED
FOR OVER-GENERALISATION and it has not over-generalised: the flag blocks them against the antigen-presentation
escape and nothing else, which is correct -- a vaccine really is defeated by loss of presentation.

=== CONDITION ONE THAT WAS RULING THEM OUT: division_gated=True ===

Applied in core/regimen.Agent.reaches(), NOT in covers() -- `if escape.requires_division is False and
self.division_gated: return False`. So it is not a coverage statement, it is an absolute bar, and EXACTLY TWO
escapes carry requires_division=False:
    E5 quiescent efflux-high lymphoid progenitor
    drug-tolerant persister (non-dividing)
Those are the two lineages that decide this line's hardest rows -- E5 is the argmax on the open T CNS corner and is
the reason the closer was brought in at all. So all three vaccines were barred from the deciding lineages AT ANY
POTENCY AND ANY DOSE, permanently.

IT WAS AN ASSUMPTION AND THE CATALOGUE SAYS SO. APAVAC's own potency_evidence reads "Treated as acting on regrowing
cells only: NO PERSISTER EFFECT (ASSUMED, NOT SHOWN)", and the neighbouring comment calls assuming division-gating
"conservative" where cycle-independence "is not shown". Under rule 13 that is an exclusion for ABSENCE OF DATA, which
is the one ground the rule forbids.

AND IT IS INCONSISTENT INSIDE ITS OWN AXIS. Of eight IMMUNE_EFFECTOR agents here, FIVE are division_gated=False --
both CAR-Ts, the CD3xCD20 engager, the allogeneic graft and the anti-CD20 antibody (that one explicitly, so that it
kills the quiescent progenitor). The only three marked True are exactly the three active-immunotherapy agents. A
cytotoxic lymphocyte kills by perforin/granzyme and Fas ligation whichever instruction it received, so the same
effector mechanism was being treated as cycle-independent for five agents and cycle-dependent for three.

"CONSERVATIVE" IS THE WRONG FRAME FOR THIS CLASS, and that is the general lesson. For a cytotoxic drug, assuming
division-gating removes some kill -- genuinely conservative. For an agent whose whole claim under this project's bar
is ROUTE TWO, a mechanism that keeps killing after dosing stops, it removes the agent from the only lineages where
that claim could ever matter. A default adopted for conservatism became a structural disqualification.

=== THE MEASUREMENT THAT CONTRADICTS IT (rule 14: search the proxy, not the concept) ===

The concept "can immune killing reach a non-dividing tumour cell" returns nothing. Its PROXY is the quiescent CML
stem cell -- the canonical drug-tolerant non-cycling leukaemic cell, defined by resisting a cycle-dependent drug --
and whether lymphocytes alone clear it. That is measured, in patients:

  PMID 8259165 (Porter 1994, NEJM, doi 10.1056/NEJM199401133300204): 11 patients with CML relapsed after allogeneic
  BMT given interferon alfa-2b plus DONOR MONONUCLEAR CELL INFUSIONS. 6 of 8 in stable phase reached COMPLETE
  MOLECULAR REMISSION -- no bcr/abl transcripts at a sensitivity of ONE leukaemic cell in ONE MILLION. No
  conditioning, no cytotoxic drug: lymphocytes.
  PMID 9684928 (Helg 1998, doi 10.3109/10428199809068567): durable complete remission AT THE MOLECULAR LEVEL in more
  than 70% of CML patients treated at early relapse; "DLI is a direct demonstration of the graft-versus-leukemia
  effect".
  PMID 9372031 (van Rhee and Kolb 1995, doi 10.1097/00062752-199502060-00005): in chronic-phase CML the remissions
  were of good quality with an actuarial relapse rate UNDER 20% AT 3 YEARS.

So lymphocyte-mediated killing demonstrably clears a population that a cycle-dependent drug cannot, in the
compartment at issue, to 1e-6. The assumption is not unmeasured; it is CONTRADICTED.

=== WHAT TRANSFERS AND WHAT DOES NOT (rule 15) ===

DLI is ALLOGENEIC lymphocytes against minor histocompatibility antigens -- mechanistically nearer this line's graft
(already division_gated=False) than an autologous vaccine. So:
  TRANSFERRED: cycle-independence OF THE MECHANISM. It is a property of how a cytotoxic lymphocyte kills, not of
    what instructed it, and it is the only property the comparison supports.
  NOT TRANSFERRED: the MAGNITUDE. Nothing here says an autologous vaccine raises a response of DLI's size, so every
    vaccine keeps its own outcome-derived potency, unchanged.
AND THE POTENCY STAYS CONSERVATIVE BY CONSTRUCTION: outcome_kill() derives k = g(1 - 1/ratio) "treating the agent as
acting only on regrowing cells", so the division-gated assumption is ALSO baked into the potency figure. It was
being charged TWICE -- once in the rate and once as an absolute bar. Removing the bar while leaving the rate derived
from regrowth alone keeps the unfavourable half of the assumption in place, which is the conservative reading.

=== CONDITION TWO, AND IT IS WHY NO VACCINE IS IN EITHER BRAIN ROW: access = 0 ===

APAVAC is built with access `1.0 if sys_ else 0.0` and its potency_evidence says "No brain data, so brain access 0."
Same for the others. So NEITHER CNS ROW CONTAINS A VACCINE AT ALL -- including the one row that is still open.
THE CATEGORY ERROR: a vaccine given in the periphery does not itself have to cross the blood-brain barrier. Its
EFFECTOR does, and the effector is a trafficking lymphocyte. Setting the vaccine's brain access to zero charges the
vaccine with the pharmacokinetics of a molecule. Its proxy (rule 14) is activated-lymphocyte entry into CNS, which is
measured -- it is the basis of CNS autoimmunity and of CAR-T activity in CNS lymphoma, and this very catalogue
carries an intraventricular CAR-T and a CNS engager.
LEFT OPEN RATHER THAN FIXED, deliberately: correcting it needs a trafficking fraction for a vaccine-induced response
into canine CNS, and inventing one would instantly make a vaccine the best answer to the open row -- the exact
repeated mistake the project's own notes warn about. Recorded here as a NAMED UNSCORED ITEM with its proxy named.

=== THE THIRD ASYMMETRY: CHARGED HARM WHILE CREDITED NOTHING ===

All three carry an IMMUNE_MEDIATED load (APAVAC 0.05, dTERT 0.05, add-back 0.10) against dose-limiting events that
read, verbatim: "no adverse events recorded in 300 dogs", "no adverse effects in 52 vaccinated dogs", "no
complications reported in 8 infused dogs". So harm was charged on trials reporting none, while the kill was
suppressed by two absence-defaults at once. That is the exact mirror of the induction doxorubicin that sat in the
ledger charged ZERO cycles, and it runs the other way. The loads are NOT removed -- a zero-event series bounds a rate
by rule of three rather than proving zero -- but the asymmetry is recorded, because charging harm at a bound while
zeroing kill at a bound is not neutral.

=== WHAT THE VACCINES' OWN EVIDENCE SAYS ABOUT PERSISTENCE, WITH ITS DIRECTION ===

Their trials report DURATIONS, and a duration bounds persistence FROM ABOVE rather than supporting it. APAVAC:
median lymphoma-specific survival 413 vs 165 days, RCT time-to-progression 304 vs 41 days -- and, in the entry's own
words, "3-year survival 10% vs 8% (THE TAIL IS FLAT)". A flat tail is the decisive sentence: the dogs progressed.
So the vaccine's own best evidence says it DELAYS rather than removes, which under this project's bar is HOLDING and
earns nothing on its own. THE HONEST VERDICT IS THEREFORE NOT "vaccines close the line" -- it is that they are
CONTRIBUTORS whose contribution was being suppressed by two conditions that do not survive inspection.

=== WHAT CORRECTING CONDITION ONE IS WORTH, AND IT RUNS IN OUR FAVOUR SO IT IS LABELLED AS A BOUND CORRECTION ===

  B systemic: requirement 0.04/day unchanged, clear day 148.1 -> 123.2  (25 days sooner)
  T systemic: requirement 0.05 -> 0.04/day,  clear day 242.8 -> 213.2  (30 days sooner AND a lower requirement)
  Both CNS rows: UNCHANGED, because condition two keeps every vaccine out of them.
Neither body row was open, so this closes nothing new; it widens the margin on rows already closed and shortens the
clock, which is the thing a margin objective cannot see. Per the standing rule, a favourable correction is applied
and labelled as a correction to a bound, not reported as progress in the medicine.
"""

from __future__ import annotations

VACCINES = ("autologous tumour vaccine (APAVAC-type, HSPPC + hydroxyapatite)",
            "dTERT genetic vaccine (Tel-eVax-type)",
            "autologous T-cell add-back after chemotherapy")

#: The two escapes a division-gated agent can never reach. Both decide this line's hardest rows.
BARRED_FROM = ("E5 quiescent efflux-high lymphoid progenitor", "drug-tolerant persister (non-dividing)")

CYCLE_INDEPENDENCE_TRANSFER = {
    "property_transferred": "cycle-independence OF THE KILLING MECHANISM, nothing else",
    "from": "donor lymphocyte infusion in CML, clearing the quiescent CML stem cell",
    "evidence": ("PMID 8259165: 6 of 8 stable-phase CML reached complete MOLECULAR remission, bcr/abl undetectable "
                 "at 1 cell in 1e6, on interferon plus donor mononuclear cells, no conditioning and no cytotoxic",
                 "PMID 9684928: durable molecular remission in >70% of CML treated at early relapse; DLI called a "
                 "direct demonstration of graft-versus-leukaemia",
                 "PMID 9372031: chronic-phase remissions of good quality, actuarial relapse under 20% at 3 years"),
    "why_it_is_the_right_proxy": "the quiescent CML stem cell is the canonical non-cycling drug-tolerant leukaemic "
                                 "cell, defined by resisting a cycle-dependent drug; lymphocytes alone cleared it "
                                 "to 1e-6, so lymphocyte killing is not cycle-gated",
    "direction": "REMOVES A STRUCTURAL BAR. It supplies no rate and raises no potency. DLI is allogeneic, so the "
                 "MAGNITUDE does not transfer to an autologous vaccine and is not taken.",
    "what_is_NOT_transferred": "the size of the response. Every vaccine keeps its own outcome-derived potency.",
    "still_conservative_because": "outcome_kill() derives k = g(1 - 1/ratio) by treating the agent as acting on "
                                  "REGROWING CELLS ONLY, so the division-gated assumption is also inside the rate. "
                                  "It was charged twice; removing the absolute bar leaves the unfavourable half in.",
}

#: Condition two, named and deliberately NOT fixed.
BRAIN_ACCESS_IS_AN_OPEN_ITEM = {
    "what": "every vaccine carries brain access exactly 0, so neither CNS row contains one -- including the open row",
    "stated_reason_in_the_catalogue": "'No brain data, so brain access 0'",
    "the_category_error": "a vaccine given peripherally need not cross the barrier itself; its EFFECTOR does, and "
                          "the effector is a trafficking lymphocyte. Zero access charges the vaccine with a "
                          "molecule's pharmacokinetics.",
    "the_proxy_to_search": "activated-lymphocyte entry into CNS -- the basis of CNS autoimmunity and of CAR-T "
                           "activity in CNS lymphoma; this catalogue already carries an intraventricular CAR-T "
                           "and a CNS engager",
    "why_not_fixed_here": "it needs a trafficking fraction for a vaccine-induced response into canine CNS. Inventing "
                          "one would instantly make a vaccine the best answer to the one open row, which is the "
                          "repeated mistake this project's notes warn about. UNSCORED, not closed.",
}

#: Harm charged against trials that recorded no events, while kill was suppressed by two absence-defaults.
THE_ASYMMETRY = {
    "loads": {"autologous tumour vaccine (APAVAC-type, HSPPC + hydroxyapatite)": ("IMMUNE_MEDIATED", 0.05),
              "dTERT genetic vaccine (Tel-eVax-type)": ("IMMUNE_MEDIATED", 0.05),
              "autologous T-cell add-back after chemotherapy": ("IMMUNE_MEDIATED", 0.10)},
    "their_dose_limiting_events": ("no adverse events recorded in 300 dogs",
                                  "no adverse effects in 52 vaccinated dogs",
                                  "no complications reported in 8 infused dogs"),
    "verdict": "the loads STAY -- a zero-event series bounds a rate by rule of three rather than proving zero. But "
               "charging harm at a bound while zeroing kill at a bound is not neutral, and that is recorded. It is "
               "the mirror of the induction doxorubicin that sat in the ledger charged zero cycles.",
}

#: What their own evidence says about the thing a vaccine is supposed to supply.
PERSISTENCE_DIRECTION = {
    "figures": "APAVAC median lymphoma-specific survival 413 vs 165 d; RCT time-to-progression 304 vs 41 d",
    "direction": "DOWNWARD on persistence. A duration bounds persistence FROM ABOVE rather than supporting it, and "
                 "the entry's own note is decisive: '3-year survival 10% vs 8% (the tail is flat)'. A flat tail "
                 "means the dogs progressed.",
    "consequence": "under this project's bar a vaccine alone DELAYS rather than removes, which is HOLDING and earns "
                   "nothing. So the verdict is not that vaccines close this line; it is that they are CONTRIBUTORS "
                   "whose contribution was suppressed by two conditions that do not survive inspection.",
}

#: Measured, before and after correcting condition one. Labelled as a bound correction, not as medicine.
WHAT_THE_CORRECTION_IS_WORTH = {
    ("B", "systemic"): {"before": (0.04, 148.1), "after": (0.04, 123.2), "change": "25 days sooner, same rate"},
    ("T", "systemic"): {"before": (0.05, 242.8), "after": (0.04, 213.2), "change": "30 days sooner AND a lower rate"},
    ("B", "CNS"): {"before": None, "after": None, "change": "unchanged -- condition two keeps vaccines out"},
    ("T", "CNS"): {"before": None, "after": None, "change": "unchanged -- condition two keeps vaccines out"},
    "framing": "neither body row was open, so this closes nothing new: it widens a margin and shortens a clock on "
               "rows already closed. A favourable correction, applied and labelled as a correction to a bound.",
}


def which_conditions_were_ruling_vaccines_out() -> dict:
    """Wes's question, answered as an audit."""
    return {
        "question": "Are you weighing vaccines properly? I worry some of the conditions you set are ruling out "
                    "vaccines. (Wes, 2027-01-01)",
        "answer": "TWO conditions were, and neither is the antigen-presentation one the record had been discussing. "
                  "(1) division_gated=True, an assumption the catalogue itself labels 'assumed, not shown', barring "
                  "all three from the only two escapes that decide this line -- CONTRADICTED by donor lymphocyte "
                  "infusion clearing the quiescent CML stem cell to 1e-6. (2) brain access exactly 0, which keeps "
                  "every vaccine out of both CNS rows including the open one, and which charges a vaccine with a "
                  "molecule's pharmacokinetics when its effector is a trafficking lymphocyte. The first is "
                  "corrected; the second is named and left unscored rather than filled with an invented number.",
        "antigen_presentation_ruling": "SOUND and not over-generalised -- it blocks them against the "
                                       "antigen-presentation escape and nothing else, which is correct.",
        "but_do_not_overclaim": PERSISTENCE_DIRECTION["consequence"],
        "worth": WHAT_THE_CORRECTION_IS_WORTH,
        "still_open": BRAIN_ACCESS_IS_AN_OPEN_ITEM,
        "asymmetry": THE_ASYMMETRY,
    }


def the_transfer_states_its_direction() -> bool:
    """Rule 15: a cross-source transfer carries a written comparison and a direction before it is used."""
    t = CYCLE_INDEPENDENCE_TRANSFER
    return bool(t["direction"] and t["what_is_NOT_transferred"] and len(t["evidence"]) >= 3)


# === M.130: THE OUTCOME-RATIO POTENCY IS MATHEMATICALLY CAPPED BELOW THE GROWTH RATE. Relayed from spleen, and it ===
# === is the most transferable defect of the day. FIVE agents here carry it, and THREE of them are these three.  ===
#
# THE FORM. `core.lymphoma_universe.outcome_kill(ratio) = g * (1 - 1/ratio)`, with g the growth bar. As ratio -> inf,
# k -> g FROM BELOW and never reaches it: 2.55 -> 0.0549, 4.76 -> 0.0713, 10 -> 0.0813, 100 -> 0.0894,
# 1e6 -> 0.0903. So ANY agent whose potency is built this way has a kill STRICTLY LESS THAN GROWTH, at every dose
# and every duration, and therefore CANNOT CLEAR ANYTHING ALONE -- not because it is weak but because of the shape of
# the evidence it was derived from.
#
# WHO CARRIES IT HERE. Five agents, against a growth bar of 0.0903/day:
#     APAVAC vaccine                0.0549   outcome_kill(2.55)
#     dTERT vaccine                 0.0278   0.5 * (0.0 + outcome_kill(2.6)) -- HALF of an already-capped figure,
#                                            because the PFS arm is 11.4 vs 11.3 weeks, i.e. flat, and is averaged in
#     autologous T-cell add-back    0.0713   outcome_kill(4.76)
#     rabacfosadine                 0.0830   gi.rabacfosadine_outcome_kill, "the same rule as outcome_kill"
#     cyclophosphamide              0.0808   gi.cyclophosphamide_outcome_kill, the same rule
# THE FIRST THREE ARE EXACTLY THE THREE AGENTS M.129 FOUND WRONGLY DIVISION-GATED. Both defects land on the same
# three agents, so the class was suppressed twice over by two independent mechanisms.
#
# NOTE WHAT IS *NOT* TRUE, because it would be easy to overstate: OUTCOME-GRADING IS NOT THE PROBLEM. Plenty of
# outcome-graded agents here sit well above the growth bar -- doxorubicin 0.28, the CAR-Ts 0.20, the engager 0.16,
# thiotepa 0.13, the graft 0.106. The cap belongs to the RATIO-OF-DURATIONS FORM, not to outcome calibration.
#
# IS THE ARITHMETIC WRONG? NO, AND THIS IS THE PART THAT MATTERS. The derivation is internally correct: it asks what
# per-day kill, applied to a population that is still net-growing, produces the observed prolongation. A FINITE
# prolongation means the tumour still progressed, so net growth stayed positive, so kill < growth. Correct, for an
# agent measured on a progressing tumour.
# THE DEFECT IS THE REGIME, NOT THE MATHS. The figure is then used in a CLEARING calculation, which asks whether a
# lineage reaches below one cell. An agent whose rate was derived from a cohort that progressed can never, by
# construction, drive anything to zero -- so a search that offers it and reports "this cannot clear" is RESTATING THE
# DERIVATION, not finding anything about the agent. It is a floor measured in the wrong regime, and on the page it
# is indistinguishable from a genuinely weak agent.
#
# WHAT FOLLOWS, AND WHAT DOES NOT. The figure is admissible as a FLOOR with direction UPWARD. It is inadmissible as
# the basis for any statement that the class cannot clear, which is circular. No number is invented here: a cure
# fraction needs a trial reporting a PLATEAU, not a ratio.
# AND FOR APAVAC THE UNFAVOURABLE CONCLUSION SURVIVES ANYWAY, ON NON-CIRCULAR GROUNDS: its own entry records
# "3-year survival 10% vs 8% (the tail is flat)". A flat tail is direct evidence of no cure fraction, independent of
# the derivation. So "a vaccine alone does not remove the disease" stands; "a vaccine cannot contribute to clearing"
# does not, and that is the claim the cap was silently supporting.

GROWTH_BAR = 0.0903

#: agent -> (potency, the ratio form it came from). Every one is strictly below GROWTH_BAR by construction.
CAPPED_BY_THE_RATIO_FORM = {
    "autologous tumour vaccine (APAVAC-type, HSPPC + hydroxyapatite)": (0.0549, "outcome_kill(2.55)"),
    "dTERT genetic vaccine (Tel-eVax-type)": (0.0278, "0.5 * (0.0 + outcome_kill(2.6)); the PFS arm is flat"),
    "autologous T-cell add-back after chemotherapy": (0.0713, "outcome_kill(4.76)"),
    "rabacfosadine": (0.0830, "rabacfosadine_outcome_kill, same rule"),
    "cyclophosphamide": (0.0808, "cyclophosphamide_outcome_kill, same rule"),
}

THE_CAP = {
    "form": "k = g * (1 - 1/ratio), supremum exactly g, never attained",
    "consequence": "kill < growth at every dose and duration, so the agent cannot clear alone -- a property of the "
                   "evidence's shape, not of the biology, and indistinguishable from weakness on the page",
    "the_arithmetic_is_correct": "a finite prolongation means the tumour progressed, so net growth stayed positive, "
                                 "so kill < growth. Right for an agent measured on a progressing tumour.",
    "the_defect_is_the_regime": "the figure is then used in a CLEARING calculation. A search that offers it and "
                                "reports 'cannot clear' restates the derivation rather than finding anything.",
    "admissible_as": "a FLOOR, direction UPWARD",
    "inadmissible_as": "grounds for any claim that the class cannot clear -- that is circular",
    "not_invented": "no replacement number. A cure fraction needs a trial reporting a PLATEAU, not a ratio.",
    "apavac_conclusion_survives_non_circularly": "its own entry records 3-year survival 10% vs 8%, the tail is flat, "
                                                 "which is direct evidence of no cure fraction and independent of "
                                                 "the derivation",
    "outcome_grading_is_not_the_problem": "doxorubicin 0.28, CAR-Ts 0.20, engager 0.16, thiotepa 0.13, graft 0.106 "
                                          "are all outcome-graded and all well above the bar; the cap belongs to "
                                          "the ratio-of-durations form alone",
}


def every_ratio_derived_potency_is_below_growth() -> bool:
    """The cap is structural, so this must hold for all of them or the form has changed."""
    return all(k < GROWTH_BAR for k, _ in CAPPED_BY_THE_RATIO_FORM.values())
