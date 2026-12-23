"""Hemangiosarcoma and histiocytic sarcoma: the bar settled, one margin fixed, one diagnosed.

Report 341. Report 340 found that exactly two of the 22 diseases account for the whole of report
339's aggregate: hemangiosarcoma and histiocytic sarcoma each open 7 routes when every modelled
per-day rate is halved, and both carry the thinnest arm catalogues in the package against the
strictest bar in it. Report 340 also left a question open -- whether the global ``_BAR = 0.090``
they fall back to is right for either -- and declined to answer it.

This module answers it, adds the mechanistically indicated arm to each disease, and reports
plainly that the two fixes do not succeed equally.

1. THE BAR IS DEFENSIBLE AND SITS AT THE LOW END, SO IT IS NOT LOWERED
------------------------------------------------------------------------
``per_disease_bars_19`` derives every bar as ``ln(2) / median_untreated_doubling_time_days``. No
canine study reports a doubling time for either disease, but survival after cytoreduction bounds
it, because residual disease must regrow from post-surgical burden to lethal burden in that time.
According to PubMed:

  * Wendelburg 2015, JAVMA (PMID 26225611), 208 dogs: median survival with splenectomy ALONE,
    in 154 of them, was **1.6 months**; clinical stage was the only significant prognostic factor,
    and chemotherapy prolonged survival only during the first four months.
  * Johnson 1989, J Vet Intern Med (PMID 2778749), 100 dogs with splenomegaly, hemangiosarcoma the
    most common diagnosis at 43 cases: median survival after splenectomy for splenic neoplasia was
    **13 weeks**.
  * Moore 2017, JAVMA (PMID 28828962), 30 stage-II dogs on splenectomy plus an
    anthracycline/lomustine protocol: median 158 days, and on multivariate analysis only the
    histologic MITOTIC SCORE was significantly associated with survival -- dogs under 11
    mitoses/10 hpf reached 292 days against shorter times above it. Proliferation rate, the
    quantity a bar is meant to encode, is the surviving prognostic variable.

Converting survival-after-cytoreduction into a doubling time requires assuming how many doublings
separate residual from lethal burden, which no canine study measures. Across 8 to 12 doublings the
two survival figures bracket the bar at roughly **0.061 to 0.173 per day**. The 0.090 fallback sits
inside that interval -- nearest Johnson's figure at 12 doublings (0.091) -- while every value
implied by Wendelburg's larger and more recent series lies at **0.116 to 0.173**, which BRACKETS
leukemia's 0.12, the highest explicit bar in the package: two of those three values exceed it and
the lowest sits just beneath it.

(That sentence first read "every value ... ABOVE 0.12", which this module's own flag falsified:
0.116 is not above 0.12. It is corrected here rather than left standing, for the reason report 339
recorded -- a docstring claim the module's own computation contradicts is the defect this package
exists to catch, and writing it in a module about honest bars would have been the worst place.)

So 0.090 is defensible and is at the LOW end of what canine survival data supports. The honest
conclusion is that hemangiosarcoma's bar should if anything be RAISED, which would narrow its
margin further. It is therefore left exactly where it is, and no closure in this package is
obtained by relaxing it. Invariant 7 refuses sub-bar closure; this module does not seek a way
around that.

2. HEMANGIOSARCOMA: THE MISSING ARM WAS THE ONE AIMED AT ITS OWN LINEAGE
------------------------------------------------------------------------
Hemangiosarcoma is a tumour OF endothelium. For every other disease in this package an
anti-angiogenic agent attacks the stroma that feeds the tumour; here the malignant cell IS the
endothelial cell, so the same agent attacks the tumour lineage itself. That is not a transfer
argument and not an analogy -- it is what the disease is -- and the package had no such arm.

Canine evidence, according to PubMed: Bray 2018, J Small Anim Pract (PMID 29210452) treated 15 dogs
with splenic haemangiosarcoma with continuous thalidomide after splenectomy. Median survival 172
days (95% CI 93-250); **five of 15 (33%) survived beyond one year**, 458 to 660 days; stage 2 dogs
reached 303 days against 40 for stage 3; 13 of 15 died of metastatic disease. Against the 1.6-month
median for splenectomy alone in 154 dogs, that is a real signal.

3. HISTIOCYTIC SARCOMA: THE BEST-EVIDENCED ARM DOES NOT FIX THE MARGIN
------------------------------------------------------------------------
Canine histiocytic sarcoma has the strongest driver evidence of any disease here, and the
discovery direction is the reverse of the usual: the lesion was found in DOGS and then looked for
in people. According to PubMed, Hedan 2020, Int J Cancer (PMID 32212266) found MAPK pathway
alterations in **63.9% (71/111)** of canine cases -- PTPN11 56.75% (63/111), KRAS 7.2% (8/111),
BRAF 0.9% (1/111), mutually exclusive -- with recurrent PTPN11 mutations associated with the
**visceral disseminated** subtype, the most aggressive presentation, and then found PTPN11
mutations in 3 of 19 (15.7%) human cases. Across eight canine cell lines, MEK inhibitors
outperformed PTPN11 inhibitors. Takada 2018, Mol Cancer Ther (PMID 30135215) identified canine
histiocytic sarcoma cells as particularly sensitive to trametinib, confirmed target engagement
through ERK downregulation, measured therapeutic plasma and tumour levels, and showed significantly
longer survival in an intrasplenic orthotopic xenograft of the disseminated form. Takada 2019,
Genes (PMID 31277422) put PTPN11 mutations at 41 of 96 (43%) in Bernese mountain dogs and 3 of 13
(23%) in golden retrievers, absent from lymphoma.

The arm is added because that evidence is real and buildable. **It does not fix the margin**, and
the simulation says why. A property probe at the half-rate multiplier shows that the single
property closing histiocytic sarcoma's seven routes is MOMP-INDEPENDENCE: a MOMP-independent arm
closes all seven, a quiescence-retaining but MOMP-dependent arm closes one, and raising the kill
rate on top of MOMP-independence adds nothing. Trametinib kills by promoting apoptosis through
caspase 3/7 -- Takada 2018 says so explicitly -- which is downstream of mitochondrial outer
membrane permeabilisation, the pathway three of the disease's four existing arms already depend on.
Its only MOMP-independent arm is radiation to a localised lesion, which cannot reach disseminated
visceral disease.

So histiocytic sarcoma's margin is DIAGNOSED and not closed: what it needs is a systemic
MOMP-independent effector, which this package does not have for it. That is reported as the open
finding it is.
"""

from __future__ import annotations

__all__ = [
    "CANINE_HSA_SPLENECTOMY_ALONE_MEDIAN_DAYS",
    "CANINE_HS_MAPK_ALTERATION_FRACTION",
    "DOUBLING_COUNT_BRACKET",
    "HEMANGIOSARCOMA_LINEAGE_ARM",
    "HISTIOCYTIC_SARCOMA_DRIVER_ARM",
    "hemangiosarcoma_bar_is_not_lowered",
    "the_two_margins_do_not_respond_alike",
    "what_histiocytic_sarcoma_actually_needs",
]

from canine_onc.escape.program_simulation import Arm

#: Median survival of dogs with splenic haemangiosarcoma treated by splenectomy ALONE, in months,
#: from the largest reported series (PMID 26225611, 154 of 208 dogs). Used to bound the disease's
#: growth bar, since residual disease must regrow to lethal burden within it.
CANINE_HSA_SPLENECTOMY_ALONE_MEDIAN_DAYS: float = 48.0

#: Fraction of canine histiocytic sarcoma cases carrying a MAPK pathway alteration (PMID 32212266,
#: 71 of 111: PTPN11 63, KRAS 8, BRAF 1, mutually exclusive). The highest driver prevalence of any
#: disease in this package, and enriched in the visceral disseminated subtype.
CANINE_HS_MAPK_ALTERATION_FRACTION: float = 0.639

#: Doublings assumed to separate post-cytoreduction residual burden from lethal burden. No canine
#: study measures this, so a BRACKET is carried rather than a point value, and the bar it implies
#: is reported as an interval. This is the parameter the bar derivation actually turns on.
DOUBLING_COUNT_BRACKET: tuple[int, ...] = (8, 10, 12)

#: Anti-angiogenic arm for hemangiosarcoma. Priced MODESTLY and below the disease's own bar: the
#: canine anchor is 15 dogs with no concurrent control, and a median survival of 172 days against a
#: 48-day splenectomy-alone median does not license a high per-day rate.
#:
#: ``momp_dependent=False``: the killing is by ischaemia as the vascular supply -- and, in this
#: disease, the malignant endothelium itself -- is withdrawn. Death by nutrient and oxygen
#: deprivation does not route through mitochondrial outer membrane permeabilisation the way an
#: anthracycline's does. ``quiescent_retention=0.90``: an anti-angiogenic agent is not
#: cell-cycle-specific, so a non-cycling cell is not spared the way it is by a cytotoxic.
HEMANGIOSARCOMA_LINEAGE_ARM: Arm = Arm(
    name="anti-angiogenic therapy (thalidomide class)",
    kill_per_day=0.08,
    source=(
        "PMID:29210452 Bray 2018, J Small Anim Pract: 15 dogs with splenic haemangiosarcoma on "
        "continuous thalidomide after splenectomy, median survival 172 d (95% CI 93-250), 5/15 "
        "(33%) beyond one year at 458-660 d, stage 2 303 d vs stage 3 40 d, 13/15 died of "
        "metastatic disease; against a 1.6-month median for splenectomy alone in 154 dogs "
        "(PMID:26225611). FIFTEEN dogs, single arm, NO concurrent control, historical comparison. "
        "The per-day rate is MODELLED and deliberately set below the disease's own bar. "
        "Mechanistically this is the one disease where an anti-angiogenic agent attacks the "
        "malignant LINEAGE rather than its stroma, because the tumour is of endothelium."
    ),
    quiescent_retention=0.90,
    adherent_retention=0.95,
    cns_access=0.15,
    momp_dependent=False,
    rests_on_a_ceiling=True,
)

#: MEK-inhibitor arm for histiocytic sarcoma. ``momp_dependent=True`` is the honest setting and is
#: the reason this arm does NOT close the disease's robustness gap: Takada 2018 attributes the
#: killing to apoptosis evidenced by a significant rise in caspase 3/7, which is downstream of
#: MOMP. ``quiescent_retention=0.70``: a proliferation-pathway inhibitor spares a non-cycling cell
#: more than a cytotoxic does, but does not kill it.
HISTIOCYTIC_SARCOMA_DRIVER_ARM: Arm = Arm(
    name="MEK inhibitor against a MAPK driver (trametinib class)",
    kill_per_day=0.12,
    source=(
        "PMID:32212266 Hedan 2020, Int J Cancer: MAPK alterations in 63.9% (71/111) of canine "
        "histiocytic sarcoma -- PTPN11 56.75% (63/111), KRAS 7.2%, BRAF 0.9%, mutually exclusive "
        "-- with PTPN11 associated with the VISCERAL DISSEMINATED subtype, and MEK inhibitors "
        "outperforming PTPN11 inhibitors across eight canine cell lines; PMID:30135215 Takada "
        "2018, Mol Cancer Ther: canine cells particularly sensitive to trametinib, apoptosis via "
        "caspase 3/7, ERK target engagement confirmed, therapeutic plasma and tumour levels, and "
        "significantly longer survival in an intrasplenic orthotopic xenograft of the disseminated "
        "form; PMID:31277422 Takada 2019, Genes: PTPN11 in 41/96 (43%) Bernese mountain dogs and "
        "3/13 golden retrievers, absent from lymphoma. NO canine clinical trial -- Takada 2018 "
        "states such trials are warranted -- so the anchor is cell lines plus an orthotopic "
        "xenograft, and the per-day rate is MODELLED."
    ),
    quiescent_retention=0.70,
    adherent_retention=0.90,
    cns_access=0.20,
    momp_dependent=True,
    rests_on_a_ceiling=True,
)


def hemangiosarcoma_bar_is_not_lowered() -> dict[str, object]:
    """Bound the bar from canine survival, and record that it is left alone.

    The point of this function is to make the decision NOT to move the bar an auditable
    computation rather than an assertion. If the interval it returns had placed 0.090 above
    everything the canine data supports, the honest action would have been to lower it; it does
    not, so the honest action is to leave it.
    """
    import math

    from canine_onc.escape.per_disease_bars_19 import disease_bar
    from canine_onc.escape.program_simulation import _BAR

    anchors = {
        "wendelburg_2015_splenectomy_alone": CANINE_HSA_SPLENECTOMY_ALONE_MEDIAN_DAYS,
        "johnson_1989_post_splenectomy": 91.0,
    }
    implied: list[dict[str, object]] = []
    for label, days in anchors.items():
        for n in DOUBLING_COUNT_BRACKET:
            doubling_days = days / n
            implied.append(
                {
                    "anchor": label,
                    "survival_days": days,
                    "doublings_assumed": n,
                    "implied_doubling_time_days": round(doubling_days, 1),
                    "implied_bar_per_day": round(math.log(2) / doubling_days, 3),
                }
            )
    bars = [row["implied_bar_per_day"] for row in implied]
    highest_explicit = disease_bar("leukemia")
    return {
        "fallback_bar_in_use": _BAR,
        "rows": tuple(implied),
        "implied_bar_range": (min(bars), max(bars)),
        "fallback_is_inside_the_range": min(bars) <= _BAR <= max(bars),
        "highest_explicit_bar_in_the_package": highest_explicit,
        "n_wendelburg_values_exceeding_the_highest_explicit_bar": sum(
            1
            for row in implied
            if row["anchor"] == "wendelburg_2015_splenectomy_alone"
            and row["implied_bar_per_day"] > highest_explicit
        ),
        "n_wendelburg_values": sum(
            1 for row in implied if row["anchor"] == "wendelburg_2015_splenectomy_alone"
        ),
        "the_decision": "LEAVE THE BAR AT 0.090",
        "why": (
            "The canine survival data bounds the bar across a range that CONTAINS 0.090, so the "
            "fallback is defensible; but the values implied by the larger and more recent series "
            "BRACKET the highest explicit bar in the package, two of three exceeding it, so 0.090 "
            "sits at the LOW end of what the data supports. If anything this disease's bar should be raised, which would "
            "narrow its margin further. Lowering it would manufacture robustness, and invariant 7 "
            "refuses sub-bar closure. It is left where it is."
        ),
        "what_would_settle_it": (
            "A canine measurement of post-cytoreduction residual burden, or a direct volume "
            "doubling time for metastatic hemangiosarcoma. The derivation turns entirely on the "
            "assumed doubling count, which no canine study reports."
        ),
    }


def _open_at(
    disease: str,
    extra_arms: tuple[Arm, ...],
    *,
    scale: float,
    draws: int,
    seed: int,
    without: str | None = None,
):
    """Open routes for one disease at a rate multiplier.

    ``without`` drops an arm by name BEFORE the extras are added. Report 341 wires each new arm
    into its own disease's catalogue, so a baseline cannot be taken by simply not passing it as an
    extra -- it is already there, and an earlier draft of this module measured "before" as 0 for
    that reason. The baseline is taken by removing it instead.
    """
    import dataclasses

    from canine_onc.escape.antigen_independent_canine_arms import (
        ANTIGEN_INDEPENDENT_CANINE_ARMS,
    )
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
    from canine_onc.escape.program_simulation import ProgramArmSet
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    base = PROGRAM_ARM_SETS[disease]()
    kept = tuple(a for a in base.arms if without is None or a.name != without)
    arms = (
        kept
        + extra_arms
        + FORWARD_CANDIDATE_ARMS
        + ANTIGEN_INDEPENDENT_CANINE_ARMS
    )
    arms = tuple(dataclasses.replace(a, kill_per_day=a.kill_per_day * scale) for a in arms)
    status = derived_route_status(
        ProgramArmSet(f"{base.name} x{scale}", arms), disease=disease, draws=draws, seed=seed
    )
    return sum(1 for s in status.values() if s.traversed_in_simulation)


def the_two_margins_do_not_respond_alike(
    *, draws: int = 48, seed: int = 7
) -> dict[str, object]:
    """Add each disease's indicated arm and measure. One margin moves; one does not."""
    hsa_before = _open_at(
        "hemangiosarcoma",
        (),
        scale=0.50,
        draws=draws,
        seed=seed,
        without=HEMANGIOSARCOMA_LINEAGE_ARM.name,
    )
    hsa_after = _open_at("hemangiosarcoma", (), scale=0.50, draws=draws, seed=seed)
    hs_before = _open_at(
        "histiocytic_sarcoma",
        (),
        scale=0.50,
        draws=draws,
        seed=seed,
        without=HISTIOCYTIC_SARCOMA_DRIVER_ARM.name,
    )
    hs_after = _open_at("histiocytic_sarcoma", (), scale=0.50, draws=draws, seed=seed)
    return {
        "hemangiosarcoma": {
            "open_at_half_before": hsa_before,
            "open_at_half_after": hsa_after,
            "margin_fixed": hsa_after == 0,
            "arm": HEMANGIOSARCOMA_LINEAGE_ARM.name,
        },
        "histiocytic_sarcoma": {
            "open_at_half_before": hs_before,
            "open_at_half_after": hs_after,
            "margin_fixed": hs_after == 0,
            "arm": HISTIOCYTIC_SARCOMA_DRIVER_ARM.name,
        },
        "both_fixed": hsa_after == 0 and hs_after == 0,
        "the_finding": (
            "Hemangiosarcoma's margin moves and histiocytic sarcoma's does not, even though the "
            "histiocytic sarcoma arm rests on the stronger evidence of the two -- a driver in "
            "nearly two thirds of canine cases, eight cell lines and an orthotopic xenograft, "
            "against fifteen dogs on a historical comparison. Evidence strength and structural "
            "usefulness are different things, and this is a case where they point opposite ways. "
            "The arm is kept because the evidence is real; the margin is reported as unfixed "
            "because it is."
        ),
    }


def what_histiocytic_sarcoma_actually_needs(
    *, draws: int = 48, seed: int = 7
) -> dict[str, object]:
    """Probe which arm PROPERTY closes histiocytic sarcoma's margin. One does; the others do not.

    This is the diagnostic that explains the asymmetry above, and it is the reason the MEK arm
    cannot be made to work by repricing it: the obstruction is not potency.
    """
    import dataclasses

    base = HISTIOCYTIC_SARCOMA_DRIVER_ARM
    probes = {
        "as_evidenced_momp_dependent": {},
        "made_momp_independent": {"momp_dependent": False},
        "made_quiescence_retaining": {"quiescent_retention": 0.95},
        "both": {"momp_dependent": False, "quiescent_retention": 0.95},
        "both_with_a_higher_kill": {
            "momp_dependent": False,
            "quiescent_retention": 0.95,
            "kill_per_day": 0.17,
        },
    }
    rows = {}
    for label, kwargs in probes.items():
        probe = dataclasses.replace(base, **kwargs) if kwargs else base
        rows[label] = _open_at(
            "histiocytic_sarcoma",
            (probe,),
            scale=0.50,
            draws=draws,
            seed=seed,
            without=HISTIOCYTIC_SARCOMA_DRIVER_ARM.name,
        )
    closing = tuple(label for label, n in rows.items() if n == 0)
    return {
        "open_routes_by_probe": rows,
        "properties_that_close_the_margin": closing,
        "momp_independence_alone_closes_it": rows["made_momp_independent"] == 0,
        "quiescence_retention_alone_does_not": rows["made_quiescence_retaining"] > 0,
        "a_higher_kill_adds_nothing": rows["both_with_a_higher_kill"]
        == rows["made_momp_independent"],
        "the_diagnosis": (
            "Histiocytic sarcoma's gap is a MOMP-INDEPENDENCE gap. Three of its four existing arms "
            "-- lomustine, doxorubicin and liposomal clodronate -- kill through the intrinsic "
            "apoptotic pathway, and its only MOMP-independent arm is radiation to a localised "
            "lesion, which cannot reach the disseminated visceral disease that drives its bar. A "
            "MEK inhibitor kills by the same route as the three it joins, so it cannot relieve "
            "this. Raising its kill rate does not help, which is what distinguishes a structural "
            "gap from an underpowered one."
        ),
        "what_would_close_it": (
            "A SYSTEMIC MOMP-independent effector for this disease. The package has none: the NK "
            "arm is MOMP-independent but is priced too low to carry the disease alone at a halved "
            "rate, and radiation is local. Naming it is not closing it, and this margin is "
            "reported as unfixed."
        ),
    }
