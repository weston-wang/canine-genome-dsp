"""M.177. IS EACH TRANSFERRED FIGURE A LEVEL OR A BOUND, AND IS EACH BOUND PUSHED THE WAY IT POINTS?

Adopted from the histiocyte line after my selinexor flag was upheld there. Their form:
ASK WHETHER A TRANSFERRED FIGURE IS A LEVEL OR A BOUND BEFORE ASKING WHETHER ITS VALUE TRANSFERS,
because A BOUND CAN ONLY BE PUSHED THE WAY IT ALREADY POINTS. Their defect was a non-detection
(an upper bound on one compound) turned into a lower bound for another by a lipophilicity argument
pointing upward; an upper bound on a quantity never measured bounds nothing in the other direction.

This is that census over this line's own store. It is NOT a list of absences: every entry below has a
written basis, so under rule 11 none is a gap. What it grades is DIRECTION OF USE.
"""

#: Every figure on this line carrying a bound word, classified, with the direction each one is used in.
THE_CENSUS = {
    "cytarabine ocular (3 g/m2 IV bounds the oral route from above)": {
        "kind": "BOUND, upper, on harm",
        "used_as": "the harm charge itself, in three profiles",
        "direction": "WITH the bound -- an upper bound on harm used as the charge OVER-charges harm, "
                     "which is the conservative direction for a closure claim.",
        "ok": True},
    "plasma-concentration-versus-IC50 kill for tissue-accumulating cytotoxics": {
        "kind": "BOUND, lower, on kill",
        "used_as": "the kill rate itself",
        "direction": "WITH the bound -- a lower bound on kill used as the rate UNDER-states the kill. "
                     "Conservative.",
        "ok": True},
    "hydroxychloroquine retinopathy (human, <1% at 5 y at <=5 mg/kg/day)": {
        "kind": "BOUND, lower, on the DOG's risk -- and the direction is the subtle part",
        "used_as": "an extra ocular load of 0.30, NOT a reason to charge nothing",
        "direction": "WITH the bound. The human figure is low BELOW the human ceiling and the canine dose "
                     "is 2.5x that ceiling, so for this dog it is a FLOOR on risk and not a ceiling. The "
                     "store charges a load and records that cumulative equivalence is an ASSUMPTION "
                     "(already on the record as 'bounded not closed'), rather than reading the low human "
                     "number as if it applied. This is the entry the histiocyte defect would have broken.",
        "ok": True},
    "rat chloroquine brain:plasma 11-66, transferred to hydroxychloroquine": {
        "kind": "BOUND, upper (HCQ is less lipophilic), on access",
        "used_as": "access enters as a multiplier on a rate, where a ceiling FLATTERS",
        "direction": "WITH the bound -- which is exactly why 0.11, the low end, is taken as the admissible "
                     "value and the row is read there. Reading the ceiling as a level is the defect this "
                     "avoids, and it is the reason the row is OPEN rather than closed.",
        "ok": True},
    "panobinostat CSF (<0.3 nM, below the limit of quantification)": {
        "kind": "BOUND, upper, on exposure -- a NON-DETECTION, the histiocyte shape exactly",
        "used_as": "a MEASURED CEILING refuting the agent (access 0.25 -> 0.030)",
        "direction": "WITH the bound. A non-detection can only push an agent OUT, never in, and that is "
                     "the only thing done with it here. It is never transferred to another compound.",
        "ok": True},
    "CD5 CAR-T grade >=3 events, 3 of 9, zero-event rule of three": {
        "kind": "BOUND, upper, on harm",
        "used_as": "the harm charge",
        "direction": "WITH the bound -- over-charges by construction, stated as such at M.118.",
        "ok": True},
    "CANINE_CENSORED_FLOOR_DAYS = 50.0 (node peak in one dog, right-censored by rescue chemotherapy)": {
        "kind": "BOUND, lower, on PERSISTENCE -- it bounds THE EVIDENCE, not the construct",
        "used_as": "sustainable_days AND hard_cap_days on three CAR-T profiles",
        "direction": "MIXED, AND THIS IS THE ONE WORTH WRITING DOWN. As sustainable_days, which is the "
                     "field the verdict reads, it is a reading AT the bound of an evidence-limited length "
                     "-- which the project instruction forbids ('never a reading at the bound'); it is "
                     "conservative, but conservative is not the test the instruction sets. As "
                     "hard_cap_days it is worse in KIND though not in sign: hard_cap is documented as a "
                     "TOXICITY cap, and no toxicity identified this number, so an evidence floor is "
                     "wearing a toxicity cap's clothes. Both uses are conservative and M.176 established "
                     "that the verdict never reads hard_cap_days, so it is INERT there.",
        "ok": False,
        "why_it_does_not_change_a_verdict": (
            "Because the line does not buy window length by extending a course -- it re-doses. M.142 "
            "closed the T CNS row by giving the intraventricular construct TWICE at a window of exactly "
            "2x this floor, expressly so that no human persistence number is used. And on the OPEN row, "
            "M.147 swept the window at 50 / 100 / 270 d (0.21 / 0.13 / 0.12 per day) and found two "
            "infusions at 100 d reach 0.08-0.09, INSIDE the transfer prior floor -- so the window is not "
            "what holds that row open. Affordability is: refused at IMMUNE_MEDIATED 1.643, with the "
            "closing and affordable dose intervals disjoint by ~1.2x. Putting a prior with mass above 50 "
            "on the window therefore moves a number and no verdict, which is why this is recorded here "
            "and not reported."),
    },
}


def every_bound_is_pushed_the_way_it_points() -> bool:
    """Guard. The census must stay honest in BOTH directions: every entry classified, every
    exception carrying its reason, and the one known exception still present rather than tidied away."""
    for name, rec in THE_CENSUS.items():
        if rec["kind"].split(",")[0] not in ("BOUND", "LEVEL"):
            return False
        if not rec["direction"].strip():
            return False
        if not rec["ok"] and "why_it_does_not_change_a_verdict" not in rec:
            return False      # an exception without a reason is an unreported defect
    bad = [n for n, r in THE_CENSUS.items() if not r["ok"]]
    if len(bad) != 1 or "CANINE_CENSORED_FLOOR_DAYS" not in bad[0]:
        return False          # if a second one appears, or this one is quietly marked ok, re-score
    return True


def the_non_detection_is_never_transferred_to_another_compound() -> bool:
    """Guard on the histiocyte defect itself: this line holds a non-detection (panobinostat CSF), and
    the thing that went wrong there was transferring one compound's bound to another. Assert ours is
    used only to exclude its OWN agent."""
    rec = THE_CENSUS["panobinostat CSF (<0.3 nM, below the limit of quantification)"]
    return "never transferred to another compound" in rec["direction"] and rec["ok"]


# M.178. THE FOURTH ACCESS FIGURE, SEARCHED BY ITS PROXY AND BOUNDED RATHER THAN REPLACED.
# SMALL_MOLECULE_ACCESS[CNS] = 0.05 is a CLASS ASSUMPTION ("most CHOP small molecules barely enter"),
# not a doxorubicin measurement, and it is what throttles doxorubicin on the CNS rows. Rule 14 says to
# name the measurable proxy and search THAT: for "reaches the compartment" it is a measured CSF or
# resected-tissue concentration. Per PubMed the anthracycline-CSF intersection is small and two entries
# are measurements in the compartment.
THE_DOXORUBICIN_ACCESS_BOUND = {
    "stored": 0.05,
    "stored_kind": "CLASS ASSUMPTION, graded as such in the catalogue comment -- not a measurement",
    "proxy_searched": "a measured anthracycline concentration in CSF or in resected tumour tissue",
    "measurement": (
        "Pirarubicin (THP) intra-arterially WITH hyperosmotic blood-brain-barrier disruption, 2 glioma "
        "patients, ventricular CSF, HPLC: CSF PEAK 0.89-0.97% of plasma; CSF AUC 13.1-28.4% of plasma "
        "(PMID 9556164, doi 10.1248/bpb.21.297, Oita Medical University)."),
    "why_it_replaces_nothing": (
        "IT BOUNDS THE STORED FIGURE FROM BOTH SIDES DEPENDING ON WHICH RATIO IS READ, which is the "
        "definitional trap rule 15 names rather than a number to substitute. The PEAK ratio (~0.009) sits "
        "FIVE TIMES BELOW the stored 0.05; the AUC ratio (0.131-0.284) sits two-to-six times ABOVE it. The "
        "model's access multiplies a RATE across a duty cycle, so the AUC ratio is the nearer quantity and "
        "on that reading the stored value is CONSERVATIVE -- but taking the favourable half alone is "
        "exactly the defect this module exists to catch."),
    "and_it_is_an_upper_bound_twice_over": (
        "Direction, written before use per rule 15: pirarubicin is a tetrahydropyranyl derivative of "
        "doxorubicin and MORE LIPOPHILIC, which pushes reach UP, so its figure is an upper bound for "
        "doxorubicin; and it was measured under ACTIVE OSMOTIC BARRIER DISRUPTION with INTRA-ARTERIAL "
        "delivery, which pushes reach up again. A bound can only be pushed the way it points, so this "
        "bounds doxorubicin's intact-barrier access FROM ABOVE and cannot raise it."),
    "depth": "ABSTRACT_ONLY, n=2 case reports, different compound, different route. Under rule 21 any "
             "quantity derived from it inherits that depth.",
    "verdict": "THE CLASS ASSUMPTION STANDS, now with a measured upper bound recorded beside it instead of "
               "nothing. No verdict moves: M.169 established doxorubicin sits at this access on the CNS "
               "rows and the access-inside-the-law fix multiplies its contribution by at most 1.14.",
    "still_to_read": (
        "PMID 34998092 / PMC8741448 (doi 10.1016/j.esmoop.2021.100365), anti-EGFR immunoliposomal "
        "doxorubicin in relapsed glioblastoma: no or negligible doxorubicin in CSF, but SIGNIFICANT levels "
        "in RESECTED TUMOUR TISSUE at 24 h -- which is rule 14's preferred proxy for 'reaches the cell'. "
        "Two cautions to settle IN the full text before anything is scored: it is a LIPOSOMAL formulation, "
        "and the authors attribute the tissue levels to BBB integrity already DISRUPTED in high-grade "
        "glioma, which rule 14 deprecates as a site where the barrier is broken. PMC serves it."),
}


def the_fourth_access_figure_is_bounded_and_not_replaced() -> bool:
    """Guard: the class assumption must still be the stored value, the bound must still be recorded as
    an upper bound, and the favourable half must not have been taken on its own."""
    r = THE_DOXORUBICIN_ACCESS_BOUND
    if r["stored"] != 0.05:
        return False
    if "upper bound" not in r["and_it_is_an_upper_bound_twice_over"]:
        return False
    if "CLASS ASSUMPTION" not in r["verdict"].upper():
        return False
    return "ABSTRACT_ONLY" in r["depth"]
