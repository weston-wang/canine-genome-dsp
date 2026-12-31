"""WHAT WAS TAKEN FROM THE OLDER LINES, AND WHAT WAS NOT.

The instruction for this line: inherit the MACHINERY, never the NUMBERS. This module makes both
halves checkable.

NUMBERS. No figure in the Bone line comes from another disease line. That is enforced by
construction and checked by a test: every module of this subpackage may import only the Python
standard library and its sibling Bone modules, and none may open a file. source_audit() scans the
source and raises on a violation, so the statement is a property of the code and not a promise.

MACHINERY (rule 3). When told to carry a method over, every component of the reference is listed
as ported, adapted, new, not yet or not applicable, with a reason. A partial port is never called
the method. The reference is the Spleen line as it stood at the branch point, plus the working
rules the other lines added afterwards.
"""

from __future__ import annotations

import ast
import pathlib

PORTED = "ported"
ADAPTED = "adapted"
NEW = "new on this line"
NOT_YET = "not yet: belongs to the closing work"
NOT_APPLICABLE = "not applicable yet"
STATUSES = (PORTED, ADAPTED, NEW, NOT_YET, NOT_APPLICABLE)

BRANCHED_FROM = "project/spleen at commit e2f49a1"

# No number is carried from another line. If one ever is, it is listed here with its source line,
# what it is, and the direction of the transfer, and the test that this tuple is empty is changed
# on purpose rather than quietly.
NUMBERS_FROM_OTHER_LINES: tuple = ()

ALLOWED_IMPORTS = frozenset({"__future__", "dataclasses", "enum", "re", "ast", "pathlib"})
FILE_READING_CALLS = frozenset({"open", "read_csv", "load", "loads", "read_text", "read_bytes"})


class InheritedNumber(ImportError):
    """A Bone module reaches outside the Bone subpackage and the standard library."""


class UnknownName(KeyError):
    """A status this module does not define."""


MACHINERY: tuple[tuple[str, str, str], ...] = (
    # (component of the reference, status here, where it lives or why it waits)
    ("one compartment per row in the site table", PORTED, "bone.sites.Site, 37 rows"),
    ("marks cover every row exactly once, so an absent row cannot read as closed", ADAPTED,
     "bone.sites.marks_cover_every_row_exactly_once. Tightened: the marks are declared twice, on "
     "the row and in MARK_SETS, and the two are compared"),
    ("OUT OF SCOPE as its own mark, separate from N/A", PORTED, "bone.sites, four rows"),
    ("a reach table that must declare every row, each 'reaches' with a written basis", PORTED,
     "bone.sites.validate_reach_is_explicit. The table is EMPTY: the guard is in place before "
     "the first treatment is typed"),
    ("every site the literature names must have a row", NEW,
     "bone.sites.every_documented_site_is_enumerated"),
    ("the case stated and every finding scoped to it", PORTED, "bone.sites.CASE"),
    ("patient taken as neutered and otherwise healthy", PORTED,
     "bone.sites, row GONADS marked N/A with the measured neuter rate"),
    ("removing the eye is not an accepted closure", PORTED,
     "bone.sites row EYE and bone.escapes entry painful_eye"),
    ("organs that are both a tumour site and a harm budget, to be drawn together", ADAPTED,
     "bone.sites.COUPLED_ORGANS declares them; the joint draw itself is closing work"),
    ("harms charged to the organ injured, not to the mechanism", PORTED,
     "bone.sites.COUPLED_ORGANS names organs only"),
    ("independent audit of the escape list", ADAPTED,
     "bone.escapes: three passes, each with a guard that raises (by class, by site, by what "
     "each failed trial teaches). The second and third are new"),
    ("strength of evidence kept separate: measured, transferred, derived, assumed", ADAPTED,
     "bone.escapes.strength computes it from what each figure was measured in, instead of a "
     "typed grade"),
    ("the headline is a decidable conjunction, never odds", PORTED,
     "bone.escapes.conjunction. It decides nothing yet: every cell is NOT YET SCORED"),
    ("candidate universe listed class by class before any search for a programme", PORTED,
     "bone.candidates, 19 classes"),
    ("tiers: exists today, near-future, theoretical", ADAPTED,
     "bone.candidates.closure_eligible reads the tier. On the reference line no function did"),
    ("measured negatives kept so they are not re-proposed", NEW,
     "bone.candidates.measured_negatives, tied to the escapes they point at"),
    ("nothing gated on a test being run", PORTED,
     "bone.escapes.MAY_NOT_BECOME_A_GATE lists the splits that must be swept, with what is "
     "known of each spread"),
    ("natural lifespan as the ceiling, ten years as a conservative stand-in for cure", PORTED,
     "bone.escapes entry natural_lifespan, on life-table figures sourced for this population"),
    ("every new constraint verified to bind, and an unrecognised name raising", PORTED,
     "tests/test_bone_*.py break each table on purpose and expect the guard to raise"),
    ("current answer at the top of an append-only record", PORTED, "docs/BONE_STATUS.md"),
    ("tables generated from code, with the generator committed", PORTED,
     "bone.report and tools/bone_status.py; a test fails when the document is stale"),
    ("citation-subject check: the paper cited is about the thing claimed", ADAPTED,
     "run by hand this pass and recorded in docs/BONE_STATUS.md. It is not a committed test "
     "because it reads the abstracts, which are not this project's to republish"),
    ("sourced kill rates, growth rate and access figures", NOT_YET, "no rate is typed anywhere"),
    ("whole-course harm limit as a hard gate, loads derived from trial event counts", NOT_YET,
     "the organs are declared; no load is typed"),
    ("treatment mortality per episode, and net survival over the whole curve against standard "
     "care", NOT_YET, "the comparator figures are recorded; the curve is not built"),
    ("a procedure charged once, a drug charged per session", NOT_YET, ""),
    ("chance-constrained optimisation and shadow prices", NOT_YET, ""),
    ("one-parameter sweep of how treatments add", NOT_YET, ""),
    ("stated prior and Monte Carlo sweep over each bounded unknown, dominant unknown named",
     NOT_YET, "the unknowns are listed in bone.escapes.MAY_NOT_BECOME_A_GATE"),
    ("verdicts reported across a state rather than at one mixture", NOT_YET, "no verdict exists"),
    ("route-to-closure diagram generated from code", NOT_YET,
     "there is no closure to draw; the generator will be committed with it"),
    ("disclosure of a stale layer", NOT_APPLICABLE, "nothing has been superseded yet"),
)

# The base engine on the main branch carries benchmark figures for this disease. They were
# re-read at their source and NOT loaded: no Bone module opens that file.
MAIN_BRANCH_FIGURES_RECHECKED = (
    ("standard care: relapse at a median of 180 days, death at 282 days",
     "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315", "matches the abstract"),
    ("standard care with sirolimus: 204 and 280 days",
     "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315", "matches the abstract"),
)


def validate() -> dict:
    for name, status, _ in MACHINERY:
        if status not in STATUSES:
            raise UnknownName(f"{name}: unknown status {status!r}")
    return {s: sum(1 for _, st, _ in MACHINERY if st == s) for s in STATUSES}


def _package_dir() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parent


def source_audit(sources: dict[str, str] | None = None) -> dict:
    """Raise if any Bone module imports from outside the subpackage, or opens a file.

    `sources` maps a module name to its source text; by default the files of this subpackage are
    read. A test passes in a deliberately bad source to prove that the guard fires.
    """
    if sources is None:
        sources = {p.name: p.read_text() for p in sorted(_package_dir().glob("*.py"))}
    imports_seen: set[str] = set()
    for name, text in sources.items():
        tree = ast.parse(text)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    root = alias.name.split(".")[0]
                    imports_seen.add(root)
                    if root not in ALLOWED_IMPORTS:
                        raise InheritedNumber(f"{name} imports {alias.name}")
            elif isinstance(node, ast.ImportFrom):
                if node.level >= 1:
                    if node.level > 1:
                        raise InheritedNumber(f"{name} imports from above the Bone subpackage")
                    continue
                root = (node.module or "").split(".")[0]
                imports_seen.add(root)
                if root not in ALLOWED_IMPORTS:
                    raise InheritedNumber(f"{name} imports from {node.module}")
            elif isinstance(node, ast.Call):
                fn = node.func
                called = fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", "")
                if called in FILE_READING_CALLS and name != "inheritance.py":
                    raise InheritedNumber(f"{name} calls {called}(), so it may be reading a file")
    return {"modules": len(sources), "imports_seen": tuple(sorted(imports_seen))}


def findings() -> dict:
    return {
        "branched_from": BRANCHED_FROM,
        "numbers_from_other_lines": len(NUMBERS_FROM_OTHER_LINES),
        "machinery": validate(),
        "source_audit": source_audit(),
    }
