"""Three cohorts contradict the residual's bar by nearly five-fold, and the arm that fits is identified.

Report 373 left one residual in the 22-disease program: histiocytic sarcoma traverses six routes, and
only at its assigned bar, because every forward arm is slower than that bar. It named two things as
unresolved -- whether the bar is right, and what arm could exceed it. This report addresses both and
closes neither, which is the honest outcome.

Three independent cohorts, one bound
-------------------------------------
Report 353's inversion bounds net progression on a cohort that progressed: net <= L*ln(10)/T. Applied
to three multi-institutional histiocytic sarcoma cohorts:

  - PMID 17338159 (Skorupski 2007, J Vet Intern Med): 59 dogs at EIGHT institutions, CD18 confirmed in
    23, CCNU at 60-90 mg/m2, overall response 46% in the 56 with gross measurable disease, MEDIAN
    SURVIVAL 106 DAYS. Thrombocytopenia and hypoalbuminaemia predicted under a month.
  - PMID 32323304 (Purzycka 2020, J Small Anim Pract): 30 miniature schnauzers at two UK referral
    centres, 24 of 29 imaged with lung or mediastinal involvement, MEDIAN OVERALL SURVIVAL 117 DAYS
    (range 10 to 790) excluding dogs euthanased within three days. Responses were common but
    "usually short-lived".
  - PMID 34878710 (Murray 2022, Vet Comp Oncol): 27 dogs at eleven centres with LOCALIZED primary
    pulmonary disease, curative-intent surgery plus adjuvant CCNU, MEDIAN SURVIVAL 432 DAYS.

The two disseminated cohorts bound net progression at about 0.04/day. The localized curative-intent
cohort bounds it at about 0.01/day. THE ASSIGNED BAR IS 0.19/DAY -- between four and five times the
bound that two independent disseminated cohorts permit.

Report 348 had already flagged this bar as contradicted by a factor of 2.11. Three further cohorts make
it roughly 4.5 to 4.9, and they are not the same evidence: 59 dogs across eight institutions, 30 dogs
of one breed across two, and 27 dogs across eleven.

Why that does not close the six routes
---------------------------------------
IT WOULD BE TRIVIAL TO CLOSE THEM. Report 373 showed the disease closes at every swept bar up to 0.170,
so any of the bounds above would take the residual to zero and the whole 22-disease program with it.

THAT IS EXACTLY WHY THIS REPORT DOES NOT DO IT. A bar swapped at the moment it would clear the last
open row is a bar fitted to the verdict, and AGENTS.md invariant 7 refuses sub-bar closure structurally
rather than case by case. The three medians above are also OVERALL SURVIVAL, not progression-free
survival: they include death from any cause and from treatment, so they bound a longer interval than
progression and the implied net rates are conservative in a direction that happens to favour the
convenient answer. A principled re-derivation of this bar is its own piece of work, with its own
scrutiny, and it must not arrive as a side effect of wanting a program to close.

SO HISTIOCYTIC SARCOMA'S SIX ROUTES ARE REPORTED OPEN AT THE ASSIGNED BAR. What changes is the
characterisation: the residual rests on a threshold that FOUR independent lines of evidence now
contradict, three of them added here.

The arm that fits, and the one measurement it lacks
-----------------------------------------------------
Report 373 said closure needs an arm faster than any priced. A candidate exists and its selectivity is
measured. PMID 19760220 (Hafeman 2010, Cancer Immunol Immunother, PMC11029889) treated canine malignant
histiocytosis with LIPOSOMAL CLODRONATE:

  - canine MH cells were VERY SUSCEPTIBLE to liposomal-clodronate-induced apoptosis, while OTHER TUMOUR
    CELL LINES WERE RESISTANT
  - labelled liposomes showed susceptibility was DIRECTLY RELATED TO THE EFFICIENCY OF LIPOSOME UPTAKE
  - in five pet dogs with spontaneous disease, a short course elicited significant TUMOUR REGRESSION IN
    TWO OF FIVE

THE SELECTIVITY IS A FUNCTION, NOT A MARKER LEVEL, and that is the mechanistically interesting part.
Every targeted arm in this package selects on expression: a receptor, an antigen, a transporter. Report
369 recorded what that costs -- CTVT strips CD1a, CD83, CD40, CD80, CD86 and MHC I and II from host
presenting cells, so an arm aimed at any of them loses its address. A phagocytosis-delivered arm has no
such address to lose. It fails only if the tumour STOPS PHAGOCYTOSING, which for a histiocytic lineage
means ceasing to be the thing it is. ESCAPE BY DOWNREGULATION IS THEREFORE HARDER HERE THAN FOR ANY
MARKER-DIRECTED ARM IN THE SET, and that is a claim about the escape route's topology rather than about
potency.

What it does not have is a RATE. Two of five is a response fraction with no time attached in the
abstract, and PMC holds no full text for this paper -- the same publisher withheld PMC11030039 at report
369. SO THIS PRICES NOTHING PER DAY AND CLOSES NOTHING. The single missing measurement is named: time
to response under a phagocytosis-delivered arm, which is a dose-and-schedule study rather than a
discovery.

The negative result
--------------------
PMID 30478841 records that LOMUSTINE IS INEFFECTIVE FOR HAEMOPHAGOCYTIC HISTIOCYTIC SARCOMA. The
variant that most aggressively phagocytoses is the one conventional therapy fails -- which is either a
coincidence or the sharpest version of the argument above, and this package does not have the evidence
to say which.

Sources: PMIDs 17338159, 32323304, 34878710, 19760220, 30478841. Reuses report 353's inversion via
``lethal_burden_upper_bound_logs`` and report 373's sweep rather than restating either.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "LOMUSTINE_FAILS_THE_MOST_PHAGOCYTIC_VARIANT",
    "SELECTIVITY_BY_FUNCTION_RESISTS_DOWNREGULATION",
    "SWAPPING_THE_BAR_NOW_WOULD_BE_FITTING_IT",
    "THE_THREE_SURVIVAL_COHORTS",
    "WHAT_THE_PHAGOCYTOSIS_ARM_LACKS",
    "SurvivalCohort",
    "the_residual_bar_is_contradicted_four_ways",
]


@dataclass(frozen=True)
class SurvivalCohort:
    """One histiocytic sarcoma cohort with a median survival and the disease extent it describes.

    Extent is required because a localized curative-intent cohort and a disseminated one bound
    different quantities, and pooling them would be the error report 357b warned about.
    """

    pmid: str
    n_dogs: int
    institutions: int
    median_survival: float
    extent: str

    def __post_init__(self) -> None:
        if self.n_dogs <= 0 or self.institutions <= 0:
            raise ValueError(f"{self.pmid}: a cohort needs dogs and a site count")
        if self.median_survival <= 0:
            raise ValueError(f"{self.pmid}: median survival must be positive")
        if self.extent not in {"disseminated or measurable", "localized, curative intent"}:
            raise ValueError(f"{self.pmid}: state the disease extent the median describes")

    @property
    def net_progression_ceiling(self) -> float:
        """Greatest net progression this median permits, by report 353's inversion."""
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.median_survival, 4)

    @property
    def shortfall_against_the_assigned_bar(self) -> float:
        """How many times the assigned bar exceeds what this cohort's median permits."""
        return round(growth_bar_for("histiocytic_sarcoma") / self.net_progression_ceiling, 2)


#: The three cohorts, kept separate by extent rather than pooled.
THE_THREE_SURVIVAL_COHORTS: tuple[SurvivalCohort, ...] = (
    SurvivalCohort(
        pmid="17338159",
        n_dogs=59,
        institutions=8,
        median_survival=106.0,
        extent="disseminated or measurable",
    ),
    SurvivalCohort(
        pmid="32323304",
        n_dogs=30,
        institutions=2,
        median_survival=117.0,
        extent="disseminated or measurable",
    ),
    SurvivalCohort(
        pmid="34878710",
        n_dogs=27,
        institutions=11,
        median_survival=432.0,
        extent="localized, curative intent",
    ),
)

#: The refusal, which the convenience of the alternative makes necessary.
SWAPPING_THE_BAR_NOW_WOULD_BE_FITTING_IT: str = (
    "IT WOULD BE TRIVIAL TO CLOSE THE SIX ROUTES. Report 373 showed the disease closes at every swept "
    "bar up to 0.170, so any bound derived here would take the residual to zero and the whole "
    "22-disease program with it. THAT IS EXACTLY WHY THIS REPORT DOES NOT DO IT: a bar swapped at the "
    "moment it would clear the last open row is A BAR FITTED TO THE VERDICT, and AGENTS.md invariant 7 "
    "refuses sub-bar closure structurally rather than case by case. The three medians are also OVERALL "
    "SURVIVAL rather than progression-free survival -- they include death from any cause and from "
    "treatment, so they bound a longer interval than progression and the implied rates are "
    "conservative in the direction that happens to favour the convenient answer. A principled "
    "re-derivation is its own piece of work with its own scrutiny and must not arrive as a side effect "
    "of wanting a program to close. HISTIOCYTIC SARCOMA'S SIX ROUTES ARE REPORTED OPEN AT THE ASSIGNED "
    "BAR."
)

#: The mechanistic claim that distinguishes this arm from every other in the package.
SELECTIVITY_BY_FUNCTION_RESISTS_DOWNREGULATION: str = (
    "PMID 19760220 treated canine malignant histiocytosis with LIPOSOMAL CLODRONATE: MH cells were VERY "
    "SUSCEPTIBLE to liposomal-clodronate-induced apoptosis while OTHER TUMOUR CELL LINES WERE RESISTANT, "
    "labelled liposomes showed susceptibility was DIRECTLY RELATED TO THE EFFICIENCY OF LIPOSOME UPTAKE, "
    "and in five pet dogs a short course elicited significant TUMOUR REGRESSION IN TWO OF FIVE. THE "
    "SELECTIVITY IS A FUNCTION, NOT A MARKER LEVEL. Every other targeted arm in this package selects on "
    "expression -- a receptor, an antigen, a transporter -- and report 369 recorded what that costs, "
    "CTVT stripping CD1a, CD83, CD40, CD80, CD86 and MHC I and II from host presenting cells so that an "
    "arm aimed at any of them loses its address. A PHAGOCYTOSIS-DELIVERED ARM HAS NO SUCH ADDRESS TO "
    "LOSE: it fails only if the tumour STOPS PHAGOCYTOSING, which for a histiocytic lineage means "
    "ceasing to be the thing it is. ESCAPE BY DOWNREGULATION IS HARDER HERE THAN FOR ANY "
    "MARKER-DIRECTED ARM IN THE SET -- a claim about the escape route's topology, not about potency."
)

#: The one thing the candidate arm does not supply.
WHAT_THE_PHAGOCYTOSIS_ARM_LACKS: str = (
    "What it does not have is A RATE. Two of five is a response fraction with NO TIME ATTACHED in the "
    "abstract, and PMC HOLDS NO FULL TEXT for this paper -- the same publisher withheld PMC11030039 at "
    "report 369. SO IT PRICES NOTHING PER DAY AND CLOSES NOTHING. The single missing measurement is "
    "named: TIME TO RESPONSE UNDER A PHAGOCYTOSIS-DELIVERED ARM, which is a dose-and-schedule study "
    "rather than a discovery."
)

#: The negative result, which may be the sharpest form of the argument or a coincidence.
LOMUSTINE_FAILS_THE_MOST_PHAGOCYTIC_VARIANT: str = (
    "PMID 30478841 records that LOMUSTINE IS INEFFECTIVE FOR HAEMOPHAGOCYTIC HISTIOCYTIC SARCOMA. The "
    "variant that most aggressively phagocytoses is the one conventional therapy fails, which is either "
    "a coincidence or the sharpest version of the selectivity argument above, and THIS PACKAGE DOES NOT "
    "HAVE THE EVIDENCE TO SAY WHICH."
)


def the_residual_bar_is_contradicted_four_ways() -> dict[str, object]:
    """Report the three bounds, the shortfall, the candidate arm, and the unchanged verdict."""
    disseminated = tuple(
        c for c in THE_THREE_SURVIVAL_COHORTS if c.extent == "disseminated or measurable"
    )
    return {
        "cohorts": len(THE_THREE_SURVIVAL_COHORTS),
        "dogs": sum(c.n_dogs for c in THE_THREE_SURVIVAL_COHORTS),
        "assigned_bar": growth_bar_for("histiocytic_sarcoma"),
        "disseminated_ceilings": tuple(c.net_progression_ceiling for c in disseminated),
        "worst_shortfall": max(c.shortfall_against_the_assigned_bar for c in disseminated),
        "every_disseminated_cohort_contradicts_the_bar": all(
            c.shortfall_against_the_assigned_bar > 1.0 for c in disseminated
        ),
        "candidate_arm": "liposomal clodronate, selectivity by phagocytic uptake",
        "candidate_arm_prices_a_rate": False,
        "bar_was_changed": False,
        "open_rows": ("histiocytic_sarcoma",),
    }
