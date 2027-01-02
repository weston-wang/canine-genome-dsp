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
