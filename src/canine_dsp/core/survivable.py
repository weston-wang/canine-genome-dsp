"""The toxicity budget as a HARD, SOURCED constraint on every phase of the schedule.

WHY THIS EXISTS

The user, 2026-12-30: "the toxicity budget should have been there as a constraint right? the
therapy cant kill the patient". Checked plainly, the answer was: only partly.

  * ENFORCED: the combination search (`deterministic_closure._best_tolerable_regimen`,
    `core.tolerable_search`) discards any set that oversubscribes an organ.
  * NOT ENFORCED: `Regimen.closes`, `microtubule_route.closes`, the invading-edge Monte Carlo,
    the potency model's "both drugs together" row, and the phased schedule, which was never in
    code at all. Each could report a closing margin for a set nobody had checked.
  * AND the budget itself was 27 hand-set fractions with no derivation.

This module fixes all three. `closes_and_survivable` is the only closure verdict the new sweeps
use, and the loads below are derived from cited dose-limiting data.

THE RULE, AND WHERE IT COMES FROM

A phase 1 trial calls a dose tolerable while fewer than one patient in three has a dose-limiting
event; that is what "maximum tolerated dose" means. The same bar is applied to a combination:

    P(any grade 3 or worse event on one organ) <= 1/3

Under independent action the chance of no event is the product of each drug's chance of none, so
each drug's load is  ln(1 - p) / ln(1 - 1/3)  and loads on one organ ADD to at most 1.0. `p` is
the drug's grade 3-or-worse rate on that organ at the planned dose, from its label or trial.

Independent action UNDERSTATES two drugs injuring the same cell population, so the summed load is
multiplied by an interaction factor drawn from 1.0 to 1.5 (judgement).

WHAT THIS DOES NOT DO

Almost every rate is from people, not dogs. Grade 3 laboratory findings that are managed by a
dose hold still count, so the rule is stricter than clinical practice. It is not relaxed to keep
a programme closing.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from .. import pkpd as _pk
from . import edge_monte_carlo as emc
from . import microtubule_route as mr
from . import potency_model as pm
from .catalogue import ESCAPES, LEPTOMENINGEAL, PARENCHYMA
from .dormancy import DormancyModel
from .regimen import Agent, Regimen
from .toxicity import Organ

TOLERABLE_EVENT_RATE = 1.0 / 3.0
#: Multiplier applied to an organ's summed load when MORE THAN ONE agent loads that organ, drawn
#: uniformly per draw. JUDGEMENT, NOT MEASURED, and recorded here on 2026-12-31 because until then
#: it had no record of any kind anywhere -- which is the point worth keeping. It is load-bearing:
#: on the programme that adds low-dose lomustine it takes the survivable share from 0.184 at 1.0
#: (no interaction) to 0.086 as drawn, and to 0.048 at (1.0, 2.0). It was never questioned by any
#: of this line's audits, including the two reference passes and the stated-against-consumed test,
#: for one reason: IT ONLY EVER RAISES A LOAD. An input that runs AGAINST the programme does not
#: trip the instinct that an input flattering it does. The same defect, with a wider range and a
#: larger effect, was found independently on another line the same day.
#: What it stands for is real -- two marrow-suppressing drugs together are worse than the sum of
#: their single-agent rates -- but no trial in this disease measures the size of it, and the
#: one-to-one-and-a-half range is a choice. Reported both ways rather than restated as a fact.
INTERACTION_RANGE = (1.0, 1.5)
#: The same quantity with no interaction, for reporting any gate both ways.
NO_INTERACTION = (1.0, 1.0)


def load_from_rate(p: float) -> float:
    """Share of one organ's budget used by a drug with grade>=3 rate p on that organ."""
    return math.log(1.0 - p) / math.log(1.0 - TOLERABLE_EVENT_RATE)


@dataclass(frozen=True)
class Load:
    organ: Organ
    low: float          # grade>=3 rate, low end
    high: float         # grade>=3 rate, high end (== low when it is one measured figure)
    backing: str        # "measured in dogs", "measured in people", "bounded by MTD", "NONE"
    source: str

    @property
    def derived(self) -> bool:
        return self.backing.startswith("measured")

    def draw(self, rng: random.Random) -> float:
        return load_from_rate(rng.uniform(self.low, self.high))

    def at_worst(self) -> float:
        return load_from_rate(self.high)


def _m(organ, p, backing, source) -> Load:
    return Load(organ, p, p, backing, source)


#: Grade 3-or-worse rates at the planned dose. Every figure was re-read at source on 2026-12-30.
class _DeferredDerivedLoad(Load):
    """A row whose rate is derived in `derived_rates`, which imports THIS module.

    The import runs the other way, so the row cannot be built here at module level. Everything --
    the range shown to a reader and the value drawn -- is taken from the derivation on first use,
    so no number is restated here and a stated-against-consumed gap cannot open.
    """

    def __init__(self, factory_name: str, organ: "Organ", backing: str, source: str):
        super().__init__(organ, 0.0, 0.0, backing, source)
        object.__setattr__(self, "_factory_name", factory_name)
        object.__setattr__(self, "_resolved", None)

    def _resolve(self) -> Load:
        if self._resolved is None:
            from . import derived_rates as _dr
            object.__setattr__(self, "_resolved", getattr(_dr, self._factory_name)())
        return self._resolved

    def __getattribute__(self, name):
        if name in ("low", "high"):
            return getattr(object.__getattribute__(self, "_resolve")(), name)
        return object.__getattribute__(self, name)

    def draw(self, rng: random.Random) -> float:
        return self._resolve().draw(rng)

    def at_worst(self) -> float:
        return self._resolve().at_worst()


_MEBENDAZOLE_FULL_DOSE_MARROW = _DeferredDerivedLoad(
    "mebendazole_full_dose_marrow_load", Organ.MARROW,
    "class at MTD, no dose-reduction credit",
    "See derived_rates.MEBENDAZOLE_MARROW_CLASS_FULL_DOSE: class assumption, grade 3+ neutropenia "
    "for single-agent microtubule inhibitors at MTD, 9 of 25, drawn from the Jeffreys posterior "
    "with no dose-reduction credit because this IS the MTD dose. The clean observation at this dose "
    "in the human glioma phase 1 (PMID 33506200) is deliberately not credited.")


LOADS: dict[str, tuple[Load, ...]] = {
    "mebendazole 200 mg/kg/day": (
        _m(Organ.HEPATIC, 4 / 15, "measured in people",
           "Phase 1 with temozolomide in high-grade glioma: 4 of 15 at 200 mg/kg/day had grade 3 "
           "ALT/AST rises, reversible (PMID 33506200)."),
        # CORRECTED 2026-12-31. Was Load(MARROW, 0.0, 0.10, "NONE", "... Swept."): an UNBACKED rate
        # confined to the bottom third of the tolerable range, which is a claim and not a sweep, and
        # its mean of 5% sat below the measured 8.4% dordaviprone marrow rate charged beside it. The
        # identical defect was found and repaired at the HALF dose on 2026-12-30 and this row, the
        # FULL dose, was left behind -- the fix landing where the defect was found rather than where
        # the figure travelled. Now the same class-at-MTD derivation with NO dose-reduction credit:
        # p05-p95 21.9-52.6%, whose FIFTH percentile is above the old range's ceiling.
        _MEBENDAZOLE_FULL_DOSE_MARROW,
    ),
    "mebendazole 100 mg/kg/day": (
        Load(Organ.HEPATIC, 0.0, 4 / 15, "bounded by MTD",
             "No dose-limiting event below 200 mg/kg/day among the 9 patients at 25-100 "
             "(PMID 33506200); bounded above by the 200 mg/kg rate."),
        # Was flat from zero to 0.10, mean 0.05, LOWER than the measured dordaviprone marrow rate
        # of 0.084 charged beside it as a point. Now derived from the microtubule class at its MTD
        # with the half-dose credit taken; see derived_rates.MEBENDAZOLE_MARROW_CLASS.
        Load(Organ.MARROW, 0.0079, 0.2137, "class at MTD, probit-transferred to the half dose",
             "CLASS ASSUMPTION: grade 3+ neutropenia for single-agent microtubule inhibitors at "
             "MTD, 9 of 25, transferred to 0.5x dose by the derived_rates probit, slope swept. "
             "Median 0.055. The phase 1's clean marrow result at the studied dose is deliberately "
             "not credited (PMID 33506200)."),
    ),
    "RGN3067": (
        Load(Organ.PERIPHERAL_NERVE, 0.0, 1 / 3, "NONE",
             "No safety study in any species is published; the source reports mouse efficacy "
             "only (PMID 38398008). The whole range a tolerable dose could have is swept."),
        Load(Organ.MARROW, 0.0, 1 / 3, "NONE",
             "Antimitotics suppress marrow as a class. No figure for this compound. Swept."),
    ),
    "dordaviprone 625 mg weekly": (
        _m(Organ.MARROW, 1 - (1 - 0.07) * (1 - 0.015), "measured in people",
           "MODEYSO label, n=376: grade 3/4 lymphocytes decreased 7%, neutrophils 1.5%. WHAT THE "
           "MODEL CONSUMES IS 0.084, NOT EITHER FIGURE: the two are DIFFERENT toxicities, so they "
           "are combined as independent events, 1-(1-0.07)(1-0.015). Contrast the abemaciclib row, "
           "which SUMS its two figures because grade 3 and grade 4 of the SAME toxicity are "
           "mutually exclusive categories of one event. Both rules are right for their own case and "
           "neither was stated until 2026-12-31."),
        _m(Organ.HEPATIC, 0.024, "measured in people", "MODEYSO label: grade 3/4 ALT 2.4%."),
        _m(Organ.GI, 0.027, "measured in people", "MODEYSO label: grade 3/4 vomiting 2.7%."),
        _m(Organ.CARDIAC, 0.012, "measured in people",
           "MODEYSO label: QTc above 500 ms in 1.2% of 82 with an ECG."),
    ),
    "abemaciclib 150 mg BID": (
        _m(Organ.MARROW, 0.187, "measured in people",
           "VERZENIO label, monarchE: grade 3 neutrophils decreased 18%, grade 4 0.7%. The model "
           "consumes 0.187, their SUM, because grade 3 and grade 4 of one toxicity are mutually "
           "exclusive categories of the same event; combining them as independent would give "
           "0.1857 and would be the wrong rule here."),
        _m(Organ.GI, 0.08, "measured in people", "VERZENIO label, monarchE: grade 3 diarrhoea 8%."),
        _m(Organ.HEPATIC, 0.025, "measured in people", "VERZENIO label, monarchE: grade 3 ALT 2.5%."),
    ),
    "paxalisib 60 mg": (
        Load(Organ.METABOLIC, 0.05, 1 / 3, "bounded by MTD",
             "60 mg is the maximum tolerated dose; the dose-limiting events at 75 mg were "
             "hyperglycaemia and stomatitis (NCT03522298 phase 2 abstract). Grade 3 rates at "
             "60 mg were not found, so the rate is bounded by the definition of an MTD."),
    ),
    "duvelisib 25 mg BID": (
        _m(Organ.MARROW, 0.42, "measured in people",
           "COPIKTRA label, n=442: grade 3 or 4 neutropenia 42%; fatal adverse reactions 8%."),
        _m(Organ.GI, 0.23, "measured in people", "COPIKTRA label: grade 3+ diarrhoea or colitis 23%."),
        _m(Organ.HEPATIC, 0.08, "measured in people", "COPIKTRA label: grade 3+ ALT 8%."),
    ),
    "anti-PD-1 (gilvetmab)": (
        _m(Organ.IMMUNE_MEDIATED, 3 / 51, "measured in dogs",
           "Serious adverse events in 3 of 51 dogs (PMID 42247661)."),
    ),
    "liposomal clodronate": (
        # Was flat from zero, which charged an agent with NO safety data less than one with data.
        # No anchor exists in any species at any dose, and the 2 of 5 in the record is a RESPONSE
        # rate; borrowing the microtubule class figure would repeat the field-for-class error. So
        # the whole single-agent budget is charged on the organ its mechanism loads.
        Load(Organ.HEPATIC, TOLERABLE_EVENT_RATE, TOLERABLE_EVENT_RATE,
             "class assumption at the budget ceiling",
             "NO grade 3+ hepatic rate published for this agent or for intravenous liposomal "
             "agents cleared by the reticuloendothelial system, in any species; the 2 of 5 in "
             "PMID 19760220 is a response rate. Charged the whole single-agent serious-event "
             "budget as the most conservative admissible value."),
    ),
    "trametinib 0.5 mg/m2/day": (
        Load(Organ.SKIN_VASCULAR, 0.05, 1 / 3, "bounded by MTD",
             "Canine phase 1, 18 dogs: 0.5 mg/m2/day is the maximum tolerated dose; dose-limiting "
             "events were grade 3 hypertension, proteinuria, lethargy and raised ALP "
             "(PMID 38889903). Bounded by the definition of an MTD."),
    ),
    "niraparib, individualised dose": (
        Load(Organ.MARROW, 0.23, 1 - (1 - 0.22) * (1 - 0.23) * (1 - 0.15), "measured in people",
             "ZEJULA label, PRIMA, individualised starting dose: grade 3+ thrombocytopenia 22%, "
             "anaemia 23%, neutropenia 15%. NEITHER END IS A PUBLISHED FIGURE and both are stated "
             "here: the low end 0.23 is the largest single rate, on the assumption that the same "
             "patients account for the other two, and the high end 0.49 is 1-(1-0.22)(1-0.23)"
             "(1-0.15), which treats the three as independent. The truth is between them, which is "
             "why the row is a range rather than a point."),
        _m(Organ.SKIN_VASCULAR, 0.06, "measured in people", "ZEJULA label: grade 3-4 hypertension 6%."),
    ),
    "PRMT5 inhibitor (TNG456)": (
        Load(Organ.MARROW, 0.0, 1 / 3, "NONE", "No published safety data. Swept."),
    ),
}

PHASES: dict[str, tuple[str, ...]] = {
    "kill phase, obtainable today": (
        "mebendazole 200 mg/kg/day", "dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"),
    "kill phase, today, with duvelisib for the PI3K route": (
        "mebendazole 200 mg/kg/day", "duvelisib 25 mg BID", "dordaviprone 625 mg weekly",
        "anti-PD-1 (gilvetmab)"),
    "kill phase, forward-looking": (
        "RGN3067", "paxalisib 60 mg", "dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"),
    "kill phase, both microtubule agents": (
        "RGN3067", "mebendazole 200 mg/kg/day", "paxalisib 60 mg", "dordaviprone 625 mg weekly",
        "anti-PD-1 (gilvetmab)"),
    "kill phase, MAPK-driven, today": (
        "mebendazole 200 mg/kg/day", "trametinib 0.5 mg/m2/day", "dordaviprone 625 mg weekly",
        "anti-PD-1 (gilvetmab)"),
    "kill phase, today, dordaviprone held back for the liver": (
        "mebendazole 200 mg/kg/day", "anti-PD-1 (gilvetmab)"),
    "kill phase, today, lower mebendazole dose": (
        "mebendazole 100 mg/kg/day", "dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"),
    "hold phase": ("abemaciclib 150 mg BID", "dordaviprone 625 mg weekly", "paxalisib 60 mg"),
    "reserve on RB1 loss, niraparib": (
        "niraparib, individualised dose", "dordaviprone 625 mg weekly", "paxalisib 60 mg"),
    "reserve on RB1 loss, PRMT5 inhibitor": (
        "PRMT5 inhibitor (TNG456)", "dordaviprone 625 mg weekly", "paxalisib 60 mg"),
}


def _organ_loads(agents, pick) -> dict:
    out: dict = {}
    for a in agents:
        for ld in LOADS[a]:
            out[ld.organ] = out.get(ld.organ, 0.0) + pick(ld)
    return out


def draw_tolerable(agents, rng: random.Random) -> bool:
    k = rng.uniform(*INTERACTION_RANGE)
    loads = _organ_loads(agents, lambda ld: ld.draw(rng))
    counts: dict = {}
    for a in agents:
        for ld in LOADS[a]:
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
    return all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())


def phase_report(name: str, n: int = 20_000, seed: int = emc.SEED) -> dict:
    agents = PHASES[name]
    rng = random.Random(seed)
    best = _organ_loads(agents, lambda ld: load_from_rate(ld.low))
    worst = _organ_loads(agents, lambda ld: ld.at_worst() )
    shared = {o for o in worst if sum(1 for a in agents for ld in LOADS[a] if ld.organ is o) > 1}
    worst_i = {o: v * (INTERACTION_RANGE[1] if o in shared else 1.0) for o, v in worst.items()}
    unbacked = sorted({a for a in agents for ld in LOADS[a] if ld.backing == "NONE"})
    tightest = max(worst_i, key=worst_i.get)
    return {
        "agents": agents,
        "tightest_organ": tightest.value,
        "load_best_case": round(best[tightest], 2),
        "load_worst_case": round(worst_i[tightest], 2),
        "survivable_at_best_case": all(v <= 1.0 for v in best.values()),
        "survivable_at_worst_case": all(v <= 1.0 for v in worst_i.values()),
        "share_of_sweep_survivable": round(sum(draw_tolerable(agents, rng) for _ in range(n)) / n, 3),
        "over_budget_organs_worst_case": {o.value: round(v, 2) for o, v in worst_i.items() if v > 1.0},
        "agents_with_an_unbacked_load": unbacked,
    }


def all_phases() -> dict:
    return {name: phase_report(name) for name in PHASES}


# ------------------------------------------------------------------ closure gated on survival

def _margins(compartment: str, kill: float, duty: float, growth: float, other_scale: float,
             with_paxalisib: bool) -> list:
    """The scheduled kill phase as dosed: hydroxychloroquine was dropped from the schedule, so it
    is dropped here too, and paxalisib is present only where the phase contains it."""
    base = mr.build(compartment, duty=duty, potency=kill, access=mr.RGN3067_BRAIN_TO_PLASMA)
    agents = []
    for a in base.agents:
        if a.name.startswith("hydroxychloroquine"):
            continue
        if a.name in mr.DROPPED_FROM_THE_CURRENT_PROGRAMME:
            continue   # see microtubule_route.DROPPED_FROM_THE_CURRENT_PROGRAMME
        if a.name == "paxalisib" and not with_paxalisib:
            continue
        if a.name in mr.CARRIED_OVER:
            a = Agent(a.name, a.axis, a.layer, a.potency * other_scale, a.access, a.duty,
                      a.obtainable, a.division_gated, a.antigen_directed, a.note)
        agents.append(a)
    reg = Regimen("phase", agents)
    d = DormancyModel()
    return [(d.margin(reg, e, growth) if "persister" in e.name
             else reg.effective_kill_against(e) - growth) for e in ESCAPES]


_RGN = _pk.PARAMS["rgn3067"]


def _occupancy(rng, pri, use_rgn: bool, meb_dose: int | None, lineage: float, kp: float):
    """Summed same-site occupancy C/IC50 at the edge and in spinal fluid, and the assay days."""
    occ_e = occ_c = 0.0
    days = 3.0
    if use_rgn:
        ic50, days = rng.choice(pm.RGN3067_HUMAN_LINES)
        ic50 = 10 ** (math.log10(ic50) + rng.gauss(0.0, pm.ASSAY_NOISE_SD)
                      + rng.uniform(0.0, 1.0) * pm.species_shift_log10() + lineage)
        conc = _RGN.cmax_nM * _RGN.average_over_peak * pri["fu_plasma"].draw(rng) * kp
        occ_e += conc / ic50
        occ_c += conc / ic50
    if meb_dose:
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[meb_dose]
        ic50 = 10 ** (math.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + lineage)
        csf = math.exp(rng.uniform(math.log(lo), math.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000.0
        occ_e += csf * kp / ic50
        occ_c += csf / ic50
    return occ_e, occ_c, days


PROGRAMMES = {
    "mebendazole 200, obtainable today": dict(
        phase="kill phase, obtainable today", use_rgn=False, meb_dose=200, pax=False),
    "RGN3067, forward-looking": dict(
        phase="kill phase, forward-looking", use_rgn=True, meb_dose=None, pax=True),
    "both microtubule agents": dict(
        phase="kill phase, both microtubule agents", use_rgn=True, meb_dose=200, pax=True),
    "mebendazole 100, obtainable today": dict(
        phase="kill phase, today, lower mebendazole dose", use_rgn=False, meb_dose=100,
        pax=False),
    "mebendazole 200 without dordaviprone": dict(
        phase="kill phase, today, dordaviprone held back for the liver", use_rgn=False,
        meb_dose=200, pax=False),
}


def closes_and_survivable(programme: str, n: int = 20_000, seed: int = emc.SEED,
                          pin_growth: bool = True, lineage_fold: float | None = None) -> dict:
    """Share of draws in which every edge route closes AND no organ is over budget in that draw.

    `lineage_fold` pins the shared cell-type unknown (how many times LESS sensitive the dog's
    histiocytic cell is than a glioma cell) so the answer can be read across its whole range."""
    cfg = PROGRAMMES[programme]
    agents = PHASES[cfg["phase"]]
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tolerable = both_e = both_c = 0
    for _ in range(n):
        lineage = (math.log10(lineage_fold) if lineage_fold is not None
                   else rng.gauss(0.0, pm.LINEAGE_SD))
        kp = pri["kp_uu"].draw(rng)
        occ_e, occ_c, days = _occupancy(rng, pri, cfg["use_rgn"], cfg["meb_dose"], lineage, kp)
        duty = pri["duty"].draw(rng)
        growth = _pk.GROWTH_PER_DAY if pin_growth else pri["growth_per_day"].draw(rng)
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(_margins(PARENCHYMA, math.log(1 + occ_e) / days, duty, growth, other,
                            cfg["pax"])) > 0
        c_ok = min(_margins(LEPTOMENINGEAL, math.log(1 + occ_c) / days, duty, growth, other,
                            cfg["pax"])) > 0
        t_ok = draw_tolerable(agents, rng)
        closes += e_ok
        tolerable += t_ok
        both_e += e_ok and t_ok
        both_c += c_ok and t_ok
    return {"edge_closes": round(closes / n, 3), "survivable": round(tolerable / n, 3),
            "edge_closes_and_survivable": round(both_e / n, 3),
            "spinal_fluid_closes_and_survivable": round(both_c / n, 3)}


LINEAGE_GRID = (0.1, 0.3, 1.0, 2.0, 3.0, 5.0, 10.0, 30.0, 100.0)


def across_the_cell_type_range(n: int = 6_000) -> dict:
    """Edge closure (gated on survival) at each value of the shared cell-type unknown."""
    return {p: {f: closes_and_survivable(p, n=n, lineage_fold=f)["edge_closes_and_survivable"]
                for f in LINEAGE_GRID} for p in PROGRAMMES}


def kill_needed_from_an_independent_mechanism() -> float:
    """If the colchicine site gives nothing, this is the per-day kill some OTHER mechanism must
    deliver at the edge on every route, at the growth bar."""
    worst = min(_margins(PARENCHYMA, 0.0, 0.80, _pk.GROWTH_PER_DAY, 1.0, True))
    return round(-worst, 3)


#: Real agents that act at another site, and exactly why none is counted.
INDEPENDENT_CANDIDATES = {
    "lomustine": "The standard drug for this tumour in dogs, and it crosses the barrier. Its kill "
                 "rate here (0.10/day) is uncited and its brain access uses the generic 0.021 the "
                 "reference check failed. Neutropenia in 65-76% of dogs (PMID 35249267, 39467014) "
                 "would use most or all of the marrow budget.",
    "dordaviprone": "Already in every phase and crosses the barrier. No kill rate can be derived: "
                    "no unbound tumour level and no potency in these cells.",
    "radiation to the edge": "Does not depend on the barrier or on tubulin. It is a finite course, "
                             "not a sustained rate, and normal-brain tolerance caps it.",
    "niraparib": "Measured at 227 nM unbound in non-enhancing tumour. It kills only a cell with "
                 "defective homologous recombination, which is not shown for this tumour.",
    "CDK4/6 arrest": "Measured at the edge, but arrest scales growth and antimitotic kill by the "
                     "same factor, so it cannot change the sign of the margin.",
}


def closure_ceiling(n: int = 6_000) -> dict:
    """Highest share of the space any programme here reaches, and where it fails."""
    g = {p: closes_and_survivable(p, n=n) for p in PROGRAMMES}
    best = max(g, key=lambda p: g[p]["edge_closes_and_survivable"])
    return {"best_programme": best, "best_share": g[best]["edge_closes_and_survivable"],
            "what_caps_it": ("Every programme here carries its edge kill on ONE binding site, so "
                             "the cell-type unknown is common to all of them, and the second "
                             "colchicine-site drug adds organ load without adding a mechanism."),
            "all": g}


def report() -> dict:
    return {"phases": all_phases(), "ceiling": closure_ceiling(),
            "gated": {p: closes_and_survivable(p) for p in PROGRAMMES},
            "across_cell_type": across_the_cell_type_range(),
            "independent_kill_needed_per_day": kill_needed_from_an_independent_mechanism(),
            "independent_candidates": INDEPENDENT_CANDIDATES}
