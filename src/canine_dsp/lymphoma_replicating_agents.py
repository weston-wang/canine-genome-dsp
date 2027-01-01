"""M.121: THE REPLICATING-AGENT AXIS. Seeded rather than delivered, so depth stops being the obstacle -- searched
across four classes, and the most important result is a MODELLING LIMIT, not a candidate.

WHY IT WAS SEARCHED.  The second half of the relayed question behind M.120.  Every agent this line scores is
DELIVERED: its reach into a compartment is an `access` multiplier, and for the CNS sanctuary that multiplier is what
binds.  A REPLICATING agent inverts the problem -- it is seeded once and its offspring are made inside the tissue, so
the quantity that matters is whether it can establish there at all, not how much of an infused dose arrives.  Nothing
of this kind was in the catalogue and none had ever been scored.

LANGUAGES SEARCHED: English (PubMed) and Japanese (web).  The Japanese search returned only clinical distemper
material; the Japanese oncolytic-virotherapy group working on canine lymphoma (Yamaguchi University -- Hwang, Igase,
Mizuno) publishes in English and its papers are among those below, so nothing was missed by language here.

=== THE FOUR CLASSES, EACH RESOLVED ON A MEASUREMENT ===

(1) REOVIRUS -- EXCLUDED, measured negative IN THIS DISEASE.  Ten canine lymphoma lines tested; cell death, viral
    replication and infectivity confirmed in only FOUR, and the authors state plainly "unlike canine MCT, canine
    lymphoma is LESS SUSCEPTIBLE to reovirus" (PMID 25319493, doi 10.1111/vco.12124, Yamaguchi).  A single
    intratumoral injection did suppress a subcutaneous xenograft, so the agent works -- it is this tumour that
    resists it.  Exclusion is by measurement, in the right species and the right disease, not by absence of data.

(2) NEWCASTLE DISEASE VIRUS (NDV-MLS) -- EXCLUDED FOR THE CNS ROW ON MEASURED BIODISTRIBUTION, retained for the body
    rows.  Reduces survival of primary canine B-cell lymphoma cells by 34% +/- 12% with no significant effect on
    healthy PBMC, and infection of canine lymphoma was confirmed in vivo by electron microscopy.  But the
    biodistribution study -- 1e12 TCID50 intravenously IN A DOG WITH T-CELL LYMPHOMA, the exact lineage at issue --
    found virus in the kidney, salivary gland, lung and stomach, AND NOWHERE IN THE CNS (PMID 26703717,
    doi 10.3390/v8010003).  That is a measurement in the compartment at issue returning a NEGATIVE for this route,
    which under rule 14 is evidence about this arm rather than a missing number.

(3) VSV-IFN-beta-NIS -- THE REAL CANDIDATE, AND IT IS FOR THE BODY ROWS.  Nine dogs with spontaneous cancer given a
    single intravenous dose; TWO DOGS WITH HIGH-GRADE PERIPHERAL T-CELL LYMPHOMA had rapid remission of disseminated
    disease, with transient self-resolving hepatotoxicity and NO SHEDDING of infectious virus (PMID 29158470,
    doi 10.1158/1535-7163.MCT-17-0432, Mayo/Tennessee).  Right species, right lineage, in vivo, systemically given,
    harm measured and transient.  TWO THINGS KEEP IT OFF THE CNS ROW: no CNS data of any kind, and the remission was
    expressly TRANSIENT -- under this project's bar a transient remission is HOLDING, which earns nothing.  Tiered
    NEAR-FUTURE (clinical-stage in the dog, stated path, harm measured) and NOT scored with a rate, per the standing
    rule that a new agent's kill stays out of the catalogue until it is measured.

(4) CANINE DISTEMPER VIRUS -- THE ONLY NATIVELY NEUROTROPIC ONE, AND IT FAILS ON ITS OWN MECHANISM.  Attenuated CDV
    infected 50-90% of neoplastic lymphocytes taken from dogs with BOTH B- AND T-CELL lymphoma, with apoptosis
    documented; the morbillivirus receptor CD150 is expressed by canine neoplastic B and T lymphocytes and CD46 by
    the neoplastic cells only (PMID 15746063, doi 10.1158/1078-0432.CCR-04-1944, UC Davis).  Measles virus does NOT
    infect canine cells, so CDV is the species-correct member of the class (PMID 24921409,
    doi 10.3390/v6062340).  Two independent reasons it does not close this row, below.

=== WHY CDV DOES NOT CLOSE THE T CNS ROW ===

(a) ITS ACCESS AND ITS HARM ARE THE SAME MECHANISM.  CDV reaches the brain because it is neurotropic, and
    neurotropic CDV causes demyelinating encephalitis.  This is not a theoretical concern about a wild strain: the
    ATTENUATED VACCINE STRAIN ITSELF (Onderstepoort) has been confirmed in encephalitis lesions by
    immunohistochemistry and by CDV RNA extracted from the lesions, in two of five puppies in one litter presenting
    with neurological signs months after vaccination, and with lymphoid necrosis in a second litter (PMID 38142559,
    doi 10.1016/j.cimid.2023.102114, Finnish Food Authority).  So the harm falls on CNS_LOCAL -- the axis the T CNS
    row already carries at 0.991 of 1.0 -- and it CANNOT BE ENGINEERED AWAY AT THIS TARGET, because the property
    that delivers the agent is the property that injures the compartment.

(b) THE PAPER'S OWN CAVEAT POINTS THE WRONG WAY FOR SAFETY, AND THIS IS THE PART THAT DECIDES IT.  The authors note
    they cannot exclude "some undiagnosed inherited immunodeficiency disorder" in the affected litters.  Ordinarily
    that caveat WEAKENS a transfer -- the cohort may not represent a normal dog.  Here it STRENGTHENS it, because
    the patient this programme describes is profoundly immunosuppressed ON PURPOSE: total body irradiation, an
    allogeneic graft, and T-cell-directed constructs that deplete the pan-T compartment.  A complication reported in
    possibly immunodeficient animals is not a reason for comfort in a deliberately immunodeficient one.  CHECK THE
    DIRECTION OF EVERY CAVEAT AGAINST THE PATIENT THE PROGRAMME BUILDS, not against a normal animal.

(c) AND THE EFFICACY FIGURE IS INADMISSIBLE IN THE SHAPE IT WOULD BE USED.  "50-90% of neoplastic lymphocytes
    infected" is a FRACTION OF CELLS REACHED -- a COVERAGE, not a rate.  By M.111 coverage caps a total and enters a
    log requirement as -log10(1-c), and by the inherited rule A CEILING FLATTERS A COVERAGE.  The 50-90% is an IN
    VITRO ceiling, so using it as a coverage takes a bound at its flattering end on the one axis where that is
    inadmissible.  It is recorded as a ceiling and no coverage is derived from it.

=== THE FINDING THAT MATTERS MOST, AND IT IS STRUCTURAL ===

A REPLICATING AGENT'S "DOSE" IS NOT A DOSE, AND THIS LINE'S TOXICITY GATE CANNOT REPRESENT ONE.  Every budget in
this project is charged as `load x dose`, summed per axis -- linear in the amount given.  That is right for a
molecule and for a cell product given at a fixed number.  It is WRONG for an agent that amplifies in the tissue:
halving the inoculum of something that replicates to the same titre does not halve its harm, so the lever the
optimiser uses to buy headroom -- back the dose off -- DOES NOT EXIST for this class.  Any verdict this machinery
returned on a seeded replicating agent would be a number computed by a formalism that does not apply to it.  So no
replicating agent is given a dose in this store, and the limit is recorded rather than worked around.  The honest
consequence: this axis cannot be scored by the current gate at all, and saying so is the finding.  (Same family as
M.81 -- an objective that cannot see a kind of value -- but here it is the HARM side, which is worse, because a
harm term that silently does not apply returns a pass.)

=== VERDICT ===

The T CNS corner stands OPEN at 0.17/day, share 0.694, unchanged by this axis.  One genuine near-future candidate
(VSV-IFN-beta-NIS) is recorded for the BODY rows and not scored.  Two classes are excluded by measurement in the
right species and disease.  One class reaches the compartment and is refused because its access is its injury.
"""

from __future__ import annotations

#: Tier per rule 13: exists-today / NEAR-FUTURE / THEORETICAL.  None is THEORETICAL -- all four have clinical-stage
#: or in-dog evidence of the modality -- which is why none is excluded for absence of canine data.
CANDIDATES = {
    "reovirus (Reolysin)": {
        "tier": "NEAR-FUTURE (phase II/III in humans, canine lines tested)",
        "status": "EXCLUDED",
        "reason": "measured negative IN canine lymphoma: 4 of 10 lines susceptible, authors state lymphoma is "
                  "less susceptible than canine mast cell tumour",
        "source": "PMID 25319493 (doi 10.1111/vco.12124)",
        "reaches_cns": "not assessed; moot given the kill",
    },
    "Newcastle disease virus (NDV-MLS)": {
        "tier": "NEAR-FUTURE (in-dog administration reported)",
        "status": "EXCLUDED for the CNS row; RETAINED unscored for the body rows",
        "reason": "biodistribution after 1e12 TCID50 IV in a dog with T-CELL lymphoma found virus in kidney, "
                  "salivary gland, lung and stomach and NONE in the CNS; kills canine B-cell lymphoma cells "
                  "34% +/- 12% with no significant effect on healthy PBMC",
        "source": "PMID 26703717 (doi 10.3390/v8010003)",
        "reaches_cns": "MEASURED NEGATIVE",
    },
    "VSV-IFN-beta-NIS": {
        "tier": "NEAR-FUTURE",
        "status": "CANDIDATE for the body rows, NOT SCORED (no rate catalogued)",
        "reason": "2 dogs with high-grade peripheral T-cell lymphoma had rapid remission of disseminated disease "
                  "on a single IV dose, transient hepatotoxicity, no shedding. Remission was TRANSIENT, which is "
                  "HOLDING and earns nothing under the bar; and there are no CNS data at all",
        "source": "PMID 29158470 (doi 10.1158/1535-7163.MCT-17-0432)",
        "reaches_cns": "unknown -- not measured either way",
    },
    "canine distemper virus (attenuated)": {
        "tier": "NEAR-FUTURE (in vitro in the right species and disease; licensed vaccine strain)",
        "status": "REFUSED -- its access to the compartment IS its injury to the compartment",
        "reason": "infects 50-90% of neoplastic B and T lymphocytes from dogs, and is the species-correct "
                  "morbillivirus since measles does not infect canine cells. But it reaches brain by being "
                  "neurotropic, and the ATTENUATED VACCINE STRAIN is confirmed by IHC and RNA in encephalitis "
                  "lesions. Harm lands on CNS_LOCAL, which this row carries at 0.991 of 1.0, and it is the "
                  "agent's own mechanism rather than an off-target effect",
        "source": "PMID 15746063 (doi 10.1158/1078-0432.CCR-04-1944); PMID 24921409 (doi 10.3390/v6062340); "
                  "PMID 38142559 (doi 10.1016/j.cimid.2023.102114)",
        "reaches_cns": "YES, natively -- and that is the problem",
    },
}

#: The 50-90% is a COVERAGE measured in vitro. Recorded as a ceiling; NO coverage is derived from it.
CDV_INFECTED_FRACTION_IS_A_CEILING = {
    "figure": (0.50, 0.90),
    "what_it_is": "fraction of neoplastic lymphocytes infected in vitro",
    "shape": "COVERAGE, not a rate -- caps a total, enters a log requirement as -log10(1-c)",
    "why_inadmissible": "an in vitro figure is a ceiling, and a ceiling FLATTERS a coverage; taking it would read "
                        "a bound at its flattering end on the one axis where that is inadmissible (M.111)",
    "derived_coverage": None,
}

#: The structural limit. Stated rather than worked around.
THE_GATE_CANNOT_CHARGE_A_REPLICATING_AGENT = {
    "how_the_gate_charges": "load x dose, summed per axis -- LINEAR in the amount given",
    "why_it_fails_here": "a seeded agent amplifies in the tissue, so halving the inoculum does not halve the harm "
                         "if it replicates to the same titre; the optimiser's only lever for buying headroom, "
                         "backing the dose off, does not exist for this class",
    "consequence": "any budget verdict on a seeded replicating agent would be produced by a formalism that does "
                   "not apply to it, and a harm term that silently does not apply RETURNS A PASS",
    "what_was_done": "no replicating agent is given a dose in this store; the limit is recorded",
    "family": "M.81 (an objective blind to a kind of value), but on the HARM side, which is worse",
}


def the_replicating_axis_was_searched() -> dict:
    """The verdict on the second half of the relayed question."""
    return {
        "question": "an agent that is seeded and replicates makes its offspring inside the tissue, so depth stops "
                    "being the obstacle -- does one sit outside the corner's disjoint interval?",
        "answer": "The axis is real and was never searched. Four classes, all with clinical-stage or in-dog "
                  "evidence, so none is excluded for absence of canine data. Two are excluded by measurement in "
                  "the right species and disease, one is refused because its access to the brain IS its injury to "
                  "the brain, and one is a genuine candidate for the BODY rows that cannot be scored because the "
                  "toxicity gate cannot charge a replicating agent at all.",
        "corner_status": "OPEN, 0.17/day share 0.694, unchanged",
        "candidates": CANDIDATES,
        "structural_limit": THE_GATE_CANNOT_CHARGE_A_REPLICATING_AGENT,
        "languages_searched": ("English (PubMed)", "Japanese (web; nothing beyond the Yamaguchi group, in English)"),
    }


def no_replicating_agent_carries_a_dose() -> bool:
    """The gate cannot charge this class, so none may be given a dose until it can."""
    return CDV_INFECTED_FRACTION_IS_A_CEILING["derived_coverage"] is None
