"""Reference drug-combination synergy models.

This module implements the five synergy frameworks named in the mission brief
and makes their *differing null models* explicit, because they answer different
questions and will disagree on the same data by design:

======================  ===========================================  ==================
Model                   Null (no-interaction) expectation            Scale / reading
======================  ===========================================  ==================
Highest Single Agent    ``E = max(E_a, E_b)``                         excess effect
Bliss independence      ``E = E_a + E_b - E_a*E_b`` (prob. indep.)    excess effect
Loewe additivity        implicit: ``d_a/D_a(E) + d_b/D_b(E) = 1``     CI (1=additive)
Chou-Talalay (CI)       Loewe null on median-effect (Hill) curves     CI (1=additive)
ZIP                     Bliss null on Hill-smoothed monotherapy       delta-score
======================  ===========================================  ==================

Key assumptions (shared)
------------------------
* "Effect" is the *fraction affected* ``fa`` in ``[0, 1)`` (e.g. fractional
  growth inhibition or kill). Monotonic, sigmoid dose-response is assumed.
* Doses are positive, on the same concentration units for both agents.
* HSA and Bliss are *effect-based* (need only the observed single-agent
  effects at the combination doses). Loewe/CI are *dose-based* (need the full
  monotherapy curves to invert effect -> dose). This is why they can disagree:
  Bliss ignores the shape/potency of each curve, Loewe does not. For a drug
  combined with *itself*, Loewe correctly reports additivity (CI=1) while Bliss
  reports apparent synergy -- a textbook discriminating case, tested below.

References
----------
Bliss CI (1939); Loewe S (1953); Chou & Talalay (1984) Adv Enzyme Regul;
Berenbaum MC (1989) Pharmacol Rev; Yadav et al. (2015) Comput Struct Biotechnol J
(ZIP). Implementations here are independent re-derivations, not ports.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

__all__ = [
    "HillCurve",
    "bliss_excess",
    "chou_talalay_index",
    "classify",
    "fit_median_effect",
    "hsa_excess",
    "loewe_combination_index",
    "synthetic_dose_matrix",
    "zip_delta_score",
]

_EPS = 1e-12


@dataclass(frozen=True)
class HillCurve:
    """Monotherapy dose-response as a Hill / median-effect curve.

    ``fa(d) = emax * d**hill / (d**hill + ec50**hill)``

    with ``fa`` the fraction affected. ``emax`` is the attainable maximal
    effect (``<= 1``); ``ec50`` the dose at half of ``emax``; ``hill`` the slope
    (``m`` in Chou-Talalay). The curve is invertible on ``fa in (0, emax)``.
    """

    ec50: float
    hill: float
    emax: float = 1.0

    def __post_init__(self) -> None:
        if self.ec50 <= 0:
            raise ValueError("ec50 must be positive")
        if self.hill <= 0:
            raise ValueError("hill slope must be positive")
        if not 0 < self.emax <= 1:
            raise ValueError("emax must lie in (0, 1]")

    def effect(self, dose: np.ndarray | float) -> np.ndarray:
        """Fraction affected at ``dose`` (vectorised, dose >= 0)."""
        d = np.asarray(dose, dtype=float)
        if np.any(d < 0):
            raise ValueError("dose must be nonnegative")
        num = d**self.hill
        return self.emax * num / (num + self.ec50**self.hill + _EPS)

    def dose_for_effect(self, fa: np.ndarray | float) -> np.ndarray:
        """Invert the curve: dose producing fraction affected ``fa``.

        Returns ``+inf`` where ``fa >= emax`` (effect unreachable by this agent),
        which makes Loewe/CI treat that agent as contributing zero dose-share.
        """
        fa_arr = np.asarray(fa, dtype=float)
        if np.any(fa_arr < 0) or np.any(fa_arr >= 1):
            raise ValueError("fa must lie in [0, 1)")
        out = np.full(fa_arr.shape, np.inf, dtype=float)
        reachable = fa_arr < self.emax - _EPS
        r = fa_arr[reachable]
        # d = ec50 * ( (fa/emax) / (1 - fa/emax) )**(1/hill)
        ratio = (r / self.emax) / (1.0 - r / self.emax + _EPS)
        out[reachable] = self.ec50 * ratio ** (1.0 / self.hill)
        return out if out.ndim else out.reshape(())


def fit_median_effect(doses: np.ndarray, fa: np.ndarray) -> HillCurve:
    """Fit a Hill curve by the median-effect (Chou-Talalay) linearisation.

    The median-effect equation ``fa/(1-fa) = (d/ec50)**hill`` is linear in log
    space: ``log(fa/(1-fa)) = hill*log(d) - hill*log(ec50)``. We fit by ordinary
    least squares on points with ``0 < fa < 1`` and ``d > 0``.

    ``emax`` is fixed at 1.0 by construction: the median-effect / Chou-Talalay
    framework *defines* ``fa`` as the fraction affected relative to full effect,
    so the asymptote is 1 by definition. Agents that are genuinely sub-maximal
    (a true plateau below 1) violate this assumption and need a bounded
    nonlinear fit that estimates ``emax`` instead; that is a documented
    limitation, not something to paper over by rescaling to the observed max
    (which would silently inflate potency). This closed form is deterministic,
    dependency-free, and exactly recovers a clean emax=1 Hill curve (tested).
    """
    doses = np.asarray(doses, dtype=float)
    fa = np.asarray(fa, dtype=float)
    if doses.shape != fa.shape:
        raise ValueError("doses and fa must have the same shape")
    if doses.ndim != 1 or doses.size < 2:
        raise ValueError("need at least two 1-D points")

    f = np.clip(fa, _EPS, 1.0 - _EPS)
    mask = (doses > 0) & (fa > 0) & (fa < 1.0)
    if mask.sum() < 2:
        raise ValueError("need >=2 points with 0<fa<1 and d>0 to fit")
    x = np.log(doses[mask])
    y = np.log(f[mask] / (1.0 - f[mask]))
    slope, intercept = np.polyfit(x, y, 1)
    if slope <= 0:
        raise ValueError("fitted slope <= 0; data are not monotonic increasing")
    hill = float(slope)
    ec50 = float(np.exp(-intercept / slope))
    return HillCurve(ec50=ec50, hill=hill, emax=1.0)


def _validate_effects(*arrays: np.ndarray) -> list[np.ndarray]:
    out = []
    for a in arrays:
        arr = np.asarray(a, dtype=float)
        if np.any(arr < -_EPS) or np.any(arr > 1 + 1e-6):
            raise ValueError("effects (fraction affected) must lie in [0, 1]")
        out.append(np.clip(arr, 0.0, 1.0))
    return out


def hsa_excess(fa_a: np.ndarray, fa_b: np.ndarray, fa_combo: np.ndarray) -> np.ndarray:
    """Highest Single Agent excess: ``fa_combo - max(fa_a, fa_b)``.

    Positive => the combination beats the better single agent. The weakest
    null; a combination can be "HSA-synergistic" yet merely additive by Bliss.
    """
    fa_a, fa_b, fa_combo = _validate_effects(fa_a, fa_b, fa_combo)
    return fa_combo - np.maximum(fa_a, fa_b)


def bliss_excess(fa_a: np.ndarray, fa_b: np.ndarray, fa_combo: np.ndarray) -> np.ndarray:
    """Bliss independence excess: ``fa_combo - (fa_a + fa_b - fa_a*fa_b)``.

    Null = the two agents act on independent targets like independent survival
    probabilities. Positive => synergy, negative => antagonism. Ignores curve
    shape, so a drug combined with itself looks synergistic (see tests).
    """
    fa_a, fa_b, fa_combo = _validate_effects(fa_a, fa_b, fa_combo)
    expected = fa_a + fa_b - fa_a * fa_b
    return fa_combo - expected


def loewe_combination_index(
    curve_a: HillCurve,
    curve_b: HillCurve,
    dose_a: np.ndarray | float,
    dose_b: np.ndarray | float,
    fa_combo: np.ndarray | float,
) -> np.ndarray:
    """Loewe Combination Index at an observed combination point.

    ``CI = dose_a / D_a(fa_combo) + dose_b / D_b(fa_combo)`` where ``D_x(E)`` is
    the monotherapy dose of agent ``x`` producing the *observed* combination
    effect. ``CI < 1`` synergy, ``CI = 1`` additivity, ``CI > 1`` antagonism.

    Dose-based: it asks "could each agent alone, at its own potency, have reached
    this effect?" A self-combination gives CI=1 exactly (tested).
    """
    da = np.asarray(dose_a, dtype=float)
    db = np.asarray(dose_b, dtype=float)
    (fc,) = _validate_effects(fa_combo)
    Da = curve_a.dose_for_effect(fc)
    Db = curve_b.dose_for_effect(fc)
    # Where an agent cannot reach fa_combo alone (D=inf), its share -> 0.
    share_a = np.where(np.isfinite(Da), da / np.where(Da == 0, _EPS, Da), 0.0)
    share_b = np.where(np.isfinite(Db), db / np.where(Db == 0, _EPS, Db), 0.0)
    return share_a + share_b


def chou_talalay_index(
    doses_a: np.ndarray,
    fa_a: np.ndarray,
    doses_b: np.ndarray,
    fa_b: np.ndarray,
    dose_a: float,
    dose_b: float,
    fa_combo: float,
) -> dict[str, float]:
    """Chou-Talalay Combination Index from monotherapy data.

    Fits median-effect (Hill) curves to each agent's monotherapy series, then
    evaluates the Loewe CI at the combination point. Returns the CI plus the
    fitted ``(ec50, hill)`` of each agent so the caller can audit the fit.

    This is Loewe additivity specialised to median-effect curves; CI from this
    function and :func:`loewe_combination_index` on the same fitted curves agree
    to machine precision (tested).
    """
    ca = fit_median_effect(doses_a, fa_a)
    cb = fit_median_effect(doses_b, fa_b)
    ci = float(loewe_combination_index(ca, cb, dose_a, dose_b, fa_combo))
    return {
        "combination_index": ci,
        "ec50_a": ca.ec50,
        "hill_a": ca.hill,
        "ec50_b": cb.ec50,
        "hill_b": cb.hill,
    }


def zip_delta_score(
    doses_a: np.ndarray,
    doses_b: np.ndarray,
    response: np.ndarray,
) -> dict[str, np.ndarray | float]:
    """ZIP (Zero Interaction Potency) delta-score over a full dose matrix.

    ``response[i, j]`` = fraction affected at ``(doses_a[i], doses_b[j])``; row 0
    and column 0 are the zero-dose axes (monotherapies and the untreated
    control at ``[0, 0]``).

    Procedure (Yadav et al. 2015):
      1. Fit Hill curves to the two monotherapy series (first row, first col).
      2. Reference surface = Bliss combination of the *fitted* monotherapy
         effects: ``y_ref = y_a + y_b - y_a*y_b``. (ZIP's null is Bliss applied
         to potency-smoothed single-agent curves -- hence it agrees with
         :func:`bliss_excess` when no smoothing is needed, tested.)
      3. delta[i, j] = response[i, j] - y_ref[i, j]; score = 100 * mean(delta)
         over the combination block (excluding the monotherapy axes).

    Returns the per-point ``delta`` matrix and the scalar ``score``. A positive
    score indicates net synergy under the ZIP null.
    """
    doses_a = np.asarray(doses_a, dtype=float)
    doses_b = np.asarray(doses_b, dtype=float)
    (resp,) = _validate_effects(response)
    resp = np.asarray(resp, dtype=float)
    if resp.shape != (doses_a.size, doses_b.size):
        raise ValueError("response shape must be (len(doses_a), len(doses_b))")
    if doses_a[0] != 0 or doses_b[0] != 0:
        raise ValueError("doses_a[0] and doses_b[0] must be 0 (control axes)")

    curve_a = fit_median_effect(doses_a[1:], resp[1:, 0])
    curve_b = fit_median_effect(doses_b[1:], resp[0, 1:])
    y_a = curve_a.effect(doses_a)[:, None]
    y_b = curve_b.effect(doses_b)[None, :]
    y_ref = y_a + y_b - y_a * y_b
    delta = resp - y_ref
    combo = delta[1:, 1:]
    return {
        "delta": delta,
        "score": float(100.0 * combo.mean()),
        "ec50_a": curve_a.ec50,
        "hill_a": curve_a.hill,
        "ec50_b": curve_b.ec50,
        "hill_b": curve_b.hill,
    }


def classify(score: float, metric: str, tol: float = 1e-3) -> str:
    """Label a synergy value as synergy / additive / antagonism.

    ``metric`` is ``"ci"`` (Loewe/Chou-Talalay, 1 = additive) or ``"excess"``
    (Bliss/HSA/ZIP-delta, 0 = additive). ``tol`` is the additive dead-band.
    """
    if metric == "ci":
        if score < 1 - tol:
            return "synergy"
        if score > 1 + tol:
            return "antagonism"
        return "additive"
    if metric == "excess":
        if score > tol:
            return "synergy"
        if score < -tol:
            return "antagonism"
        return "additive"
    raise ValueError("metric must be 'ci' or 'excess'")


def synthetic_dose_matrix(
    curve_a: HillCurve,
    curve_b: HillCurve,
    doses_a: np.ndarray,
    doses_b: np.ndarray,
    interaction: float = 0.0,
    noise: float = 0.0,
    seed: int | None = None,
) -> np.ndarray:
    """Generate a SYNTHETIC combination response matrix for software testing.

    NOT biological data. The ground truth is a Bliss reference plus a controlled
    multiplicative interaction term so tests can check that each metric recovers
    the injected sign of interaction:

    ``y = y_a + y_b - y_a*y_b + interaction * y_a * y_b * (1 - y_a - y_b + y_a*y_b)``

    ``interaction > 0`` injects synergy, ``< 0`` antagonism, ``= 0`` exact Bliss
    independence. Optional Gaussian ``noise`` (std, on fa) is clipped to [0, 1).
    Row/col 0 are the zero-dose control axes.
    """
    doses_a = np.asarray(doses_a, dtype=float)
    doses_b = np.asarray(doses_b, dtype=float)
    y_a = curve_a.effect(doses_a)[:, None]
    y_b = curve_b.effect(doses_b)[None, :]
    bliss = y_a + y_b - y_a * y_b
    y = bliss + interaction * (y_a * y_b) * (1.0 - bliss)
    if noise:
        rng = np.random.default_rng(seed)
        y = y + rng.normal(0.0, noise, size=y.shape)
    return np.clip(y, 0.0, 1.0 - 1e-9)
