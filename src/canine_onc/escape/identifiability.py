"""Structural identifiability: can the measured data determine the closing parameter?

``calibration`` reports, per (disease, route) cell, whether a measured canine value for
the closing parameter exists. For 140 of 144 OPEN cells it does not, and the honest
verdict has been "UNCALIBRATED -- no canine measurement". That is true but weak: it does
not distinguish

* a parameter that *would* be pinned down if someone ran the obvious assay, from
* a parameter that **cannot** be recovered from the data that exists, however much more
  of it is collected, because the available observable is not a function of it (or is a
  function of it only jointly with other unknowns).

The second case is a *structural* result, not a data gap, and it is strictly stronger:
it says which experiment is needed, and proves that the cheaper one will not do. This
module computes it for the persister route (L5), the largest OPEN block (24 cells) and
the only route with a measured canine quantity bounding its timescale.

The L5 case
-----------
``persister`` derives the result that the on-therapy eradication rate is **capped at
``beta + kp``** regardless of cytotoxic dose, where ``beta`` is the dormancy-exit
(wake-up) rate and ``kp`` a persister-directed kill. Closing L5 therefore requires
knowing ``beta``.

The measured canine quantity is the MRD molecular-relapse **lead time**: molecular
relapse is detectable 42-168 days before clinical manifestation in canine lymphoma
(PMID:42847792). Off therapy the two-state system is

    dP/dt = (g - alpha) P + beta  Q
    dQ/dt =      alpha  P - beta  Q

whose dominant eigenvalue is

    lambda_off = [ (g - alpha - beta) + sqrt((g - alpha - beta)^2 + 4 beta g) ] / 2

and the lead time to grow ``L`` decades from the molecular to the clinical detection
threshold is ``t_lead = ln(10) L / lambda_off``.

``beta`` *does* appear in ``lambda_off`` (as ``beta -> 0`` it tends to ``g - alpha``;
as ``beta -> inf`` it tends to ``g``), so this is not a case of the parameter being
absent from the observable. It is a case of **under-determination**: one measured
number against three unknowns (``g``, ``alpha``, ``beta``), with ``L`` itself not
measured. :func:`beta_consistent_with_lead_time` computes the consistent set, and it
spans orders of magnitude -- so the cap ``beta + kp`` has no useful lower bound and L5
cannot be closed on this observable.

Why this matters for honesty
----------------------------
It converts "we lack a measurement" into "this measurement cannot answer the question,
and here is the one that can". Per AGENTS.md invariant 3, the falsifying/confirming
experiment is named: the on-therapy decline rate converges to ``-(beta + kp)``, so
**serial MRD sampled during remission** -- rather than at relapse -- measures the cap
directly. That is a different sampling schedule on an assay that already exists.

Limitations
-----------
* The decade gap ``L`` between molecular and clinical detection thresholds is an assay
  characteristic and is **not** measured in the cited source. It is therefore swept over
  a range rather than fixed, and the non-identifiability conclusion is reported only if
  it holds across that whole range (:func:`persister_identifiability`).
* This is structural (can the parameter be recovered in principle from this observable)
  rather than practical identifiability (precision given noise). A parameter that fails
  structurally also fails practically; the converse does not hold.
* Nothing here closes or opens a route by itself. It explains *why* a route's state is
  what it is, and what would change it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum

__all__ = [
    "IdentifiabilityVerdict",
    "ParameterSupport",
    "beta_consistent_with_lead_time",
    "lead_time_days",
    "off_therapy_rate",
    "persister_identifiability",
    "required_observable",
]


class IdentifiabilityVerdict(str, Enum):
    """Whether the closing parameter can be recovered from the available observable."""

    IDENTIFIED = "the observable pins the closing parameter to a useful range"
    NON_IDENTIFIABLE = (
        "the observable is consistent with closing-parameter values spanning orders of "
        "magnitude; it cannot decide the route"
    )
    ABSENT = "the closing parameter does not appear in the observable at all"


def off_therapy_rate(g: float, alpha: float, beta: float) -> float:
    """Dominant eigenvalue (per day) of the off-therapy two-state system.

    ``g`` proliferating growth rate, ``alpha`` entry into dormancy, ``beta`` exit from
    dormancy. Returns the asymptotic net regrowth rate, which lies in
    ``(g - alpha, g)``: dormancy slows observed regrowth without abolishing it.
    """
    if g <= 0 or alpha < 0 or beta < 0:
        raise ValueError("g must be positive; alpha and beta non-negative")
    trace = g - alpha - beta
    # det = -beta*g <= 0, so the discriminant is non-negative and the roots are real.
    disc = trace * trace + 4.0 * beta * g
    return (trace + math.sqrt(disc)) / 2.0


def lead_time_days(g: float, alpha: float, beta: float, log10_gap: float) -> float:
    """Days to grow ``log10_gap`` decades off therapy, i.e. the MRD-to-clinical lead time."""
    if log10_gap <= 0:
        raise ValueError("log10_gap must be positive")
    rate = off_therapy_rate(g, alpha, beta)
    if rate <= 0:
        raise ValueError("no net regrowth off therapy; a lead time is undefined")
    return math.log(10.0) * log10_gap / rate


@dataclass(frozen=True)
class ParameterSupport:
    """The set of closing-parameter values consistent with a measured observable."""

    parameter: str
    lo: float | None
    hi: float | None
    decades_spanned: float
    n_consistent: int
    n_tested: int

    @property
    def is_useful(self) -> bool:
        """A support spanning less than one decade is treated as pinning the parameter."""
        return self.lo is not None and self.decades_spanned < 1.0


def beta_consistent_with_lead_time(
    *,
    lead_days_lo: float,
    lead_days_hi: float,
    g_values: tuple[float, ...],
    alpha_values: tuple[float, ...],
    beta_values: tuple[float, ...],
    log10_gap: float,
) -> ParameterSupport:
    """Which ``beta`` values reproduce the measured lead-time window.

    Sweeps the nuisance parameters (``g``, ``alpha``) as well: a ``beta`` is consistent
    if *any* combination reproduces a lead time inside the measured window. That is the
    correct test for identifiability -- a parameter is only pinned if no nuisance value
    can rescue the alternatives.
    """
    ok: list[float] = []
    tested = 0
    for beta in beta_values:
        tested += 1
        for g in g_values:
            for alpha in alpha_values:
                try:
                    t = lead_time_days(g, alpha, beta, log10_gap)
                except ValueError:
                    continue
                if lead_days_lo <= t <= lead_days_hi:
                    ok.append(beta)
                    break
            else:
                continue
            break
    if not ok:
        return ParameterSupport("beta (dormancy exit, 1/day)", None, None, 0.0, 0, tested)
    lo, hi = min(ok), max(ok)
    decades = math.log10(hi / lo) if lo > 0 else float("inf")
    return ParameterSupport("beta (dormancy exit, 1/day)", lo, hi, decades, len(ok), tested)


# Grids are deliberately wide: a narrow grid could manufacture identifiability by
# excluding the values that defeat it.
_G_GRID = (0.041, 0.062, 0.090, 0.120, 0.247)
_ALPHA_GRID = (0.01, 0.02, 0.05, 0.10, 0.20, 0.40)
_BETA_GRID = (0.001, 0.005, 0.01, 0.05, 0.10, 0.50, 1.0, 5.0)
# Decades between the MRD (ASO-PCR/NGS) and clinical detection thresholds. Not measured
# in the cited source, so swept.
_LOG_GAP_GRID = (3.0, 3.5, 4.0, 4.5, 5.0)

# PMID:42847792 -- molecular relapse detectable 42-168 d before clinical manifestation.
MRD_LEAD_DAYS = (42.0, 168.0)


def persister_identifiability(
    *,
    lead_days: tuple[float, float] = MRD_LEAD_DAYS,
    log10_gap_values: tuple[float, ...] = _LOG_GAP_GRID,
) -> tuple[IdentifiabilityVerdict, dict[float, ParameterSupport], str]:
    """Can the MRD lead time identify ``beta``, the parameter that caps L5 eradication?

    Returns the verdict, the per-assay-gap support for ``beta``, and a one-line
    explanation. The verdict is NON_IDENTIFIABLE only if it holds for **every** assay
    gap swept, so the conclusion cannot be an artefact of one assumed gap.
    """
    supports = {
        gap: beta_consistent_with_lead_time(
            lead_days_lo=lead_days[0],
            lead_days_hi=lead_days[1],
            g_values=_G_GRID,
            alpha_values=_ALPHA_GRID,
            beta_values=_BETA_GRID,
            log10_gap=gap,
        )
        for gap in log10_gap_values
    }
    worst = max(s.decades_spanned for s in supports.values())
    if all(s.is_useful for s in supports.values()):
        verdict = IdentifiabilityVerdict.IDENTIFIED
        why = f"beta is pinned to within {worst:.2f} decades across every assay gap swept"
    else:
        verdict = IdentifiabilityVerdict.NON_IDENTIFIABLE
        why = (
            f"beta spans up to {worst:.1f} orders of magnitude within the measured "
            f"{lead_days[0]:.0f}-{lead_days[1]:.0f} d lead-time window, so the cap "
            f"beta+kp has no useful lower bound and L5 cannot be decided on this observable"
        )
    return verdict, supports, why


def required_observable() -> str:
    """The measurement that *would* identify the L5 cap, per the model's own structure."""
    return (
        "The on-therapy decline rate converges to -(beta + kp) as cytotoxic dose rises "
        "(persister.eradication_rate_cap). Serial MRD sampled DURING remission therefore "
        "measures the cap directly, whereas MRD sampled at relapse measures off-therapy "
        "regrowth and cannot. The required change is a sampling schedule on an existing "
        "assay (ASO-PCR/NGS), not a new assay: quantify the MRD decay slope across "
        "successive on-therapy cycles in dogs in clinical remission. A slope steeper than "
        "the growth bar would close L5; a plateau would confirm it open and measure how "
        "deep the dormancy is."
    )


# ---------------------------------------------------------------------------
# The ten-route sweep.
#
# For each route: is the closing parameter recoverable from an observable that
# canine data can supply? The verdict follows from the MODEL'S OWN STRUCTURE --
# how many unknowns the closing parameter is entangled with -- not from a survey
# of the literature, which would date immediately.
#
# Citations are PMIDs already carried and verified elsewhere in this package; this
# table adds no new empirical claim of its own.
# ---------------------------------------------------------------------------


class ObservableStatus(str, Enum):
    """How the closing parameter relates to what a canine assay can read off."""

    DIRECT = "a single quantity an existing canine assay reads off directly"
    COMPOSITE_IDENTIFIABLE = (
        "a combination of several quantities, all of which canine assays can supply"
    )
    COMPOSITE_UNDERDETERMINED = (
        "entangled with more unknowns than the available observables can separate"
    )
    REFUTED = "a canine experiment has already tested this closure route and it failed"


@dataclass(frozen=True)
class RouteIdentifiability:
    """Whether a route's closing parameter can be recovered from canine data."""

    route_tag: str
    model_module: str
    closing_parameter: str
    status: ObservableStatus
    required_observable: str
    blocking_unknowns: tuple[str, ...]
    canine_evidence: str

    @property
    def closure_is_computable(self) -> bool:
        """True only when the parameter could actually be put in and a verdict read out."""
        return self.status in (
            ObservableStatus.DIRECT,
            ObservableStatus.COMPOSITE_IDENTIFIABLE,
        )


_SWEEP: tuple[RouteIdentifiability, ...] = (
    RouteIdentifiability(
        "L1",
        "efflux_kinetics",
        "efflux pump level P (and ratio rho) vs influx",
        ObservableStatus.REFUTED,
        "P-glycoprotein expression/activity in tumour cells, plus the clinical effect of "
        "reversing it",
        (),
        "Both halves exist in dogs and they disagree with closure: P-gp activity is LOW at "
        "diagnosis and rises only after chemotherapy (PMID:25600546, PMID:33518631), and "
        "PSC833/valspodar fully reverses the phenotype in canine cells (PMID:24975508) yet "
        "the canine valspodar randomised trial was NEGATIVE. The parameter is measurable; "
        "the closure is refuted by outcome, which outranks a favourable model.",
    ),
    RouteIdentifiability(
        "L2",
        "driver_addiction",
        "oncogene-addiction depth delta",
        ObservableStatus.COMPOSITE_UNDERDETERMINED,
        "delta = (1 - lambda_treated/g0)/i: needs treated net growth, UNTREATED growth g0, "
        "and the in vivo target-inhibition fraction i",
        ("g0 (untreated growth rate)", "i (in vivo target inhibition)"),
        "Treated outcomes are measured (toceranib pivotal, PMID:19470739). g0 is not and "
        "largely cannot be: serially imaging an untreated canine tumour to extinction is "
        "not an ethical study design, so the denominator of delta is structurally "
        "unavailable rather than merely missing.",
    ),
    RouteIdentifiability(
        "L3",
        "bypass_kinetics",
        "compensatory-flux gain c at primary fraction p",
        ObservableStatus.COMPOSITE_UNDERDETERMINED,
        "pathway flux through the bypass node before and after primary-node inhibition, in "
        "the same tumour",
        ("paired intra-tumour flux measurement", "p (primary-node inhibited fraction)"),
        "Requires paired biopsies with quantitative phospho-signalling on both nodes. "
        "Canine TRAF3/NF-kB founder frequencies are measured (PMID:39922874) but a "
        "frequency is not a flux.",
    ),
    RouteIdentifiability(
        "L4",
        "apoptotic_priming",
        "anti-apoptotic buffer vs tolerable exposure",
        ObservableStatus.DIRECT,
        "FUNCTIONAL BH3-mimetic EC50 on the tumour's own cells, read against an achievable "
        "exposure -- NOT BCL-2 protein quantification, which the canine data shows does not "
        "predict sensitivity",
        (),
        "BH3-mimetic sensitivity IS directly assayable in canine lymphoid cells and the "
        "canine EC50s are on record (PMID:36433867). The measurement is lineage-splitting "
        "and it CONTRADICTS closure for B-cell disease: neoplastic canine T lymphocytes are "
        "venetoclax-sensitive (EC50 0.023 +/- 0.018 uM) while most non-indolent B-cell "
        "cancers are resistant (EC50 288 +/- 700 uM), ~4 orders of magnitude apart. So the "
        "one directly-measurable closing parameter in the taxonomy, applied to the one OPEN "
        "lymphoid L4 cell (a B-cell program), returns a measured refusal rather than a "
        "closure. The same paper reports BCL2 protein detection was NOT associated with "
        "sensitivity, so the immunoblot is not the observable; the functional EC50 is.",
    ),
    RouteIdentifiability(
        "L5",
        "persister",
        "persister reversion/eradication rate kp (cap beta+kp)",
        ObservableStatus.COMPOSITE_UNDERDETERMINED,
        "the ON-THERAPY MRD decay slope, which converges to -(beta+kp)",
        ("beta (dormancy exit rate)",),
        "The available canine observable is the MRD lead time BEFORE clinical relapse "
        "(PMID:42847792), which constrains off-therapy regrowth. beta spans ~4 orders of "
        "magnitude inside that window (see persister_identifiability), so the cap is not "
        "bounded. The needed observable is a sampling-schedule change, not a new assay.",
    ),
    RouteIdentifiability(
        "L6",
        "sanctuary",
        "delivered-fraction phi at the sanctuary site",
        ObservableStatus.DIRECT,
        "site-to-plasma drug concentration ratio (e.g. CSF:plasma) for the administered agent",
        (),
        "phi is a concentration ratio and is directly measurable in dogs per agent. It is "
        "agent-specific, so it must be measured for the agent actually administered: the "
        "platform's blocking case is that no canine lomustine PK exists at all "
        "(PMID:20040134), which is a missing measurement rather than an unmeasurable one.",
    ),
    RouteIdentifiability(
        "L7",
        "clonal_coverage",
        "net growth rate of the worst-covered subclone",
        ObservableStatus.COMPOSITE_UNDERDETERMINED,
        "per-subclone growth rates under therapy, i.e. longitudinal clonal tracking",
        ("subclone identity", "per-subclone growth rate"),
        "Needs serial single-cell or deep clonal sequencing through treatment. Canine "
        "founder-mutation frequencies are measured (PMID:39922874) but give the clone "
        "census at one time point, not per-clone kinetics.",
    ),
    RouteIdentifiability(
        "L8",
        "niche_protection",
        "adherent fraction f and niche protection pi",
        ObservableStatus.COMPOSITE_IDENTIFIABLE,
        "co-culture survival of tumour cells on stroma vs suspension, at matched drug "
        "exposure (gives pi), plus the adherent fraction f",
        (),
        "Both are standard in vitro readouts and neither needs a live dog; the canine "
        "mechanistic data simply has not been generated ('unscoped in dogs' is the route's "
        "own text). This is the cheapest unmeasured parameter in the taxonomy.",
    ),
    RouteIdentifiability(
        "L9",
        "immune_dynamics",
        "saturating immune-kill ceiling kmax (checkpoint relief r)",
        ObservableStatus.COMPOSITE_UNDERDETERMINED,
        "effector-to-target kill rate in vivo as a function of checkpoint blockade",
        ("kmax", "r (relief achieved in vivo)"),
        "Canine checkpoint-blockade outcome data exists but an outcome is not a kill rate; "
        "separating kmax from r needs a dose-response in effector function that has not "
        "been run in dogs.",
    ),
    RouteIdentifiability(
        "L10",
        "metabolic_dependency",
        "metabolic plasticity phi (compensatory flux)",
        ObservableStatus.COMPOSITE_UNDERDETERMINED,
        "compensatory flux through the alternative metabolic route after the primary "
        "dependency is blocked",
        ("phi (compensatory flux)",),
        "18F-FDG PET/CT quantifies the glycolytic readout in dogs (PMID:38655687) but not "
        "the compensatory plasticity: a fall in TLG shows the primary route was hit, not "
        "what flux replaced it.",
    ),
)


def route_identifiability() -> tuple[RouteIdentifiability, ...]:
    """The ten-route sweep: which closing parameters are recoverable from canine data."""
    return _SWEEP


# Roadmap, not a closure: the measured canine T-lymphocyte venetoclax EC50 (0.023 uM,
# PMID:36433867) is the most favourable closing parameter anywhere in this analysis, but
# no T-cell lymphoid disease is enumerated among the platform's 22 universes -- the
# lymphoma ledgers are B-cell (their L2 route is CD20 loss). Enumerating canine T-cell
# lymphoma would create a disease whose L4 could be decided on measured canine data
# rather than left open. That is new enumeration work, not a reclassification of an
# existing cell, so it is recorded here rather than acted on.
T_CELL_OPPORTUNITY = (
    "canine T-cell lymphoid neoplasia: venetoclax EC50 0.023 +/- 0.018 uM measured "
    "(PMID:36433867); not currently enumerated as a disease universe"
)


def computable_closures() -> tuple[RouteIdentifiability, ...]:
    """Routes whose closing parameter could actually be supplied and a verdict read out."""
    return tuple(r for r in _SWEEP if r.closure_is_computable)
