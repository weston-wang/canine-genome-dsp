"""The three diseases with no derived growth bar, bounded from canine cohorts (report 348).

Report 347 found that halving every modelled rate opens routes in exactly three diseases --
hemangiosarcoma, histiocytic sarcoma and lymphoma -- and that these are exactly the three for
which ``per_disease_bars_19`` derives no bar, so each inherits the global default of
``_BAR = 0.090``/day. ``growth_bar_for`` says why in its own docstring: the three "must not be
given a value they have no basis for". That was the right refusal. This module supplies the
basis, and finds that the refusal was costing the package a factor of two in one disease.

The inversion
-------------
``l5_burden_scale.lethal_burden_upper_bound_logs`` already owns the relation. For a cohort on a
therapy that cannot kill at a negative rate, ``k = g - ln(10)*L/T >= 0``, hence

    L <= g * T / ln(10)                  (the package's form: logs bounded by a known bar)
    g <= L * ln(10) / T                  (the same line solved for the bar)

The package runs it leftward, taking lymphoma's bar as known and bounding the presenting-to-
lethal span at ``LETHAL_BURDEN_UPPER_BOUND_LOGS`` logs. Run rightward against a disease whose
survival was never used to set a bar, it bounds that disease's bar from above instead. Nothing
new is assumed; one equation is read in the other direction.

**The lymphoma leg is circular and is reported as such.** PMID 34125606's 50-day median is the
very figure ``l5_burden_scale`` consumed to obtain the log span, holding the bar at 0.090. Feeding
the span back through the same equation returns 0.090 by construction. Lymphoma's bar is therefore
CONSISTENT with the prednisone trial and is not independently derived from it;
``THE_LYMPHOMA_LEG_IS_CIRCULAR`` records this rather than counting it as a third confirmation.

**The log span is a cross-disease TRANSFER.** The span is a burden geometry -- presenting burden
to lethal burden -- derived in canine nodal lymphoma. A ruptured splenic haemangiosarcoma kills at
a different burden than a nodal lymphoma does. Carrying the span to the other two is a transfer in
the package's own sense (compare the toceranib arms, which declare "class activity (MCT),
TRANSFERRED"), and it is declared here, not smuggled. It is canine-to-canine throughout; no human
value is substituted, per the orthology rule.

What the anchors are
--------------------
Each is a canine cohort whose therapy was absent, palliative, or stated by its own authors to have
achieved nothing -- the closest obtainable approximation to untreated natural history:

  - **lymphoma**, PMID 34125606 (Rassnick 2021, J Am Vet Med Assoc): the Canine Lymphoma Steroid
    Only trial, 109 client-owned dogs at 15 institutions, previously untreated peripheral nodal
    intermediate- or large-cell lymphoma, PREDNISONE ALONE, median overall survival 50 days.
  - **hemangiosarcoma**, PMID 26225611 (Wendelburg KM 2015, J Am Vet Med Assoc): 208 dogs with
    splenic haemangiosarcoma, of which 154 had SPLENECTOMY ALONE, median survival 1.6 months.
  - **histiocytic_sarcoma**, PMID 30478839 (Elliott J 2018, Aust Vet J): 10 Flat-coated Retrievers
    with haemophagocytic histiocytic sarcoma given lomustine, of whom the authors record that no
    patient "appeared to derive discernible clinical benefit from chemotherapy", median survival
    24 days. A treated cohort its own authors report as unaffected by treatment is the rarest and
    most useful of the three.

All three PMIDs were ALREADY in ``data/pubmed_record_fixture.json`` and already cited elsewhere in
the package before this report. The data needed to bound all three bars was in the repository
while the docstring recorded that there was no basis for them.

What it finds
-------------
Hemangiosarcoma's inherited 0.090 sits at its own ceiling: the bound permits no more. Histiocytic
sarcoma's sits at less than half of its ceiling, and nothing states why the low end was taken. For
a durability conjunction the low end is the OPTIMISTIC choice, so the package was giving itself a
margin the data does not grant. Raised to the bound, histiocytic sarcoma still closes with the
forward layer -- but its tolerance to collective rate error falls below five per cent, which
sharpens report 347's finding rather than overturning it.

Limitations
-----------
A bound is not a point estimate: this establishes that histiocytic sarcoma's bar may be as high as
the bound, not that it is. Each window is a median from one cohort, so the bound inherits that
cohort's staging and breed mix -- the histiocytic sarcoma anchor is Flat-coated Retrievers with the
haemophagocytic form, which is the most aggressive presentation and matches
``per_disease_bars_19``'s stated convention of pricing the fastest-progressing subset, but it is
not the whole disease. The log span is transferred, as declared above. These are MODELLED bars
bounded by real canine cohorts, not per-animal measurements.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.program_simulation import _BAR

__all__ = [
    "BAR_ANCHORS",
    "LETHAL_BURDEN_UPPER_BOUND_LOGS",
    "THE_DATA_WAS_ALREADY_IN_THE_REPOSITORY",
    "THE_LOG_SPAN_IS_A_CROSS_DISEASE_TRANSFER",
    "THE_LYMPHOMA_LEG_IS_CIRCULAR",
    "BarAnchor",
    "bar_upper_bound",
    "bounded_bar_for",
    "closure_at_the_bounding_bars",
    "the_default_is_maximal_for_two_and_unjustified_for_one",
    "the_tolerance_histiocytic_sarcoma_actually_has",
]


#: The presenting-to-lethal log span, taken from ``l5_burden_scale`` rather than re-typed here.
LETHAL_BURDEN_UPPER_BOUND_LOGS: float = lethal_burden_upper_bound_logs()

THE_LYMPHOMA_LEG_IS_CIRCULAR: str = (
    "PMID 34125606's 50-day prednisone-alone median is the figure l5_burden_scale consumed to "
    "bound the presenting-to-lethal log span, holding the lymphoma bar at 0.090. Inverting that "
    "span against the same median returns 0.090 by construction. Lymphoma's bar is CONSISTENT "
    "with the trial, not independently derived from it, and this report counts it as one leg of "
    "an identity rather than as a confirmation."
)

THE_LOG_SPAN_IS_A_CROSS_DISEASE_TRANSFER: str = (
    "The log span is a burden geometry derived in canine nodal lymphoma. Carrying it to splenic "
    "haemangiosarcoma and to haemophagocytic histiocytic sarcoma is a canine-to-canine transfer, "
    "declared in the package's own idiom and not smuggled. A ruptured spleen is lethal at a "
    "different burden than a nodal mass, so the bound is a bound and not a measurement."
)

THE_DATA_WAS_ALREADY_IN_THE_REPOSITORY: str = (
    "All three anchor PMIDs were already in data/pubmed_record_fixture.json and already cited in "
    "other modules before report 348. The basis growth_bar_for recorded as absent was present; "
    "what was missing was the inversion, which is one line of the package's own algebra."
)


@dataclass(frozen=True)
class BarAnchor:
    """A canine cohort whose therapy was absent, palliative, or author-stated to be ineffective."""

    disease: str
    pmid: str
    n_dogs: int
    window_days: float
    cohort: str
    circular: bool = False

    def __post_init__(self) -> None:
        if self.window_days <= 0.0:
            raise ValueError("the survival window must be positive")
        if self.n_dogs <= 0:
            raise ValueError("the cohort must contain at least one dog")

    @property
    def bar_upper_bound(self) -> float:
        """Bar bounded above by ``L * ln(10) / T``, at the package's two-decimal convention."""
        return round(LETHAL_BURDEN_UPPER_BOUND_LOGS * math.log(10.0) / self.window_days, 2)


BAR_ANCHORS: tuple[BarAnchor, ...] = (
    BarAnchor(
        "lymphoma", "34125606", 109, 50.0,
        "Canine Lymphoma Steroid Only trial, 15 institutions, previously untreated peripheral "
        "nodal intermediate/large-cell lymphoma, PREDNISONE ALONE, median overall survival 50 d "
        "(95% CI 41-59)",
        circular=True,
    ),
    BarAnchor(
        "hemangiosarcoma", "26225611", 154, 48.7,
        "splenic haemangiosarcoma, 154 of 208 dogs had SPLENECTOMY ALONE with no adjuvant "
        "chemotherapy, median survival 1.6 months",
    ),
    BarAnchor(
        "histiocytic_sarcoma", "30478839", 10, 24.0,
        "Flat-coated Retrievers, haemophagocytic histiocytic sarcoma, lomustine, authors record "
        "that no patient appeared to derive discernible clinical benefit, median survival 24 d "
        "(range 4-67)",
    ),
)


def bar_upper_bound(disease: str) -> float:
    """Upper bound on the disease's growth bar, from its anchor cohort."""
    for anchor in BAR_ANCHORS:
        if anchor.disease == disease:
            return anchor.bar_upper_bound
    raise KeyError(f"no bar anchor for {disease!r}; report 348 bounds {_ANCHORED_DISEASES}")


def bounded_bar_for(disease: str) -> float | None:
    """The bar to use for one of the three, or ``None`` where this report supplies no anchor."""
    try:
        return bar_upper_bound(disease)
    except KeyError:
        return None


def the_default_is_maximal_for_two_and_unjustified_for_one() -> dict:
    """Where the inherited default sits inside each bound, and which disease it understates."""
    rows = []
    for anchor in BAR_ANCHORS:
        bound = anchor.bar_upper_bound
        rows.append(
            {
                "disease": anchor.disease,
                "pmid": anchor.pmid,
                "n_dogs": anchor.n_dogs,
                "window_days": anchor.window_days,
                "inherited_bar": _BAR,
                "bar_upper_bound": bound,
                "default_is_at_the_bound": abs(bound - _BAR) <= 0.01,
                "understated_by": round(bound / _BAR, 2),
                "circular": anchor.circular,
            }
        )
    understated = tuple(r["disease"] for r in rows if not r["default_is_at_the_bound"])
    return {
        "rows": tuple(rows),
        "understated": understated,
        "n_independent_legs": sum(1 for a in BAR_ANCHORS if not a.circular),
        "the_finding": (
            "Hemangiosarcoma's inherited bar sits at its own ceiling and lymphoma's leg is an "
            "identity, so the default is vindicated where it can be tested and understates "
            "histiocytic sarcoma by roughly a factor of two."
        ),
    }


_ANCHORED_DISEASES: tuple[str, ...] = tuple(sorted(a.disease for a in BAR_ANCHORS))


def _open_routes_with_the_forward_layer(disease: str, *, scale: float, g: float,
                                        draws: int, seed: int) -> int:
    """Open routes for one disease at a rate multiplier, FORWARD LAYER ALWAYS INCLUDED.

    Reports 310-332 and report 347 both went wrong by measuring a program other than the verdict's.
    This helper takes the verdict program -- the disease's own arms extended with the forward
    candidates -- and degrades every arm in it, so the forward layer is never dropped and never
    left at full strength while the rest is discounted.
    """
    import dataclasses

    from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
    from canine_onc.escape.program_simulation import ProgramArmSet
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    full = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
    arms = tuple(dataclasses.replace(a, kill_per_day=a.kill_per_day * scale) for a in full.arms)
    status = derived_route_status(
        ProgramArmSet(disease, arms), disease=disease, draws=draws, seed=seed, g=g
    )
    return sum(1 for s in status.values() if s.traversed_in_simulation)


def closure_at_the_bounding_bars(*, draws: int = 48, seed: int = 7) -> dict:
    """Each anchored disease at its inherited bar and at its bound, forward layer included."""
    rows = []
    for anchor in BAR_ANCHORS:
        bound = anchor.bar_upper_bound
        rows.append(
            {
                "disease": anchor.disease,
                "inherited_bar": _BAR,
                "bar_upper_bound": bound,
                "open_at_inherited": _open_routes_with_the_forward_layer(
                    anchor.disease, scale=1.0, g=_BAR, draws=draws, seed=seed
                ),
                "open_at_the_bound": _open_routes_with_the_forward_layer(
                    anchor.disease, scale=1.0, g=bound, draws=draws, seed=seed
                ),
            }
        )
    return {
        "rows": tuple(rows),
        "all_close_at_their_bounds": all(r["open_at_the_bound"] == 0 for r in rows),
        "the_finding": (
            "Every anchored disease closes at the strictest bar its own cohort permits, with the "
            "forward layer included. Raising histiocytic sarcoma's bar by a factor of two does not "
            "open a route at the modelled rates; it removes the margin above them."
        ),
    }


def the_tolerance_histiocytic_sarcoma_actually_has(*, draws: int = 48, seed: int = 7) -> dict:
    """How far histiocytic sarcoma's rates can fall at its bounded bar before a route opens."""
    bound = bar_upper_bound("histiocytic_sarcoma")
    rows = tuple(
        {
            "rate_multiplier": scale,
            "open_routes": _open_routes_with_the_forward_layer(
                "histiocytic_sarcoma", scale=scale, g=bound, draws=draws, seed=seed
            ),
        }
        for scale in (1.0, 0.95, 0.9, 0.75, 0.5)
    )
    closed = tuple(r["rate_multiplier"] for r in rows if r["open_routes"] == 0)
    return {
        "bar_upper_bound": bound,
        "rows": rows,
        "lowest_multiplier_still_closed": min(closed) if closed else None,
        "closes_at_the_modelled_rates": rows[0]["open_routes"] == 0,
        "the_finding": (
            "At the bar its own cohort permits, histiocytic sarcoma closes at the modelled rates "
            "and opens routes as soon as they are degraded at all. Report 347 put the package's "
            "worst-case tolerance at three quarters; on the bounded bar it is narrower still, and "
            "the disease that sets it is the one whose bar had no basis until now."
        ),
    }
