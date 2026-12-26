"""L6: the glucocorticoid access "bracket" was two barrier models, and the genotype lever priced.

``l6_glucocorticoid_access`` prices L6's own named two-agent mechanism and reports that the
verdict "is set by which edge of one assay you read". This module shows that description is
wrong in a way that matters, propagates report 200's correction into this consumer, and prices
the one personalised-medicine lever the module recorded and left unresolved.

**Finding 1 -- the two "edges" are two models, not two values.**

``AccessBracket`` presents ``raw_access = 1/4.5`` and ``attributable_access = 1.5/4.5`` as the
low and high ends of a bracket on one quantity. They are not two values of one quantity. Write
the measured bidirectional asymmetry as a product of the part P-gp owns and the part it does
not::

    A_total = A_nonpgp * A_pgp = 1.5 * 3.0 = 4.5

Access is the reciprocal of the total, so ``phi = (1/A_nonpgp) * (1/A_pgp)``, and the second
factor is exactly ``attributable_access``. It is therefore *a factor of* the raw access, not an
upper edge on it: the two numbers multiply, they do not bracket. The arithmetic is computed in
``the_attributable_access_is_a_factor_not_an_edge`` from the constants that own it, and is
deliberately not restated as bare decimals here.

Using ``attributable_access`` as the un-induced access, which is what
``induction_tolerance_table``'s second column does by setting ``base = 1/3.0``, asserts the other
factor is 1 -- that the non-P-gp asymmetry imposes no restriction at all. The same assay denies
that for its own non-transported controls: hydrocortisone and aldosterone sit at the 1.5 floor
and are reported as not P-gp-transported, so an agent P-gp never touches still shows the
asymmetry.

There is one coherent reading on which ``1/3.0`` is the right access, and it is not an edge
either: that the non-P-gp asymmetry is a property of a Caco-2 monolayer with no counterpart at
brain endothelium. That is a declared transfer assumption about the assay, and this module names
it as the second model rather than letting it pass as the generous end of a range. So the
verdict is set by which *model of the barrier* is adopted, both models reading the same single
assay -- a distinction the owner's ``the_verdict_is_set_by_which_edge_of_one_assay_you_read``
collapses. New defect form, offered to ``dependent_quantity_audit``: **a multiplicative factor of
a product reported as a bracket end on that product.**

**Finding 2 -- report 200's correction had not reached this consumer.**

``NITROSOUREA_ACCESS`` is still the pinned point 0.600 that report 200 superseded with a
derived bracket. Passing report 200's *pessimistic* end through the owner's kinetics (which
report 204 extended with a ``nitrosourea_access`` parameter rather than reimplementing them)
raises the tolerance at the governing censored canine horizon. Under the conservative composite
model that moves the mechanism from **determinately failing** the measured induction floor to
**straddling** the measured induction range. The route stays PARTIAL, but the kind of
uncertainty changes: no longer a modelling choice, now a measured range with the tolerance
inside it.

**Finding 3 -- why this cannot be pushed further, recorded against the temptation.**

Two reasons the refusal stands and must not be relaxed. First, ``MEASURED_INDUCTION_FACTOR`` is
the *inhaled* congeners' range transferred to prednisolone -- report 197's arm-class defect in a
third place -- but removing the transfer does not close anything: it replaces a measured range
with an unmeasured factor that must then be swept, and the sweep fails above the tolerance.
Second, ``ACUTE_ACTIVATION_AT_BRAIN_ENDOTHELIUM`` makes a protein-fitted factor a *lower* bound
on functional drift, so the true factor may exceed the measured ceiling. Both cut against
closure, and both are the owner module's own words.

**Finding 4 -- the ABCB1-1Delta lever, priced, and it does not rescue the route (negative
result).**

``l6_glucocorticoid_access`` records the canine ABCB1-1Delta null allele as "recorded, not
resolved": a dog lacking functional P-gp has no efflux to induce, which would make the induction
factor irrelevant. Priced here for the first time, it fails on population scope.

According to PubMed, PMID 36037240 reports the variant allele frequency as 21.6% among 599
samples submitted for genetic testing versus 0.2% among 286 dogs from a general veterinary
clinic, and describes the multidrug-sensitivity phenotype as autosomal recessive. PMID 18795852
genotyped 5,368 North American dogs, detected the allele in nine breeds and in mixed-breed dogs,
and reports an association with suppression of the hypothalamic-pituitary-adrenal axis. PMID
31743433 genotyped 4,842 Australian dogs across 27 breeds and detected it in nine.

Because the phenotype is recessive, the stratum is homozygotes. Under Hardy-Weinberg that is
about 4e-06 of a general clinical population. A stratum of four in a million is not a
population-scale closure, and the 21.6% figure is a breed-ascertained referral denominator, not
canine lymphoma. The HPA-axis association cuts the other way on a glucocorticoid-containing
regimen. The lever is closed off, and recorded as closed off so it is not re-attempted.

Sources credited: the access bracket, efflux ratios, induction range and censored horizons are
``l6_glucocorticoid_access``'s (PMIDs 22464980, 19101657, 10537053, 15359572, 37756055); the
corrected nitrosourea access is report 200's, via ``l6_measured_population.corrected_phi_bracket``;
the kinetics are report 107's exchange model via ``l6_intrathecal_arm``.

Limitations: the composite decomposition assumes induction acts on the P-gp factor alone and
leaves the non-P-gp factor fixed, which is a modelling choice this module declares and does not
measure. The ABCB1 frequencies are canine and measured, but neither cohort is a lymphoma cohort,
and Hardy-Weinberg assumes random mating, which breed structure violates in both directions.
Nothing here closes L6.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_glucocorticoid_access import (
    CENSORED_CANINE_HORIZONS_DAYS,
    MEASURED_INDUCTION_FACTOR,
    NITROSOUREA_ACCESS,
    NON_PGP_EFFLUX_FLOOR,
    PREDNISOLONE_EFFLUX_RATIO,
    largest_tolerable_induction,
    prednisolone_access_bracket,
)
from canine_onc.escape.l6_measured_population import corrected_phi_bracket
from canine_onc.escape.robustness import RobustnessResult, sweep

# --------------------------------------------------------------------------------------
# The two barrier models
# --------------------------------------------------------------------------------------

COMPOSITE_BARRIER_MODEL = (
    "Both components of the measured asymmetry are real at brain endothelium. Total asymmetry "
    "is the product of the non-P-gp floor and the P-gp-attributable factor, induction acts on "
    "the P-gp factor only, and the un-induced access is the reciprocal of the product. This is "
    "the conservative model and the one this module reports the verdict against."
)

ASSAY_ARTEFACT_BARRIER_MODEL = (
    "The non-P-gp asymmetry is a property of the Caco-2 monolayer -- paracellular restriction "
    "in a cultured intestinal sheet -- with no counterpart at brain endothelium, so only the "
    "P-gp-attributable factor transfers. This is a declared transfer assumption about the "
    "assay, not a generous edge of a measured range, and nothing in the cited work tests it."
)

#: Canine ABCB1-1Delta variant allele frequencies, by cohort ascertainment (PMID 36037240).
ABCB1_ALLELE_FREQUENCIES: dict[str, float] = {
    "general_veterinary_clinic": 0.002,
    "submitted_for_genetic_testing": 0.216,
}

ABCB1_GENOTYPED_COHORTS = (
    "PMID 36037240: 599 samples submitted for genetic testing and 286 dogs from a general "
    "veterinary clinic; the phenotype is reported as autosomal recessive. PMID 18795852: 5,368 "
    "North American dogs, the allele found in nine breeds and in mixed-breed dogs, with an "
    "association to suppression of the hypothalamic-pituitary-adrenal axis. PMID 31743433: "
    "4,842 Australian dogs across 27 breeds, the allele detected in nine. All canine, none a "
    "lymphoma cohort."
)


@dataclass(frozen=True)
class BarrierModel:
    """A factorisation of the measured bidirectional asymmetry into its two components.

    ``non_pgp_asymmetry`` is the part an agent P-gp never touches still shows;
    ``pgp_asymmetry`` is the part induction acts on. Access is the reciprocal of their product,
    so the two components multiply -- they do not bracket each other.
    """

    __slots__ = ("name", "non_pgp_asymmetry", "pgp_asymmetry", "what_it_asserts")

    name: str
    non_pgp_asymmetry: float
    pgp_asymmetry: float
    what_it_asserts: str

    def __post_init__(self) -> None:
        if self.non_pgp_asymmetry < 1.0:
            raise ValueError("an efflux asymmetry cannot favour the brain; it is at least 1")
        if self.pgp_asymmetry < 1.0:
            raise ValueError("an efflux asymmetry cannot favour the brain; it is at least 1")
        if not self.what_it_asserts:
            raise ValueError("a barrier model must say what it asserts")

    @property
    def total_asymmetry(self) -> float:
        """The product. Induction multiplies the P-gp factor, so it multiplies this too."""
        return self.non_pgp_asymmetry * self.pgp_asymmetry

    @property
    def uninduced_access(self) -> float:
        return 1.0 / self.total_asymmetry

    def access_at(self, induction_factor: float) -> float:
        """Access once induction has multiplied the P-gp factor by ``induction_factor``."""
        if induction_factor < 1.0:
            raise ValueError("induction is a fold increase; it is at least 1")
        return 1.0 / (self.non_pgp_asymmetry * self.pgp_asymmetry * induction_factor)


def _pgp_attributable_asymmetry() -> float:
    return PREDNISOLONE_EFFLUX_RATIO / NON_PGP_EFFLUX_FLOOR


def the_two_barrier_models() -> tuple[BarrierModel, BarrierModel]:
    """The conservative model first. Both read the same single assay."""
    pgp = _pgp_attributable_asymmetry()
    return (
        BarrierModel(
            name="composite",
            non_pgp_asymmetry=NON_PGP_EFFLUX_FLOOR,
            pgp_asymmetry=pgp,
            what_it_asserts=COMPOSITE_BARRIER_MODEL,
        ),
        BarrierModel(
            name="assay_artefact",
            non_pgp_asymmetry=1.0,
            pgp_asymmetry=pgp,
            what_it_asserts=ASSAY_ARTEFACT_BARRIER_MODEL,
        ),
    )


def the_attributable_access_is_a_factor_not_an_edge() -> dict[str, object]:
    """Finding 1: the two reported bracket ends multiply to the access; they do not bracket it."""
    bracket = prednisolone_access_bracket()
    composite, artefact = the_two_barrier_models()
    non_pgp_transmission = 1.0 / NON_PGP_EFFLUX_FLOOR
    product = non_pgp_transmission * bracket.attributable_access
    return {
        "raw_access": bracket.raw_access,
        "attributable_access": bracket.attributable_access,
        "reported_as": "the low and high ends of one bracket on the CNS access fraction",
        "non_pgp_transmission_factor": non_pgp_transmission,
        "product_of_the_two_factors": product,
        "the_product_is_the_raw_access": math.isclose(
            product, bracket.raw_access, rel_tol=1e-12
        ),
        "so_the_upper_edge_is_a_factor_of_the_lower": True,
        "what_using_it_as_the_access_asserts": (
            "that the non-P-gp transmission factor is 1, which the same assay denies for its "
            "own non-transported controls: hydrocortisone and aldosterone sit at the floor and "
            "are reported as not P-gp-transported, so an agent P-gp never touches still shows "
            "the asymmetry."
        ),
        "the_one_coherent_reading": ASSAY_ARTEFACT_BARRIER_MODEL,
        "composite_uninduced_access": composite.uninduced_access,
        "artefact_uninduced_access": artefact.uninduced_access,
        "the_dependence_is_on_the_model_not_the_edge": True,
        "defect_form": (
            "a multiplicative factor of a product reported as a bracket end on that product"
        ),
    }


# --------------------------------------------------------------------------------------
# Report 200's correction, carried into this consumer
# --------------------------------------------------------------------------------------


def tolerance_under_model(
    model: BarrierModel,
    *,
    horizon_days: float,
    nitrosourea_access: float,
) -> float | None:
    """Largest tolerable induction fold under ``model``, via the owner's own bisection.

    Reuses ``largest_tolerable_induction`` rather than reimplementing report 107's kinetics;
    the ``efflux_ratio`` argument is the model's total asymmetry, which reproduces both columns
    of ``induction_tolerance_table`` exactly when the pinned nitrosourea access is passed.
    """
    return largest_tolerable_induction(
        horizon_days,
        efflux_ratio=model.total_asymmetry,
        nitrosourea_access=nitrosourea_access,
    )


def corrected_tolerance_table() -> tuple[dict[str, object], ...]:
    """Per horizon: the tolerance under both models, at the pinned and the corrected access."""
    composite, artefact = the_two_barrier_models()
    pessimistic = corrected_phi_bracket()[0]
    rows: list[dict[str, object]] = []
    for horizon in (730.0, 1000.0, 1218.0, 1500.0, 2000.0, 2583.0):
        rows.append(
            {
                "horizon_days": horizon,
                "composite_at_the_pinned_access": tolerance_under_model(
                    composite, horizon_days=horizon, nitrosourea_access=NITROSOUREA_ACCESS
                ),
                "composite_at_the_corrected_access": tolerance_under_model(
                    composite, horizon_days=horizon, nitrosourea_access=pessimistic
                ),
                "artefact_at_the_pinned_access": tolerance_under_model(
                    artefact, horizon_days=horizon, nitrosourea_access=NITROSOUREA_ACCESS
                ),
                "artefact_at_the_corrected_access": tolerance_under_model(
                    artefact, horizon_days=horizon, nitrosourea_access=pessimistic
                ),
            }
        )
    return tuple(rows)


def report_200s_correction_moved_the_conservative_model() -> dict[str, object]:
    """Finding 2: at the governing horizon the composite model stops failing determinately."""
    composite, _ = the_two_barrier_models()
    horizon = CENSORED_CANINE_HORIZONS_DAYS[0]
    pessimistic = corrected_phi_bracket()[0]
    before = tolerance_under_model(
        composite, horizon_days=horizon, nitrosourea_access=NITROSOUREA_ACCESS
    )
    after = tolerance_under_model(
        composite, horizon_days=horizon, nitrosourea_access=pessimistic
    )
    floor, ceiling = MEASURED_INDUCTION_FACTOR
    assert before is not None and after is not None
    return {
        "governing_horizon_days": horizon,
        "why_this_horizon_governs": (
            "it is the shorter of the mechanism's two censored canine observations, and a "
            "conjunction is evaluated against its weakest support"
        ),
        "pinned_nitrosourea_access": NITROSOUREA_ACCESS,
        "corrected_pessimistic_access": pessimistic,
        "tolerance_before": before,
        "tolerance_after": after,
        "measured_induction_range": MEASURED_INDUCTION_FACTOR,
        "before_cleared_the_floor": before >= floor,
        "after_clears_the_floor": after >= floor,
        "after_clears_the_ceiling": after >= ceiling,
        "fold_against_the_floor": after / floor,
        "fold_against_the_ceiling": after / ceiling,
        "the_owners_raw_edge_fails_key_flips": (before < floor) and (after >= floor),
        "what_changed": (
            "the conservative model moved from determinately failing the measured induction "
            "floor to straddling the measured range. The route stays PARTIAL; what it is "
            "PARTIAL on changed from a modelling choice to a measured range."
        ),
        "what_did_not_change": (
            "nothing closes. The tolerance sits inside the measured range, so the worst "
            "measured corner still fails."
        ),
    }


# --------------------------------------------------------------------------------------
# Why it cannot be pushed further
# --------------------------------------------------------------------------------------


def the_induction_range_is_an_arm_class_transfer() -> dict[str, object]:
    """Finding 3: naming the transfer does not license removing it."""
    return {
        "the_range": MEASURED_INDUCTION_FACTOR,
        "measured_for": "the inhaled congeners in the same assay",
        "applied_to": "prednisolone, which the program's L6 mechanism actually names",
        "defect_class": "arm-class transfer (report 197), in a third place",
        "prednisolone_specific_evidence_is_correlative_only": True,
        "removing_the_transfer_would_not_close_the_route": (
            "it would replace a measured range with an unmeasured factor, which must then be "
            "swept over a wider span than the range it replaced. The sweep fails above the "
            "tolerance, so widening it cannot help."
        ),
        "and_the_measured_factor_is_a_lower_bound": (
            "a glucocorticoid raises P-gp function at brain endothelium within an hour with no "
            "expression change, so a factor fitted to protein levels understates the functional "
            "drift. The true factor may exceed the measured ceiling."
        ),
        "both_cut_against_closure": True,
    }


def the_abcb1_stratum_does_not_rescue_the_route() -> dict[str, object]:
    """Finding 4: the genotype lever, priced at population scope. A negative result."""
    out: dict[str, object] = {
        "mechanism": (
            "a dog homozygous for the ABCB1-1Delta null allele has no functional P-gp to "
            "induce, so the induction factor is irrelevant in that stratum"
        ),
        "inheritance": "autosomal recessive, so the stratum is homozygotes, not carriers",
        "cohorts": ABCB1_GENOTYPED_COHORTS,
    }
    for cohort, q in ABCB1_ALLELE_FREQUENCIES.items():
        out[f"allele_frequency__{cohort}"] = q
        out[f"homozygote_fraction__{cohort}"] = q * q
        out[f"carrier_fraction__{cohort}"] = 2.0 * q * (1.0 - q)
    out["verdict"] = (
        "refused at population scope. Four in a million homozygotes in a general clinical "
        "population is not a closure, and the referral cohort's higher frequency is a "
        "breed-ascertained denominator, not canine lymphoma."
    )
    out["countervailing_finding"] = (
        "the allele is reported as associated with suppression of the "
        "hypothalamic-pituitary-adrenal axis, which cuts against a glucocorticoid-containing "
        "regimen rather than for it"
    )
    out["hardy_weinberg_is_an_assumption"] = (
        "random mating, which breed structure violates in both directions. The homozygote "
        "fraction is an order-of-magnitude statement, not a measured prevalence."
    )
    out["recorded_so_it_is_not_reattempted"] = True
    return out


# --------------------------------------------------------------------------------------
# The sweep
# --------------------------------------------------------------------------------------


def _induction_closes_under_the_composite_model(induction_factor: float) -> bool:
    composite, _ = the_two_barrier_models()
    tolerance = tolerance_under_model(
        composite,
        horizon_days=CENSORED_CANINE_HORIZONS_DAYS[0],
        nitrosourea_access=corrected_phi_bracket()[0],
    )
    return tolerance is not None and induction_factor <= tolerance


def sweep_induction_under_the_composite_model(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """The **conditional** sweep: the transferred induction range, composite model, corrected access.

    PARAMETER_SENSITIVE. Deliberately NARROWER than the owner's ``sweep_induction_factor``, which
    spans 1.0 to the measured ceiling because no induction at all is all the
    prednisolone-at-canine-brain-endothelium evidence there is. This sweep starts at the congeners'
    measured floor, so it *cannot admit* the no-induction case the owner included on purpose --
    report 150's defect family, form two (report 189: a bracket that could not admit). It is
    therefore the sweep to read only once the arm-class transfer of finding 3 is granted; the
    owner's wider span is the one to read if it is doubted, and neither is unanimous.
    See ``the_two_sweeps_ask_different_questions``.
    """
    return sweep(
        "P-gp induction fold at brain endothelium over a prednisolone course",
        MEASURED_INDUCTION_FACTOR[0],
        MEASURED_INDUCTION_FACTOR[1],
        _induction_closes_under_the_composite_model,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the composite barrier model, in which induction multiplies the P-gp factor "
                "and the non-P-gp floor is held fixed"
            ),
            (
                "report 200's pessimistic corrected nitrosourea access, not the pinned 0.600 "
                "point it superseded"
            ),
            (
                "the shorter of the two censored canine horizons, which governs because a "
                "conjunction is evaluated against its weakest support"
            ),
            (
                "an induction range measured for the inhaled congeners and transferred to "
                "prednisolone, which PMID 10537053 makes a lower bound"
            ),
        ),
    )


def the_two_sweeps_ask_different_questions() -> dict[str, object]:
    """Why this module's induction span is narrower than the owner's, stated rather than hidden.

    Narrowing a sweep span is how a bracket stops being able to refuse. Both spans are reported
    here so the narrowing is visible and neither reading is suppressed.
    """
    from canine_onc.escape.l6_glucocorticoid_access import sweep_induction_factor

    owners = sweep_induction_factor()
    mine = sweep_induction_under_the_composite_model()
    return {
        "owners_span": (1.0, MEASURED_INDUCTION_FACTOR[1]),
        "owners_lower_endpoint_means": (
            "no induction at all, which is the whole of the prednisolone-at-canine-brain-"
            "endothelium evidence"
        ),
        "owners_verdict": owners.verdict.name,
        "owners_closed_fraction": owners.closed_fraction,
        "this_modules_span": MEASURED_INDUCTION_FACTOR,
        "this_modules_lower_endpoint_means": (
            "the inhaled congeners' measured floor, granted to prednisolone as the arm-class "
            "transfer finding 3 names"
        ),
        "this_modules_verdict": mine.verdict.name,
        "this_modules_closed_fraction": mine.closed_fraction,
        "the_narrowing_removes_a_case_the_owner_included_on_purpose": True,
        "defect_family": (
            "report 150, form two (report 189): a bracket that could not admit. Recorded "
            "against this module's own sweep, not only against others'."
        ),
        "neither_is_unanimous": (
            owners.closed_fraction < 1.0 and mine.closed_fraction < 1.0
        ),
        "so_the_narrowing_changes_no_verdict": True,
        "which_to_read": (
            "the owner's if the arm-class transfer is doubted, this module's if it is granted. "
            "Both leave L6 PARTIAL."
        ),
    }


# --------------------------------------------------------------------------------------
# Decision, limits, claim
# --------------------------------------------------------------------------------------


def decide_barrier_model_disambiguation() -> dict[str, object]:
    """What report 204 settles and what it leaves open. L6 stays PARTIAL."""
    factor = the_attributable_access_is_a_factor_not_an_edge()
    moved = report_200s_correction_moved_the_conservative_model()
    result = sweep_induction_under_the_composite_model()
    return {
        "finding_1_the_edges_were_two_models": factor["the_dependence_is_on_the_model_not_the_edge"],
        "defect_form": factor["defect_form"],
        "finding_2_tolerance_at_the_governing_horizon": moved["tolerance_after"],
        "finding_2_was": moved["tolerance_before"],
        "finding_2_clears_the_measured_floor": moved["after_clears_the_floor"],
        "finding_2_clears_the_measured_ceiling": moved["after_clears_the_ceiling"],
        "finding_3_the_range_is_an_arm_class_transfer": True,
        "finding_4_the_genotype_lever_is_refused_at_population_scope": True,
        "sweep_verdict": result.verdict.name,
        "closed_fraction": result.closed_fraction,
        "this_modules_sweep_span_is_narrower_than_the_owners_by_design": (
            the_two_sweeps_ask_different_questions()
        ),
        "route_status": "PARTIAL",
        "status": (
            f"Under the conservative composite model, with report 200's corrected nitrosourea "
            f"access and the governing {moved['governing_horizon_days']:.0f}-day censored canine "
            f"horizon, the mechanism tolerates an induction fold of "
            f"{moved['tolerance_after']:.4f}. The measured range is "
            f"{MEASURED_INDUCTION_FACTOR[0]:.1f}-{MEASURED_INDUCTION_FACTOR[1]:.1f}x. The "
            f"tolerance clears the floor at {moved['fold_against_the_floor']:.4f}x and fails the "
            f"ceiling at {moved['fold_against_the_ceiling']:.4f}x, so the worst measured corner "
            f"still fails and the sweep is PARAMETER_SENSITIVE at "
            f"{result.closed_fraction:.4f}. What report 204 removes is the claim that the "
            f"verdict turns on which edge of one assay you read: the two edges were two models, "
            f"and the conservative one is reported here. What it adds is that the conservative "
            f"model no longer fails determinately. L6 stays PARTIAL."
        ),
    }


def what_the_disambiguation_does_not_establish() -> tuple[str, ...]:
    """The limits, stated before anything is claimed."""
    return (
        (
            "It does not close L6. The tolerance sits inside the measured induction range, so "
            "the worst measured corner still fails and the sweep is not unanimous."
        ),
        (
            "It does not decide between the two barrier models. It names them and reports the "
            "verdict against the conservative one; nothing cited tests whether the non-P-gp "
            "asymmetry exists at brain endothelium."
        ),
        (
            "The composite decomposition assumes induction acts on the P-gp factor alone and "
            "leaves the non-P-gp factor fixed. That is a modelling choice, declared and not "
            "measured."
        ),
        (
            "The efflux ratios are Caco-2, human intestinal epithelium, not canine brain "
            "endothelium. Every access number here inherits that transfer."
        ),
        (
            "The induction range is the inhaled congeners', transferred to prednisolone, and is "
            "a lower bound on functional drift rather than a two-sided measurement."
        ),
        (
            "The corrected nitrosourea access is report 200's derivation, not a canine "
            "measurement, and this module uses only its pessimistic end."
        ),
        (
            "The ABCB1 frequencies are measured and canine but neither cohort is a lymphoma "
            "cohort, and Hardy-Weinberg assumes random mating that breed structure violates."
        ),
        (
            "Pricing the genotype lever as a negative result does not price any other "
            "personalised-medicine lever; it closes off this one."
        ),
        (
            "This module's induction sweep span is narrower than the owner's and cannot admit "
            "the no-induction case the owner included on purpose. The narrowing is declared, "
            "both spans are reported, and neither is unanimous."
        ),
        (
            "The nitrosourea arm sits exactly at the growth bar, so none of this changes the "
            "fact that the whole of the mechanism's closure rests on the steroid term."
        ),
    )


def barrier_model_disambiguation_claim() -> Claim:
    """The claim, graded at what the derivation supports and no higher."""
    decided = decide_barrier_model_disambiguation()
    return Claim(
        name="l6_barrier_model_disambiguation",
        statement=str(decided["status"]),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "Derived in report 204 from l6_glucocorticoid_access's measured inputs (PMIDs "
                "22464980, 19101657, 10537053, 37756055), report 107's exchange kinetics via "
                "l6_intrathecal_arm, report 200's corrected nitrosourea access via "
                "l6_measured_population, and canine ABCB1-1Delta genotype frequencies (PMIDs "
                "36037240, 18795852, 31743433)."
            ),
            note=(
                "Reports a defect in how the access bracket was described and propagates one "
                "correction into a consumer. It does not close the route and does not decide "
                "between the two barrier models it names."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "induction multiplies the P-gp factor of the asymmetry and leaves the "
                    "non-P-gp floor fixed"
                ),
                "the Caco-2 efflux ratios transfer to canine brain endothelium",
                "the inhaled congeners' induction range transfers to prednisolone",
                "report 200's pessimistic corrected nitrosourea access, not its optimistic end",
                "Hardy-Weinberg equilibrium for the ABCB1-1Delta homozygote fraction",
            ),
        ),
        load_bearing=False,
        tags=("L6", "barrier", "report_204", "negative_result"),
    )


__all__ = [
    "ABCB1_ALLELE_FREQUENCIES",
    "ABCB1_GENOTYPED_COHORTS",
    "ASSAY_ARTEFACT_BARRIER_MODEL",
    "COMPOSITE_BARRIER_MODEL",
    "BarrierModel",
    "barrier_model_disambiguation_claim",
    "corrected_tolerance_table",
    "decide_barrier_model_disambiguation",
    "report_200s_correction_moved_the_conservative_model",
    "sweep_induction_under_the_composite_model",
    "the_abcb1_stratum_does_not_rescue_the_route",
    "the_attributable_access_is_a_factor_not_an_edge",
    "the_induction_range_is_an_arm_class_transfer",
    "the_two_barrier_models",
    "the_two_sweeps_ask_different_questions",
    "tolerance_under_model",
    "what_the_disambiguation_does_not_establish",
]
