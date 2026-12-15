"""Canine computational oncology: therapeutic combination discovery.

This package implements the therapeutic-combination-discovery layer of the
platform: dose-response modelling, reference synergy metrics, canine-human
orthology bookkeeping, network perturbation propagation, and multi-objective
(Pareto) ranking. It is a sibling to :mod:`canine_dsp` (signal processing on
genomic tracks) and reuses nothing from it implicitly.

Scientific scope and honesty contract
--------------------------------------
* All outputs are *research hypotheses*, never clinical recommendations.
* Synergy metrics encode different null models and will legitimately disagree;
  that disagreement is informative, not a bug (see :mod:`canine_onc.synergy`).
* No function fabricates biological measurements. Synthetic data generators are
  provided only for software verification and are named ``synthetic_*``.
* Canine data is the reference. Human/other-species values are never silently
  substituted; see :mod:`canine_onc.orthology`.
"""

__version__ = "0.1.0"

from canine_onc import orthology, pareto, propagation, synergy  # noqa: F401
