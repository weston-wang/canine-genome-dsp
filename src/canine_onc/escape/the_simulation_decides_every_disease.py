"""Every disease's route verdicts, derived from its own dynamics at its own growth bar.

Report 332 -- the capstone of reports 310-331.

This is the module the programme was missing. Before report 310, per-disease route verdicts were
ASSERTED in per-disease ledgers and the whole-program simulator was referenced by no disease
ledger at all. Reports 310-331 gave each of the 22 diseases a mechanistically specified arm table,
and report 316 fixed the simulator's growth bar, which had been a single hard-coded 0.090/day
applied to every disease while a 19-disease table of five distinct bars sat unused.

This module closes the loop: it maps every disease to its arm set, runs the dynamics at that
disease's own bar, and reports the verdicts as a table. No verdict here is typed by hand.

**What the table is not.** It is not a clinical prognosis and not a probability. A route reported
OPEN-BY-SIMULATION means a trait-carrying state stayed above one cell in at least one ensemble
draw; a route reported CLOSED-BY-SIMULATION means it did not, in this model, under these arm
specifications. Three standing caveats travel with it:

  * kill rates are MODELLED per-day requirements -- no canine study reports a per-day log-kill;
  * the trait lattice carries ONE antigen axis, so a multi-antigen arm is UNDERSTATED
    (report 315, recorded in LIMITATIONS.md);
  * three diseases (hemangiosarcoma, histiocytic sarcoma, lymphoma) have no entry in
    ``per_disease_bars_19`` and keep the global default rather than an invented bar.
"""

from __future__ import annotations

from canine_onc.escape.agasaca_program_arms import agasaca_arm_set
from canine_onc.escape.cns_tumour_program_arms import cns_tumour_arm_set
from canine_onc.escape.ctvt_program_arms import ctvt_arm_set
from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.gastric_intestinal_carcinoma_program_arms import (
    gastric_intestinal_carcinoma_arm_set,
)
from canine_onc.escape.hemangiosarcoma_program_arms import hemangiosarcoma_arm_set
from canine_onc.escape.hepatocellular_carcinoma_program_arms import (
    hepatocellular_carcinoma_arm_set,
)
from canine_onc.escape.histiocytic_sarcoma_program_arms import histiocytic_sarcoma_arm_set
from canine_onc.escape.insulinoma_program_arms import insulinoma_arm_set
from canine_onc.escape.leukemia_program_arms import leukemia_arm_set
from canine_onc.escape.mammary_program_arms import mammary_arm_set
from canine_onc.escape.mct_program_arms import mct_arm_set
from canine_onc.escape.melanoma_program_arms import melanoma_arm_set
from canine_onc.escape.multiple_myeloma_program_arms import multiple_myeloma_arm_set
from canine_onc.escape.nasal_carcinoma_program_arms import nasal_carcinoma_arm_set
from canine_onc.escape.oral_scc_program_arms import oral_scc_arm_set
from canine_onc.escape.osteosarcoma_program_arms import osteosarcoma_arm_set
from canine_onc.escape.pheochromocytoma_program_arms import pheochromocytoma_arm_set
from canine_onc.escape.program_simulation import ARM_TABLE, ProgramArmSet, missing_arm
from canine_onc.escape.pulmonary_carcinoma_program_arms import pulmonary_carcinoma_arm_set
from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
from canine_onc.escape.soft_tissue_sarcoma_program_arms import soft_tissue_sarcoma_arm_set
from canine_onc.escape.thyroid_program_arms import thyroid_arm_set
from canine_onc.escape.urothelial_program_arms import urothelial_arm_set

__all__ = [
    "PROGRAM_ARM_SETS",
    "both_tiers_table",
    "every_disease_simulated_table",
]


def _lymphoma_arm_set() -> ProgramArmSet:
    """Lymphoma's arms, which predate this arc and live in ``program_simulation``."""
    return ProgramArmSet("designed program + tandem CD19/CD20 effector", ARM_TABLE)


#: Every one of the 22 diseases, mapped to the arm set whose report specified it.
PROGRAM_ARM_SETS = {
    "agasaca": agasaca_arm_set,
    "cns_tumour": cns_tumour_arm_set,
    "ctvt": ctvt_arm_set,
    "gastric_intestinal_carcinoma": gastric_intestinal_carcinoma_arm_set,
    "hemangiosarcoma": hemangiosarcoma_arm_set,
    "hepatocellular_carcinoma": hepatocellular_carcinoma_arm_set,
    "histiocytic_sarcoma": histiocytic_sarcoma_arm_set,
    "insulinoma": insulinoma_arm_set,
    "leukemia": leukemia_arm_set,
    "lymphoma": _lymphoma_arm_set,
    "mammary": mammary_arm_set,
    "mct": mct_arm_set,
    "melanoma": melanoma_arm_set,
    "multiple_myeloma": multiple_myeloma_arm_set,
    "nasal_carcinoma": nasal_carcinoma_arm_set,
    "oral_scc": oral_scc_arm_set,
    "osteosarcoma": osteosarcoma_arm_set,
    "pheochromocytoma": pheochromocytoma_arm_set,
    "pulmonary_carcinoma": pulmonary_carcinoma_arm_set,
    "soft_tissue_sarcoma": soft_tissue_sarcoma_arm_set,
    "thyroid_carcinoma": thyroid_arm_set,
    "urothelial": urothelial_arm_set,
}


def every_disease_simulated_table(*, draws: int = 128, seed: int = 1) -> dict:
    """Run every disease's dynamics at its own bar and return the derived verdicts.

    No verdict in the result is typed by hand: each is read out of that disease's own simulation.
    """
    rows: dict[str, dict] = {}
    for disease in sorted(PROGRAM_ARM_SETS):
        arm_set = PROGRAM_ARM_SETS[disease]()
        status = derived_route_status(arm_set, draws=draws, seed=seed, disease=disease)
        open_tags = sorted(
            (t for t, s in status.items() if s.traversed_in_simulation),
            key=lambda t: (len(t), t),
        )
        closed_tags = sorted(
            (t for t, s in status.items() if not s.traversed_in_simulation),
            key=lambda t: (len(t), t),
        )
        rows[disease] = {
            "disease": disease,
            "growth_bar_per_day": growth_bar_for(disease),
            "bar_is_the_global_default": growth_bar_for(disease) == growth_bar_for(None),
            "n_arms": len(arm_set.arms),
            "n_ceiling_arms": len(arm_set.ceiling_arms),
            "untouched_states": missing_arm(arm_set.arms)["n_untouched"],
            "open_routes": tuple(open_tags),
            "closed_routes": tuple(closed_tags),
            "every_route_closed": not open_tags,
        }
    closed = tuple(d for d, r in rows.items() if r["every_route_closed"])
    return {
        "n_diseases": len(rows),
        "rows": rows,
        "diseases_with_every_route_closed": closed,
        "n_fully_closed": len(closed),
        "n_with_an_open_route": len(rows) - len(closed),
        "the_result_is_not_uniform": len({r["open_routes"] for r in rows.values()}) > 1,
        "what_this_is_not": (
            "Not a prognosis and not a probability. OPEN_BY_SIMULATION means a trait-carrying "
            "state stayed above one cell in at least one ensemble draw under these MODELLED "
            "per-day kill rates; no canine study reports a per-day log-kill. The lattice carries "
            "ONE antigen axis, so a multi-antigen arm is understated (report 315)."
        ),
    }


def both_tiers_table(*, draws: int = 96, seed: int = 1) -> dict:
    """Licensed-only and forward-included verdicts side by side, never merged.

    Report 333. Reports 310-332 built each disease's arm table from LICENSED agents only and
    reported 119 open routes across 16 diseases as a finding. It was substantially an artefact:
    the earlier apparatus closed those routes with six FORWARD candidate agents, each modelled by
    a real ODE in ``the_buildable_forward_simulator`` and each carrying an ``independence_tag``
    naming the resistance class it defeats. Those arms were omitted from the new tables.

    Restoring them closes all 22 diseases -- but that result is close to tautological, because the
    candidate set was CONSTRUCTED to cover every axis in the enumerated taxonomy: the union of the
    six leaves zero untouched states. And the evidence behind them is uneven. Of the six, one has
    a peer-reviewed canine clinical trial (autophagy blockade, PMID 24991836, 30 dogs, ORR 93.3%),
    one has a preprint in cell lines only (ferroptosis, PMID 38746359), and FOUR carry no canine
    citation at all.

    So the two tiers bound the answer rather than settling it, and they are reported as a pair.
    """
    licensed = every_disease_simulated_table(draws=draws, seed=seed)
    rows: dict[str, dict] = {}
    for disease in sorted(PROGRAM_ARM_SETS):
        extended = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
        status = derived_route_status(extended, draws=draws, seed=seed, disease=disease)
        open_tags = tuple(
            sorted(
                (t for t, s in status.items() if s.traversed_in_simulation),
                key=lambda t: (len(t), t),
            )
        )
        rows[disease] = {
            "disease": disease,
            "open_licensed_only": licensed["rows"][disease]["open_routes"],
            "open_with_forward": open_tags,
            "closed_only_by_a_forward_arm": tuple(
                t for t in licensed["rows"][disease]["open_routes"] if t not in open_tags
            ),
        }
    n_lic = sum(len(r["open_licensed_only"]) for r in rows.values())
    n_fwd = sum(len(r["open_with_forward"]) for r in rows.values())
    return {
        "rows": rows,
        "n_open_licensed_only": n_lic,
        "n_open_with_forward": n_fwd,
        "n_routes_that_need_a_forward_arm": n_lic - n_fwd,
        "the_tiers_must_not_be_merged": True,
        "why": (
            "A closure reached with licensed agents is a different claim from one that needs an "
            "unbuilt agent. Of the six forward arms, ONE has a peer-reviewed canine trial "
            "(PMID 24991836), ONE has a preprint in cell lines (PMID 38746359), and FOUR carry no "
            "canine citation. The forward tier is also complete BY CONSTRUCTION: the candidate "
            "set was built with one agent per enumerated escape axis, so their union leaves no "
            "axis uncovered and 'every route closed' follows from the construction."
        ),
    }
