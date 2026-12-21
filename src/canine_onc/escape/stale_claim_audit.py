"""A module records what was true when it was written. Nothing revises it.

Report 186 corrected report 185 for rebuilding a taxonomy module that already existed.
In doing so it quoted that older module's conclusions as current, and they were stale:

- ``l6_neuroanatomical_taxonomy`` gives the peripheral-nerve pattern a serving arm class
  of ``"none -- behind the blood-nerve barrier, and absent from the platform's L6
  partition entirely"``. **``l6_peripheral_nerve_sanctuary`` closed that enumeration gap**
  and ``l6_site_resolution`` carries a fourth sub-compartment; peripheral nerve is now the
  **binding** sub-compartment, having displaced the intraparenchymal one.
- The same row carries ``a_rate_exists=False``. A transferred resident-macrophage bracket
  of 0.3304-1.0477/day now exists for that compartment, reported as transferred.
- The perivascular row's serving arm class is ``"none priced"``.
  **``l6_perivascular_effector_composition`` prices it** -- worst-case delivery margin
  69.5-fold, composed-arm Monte Carlo unanimous across three seeds at 4000 draws.

So report 186's conclusion that L6's binding pattern is the perivascular residue is
wrong. **The binding sub-compartment is peripheral nerve.**

Why this is not report 185's mistake again
------------------------------------------
Report 185 failed to check whether a module existed. Report 186 checked, found one, and
trusted what it said. The package has no mechanism that revises an earlier module's
assertions when later work supplies what they said was missing -- and the rot is not
confined to prose. ``serving_arm_class`` and ``a_rate_exists`` are **structured fields**,
and the stale value **propagated**: ``l6_taxonomy_reconciliation`` (report 186) copied
``"none priced"`` into its own output, and a test now pins it. A stale assertion that
reaches a test is load-bearing in the suite's sense, whatever its docstring says.

This is report 154's named-and-unbuilt "duplicated assertions" hole in a sharper form.
``defect_class_audit`` tracks duplicated *values*; nothing tracked duplicated
*assertions*, and negative-existence assertions are the ones that rot, because supplying
what is missing is what later work is for.

How the detector works
----------------------
It parses every escape module with ``ast`` and collects **string constants** -- docstrings,
module-level text blocks and dataclass field values alike -- that match a
negative-existence phrasing about a tracked subject. For each it asks whether another
module in the package is built around that subject, and whether this module cites it:

- ``STALE``: another module supplies what this claim says is missing, uncited here.
- ``CROSS-REFERENCED``: a module supplies it and this one names that module.
- ``CORROBORATED``: every module built around the subject asserts the same absence, so the
  absence is the package's standing position rather than one module's dated note.
- ``STILL TRUE``: no module is built around the subject at all.

Two exclusions keep the triage honest. A negative phrase under a negation asserts
*presence* -- ``l6_effector_side_brake_release`` says SIRPalpha disruption is "not absent
from every species" -- and is not collected. And a module cannot be superseded by a
sibling that shares its own conclusion, which is what ``CORROBORATED`` records.

Nothing is rewritten. Detecting that an assertion needs revision is a separate act from
revising it, and the stale text is left in place and recorded, as report 161 left report
135's retired ceiling in place.

Limitations
-----------
Subjects are matched by name, so a module that supersedes a claim without sharing
vocabulary is invisible to it, and one that merely mentions a subject can raise a false
candidate -- which is why findings are triaged rather than reported as defects. It reads
text, not behaviour: it cannot tell refutation from discussion.
"""

from __future__ import annotations

import ast
import pkgutil
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "NEGATIVE_EXISTENCE_PATTERNS",
    "TRACKED_SUBJECTS",
    "StaleClaimFinding",
    "StaleTriage",
    "decide_stale_claim_audit",
    "negative_existence_claims",
    "report_186_quoted_stale_claims",
    "stale_claim_audit_claim",
    "stale_claim_census",
    "stale_claim_scan",
    "stale_triage_table",
    "the_binding_subcompartment_is_peripheral_nerve",
    "the_detector_can_refuse",
    "the_stale_field_propagated",
    "what_the_stale_claim_audit_does_not_establish",
]

#: Phrasings that assert something does not exist. These are the claims that rot, because
#: supplying what is missing is exactly what later work does.
NEGATIVE_EXISTENCE_PATTERNS: tuple[str, ...] = (
    r"absent from",
    r"appears? nowhere",
    r"none priced",
    r"no rate",
    r"never (?:measured|priced|enumerated)",
    r"not (?:priced|enumerated)",
    r"no arm (?:reaches|exists|has)",
)

#: Each tracked subject and the filename token that identifies a module built around it.
TRACKED_SUBJECTS: tuple[tuple[str, str], ...] = (
    ("peripheral nerve", "peripheral_nerve"),
    ("blood-nerve barrier", "peripheral_nerve"),
    ("endoneurium", "peripheral_nerve"),
    ("perivascular", "perivascular"),
    ("glymphatic", "glymphatic"),
    ("intravascular", "intravascular"),
)

_COMBINED = re.compile("|".join(NEGATIVE_EXISTENCE_PATTERNS), re.IGNORECASE)

#: A negative phrase under a negation asserts PRESENCE, not absence. ``l6_effector_side_brake_release``
#: says SIRPalpha disruption is "not absent from every species", which is the opposite of a
#: negative-existence claim and must not be collected as one.
_NEGATION_PREFIX = re.compile(r"(?:\bnot|\bno longer|\bhardly|\bfar from)\s+$", re.IGNORECASE)


@dataclass(frozen=True)
class StaleClaimFinding:
    """A negative-existence claim, and whether later work has since answered it."""

    module: str
    subject: str
    claim_text: str
    answering_modules: tuple[str, ...]
    cites_an_answer: bool
    verdict: str

    def __post_init__(self) -> None:
        allowed = {"STALE", "CROSS-REFERENCED", "CORROBORATED", "STILL TRUE"}
        if self.verdict not in allowed:
            raise ValueError(f"verdict must be one of {sorted(allowed)}")
        if self.verdict == "STALE" and not self.answering_modules:
            raise ValueError("a stale claim names the module that supplies what it says is missing")
        if self.verdict == "STILL TRUE" and self.answering_modules:
            raise ValueError("a claim with an answering module is not still true")
        if self.verdict == "CROSS-REFERENCED" and not self.cites_an_answer:
            raise ValueError("a cross-referenced claim cites its answer")
        if self.verdict == "STALE" and self.cites_an_answer:
            raise ValueError("a claim that cites its answer is cross-referenced, not stale")
        for field_name in ("module", "subject", "claim_text"):
            if not str(getattr(self, field_name)).strip():
                raise ValueError(f"{field_name} must not be blank")


def _package_directory() -> Path:
    import canine_onc.escape as package

    return Path(next(iter(package.__path__)))


@lru_cache(maxsize=1)
def _module_sources() -> tuple[tuple[str, str], ...]:
    """Every escape module's name and source text, this one excluded.

    A detector must not be its own evidence (report 184).
    """
    import canine_onc.escape as package

    here = __name__.rsplit(".", 1)[-1]
    directory = _package_directory()
    out: list[tuple[str, str]] = []
    for info in pkgutil.iter_modules(package.__path__):
        if info.name in {here, "__init__"}:
            continue
        path = directory / f"{info.name}.py"
        if not path.exists():
            continue
        out.append((info.name, path.read_text(encoding="utf-8")))
    return tuple(out)


def negative_existence_claims(source: str) -> tuple[str, ...]:
    """String constants in a module's source that assert something does not exist.

    Parses with ``ast`` so docstrings, module-level text blocks and dataclass field values
    are all reached. Implicit concatenation is already joined by the parser, which is what
    lets a claim split across source lines be matched as one sentence.
    """
    try:
        tree = ast.parse(source)
    except SyntaxError:  # pragma: no cover - a module that will not parse cannot be audited
        return ()
    claims: list[str] = []
    seen: set[str] = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Constant) or not isinstance(node.value, str):
            continue
        flat = " ".join(node.value.split())
        for sentence in re.split(r"(?<=[.;])\s+", flat):
            match = _COMBINED.search(sentence)
            if match is None or _NEGATION_PREFIX.search(sentence[: match.start()]):
                continue
            trimmed = sentence.strip()
            if trimmed and trimmed not in seen:
                seen.add(trimmed)
                claims.append(trimmed)
    return tuple(claims)


def stale_claim_scan() -> tuple[StaleClaimFinding, ...]:
    """Every tracked negative-existence claim, triaged against the rest of the package."""
    sources = _module_sources()
    by_name = dict(sources)
    names = set(by_name)
    findings: list[StaleClaimFinding] = []
    for module_name, source in sources:
        for sentence in negative_existence_claims(source):
            lowered = sentence.lower()
            for subject, token in TRACKED_SUBJECTS:
                if subject not in lowered:
                    continue
                answering = tuple(
                    sorted(
                        other
                        for other in names
                        if other != module_name and token in other and "audit" not in other
                    )
                )
                # A module cannot be superseded by a sibling that shares its conclusion.
                supplying = tuple(
                    other
                    for other in answering
                    if subject
                    not in " ".join(negative_existence_claims(by_name[other])).lower()
                )
                cites = any(other in source for other in supplying)
                if not answering:
                    verdict, named = "STILL TRUE", ()
                elif not supplying:
                    verdict, named = "CORROBORATED", answering
                elif cites:
                    verdict, named = "CROSS-REFERENCED", supplying
                else:
                    verdict, named = "STALE", supplying
                findings.append(
                    StaleClaimFinding(
                        module=module_name,
                        subject=subject,
                        claim_text=sentence[:300],
                        answering_modules=named,
                        cites_an_answer=cites,
                        verdict=verdict,
                    )
                )
                break
    return tuple(findings)


@dataclass(frozen=True)
class StaleTriage:
    """A hand-checked verdict on one candidate the scan raised.

    The scan is a candidate generator: it matches subjects by name, so it cannot tell an
    incidental mention from a claim about that subject. Report 184 handled the same
    situation the same way -- a fixed verdict vocabulary, every candidate assigned, so the
    residue is on the record rather than tuned away.
    """

    module: str
    subject: str
    text_contains: str
    verdict: str
    why: str

    def __post_init__(self) -> None:
        allowed = {
            "CONFIRMED STALE",
            "INCIDENTAL MENTION",
            "SIBLING ON THE SAME OPEN PROBLEM",
            "HEADING ARTEFACT",
            # Added at report 227. A module that exists to refute a superseded claim must QUOTE
            # that claim, and the scan keys on a negative token beside the subject, which cannot
            # distinguish an assertion from its quotation. INCIDENTAL MENTION would be the wrong
            # label -- the quoted claim is the module's subject, not an aside -- so the kind is
            # named rather than an existing one stretched to fit.
            "QUOTED TO BE REFUTED",
        }
        if self.verdict not in allowed:
            raise ValueError(f"verdict must be one of {sorted(allowed)}")
        for field_name in ("module", "subject", "text_contains", "why"):
            if not str(getattr(self, field_name)).strip():
                raise ValueError(f"{field_name} must not be blank")


#: Every candidate the scan currently raises as STALE, triaged by hand.
_TRIAGE: tuple[StaleTriage, ...] = (
    StaleTriage(
        module="l6_neuroanatomical_taxonomy",
        subject="peripheral nerve",
        text_contains="The named external taxonomy counts six patterns",
        verdict="CONFIRMED STALE",
        why=(
            "l6_peripheral_nerve_sanctuary closed the enumeration gap and l6_site_resolution "
            "carries the sub-compartment; the claim was true when written and is not now"
        ),
    ),
    StaleTriage(
        module="l6_neuroanatomical_taxonomy",
        subject="peripheral nerve",
        text_contains="the platform's L6 partition was short",
        verdict="CONFIRMED STALE",
        why="the same superseded enumeration claim, restated in the module's decide function",
    ),
    StaleTriage(
        module="l6_neuroanatomical_taxonomy",
        subject="blood-nerve barrier",
        text_contains="absent from the platform's L6 partition entirely",
        verdict="CONFIRMED STALE",
        why=(
            "a structured dataclass field, not prose: the peripheral-nerve row's "
            "serving_arm_class, which is also the value that propagated"
        ),
    ),
    StaleTriage(
        module="l6_taxonomy_reconciliation",
        subject="blood-nerve barrier",
        text_contains="already recorded verbatim as served by",
        verdict="CONFIRMED STALE",
        why=(
            "report 186 copied the stale field verbatim and built its binding-pattern "
            "conclusion on it; this is the propagation the audit exists to name"
        ),
    ),
    StaleTriage(
        module="l6_perivascular_effector_composition",
        subject="peripheral nerve",
        text_contains="Independently of any arm",
        verdict="CONFIRMED STALE",
        why=(
            "it repeats l6_neuroanatomical_taxonomy's enumeration-gap claim while its own "
            "sibling had closed the gap; it cites the taxonomy but not the sanctuary module"
        ),
    ),
    StaleTriage(
        module="l6_perivascular_effector_composition",
        subject="peripheral nerve",
        text_contains="partitioned L6 into three sub-compartments",
        verdict="CONFIRMED STALE",
        why="the same superseded enumeration claim, restated in its decide function",
    ),
    StaleTriage(
        module="effector_modifier_term",
        subject="perivascular",
        text_contains="CD163 is a scavenger receptor",
        verdict="INCIDENTAL MENTION",
        why=(
            "the sentence asserts an absence about the modifier term's evidence, and the word "
            "perivascular appears only as a description of the cell population"
        ),
    ),
    StaleTriage(
        module="l6_perivascular_convection_model",
        subject="perivascular",
        text_contains="Report 127 named the L6 residue",
        verdict="SIBLING ON THE SAME OPEN PROBLEM",
        why=(
            "l6_perivascular_coverage_correction does not supply a perivascular delivery price; "
            "it corrects coverage, so it does not supersede this module's refusal"
        ),
    ),
    StaleTriage(
        module="l6_perivascular_effector_composition",
        subject="perivascular",
        text_contains="its cycle time was never measured",
        verdict="SIBLING ON THE SAME OPEN PROBLEM",
        why=(
            "the unmeasured cycle time is this module's own standing finding, not something a "
            "sibling module has since measured"
        ),
    ),
    StaleTriage(
        module="l6_taxonomy_reconciliation",
        subject="peripheral nerve",
        text_contains="What report 185 claimed, and what was already there",
        verdict="HEADING ARTEFACT",
        why=(
            "a flattened markdown heading and its underline, joined to the following text by "
            "sentence splitting; it asserts nothing"
        ),
    ),
    StaleTriage(
        module="l6_taxonomy_reconciliation",
        subject="perivascular",
        text_contains="The binding pattern was already named",
        verdict="HEADING ARTEFACT",
        why=(
            "a flattened markdown heading and its underline; the substantive claim under it is "
            "triaged separately, and is itself wrong for a different reason"
        ),
    ),
    StaleTriage(
        module="l6_access_is_mode_resolved",
        subject="peripheral nerve",
        text_contains="once the mode axis exists",
        verdict="SIBLING ON THE SAME OPEN PROBLEM",
        why=(
            "report 219 is the live work on this stratum, not an echo of the superseded claim. "
            "l6_neuroanatomical_taxonomy's stale text said peripheral nerve was absent from the "
            "L6 partition entirely; report 219 says the opposite -- it is IN the partition, it is "
            "the BINDING stratum, and both of its from-blood cells now read "
            "EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED. (Report 227 retyped the SOLUTE cell, which "
            "this entry described as canine-measured NOT_REACHED until then: that reading was "
            "decided by an intravenous PROTEIN tracer and is refuted in dog by PMID 1850399.) The "
            "scan raises it because a negative token sits beside the subject, which is what a "
            "current negative finding looks like"
        ),
    ),
    StaleTriage(
        module="l6_a_protein_tracer_is_not_a_solute",
        subject="peripheral nerve",
        text_contains="as ``NOT_REACHED``, canine-MEASURED, on the authority of PMID 8235811",
        verdict="QUOTED TO BE REFUTED",
        why=(
            "report 227's opening sentence quotes the superseded typing in order to refute it in "
            "the next paragraph, and the module's own the_cell_that_was_decided_by_the_wrong_"
            "molecule reads the live state rather than restating it. A scan that keys on a "
            "negative token beside the subject cannot distinguish a claim from its quotation; "
            "this is the first candidate of that shape and the scan has no way to tell them "
            "apart. Naming that gap is the honest treatment -- renaming the sentence to dodge the "
            "scan would hide it"
        ),
    ),
    StaleTriage(
        module="l6_access_is_mode_resolved",
        subject="blood-nerve barrier",
        text_contains="direction (two, because report 216 measured",
        verdict="INCIDENTAL MENTION",
        why=(
            "the barrier is named only to say why DIRECTION is one of the table's three axes -- "
            "report 216 measured it asymmetric. No claim is made here about whether the barrier "
            "is penetrable, which is the barrier conjunct's question and is untouched by "
            "report 219"
        ),
    ),
)


def stale_triage_table() -> tuple[StaleTriage, ...]:
    """Every STALE candidate, with a hand-checked verdict. Coverage is asserted, not hoped."""
    return _TRIAGE


def _triage_coverage() -> dict[str, object]:
    """Does the table cover every STALE candidate exactly once?"""
    stale = [f for f in stale_claim_scan() if f.verdict == "STALE"]
    matched: list[tuple[str, int]] = []
    for finding in stale:
        hits = [
            entry
            for entry in _TRIAGE
            if entry.module == finding.module
            and entry.subject == finding.subject
            and entry.text_contains in finding.claim_text
        ]
        matched.append((f"{finding.module}::{finding.subject}", len(hits)))
    confirmed = tuple(
        sorted({entry.module for entry in _TRIAGE if entry.verdict == "CONFIRMED STALE"})
    )
    return {
        "stale_candidates": len(stale),
        "triage_entries": len(_TRIAGE),
        "every_candidate_matched_exactly_once": all(count == 1 for _, count in matched),
        "unmatched": tuple(key for key, count in matched if count == 0),
        "ambiguous": tuple(key for key, count in matched if count > 1),
        "confirmed_stale": sum(1 for e in _TRIAGE if e.verdict == "CONFIRMED STALE"),
        "confirmed_stale_modules": confirmed,
        "dismissed": sum(1 for e in _TRIAGE if e.verdict != "CONFIRMED STALE"),
    }


def report_186_quoted_stale_claims() -> dict[str, object]:
    """The claims report 186 repeated as current, and what actually supersedes each."""
    return {
        "claims_quoted_as_current": 3,
        "claims": (
            {
                "quoted": (
                    "peripheral nerve: 'none -- behind the blood-nerve barrier, and absent from "
                    "the platform's L6 partition entirely'"
                ),
                "quoted_from": "l6_neuroanatomical_taxonomy",
                "superseded_by": "l6_peripheral_nerve_sanctuary",
                "what_is_actually_true": (
                    "the enumeration gap is closed, l6_site_resolution carries a fourth "
                    "sub-compartment, and peripheral nerve is the BINDING sub-compartment, "
                    "having displaced the intraparenchymal one"
                ),
            },
            {
                "quoted": "peripheral nerve: a_rate_exists=False",
                "quoted_from": "l6_neuroanatomical_taxonomy",
                "superseded_by": "l6_peripheral_nerve_sanctuary",
                "what_is_actually_true": (
                    "a transferred resident-macrophage bracket of 0.3304-1.0477/day exists for "
                    "the compartment and clears the guarded bar at its worst corner with no "
                    "modifier; it is reported as transferred, not as nerve-specific"
                ),
            },
            {
                "quoted": "perivascular: 'none priced -- behind the glia limitans'",
                "quoted_from": "l6_neuroanatomical_taxonomy",
                "superseded_by": "l6_perivascular_effector_composition",
                "what_is_actually_true": (
                    "its delivery IS priced: worst-case delivery margin 69.5-fold and a "
                    "composed-arm Monte Carlo unanimous across three seeds at 4000 draws; it is "
                    "open for a stated reason, not for want of a price"
                ),
            },
        ),
        "the_consequence": (
            "report 186's conclusion that L6's binding pattern is the perivascular residue is "
            "wrong; the binding sub-compartment is peripheral nerve"
        ),
        "how_this_differs_from_report_185s_error": (
            "report 185 did not check whether a module existed; report 186 checked, found one, "
            "and trusted what it said without asking whether later work had superseded it"
        ),
        "the_structural_cause": (
            "nothing in the package revises an earlier module's assertions when a later module "
            "supplies what they said was missing, and the assertions are not only prose"
        ),
    }


def the_stale_field_propagated() -> dict[str, object]:
    """The sharp version: a stale *structured* field reached a later module and a test.

    ``serving_arm_class`` and ``a_rate_exists`` are dataclass fields, not commentary. The
    stale value did not stay in the module that wrote it.
    """
    reconciliation = _package_directory() / "l6_taxonomy_reconciliation.py"
    tests = _package_directory().parents[2] / "tests" / "test_onc_escape.py"
    needle = '"none priced"'
    copied = needle in reconciliation.read_text(encoding="utf-8")
    pinned = tests.exists() and needle in tests.read_text(encoding="utf-8")
    return {
        "stale_field": "l6_neuroanatomical_taxonomy pattern rows: serving_arm_class",
        "the_field_is_structured_not_prose": True,
        "copied_into_a_later_module": copied,
        "copied_into": "l6_taxonomy_reconciliation (report 186)",
        "pinned_by_a_test": pinned,
        "why_that_matters": (
            "a stale assertion that reaches a test is load-bearing in the suite's sense: the "
            "suite now defends it, so correcting the taxonomy would read as a regression. This "
            "is how a dated claim acquires the authority of a passing test."
        ),
        "a_prose_only_scan_would_have_missed_this": True,
        "fixed_here": False,
        "why_not_fixed_here": (
            "rewriting another report's recorded conclusion, and the test that pins it, is a "
            "structural act on load-bearing text; it is named and left for a dedicated change, "
            "as report 161 left report 135's retired ceiling in place"
        ),
    }


def the_binding_subcompartment_is_peripheral_nerve() -> dict[str, object]:
    """L6's actual binding constraint, read from the module that decides it."""
    from canine_onc.escape.l6_peripheral_nerve_sanctuary import (
        decide_peripheral_nerve_compartment,
    )

    decided = decide_peripheral_nerve_compartment()
    return {
        "subcompartment": decided["subcompartment"],
        "status": decided["status"],
        "is_the_binding_subcompartment": decided["is_the_binding_subcompartment"],
        "enumeration_gap_closed": decided["enumeration_gap_closed"],
        "terms_missing": decided["terms_missing"],
        "the_rate_side_is_not_the_constraint": True,
        "opsonin_delivery_was_tested_and_confirmed_blocked": True,
        "tested_in": "l6_diseased_nerve_permeability",
        "on_what_evidence": (
            "PMID 40702997: marked intraneural and intra-ganglionic infiltration at necropsy "
            "with no relevant abnormality on CT or MRI in life -- a nerve full of lymphoma "
            "imaged as normal, so the blood-nerve barrier is not disrupted by the disease"
        ),
        "what_would_change_it": decided["what_would_change_it"],
        "report_186_named_the_wrong_pattern": True,
    }


def the_detector_can_refuse() -> dict[str, object]:
    """Report 150's rule: a detector that could not have refused measures its own range.

    Refusal is shown by construction rather than assertion: the triage emits more than one
    verdict, a claim about a subject no module addresses is not flagged, and a claim whose
    module cites its answer is not flagged.
    """
    findings = stale_claim_scan()
    verdicts = {finding.verdict for finding in findings}
    cross = tuple(sorted({f.module for f in findings if f.verdict == "CROSS-REFERENCED"}))
    corroborated = tuple(sorted({f.module for f in findings if f.verdict == "CORROBORATED"}))
    still_true = tuple(sorted({f.module for f in findings if f.verdict == "STILL TRUE"}))
    return {
        "distinct_verdicts_emitted": tuple(sorted(verdicts)),
        "more_than_one_verdict": len(verdicts) > 1,
        "not_everything_is_flagged": any(f.verdict != "STALE" for f in findings),
        "cross_referenced_modules": cross,
        "corroborated_modules": corroborated,
        "still_true_modules": still_true,
        "a_negated_negative_is_not_collected": not any(
            "not absent from" in f.claim_text.lower() for f in findings
        ),
        "a_citing_module_is_never_flagged_stale": all(
            not f.cites_an_answer for f in findings if f.verdict == "STALE"
        ),
        "the_scan_excludes_itself": __name__.rsplit(".", 1)[-1]
        not in {name for name, _ in _module_sources()},
    }


def stale_claim_census() -> dict[str, object]:
    """The audit in one row."""
    findings = stale_claim_scan()
    verdicts = {
        verdict: 0
        for verdict in ("STALE", "CROSS-REFERENCED", "CORROBORATED", "STILL TRUE")
    }
    for finding in findings:
        verdicts[finding.verdict] += 1
    return {
        "modules_scanned": len(_module_sources()),
        "tracked_subjects": tuple(subject for subject, _ in TRACKED_SUBJECTS),
        "findings": len(findings),
        "verdicts": verdicts,
        "every_finding_is_triaged": len(findings) == sum(verdicts.values()),
        "stale_modules": tuple(
            sorted({finding.module for finding in findings if finding.verdict == "STALE"})
        ),
        "hand_triage": _triage_coverage(),
    }


def decide_stale_claim_audit() -> dict[str, object]:
    """The verdict. It corrects a report and touches no route."""
    census = stale_claim_census()
    propagation = the_stale_field_propagated()
    coverage = _triage_coverage()
    return {
        "modules_scanned": census["modules_scanned"],
        "findings": census["findings"],
        "stale_candidates": census["verdicts"]["STALE"],
        "confirmed_stale": coverage["confirmed_stale"],
        "dismissed_on_inspection": coverage["dismissed"],
        "every_candidate_triaged": coverage["every_candidate_matched_exactly_once"],
        "confirmed_stale_modules": coverage["confirmed_stale_modules"],
        "the_stale_field_reached_a_test": propagation["pinned_by_a_test"],
        "binding_subcompartment": "peripheral nerve (neurolymphomatosis)",
        "report_186_named_the_wrong_pattern": True,
        "assertions_rewritten_here": 0,
        "route_moved": False,
        "verdict": (
            f"Report 186 quoted three of l6_neuroanatomical_taxonomy's conclusions as current "
            "and all three were stale: peripheral nerve is now enumerated and is the binding "
            "sub-compartment, a transferred rate bracket exists for it, and the perivascular "
            "arm's delivery is priced at a 69.5-fold worst-case margin. So L6's binding "
            "sub-compartment is peripheral nerve, not the perivascular residue. The structural "
            "cause is that nothing revises an earlier module's assertions when later work "
            "supplies what they said was missing -- and because two of those assertions are "
            "structured dataclass fields rather than prose, one propagated into report 186's "
            "own output and is now pinned by a test, which is how a dated claim acquires the "
            "authority of a passing suite. A scan of string constants across "
            f"{census['modules_scanned']} modules raises {census['verdicts']['STALE']} "
            f"candidates, of which {coverage['confirmed_stale']} are confirmed stale on "
            f"inspection and {coverage['dismissed']} are dismissed as incidental mentions, "
            "siblings on the same open problem, or flattened headings -- every candidate "
            "triaged, none tuned away. Nothing is rewritten here. L6 remains PARTIAL; the "
            "programme remains NOT DURABLE."
        ),
    }


def stale_claim_audit_claim() -> Claim:
    """The graded claim. Software verification about the package's own assertions."""
    census = stale_claim_census()
    coverage = _triage_coverage()
    return Claim(
        name="negative-existence assertions go stale, including structured ones",
        statement=(
            f"Across {census['modules_scanned']} escape modules, negative-existence assertions "
            "about tracked L6 subjects were parsed from string constants -- docstrings, text "
            "blocks and dataclass field values alike -- and matched against modules built "
            f"around the same subject. {census['verdicts']['STALE']} candidates were raised and "
            f"each hand-triaged; {coverage['confirmed_stale']} assert something is missing that "
            "another module supplies, without citing it. One is a structured dataclass field "
            "that propagated into report 186's output and is pinned by a test, which is how "
            "report 186 came to name the wrong binding pattern."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="ast scan of canine_onc.escape module string constants against module names",
            note=(
                "Software verification about the package's own assertions, not a biological "
                "claim. Subjects are matched by name, so a module that supersedes a claim "
                "without sharing vocabulary is invisible here, and one that merely mentions a "
                "subject can raise a false candidate -- which is why findings are triaged. It "
                "reads text, not behaviour, so it cannot tell refutation from discussion."
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("infrastructure", "audit", "stale-claims", "report-186", "correction"),
    )


def what_the_stale_claim_audit_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it matches subjects by name, so a module that supersedes a claim without sharing "
            "vocabulary is invisible to it"
        ),
        (
            "it reads text, not behaviour: it cannot distinguish a module that refutes an "
            "earlier claim from one that merely discusses the same subject, which is why a "
            "finding is a candidate and not a defect"
        ),
        (
            "it tracks a named list of L6 subjects rather than every subject in the package, so "
            "its coverage is bounded by that list and not by the package"
        ),
        (
            "it rewrites nothing, including the stale structured field and the test that pins "
            "it: detecting that an assertion needs revision is a separate act from revising it"
        ),
        (
            "it does not establish that l6_neuroanatomical_taxonomy's other conclusions are "
            "sound, only that three specific ones were superseded"
        ),
        (
            "citing an answering module is not the same as being correct about it: the "
            "CROSS-REFERENCED verdict records that a module names its answer, not that it "
            "reports it accurately"
        ),
        (
            "the hand triage is a judgement over the scan's candidates, not an extension of "
            "the scan: it is pinned to the text it quotes, so rewording a claim detaches its "
            "triage entry and the coverage check fails rather than passing silently"
        ),
    )
