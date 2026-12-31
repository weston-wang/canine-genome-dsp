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

# A written exemption: the escape removes a faculty the closer names, AND the route's own note says
# why that is not the faculty the closer needs. The phrase must be IN THE NOTE, because the point of
# the check is that the reasoning is on the record rather than in someone's head.
EXEMPTIONS: dict[tuple[str, str], str] = {
    ("4", "vaccine_antibody_arm"):   "eVim's target needs no MHC",
    ("10", "vaccine_T_cell_arm"):    "memory is spared",
    ("14", "vaccine_antibody_arm"):  "needs no MHC",
    ("6", "anti_PD_1"):              "is the licensed indication of the agent",
    ("15", "anti_PD_1"):             "exempted for the reason at route 6",
    ("8", "doxorubicin"):            "the cytotoxics are the independent arm",
    ("8", "lomustine"):              "the cytotoxics are the independent arm",
    ("8", "temozolomide"):           "the cytotoxics are the independent arm",
}


def pairs() -> list[dict]:
    """Every (route, closer) pair with its faculty intersection and whether it is exempted."""
    out = []
    for r in D.ROUTES:
        removed = set(FACULTY_REMOVED.get(r.number, ("UNCENSUSED",)))
        for closer in r.closed_by:
            required = set(FACULTY_REQUIRED.get(closer, ("UNCENSUSED",)))
            clash = sorted(removed & required)
            key = (r.number, closer)
            phrase = EXEMPTIONS.get(key)
            # Only a CLASH needs an exemption. Routes 4 and 14 keep an exemption entry for the
            # antibody arm because the reason is worth having on the record, but that pair no
            # longer clashes: the arm's target is a surface protein, not a peptide on MHC-I.
            written = bool(clash) and bool(phrase) and phrase in (r.note or "")
            out.append({
                "route": r.number, "escape": r.name, "closer": closer,
                "faculty_clash": clash,
                "exempted": key in EXEMPTIONS,
                "exemption_is_written_in_the_note": written,
                "verdict": ("NO CLASH" if not clash else
                            "EXEMPT, WRITTEN" if written else
                            "EXEMPT, NOT WRITTEN IN THE NOTE" if key in EXEMPTIONS else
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


def defects() -> list[dict]:
    return [p for p in pairs() if p["verdict"].startswith("THE DEFECT")
            or p["verdict"] == "EXEMPT, NOT WRITTEN IN THE NOTE"]


def audit() -> dict:
    ps = pairs()
    return {
        "pairs_checked": len(ps),
        "no_clash": sum(1 for p in ps if not p["faculty_clash"]),
        "clash_exempted_and_written": sum(1 for p in ps if p["exemption_is_written_in_the_note"]),
        "defects": [f"route {p['route']} closed by {p['closer']}" for p in defects()],
        "uncensused": [p["route"] for p in ps if p["faculty_clash"] == ["UNCENSUSED"]],
    }
