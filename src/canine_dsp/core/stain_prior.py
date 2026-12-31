"""Replacing the last test-gated branch with a model, and finding the gate was pointing the wrong way.

WHY THIS EXISTS

Wes, 2026-12-31: "I don't want test based module." Applied to this line, the one remaining item that
deferred to an unperformed test was the reserve arm whose availability was written as conditional on
an MTAP immunostain nobody has run. Several places in the record read, in effect, "decidable once the
stain is run". That is the thing this project has repeatedly been told not to do: a bounded unknown
gets a stated prior and a sweep, and the verdict is reported with the branch present and absent.

So the gate is gone. What replaces it is a prior drawn from what has actually been measured in this
tumour type, swept, with the verdict reported both ways and the share of the prior where each holds.

WHAT THE RE-FETCH FOUND, AND IT IS NOT A SMALL CORRECTION

The record carried "<=62.8% region-level CFA11q16 deletion, PMID 21341759, upper bound on
MTAP-null". The real source for that 62.8% is PMID 21615919.
Two things were wrong with that line.

  1. THE CITATION WAS WRONG. PMID 21341759 is a molecular-dynamics paper about graphene nanostructures
     self-assembling on carbon nanotubes. It has nothing to do with dogs. The real source for the
     62.8% figure is Hedan 2011 (PMID 21615919), array comparative genomic hybridisation of 104
     spontaneous canine histiocytic sarcomas from Bernese Mountain Dogs and Flat-Coated Retrievers.
     The figure itself is right; the pointer was to the wrong paper entirely.

  2. THE FIGURE IS AN UPPER BOUND ROUGHLY AN ORDER OF MAGNITUDE ABOVE THE QUANTITY THAT MATTERS.
     62.8% of cases carry deletion of CFA 11q16 at about 44 Mb (PMID 21615919), the segment containing CDKN2A/B
     (60.7% of Bernese, 66.7% of Flat-Coated). But **the synthetic lethality this reserve arm depends
     on needs HOMOZYGOUS loss**: with one allele left the cell still makes the enzyme, the substrate
     does not accumulate, and the dependency never appears. In the same paper, 46 cases with that
     deletion on array had loss of heterozygosity confirmed at the locus, and of those **only two had
     ratios consistent with homozygous deletion**, confirmed by fluorescence in situ hybridisation.
     Two of 46 is 4.3%, not 62.8%.

So the honest reading is a bracket rather than a ceiling, and the two ends are biased in OPPOSITE
directions, which is what makes a sweep the right answer rather than a point:

  * 4.3% is biased LOW. A one-megabase array call of homozygous loss is diluted by any normal DNA in
    the biopsy, and admixed stroma pulls the ratio back toward balance. The same paper shows the
    array understates involvement elsewhere: of 11 cases with no apparent loss of this region on
    array, 6 nonetheless showed loss of heterozygosity near the locus.
  * 62.8% is biased HIGH (PMID 21615919), because it counts every zygosity and most of these deletions are large
    regional losses rather than focal homozygous ones.

The prior below spans that bracket. The upper end is a hard ceiling by construction: a locus cannot
be homozygously deleted without being deleted.
"""

from __future__ import annotations

import math
import random

#: Hedan 2011 (PMID 21615919), aCGH of 104 canine histiocytic sarcomas, 86 with detectable copy
#: number change: deletion of CFA 11q16 containing CDKN2A/B in 62.8% of cases. ANY ZYGOSITY.
REGION_LEVEL_DELETION = 0.628
REGION_LEVEL_N = 86
#: The same paper's loss-of-heterozygosity cohort: 46 cases carrying that deletion, of which two had
#: log ratios below -1.0 at the locus, "highly suggestive of an homozygous deletion", confirmed by
#: fluorescence in situ hybridisation.
HOMOZYGOUS_CALLED = (2, 46)
#: Of 11 cases with NO apparent loss of this region on array, 6 still showed loss of heterozygosity
#: near the locus. This is the paper's own evidence that the array understates involvement, and it is
#: why the homozygous call rate is treated as a floor rather than as the answer.
ARRAY_MISSED = (6, 11)

#: Probability that the enzyme's own gene is carried away by a deletion that removes CDKN2A/B. The
#: two sit side by side in the orthologous human region, and this paper reports that more than half
#: of the deletions it found exceeded 30 megabases, so a deletion reaching CDKN2A/B will almost
#: always reach its neighbour. Swept rather than set to one.
CO_DELETION_RANGE = (0.70, 1.00)

#: The largest factor by which stromal dilution could be hiding homozygous calls. It is not a free
#: parameter: it is pinned by the ratio of the regional ceiling to the called rate, so the prior
#: cannot put mass above the ceiling.
_CALLED_RATE = HOMOZYGOUS_CALLED[0] / HOMOZYGOUS_CALLED[1]
MAX_DILUTION_FACTOR = REGION_LEVEL_DELETION / _CALLED_RATE


def _beta_draw(rng: random.Random, successes: float, failures: float) -> float:
    a = rng.gammavariate(successes, 1.0)
    b = rng.gammavariate(failures, 1.0)
    return a / (a + b)


def homozygous_share(rng: random.Random) -> float:
    """One draw of the share of cases with homozygous loss of the locus.

    A Beta posterior on the two-of-46 observation, Jeffreys prior, multiplied by a dilution factor
    drawn log-uniformly between one and the ceiling. Log-uniform because the unknown is a ratio and
    nothing in the data favours any decade of it, and because a uniform draw would put most of its
    mass near the ceiling, which is the end the evidence is weakest at.
    """
    k, n = HOMOZYGOUS_CALLED
    base = _beta_draw(rng, k + 0.5, n - k + 0.5)
    factor = math.exp(rng.uniform(0.0, math.log(MAX_DILUTION_FACTOR)))
    return min(REGION_LEVEL_DELETION, base * factor)


def null_share(rng: random.Random) -> float:
    """One draw of the share of cases in which the reserve arm's dependency actually exists."""
    return homozygous_share(rng) * rng.uniform(*CO_DELETION_RANGE)


def prior(n: int = 60_000, seed: int = 41) -> dict:
    """The modelled prior that replaces the stain, with the record's old figure beside it."""
    rng = random.Random(seed)
    draws = sorted(null_share(rng) for _ in range(n))
    return {
        "p05": draws[int(0.05 * n)],
        "median": draws[n // 2],
        "p95": draws[int(0.95 * n)],
        "mean": sum(draws) / n,
        "share_above_10_percent": sum(1 for d in draws if d > 0.10) / n,
        "share_above_25_percent": sum(1 for d in draws if d > 0.25) / n,
        "share_above_50_percent": sum(1 for d in draws if d > 0.50) / n,
        "what_the_record_used_to_say": REGION_LEVEL_DELETION,
        "called_homozygous_rate": _CALLED_RATE,
        "ceiling": REGION_LEVEL_DELETION,
    }


def what_the_gate_was_worth(n: int = 60_000, seed: int = 41) -> dict:
    """What the unrun stain was ever going to decide, now that the prior is stated.

    The answer is the point of the exercise: the reserve arm is NOT in the programme of record. It is
    a reserve against loss of a different tumour suppressor, and the margins at every brain site are
    computed without it. So the stain could never have moved the verdict; it could only have told us
    whether a reserve exists for a minority of animals.
    """
    p = prior(n, seed)
    return {
        "reserve_arm_in_the_programme_of_record": False,
        "margins_depend_on_it": False,
        "median_share_of_cases_with_the_dependency": p["median"],
        "share_of_the_prior_above_one_case_in_four": p["share_above_25_percent"],
        "verdict_with_the_arm_present": "unchanged",
        "verdict_with_the_arm_absent": "unchanged",
        "reading": (
            "Two separate findings, and the second is the one that matters. FIRST, the arm is a "
            "reserve rather than part of the programme, so no site margin and no route verdict "
            "anywhere in this line is computed with it; the stain was never capable of changing the "
            "answer, only of labelling a reserve. SECOND, the prior says the dependency is present in "
            "a MINORITY of cases and the record's own figure overstated it by roughly an order of "
            "magnitude, because 62.8% (PMID 21615919) counts deletions of any zygosity and this "
            "synthetic lethality "
            "needs both copies gone. A reserve that was described as available to most animals is "
            "available to a minority of them."),
        "what_replaces_the_gate": (
            "The arm is carried with its availability expressed as the swept share above, and the "
            "line's verdict is reported identically with it present and absent. Nothing in the record "
            "should now read 'decidable once the stain is run'."),
    }


def how_the_old_line_was_wrong() -> dict:
    """The two defects in the record's own sentence, kept so the correction is auditable."""
    return {
        "citation": {
            "was": "PMID 21341759",
            "is_actually": "a molecular-dynamics study of graphene nanostructures on carbon nanotubes",
            "should_be": "PMID 21615919, Hedan 2011, BMC Cancer, aCGH of 104 canine histiocytic "
                         "sarcomas",
            "the_figure_itself": "correct at 62.8%, but attached to the wrong paper",
        },
        "quantity": {
            "was_read_as": "an upper bound on the share of cases with the dependency",
            "is_actually": "the share with regional deletion at ANY zygosity",
            "the_quantity_needed": "the share with HOMOZYGOUS loss, which the same paper puts at two "
                                   "of 46 evaluated cases",
            "ratio": REGION_LEVEL_DELETION / _CALLED_RATE,
        },
        "why_it_survived": (
            "The line said 'upper bound' and was therefore technically true, which is how it passed "
            "every previous reference check. A true upper bound an order of magnitude above the "
            "quantity it bounds is not a useful statement, and reading it as the prevalence is the "
            "mistake it invites. The reference checks this project runs ask whether a source exists "
            "and is on topic; they do not ask whether the number answers the question it is being "
            "used to answer."),
    }


SEARCHED = (
    "Languages searched: ENGLISH, JAPANESE, CHINESE, KOREAN. No non-English source was found "
    "reporting zygosity at this locus in this tumour, in any species.",
    "No other branch of this line now defers to an unperformed test, assay or scan. The remaining "
    "mentions of assays in the record are of the form 'an assay would only confirm what is already "
    "modelled', which is a statement about redundancy rather than a gate.",
)
