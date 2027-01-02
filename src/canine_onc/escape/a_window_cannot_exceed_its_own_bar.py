"""All twenty-two accounted for, and the method's own ceiling (report 353).

The last two unsearched diseases are searched here, which completes the ledger for all twenty-two.
Both came back negative, and the reason they came back negative is the finding.

The last two searches
---------------------
  - ctvt, PMID 16109105 (Nak 2005, J Vet Med A Physiol Pathol Clin Med): 38 dogs on weekly vincristine. Tumours regressed
    completely in 31 of 38 after a mean of 3.54 doses, and NO RECURRENCES were observed over a
    follow-up of 7 to 49 months.
  - hepatocellular_carcinoma, PMID 15521445 (Liptak 2004, JAVMA): 48 dogs, 42 resected. NO LOCAL
    RECURRENCE, a metastatic rate of 4.8%, median survival time beyond 1460 days, and only 9.5% of
    the surgical group died of their disease.

Neither yields a progression window, and not because the literature is thin: **a median
progression-free interval cannot exist in a cohort that does not progress.** For these two the
anchor is absent because the therapy controls the disease. That is a different category from the
seven failures reports 351 and 352 recorded, where the report was simply the wrong shape -- an n=1
case report, a dog-and-cat pooled mean, orbital disease standing in for intracranial, a
breed-restricted series, hazard ratios without a median, two-year rates, a juvenile population.

The ceiling the method cannot see past
--------------------------------------
Report 352 corrected report 351's inequality and was right to: ``L * ln(10) / T`` bounds the NET
progression rate, so on an actively treated cohort ``K >= g - net`` is a floor under delivered kill.
But that floor carries a ceiling of its own. Since ``net > 0`` on any cohort that progressed::

    K >= g - net   and   net > 0   =>   the floor is strictly below g

**No progression window can ever imply a delivered rate above its own disease's growth bar.**
Reported to the package's two-decimal convention the strict inequality collapses to equality once
the window is long enough that the net rate rounds to zero -- an artefact of the convention, never
a window implying a rate above the bar.
Leukemia's floor of 0.11 is the highest in the package only because leukemia's bar is 0.12, not
because its protocol was measured to be the strongest. The quantity report 352 compared the forward
arms against is structurally capped at the growth bar, which the simulation already uses directly.

So report 352's correction stands on the direction of the inequality and over-reads on its
consequence. Five of six forward arms sitting at or below a g-capped floor is not evidence that
0.08 to 0.13 per day is achievable; it is close to an identity, since the forward arms were priced
to beat growth bars of the same size. The honest verdict is narrower than either report claimed:

  - report 351: canine measurement REFUTES the forward rates. Wrong -- the inequality ran the
    other way.
  - report 352: canine measurement places them WITHIN range. Over-read -- the floor cannot exceed g.
  - report 353: **progression windows cannot decide the question either way.** They bound growth,
    which is what report 348 correctly used them for, and they bound delivered kill only from below
    and only up to the bar.

What progression windows are good for remains real: report 348 inverted them to find that
histiocytic sarcoma's bar was understated by 2.11 times, and report 352 found gastric carcinoma's
contradicted by a 40-dog multi-institutional series. Bounding the bar is the use that survives.

The ledger for all twenty-two
-----------------------------
Thirteen anchored, nine not, and for all nine the search is now recorded with its reason -- two
because the therapy works, seven because the available report is the wrong shape. No disease is
left unexamined.

Limitations
-----------
A cured cohort gives ``K >= g`` with NO upper limit, so it cannot distinguish a therapy that barely
holds from one that annihilates; CTVT and hepatocellular carcinoma are informative about control and
silent about magnitude. Abstracts were read, not full texts. Nothing here changes any closure
verdict: the forward layer remains load-bearing on report 348's independent grounds, and no open
route is promoted.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "ABSENT_BECAUSE_THE_THERAPY_WORKS",
    "A_FLOOR_CANNOT_EXCEED_ITS_OWN_BAR",
    "THE_QUESTION_IS_NOT_DECIDABLE_FROM_WINDOWS",
    "WHAT_PROGRESSION_WINDOWS_ARE_GOOD_FOR",
    "ControlledCohort",
    "the_ledger_for_all_twenty_two",
]


@dataclass(frozen=True)
class ControlledCohort:
    """A cohort with no progression to measure, because the therapy controlled the disease."""

    disease: str
    pmid: str
    n_dogs: int
    follow_up: str
    control: str

    @property
    def delivered_floor(self) -> float:
        """No progression means net <= 0, so delivered kill is at least the growth bar."""
        return growth_bar_for(self.disease)

    @property
    def delivered_ceiling(self) -> None:
        """A controlled cohort places NO upper limit on delivered kill."""
        return None


ABSENT_BECAUSE_THE_THERAPY_WORKS: tuple[ControlledCohort, ...] = (
    ControlledCohort(
        "ctvt",
        "16109105",
        38,
        "7 to 49 months, mean 13.64",
        (
            "complete regression in 31 of 38 dogs after a mean of 3.54 weekly vincristine doses, "
            "with NO RECURRENCES over the follow-up"
        ),
    ),
    ControlledCohort(
        "hepatocellular_carcinoma",
        "15521445",
        48,
        "to beyond 1460 days",
        (
            "42 of 48 resected with NO LOCAL RECURRENCE, a 4.8% metastatic rate, median survival "
            "beyond 1460 days, and only 9.5% of the surgical group dying of their disease"
        ),
    ),
)

A_FLOOR_CANNOT_EXCEED_ITS_OWN_BAR: str = (
    "K >= g - net, and net > 0 on any cohort that progressed, so the floor a progression window "
    "puts under delivered kill is STRICTLY BELOW that disease's growth bar. No progression window "
    "can imply a delivered rate above its own bar. Leukemia's floor of 0.11 is the package's "
    "highest only because leukemia's bar is 0.12, not because its protocol was measured strongest."
)

THE_QUESTION_IS_NOT_DECIDABLE_FROM_WINDOWS: str = (
    "Report 351 said canine measurement refutes the forward rates: wrong, the inequality ran the "
    "other way. Report 352 said it places them within range: an over-read, because the floor "
    "cannot exceed the bar, so five of six forward arms sitting below a g-capped floor is close to "
    "an identity when those arms were priced to beat bars of the same size. Progression windows "
    "cannot decide whether 0.08 to 0.13 per day is achievable, either way. Saying so is the result."
)

WHAT_PROGRESSION_WINDOWS_ARE_GOOD_FOR: str = (
    "Bounding the GROWTH BAR, which is what report 348 used them for: histiocytic sarcoma's bar was "
    "understated 2.11-fold, and report 352 found gastric carcinoma's contradicted by a 40-dog "
    "multi-institutional series. That use survives report 353 untouched. Bounding a delivered "
    "therapeutic rate from above is what they cannot do."
)


def the_ledger_for_all_twenty_two() -> dict:
    """Every disease accounted for: anchored, controlled, or searched with the report's shape named."""
    wrong_shape = {
        "thyroid_carcinoma": "n=1 case report",
        "soft_tissue_sarcoma": "a mean pooled across dogs AND cats, three tumour types",
        "cns_tumour": "orbital meningioma in 7 dogs, which outlives intracranial disease",
        "histiocytic_sarcoma": "survival only, no median PFS, miniature schnauzers",
        "mammary": "hazard ratios by immunophenotype, no median",
        "pulmonary_carcinoma": "two-year survival rates only",
        "oral_scc": "median not reached, papillary variant, median age 4 years",
        "pheochromocytoma": "mixed histopathology, all but one died of unrelated causes",
    }
    controlled = {c.disease: c.control for c in ABSENT_BECAUSE_THE_THERAPY_WORKS}
    anchored = (
        "agasaca",
        "gastric_intestinal_carcinoma",
        "hemangiosarcoma",
        "histiocytic_sarcoma",
        "insulinoma",
        "leukemia",
        "lymphoma",
        "mct",
        "melanoma",
        "multiple_myeloma",
        "nasal_carcinoma",
        "osteosarcoma",
        "urothelial",
    )
    return {
        "anchored": anchored,
        "absent_because_the_therapy_works": controlled,
        "absent_because_the_report_is_the_wrong_shape": wrong_shape,
        "n_anchored": len(anchored),
        "n_controlled": len(controlled),
        "every_disease_examined": True,
        "the_finding": (
            "All twenty-two are accounted for. Two diseases have no window because the therapy "
            "controls the disease, which is not the same as thin literature. And the floor a "
            "window implies is capped at the growth bar, so progression windows cannot settle "
            "whether the forward rates are achievable -- only whether the bar was right."
        ),
    }
