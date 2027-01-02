"""Efflux is excluded, Ki-67 does not move, and the immune component is measured rather than guessed.

Report 366 named the falsifier that would settle report 365's kinetic hypothesis: resistant CTVT
showing elevated P-glycoprotein or ABCB1 instead of a low mitotic index. A randomized, double-blinded,
placebo-controlled trial in 24 dogs had already made that measurement, and it is read here in full.

The verdict is not comfortable for either earlier report. THE FALSIFIER DID NOT TRIGGER -- efflux is
not the mechanism -- BUT THE KINETIC ACCOUNT TAKES A SECOND AND HARDER HIT, because the proliferative
index does not move under vincristine while the tumour regresses. What the trial does establish is the
third mechanism both earlier reports could only name: the immune contribution, measured.

Credit: PMID 31620453 (Setthawongsin 2019, Front Vet Sci, PMC6759545), reached through PubMed's
related-article link from the systematic review and read in full. Reuses report 359's
RemissionTimeAnchor for the arithmetic.

The falsifier did not trigger: efflux is excluded
--------------------------------------------------
The trial assayed ABCB1 (P-glycoprotein/MDR1) and ABCG2 (BCRP) by qRT-PCR before and during treatment.
Neither rose: both showed a decreasing trend from pre-treatment, and ABCB1's week-2 rebound stayed
BELOW its pre-treatment level. The authors state the result plainly -- there were cases that showed
vincristine resistance but DID NOT SHOW A HIGH EXPRESSION OF ABCB1 AND ABCG2.

That is report 366's falsifier measured and not met. Efflux-pump upregulation is not how CTVT resists
vincristine in these dogs, which removes the most obvious alternative to the kinetic account.

But Ki-67 does not move under vincristine
------------------------------------------
Report 365 argued that vincristine kills in proportion to the fraction of cells transiting mitosis. If
that were the whole story, the surviving tumour's proliferative index should shift under treatment.
IT DOES NOT. Ki-67 proliferative index under vincristine alone showed NO DIFFERENCE between
pre-treatment and treatment, while the same tumours' relative volume fell significantly (p = 0.003).
Under the combination it did fall, from 26.47 to 21.78 at week 1 and to 0 at week 2, and was
significantly lower than vincristine alone at week 2 (p = 0.024).

A TUMOUR THAT SHRINKS WHILE ITS PROLIFERATIVE INDEX STAYS PUT IS NOT BEING KILLED IN PROPORTION TO ITS
MITOTIC FRACTION. Report 365's reading of the cytology score survives only as a partial account, and
the two hits it has now taken come from different instruments: a cycle-nonspecific drug failing
(report 366) and a proliferation marker not moving (here).

The third mechanism, measured
------------------------------
Both earlier reports could only name the immune contribution from a discussion section. This trial
measures it. The TILs/CTVT RATIO ROSE SIGNIFICANTLY from pre-treatment in both protocols, as
lymphocytes increased and tumour cells fell; the FIBROSIS AREA ROSE SIGNIFICANTLY on Masson's
trichrome, with tumour parenchyma replaced by fibrous tissue by the end of treatment. The authors
conclude that chemotherapy and tumour-infiltrating lymphocytes act SYNERGISTICALLY, and name the
pathway: lymphocyte IL-6 acting against the TGF-beta-1 that CTVT cells secrete to suppress the host
response.

So the mechanism is at least partly immunological, and that is now a measurement rather than a
hypothesis. Resistance that is neither efflux nor purely kinetic is consistent with failure of this
immune arm, which is what PMID 36990106's authors proposed and what report 366 recorded as the live
alternative.

The forward path, with a measured rate and a measured cost
-----------------------------------------------------------
This is the strongest CTVT forward path in the package, because unlike the in vitro synergy of report
362 and the vaccine trial of report 364 IT PRICES A RATE. Substituting subcutaneous L-asparaginase at
5000 IU/m2 on alternating weeks:

  - vincristine alone: complete response in 9 of 11 (81.8%), AVERAGE FIVE WEEKS
  - the combination: complete response in 12 of 13 (92.3%), AVERAGE THREE WEEKS, range 2 to 5
  - the difference in treatment time is significant (p = 0.019)
  - it is also CHEAPER: 260-280 USD against 315-330 USD

Three weeks to complete remission is a 21-day clearance span, so the delivered kill is at least
0.24/day against a 0.03 bar, where the five-week conventional arm gives 0.16/day -- which is exactly
report 359's independent figure. THE COMBINATION IS 1.5 TIMES THE CONVENTIONAL DELIVERED RATE AND 1.85
TIMES THE FASTEST FORWARD-CANDIDATE ARM IN THIS PACKAGE.

L-asparaginase is mechanistically orthogonal: it depletes asparagine and acts in G1, and the authors
note it is not involved with MDR-1. Both vincristine-resistant cases were rescued; the first, an
oro-nasal mass over 20 cm across that survived more than six vincristine applications, reached
complete remission in THREE applications of the combination.

What it still does not give
---------------------------
These are RESPONSE times, not progression intervals, so CTVT's row stays OPEN. The trial's own
limitations are a small sample and a SHORT FOLLOW-UP after treatment, which its authors state. One dog
died during treatment with a normal blood profile and no necropsy was permitted, and that death is
recorded here rather than set aside. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.the_last_disease_needed_a_response_time import RemissionTimeAnchor

__all__ = [
    "A_TUMOUR_SHRANK_WHILE_ITS_KI67_STAYED_PUT",
    "THE_FALSIFIER_WAS_MEASURED_AND_NOT_MET",
    "THE_IMMUNE_ARM_IS_MEASURED_NOT_GUESSED",
    "THE_ONE_DEATH_IS_NOT_SET_ASIDE",
    "THE_TWO_PROTOCOL_ARMS",
    "ProtocolArm",
    "the_efflux_account_is_excluded_too",
]

#: Report 366's named falsifier, measured by qRT-PCR and not met.
THE_FALSIFIER_WAS_MEASURED_AND_NOT_MET: str = (
    "Report 366 named the falsifier that would settle report 365's kinetic hypothesis: RESISTANT CTVT "
    "SHOWING ELEVATED P-GLYCOPROTEIN OR ABCB1 instead of a low mitotic index. This trial assayed ABCB1 "
    "(P-glycoprotein/MDR1) and ABCG2 (BCRP) by qRT-PCR before and during treatment, and NEITHER ROSE: "
    "both showed a decreasing trend from pre-treatment, and ABCB1's week-2 rebound stayed BELOW its "
    "pre-treatment level. The authors state it plainly -- there were cases that showed vincristine "
    "resistance but DID NOT SHOW A HIGH EXPRESSION OF ABCB1 AND ABCG2. THE FALSIFIER IS MEASURED AND "
    "NOT MET: efflux-pump upregulation is not how CTVT resists vincristine in these dogs, which "
    "removes the most obvious alternative to the kinetic account."
)

#: The second and harder hit on report 365, from a different instrument than report 366's.
A_TUMOUR_SHRANK_WHILE_ITS_KI67_STAYED_PUT: str = (
    "Report 365 argued vincristine kills in proportion to the fraction of cells transiting mitosis. If "
    "that were the whole story the surviving tumour's proliferative index should shift under "
    "treatment. IT DOES NOT. Ki-67 proliferative index UNDER VINCRISTINE ALONE SHOWED NO DIFFERENCE "
    "between pre-treatment and treatment, while the same tumours' relative volume fell significantly "
    "(p = 0.003). Under the combination it did fall -- 26.47 to 21.78 at week 1 to 0 at week 2 -- and "
    "was significantly lower than vincristine alone at week 2 (p = 0.024). A TUMOUR THAT SHRINKS WHILE "
    "ITS PROLIFERATIVE INDEX STAYS PUT IS NOT BEING KILLED IN PROPORTION TO ITS MITOTIC FRACTION. "
    "Report 365's reading survives only as a PARTIAL account, and its two hits come from different "
    "instruments: a cycle-nonspecific drug failing (report 366) and a proliferation marker not moving "
    "(here)."
)

#: The mechanism both earlier reports could only name from a discussion section.
THE_IMMUNE_ARM_IS_MEASURED_NOT_GUESSED: str = (
    "Reports 365 and 366 could only NAME the immune contribution, from another paper's discussion. "
    "This trial MEASURES it. The TILs/CTVT RATIO ROSE SIGNIFICANTLY from pre-treatment in both "
    "protocols as lymphocytes increased and tumour cells fell, and the FIBROSIS AREA ROSE "
    "SIGNIFICANTLY on Masson's trichrome, tumour parenchyma being replaced by fibrous tissue by the "
    "end of treatment. The authors conclude that chemotherapy and tumour-infiltrating lymphocytes act "
    "SYNERGISTICALLY, and name the pathway: lymphocyte IL-6 acting against the TGF-beta-1 that CTVT "
    "cells secrete to suppress the host response. Resistance that is NEITHER EFFLUX NOR PURELY KINETIC "
    "is consistent with failure of this immune arm -- which is exactly what PMID 36990106's authors "
    "proposed and report 366 recorded as the live alternative, now a measurement rather than a guess."
)


@dataclass(frozen=True)
class ProtocolArm:
    """One arm of a response-time comparison, carrying what it cost as well as what it achieved.

    A forward path is only buildable if its price is known, so cost is a field rather than a remark.
    """

    label: str
    complete_response: int
    treated: int
    mean_weeks_to_response: float
    cost_usd_low: int
    cost_usd_high: int
    mechanism_note: str

    def __post_init__(self) -> None:
        if not 0 < self.complete_response <= self.treated:
            raise ValueError("complete responses must be positive and within the treated count")
        if self.mean_weeks_to_response <= 0:
            raise ValueError("a response time must be positive")
        if self.cost_usd_low > self.cost_usd_high:
            raise ValueError("cost range is inverted")

    @property
    def response_fraction(self) -> float:
        """Complete responses as a fraction of those treated."""
        return round(self.complete_response / self.treated, 3)

    @property
    def delivered_kill_floor(self) -> float:
        """Delivered kill implied by this arm's mean response time, via report 359's arithmetic."""
        return RemissionTimeAnchor(
            disease="ctvt",
            pmid="31620453",
            n_dogs=self.treated,
            cycles=int(self.mean_weeks_to_response),
            cycle_length_days=7.0,
            cohort=self.label,
        ).delivered_kill_floor


#: The two arms, each priced. The combination is the strongest CTVT forward path in the package. The combination is the strongest CTVT forward path in the package.
THE_TWO_PROTOCOL_ARMS: tuple[ProtocolArm, ...] = (
    ProtocolArm(
        label="vincristine alone, 0.025 mg/kg IV weekly",
        complete_response=9,
        treated=11,
        mean_weeks_to_response=5.0,
        cost_usd_low=315,
        cost_usd_high=330,
        mechanism_note="spindle poison, metaphase arrest, cell-cycle-specific",
    ),
    ProtocolArm(
        label=(
            "vincristine plus subcutaneous L-asparaginase 5000 IU/m2 on alternating weeks "
            "(significantly shorter treatment time, p = 0.019)"
        ),
        complete_response=12,
        treated=13,
        mean_weeks_to_response=3.0,
        cost_usd_low=260,
        cost_usd_high=280,
        mechanism_note=(
            "asparagine depletion acting in G1, mechanistically orthogonal to the spindle and, as the "
            "authors note, NOT INVOLVED WITH MDR-1; rescued both vincristine-resistant cases, the "
            "first an oro-nasal mass over 20 cm across that had survived more than six vincristine "
            "applications and reached complete remission in THREE applications of the combination"
        ),
    ),
)

#: A death inside the trial, recorded rather than set aside.
THE_ONE_DEATH_IS_NOT_SET_ASIDE: str = (
    "One dog in the combination arm, a 9-year-old male with extragenital CTVT at T3N1M, DIED DURING "
    "THE FIRST TWO WEEKS OF TREATMENT with a normal blood profile. NECROPSY WAS REFUSED by the owner, "
    "so the cause is unknown and cannot be attributed either to the disease or to the protocol. The "
    "trial included it in the clinical-pathological analysis but excluded it from response "
    "evaluation, which is why the combination arm reads 12 of 13 rather than 12 of 14. IT IS RECORDED "
    "HERE BECAUSE A FORWARD PATH PRICED ONLY ON ITS RESPONDERS IS MISPRICED."
)


def the_efflux_account_is_excluded_too() -> dict[str, object]:
    """Report the excluded mechanisms, the measured immune arm, and the priced forward path.

    Returns the delivered-kill floors of both arms, which mechanisms the trial excludes, and the row.
    """
    conventional, combination = THE_TWO_PROTOCOL_ARMS
    return {
        "pmid": "31620453",
        "efflux_upregulation_excluded": True,
        "kinetic_account_sufficient": False,
        "immune_arm_measured": True,
        "conventional_floor": conventional.delivered_kill_floor,
        "combination_floor": combination.delivered_kill_floor,
        "combination_is_cheaper": combination.cost_usd_high < conventional.cost_usd_low,
        "deaths_on_trial": 1,
        "is_a_progression_interval": False,
        "open_rows": ("ctvt",),
    }
