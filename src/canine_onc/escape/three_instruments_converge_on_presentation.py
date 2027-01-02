"""Two unrelated immune adjuvants buy the same acceleration, and the transcriptome agrees.

Report 369 named the lesion: CTVT ablates the antigen-presenting compartment. A claim like that is
cheap unless something independent lands on it. Three things now do, from three instruments.

  1. A three-arm clinical trial shows INTERFERON-ALPHA shortens time to complete regression by the
     same amount report 368's L-ASPARAGINASE did -- two mechanistically unrelated adjuvants, one
     acceleration.
  2. A transcriptome meta-analysis finds ANTIGEN PRESENTATION the top enriched term separating
     vincristine-regressed from progressive CTVT, by mRNA-seq rather than by flow cytometry.
  3. A xenotransplant experiment shows passage through an IMMUNODEFICIENT host permanently reprograms
     CTVT to grow faster and metastasize more in an immunocompetent one -- which is report 366's
     lineage hypothesis, done as an experiment in a model.

Sources: PMID 30117719 (Kanca 2018, Vet Med Sci, PMC6236129), PMID 31193204 (Chokeshaiusaha 2019,
Heliyon, PMC6520609), PMID 34980125 (Ke 2022, BMC Vet Res, PMC8722346), PMID 31276062 (Zayas 2019,
J Vet Res, PMC6598177). Reuses report 359's RemissionTimeAnchor and report 368's ProtocolArm pattern.

Three cohorts now agree on what vincristine alone delivers
-----------------------------------------------------------
PMID 30117719 randomised 21 bitches across three arms and analysed time to COMPLETE TUMOUR REGRESSION
by Kaplan-Meier with the Breslow test. Its vincristine-only arm reached complete regression at a mean
of 5.11 weeks (95% CI 4.42-5.80).

That is the THIRD independent cohort to put the conventional arm at the same place: 12 dogs at a median
five weekly cycles (report 359), 11 dogs at a mean five weeks (report 368), and 9 dogs at a mean 5.11
weeks here. ALL THREE RETURN 0.16/DAY. A number reproduced by three cohorts on two continents is no
longer an artefact of one series.

Two unrelated adjuvants, one acceleration
------------------------------------------
Intratumoral recombinant human interferon alpha-2a shortened it:

  - vincristine alone: mean 5.11 weeks
  - vincristine after three interferon injections: mean 3.50 weeks (p < 0.05)
  - interferon and vincristine combined: mean 3.17 weeks (p < 0.01)

Report 368's L-asparaginase arm did the same thing -- five weeks to three -- by a completely different
route. ASPARAGINE DEPLETION IN G1 AND TYPE-I INTERFERON SIGNALLING HAVE NOTHING MECHANISTICALLY IN
COMMON EXCEPT THAT BOTH SUPPORT THE IMMUNE ARM. If the antigen-presenting compartment is the
rate-limiting step, as report 369 argues, then supporting that arm by ANY route should accelerate
clearance, and the specific agent should matter less than the fact of support. That is what two
independent trials show.

The combination arm also INCREASED TUMOUR-INFILTRATING LYMPHOCYTES over vincristine alone (p = 0.017),
which is the same readout report 368 measured rising as the tumour fell.

The negative result, recorded first-class
------------------------------------------
INTERFERON MONOTHERAPY FAILED. No tumour regression was observed after three injections of interferon
alone, and those dogs had to be given vincristine. Supporting the immune arm ACCELERATES a cytotoxic
kill; it does not substitute for one. Any forward path built on immune support alone is contradicted by
this arm.

A second counterintuitive result is recorded unexplained: both interferon arms DECREASED apoptosis
(p < 0.001) relative to vincristine alone, while clearing tumours faster. This package has no
mechanism for that and does not invent one.

The transcriptome lands in the same place, by a different instrument
---------------------------------------------------------------------
PMID 31193204 applied FABIA biclustering to CTVT mRNA-seq and found 459 genes consistently expressed in
vincristine-REGRESSED tumours and differentially expressed from progressive ones (FDR <= 0.001). The
enriched terms were ANTIGEN PRESENTATION and LYSOSOME (FDR <= 0.05).

Antigen presentation being the top term separating sensitive from progressive CTVT is report 369's
lesion found again by mRNA sequencing instead of by flow cytometry and mixed lymphocyte reaction. THE
TUMOURS THAT RESPOND ARE THE ONES WITH INTACT PRESENTATION.

It also names a buildable target: lysosomal membrane permeabilisation, with SIRAMESINE identified as a
candidate vincristine enhancer. That is a specific small molecule with a specific mechanism, derived
computationally from transcriptome data and nominated for study -- untested in dogs, and recorded as
untested.

Report 366's lineage hypothesis, done as an experiment
-------------------------------------------------------
Report 366 recorded, as the authors' untested proposal, that resistance acquired under partial
treatment in one host might be transmitted to the next as living cells. PMID 34980125 performed the
analogous experiment: CTVT passaged through immunodeficient NOD/SCID mice and then inoculated into
immunocompetent beagles GREW FASTER AND METASTASIZED MORE FREQUENTLY than unpassaged CTVT, with
tumour-promoting genes upregulated across chronic inflammation, chemotaxis, extracellular-space
modification, NF-kappa-B signalling and focal adhesion.

Its conclusion is the general form of report 366's hypothesis: DEFECTIVE HOST IMMUNITY CAN RESULT IN
GENE INSTABILITY AND ENABLE TRANSCRIPTOME REPROGRAMMING WITHIN TUMOUR CELLS. The host's immune state
does not merely permit growth; it SELECTS a heritable phenotype that the next host inherits. This is a
mouse-passage model, not a dog-to-dog transmission pair, so it supports the mechanism without
confirming report 366's specific clinical claim.

A fourth strand, noted and not developed
-----------------------------------------
PMID 31276062 isolated a CTVT cell line stable to passage 55 which was NON-TUMORIGENIC at 1e8 cells in
bitches AND protected them against subsequent challenge with primary CTVT cells -- a preventive-vaccine
candidate rather than a therapeutic one. Its phenotype included HLA-DR and CD83, two of the markers
report 369 found stripped from host presenting cells. It is recorded because it fits, and not developed
because prevention is a different question from durability under treatment, which is what this package
decides.

CTVT's row stays OPEN -- every time above is a response time. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.the_last_disease_needed_a_response_time import RemissionTimeAnchor

__all__ = [
    "ANTIGEN_PRESENTATION_IS_THE_TOP_ENRICHED_TERM",
    "IMMUNE_SUPPORT_ACCELERATES_BUT_DOES_NOT_SUBSTITUTE",
    "THE_LINEAGE_HYPOTHESIS_WAS_DONE_IN_A_MODEL",
    "THE_THREE_ARM_TRIAL",
    "TWO_UNRELATED_ADJUVANTS_ONE_ACCELERATION",
    "TrialArm",
    "three_instruments_converge_on_presentation",
]


@dataclass(frozen=True)
class TrialArm:
    """One arm of a time-to-complete-regression trial, with its adjuvant's mechanism named.

    The convergence argument only works if each adjuvant's mechanism is stated, since the point is
    that mechanistically unrelated agents buy the same acceleration.
    """

    label: str
    n_dogs: int
    mean_weeks: float
    adjuvant_mechanism: str
    significance: str

    def __post_init__(self) -> None:
        if self.n_dogs <= 0:
            raise ValueError("an arm needs dogs")
        if self.mean_weeks <= 0:
            raise ValueError("a response time must be positive")
        if not self.adjuvant_mechanism.strip():
            raise ValueError(f"{self.label}: name the mechanism, or the convergence claim is empty")

    @property
    def clearance_days(self) -> float:
        """The mean response time expressed in days."""
        return round(self.mean_weeks * 7.0, 2)

    @property
    def delivered_kill_floor(self) -> float:
        """Delivered kill implied by this arm, via report 359's arithmetic on the exact day span."""
        return RemissionTimeAnchor(
            disease="ctvt",
            pmid="30117719",
            n_dogs=self.n_dogs,
            cycles=1,
            cycle_length_days=self.clearance_days,
            cohort=self.label,
        ).delivered_kill_floor


#: The three arms, analysed by Kaplan-Meier with the Breslow test.
THE_THREE_ARM_TRIAL: tuple[TrialArm, ...] = (
    TrialArm(
        label="vincristine alone, 0.025 mg/kg IV weekly",
        n_dogs=9,
        mean_weeks=5.11,
        adjuvant_mechanism="none; spindle poison only, 95% CI 4.42-5.80 weeks",
        significance="reference arm",
    ),
    TrialArm(
        label="vincristine after three intratumoral interferon injections",
        n_dogs=6,
        mean_weeks=3.50,
        adjuvant_mechanism=(
            "type-I interferon signalling, 1.5 million IU intratumorally weekly, given BEFORE "
            "cytotoxic therapy; 95% CI 3.06-3.94 weeks"
        ),
        significance="p < 0.05 against vincristine alone",
    ),
    TrialArm(
        label="interferon alpha-2a and vincristine combined",
        n_dogs=6,
        mean_weeks=3.17,
        adjuvant_mechanism=(
            "type-I interferon signalling concurrent with the spindle poison; increased "
            "tumour-infiltrating lymphocytes over vincristine alone (p = 0.017); 95% CI 2.84-3.49 "
            "weeks"
        ),
        significance="p < 0.01 against vincristine alone",
    ),
)

#: The convergence, which is the report's central claim.
TWO_UNRELATED_ADJUVANTS_ONE_ACCELERATION: str = (
    "Report 368's L-asparaginase arm shortened complete response from five weeks to three. This "
    "trial's interferon arm does the SAME THING by a completely different route: 5.11 weeks to 3.17. "
    "ASPARAGINE DEPLETION IN G1 AND TYPE-I INTERFERON SIGNALLING HAVE NOTHING MECHANISTICALLY IN "
    "COMMON EXCEPT THAT BOTH SUPPORT THE IMMUNE ARM. If the antigen-presenting compartment is the "
    "rate-limiting step, as report 369 argues from a measured lesion, then supporting that arm by ANY "
    "route should accelerate clearance and the specific agent should matter less than the fact of "
    "support -- which is what two independent trials show. The conventional arm is also now confirmed "
    "three times over: 12 dogs at a median five weekly cycles (report 359), 11 dogs at a mean five "
    "weeks (report 368) and 9 dogs at a mean 5.11 weeks here, ALL THREE RETURNING 0.16/DAY."
)

#: The negative result, stated as a constraint on the forward path.
IMMUNE_SUPPORT_ACCELERATES_BUT_DOES_NOT_SUBSTITUTE: str = (
    "INTERFERON MONOTHERAPY FAILED. No tumour regression was observed after three injections of "
    "interferon alone, and those dogs had to be given vincristine. SUPPORTING THE IMMUNE ARM "
    "ACCELERATES A CYTOTOXIC KILL; IT DOES NOT SUBSTITUTE FOR ONE, and any forward path built on "
    "immune support alone is contradicted by this arm. A second counterintuitive result is recorded "
    "UNEXPLAINED: both interferon arms DECREASED apoptosis (p < 0.001) relative to vincristine alone "
    "while clearing tumours faster. This package has no mechanism for that and does not invent one."
)

#: The same lesion, found by mRNA-seq instead of flow cytometry, plus a named candidate.
ANTIGEN_PRESENTATION_IS_THE_TOP_ENRICHED_TERM: str = (
    "PMID 31193204 applied FABIA biclustering to CTVT mRNA-seq and found 459 genes consistently "
    "expressed in vincristine-REGRESSED tumours and differentially expressed from progressive ones "
    "(FDR <= 0.001). The enriched terms were ANTIGEN PRESENTATION and LYSOSOME (FDR <= 0.05). Antigen "
    "presentation being the top term separating sensitive from progressive CTVT is report 369's lesion "
    "FOUND AGAIN BY A DIFFERENT INSTRUMENT -- mRNA sequencing rather than flow cytometry and mixed "
    "lymphocyte reaction. THE TUMOURS THAT RESPOND ARE THE ONES WITH INTACT PRESENTATION. It also "
    "names a buildable target, lysosomal membrane permeabilisation, with SIRAMESINE nominated as a "
    "candidate vincristine enhancer: a specific small molecule with a specific mechanism, derived "
    "computationally from transcriptome data, UNTESTED IN DOGS and recorded as untested."
)

#: Report 366's hypothesis, performed in a model rather than observed in a pair.
THE_LINEAGE_HYPOTHESIS_WAS_DONE_IN_A_MODEL: str = (
    "Report 366 recorded, as the authors' UNTESTED proposal, that resistance acquired under partial "
    "treatment in one host might be transmitted to the next as living cells. PMID 34980125 performed "
    "the analogous experiment: CTVT passaged through immunodeficient NOD/SCID mice and then inoculated "
    "into IMMUNOCOMPETENT beagles GREW FASTER AND METASTASIZED MORE FREQUENTLY than unpassaged CTVT, "
    "with tumour-promoting genes upregulated across chronic inflammation, chemotaxis, "
    "extracellular-space modification, NF-kappa-B signalling and focal adhesion. Its conclusion is the "
    "general form of the hypothesis: DEFECTIVE HOST IMMUNITY CAN RESULT IN GENE INSTABILITY AND ENABLE "
    "TRANSCRIPTOME REPROGRAMMING WITHIN TUMOUR CELLS. The host's immune state does not merely permit "
    "growth, it SELECTS A HERITABLE PHENOTYPE THAT THE NEXT HOST INHERITS. This is a MOUSE-PASSAGE "
    "MODEL, not a dog-to-dog transmission pair, so it supports the mechanism WITHOUT CONFIRMING report "
    "366's specific clinical claim."
)


def three_instruments_converge_on_presentation() -> dict[str, object]:
    """Report the convergence, the negative result, and the unchanged row.

    Returns the conventional and best-adjuvant floors, how many distinct instruments agree, and the
    open row.
    """
    conventional = THE_THREE_ARM_TRIAL[0]
    best = min(THE_THREE_ARM_TRIAL, key=lambda arm: arm.mean_weeks)
    return {
        "conventional_floor": conventional.delivered_kill_floor,
        "best_adjuvant_floor": best.delivered_kill_floor,
        "cohorts_agreeing_on_the_conventional_arm": 3,
        "unrelated_adjuvants_with_the_same_acceleration": 2,
        "immune_support_alone_is_sufficient": False,
        "antigen_presentation_confirmed_independently": True,
        "named_untested_candidate": "siramesine",
        "is_a_progression_interval": False,
        "open_rows": ("ctvt",),
    }
