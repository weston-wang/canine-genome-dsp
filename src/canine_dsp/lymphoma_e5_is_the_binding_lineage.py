"""M.212. THE ROW'S BINDING CONSTRAINT IS ONE LINEAGE, AND MY CLASS STAND-IN COULD NEVER HAVE TOUCHED IT.

Row open at M.147, open now. Nothing scored. The saturation found here says nothing about the row, which is the
point: the project instruction says to suspect the stand-in before the catalogue, and the stand-in was wrong.
"""

#: What was run, and what it returned.
THE_CLASS_CONTROL_AND_ITS_SATURATION = {
    "why_the_class": "M.211 returned marizomib to UNSCORED. Bortezomib is ALREADY in this catalogue at potency "
        "0.048/day (TRANSFER, range 0.026-0.13) with an IN VITRO CANINE CLBL-1 IC50 of 15.1 nM at 48 h behind it "
        "and division_gated=False, and its CNS access is hard-coded to 0.0. So the class is on the line with a "
        "canine lymphoma measurement, and what excludes it from this row looked like access alone.",
    "the_sweep": "Requirement bisected (25 iterations) against the clearing objective with bortezomib's access and "
        "potency patched, at dose 1.0, control 0.18128, floor 0.11900:\n"
        "  potency 0.048 access 0.30 -> 0.18151 (WORSE than control)\n"
        "  potency 0.048 access 1.00 -> 0.15991\n"
        "  potency 0.130 access 1.00 -> 0.14860\n"
        "  potency 0.260 or 0.500, access 0.30 or 1.00 -> 0.14860, IDENTICAL",
    "THE_SATURATION": "The requirement floors at 0.14860 and TENFOLD potency at perfect access buys nothing "
        "further. Budget passes at both levels throughout, so this is a kill result and not an affordability one.",
    "the_downward_direction_was_tested_too": "Removing the agent gives 0.18128, so it IS load-bearing downward "
        "while saturated upward -- rule 18's corollary, which this line has been caught by before.",
}

#: THE REASON, AND IT INVALIDATES THE CONTROL RATHER THAN CLOSING THE QUESTION.
WHY_THE_STAND_IN_COULD_NEVER_HAVE_WORKED = {
    "what_relapses": "One lineage, invariant to kill at 0.1486 and at 0.1190 alike: **E5 quiescent efflux-high "
        "lymphoid progenitor**, n0 = 1200 cells, margin_at_start +0.1040/day, outcome 'relapses', day 115.0, "
        "cure_inside_window False.",
    "THE_DECISIVE_REASON": "`Regimen.covers` refuses bortezomib for E5 EVEN WITH efflux_substrate SET TO FALSE. "
        "Bortezomib's axis is BCR_SIGNAL (it is typed at the NF-kB layer of the serial B-cell receptor axis); "
        "E5's axis is CELL_CYCLE; BCR_SIGNAL is not position-independent, so `if self.axis is not escape.axis: "
        "return False` fires. **A BCR-AXIS BLOCK CANNOT COVER A QUIESCENCE ESCAPE AT ANY POTENCY, ANY ACCESS AND "
        "ANY EFFLUX STATUS.** That is the whole saturation.",
    "so_the_saturation_is_a_property_of_my_stand_in_and_not_of_the_row": "The project instruction names this "
        "exactly: 'When a sweep returns that something fails at every setting, suspect the stand-in before the "
        "catalogue: offer the solver an agent that should pass and prove that it does.' I offered an agent that "
        "could not pass, and a reader of the sweep alone would have concluded the row is unclosable.",
    "THREE_WAYS_THE_CONTROL_UNDERSTATES_MARIZOMIB, none of them small": (
        "(1) AXIS. Marizomib's entire claim to this row is that proteasome inhibition kills QUIESCENT cells -- it "
        "kills quiescent plasma cells. That is a claim it should be typed POSITION_INDEPENDENT or CELL_CYCLE, "
        "which bortezomib is not. Bortezomib's BCR_SIGNAL/NF-kB typing captures one of its mechanisms, not the "
        "proteasome's general role. (2) EFFLUX. Bortezomib carries efflux_substrate=True (P-gp substrate in "
        "cultured cells, its own note); marizomib's documented property is the opposite, and E5 is efflux-high. "
        "(3) POTENCY. 0.048 is bortezomib's human-label transfer, and marizomib is irreversible and "
        "pan-proteasome where bortezomib is reversible."),
    "what_the_control_DOES_establish, and it is not nothing": "The class AS TYPED TODAY does not close this row, "
        "and bortezomib's own potency_evidence already said so in the store: 'below the bar in every scenario'. "
        "A later pass may not re-derive bortezomib's CNS access hoping to close this row.",
}

#: THE FINDING THAT SURVIVES ALL OF IT, AND IT CHANGES THE BRIEF.
THE_ROW_IS_BOUND_BY_ONE_LINEAGE = {
    "the_lineage": "E5 quiescent efflux-high lymphoid progenitor. A CONJUNCTION by its own note: 'Only agents "
        "that are neither division-gated nor pump substrates reach it.' requires_division=False, "
        "effluxes_substrates=True, fraction ~1%, n0 1200 cells. Canine evidence behind it: CD34+/CD117+/CD133+ "
        "lymphoid progenitors expanded in 28 dogs and clonally identical to bulk (PMID 21777289); "
        "side-population cells efflux-high and NOT shifted by verapamil (PMID 23167606, 23820219); valspodar did "
        "not change progenitor counts (PMID 28357033). Its dormancy is NOT shown and is modelled as both "
        "non-dividing and pump-high ON PURPOSE, conservatively -- so the charge is a modelling choice, stated.",
    "WHO_COVERS_IT": "Exactly four agents, and ALL FOUR ARE ALREADY IN THE PROGRAMME: the intrathecal cytarabine "
        "pump, the tandem CD19/CD20 CAR-T, the thiotepa consolidation and the intraventricular anti-CD20 "
        "antibody. **THE ROW HAS NO UNUSED COVERER OF ITS BINDING LINEAGE.**",
    "WHY_IT_RELAPSES_WITH_A_POSITIVE_MARGIN": "margin_at_start is +0.1040/day, so the programme out-kills this "
        "lineage WHILE IT IS BEING GIVEN, and it relapses anyway at day 115 with cure_inside_window False. That "
        "is rule 17's distinction in the arithmetic: HOLDING, not clearing. The constraint is therefore the "
        "WINDOW over which coverage of E5 persists, not the rate.",
    "SO_THE_BRIEF_FROM_M202_IS_NOT_THE_RIGHT_BRIEF": "M.202 asked for >=0.02759/day of extra kill on a free axis. "
        "That is the requirement at the margin, and it is the wrong target if what binds is a lineage whose "
        "coverage ends. THE CORRECTED BRIEF: an agent that COVERS E5 -- position-independent or cell-cycle axis, "
        "NOT division-gated, NOT an efflux substrate, which is E5's own conjunction -- and whose coverage lasts "
        "PAST DAY 115. M.203's 'the window is not short (365 d)' was read off the programme's longest agent, not "
        "off the coverage of the lineage that binds.",
    "NOT_CLAIMED": "That E5 is unclosable, that the row is window-limited rather than kill-limited in general "
        "(this is one configuration, with a stand-in that cannot cover E5 at all), or that the four coverers are "
        "at their best schedule. The relapse day 115 is from ONE run at one burden (1e8) and has not been swept.",
}


def the_saturation_is_the_stand_ins_and_E5_is_the_binding_lineage() -> bool:
    """Guard. Asserts that the saturation is attributed to the stand-in rather than to the row, that the axis
    mismatch is named as the decisive reason, and that E5 is recorded as having no unused coverer and as holding
    rather than clearing. A later pass quoting 0.14860 as the row's floor is what this forbids."""
    s = THE_CLASS_CONTROL_AND_ITS_SATURATION
    if "IDENTICAL" not in s["the_sweep"] or "load-bearing downward" not in s["the_downward_direction_was_tested_too"]:
        return False
    w = WHY_THE_STAND_IN_COULD_NEVER_HAVE_WORKED
    if "CANNOT COVER A QUIESCENCE ESCAPE" not in w["THE_DECISIVE_REASON"]:
        return False
    if "suspect the stand-in before the catalogue" not in w["so_the_saturation_is_a_property_of_my_stand_in_and_not_of_the_row"]:
        return False
    if "below the bar in every scenario" not in w["what_the_control_DOES_establish, and it is not nothing"]:
        return False
    e = THE_ROW_IS_BOUND_BY_ONE_LINEAGE
    if "NO UNUSED COVERER" not in e["WHO_COVERS_IT"]:
        return False
    if "HOLDING, not clearing" not in e["WHY_IT_RELAPSES_WITH_A_POSITIVE_MARGIN"]:
        return False
    return "has not been swept" in e["NOT_CLAIMED"]
