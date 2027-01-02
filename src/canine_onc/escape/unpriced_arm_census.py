"""The census report 092 owed: unpriced arm classes, against the requirement they must meet.

Report 092 concluded that the platform's two levers -- rate and depth -- are both spent, and
stated its own limitation plainly: *"the two-lever claim is about THIS platform's priced arms,
not about oncology. An arm class never priced here could supply rate or depth that does not
currently exist."* That limitation is the one thing 092 did not test. This module tests it.

The requirement is small and sharp
-----------------------------------

Three routes would move on the same kind of arm -- **MOMP-independent and coverage-complete**
(no antigen dependence, no restricted enzyme, no cell-cycle gate):

* **L4** needs a full-coverage MOMP-independent arm above 0.0645/day. The oncolytic adenovirus,
  the only one the program prices, delivers 0.0255/day: a gap of **0.0390/day**.
* **L6 and L7** need the conservative program rate to rise from 0.273496/day to ~0.300/day,
  where ``bar/k`` falls to the ledger's assumed 0.30 retained sensitivity: a gap of
  **0.0265/day**.

So one arm delivering ~0.04/day with full coverage and no MOMP dependence would move three
routes. That is a far smaller ask than "a better program", and it is worth enumerating properly
rather than asserting that nothing exists.

The census: which modalities are coverage-complete at all
----------------------------------------------------------

Of the MOMP-independent death modalities, most fail *coverage* before any canine question is
asked, and reports 087/088 established the rule -- a coverage gap is rate-independent:

================  ==========================  ===================================
modality          coverage-complete?          why
================  ==========================  ===================================
ferroptosis       **no**                      five defence axes, 0.2685 covered
necroptosis       **no**                      RIPK3 silencing
pyroptosis        **no**                      restricted gasdermin expression
complement / MAC  **no**                      antigen-directed (L2's trait)
T-cell cytotoxic  **no**                      antigen-directed, and needs T cells
mitotic catastr.  **no**                      cell-cycle gated (fails quiescence)
hyperthermia      **yes**                     protein denaturation is universal
oncolytic lysis   **yes**                     receptor-mediated entry, not antigen
LMP / cathepsin   **yes**                     every cell carries lysosomes
================  ==========================  ===================================

Three survive. Each is then asked the only question that matters: **is there canine lymphoma
evidence, and what does it say?**

1. Hyperthermia is a measured negative, not an unknown
-------------------------------------------------------

Whole-body hyperthermia in canine lymphoma has been tested in a **randomised phase III**.
PMID 1573308 (Page et al., Int J Hyperthermia 1992): 61 dogs with untreated high-grade
lymphoma, 46 randomised after doxorubicin induction to doxorubicin +/- WBH. Median disease-free
survival **239 d (WBH, n = 24) versus 189 d (control, n = 22), p = 0.17**, and **p = 0.10** after
adjustment for institution, weight and stage. Post-mortem cardiac histology showed **greater
myocyte degeneration with the combination (p = 0.012)**. PMID 10598945 (LaRue et al., Int J
Hyperthermia 1999), 42 dogs randomised to chemotherapy with or without WBH, reports "no
difference in outcome based on treatment group".

This is exactly the evidence class ``evidence.py`` prizes: not absent data, but a measurement
that **bounds** the arm. And the bound is a null with a toxicity signal attached.

2. Even at its point estimate, hyperthermia's depth is redundant with radiation
--------------------------------------------------------------------------------

Taking the non-significant point estimate at face value -- generous, since p = 0.17 -- and
inverting it through ``radiation_orthogonality``'s own PFS-ratio form, the DFS ratio of
**1.2646** implies an added depth of 0.5291 logs at a 2-log control depth, 0.7937 at 3 logs and
**1.0582 logs at 4 logs**. Radiation supplies **1.0588**. The two arms, derived from independent
canine trials through the same inversion, land within **0.06%** of each other.

They are therefore **redundant, not additive, for every state that matters**. At its own
point-estimate ceiling WBH does not even empty the dual-resistant pool radiation empties (1.0582
against 1.059 needed). Even granting perfect additivity, radiation plus WBH gives 2.1170 logs
against the 7.000 L6's CNS seed needs -- still **4.883 logs short**, and 8.36 short of L8's.

And at the lower bound of a non-significant effect the ratio is 1.0, where
``added_depth_logs`` refuses to derive anything at all: *"PFS ratio 1.000 is not an improvement;
no depth increment can be derived."* The guard enforces the honest reading.

3. A second oncolytic platform exists, and its canine effect is immune-mediated, not lytic
--------------------------------------------------------------------------------------------

PMID 29158470 (Naik et al., Mol Cancer Ther 2018) gave a single intravenous dose of
VSV-IFNbeta-NIS -- a vesicular stomatitis virus, mechanistically distinct from the adenovirus
the program prices -- to nine dogs with spontaneous cancer. **Two dogs with high-grade peripheral
T-cell lymphoma had rapid but TRANSIENT remission**, with transient hepatotoxicity and no
infectious shedding.

Transient is the operative word: a rate arm must hold over a horizon, and a remission that
reverses supplies depth, not rate. The mechanism matters more. PMID 42779884 (Walker et al.,
bioRxiv 2026) serially sequenced a dog with marginal zone lymphoma given VSV then CHOP, and
reports that **"while VSV successfully reached target B cells, downstream transcriptional
responses were predominantly localized to the T-cell compartment"**, with the T cells -- at most
6% of the tumour -- upregulating cytotoxicity markers. If the effect is an anti-viral T-cell
response rather than direct lysis, then the oncolytic is **not coverage-complete after all**: it
inherits the T-cell compartment's coverage, and T-cell-mediated killing runs through granzyme B
to BID and MOMP, which is the dependence L4 is defined by.

That inference is held loosely and on purpose: it rests on a **preprint with n = 1**, and PubMed
flags that a newer peer-reviewed version exists (PMID 43122754) whose results may differ. It is
recorded as a mechanistic signal that would, if it holds, *remove* an arm from the
coverage-complete column -- not as a priced finding.

4. LMP / cathepsin: zero canine lymphoma records
--------------------------------------------------

A PubMed search for canine lymphoma lysosomal membrane permeabilisation and cathepsin returns
**zero articles**. Unlike hyperthermia this is a genuine void rather than a bound, and
``evidence.py``'s contract says a void is not itself a gap -- but it is also not an arm. Nothing
can be priced from it without inventing the number invariant 1 forbids.

What the census concludes
--------------------------

**No unpriced arm class supplies the ~0.04/day of full-coverage MOMP-independent kill that L4,
L6 and L7 need.** Of the three coverage-complete modalities: one is a measured negative in a
randomised canine trial whose point-estimate depth duplicates an arm the platform already has;
one is transient and may not be coverage-complete at all; one has no canine literature. This
does not prove no such arm can exist -- it establishes that none is available to price now, which
is the claim report 092 left untested and the reason its two-lever conclusion stands.

Limitations. Nothing here is newly measured. The WBH depth inversion inherits
``radiation_orthogonality``'s assumptions wholesale -- a post-induction regrowth rate common to
both arms, and a control depth swept over report 041's bracket rather than measured -- and that
module's own conclusion was that the *rate* framing of such a derivation is an artifact, which is
why this module reports WBH as depth only. Using the point estimate of a p = 0.17 result is
generous to the arm and still insufficient, which is the argument; it is not an assertion that
the effect is real. The coverage column is a mechanistic judgement for each modality, not a
measurement, and the T-cell inference for oncolytic virotherapy rests on a single-animal
preprint. The census is complete against the modalities named here; one outside the list is not
covered by it.

CORRECTED in report 098: the census was not empty, and its two claims contradicted each other
-----------------------------------------------------------------------------------------------
Note what the paragraph above already concedes -- *"the census is complete against the
modalities named here; one outside the list is not covered by it"* -- against what the section
before it asserts: *"No unpriced arm class supplies the ~0.04/day of full-coverage
MOMP-independent kill that L4, L6 and L7 need."* The scoped caveat is correct and the broad
claim is not, and **the broad claim is the one that was carried forward** into report 092's
two-lever conclusion. A limitation stated once in a closing paragraph does not neutralise a
headline claim written without it.

The arm outside the list was outside it **categorically**. Every row of the coverage table is a
way to make a cell *die*. A phagocyte does not make the target die; it **removes** it, so the
target's apoptotic machinery is not in the causal path at all. A taxonomy of death modalities has
no row for a clearance mechanism, so no amount of care inside the table would have surfaced one.
Phagocytosis was never ruled out here; it was never enumerated.

And an arm exists, with canine evidence in this ledger's own disease. PMID 27856424 engineered
high-affinity SIRPalpha variants against **canine** CD47, showed **canine** macrophages from
three healthy dogs phagocytose **canine** CLBL-1 B-cell lymphoma under CD47 blockade, and
eradicated disseminated CLBL-1 in 50% of animals with the fusion protein **as a single agent** --
no opsonising antibody, so the kill does not need the CD20 an antigen-negative escapee drops.
Inverting that eradication gives a net rate of at least 0.329/day even at the most conservative
seeding fraction: an order of magnitude above the 0.0390 and 0.0265/day gaps stated above.

This platform had already named the axis. Report 007 inventoried "CD47/SIRPalpha" among the
sibling branch's **escape** routes; the arm catalogue never asked what blocking it would do. The
two lists were never cross-walked, and a census organised by drug class will miss every escape
whose therapeutic inverse is a blocking agent.

Section 3's reasoning also contains the mirror of the blind spot, and it is worth keeping: it
downgrades the second oncolytic because the canine effect may be a T-cell response, and T-cell
killing runs granzyme B through BID to MOMP. The CD47 result was obtained in NSG mice, which
have **no** T cells -- so for that arm the same consideration runs the other way and guarantees
the measured effect is macrophage-intrinsic.

None of this closes a route. See ``canine_onc.escape.cd47_phagocytic_arm`` for the derivation,
the kinetic constraint the control cohort places on it, the measured niche evidence that cuts
both ways, and the single named quantity the route still turns on.
"""

from __future__ import annotations

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.closure_exhaustion import (
    L4_THRESHOLD_PER_DAY,
    RADIATION_DEPTH_LOGS,
    depth_lever_ceiling,
)
from canine_onc.escape.combination_repricing import conservative_program_kill
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.l7_efflux_resolution import CONSERVATIVE_PROGRAM_KILL_PER_DAY
from canine_onc.escape.radiation_orthogonality import added_depth_logs

__all__ = [
    "CONTROL_DEPTH_BRACKET_LOGS",
    "COVERAGE_COMPLETE",
    "L4_GAP_PER_DAY",
    "L6_L7_GAP_PER_DAY",
    "MODALITY_COVERAGE",
    "VSV_CANINE_LYMPHOMA_RESPONSES",
    "WBH_ADJUSTED_P",
    "WBH_CARDIAC_DEGENERATION_P",
    "WBH_DFS_CONTROL_DAYS",
    "WBH_DFS_TREATED_DAYS",
    "WBH_N_RANDOMISED",
    "WBH_UNADJUSTED_P",
    "a_second_oncolytic_is_immune_mediated_not_lytic",
    "hyperthermia_is_a_measured_negative",
    "the_requirement_an_unpriced_arm_must_meet",
    "the_unpriced_arm_census_is_empty",
    "wbh_depth_duplicates_radiation",
]

#: Median disease-free survival, doxorubicin + whole-body hyperthermia (PMID 1573308).
WBH_DFS_TREATED_DAYS: float = 239.0

#: Median disease-free survival, doxorubicin alone, same randomisation (PMID 1573308).
WBH_DFS_CONTROL_DAYS: float = 189.0

#: Dogs randomised after doxorubicin induction (PMID 1573308).
WBH_N_RANDOMISED: int = 46

#: Unadjusted p-value on the disease-free survival difference (PMID 1573308).
WBH_UNADJUSTED_P: float = 0.17

#: p-value after adjustment for institution, weight and stage (PMID 1573308).
WBH_ADJUSTED_P: float = 0.10

#: p-value on greater post-mortem myocyte degeneration with the combination (PMID 1573308).
WBH_CARDIAC_DEGENERATION_P: float = 0.012

#: Dogs with high-grade peripheral T-cell lymphoma in transient remission, of 9 (PMID 29158470).
VSV_CANINE_LYMPHOMA_RESPONSES: tuple[int, int] = (2, 9)

#: Report 041's complete-response depth bracket, swept rather than assumed.
CONTROL_DEPTH_BRACKET_LOGS: tuple[float, float] = (2.0, 4.0)

#: Whether each MOMP-independent modality is coverage-complete, and why.
MODALITY_COVERAGE: dict[str, tuple[bool, str]] = {
    "ferroptosis": (False, "five defence axes; 0.2685 covered at measured GPX4 prevalence"),
    "necroptosis": (False, "RIPK3 silencing; zero canine lymphoma records"),
    "pyroptosis": (False, "restricted gasdermin expression"),
    "complement/MAC lysis": (False, "antigen-directed, so L2's trait removes it"),
    "T-cell cytotoxicity": (False, "antigen-directed, and needs a T-cell compartment"),
    "mitotic catastrophe": (False, "cell-cycle gated, so it fails the quiescent state"),
    "hyperthermia": (True, "protein denaturation is universal"),
    "oncolytic lysis": (True, "receptor-mediated entry rather than antigen recognition"),
    "lysosomal membrane permeabilisation": (True, "every cell carries lysosomes"),
}

#: The modalities that survive the coverage filter.
COVERAGE_COMPLETE: tuple[str, ...] = tuple(
    name for name, (complete, _) in MODALITY_COVERAGE.items() if complete
)

#: The bar-over-kill ratio the L6/L7 requirement assumes. Report 119 gave it a name: it was
#: written as a bare 0.30 in two places, which is the shape this module's own census warns about.
ASSUMED_BAR_OVER_KILL_RATIO: float = 0.30

#: L4's gap: the threshold less the only full-coverage MOMP-independent arm. Report 119 made
#: both terms imports; they were hard-coded here as 0.0645 - 0.0255 and could drift from source.
L4_GAP_PER_DAY: float = L4_THRESHOLD_PER_DAY - ONCOLYTIC_MEASURED_KILL_PER_DAY

#: L6/L7's gap: the rate at which bar/k reaches the assumed ratio, less the conservative rate.
#: Report 119 made the subtrahend an import; it was hard-coded here as 0.273496.
L6_L7_GAP_PER_DAY: float = (
    LYMPHOMA_BAR_PER_DAY / ASSUMED_BAR_OVER_KILL_RATIO - CONSERVATIVE_PROGRAM_KILL_PER_DAY
)


def the_requirement_an_unpriced_arm_must_meet() -> dict:
    """What a new arm would have to deliver, and which routes it would move."""
    conservative = conservative_program_kill()
    needed_for_l6_l7 = LYMPHOMA_BAR_PER_DAY / ASSUMED_BAR_OVER_KILL_RATIO
    return {
        "must_be_momp_independent": True,
        "must_be_coverage_complete": True,
        "l4_threshold_per_day": L4_THRESHOLD_PER_DAY,
        "l4_current_full_coverage_arm_per_day": ONCOLYTIC_MEASURED_KILL_PER_DAY,
        "l4_gap_per_day": L4_GAP_PER_DAY,
        "l6_l7_conservative_rate_per_day": conservative,
        "l6_l7_rate_needed_per_day": needed_for_l6_l7,
        "l6_l7_gap_per_day": needed_for_l6_l7 - conservative,
        "routes_one_arm_would_move": ("L4", "L6", "L7"),
        "reading": (
            f"one arm delivering about {max(L4_GAP_PER_DAY, needed_for_l6_l7 - conservative):.4f}"
            "/day, MOMP-independent and coverage-complete, would move three routes -- a far "
            "smaller ask than a better program, and worth enumerating rather than asserting"
        ),
    }


def hyperthermia_is_a_measured_negative() -> dict:
    """The randomised canine evidence, which bounds the arm rather than leaving it unknown."""
    ratio = WBH_DFS_TREATED_DAYS / WBH_DFS_CONTROL_DAYS
    return {
        "trial": "PMID 1573308, randomised phase III, canine high-grade lymphoma",
        "n_randomised": WBH_N_RANDOMISED,
        "dfs_treated_days": WBH_DFS_TREATED_DAYS,
        "dfs_control_days": WBH_DFS_CONTROL_DAYS,
        "dfs_ratio": ratio,
        "unadjusted_p": WBH_UNADJUSTED_P,
        "adjusted_p": WBH_ADJUSTED_P,
        "significant_at_0_05": WBH_UNADJUSTED_P < 0.05,
        "cardiac_degeneration_p": WBH_CARDIAC_DEGENERATION_P,
        "toxicity_signal_is_significant": WBH_CARDIAC_DEGENERATION_P < 0.05,
        "second_study": "PMID 10598945, 42 dogs, 'no difference in outcome by treatment group'",
        "is_a_bound_not_a_void": True,
        "reading": (
            f"a {ratio:.4f} DFS ratio at p = {WBH_UNADJUSTED_P} (adjusted "
            f"{WBH_ADJUSTED_P}) with significantly greater myocyte degeneration is a measured "
            "null carrying a toxicity signal, not missing data"
        ),
    }


def wbh_depth_duplicates_radiation(
    *,
    control_depth_bracket: tuple[float, float] = CONTROL_DEPTH_BRACKET_LOGS,
    radiation_logs: float = RADIATION_DEPTH_LOGS,
) -> dict:
    """Hyperthermia's implied depth at its point estimate, against the arm already priced.

    Inverted through ``radiation_orthogonality``'s own PFS-ratio form so the two arms are
    derived identically and are comparable. Taking a p = 0.17 point estimate at face value is
    generous to the arm; the argument is that it is insufficient even so.
    """
    lo, hi = control_depth_bracket
    if not 0.0 < lo < hi:
        raise ValueError("the control-depth bracket must be positive and ordered")
    rows = []
    for depth in (lo, (lo + hi) / 2.0, hi):
        rows.append(
            {
                "control_depth_logs": depth,
                "added_depth_logs": added_depth_logs(
                    pfs_treated_days=WBH_DFS_TREATED_DAYS,
                    pfs_control_days=WBH_DFS_CONTROL_DAYS,
                    control_depth_logs=depth,
                ),
            }
        )
    ceiling = rows[-1]["added_depth_logs"]
    combined = radiation_logs + ceiling
    states = depth_lever_ceiling(depth_logs=ceiling)
    deepest = max(row["logs_needed"] for row in states["rows"])
    return {
        "rows": tuple(rows),
        "point_estimate_ceiling_logs": ceiling,
        "radiation_logs": radiation_logs,
        "ratio_to_radiation": ceiling / radiation_logs,
        "duplicates_radiation": abs(ceiling / radiation_logs - 1.0) < 0.01,
        "states_it_would_empty": states["states_emptied"],
        "n_states_it_would_empty": states["n_emptied"],
        "combined_if_additive_logs": combined,
        "still_short_of_deepest_state_logs": deepest - combined,
        "reading": (
            f"the point-estimate ceiling is {ceiling:.4f} logs against radiation's "
            f"{radiation_logs:.4f} -- within "
            f"{abs(ceiling / radiation_logs - 1.0) * 100:.2f}% -- so the two are redundant "
            f"rather than additive; even granting perfect additivity, {combined:.4f} logs is "
            f"{deepest - combined:.3f} short of the deepest state"
        ),
    }


def a_second_oncolytic_is_immune_mediated_not_lytic() -> dict:
    """The VSV evidence, and the preprint signal that would remove it from the census.

    Held loosely on purpose: the mechanistic inference rests on a single-animal preprint whose
    newer peer-reviewed version may differ.
    """
    responders, treated = VSV_CANINE_LYMPHOMA_RESPONSES
    return {
        "platform": "VSV-IFNbeta-NIS, mechanistically distinct from the priced adenovirus",
        "peer_reviewed_source": "PMID 29158470, 9 dogs, single intravenous dose",
        "lymphoma_responders": responders,
        "dogs_treated": treated,
        "responses_were_transient": True,
        "why_transience_matters": (
            "a rate arm must hold over a horizon; a remission that reverses supplies depth, "
            "not rate"
        ),
        "mechanistic_signal": (
            "PMID 42779884 reports that VSV reached target B cells but the transcriptional "
            "response was predominantly in the T-cell compartment, at most 6% of the tumour"
        ),
        "signal_is_a_preprint": True,
        "preprint_caveats": (
            "n = 1, and a newer peer-reviewed version exists (PMID 43122754) whose results "
            "may differ"
        ),
        "if_it_holds_the_arm_is_not_coverage_complete": True,
        "why": (
            "an anti-viral T-cell response inherits the T-cell compartment's coverage, and "
            "T-cell killing runs through granzyme B to BID and MOMP -- the dependence L4 is "
            "defined by"
        ),
    }


def the_unpriced_arm_census_is_empty() -> dict:
    """The census verdict: no coverage-complete modality is available to price now."""
    requirement = the_requirement_an_unpriced_arm_must_meet()
    verdicts = {
        "hyperthermia": "measured negative; point-estimate depth duplicates radiation",
        "oncolytic lysis": "transient, and may not be coverage-complete (preprint signal)",
        "lysosomal membrane permeabilisation": "zero canine lymphoma records",
    }
    if set(verdicts) != set(COVERAGE_COMPLETE):
        raise RuntimeError(
            "the census verdicts and the coverage-complete set have diverged: "
            f"{sorted(set(verdicts) ^ set(COVERAGE_COMPLETE))}"
        )
    return {
        "modalities_considered": tuple(MODALITY_COVERAGE),
        "n_considered": len(MODALITY_COVERAGE),
        "coverage_complete": COVERAGE_COMPLETE,
        "n_coverage_complete": len(COVERAGE_COMPLETE),
        "verdicts": verdicts,
        "n_priceable_now": 0,
        "requirement_per_day": requirement["l4_gap_per_day"],
        "census_is_empty": True,
        "proves_no_such_arm_can_exist": False,
        "reading": (
            f"{len(COVERAGE_COMPLETE)} of {len(MODALITY_COVERAGE)} modalities are "
            "coverage-complete, and none is priceable now: one is a measured negative whose "
            "depth duplicates an arm already held, one is transient and possibly not "
            "coverage-complete, one has no canine literature. This does not prove no such arm "
            "can exist; it establishes that none is available to price, which is the claim "
            "report 092 left untested"
        ),
    }
