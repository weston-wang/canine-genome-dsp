"""M.213. EVERY ROUTE TO THE BINDING LINEAGE RUNS THROUGH CD19 OR CD20, AND THE ANTIGEN-INDEPENDENT REMAINDER
CANNOT OUT-PACE GROWTH. This is the row's structure, and it is a conjunction rather than a shortfall.

Row open at M.147, open now. Nothing scored.
"""

#: THE DISTINCTION THAT CARRIES IT, and I had been reading the wrong one.
COVERS_IS_NOT_REACHES = (
    "`Regimen.covers` asks whether the escape's mechanics defeat the agent; `Regimen.reaches` adds delivery AND "
    "division-gating. M.212 listed 'who covers E5 in the stored programme' and read FOUR coverers from `covers` "
    "alone. Read through `reaches`, THE INTRATHECAL CYTARABINE PUMP DOES NOT REACH E5 AT ALL -- it is "
    "division-gated and E5 carries requires_division=False. **AND THE PUMP HOLDS BY FAR THE LARGEST KILL TERM IN "
    "THE PROGRAMME, effective_kill 1.0962.** So the row's biggest single contribution is worth exactly nothing "
    "against the lineage that decides the row. Every cytotoxic in the pool fails the same way, correctly: an "
    "S-phase agent cannot reach a non-dividing cell."
)

#: THE CENSUS, over the 30-agent B CNS pool, at full dose, effective_kill = potency x access x duty.
EVERY_AGENT_THAT_COVERS_AND_REACHES_E5 = {
    "total": 15,
    "ANTIGEN_DIRECTED": {
        "count": 6,
        "summed_effective_kill_at_full_dose": 0.5985,
        "members": (
            ("tandem CD19/CD20 CAR-T (canine binder) [buildable]", 0.1750, ("CD19", "CD20")),
            ("persistence-engineered canine-binder CAR-T (specification)", 0.1750, ("CD20",)),
            ("tandem CD19/CD20 CAR-T, intraventricular/intrathecal [buildable]", 0.1400, ("CD19", "CD20")),
            ("CD3xCD20 bispecific T-cell engager (canine-specific) [needs development]", 0.0800, ("CD20",)),
            ("anti-CD20 monoclonal antibody, intraventricular/intrathecal [buildable route]", 0.0283, ("CD20",)),
            ("anti-CD20 monoclonal antibody", 0.0002, ("CD20",)),
        ),
    },
    "NOT_ANTIGEN_DIRECTED": {
        "count": 9,
        "summed_effective_kill_at_full_dose": 0.0409,
        "members": (
            ("allogeneic DLA-identical HCT (graft-versus-lymphoma)", 0.0241, "IMMUNE_EFFECTOR"),
            ("total body irradiation + transplant", 0.0056, "DELIVERY"),
            ("craniospinal radiotherapy", 0.0047, "DELIVERY"),
            ("half-body irradiation (low-dose-rate)", 0.0040, "DELIVERY"),
            ("vorinostat (HDAC inhibitor)", 0.0016, "APOPTOSIS"),
            ("prednisolone (glucocorticoid)", 0.0008, "APOPTOSIS"),
            ("autologous T-cell add-back after chemotherapy", 0.0001, "IMMUNE_EFFECTOR"),
            ("autologous tumour vaccine (APAVAC-type)", 0.0001, "IMMUNE_EFFECTOR"),
            ("dTERT genetic vaccine (Tel-eVax-type)", 0.0000, "IMMUNE_EFFECTOR"),
        ),
    },
}

#: THE INEQUALITY, AND IT IS A CEILING ARGUMENT RATHER THAN A SEARCH RESULT.
THE_ANTIGEN_INDEPENDENT_REMAINDER_CANNOT_OUT_PACE_GROWTH = {
    "the_sum": 0.0409,
    "growth_per_day": 0.0903,
    "THE_STATEMENT": "GIVING EVERY NON-ANTIGEN-DIRECTED AGENT IN THE CATALOGUE THAT REACHES E5, ALL NINE AT FULL "
        "DOSE SIMULTANEOUSLY, TOTALS 0.0409/day AGAINST A GROWTH RATE OF 0.0903/day -- LESS THAN HALF. So E5 "
        "cannot be cleared, or even held, by any antigen-independent combination this catalogue contains.",
    "and_the_sum_is_unreachable_anyway": "Three of the nine are radiation, refused on CNS_LOCAL at M.157; one is "
        "an allogeneic graft carrying a mortality charge and it supplies 59% of the total; two are vaccines "
        "contributing 0.0001 and 0.0000. The 0.0409 is therefore a CEILING THAT NO AFFORDABLE PROGRAMME REACHES, "
        "not an available rate. Stated as a ceiling because a ceiling can only be pushed the way it points.",
    "WHAT_FOLLOWS": "**EVERY ROUTE TO THIS ROW'S BINDING LINEAGE RUNS THROUGH CD19 OR CD20.** The row closes only "
        "if the antigen-directed agents hold against E5, and the catalogue offers no antigen-independent fallback "
        "of useful size. That is a conjunction, which is the form rule 12 asks for, and it is decidable.",
    "WHY_THIS_MATTERS_MORE_THAN_THE_SHORTFALL": "E7 (antigen-low, sub-threshold CD20/CD19, not null) is a "
        "SEPARATE escape on this SAME row, with human evidence behind it (CD19-low 1-year PFS 16% vs 64%, n=301; "
        "CD19-low share rising 17% -> 35% at CAR-T relapse). So the row's binding lineage is reachable only by "
        "the exact modality another of its escapes is written against. THAT is the structure, and no amount of "
        "extra kill on a free axis addresses it.",
}

#: The brief, corrected for the third time this session, and now precise enough to be decidable.
THE_BRIEF_AS_IT_NOW_STANDS = (
    "A NON-ANTIGEN-DIRECTED agent that both COVERS and REACHES E5 -- position-independent axis (IMMUNE_EFFECTOR, "
    "DELIVERY, APOPTOSIS, CYTOTOXIC or LINEAGE) or CELL_CYCLE, NOT division-gated, NOT an efflux substrate -- "
    "with effective_kill above about 0.06/day to bring the antigen-independent total past growth, on an "
    "affordable axis, and persisting past day 115. M.202's brief (>=0.02759/day on a free axis) was the "
    "requirement AT THE MARGIN and is superseded: an agent satisfying it that does not reach E5 changes nothing, "
    "which is exactly what the proteasome control demonstrated at M.212. THE DIVISION-GATING BAR IS THE HARD ONE: "
    "it removes every cytotoxic in the pool, including the programme's largest kill term."
)

NOT_CLAIMED = (
    "That E5 is unclosable -- the antigen-directed agents DO reach it and total 0.5985 at full dose, so the row's "
    "failure is not that nothing touches the lineage. That the 0.0409 is a measured quantity: it is a sum of "
    "stored effective kills at full dose, several of them transfers, and it inherits the worst grade among them. "
    "That E5 is antigen-low -- its evidence says the progenitors are CLONALLY IDENTICAL TO BULK, so CD20 status "
    "on this lineage is NOT established either way, and the conjunction with E7 is a structural concern rather "
    "than a measured overlap. That the day-115 relapse has been swept; it has not."
)


def every_route_to_e5_is_antigen_directed_and_the_remainder_is_a_ceiling() -> bool:
    """Guard. Asserts the covers/reaches distinction is recorded with the pump named as not reaching E5, that the
    antigen-independent sum is held as a CEILING below growth rather than as an available rate, and that the
    no-antigen-fallback conclusion is stated without claiming E5 is antigen-low."""
    if "DOES NOT REACH E5 AT ALL" not in COVERS_IS_NOT_REACHES:
        return False
    if "1.0962" not in COVERS_IS_NOT_REACHES:
        return False
    t = THE_ANTIGEN_INDEPENDENT_REMAINDER_CANNOT_OUT_PACE_GROWTH
    if not (t["the_sum"] < t["growth_per_day"]):
        return False
    if "CEILING THAT NO AFFORDABLE PROGRAMME REACHES" not in t["and_the_sum_is_unreachable_anyway"]:
        return False
    if "RUNS THROUGH CD19 OR CD20" not in t["WHAT_FOLLOWS"]:
        return False
    a = EVERY_AGENT_THAT_COVERS_AND_REACHES_E5
    if a["ANTIGEN_DIRECTED"]["count"] + a["NOT_ANTIGEN_DIRECTED"]["count"] != a["total"]:
        return False
    if abs(sum(m[1] for m in a["NOT_ANTIGEN_DIRECTED"]["members"]) - 0.0409) > 5e-4:
        return False
    if "superseded" not in THE_BRIEF_AS_IT_NOW_STANDS:
        return False
    return "NOT established either way" in NOT_CLAIMED
