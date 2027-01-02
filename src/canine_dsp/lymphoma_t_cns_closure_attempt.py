"""M.138 -- the attempt to close the T CNS row on Wes's instruction. It does not close, it IMPROVES, and the
corner is now an inequality on a DIFFERENT axis than M.118's.

FOUR AXES SEARCHED (the project instruction says to search across axes, not doses), plus the languages.

AXIS 1, A MARKER THE MALIGNANT T CELLS CARRY AND NORMAL ONES DO NOT. This is the textbook answer to pan-T
fratricide and it is RULED OUT IN THE DOG ON SEQUENCE, already in this record:
docs/LYMPH_NODE_UNIVERSE.md:592 -- "canine TRBC1 and TRBC2 have no extracellular sequence difference (PMID
41236719), so TRBC1/TRBC2-selective antibodies or CAR-T cannot work in dogs." In humans a clonal T-cell tumour is
TRBC1-only or TRBC2-only while normal T cells are a mosaic, which is what makes the target selective; in the dog
there is no epitope to discriminate. NOT RE-RAISED AS A GAP (rule 1). CD30 is in the record too and answers False
for a stated reason: it is antigen-directed, so it MOVES the condition rather than removing it.

AXIS 2, A KILL NEEDING NO T-CELL MARKER AT ALL. Newly live because M.136/M.137 ungated the inhibitors and the
radiation. Enumerated EVERY agent in the 29-agent T CNS pool against the deciding lineage -- see THE_PROOF below.
The answer is an inequality, not a search result.

AXIS 3, DELIVERY. The intraventricular/intrathecal construct costs HALF the immune load of the systemic one for
the same effective kill, so the dose mix was swept jointly with the intrathecal pump. THIS IS WHERE THE GAIN IS.

AXIS 4, THE BUDGET RATHER THAN THE DOSE. Re-ran every candidate at the CENTRAL estimate as well as the 90th
percentile, because M.101 was an over-charging artefact and M.118 had to rule that out for the immune axis. IT IS
NOT OVER-CHARGING HERE: the corner holds centrally (1.250) as well as at the 90th (1.316).

LANGUAGES: English (PubMed). The decisive sources are a Chinese group (Fudan, PMID 27551505, via M.137) and a US
group (Minnesota, PMID 39893010); the canine TRBC finding was already in the record. No Japanese, Chinese or
Korean search was run FOR THIS SECTION specifically -- the T-cell-agent sweeps behind this catalogue
(docs/research_notes/.../human_tcell_lymphoma.md) already cover the non-US approvals (golidocitinib China,
valemetostat Japan), and nothing in this section turned on a new agent.
"""

from __future__ import annotations

GROWTH_PER_DAY = 0.0903
from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.  # the worst rate the CAR-T transfer evidence allows; at or below it, share == 1.000

WHAT_WES_ASKED = "Close that last row"

THE_DECIDING_LINEAGE_IS_CONFIRMED_NOT_ASSUMED = (
    "Run at 0.16/day, one step below the 0.17 that closes, exactly ONE lineage fails and it is "
    "'E5 quiescent efflux-high lymphoid progenitor', which RELAPSES on day 84. So the requirement is E5's and "
    "nothing else's, which is what makes the enumeration below decisive rather than indicative."
)

# --- THE PROOF: why no non-marker-directed programme can clear E5, at any dose ---------------------

#: Every agent in the T CNS pool that REACHES E5, with its effective kill (potency x access x duty) AT FULL DOSE.
#: E5 carries defeats=frozenset(), so reaching it turns only on division-gating and efflux-substrate status.
REACHES_E5_AT_FULL_DOSE = {
    "CD7-directed CAR-T (canine binder, fratricide-resistant) [buildable]": 0.1000,
    "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": 0.1000,
    "CD7-directed CAR-T, intraventricular/intrathecal [buildable]": 0.0800,
    "CD5 + CD7 dual-target CAR-T, intraventricular/intrathecal [buildable]": 0.0800,
    "allogeneic DLA-identical HCT (graft-versus-lymphoma)": 0.0241,
    "total body irradiation + transplant": 0.0056,
    "craniospinal radiotherapy": 0.0047,
    "half-body irradiation (low-dose-rate)": 0.0040,
    "prednisolone (glucocorticoid)": 0.0008,
    "autologous T-cell add-back after chemotherapy": 0.0001,
    "dTERT genetic vaccine (Tel-eVax-type)": 0.0000,
    # M.138 ADDED THIS ONE ITSELF. With brain access corrected from 0 to the measured 0.06, vorinostat becomes the
    # TWELFTH agent reaching E5 -- and it is the only non-cell-product among them that is not radiation. It is also
    # worth 1.7% of the growth bar, which is the honest size of the correction.
    "vorinostat (HDAC inhibitor)": 0.0016,
}
MARKER_DIRECTED = tuple(n for n in REACHES_E5_AT_FULL_DOSE if "CD7" in n or "CD5" in n)


def everything_that_is_not_marker_directed(
) -> float:
    """Sum of the effective kill of every E5-reaching agent that is NOT a CD5/CD7-directed product."""
    return round(sum(v for n, v in REACHES_E5_AT_FULL_DOSE.items() if n not in MARKER_DIRECTED), 4)


THE_PROOF = (
    "E5 is non-dividing and efflux-high, so of 29 agents in the T CNS pool only TWELVE reach it at all. Of those, "
    "the four with kill above the noise are ALL CD5- or CD7-directed cell products. EVERY OTHER E5-REACHING AGENT "
    "SUMMED, EACH AT FULL DOSE -- the graft, all three radiation entries, prednisolone, the T-cell add-back and the "
    "vaccine -- COMES TO 0.0409/day AGAINST A GROWTH BAR OF 0.0903/day. A sum of full doses cannot be increased by "
    "any dosing decision, so this is not a statement about the current programme: NO COMBINATION OF NON-MARKER-"
    "DIRECTED AGENTS IN THIS CATALOGUE CLEARS E5 AT ANY DOSE, and the margin is a factor of 2.2. That is an "
    "inequality between two quantities, so no later revision of one rate overturns it -- it would take a NEW AGENT "
    "that is non-dividing-competent, not an efflux substrate, and worth >0.05/day in the brain."
)

# --- AXIS 3, THE GAIN. Dose mix of the pump and the two constructs, swept jointly -----------------

#: (pump, systemic construct, intraventricular construct) -> (required rate, clear day, share, affordable at 90%)
THE_DOSE_SURFACE = {
    (0.306, 0.99, 0.017): (0.17, 176.9, 0.694, True),    # the stored row, reproduced (M.118)
    (0.000, 0.99, 0.500): (0.16, 240.6, 0.783, True),    # THE BEST AFFORDABLE POINT
    (0.000, 0.99, 0.600): (0.15, 241.8, 0.864, False),
    (0.150, 0.99, 0.750): (0.12, 176.9, 1.000, False),   # cheapest point that is a VERDICT
    (0.000, 0.99, 1.000): (0.12, 246.0, 1.000, False),
    (0.306, 0.99, 1.000): (0.09, 153.2, 1.000, False),   # the strongest row found, and the least affordable
}

THE_GAIN = {
    "move": ("Drop the continuous intrathecal cytarabine pump and spend its brain-local allowance on the "
             "intraventricular construct instead, at half dose."),
    "why_it_is_the_right_trade": (
        "The pump was consuming 97% of the CNS_LOCAL budget (load 0.60 at dose 0.306) and it is S-PHASE-GATED, so "
        "it cannot touch E5 -- the one lineage that sets the requirement. The intraventricular construct loads "
        "0.30, reaches E5, and delivers the same effective kill as the systemic one for HALF the immune load. So "
        "this is brain-local budget moving from an agent that cannot reach the deciding lineage to one that can."),
    "from": "0.17/day, day 176.9, share 0.694",
    "to": "0.16/day, day 240.6, share 0.783",
    "affordable": "at the 90th percentile AND at the central estimate (CNS_LOCAL 0.992 in both)",
    "honest_cost": "the clearing day gets LONGER, 176.9 -> 240.6, because the pump was carrying early kill.",
}

# --- AXIS 4, AND THE CORNER AS AN INEQUALITY ------------------------------------------------------

THE_CORNER = (
    "CLOSURE AS A VERDICT needs the requirement at or below the transfer prior's floor of 0.119/day, i.e. 0.12 on "
    "this grid. The cheapest point reaching it is pump 0.15 / systemic 0.99 / intraventricular 0.75, and it needs "
    "CNS_LOCAL = 1.316 at the 90th percentile and 1.250 AT THE CENTRAL ESTIMATE. The budget is 1.00. "
    "SO THE SHORTFALL IS A FACTOR OF 1.250 ON THE BRAIN-LOCAL AXIS, or 0.250 in absolute budget, AT THE CENTRAL "
    "READING. Every share-1.000 point in the surface above is over, and every affordable point is under 0.80 of "
    "the prior."
)

NOT_AN_OVER_CHARGING_ARTEFACT = (
    "Checked, because M.101 was exactly that and M.118 had to rule it out for the immune axis. The corner holds at "
    "the CENTRAL estimate (1.250), not only at the 90th percentile (1.316), so it is not the chance constraint "
    "doing it."
)

THE_BINDING_AXIS_HAS_MOVED = (
    "M.118's corner was IMMUNE_MEDIATED: closure needed the construct at >=0.95 and the central immune budget "
    "allowed <=0.70, a gap of 1.36x. With the closer in and the pump traded out, the binding axis is now "
    "CNS_LOCAL and the gap is 1.25x. NARROWER, AND ON A DIFFERENT AXIS -- so M.118's corner is superseded rather "
    "than repeated, and the row is reported against the new one."
)

WHY_IT_IS_STILL_NOT_ENGINEERABLE = (
    "Same test as M.118 and the same answer on the new axis. The CNS_LOCAL charge on the intraventricular "
    "construct is ICANS-TYPE NEUROTOXICITY AND CYTOKINE RELEASE -- 30-100% any grade, grade >=3 about 0-30% in "
    "human intraventricular CAR-T for CNS tumours -- which is the product's OWN immune activity expressed in the "
    "brain compartment, not an off-target effect. A better construct against CD5 or CD7 does not remove it. "
    "Combined with the proof above, the two statements close the search: E5 cannot be cleared without a "
    "marker-directed product, and a marker-directed product's brain and immune costs ARE its mechanism. The "
    "escape from that pair is a DIFFERENT TARGET, and the one that exists in humans is ruled out in dogs on "
    "sequence."
)

WHAT_WOULD_MOVE_IT = (
    "Three things, none of them a dose and none of them an assay on this dog. (a) A canine series reporting real "
    "intraventricular-CAR-T neurotoxicity rates: the 0.30 load is transferred from human CNS-SOLID-tumour trials "
    "with 'lymphoma intrathecal CAR-T: NOT FOUND; dogs: NOT FOUND', so it is a TRANSFER standing in for a "
    "measurement, and it is the single number the corner now turns on. (b) A non-marker-directed agent worth more "
    "than 0.05/day against a non-dividing efflux-high cell in the brain -- the proof says exactly how large it has "
    "to be. (c) A delivery route for the construct whose hazard does not land on CNS_LOCAL at all. NOT a third "
    "antigen: that route is closed in the dog on sequence."
)

VORINOSTAT_ACCESS_FIXED_AND_WHAT_IT_WAS_WORTH = (
    "Found while enumerating axis 2 and fixed: vorinostat's brain access was 0.0 with the stored reason 'no figure "
    "found', and it is the ONLY non-efflux agent among M.136's five, so it was the only one that could have "
    "reached E5. THE FIGURE WAS IN THE PAPER THE ENTRY ALREADY CITED -- PMID 39893010 gives an unbound "
    "CNS-tissue-to-plasma partition coefficient of 0.06 +/- 0.02, and the entry cites that paper for the "
    "efflux claim one line above. Same defect as M.131 (a zero at the most extreme end doing load-bearing work) "
    "and as CLAUDE.md failure 9 (the quantity was measured under another name in a paper already in the record). "
    "WORTH, STATED HONESTLY: 0.026 x 0.06 = 0.00156/day, which is 1.7% of the growth bar. IT CHANGES NO VERDICT. "
    "The correction is to the record, not to the medicine, and the row would look identical had it never been "
    "wrong."
)


def the_proof_holds_by_an_inequality_no_dose_can_overturn() -> bool:
    return everything_that_is_not_marker_directed() < GROWTH_PER_DAY


def the_corner_is_stated_at_the_central_estimate_too() -> bool:
    return ("1.250" in THE_CORNER and "CENTRAL READING" in THE_CORNER.upper()
            and "CENTRAL estimate".upper() in NOT_AN_OVER_CHARGING_ARTEFACT.upper())


def the_gain_is_real_and_its_cost_is_stated() -> bool:
    best = THE_DOSE_SURFACE[(0.000, 0.99, 0.500)]
    stored = THE_DOSE_SURFACE[(0.306, 0.99, 0.017)]
    return best[2] > stored[2] and best[3] is True and "LONGER" in THE_GAIN["honest_cost"]


def no_affordable_point_is_a_verdict_and_no_verdict_point_is_affordable() -> bool:
    """The corner, asserted against the surface rather than against the prose."""
    return (not any(s >= 1.0 - 1e-9 and ok for _, _, s, ok in THE_DOSE_SURFACE.values())
            and any(s >= 1.0 - 1e-9 for _, _, s, _ in THE_DOSE_SURFACE.values())
            and any(ok for *_, ok in THE_DOSE_SURFACE.values()))


def the_third_antigen_route_is_closed_on_canine_sequence_and_not_re_raised() -> bool:
    return "41236719" in __doc__ and "no extracellular sequence difference" in __doc__


def the_access_fix_is_reported_as_worth_nothing() -> bool:
    return ("CHANGES NO VERDICT" in VORINOSTAT_ACCESS_FIXED_AND_WHAT_IT_WAS_WORTH
            and "0.00156" in VORINOSTAT_ACCESS_FIXED_AND_WHAT_IT_WAS_WORTH)

# --- SUPERSEDED AT M.140 -------------------------------------------------------------------------------
SUPERSEDED_AT_M140 = (
    "M.138's verdict on the T CNS row is SUPERSEDED, and the arithmetic in this module is NOT withdrawn: it was "
    "correct for the budget it was computed against. What changed is the budget, not the medicine. "
    "lymphoma_clearing_objective.budget_ok floored the Jeffreys posterior at 1.0 on every axis, so each agent's "
    "stored rule-of-three bound was an ABSOLUTE FLOOR on its charge and the posterior could only ever raise a "
    "charge, never lower one. With that repaired -- and with an axis ORGAN_OF_INJURY copied from the anchored "
    "axis counting as anchored, since it is the same observation -- the row closes at 0.09/day, below the "
    "transfer prior's 0.119 floor, with the budget passing at both the 90th percentile and the central "
    "estimate. See lymphoma_t_cns_closure. The intervals this module reports as DISJOINT now OVERLAP, which is "
    "exactly what M.138's own guard was written to catch, and it caught it."
)
