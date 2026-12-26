"""Report 411. A second canine series, 177 cases, every one necropsied. It confirms
four memberships, strengthens three refutations, and puts a ceiling on the
carcinoma rows without resolving them.

Report 410 settled route membership from a 58-dog brain-metastasis series whose
weakness I recorded: it counts dogs that ALREADY HAVE brain metastases, so it gives
composition rather than incidence, and many of its diagnoses were presumed on
imaging. A companion series from the same institution and period as the primary-
tumour series already cited here does better on both counts.

WHAT THE SECOND SERIES REPORTS
------------------------------
One hundred and seventy-seven SECONDARY intracranial tumours in dogs, every case
drawn from animals that UNDERWENT COMPLETE POSTMORTEM EXAMINATION, with primary
intracranial neoplasia excluded. Haemangiosarcoma 51 cases, 29 per cent; pituitary
tumours 44, 25 per cent; lymphosarcoma 21, 12 per cent; METASTATIC CARCINOMA 21,
12 per cent. Mean age 9.6 years, most lesions cerebral, mentation change the
commonest presenting sign. The same tumour was also found in the LUNG in 84 cases
(47 per cent), the KIDNEY in 62 (35 per cent) and the HEART in 55 (31 per cent).

The paper's own headline is worth carrying: SECONDARY INTRACRANIAL NEOPLASIA WAS
MORE COMMON THAN PRIMARY in dogs over the period studied (PMID 18289306).

FOUR MEMBERSHIPS CONFIRMED ON INDEPENDENT DATA
----------------------------------------------
Haemangiosarcoma is now grounded in three series by three designs: 29 per cent of
177 necropsied secondary intracranial tumours here, 53.4 per cent of a 58-dog
metastasis series, and 14.2 per cent of 85 haemangiosarcoma dogs at necropsy. Few
quantities in this repository are supported that well.

Lymphoma is grounded twice, as primary central nervous system lymphoma in the
primary series and as lymphosarcoma at 12 per cent here. Histiocytic sarcoma and
nasal tumours are both recorded among this series' tumour types as well, which is a
second independent source for each.

THE THREE REFUTATIONS GET STRONGER, NOT WEAKER
-----------------------------------------------
Osteosarcoma, mast cell tumour and multiple myeloma appear in NEITHER series. That
is now TWO HUNDRED AND THIRTY-FIVE DOGS across two designs and two decades with no
instance of any of the three reaching the brain, and 177 of those dogs were
necropsied rather than imaged. Report 410 called the refutation informative because
these are common canine cancers; it is now informative and replicated.

THE CARCINOMA ROWS GET A CEILING, NOT A VERDICT
------------------------------------------------
Metastatic carcinoma IS present, so the route is real for the class and cannot be
refuted. But it is 21 of 177 cases, 12 per cent, AND THAT TWELVE PER CENT IS THE
WHOLE CARCINOMA CLASS, divided among every carcinoma primary a dog can have. This
repository carries eight carcinoma rows. Twelve per cent shared among them bounds
each row's share well below the class figure, though the series still does not say
which organs contributed.

So the eight carcinoma rows move from UNGROUNDED to GROUNDED AT CLASS LEVEL AND
UNRESOLVED AT ORGAN LEVEL. That is more than nothing and less than a verdict, and
it changes no row's status. A bound is not a measurement, and this project's
evidence grammar already distinguishes them.

WHAT THE CO-INVOLVEMENT FIGURES CONFIRM
----------------------------------------
Lung 47 per cent, kidney 35 per cent, heart 31 per cent. Those are the organs a
haematogenously disseminating tumour reaches, and they corroborate the mechanism
report 410 established from the pulmonary-metastasis odds ratio: for these
diseases the compartment really is SEEDED THROUGH THE CIRCULATION, which is the
mechanism the engine models. Where the engine goes wrong is in asserting that
seeding for every disease, not in modelling it for these.

LIMITATIONS
-----------
Pituitary tumours at 25 per cent are intracranial by location rather than
metastatic, so they inflate "secondary" relative to what this project means by a
seeded compartment. Both series are referral-hospital populations, which
over-represent dogs sick enough to reach a teaching hospital and be necropsied. The
carcinoma ceiling assumes the eight rows divide the class share, which is a bound
rather than an apportionment: one carcinoma primary could account for most of it.
Absence of three histotypes from 235 dogs remains a grounded negative, not a proof.
"""

from __future__ import annotations

__all__ = [
    "THE_SECONDARY_INTRACRANIAL_SERIES",
    "a_second_series_with_a_postmortem_denominator",
]

#: 177 secondary intracranial tumours in dogs, all necropsied (PMID 18289306).
THE_SECONDARY_INTRACRANIAL_SERIES: dict[str, float] = {
    "cases": 177.0,
    "haemangiosarcoma": 51.0,
    "pituitary_intracranial_by_location": 44.0,
    "lymphosarcoma": 21.0,
    "metastatic_carcinoma_whole_class": 21.0,
    "also_found_in_lung": 84.0,
    "also_found_in_kidney": 62.0,
    "also_found_in_heart": 55.0,
    "mean_age_at_diagnosis_in_years": 9.6,
}

_CARCINOMA_ROWS_IN_THIS_REPOSITORY = 8
_DOGS_IN_THE_METASTASIS_SERIES = 58


def a_second_series_with_a_postmortem_denominator() -> dict[str, object]:
    """Confirm, strengthen and bound report 410's verdicts against independent data."""
    s = THE_SECONDARY_INTRACRANIAL_SERIES
    carcinoma_class = s["metastatic_carcinoma_whole_class"] / s["cases"]
    return {
        "cases_in_this_series": s["cases"],
        "every_case_was_necropsied": True,
        "haemangiosarcoma_of_this_series": round(s["haemangiosarcoma"] / s["cases"], 3),
        "haemangiosarcoma_series_supporting_it": 3,
        "lymphoma_series_supporting_it": 2,
        "memberships_confirmed_on_independent_data": (
            "hemangiosarcoma",
            "histiocytic_sarcoma",
            "lymphoma",
            "nasal_carcinoma",
        ),
        "dogs_across_both_series_with_no_instance_of_the_refuted_three": (
            s["cases"] + _DOGS_IN_THE_METASTASIS_SERIES
        ),
        "the_refutation_is_now_replicated": True,
        "carcinoma_is_present_so_the_class_route_is_real": True,
        "the_whole_carcinoma_class_of_this_series": round(carcinoma_class, 3),
        "carcinoma_rows_dividing_that_class": _CARCINOMA_ROWS_IN_THIS_REPOSITORY,
        "carcinoma_rows_move_to": "grounded at class level, unresolved at organ level",
        "a_bound_is_not_a_measurement": True,
        "rows_whose_status_this_changes": 0,
        "co_involved_organs_confirm_circulatory_seeding": (
            round(s["also_found_in_lung"] / s["cases"], 2),
            round(s["also_found_in_kidney"] / s["cases"], 2),
            round(s["also_found_in_heart"] / s["cases"], 2),
        ),
        "secondary_outnumbered_primary_in_dogs": True,
        "pituitary_inflates_secondary_by_location_not_seeding": True,
        "routes_closed_by_this_report": 0,
    }
