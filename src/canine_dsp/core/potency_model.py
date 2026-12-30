"""Model the one number that dominates the invading edge: potency in canine histiocytic cells.

WHY THIS EXISTS

`edge_monte_carlo` found that 42% of the variance of the edge margin is the IC50 of RGN3067 in the
target cells, and drew it flat between the best and worst HUMAN glioblastoma lines. The user,
2026-12-30: "can the potency be modeled? if it clears then good, if it doesnt, look for a real
forward path". This module replaces the flat range with a prediction built from evidence, then
runs the same sweep on it and on one real alternative of the same mechanism.

THE MODEL (log10 space)

    log IC50(canine HS) = log IC50(human glioblastoma line) + w x S + L

  line  one of the source's reported lines, drawn WITH its own assay length, plus assay noise
  S     species shift at the colchicine site, measured with a same-site drug in both species
  w     how much of S is real rather than a between-laboratory artefact (0 to 1)
  L     lineage shift, glioma cell to histiocytic cell; centred on zero, no data to centre it

WHY EACH TERM

Target. Dog and human beta-tubulin are 98.4% identical (437/444, `sequence_conservation`), so the
binding constant should transfer and the mechanistic expectation for S is zero. The positions of
the 7 differences could not be re-checked here (UniProt is not reachable from this container).

Species, measured. Mebendazole binds the same colchicine site. Canine glioma lines: 30, 80, 30 nM
at 72 h (PMID 28078780). Human glioblastoma lines: 100 to 300 nM (PMID 21764822). Canine cells are
2 to 6 times MORE sensitive on that comparison, but it is two laboratories and two assays, so only
a drawn fraction w of it is applied.

Lineage. The four canine HS lines die at 1.9 to 2.9 nM vincristine and 1.9 to 3.1 nM vinblastine
(48 h), level with the vinca-sensitive canine lymphoma line, with no working efflux pump
(PMID 25715778). The same lines need 28 to 68 nM paclitaxel, which is not sensitive. The vincas
destabilise microtubules as RGN3067 does and paclitaxel stabilises them, so the direction favours
sensitivity, but no number converts a vinca IC50 into a colchicine-site IC50. L is therefore
centred on zero with a factor-of-2.5 spread (judgement).
"""

from __future__ import annotations

import math
import random

from .. import pkpd as _pk
from . import edge_monte_carlo as emc
from . import microtubule_route as mr
from .catalogue import LEPTOMENINGEAL, PARENCHYMA

#: The source's reported lines (PMID 38398008): IC50 nM and the assay length it was read at.
RGN3067_HUMAN_LINES = ((117.0, 3.0), (560.0, 3.0), (148.0, 6.0), (616.0, 6.0))
ASSAY_NOISE_SD = 0.15          # log10; a repeat IC50 is good to about +/-40% (judgement)

MEBENDAZOLE_CANINE_GLIOMA_NM = (30.0, 80.0, 30.0)     # PMID 28078780, 72 h MTT
MEBENDAZOLE_HUMAN_GBM_NM = (100.0, 300.0)             # PMID 21764822, reported range
LINEAGE_SD = 0.40              # log10, factor 2.5 (judgement; no glioma-vs-histiocyte pair exists)


def _gmean(xs) -> float:
    return math.exp(sum(math.log(x) for x in xs) / len(xs))


def species_shift_log10() -> float:
    """Canine vs human sensitivity to a colchicine-site drug, from the mebendazole pair."""
    return math.log10(_gmean(MEBENDAZOLE_CANINE_GLIOMA_NM) / _gmean(MEBENDAZOLE_HUMAN_GBM_NM))


def draw_rgn3067_ic50(rng: random.Random) -> tuple[float, float]:
    ic50, days = rng.choice(RGN3067_HUMAN_LINES)
    w = rng.uniform(0.0, 1.0)
    log = (math.log10(ic50) + rng.gauss(0.0, ASSAY_NOISE_SD)
           + w * species_shift_log10() + rng.gauss(0.0, LINEAGE_SD))
    return 10 ** log, days


def _quantiles(xs: list, qs=(0.05, 0.5, 0.95)) -> tuple:
    s = sorted(xs)
    return tuple(s[min(len(s) - 1, int(q * len(s)))] for q in qs)


def _sweep(kill_of, n: int, seed: int, pin_growth: bool) -> dict:
    """Shared loop: every non-potency unknown keeps its `edge_monte_carlo` prior."""
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    edge = csf = 0
    for _ in range(n):
        duty = pri["duty"].draw(rng)
        growth = _pk.GROWTH_PER_DAY if pin_growth else pri["growth_per_day"].draw(rng)
        other = pri["other_agents_scale"].draw(rng)
        k_edge, k_csf = kill_of(rng, pri)
        edge += min(emc._margins(PARENCHYMA, k_edge, duty, growth, other)) > 0
        csf += min(emc._margins(LEPTOMENINGEAL, k_csf, duty, growth, other)) > 0
    return {"invading_edge": round(edge / n, 3), "spinal_fluid": round(csf / n, 3)}


# ------------------------------------------------------------------ RGN3067 on modelled potency

def rgn3067_predicted(n: int = 20_000, seed: int = emc.SEED) -> dict:
    rng = random.Random(seed)
    ic50s = [draw_rgn3067_ic50(rng)[0] for _ in range(n)]
    lo, med, hi = _quantiles(ic50s)
    d = _pk.PARAMS["rgn3067"]

    def kill_of(r, pri):
        ic50, days = draw_rgn3067_ic50(r)
        conc = (d.cmax_nM * d.average_over_peak * pri["fu_plasma"].draw(r) * pri["kp_uu"].draw(r))
        k = _pk.emax_kill_rate(ic50, conc, days)
        return k, k

    # The deterministic convention of the report: Kp,uu 1, duty 0.80, growth at the bar, both
    # ends of measured plasma binding, the slower (6-day) assay reading.
    def det(ic50: float, fu: float) -> float:
        k = _pk.emax_kill_rate(ic50, d.cmax_nM * d.average_over_peak * fu, 6.0)
        return round(min(emc._margins(PARENCHYMA, k, 0.80, _pk.GROWTH_PER_DAY, 1.0)), 3)

    fu_lo, fu_hi = _pk.RGN3067_FRACTION_UNBOUND_RANGE
    return {
        "species_shift_fold": round(10 ** species_shift_log10(), 2),
        "predicted_ic50_nM": {"p05": round(lo), "median": round(med), "p95": round(hi)},
        "p_ic50_above_worst_human_line": round(sum(x > 616 for x in ic50s) / n, 3),
        "edge_margin_at_median_prediction": (det(med, fu_lo), det(med, fu_hi)),
        "edge_margin_at_95th_percentile_prediction": (det(hi, fu_lo), det(hi, fu_hi)),
        "p_every_route_closes": _sweep(kill_of, n, seed, pin_growth=False),
        "p_every_route_closes_at_the_bar": _sweep(kill_of, n, seed, pin_growth=True),
        "clears": det(hi, fu_lo) > 0,
    }


# ------------------------------------------------------------------ forward path: mebendazole

MEBENDAZOLE_MW = 295.3
#: Dog spinal-fluid AUC over 24 h after ONE oral dose, ng.h/mL, median and reported spread
#: (PMID 37701529). Spinal fluid is protein-poor, so this is read as unbound drug at the site.
MEBENDAZOLE_DOG_CSF_AUC24 = {100: (87.0, 22.0, 157.0), 200: (345.0, 92.0, 372.0)}

MEBENDAZOLE_FACTS = {
    "what": "Mebendazole, a licensed oral anthelmintic that binds the colchicine site of tubulin, "
            "the same site as RGN3067.",
    "measured_in_dogs": "Potency in three canine glioma lines (30, 80, 30 nM, PMID 28078780) and "
                        "spinal-fluid levels in healthy dogs after oral dosing (PMID 37701529).",
    "in_people": "Phase 1 with temozolomide in high-grade glioma, up to 200 mg/kg/day long term; "
                 "4 of 15 at that dose had reversible grade 3 liver-enzyme rises (PMID 33506200). "
                 "Mouse brain-to-plasma 0.82 for polymorph C (PMID 25862759).",
    "not_measured": "Potency in canine histiocytic cells; multi-dose levels in dogs; levels in "
                    "dog brain tissue (spinal fluid stands in for it).",
    "cautions": "Polymorph C is the form that reaches brain; polymorph A does not. Mouse efficacy "
                "improved with an efflux blocker, so it is pumped to some degree. Liver injury is "
                "the dose-limiting effect in people and has been reported in dogs. 200 mg/kg/day "
                "is a large tablet burden.",
    "tier": "Obtainable today (licensed human drug, compounding); no dog has been treated for a "
            "tumour with it in a published series.",
}


def mebendazole(dose_mg_kg: int = 200, n: int = 20_000, seed: int = emc.SEED) -> dict:
    med, lo, hi = MEBENDAZOLE_DOG_CSF_AUC24[dose_mg_kg]
    to_nM = lambda auc: auc / 24.0 / MEBENDAZOLE_MW * 1000.0  # noqa: E731

    def kill_of(r, pri):
        conc = to_nM(math.exp(r.uniform(math.log(lo), math.log(hi))))
        ic50 = 10 ** (math.log10(r.choice(MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + r.gauss(0.0, ASSAY_NOISE_SD) + r.gauss(0.0, LINEAGE_SD))
        k_csf = _pk.emax_kill_rate(ic50, conc, 3.0)
        # Brain tissue: spinal fluid is a surrogate, so the same Kp,uu prior is applied on top.
        k_edge = _pk.emax_kill_rate(ic50, conc * pri["kp_uu"].draw(r), 3.0)
        return k_edge, k_csf

    ic50_c = _gmean(MEBENDAZOLE_CANINE_GLIOMA_NM)
    k_c = _pk.emax_kill_rate(ic50_c, to_nM(med), 3.0)
    return {
        "dose_mg_kg_day": dose_mg_kg,
        "csf_average_nM": {"median": round(to_nM(med), 1), "low": round(to_nM(lo), 1),
                           "high": round(to_nM(hi), 1)},
        "canine_glioma_ic50_nM_geomean": round(ic50_c, 1),
        "central_kill_per_day": round(k_c, 3),
        "central_worst_margin_edge": round(
            min(emc._margins(PARENCHYMA, k_c, 0.80, _pk.GROWTH_PER_DAY, 1.0)), 3),
        "p_every_route_closes": _sweep(kill_of, n, seed, pin_growth=False),
        "p_every_route_closes_at_the_bar": _sweep(kill_of, n, seed, pin_growth=True),
    }


def both(dose_mg_kg: int = 200, n: int = 20_000, seed: int = emc.SEED) -> dict:
    """RGN3067 and mebendazole together. They compete for ONE site, so their kills do not add;
    their occupancies do (Loewe additivity): effect = ln(1 + C1/IC50_1 + C2/IC50_2) / days.
    The lineage shift is the SAME draw for both, because it is the same cell."""
    _, lo, hi = MEBENDAZOLE_DOG_CSF_AUC24[dose_mg_kg]
    d = _pk.PARAMS["rgn3067"]

    def kill_of(r, pri):
        lineage = r.gauss(0.0, LINEAGE_SD)
        kp = pri["kp_uu"].draw(r)
        r_ic50, days = r.choice(RGN3067_HUMAN_LINES)
        r_ic50 = 10 ** (math.log10(r_ic50) + r.gauss(0.0, ASSAY_NOISE_SD)
                        + r.uniform(0.0, 1.0) * species_shift_log10() + lineage)
        r_conc = d.cmax_nM * d.average_over_peak * pri["fu_plasma"].draw(r) * kp
        m_ic50 = 10 ** (math.log10(r.choice(MEBENDAZOLE_CANINE_GLIOMA_NM))
                        + r.gauss(0.0, ASSAY_NOISE_SD) + lineage)
        m_csf = math.exp(r.uniform(math.log(lo), math.log(hi))) / 24.0 / MEBENDAZOLE_MW * 1000.0
        occ_edge = r_conc / r_ic50 + m_csf * kp / m_ic50
        occ_csf = r_conc / r_ic50 + m_csf / m_ic50
        return math.log(1.0 + occ_edge) / days, math.log(1.0 + occ_csf) / days

    return {"dose_mg_kg_day": dose_mg_kg,
            "p_every_route_closes": _sweep(kill_of, n, seed, pin_growth=False),
            "p_every_route_closes_at_the_bar": _sweep(kill_of, n, seed, pin_growth=True),
            "caution": "Two microtubule poisons together have not been toxicity-checked here; "
                       "marrow and nerve effects overlap."}


def report() -> dict:
    return {"rgn3067": rgn3067_predicted(), "mebendazole_200": mebendazole(200),
            "mebendazole_100": mebendazole(100), "both_200": both(200),
            "mebendazole_facts": MEBENDAZOLE_FACTS}
