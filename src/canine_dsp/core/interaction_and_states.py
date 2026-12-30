"""Two methodological challenges answered: additivity between agents, and latent states.

Wes asked whether the model should carry drug and disease interactions across all axes, in the
style of a Lotka-Volterra system, and whether latent and hidden disease states should be a Markov
or hidden semi-Markov object rather than separate scaling factors. Both are fair questions about
the shape of the model. The answers differ, and one of them is that the richer model is NOT
supported by the data.

1. ADDITIVITY. The margin model adds kill rates and treats agents as independent. A full
   Lotka-Volterra formulation would carry competition between clones and cross-effects between
   agents instead. The objection to building one here is not effort, it is PARAMETERS: an n-agent,
   m-clone system needs on the order of (n+m)^2 interaction coefficients, and not one of them has
   been measured for this tumour. Inventing them would be the exact failure this project has spent
   the day removing, which is a judgement constant standing where a measurement should be. What IS
   supportable is a ONE-parameter test of the assumption itself: sweep a Bliss-style interaction
   term from strongly sub-additive to supra-additive and report how much of the conclusion survives
   sub-additivity. That asks the real question without inventing a matrix.

2. LATENT STATES. Dormancy, the invading edge behind an intact barrier and undetected spread are
   handled now as separate compartments with their own margins. A Markov formulation would carry
   transitions between them in one object. Here the richer model is not needed for a stronger
   reason than missing data: it provably cannot change the verdict. See `redistribution_theorem`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from . import buildable as bl
from . import catalogue as cat
from .catalogue import LEPTOMENINGEAL, PARENCHYMA


def combined_kill(a: float, b: float, interaction: float) -> float:
    """Two agents' joint kill under a one-parameter interaction model.

    `interaction` is 1.0 for additive, below 1.0 for sub-additive (each agent partly wastes the
    other's effect), above 1.0 for synergy. The form keeps each agent's solo kill exact at the
    limits and scales only the cross term, so the parameter means one thing.
    """
    return a + b - (1.0 - interaction) * min(a, b)


def additivity_sweep(site=PARENCHYMA) -> list[dict]:
    """How much of the margin survives if the agents are NOT additive."""
    from . import optimise as op
    from . import route_verdict as rv

    x = {"mebendazole_dose": 0.5, "marizomib_dose": 1.0, "adjuncts": 1.0,
         "delivery_gain": rv._mid((4.0, 5.9)), "sessions": 6.0}
    kp = rv._mid((0.31, 1.0))
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from . import reachability as rb
    marizomib = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        rv._mid(pulsed.PEAK_OCCUPANCY), rv._mid(pulsed.RECOVERY_HALF_LIFE_DAYS),
        rv._mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50), rv._mid(pulsed.CYTOTOXIC_ASSAY_DAYS)) * kp
    ic50 = rb._gmean(pm.MEBENDAZOLE_CANINE_GLIOMA_NM)
    _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
    gain = x["delivery_gain"] * rv._mid(bl.__dict__.get("_dummy", (1.0, 1.0))[0:2]) \
        if False else x["delivery_gain"]
    if site is PARENCHYMA:
        from . import delivery_budget as db
        gain *= rv._mid(db.ROUTES_BY_NAME[op.ROUTE].parenchymal_fraction)
    conc = math.sqrt(lo * hi) / 24.0 / pm.MEBENDAZOLE_MW * 1000 * gain
    meb = math.log(1 + conc * kp / ic50) / 3.0
    out = []
    for inter in (0.0, 0.25, 0.5, 0.75, 1.0, 1.25):
        kill = combined_kill(marizomib, meb, inter)
        m = min(bl._margins(site, kill, 0.0, cat.GROWTH_PER_DAY, 1.0))
        out.append({"interaction": inter,
                    "meaning": ("the weaker agent contributes NOTHING" if inter == 0.0 else
                                "additive, as the model assumes" if inter == 1.0 else
                                "synergy" if inter > 1.0 else "sub-additive"),
                    "kill_per_day": round(kill, 4),
                    "worst_margin_per_day": round(m, 4),
                    "verdict": "CLOSED" if m > 0 else "OPEN"})
    return out


@dataclass(frozen=True)
class Theorem:
    statement: str
    proof: str
    consequence: str


def redistribution_theorem() -> Theorem:
    """Why a Markov layer over the sites cannot change the verdict when every site closes."""
    return Theorem(
        statement=(
            "Let the burden in compartment i be N_i, let each compartment have net decline rate "
            "m_i > 0, and let cells move between compartments at ANY rates q_ij >= 0. Then the "
            "total burden declines at least as fast as the worst compartment, whatever the "
            "transition structure is."),
        proof=(
            "dN_i/dt = -m_i N_i + sum_j (q_ji N_j - q_ij N_i). Summing over i, every transition "
            "term appears once with each sign and cancels, because movement conserves cells. So "
            "d(sum N_i)/dt = -sum_i m_i N_i <= -min_i(m_i) * sum_i N_i. The transition rates do "
            "not appear in the result."),
        consequence=(
            "A Markov or hidden semi-Markov layer over dormancy, the invading edge and undetected "
            "spread CANNOT change a verdict in which every compartment already closes. Seeding "
            "from one site to another moves cells into a compartment that is also killing them. "
            "The latent-state machinery would matter if any compartment were OPEN, because then "
            "flux out of it could rescue the whole or flux into a closed one could overwhelm it; "
            "with all compartments closed it is provably redundant. This is a stronger answer "
            "than 'the data do not support it': the richer model is not merely unsupported, it is "
            "known in advance to give the same answer."),
    )


def where_a_latent_state_model_WOULD_matter() -> list[str]:
    return [
        "If any site's margin were negative, because then transition rates decide whether the "
        "whole system declines and the per-site verdicts stop being sufficient.",
        "For TIMING rather than closure: how long to treat, and when surveillance should start, "
        "both depend on dwell times in the dormant state, which a hidden semi-Markov model carries "
        "and a margin does not.",
        "For the second primary, which is the one route no margin closes. That is a hazard over "
        "time from a persisting inherited lesion, and it is the one place in this line where the "
        "osteosarcoma side's existing HSMM machinery would genuinely apply.",
    ]


def why_not_lotka_volterra() -> dict:
    n_agents, n_clones = 5, 4
    return {
        "coefficients_a_full_model_needs": (n_agents + n_clones) ** 2,
        "coefficients_measured_for_this_tumour": 0,
        "what_is_handled_instead": [
            "The one antagonism that is known, cell-cycle arrest opposing a concurrent mitotic "
            "poison, is handled STRUCTURALLY by separating the kill and hold phases. That is the "
            "correct handling of an interaction whose coefficient cannot be measured: forbid the "
            "combination rather than guess how bad it is.",
            "Correlated organ loads are carried by a drawn interaction factor of 1.0 to 1.5 on "
            "any organ loaded by more than one agent, which is a one-parameter version of the "
            "same idea on the toxicity side.",
            "Competition between clones is handled by the worst-route convention: every margin "
            "reported is the worst route, which is the outcome a competing-clone model would "
            "converge to anyway, since the least sensitive clone is the one that takes over.",
        ],
        "verdict": "Building the full system would replace three defensible structural choices "
                   "with 81 invented coefficients. The one-parameter additivity sweep answers the "
                   "question the full model would answer, which is whether the conclusion depends "
                   "on agents being additive.",
    }
