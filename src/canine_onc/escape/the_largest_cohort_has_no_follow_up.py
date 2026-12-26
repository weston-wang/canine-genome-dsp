"""The largest CTVT cohort ever assembled carries no follow-up, and says why the sites do not matter.

PMID 35781651 (Strakova 2022, Vet Rec, PMC7615771) reports a database of 1916 dogs with confirmed or
suspected CTVT, collected 2009 to 2020 by more than a hundred veterinarians across 59 countries on
every inhabited continent. It is, by an order of magnitude, the largest CTVT cohort this package has
seen. IT CONTAINS NO TIME-TO-EVENT DATA AT ALL: it is a cross-sectional record of sex and primary
infection site, and no amount of size substitutes for follow-up. That is stated first because the
temptation with a cohort this large is to treat it as the missing median, and it cannot be.

What 1916 dogs do settle
------------------------
The extragenital denominator, which no smaller series could fix:

  - 1865 of 1916 (97.3%) had genital involvement
  - 32 of 1916 (1.7%) had PRIMARY ORONASAL CTVT WITH NO GENITAL INVOLVEMENT
  - 19 of 1916 (1.0%) had other primary extragenital disease: eyes, skin, rectum, urethra or
    inguinal lymph nodes

So FIFTY-ONE DOGS IN 1916 (2.7%) CARRIED NO GENITAL TUMOUR AT ALL. Report 365's 131-dog series counted
ANY involvement and found 87% genital; this counts PRIMARY site with no genital involvement and finds
97.3%. The two are compatible because they count different things, and recording that explicitly is
the point: a site frequency means nothing without its inclusion rule.

The sex disparity, now powered
-------------------------------
Report 365's series saw nasal CTVT in 6 of 51 males against 2 of 80 females and could not call it
(p = 0.055, eight dogs). THIS DATABASE SETTLES THE SAME QUESTION IN THE SAME DIRECTION: 27 of 32
primary oronasal cases were male, a 5.4 to 1 ratio (male proportion 0.84, 95% CI 0.67-0.95,
p = 0.0001, exact binomial), corroborated independently in a literature review at 53 of 65 male,
4.4 to 1 (p = 2.79e-7). MALE DOGS CARRY FOUR TO FIVE TIMES THE RISK of primary oronasal CTVT.

The authors disclose the bias that cuts against them, which is why the finding survives: their
database is FEMALE-biased overall, 1245 females to 671 males, because mass spay/neuter campaigns
prioritise females. A female-biased sampling frame producing a male-biased oronasal subset means the
true disparity is more likely understated than overstated.

The mechanism is anatomy times behaviour, and it is not a tumour property
-------------------------------------------------------------------------
Female genital CTVT involves the vulva and is EXPOSED; male genital CTVT sits at the base of the penis
ENCLOSED WITHIN THE PREPUCE. Male dogs sniff and lick female genitalia more than females sniff either
sex. The transmission opportunity is therefore asymmetric twice over -- in what is accessible and in
who does the accessing -- and the oronasal sex ratio follows from host behaviour rather than from
anything about the tumour. For a cancer whose infectious agent is the cancer cell itself, EPIDEMIOLOGY
IS PARTLY ETHOLOGY.

Why the extragenital sites are a terminal branch, not a sanctuary
-----------------------------------------------------------------
The authors make a fitness argument worth importing: CTVT cells have adapted to the genital
environment over thousands of years, so oronasal sites are LIKELY SUBOPTIMAL FOR ENGRAFTMENT, and
oronasal CTVT is "AN EVOLUTIONARY DEAD END for this contagious cancer lineage, offering limited
opportunities for further transmission". Sniffing and licking opportunities arise constantly while
oronasal CTVT stays under 2%, so transmission by that route is an unlikely outcome per contact.

For the escape framework this matters in a specific way. An extragenital site would be an escape route
if it were a place the lineage could expand from while therapy failed to reach it. It is not, on two
counts recorded here. At the POPULATION level it is a dead end by the authors' own fitness argument.
At the INDIVIDUAL level report 359's anchor is already nasal: PMID 32557494 treated 12 dogs with NASAL
transmissible venereal tumour and reached complete remission IN ALL TWELVE on weekly vincristine. THE
EXTRAGENITAL SITE IS NOT A PHARMACOLOGICAL SANCTUARY IN THIS DISEASE, and that conclusion rests on a
treated cohort rather than on the absence of one.

CTVT's row stays OPEN, because none of this is a progression interval. Twenty-one of twenty-two.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "EPIDEMIOLOGY_IS_PARTLY_ETHOLOGY",
    "THE_DATABASE_HAS_NO_TIME_TO_EVENT_DATA",
    "THE_EXTRAGENITAL_SITE_IS_NOT_A_SANCTUARY",
    "THE_ORONASAL_SEX_DISPARITY",
    "THE_SITE_CENSUS_OF_1916_DOGS",
    "SiteCensus",
    "the_largest_cohort_has_no_follow_up",
]

#: Stated before anything else, because size invites the wrong inference.
THE_DATABASE_HAS_NO_TIME_TO_EVENT_DATA: str = (
    "PMID 35781651 (Strakova 2022, Vet Rec, PMC7615771) reports 1916 dogs with confirmed or suspected "
    "CTVT, collected 2009 to 2020 by more than a hundred veterinarians across 59 countries on every "
    "inhabited continent -- by an order of magnitude the largest CTVT cohort this package has seen. IT "
    "CONTAINS NO TIME-TO-EVENT DATA AT ALL. It records sex and primary infection site "
    "cross-sectionally, with no follow-up, no response scoring and no progression. NO AMOUNT OF SIZE "
    "SUBSTITUTES FOR FOLLOW-UP, and this cohort is not the missing median."
)


@dataclass(frozen=True)
class SiteCensus:
    """Primary-site counts for a cohort, carrying the inclusion rule that makes them comparable.

    A site frequency is meaningless without its rule: counting ANY involvement and counting PRIMARY
    site with no genital involvement give different numbers from the same disease. The rule is a
    field so that two censuses cannot be compared without it.
    """

    pmid: str
    total: int
    genital_involvement: int
    primary_oronasal_no_genital: int
    other_primary_extragenital: int
    inclusion_rule: str

    def __post_init__(self) -> None:
        if self.total <= 0:
            raise ValueError("total must be positive")
        parts = (
            self.genital_involvement
            + self.primary_oronasal_no_genital
            + self.other_primary_extragenital
        )
        if parts != self.total:
            raise ValueError(f"site counts sum to {parts}, not the {self.total} recorded")
        if not self.inclusion_rule.strip():
            raise ValueError("a site census without its inclusion rule is not comparable")

    @property
    def no_genital_tumour(self) -> int:
        """Dogs carrying no genital tumour at all."""
        return self.primary_oronasal_no_genital + self.other_primary_extragenital

    @property
    def no_genital_fraction(self) -> float:
        """The extragenital denominator no smaller series could fix."""
        return round(self.no_genital_tumour / self.total, 3)


#: The site census, with the rule that distinguishes it from report 365's.
THE_SITE_CENSUS_OF_1916_DOGS: SiteCensus = SiteCensus(
    pmid="35781651",
    total=1916,
    genital_involvement=1865,
    primary_oronasal_no_genital=32,
    other_primary_extragenital=19,
    inclusion_rule=(
        "PRIMARY site, with oronasal counted only where there is NO genital involvement; dogs with "
        "more than one tumour fall under genital if any tumour involves the genitals. Report 365's "
        "131-dog series counted ANY involvement instead and found 87% genital against 97.3% here, "
        "and the two are compatible because they count different things"
    ),
)

#: Report 365's underpowered trend, settled in the same direction at scale.
THE_ORONASAL_SEX_DISPARITY: str = (
    "Report 365's series saw nasal CTVT in 6 of 51 males against 2 of 80 females and COULD NOT CALL "
    "IT (p = 0.055 on eight dogs). This database settles the same question in the same direction: 27 "
    "OF 32 PRIMARY ORONASAL CASES WERE MALE, a 5.4 to 1 ratio (male proportion 0.84, 95% CI "
    "0.67-0.95, p = 0.0001, exact binomial), corroborated independently in a literature review at 53 "
    "of 65 male, 4.4 to 1 (p = 2.79e-7). MALE DOGS CARRY FOUR TO FIVE TIMES THE RISK. The authors "
    "disclose the bias that cuts AGAINST their finding, which is why it survives: their database is "
    "FEMALE-biased overall, 1245 females to 671 males, because mass spay/neuter campaigns prioritise "
    "females, so a female-biased frame producing a male-biased oronasal subset means the true "
    "disparity is more likely UNDERSTATED than overstated."
)

#: The mechanism, which is about the host and not the tumour.
EPIDEMIOLOGY_IS_PARTLY_ETHOLOGY: str = (
    "Female genital CTVT involves the vulva and is EXPOSED; male genital CTVT sits at the base of the "
    "penis ENCLOSED WITHIN THE PREPUCE. Male dogs sniff and lick female genitalia more than females "
    "sniff either sex. The transmission opportunity is asymmetric TWICE OVER, in what is accessible "
    "and in who does the accessing, so the oronasal sex ratio follows from HOST BEHAVIOUR rather than "
    "from any property of the tumour. For a cancer whose infectious agent is the cancer cell itself, "
    "EPIDEMIOLOGY IS PARTLY ETHOLOGY -- and a transmission route that runs through behaviour is "
    "interruptible by behaviour, which no cytotoxic argument reaches."
)

#: Two independent grounds, one population-level and one from a treated cohort.
THE_EXTRAGENITAL_SITE_IS_NOT_A_SANCTUARY: str = (
    "An extragenital site would be an escape route if the lineage could expand from it while therapy "
    "failed to reach it. IT IS NOT, on two independent counts. AT THE POPULATION LEVEL the authors "
    "argue CTVT cells have adapted to the genital environment over thousands of years so oronasal "
    "sites are LIKELY SUBOPTIMAL FOR ENGRAFTMENT, and oronasal CTVT is AN EVOLUTIONARY DEAD END "
    "offering limited opportunity for further transmission; sniffing and licking opportunities arise "
    "constantly while oronasal CTVT stays under 2%, so transmission by that route is an unlikely "
    "outcome per contact. AT THE INDIVIDUAL LEVEL report 359's anchor is ALREADY NASAL: PMID 32557494 "
    "treated 12 dogs with NASAL transmissible venereal tumour and reached COMPLETE REMISSION IN ALL "
    "TWELVE on weekly vincristine. THE EXTRAGENITAL SITE IS NOT A PHARMACOLOGICAL SANCTUARY IN THIS "
    "DISEASE, and that rests on a treated cohort rather than on the absence of one."
)


def the_largest_cohort_has_no_follow_up() -> dict[str, object]:
    """Report the site census, the powered sex disparity, and the unchanged row.

    Returns the extragenital denominator, whether the cohort carries follow-up, and the open row.
    """
    census = THE_SITE_CENSUS_OF_1916_DOGS
    return {
        "pmid": census.pmid,
        "total_dogs": census.total,
        "no_genital_tumour": census.no_genital_tumour,
        "no_genital_fraction": census.no_genital_fraction,
        "carries_time_to_event_data": False,
        "is_the_missing_median": False,
        "oronasal_male_to_female": "5.4:1 in database, 4.4:1 in literature",
        "extragenital_is_a_sanctuary": False,
        "open_rows": ("ctvt",),
    }
