"""Exhaustive combination analysis over the available armamentarium.

This module answers a criticism the rest of the escape layer had been dodging:
*is a route OPEN because its closing parameter is unmeasured, or because nothing in
the available therapy space acts on that route's axis at all?* Those are different
failures with different remedies, and the per-route "candidate intervention" strings
in ``calibration`` (one generic class per route TAG, shared across all 22 diseases)
were too coarse to tell them apart.

The decisive structural fact is **union-closure of mechanism classes**:

    The set of mechanism classes reachable by a combination of agents is the UNION
    of the classes of its members.

Combination can change the *magnitude* of an effect -- that is what synergy is, and
``canine_onc.synergy`` quantifies it -- but it cannot introduce a mechanism class
that no member possesses. No combination of DNA-damaging agents produces PD-1
blockade; no pairing of vinca alkaloids yields efflux-pump inhibition. Therefore
exhaustive search over the combination space is decidable in O(n) by taking the
union of the per-agent axes, rather than O(2^n) by enumerating subsets -- and the
answer it gives is exhaustive over **every** subset, singles through the full
19-agent cocktail, not a sample.

Consequence: if a route's axis is absent from the union over the whole catalogue,
then *no* combination drawn from that catalogue can close it. That is a proof about
therapy coverage, not a claim about canine biology, so it fabricates nothing
(AGENTS.md invariant 1). It is reported as an ARMAMENTARIUM gap, which is a
materially stronger and more auditable statement than "the parameter is unmeasured".

Honesty constraints
-------------------
* Axis assignment is derived from each agent's OWN catalogue fields (``targets``,
  ``drug_class``, ``mechanism``) and is stated explicitly per agent below, so it can
  be audited and disputed. Nothing is inferred from outside the catalogue.
* ``DIRECT`` vs ``INDIRECT`` coverage is distinguished. Indirect coverage (e.g. a
  proteasome inhibitor lowering the apoptotic threshold without being a BH3-mimetic)
  is real but still needs the route's measured closing parameter, so it never
  closes a route by itself.
* This module decides nothing and registers no route. It changes no verdict. It
  explains *why* each route is open and bounds what combination could ever do.
* The catalogue is explicitly lymphoma-scoped (Phase 1, 19 agents). Coverage gaps
  reported here are gaps in THAT catalogue, not claims about veterinary oncology as
  a whole -- an agent existing in the literature but absent from the catalogue is a
  catalogue gap, and is reported as such.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from canine_onc.catalog import load_therapy_catalog

__all__ = [
    "AXIS_BY_ROUTE",
    "CLINICALLY_REFUTED_AXES",
    "AgentAxis",
    "Coverage",
    "RouteCoverage",
    "agent_axes",
    "combination_space_size",
    "route_coverage",
    "uncoverable_routes",
]

# Axes where the gap is NOT mere catalogue absence: an agent of the class was taken
# into dogs and failed. This is stronger than ABSENT -- widening the catalogue with
# that class would not help, because the class has already been refuted in vivo.
# Kept separate from the coverage tables so the two reasons are never conflated.
CLINICALLY_REFUTED_AXES: dict[str, str] = {
    "L1": (
        "efflux inhibition was tested in dogs and failed: the P-gp inhibitor "
        "valspodar/PSC833 fully reverses doxorubicin and vincristine resistance and "
        "rhodamine-123 transport in a canine lymphoid line in vitro "
        "(PMID 24975508, doi:10.1016/j.tiv.2014.06.004), yet the canine valspodar RCT "
        "was negative -- a textbook in-vitro/in-vivo discordance already encoded as the "
        "lymphoma L1 closing note. Consistent with this, P-gp and MRP1 are expressed but "
        "show LOW activity in 22 dogs at diagnosis, with no expression/activity "
        "correlation (PMID 25600546), so efflux is probably not the dominant up-front "
        "escape; in recurrent lymphoma both P-gp and BCRP turn positive only AFTER "
        "chemotherapy, including on tumour capillary endothelium acting as a "
        "blood-tumour barrier (PMID 33518631, doi:10.1292/jvms.20-0718)."
    ),
}


class Coverage(str, Enum):
    """How well the catalogue covers a route's escape axis."""

    DIRECT = "an agent acts directly on this route's axis"
    INDIRECT = "an agent perturbs the axis as a side effect, but is not axis-directed"
    ABSENT = "no agent in the catalogue acts on this axis, directly or indirectly"


@dataclass(frozen=True)
class AgentAxis:
    """One catalogue agent and the escape axes it can act on.

    ``direct`` / ``indirect`` hold route tags. The ``basis`` quotes the catalogue
    field the assignment was read from, so every mapping is auditable.
    """

    name: str
    drug_class: str
    targets: tuple[str, ...]
    direct: tuple[str, ...]
    indirect: tuple[str, ...]
    basis: str

    def __post_init__(self) -> None:
        if not self.basis:
            raise ValueError(f"{self.name}: an axis assignment needs a stated basis")
        overlap = set(self.direct) & set(self.indirect)
        if overlap:
            raise ValueError(f"{self.name}: {sorted(overlap)} cannot be both direct and indirect")


# What each escape route's axis IS, in therapy terms -- the mechanism class an agent
# must belong to in order to act on that route. Mirrors the route models' own
# closing parameters (see calibration.ROUTE_CLOSING_PARAMETER).
AXIS_BY_ROUTE: dict[str, str] = {
    "L1": "efflux-pump (ABCB1/ABCG2) inhibition -- restores intracellular drug exposure",
    "L2": "blockade of the tumour's actual oncogenic driver",
    "L3": "co-inhibition of a compensatory/parallel survival node",
    "L4": "direct lowering of the apoptotic threshold (BH3-mimetic class)",
    "L5": "killing of non-dividing persisters (autophagy/ferroptosis induction)",
    "L6": "delivery into an anatomic sanctuary, or a trafficking effector",
    "L7": "coverage of a drug-resistant subclone by an orthogonal mechanism",
    "L8": "disruption of stromal/niche adhesion (CXCR4, integrin, CAM-DR)",
    "L9": "augmentation of immune killing (checkpoint, vaccine, adoptive cells)",
    "L10": "inhibition of a compensatory metabolic flux",
}


# Per-agent axis assignment, read from the agent's own catalogue entry. Each `basis`
# names the catalogue field that justifies it. Agents whose only action is to damage
# DNA or arrest mitosis cover L7 indirectly -- adding an orthogonal cytotoxic widens
# clonal coverage -- but they are axis-directed at none of the escape mechanisms.
_ASSIGNMENT: dict[str, tuple[tuple[str, ...], tuple[str, ...], str]] = {
    # name: (direct, indirect, basis)
    "cyclophosphamide": ((), ("L7",), "targets=DNA: genotype-independent cytotoxic, widens clonal coverage only"),
    "doxorubicin": ((), ("L7",), "targets=TOP2A: cytotoxic; a known ABCB1 substrate, so it does not relieve L1"),
    "vincristine": ((), ("L7",), "targets=TUBB: division-gated, so it cannot act on non-dividing persisters (L5)"),
    "prednisolone": ((), ("L4", "L7"), "targets=NR3C1: 'induces apoptosis in malignant lymphocytes' -- lowers the apoptotic threshold indirectly, not a BH3-mimetic"),
    "L-asparaginase": (("L10",), ("L7",), "targets=ASNS, drug_class='enzyme (asparagine depletion)': depletes a metabolic substrate -- directly on the metabolic axis"),
    # --- 2026 immune / viral / cell-therapy modalities -------------------------------
    # These are DIRECT on L9 only. They are deliberately NOT marked direct on L1, L4 or
    # L5: those axes are "efflux-pump inhibition", "BH3-mimetic" and "persister-directed
    # kill" respectively, and an antibody or T cell does none of those things. What it
    # does is BYPASS those escape mechanisms -- its kill path never traverses them. A
    # bypass is not axis coverage, and conflating the two would overstate the catalogue.
    # See escape.robustness for the bypass argument and its contingency on L9.
    "c4G12 (HFC-L1) anti-PD-L1": (("L9",), ("L7",), "targets=CD274, drug_class='immune checkpoint inhibitor': directly augments immune killing -- the L9 axis"),
    "gilvetmab (anti-canine PD-1)": (("L9",), ("L7",), "targets=PDCD1, drug_class='immune checkpoint inhibitor': directly augments immune killing -- the L9 axis"),
    # The only catalogue agent that is axis-directed at L6: MSC carriers are literally a
    # trafficking effector, and systemic dosing put virus inside intracranial tumour
    # tissue in 3/9 dogs (PMID:36600663), which is sanctuary delivery by measurement.
    "dCelyvir (ICOCAV17 oncolytic adenovirus)": (("L6", "L9"), ("L7",), "drug_class='oncolytic virotherapy ... carried in autologous mesenchymal stem cells': a trafficking effector that reached intracranial tumour after systemic dosing, and liberates antigen to prime immunity"),
    "caninized anti-CD20 mAb": (("L9",), ("L7",), "targets=MS4A1, drug_class='therapeutic antibody': kill via ADCC/CDC -- effector-mediated, the L9 axis"),
    "Oncept (xenogeneic tyrosinase DNA vaccine)": (("L9",), (), "targets=TYR, drug_class='therapeutic cancer vaccine': primes anti-tyrosinase immunity -- the L9 axis; licensure is not efficacy"),
    "anti-CD20 CAR-T (canine)": (("L9",), ("L7",), "targets=MS4A1, drug_class='adoptive cell therapy': the L9 axis, but the canine trial is a MEASURED NEGATIVE (no persistence, antigen-loss outgrowth, PMID:41376156)"),
    "lomustine": ((), ("L6", "L7"), "drug_class='nitrosourea': lipophilic and CNS-penetrant, so it reaches the CNS sanctuary; delivery, not a trafficking effector"),
    "chlorambucil": ((), ("L7",), "targets=DNA: genotype-independent cytotoxic"),
    "rabacfosadine": ((), ("L7",), "targets=DNA (PMEG prodrug): genotype-independent cytotoxic"),
    "toceranib": (("L2", "L3"), (), "targets=KIT/KDR/PDGFRB: blocks a driver where the tumour is KIT-driven, and co-inhibits a parallel RTK node"),
    "verdinexor": ((), ("L4", "L7"), "targets=XPO1: nuclear retention of tumour suppressors raises apoptotic priming indirectly"),
    "bortezomib": ((), ("L4", "L7"), "targets=PSMB5: proteasome inhibition raises apoptotic priming indirectly, not a BH3-mimetic"),
    "masitinib": (("L2", "L3"), (), "targets=KIT/PDGFRB/LYN: driver blockade plus a parallel node"),
    "imatinib": (("L2", "L3"), (), "targets=KIT/ABL1/PDGFRB: driver blockade plus a parallel node"),
    "carboplatin": ((), ("L7",), "targets=DNA: genotype-independent cytotoxic"),
    "cisplatin": ((), ("L7",), "targets=DNA: genotype-independent cytotoxic"),
    "piroxicam": ((), ("L8", "L9"), "targets=PTGS2/PTGS1: COX-2 inhibition perturbs the inflammatory/stromal milieu and PGE2-mediated immune suppression -- milieu-level, not a niche-adhesion or checkpoint agent"),
    "vinblastine": ((), ("L7",), "targets=TUBB: division-gated, cannot act on non-dividing persisters (L5)"),
    "melphalan": ((), ("L7",), "targets=DNA: genotype-independent cytotoxic"),
    "hydroxyurea": (("L10",), ("L7",), "targets=RRM1/RRM2, drug_class='ribonucleotide reductase inhibitor': inhibits a nucleotide-metabolic flux directly"),
}


@dataclass(frozen=True)
class RouteCoverage:
    """Exhaustive coverage verdict for one route over the whole catalogue."""

    route_tag: str
    axis: str
    coverage: Coverage
    direct_agents: tuple[str, ...]
    indirect_agents: tuple[str, ...]
    note: str


def agent_axes() -> list[AgentAxis]:
    """Every catalogue agent with its audited axis assignment."""
    out: list[AgentAxis] = []
    for t in load_therapy_catalog()["therapies"]:
        name = t["name"]
        if name not in _ASSIGNMENT:
            raise ValueError(
                f"{name}: catalogue agent has no audited axis assignment; add one "
                f"before relying on the exhaustion proof"
            )
        direct, indirect, basis = _ASSIGNMENT[name]
        out.append(
            AgentAxis(
                name=name,
                drug_class=t["drug_class"],
                targets=tuple(t["targets"]),
                direct=direct,
                indirect=indirect,
                basis=basis,
            )
        )
    return out


def combination_space_size(n_agents: int | None = None) -> int:
    """Number of distinct non-empty combinations the union argument covers.

    This is ``2**n - 1`` -- every subset from a single agent up to the full cocktail.
    The union argument settles all of them at once; the number is reported so the
    claim "exhaustive" can be checked rather than taken on faith.
    """
    n = len(load_therapy_catalog()["therapies"]) if n_agents is None else n_agents
    if n < 0:
        raise ValueError("n_agents must be non-negative")
    return 2**n - 1


def route_coverage() -> list[RouteCoverage]:
    """Coverage of every escape route's axis by the catalogue, union over all agents.

    By union-closure this is exhaustive over every combination: a class absent from
    every member is absent from every subset, so ABSENT here means no cocktail drawn
    from this catalogue can act on that route.
    """
    axes = agent_axes()
    out: list[RouteCoverage] = []
    for tag, axis in AXIS_BY_ROUTE.items():
        direct = tuple(a.name for a in axes if tag in a.direct)
        indirect = tuple(a.name for a in axes if tag in a.indirect)
        if direct:
            cov = Coverage.DIRECT
            note = (
                f"{len(direct)} agent(s) act directly on this axis; a combination can close the "
                f"route only once its closing parameter is measured in the dog"
            )
        elif indirect:
            cov = Coverage.INDIRECT
            note = (
                f"no axis-directed agent exists in the catalogue; {len(indirect)} agent(s) perturb "
                f"the axis as a side effect, which bounds but does not close the route"
            )
        else:
            cov = Coverage.ABSENT
            note = (
                f"no agent in the catalogue acts on this axis. By union-closure over all "
                f"{combination_space_size()} non-empty combinations, NO cocktail drawn from this "
                f"catalogue can close this route: this is an armamentarium gap, not an unmeasured "
                f"parameter, and no measurement would change it"
            )
        out.append(RouteCoverage(tag, axis, cov, direct, indirect, note))
    return out


def uncoverable_routes() -> tuple[str, ...]:
    """Route tags no combination from this catalogue can ever act on (Coverage.ABSENT)."""
    return tuple(rc.route_tag for rc in route_coverage() if rc.coverage is Coverage.ABSENT)


# ---------------------------------------------------------------------------
# MODALITY GAP -- the limit of the exhaustion proof.
#
# The union-closure argument is exhaustive over every subset OF THIS CATALOGUE. The
# catalogue is 18 small molecules plus one enzyme: it contains NO immunotherapy, no
# oncolytic virus, no cell therapy and no therapeutic antibody. So Coverage.ABSENT means
# "no cocktail drawn from these 19 agents reaches this axis" -- NOT "no canine therapy
# reaches this axis". Reporting ABSENT as the latter overstates the proof, and this
# block exists so that cannot happen silently.
#
# The distinction is load-bearing rather than pedantic, because immune effector kill is
# mechanistically ORTHOGONAL to the axes the small-molecule catalogue cannot reach:
#
#   L1 (efflux)    an antibody or a T cell is not a P-glycoprotein substrate, so efflux
#                  cannot lower its intracellular exposure -- there is nothing to efflux.
#   L4 (apoptosis) granzyme B cleaves caspase-3/-7 directly, DOWNSTREAM of mitochondrial
#                  outer-membrane permeabilisation, so the anti-apoptotic buffer that
#                  gates a BH3-mimetic does not gate it (see escape.robustness, where
#                  sweeping that buffer over 12 decades leaves the verdict unchanged).
#   L5 (persister) cytotoxic lymphocyte killing is not division-gated: a quiescent cell
#                  is killed as readily as a cycling one, so immune kill is a genuine
#                  kp term that lifts the beta+kp eradication cap (see escape.persister).
#
# These agents are obtainable in dogs, not hypothetical. A canine-chimerised anti-PD-L1
# (c4G12/HFC-L1) has been dosed in client-owned dogs with objective responses in oral
# malignant melanoma and undifferentiated sarcoma (PMID:28827658) and tolerated at
# 5 mg/kg q2w across mixed tumour types with a 10% ORR (PMID:41083373); an anti-canine
# PD-1 antibody showed tumour control in a subset of seven dogs (PMID:42274559).
#
# WHAT THIS DOES NOT LICENSE. Response rates of 10-14% are low, and an immune kill
# requires the effector to reach and engage the cell -- which is route L9 (immune
# evasion), still OPEN. So adding this modality does not close L1, L4 or L5 outright; it
# COUPLES them to L9. A coupling is a real reduction in the escape universe's
# dimensionality and is reported as such (escape.coupled_escape), never as a closure.
# ---------------------------------------------------------------------------
MODALITIES_ABSENT_FROM_CATALOGUE: dict[str, str] = {
    "immune checkpoint blockade": "canine anti-PD-L1 c4G12/HFC-L1 and anti-canine-PD-1 are "
    "dosed in client-owned dogs (PMID:28827658, PMID:41083373, PMID:42274559); ORR 10-14%",
    "therapeutic antibody (direct)": "a caninized anti-CD20 antibody appears in the lymphoma "
    "candidate program but is absent from THERAPY_CATALOG.json",
    "therapeutic vaccine": "Oncept xenogeneic tyrosinase DNA vaccine appears in the melanoma "
    "program but is absent from THERAPY_CATALOG.json",
    "oncolytic virus": "not represented in the catalogue and not encoded in any program",
    "adoptive cell therapy": "not represented in the catalogue and not encoded in any program",
    "cytokine therapy": "not represented in the catalogue and not encoded in any program",
}

# Axes an immune effector BYPASSES (its kill path does not traverse them) -- note this
# is NOT axis coverage: see the _ASSIGNMENT note. Keyed by route tag.
IMMUNE_REACHABLE_AXES: dict[str, str] = {
    "L1": "not a P-glycoprotein substrate; efflux has nothing to act on",
    "L4": "granzyme B cleaves caspase-3/-7 downstream of MOMP, bypassing the "
    "anti-apoptotic buffer",
    "L5": "lymphocyte killing is not division-gated, so it is a kp term that lifts the "
    "beta+kp eradication cap",
}


def modalities_absent_from_catalogue() -> dict[str, str]:
    """Therapeutic modalities the exhaustion proof does NOT cover, with canine status."""
    return dict(MODALITIES_ABSENT_FROM_CATALOGUE)


def exhaustion_scope() -> str:
    """One sentence stating exactly what the exhaustion proof covers, for honest reporting."""
    n = len(agent_axes())
    return (
        f"Exhaustive over all {2**n - 1} non-empty subsets of the {n}-agent "
        f"THERAPY_CATALOG, which since 2026 includes immune checkpoint antibodies, a "
        f"therapeutic vaccine, an oncolytic virotherapy and adoptive cells. L1 and L5 "
        f"remain Coverage.ABSENT after those additions, and that is correct: their axes "
        f"are efflux-pump inhibition and persister-directed kill, which an antibody or "
        f"T cell does not perform. An immune effector BYPASSES those mechanisms (its "
        f"kill path does not traverse them) rather than covering their axes -- a bypass "
        f"contingent on L9, not a closure. See escape.immune_coupling."
    )
