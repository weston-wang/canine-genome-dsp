"""Deriving a grade 3+ event rate at a REDUCED dose instead of sweeping it flat.

Section 0f ended with all three programmes capped by the same thing: no published event rate at
the dose that would actually be used, so the toxicity load was swept uniformly from zero to the
full-dose rate. That sweep throws away real information. An event rate at half dose is not
independent of the rate at full dose; it is the same tolerance distribution read at a lower
exposure. Wes's rule applies to it like any other bounded unknown: model it, do not flatten it.

THE MODEL. Toxicity of this kind is a threshold phenomenon: a patient has a tolerance, the dose
delivers an exposure, and the event happens when exposure exceeds tolerance. If tolerance is
log-normal across patients, the observed rate as a function of dose is a probit on log dose:

    p(d) = Phi( Phi^-1(p_ref) + beta * log2(d / d_ref) )

`beta` is the probit slope per doubling of dose, and it is the only thing that has to be assumed.
It is bounded on both sides by what dose-finding trials look like: if beta were much below 0.5,
halving a dose would barely change the rate and dose reduction would not be the standard response
to toxicity; if it were much above 2.0, a single dose level would separate no-events from
all-events and escalation designs could not find an MTD. It is swept over 0.5 to 2.0, and the
sensitivity to that range is reported rather than hidden.

The reference rate itself is not a point either. It is a Beta posterior over the actual trial
numerator and denominator, Jeffreys prior, so a 4-of-15 observation carries its own width.

WHAT THIS DOES NOT DO. It does not invent a rate where there is no anchor at any dose. For an
agent that has never been dosed in any species there is no p_ref, and the honest substitute is the
rate its CLASS shows at the dose level it would be used at, which is a worse assumption and is
labelled as one.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from statistics import NormalDist

from . import survivable as sv
from .toxicity import Organ

_N = NormalDist()

#: Probit slope per doubling of dose. Judgement, bounded by what dose-finding designs imply.
BETA_RANGE = (0.5, 2.0)


def rate_at_dose(p_ref: float, dose_ratio: float, beta: float) -> float:
    """Grade 3+ rate at `dose_ratio` times the reference dose."""
    if not 0.0 < p_ref < 1.0:
        raise ValueError("p_ref must be a probability strictly between 0 and 1")
    if dose_ratio <= 0:
        raise ValueError("dose_ratio must be positive")
    return _N.cdf(_N.inv_cdf(p_ref) + beta * math.log2(dose_ratio))


def _beta_draw(rng: random.Random, successes: float, failures: float) -> float:
    """Beta(successes, failures) by two gammas, Jeffreys prior added by the caller."""
    a = rng.gammavariate(successes, 1.0)
    b = rng.gammavariate(failures, 1.0)
    return a / (a + b)


@dataclass(frozen=True)
class DerivedRate:
    """A grade 3+ rate at a reduced dose, derived from the rate at a dose that was studied."""

    agent: str
    organ: Organ
    numerator: int
    denominator: int
    dose_ratio: float
    source: str
    #: Dogs or patients observed at the REDUCED dose with no dose-limiting event. Weak evidence,
    #: carried as a likelihood rather than ignored.
    reduced_dose_clean: int = 0

    def draw(self, rng: random.Random) -> float:
        p_ref = _beta_draw(rng, self.numerator + 0.5, self.denominator - self.numerator + 0.5)
        beta = rng.uniform(*BETA_RANGE)
        return rate_at_dose(p_ref, self.dose_ratio, beta)

    def weight(self, p: float) -> float:
        """Likelihood of the clean observations at the reduced dose, for importance weighting."""
        return (1.0 - p) ** self.reduced_dose_clean

    def summary(self, n: int = 20_000, seed: int = 11) -> dict:
        rng = random.Random(seed)
        draws, weights = [], []
        for _ in range(n):
            p = self.draw(rng)
            draws.append(p)
            weights.append(self.weight(p))
        order = sorted(range(n), key=draws.__getitem__)
        total = sum(weights)
        acc, out = 0.0, {}
        for q in (0.05, 0.5, 0.95):
            target = q * total
            for i in order[len(out) and 0 or 0:]:
                pass
            acc = 0.0
            for i in order:
                acc += weights[i]
                if acc >= target:
                    out[q] = draws[i]
                    break
        flat_hi = self.numerator / self.denominator
        return {
            "agent": self.agent,
            "organ": self.organ.value,
            "rate_at_the_studied_dose": round(flat_hi, 3),
            "derived_p05": round(out[0.05], 4),
            "derived_median": round(out[0.5], 4),
            "derived_p95": round(out[0.95], 4),
            "what_the_flat_sweep_assumed": f"uniform(0, {flat_hi:.3f})",
            "flat_sweep_mean": round(flat_hi / 2, 4),
        }

    def loads(self, n: int = 20_000, seed: int = 11) -> sv.Load:
        """The derived rate expressed as a toxicity load for the survivability gate."""
        s = self.summary(n, seed)
        # Load stores RATES and converts on draw, so the percentiles go in as rates.
        return sv.Load(
            self.organ,
            s["derived_p05"],
            s["derived_p95"],
            "derived from the rate at the studied dose",
            f"{self.source}. Probit on log dose at {self.dose_ratio:.2f}x the studied dose, "
            f"slope swept {BETA_RANGE[0]} to {BETA_RANGE[1]} per doubling; reference rate a Beta "
            f"posterior on {self.numerator}/{self.denominator}. Median {s['derived_median']:.3f} "
            f"against {s['rate_at_the_studied_dose']:.3f} at the studied dose.",
        )


#: Mebendazole liver at 100 mg/kg/day, derived from 200 mg/kg/day.
MEBENDAZOLE_LIVER = DerivedRate(
    agent="mebendazole 100 mg/kg/day",
    organ=Organ.HEPATIC,
    numerator=4,
    denominator=15,
    dose_ratio=0.5,
    source="4 of 15 patients had grade 3 hepatotoxicity at 200 mg/kg/day in the human glioma "
           "phase 1 (PMID 33506200)",
)

#: Lomustine marrow at 45 mg/m2, derived from the full canine dose, with the one brain-site dog
#: that needed no dose reduction for 278 days carried as a likelihood.
LOMUSTINE_MARROW = DerivedRate(
    agent="lomustine 45 mg/m2",
    organ=Organ.MARROW,
    numerator=13,
    denominator=20,
    dose_ratio=45.0 / 75.0,
    source="65% neutropenia at 60 to 90 mg/m2 in dogs (PMID 35249267), taken as 13 of 20",
    reduced_dose_clean=1,
)

#: RGN3067 marrow. There is NO anchor at any dose in any species, so this is a class assumption
#: and is marked as one: single-agent microtubule inhibitors dosed to their MTD.
RGN3067_MARROW_CLASS = DerivedRate(
    agent="RGN3067-class agent",
    organ=Organ.MARROW,
    numerator=9,
    denominator=25,
    dose_ratio=1.0,
    source="CLASS ASSUMPTION, not a measurement: grade 3+ neutropenia for single-agent "
           "microtubule inhibitors at MTD, taken as 9 of 25. No dose is specified for this agent, "
           "so the dose ratio is 1.0 and no reduction credit is taken",
)

#: Mebendazole MARROW at 100 mg/kg/day. The old entry swept this FLAT FROM ZERO to 10%, mean 5%,
#: which is lower than the MEASURED dordaviprone marrow rate of 8.4% charged beside it as a point --
#: so the agent with no marrow data was charged less than the agent with data. That is the generous
#: prior this project's standing rule forbids. Derived here from the class at its MTD, and labelled.
MEBENDAZOLE_MARROW_CLASS = DerivedRate(
    agent="mebendazole 100 mg/kg/day",
    organ=Organ.MARROW,
    numerator=9,
    denominator=25,
    dose_ratio=0.5,
    source="CLASS ASSUMPTION, not a measurement: grade 3+ neutropenia for single-agent microtubule "
           "inhibitors at MTD, taken as 9 of 25, the same class figure the RGN3067 row uses. Unlike "
           "that row the dose IS specified, so the probit takes the half-dose credit. The human "
           "glioma phase 1 reported no grade 3 marrow events at 200 mg/kg (PMID 33506200); that "
           "clean observation is deliberately NOT credited here, which leaves the charge "
           "conservative rather than tuned to the result",
)

#: Mebendazole MARROW at the FULL 200 mg/kg/day dose, added 2026-12-31. THE CORRECTION ABOVE WAS
#: MADE AT THE HALF DOSE AND LEFT THE FULL-DOSE ROW BEHIND: that row still swept the same unbacked
#: 0 to 10% range, mean 5%, below the measured 8.4% dordaviprone marrow rate charged beside it, at
#: the HIGHER dose, where the charge can only be worse. This line's own recurring lesson, for the
#: fifth time: a fix lands where the defect was FOUND, not where the figure TRAVELLED. Same class
#: anchor, dose_ratio 1.0, so NO half-dose credit is taken.
MEBENDAZOLE_MARROW_CLASS_FULL_DOSE = DerivedRate(
    agent="mebendazole 200 mg/kg/day",
    organ=Organ.MARROW,
    numerator=9,
    denominator=25,
    dose_ratio=1.0,
    source="CLASS ASSUMPTION, not a measurement: grade 3+ neutropenia for single-agent microtubule "
           "inhibitors at MTD, 9 of 25, the same class figure the RGN3067 and half-dose mebendazole "
           "rows use. This is the MTD dose itself, so there is no dose-reduction credit to take and "
           "the probit reduces to the reference posterior. The human glioma phase 1 reported no "
           "grade 3 marrow event at this dose (PMID 33506200) and that clean observation is "
           "deliberately NOT credited, for the same reason as the half-dose row",
)


def mebendazole_full_dose_marrow_load() -> "DerivedLoad":
    return DerivedLoad(MEBENDAZOLE_MARROW_CLASS_FULL_DOSE,
                       MEBENDAZOLE_MARROW_CLASS_FULL_DOSE.source,
                       backing="class at MTD, no dose-reduction credit")


#: Liposomal clodronate HEPATIC. Same flat-from-zero defect as the row above, and no anchor at all:
#: the 2 of 5 figure in the record is a RESPONSE rate, not a toxicity rate, and a PubMed search in
#: English found no grade 3+ hepatic rate for this agent or for intravenous liposomal agents cleared
#: by the reticuloendothelial system in any species. There is therefore no class-at-MTD figure to
#: borrow, and borrowing the microtubule class figure would repeat the field-for-class error that
#: section 0q reports. So the agent is charged the WHOLE single-agent budget on the organ its
#: mechanism loads, which is the most conservative admissible value and cannot be called generous.
#: If the programme still passes, the unknown never mattered; if it does not, the agent needs an
#: anchor or must come out.
CLODRONATE_HEPATIC_CEILING_RATE = sv.TOLERABLE_EVENT_RATE


def clodronate_hepatic_load() -> sv.Load:
    return sv.Load(
        Organ.HEPATIC, CLODRONATE_HEPATIC_CEILING_RATE, CLODRONATE_HEPATIC_CEILING_RATE,
        "class assumption at the budget ceiling",
        "NO ANCHOR IN ANY SPECIES AT ANY DOSE for grade 3+ hepatic events with this agent or its "
        "delivery class, and the 2 of 5 in the record is a response rate. Charged the whole "
        "single-agent serious-event budget on the organ its mechanism loads, as the most "
        "conservative admissible value, rather than swept flat from zero.")


class DerivedLoad(sv.Load):
    """A `Load` whose draw comes from a `DerivedRate` instead of a flat range.

    WHY THIS EXISTS. The derivations above were built on 2026-12-30 and then consumed by ONE
    caller, `regate`, which swaps them in for a comparison. Every other caller -- the site
    verdicts, the buildable programmes, the ceiling attribution -- kept drawing the flat range the
    derivation replaced. That is the same fault this project keeps finding in its own citations: a
    fix lands where the defect was found and not where the figure travelled. Making the load
    itself derived puts it in front of every caller at once, so the flat range cannot be read by
    something nobody thought to look at.
    """

    def __init__(self, rate: DerivedRate, source: str,
                 backing: str = "derived from a measured rate at another dose"):
        s = rate.summary()
        lo, hi = s["derived_p05"], s["derived_p95"]
        super().__init__(rate.organ, lo, hi, backing, source)
        object.__setattr__(self, "_rate", rate)

    def draw(self, rng: random.Random) -> float:
        return sv.load_from_rate(min(self._rate.draw(rng), 0.999))


DERIVED = (MEBENDAZOLE_LIVER, LOMUSTINE_MARROW, RGN3067_MARROW_CLASS, MEBENDAZOLE_MARROW_CLASS,
           MEBENDAZOLE_MARROW_CLASS_FULL_DOSE)


def table(n: int = 20_000) -> list[dict]:
    return [d.summary(n) for d in DERIVED]


def slope_sensitivity(d: DerivedRate, n: int = 8_000) -> dict:
    """How much of the answer is the assumed slope."""
    out = {}
    for lo, hi in ((0.5, 0.5), (1.0, 1.0), (2.0, 2.0), BETA_RANGE):
        rng = random.Random(23)
        vals = []
        for _ in range(n):
            p_ref = _beta_draw(rng, d.numerator + 0.5, d.denominator - d.numerator + 0.5)
            vals.append(rate_at_dose(p_ref, d.dose_ratio, rng.uniform(lo, hi)))
        vals.sort()
        out[f"beta {lo} to {hi}" if lo != hi else f"beta {lo}"] = round(vals[n // 2], 4)
    return out


def regate(programme: str, n: int = 6_000, seed: int = 7) -> dict:
    """Re-run a programme's toxicity gate with the derived loads in place of the flat sweeps.

    Returns both numbers so the change is visible, and reports which organ now binds.
    """
    from . import independent_mechanism as im
    from . import buildable as bl

    swapped = {d.agent: d.loads() for d in DERIVED}
    base = {
        "kill phase, today, lower mebendazole dose": (
            ["mebendazole 100 mg/kg/day", "dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)",
             ], True),
        "kill phase, forward-looking": (
            ["RGN3067-class agent", "dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)",
             ], True),
        "kill phase, today, plus low-dose lomustine": (
            ["mebendazole 100 mg/kg/day", "lomustine 45 mg/m2", "dordaviprone 625 mg weekly",
             "anti-PD-1 (gilvetmab)", ], True),
        "kill phase, low-dose lomustine in place of mebendazole": (
            ["lomustine 45 mg/m2", "dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)",
             ], True),
    }
    if programme not in base:
        raise KeyError(f"unknown programme: {sorted(base)}")
    agents, with_marizomib = base[programme]

    def run(use_derived: bool) -> tuple[float, dict]:
        rng = random.Random(seed)
        ok = 0
        blame: dict[str, int] = {}
        for _ in range(n):
            k = rng.uniform(*sv.INTERACTION_RANGE)
            loads: dict = {}
            counts: dict = {}
            src: list = []
            for a in agents:
                existing = list(sv.LOADS.get(
                    a, bl.LOW_DOSE_LOMUSTINE_LOADS if a == "lomustine 45 mg/m2" else ()))
                if use_derived and a in swapped:
                    new = swapped[a]
                    # Swap only the organ the derivation covers; the agent's other organs keep
                    # whatever backing they already had.
                    existing = [ld for ld in existing if ld.organ is not new.organ] + [new]
                src.extend(existing)
            if with_marizomib:
                src.extend(im.MARIZOMIB_LOADS)
            for ld in src:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
            over = [o for o, v in loads.items() if v * (k if counts[o] > 1 else 1.0) > 1.0]
            if over:
                for o in over:
                    blame[o.value] = blame.get(o.value, 0) + 1
            else:
                ok += 1
        return ok / n, {o: round(c / n, 3) for o, c in
                        sorted(blame.items(), key=lambda kv: -kv[1])}

    flat, flat_blame = run(False)
    derived, derived_blame = run(True)
    return {
        "programme": programme,
        "survivable_with_flat_sweeps": round(flat, 3),
        "survivable_with_derived_rates": round(derived, 3),
        "what_binds_now": derived_blame,
        "what_bound_before": flat_blame,
    }


PROGRAMMES_TO_REGATE = (
    "kill phase, today, lower mebendazole dose",
    "kill phase, forward-looking",
    "kill phase, today, plus low-dose lomustine",
    "kill phase, low-dose lomustine in place of mebendazole",
)


def best_programme_joint(n: int = 8_000, seed: int = 7, derived: bool = True) -> dict:
    """Both gates together for the best obtainable-today programme, with the derived liver rate."""
    import math as _m
    from . import buildable as bl
    from . import edge_monte_carlo as emc
    from . import independent_mechanism as im
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from .catalogue import PARENCHYMA
    from . import catalogue as _cat

    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    liver = MEBENDAZOLE_LIVER.loads()
    closes = tol = both = 0
    for _ in range(n):
        kp = pri["kp_uu"].draw(rng)
        kill = pulsed.draw_kill_rate("weekly, every week of the cycle", rng) * kp
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
        ic50 = 10 ** (_m.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, pm.LINEAGE_SD))
        csf = _m.exp(rng.uniform(_m.log(lo), _m.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000
        kill += _m.log(1 + csf * kp / ic50) / 3.0
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(bl._margins(PARENCHYMA, kill, 0.0, _cat.GROWTH_PER_DAY, other)) > 0
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        src: list = []
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"):
            src.extend(sv.LOADS[a])
        meb = list(sv.LOADS["mebendazole 100 mg/kg/day"])
        if derived:
            meb = [ld for ld in meb if ld.organ is not liver.organ] + [liver]
        src.extend(meb)
        src.extend(im.MARIZOMIB_LOADS)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
    return {"derived_liver_rate": derived, "edge_closes": round(closes / n, 3),
            "survivable": round(tol / n, 3), "closes_and_survivable": round(both / n, 3)}
