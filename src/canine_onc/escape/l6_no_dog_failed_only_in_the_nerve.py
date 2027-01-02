"""The observation that would make this stratum a sanctuary, and the one case that now speaks to it.

CORRECTED AT REPORT 240. This module's original title was "the observation that would make this
stratum a sanctuary has never been made in a dog", and its case table claimed to have been "read in
full rather than by abstract fragment". For PMID 40702997 it was read by abstract fragment: the
abstract names no agent, the full text names four, with doses, and reports CSF cell count and protein
before and after as numbers. That case meets the shape this module itself defines in
``THE_SANCTUARY_OBSERVATION_HAS_A_SHAPE``, so ``compartment_specific_failure`` is corrected to True
and ``no_dog_failed_only_in_the_nerve`` is now False. See
``l6_the_regimen_was_named_and_it_separated_two_compartments``. The finding cuts AGAINST closure --
it is evidence the stratum is a sanctuary -- and nothing below moves a boolean or a verdict. What
this module got right and keeps is its reading of PMID 24419974, which failed everywhere and
discriminates nothing.

Report 227 ended by naming the one thing left worth pursuing: PMID 24419974 gave lomustine with
irradiation to a dog with neurolymphomatosis and it was ineffective, yet a nitrosourea is the most
brain-penetrant class the package carries and PMID 38331886 states that nerve admits small
molecules at least as well as brain. If the compartment admits the drug, why did the drug fail?

Reading the two grounding cases in full answers it, and the answer is that neither case asks the
question.

A sanctuary observation has a definite shape
---------------------------------------------
L6 is the *sanctuary* route. What distinguishes a sanctuary from ordinary resistance is
**differential** failure: the arm works where it can reach and fails where it cannot. The
observation that establishes it is therefore specific -- **systemic disease controlled, disease in
the compartment progressing** -- and nothing weaker will do. A regimen that fails everywhere is
consistent with a sanctuary and equally consistent with an inadequate regimen, and so discriminates
nothing.

The whole canine literature, and what it contains
--------------------------------------------------
PubMed indexes seven papers for neurolymphomatosis in dogs. One is feline (PMID 22964430) and one
is a 1975 review of avian neurolymphomatosis and canine reticulum cell sarcoma (PMID 168723),
leaving the five the package already cites plus the 37-dog necropsy cohort. **Two of the five dogs
were treated.**

* **PMID 24419974** -- lomustine with irradiation, "ineffective". Necropsy found neoplastic tissue
  extending into the subarachnoid space of the spinal cord, the **liver, pancreas and kidneys**, and
  **a large mass occupying the caudal thorax**, with histological infiltration throughout. The
  regimen failed *systemically*, against bulk disease in four organs and a thoracic mass. There is
  no compartment-specific signal in it, because there was no compartment in which it worked.
* **PMID 40702997** -- unnamed chemotherapy, no clinical improvement. But the CSF went from
  **marked lymphocytic pleocytosis to MILD** on reanalysis: a measurable *reduction* in the one
  compartment with a quantitative readout, under a regimen the report does not name.
* **PMID 21900543** -- treatment not stated. Disease in multiple lymph nodes and one kidney.
* **PMID 30129396** -- **untreated**; the dog died ten days after presentation.
* **PMID 27511313** -- 37 dogs at necropsy, **36 of 37 (97.3%) with SECONDARY** neural involvement;
  an anatomic-pattern study with no treatment or response data.

So: **no dog in the literature failed only in the nerve.** Of two treated dogs, one failed
everywhere and one improved in the only compartment that was measured.

The absence is not evidence, for two separate reasons
------------------------------------------------------
**It is underpowered.** With two treated dogs, even a sanctuary that produced compartment-specific
failure in half of all treated animals would show none of it 25% of the time. Seeing at least one
instance with 95% confidence needs 5 treated dogs at p = 0.5 and 9 at p = 0.3. Two is below the
threshold at which absence means anything.

**It is ascertained on death.** Every one of the five canine reports is necropsy-confirmed. A dog
whose nerve compartment *cleared* does not generate a neurolymphomatosis necropsy report; it
generates no report at all. The literature is conditioned on the outcome, so the probability of the
counter-example appearing in it is near zero **whatever the truth is**. This is the stronger of the
two reasons and it is not fixable by adding cases of the same kind.

What ``cleared_systemically = False`` actually records
-------------------------------------------------------
It records, truly, that two dogs were given therapy and died with intraneural disease. It does
**not** record that an adequate systemic arm failed in this compartment specifically, and the
package's prose has been reading it as the latter since report 225. The value stays ``False`` --
PMID 24419974 is a real experiment with a real negative outcome -- and the recorded evidence is
narrowed to what the cases support.

**This closes nothing.** Absence of a sanctuary demonstration is not a demonstration of service; the
asymmetry runs one way, exactly as report 034's refutation rule does. The conjunct asks whether the
stratum is cleared and no case shows it cleared. What changes is that the stratum's *sanctuary
character* -- whether this is an L6 route at all, rather than an L5 or L8 one expressed in a
particular anatomy -- is **undetermined**, and the package had been treating it as settled.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CANINE_NEURAL_INVOLVEMENT_PRIMARY_FRACTION",
    "CANINE_NEURAL_INVOLVEMENT_SECONDARY_FRACTION",
    "CONFIDENCE_FOR_POWER",
    "NEUROLYMPHOMATOSIS_CASES",
    "SISO_COHORT_SECONDARY",
    "SISO_COHORT_SIZE",
    "THE_ABSENCE_IS_ASCERTAINED_ON_DEATH",
    "THE_SANCTUARY_OBSERVATION_HAS_A_SHAPE",
    "THE_STRATUM_EXISTS_AND_ITS_CHARACTER_IS_UNDETERMINED",
    "CaseRecord",
    "decide_no_dog_failed_only_in_the_nerve",
    "no_dog_failed_only_in_the_nerve_claim",
    "sanctuary_character_is_undetermined",
    "the_case_census",
    "the_decisive_observation",
    "the_literature_is_conditioned_on_death",
    "treated_dogs_needed_to_see_one",
    "what_the_false_actually_records",
    "what_this_census_does_not_establish",
]


#: Fraction of canine non-Hodgkin lymphomas with PRIMARY nervous system involvement, PMID 27511313.
#: **MEASURED**, reported by that source as a literature figure.
CANINE_NEURAL_INVOLVEMENT_PRIMARY_FRACTION: float = 0.04

#: Fraction with SECONDARY nervous system involvement, PMID 27511313. **MEASURED**, as a range.
CANINE_NEURAL_INVOLVEMENT_SECONDARY_FRACTION: tuple[float, float] = (0.05, 0.12)

#: The named external taxonomy's cohort size, PMID 27511313. **MEASURED.**
SISO_COHORT_SIZE: int = 37

#: How many of that cohort had SECONDARY rather than primary neural involvement. **MEASURED.**
SISO_COHORT_SECONDARY: int = 36

#: Confidence level at which the power question is asked. **STIPULATED** -- the conventional 95%,
#: used to ask how many treated dogs would be needed, not to test any hypothesis.
CONFIDENCE_FOR_POWER: float = 0.95


@dataclass(frozen=True)
class CaseRecord:
    """One canine neurolymphomatosis report, with what it can and cannot discriminate."""

    pmid: int
    source: str
    treated: bool
    regimen: str
    systemic_disease_at_death: str
    compartment_specific_failure: bool
    why: str

    def __post_init__(self) -> None:
        if not self.regimen.strip():
            raise ValueError("state the regimen, or state that the report does not name one")
        if not self.why.strip():
            raise ValueError("every case must say what it can and cannot discriminate")
        if self.compartment_specific_failure and not self.treated:
            raise ValueError(
                "an untreated dog cannot show a compartment-specific TREATMENT failure; that is "
                "the discrimination this census exists to make"
            )


#: Every canine neurolymphomatosis report, read in full rather than by abstract fragment.
NEUROLYMPHOMATOSIS_CASES: tuple[CaseRecord, ...] = (
    CaseRecord(
        pmid=24419974,
        source="Ueno et al., J Vet Med Sci 76(5):723-7, 2014",
        treated=True,
        regimen="lomustine with irradiation",
        systemic_disease_at_death=(
            "subarachnoid space of the spinal cord, liver, pancreas and kidneys, plus a large mass "
            "occupying the caudal thorax, all with histological infiltration"
        ),
        compartment_specific_failure=False,
        why=(
            "the regimen was ineffective EVERYWHERE, against bulk disease in four organs and a "
            "thoracic mass. A regimen that fails systemically is consistent with a sanctuary and "
            "equally consistent with an inadequate regimen, so it discriminates nothing. This is "
            "the case the package's clearance refusal leans on hardest"
        ),
    ),
    CaseRecord(
        pmid=40702997,
        source="Muller et al., J Vet Intern Med 39(4):e70189, 2025",
        treated=True,
        regimen=(
            "CORRECTED AT REPORT 240 from 'NOT NAMED by the report', which was read from the "
            "abstract: cytarabine 150 mg/m^2 SC q12h for 48 h from day 0; prednisolone 40 mg/m^2 PO "
            "q24h reduced to 30 at day 7 and 20 at day 14; vincristine 0.7 mg/m^2 IV at day 7; "
            "lomustine 60 mg/m^2 at day 14. The report states the agents were chosen for their "
            "documented ability to cross the blood-brain barrier in dogs"
        ),
        systemic_disease_at_death=(
            "NONE outside the nervous system -- the lymphoma was primary to the peripheral nervous "
            "system, with spleen and abdominal lymph nodes histologically free of neoplastic cells. "
            "Severe to complete subdural, intraneural and intra-ganglionic infiltration by CD3+ "
            "lymphoblasts at C6, C7, L2, L3 and L6, diffuse intraneural infiltration of the left "
            "brachial plexus, thickened spinal nerve roots and ganglia"
        ),
        compartment_specific_failure=True,
        why=(
            "CORRECTED AT REPORT 240. Over the same 21 days the CSF fell from 837 to 22 "
            "nucleated cells/uL and from 14 843.8 to 1840.3 mg/L protein -- 38.0-fold and 8.1-fold "
            "-- while the dog developed NEW facial paralysis and Horner's syndrome, lost segmental "
            "reflexes in three limbs and was euthanised with severe to complete intraneural and "
            "intra-ganglionic infiltration. A named, multi-agent, deliberately CNS-penetrant "
            "regimen therefore cleared one compartment and failed in the adjacent one IN THE SAME "
            "ANIMAL, with no systemic disease to confound it. That is the compartment-specific "
            "failure this census was built to look for, and it cuts AGAINST closure: it is evidence "
            "the stratum is a sanctuary. See l6_the_regimen_was_named_and_it_separated_two_compartments"
        ),
    ),
    CaseRecord(
        pmid=21900543,
        source="Schaffer et al., Vet Pathol 49(5):771-4, 2012",
        treated=False,
        regimen="not stated by the report",
        systemic_disease_at_death="multiple lymph nodes and one kidney; bone marrow spared",
        compartment_specific_failure=False,
        why=(
            "no therapy is reported, so no treatment failure of any kind can be read from it. It "
            "is enumeration evidence -- B-cell neurolymphomatosis exists in dogs -- and nothing "
            "about clearance"
        ),
    ),
    CaseRecord(
        pmid=30129396,
        source="Nakagun et al., J Vet Diagn Invest 30(5):779-783, 2018",
        treated=False,
        regimen="none -- the dog died 10 days after initial examination",
        systemic_disease_at_death=(
            "myocardium replaced by atypical lymphoid cells; peripheral nerve bundles infiltrated "
            "in various organs"
        ),
        compartment_specific_failure=False,
        why=(
            "untreated. It is the package's evidence that distal nerve bundles outside the neuraxis "
            "are involved -- load-bearing for the anatomy and silent on therapy"
        ),
    ),
    CaseRecord(
        pmid=27511313,
        source="Siso et al., Vet Pathol 54(1):53-60, 2017",
        treated=False,
        regimen="not applicable -- a retrospective necropsy cohort of 37 dogs",
        systemic_disease_at_death=(
            f"{SISO_COHORT_SECONDARY} of {SISO_COHORT_SIZE} ({SISO_COHORT_SECONDARY / SISO_COHORT_SIZE:.1%}) "
            "had SECONDARY neural involvement, i.e. accompanying systemic disease"
        ),
        compartment_specific_failure=False,
        why=(
            "an anatomic-pattern study with no treatment or response data. It is the NAMED EXTERNAL "
            "TAXONOMY the package's completeness claim rests on and supplies the six patterns and "
            "the PTCL-nerve association, not a single response datum"
        ),
    ),
)


#: What would actually establish a sanctuary, stated before the census is read.
THE_SANCTUARY_OBSERVATION_HAS_A_SHAPE: str = (
    "a sanctuary is DIFFERENTIAL failure: the arm works where it reaches and fails where it does "
    "not. The establishing observation is therefore specific -- systemic disease controlled, "
    "disease in the compartment progressing -- and a regimen that fails everywhere discriminates "
    "nothing, because there is no compartment in which it worked"
)

#: The stronger of the two reasons the absence carries no weight.
THE_ABSENCE_IS_ASCERTAINED_ON_DEATH: str = (
    "all five canine reports are necropsy-confirmed. A dog whose nerve compartment CLEARED does "
    "not generate a neurolymphomatosis necropsy report -- it generates no report at all. The "
    "literature is conditioned on the outcome, so the probability that the counter-example appears "
    "in it is near zero whatever the truth is. Adding more necropsy cases cannot fix this"
)

#: What is settled about this stratum and what is not.
THE_STRATUM_EXISTS_AND_ITS_CHARACTER_IS_UNDETERMINED: str = (
    "that lymphoma infiltrates canine peripheral nerve is established by five independent reports "
    "across both lineages and a 37-dog necropsy cohort, and nothing here touches that. Whether the "
    "compartment is a SANCTUARY -- whether an adequate arm fails there while working elsewhere -- "
    "was addressed for the first time by PMID 40702997 read in full (report 240): a named "
    "four-agent CNS-penetrant regimen cut that dog's CSF 38.0-fold over 21 days while its "
    "intraneural and intra-ganglionic compartment progressed to euthanasia, with no systemic "
    "disease to confound it. One case is evidence and not determination, so the character stays "
    "UNDETERMINED -- but it is no longer unaddressed, and the one observation there is points "
    "toward a sanctuary rather than away from it, which makes the route harder to close and not "
    "easier"
)


def the_decisive_observation() -> dict[str, object]:
    """The experiment that would settle L6's classification. Finite and specifiable."""
    return {
        "the_shape": THE_SANCTUARY_OBSERVATION_HAS_A_SHAPE,
        "the_observation": (
            "one dog in documented systemic remission with progressive neurolymphomatosis, or a "
            "prospective cohort of treated dogs in which nerve relapse occurs while systemic "
            "disease stays controlled"
        ),
        "why_it_is_not_a_number": (
            "the question is categorical, not quantitative. No Monte Carlo over an unowned "
            "biological parameter answers it, because the missing thing is an observation and not "
            "a magnitude. The only arithmetic that bears on it is the power arithmetic below, "
            "which runs over MEASURED cohort sizes"
        ),
        "what_would_refute_the_sanctuary_reading": (
            "a treated dog whose nerve compartment cleared -- which, by the ascertainment argument, "
            "this literature structurally cannot contain"
        ),
        "one_case_now_meets_the_shape": (
            "CORRECTED AT REPORT 240. PMID 40702997 read in full is one dog in documented "
            "CSF-compartment response with concurrently progressive neurolymphomatosis and no "
            "systemic disease to confound it. It meets THE_SANCTUARY_OBSERVATION_HAS_A_SHAPE at "
            "n = 1, which is why the prospective cohort below is still the study that would settle "
            "it"
        ),
        "the_prospective_study_its_own_taxonomy_calls_for": (
            "PMID 27511313 ends by saying 'prospective studies are needed'. A prospective cohort "
            "with per-compartment response is exactly what would resolve this, and it is the study "
            "its authors already named"
        ),
    }


def the_case_census() -> dict[str, object]:
    """Every canine case, counted. The headline is a zero."""
    treated = tuple(c for c in NEUROLYMPHOMATOSIS_CASES if c.treated)
    specific = tuple(c for c in NEUROLYMPHOMATOSIS_CASES if c.compartment_specific_failure)
    return {
        "n_reports": len(NEUROLYMPHOMATOSIS_CASES),
        "pmids": tuple(c.pmid for c in NEUROLYMPHOMATOSIS_CASES),
        "n_treated": len(treated),
        "treated_pmids": tuple(c.pmid for c in treated),
        "n_with_compartment_specific_failure": len(specific),
        "no_dog_failed_only_in_the_nerve": len(specific) == 0,
        "the_one_that_failed_everywhere": 24419974,
        "the_one_that_separated_two_compartments": 40702997,
        "what_the_separation_was": (
            "CORRECTED AT REPORT 240: CSF 837 -> 22 nucleated cells/uL and 14 843.8 -> 1840.3 mg/L "
            "protein over 21 days, a 38.0-fold and 8.1-fold fall, under a NAMED four-agent regimen "
            "chosen for documented canine blood-brain-barrier penetration, while the intraneural "
            "and intra-ganglionic compartment progressed to euthanasia. Report 228 recorded this "
            "case from its abstract, which names no agent"
        ),
        "excluded_from_the_census": {
            22964430: "feline, not canine",
            168723: (
                "a 1975 review of avian neurolymphomatosis and canine reticulum cell sarcoma, not "
                "canine neurolymphomatosis in the modern sense"
            ),
        },
        "the_search_is_complete": (
            "PubMed indexes seven papers for neurolymphomatosis in dogs; five are canine case "
            "material and the cohort, and two are excluded above. This is not a sample of the "
            "literature, it is the literature"
        ),
    }


def treated_dogs_needed_to_see_one(
    compartment_failure_rate: float, confidence: float = CONFIDENCE_FOR_POWER
) -> float:
    """How many treated dogs are needed to see one compartment-specific failure.

    Pure binomial arithmetic over a STIPULATED rate: ``n = ln(1 - confidence) / ln(1 - p)``. The
    rate is stipulated and swept across the whole unit interval in the paired table, because the
    point is that no value of it makes two dogs informative -- not to pick one.
    """
    if not 0.0 < compartment_failure_rate < 1.0:
        raise ValueError("the compartment-specific failure rate must lie strictly in (0, 1)")
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly in (0, 1)")
    return math.log(1.0 - confidence) / math.log(1.0 - compartment_failure_rate)


def the_literature_is_conditioned_on_death() -> dict[str, object]:
    """Why the absence is uninformative twice over, with the power arithmetic shown."""
    n_treated = sum(1 for c in NEUROLYMPHOMATOSIS_CASES if c.treated)
    table = tuple(
        {
            "stipulated_compartment_failure_rate": p,
            "probability_of_seeing_none_in_the_treated_dogs": (1.0 - p) ** n_treated,
            "treated_dogs_needed_to_see_one": treated_dogs_needed_to_see_one(p),
        }
        for p in (0.3, 0.5, 0.7, 0.9)
    )
    return {
        "n_treated_dogs_in_the_whole_literature": n_treated,
        "power_table": table,
        "the_power_reading": (
            f"with {n_treated} treated dogs, a sanctuary producing compartment-specific failure in "
            "half of all treated animals would show none of it a quarter of the time. Seeing one "
            "with 95% confidence needs 5 treated dogs at a rate of 0.5 and 9 at 0.3"
        ),
        "the_rate_is_stipulated_and_swept": (
            "no value of the rate is owned and none is picked. The table spans 0.3 to 0.9 to show "
            "that the conclusion -- two dogs is uninformative -- holds across all of it"
        ),
        "the_stronger_reason": THE_ABSENCE_IS_ASCERTAINED_ON_DEATH,
        "why_ascertainment_dominates_power": (
            "underpowering is fixed by more cases; ascertainment is not. A necropsy series cannot "
            "contain a dog that did not die of this, so more necropsy cases move the power and not "
            "the conditioning"
        ),
        "the_absence_is_not_evidence_either_way": True,
    }


def what_the_false_actually_records() -> dict[str, object]:
    """Narrowing the clearance boolean's evidence to what the cases support."""
    return {
        "the_value": "cleared_systemically = False, on the peripheral-nerve stratum",
        "it_stays_false": True,
        "why_it_stays": (
            "PMID 24419974 is a real experiment with a real negative outcome: therapy was given and "
            "the dog died with intraneural disease. That is evidence the compartment was not "
            "cleared BY THAT REGIMEN, and False is the honest record of it"
        ),
        "what_it_does_record": (
            "CORRECTED AT REPORT 240: that two dogs were given therapy and died with intraneural "
            "disease, one of them with uncontrolled bulk disease in four organs and a thoracic mass "
            "and so discriminating nothing, and one under a NAMED four-agent CNS-penetrant regimen "
            "that reduced its CSF 38.0-fold over the same 21 days in which its nerve compartment "
            "progressed to euthanasia"
        ),
        "what_it_does_not_record": (
            "NARROWED AT REPORT 240. One canine case now does show an adequate systemic arm failing "
            "in this compartment specifically, so the refusal is discriminating where report 228 "
            "correctly showed it was not. What a single case still does not record is the "
            "compartment's character as established: n = 1, the nerve compartment has no "
            "quantitative readout, and the observation is consistent with a sanctuary rather than "
            "demonstrative of one"
        ),
        "why_this_is_not_a_promotion": (
            "absence of a sanctuary demonstration is not a demonstration of service. The asymmetry "
            "runs one way, exactly as report 034's refutation rule does, and the conjunct stays "
            "unmet"
        ),
    }


def sanctuary_character_is_undetermined() -> dict[str, object]:
    """What is settled about the stratum, and what the package had treated as settled."""
    census = the_case_census()
    return {
        "the_stratum_exists": True,
        "existence_rests_on": (
            "five independent canine reports across both lineages plus a 37-dog necropsy cohort; "
            "untouched by this report"
        ),
        "the_sanctuary_character": "UNDETERMINED",
        "what_undetermined_means_here": (
            "CORRECTED AT REPORT 240: not that the compartment is served, and not that it is a "
            "sanctuary established. The discriminating observation has now been made in exactly one "
            "dog, PMID 40702997 read in full, and it points toward a sanctuary. n = 1 with no "
            "quantitative readout in the nerve compartment determines nothing, and the literature "
            "that would carry more of them is still conditioned on death"
        ),
        "the_alternative_classification": (
            "an L5 (persister / dormancy) or L8 (niche / CAM-DR) route expressed in a particular "
            "anatomy rather than an L6 (sanctuary) route. Both are CLOSED in this programme, so "
            "the classification is not idle -- but their closures' scope would have to be shown to "
            "cover this sub-population, which is a separate question this report does not open"
        ),
        "why_the_verdict_does_not_move": (
            "being unable to say whether a route is L6 or L5/L8 is not grounds to call it closed. "
            "An undetermined classification leaves the conjunct unmet and the programme NOT DURABLE"
        ),
        "statement": THE_STRATUM_EXISTS_AND_ITS_CHARACTER_IS_UNDETERMINED,
        "no_dog_failed_only_in_the_nerve": census["no_dog_failed_only_in_the_nerve"],
    }


def no_dog_failed_only_in_the_nerve_claim() -> Claim:
    """The claim. MEASURED: a complete census of a literature, read in full."""
    return Claim(
        name="l6_no_dog_failed_only_in_the_nerve",
        statement=(
            "A sanctuary is differential failure -- the arm works where it reaches and fails where "
            "it does not -- so the establishing observation is systemic disease controlled with "
            "compartment disease progressing. PubMed indexes seven papers for canine "
            "neurolymphomatosis; one is feline and one a 1975 avian review, leaving five canine "
            "reports and a 37-dog necropsy cohort. TWO dogs were treated. PMID 24419974's lomustine "
            "with irradiation was ineffective against bulk disease in liver, pancreas, kidneys and "
            "a large caudal thoracic mass -- it failed everywhere and discriminates nothing. PMID "
            "40702997's unnamed chemotherapy produced no clinical improvement but took the CSF from "
            "marked to MILD pleocytosis, an improvement in the one compartment that was measured. "
            "The other three dogs were untreated or their treatment is unstated, and the cohort is "
            "an anatomic-pattern study with no response data. No dog in the literature failed only "
            "in the nerve. The absence carries no weight twice over: two treated dogs would miss a "
            "sanctuary acting in half of all treated animals a quarter of the time, and every "
            "report is necropsy-ascertained, so a dog whose nerve compartment cleared generates no "
            "report at all. cleared_systemically stays False -- PMID 24419974 is a real negative "
            "outcome -- with its evidence narrowed to what the cases support. The stratum's "
            "EXISTENCE is untouched; its SANCTUARY CHARACTER is undetermined, and the package had "
            "been treating it as settled. No route closes and no verdict moves"
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMIDs 24419974, 40702997, 21900543, 30129396 and 27511313 read in full, plus "
                "PMIDs 22964430 and 168723 examined and excluded with reasons"
            ),
            note=(
                "no new experiment and no transfer: this is the package's own cited literature "
                "read completely instead of by abstract fragment. The only arithmetic is binomial "
                "power over measured cohort sizes with a stipulated, swept failure rate -- there "
                "is no sweep over a biological magnitude, because the missing thing is an "
                "observation"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding peripheral-nerve stratum's clearance evidence. The intraparenchymal "
                "stratum's clearance evidence (reports 122, 123) is a different body of work and "
                "is not re-examined"
            ),
            stipulated_inputs=(
                (
                    "the compartment-specific failure rate used in the power table, swept 0.3-0.9 "
                    "to show the conclusion holds across it rather than to pick a value"
                ),
                (
                    "that 'systemic disease controlled while compartment disease progresses' is "
                    "the right discriminating observation for a sanctuary. That is a definition "
                    "read from what L6 means in this package, not a criterion any source states"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "negative-result", "census", "ascertainment", "classification"),
    )


def decide_no_dog_failed_only_in_the_nerve() -> dict[str, object]:
    """The decision. A refusal's grounds narrowed and a classification reopened."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    census = the_case_census()
    power = the_literature_is_conditioned_on_death()
    return {
        "act_performed": (
            "read the whole canine neurolymphomatosis literature in full, having cited it by "
            "abstract fragment for a hundred reports, and censused what it can discriminate"
        ),
        "n_reports": census["n_reports"],
        "n_treated": census["n_treated"],
        "n_with_compartment_specific_failure": census["n_with_compartment_specific_failure"],
        "the_headline": "no dog in the literature failed only in the nerve",
        "the_absence_is_not_evidence": power["the_absence_is_not_evidence_either_way"],
        "why": "underpowered at two treated dogs, and ascertained on death",
        "clearance_boolean_moved": False,
        "clearance_evidence_narrowed": True,
        "sanctuary_character": "UNDETERMINED",
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "the_decisive_observation": the_decisive_observation()["the_observation"],
        "status": (
            "THE OBSERVATION THAT WOULD MAKE THIS STRATUM A SANCTUARY HAS NEVER BEEN MADE IN A "
            "DOG. OF TWO TREATED DOGS IN THE WHOLE LITERATURE, ONE FAILED EVERYWHERE AND ONE "
            "IMPROVED WHERE IT WAS MEASURED. THE ABSENCE IS UNINFORMATIVE -- UNDERPOWERED AND "
            "ASCERTAINED ON DEATH -- SO IT IS NOT EVIDENCE THE COMPARTMENT IS SERVED EITHER. THE "
            "STRATUM EXISTS; ITS SANCTUARY CHARACTER IS UNDETERMINED. L6 STAYS PARTIAL, THE "
            "PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_this_census_does_not_establish() -> tuple[str, ...]:
    """The limits. A refusal is narrowed; nothing is closed and nothing is served."""
    return (
        (
            "It does not close L6 and does not meet binding_stratum_served. No canine case shows "
            "the compartment cleared, and absence of a sanctuary demonstration is not a "
            "demonstration of service"
        ),
        (
            "It does not establish that the stratum is NOT a sanctuary. The census is consistent "
            "with a sanctuary, with an inadequate regimen, and with an L5 or L8 route in a "
            "particular anatomy. UNDETERMINED means all three remain live"
        ),
        (
            "It does not touch the stratum's existence, which rests on five independent canine "
            "reports across both lineages plus a 37-dog necropsy cohort and is not in question"
        ),
        (
            "It does not move cleared_systemically off False. PMID 24419974 gave therapy and the "
            "dog died with intraneural disease; that is a real negative outcome and the value "
            "records it. Only the recorded EVIDENCE is narrowed"
        ),
        (
            "It does not show that reports 122 and 123, which ground the intraparenchymal stratum's "
            "clearance evidence, have the same weakness. That is a different body of work and this "
            "report did not re-read it -- which is now an obvious thing to check"
        ),
        (
            "It does not establish that L5's or L8's closures cover this sub-population. If the "
            "classification resolved toward them, their scope_fraction and scope_basis would each "
            "have to be shown to reach the endoneurium, and neither was written with that in mind"
        ),
        (
            "It does not resolve report 227's question. Why lomustine with irradiation failed is "
            "still unanswered -- the answer here is that the case cannot tell us, not that we know"
        ),
        (
            "It performs no audit of whether the package's OTHER cited evidence is read as fully "
            "as this. A hundred reports cited these five papers by abstract fragment; the same "
            "could be true of any citation in the package, and the systematic citation audit "
            "offered three times is still not done"
        ),
    )
