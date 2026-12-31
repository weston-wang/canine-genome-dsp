"""A route closed by an agent whose mechanism the escape itself disables.

A NEW DEFECT CLASS, found on this line on 2026-12-31 and sent to every line. Two brain cells were
closed by a checkpoint antibody acting THROUGH T CELLS, at the only two routes defined by loss of
what a T cell can read. No audit on this line could catch it: the citation, the number, the reach
declaration and the toxicity were each sound. ONLY THE PAIRING WAS WRONG.

So the check cannot be about evidence quality. It is mechanical, and it is a disjointness test:

    for every (route, closer) in the closure matrix,
    the FACULTY the escape removes must not be a FACULTY the closer requires.

Where they do intersect the pair is not automatically wrong -- route 10 is immunosenescence closed
by a T-cell vaccine, and the honest answer is that the escape removes the PRIMARY response while the
closer can run on memory. But that answer has to be WRITTEN, in the route's own note, naming why the
faculty removed is not the one required. An intersection with no written exemption is the defect.
"""
from __future__ import annotations

from . import hsa_deterministic_closure as D

# What each escape TAKES AWAY. Keyed by route number, so a route added later has no entry and the
# census reports it rather than passing it.
FACULTY_REMOVED: dict[str, tuple[str, ...]] = {
    "1":   ("the_inhibited_node",),
    "2":   ("the_inhibited_node",),
    "3":   ("the_inhibited_node",),
    "4":   ("peptide_on_MHC_I",),
    "5":   (),                              # a bleed removes nothing from any agent; it kills first
    "6":   ("an_unsuppressed_T_cell",),
    "7":   ("presence_in_the_resected_compartment",),
    "8":   ("peptide_on_MHC_I", "surface_target_eVim", "alkylator_sensitivity",
            "anthracycline_sensitivity"),
    "9":   ("drug_access_to_the_site",),
    "10":  ("a_primary_immune_response",),
    "12a": ("the_inhibited_node",),
    "12b": (),                              # faster growth removes no faculty; it raises the bar
    "13":  ("a_cycling_cell",),
    "14":  ("peptide_on_MHC_I",),
    "15":  ("an_unsuppressed_T_cell",),
    "16":  (),                              # a fracture is an event, not a loss of a faculty
}

# What each closer NEEDS to be present in order to work.
FACULTY_REQUIRED: dict[str, tuple[str, ...]] = {
    "vaccine_T_cell_arm":          ("peptide_on_MHC_I", "an_unsuppressed_T_cell",
                                    "a_primary_immune_response"),
    "vaccine_antibody_arm":        ("surface_target_eVim",),
    "anti_PD_1":                   ("peptide_on_MHC_I", "an_unsuppressed_T_cell"),
    "MEK_plus_TORC1_2":            ("the_inhibited_node",),
    "doxorubicin":                 ("a_cycling_cell", "anthracycline_sensitivity",
                                    "drug_access_to_the_site"),
    "lomustine":                   ("a_cycling_cell", "alkylator_sensitivity"),
    "temozolomide":                ("a_cycling_cell", "alkylator_sensitivity"),
    "eBAT":                        ("surface_target_uPAR_VEGFR", "drug_access_to_the_site"),
    "losartan":                    ("a_recruitable_myeloid_compartment",),
    "surgery":                     ("presence_in_the_resected_compartment",),
    "bone_seeking_agent":          ("drug_access_to_the_site",),
    "palliative_bone_radiotherapy": (),     # ionising damage needs no faculty of the cell's
    "anti_RANKL":                  ("osteoclast_mediated_resorption",),
}

# AN EXEMPTION IS A DECLARED RECORD, NOT A PHRASE FOUND IN PROSE.
#
# The first version of this module gated on ``phrase in route.note``, i.e. it inferred the exemption
# from wording. The mammary line found four new guards that inferred a mechanism or a unit from text
# and each got it wrong, one of them passing everything because its pattern matched nothing -- and A
# GUARD THAT PASSES EVERYTHING LOOKS LIKE ONE THAT WORKS. A reworded note would have silently
# disarmed this check. So the exemption now carries its own ``reason`` field and the check keys on
# that; whether the reason is ALSO written in the route's note is reported separately, as a
# documentation fact, and never decides whether a pair passes.
EXEMPTIONS: dict[tuple[str, str], dict] = {
    ("4", "vaccine_antibody_arm"): {
        "reason": "the antibody arm's target is a surface protein, not a peptide presented on "
                  "MHC-I, so losing MHC-I removes nothing it needs.",
        "also_in_the_note": "eVim's target needs no MHC"},
    ("14", "vaccine_antibody_arm"): {
        "reason": "same as route 4: B2M/TAP loss is MHC-I loss one step upstream and the arm reads "
                  "no MHC.",
        "also_in_the_note": "needs no MHC"},
    ("10", "vaccine_T_cell_arm"): {
        "reason": "immunosenescence attacks the PRIMARY response; memory is spared, and re-dosing "
                  "is the documented fix, so the faculty removed is not the one the closer needs.",
        "also_in_the_note": "memory is spared"},
    ("6", "anti_PD_1"): {
        "reason": "relieving T-cell suppression IS this agent's mechanism of action, and "
                  "suppression is a graded state where MHC-I loss is binary at the clone.",
        "also_in_the_note": "is the licensed indication of the agent"},
    ("15", "anti_PD_1"): {
        "reason": "as route 6. Carried additionally by two myeloid closers that need no T cell, "
                  "because PD-1 blockade can enhance regulatory T cell function rather than only "
                  "relieving it.",
        "also_in_the_note": "exempted for the reason at route 6"},
    ("8", "doxorubicin"): {
        "reason": "the resistance in this escape is to the first-line targeted pair; day-zero "
                  "antigen inadequacy is defined against the vaccine and the cytotoxics are the "
                  "independent arm.",
        "also_in_the_note": "the cytotoxics are the independent arm"},
    ("8", "lomustine"): {
        "reason": "as doxorubicin, with one exception: MGMT-driven resistance would defeat both "
                  "alkylators together, and that flag is this line's one unsourced input.",
        "also_in_the_note": "the cytotoxics are the independent arm"},
    ("8", "temozolomide"): {
        "reason": "as lomustine, including the MGMT exception.",
        "also_in_the_note": "the cytotoxics are the independent arm"},
}


def pairs(routes=None) -> list[dict]:
    """Every (route, closer) pair with its faculty intersection and whether it is exempted."""
    out = []
    for r in (D.ROUTES if routes is None else routes):
        # THE SENTINEL MUST NOT BE DETECTABLE BY INTERSECTION. The first version put "UNCENSUSED"
        # into the removed set and looked for it in the clash, so an uncensused route whose closer
        # happened to require none of the censused faculties read as NO CLASH -- the guard passing
        # silently on the very thing it was meant to report. The planted-fault case found that
        # within a minute of being written, which is the argument for shipping one.
        route_uncensused = r.number not in FACULTY_REMOVED
        removed = set(FACULTY_REMOVED.get(r.number, ()))
        for closer in r.closed_by:
            closer_uncensused = closer not in FACULTY_REQUIRED
            required = set(FACULTY_REQUIRED.get(closer, ()))
            clash = (["UNCENSUSED"] if route_uncensused or closer_uncensused
                     else sorted(removed & required))
            key = (r.number, closer)
            ex = EXEMPTIONS.get(key)
            # THE GATE IS THE DECLARED FIELD. Only a CLASH needs an exemption: routes 4 and 14 keep
            # an entry for the antibody arm because the reason is worth recording, but that pair no
            # longer clashes, since the arm's target is a surface protein and not a peptide on MHC-I.
            exempted_here = (bool(clash) and clash != ["UNCENSUSED"]
                             and ex is not None and bool(ex.get("reason")))
            # Reported, never decisive: whether the reason also appears in the route's own prose.
            in_the_note = bool(ex) and (ex.get("also_in_the_note") or "") in (r.note or "")
            out.append({
                "route": r.number, "escape": r.name, "closer": closer,
                "faculty_clash": clash,
                "exempted": exempted_here,
                "reason": (ex or {}).get("reason", ""),
                "exemption_is_written_in_the_note": bool(clash) and in_the_note,
                "verdict": ("NO CLASH" if not clash else
                            "UNCENSUSED: nothing here was checked" if clash == ["UNCENSUSED"] else
                            "EXEMPT, DECLARED" if exempted_here else
                            "THE DEFECT: the escape removes what this closer requires"),
            })
    return out


THE_DEFECT_THAT_STARTED_THIS = {
    "what_it_was": "routes 4 (MHC-I loss) and 14 (B2M/TAP loss) closed at the CNS by anti_PD_1, "
                   "whose CNS reach is declared True on the argument that the antibody acts on T "
                   "cells systemically and THE T CELLS DO THE CROSSING. So the closer arriving at "
                   "the site was a T cell, at the two routes defined by loss of what a T cell reads.",
    "why_no_audit_caught_it": "the citation, the effect size, the reach declaration and the "
                              "toxicity charge were each independently sound. A pairing defect is "
                              "invisible to every check that grades its inputs one at a time.",
    "how_it_is_closed_now": "a fortiori by lomustine and temozolomide. Route 8 is this escape PLUS "
                            "drug resistance and they already close it there, so a clone that has "
                            "lost its badge but kept its drug sensitivity is the strictly easier "
                            "case. The repair moved no margin, which is the right way to rebuild a "
                            "closure.",
    "the_general_form": "for every closure, assert that the agent's mechanism is not the thing the "
                        "escape removes. Nothing else on this line tests the PAIRING.",
}


THE_ONE_THIS_CHECK_FOUND = {
    "finding": "THE MORNING'S REPAIR WAS SCOPED TO THE WRONG THING. anti_PD_1 was left in closed_by "
               "at routes 4 and 14 and the fault was treated as a CNS problem, fixed by adding two "
               "brain-penetrant alkylators at that site. But a checkpoint antibody works by "
               "relieving the brake on a T cell, and a T cell reads peptide on MHC-I, so it cannot "
               "close MHC-I loss or B2M/TAP loss AT ANY SITE. The defect was never about the brain; "
               "the brain is only where it had no second closer to hide behind.",
    "the_repair": "anti_PD_1 removed from routes 4 and 14 altogether. NO MARK MOVES: the antibody "
                  "arm needs no MHC and closes both routes wherever it reaches, and the two "
                  "alkylators cover the rest. Headline unchanged at 143 CLOSED, 5 PARTIALLY CLOSED, "
                  "0 OPEN.",
    "the_lesson": "A PAIRING DEFECT HAS NO SITE. When a closure is wrong because the escape disables "
                  "the closer's mechanism, it is wrong at every site, and a repair that adds a "
                  "second closer at one site leaves the unsound pair standing everywhere else. Ask "
                  "of any repair whether it removed the fault or only out-voted it.",
    "the_other_four": "routes 6 and 15 (checkpoint blockade against T-cell suppression) and route 8 "
                      "twice over (cytotoxics against a clone called drug-resistant) also clash, "
                      "and all four are SOUND for reasons that were in nobody's writing until now. "
                      "6 and 15: relieving suppression is the agent's mechanism of action, and "
                      "suppression is graded where MHC-I loss is binary; 15 is nonetheless carried "
                      "by its two myeloid closers, because PD-1 blockade can enhance regulatory T "
                      "cell function rather than only relieving it. 8: the resistance meant there is "
                      "to the first-line targeted pair, not to alkylators -- except under MGMT, "
                      "which would defeat both alkylators together and is this line's one unsourced "
                      "flag. Writing an exemption is the deliverable; the check exists to force it.",
}


def defects(routes=None) -> list[dict]:
    return [p for p in pairs(routes) if p["verdict"].startswith("THE DEFECT")]


def planted_fault_is_caught() -> dict:
    """Ship the guard with a case proving it FAILS, not only one proving it passes.

    A guard that passes everything looks like one that works (the mammary line, after four new
    guards inferred a mechanism from wording and one matched nothing at all). So this plants two
    faults and asserts the check reports each: a closure by an agent the escape disables with no
    exemption, and a route whose number is not in the faculty census.
    """
    Route = D.Route
    planted = (
        Route("P1", "antigen / MHC-I loss (planted)", ("anti_PD_1",), D.TRANSFERRED, "no exemption"),
        Route("P2", "an uncensused escape (planted)", ("doxorubicin",), D.TRANSFERRED, ""),
    )
    FACULTY_REMOVED["P1"] = ("peptide_on_MHC_I",)        # P2 deliberately left uncensused
    try:
        ps = pairs(planted)
        caught = [p["route"] for p in ps if p["verdict"].startswith("THE DEFECT")]
        uncensused = [p["route"] for p in ps if p["faculty_clash"] == ["UNCENSUSED"]]
    finally:
        FACULTY_REMOVED.pop("P1", None)
    return {"planted": ["P1 (clash, no exemption)", "P2 (route not in the faculty census)"],
            "caught_as_a_defect": caught,
            "caught_as_uncensused": uncensused,
            "the_guard_bites": caught == ["P1"] and uncensused == ["P2"]}


def audit() -> dict:
    ps = pairs()
    return {
        "pairs_checked": len(ps),
        "no_clash": sum(1 for p in ps if not p["faculty_clash"]),
        "clash_exempted_and_written": sum(1 for p in ps if p["exemption_is_written_in_the_note"]),
        "defects": [f"route {p['route']} closed by {p['closer']}" for p in defects()],
        "clash_exempted_but_not_also_in_the_note": [
            f"route {p['route']} closed by {p['closer']}" for p in ps
            if p["exempted"] and not p["exemption_is_written_in_the_note"]],
        "the_guard_bites_on_a_planted_fault": planted_fault_is_caught()["the_guard_bites"],
        "uncensused": [p["route"] for p in ps if p["faculty_clash"] == ["UNCENSUSED"]],
    }
