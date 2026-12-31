"""The dog's own immune competence, as a property of the patient rather than an escape route.

Three of this line's killing mechanisms depend on the dog's own effectors -- complement lysis,
natural killer and natural-T activation, and phagocytosis through the canine SIRP-alpha axis -- and
several agents recruit the dog's T cells directly. A term that reaches that many places is a
property of the PATIENT: it is drawn once per dog and shared across every layer that credits an
immune mechanism, not charged once per mechanism as though each were independent.

THE SPLIT IS BY WHICH EFFECTOR AN AGENT RECRUITS, NOT BY HOW MODERN THE AGENT IS. Anything needing
the dog's own T cells takes the full penalty. Something working through tissue scavenger cells takes
half, because the canine evidence is about T-lymphocyte proliferation and naive-cell frequency and
says nothing about macrophages.

AND ONE EXEMPTION THIS LINE HAS THAT THE OTHERS DO NOT, which follows from its own B.9 rule that a
measured outcome bounds the escapes operating when it was measured: an agent credited with a
MEASURED CLINICAL OUTCOME in a real cohort has already paid whatever immune competence those dogs
had. Charging it a patient-model penalty on top is double-counting the same biology.
"""

from __future__ import annotations

from dataclasses import dataclass

from .blood_ledger import LEDGER

KEY = "immune_competence_fraction"


@dataclass(frozen=True)
class Charge:
    agent: str
    share_of_the_penalty: float   # 1.0 full, 0.5 half, 0.0 exempt
    effector: str
    why: str


CHARGES = (
    Charge("checkpoint_pdl1", 1.0, "the dog's own T cells",
           "It kills nothing itself: it releases the dog's own T cells, so it is worth exactly what "
           "those cells can still do. This is the agent a sibling line first gave HALF the penalty "
           "because aged dogs have MORE terminal effector CD8+ cells -- reading an increase as "
           "capacity, when a terminal effector cell is by definition poorly proliferative."),
    Charge("car_t_b_lineage", 1.0, "the dog's own T cells, engineered",
           "An autologous construct is built from the dog's own T cells, so a starting population "
           "with fewer naive-like cells and less proliferative capacity makes a weaker product. The "
           "first canine CAR-T failed on PERSISTENCE, which is the same axis."),
    Charge("car_t_t_lineage", 1.0, "the dog's own T cells, engineered", "As above."),
    Charge("nk_cells", 1.0, "the dog's own natural killer cells, expanded",
           "Charged in full although the canine evidence is about T lymphocytes and says nothing "
           "about natural killer ageing. The available argument in the other direction -- that ex "
           "vivo expansion partially restores what an aged donor lacks -- is real but unmeasured in "
           "any species, and an unmeasured rescue is not a discount."),
    Charge("anti_cd20_antibody", 1.0, "the dog's own effector cells, via the antibody's tail",
           "A naked antibody kills by recruiting the dog's own cells and complement; without an "
           "effector arm it is an opsonin and nothing more."),
    Charge("cd47_blockade", LEDGER.value("share_of_the_penalty_for_a_scavenger_cell_agent"),
           "tissue scavenger cells",
           "HALF, and the reason is the effector and not the agent's novelty: it works by removing "
           "a macrophage's brake, and the canine evidence here is T-lymphocyte proliferation and "
           "naive-cell frequency, which says nothing about macrophages. The same split exempted a "
           "sibling line's tissue-scavenger activator."),
    Charge("allogeneic_graft", 0.0, "a donor's immune compartment, not the recipient's",
           "EXEMPT, and not because it needs no immune system -- it needs one more than anything "
           "else here. It is exempt because it is credited with a MEASURED CLINICAL OUTCOME, eight "
           "of the ten dogs who had not relapsed alive past four years, and those ten dogs had "
           "whatever immune competence they had. The penalty is already inside the figure. "
           "Charging it again would be the double-count this line's own rule forbids: a measured "
           "outcome bounds the escapes that were operating when it was measured. Note also that it "
           "replaces the recipient's compartment with a DLA-identical littermate's, which is "
           "age-matched rather than young, so the exemption is about double-counting and never "
           "about the donor being better."),
)


def penalty(get=None) -> float:
    """One draw of the shared term."""
    return (get or LEDGER.for_a_verdict)(KEY)


def kept_by(agent: str, get=None) -> float:
    """The fraction of an agent's credited kill that survives the patient's own competence."""
    competence = penalty(get)
    charge = next((c for c in CHARGES if c.agent == agent), None)
    if charge is None:
        return 1.0
    return 1.0 - charge.share_of_the_penalty * (1.0 - competence)


def full_competence_reproduces_the_previous_answer(get=None) -> bool:
    """The guard that stops the sweep flattering anything: at full competence every agent keeps all
    of its kill, so the line's answer before this term existed is recovered exactly."""
    return all(kept_by(c.agent, lambda _k: 1.0) == 1.0 for c in CHARGES)


def the_increase_that_is_not_capacity() -> dict:
    """Named so it cannot be re-read as a gain by a later pass."""
    return {
        "what rises with age in the canine data": "the frequency of terminal effector-like CD8+ "
                                                  "cells, and cytokine production",
        "why neither is capacity": "a terminal effector cell is by definition poorly "
                                   "proliferative, and the same paper reports DECREASED "
                                   "proliferation in both CD4+ and CD8+ subsets, so the rise is "
                                   "the exhausted phenotype rather than a larger army. Increased "
                                   "cytokine production is inflammaging, not function.",
        "the error it caused elsewhere": "a sibling line gave checkpoint antibodies half the "
                                        "penalty on the strength of that rise, and corrected it.",
        "source": LEDGER.entry(KEY).source,
    }


def the_cost_of_the_patients_own_immunity(compartment=None, stratum=None) -> dict:
    """What this term actually changes, measured AGAINST A FIXED ROUTE.

    A caveat that changes no number is decoration, and this line has caught one of its own that
    way, so the term has to be measured. But the first measurement of it was WRONG IN A WAY WORTH
    KEEPING: scored the obvious way, halving the dog's immune competence IMPROVED the near-future
    programme's margin from -4.80 to -1.48 a day. A penalty cannot improve a margin, and the
    cause was not in this term. The escape set is chosen AGAINST the programme by a cheapest-first
    search, so weakening the agents re-selects the adversary -- the search no longer needed the
    mechanism that cripples the antibody (which then kept 0.50 of its kill instead of 0.10) and
    took one that cripples the anthracycline instead (0.2538 down to 0.0254, in a drug with no
    immune dependence whatever). Same number of escapes, different set, and the two nets were
    computed against two different dogs.

    So the effect of an input is measured with the route HELD FIXED at the base reading's route,
    and whether the route itself moves is reported as a separate result.
    """
    from .blood_schedule import arithmetic
    from .core.blood_regimen import Compartment, Stratum
    from . import blood_routes as R
    compartment = compartment or Compartment.SYSTEMIC
    stratum = stratum or Stratum.B_ALL
    entry = LEDGER.entry(KEY)
    unflattering = entry.lo          # read off the entry, never typed here
    out = {}
    for p in R.PROGRAMMES:
        try:
            object.__setattr__(entry, "lo", entry.hi)
            base = arithmetic(p, stratum, compartment)
            held = arithmetic(p, stratum, compartment, route_override=base.route)
        finally:
            object.__setattr__(entry, "lo", unflattering)
        moved = arithmetic(p, stratum, compartment, route_override=base.route)
        reselected = arithmetic(p, stratum, compartment)
        out[p.name] = {
            "at full competence": held.net,
            "at the verdict reading, same dog": moved.net,
            "what this term costs": moved.net - held.net,
            "the worst route moves when the input moves": (
                frozenset(base.route) != frozenset(reselected.route)),
            "what the re-selected route would have said, and why it is not the answer": (
                reselected.net),
        }
    return out
