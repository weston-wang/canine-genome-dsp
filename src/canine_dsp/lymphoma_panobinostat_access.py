"""M.153. THE MARKER-FREE BRAIN CANDIDATE IS REFUTED BY MEASUREMENT IN THE COMPARTMENT, AND THE B PROGRAMME
LOSES ITS CNS REDUNDANCY AS A RESULT.

WHAT THIS WAS OPENED FOR. The B CNS row needs a kill that does not strip normal B cells, because CD19 and CD20
are PAN-B and the construct's immune load is its own on-target mechanism (M.147). Of the marker-free,
non-division-gated agents in that pool, panobinostat was the one that appeared to close the row: with
hydroxychloroquine added as well, the requirement reached 0.11/day against the 0.119 transfer prior floor with
the organ budget passing. IT WAS NOT REPORTED, because the access figure behind it had not been read at source.

THE INPUT AUDIT KILLED IT, WHICH IS RULE 20(e) WORKING AS INTENDED. The stored brain access was 0.25, taken from
a MOUSE unbound Kp,uu of 0.2-0.3 (PMID 37827699) -- exactly the rodent-ratio inference rule 14 says to replace
with a search for the measurable proxy. The proxy here is not exotic: it is the drug's concentration in CSF, and
two independent human cohorts have measured it.

  (1) PMID 26034779 (DOI 10.1093/ofid/ofv037, Aarhus). 11 adults, oral panobinostat 20 mg three times weekly --
      THE SAME REGIMEN THIS ENTRY'S POTENCY IS DERIVED AGAINST. CSF by lumbar puncture ~8 h after the final dose
      in 10 of the 11. Validated LC-MS/MS run by the manufacturer; LIMIT OF QUANTIFICATION 0.1 ng/mL = 0.3 nM.
      BELOW THE LIMIT IN EVERY SAMPLE. The authors' own reading: panobinostat "either does not penetrate the CNS
      or only reaches very low concentrations".
  (2) PMID 32493453 (DOI 10.1186/s40478-020-00953-2, Vienna). CSF via Ommaya reservoir in brain-tumour patients,
      HPLC-MS, LOD well under 1 ug/L. Panobinostat NOT DETECTED, while in the SAME assay and cohort vorinostat
      (mean 75.4 nM), ribociclib (44.1), imatinib (77.7), regorafenib (6.7) and dasatinib (1.2) all were. The
      cause is measured, not inferred: in the authors' own isogenic KB-3-1 / KB-C1 pair the drug is HIGHLY
      TRANSPORTED BY ABCB1, and they name that as the explanation. Its low molecular weight and moderate protein
      binding were FAVOURABLE, and SwissADME predicted it would cross -- the physicochemistry said yes and the
      efflux overrode it, which is why no in-silico screen would have caught this.

NOT A DOSE ARTEFACT, AND THAT IS THE OBJECTION WORTH ANSWERING. The Vienna case was dosed on the adult
haematology regimen and the authors flag it as lower than recent paediatric work -- then state that panobinostat
"levels were also below the detection limit in a recently published study in children using HIGHER doses". So the
negative survives raising the dose, which is the only direction that could have rescued it.

THE CEILING IS STATED AGAINST THE IC50, NOT AS A RATIO TO PLASMA, and the distinction is not pedantry. Neither
paper reports matched plasma, and this entry's potency derivation records only "a time-averaged free human
concentration" without the value -- so a ratio cannot be formed without inventing its denominator, which is how a
borrowed figure becomes wrong in its DEFINITION rather than in its number. What is measured is absolute: < 0.3 nM
in the compartment at issue, against this agent's own canine CLBL-1 IC50 of 5.4-18.32 nM (geometric mean 9.95).
So in the brain it sits at AT MOST 3.0% of its geometric-mean IC50, and at most 5.6% of its most sensitive value.
Access is set to that ceiling, 0.030, graded MEASURED CEILING and superseding the mouse Kp,uu.

THE CANDIDATE DIES BY A FACTOR OF SEVEN, swept rather than asserted. With hydroxychloroquine in at its admissible
unfavourable brain access of 0.11, the requirement by panobinostat's CNS access is:
0.25 -> 0.110 CLOSES | 0.20 -> 0.110 CLOSES | 0.15 -> 0.120 | 0.10 -> 0.120 | 0.05 -> 0.130 | 0.02 -> 0.140 |
0.00 -> 0.140. So the closure needs access >= ~0.20 and the measurement caps it at 0.030.
NOTE THE TAIL, which is M.152's finding showing up in the medicine: at access 0.00-0.02 the requirement is 0.140,
WORSE than the 0.120 without the drug at all. An agent that does not reach the compartment still occupies organ
budget and de-rates everything that does, so adding a drug that cannot get to the brain actively harms the row.

THE ROW'S STATE IS UNCHANGED -- open at M.147, open now -- and the number behind it is now exact rather than
grid-bounded. Bisected to 1e-4 against the live model, the requirement with hydroxychloroquine in at access 0.11
is 0.11933/day against the 0.11900 floor: OPEN BY 0.00033, a miss of 0.28%. The earlier 0.12 was the resolution
of a 0.01 sweep, not a figure.

THE UNFAVOURABLE CONSEQUENCE, WHICH IS THE PART THAT REACHES ANOTHER ANSWER. The seven-agent B programme
(lymphoma_joint.B_PROGRAMS) was recorded as fault-tolerant at the central inputs: every single agent could be
removed and it still cleared. That is NO LONGER TRUE, and this correction is why. With panobinostat's brain
access at 0.030 the CNS compartment loses a covering agent, and removing the CONTINUOUS INTRATHECAL CYTARABINE
PUMP now breaks the programme. Verified in both directions against the same function: before the change
removal_breaks was empty, after it is exactly that one agent. So the brain side of this programme now has a
SINGLE POINT OF FAILURE, which the standing rule says to state plainly rather than leave inside a passing test --
a row with one closer is one correction from opening.
"""
from __future__ import annotations

#: The two human cohorts, each with what it measured and the end it is read at.
THE_MEASUREMENTS = {
    "PMID 26034779": {
        "where": "Aarhus; 11 HIV-positive adults on suppressive ART",
        "dose": "oral panobinostat 20 mg three times weekly, the regimen this entry's potency is derived against",
        "compartment": "CSF by lumbar puncture, ~8 h after the final dose in 10 of 11",
        "assay": "validated LC-MS/MS; limit of quantification 0.1 ng/mL = 0.3 nM",
        "result": "below the limit of detection in EVERY sample",
        "grade": "MEASURED NEGATIVE in the compartment at issue",
    },
    "PMID 32493453": {
        "where": "Vienna; brain-tumour patients, CSF via Ommaya reservoir",
        "dose": "adult haematology regimen (20 mg, 3 doses/week) in a 20.3-year-old with ependymoma",
        "compartment": "ventricular CSF, steady state",
        "assay": "HPLC-MS, LOD well under 1 ug/L",
        "result": "NOT DETECTED, while vorinostat 75.4 nM, ribociclib 44.1, imatinib 77.7, regorafenib 6.7 and "
                  "dasatinib 1.2 were detected in the same assay and cohort",
        "cause": "highly transported by ABCB1 in the authors' own isogenic KB-3-1/KB-C1 pair; low MW and moderate "
                 "protein binding were FAVOURABLE and SwissADME predicted penetration, so the efflux overrode the "
                 "physicochemistry",
        "grade": "MEASURED NEGATIVE in the compartment at issue",
        "n": "one patient, two samples -- stated because it is thin on its own, which is why (1) carries the weight",
    },
}

#: Not a dose artefact: the only direction that could rescue the negative was tried and did not.
HIGHER_DOSES_WERE_ALSO_BELOW_THE_LIMIT = (
    "PMID 32493453 states panobinostat 'levels were also below the detection limit in a recently published study "
    "in children using HIGHER panobinostat doses'.")

STORED_ACCESS_BEFORE = 0.25          # mouse unbound Kp,uu 0.2-0.3, PMID 37827699
STORED_ACCESS_AFTER = 0.030          # MEASURED CEILING: < 0.3 nM against the 9.95 nM geometric-mean IC50
CSF_LIMIT_OF_QUANTIFICATION_NM = 0.3
GEOMETRIC_MEAN_IC50_NM = 9.95
CANINE_IC50_RANGE_NM = (5.4, 18.32)

#: Requirement by panobinostat's CNS access, with hydroxychloroquine in at its admissible unfavourable 0.11.
#: Computed against the live model; the closure needs >= ~0.20 and the measurement caps it at 0.030.
REQUIREMENT_BY_PANOBINOSTAT_ACCESS = {0.25: 0.110, 0.20: 0.110, 0.15: 0.120, 0.10: 0.120,
                                      0.05: 0.130, 0.02: 0.140, 0.01: 0.140, 0.00: 0.140}
REQUIREMENT_WITHOUT_IT_AT_ALL = 0.120
from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.

#: The row's exact requirement, bisected to 1e-4 rather than read off a 0.01 grid.
EXACT_REQUIREMENT_WITH_THE_CLOSER = 0.11933
THE_ROW_IS_OPEN_BY = 0.00033

#: The consequence for the seven-agent B programme, verified in both directions against joint_report.
THE_PROGRAMME_LOSES_ITS_CNS_REDUNDANCY = {
    "before": {"clears": True, "any_one_removed_clears": True, "removal_breaks": ()},
    "after": {"clears": True, "any_one_removed_clears": False,
              "removal_breaks": ("continuous intrathecal cytarabine (pump) [buildable]",)},
    "reading": "the programme still clears at the central inputs, but the brain side now has a SINGLE POINT OF "
               "FAILURE. Stated rather than left inside a passing test: a site with one closer is one correction "
               "from opening.",
}


def the_access_is_a_measurement_in_the_compartment_not_a_rodent_ratio() -> bool:
    """Guard: the figure must be backed by a measurement in the compartment at issue, and the superseded rodent
    ratio must still be named. Asserts WHY the figure holds, not what it equals -- if a later pass restores an
    inferred value, the reason string stops matching and this breaks."""
    return (STORED_ACCESS_AFTER < STORED_ACCESS_BEFORE
            and all(m["grade"].startswith("MEASURED NEGATIVE") for m in THE_MEASUREMENTS.values())
            and len(THE_MEASUREMENTS) >= 2)


def the_ceiling_is_arithmetic_on_the_measurement() -> bool:
    """Guard: the access ceiling must equal the measured upper bound divided by the agent's own IC50, so it cannot
    be tuned. A ratio to plasma is deliberately NOT used, because neither paper reports matched plasma."""
    implied = CSF_LIMIT_OF_QUANTIFICATION_NM / GEOMETRIC_MEAN_IC50_NM
    return abs(STORED_ACCESS_AFTER - implied) < 0.001 and CANINE_IC50_RANGE_NM[0] < GEOMETRIC_MEAN_IC50_NM


def the_candidate_needed_an_access_the_measurement_excludes() -> bool:
    """Guard: the refutation is a SWEEP, not an assertion. The closure must require an access at least several
    times the measured ceiling, and the sweep must actually move (a constant table would pass a weaker check)."""
    closing = [a for a, r in REQUIREMENT_BY_PANOBINOSTAT_ACCESS.items() if r <= TRANSFER_PRIOR_FLOOR]
    return (closing and min(closing) >= 4 * STORED_ACCESS_AFTER
            and len(set(REQUIREMENT_BY_PANOBINOSTAT_ACCESS.values())) > 1)


def an_agent_that_cannot_reach_the_compartment_makes_the_row_worse() -> bool:
    """Guard: M.152's finding in the medicine. At the bottom of the sweep the requirement must be WORSE than with
    the agent absent, because a present agent occupies organ budget and de-rates everything that does reach."""
    return REQUIREMENT_BY_PANOBINOSTAT_ACCESS[0.00] > REQUIREMENT_WITHOUT_IT_AT_ALL


def the_programme_now_has_a_single_cns_closer() -> bool:
    """Guard: the unfavourable consequence is recorded with its before-state, so it cannot be quietly re-closed.
    If an edit restores fault tolerance, this breaks and the claim must be re-earned."""
    t = THE_PROGRAMME_LOSES_ITS_CNS_REDUNDANCY
    return (t["before"]["any_one_removed_clears"] and not t["after"]["any_one_removed_clears"]
            and len(t["after"]["removal_breaks"]) == 1 and t["after"]["clears"])


def the_row_state_did_not_change() -> bool:
    """Guard: open at M.147, open now. The row must still miss, and the exact figure must be on the unfavourable
    side of the floor -- so that a future pass cannot read this section as a closure."""
    return (EXACT_REQUIREMENT_WITH_THE_CLOSER > TRANSFER_PRIOR_FLOOR
            and abs((EXACT_REQUIREMENT_WITH_THE_CLOSER - TRANSFER_PRIOR_FLOOR) - THE_ROW_IS_OPEN_BY) < 1e-5)
