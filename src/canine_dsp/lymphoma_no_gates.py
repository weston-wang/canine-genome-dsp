"""Section M.52. Nothing in this line may defer a decision to a measurement being taken.

Two things forced this module, and both are about HOW a guard fails rather than about a number.

1. The routes table -- the code that generates the PUBLISHED verdict table -- still labelled three CAR-T rows
   "gated on a test" for hours after section M.46 had replaced every one of those gates with a stated prior and a
   sweep. The prose retired the gate; the record kept the gated label. A prose section can retire a gate while the
   code goes on stating it, and only generating the page FROM the code exposes that.

2. On another line the same check found eight places rather than none, and the module that had written the
   replacement ALSO carried a claim that the line had been searched for exactly that wording. The search had run;
   the edit had not. So the rule this module is built on: **a record cannot be audited against the intention of the
   pass that wrote it**, and an audit written in the same pass as the fix is worth very little. This one therefore
   reads the records, not the prose, and it is written so that it CAN fail -- `positive_controls()` feeds it the
   wordings actually found on the other lines and requires that each is caught.

What counts as a violation, and what does not:

- A VIOLATION is a record that makes a verdict wait on a measurement: "gated on a test", "a biopsy would settle
  it", "a canine study would settle it", "the number that would settle it has not been measured", "decidable once
  X is measured".
- NOT a violation is a provenance note saying a figure was searched for and not found, where a transfer or a
  derivation is written beside it and the value is used. Rule 11 is explicit that absence of a measurement is not
  an open gap, and this line carries many such notes deliberately.
- NOT a violation is gating on a COMPUTED constraint. A dose gated on the organ budget, a programme gated on the
  net-survival comparison, an agent gated on its own posterior -- that is the model doing its job, and the whole
  point of sections M.41 and M.47 was to make those gates bite.
"""
from __future__ import annotations

import re

#: Wordings that defer a decision to a measurement. Kept as one pattern so the positive controls exercise the same
#: object the audit uses; a guard with its own private copy of the pattern is not a guard.
DEFERS_TO_A_MEASUREMENT = re.compile(
    r"gated on a test|would settle (?:it|this|that|the question)|settles the (?:shared |)unknown|"
    r"a (?:canine |)(?:study|trial|biopsy|stain|assay|scan) would|"
    r"(?:has |have |)not been measured|never been measured|"
    r"decidable once|once (?:it is |)measured|if (?:it is |)measured|needs to be measured|must be measured|"
    r"requires? (?:a )?(?:test|assay|stain|biopsy|scan) (?:to|before)|"
    r"no kill rate is derived|pending (?:a |an |)(?:test|assay|measurement|study)",
    re.I,
)

#: Wordings that look like the above and are NOT violations: the model gating on something it COMPUTES.
COMPUTED_GATE = re.compile(
    r"organ budget|toxicity budget|net survival|standard of care|posterior|chance.constrained|shadow price|"
    r"rule of three|death (?:cap|ledger|probability)|margin|reachab", re.I)


def _records():
    """Every structured record this line decides from: the agents of every pool, and the escapes."""
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import CNS, SYSTEMIC
    from . import lymphoma_unknowns_mc as M

    out = []
    seen = set()
    for ip in ("B", "T"):
        for comp in (SYSTEMIC, CNS):
            for a in G.grounded_agents(comp, ip):
                if a.name in seen:
                    continue
                seen.add(a.name)
                out.append(("agent", a.name, a))
        for e in M.J._escapes(ip):
            if e.name in seen:
                continue
            seen.add(e.name)
            out.append(("escape", e.name, e))
    return out


def violations() -> list:
    """Records that defer a decision to a measurement. Empty is the only acceptable answer."""
    from . import lymphoma_routes as RT
    from . import lymphoma_sustained as S

    live = {n for names in S.REPORTED_PROGRAMME.values() for n in names}
    bad = []
    for kind, name, obj in _records():
        for field in (f for f in dir(obj) if not f.startswith("_")):
            v = getattr(obj, field, None)
            if isinstance(v, str) and DEFERS_TO_A_MEASUREMENT.search(v) and not COMPUTED_GATE.search(v):
                bad.append({"kind": kind, "name": name, "field": field, "text": v,
                            "in_the_reported_programme": name in live})
    # The routes table's own condition rows, which is where the stale labels actually were.
    for key, (label, why) in RT._gates().items():
        if DEFERS_TO_A_MEASUREMENT.search(label):
            bad.append({"kind": "routes-table label", "name": key, "field": "label", "text": label,
                        "in_the_reported_programme": key in {n.split(" (")[0].split(" [")[0] for n in live}})
    return bad


def positive_controls() -> dict:
    """Does the guard catch the wordings that were actually found elsewhere? A guard that cannot fail is not a guard.

    The first three are the ones another line found; the fourth is this line's own, the label that survived M.46."""
    must_catch = (
        "a biopsy would settle it",
        "a canine study would settle the question",
        "the number that would settle it has not been measured",
        "gated on a test",
        "decidable once the antigen is measured",
    )
    must_not_catch = (
        "canine P-gp substrate status NOT FOUND; transferred from the human drug as a floor",
        "prevalence not found, so the rate is carried as a prior over 0.05-0.30 and swept",
        "the dose is gated on the organ budget, which binds at 1.0 after de-rating",
        "the programme is gated on net survival against standard of care at every horizon",
    )
    return {
        "caught": {t: bool(DEFERS_TO_A_MEASUREMENT.search(t) and not COMPUTED_GATE.search(t)) for t in must_catch},
        "correctly_ignored": {t: not (DEFERS_TO_A_MEASUREMENT.search(t) and not COMPUTED_GATE.search(t))
                              for t in must_not_catch},
    }
