"""NOTHING IS GATED ON A TEST BEING RUN (section M.46).

The user (2026-12-31), his words: *"I don't want test based module"*. Any condition, route, reserve agent or stratification
that deferred to an assay, a stain or a scan is replaced here by a PRIOR over the share of dogs in which the condition holds,
plus the verdict computed in BOTH branches -- condition met and condition not met -- each with the share of the prior it
covers. No part of this line may read "decidable once X is measured".

Why that is the right shape and not a dodge. A gate is a statement about which dog is in front of you; the verdict is a
statement about a programme. A programme whose verdict is quoted only on the satisfied side of a gate has not been graded on
the unsatisfied side at all, which is where it can fail. So for each condition this module:

  1. states the prior over p(condition holds) as an interval with its source, not a point estimate, because the published
     canine series that would give a point estimate are SELECTED on phenotype (section `PRIORS` says so per condition);
  2. names the programme actually run in each branch -- when an antigen is absent the agent that targets it is REMOVED and
     the remaining catalogue is re-solved, never silently kept;
  3. reports margin, survivability and route closure on both branches;
  4. reports the share of the prior in which closure holds, so the answer is "closes in both branches" or "closes in the
     branch covering X to Y per cent of dogs and not in the other", and never "run flow cytometry first".

The TP53 stratification stays, but it was ALREADY both-ways: the two strata are each solved and both reported, which is this
rule applied before it was stated. What changes is that its 25.6% is now carried here as the prior weight rather than as a
note on a NOT A KILL TEST row.
"""

from __future__ import annotations

import numpy as np

from . import lymphoma_corner_search as C
from . import lymphoma_routes as RT
from . import lymphoma_sustained as S
from . import lymphoma_unknowns_mc as M
from . import lymphoma_survivability as SV
from .core.lymphoma_catalogue import CNS, SYSTEMIC

#: Each condition that used to be a gate. `bounds` is the prior interval over the share of dogs in which the condition HOLDS;
#: `drop` names the agents removed from the programme in the branch where it does NOT hold; `basis` says where the interval
#: comes from and why it is an interval rather than a point.
PRIORS = {
    "CD5 present on the tumour (T-cell)": {
        "lineage": "T", "bounds": (0.60, 0.95),
        "drop": ("CD5 + CD7 dual-target CAR-T (canine binder) [buildable]",
                 "CD5 + CD7 dual-target CAR-T, intraventricular/intrathecal [buildable]"),
        "basis": "Loss of CD5 is the single commonest phenotypic aberrancy in canine T-cell lymphoma not otherwise specified "
                 "(152 T-NOS dogs within a 310-dog aberrant-phenotype series, PMID 35448684, doi 10.3390/vetsci9040184). That "
                 "series is SELECTED on being aberrant, so it gives the composition of aberrancies and not a prevalence; it "
                 "cannot be read as a share of all T-cell lymphoma. The upper end comes from a non-selected nodal series in "
                 "which 27 of 27 T-zone lymphomas were CD5-positive (PMID 33208032, doi 10.1177/0300985820974078) and 32 of 33 "
                 "double-positive lymphomas were CD5-positive (PMID 40331223, doi 10.3389/fvets.2025.1578425), both indolent or "
                 "rare presentations rather than the high-grade nodal disease at issue. Worse: most canine flow laboratories "
                 "call T lineage ON CD5, so any series defining the denominator that way cannot count CD5-negative cases at "
                 "all. The interval is therefore deliberately wide and its LOWER end is the one that matters.",
    },
    "CD7 present on the tumour (T-cell)": {
        "lineage": "T", "bounds": (0.55, 0.90),
        "drop": ("CD5 + CD7 dual-target CAR-T (canine binder) [buildable]",
                 "CD5 + CD7 dual-target CAR-T, intraventricular/intrathecal [buildable]"),
        "basis": "No canine series reports CD7 at diagnosis in high-grade nodal T-cell lymphoma; the interval is TRANSFERRED "
                 "from human mature T-cell lymphoma, where CD7 is the most frequently lost pan-T antigen and the CD5-directed "
                 "trial this line's CAR-T toxicity is anchored on enrolled on CD5 rather than CD7 (PMID 38145560). Treated as "
                 "lower than CD5 for that reason.",
    },
    "CD19 or CD20 present on the tumour (B-cell)": {
        "lineage": "B", "bounds": (0.90, 0.995),
        "drop": ("tandem CD19/CD20 CAR-T (canine binder) [buildable]",),
        "basis": "CD20 is expressed in effectively all canine B-cell lymphoma and is the lineage marker used to diagnose it "
                 "(PMID 33208032: 0 of 27 T-zone cases CD20-positive, i.e. the marker separates lineages cleanly). The "
                 "tandem construct needs only ONE of the two antigens, so the branch where it is unusable needs both absent. "
                 "The human CD19-low share before CAR-T, 17% (PMID 42671910), is already carried as escape E7 and is a "
                 "DENSITY statement, not an absence, so it does not enter this prior.",
    },
    "autologous T cells collectable after chemotherapy": {
        "lineage": "T", "bounds": (0.70, 0.95),
        "drop": ("autologous T-cell add-back after chemotherapy",),
        "basis": "The canine adoptive-transfer trial this agent is taken from expanded autologous T cells after CHOP in dogs "
                 "with lymphoma and reported the product as deliverable (PMID 22355761, doi 10.1016/j.jim.2012.06.011 series). "
                 "It does not report a per-dog failure-to-collect rate, so the interval is an engineering prior, not a "
                 "measurement, and it is swept rather than assumed.",
    },
    "TP53 clonal at diagnosis": {
        "lineage": "both", "bounds": (0.256, 0.256), "drop": (),
        "basis": "25.6% of dogs (PMID 8646690). Not a gate even before this rule: both strata are solved and both reported, "
                 "so no branch of this line ever needed the result. Carried here as the prior weight.",
    },
}

#: The gate that is NOT replaced by a prior, because the programme no longer contains the agent it gated.
RETIRED = {
    "allogeneic DLA-identical HCT (donor availability)":
        "The allogeneic graft is not in the reported programme at any dose (section M.43 priced its mortality: raising the "
        "mortality cap from 10% to 20% buys +0.0082/day in the T-cell line and nothing in the B-cell line, so the graft is not "
        "worth its 13.3% procedure mortality at any cap, PMID 35789057). A donor gate on an agent nobody uses is not a gate.",
}


_RATIOS: dict = {}


def _ratios(ip: str, comp: str) -> dict:
    """Per-agent load multipliers at the 97.5th percentile of each agent's own posterior (section M.42), cached: the draw is
    200,000 wide and the same for every branch of every condition."""
    if (ip, comp) not in _RATIOS:
        _RATIOS[(ip, comp)] = C.posterior_ratios(ip, site=comp)
    return _RATIOS[(ip, comp)]


def _programme(ip: str, comp: str, drop=()) -> dict:
    """The reported programme for this lineage and site with `drop` removed, doses unchanged for the agents that remain."""
    return {k: v for k, v in S.REPORTED_PROGRAMME[(ip, comp)].items() if k not in drop}


#: Which agent in the reported programme depends on which antigens. A multi-target construct is NOT removed when one of its
#: antigens is absent: it is the same product with one target, so it keeps its kill and loses only the conjunction that made a
#: single antigen loss survivable. Only the branch where EVERY target is absent removes it.
ANTIGEN_AGENTS = {
    "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": ("CD5", "CD7"),
    "CD5 + CD7 dual-target CAR-T, intraventricular/intrathecal [buildable]": ("CD5", "CD7"),
    "tandem CD19/CD20 CAR-T (canine binder) [buildable]": ("CD19", "CD20"),
}


def _objects(ip: str, comp: str, doses: dict, absent=()) -> list:
    """The programme as Agent objects at their stored doses, with each construct's `antigen_targets` reduced to the antigens
    the branch leaves present. An agent with no target left is dropped."""
    from dataclasses import replace
    pool = M.agent_pool(ip, comp)
    out = []
    for name, dose in doses.items():
        a = pool[name]
        if name in ANTIGEN_AGENTS:
            keep = tuple(t for t in ANTIGEN_AGENTS[name] if t not in absent)
            if not keep:
                continue
            a = replace(a, antigen_targets=keep)
        out.append(replace(a, potency=a.potency * dose))
    return out


def _verdict_objs(ip: str, comp: str, objs, *, clonal: bool, end: str = "high") -> dict:
    names = [a.name for a in objs]
    t = RT.table(ip, names, site=comp, clonal=clonal, end=end, agent_objs=objs,
                 tox_scale=C.scale_vector(_ratios(ip, comp), names))
    return {"closes": t["closes"], "worst_margin": t["worst_margin"], "open": t["counts"][RT.OPEN],
            "death": round(SV.death_probability(names), 4), "n_agents": len(names)}


def resolve_without(ip: str, comp: str, absent, *, clonal: bool = True, end: str = "high", level: float = 0.90) -> dict:
    """The branch where one or more antigens are absent is RE-SOLVED over the whole catalogue, not merely reported short an
    agent. Every agent whose targets are all absent is excluded, every surviving construct is reduced to its remaining
    targets, and the chance-constrained dose problem is solved again over what is left (project rule: when a route does not
    close, search across classes, delivery and constructs rather than declaring it open)."""
    from dataclasses import replace
    from . import lymphoma_optimization as O
    pool = M.agent_pool(ip, comp)
    objs, names = [], []
    for name, a in pool.items():
        if name in C.THEORETICAL:
            continue
        tgt = ANTIGEN_AGENTS.get(name, getattr(a, "antigen_targets", ()) or ())
        if tgt and all(t in absent for t in tgt):
            continue
        if tgt and any(t in absent for t in tgt):
            a = replace(a, antigen_targets=tuple(t for t in tgt if t not in absent))
        if SV.death_probability([name]) > SV.DEATH_CAP_DEFAULT:
            continue
        objs.append(a)
        names.append(name)
    r = O.chance_constrained(ip, names, level=level, site=comp, clonal=clonal, end=end, agent_objs=objs)
    if not r.get("closed", False) and "doses" not in r:
        return {"absent": list(absent), "resolved_margin": None, "programme": {}, "verdict": None,
                "status": r.get("status", "infeasible")}
    chosen = {n: round(float(d), 4) for n, d in r["doses"].items() if d > 1e-6}
    picked = [a for a in objs if a.name in chosen]
    v = _verdict_objs(ip, comp, [replace(a, potency=a.potency * chosen[a.name]) for a in picked], clonal=clonal, end=end)
    return {"absent": list(absent), "resolved_margin": round(float(r["worst_margin"]), 4), "programme": chosen,
            "verdict": v, "death": round(SV.death_probability(list(chosen)), 4)}


def _verdict(ip: str, comp: str, names, *, clonal: bool, end: str = "high") -> dict:
    names = list(names)
    t = RT.table(ip, names, site=comp, clonal=clonal, end=end, tox_scale=C.scale_vector(_ratios(ip, comp), names))
    return {"closes": t["closes"], "worst_margin": t["worst_margin"], "open": t["counts"][RT.OPEN],
            "death": round(SV.death_probability(list(names)), 4), "n_agents": len(names)}


def both_ways(ip: str, comp: str = SYSTEMIC, *, clonal: bool = True, end: str = "high") -> list:
    """Every condition that used to be a gate, graded on BOTH branches. Each row carries the prior interval for the branch in
    which the condition holds, and the verdict computed with the gated agents present and with them removed."""
    out = []
    for cond, spec in PRIORS.items():
        if spec["lineage"] not in (ip, "both"):
            continue
        drop = tuple(d for d in spec["drop"] if d in S.REPORTED_PROGRAMME[(ip, comp)])
        if spec["lineage"] == "both":                      # TP53: the branches are the two strata, not two programmes
            held = _verdict(ip, comp, _programme(ip, comp), clonal=True, end=end)
            notheld = _verdict(ip, comp, _programme(ip, comp), clonal=False, end=end)
        else:
            held = _verdict(ip, comp, _programme(ip, comp), clonal=clonal, end=end)
            notheld = _verdict(ip, comp, _programme(ip, comp, drop), clonal=clonal, end=end) if drop else dict(held, note="no agent in this programme depends on it")
        out.append({"condition": cond, "prior_holds": spec["bounds"], "agents_removed_if_not": list(drop),
                    "verdict_if_holds": held, "verdict_if_not": notheld, "basis": spec["basis"]})
    return out


def ungated_verdict(ip: str, comp: str = SYSTEMIC, *, clonal: bool = True, end: str = "high", n: int = 4000,
                    seed: int = 20261231) -> dict:
    """The verdict with NO condition assumed: every gated condition is drawn from its prior jointly, the programme is rebuilt
    with whatever agents that draw leaves available, and the share of the prior in which closure holds is reported. The
    conditions are drawn INDEPENDENTLY except CD5 and CD7, which are drawn with the same uniform so that antigen loss is not
    credited as two independent chances of being fine -- the conservative reading, since co-expression is the usual finding."""
    rng = np.random.default_rng(seed)
    conds = [c for c, s in PRIORS.items() if s["lineage"] == ip]
    if not conds:
        conds = []
    u_shared = rng.uniform(size=n)                                   # drives the antigen conditions together
    cache, closed, margins, missing = {}, 0, [], {}
    for i in range(n):
        drop = []
        for c in conds:
            s = PRIORS[c]
            lo, hi = s["bounds"]
            p = rng.uniform(lo, hi)
            u = u_shared[i] if "present on the tumour" in c else rng.uniform()
            if u > p:
                drop.extend(d for d in s["drop"] if d in S.REPORTED_PROGRAMME[(ip, comp)])
                missing[c] = missing.get(c, 0) + 1
        key = tuple(sorted(set(drop)))
        if key not in cache:
            cache[key] = _verdict(ip, comp, _programme(ip, comp, key), clonal=clonal, end=end)
        v = cache[key]
        closed += bool(v["closes"])
        margins.append(v["worst_margin"])
    return {"lineage": ip, "site": "brain" if comp == CNS else "body", "TP53 clonal": clonal, "draws": n,
            "share_of_the_prior_that_closes": round(closed / n, 4),
            "worst_margin_over_the_prior": round(float(np.min(margins)), 4),
            "median_margin": round(float(np.median(margins)), 4),
            "share_each_condition_absent": {k: round(v / n, 3) for k, v in missing.items()},
            "branches": {("none" if not k else "; ".join(k)): v for k, v in cache.items()}}


#: The antigen-absent branch is not closed by anything in the catalogue (section M.46). These are the classes searched for a
#: rescue, across mechanism, delivery and construct as the project's standing instruction requires, each with why it does or
#: does not answer the FOUR routes that stay open there (T-cell exhaustion, antigen-presentation loss, dCK loss, ALDH).
RESCUE_CLASSES = {
    "glutaminase inhibition (CB-839 / telaglenastat)": {
        "answers": True,
        "why": "A metabolic DEPENDENCY, so it is neither T-cell-mediated (survives exhaustion and antigen-presentation loss) "
               "nor nucleoside- or alkylator-activated (survives dCK loss and ALDH). Canine anchor: glutaminase is "
               "significantly higher in three canine large-cell alimentary T-cell lymphoma lines than in PBMCs, and CB-839 "
               "suppressed proliferation dose-dependently with G0/G1 arrest and apoptosis in 2 of 3, with glutamine "
               "accumulation and TCA depletion on metabolomics (PMID 40988645, doi 10.1002/vms3.70601). INDIRECT "
               "presentation: alimentary, not high-grade nodal. No kill RATE: growth suppression in a line is not a kill per "
               "day, so the rate is swept here and is NOT entered in the catalogue.",
    },
    "HDAC inhibition (romidepsin, belinostat)": {
        "answers": True,
        "why": "Cell-intrinsic and licensed in humans for peripheral T-cell lymphoma, so it is on none of the four open "
               "routes. No canine kill rate; swept, not catalogued.",
    },
    "PI3K-delta/gamma inhibition (duvelisib)": {
        "answers": True,
        "why": "Licensed, PTCL activity, cell-intrinsic. The catalogue already carries a PI3K_PARALLEL axis, so this is a dose "
               "and schedule question on an existing axis rather than a new one.",
    },
    "antifolate (pralatrexate)": {
        "answers": False,
        "why": "Licensed for PTCL and cell-intrinsic, but this record already carries reduced-folate-carrier promoter "
               "methylation as a resistance route (PMID 15327516), so it arrives with its own escape and does not close a "
               "route that is open because every agent present has one.",
    },
    "a third antigen (TRBC1-directed or CD30-directed CAR-T or ADC)": {
        "answers": False,
        "why": "Clinical-stage in humans and genuinely buildable, but it is antigen-directed, so it MOVES the condition "
               "rather than removing it: a dog without CD5 and CD7 may equally be without CD30, and the branch would be "
               "stated over a third antigen. Carried as a real option for the CD5-or-CD7-absent dog, not as a rescue for "
               "the rule that nothing is gated on a test.",
    },
    "NK-cell or gamma-delta effector product": {
        "answers": True,
        "settled_in": "M.89 (2027-01-01); this entry previously read False and the reason was INVERTED",
        "why": "CORRECTED. The old reason -- 'still defeated by antigen-presentation loss on the record\'s own coverage "
               "rule' -- applied a coverage rule mechanically to the one class for which its DIRECTION IS REVERSED. NK "
               "cells are not defeated by MHC class I loss, they are LICENSED by it (missing-self). Loss or mismatch of "
               "MHC-I is sufficient to trigger NK-mediated rejection of RESTING LYMPHOCYTES in vivo, this disease\'s own "
               "cell type and state (PMID 15162434, from the group that formulated the hypothesis); MHC-I expression "
               "determines whether HAEMATOPOIETIC PROGENITORS are NK targets, with b2m-deficient marrow progenitors far "
               "more susceptible and CFU proliferation almost abolished (PMID 9413748), which speaks to E5, the lineage "
               "that stops both B-cell programmes. Corroborated from the other side: builders of HLA-I/II-knockout "
               "universal CAR-T had to engineer IN an NK inhibitory ligand because rejection from loss of self-recognition "
               "is unresolved (PMID 39856752). So this class covers BOTH lineages the best antigen-free programme cannot "
               "clear -- antigen-presentation loss, and exhaustion, which the old entry already conceded it is not bound "
               "by. Exists in dogs: two first-in-dog trials, autologous and allogeneic, CD3-NKp46+ product from "
               "unmanipulated PBMCs, no serious adverse events (PMID 38631708); 19-fold expansion and 259e6 cells, with "
               "radiotherapy raising cytotoxicity to ~80% at E:T>=10:1 and increasing tumour homing (PMID 29254507), and "
               "radiation is already an antigen-free agent in this catalogue. NO CANINE KILL RATE AGAINST LYMPHOMA EXISTS "
               "(the dog trials are osteosarcoma and melanoma), so NO RATE IS CATALOGUED: a graded transfer or outcome "
               "calibration with a written direction, then a sweep, then a verdict. Tier NEAR-FUTURE.",
    },
}


def required_rescue_kill(ip: str, comp: str = SYSTEMIC, *, clonal: bool = True, end: str = "high",
                         grid=np.arange(0.0, 0.16, 0.005), n_agents: int = 1) -> dict:
    """How strong an antigen-independent, non-nucleoside, non-alkylator agent would have to be to close the branch where the
    construct's antigens are all absent. A synthetic agent (or `n_agents` of them, each at the same rate) is added on a
    metabolic-dependency footing -- no antigen targets, not division-gated, full systemic access -- and its kill rate is
    swept. The answer is a THRESHOLD, not a claim that such an agent exists at that rate: `RESCUE_CLASSES` says which real
    classes sit on this footing and that none of them has a canine kill rate."""
    from dataclasses import replace
    absent = tuple(dict.fromkeys(a for ag in ANTIGEN_AGENTS for a in ANTIGEN_AGENTS[ag]))
    base = _objects(ip, comp, _programme(ip, comp), absent=absent)
    pool = M.agent_pool(ip, comp)
    template = next(a for a in pool.values() if not getattr(a, "antigen_targets", ()) and not a.division_gated)
    # The rescue agent is charged the TOXICITY of the template -- an existing non-antigen agent of this lineage -- rather
    # than none at all: the engine raises on an agent with no profile, because a missing profile makes any programme
    # containing it tolerable for free. The threshold below is therefore a kill requirement at a REAL organ load, not a free
    # addition, and `RESCUE_CLASSES` names what would have to carry it.
    from .core import lymphoma_toxicity as TOX
    TOX._load_profiles()
    prof = TOX.profile_for(template.name)
    rows = []
    for k in grid:
        for i in range(n_agents):
            TOX.PROFILES["rescue agent %d (swept, antigen-independent)" % (i + 1)] = prof
        extra = [replace(template, name="rescue agent %d (swept, antigen-independent)" % (i + 1), potency=float(k),
                         antigen_targets=(), division_gated=False, vulnerable_to=frozenset())
                 for i in range(n_agents)]
        v = _verdict_objs(ip, comp, base + extra, clonal=clonal, end=end)
        rows.append((round(float(k), 4), v["closes"], v["worst_margin"]))
        if v["closes"]:
            break
    closes = [r for r in rows if r[1]]
    return {"lineage": ip, "site": "brain" if comp == CNS else "body", "antigens_absent": list(absent),
            "n_rescue_agents": n_agents,
            "threshold_kill_per_day": closes[0][0] if closes else None,
            "best_margin_reached": rows[-1][2], "swept": rows}
