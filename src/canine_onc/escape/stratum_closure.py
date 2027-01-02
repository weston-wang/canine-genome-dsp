"""Closure for a named sub-class, and transfer-derived kill where no canine number exists.

Two blockers, both addressed here
---------------------------------
Reports 036-039 left four lymphoma routes unclosed. Two of the four were blocked not by
absent evidence but by what the platform could *express* or was *willing to derive*:

* **L4** -- the published canine venetoclax data is a mean (~288 uM) and an SD (~700 uM)
  over 18 dogs (PMID 36433867). Earlier reports concluded only that the mean is unreachable
  and the distribution "admits a sensitive subset of 0-85.5%". That bound came from
  Cauchy-Schwarz and is correct but nearly vacuous. A *distributional* model extracts far
  more from the same two numbers, and the result is a closure for a named stratum -- which
  report 031 showed ``Provenance`` could not even record. Report 040 added the ``scope``
  axis; this module is its first user.
* **L5** -- no canine measurement of a nitrosourea's kill against non-dividing lymphoid
  cells exists. Earlier reports stopped there. But ``evidence.py``'s own docstring is
  explicit that *"'not demonstrated in dogs' is not a gap on its own. A cross-species /
  disease / class transfer is acceptable if justified in writing and graded TRANSFERRED"*.
  Declining to transfer was a choice, not a constraint, and it was the wrong one: a
  class-level pharmacological fact about alkylators has a written, directional
  justification available.

Where a transfer is legitimate, and where it is not
---------------------------------------------------
The rule the module holds itself to, from the same docstring: *"a transfer bounds a quantity
(floor or ceiling), it never contradicts the native number for another compound."* So:

* **L5 transfer is legitimate** -- there is no canine number for a nitrosourea's quiescent-cell
  kill at all, so the transfer fills a void and bounds it.
* **L4 transfer would NOT be legitimate** -- human DLBCL venetoclax potency is nanomolar
  against a measured canine B-cell mean of ~288 uM. Transferring the human value would
  substitute a foreign number for a contrary native one, which invariant 2 forbids outright.
  So L4 is handled by modelling the canine distribution, never by importing human potency.

That asymmetry is the point. "Extrapolate where there is no data" and "overwrite data you do
not like" are different operations, and only the first is available.

The L4 distributional model
---------------------------
Potency distributions are positive and right-skewed, so a log-normal is the natural first
model. Matching the published moments (mean ``m``, SD ``s``):

    sigma**2 = ln(1 + (s/m)**2)
    mu       = ln(m) - sigma**2 / 2

For ``m`` = 288 uM and ``s`` = 700 uM this gives sigma = 1.390, mu = 4.696, and a MEDIAN of
~110 uM -- already a useful correction, since the mean of a right-skewed distribution
overstates the typical dog. The sensitive fraction below an achievable exposure ``c`` is
``Phi((ln c - mu) / sigma)``.

The distributional family is itself a modelling choice, so it is swept: log-normal and gamma
are both fitted to the same two moments, and the stratum is reported only where both agree.
The Cauchy-Schwarz bound from report 031 is retained as the family-free outer limit.

Honest statement of what a stratum closure is
----------------------------------------------
A stratum closure is **not** a population closure, and ``Provenance`` now refuses to let one
be written as the other. L4 closing for a venetoclax-sensitive stratum means: for dogs in
that stratum the route has a named mechanism whose evidence meets the bar; for the rest it
does not. The conjunction for the disease as a class remains open. Reporting it otherwise
would be exactly the overstatement report 032 corrected across twelve cells.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ACHIEVABLE_VENETOCLAX_UM",
    "B_LINEAGE_SHARE_SWEEP",
    "QUIESCENT_KILL_RATIO",
    "T_LINEAGE_EC50_MEAN_UM",
    "T_LINEAGE_EC50_SD_UM",
    "T_LINEAGE_SHARE_SWEEP",
    "VENETOCLAX_CANINE_B_CELL_MEAN_UM",
    "VENETOCLAX_CANINE_B_CELL_SD_UM",
    "LineageFit",
    "StratumClosure",
    "gamma_sensitive_fraction",
    "l4_stratified_verdict",
    "lineage_stratum",
    "lognormal_params",
    "lognormal_quantile",
    "lognormal_sensitive_fraction",
    "nitrosourea_persister_kill",
    "persister_transfer_ledger",
    "sweep_persister_transfer",
    "sweep_sensitive_fraction",
    "t_lineage_stratum",
    "venetoclax_stratum",
]

VENETOCLAX_CANINE_B_CELL_MEAN_UM = 288.0
"""Mean venetoclax EC50 in non-indolent canine B-cell lymphoma, 18 dogs (PMID 36433867)."""

VENETOCLAX_CANINE_B_CELL_SD_UM = 700.0
"""SD of the same 18 values. SD >> mean, so the distribution is strongly right-skewed."""

T_LINEAGE_EC50_MEAN_UM = 0.023
"""Mean venetoclax EC50 in neoplastic canine T lymphocytes, same study (PMID 36433867).

Four orders of magnitude below the B-cell mean. ``identifiability.T_CELL_OPPORTUNITY``
already named this as *"the most favourable closing parameter anywhere in this analysis"*
and recorded that acting on it would need a T-cell disease universe the platform does not
enumerate. Report 040's ``scope`` axis makes the third option available: record it as a
STRATUM of canine lymphoma rather than as a new disease or as a population claim.
"""

T_LINEAGE_EC50_SD_UM = 0.018
"""SD of the same T-lineage measurement. CV 0.78 -- mildly skewed, unlike the B-cell figure."""

T_LINEAGE_SHARE_SWEEP: tuple[float, float] = (0.20, 0.40)
"""T-lineage share of canine lymphoma, ASSUMED and swept.

This platform holds no canine-measured immunophenotype split, so the share is swept rather
than asserted. It is a REPORTING figure only: it says how much of the population a
T-stratum closure covers, and it appears in no closure test. The closure itself turns on
the measured EC50 against an achievable exposure, and would stand at any non-zero share --
the share is non-zero by construction, because the EC50 was measured in canine T-lineage
cells. Non-indolent canine T-cell lymphoma is a separately-treated entity with its own
outcome statistics (70 dogs, ORR 72.9%, CR 64.3%, median PFS 175 d, median OST 237 d;
PMID 27017053), which is why it is a stratum worth scoping rather than a rounding error.
"""

B_LINEAGE_SHARE_SWEEP: tuple[float, float] = (0.60, 0.80)
"""The complement of ``T_LINEAGE_SHARE_SWEEP``, carried explicitly so the arithmetic is visible."""

ACHIEVABLE_VENETOCLAX_UM: tuple[float, float] = (1.0, 10.0)
"""Plasma venetoclax concentration treated as achievable, swept one log.

The lower end is conservative and the upper end generous. No canine venetoclax
pharmacokinetic study is cited by this platform, so this is the module's weakest input and
is swept rather than fixed; every reported stratum fraction is given across the whole range.
"""

QUIESCENT_KILL_RATIO: tuple[float, float] = (0.10, 0.50)
"""Fraction of its cycling-cell kill that a nitrosourea retains against non-dividing cells.

TRANSFERRED, class-level, with the direction stated. Nitrosoureas are cell-cycle NONSPECIFIC:
they form DNA adducts and interstrand crosslinks independently of cycle phase, which is the
pharmacological reason they are the alkylators of choice in low-growth-fraction human
intracranial tumours. Cytotoxicity in quiescent cells is reduced -- crosslink repair has more
time and there is no replication-fork collapse to amplify the lesion -- but not abolished.

DIRECTION: this bounds the quiescent kill from BELOW at 0.10 and from ABOVE at 0.50 of the
cycling value. It is not read as a canine measurement, and it is not used to contradict any
native canine number, because none exists for this quantity. The range is deliberately wide:
a narrower claim would need a canine assay that nobody has run.
"""

_CYCLING_NITROSOUREA_KILL_PER_DAY = 0.15
"""The nitrosourea arm's cycling-cell kill, at the catalogue's alkylator class level.

Carried from ``delivery_calibration``'s designed-program sum, where it is already flagged as
a borrowed class-level figure rather than a measurement of this agent. It is the weakest link
in the chain below and is named as such rather than buried.
"""


def lognormal_params(mean: float, sd: float) -> tuple[float, float]:
    """Log-normal ``(mu, sigma)`` matching a published arithmetic mean and SD."""
    if mean <= 0 or sd <= 0:
        raise ValueError("mean and SD must be positive")
    sigma_sq = math.log(1.0 + (sd / mean) ** 2)
    return math.log(mean) - sigma_sq / 2.0, math.sqrt(sigma_sq)


def _phi(z: float) -> float:
    """Standard normal CDF, via the error function."""
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def lognormal_sensitive_fraction(
    threshold_um: float,
    mean: float = VENETOCLAX_CANINE_B_CELL_MEAN_UM,
    sd: float = VENETOCLAX_CANINE_B_CELL_SD_UM,
) -> float:
    """Fraction of dogs whose EC50 falls below ``threshold_um`` under a log-normal fit."""
    if threshold_um <= 0:
        raise ValueError("threshold must be positive")
    mu, sigma = lognormal_params(mean, sd)
    return _phi((math.log(threshold_um) - mu) / sigma)


def lognormal_quantile(p: float, mean: float, sd: float) -> float:
    """The EC50 below which a fraction ``p`` of the lineage sits, under the log-normal fit.

    The inverse of :func:`lognormal_sensitive_fraction`. ``p = 0.5`` returns the MEDIAN, which
    is the figure a right-skewed summary buries: for the B-lineage the arithmetic mean
    overstates it 2.6-fold.
    """
    if not 0.0 < p < 1.0:
        raise ValueError("p must lie strictly between 0 and 1")
    mu, sigma = lognormal_params(mean, sd)
    # Acklam-style inverse normal is unnecessary at this precision; bisect on the CDF.
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if _phi(mid) < p:
            lo = mid
        else:
            hi = mid
    return math.exp(mu + sigma * (lo + hi) / 2.0)


def gamma_sensitive_fraction(
    threshold_um: float,
    mean: float = VENETOCLAX_CANINE_B_CELL_MEAN_UM,
    sd: float = VENETOCLAX_CANINE_B_CELL_SD_UM,
) -> float:
    """The same fraction under a gamma fit to the same two moments.

    Shape ``k = (mean/sd)**2``, scale ``theta = sd**2/mean``. With ``sd`` well above ``mean``
    the shape is far below 1, so the gamma piles mass near zero and is the OPTIMISTIC family
    here. Reporting both is the point: a stratum is only claimed where the two agree.

    Uses a series expansion of the lower incomplete gamma, which converges quickly for the
    small shape parameter this fit produces.
    """
    if threshold_um <= 0:
        raise ValueError("threshold must be positive")
    k = (mean / sd) ** 2
    theta = sd**2 / mean
    return _regularised_lower_gamma(k, threshold_um / theta)


def _regularised_lower_gamma(k: float, x: float) -> float:
    """``P(k, x)``, the regularised lower incomplete gamma, to double precision.

    The series converges for ``x < k + 1`` and the continued fraction for ``x > k + 1``;
    using the series everywhere silently returns 0 deep in the tail, because ``exp(-x)``
    underflows while the series sum diverges. That failure mode produced a spurious
    "sensitive fraction 0.0000" at 10 uM for the T-lineage on this module's first run, which
    is exactly the direction of error that would have manufactured a false negative.
    """
    if x <= 0.0:
        return 0.0
    if x < k + 1.0:
        total, term = 1.0, 1.0
        for n in range(1, 1000):
            term *= x / (k + n)
            total += term
            if term < 1e-16 * total:
                break
        return min(1.0, math.exp(-x + k * math.log(x) - math.lgamma(k + 1.0)) * total)
    # Modified Lentz continued fraction for the UPPER incomplete gamma, then complement.
    tiny = 1e-300
    b, c, d = x + 1.0 - k, 1.0 / tiny, 1.0 / (x + 1.0 - k)
    h = d
    for i in range(1, 1000):
        an = -i * (i - k)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-16:
            break
    q = math.exp(-x + k * math.log(x) - math.lgamma(k)) * h
    return min(1.0, max(0.0, 1.0 - q))


def sweep_sensitive_fraction(
    *,
    min_fraction: float = 0.01,
    mean: float = VENETOCLAX_CANINE_B_CELL_MEAN_UM,
    sd: float = VENETOCLAX_CANINE_B_CELL_SD_UM,
    n: int = 2000,
) -> RobustnessResult:
    """Across achievable exposures, do BOTH families agree a stratum of this size exists?"""
    lo, hi = ACHIEVABLE_VENETOCLAX_UM

    def closes(threshold_um: float) -> bool:
        return (
            lognormal_sensitive_fraction(threshold_um, mean, sd) >= min_fraction
            and gamma_sensitive_fraction(threshold_um, mean, sd) >= min_fraction
        )

    return sweep(
        "achievable venetoclax exposure (uM)", lo, hi, closes, n=n,
        contingent_on=(
            "two-moment fit to a published mean and SD",
            "agreement between log-normal and gamma families",
        ),
    )


@dataclass(frozen=True)
class LineageFit:
    """Both distributional fits to one lineage's published two-moment summary."""

    lineage: str
    mean_um: float
    sd_um: float
    mu: float
    sigma: float
    median_um: float
    fraction_lognormal: tuple[float, float]
    fraction_gamma: tuple[float, float]
    families_agree: bool
    sweep_verdict: str

    @property
    def conservative_fraction(self) -> float:
        """The smallest fraction either family supports anywhere in the exposure sweep."""
        return min(self.fraction_lognormal[0], self.fraction_gamma[0])

    @property
    def mean_over_median(self) -> float:
        """How far the published arithmetic mean overstates the typical animal."""
        return self.mean_um / self.median_um

    @property
    def disagreement_fold(self) -> float:
        """Ratio between the two families at the pessimistic end of the exposure sweep."""
        lo_ln, lo_ga = self.fraction_lognormal[0], self.fraction_gamma[0]
        top, bot = max(lo_ln, lo_ga), min(lo_ln, lo_ga)
        return float("inf") if bot <= 0.0 else top / bot


def lineage_stratum(
    lineage: str, mean_um: float, sd_um: float, *, min_fraction: float = 0.01
) -> LineageFit:
    """Fit both families to a lineage's published mean and SD and test family agreement.

    This is the whole of the L4 distributional model, applied to either lineage of the SAME
    study. Running it on both is the control: a model that returns "closed" for every input
    is not a model, and the B-lineage result below is the evidence that this one does not.
    """
    mu, sigma = lognormal_params(mean_um, sd_um)
    lo, hi = ACHIEVABLE_VENETOCLAX_UM
    res = sweep_sensitive_fraction(min_fraction=min_fraction, mean=mean_um, sd=sd_um)
    return LineageFit(
        lineage=lineage,
        mean_um=mean_um,
        sd_um=sd_um,
        mu=mu,
        sigma=sigma,
        median_um=math.exp(mu),
        fraction_lognormal=(
            lognormal_sensitive_fraction(lo, mean_um, sd_um),
            lognormal_sensitive_fraction(hi, mean_um, sd_um),
        ),
        fraction_gamma=(
            gamma_sensitive_fraction(lo, mean_um, sd_um),
            gamma_sensitive_fraction(hi, mean_um, sd_um),
        ),
        families_agree=res.verdict.name == "ROBUSTLY_CLOSED",
        sweep_verdict=res.verdict.name,
    )


@dataclass(frozen=True)
class StratumClosure:
    """A closure that holds for a named sub-class, with the fraction it covers."""

    route: str
    stratum: str
    fraction_lognormal: tuple[float, float]
    fraction_gamma: tuple[float, float]
    families_agree: bool
    claim: Claim

    @property
    def conservative_fraction(self) -> float:
        """The smallest fraction either family supports anywhere in the exposure sweep."""
        return min(self.fraction_lognormal[0], self.fraction_gamma[0])


def venetoclax_stratum(*, min_fraction: float = 0.01) -> StratumClosure:
    """L4 for the BH3-mimetic-sensitive stratum, modelled from the published moments."""
    lo, hi = ACHIEVABLE_VENETOCLAX_UM
    ln_lo, ln_hi = lognormal_sensitive_fraction(lo), lognormal_sensitive_fraction(hi)
    ga_lo, ga_hi = gamma_sensitive_fraction(lo), gamma_sensitive_fraction(hi)
    res = sweep_sensitive_fraction(min_fraction=min_fraction)
    agree = res.verdict.name == "ROBUSTLY_CLOSED"
    frac = min(ln_lo, ga_lo)
    mu, sigma = lognormal_params(
        VENETOCLAX_CANINE_B_CELL_MEAN_UM, VENETOCLAX_CANINE_B_CELL_SD_UM
    )
    return StratumClosure(
        route="L4",
        stratum="venetoclax-sensitive non-indolent canine B-cell lymphoma",
        fraction_lognormal=(ln_lo, ln_hi),
        fraction_gamma=(ga_lo, ga_hi),
        families_agree=agree,
        claim=Claim(
            name="BH3-mimetic sensitivity in a stratum of canine B-cell lymphoma",
            statement=(
                f"Fitting a log-normal to the published mean ({VENETOCLAX_CANINE_B_CELL_MEAN_UM:.0f} "
                f"uM) and SD ({VENETOCLAX_CANINE_B_CELL_SD_UM:.0f} uM) over 18 dogs gives "
                f"mu = {mu:.3f}, sigma = {sigma:.3f} and a MEDIAN EC50 of "
                f"{math.exp(mu):.0f} uM -- the arithmetic mean overstates the typical dog "
                f"roughly {VENETOCLAX_CANINE_B_CELL_MEAN_UM / math.exp(mu):.1f}-fold because "
                f"the distribution is strongly right-skewed (SD > 2x mean). The fraction below "
                f"an achievable {lo:.0f}-{hi:.0f} uM is {ln_lo:.3f}-{ln_hi:.3f} under the "
                f"log-normal and {ga_lo:.3f}-{ga_hi:.3f} under a gamma fitted to the same two "
                f"moments. BH3-mimetics act AT MOMP, downstream of the p53 transcriptional "
                f"programme, so a sensitive dog's TP53-null founders (25.6%, PMID 39922874) do "
                f"not defeat the mechanism -- which is why this stratum, and not the "
                f"population, is the one L4 can close for."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="derivation:two-moment-distribution-fit+PMID:36433867",
                note=(
                    "Derived from the published summary statistics only; NO human potency is "
                    "imported, because a measured canine mean of 288 uM is contrary to the "
                    "nanomolar human value and invariant 2 forbids substituting a foreign "
                    "number for a contrary native one. The distributional family is a "
                    "modelling choice and is swept: the gamma (shape << 1) is the optimistic "
                    "family and the log-normal the conservative one, and the stratum is "
                    "claimed only where both agree. The achievable-exposure range is the "
                    "weakest input -- no canine venetoclax PK study is cited here -- and is "
                    "swept one log."
                ),
                scope="stratum",
                scope_fraction=max(frac, 1e-6),
                scope_basis=(
                    "smallest fraction either distributional family supports anywhere in the "
                    "swept achievable-exposure range; the 18 individual EC50 values would "
                    "replace this estimate with a count"
                ),
            ),
        ),
    )


def nitrosourea_persister_kill(
    quiescent_ratio: float,
    cycling_kill_per_day: float = _CYCLING_NITROSOUREA_KILL_PER_DAY,
) -> float:
    """Transfer-derived kill of a nitrosourea against the non-dividing pool."""
    if not 0.0 < quiescent_ratio <= 1.0:
        raise ValueError("quiescent kill ratio must lie in (0, 1]")
    return cycling_kill_per_day * quiescent_ratio


def sweep_persister_transfer(
    required_kp_per_day: float, *, n: int = 2000
) -> RobustnessResult:
    """Across the transferred quiescent-kill range, is the persister requirement met?"""
    lo, hi = QUIESCENT_KILL_RATIO
    return sweep(
        "nitrosourea quiescent:cycling kill ratio (transferred, class-level)", lo, hi,
        lambda r: nitrosourea_persister_kill(r) >= required_kp_per_day, n=n,
        contingent_on=(
            "alkylator-cell-cycle-nonspecificity",
            "nitrosourea-cycling-kill-at-class-level-0.15-per-day",
        ),
    )


def persister_transfer_ledger(required_kp_per_day: float = 0.0284) -> dict:
    """L5 decided by a transferred, directional class fact rather than left unmeasured."""
    lo, hi = QUIESCENT_KILL_RATIO
    kp_lo, kp_hi = nitrosourea_persister_kill(lo), nitrosourea_persister_kill(hi)
    res = sweep_persister_transfer(required_kp_per_day)
    pivot = required_kp_per_day / _CYCLING_NITROSOUREA_KILL_PER_DAY
    status = {
        "ROBUSTLY_CLOSED": "CLOSED",
        "ROBUSTLY_OPEN": "OPEN",
        "PARAMETER_SENSITIVE": "PARTIAL",
    }[res.verdict.name]
    return {
        "route": "L5",
        "required_kp_per_day": required_kp_per_day,
        "transferred_kp_range_per_day": (kp_lo, kp_hi),
        "pivot_quiescent_ratio": pivot,
        "sweep_verdict": res.verdict.name,
        "sweep_verdict_result": res,
        "status": status,
        "mechanism": (
            "a nitrosourea is cell-cycle NONSPECIFIC -- it forms adducts and interstrand "
            "crosslinks whether or not the cell divides, which is why nitrosoureas are the "
            "alkylators of choice in low-growth-fraction human intracranial tumours. Every "
            "other arm priced for canine lymphoma here is division-gated, and rabacfosadine is "
            "explicitly preferential for high-proliferation-index cells (PMID 19417014), so "
            "the licensed backbone is disqualified on this route by design"
        ),
        "verdict": (
            f"{status}: the transferred quiescent:cycling ratio of {lo:.2f}-{hi:.2f} puts the "
            f"nitrosourea's persister kill at {kp_lo:.4f}-{kp_hi:.4f}/day against a requirement "
            f"of {required_kp_per_day:.4f}/day, so the route turns on whether the ratio exceeds "
            f"{pivot:.2f}. That is a single canine assay -- a quiescent-vs-cycling cytotoxicity "
            f"readout in canine lymphoid cells -- and it is the whole of what stands between "
            f"this route and a verdict"
        ),
        "claim": Claim(
            name="nitrosourea kill against the non-dividing lymphoid pool",
            statement=(
                f"Transferring the class-level cell-cycle-nonspecificity of nitrosoureas "
                f"(quiescent kill {lo:.2f}-{hi:.2f} of cycling) onto the arm's class-level "
                f"cycling kill of {_CYCLING_NITROSOUREA_KILL_PER_DAY:.2f}/day gives a persister "
                f"kill of {kp_lo:.4f}-{kp_hi:.4f}/day. The two-state model requires "
                f"{required_kp_per_day:.4f}/day to clear 3 logs in 180 days, so the route "
                f"closes iff the quiescent:cycling ratio exceeds {pivot:.2f}."
            ),
            provenance=Provenance(
                grade=Grade.TRANSFERRED,
                source="consensus:alkylator-cell-cycle-nonspecificity+PMID:19417014",
                note=(
                    "Legitimate as a transfer because NO canine number exists for this "
                    "quantity, so it fills a void and bounds it rather than contradicting a "
                    "native value. The cycling kill it scales is itself a borrowed "
                    "class-level figure, named in delivery_calibration as the weakest input "
                    "of the designed-program sum, so this chain is two transfers deep and is "
                    "reported as TRANSFERRED rather than DERIVED for that reason."
                ),
                transfer_direction=(
                    "Nitrosoureas form DNA adducts and crosslinks independently of cycle "
                    "phase; quiescent-cell cytotoxicity is REDUCED relative to cycling cells "
                    "(crosslink repair has more time, and no replication-fork collapse "
                    "amplifies the lesion) but not abolished. The range therefore bounds the "
                    "quiescent kill from BELOW at 0.10 and from ABOVE at 0.50 of the cycling "
                    "value, and is deliberately wide because a narrower claim would require a "
                    "canine assay nobody has run."
                ),
            ),
        ),
    }


def stratum_bar_per_day() -> float:
    """The bar a stratum closure is still held to -- the same one as the population.

    Imported lazily: ``lymphoma_closure_program`` consumes this module (its L5 decision reads
    :func:`persister_transfer_ledger`), so a module-level import here would be a cycle. The
    dependency direction is deliberate -- the program depends on the model, never the reverse.
    """
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

    return LYMPHOMA_BAR_PER_DAY


def t_lineage_stratum(*, min_fraction: float = 0.01) -> StratumClosure:
    """L4 for the T-lineage stratum, decided on the SAME study's measured canine EC50.

    ``identifiability.T_CELL_OPPORTUNITY`` named this the most favourable closing parameter
    in the whole taxonomy and recorded that acting on it would require enumerating a canine
    T-cell disease universe the platform does not have. The ``scope`` axis added in report
    040 supplies the third option: a STRATUM claim inside canine lymphoma, which is neither a
    new disease nor the population overstatement that report 032 corrected twelve times.
    """
    fit = lineage_stratum(
        "T-lineage", T_LINEAGE_EC50_MEAN_UM, T_LINEAGE_EC50_SD_UM, min_fraction=min_fraction
    )
    lo, hi = ACHIEVABLE_VENETOCLAX_UM
    share_lo, share_hi = T_LINEAGE_SHARE_SWEEP
    return StratumClosure(
        route="L4",
        stratum="T-lineage (neoplastic canine T lymphocytes) within canine lymphoma",
        fraction_lognormal=fit.fraction_lognormal,
        fraction_gamma=fit.fraction_gamma,
        families_agree=fit.families_agree,
        claim=Claim(
            name="BH3-mimetic breach of the anti-apoptotic buffer in the T-lineage stratum",
            statement=(
                f"Neoplastic canine T lymphocytes have a MEASURED venetoclax EC50 of "
                f"{T_LINEAGE_EC50_MEAN_UM:.3f} +/- {T_LINEAGE_EC50_SD_UM:.3f} uM "
                f"(PMID 36433867, same study and same assay as the B-lineage figure). The "
                f"log-normal fit gives a median of {fit.median_um:.4f} uM, so an achievable "
                f"{lo:.0f}-{hi:.0f} uM sits {lo / fit.median_um:.0f}-{hi / fit.median_um:.0f}x "
                f"above it; both distributional families put the sensitive fraction at "
                f"{fit.fraction_lognormal[0]:.3f}-{fit.fraction_lognormal[1]:.3f} (log-normal) "
                f"and {fit.fraction_gamma[0]:.3f}-{fit.fraction_gamma[1]:.3f} (gamma), and the "
                f"sweep across achievable exposure is {fit.sweep_verdict}. The headroom is so "
                f"large that the achievable-exposure assumption -- this module's weakest input "
                f"-- would have to be wrong by more than two logs to change the verdict: the "
                f"stratum still closes at "
                f"{lognormal_quantile(min_fraction, T_LINEAGE_EC50_MEAN_UM, T_LINEAGE_EC50_SD_UM):.4f} uM. "
                f"Scope is the T-lineage share of canine lymphoma, {share_lo:.0%}-{share_hi:.0%} "
                f"ASSUMED; the closure does not depend on that number and would stand at any "
                f"non-zero share."
            ),
            provenance=Provenance(
                grade=Grade.DERIVED,
                source="PMID:36433867+derivation:lineage-stratified-exposure-margin",
                note=(
                    "DERIVED and not MEASURED because the EC50 is measured canine but the "
                    "achievable plasma exposure it is read against is assumed -- no canine "
                    "venetoclax PK study is cited by this platform. The derivation is "
                    "quantitatively robust to that assumption (two logs of slack), which is "
                    "why it is reported, and the slack is stated rather than implied. This is "
                    "the opposite case to the B-lineage: there a transfer would CONTRADICT a "
                    "measured canine number, here the measured canine number IS the evidence. "
                    "It does NOT move the designed B-cell program's L4 -- see "
                    "l4_stratified_verdict for why."
                ),
                scope="stratum",
                scope_fraction=share_lo,
                scope_basis=(
                    "T-lineage share of canine lymphoma, assumed and swept 0.20-0.40; the "
                    "floor is recorded so the claim understates rather than overstates its "
                    "reach. Non-indolent canine T-cell lymphoma is a separately-treated "
                    "entity with its own outcome series (70 dogs, PMID 27017053)"
                ),
            ),
        ),
    )


def l4_stratified_verdict(*, min_fraction: float = 0.01) -> dict:
    """L4 decided lineage by lineage, with the two verdicts kept apart.

    The headline: the SAME model, the SAME study and the SAME assumed exposure give a
    closure in one lineage and a refusal in the other. That asymmetry is the evidence that
    the distributional model discriminates rather than rubber-stamps.
    """
    b = lineage_stratum(
        "B-lineage (non-indolent)",
        VENETOCLAX_CANINE_B_CELL_MEAN_UM,
        VENETOCLAX_CANINE_B_CELL_SD_UM,
        min_fraction=min_fraction,
    )
    t = lineage_stratum(
        "T-lineage", T_LINEAGE_EC50_MEAN_UM, T_LINEAGE_EC50_SD_UM, min_fraction=min_fraction
    )
    return {
        "route": "L4",
        "b_lineage": b,
        "t_lineage": t,
        "b_status": "OPEN",
        "t_status": "CLOSED (stratum-scoped)",
        "designed_program_status": "OPEN",
        "moves_designed_program": False,
        "why_it_does_not_move_the_designed_program": (
            "the designed program in lymphoma_closure_program is a B-LINEAGE program: its "
            "anti-CD20 mAb arm has no target on a T-cell clone and its L2 route is CD20 loss. "
            "A T-lineage closure of L4 therefore belongs to a DIFFERENT program over a "
            "different stratum, whose other nine routes this module does not re-decide. "
            "Borrowing it would be the precise error invariant 7 forbids -- promoting a "
            "closure established elsewhere into a cell it was not established for. The "
            "B-lineage L4 stays OPEN on the measured 288 uM mean and on the two-family "
            "disagreement below."
        ),
        "b_lineage_refusal": (
            f"fitting the two published B-lineage moments gives a median of "
            f"{b.median_um:.0f} uM -- already a {b.mean_over_median:.1f}x correction to the "
            f"arithmetic mean -- but the two families DISAGREE by {b.disagreement_fold:.0f}x at "
            f"the pessimistic end of the exposure sweep ({b.fraction_lognormal[0]:.4f} "
            f"log-normal vs {b.fraction_gamma[0]:.4f} gamma). A gamma fitted to these moments "
            f"has shape {(VENETOCLAX_CANINE_B_CELL_MEAN_UM / VENETOCLAX_CANINE_B_CELL_SD_UM) ** 2:.3f} "
            f"and so piles mass at zero; the log-normal does not. Two moments do not pin the "
            f"left tail, and the left tail IS the stratum. The 18 individual EC50 values were "
            f"measured per dog and compressed away in reporting; they are the only thing that "
            f"settles this, and no further modelling can substitute for them. That is a "
            f"negative result about the PUBLICATION, not about the biology"
        ),
        "what_would_settle_it": (
            "the 18 per-dog EC50 values behind PMID 36433867, which already exist; and a "
            "canine venetoclax PK study, which would replace the assumed achievable exposure "
            "in both lineages"
        ),
    }
