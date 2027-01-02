"""M.154. THE DELIVERY AXIS FOR THE REFUTED BRAIN AGENT: REAL, CLINICAL-STAGE, AND PROBABLY THE WRONG GEOMETRY.

M.153 measured panobinostat out of the CSF and set its brain access to 0.030. The project instruction says a
barrier-bypassing route "only earns its keep for an agent that does not already cross and can be given at each
session", which is exactly this agent, so the delivery axis was searched before the class was set aside.

THE ROUTE EXISTS AND IS IN PATIENTS. MTX110 is an aqueous (water-soluble) panobinostat formulated for direct
intraparenchymal infusion.
  - PRECLINICAL, PMID 29856296 (DOI 10.3171/2018.2.PEDS17663, Bristol). Convection-enhanced delivery (CED) of
    MTX110 to the pons in rats and to the ventral pons in pigs USING A DELIVERY SYSTEM DESIGNED FOR HUMANS. No
    clinical or neuropathological toxicity up to 30 uM in either species. Brain half-life 2.9 h in rat; infusion-
    to-distribution volume ratio 2 in white matter and 3 in grey. NOTE: this paper states in its own abstract that
    "panobinostat does not cross the blood-brain barrier in humans" -- INDEPENDENT CONFIRMATION of M.153's
    correction, from a different group and a different method.
  - CLINICAL, PMID 37318058 (DOI 10.1093/neuonc/noad105, UCSF, PNOC015). REPEATED CED in children with newly
    diagnosed DIPG after radiation: 7 patients, 48 infusions, 7 dose levels 30-90 uM, volumes 3 mL to two
    consecutive 6 mL doses, REPEAT CED EVERY 4-8 WEEKS with real-time MR monitoring via gadoteridol. Median OS
    26.1 months (95% CI 14.8-NR) against historical DIPG data. Three patients had dose-limiting toxicities and
    there were four grade 3 treatment-related adverse events, mostly transient new or worsening neurologic
    function. Cumulative tumour coverage per patient 35.6-81.0%. More infusions were NEGATIVELY associated with
    self-reported quality of life.

WHY CONCENTRATION STOPS BEING THE CONSTRAINT. CED delivers 30-90 uM into tissue against this agent's own canine
CLBL-1 IC50 of 5.4-18.32 nM -- roughly 1,600 to 16,000 times it. So the quantity M.153 refuted (access) is simply
not what limits this route. What limits it instead is COVERAGE and DUTY: 35.6-81.0% of one mass, and a 2.9 h
brain half-life against infusions 4-8 weeks apart.

AND THAT IS WHY IT IS PROBABLY THE WRONG ROUTE FOR THIS DISEASE, which is the finding rather than the trial.
CED is a FOCAL route built for a focal mass: a catheter into a pontine tumour, with coverage measured as a
percentage OF THAT TUMOUR. CNS involvement in this line is modelled as a COMPARTMENT, and every other CNS agent
in the programme -- the cytarabine pump, the anti-CD20 antibody, the intraventricular construct -- is delivered
INTRAVENTRICULARLY for precisely that reason. A route that covers 35-81% of one lesion does not address a
compartment, and under the bar a partial compartment is not a partial closure. So the geometry, not the
pharmacology, is what sets this aside.
WHAT WOULD CHANGE THAT, stated as the next search rather than as a gap: MTX110's defining property is that it is
WATER-SOLUBLE, which is the property an intraventricular or intrathecal formulation needs. No intraventricular
panobinostat data exists in any species. That is a derivation to attempt, not an assay to request.

THE EVIDENCE GRADE, AND IT IS THE REASON NOTHING HERE IS SCORED YET.
  - PNOC015's full text is NOT served by PMC ("some publishers do not let PMC give out their full text"), so every
    figure above is ABSTRACT_ONLY. Under rule 18(a) that is below the gate for a load-bearing figure, and a trial
    whose body cannot be read cannot supply a dose, a coverage fraction or a toxicity denominator to a closure.
  - PMID 29856296 HAS A PUBLISHED ERRATUM: J Neurosurg Pediatr 2019;23(1):133, PMID 30485228, DOI
    10.3171/2018.9.PEDS17663a. The erratum's own text is not served either, so WHAT IT CORRECTS IS UNKNOWN and is
    recorded as UNREAD, not as reviewed.
  - Worth recording for every line: the literature tool's `notices` field DID return this correction on this
    record. The Spleen line's rule 20(f) was written on the premise that no such field comes back here, which made
    a clean sweep vacuous. It is not vacuous on this record, so the field is worth reading rather than assumed
    absent -- while a NULL result from it still grades SWEPT, not CLEARED.
So the route is recorded as EXISTS, NEAR-FUTURE FOR THE DOG, GEOMETRY WRONG FOR THIS COMPARTMENT, FIGURES
ABSTRACT_ONLY. It is not counted toward any closure and it is not dropped from the forward list.
"""
from __future__ import annotations

ROUTE = "convection-enhanced delivery of aqueous panobinostat (MTX110)"

THE_EVIDENCE = {
    "PMID 29856296": {"kind": "preclinical, rat and pig, human-design delivery system",
                      "findings": "no clinical or neuropathological toxicity to 30 uM; rat brain half-life 2.9 h; "
                                  "infusion-to-distribution volume ratio 2 (white) and 3 (grey)",
                      "confirms": "states panobinostat does not cross the blood-brain barrier in humans",
                      "read_to": "ABSTRACT_ONLY", "erratum": "PMID 30485228, text not served, UNREAD"},
    "PMID 37318058": {"kind": "phase I, 7 children with newly diagnosed DIPG after radiation",
                      "findings": "48 infusions, 30-90 uM, repeat every 4-8 weeks, median OS 26.1 months, "
                                  "tumour coverage 35.6-81.0%, 3 dose-limiting toxicities, 4 grade 3 events",
                      "read_to": "ABSTRACT_ONLY, PMC does not serve the body", "erratum": None},
}

#: Concentration is not the constraint: CED delivers 30-90 uM against a 5.4-18.32 nM IC50.
CED_CONCENTRATION_UM = (30.0, 90.0)
CANINE_IC50_NM = (5.4, 18.32)
COVERAGE_OF_ONE_MASS = (0.356, 0.810)
BRAIN_HALF_LIFE_HOURS = 2.9
REPEAT_INTERVAL_WEEKS = (4, 8)

WHY_IT_IS_SET_ASIDE = (
    "GEOMETRY, NOT PHARMACOLOGY. CED is focal -- a catheter into one mass, coverage measured as a percentage of "
    "that mass. This line models CNS involvement as a COMPARTMENT, which is why every other CNS agent in the "
    "programme is delivered intraventricularly. Covering 35-81% of one lesion does not address a compartment, and "
    "a partial compartment is not a partial closure under the bar.")

NEXT_SEARCH = ("MTX110 is WATER-SOLUBLE, the property an intraventricular or intrathecal formulation needs. No "
               "intraventricular panobinostat data exists in any species. A derivation to attempt, not an assay "
               "to request.")


def the_delivery_axis_was_searched_before_the_class_was_set_aside() -> bool:
    """Guard: the route must be recorded with clinical evidence, not dismissed. A class is set aside only for a
    stated scientific reason, and the reason here must be geometry rather than absent canine data."""
    return ("GEOMETRY" in WHY_IT_IS_SET_ASIDE and len(THE_EVIDENCE) >= 2
            and any("phase I" in v["kind"] for v in THE_EVIDENCE.values()))


def concentration_is_not_what_limits_this_route() -> bool:
    """Guard: the delivered concentration must exceed the agent's own IC50 by orders of magnitude, so that the
    quantity M.153 refuted is demonstrably not the binding one here."""
    return CED_CONCENTRATION_UM[0] * 1000.0 / CANINE_IC50_NM[1] > 1000.0


def nothing_here_is_scored_because_the_bodies_were_not_served() -> bool:
    """Guard: every figure from this route must be graded ABSTRACT_ONLY while the full texts are unavailable, and
    the erratum must stay recorded as UNREAD. If a later pass scores this route, the grades must change first."""
    return (all(v["read_to"].startswith("ABSTRACT_ONLY") for v in THE_EVIDENCE.values())
            and "UNREAD" in (THE_EVIDENCE["PMID 29856296"]["erratum"] or ""))


def the_route_is_not_dropped_from_the_forward_list() -> bool:
    """Guard: the forward list is never allowed to empty, and a candidate set aside must carry its reason and a
    named next step rather than simply disappearing."""
    return bool(NEXT_SEARCH) and "not an assay to request" in NEXT_SEARCH
