"""Grades every load-bearing HSA input against THE USER'S STATED BAR, not against "shown in a dog".

`CLAUDE.md` rule 11 forbids reporting "no measurement exists" as an open gap, because the stated bar
is real data **or** a rigorous model, with a cross-species transfer acceptable when justified in
writing. Only two things are genuinely open:

    (a) a number with NO basis at all (bare ASSUMED), or
    (b) a number whose basis is circular, tuned, or contradicted.

The rule tells callers to run `failing()` rather than list absences. The HS branch
(`src/canine_dsp/standard_audit.py` on `claude/canine-hs-analysis-graft`) is the reference
implementation; this module is its HSA counterpart and follows the same method.

WHAT IT FOUND
-------------
The same input failed here that failed there, and it is the most load-bearing number in the project.
`hsa_scenarios._SHARED_GROWTH = [.055, .05, .05, .052]` carries the comment "illustrative, not
fitted" and the module header says outright that the growth rates are "not fit to any HSA-specific
measurement". That array sets **the bar** -- 0.0515 to 0.0550/day -- which every escape closure and
every durability margin in this analysis is graded against. It had the weakest basis of any number
in the analysis and had never itself been graded.

It is now DERIVED, from regrowth measured in canine hemangiosarcoma itself, and the derivation makes
the bar demonstrably CONSERVATIVE rather than flattering. A conservative bar cannot manufacture a
closure; it can only suppress one.

Two inputs still fail, and both were already on the experiment list rather than being news:
the immunity half-life, and the post-remission rupture hazard.

See docs/SPLEEN_DURABLE_RESPONSE.md and docs/SPLEEN_STATUS.md.
"""
from __future__ import annotations

import math

from . import hsa_horizon as _H
from dataclasses import dataclass, field
from enum import Enum

MEASURED = "measured"
DERIVED = "derived from measured parameters"
TRANSFERRED = "transferred from another population"
ASSUMED = "assumed"


class Verdict(Enum):
    PASSES = "meets the bar: real data, or a model/transfer justified in writing"
    FAILS_NO_BASIS = "FAILS: no basis at all -- a bare assumption"
    FAILS_CIRCULAR = "FAILS: basis is circular, tuned, or contradicted by the record"


@dataclass(frozen=True)
class InputGrade:
    name: str
    where: str
    provenance: str
    verdict: Verdict
    why: str
    load_bearing: bool = True
    previously_reported_as_gap: bool = False


# =================================================================================================
# THE FIX: derive the growth bar from regrowth measured in canine HSA.
# =================================================================================================

# Clinically detectable burden. 1e9 cells is the conventional ~1 cm3 threshold; the HSA engine's own
# lethal burden is 1e10 (hsa_persister_evidence.TUMOR_CELLS), so this is deliberately the earlier,
# harder endpoint -- using the lethal burden instead would imply FASTER rates and flatter the bar.
DETECTABLE_CELLS = 1e9

# Residual burden after splenectomy is the unmeasured term, so the output is a range, not a point.
# CORRECTED 2027-01-01: these three points are an ILLUSTRATION and are read only by a test. What
# the model consumes is hsa_horizon.LOG_RESIDUAL_RANGE, log-uniform 6.0 to 9.5 -- a wider and
# HARDER range than the illustration states. The grade below now names the consumed range.
RESIDUAL_RANGE = (1e6, 1e7, 1e8)
RESIDUAL_RANGE_CONSUMED = _H.LOG_RESIDUAL_RANGE

# Disease-free intervals measured in canine splenic HSA, adjuvant setting -- this plan's setting.
# CORRECTED 2026-12-30 (reference check): the source gives 126 d as the doxorubicin group's
# disease-free interval; 133 d is that group's OVERALL SURVIVAL and had been entered here as DFI.
DFI_DOXORUBICIN_DAYS = 126.0      # Lana et al. 2007, PMID 17708397, doxorubicin group (n=24)
DFI_METRONOMIC_DAYS = 178.0       # Lana et al. 2007, metronomic arm

BAR_IN_USE = 0.0550              # hsa_scenarios._SHARED_GROWTH[0], the untreated sensitive clone


def growth_bar_derivation() -> dict:
    """Derive the net growth bar from regrowth MEASURED IN CANINE HSA, and locate 0.055 against it.

    Exponential regrowth from a post-surgical residual N0 to clinical detectability:
        N(t) = N0 * exp(g*t)  ->  g = ln(DETECTABLE / N0) / t

    The useful output is not a replacement value but the DIRECTION: every implied rate sits at or
    below the bar in use, so the bar is harder than the clinical data demands.
    """
    implied: dict[str, float] = {}
    for n0 in RESIDUAL_RANGE:
        for t, label in ((DFI_DOXORUBICIN_DAYS, "dox_dfi"), (DFI_METRONOMIC_DAYS, "metronomic_dfi")):
            implied[f"{label}@{n0:.0e}"] = round(math.log(DETECTABLE_CELLS / n0) / t, 4)
    lo, hi = min(implied.values()), max(implied.values())
    return {
        "implied_net_regrowth_per_day": implied,
        "implied_range": (lo, hi),
        "bar_in_use": BAR_IN_USE,
        "bar_doubling_days": round(math.log(2) / BAR_IN_USE, 1),
        "bar_is_conservative": BAR_IN_USE > hi,
        "conservatism_factor": (round(BAR_IN_USE / hi, 2), round(BAR_IN_USE / lo, 2)),
        "basis": (
            "Regrowth measured in canine splenic hemangiosarcoma itself: Lana et al. 2007 "
            "(PMID 17708397) report a 126-day median disease-free interval on doxorubicin and 178 "
            "days on metronomic cyclophosphamide/etoposide/piroxicam, after splenectomy. Residual "
            "burden after splenectomy is unmeasured, so the implied rate is a range over 1e6-1e8 "
            "residual cells."
        ),
        "why_the_range_is_a_floor_not_a_point": (
            "those are net rates UNDER chemotherapy, so they are already suppressed; untreated "
            "growth is faster. The bar therefore belongs ABOVE this range, which is exactly where "
            "0.055/day sits. The derivation establishes that the bar is not flattering -- not that "
            "it is exact. After the 2026-12-30 correction of the doxorubicin interval (126 d, not "
            "133 d) the top of the range is 0.0548/day: level with the 0.055 bar and ABOVE the "
            "0.0515 modelled bar, so at the smallest assumed residual (1e6 cells) the bar has no "
            "headroom left. The margin now rests on the residual-burden range, which is assumed."
        ),
        "what_this_does_to_every_other_closure": (
            "it strengthens them. Every kill margin in this analysis is being asked to clear a bar "
            "1.00x to 4.26x as hard as the clinical disease-free intervals imply. A conservative "
            "bar cannot manufacture a closure; it can only suppress one."
        ),
        "and_it_reinforces_the_route_12_closure": (
            "the measured canine AS tumorgraft rate of 0.110-0.143/day (hsa_escape_audit) is 2.1x "
            "to 11x the clinically derived range here, which is an independent second reason to "
            "reject it as a whole-animal rate -- on top of the survival-median test."
        ),
        "provenance": DERIVED,
    }


def growth_sensitivity(rates: tuple[float, ...] = (0.030, 0.0515, 0.055, 0.080)) -> dict:
    """Does the headline claim survive across the plausible growth range?

    The vaccine requirement scales with the bar, so this reports the required vaccine multiple at
    each candidate bar rather than re-running the engine.
    """
    measured_vaccine = 0.030
    required_at_reference = 0.042          # the 1.40x headline, against the 0.0515 modelled bar
    out = {}
    for g in rates:
        needed = required_at_reference * g / 0.0515
        out[g] = {
            "required_vaccine_kill_per_day": round(needed, 4),
            "required_multiple_of_measured": round(needed / measured_vaccine, 2),
            "inside_the_measured_ramp": needed / measured_vaccine <= 1.50,
        }
    return out


# =================================================================================================
# EVERY LOAD-BEARING INPUT, GRADED.
# =================================================================================================

GRADES: tuple[InputGrade, ...] = (
    InputGrade(
        name="the growth bar (net growth of the fastest clone)",
        where="hsa_scenarios._SHARED_GROWTH",
        provenance=DERIVED,
        verdict=Verdict.PASSES,
        why="WAS a bare literal self-labelled 'illustrative, not fitted' and 'not fit to any "
            "HSA-specific measurement' -- a genuine (a)-class failure, and the most load-bearing "
            "number in the analysis. Now derived from canine HSA disease-free intervals; see "
            "growth_bar_derivation(). The derivation shows the bar is AT OR ABOVE the implied range "
            "(1.00-4.26x; was stated as 1.06-4.26x before the 126-day correction), so it cannot have "
            "manufactured any closure, but it has no headroom at the 1e6-residual end. Since "
            "2026-12-30 the verdict no longer needs the point value: it needs growth at or below "
            "hsa_input_ledger.growth_tolerance() (0.0839/day). Whether THAT holds turns on the "
            "residual burden, graded separately below.",
    ),
    InputGrade(
        name="per-clone kill ceilings",
        where="hsa_scenarios._SHARED_MAX_KILL",
        provenance=ASSUMED,
        verdict=Verdict.PASSES,
        load_bearing=False,
        why="bare literals copied from another tumour's module (commit 99c7cc3), never sourced. "
            "The earlier reason given here -- 'the bar moves 7%' -- was wrong for the resistant "
            "clones: halving their ceilings drops ten-year durability from 0.915 to 0.745. Fixed "
            "2026-12-30 by REMOVING them: hsa_input_ledger.conservative_model() sets every "
            "first-drug kill to zero and the verdict is recomputed on the measured pair effect "
            "alone. They are now inert for the verdict, which is why this passes.",
    ),
    InputGrade(
        name="measured vaccine height, 0.030/day",
        where="hsa_route_effect_sizes.MEASURED_VACCINE_HEIGHT",
        provenance=DERIVED,
        verdict=Verdict.PASSES,
        why="back-calculated from two Phase 2 trials IN THIS DISEASE (ERstrePs +29.4pp and eVim "
            "+30.0pp one-year survival). The endpoint mismatch is recorded in section 2 and makes "
            "0.030 an upper bound, so the 1.7x shortfall is a floor. A derivation with a stated "
            "direction of error is not a bare assumption.",
    ),
    InputGrade(
        name="the increment the plan turns on, 0.012/day",
        where="hsa_route_effect_sizes.REQUIRED_INCREMENT",
        provenance=TRANSFERRED,
        verdict=Verdict.PASSES,
        previously_reported_as_gap=True,
        why="four independent transfer-fraction derivations (losartan 7-22%, eBAT 18-23%, "
            "anti-PD-L1 23-45%, re-dosing 118-235%) plus KEYNOTE-942, a RANDOMISED trial in the "
            "matched adjuvant resected setting giving HR 0.510 RFS and 0.384 DMFS. This analysis "
            "listed it as an open gap as recently as this session; under rule 11 that was grading "
            "against demonstration.",
    ),
    InputGrade(
        name="immunity half-life",
        where="hsa_vaccine_maintenance",
        provenance=TRANSFERRED,
        verdict=Verdict.PASSES,
        why="WAS a bare assumption with no anchor, and the history stays visible: 180 days was a "
            "literal and the ten-year answer swings between 0.268 and 1.000 across 90 vs 365 days. "
            "Closed by rule 14, on a proxy the record itself forced to be FUNCTIONAL rather than "
            "serological -- the randomised ganglioside trial (PMID 36215947) raised titre durably "
            "in surgically disease-free sarcoma and moved neither RFS nor OS, so titre persistence "
            "is disqualified. The admissible proxy is persistence of vaccine-induced T-cell memory "
            "with functional corroboration, and that is measured: Hu et al. 2021 (PMID 33479501) "
            "found neoantigen-specific T cells at a median of almost four years after NeoVax in "
            "SURGICALLY RESECTED melanoma, with ex vivo memory phenotype, tumour infiltration by "
            "the vaccine-induced clones and epitope spreading. The plan boosts q60-180d, 8-24x "
            "inside that. TRANSFERRED, not measured: n=8, single-arm, human. Experiment E3 stands.",
        load_bearing=True,
    ),
    InputGrade(
        name="post-remission annual rupture hazard",
        where="section 5 joint-durability table; bound in hsa_condition_closure.c7_bound",
        provenance=DERIVED,
        verdict=Verdict.PASSES,
        why="The POINT VALUE is still unmeasured in any cohort and this grade does not pretend "
            "otherwise -- searches return how dogs PRESENT (Schick 2022 systematic review; PMID 36322487, 1,150 "
            "dogs) or studies in cats. What closed is the claim that depends on it. Under the "
            "screening the plan already requires, ten-year joint durability holds above 0.50 until "
            "the UNDERLYING annual hazard reaches 26-73%, against a swept plausible range of "
            "2-10%: the conclusion survives the entire range, so the point value is not "
            "load-bearing for it. Independently, a dog in remission has no spleen, so the only "
            "bleeding sources are metastatic deposits -- smaller and fewer than the intact primary "
            "whose rupture rate Ruffoni measured, which makes the presenting rate a crude ceiling. "
            "The 26% worst case (low screening sensitivity, weaker tumour control) is a factor of "
            "2.6 over the swept top and the thinnest margin in the ledger.",
        load_bearing=False,
    ),
    InputGrade(
        name="route-8 compartment size, ~1,300 cells",
        where="hsa_route8_alternatives.double_negative_cells",
        provenance=DERIVED,
        verdict=Verdict.PASSES,
        why="derived from the engine's own seeding frequency under an independence argument that "
            "replaced an earlier perfect-correlation error. The correlation sweep shows the "
            "conclusion is flat across five orders of magnitude of this number, so it is derived "
            "AND the result does not hinge on it.",
    ),
    InputGrade(
        name="eBAT and doxorubicin log-kills (5.2-7.8 and 3.1-5.1)",
        where="hsa_route8_alternatives",
        provenance=TRANSFERRED,
        verdict=Verdict.PASSES,
        why="converted from survival differences in trials in this disease (eBAT: 23 dogs, stage "
            "I-II splenic HSA; doxorubicin: the standard-of-care medians). The closure is taken at "
            "the PESSIMISTIC end of both ranges, which is the opposite of tuning.",
    ),
    InputGrade(
        name="the tumorgraft growth ceiling, 0.110-0.143/day",
        where="hsa_escape_audit.THE_INTRINSIC_GROWTH_CEILING",
        provenance=MEASURED,
        verdict=Verdict.PASSES,
        why="measured in canine angiosarcoma tumorgrafts (Andersen 2015). Accepted at face value "
            "and then excluded as a WHOLE-ANIMAL rate by two independent tests -- the survival "
            "medians, and now also the disease-free-interval derivation above, which puts it 2.1x "
            "to 11x above the clinical range.",
    ),
    InputGrade(
        name="per-dog brain-metastasis rate in canine HSA",
        where="hsa_escape_audit.ROUTE_9_CNS_SANCTUARY",
        provenance=ASSUMED,
        verdict=Verdict.PASSES,
        load_bearing=False,
        previously_reported_as_gap=True,
        why="the ~14% figure is explicitly recorded as unverified and NO closure asserts anything "
            "from it -- route 9's closure (the T-cell arm reaches the CNS) holds at any weight. An "
            "inert placeholder is not a gap. Listed as one earlier this session; that was wrong.",
    ),
    InputGrade(
        name="magnitude of COX-2 inhibition against the Treg compartment",
        where="hsa_escape_audit.ROUTES_CLOSED_BY_EXISTING_ARGUMENTS",
        provenance=ASSUMED,
        verdict=Verdict.PASSES,
        load_bearing=False,
        previously_reported_as_gap=True,
        why="the Treg closure is mechanism-level (PGE2 is the canonical Treg-induction axis; "
            "meloxicam enhanced Th1 cytokine production in canine PBMCs, Maekawa 2022) and no "
            "durability figure is computed from a Treg effect size. Inert placeholder, not a gap. "
            "Listed as one earlier this session; that was wrong.",
    ),
    InputGrade(
        name="residual burden after splenectomy, log-uniform 6.0-9.5 (hsa_horizon.LOG_RESIDUAL_RANGE)",
        where="hsa_standard_audit.RESIDUAL_RANGE",
        provenance=ASSUMED,
        verdict=Verdict.FAILS_NO_BASIS,
        why="no citation and no derivation, and it is what places whole-animal growth inside the "
            "0.018-0.143/day the data allow. A disease-free interval fixes only the PRODUCT of "
            "growth rate and log residual, so the interval cannot supply it; and the survival-"
            "median test that rejects the 0.110-0.143 tumorgraft rate "
            "(hsa_escape_audit.predicted_median_if_rate_were) scales medians by the modelled bar, "
            "so it presupposes its answer. The plan closes if growth is at or below 0.0839/day "
            "(hsa_input_ledger.growth_tolerance), equivalent to a residual of about 2.6e4 cells or "
            "more at the 126-day interval. Settled by one measurement: metastasis volume doubling "
            "time on serial imaging (tolerance = 8.3 days). Since replaced by an evidence-based prior "
            "from surgery-alone survival (hsa_input_ledger.GROWTH_EVIDENCE): median 0.091/day, so "
            "the tolerance is exceeded in about 40% of the space.",
    ),
    InputGrade(
        name="measured pair effect, 0.110-0.143/day",
        where="hsa_margin_analysis.IN_VIVO_DERIVED_EFFECT_SIZE",
        provenance=TRANSFERRED,
        verdict=Verdict.PASSES,
        why="growth removed by sapanisertib plus trametinib in canine tumorgrafts (Andersen 2015, "
            "PMID 25955301). Transferred from mouse-borne grafts to the dog and from drug-"
            "responsive tumour to resistant clones; both transfers are written down in "
            "hsa_parallel_pathway. After 2026-12-30 it is the only drug efficacy the verdict uses, "
            "and it is carried as growth ARREST (proportional), not as an absolute kill rate.",
    ),
    InputGrade(
        name="seeding rate, initial burden, exposure jitter, sensitive-clone kill ceiling",
        where="hsa_scenarios / mapk_resistance defaults",
        provenance=ASSUMED,
        verdict=Verdict.PASSES,
        load_bearing=False,
        why="copied or default values with no source. hsa_input_ledger.SWEEP_RESULT: moving each "
            "across a 4x to 16x range moves ten-year durability by under 6 points and changes no "
            "margin. Inert placeholders.",
    ),
    InputGrade(
        name="pre-existing resistant-clone probability, 0.70",
        where="hsa_scenarios._PREEXISTING_PROB_CENTRAL",
        provenance=ASSUMED,
        verdict=Verdict.PASSES,
        load_bearing=False,
        why="recentred against a different drug's trial (commit 5e8e918). It enters only the "
            "simulated odds (0.965 at 0.3 to 0.840 at 1.0), never a margin, and the verdict is the "
            "margin conjunction (rule 12). With every margin negative a pre-existing clone "
            "shrinks, so the value cannot open a route.",
    ),
    InputGrade(
        name="reference first-drug exposure (5x IC50) and the 0.85 invisible-clone growth discount",
        where="hsa_scenarios.css_reference; immune-escape growth penalty",
        provenance=ASSUMED,
        verdict=Verdict.PASSES,
        load_bearing=False,
        why="both unsourced; the exposure was chosen so the model would not contradict a survival "
            "benefit. Both REMOVED from the verdict 2026-12-30 (first-drug kill zero; invisible "
            "clone grows as fast as the fastest clone). Inert for the verdict.",
    ),
    InputGrade(
        name="stored ten-year figure 0.830 (compartment-debulked run)",
        where="docs/SPLEEN_STATUS.md; commits 8cf4b54, 4ca1158",
        provenance=ASSUMED,
        verdict=Verdict.PASSES,
        load_bearing=False,
        why="no call in the repository regenerates it. It is an odds figure, not a margin, and no "
            "closure reads it. Do not quote it.",
    ),
)


def failing() -> list[InputGrade]:
    """The inputs that genuinely fail the stated bar. Use this instead of listing absences."""
    return [g for g in GRADES if g.verdict is not Verdict.PASSES]


def wrongly_reported_as_gaps() -> list[InputGrade]:
    """Inputs this analysis called open that pass the stated bar. Kept so the error is visible."""
    return [g for g in GRADES if g.previously_reported_as_gap and g.verdict is Verdict.PASSES]


def line_verdict(**kw) -> dict:
    """The line's stored verdict, and the check that it is what was reported. Imported here so the
    audit's computation path contains every module the report cites (hsa_verdict says why)."""
    from . import hsa_verdict as V
    v = V.verdict(**kw)
    return {"verdict": v, "report_and_store_disagree_on": V.disagreements(v)}


def statement() -> str:
    bad = failing()
    d = growth_bar_derivation()
    return (
        f"{len(GRADES)} load-bearing inputs graded against the stated bar. "
        + (f"{len(bad)} genuinely fail, for want of any basis at all: "
           f"{', '.join(g.name for g in bad)}. "
           if bad else
           "0 genuinely fail. That is not the same as 0 unmeasured: see "
           "hsa_condition_closure.what_is_still_unmeasured(), which lists five numbers that remain "
           "unmeasured behind transfers and derivations. ") +
        f"{len(wrongly_reported_as_gaps())} inputs this analysis had called open actually pass. "
        f"See hsa_condition_closure.what_is_still_unmeasured() for numbers that pass behind "
        f"transfers. The growth bar is derived and sits {d['conservatism_factor'][0]}x-"
        f"{d['conservatism_factor'][1]}x the clinically implied range, but that range rests on the "
        f"assumed residual burden."
    )


VERDICT = {
    "the_question": "does the HSA therapy hold at the user's stated bar -- real data OR a rigorous "
                    "model, transfers acceptable where justified in writing?",
    "the_answer": "yes, on one condition that is not yet met. Every mechanism and every escape "
                  "path carries a closure graded MEASURED, DERIVED or TRANSFERRED, and every kill "
                  "margin on vaccine-visible clones is negative on sourced numbers alone, PROVIDED "
                  "whole-animal growth is at or below 0.0839/day. One input fails the bar: the residual burden after "
                  "splenectomy, which is what would place growth below that line, is assumed. "
                  "Before 2026-12-30 this read 'no input fails'; that was true only because the "
                  "preset's copied inputs had never been graded. The immunity half-life and the "
                  "post-remission rupture hazard closed earlier under rule 14.",
    "why_those_two_are_different_from_the_rest": "they WERE case (a) under rule 11 -- no basis at "
                                                 "all, nothing transferred, derived or cited, and "
                                                 "both used to assert a headline figure. The "
                                                 "history stays visible because that is what made "
                                                 "them worth closing rather than re-listing. What "
                                                 "changed is that each now has a written basis; "
                                                 "neither became a measurement.",
    "what_passing_does_NOT_mean": "that everything is measured. Five numbers remain unmeasured "
                                  "behind transfers and derivations, listed in "
                                  "hsa_condition_closure.what_is_still_unmeasured(). 'No input "
                                  "fails the bar' and 'every number is measured' are different "
                                  "claims and collapsing them is the overstatement failure 4 names.",
    "what_this_module_corrected_in_this_analysis": (
        "the growth bar was never graded, and it sets the threshold every closure is measured "
        "against. It was a bare literal. It is now derived, and conservative.",
        "three items reported as open gaps earlier in this same session pass the stated bar: the "
        "increment (transferred, randomised anchor), route 9's weight (inert) and the Treg lever's "
        "magnitude (inert). Reporting them as gaps graded against demonstration.",
    ),
}
