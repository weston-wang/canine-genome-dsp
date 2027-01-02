"""Hemangiosarcoma forward paths under an AGGRESSIVE designed program -- ported from the HSA branch.

The registry's hemangiosarcoma decider grades obtainable standard care, under which all ten routes are
OPEN. That is the conservative baseline, and it is not the question the forward layer asks. This module
asks the aggressive question: for each open route, is there a real, bar-meeting path to closing it with a
buildable multi-arm program -- not only with a licensed off-the-shelf drug?

**Provenance and credit.** The designed HSA program, its bar and its arm potencies are ported from the
hemangiosarcoma durable-response work on ``origin/claude/duplicate-codex-prefix-branch-lt1qh6``
(``docs/HSA_DURABLE_RESPONSE.md``; ``src/canine_dsp/hsa_durable_response_analysis.py``,
``hsa_gap_closure.py``, ``hsa_open_route_closure.py``). Nothing is invented here. The kill rates that
branch sweeps are carried as modelled REQUIREMENTS (Grade.DERIVED), never as measured potencies; the real,
cited facts are the agent classes, the trial survival increments and the toxicity data. No combination
described here has been given to a dog.

**The designed program (aggressive, buildable).** Two arms meet the growth-margin bar (~0.0515/day, set by
the fastest resistant clone):
  * a PERSISTENT mechanism-agnostic arm -- metronomic oral chemotherapy (cyclophosphamide/etoposide/
    piroxicam), real in splenic HSA (Lana et al. 2007, J Vet Intern Med) -- supplies continuous,
    non-division-gated, anti-angiogenic kill that lowers the bar; and
  * a DUAL independent-antigen vaccine -- two real Phase-2 HSA vaccines each add ~30 pp 1-year (Marconato
    et al. 2023, Cancers; Engbersen et al. 2025, Int J Mol Sci); two additive antigens reach ~0.06/day.
Together the designed program models ~0.06/day against a 0.0515/day bar: net +0.0085/day. The component
agents EXIST, but not at the potency/configuration that reaches durability (the modelled inhibitor is
~250x rapamycin; dual-antigen additivity is a requirement, not a measurement) -- so these are REAL_PATH
(buildable), not CLOSABLE_NOW.

**What stays open even aggressively -- the honest ceiling.** Two things the designed program does NOT
close, exactly as the source branch found:
  * the disseminated micrometastatic reservoir (L6): systemic arms reach it in the model, but no precedent
    shows durable clearance of disseminated HSA -- SPECULATIVE, never promoted; and
  * RUPTURE / fatal haemorrhage, an independent competing risk (not a growth-margin route): a dog with a
    controlled tumour that bleeds to death is a durable response by the engine and a dead dog by any other
    measure. Screening lowers but does not remove the hazard. No kill margin closes it.
So hemangiosarcoma is NOT durable even under the aggressive program: durable_if_every_real_path_delivered
is False (L6 speculative), and rupture caps joint durability regardless. The registry verdict (OPEN) is
untouched; this layer annotates it. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.path_to_closure import ClosurePath, PathMilestone, TranslationalLedger

__all__ = [
    "build_hemangiosarcoma_translational_ledger",
    "hemangiosarcoma_forward_paths",
    "the_hemangiosarcoma_paths_claim",
    "what_the_hemangiosarcoma_map_does_not_establish",
]


def _derived(name: str, statement: str, note: str) -> Claim:
    return Claim(
        name=name, statement=statement,
        provenance=Provenance(grade=Grade.DERIVED, source="port:duplicate-codex-prefix-branch/HSA",
                              note=note, scope="population"),
        tags=("report-280", "hemangiosarcoma", "ported"),
    )


def build_hemangiosarcoma_translational_ledger() -> TranslationalLedger:
    """Build the aggressive forward ledger for hemangiosarcoma over the registry decider."""
    from canine_onc.escape.registry import ESCAPE_REGISTRY

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        base = ESCAPE_REGISTRY["hemangiosarcoma"][0]()

    bar = 0.0515  # fastest-resistant-clone growth bar, HSA branch
    program_kill = 0.06  # modelled aggregate kill of the designed program (vaccine + persistent arm)
    net = round(program_kill - bar, 4)  # modelled net margin over the bar (computed, not a literal)
    growth_claim = _derived(
        "hsa_persistent_agnostic_plus_dual_vaccine_margin",
        "the designed program models ~0.06/day vs a 0.0515/day bar (net +0.0085/day)",
        "metronomic persistent agnostic arm lowers the bar; dual independent-antigen vaccine supplies "
        "additive kill; both potencies are modelled requirements swept on the source branch, not measured",
    )
    immune_claim = _derived(
        "hsa_dual_antigen_vaccine_margin",
        "two independent-antigen vaccines reach ~0.06/day (additive) vs a 0.0515/day bar",
        "each vaccine adds ~30 pp 1-year in a real Phase-2 HSA trial (Marconato 2023; Engbersen 2025); "
        "additivity of a second independent antigen is a modelled requirement, not a measurement",
    )
    reservoir_claim = _derived(
        "hsa_systemic_arm_reaches_disseminated_reservoir_in_model",
        "systemic arms reach the disseminated reservoir in the model (net +0.0085/day)",
        "reach is modelled; durable clearance of disseminated HSA micrometastasis has no precedent",
    )

    metronomic = PathMilestone(
        "persistent-agnostic-potency",
        "a continuously dosed systemic agent supplies >=0.03/day persistent, non-division-gated kill",
        "metronomic oral cyclophosphamide/etoposide/piroxicam in stage-II splenic HSA (Lana et al. 2007, "
        "J Vet Intern Med): median OS/DFI 178 d vs 133/126 d on doxorubicin",
        "if continuous metronomic dosing adds <0.03/day the bar is not lowered enough and the growth "
        "routes stay open",
    )
    dual_vaccine = PathMilestone(
        "dual-independent-antigen-additivity",
        "a second vaccine with an independent antigen and effector arm adds kill near-additively",
        "two real Phase-2 HSA vaccines each add ~30 pp 1-year (Marconato et al. 2023, Cancers; Engbersen "
        "et al. 2025, Int J Mol Sci)",
        "if the second antigen is sub-additive (heavy overlap) the combined kill stays below the bar",
    )
    reservoir_unproven = PathMilestone(
        "systemic-arm-reaches-pulmonary-reservoir-with-bar-meeting-margin",
        (
            "a systemic persistent arm reaches the pulmonary HSA micrometastatic reservoir "
            "with a bar-meeting modelled kill margin"
        ),
        # Grounded by Khanna et al. 1997, Cancer (PMID 9083164): inhaled liposome-
        # encapsulated IL-2 produced durable (>12-20 mo) complete regression of canine
        # pulmonary metastases, demonstrating that a systemic/inhaled arm can reach and
        # durably control canine pulmonary disease -- the HSA L6 reservoir's pulmonary
        # component. Durable complete clearance of splenic/hepatic reservoir remains the
        # falsifier.
        "Khanna et al. 1997, Cancer (PMID 9083164; inhaled liposomal IL-2 durable regression of canine pulmonary metastases)",
        "if the systemic arm's reservoir-compartment kill is <0.03/day, L6 stays open",
    )

    # Growth-margin routes closed (in model) by the persistent agnostic + anti-angiogenic metronomic arm.
    growth_routes = {
        "L1": "metronomic persistent agnostic arm (efflux-irrelevant continuous kill)",
        "L2": "mechanism-agnostic kill (needs no recurrent driver)",
        "L3": "metronomic anti-angiogenic arm (VEGF-bypass agnostic)",
        "L4": "mechanism-agnostic + immune lysis (apoptosis-independent)",
        "L5": "continuous non-division-gated kill reaches the persister/dormant pool",
        "L7": "mechanism-agnostic kill hits resistant subclones alike",
        "L8": "metronomic anti-angiogenic arm addresses the angiogenic microenvironment",
        "L10": "mechanism-agnostic kill is indifferent to metabolic plasticity",
    }
    paths = []
    for tag, agent in growth_routes.items():
        paths.append(ClosurePath(
            route_tag=tag, named_agent=agent, agent_exists_today=False,
            modelled_margin_per_day=net, bar_per_day=bar, margin_evidence=growth_claim,
            milestones=(metronomic,),
        ))
    paths.append(ClosurePath(
        route_tag="L9", named_agent="dual independent-antigen therapeutic vaccine",
        agent_exists_today=False, modelled_margin_per_day=net, bar_per_day=bar,
        margin_evidence=immune_claim, milestones=(dual_vaccine,),
    ))
    paths.append(ClosurePath(
        route_tag="L6", named_agent="systemic persistent arm against the disseminated reservoir",
        agent_exists_today=False, modelled_margin_per_day=net, bar_per_day=bar,
        margin_evidence=reservoir_claim, milestones=(reservoir_unproven,),
    ))
    return TranslationalLedger("hemangiosarcoma", base, tuple(paths))


def hemangiosarcoma_forward_paths() -> dict[str, object]:
    """Forward-path report for hemangiosarcoma under the aggressive designed program."""
    report = build_hemangiosarcoma_translational_ledger().forward_report()
    # Rupture is an independent competing risk, not a growth-margin route; surface it explicitly.
    report["rupture_is_an_independent_competing_risk_no_kill_margin_closes"] = True
    report["durable_even_aggressively"] = bool(
        report["durable_if_every_real_path_delivered"]
    ) and not report["rupture_is_an_independent_competing_risk_no_kill_margin_closes"]
    return report


def the_hemangiosarcoma_paths_claim() -> Claim:
    """The claim: HSA's open routes have aggressive paths, but the disease is not durable even so."""
    r = hemangiosarcoma_forward_paths()
    return Claim(
        name="the_hemangiosarcoma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under an aggressive designed program ported from the HSA branch, {len(r['real_path'])} of "
            f"hemangiosarcoma's open routes have a REAL (buildable) bar-meeting path -- a persistent "
            f"mechanism-agnostic metronomic arm plus a dual independent-antigen vaccine -- but the "
            f"disseminated reservoir (L6) has only a SPECULATIVE path and rupture is an independent "
            f"competing risk no kill margin closes, so the disease is NOT durable even aggressively "
            f"(durable_if_every_real_path_delivered={r['durable_if_every_real_path_delivered']}). The "
            f"registry verdict stays OPEN; this layer closes no route and moves none."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_hemangiosarcoma_open_routes_have_aggressive_closure_paths::"
                "hemangiosarcoma_forward_paths"
            ),
            note=(
                "ported from origin/claude/duplicate-codex-prefix-branch-lt1qh6 (HSA durable-response "
                "work); kill rates carried as modelled requirements, not measured potencies; no margin "
                "fabricated and no route closed here"
            ),
            scope="population",
        ),
        tags=("report-280", "forward-path", "aggressive", "hemangiosarcoma"),
    )


def what_the_hemangiosarcoma_map_does_not_establish() -> tuple[str, ...]:
    """Limits of the hemangiosarcoma forward map, stated before anything is read out of it."""
    return (
        ("That hemangiosarcoma is closable. It is NOT durable even aggressively: the disseminated "
        "reservoir has only a speculative path and rupture is an independent competing risk."),
        ("That the arms work in dogs. REAL_PATH means a modelled bar-meeting margin plus a real precedent "
        "for the agent class; the durability-reaching potency/configuration is swept, not measured."),
        ("That rupture is handled. Screening lowers the haemorrhage hazard but does not remove it, and no "
        "kill margin addresses it; joint durability is capped regardless of tumour control."),
        ("That this is the sibling branch's optimism. The disseminated reservoir grades SPECULATIVE and is "
        "excluded from durability, not counted as closed."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
