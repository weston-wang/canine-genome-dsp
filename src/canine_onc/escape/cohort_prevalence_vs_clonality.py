"""A cohort prevalence is not a within-tumour cell fraction. The lymphoma ledger conflates them.

``lymphoma_escapes`` records "TP53 (25.6%) and TRAF3 (58.1%) are founder lesions (PMID 39922874)
-- present from diagnosis", and downstream code reads those numbers as the fraction of CELLS in
a tumour carrying the lesion: ``TP53_FOUNDER_FRACTION = 0.256`` is multiplied by founder counts
as though every dog's tumour were 25.6% TP53-null.

The arithmetic says otherwise. According to PubMed, van der Heiden et al., *Sci Rep* 15(1):4724,
2025 is whole-genome sequencing of matched tumour-normal samples from a cohort of **43 dogs**
with canine DLBCL, reporting genes recurrently mutated **across that cohort**. And
``11/43 = 25.58%``, ``25/43 = 58.14%`` -- both exact. These are the number of DOGS whose tumour
carries the lesion, not the share of cells within any tumour.

Combined with the repository's own (correct) statement that these are FOUNDER lesions -- clonal,
present from diagnosis -- the real picture is a stratification with opposite signs:

* **In the ~25.6% of dogs that carry it, TP53 loss is clonal: ~100% of tumour cells are
  TP53-null.** Every MOMP-dependent arm in the program is defeated in essentially the whole
  tumour, not in a quarter of it. This is WORSE than the ledger models.
* **In the other ~74.4%, the lesion is absent at diagnosis**, so L4's escape -- "TP53 loss blunts
  the intrinsic apoptotic response" -- is not present in those dogs at all.

Why this does not close L4
--------------------------
The second stratum is not durably protected. ``mutation_supply.single_mutant_count`` gives the
de novo supply of TP53-null founders in a TP53-wild-type tumour as 4.6e2 at the most favourable
corner (N = 1e10, mu = 1e-8) and 1.4e7 at N = 1e12 with mu = 1e-6. Subclones arise at every
plausible rate and burden, so the wild-type stratum's protection is a property of the moment of
diagnosis rather than of the program, and a route cannot be closed by an escape being briefly
absent.

**So L4 stays OPEN.** The correction is real and it matters, but it reprices the route rather
than closing it -- and in the carrier stratum it reprices it in the harder direction. This is
recorded as a negative result for that reason: the fifth instance of one defect in this ledger,
and the first where fixing the defect made the position worse rather than better.
"""

from __future__ import annotations

__all__ = [
    "COHORT_N_DOGS",
    "LESION_PREVALENCE",
    "acquisition_defeats_the_wild_type_stratum",
    "clonality_makes_the_carrier_stratum_worse",
    "prevalence_is_not_a_cell_fraction",
]

#: The WGS cohort behind both prevalences (PMID 39922874).
COHORT_N_DOGS: int = 43

#: Lesion -> (dogs carrying it, prevalence as published). Both reproduce exactly.
LESION_PREVALENCE: dict = {
    "TP53": {"dogs": 11, "published_fraction": 0.256, "route": "L4"},
    "TRAF3": {"dogs": 25, "published_fraction": 0.581, "route": "L3"},
}


def prevalence_is_not_a_cell_fraction() -> dict:
    """The arithmetic that identifies these as per-dog prevalences."""
    checks = {
        name: {
            "dogs_over_cohort": v["dogs"] / COHORT_N_DOGS,
            "published": v["published_fraction"],
            "reproduces_exactly": abs(v["dogs"] / COHORT_N_DOGS - v["published_fraction"]) < 5e-4,
            "route": v["route"],
        }
        for name, v in LESION_PREVALENCE.items()
    }
    return {
        "cohort_n_dogs": COHORT_N_DOGS,
        "checks": checks,
        "all_reproduce": all(c["reproduces_exactly"] for c in checks.values()),
        "what_the_study_is": (
            "whole-genome sequencing of matched tumour-normal samples from 43 dogs with canine "
            "DLBCL, reporting genes recurrently mutated ACROSS THE COHORT (PMID 39922874)"
        ),
        "the_conflation": (
            "The ledger reads these as the fraction of CELLS in a tumour carrying the lesion -- "
            "TP53_FOUNDER_FRACTION = 0.256 is multiplied by founder counts as though every dog's "
            "tumour were 25.6% TP53-null. They are the fraction of DOGS whose tumour carries it. "
            "A per-dog prevalence applied as a within-tumour fraction is the same category error "
            "this ledger has now made five times."
        ),
    }


def clonality_makes_the_carrier_stratum_worse() -> dict:
    """In a carrier dog the lesion is clonal, so the whole tumour is TP53-null, not a quarter."""
    return {
        "carrier_fraction_of_dogs": LESION_PREVALENCE["TP53"]["dogs"] / COHORT_N_DOGS,
        "cell_fraction_within_a_carrier": 1.0,
        "cell_fraction_the_ledger_assumed": LESION_PREVALENCE["TP53"]["published_fraction"],
        "direction": "WORSE",
        "why": (
            "The repository is right that these are FOUNDER lesions, present from diagnosis. A "
            "founder lesion is clonal, so in a dog that carries TP53 loss essentially ALL tumour "
            "cells are TP53-null -- not 25.6% of them. Every MOMP-dependent arm in the program is "
            "therefore defeated across the whole tumour in those dogs, where the ledger modelled "
            "it as defeated in a quarter. Correcting the conflation makes the carrier stratum "
            "harder, not easier."
        ),
        "what_it_does_not_change": (
            "The program's arms and their rates are untouched. This is a correction to how a "
            "published frequency was read, not a new measurement and not a new mechanism."
        ),
    }


def acquisition_defeats_the_wild_type_stratum(
    *,
    burden_range: tuple[float, float] = (1e10, 1e12),
    mu_range: tuple[float, float] = (1e-8, 1e-6),
) -> dict:
    """Why the ~74.4% of dogs without the lesion are not a closeable stratum."""
    from canine_onc.escape.mutation_supply import single_mutant_count

    lo_n, hi_n = burden_range
    lo_mu, hi_mu = mu_range
    corners = {
        f"N={n:.0e}, mu={mu:.0e}": single_mutant_count(n, mu, statistic="median")
        for n in (lo_n, hi_n)
        for mu in (lo_mu, hi_mu)
    }
    worst = min(corners.values())
    return {
        "wild_type_fraction_of_dogs": 1.0 - LESION_PREVALENCE["TP53"]["dogs"] / COHORT_N_DOGS,
        "de_novo_founders_by_corner": corners,
        "fewest_founders_at_any_corner": worst,
        "stratum_is_durably_protected": worst < 1.0,
        "verdict": (
            f"NOT a closeable stratum. De novo TP53-null founders number {worst:.3g} at the most "
            f"favourable swept corner and rise to {max(corners.values()):.3g} at presenting "
            f"burden with the top mutation rate. Subclones arise at every plausible rate and "
            f"burden, so the wild-type dogs' protection is a property of the MOMENT OF DIAGNOSIS "
            f"rather than of the program. A route cannot be closed by an escape being briefly "
            f"absent."
        ),
        "what_would_make_it_one": (
            "Clearing the tumour before a TP53-null subclone expands -- which is report 039's "
            "last-cell argument, a question about the program's total depth and speed rather "
            "than about this route's mechanism. It is not available from the prevalence "
            "correction alone."
        ),
        "net_effect_on_l4": (
            "L4 stays OPEN. The correction reprices the route in both directions -- harder in the "
            "carrier stratum, briefly absent in the rest -- and closes neither. Recorded as a "
            "negative result: the fifth instance of one defect in this ledger, and the first "
            "where fixing it made the position worse rather than better."
        ),
    }
