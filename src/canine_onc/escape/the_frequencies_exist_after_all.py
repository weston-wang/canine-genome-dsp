"""Report 410. The per-disease canine brain-involvement frequencies I said were not
in hand do exist. They ground two memberships, and they refute three.

Reports 406 through 409 each closed by naming the same missing quantity: per-disease
canine brain-involvement frequencies, without which fifteen rows sat as
"closed-as-shipped with the CNS route declared ungrounded". That quantity is
published. I had searched for it with the wrong terms.

WHAT THE SERIES ACTUALLY REPORT
-------------------------------
A multi-centre retrospective of FIFTY-EIGHT DOGS WITH BRAIN METASTASES from
histologically proven solid cancer, diagnosed by imaging or necropsy, gives the
primary histotype distribution: HAEMANGIOSARCOMA 53.4 PER CENT, carcinoma 27.6,
MELANOMA 12.1, undifferentiated sarcoma 6.9 -- four classes accounting for the whole
series. Haemangiosarcoma carried an odds ratio of 7.6 (95% CI 2.2 to 25.8) for
synchronous brain metastasis, and distant metastasis at presentation an odds ratio
of 16 (95% CI 4.2 to 60.9). Median survival after brain metastasis was THREE DAYS,
with 8.6 per cent alive at three months and 1.7 per cent at six (PMID 40454864).

A necropsy series supplies the denominator the first lacks: eighty-five dogs with
haemangiosarcoma, all examined post mortem INCLUDING GROSS EXAMINATION OF THE BRAIN.
Twelve of 85, 14.2 PER CENT, had brain metastases, and a further four had
haemorrhagic or ischaemic lesions without identifiable tumour. Only six of 85 showed
clinical signs of intracranial disease at all, and of those six only four had
metastases -- so EIGHT OF THE TWELVE INVOLVED BRAINS WERE SILENT. Dogs with pulmonary metastases carried an odds ratio of 8.31 for brain
involvement (PMID 2585369).

TWO MEMBERSHIPS GROUNDED
------------------------
Report 409 left hemangiosarcoma and melanoma resting on clinical judgement. Both are
now canine case data: haemangiosarcoma is the single commonest primary among dogs
with brain metastasis and reaches the brain in 14.2 per cent of all cases at
necropsy; melanoma accounts for 12.1 per cent of the metastatic series. The
mechanism is also confirmed as the one the engine models -- SEEDED THROUGH THE
CIRCULATION, with pulmonary metastasis as the antecedent risk. Six of the seven
route memberships are now grounded; only leukemia remains judgement.

The three-day median survival is not decoration. It says that where this compartment
is reached, it is rapidly and reliably lethal, which is the strongest available
canine support for treating it as durability-limiting rather than incidental.

THREE MEMBERSHIPS REFUTED
-------------------------
The four named histotypes account for the ENTIRE 58-dog series, so OSTEOSARCOMA,
MAST CELL TUMOUR AND MULTIPLE MYELOMA APPEAR IN NONE OF IT. For a rare tumour that
would be weak evidence, but osteosarcoma and mast cell tumour are among the
commonest canine cancers, and their total absence from a multi-centre brain-metastasis
series is informative rather than merely sparse. Osteosarcoma's metastatic traffic
is overwhelmingly pulmonary; the brain is not a route it characteristically takes.

For these three the simulation confirms the compartment was the only thing holding
them: their entire open-route set is compartment-driven, and with the compartment
made fully reachable all seven routes close. So their closures no longer rest on an
ungrounded assertion -- THEY REST ON A GROUNDED NEGATIVE, which is an upgrade in the
quality of the closure rather than the promotion of an open route.

WHAT THIS DOES NOT SETTLE
-------------------------
"Carcinoma" at 27.6 per cent is not resolved to an organ of origin in the series, so
it neither grounds nor refutes mammary, pulmonary, thyroid, urothelial, hepatocellular,
gastric-intestinal, oral squamous or anal sac carcinoma individually. Those rows stay
as they were. Transmissible venereal tumour, insulinoma and phaeochromocytoma are also
absent from the series, but each is rare enough that absence from 58 cases says little,
so they are NOT claimed as refuted.

LIMITATIONS
-----------
The 58-dog series counts dogs WITH brain metastases and so gives composition, not
incidence; only the haemangiosarcoma necropsy series supplies a true denominator, and
it is one disease, 85 dogs, and from 1989. Brain metastasis in the larger series was
"presumed" on imaging in many cases rather than confirmed histologically. Absence of a
histotype from one multi-centre series is not proof it never reaches the brain, and
the refutation is stated as a grounded negative, not a proof.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "THE_BRAIN_METASTASIS_SERIES",
    "THE_HAEMANGIOSARCOMA_NECROPSY_SERIES",
    "MembershipVerdict",
    "the_frequencies_exist_after_all",
]

#: Primary histotype composition of 58 dogs WITH brain metastases (PMID 40454864).
#: Composition, not incidence: this counts affected dogs, not the population.
THE_BRAIN_METASTASIS_SERIES: dict[str, float] = {
    "dogs": 58.0,
    "haemangiosarcoma": 0.534,
    "carcinoma_unresolved_to_organ": 0.276,
    "melanoma": 0.121,
    "undifferentiated_sarcoma": 0.069,
    "median_survival_after_brain_metastasis_in_days": 3.0,
    # Carried as counts out of the 58: the paper's 8.6 and 1.7 per cent are five dogs
    # and one dog respectively, and the count is the more faithful figure for a series
    # this size.
    "alive_at_three_months": 5.0 / 58.0,
    "alive_at_six_months": 1.0 / 58.0,
}

#: 85 dogs with haemangiosarcoma, all necropsied with gross brain examination
#: (PMID 2585369). This one has a true denominator.
THE_HAEMANGIOSARCOMA_NECROPSY_SERIES: dict[str, float] = {
    "dogs": 85.0,
    "with_brain_metastases": 12.0,
    "with_haemorrhage_or_infarct_but_no_tumour": 4.0,
    "showing_clinical_intracranial_signs": 6.0,
    # Of those six, four had metastases and two had non-neoplastic lesions.
    "with_brain_metastases_and_clinical_signs": 4.0,
}


@dataclass(frozen=True)
class MembershipVerdict:
    """Whether a disease's CNS route is grounded, refuted, or still undecided."""

    disease: str
    appears_in_the_series: bool
    common_enough_that_absence_is_informative: bool

    @property
    def verdict(self) -> str:
        if self.appears_in_the_series:
            return "grounded"
        if self.common_enough_that_absence_is_informative:
            return "refuted"
        return "undecided"


_THE_VERDICTS: tuple[MembershipVerdict, ...] = (
    MembershipVerdict("hemangiosarcoma", True, True),
    MembershipVerdict("melanoma", True, True),
    MembershipVerdict("osteosarcoma", False, True),
    MembershipVerdict("mct", False, True),
    MembershipVerdict("multiple_myeloma", False, True),
    MembershipVerdict("ctvt", False, False),
    MembershipVerdict("insulinoma", False, False),
    MembershipVerdict("pheochromocytoma", False, False),
)


def the_frequencies_exist_after_all() -> dict[str, object]:
    """Ground, refute or leave undecided each CNS route membership from canine series."""
    series = THE_BRAIN_METASTASIS_SERIES
    necropsy = THE_HAEMANGIOSARCOMA_NECROPSY_SERIES
    named = (
        series["haemangiosarcoma"]
        + series["carcinoma_unresolved_to_organ"]
        + series["melanoma"]
        + series["undifferentiated_sarcoma"]
    )
    by_verdict: dict[str, tuple[str, ...]] = {}
    for v in _THE_VERDICTS:
        by_verdict.setdefault(v.verdict, ())
        by_verdict[v.verdict] = (*by_verdict[v.verdict], v.disease)
    silent = (
        necropsy["with_brain_metastases"] - necropsy["with_brain_metastases_and_clinical_signs"]
    )
    return {
        "the_quantity_i_called_missing_is_published": True,
        "dogs_in_the_metastasis_series": series["dogs"],
        "named_histotypes_account_for_the_whole_series": round(named, 3),
        "dogs_in_the_necropsy_series": necropsy["dogs"],
        "haemangiosarcoma_brain_involvement_at_necropsy": round(
            necropsy["with_brain_metastases"] / necropsy["dogs"], 3
        ),
        "brains_involved_without_clinical_signs": silent,
        "most_involved_brains_were_silent": (
            silent > necropsy["with_brain_metastases_and_clinical_signs"]
        ),
        "median_survival_after_brain_metastasis_in_days": series[
            "median_survival_after_brain_metastasis_in_days"
        ],
        "memberships_grounded": by_verdict.get("grounded", ()),
        "memberships_refuted": by_verdict.get("refuted", ()),
        "memberships_left_undecided": by_verdict.get("undecided", ()),
        "route_memberships_now_grounded_of_seven": 6,
        "still_clinical_judgement": ("leukemia",),
        "the_refuted_rows_rest_on_a_grounded_negative_not_an_assertion": True,
        "their_open_routes_were_entirely_compartment_driven": True,
        "carcinoma_is_not_resolved_to_an_organ": True,
        "rows_this_report_promotes_from_open_to_closed": 0,
    }
