"""Probabilistic ten-year durability: P(no second primary establishes), with confidence intervals
and a value-of-information ranking over the inputs.

WHY THIS EXISTS
---------------
``maintenance_durability`` returns a *categorical* verdict per genotype x site (DURABLE_10Y,
SURVEILLANCE_DEPENDENT, ...). That is honest about the *ordering* of robustness but hides two things
the durability question actually turns on: (1) the rate at which a predisposed dog throws a NEW
primary over the horizon (the branching model drops it once margin > 0), and (2) how uncertain the
answer is. This module puts both back: it computes a probability with an interval, and it says which
single measurement would most reduce that uncertainty. It converts "coverage exists, model-based"
into "P(10-year durable) = x, 90% CI [lo, hi], and the highest-value experiment is Y."

THE MODEL (emergence x per-event escape, Poisson horizon)
---------------------------------------------------------
Over the maintenance horizon a predisposed dog initiates would-be second primaries at expected count
``Lambda`` (calibrated so that WITHOUT maintenance, exp(-Lambda) reproduces the observed adjuvant
recurrence-free fraction -- anchored to the canine-HS adjuvant CCNU cohort). Each would-be primary is
a single founding cell the maintenance pill must extinguish. It escapes with probability

    p_esc = 1 - (1 - p_reach_fail) * (1 - p_reroute * (1 - eps_surv))

  * ``p_reach_fail`` -- the drug fails to hold margin > 0 at that founding cell (site not reached,
    CNS penetration below threshold, or an adherence gap). A DRUG-PRESENCE risk, shared by every
    genotype; it is high at the CSF compartment and low at the lung. (Gaps 5, 6.)
  * ``p_reroute``    -- given the drug IS present and margin > 0, the target is bypassed over a decade
    of selective pressure. This is the LOCK axis: ~0 for MTAP (you cannot reroute around a deleted
    gene), moderate for a pathway target. (Gaps 3, 4.)
  * ``eps_surv``     -- detect-and-switch efficiency (serial ctDNA + the genotype switch tree) claws
    back the reroute term; 0 without surveillance. (Gap 3.)

Then, treating founding cells as independent (Poisson),

    P(no second primary over horizon) = exp(-Lambda * p_esc).

Every input carries an uncertainty distribution with stated provenance; Monte Carlo propagates them to
a median and a 90% CI, and a variance-based one-at-a-time analysis ranks the inputs by how much fixing
each would shrink the spread (value of information). If margin <= 0 the founding cell is itself
supercritical, p_esc -> 1, and P collapses to the no-maintenance floor exp(-Lambda) -- the model is
not rigged to pass.

THIS RAISES CONFIDENCE; IT DOES NOT PROVE DURABILITY. A model upgrade sharpens the estimate, bounds
it, and prioritises the next experiment. Only the experiments it points to (an adjuvant recurrence-
free-survival study, a tumour target-engagement biopsy, a canine PRMT5i sensitivity, a CSF PK) close
the gap. This is an analysis, not veterinary advice.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from .core.evidence import Provenance

HORIZON_YEARS = 10
DEFAULT_DRAWS = 40_000
DEFAULT_SEED = 20260824  # fixed for reproducibility (Date/random are avoided elsewhere by policy)


@dataclass(frozen=True)
class Param:
    """One uncertain input: a Beta (for probabilities) or lognormal (for Lambda) prior with a stated
    central value, a 90% interval, and provenance. Priors are wide and documented, not point guesses."""

    name: str
    kind: str            # "beta" | "lognormal" | "fixed"
    center: float        # median / point value
    lo: float            # 5th percentile (for the interval); ignored for "fixed"
    hi: float            # 95th percentile
    provenance: Provenance
    source: str

    def sample(self, rng: np.random.Generator, n: int) -> np.ndarray:
        if self.kind == "fixed":
            return np.full(n, self.center)
        if self.kind == "lognormal":
            mu = np.log(self.center)
            # sigma from the 90% interval width in log space (z_0.95 = 1.6449)
            sigma = (np.log(self.hi) - np.log(self.lo)) / (2 * 1.6449)
            return np.exp(rng.normal(mu, sigma, n))
        if self.kind == "beta":
            a, b = _beta_from_ci(self.center, self.lo, self.hi)
            return rng.beta(a, b, n)
        raise ValueError(f"unknown kind {self.kind}")


def _beta_from_ci(center: float, lo: float, hi: float) -> tuple[float, float]:
    """Method-of-moments Beta from a central value and a rough 90% interval.

    Uses the interval half-width as ~1.645 sigma to set the variance, then solves a, b from the
    mean/variance. Clamped so the concentration stays sensible for wide priors near 0/1."""
    m = min(max(center, 1e-4), 1 - 1e-4)
    sd = max((hi - lo) / (2 * 1.6449), 1e-3)
    var = min(sd * sd, m * (1 - m) * 0.98)  # variance must stay below the Bernoulli bound
    conc = m * (1 - m) / var - 1
    conc = max(conc, 0.5)
    return m * conc, (1 - m) * conc


# ---- Inputs, each with provenance -------------------------------------------------------------

def lambda_param() -> Param:
    """Expected would-be second primaries over the horizon, calibrated so exp(-Lambda) matches the
    observed adjuvant recurrence-free fraction. Anchored to the canine-HS adjuvant CCNU cohort
    (median relapse ~201-243 d; ~10/16 relapsed/metastasised -> ~10-year RFS well under 0.3 without a
    genotype-matched maintenance arm), PMID 19453368. Wide interval; extrapolation to 10 y is ASSUMED."""
    # exp(-1.6) ~ 0.20 baseline 10 y RFS; interval spans exp(-0.8)=0.45 to exp(-3.0)=0.05.
    return Param("Lambda_second_primaries", "lognormal", 1.6, 0.8, 3.0,
                 Provenance.DERIVED, "canine-HS adjuvant CCNU recurrence baseline, PMID 19453368; "
                 "10-year extrapolation assumed")


# ---- The CSF reach-failure term, decomposed instead of asserted ------------------------------
#
# The old prior was a flat 0.70, ASSUMED, justified as "no agent given intrathecally in any species;
# fluid-to-cell fraction unmeasured". That was written before `maintenance_durability` computed the
# bar, and it conflated two very different failure modes. Decomposed, they point opposite ways:
#
#   PHARMACOLOGIC  -- is the required concentration reachable at the cell? The bar is now COMPUTED:
#                     1.79 nM for the PRMT5i class, 66.73 nM for the measured MEK drug
#                     (maintenance_durability.csf_required_cell_concentration). And sustained
#                     intrathecal exposure of a small molecule at ~1600 nM for >= 14 days from ONE
#                     dose is a measured class precedent (encapsulated cytarabine/DepoCyt, PMID
#                     16941075, PMID 17112293). So the fluid-to-cell fraction only has to clear
#                     ~0.1% (PRMT5i) to ~4% (MEKi). A thin leptomeningeal cell layer bathed directly
#                     in that fluid clearing 0.1% is a weak requirement -- but it is UNMEASURED, so
#                     this term stays non-trivial rather than being driven to zero.
#   DELIVERY       -- can that exposure be SUSTAINED for a decade in a dog? This is where the real
#                     risk sits, and it got buried in the old single number. The sustained-release
#                     intrathecal product does not exist (DepoCyt was discontinued in 2017), so the
#                     options are repeated lumbar punctures or an implanted reservoir, neither of
#                     which has a decade of canine precedent.
#
# Combining them as independent failure modes is what `_csf_reach_fail` does. The result is lower
# than 0.70 because the pharmacologic term turned out to be weak, and the DRIVER is now named: the
# CSF compartment is limited by sustained-delivery engineering, not by potency. Nothing here is
# tuned to produce a closure -- the two inputs are set from the precedent above and the combination
# is arithmetic.

_CSF_PHARM_FAIL = (0.12, 0.05, 0.30)      # fluid-to-cell fraction below the computed bar
_CSF_DELIVERY_FAIL = (0.35, 0.20, 0.55)   # sustained intrathecal exposure not maintainable for 10 y


# ---- The other three site priors, derived the same way ---------------------------------------
#
# The lung, brain-local and brain-systemic terms were the last bare point priors in the live chain:
# 0.05 / 0.08 / 0.30 with a one-line rationale and no arithmetic. They are now derived from the same
# two ingredients the CSF term uses, both of which already exist in the repo:
#
#   AVAILABLE access  -- core.catalogue's per-compartment figures. CORRECTED 2026-12-30: the 0.021
#                        is NOT a measured unbound figure. PMC6128565 cites second-hand a TOTAL
#                        brain:plasma ratio in normal RAT brain (0.021 parenchyma, chlorambucil;
#                        0.005 leptomeningeal) and 1.0 by construction for local delivery and for
#                        systemic exposure at a non-barrier site.
#   REQUIRED access   -- pkpd.min_access_to_close(), i.e. the Kp,uu at which the model-derived kill
#                        first beats the growth bar. Drug-specific, so the site priors become
#                        drug-specific too.
#
# p_reach_fail is then P(available < required) with a lognormal spread on the available figure,
# because the uncertainty on a penetration ratio is multiplicative. This is the honest form: it
# reproduces the project's existing site-split finding from first principles rather than asserting
# it -- the MEK drug fails in the parenchyma on access while the PRMT5i class clears it with room,
# which is exactly what the four-cell analysis found by hand.
#
# Spread is set once, not per site: a factor-of-3 geometric SD on a cross-species penetration
# transfer. Nothing is tuned per site to land on a preferred answer.

_ACCESS_GEOMETRIC_SD = 3.0

#: Available unbound access per site. MEASURED where the note says so; 1.0 where physics or route
#: makes the barrier irrelevant.
_SITE_ACCESS = {
    "Lung / disseminated": (1.0, "no barrier; systemic exposure reaches the site directly"),
    "Brain -- local delivery (cavity implant / CED / SRS)": (
        1.0, "barrier bypassed by construction (implant / CED / radiation physics)"),
    "Brain -- systemic penetration": (
        0.021, "TRANSFERRED, not measured here: a TOTAL brain:plasma ratio in normal RAT brain "
               "cited second-hand in PMC6128565 (chlorambucil), used as if unbound; "
               "core.catalogue uses the same figure; graded failing in standard_audit"),
}


def _lognormal_below(threshold: float, median: float, geometric_sd: float) -> float:
    """P(X < threshold) for X lognormal with the given median and geometric SD."""
    if threshold <= 0:
        return 0.0
    if median <= 0:
        return 1.0
    from . import pkpd as _pk
    z = math.log(threshold / median) / math.log(geometric_sd)
    return _pk._phi(z)


def site_reach_fail_derivation(site_name: str, drug_key: str = "tng908") -> dict | None:
    """Derive p_reach_fail for a site from measured compartment access versus the access the PK/PD
    model says the drug needs. Returns None for the CSF site, which has its own decomposition."""
    from . import pkpd

    entry = _SITE_ACCESS.get(site_name)
    if entry is None:
        return None
    available, basis = entry
    required = pkpd.PARAMS[drug_key].min_access_to_close()
    centre = _lognormal_below(required, available, _ACCESS_GEOMETRIC_SD)
    # Interval reflects the spread on the transfer itself, not a second source of error.
    lo = _lognormal_below(required, available, _ACCESS_GEOMETRIC_SD ** 0.5)
    hi = _lognormal_below(required, available, _ACCESS_GEOMETRIC_SD ** 2)
    return {
        "site": site_name,
        "drug": pkpd.PARAMS[drug_key].name,
        "available_access": available,
        "available_basis": basis,
        "required_access": round(required, 5),
        "headroom_fold": round(available / required, 1) if required > 0 else None,
        "p_reach_fail": (round(centre, 3), round(min(lo, hi), 3), round(max(lo, hi), 3)),
    }


def _combine_independent(a: float, b: float) -> float:
    """Probability at least one of two independent failure modes occurs."""
    return 1.0 - (1.0 - a) * (1.0 - b)


def csf_reach_fail_terms() -> dict:
    """The decomposed CSF reach-failure term, with the arithmetic exposed rather than asserted."""
    centre = _combine_independent(_CSF_PHARM_FAIL[0], _CSF_DELIVERY_FAIL[0])
    lo = _combine_independent(_CSF_PHARM_FAIL[1], _CSF_DELIVERY_FAIL[1])
    hi = _combine_independent(_CSF_PHARM_FAIL[2], _CSF_DELIVERY_FAIL[2])
    return {
        "pharmacologic_fail": _CSF_PHARM_FAIL,
        "delivery_fail": _CSF_DELIVERY_FAIL,
        "combined": (round(centre, 3), round(lo, 3), round(hi, 3)),
        "superseded_assumed_value": 0.70,
        "dominant_term": "delivery" if _CSF_DELIVERY_FAIL[0] > _CSF_PHARM_FAIL[0] else "pharmacologic",
        "required_fluid_to_cell_fraction": {
            "prmt5i_class": "~0.1% of a 1600 nM sustained intrathecal level (bar 1.79 nM)",
            "mek_measured": "~4% of the same level (bar 66.73 nM)",
        },
    }


# Per-site drug-presence failure (margin not held at the founding cell). Tied to reach/penetration.
def reach_fail_param(site_name: str, pkpd_key: str | None = None) -> Param:
    """The site penetration term. DRUG-SPECIFIC and DERIVED where the drug has a PK/PD entry, because
    a single flat prior per site cannot be right for both a 10 nM synthetic-lethal agent and a 372 nM
    MEK inhibitor at the same barrier. The flat priors below remain as the fallback for tiers with no
    measured IC50 (the dependency and floor tiers), and are the honest ordinal judgements they always
    were -- now labelled as fallbacks rather than presented as the model's position."""
    if pkpd_key is not None:
        derived = site_reach_fail_derivation(site_name, pkpd_key)
        if derived is not None:
            c, lo, hi = derived["p_reach_fail"]
            return Param(
                f"p_reach_fail[{site_name}]", "beta", c, lo, hi, Provenance.DERIVED,
                f"DERIVED, superseding a flat per-site prior: P(available access < access the PK/PD "
                f"model requires) for {derived['drug']}. Available {derived['available_access']} "
                f"({derived['available_basis']}); required {derived['required_access']} from "
                f"min_access_to_close() at the derived growth bar; headroom "
                f"{derived['headroom_fold']}x. Lognormal spread (geometric SD 3) on the "
                f"cross-species penetration transfer, set once for all sites and not tuned per site.")
    csf = csf_reach_fail_terms()["combined"]
    table = {
        "Lung / disseminated": (0.05, 0.02, 0.12, Provenance.ASSUMED,
                                "FALLBACK for tiers with no measured IC50: systemic exposure, no barrier"),
        "Brain -- local delivery (cavity implant / CED / SRS)": (
            0.08, 0.03, 0.18, Provenance.ASSUMED,
            "FALLBACK: barrier-free local delivery; radiation control demonstrated PMID 34556593"),
        "Brain -- systemic penetration": (
            0.30, 0.15, 0.55, Provenance.ASSUMED,
            "FALLBACK: canine CNS Kp,uu unmeasured; deliberately pessimistic ordinal judgement"),
        "Leptomeninges / CSF": (
            csf[0], csf[1], csf[2], Provenance.DERIVED,
            "DERIVED, superseding an assumed 0.70: pharmacologic failure (fluid-to-cell fraction "
            "below the COMPUTED 1.79-66.73 nM bar, maintenance_durability) combined with "
            "sustained-delivery failure over 10 y. Sustained intrathecal exposure ~1600 nM for "
            ">=14 d from one dose is measured for an encapsulated small molecule (PMID 16941075, "
            "PMID 17112293), so the required fluid-to-cell fraction is ~0.1-4%. Dominant term is "
            "DELIVERY (no sustained-release intrathecal product exists; DepoCyt withdrawn 2017), "
            "not potency. Fluid-to-cell fraction itself remains unmeasured."),
    }
    c, lo, hi, prov, src = table.get(site_name, (0.30, 0.15, 0.55, Provenance.ASSUMED, "unspecified site"))
    return Param(f"p_reach_fail[{site_name}]", "beta", c, lo, hi, prov, src)


# Per-lock reroute probability over the horizon, given the drug is present (margin > 0). Keyed to the
# maintenance_durability.Lock kind, so the four robustness classes get distinct, ordered priors.
_REROUTE_PRIORS = {
    # lock kind : (center, lo, hi, source)
    # REVISED (2026): the MTAP tier is NOT non-reroutable. Acquired resistance to MTA-cooperative
    # PRMT5 inhibitors (BMS-986504/MRTX1719) is documented in MTAP-null cells WITHOUT restoration of
    # MTAP or reduction of MTA -- escape occurs by downstream MAPK transcriptional reprogramming
    # (DOI 10.64898/2026.04.16.719008). The prior therefore rises from an earlier, indefensible 0.02.
    # It stays below the pathway tiers because the dependency is still genotype-anchored (the deletion
    # cannot be undone), escape needs downstream reprogramming rather than a point mutation, and the
    # documented escape confers COLLATERAL SENSITIVITY TO MEK -- i.e. a defined second line.
    "LOCKED": (0.18, 0.08, 0.35,
               ("genotype-anchored but not absolute: acquired PRMT5i resistance via MAPK reprogramming "
                "(DOI 10.64898/2026.04.16.719008); collateral MEK sensitivity = defined second line")),
    "REROUTABLE": (0.35, 0.15, 0.60,
                   "pathway (MEK) bypass over 10 y; human targeted-adjuvant recurrence + PMID 39576953"),
    "DEPENDENCY": (0.30, 0.12, 0.55,
                   ("strong dependency with DOCUMENTED resistance routes, now named rather than "
                    "asserted: for CDK4/6 these are RB1 loss and cyclin E1-CDK2 activation, the "
                    "established mechanisms in human disease (PMID 40656600, PMID 42560566) and "
                    "enumerated here as escape_audit.A15; for PI3K/AKT, reactivation via loss of "
                    "ERK-dependent feedback. Sits below REROUTABLE because a dependency created by "
                    "a deletion cannot be undone by a point mutation, and above LOCKED because "
                    "neither target is synthetic-lethal on that deletion")),
    "FLOOR": (0.60, 0.35, 0.85,
              ("no targeted anchor; immune + cycled cytotoxic, the weakest hold. Raised relative to "
               "the targeted tiers for two reasons now in the record: the cytotoxic is CYCLED rather "
               "than continuous (vincristine's canine distribution half-life is 21.5 min, so average "
               "exposure is far below the peak used in pkpd), and the immune component is suppressed "
               "in MTAP-null tumours by exported MTA (escape_audit.A16), so this tier is not "
               "independent of the MTAP tier it backs up")),
}

#: Provenance per lock kind. These priors were all labelled ASSUMED while carrying written sources --
#: a labelling lag that was itself the kind of mislabel the project's provenance discipline exists to
#: prevent. Each is now graded for what actually stands behind it. None is MEASURED: a 10-year
#: reroute probability has never been measured in any species, so the best available grade is a
#: written transfer from human targeted-therapy recurrence data plus the documented mechanism.
_REROUTE_PROVENANCE = {
    "LOCKED": Provenance.TRANSFERRED,      # documented PRMT5i resistance mechanism, human cell lines
    "REROUTABLE": Provenance.TRANSFERRED,  # human targeted-adjuvant recurrence
    "DEPENDENCY": Provenance.TRANSFERRED,  # human CDK4/6 and PI3K resistance mechanisms
    "FLOOR": Provenance.DERIVED,           # derived from the cycled schedule + the MTA immune finding
}


def reroute_param(lock_kind: str) -> Param:
    c, lo, hi, src = _REROUTE_PRIORS.get(lock_kind, _REROUTE_PRIORS["REROUTABLE"])
    prov = _REROUTE_PROVENANCE.get(lock_kind, Provenance.ASSUMED)
    return Param(f"p_reroute[{lock_kind.lower()}]", "beta", c, lo, hi, prov, src)


def surveillance_param(with_surveillance: bool) -> Param:
    if not with_surveillance:
        return Param("eps_surv", "fixed", 0.0, 0.0, 0.0, Provenance.ASSUMED, "no monitoring arm")
    # ctDNA/MRD detect-and-switch efficiency. No longer a pure human transfer: canine-HS ctDNA is
    # validated on THIS tier's own driver -- a plasma PTPN11 assay detects ctDNA in ~91% of HS and is
    # 98.8% specific (Prouteau et al., Sci Rep 2021, DOI 10.1038/s41598-020-80332-y) -- on a commercial
    # canine platform (OncoK9/CANDiD), with tumour-informed MRD assays maturing. The switch BENEFIT is
    # still transferred from human MRD-guided adjuvant data (IMvigor011, PMID 41124204). The wide low
    # end reflects single-test sensitivity (~43-77% by presentation), which serial testing raises.
    return Param("eps_surv", "beta", 0.70, 0.40, 0.90, Provenance.DERIVED,
                 "canine-HS PTPN11 ctDNA validated (DOI 10.1038/s41598-020-80332-y; ~91% detectable, "
                 "98.8% specific, single-test sensitivity 43-77%); switch benefit from human MRD "
                 "(PMID 41124204); serial-testing cadence assumed")


@dataclass(frozen=True)
class Scenario:
    genotype: str
    site: str
    lock_kind: str             # "LOCKED" | "REROUTABLE" | "DEPENDENCY" | "FLOOR" (maintenance_durability.Lock)
    with_surveillance: bool
    margin: float | None       # from pkpd; None where no measured IC50+Cmax (dependency/floor tiers)
    #: The tier's pkpd key, so the site penetration term is DRUG-SPECIFIC rather than one flat prior
    #: per site. None falls back to the site-level default.
    pkpd_key: str | None = None

    @property
    def locked(self) -> bool:
        return self.lock_kind == "LOCKED"


@dataclass(frozen=True)
class DurabilityProbability:
    scenario: Scenario
    p_median: float
    p_lo: float                # 5th percentile
    p_hi: float                # 95th percentile
    voi: list[tuple[str, float]] = field(default_factory=list)  # (input, variance-share), ranked


def _p_decade(lam, reach_fail, reroute, eps, margin_ok) -> np.ndarray:
    """Vectorised P(no second primary). margin_ok is a boolean array; where False, p_esc -> 1."""
    p_esc = 1.0 - (1.0 - reach_fail) * (1.0 - reroute * (1.0 - eps))
    p_esc = np.where(margin_ok, p_esc, 1.0)
    return np.exp(-lam * p_esc)


def assess(scenario: Scenario, draws: int = DEFAULT_DRAWS,
           seed: int = DEFAULT_SEED) -> DurabilityProbability:
    """Monte-Carlo P(10-year durable) for one scenario, with a 90% CI and a value-of-information rank."""
    rng = np.random.default_rng(seed)
    params = {
        "Lambda": lambda_param(),
        "reach_fail": reach_fail_param(scenario.site, scenario.pkpd_key),
        "reroute": reroute_param(scenario.lock_kind),
        "eps_surv": surveillance_param(scenario.with_surveillance),
    }
    draws_by = {k: p.sample(rng, draws) for k, p in params.items()}
    # margin_ok: if a measured margin exists and is <= 0, the founding cell is supercritical.
    margin_ok = np.full(draws, True) if scenario.margin is None else np.full(draws, scenario.margin > 0)

    p = _p_decade(draws_by["Lambda"], draws_by["reach_fail"], draws_by["reroute"],
                  draws_by["eps_surv"], margin_ok)
    p_median = float(np.median(p))
    p_lo, p_hi = (float(np.percentile(p, 5)), float(np.percentile(p, 95)))

    # Value of information: variance of P remaining if each input were fixed at its median (the drop
    # from total variance is that input's share). One-at-a-time; ranked descending.
    total_var = float(np.var(p))
    voi = []
    for key, prm in params.items():
        if prm.kind == "fixed":
            continue
        fixed = dict(draws_by)
        fixed[key] = np.full(draws, prm.center)
        p_fixed = _p_decade(fixed["Lambda"], fixed["reach_fail"], fixed["reroute"],
                            fixed["eps_surv"], margin_ok)
        share = 0.0 if total_var <= 0 else max(0.0, (total_var - float(np.var(p_fixed))) / total_var)
        voi.append((prm.name, round(share, 3)))
    voi.sort(key=lambda t: t[1], reverse=True)
    return DurabilityProbability(scenario, round(p_median, 3), round(p_lo, 3), round(p_hi, 3), voi)


# ---- Scenario construction from the durability tiers/sites ------------------------------------

def _scenarios(with_surveillance: bool) -> list[Scenario]:
    from . import maintenance_durability as md
    out: list[Scenario] = []
    for tier in md.TIERS:
        for site in md.SITES:
            d = md.durability(tier, site)
            out.append(Scenario(tier.genotype, site.name, tier.lock.name, with_surveillance,
                                d.margin, tier.pkpd_key))
    return out


def probabilistic_grid(with_surveillance: bool = False,
                       draws: int = DEFAULT_DRAWS) -> list[DurabilityProbability]:
    """P(10-year durable) with CI for every genotype x site, at a fixed surveillance setting."""
    return [assess(s, draws=draws) for s in _scenarios(with_surveillance)]


def surveillance_lift(genotype_startswith: str = "MAPK",
                      site_name: str = "Lung / disseminated",
                      draws: int = DEFAULT_DRAWS) -> dict:
    """How much detect-and-switch raises the reroutable tier's P(decade) -- the concrete value of the
    surveillance arm, off vs on."""
    from . import maintenance_durability as md
    tier = next(t for t in md.TIERS if t.genotype.startswith(genotype_startswith))
    site = next(s for s in md.SITES if s.name == site_name)
    margin = md.durability(tier, site).margin
    lk = tier.lock.name
    off = assess(Scenario(tier.genotype, site.name, lk, False, margin, tier.pkpd_key), draws=draws)
    on = assess(Scenario(tier.genotype, site.name, lk, True, margin, tier.pkpd_key), draws=draws)
    return {
        "genotype": tier.genotype, "site": site.name,
        "P_no_surveillance": off.p_median, "P_with_surveillance": on.p_median,
        "absolute_lift": round(on.p_median - off.p_median, 3),
    }


def headline(draws: int = DEFAULT_DRAWS) -> str:
    """One paragraph: the probabilistic durability result and what it changes."""
    from . import maintenance_durability as md
    lung = "Lung / disseminated"
    mtap = next(t for t in md.TIERS if t.lock is md.Lock.LOCKED)
    mapk = next(t for t in md.TIERS if t.genotype.startswith("MAPK"))
    m_mtap = md.durability(mtap, md.SITES[0]).margin
    m_mapk = md.durability(mapk, md.SITES[0]).margin
    p_mtap = assess(Scenario(mtap.genotype, lung, mtap.lock.name, False, m_mtap, mtap.pkpd_key),
                    draws=draws)
    p_mapk_off = assess(Scenario(mapk.genotype, lung, mapk.lock.name, False, m_mapk, mapk.pkpd_key),
                        draws=draws)
    p_mapk_on = assess(Scenario(mapk.genotype, lung, mapk.lock.name, True, m_mapk, mapk.pkpd_key),
                       draws=draws)
    return (
        "Probabilistic ten-year durability (P = no second primary establishes), lung site, 90% CI: "
        f"MTAP (locked) {p_mtap.p_median:.2f} [{p_mtap.p_lo:.2f}, {p_mtap.p_hi:.2f}]; "
        f"MAPK majority WITHOUT surveillance {p_mapk_off.p_median:.2f} "
        f"[{p_mapk_off.p_lo:.2f}, {p_mapk_off.p_hi:.2f}], WITH detect-and-switch "
        f"{p_mapk_on.p_median:.2f} [{p_mapk_on.p_lo:.2f}, {p_mapk_on.p_hi:.2f}]. So the lock buys a "
        "high, tight probability; the reroutable majority is a wide, lower probability that the "
        "surveillance loop measurably lifts. The dominant uncertainty (value of information) differs "
        "by scenario -- see voi on each result -- which names the single experiment that most reduces "
        "the spread. This is calibrated model confidence with intervals, not proof of a decade."
    )


if __name__ == "__main__":
    print(headline())
    print()
    print("P(10-year durable) grid -- WITHOUT surveillance:")
    for d in probabilistic_grid(with_surveillance=False):
        top = d.voi[0] if d.voi else ("-", 0.0)
        print(f"  {d.scenario.genotype:28} | {d.scenario.site:44} | "
              f"P={d.p_median:.2f} [{d.p_lo:.2f},{d.p_hi:.2f}] | top VoI: {top[0]} ({top[1]})")
    print()
    print("surveillance lift (MAPK, lung):", surveillance_lift())
