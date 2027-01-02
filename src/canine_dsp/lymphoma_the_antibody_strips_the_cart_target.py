"""M.236. THE FIRST CONCRETE ANTAGONISTIC PAIR ON THIS LINE, FOUND IN THIS LINE'S OWN NOTES, AND IT IS INERT
ON THE ROW THAT MATTERS -- for the same structural reason that M.228's inducer could not help it.

The histiocyte line's method (2027-01-02): "read your notes in pairs -- both halves were already written down."
Run on the two IMMUNE_EFFECTOR agents that M.234 showed carry 100% of the kill reaching this row's binding
lineage. Both halves were indeed already written down, in this branch, months apart.

ROW STATE: B CNS open at M.147, open now. NO VERDICT MOVES. Nothing scored.
"""

# ---------------------------------------------------------------------------------------------------------
# 1. THE PAIR, AND BOTH HALVES WERE ALREADY IN THE RECORD
# ---------------------------------------------------------------------------------------------------------
THE_PAIR_WAS_ALREADY_WRITTEN_DOWN = {
    "agent_a": "tandem CD19/CD20 CAR-T (canine binder) [buildable] -- antigen_targets ('CD19','CD20'), "
               "vulnerable_to EMPTY.",
    "agent_b": "anti-CD20 monoclonal antibody, intraventricular/intrathecal [buildable route] -- "
               "antigen_targets ('CD20',), and its OWN note reads 'Complement is limited in CSF (rat); CD20 loss "
               "defeats it.'",
    "half_one_in_the_catalogue": (
        "`core/lymphoma_universe.py`: `vulnerable_to=frozenset({'antigen_density'}) if len(ants) == 1 else "
        "frozenset()`. **THE TANDEM CONSTRUCT'S IMMUNITY TO ANTIGEN DENSITY IS GRANTED PURELY BY HAVING TWO "
        "ANTIGENS.** Nothing checks whether anything else in the programme attacks one of them."),
    "half_two_in_M228": (
        "M.228 recorded, while building the density inducer: 'rituximab itself REDUCES CD20, so the escape is "
        "partly therapy-induced' (PMID 31907371). It was written as a fact about the ESCAPE and never read as a "
        "fact about an agent PAIR. The two halves sit in the same branch and were never put together."),
    "so_the_antagonism_is": (
        "The antibody's killing step removes the antigen its partner depends on. One of the CAR-T's two targets "
        "is the antibody's only target, so the antibody converts a dual-target construct into a single-target "
        "one and should therefore hand it the density vulnerability the catalogue withheld."),
}

# ---------------------------------------------------------------------------------------------------------
# 2. VERIFIED AGAINST A PRIMARY SOURCE RATHER THAN AGAINST MY OWN NOTE
# ---------------------------------------------------------------------------------------------------------
THE_MECHANISM_IS_MEASURED_IN_PATIENTS = {
    "source": "Baskar, Taylor, Rader, Wiestner et al., Blood 2025;145(12):1309-20, PMID 39774793, PMC12782986, "
              "doi 10.1182/blood.2024024846. NIH/NHLBI, Florida Scripps, University of Virginia.",
    "the_finding": (
        "'Fcgamma receptor-dependent effector mechanisms kill tumor cells but CAN PROMOTE ANTIGEN LOSS THROUGH "
        "TROGOCYTOSIS, contributing to treatment failures ... WITHIN 24 HOURS AFTER OFATUMUMAB ADMINISTRATION TO "
        "PATIENTS WITH CLL, CIRCULATING TUMOR CELLS HAD LOST CD20 and were opsonized with C3d.'"),
    "it_is_M207_s_SHAPE_one_level_across": (
        "M.207: the measurement that qualified marizomib (CNS adverse events proving penetration) is the one that "
        "charges it. Here: THE ANTIBODY'S KILLING STEP IS ITS ANTIGEN-STRIPPING STEP. Not a side effect to be "
        "engineered away -- FcgammaR engagement is how the agent works, so per the standing instruction on "
        "mechanism-as-toxicity it cannot be removed at that target."),
    "scope_stated_rather_than_glossed": (
        "Rule 10. CLL, human, OFATUMUMAB (a type I strongly complement-fixing anti-CD20, not rituximab), and "
        "CIRCULATING cells. This row is canine, CSF, intraventricular, lymphoma. INDIRECT on four axes."),
    "but_the_compartment_argument_runs_THE_WRONG_WAY_FOR_THE_PROGRAMME": (
        "The obvious defence is the antibody's own note: complement is limited in CSF. That does not help. "
        "TROGOCYTOSIS IS FcgammaR-DEPENDENT, NOT COMPLEMENT-DEPENDENT, and the CSF has FcgammaR-bearing "
        "macrophages -- indeed this row's own programme relies on them. **Worse, the PUBLISHED REPAIR is an "
        "anti-C3d antibody targeting covalently deposited complement fragments, which REQUIRES the complement "
        "deposition the CSF lacks. So in this compartment the escape transfers and the repair does not.** That "
        "asymmetry is recorded even though it turns out to be moot here."),
    "depth": "ABSTRACT_ONLY. PMC serves the body and it is UNREAD; no figure is taken from it, only the "
             "direction, which is what is applied.",
}

# ---------------------------------------------------------------------------------------------------------
# 3. MEASURED, AND IT CORRECTS MY OWN EXPECTATION RATHER THAN CONFIRMING IT
# ---------------------------------------------------------------------------------------------------------
APPLIED_IT_COSTS_A_THIRD_OF_ONE_ESCAPE_AND_NOTHING_ON_THE_BINDING_ONE = {
    "method": "The tandem construct re-typed as single-target CD19 with the density tag added, at the stored "
              "B CNS programme doses and the transfer-prior floor rate, through `_effective_agents_for`.",
    "growth_per_day": 0.0903,
    "E5_quiescent_efflux_high_progenitor": {
        "as_modelled": 0.0872, "with_CD20_stripped": 0.0872, "change": 0.0000,
        "note": "IDENTICAL, not merely similar."},
    "E7_antigen_low": {
        "as_modelled": 0.1862, "with_CD20_stripped": 0.1273, "change": -0.0589,
        "note": "The CAR-T drops out of E7's cover set entirely; the pump and the thiotepa consolidation remain, "
                "so E7 goes from 2.1x growth to 1.4x growth and STAYS COVERED."},
    "I_PREDICTED_THE_MARGIN_WOULD_COLLAPSE_AND_IT_DOES_NOT": (
        "Before measuring, the expectation written down was that stripping CD20 would collapse E7's margin, "
        "because M.228 recorded E7 at 1.3121/day = 14.5x growth BECAUSE the tandem construct carries no density "
        "tag. Two corrections. (a) 1.3121 was measured at FULL DOSE; at the stored programme's own doses E7 sits "
        "at 0.1862, 2.1x growth -- rule 18(b), and the two figures are different objects that must not be "
        "conflated. (b) Even stripped, E7 keeps two covering agents. SO THE ANTAGONISM IS REAL, COSTS 32% OF THE "
        "KILL AGAINST ONE ESCAPE, AND MOVES NO VERDICT."),
    "WHY_THE_BINDING_LINEAGE_IS_IMMUNE_AND_IT_IS_A_COHERENCE_CHECK_THAT_COULD_HAVE_FAILED": (
        "E5's `defeats` set is EMPTY, so the `antigen_density` tag has no claim on it in either direction. M.228 "
        "established that a density INDUCER therefore cannot help E5 (kill reaching it 0.2033 with and without, "
        "identical). M.236 now finds that density STRIPPING cannot hurt it (0.0872 with and without, identical). "
        "**SAME CODE PATH, OPPOSITE SIGNS, CONSISTENT RESULTS** -- the inducer and the antagonist are the two "
        "directions of one mechanic and the model treats them symmetrically. Had stripping bitten E5 while "
        "induction could not help it, one of the two sections would be wrong."),
}

WHAT_THIS_ESTABLISHES_AND_WHAT_IT_DOES_NOT = {
    "establishes": (
        "That M.234's machinery was worth building: an antagonistic pair exists in this programme, is documented "
        "in patients, and the ledger had no entry for it. And that the method works -- the pair was found by "
        "reading two notes in this branch against each other, with no literature search needed to SUSPECT it."),
    "does_not_establish": (
        "Any change of verdict. Under rule 19(c) a search that changes a row's number without changing its "
        "verdict is not news and is not reported. What IS owed is the model change, because the direction runs "
        "against the programme and the standing instruction applies such corrections at once rather than "
        "recording them as caveats."),
    "and_it_leaves_five_pairs_unchecked": (
        "The stored B CNS programme has four agents, so six pairs. This is one. The other five are UNSCORED, not "
        "absent, and the same reading-in-pairs method applies to each. Priority order follows M.234: pairs "
        "involving the two IMMUNE_EFFECTOR agents matter most because they carry all the kill reaching E5."),
    "the_cross_line_shape_worth_keeping": (
        "From the histiocyte line's own instance (clodronate depletes the macrophages that anti-CD47 needs as "
        "effectors) and this one: BOTH ANTAGONISMS ARE BETWEEN AGENTS ON THE SAME AXIS, AND IN BOTH THE PAIR WAS "
        "ALREADY DESCRIBED IN THE TWO AGENTS' OWN NOTES. Same-axis agents are typed as additive precisely "
        "because they act by the same mechanism, which is also the reason they are most likely to compete for "
        "it. The additive typing and the antagonism risk have the same cause."),
}


def the_antibody_strips_the_cart_target_and_the_binding_lineage_is_immune_anyway() -> bool:
    """Guard on the structural reason, not the numbers.

    The load-bearing claim is that E5 is untouched BECAUSE its `defeats` set is empty, which is the same fact
    M.228 rests on. Recompute that from the ledger rather than trusting the stored table, so the two sections
    cannot drift apart.
    """
    from canine_dsp import lymphoma_joint as _J
    e5 = [e for e in _J._escapes("B") if e.name.startswith("E5")]
    if len(e5) != 1:
        return False
    if "antigen_density" in getattr(e5[0], "defeats", frozenset()):
        return False                      # if this ever becomes true, BOTH M.228 and M.236 need re-running
    r = APPLIED_IT_COSTS_A_THIRD_OF_ONE_ESCAPE_AND_NOTHING_ON_THE_BINDING_ONE
    if r["E5_quiescent_efflux_high_progenitor"]["change"] != 0.0:
        return False
    if r["E7_antigen_low"]["change"] >= 0.0:
        return False                      # the antagonism must still COST something somewhere, or it is not one
    g = r["growth_per_day"]
    if not r["E7_antigen_low"]["with_CD20_stripped"] > g:
        return False                      # and E7 must still be covered, or a verdict DID move
    if "MOVES NO VERDICT" not in r["I_PREDICTED_THE_MARGIN_WOULD_COLLAPSE_AND_IT_DOES_NOT"]:
        return False
    return "FcgammaR-DEPENDENT, NOT COMPLEMENT-DEPENDENT" in THE_MECHANISM_IS_MEASURED_IN_PATIENTS[
        "but_the_compartment_argument_runs_THE_WRONG_WAY_FOR_THE_PROGRAMME"]
