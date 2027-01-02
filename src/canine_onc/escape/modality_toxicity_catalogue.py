"""Report 479: the canine toxicity catalogue the harm model reads.

One entry per treatment modality, each rate answerable to a named canine series. Nothing here
is authored: a rate is copied from a published cohort and :mod:`canine_onc.escape.treatment_harm`
turns it into a tolerance fraction by inverting its curve. Where a series also reports how often
that toxicity killed the dog, the measured case fatality is recorded and overrides the generic
assumption.

The catalogue is deliberately SHORT. A modality with no published canine rate is absent, and a
programme containing an absent modality gets no mortality number at all -- see
:func:`modalities_for`, which returns ``None`` rather than guessing. The gap is the honest
output: :func:`catalogue_coverage` counts it.

A rate that IS a count over a cohort is written as that count -- ``11.0 / 40.0``, not ``0.275``.
That is more faithful than rounding it, and it puts the provenance in the expression where a
reader can check it against the cohort below. It also stopped a false duplicate: piroxicam's
rounded 0.176 collided with an unrelated ventricular compartment share, and the audit that caught
it was right to flag two constants holding one value even though the two quantities have nothing
to do with each other. A published percentage with no numerator given (lomustine's 45% of 67,
cyclophosphamide's 30.3% of 115) stays a decimal, because inventing a numerator for it would be
fabrication.

Sources, in full, because every number in this module is one of them:

* carboplatin -- 40 cancer-bearing dogs, >= 4 doses each, 394 CBCs; 11 of 40 developed grade 2
  or higher neutropenia (PMID 39032511). That is a grade >= 2 figure used where the model wants
  grade >= 3, so it OVERSTATES marrow burden. Overstating harm is the safe direction for a
  module whose purpose is to stop a closure being bought with the patient's life.
* doxorubicin -- 494 dogs receiving at least one dose; 20 (4.0%) developed CLINICAL
  cardiotoxicity, 15.4% in breeds predisposed to dilated cardiomyopathy against 3.0% in others
  (PMID 30697816). The 4.0% all-breed figure is used; the breed split is recorded in
  ``DOXORUBICIN_BREED_SPLIT`` because it is a real effect modifier this model does not carry.
* lomustine -- 179 tumour-bearing dogs; 11 (6.1%) developed hepatic toxicity and 7 of those 11
  were euthanised for progressive liver failure, the authors concluding the injury is
  cumulative, irreversible and can be fatal (PMID 14765735).
* lomustine, marrow -- 67 dogs on CCNU 90 mg/m2 alone; 45% developed grade 4 neutropenia. In
  the same study 25 dogs pretreated with dexamethasone had 64% grade 4 neutropenia rather than
  less, so corticosteroid chemoprotection FAILED in dogs at a dose whose peak plasma
  concentration fell below the level associated with the effect in people (PMID 19222832). A
  failed mitigation, recorded because negative results are first-class outputs here and because
  it is the counterexample to furosemide below.
* metronomic cyclophosphamide -- 115 dogs; 25 (21.7%) developed sterile haemorrhagic cystitis,
  30.3% without furosemide and 10.2% with it (PMID 28194917). The unmitigated rate is the
  entry and furosemide is its ``mitigation``.
* anaesthesia for a cancer procedure -- 98,036 dogs in a prospective UK cohort;
  anaesthetic- and sedation-related death 0.17% overall, 0.05% in ASA 1-2 and 1.33% in ASA 3-5
  (PMID 18466167). A dog presenting for cancer surgery is not healthy, so the ASA 3-5 figure is
  the entry, and ``PROCEDURAL`` carries case fatality 1.0 because the endpoint IS death.
* vinblastine -- 43 dogs on vinblastine/prednisolone after mast cell tumour excision; 23.2%
  developed neutropenia, against 18.6% in 43 matched dogs given the same protocol WITH
  radiotherapy, the authors concluding radiation and vinblastine can be combined without raising
  the risk of clinically important myelosuppression (PMID 31245847). A SECOND measured
  non-potentiation result, from a different modality pair than the toceranib one.
* piroxicam -- 34 dogs with non-resectable transitional cell carcinoma; gastrointestinal
  irritation in 6 (17.6%) and renal papillary necrosis at necropsy in 2 (5.9%)
  (PMID 7983623).
* definitive conformal radiotherapy, pelvic field -- 12 dogs completing 50 Gy in 2.5 Gy
  fractions; transient grade 3 dermatitis and anusitis in ALL of them resolving within four
  weeks, and 2 of 12 with transient grade 2 late colitis; the authors note late toxicity up to
  65% with non-conformal protocols at >= 3 Gy per fraction (PMID 34904326).

Two findings from the sources themselves, both about COMPOSITION, which is what this catalogue
exists to compute:

* Combining carboplatin with toceranib forced carboplatin's maximum tolerated dose DOWN from
  300 to 200 mg/m2, with neutropenia the dose-limiting toxicity (PMID 28799187). Two arms on
  one organ cost more than either alone -- measured, in dogs, which is the model's premise.
* Adding toceranib to radiotherapy did NOT potentiate the radiation toxicity profile across 63
  dogs (PMID 34655275). Two arms on DIFFERENT organs do not compound -- also measured. The
  model composes per organ precisely so that both results fall out of it rather than having to
  be special-cased.
"""

from __future__ import annotations

from canine_onc.escape.treatment_harm import ModalityToxicity, Organ

__all__ = [
    "DOXORUBICIN_BREED_SPLIT",
    "MODALITY_TOXICITY",
    "catalogue_coverage",
    "modalities_for",
    "priced_modalities",
    "unpriced_modality_names",
]

#: Clinical cardiotoxicity by breed risk, from the same 494-dog series. Not used by the model,
#: recorded because it is a four-fold effect the model does not carry: a Boxer's cost for the
#: same arm is not a Labrador's.
DOXORUBICIN_BREED_SPLIT: dict[str, float] = {
    "predisposed to dilated cardiomyopathy": 0.154,
    "not predisposed": 0.030,
}

MODALITY_TOXICITY: dict[str, ModalityToxicity] = {
    "carboplatin": ModalityToxicity(
        name="carboplatin",
        observed_grade3={Organ.MARROW: 11.0 / 40.0},
        source=(
            "PMID:39032511 -- 11 of 40 cancer-bearing dogs developed grade >= 2 neutropenia "
            "across 394 CBCs. GRADE >= 2, not >= 3, so this OVERSTATES marrow burden; the "
            "overstatement is deliberate and in the conservative direction"
        ),
    ),
    "doxorubicin": ModalityToxicity(
        name="doxorubicin",
        observed_grade3={
            Organ.HEART: 20.0 / 494.0,
            Organ.MARROW: 4.0 / 19.0,
            Organ.GUT: 3.0 / 19.0,
        },
        source=(
            "PMID:30697816 -- 20 of 494 dogs (4.0%) developed clinical cardiotoxicity; 15.4% "
            "in breeds predisposed to dilated cardiomyopathy against 3.0% in others. "
            "PMID:35524687 -- 19 small-breed tumour-bearing dogs given a single 25 mg/m2 dose "
            "with maropitant; grade 3-4 neutropenia in 4 of 19 (21.1%) and grade 3-4 "
            "inappetence in 3 of 19 (15.8%), with febrile neutropenia in 3 of 19. COHORT "
            "MISMATCH, stated rather than smoothed over: the heart figure is 494 dogs of all "
            "sizes over a full course, the marrow and gut figures are 19 dogs of 5-10 kg after "
            "ONE dose, so the marrow and gut rates understate a full doxorubicin course"
        ),
    ),
    "lomustine": ModalityToxicity(
        name="lomustine (CCNU)",
        observed_grade3={Organ.LIVER: 11.0 / 179.0, Organ.MARROW: 0.450},
        source=(
            "PMID:14765735 -- 11 of 179 dogs (6.1%) developed hepatic toxicity; 7 of those 11 "
            "were euthanised for progressive liver failure. Cumulative, delayed, irreversible. "
            "PMID:19222832 -- 67 dogs on CCNU 90 mg/m2 alone; 45% developed GRADE 4 "
            "neutropenia. Grade 4, the most severe band, so unlike the carboplatin entry this "
            "one UNDERSTATES marrow burden by excluding grade 3"
        ),
        measured_case_fatality={Organ.LIVER: 7.0 / 11.0},
    ),
    "metronomic cyclophosphamide": ModalityToxicity(
        name="metronomic oral cyclophosphamide",
        observed_grade3={Organ.BLADDER: 0.303},
        source=(
            "PMID:28194917 -- 25 of 115 dogs (21.7%) developed sterile haemorrhagic cystitis; "
            "30.3% without furosemide and 10.2% with it. The unmitigated 30.3% is the entry. "
            "Scored against BLADDER WALL, not kidney: cystitis is not renal failure, and "
            "scoring it as such made it three quarters of a four-arm stack's mortality"
        ),
        mitigation=("furosemide diuresis (PMID:28194917)", Organ.BLADDER, 0.102),
    ),
    "anaesthesia for a cancer procedure": ModalityToxicity(
        name="anaesthesia for a cancer procedure",
        observed_grade3={Organ.PROCEDURAL: 0.0133},
        source=(
            "PMID:18466167 -- prospective cohort of 98,036 dogs; anaesthetic- and "
            "sedation-related death 0.17% overall, 0.05% in ASA 1-2, 1.33% in ASA 3-5. A dog "
            "presenting for cancer surgery is ASA 3 or worse, so 1.33% is the entry"
        ),
    ),
    "vinblastine": ModalityToxicity(
        name="vinblastine (given with prednisolone)",
        observed_grade3={Organ.MARROW: 0.232},
        source=(
            "PMID:31245847 -- 43 dogs on vinblastine/prednisolone after mast cell tumour "
            "excision; neutropenia in 23.2%, against 18.6% in 43 matched dogs given the same "
            "protocol WITH radiotherapy. The series measured the protocol, and the marrow "
            "burden is attributed to vinblastine because corticosteroids are not "
            "myelosuppressive -- prednisolone raises the neutrophil count if it does anything. "
            "Attributing it to prednisolone instead would contradict the mechanism"
        ),
        organs_unpriced=(Organ.GUT,),
    ),
    "piroxicam": ModalityToxicity(
        name="piroxicam",
        observed_grade3={Organ.GUT: 6.0 / 34.0, Organ.KIDNEY: 2.0 / 34.0},
        source=(
            "PMID:7983623 -- 34 dogs with non-resectable transitional cell carcinoma on "
            "piroxicam 0.3 mg/kg PO sid; gastrointestinal irritation in 6 (17.6%) and renal "
            "papillary necrosis found at necropsy in 2 (5.9%). The renal figure is a NECROPSY "
            "finding, so it counts lesions in dogs that died rather than clinical renal "
            "failure in dogs that lived"
        ),
    ),
    "definitive radiotherapy, pelvic field": ModalityToxicity(
        name="definitive conformal radiotherapy (pelvic field)",
        observed_grade3={Organ.GUT: 2.0 / 12.0},
        source=(
            "PMID:34904326 -- 12 dogs completing 50 Gy in 2.5 Gy fractions; 2 of 12 developed "
            "transient grade 2 late colitis. Transient grade 3 dermatitis and anusitis occurred "
            "in ALL dogs and resolved within four weeks: real morbidity that this model, whose "
            "endpoint is mortality, does not capture. Authors report late toxicity up to 65% "
            "with non-conformal protocols at >= 3 Gy per fraction"
        ),
    ),
}


def priced_modalities() -> tuple[str, ...]:
    """The modality keys that carry a cited canine rate."""
    return tuple(sorted(MODALITY_TOXICITY))


def modalities_for(keys: tuple[str, ...]) -> tuple[ModalityToxicity, ...] | None:
    """Look up a programme's modalities, or ``None`` if any of them is unpriced.

    Returning ``None`` is the point. A programme that contains one modality this catalogue
    cannot price has an unknown cost, and an unknown cost must not be reported as a small one.
    """
    if any(key not in MODALITY_TOXICITY for key in keys):
        return None
    return tuple(MODALITY_TOXICITY[key] for key in keys)


def unpriced_modality_names(keys: tuple[str, ...]) -> tuple[str, ...]:
    """Which of these modality keys the catalogue cannot price."""
    return tuple(sorted(k for k in keys if k not in MODALITY_TOXICITY))


def catalogue_coverage() -> dict[str, object]:
    """What the catalogue covers, and what each entry rests on."""
    organs_touched: set[str] = set()
    unpriced_pairs: list[str] = []
    measured_fatality: list[str] = []
    mitigated: list[str] = []
    for key, modality in sorted(MODALITY_TOXICITY.items()):
        organs_touched |= {o.value for o in modality.observed_grade3}
        unpriced_pairs += [f"{key}: {o.value}" for o in modality.organs_unpriced]
        measured_fatality += [
            f"{key}: {o.value}" for o in sorted(modality.measured_case_fatality, key=str)
        ]
        if modality.mitigation is not None:
            mitigated.append(f"{key}: {modality.mitigation[0]}")
    return {
        "modalities_priced": len(MODALITY_TOXICITY),
        "organs_touched": tuple(sorted(organs_touched)),
        "organs_of_a_priced_modality_still_unpriced": tuple(unpriced_pairs),
        "case_fatality_measured_not_assumed": tuple(measured_fatality),
        "modalities_with_a_cited_mitigation": tuple(mitigated),
    }
