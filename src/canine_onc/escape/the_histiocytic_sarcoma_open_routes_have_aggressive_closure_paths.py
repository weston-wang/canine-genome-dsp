"""Histiocytic sarcoma forward paths under an AGGRESSIVE designed program -- ported from the HS branch.

The registry's histiocytic-sarcoma decider grades obtainable standard care for the DISSEMINATED form; all
ten routes are OPEN. That conservative baseline is not the forward question. This module asks whether each
open route has a real, bar-meeting path under a buildable multi-arm program.

**Provenance and credit.** The designed program, its measured penetrations and its closed margins are
ported from the histiocytic-sarcoma work on ``origin/claude/canine-hs-analysis-graft`` (``docs/HS_STATUS.md``,
``src/canine_dsp/core/durable_regimen.py``, ``src/canine_dsp/deterministic_closure.py``). That work analysed
PRIMARY INTRACRANIAL HS and closed 10/10 routes deterministically in both compartments (worst margin
+0.0416/day in invaded parenchyma, +0.0592/day in CSF) with a five-agent ALL-ORAL program and NO device:
liposomal clodronate (histiocyte-lineage depletion), hydroxychloroquine (autophagy/persister),
anti-PD-1 (immune), paxalisib (PI3K/mTOR, confirmed P-gp/BCRP non-substrate, Kp,uu 0.31 measured), and a
brain-penetrant microtubule agent (brain:plasma 0.80 measured). Nothing is invented here.

**Transfer to the disseminated form.** The arms are systemic and the biology is the same macrophage lineage;
disseminated sites are MORE accessible than the CNS sanctuary that work had to clear, so closing the hard
compartment transfers directionally to the systemic disease. Carried as Grade.TRANSFERRED with that
direction written out.

**The binding residual, carried verbatim from the source.** Access is solved by drug selection (measured
penetration clears the parenchyma bar 0.196 and CSF bar 0.0145; intrathecal bolus clears CSF ~14x vs 2.89x
needed, obtainable today). The binding constraint is the per-day KILL RATE -- a reference constant (0.15/day)
standing behind a measured IC50 (a concentration, not a rate) -- and the access exemplar carries a real
warning: sagopilone failed in human glioblastoma (EORTC 26061). **Brain-penetrant is not brain-effective.**
So every route has a REAL path, but "delivered" hinges on an unmeasured kill rate; that is the honest
falsifier, foregrounded rather than buried. The registry verdict (OPEN) is untouched; this layer annotates
it. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.path_to_closure import ClosurePath, PathMilestone, TranslationalLedger

__all__ = [
    "build_histiocytic_sarcoma_translational_ledger",
    "histiocytic_sarcoma_forward_paths",
    "the_histiocytic_sarcoma_paths_claim",
    "what_the_histiocytic_sarcoma_map_does_not_establish",
]


def build_histiocytic_sarcoma_translational_ledger() -> TranslationalLedger:
    """Build the aggressive forward ledger for disseminated histiocytic sarcoma."""
    from canine_onc.escape.registry import ESCAPE_REGISTRY

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        base = ESCAPE_REGISTRY["histiocytic_sarcoma"][0]()

    bar = 0.196  # harder (invaded parenchyma) compartment bar from the worked setting
    worst_margin = 0.0416  # worst closed margin in that compartment; positive => bar met in model
    margin = Claim(
        name="hs_all_oral_program_closes_in_model_transferred_to_disseminated",
        statement=(
            "the five-agent all-oral program closes 10/10 routes in the worked intracranial setting "
            "(worst margin +0.0416/day parenchyma, +0.0592/day CSF); transferred to the disseminated form"
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="port:canine-hs-analysis-graft/deterministic_closure",
            note=(
                "binding residual carried from the source: the per-day kill rate is a reference constant "
                "(0.15/day) behind a measured IC50 (a concentration, not a rate), and brain-penetrant is "
                "not brain-effective (sagopilone failed in human GBM); access is measured, kill is modelled"
            ),
            scope="population",
            transfer_direction=(
                "primary intracranial HS closure de-rated to disseminated HS: same macrophage-lineage "
                "biology and the same systemic agents; disseminated sites are more accessible than the CNS "
                "sanctuary the worked setting had to clear"
            ),
        ),
        tags=("report-281", "histiocytic_sarcoma", "ported", "aggressive"),
    )

    # Each route, the arm that carries it, and a grounded milestone (real precedent + falsifier).
    routes = {
        "L1": ("paxalisib (measured P-gp/BCRP non-substrate)",
               "use agents measured to evade ABCB1/ABCG2 efflux",
               "paxalisib confirmed P-gp/BCRP non-substrate, Kp,uu 0.31 (measured)",
               "if the chosen agents are efflux substrates at the disseminated sites, exposure falls"),
        "L2": ("liposomal clodronate + anti-PD-1 (driver-independent kill)",
               "supply kill that does not route through the MAPK/PI3K/PTPN11 driver",
               "liposomal clodronate depletes the histiocyte lineage regardless of driver state",
               "if every arm secretly depends on the driver, driver escape reopens the route"),
        "L3": ("mechanism-agnostic multi-arm kill",
               "close the route by orthogonality to any single reactivated pathway",
               "five mechanistically orthogonal arms act in parallel",
               "if the arms share a hidden common node, parallel bypass reopens"),
        "L4": ("brain-penetrant microtubule agent + immune lysis (apoptosis-independent)",
               "supply kill that does not require intact apoptotic machinery",
               "a microtubule agent kills by mitotic catastrophe; anti-PD-1 kill is immune",
               "if the apoptosis-resistant state also resists mitotic-catastrophe and immune kill, reopens"),
        "L5": ("hydroxychloroquine (autophagy/persister)",
               "deny the drug-tolerant persister its autophagy dependency",
               "hydroxychloroquine is an autophagy inhibitor in clinical use",
               "if the persister is autophagy-independent at tolerable HCQ exposure, it survives"),
        "L6": ("paxalisib + microtubule agent (measured penetration) + intrathecal backup",
               "reach the CNS/disseminated sanctuary at a kill-supporting concentration",
               ("measured penetration clears the parenchyma (0.196) and CSF (0.0145) bars; intrathecal "
                "bolus clears CSF ~14x vs 2.89x needed, obtainable today"),
               ("brain-penetrant is not brain-effective -- if the per-site kill rate is below the "
                "reference constant (sagopilone's GBM failure), the sanctuary reopens")),
        "L7": ("five orthogonal arms (heterogeneity)",
               "cover resistant subclones with non-cross-resistant arms",
               "five arms with distinct mechanisms cover independent resistance axes",
               "if a subclone resists a majority of arms at once, the tail survives"),
        "L8": ("liposomal clodronate (lineage microenvironment)",
               "deplete the macrophage/histiocyte lineage that forms the microenvironment",
               "liposomal clodronate depletes macrophage-lineage cells systemically",
               "if the protective niche is non-macrophage, clodronate does not remove it"),
        "L9": ("anti-PD-1 (immune effector)",
               "engage a tumour-directed immune effector",
               "caninized anti-PD-1 antibodies are in canine clinical use",
               "if the tumour is immunologically cold and checkpoint relief alone is insufficient, reopens"),
        "L10": ("hydroxychloroquine + agnostic arms (metabolic)",
                "target the autophagy/metabolic dependency, or kill agnostically to it",
                "hydroxychloroquine targets autophagy; the cytotoxic arms are metabolism-agnostic",
                "if an untargeted metabolic state rescues from all arms, the route reopens"),
    }
    paths = []
    for tag, (agent, requirement, precedent, falsifier) in routes.items():
        paths.append(ClosurePath(
            route_tag=tag, named_agent=agent, agent_exists_today=False,
            modelled_margin_per_day=worst_margin, bar_per_day=bar, margin_evidence=margin,
            milestones=(PathMilestone(f"{tag}-arm", requirement, precedent, falsifier),),
        ))
    return TranslationalLedger("histiocytic_sarcoma", base, tuple(paths))


def histiocytic_sarcoma_forward_paths() -> dict[str, object]:
    """Forward-path report for disseminated HS under the aggressive designed program."""
    report = build_histiocytic_sarcoma_translational_ledger().forward_report()
    report["binding_uncertainty_is_the_unmeasured_per_day_kill_rate"] = True
    report["brain_penetrant_is_not_brain_effective"] = True  # sagopilone GBM failure, carried from source
    return report


def the_histiocytic_sarcoma_paths_claim() -> Claim:
    """The claim: every HS open route has a real path, gated on an unmeasured per-day kill rate."""
    r = histiocytic_sarcoma_forward_paths()
    return Claim(
        name="the_histiocytic_sarcoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under an aggressive all-oral designed program ported from the HS branch, all "
            f"{len(r['real_path'])} open routes of disseminated histiocytic sarcoma have a REAL (buildable) "
            f"bar-meeting path -- so the disease is durable IF every real path is delivered "
            f"(durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}) -- but "
            f"'delivered' hinges on an unmeasured per-day kill rate (a reference constant behind a measured "
            f"IC50) and brain-penetrant is not brain-effective, so this is a real plan, not a demonstrated "
            f"cure. The registry verdict stays OPEN; this layer closes no route and moves none."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_histiocytic_sarcoma_open_routes_have_aggressive_closure_paths::"
                "histiocytic_sarcoma_forward_paths"
            ),
            note=(
                "ported from origin/claude/canine-hs-analysis-graft (intracranial HS deterministic closure, "
                "10/10 both compartments) and transferred to the disseminated form; the per-day kill rate is "
                "a reference constant, not measured; no margin fabricated and no route closed here"
            ),
            scope="population",
        ),
        tags=("report-281", "forward-path", "aggressive", "histiocytic_sarcoma"),
    )


def what_the_histiocytic_sarcoma_map_does_not_establish() -> tuple[str, ...]:
    """Limits of the HS forward map, stated before anything is read out of it."""
    return (
        ("That histiocytic sarcoma is closed or cured. Every route has a REAL path, which is a credible "
        "plan, not a walked one; the registry verdict stays OPEN."),
        ("That the kill rate is established. The binding residual is the per-day kill rate -- a reference "
        "constant standing behind a measured IC50 (a concentration, not a rate). Access is solved; kill is "
        "modelled."),
        ("That brain-penetrant means brain-effective. Sagopilone cleared the blood-brain barrier and still "
        "failed in human GBM; the sanctuary's kill milestone carries that as its falsifier."),
        ("That the disseminated form equals the intracranial one. The closure is transferred with a written "
        "direction (same lineage, systemic agents, more-accessible sites), not assumed identical."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
