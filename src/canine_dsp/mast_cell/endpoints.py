"""Which ENDPOINT each potency figure measures, and what that caps it at.

THE ARGUMENT, and it is mechanical rather than a matter of degree. A cytostatic assay measures the concentration at
which a population stops GROWING. Its maximum possible effect is total arrest, so the deepest effect such a number
can ever license is to remove all of the growth rate and no more. On this line `arrest.py` has already settled what
that is worth: an arrest MULTIPLIES the growth rate and can never drive it below zero, so it cannot change the
clearance arithmetic the ten-year goal is read off. A kill subtracts from the burden; an arrest does not. Therefore
a reach test run against a cytostatic concentration establishes that the drug can reach a concentration AT WHICH
THE TUMOUR STOPS GROWING, which is a different and much weaker claim than the one it looks like.

WHY THIS HAD TO BE CHECKED RATHER THAN ASSUMED. Both classes searched on 2026-12-31 reported their reach against an
IC50, and in both cases the paper's own methods say what the IC50 measures:

    Keller 2018, Table 4, its own footnote   "Assessed by 3H-thymidine uptake", and the table is titled
                                             "Effects ... on PROLIFERATION". DNA synthesis. CYTOSTATIC.
    Kisseberth 2008                          "concentrations required to achieve 50% inhibition of cell
                                             VIABILITY". A metabolic readout. CYTOSTATIC-LEANING; it registers
                                             death only once cells have already lost membrane or metabolic
                                             integrity, which is later than a clonogenic assay would.

So MC.18's "fedratinib reaches 1.4x its canine IC50" and MC.19's "AR-42 reaches 1.48x on plasma alone" were both
reach-to-arrest, not reach-to-kill, and are restated here as such. Neither claim is withdrawn; both are re-scoped.

THE CYTOTOXIC EVIDENCE THAT DOES EXIST, and it is qualitative. Keller 2018 ran apoptosis as a SEPARATE experiment
(Annexin V with propidium iodide) and reports only the interval tested: 0.1 to 7.5 micromolar for the JAK2 drugs,
5 to 75 for the STAT5 drugs, with the paper noting that the STAT5 blockers needed the higher concentrations and
worked only at very high ones. Lin 2010 and Kisseberth 2008 both demonstrate apoptosis in canine mast cell cells by
caspase cleavage, nucleosome release and a subG1 population, and NEITHER GIVES A CONCENTRATION FOR IT. So across
both classes there is no LC50 and no clonogenic survival curve in this disease, in any species.

WHAT THAT MEANS FOR THE TWO LEADS, stated at the strength the evidence carries:

    fedratinib   peak plasma 2.8 micromolar sits INSIDE the 0.1-to-7.5 interval over which apoptosis was induced,
                 so the cytotoxic claim is "reaches into the range where killing was observed" and not a margin.
    AR-42        apoptosis measured in canine mast cell cells with caspase 3/7 activation, at no stated
                 concentration, so there is no cytotoxic figure to compare a plasma level against at all.

AND THE SAME TEST APPLIED TO THE AGENTS ALREADY IN THE CATALOGUE gives the second independent reason to read the
canine kinase inhibitors as arresting agents. Keller 2018's own Table 1 lists the drug action of masitinib and
imatinib as "proliferation inhibition" with no apoptosis term, and toceranib as proliferation inhibition with
apoptosis; their canine trials report large stable-disease shares, which `arrest.py` reads as a growth ceiling
rather than a kill. Two independent lines of evidence, the laboratory endpoint and the clinical endpoint, point the
same way.

WHAT TO SEARCH FOR IS NOT ANOTHER DRUG. It is a CYTOTOXIC ENDPOINT in cells of this disease: a clonogenic survival
curve, an LC50, or an apoptosis concentration-response. That is the measurement standing between these two classes
and a catalogued kill rate, and it is a laboratory experiment rather than a trial, which makes it the cheapest
thing on this line's list of what is missing.
"""

from __future__ import annotations

from .evidence import value

#: Every potency figure in this line's two newest classes, with the assay behind it and what that assay can bound.
#: `cytostatic` means the maximum achievable effect is total arrest; `cytotoxic` means cells were counted dead.
WHAT_EACH_ASSAY_MEASURES = {
    "keller2018": {
        "potency_assay": "tritiated thymidine uptake over 48 hours",
        "what_it_reads": "DNA synthesis, i.e. proliferation",
        "endpoint": "cytostatic",
        "ceiling": "Total arrest. Cannot license a kill rate.",
        "the_paper_s_own_words": "Table 4 footnote: 'Assessed by 3H-thymidine uptake'; the table is titled "
                                 "'Effects of JAK2- and STAT5 inhibitors on proliferation'.",
        "separate_cytotoxic_experiment": "Annexin V with propidium iodide or DAPI, at 24 and 48 hours, over a "
                                         "stated concentration INTERVAL with no concentration-response.",
    },
    "kisseberth2008": {
        "potency_assay": "cell viability",
        "what_it_reads": "metabolic integrity of the population",
        "endpoint": "cytostatic-leaning",
        "ceiling": "Registers death only after cells have lost metabolic or membrane integrity, which is later "
                   "than a clonogenic assay, so it understates survivors rather than overstating them -- but its "
                   "maximum effect is still the loss of the whole population's growth, not a log kill.",
        "the_paper_s_own_words": "'Concentrations ... required to achieve 50% inhibition of cell viability'.",
        "separate_cytotoxic_experiment": "Caspase 3 cleavage, cytoplasmic nucleosome release and a subG1 "
                                         "population, demonstrated WITHOUT a concentration.",
    },
    "lin2010": {
        "potency_assay": "none reported for canine mast cells in the abstract",
        "what_it_reads": "n/a",
        "endpoint": "cytotoxic, qualitative",
        "ceiling": "Apoptosis and caspase 3/7 activation shown in canine mast cell lines, normal canine mast "
                   "cells and primary canine malignant mast cells, at NO STATED CONCENTRATION.",
        "the_paper_s_own_words": "'induced growth inhibition, cell-cycle arrest, apoptosis, and activation of "
                                 "caspases-3/7'.",
        "separate_cytotoxic_experiment": "That is the cytotoxic experiment; what is missing is its concentration.",
    },
}

#: The reach claims made on 2026-12-31 and which endpoint each actually rests on. A claim in this table is not
#: withdrawn; it is re-scoped, and the scope is the difference between stopping growth and clearing a compartment.
REACH_CLAIMS_AND_THEIR_ENDPOINT = {
    "fedratinib reaches its canine working concentration": {
        "computed_against": "keller2018 proliferation IC50, 0.1 to 2 micromolar",
        "endpoint": "cytostatic",
        "so_the_claim_is": "reach to a concentration at which the tumour stops growing",
        "not": "reach to a concentration at which the tumour is cleared",
        "cytotoxic_position": "Peak plasma 2.8 micromolar sits INSIDE the 0.1-to-7.5 interval over which apoptosis "
                              "was induced, so killing was observed somewhere in a range this drug reaches. That "
                              "is not a margin and cannot be made into one without a concentration-response.",
    },
    "AR-42 reaches its canine working concentration on plasma alone": {
        "computed_against": "kisseberth2008 viability IC50, at or below 1 micromolar",
        "endpoint": "cytostatic-leaning",
        "so_the_claim_is": "reach to a concentration at which the tumour stops growing",
        "not": "reach to a concentration at which the tumour is cleared",
        "cytotoxic_position": "Apoptosis with caspase 3/7 is measured in canine mast cell cells including primary "
                              "ones, at no stated concentration, so there is NO cytotoxic figure to compare a "
                              "plasma level against. The mechanism is shown; its potency is not.",
    },
}


def the_cytostatic_ceiling() -> dict:
    """Why a cytostatic number cannot license a closure on this line, read off the line's own arrest machinery."""
    from . import arrest, kinetics
    bar = kinetics.growth_bar_for_the_model()
    v = arrest.the_verdict_on_arrest()
    return {
        "growth_bar_per_day": bar,
        "the_most_a_cytostatic_number_can_license": "removal of all of the growth rate, %0.5f per day, and no more"
                                                   % bar,
        "why_that_cannot_clear": ("An arrest multiplies the growth rate and can never drive it below zero, so the "
                                  "burden never falls. This line's goal is read off CLEARANCE -- the chance no "
                                  "founder survives -- so a quantity that cannot reduce a burden cannot reach it."),
        "what_arrest_py_already_found": v["is_arrest_credited_today"],
        "so_the_consequence_is": ("A reach test against a cytostatic concentration is evidence about whether the "
                                 "drug can STOP GROWTH, and that is reported as such rather than as reach to a "
                                 "kill. It does not make the agent useless: an arrest changes the ESCAPE TABLE "
                                 "and buys time. It makes it unable to carry a closure."),
    }


def which_claims_rest_on_a_cytostatic_number() -> dict:
    """The audit: every reach claim, its endpoint, and whether a cytotoxic figure exists to replace it."""
    rows = {}
    for claim, r in REACH_CLAIMS_AND_THEIR_ENDPOINT.items():
        rows[claim] = {
            "endpoint": r["endpoint"],
            "rests_on_a_cytostatic_number": r["endpoint"].startswith("cytostatic"),
            "a_cytotoxic_figure_exists": False,
            "what_the_cytotoxic_evidence_is": r["cytotoxic_position"],
        }
    return {
        "claims": rows,
        "how_many_rest_on_a_cytostatic_number": sum(1 for r in rows.values() if r["rests_on_a_cytostatic_number"]),
        "how_many_have_a_cytotoxic_figure": sum(1 for r in rows.values() if r["a_cytotoxic_figure_exists"]),
        "the_cytotoxic_interval_the_jak_drugs_reach_into": (
            value("apoptosis_range_low_for_the_jak_inhibitors_micromolar"),
            value("apoptosis_range_high_for_the_jak_inhibitors_micromolar")),
        "the_cytotoxic_interval_the_stat_drugs_would_need": (
            value("apoptosis_range_low_for_the_stat_inhibitors_micromolar"),
            value("apoptosis_range_high_for_the_stat_inhibitors_micromolar")),
    }


def what_would_settle_it() -> dict:
    """Not another drug. The measurement, and why it is the cheapest thing missing on this line."""
    return {
        "the_measurement": "A cytotoxic concentration-response in cells of this disease: clonogenic survival, an "
                           "LC50, or an apoptosis dose-response rather than an interval.",
        "why_it_is_not_a_trial": "It is a laboratory experiment in canine mast cell tumour cells, two lines of "
                                 "which are established and published (C2 and NI-1) and primary cells from which "
                                 "have been isolated from surgical specimens in at least two laboratories.",
        "what_it_would_license": "A catalogued kill rate for whichever of the two classes carries one, which is "
                                 "what both currently lack and why both are swept rather than scored.",
        "what_it_would_not_license": "A closure on its own. A concentration that kills cells in a flask still has "
                                     "to be reached in a dog, and no canine pharmacokinetic study exists for "
                                     "either lead compound.",
        "the_honest_order": ["a cytotoxic concentration-response in canine mast cell cells",
                             "a canine pharmacokinetic study of the lead compound",
                             "a response or freedom-from-disease figure in dogs"],
    }


#: Words that mean a tumour HELD ITS SIZE rather than got smaller. A depth built on any of these is a statement
#: about growth being stopped, and reading it as cells removed is the defect this module exists to catch.
ARREST_WORDS = ("stable disease", "clinical benefit", "non-progression", "disease control",
                "time to progression", "progression-free")


def the_clinical_endpoint_behind_every_depth() -> dict:
    """The OTHER half of the endpoint question, and the half that decides this line's verdict.

    `endpoints` above is about LABORATORY assays, which is where the two newest classes live. The catalogue's own
    agents do not rest on laboratory figures at all: their depth comes from canine trials. So the same question has
    to be asked of the clinical endpoint, and it is a different question with a different answer.

    THE DANGEROUS SHAPE IS A RESPONSE RATE THAT COUNTS STABLE DISEASE IN ITS NUMERATOR. "Clinical benefit" and
    "disease control" are complete plus partial response PLUS stable disease, so a depth built on one of those
    bundles cells-removed with growth-stopped and reads the whole thing as a kill. A median time to progression is
    the same error in another form: it measures how long the tumour did not grow.

    THE ANSWER ON THIS LINE IS CLEAN, and it was checked rather than assumed. Every depth-bearing fact says in its
    own `kind` that it counts dogs whose measurable tumour SHRANK -- an objective response -- and masitinib, the
    agent that decides the one compartment a kinase inhibitor can close, is 32 of 39 shrinking with 15 of 39
    disappearing completely. A tumour that gets smaller has fewer cells in it, and an arrest holds size constant
    rather than reducing it, so shrinkage cannot be produced by arrest alone. That is why a strict reading -- only
    agents measured by shrinkage in dogs subtract -- changes nothing here, where on another line it took clearing
    to zero at every site.

    What shrinkage does NOT license is reading a response as a cleared compartment, and this line already discounts
    for exactly that: the outcome calibration puts a complete response at 0.358 logs rather than at two, because a
    response is not a cleared site. So the clinical endpoint is the right kind AND is already discounted.
    """
    from . import arrest
    from .agents import AGENTS
    from .evidence import FACTS
    split = arrest.split_the_catalogue_by_how_its_depth_was_measured()
    offenders, checked = [], []
    for key, a in AGENTS.items():
        for name in (a.complete_response_fact, a.partial_or_overall_fact, a.stable_fact):
            if not isinstance(name, str) or name not in FACTS:
                continue
            f = FACTS[name]
            blob = ("%s %s" % (getattr(f, "kind", "") or "", f.note or "")).lower()
            hit = [w for w in ARREST_WORDS if w in blob]
            checked.append(name)
            if hit:
                # NOT truncated: this project's own recorded lesson is that a fixed-width cut of a structured
                # record is biased rather than merely lossy, because the qualifications sit at the end.
                offenders.append({"agent": key, "fact": name, "words": hit,
                                  "kind": getattr(f, "kind", "") or ""})
    return {
        "how_many_of_each_clinical_endpoint": split["how_many_of_each_kind"],
        "depths_resting_on_an_arrest_endpoint": split["capped_at_an_arrest"],
        "facts_checked": len(checked),
        "facts_naming_an_arrest_endpoint_inside_a_depth": offenders,
        "the_strict_reading_changes_nothing_here": not split["capped_at_an_arrest"] and not offenders,
        "why": ("Every depth-bearing fact counts dogs whose measurable tumour SHRANK. A tumour that gets smaller "
                "has fewer cells; an arrest holds size constant rather than reducing it. So no depth on this line "
                "is an arrest wearing a kill's clothes, and the strict reading leaves every verdict where it is."),
        "what_shrinkage_still_does_not_license": ("Reading a response as a cleared compartment. The outcome "
                                                  "calibration already discounts for that, putting a complete "
                                                  "response at 0.358 logs rather than at two."),
    }
