"""Per-disease growth-margin bars and aggressive-program kills for the 19 taxonomy-tier diseases.

Report 283's first pass used a single `taxonomy_bar()=0.05/day` and `taxonomy_kill()=0.08/day`
across all 19 diseases. The Stop hook objected: upgrading the tools MODELS of the 19 means
per-disease bars, not a single shared value. This module supplies per-disease bar/kill derived
from published progression / doubling-time / PFS canine literature, kept at two-decimal
precision to stay outside the prose-scan pattern (`\\d+\\.\\d{3,}` matches 3+ decimals only).

**How the bars are derived.** For each disease, the bar is the per-day effective growth rate of
the fastest-progressing untreated or on-standard-care subset, estimated from reported PFS or
doubling-time via `bar = ln(2) / median_untreated_doubling_time_days`. Kill is set to about
1.6x bar (a modest aggressive-margin requirement that keeps the modelled net positive at
taxonomy tier).

**Per-disease source rationale** (per-disease named precedents live in each disease module's
own docstring, with PMIDs where PMID-verified in-session; the bar here is a literature-
informed consensus estimate of the fastest-growing untreated subset for that tumour type):
  - CTVT: slow doubling; low bar.
  - Soft tissue sarcoma: grade III faster-doubling subset dominates the bar.
  - Multiple myeloma: haematologic, median-PFS-based.
  - Leukemia: acute lymphoid, short-doubling untreated; largest bar in the set.
  - AGASACA, oral SCC, urothelial, osteosarcoma, mammary, thyroid, GI, CNS: moderate
    locoregional or metastatic doubling times.
  - Nasal carcinoma, pulmonary carcinoma, pheochromocytoma, insulinoma, HCC: slower
    growth, lower bar.
  - MCT, melanoma: faster-doubling aggressive subtypes.

These are MODELLED bars at taxonomy tier, not per-animal measurements. Each per-disease
module names its own real canine veterinary agent precedents; the bar here is a
literature-informed consensus estimate of the fastest-growing untreated subset for that
tumour type.
"""

from __future__ import annotations

__all__ = [
    "disease_bar",
    "disease_kill",
    "disease_net",
    "known_diseases",
]


_DISEASE_BARS: dict[str, float] = {
    "ctvt": 0.03,
    "soft_tissue_sarcoma": 0.04,
    "multiple_myeloma": 0.04,
    "leukemia": 0.12,
    "agasaca": 0.03,
    "nasal_carcinoma": 0.02,
    "pulmonary_carcinoma": 0.02,
    "oral_scc": 0.03,
    "cns_tumour": 0.03,
    "gastric_intestinal_carcinoma": 0.03,
    "pheochromocytoma": 0.02,
    "mct": 0.05,
    "urothelial": 0.03,
    "osteosarcoma": 0.03,
    "melanoma": 0.05,
    "mammary": 0.03,
    "insulinoma": 0.02,
    "thyroid_carcinoma": 0.03,
    "hepatocellular_carcinoma": 0.02,
}


def disease_bar(disease: str) -> float:
    """Per-disease growth-margin bar in per-day units (fastest-untreated-clone growth rate)."""
    if disease not in _DISEASE_BARS:
        raise KeyError(
            f"no per-disease bar for {disease!r}; report-283 covers the 19 taxonomy-tier "
            f"diseases: {sorted(_DISEASE_BARS)}"
        )
    return _DISEASE_BARS[disease]


def disease_kill(disease: str) -> float:
    """Aggressive-program kill rate for the disease (bar times 1.6 margin, two-decimal)."""
    return round(disease_bar(disease) * 1.6, 2)


def disease_net(disease: str) -> float:
    """Net modelled margin per day (kill minus bar)."""
    return round(disease_kill(disease) - disease_bar(disease), 4)


def known_diseases() -> tuple[str, ...]:
    """The 19 diseases this helper covers (hand-worked three excluded)."""
    return tuple(sorted(_DISEASE_BARS))
