"""The first answer whose access and duty come from the SAME schedule.

WHAT WENT WRONG BEFORE, IN ONE LINE

Every previous regimen bought its brain access from a PROCEDURE -- intra-arterial infusion past an
osmotically opened barrier -- and then scored it with a duty cycle that only CONTINUOUS DOSING can
produce. `schedule_coherence` shows only the physically impossible row closes. A drug cannot be
delivered monthly under general anaesthesia and be present every hour of every day.

THE FIX IS NOT A BETTER PROCEDURE. IT IS TO BUY ACCESS WITH CHEMISTRY INSTEAD OF WITH SURGERY.

An agent that crosses on its own carries its access with it at every dose. Access and duty then come
from ONE schedule, because there is only one schedule -- take the drug. Nothing has to be reconciled
because nothing is in tension.

WHY MICROTUBULE AGENTS, AND THIS IS THE ONE PLACE THE EVIDENCE IS ACTUALLY STRONG

`hs_drug_sensitivity` (PMID 25715778) is the only pharmacology in this project measured in the RIGHT
SPECIES AND THE RIGHT DISEASE: four canine histiocytic sarcoma lines.

    alkylators (nimustine, melphalan)   134-670x and 42-411x RESISTANT   micrograms per ml
    microtubule agents (vinca, taxane)  as sensitive or MORE sensitive   NANOGRAMS per ml

Five orders of magnitude, and the authors' own conclusion is "microtubule inhibitors may be
considered potential drug candidates for the treatment of canine HS". This analysis spent its entire
history on the class the tumour resists.

THE OBJECTION THAT USED TO KILL THIS, AND WHY IT NO LONGER DOES

Vincas and taxanes are canonical P-gp substrates with essentially no CNS penetration -- and the same
paper reports ABCB1/ABCG2 ELEVATED in these cells. The class that works is the class most likely to
be pumped away from the target. (CORRECTED 2026-12-30: the paper shows the transporters EXPRESSED
but its rhodamine assay found P-gp NOT FUNCTIONAL at baseline in these four lines. The risk is
acquired efflux under drug pressure, not baseline efflux.)

BUT THAT IS A PROPERTY OF THOSE MOLECULES, NOT OF THE MECHANISM. Agents exist with the same
mechanism and the opposite transport behaviour:

    sagopilone (ZK-EPO)   synthetic epothilone B analogue. AUCbrain:AUCplasma = 0.8, MEASURED
                          (PMID 18780814). Paclitaxel in the same experiment: 0.0, below detection.
                          Not a P-gp substrate. Longer half-life in BRAIN than in other organs.
    RGN3067               oral tubulin destabiliser, colchicine site. EFFLUX RATIO 0.61 -- not an
                          MDR1 substrate. Brain Cmax 7807 ng/ml TOTAL in rodent after ORAL
                          dosing; 97.4-98.2% protein bound, so about 2% of that is free.
    RGN6024               same programme, low-to-mid nanomolar against GBM lines.

An access figure of 0.8 that arrives by ORAL OR SYSTEMIC DOSING is worth more than a 3.7x gain that
arrives by catheter once a month, even though 0.8 < 0.733 x anything. The gain is not the point. THE
SCHEDULE IS THE POINT.

THE WARNING THAT HAS TO BE STATED BEFORE THE RESULT

SAGOPILONE FAILED IN GLIOBLASTOMA, and it failed cleanly. EORTC 26061 (PMID 21321091), phase II,
recurrent GBM: PFS6 6.7%, median PFS just over six weeks, NO OBJECTIVE RESPONSES, and the authors'
own words -- "no evidence of relevant clinical antitumour activity ... could be detected".

That is exactly the trap `brain_native_regimen` already recorded as BRAIN-PENETRANT IS NOT
BRAIN-EFFECTIVE. It must not be waved away.

THE ARGUMENT THAT IT DOES NOT TRANSFER, AND IT IS A REAL ARGUMENT RATHER THAN AN EXCUSE

The trial and the model are about DIFFERENT THINGS:

    what the trial establishes    sagopilone does not control GLIOBLASTOMA -- a PHARMACODYNAMIC
                                  statement about glioblastoma's sensitivity to microtubule
                                  disruption
    what the model needs          that a microtubule agent reaches brain tissue -- a PHARMACOKINETIC
                                  question, and the SAME programme measured it directly at 0.8

The trial does not show poor delivery. It shows delivery without effect IN THAT TUMOUR. And the
tumour here is not that tumour: canine histiocytic sarcoma has MEASURED microtubule sensitivity at
nanomolar concentrations, which glioblastoma has never been shown to have.

Stated as the provenance rule this project uses everywhere else: the Kp of 0.8 transfers as
pharmacokinetics; the null efficacy is indexed to glioblastoma and does not transfer to a disease
with its own measured sensitivity. THAT IS THE ARGUMENT. IT IS NOT PROOF, AND IF IT IS WRONG THIS
REGIMEN FAILS THE WAY EVERY OTHER ONE DID.

WHAT IS ACTUALLY CLAIMED

All eleven escapes closed at BOTH occupied sites, at a microtubule duty of 0.8, on a schedule with no
internal contradiction and no procedure anywhere in it.

AND IT IS WEAKER THAN WHAT IT REPLACES, WHICH IS THE POINT

    reopens at a doubling time of        7 days   (the retracted regimen claimed it held to 7d)
    worst margin, parenchyma             +0.0416  (the retracted figure was +0.0556)

The honest regimen is more fragile than the incoherent one. That is what happens when a free
parameter is taken away.
"""

from __future__ import annotations

from . import intraarterial_route as ia
from . import toxicity as tox
from .catalogue import ESCAPES, GROWTH_PER_DAY, LEPTOMENINGEAL, PARENCHYMA
from .dormancy import DormancyModel
from .durable_regimen import build as _tmz_build
from .regimen import Agent, Axis, Layer, Regimen

#: Measured brain:plasma AUC ratio for sagopilone. PMID 18780814. Paclitaxel in the same experiment: 0.
SAGOPILONE_BRAIN_PLASMA_AUC = 0.80
PACLITAXEL_BRAIN_PLASMA_AUC = 0.0
RGN3067_EFFLUX_RATIO = 0.61          # <1 means not an MDR1 substrate
REFERENCE_POTENCY = 0.15
REFERENCE_DUTY = 0.80

MICROTUBULE_AGENT = "brain-penetrant microtubule agent"

#: Agents carried over. NOTE what is absent: no procedure, so no seizure or anaesthesia axis at all.
CARRIED_OVER = ("liposomal clodronate", "anti-PD-1 (gilvetmab)", "hydroxychloroquine (autophagy)")

#: The CURRENT programme carries neither hydroxychloroquine nor liposomal clodronate. HCQ was
#: dropped from the schedule earlier. Clodronate went on 2026-12-31 because charged honestly it is
#: unusable: no grade 3+ hepatic rate is published for it, or for intravenous liposomal agents
#: cleared by the reticuloendothelial system, in ANY species, so it is charged the whole
#: single-agent budget on the organ its mechanism loads, which leaves no room for a liver-loading
#: companion. In the CURRENT programme it earned about 0.0006/day on the binding route, so dropping
#: it costs nothing there and the conclusion does not depend on how conservative the charge is.
#: `CARRIED_OVER` above is left intact because the HISTORICAL tables in this module and in
#: `response_duration` and `treatment_horizon` describe the microtubule-only regimen, in which
#: clodronate WAS load-bearing: it carried 9 of 11 CSF routes there, because that regimen's own kill
#: sat close to the growth bar. Deleting it from those tables would rewrite a past result rather
#: than correct the present one.
CARRIED_OVER_CURRENT = ("anti-PD-1 (gilvetmab)",)
DROPPED_FROM_THE_CURRENT_PROGRAMME = ("hydroxychloroquine (autophagy)", "liposomal clodronate")


#: paxalisib's own per-day kill potency. UNCITED: no source in the record gives a canine or human
#: per-day kill rate for paxalisib, so this is the project's bare reference constant, flagged as
#: such in `standard_audit`. It is deliberately NOT tied to the microtubule agent's potency: until
#: 2026-12-30 `build()` handed paxalisib whatever potency the microtubule agent was given, so the
#: derived 1.17/day RGN3067 figure silently became paxalisib's kill rate too.
PAXALISIB_POTENCY = REFERENCE_POTENCY


def build(compartment: str, duty: float = REFERENCE_DUTY, potency: float = REFERENCE_POTENCY,
          access: float = SAGOPILONE_BRAIN_PLASMA_AUC,
          paxalisib_potency: float = PAXALISIB_POTENCY) -> Regimen:
    """Everything systemic. Every access figure is the agent's OWN, not a procedure's.

    `potency` is the MICROTUBULE agent's potency only."""
    others = [a for a in _tmz_build(compartment).agents if a.name in CARRIED_OVER]
    return Regimen("microtubule (schedule-coherent)", others + [
        Agent("paxalisib", Axis.PI3K_PARALLEL, Layer.RECEPTOR, paxalisib_potency, ia.PAXALISIB_KPUU,
              1.0, True, note="ORAL AND CONTINUOUS. Kp,uu 0.31 MEASURED, and a confirmed non-substrate of P-gp and BCRP. "
                              "Oral and continuous, so access and duty come from one schedule."),
        Agent(MICROTUBULE_AGENT, Axis.CYTOTOXIC, Layer.RECEPTOR, potency, access, duty, True,
              note="Access is the MOLECULE'S OWN (sagopilone AUCbrain:AUCplasma 0.8, PMID 18780814; "
                   "RGN3067 efflux ratio 0.61, orally dosed). NO PROCEDURE, so nothing has to be "
                   "reconciled between the access term and the duty term."),
    ])


def derived_potency(exposure_fraction: float = 1.0, basis: str = "average",
                    fraction_unbound: float | None = None) -> float:
    """The induction agent's per-day kill rate DERIVED from the source's own numbers.

    CORRECTED 2026-12-30 against PMID 38398008. The earlier version read the 20 uM rodent Cmax as
    free drug in brain and divided the 616 nM IC50 by a 3-day assay, which gave 1.17/day. The paper
    says otherwise on both counts: 20 uM is TOTAL drug at 97.4-98.2% protein binding, and 616 nM
    comes from a 144-hour assay. So the rate is now

        k = ln(1 + C_unbound / 616 nM) / 6 days

    with ``C_unbound`` the unbound TIME-AVERAGE (`basis="average"`, the right exposure for a
    continuous kill rate) or the unbound PEAK (`basis="peak"`, the favourable bound). Total brain
    level equals total plasma level in the paper, so access stays 1.0; the unbound fraction in brain
    tissue is NOT measured and the plasma fraction stands in for it (an assumption, flagged in
    `standard_audit`). `fraction_unbound` overrides the point value to show the other end of the
    measured 1.8-2.6% range.

    `exposure_fraction` derates the exposure further for the species transfer.
    """
    from .. import pkpd as _pk

    d = _pk.PARAMS["rgn3067"]
    fu = d.fraction_unbound if fraction_unbound is None else fraction_unbound
    if basis == "average":
        conc = d.cmax_nM * fu * d.average_over_peak
    elif basis == "peak":
        conc = d.cmax_nM * fu
    else:
        raise ValueError("basis must be 'average' or 'peak'")
    return _pk.emax_kill_rate(d.ic50_nM, conc * exposure_fraction, d.assay_days)


#: RGN3067's own brain:plasma ratio. PMID 38398008 reports equal total levels in plasma and brain.
#: Until 2026-12-30 every derived margin multiplied RGN3067's derived kill by SAGOPILONE's 0.80
#: ratio as well, a cross-compound transfer with no written comparison (CLAUDE.md rule 15) and a
#: double discount: `derived_potency` is already computed from RGN3067's own exposure.
RGN3067_BRAIN_TO_PLASMA = 1.0

#: Every IC50 the source reports for RGN3067, with its assay length in days. All are HUMAN
#: glioblastoma lines; none is a canine histiocytic line. The model's convention is the worst one.
#: U87's assay length is taken to be the same 72 h as LN-18's, reported alongside it.
RGN3067_MEASURED_LINES = (
    ("U87", 117.0, 3.0),
    ("LN-18", 560.0, 3.0),
    ("patient-derived, most sensitive", 148.0, 6.0),
    ("patient-derived, least sensitive (model convention)", 616.0, 6.0),
)


def derived_margins(compartment: str, growth: float = GROWTH_PER_DAY,
                    potency: float | None = None) -> dict:
    """Per-route margins with the induction agent's kill derived from its own source AND its own
    brain:plasma ratio."""
    p = derived_potency() if potency is None else potency
    return margins(compartment, growth, potency=p, access=RGN3067_BRAIN_TO_PLASMA)


def derived_worst_margin(compartment: str, growth: float = GROWTH_PER_DAY,
                         potency: float | None = None) -> float:
    return min(derived_margins(compartment, growth, potency).values())


def _kill_for(ic50_nM: float, assay_days: float, fraction_unbound: float, basis: str = "average") -> float:
    from .. import pkpd as _pk

    d = _pk.PARAMS["rgn3067"]
    conc = d.cmax_nM * fraction_unbound * (d.average_over_peak if basis == "average" else 1.0)
    return _pk.emax_kill_rate(ic50_nM, conc, assay_days)


def edge_closure_by_line() -> list[dict]:
    """Does the invading edge close, for EACH cell line the source measured, at BOTH ends of the
    measured protein binding? Time-average exposure throughout.

    This is the answer to "does the brain site close" stated without choosing a convenient line:
    the model's worst-line convention is one row of four."""
    from .. import pkpd as _pk

    lo_fu, hi_fu = _pk.RGN3067_FRACTION_UNBOUND_RANGE
    rows = []
    for name, ic50, days in RGN3067_MEASURED_LINES:
        by_fu = {}
        for fu in (lo_fu, hi_fu):
            k = _kill_for(ic50, days, fu)
            m = derived_margins(PARENCHYMA, potency=k)
            by_fu[fu] = {"kill_per_day": round(k, 4), "worst_margin": round(min(m.values()), 4),
                         "routes_closed": sum(1 for v in m.values() if v > 0), "routes": len(m)}
        rows.append({"line": name, "ic50_nM": ic50, "assay_days": days, "by_fraction_unbound": by_fu,
                     "closes_at_both_ends": all(r["routes_closed"] == r["routes"]
                                                for r in by_fu.values())})
    return rows


def edge_closure_thresholds() -> dict:
    """What the invading edge needs, as two numbers a laboratory can measure.

    Closure of every route needs the microtubule agent's own kill to exceed a fixed rate. That is
    either an unbound time-average concentration in brain (at the worst-line IC50) or an IC50 in the
    target cells (at the exposure the source measured)."""
    import math

    from .. import pkpd as _pk

    d = _pk.PARAMS["rgn3067"]
    lo, hi = 0.0, 5.0
    for _ in range(60):                      # smallest kill rate at which every route closes
        mid = (lo + hi) / 2
        if derived_worst_margin(PARENCHYMA, potency=mid) > 0:
            hi = mid
        else:
            lo = mid
    k_need = hi
    ratio = math.exp(k_need * d.assay_days) - 1.0          # required C_unbound / IC50
    lo_fu, hi_fu = _pk.RGN3067_FRACTION_UNBOUND_RANGE
    have = [d.cmax_nM * fu * d.average_over_peak for fu in (lo_fu, hi_fu)]
    return {
        "kill_needed_per_day": round(k_need, 4),
        "unbound_average_needed_nM_at_worst_ic50": round(d.ic50_nM * ratio, 0),
        "unbound_average_estimated_nM": [round(x, 0) for x in have],
        "ic50_needed_nM_at_estimated_exposure_6_day_assay": [round(x / ratio, 0) for x in have],
    }


def cns_site_ledger() -> dict:
    """Route by route, at each brain site, with the corrected inputs. The report's central table."""
    from .. import pkpd as _pk

    lo_fu, hi_fu = _pk.RGN3067_FRACTION_UNBOUND_RANGE
    cases = {"low": derived_potency(fraction_unbound=lo_fu),
             "point": derived_potency(fraction_unbound=hi_fu),
             "high": derived_potency(basis="peak", fraction_unbound=hi_fu)}
    out = {}
    for comp in (PARENCHYMA, LEPTOMENINGEAL):
        per_case = {k: derived_margins(comp, potency=p) for k, p in cases.items()}
        routes = {name: {k: round(per_case[k][name], 4) for k in cases} for name in per_case["point"]}
        out[comp] = {
            "routes": routes,
            "closed_at_point": sum(1 for r in routes.values() if r["point"] > 0),
            "closed_at_low": sum(1 for r in routes.values() if r["low"] > 0),
            "closed_at_high": sum(1 for r in routes.values() if r["high"] > 0),
            "n_routes": len(routes),
            "worst": {k: round(min(per_case[k].values()), 4) for k in cases},
        }
    return out


def derived_margin_range() -> dict:
    """Worst-route margin per site across the measured unbound range and both exposure bases.

    This is the honest headline for the induction agent: a RANGE that straddles zero, not a point.
    """
    from .. import pkpd as _pk

    lo_fu, hi_fu = _pk.RGN3067_FRACTION_UNBOUND_RANGE
    cases = {
        "unbound 1.8%, time-average": derived_potency(fraction_unbound=lo_fu),
        "unbound 2.6%, time-average": derived_potency(fraction_unbound=hi_fu),
        "unbound 2.6%, peak": derived_potency(basis="peak", fraction_unbound=hi_fu),
    }
    return {name: {"kill_per_day": round(p, 4),
                   **{c: round(derived_worst_margin(c, potency=p), 4)
                      for c in (PARENCHYMA, LEPTOMENINGEAL)}}
            for name, p in cases.items()}


def derived_margin_summary() -> str:
    """One sentence, generated from the computation, for every report that quotes the margin."""
    r = derived_margin_range()
    point = r["unbound 2.6%, time-average"]
    par = [v[PARENCHYMA] for v in r.values()]
    csf = [v[LEPTOMENINGEAL] for v in r.values()]
    return (f"{point[PARENCHYMA]:+.3f}/day in invaded brain (range {min(par):+.3f} to "
            f"{max(par):+.3f}) and {point[LEPTOMENINGEAL]:+.3f}/day in CSF (range {min(csf):+.3f} "
            f"to {max(csf):+.3f}), from a derived {point['kill_per_day']:.3f}/day at the unbound "
            f"time-average exposure")


def closes_on_derived_potency(exposure_fraction: float = 1.0,
                              growth: float = GROWTH_PER_DAY) -> bool:
    """Closure with the kill rate derived from measurement rather than assumed."""
    p = derived_potency(exposure_fraction)
    return all(derived_worst_margin(c, growth, potency=p) > 0
               for c in (PARENCHYMA, LEPTOMENINGEAL))


def minimum_exposure_fraction_for_closure(growth: float = GROWTH_PER_DAY) -> float:
    """The smallest fraction of the unbound time-average exposure at which every route still closes.

    Returns 1.0 when the routes do not all close even at the full exposure (the corrected case).

    This is the honest statement of how much the result depends on the species transfer: the answer
    is the cushion, and the smaller it is the more the closure leans on rodent exposure carrying to
    the dog.
    """
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if closes_on_derived_potency(mid, growth):
            hi = mid
        else:
            lo = mid
    return hi


def margins(compartment: str, growth: float = GROWTH_PER_DAY, **kw) -> dict:
    r = build(compartment, **kw)
    d = DormancyModel()
    return {e.name: (d.margin(r, e, growth) if "persister" in e.name
                     else r.effective_kill_against(e) - growth) for e in ESCAPES}


def worst_margin(compartment: str, growth: float = GROWTH_PER_DAY, **kw) -> float:
    return min(margins(compartment, growth, **kw).values())


def closes(growth: float = GROWTH_PER_DAY, **kw) -> bool:
    return all(worst_margin(c, growth, **kw) > 0 for c in (PARENCHYMA, LEPTOMENINGEAL))


def toxicity_profiles(compartment: str = PARENCHYMA) -> list:
    """No procedure appears here. That absence is a result, not an omission.

    The lookup is STRICT ON PURPOSE. An agent whose name does not match a profile key would
    otherwise be silently free of toxicity, which is the failure mode `toxicity` exists to prevent --
    and this raised a KeyError the first time it ran, on an agent named "paxalisib (oral)" against a
    profile keyed "paxalisib". A `.get(name, NO_TOXICITY)` would have hidden it.
    """
    names = [a.name for a in build(compartment).agents]
    missing = [n for n in names if n not in tox.PROFILES]
    if missing:
        raise KeyError(f"no toxicity profile for {missing} -- an unpriced agent is not free")
    return [tox.PROFILES[n] for n in names]


def headroom(compartment: str = PARENCHYMA) -> float:
    return tox.headroom(toxicity_profiles(compartment))


# --- computed results ---------------------------------------------------------------------------------

#: microtubule duty -> (parenchyma worst, leptomeningeal worst) at reference potency and access
BY_DUTY = {0.4: (-0.0064, 0.0112), 0.6: (0.0176, 0.0352), 0.8: (0.0416, 0.0592),
           1.0: (0.0656, 0.0832)}
# No DUTY_THRESHOLD constant: the parenchymal margin at duty 0.4 is -0.0064, which already
# fails `min(margins) > 0`. A named threshold here would be a label on a comparison the margin sign
# makes, and a reader cannot tell such a label from a gate nothing enforces. Read BY_DUTY instead.

#: doubling time -> (parenchyma worst, leptomeningeal worst) at duty 0.8
BY_DOUBLING_TIME = {12.6: (0.0416, 0.0592), 10.0: (0.0273, 0.0449), 7.0: (-0.0024, 0.0152),
                    5.0: (-0.0420, -0.0244), 4.0: (-0.0766, -0.0590)}

WHY_THE_SCHEDULE_IS_COHERENT = {
    "the_previous_defect": "Access 0.733 required a MONTHLY PROCEDURE; duty 1.0 required CONTINUOUS "
        "PRESENCE. No schedule produces both, and `schedule_coherence` shows only that impossible "
        "row closed.",
    "the_fix": "BUY ACCESS WITH CHEMISTRY INSTEAD OF WITH SURGERY. An agent that crosses on its own "
        "carries its access at every dose, so there is only one schedule and nothing to reconcile.",
    "why_0_8_beats_a_3_7x_gain": "The gain is not the point. A 3.7x boost delivered by catheter once "
        "a month buys a duty of 1/28. An access of 0.8 delivered orally buys whatever duty the "
        "dosing interval supports. THE SCHEDULE IS THE POINT.",
    "what_disappears_with_the_procedure": "The seizure axis, the anaesthesia axis, the catheter risk, "
        "and the requirement that this dog's tumour have an artery a catheter can reach.",
}

THE_GLIOBLASTOMA_FAILURE = {
    "what_happened": "EORTC 26061 (PMID 21321091), phase II, recurrent glioblastoma. PFS6 6.7%, "
        "median PFS just over six weeks, NO OBJECTIVE RESPONSES. Authors: 'no evidence of relevant "
        "clinical antitumour activity ... could be detected'.",
    "it_is_the_trap_this_project_already_named": "`brain_native_regimen.WHAT_IS_STILL_ASSUMED` "
        "records BRAIN-PENETRANT IS NOT BRAIN-EFFECTIVE. This is that, in a randomised setting.",
    "what_the_trial_establishes": "A PHARMACODYNAMIC fact about GLIOBLASTOMA's sensitivity to "
        "microtubule disruption. It does NOT show poor delivery -- the same programme measured "
        "brain:plasma AUC at 0.8 directly.",
    "what_the_model_needs": "A PHARMACOKINETIC fact -- that the agent reaches brain tissue. That is "
        "measured, and it is the half that transfers.",
    "why_it_may_not_transfer": "Canine histiocytic sarcoma has MEASURED microtubule sensitivity at "
        "NANOMOLAR concentrations (PMID 25715778). Glioblastoma has never been shown to have it. A "
        "null result in an insensitive tumour is not evidence about a sensitive one.",
    "THE_HONEST_STATUS": "THAT IS AN ARGUMENT, NOT PROOF. If it is wrong -- if the brain environment "
        "defeats microtubule agents for reasons beyond target sensitivity -- THIS REGIMEN FAILS THE "
        "WAY EVERY OTHER ONE DID.",
}

WHAT_IT_COSTS_TO_BE_HONEST = {
    "reopens_at": "a SEVEN-day doubling. The retracted regimen claimed it held to seven days.",
    "worst_parenchymal_margin": "+0.0416, against the retracted +0.0556.",
    "the_lesson": "The coherent regimen is MORE FRAGILE than the incoherent one. That is what "
        "happens when a free parameter is taken away, and it is the correct direction for a "
        "correction to move a result.",
}

WHAT_THIS_CLOSES_FOR_FREE = {
    "MGMT (the eleventh escape)": "A microtubule agent is not an alkylator, so MGMT has no substrate "
        "to repair. The escape that broke the temozolomide regimen does not apply.",
    "the whole alkylator-class resistance": "134-670x on O6 agents and 42-411x on N7 agents "
        "(PMID 25715778) is irrelevant to a drug that does not damage DNA at all.",
    "efflux (ABCB1/ABCG2 up in HS cells)": "Sagopilone is not a P-gp substrate; RGN3067's efflux "
        "ratio is 0.61. The pumps the tumour overexpresses do not carry these molecules.",
    "the marrow ceiling": "The microtubule class's dose-limiting toxicity is PERIPHERAL NEUROPATHY, "
        "a different axis. Marrow drops to 0.70 and total headroom is +0.15.",
}

WHAT_IS_STILL_ASSUMED = (
    "THE POTENCY, 0.15/day, as everywhere else in this project. `hs_drug_sensitivity` gives IC50s, "
    "which are concentrations rather than kill rates -- they establish that the class is ACTIVE, not "
    "how fast it kills in vivo.",
    "THE DUTY of 0.8. Sagopilone has a longer half-life in brain than in other organs and was dosed "
    "roughly weekly in the models, but the fraction of the interval spent above threshold in a "
    "canine brain tumour is NOT MEASURED.",
    "THAT AN AGENT WITH THESE PROPERTIES IS OBTAINABLE FOR A DOG. Sagopilone's development was not "
    "carried forward after the glioma trials; RGN3067 and RGN6024 are preclinical and rodent-only. "
    "THIS IS A CLASS ARGUMENT, NOT A PRESCRIPTION.",
    "THE GROWTH RATE, still, and it now bites harder -- the answer flips between a ten-day and a "
    "seven-day doubling rather than between seven and five.",
)
