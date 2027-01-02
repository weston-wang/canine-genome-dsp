"""M.180. THREE CHECKS FROM THE SPLEEN LINE. The third produces the sharpest statement this row has.

Their items, in their order: (1) a measured partition ratio that equals the compartment's blood volume may
be blood rather than tissue -- test by dividing, and correct BOTH arms; (2) re-check WHICH unknown dominates
after a night of corrections rather than assuming it is the same one; (3) look for a snapshot-and-restore
around the place results are recorded, because anything written in between is silently dropped.
"""

from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR

#: (1) THE BLOOD-VOLUME TEST, RUN BY DIVISION. Clean here, and the arithmetic says why it must be.
THE_RESIDUAL_BLOOD_TEST = {
    "their_case": "a brain:plasma ratio of 0.0310 -- essentially the cerebral blood volume of an unperfused "
                  "mouse brain, with the authors' own Discussion saying as much.",
    "my_numerator": 21.99,      # primate brain Kp, PMID 33519466 Table 3, read in full at M.155
    "my_denominator": 100.0,    # canine tumour:plasma, PMID 24991836, ABSTRACT_ONLY
    "blood_volume_signature": 0.031,
    "distance": "709x away from the signature.",
    "why_it_cannot_bite_here, AND IT IS ARITHMETIC RATHER THAN A METHODS CLAIM": (
        "A residual-blood artefact can only pull a measured tissue concentration TOWARD plasma -- toward a "
        "ratio of 1, or toward the blood-volume fraction when the tissue holds less than blood. It cannot "
        "MANUFACTURE a 22-fold or 100-fold ACCUMULATION. Both arms of this quotient are accumulations, so "
        "both are immune, and the direction is favourable: for a lysosomotropic drug residual blood DILUTES "
        "the measured tissue value, making 21.99 a FLOOR with respect to this defect rather than a ceiling. "
        "NO CORRECTION IS TAKEN from that, because a favourable direction on a defect that does not occur is "
        "not a gain."),
}

#: (3) THE SNAPSHOT-AND-RESTORE. One exists; it is the SAFE variant, and the reason is worth recording.
THE_SNAPSHOT_CHECK = {
    "found_at": "lymphoma_standard_audit.growth_sensitivity, which snapshots G.GROWTH_PER_DAY, two function "
                "__defaults__/__kwdefaults__ objects and H.BULK_GROWTH_PER_DAY, then restores in a finally.",
    "why_their_defect_cannot_occur_here": (
        "TWO independent reasons, and both had to be checked rather than one. First, the restore is "
        "`__kwdefaults__.update(saved)`, NOT a wholesale dict replacement -- so a key written in between is "
        "not dropped; the failure mode on this shape is a LEAK, not a drop, and the opposite of theirs. "
        "Second and decisive: THE RESULTS ARE NOT RECORDED INSIDE THE SNAPSHOT'S SCOPE AT ALL. `rows` is a "
        "local list returned directly, so there is no dict for a restore to overwrite. A snapshot around a "
        "computation is safe; a snapshot around a RESULT STORE is the defect."),
    "the_adjacent_thing_that_looked_like_a_defect_and_is_load_bearing": (
        "The same block divides by `base = GROWTH_PER_DAY` imported from the catalogue, while it SAVES "
        "`G.GROWTH_PER_DAY` from the grounded module -- which reads like the separate-literals-in-separate-"
        "modules defect the project instruction names for divisors. It is not: `from .core.lymphoma_catalogue "
        "import GROWTH_PER_DAY` means there is ONE definition, and the import-time binding is precisely what "
        "keeps `base` a stable baseline while the sweep MUTATES G.GROWTH_PER_DAY. A shared mutable reference "
        "would have made the scaling wrong. The duplication-looking thing is doing necessary work."),
}

#: (2) WHICH UNKNOWN DECIDES. Read from lymphoma_concentration_effect_shape.VERDICT_BY_SHAPE.
WHICH_UNKNOWN_DECIDES = {
    "by_swing_NEITHER_DOMINATES": (
        "shape 0.11723 -> 0.13626, a range of 0.01903 and a ratio of 1.162x; access 0.10219 -> 0.11932, a "
        "range of 0.01713 and a ratio of 1.168x. ESSENTIALLY EQUAL, and BOTH STRADDLE the 0.119 floor. So "
        "spleen's finding reproduces here: no single unknown dominates, and narrowing either one alone would "
        "not have been obviously the right axis."),
    "BUT_THE_ASYMMETRY_DECIDES_AND_A_VARIANCE_RANKING_WOULD_HAVE_MISSED_IT": (
        "Best access with the WORST shape (n=2 at x=0.22) gives 0.13551 -- STILL OPEN. Worst access with the "
        "BEST shape (n=1 at x=0.11) gives 0.11723 -- CLOSES. So THE SHAPE'S FAVOURABLE END IS SUFFICIENT ON "
        "ITS OWN AND THE ACCESS'S IS NOT. That is strictly stronger than a dominance ranking, because it "
        "holds for every value of the other unknown inside its range rather than at a central point."),
    "the_consequence_for_what_to_search": (
        "THE LAGNEAUX DOSE-RESPONSE CURVE IS NOT MERELY THE DOMINANT OUTSTANDING ITEM, IT IS THE ONLY ONE "
        "THAT CAN CLOSE THIS ROW. Reading the ABSTRACT_ONLY denominator cannot: even granting its most "
        "favourable value, an unfavourable shape leaves the row open. This CORRECTS M.160's basis while "
        "keeping its conclusion -- the shape decides not because its swing is larger (it is marginally "
        "smaller) but because it is the only unknown whose favourable end suffices alone."),
}


def the_shape_is_sufficient_alone_and_the_access_is_not() -> bool:
    """Guard asserting the ASYMMETRY rather than either swing, recomputed from the stored readings."""
    from . import lymphoma_concentration_effect_shape as S
    req = {k: v[1] for k, v in S.VERDICT_BY_SHAPE.items()}
    f = TRANSFER_PRIOR_FLOOR
    if not req["n=1 at x=0.11"] < f:          # best shape, WORST access -> must close
        return False
    if not req["n=2 at x=0.22"] > f:          # best access, WORST shape -> must stay open
        return False
    shape = (req["n=1 at x=0.11"], req["n=2 at x=0.11"])
    access = (req["linear 0.11 (stored reading)"], req["linear 0.22 (M.155 quotient)"])
    if not (min(shape) < f < max(shape) and min(access) < f < max(access)):
        return False                           # both must still straddle, or the asymmetry is not the point
    return abs((max(shape) / min(shape)) - (max(access) / min(access))) < 0.05


def the_quotient_is_not_a_residual_blood_artefact() -> bool:
    """Guard: both arms must remain ACCUMULATIONS, which is what makes the artefact impossible."""
    r = THE_RESIDUAL_BLOOD_TEST
    return (r["my_numerator"] > 1.0 and r["my_denominator"] > 1.0
            and r["my_numerator"] / r["blood_volume_signature"] > 100)


#: M.180, continued. THE EXPONENT CANNOT BE RETRIEVED, AND THE ROUTES ARE RECORDED SO THEY ARE NOT RE-TRIED.
#: M.180 established the exponent is the ONLY unknown whose favourable end suffices alone, so it is now the
#: whole row. Six distinct retrieval routes have failed across two sessions.
THE_EXPONENT_RETRIEVAL_ROUTES = {
    "1. the source's own dose-response figure": "Lagneaux 2001, PMID 11167827. Not in PMC (the pubmed_pmc "
        "linkset is EMPTY) and the publisher DOI redirects to Wiley and returns a client error. M.162.",
    "2. a published Hill slope for the compound": "searched at M.164, none found in any cell type.",
    "3. a digitisable concentration-response for the compound in this lineage": "M.170. Per PubMed the whole "
        "intersection is four papers, one being the target; the other three are the wrong compound and "
        "lineage, an adjunct study with no curve, and a nanoparticle co-formulation.",
    "4. 'hydroxychloroquine Hill coefficient concentration response curve'": "M.180, ZERO results.",
    "5. 'chloroquine Hill slope cytotoxicity'": "M.180, ZERO results. So the absence is not specific to the "
        "hydroxy- form; it is the whole compound class.",
    "6. a PUBLISHED DISTRIBUTION of Hill slopes, to serve as a PRIOR rather than a point": "M.180. This was "
        "the best remaining idea, because Wes's standing rule says to upgrade the model and sweep rather "
        "than name a measurement, and a prior needs a population not a compound. PubMed returns ONE paper "
        "on that query (PMID 23234571, doi 10.1186/1756-0381-5-21) and it is a GWAS METHODS paper that uses "
        "the Hill equation to SIMULATE genotype differences; it reports no slope distribution. FAILED.",
    "what_this_changes_and_what_it_does_not": (
        "It does NOT change the verdict: the row was open at M.147 and is open now, and the crossover "
        "exponents (1.1029 / 1.5519 / 1.9134 at access 0.11 / 0.22 / 0.30) REPRODUCE M.158's stored floors "
        "exactly rather than being a new finding -- positive-controlled against the stored EFFECTIVE_ACCESS "
        "table at four points before being believed. "
        "WHAT IT DOES ESTABLISH is that the exponent is not merely unsourced but UNSOURCEABLE BY LITERATURE "
        "SEARCH, across six routes. Under the project instruction an evidence-bounded quantity takes a prior "
        "with its mass where the evidence does not exclude, NEVER a reading at the bound -- and the bracket "
        "is currently read at its unfavourable bound. The honest form of that prior is still open, because "
        "ANY CHOSEN PRIOR ON THIS EXPONENT DECIDES THE VERDICT, and choosing one to close the row is the "
        "tuning the standing rules forbid. So the decidable statement stands in its place: the row closes "
        "if and only if the exponent is below 1.1029 at the stored access."),
}
