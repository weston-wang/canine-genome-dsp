"""Section M.56. The CAR-T kill is a BOUNDED UNKNOWN, so it gets a prior and a sweep, not a chosen number.

Section M.55 found that the record says 0.12/day and the optimiser uses 0.35/day, and that all four closures depend on
the higher figure. The reflex is to ask which number to use. That is the wrong question and the user has ruled it out:
*"when i hear measurement, to me that means finite outcomes which should be just a computational model and monte carlo"*,
and a bounded unknown gets a stated prior swept over the joint space with the dominant unknown named. A single number
chosen by anyone, including the user, is the thing that rule exists to prevent.

**The prior is justified by what is known about CAR-T transfer into the dog, not by the human model's own spread.** That
distinction matters: 0.12 / 0.35 / 1.1 are the low, central and high of Kimmel 2021 (PMID 33757357), a model of HUMAN
CAR-T kinetics. Reading its spread as the dog's uncertainty assumes the transfer is unbiased, and the canine evidence says
it is not:

- The group running the dog trials states it plainly in 2026: *"To date, the expansion, persistence, and activity of CAR
  T cells in dogs have been LIMITED"* (Lenz et al., PMID 42969556, doi 10.1093/jvimsj/aalag283).
- The first-in-dog CAR-T failed on PERSISTENCE rather than on checkpoint drag (Goodman 2026,
  doi 10.1016/j.ymthe.2025.12.010), which this line had already identified as the real canine risk.
- A canine-specific CD19 antibody and CAR construct exist and express, but only in a Jurkat line -- construct
  feasibility, not efficacy (PMID 41847725, doi 10.1111/vco.70061).

So the transfer fraction is bounded ABOVE by 1.0 (the dog does no better than the human model's central case) and the mass
sits low. The lower bound is 0.34, which is 0.12/0.35: the human model's own low end, reached in the dog only if the dog
is as good as the worst human case. A Beta(2, 4) on [0.34, 1.0] puts its mode near 0.5 and about three quarters of its
mass below 0.75, which matches "limited to date" without asserting a number.

**There is a stated path upward, which is what keeps the agent near-future rather than theoretical:** lymphodepletion
before infusion. Bendamustine at up to 90 mg/m2 in 11 dogs with relapsed lymphoma took peripheral lymphocytes from a
median of 880 to 310 cells/uL with no dose-limiting toxicity, and 8 of 11 dogs had a short-term fall in nodal burden
(PMID 42969556). That is a mechanism for the persistence failure, measured in the right species, and it is why the
persistence term is swept JOINTLY rather than held fixed.

**Until the sweep says otherwise the record's 0.12/day is the figure in force**, because the generous value is the one
that has to earn its place.

THE RESULT, reported as a function of the assumptions and not as a new central figure, at persistence 0.4 (the human
CNS-trial duty this line already uses):

| programme | the kill at which it crosses zero | share of the transfer prior above that |
|---|---|---|
| B-cell body | 0.150 /day | **0.87** |
| T-cell body | 0.150 /day | **0.87** |
| B-cell brain | 0.224 /day | **0.25** |
| T-cell brain | 0.226 /day | **0.24** |

So the two verdicts part company. **The BODY closure survives the prior**: it needs the dog to reach about 0.43 of the
human central rate, and 87% of the prior's mass is above that, including the whole of the human model's own lower half.
**The BRAIN closure does not**: it needs about 0.64 of the human central rate, and only a quarter of the prior reaches
it. Neither is a probability for a dog -- it is the share of a stated prior, and the quantity to quote is the crossover
kill, because that is what the verdict turns on. The threshold is reported in place of a Monte Carlo share on purpose:
the margin is monotone in this rate, so a bisection on about eight solves gives the exact crossover where sampling would
only give a proportion that hides it.
"""
from __future__ import annotations

import numpy as np

#: Kimmel 2021 (PMID 33757357), a HUMAN CAR-T kinetic model: the low, central and high kill rates per day.
HUMAN_MODEL = {"low": 0.12, "central": 0.35, "high": 1.1}

#: Transfer fraction of the human CENTRAL rate that the dog achieves. Bounds and shape justified in the docstring.
TRANSFER = {"bounds": (0.34, 1.0), "beta": (2.0, 4.0),
            "basis": "Upper bound 1.0: no canine report exceeds the human central case. Lower bound 0.34 = 0.12/0.35, "
                     "the human model's own low end. Beta(2,4) puts the mode near 0.5 and ~3/4 of the mass below 0.75, "
                     "which is what 'expansion, persistence and activity have been limited' (PMID 42969556) supports "
                     "without asserting a value."}

#: Persistence, as the share of the year the product is still killing. The first-in-dog product failed HERE.
PERSISTENCE = {"bounds": (0.15, 1.0), "beta": (2.0, 3.0),
               "basis": "Lower bound 0.15 is the CSF window this line already uses for an intrathecal dose. Upper bound "
                        "1.0 is continuous presence. Swept jointly with the transfer because lymphodepletion "
                        "(bendamustine, PMID 42969556) is a measured canine mechanism for raising it, so the two are "
                        "not independent in practice and must not be reported one at a time."}


def _draw(spec, rng, n):
    lo, hi = spec["bounds"]
    a, b = spec["beta"]
    return lo + (hi - lo) * rng.beta(a, b, n)


def crossover(ip: str, site: str, *, persistence: float = 0.4, lo: float = 0.02, hi: float = 1.1,
              tol: float = 0.004) -> float:
    """The CAR-T kill at which this programme's worst margin crosses zero, found by bisection.

    The margin is MONOTONE in the CAR-T kill -- the sweep from 0.12 to 0.35 rises without reversal -- so the share of any
    prior that closes is just the prior mass above this point. Finding the threshold with about eight solves and then
    integrating the prior analytically is both cheaper and sharper than estimating the share by Monte Carlo, because it
    reports the quantity the verdict actually turns on instead of a proportion that hides it."""
    from dataclasses import replace

    from . import lymphoma_optimization as OP
    from . import lymphoma_sustained as S
    from .lymphoma_unknowns_mc import agent_pool

    names = list(S.REPORTED_PROGRAMME[(ip, site)])
    by = agent_pool(ip, site)

    def margin(kill):
        objs = [replace(by[nm], potency=kill, duty=min(1.0, by[nm].duty * persistence / 0.4))
                if "CAR-T" in nm else by[nm] for nm in names]
        return OP.chance_constrained(ip, names, site=site, clonal=True, end="high",
                                     agent_objs=objs)["worst_margin"]

    if margin(hi) <= 0:
        return float("inf")                      # never closes anywhere in the range
    if margin(lo) > 0:
        return 0.0                               # closes even without the CAR-T's contribution
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if margin(mid) > 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


#: M.171. THE ONE DEFINITION OF THE FLOOR EVERY CLOSURE ON THIS LINE IS GRADED AGAINST.
#: It was written as ELEVEN SEPARATE LITERALS in eleven modules (nine as 0.119, two as 0.11900), so every guard
#: compared a module against its own copy and a correction in one would have left the other ten reporting the old
#: figure -- the separate-literals defect the project instruction names for exactly this kind of divisor.
#: IT IS NOT A LITERAL AT ALL. It is the largest kill for which share_above is exactly 1.0, which is
#: TRANSFER's lower bound times the human central case: 0.34 x 0.35. A requirement at or below it clears for
#: EVERY admissible value of the transfer, which is what makes such a result a VERDICT and not a share.
TRANSFER_PRIOR_FLOOR = TRANSFER["bounds"][0] * HUMAN_MODEL["central"]


def the_floor_is_derived_from_the_prior_and_not_restated() -> bool:
    """Guard: the floor IS the edge of the share-1.0 region, asserted by behaviour rather than by value.

    Pinning 0.119 would assert what it equals; this asserts why it holds, so a change to either bound of the
    transfer moves the floor and every module reading it, instead of leaving eleven stale copies behind.
    """
    f = TRANSFER_PRIOR_FLOOR
    if share_above(f) != 1.0:
        return False                      # at the floor the whole prior must clear
    if share_above(f + 1e-6) >= 1.0:
        return False                      # and just above it, it must not: that is what makes f the EDGE
    return share_above(f - 1e-6) == 1.0   # and just below, still inside


def no_module_keeps_its_own_copy_of_the_floor() -> bool:
    """Guard: the floor is defined ONCE, here. Any module re-declaring it as a literal breaks this.

    The durable half of the M.171 repair. Equalising eleven copies fixes today; this stops a twelfth being
    written tomorrow, which is the failure mode -- they were all EQUAL when found, so nothing had broken yet
    and nothing would have, until one of them was corrected alone.
    """
    import re as _re, pathlib as _pathlib
    here = _pathlib.Path(__file__).parent
    pat = _re.compile(r"^TRANSFER_PRIOR_FLOOR *= *[0-9]", _re.M)
    # M.176: rglob, not glob, and the whole package. The first version globbed ONE directory, so a literal
    # re-declared under core/ would have been invisible to the guard meant to catch exactly that -- the same
    # shape as a guarding assertion that matches its own substring in prose. Latent rather than live (core/
    # declares no such literal today), found by asking what the check CANNOT see rather than whether it passes.
    offenders = [str(q.relative_to(here)) for q in here.rglob("*.py")
                 if q.name != _pathlib.Path(__file__).name and pat.search(q.read_text())]
    return not offenders


def share_above(kill: float) -> float:
    """Prior mass of the transfer in which the dog's kill exceeds `kill`, integrated rather than sampled."""
    from scipy.stats import beta as _beta

    lo, hi = TRANSFER["bounds"]
    a, b = TRANSFER["beta"]
    frac = kill / HUMAN_MODEL["central"]
    if frac <= lo:
        return 1.0
    if frac >= hi:
        return 0.0
    return float(1.0 - _beta.cdf((frac - lo) / (hi - lo), a, b))


def verdict_under_the_prior(persistences=(0.15, 0.4, 1.0)) -> dict:
    """For each reported programme: the crossover kill, and the share of the transfer prior above it, at each
    persistence. Reported as a grid rather than one number because the two unknowns are not independent in practice."""
    from . import lymphoma_sustained as S

    out = {}
    for (ip, site) in S.REPORTED_PROGRAMME:
        rows = {}
        for p in persistences:
            c = crossover(ip, site, persistence=p)
            rows[p] = {"crossover_kill_per_day": None if c == float("inf") else round(c, 3),
                       "share_of_the_prior_that_closes": 0.0 if c == float("inf") else round(share_above(c), 3)}
        out[(ip, "brain" if "CNS" in site else "body")] = rows
    return out


def sweep(n: int = 400, seed: int = 20261231) -> dict:
    """Share of the joint prior in which each reported closure holds, and which unknown dominates.

    Kept for the record, but `verdict_under_the_prior` is the one to read: this one re-solves the linear program once per
    draw and does not finish in any reasonable time, which is why the first attempt at this section was killed twice."""
    from dataclasses import replace

    from . import lymphoma_optimization as OP
    from . import lymphoma_sustained as S
    from .lymphoma_unknowns_mc import agent_pool

    rng = np.random.default_rng(seed)
    t = _draw(TRANSFER, rng, n)
    p = _draw(PERSISTENCE, rng, n)
    out = {"n": n, "transfer": TRANSFER, "persistence": PERSISTENCE, "per_programme": {}}
    for (ip, site), doses in S.REPORTED_PROGRAMME.items():
        names = list(doses)
        by = agent_pool(ip, site)
        margins = []
        for i in range(n):
            kill = HUMAN_MODEL["central"] * t[i]
            objs = [replace(by[nm], potency=kill, duty=min(1.0, by[nm].duty * p[i] / 0.4))
                    if "CAR-T" in nm else by[nm] for nm in names]
            r = OP.chance_constrained(ip, names, site=site, clonal=True, end="high", agent_objs=objs)
            margins.append(r["worst_margin"])
        m = np.asarray(margins)
        closed = m > 0
        out["per_programme"][(ip, site)] = {
            "share_closed": round(float(closed.mean()), 3),
            "worst_margin_median": round(float(np.median(m)), 4),
            "margin_at_the_recorded_low_end": None,
            "corr_with_transfer": round(float(np.corrcoef(t, m)[0, 1]), 3),
            "corr_with_persistence": round(float(np.corrcoef(p, m)[0, 1]), 3),
            "transfer_needed_for_half_the_draws": round(float(np.quantile(t[closed], 0.0)), 3) if closed.any() else None,
        }
    return out
