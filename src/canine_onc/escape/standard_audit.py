"""Grade load-bearing claims against the stated bar, and name what actually fails.

Mirrors the reference branch's ``standard_audit.py`` (rule 11): the answer to
"is it covered / what is still open" is produced by *running* an audit over the
claims, not by listing absences from memory. Two functions carry the verdict:

* :func:`failing` -- the claims that genuinely fail the bar: bare ``ASSUMED`` or
  ``CONTRADICTED`` and load-bearing. These are the only real gaps.
* :func:`wrongly_reported_as_gaps` -- claims that MEET the bar (``MEASURED`` /
  ``TRANSFERRED`` / ``DERIVED``) yet keep being re-listed as open because they
  are "not demonstrated in dogs". Under the stated bar they are closed; naming
  them here stops the re-litigation.

An item appearing in :func:`wrongly_reported_as_gaps` may not be presented as
open under any softened phrasing ("never measured in this tumour", "rests on an
unmeasured combination"): those are re-grades against demonstration.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim

__all__ = ["audit_claims", "failing", "wrongly_reported_as_gaps"]


def failing(claims: list[Claim]) -> list[Claim]:
    """Claims that fail the bar: load-bearing and ASSUMED/CONTRADICTED."""
    return [c for c in claims if c.is_open]


def wrongly_reported_as_gaps(claims: list[Claim]) -> list[Claim]:
    """Claims that meet the bar but are tagged as historically re-listed gaps.

    A claim opts in by carrying the tag ``"often_misreported"`` AND meeting the
    bar. Carrying the tag while actually failing the bar is a contradiction and
    is surfaced by :func:`audit_claims` rather than hidden here.
    """
    out = []
    for c in claims:
        if "often_misreported" in c.tags and not c.is_open:
            out.append(c)
    return out


def audit_claims(claims: list[Claim]) -> dict:
    """Full audit: what fails, what is wrongly re-listed, and any inconsistency."""
    fails = failing(claims)
    misreported = wrongly_reported_as_gaps(claims)
    # a claim tagged often_misreported that ALSO fails the bar is inconsistent:
    # it cannot be both "wrongly called a gap" and genuinely open.
    inconsistent = [c for c in claims if "often_misreported" in c.tags and c.is_open]
    return {
        "n_claims": len(claims),
        "failing": [
            {"name": c.name, "grade": c.provenance.grade.name, "source": c.provenance.source}
            for c in fails
        ],
        "wrongly_reported_as_gaps": [
            {"name": c.name, "grade": c.provenance.grade.name} for c in misreported
        ],
        "inconsistent_tags": [c.name for c in inconsistent],
        "all_load_bearing_meet_bar": not fails,
    }
