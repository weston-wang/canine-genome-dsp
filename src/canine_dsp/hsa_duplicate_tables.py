"""Two tables holding the same quantity under different names, and a sweep over part of a range.

Relayed from the histiocyte line, 2026-12-31. Both are present here. The first is the sharpest
version yet of "does the checker read what the model uses", and this line's four named divergences
were all VALUE comparisons, so a duplicate TABLE was invisible to every one of them.

THE TWO TABLES. ``hsa_horizon.LOADS`` and ``hsa_toxicity.LOADS`` share a name and hold the same
quantity -- events over exposure, per agent per organ -- under different agent names, different axis
names and, in two rows, DIFFERENT UNITS. hsa_horizon.cumulative_toxicity is the LIVE whole-course
gate; hsa_toxicity.gate is per-phase and no current verdict reads it.

    agent / organ                 live table              audit table            disagreement
    eBAT, circulation             4 / 23 course           4 / 23 course          none
    eBAT, liver                   2 / 23 course           2 / 23 course          none
    doxorubicin, heart            20 / 494 course         20 / 494 course        none
    lomustine, liver              11 / 179 course         11 / 179 course        none
    checkpoint, immune            3 / 4,284 dog-days      3 / 4,284 dog-days     none, NAME DIFFERS
    oral chemo, marrow            0 / 7,020 dog-days      0 / 7,020 dog-days     none, NAME DIFFERS
    oral chemo, kidney            0 / 7,020 dog-days      0 / 7,020 dog-days     none, NAME DIFFERS
    oral chemo, bladder           2 / 14,960 dog-days     1 / 7,020 dog-days     1.42x, DIFFERENT SOURCE
    doxorubicin, marrow           0 / 20 dogs (course)    no count, swept 0-0.5  5.48x, 0.046 vs 0.250
    macrophage activator          20 / 40,800 dog-days    0 / 16 dogs (course)   4.09x, 0.227 vs 0.056

FOUR OF THE TEN SHARED ROWS AGREE ONLY AFTER THE NAMES ARE MATCHED BY HAND, and the two largest
disagreements RUN IN OPPOSITE DIRECTIONS, so neither table can be preferred wholesale. The activator
one is the serious one: it is the agent that carries the verdict, the two rows differ in units as
well as in value, and THE AUDIT LAYER HOLDS THE FLATTERING ONE -- 0.056 against the live 0.227 --
which is exactly the histiocyte line's finding that the audit's toxicity grade was attached to the
table no verdict reads.

AND THE AUDIT TABLE DESCRIBES A SUPERSEDED PROGRAMME. It still carries the KINASE PAIR, which
programme D replaced, and it has no row for the vaccine, for chlorambucil or for lomustine's marrow,
all of which the live model consumes. A checker built on a retired programme cannot check the
current one.

A SWEEP OVER PART OF A RANGE IS A CLAIM, NOT A SWEEP. Checked here against each sweep's own stated
range. One real instance: a row with no count is still swept ``rng.uniform(0.0, 0.5)`` in BOTH
tables, and that flat sweep is the method this line formally RETIRED ("a flat sweep over an
unmeasured side-effect rate is generous, not neutral"), replaced by a probit through a Beta(1 of 6)
class-at-MTD anchor. It is inert for the recommended programme, which drops lomustine, but it was
LIVE for the 240-schedule search that chose that programme. Direction: generous to lomustine, which
was dropped anyway, so correcting it only keeps it out more firmly.
"""
from __future__ import annotations

import numpy as np

from . import hsa_horizon as H
from . import hsa_toxicity as T


NAME_MAP = {
    ("eBAT", "circulation"): ("eBAT, one cycle", "circulation (acute hypotension)"),
    ("eBAT", "liver"): ("eBAT, one cycle", "liver"),
    ("doxorubicin", "heart"): ("doxorubicin, 5 doses", "heart"),
    ("lomustine", "liver"): ("lomustine, 3-4 doses", "liver"),
    ("doxorubicin", "marrow"): ("doxorubicin alternating lomustine", "marrow"),
    ("macrophage activator", "inflammation"):
        ("macrophage activator (L-MTP-PE), 8 weeks", "systemic inflammation"),
    ("cyclophosphamide tablets with furosemide", "marrow"): ("low-dose oral chemotherapy", "marrow"),
    ("cyclophosphamide tablets with furosemide", "bladder"): ("low-dose oral chemotherapy", "bladder"),
    ("cyclophosphamide tablets with furosemide", "kidney"):
        ("low-dose oral chemotherapy", "kidney and blood pressure"),
    ("checkpoint antibody", "immune"): ("checkpoint antibody", "immune-mediated"),
}


def shared_rows() -> list[dict]:
    """Every row both tables hold, matched by hand because the names do not match themselves."""
    audit = {(l.agent, l.axis): l for l in T.LOADS}
    out = []
    for live_key, audit_key in NAME_MAP.items():
        live = H.LOADS.get(live_key)
        a = audit.get(audit_key)
        if live is None or a is None:
            continue
        ev, exp, kind, _ = live
        out.append({
            "organ": live_key[1],
            "live": {"events": ev, "exposure": exp, "kind": kind},
            "audit": {"events": a.events, "exposure": a.exposure,
                      "kind": "chronic" if a.chronic else ("unbacked" if not a.backed else "course")},
            "same_numbers": (ev == a.events and exp == a.exposure),
            "same_units": ((kind in ("daily",)) == a.chronic),
            "names_match": live_key == audit_key,
        })
    return out


def disagreement_sizes(n: int = 200_000, seed: int = 7) -> dict:
    """The two rows that differ materially, as the probabilities each table would produce."""
    rng = np.random.default_rng(seed)
    live_act = (1 - np.exp(-rng.gamma(21, 1 / 40800.0, n) * 504)).mean()
    audit_act = rng.beta(1, 17, n).mean()
    live_dox = rng.beta(1, 21, n).mean()
    audit_dox = rng.uniform(0, 0.5, n).mean()
    live_bl = rng.gamma(3, 1 / 14960.0, n).mean()
    audit_bl = rng.gamma(2, 1 / 7020.0, n).mean()
    return {
        "macrophage activator, inflammation": {
            "live": round(float(live_act), 4), "audit_table": round(float(audit_act), 4),
            "ratio": round(float(live_act / audit_act), 2),
            "note": "different UNITS as well as different values, and the AUDIT LAYER HOLDS THE "
                    "FLATTERING ONE, on the agent that carries the verdict."},
        "doxorubicin, marrow": {
            "live": round(float(live_dox), 4), "audit_table": round(float(audit_dox), 4),
            "ratio": round(float(audit_dox / live_dox), 2),
            "note": "the OTHER direction: the live table has a real count in this disease (0 of 20, "
                    "Sorenmo 2004) and the audit table has none and sweeps 0-0.5."},
        "oral chemotherapy, bladder": {
            "live_per_dog_day": f"{live_bl:.3e}", "audit_per_dog_day": f"{audit_bl:.3e}",
            "ratio": round(float(audit_bl / live_bl), 2),
            "note": "same quantity from two DIFFERENT SOURCES (Chan 2016 against Elmslie 2008)."},
    }


THE_AUDIT_TABLE_DESCRIBES_A_SUPERSEDED_PROGRAMME = {
    "only_in_the_audit_table": ["kinase pair / marrow", "kinase pair / kidney and blood pressure"],
    "why_that_matters": "the kinase pair is the regimen programme D REPLACED. A checker built on a "
                        "retired programme cannot check the current one.",
    "only_in_the_live_table": ["lomustine / marrow", "chlorambucil tablets / marrow",
                               "chlorambucil tablets / gut", "vaccine / immune"],
    "why_THAT_matters": "four rows the live gate consumes have no counterpart in the audit table at "
                        "all, including the vaccine, which is in the recommended programme.",
    "the_decision": "NOT unified. Unifying them would change which schedules pass, and the live gate "
                    "is the conservative one on the row that matters. Recorded, named, and held by a "
                    "test that fails if a row is added to one table and not the other.",
}


THE_SWEEP_OVER_PART_OF_A_RANGE = {
    "the_rule": "a sweep over part of a range is a CLAIM, not a sweep. Check every sweep's bounds "
                "against the range its own record states.",
    "checked": "every rng.uniform in hsa_horizon.draw and in both load tables.",
    "the_one_instance": "a row with no count is swept rng.uniform(0.0, 0.5) in BOTH tables. That "
                        "flat sweep is the method this line formally RETIRED -- 'a flat sweep over "
                        "an unmeasured side-effect rate is generous, not neutral' -- and replaced "
                        "with a probit through a Beta(1 of 6) class-at-MTD anchor. The retired "
                        "method is still in the live code path.",
    "its_reach": "inert for the recommended programme, which drops lomustine, but LIVE for the "
                 "240-schedule search that chose that programme.",
    "direction": "generous to lomustine, which was dropped anyway, so honouring the current method "
                 "only keeps it out more firmly. Reported, not rewired, for the same reason as the "
                 "tables: it would change which schedules pass.",
    "the_two_that_are_NOT_instances": "p['brake'] = U(0.52,0.66) x U(0,1) and p['lever'] = "
                                      "U(1.0,1.3) both look like partial sweeps and both are "
                                      "documented in their own records -- the first honours a "
                                      "same-disease negative, the second drops losartan from a "
                                      "1.0-1.4 derivation. A partial sweep WITH ITS REASON IN THE "
                                      "SAME RECORD is the correct form, not the fault.",
}


THE_CLEARANCE_CONTRAST = {
    "histiocyte": "tested against the longest documented dosing duration in that disease, 2 of 24 "
                  "site rows clear and 20 are remissions. Their words: the word remission hides "
                  "eight logs.",
    "spleen": "clears in 0.53-0.75 of the space depending on the growth stratum, with the log "
              "arithmetic matching the clearance share to within a point.",
    "what_the_difference_actually_turns_on": "WHETHER ANYTHING IN THE PROGRAMME IS A NON-RATE "
                                             "EFFECT. This line opens with a splenectomy, which "
                                             "removes about 8.1 logs as an all-or-nothing effect "
                                             "that does not stop when a course stops. A programme "
                                             "built only of rates must out-run growth for long "
                                             "enough to cover the whole burden inside a toxicity "
                                             "budget that forces it to stop, and that is the "
                                             "arithmetic that leaves 20 of 24 rows in remission. It "
                                             "is not that one disease is more tractable; it is that "
                                             "one of them has an operation.",
    "the_consequence_for_both": "where no non-rate effect exists, look for one -- a resection, an "
                                "ablation, a compartment deletion -- before looking for a stronger "
                                "drug. Where one exists, say so on the face of the verdict, because "
                                "it is doing most of the work.",
}


def audit() -> dict:
    rows = shared_rows()
    return {
        "shared_rows": len(rows),
        "rows_whose_names_match_themselves": sum(1 for r in rows if r["names_match"]),
        "rows_with_the_same_numbers": sum(1 for r in rows if r["same_numbers"]),
        "rows_disagreeing_in_units": [r["organ"] for r in rows if not r["same_units"]],
        "largest_disagreement": "doxorubicin marrow, 5.48x, with the activator at 4.09x in the "
                                "opposite direction",
        "audit_table_rows_for_a_retired_programme":
            THE_AUDIT_TABLE_DESCRIBES_A_SUPERSEDED_PROGRAMME["only_in_the_audit_table"],
        "partial_sweeps_without_a_stated_reason": 1,
    }
