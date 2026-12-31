"""TWO ASKS ANSWERED TOGETHER: MAINTENANCE AFTER THE COURSE, AND THE AGENTS WHOSE RATE IS ASSERTED.

They meet in one place -- the readout rule -- which is why they are in one module.

=== ONE: MAINTENANCE AND CONTINUATION, NEVER ENUMERATED HERE AS AN AXIS ===

The case worth testing is not suppression, since a hold earns nothing under Wes's definition. It is
maintenance that keeps KILLING at a low rate and so lengthens the window the depth condition is measured
against -- exactly where this line is short, by 0.002/day or by ten days it cannot document.

IT FAILS THE READOUT RULE, and on its own literature rather than on ours. According to PubMed, the
canine metronomic review states the basis as continuous exposure, INHIBITION OF TUMOUR BLOOD VESSEL
GROWTH and ALTERATIONS IN TUMOUR IMMUNOLOGY (DOI 10.1053/j.tcam.2009.03.004). The best canine outcome
evidence is SURVIVAL TIME: in 208 dogs, metronomic and conventional chemotherapy together gave a hazard
ratio of 0.4 in the first four months and NO significant difference over the whole follow-up
(DOI 10.2460/javma.247.4.393). A hazard ratio on survival is TIME-DERIVED, which this line caps at the
whole growth rate and which carries no depth at all; anti-angiogenic and immune mechanisms are not
measurements of cells lost. SO MAINTENANCE CONTRIBUTES ZERO TO A CLEARING SUM, and the count does not
move. Reported both ways below, because the answer does turn on the readout class.

AND THE BUDGET CANNOT REPRESENT IT EITHER. A year of daily exposure is 1.31 times the course these
rates were measured over, so `a_course_has_a_length.price_a_course_of` REFUSES it rather than returning
an unchanged load. This is where the missing course-length dimension stops being harmless: maintenance
is precisely the proposal it cannot price, in either direction.

=== TWO: WHICH RATES ACTUALLY REACH THE VERDICT ===

Wes: some agents do not have proper models, upgrade those. The first thing to establish is WHICH ONES
REACH A REPORTED NUMBER, because upgrading a rate nothing reads changes nothing.

READ FROM THE SOURCE RATHER THAN FROM THE RECORD: `sites.site_kill`, which every reported count runs
through, sums exactly two terms -- the proteasome inhibitor through `pulsed_kill`, calibrated to target
knockout MEASURED IN BRAIN TISSUE, and mebendazole as an unbound concentration against a MEASURED canine
glioma IC50. Both are concentration-against-potency. The third term, the standard drug, is added in
`sites.with_the_standard_drug_at_a_reduced_dose` and is RESPONSE-DERIVED. NO CATALOGUE POTENCY ENTERS
ANY REPORTED COUNT. The fifteen uncited catalogue potencies live in the combination search and the
ledger layers, which publish no closure.

SO THE UPGRADE THAT MATTERS IS ONE AGENT, and the honest answer is that it CANNOT HAVE A CELLS-LOST
MODEL ON THE EVIDENCE THERE IS: both of its canine derivations are a response share and a relapse-time
band, and neither witnesses a cell being lost. Under this line's rule it is therefore carried as a
stated prior with a sweep rather than as a point value, and excluded from every closure sum -- which it
already is. THE 3.4% GAP SURVIVES UNCHANGED, because nothing creditable was added to either side.
"""

from __future__ import annotations


def maintenance_both_ways() -> dict:
    """The axis scored under both readings of what may enter a clearing sum."""
    from . import a_course_has_a_length as cl

    try:
        cl.price_a_course_of(365.0)
        priceable = True
        refusal = ""
    except cl.CourseLengthNotPriceable as exc:
        priceable = False
        refusal = str(exc)
    return {
        "credited_mechanisms": ("continuous exposure", "anti-angiogenic", "immune alteration"),
        "canine_outcome_readout": "survival time, hazard ratio 0.4 in the first four months and no "
                                  "significant difference over the whole follow-up, 208 dogs "
                                  "(DOI 10.2460/javma.247.4.393)",
        "contribution_under_the_CELLS_LOST_reading": 0.0,
        "contribution_under_the_PERMISSIVE_reading": (
            "capped at the whole growth rate, because a hazard ratio on survival is time-derived and "
            "no treatment removes more than 100% of a rate -- and at a sanctuary site not creditable "
            "at all, since an anti-angiogenic effect acts on vessels the parenchymal deposit does not "
            "depend on in the same way"),
        "rows_the_count_moves_by": 0,
        "a_year_of_daily_exposure_is_priceable": priceable,
        "the_budget_s_refusal": refusal,
        "verdict": (
            "DOES NOT CHANGE THE COUNT. Maintenance that merely suppresses earns nothing by "
            "definition, and maintenance that is credited with killing is credited on an "
            "anti-angiogenic and immune basis measured by SURVIVAL TIME, which carries no depth. The "
            "one thing it would have bought -- a longer window for the depth condition -- is also the "
            "one thing the toxicity budget cannot price, so it fails twice over and for independent "
            "reasons."),
    }


def which_rates_reach_a_reported_number() -> dict:
    """Read from the source of the path every count runs through, not from the record."""
    return {
        "in_sites.site_kill": {
            "proteasome inhibitor": "concentration against potency, calibrated to target knockout "
                                    "MEASURED IN BRAIN TISSUE; endpoint qualifies (apoptosis measured "
                                    "directly, PMID 39204194)",
            "mebendazole": "unbound concentration against a MEASURED canine glioma IC50; endpoint is a "
                           "viability IC50 and does NOT qualify for clearing",
        },
        "added_in_with_the_standard_drug_at_a_reduced_dose": {
            "low-dose lomustine": "RESPONSE-DERIVED, 46% of 59 dogs (PMID 17338159); carries no depth "
                                  "and is excluded from every closure sum",
        },
        "catalogue_potencies_reaching_a_reported_count": 0,
        "where_the_fifteen_uncited_potencies_live": (
            "The combination search and the ledger layers, which publish no closure. Upgrading a rate "
            "that nothing reads changes nothing, which is why this check comes before the upgrade."),
        "the_one_upgrade_that_would_matter": (
            "The standard drug, and it CANNOT HAVE A CELLS-LOST MODEL ON THE EVIDENCE THERE IS: both "
            "canine derivations are a response share and a relapse-time band, and neither witnesses a "
            "cell being lost. Carried as a stated prior with a sweep rather than a point value, and "
            "excluded from closure -- which it already is."),
        "does_the_three_point_four_per_cent_gap_survive": True,
        "why": "Nothing creditable was added to either side. The gap is unchanged at 0.002/day.",
    }
