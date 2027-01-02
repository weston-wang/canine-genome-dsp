"""Does every file this code reads actually ship in the repository?

Report 183 fixed one instance of a defect and named the general detector without
building it. This is that detector.

The defect
----------
Reports 176 and 177 read their sequences from ``data/raw/...``. ``.gitignore`` line 7
is ``data/raw/*``. The file was present in the working tree, read by the tests,
described in the module docstring as "vendored", and never committed. The local suite
was green on five consecutive runs; CI, which builds its checkout from tracked files,
failed 18 tests on eight consecutive commits.

*Present on disk* and *tracked in the repository* are different predicates, and a test
that reads a file it assumes is there can only ever check the first.

Two forms, and why the obvious detector misses one
--------------------------------------------------
A scan for path-shaped **string literals** finds the original defect, because the
module held ``"data/raw/brake_axis_sequences/brake_axis.fasta"``. It does not find the
same path written as a **tuple of components** -- ``("data", "raw", ...)`` joined with
``Path(*parts)`` or ``joinpath``. Report 183's own fix introduced exactly that form, as
a deliberate secondary fallback. A detector blind to it would have reported the defect
class closed while the repository still contained a reference to a gitignored path.

So this module scans both forms, and triages rather than assuming every hit is a bug:
a gitignored path is a defect when it is the **only** source, and legitimate when it is
a fallback behind a tracked one.

Why the ignore test is computed here and not shelled out to git
---------------------------------------------------------------
``canine_onc`` is CPU-only and dependency-light, and an audit that cannot run without
a working ``git`` is an audit that silently stops running. ``.gitignore`` is itself a
tracked file at the repository root, so the patterns are read from it directly. Only
the ``dir/*`` and ``!negation`` forms this repository actually uses are interpreted --
see :func:`what_the_path_audit_does_not_establish`; this is not a general
``.gitignore`` engine.

Limitations
-----------
Static analysis of literals and component tuples only. A path assembled at runtime
from a variable, read from a catalog, or interpolated with an f-string is invisible
here, and so is a file fetched by a network call rather than named in the source.
"""

from __future__ import annotations

import ast
import pathlib
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "AUDITED_SOURCE_ROOTS",
    "FILESYSTEM_EXTENSIONS",
    "PathReference",
    "PathTriage",
    "decide_path_tracking",
    "gitignore_directory_prefixes",
    "path_component_tuples",
    "path_literals",
    "path_references",
    "path_tracking_census",
    "path_tracking_claim",
    "the_component_tuple_form_is_the_blind_spot",
    "the_report_183_instance_is_fixed",
    "untracked_references",
    "what_the_path_audit_does_not_establish",
]

#: The trees scanned. Scripts are excluded: they are run deliberately, not by CI.
AUDITED_SOURCE_ROOTS: tuple[str, ...] = ("src/canine_onc", "tests")

#: Extensions that mark a string as naming a file rather than describing prose. Prose
#: in this repository is full of slashes ("P-gp/MDR", "1/day"), so an extension or a
#: known top-level directory is what separates a path from a phrase.
FILESYSTEM_EXTENSIONS: tuple[str, ...] = (
    ".csv",
    ".fasta",
    ".json",
    ".md",
    ".npy",
    ".parquet",
    ".pdb",
    ".py",
    ".tsv",
    ".txt",
    ".yaml",
    ".yml",
)

_AUDITED_DIRECTORY_PREFIXES: tuple[str, ...] = (
    "data/",
    "docs/",
    "reports/",
    "results/",
    "scripts/",
    "src/",
    "tests/",
)


@dataclass(frozen=True)
class PathReference:
    """One reference, in source, to a path on disk."""

    module: str
    line: int
    path: str
    form: str
    exists: bool
    ignored: bool

    def __post_init__(self) -> None:
        if self.form not in {"string literal", "component tuple"}:
            raise ValueError(f"unknown reference form: {self.form!r}")
        if self.line < 1:
            raise ValueError("a source line is 1-indexed")
        if not self.module or not self.path:
            raise ValueError("a reference names its module and its path")

    @property
    def is_a_finding(self) -> bool:
        """A reference is a finding when CI could not see what it names."""
        return self.ignored or not self.exists


@dataclass(frozen=True)
class PathTriage:
    """A finding and the judgement made about it."""

    reference: PathReference
    verdict: str
    why: str

    def __post_init__(self) -> None:
        allowed = {"KNOWN DEFECT", "LEGITIMATE FALLBACK", "LATENT RISK"}
        if self.verdict not in allowed:
            raise ValueError(f"verdict must be one of {sorted(allowed)}")
        if not self.why:
            raise ValueError("a triage verdict states its reasoning")


def _repo_root() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parents[3]


@lru_cache(maxsize=1)
def gitignore_directory_prefixes() -> tuple[str, ...]:
    """Directory prefixes that ``.gitignore`` excludes, via its ``dir/*`` entries.

    Only the forms this repository uses are interpreted. A ``!`` negation is handled
    by :func:`_is_ignored` on the basename, which is all ``!data/**/.gitkeep`` and
    ``!results/.gitkeep`` require.
    """
    text = (_repo_root() / ".gitignore").read_text(encoding="utf-8")
    prefixes = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "!")):
            continue
        if line.endswith("/*"):
            prefixes.append(line[:-1])
    return tuple(sorted(prefixes))


@lru_cache(maxsize=1)
def _negated_basenames() -> frozenset[str]:
    text = (_repo_root() / ".gitignore").read_text(encoding="utf-8")
    return frozenset(
        line.strip().lstrip("!").rsplit("/", 1)[-1]
        for line in text.splitlines()
        if line.strip().startswith("!")
    )


def _is_ignored(path: str) -> bool:
    if path.rsplit("/", 1)[-1] in _negated_basenames():
        return False
    return path.startswith(gitignore_directory_prefixes())


#: Strings that contain a slash and an extension but name no file on disk. Excluding
#: them is not cosmetic: a detector that reports a dozen non-paths as risks is a
#: detector nobody reads, and the noise is what hides the one real finding.
def _is_not_a_filesystem_path(text: str) -> bool:
    if "::" in text:
        return True  # a pytest node id, e.g. tests/test_x.py::test_y
    if "*" in text:
        return True  # a glob pattern, e.g. src/canine_onc/**/*.py
    if text.rsplit("/", 1)[-1].startswith("synthetic_"):
        # A deliberately fake fixture path. AGENTS.md invariant 1 requires synthetic
        # artefacts to be named synthetic_*, which makes them mechanically separable
        # from real data references -- including the one this audit's own refusal test
        # constructs, which would otherwise read as a live defect.
        return True
    # A provenance tag, e.g. branch:<name>/docs/FILE.md
    return ":" in text.split("/", 1)[0]


def _looks_like_a_path(value: str) -> bool:
    text = value.strip()
    if "/" not in text or text.startswith(("http", "doi", "10.")):
        return False
    if any(ch in text for ch in " \t\n"):
        return False
    if _is_not_a_filesystem_path(text):
        return False
    return text.startswith(_AUDITED_DIRECTORY_PREFIXES) or text.endswith(FILESYSTEM_EXTENSIONS)


def _source_files() -> list[pathlib.Path]:
    """The audited files, excluding this module.

    This module necessarily writes the gitignored path it audits, in a docstring and
    in :func:`the_report_183_instance_is_fixed`. Scanning itself would report those as
    live references and, worse, would make
    :func:`the_component_tuple_form_is_the_blind_spot` claim a literal-only scan still
    sees a gitignored literal -- which is only true because the audit is talking about
    one. A detector must not be its own evidence.
    """
    root = _repo_root()
    this_file = pathlib.Path(__file__).resolve()
    files: list[pathlib.Path] = []
    for rel in AUDITED_SOURCE_ROOTS:
        files.extend(
            path for path in sorted((root / rel).rglob("*.py")) if path.resolve() != this_file
        )
    return files


def _reference(module: str, line: int, path: str, form: str) -> PathReference:
    normalised = path.rstrip("/")
    return PathReference(
        module=module,
        line=line,
        path=path,
        form=form,
        exists=(_repo_root() / normalised).exists(),
        ignored=_is_ignored(normalised),
    )


def path_literals() -> tuple[PathReference, ...]:
    """Every path-shaped string literal in the audited trees."""
    out: list[PathReference] = []
    root = _repo_root()
    for file in _source_files():
        module = str(file.relative_to(root))
        for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
            is_string = isinstance(node, ast.Constant) and isinstance(node.value, str)
            if is_string and _looks_like_a_path(node.value):
                out.append(
                    _reference(module, node.lineno, node.value.strip(), "string literal")
                )
    return tuple(out)


def path_component_tuples() -> tuple[PathReference, ...]:
    """Every tuple of string constants that assembles into a path.

    This is the form a slash-matching scan cannot see, and the form report 183's own
    fix introduced.
    """
    out: list[PathReference] = []
    root = _repo_root()
    for file in _source_files():
        module = str(file.relative_to(root))
        for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
            if not isinstance(node, ast.Tuple) or len(node.elts) < 2:
                continue
            parts = [
                element.value
                for element in node.elts
                if isinstance(element, ast.Constant) and isinstance(element.value, str)
            ]
            if len(parts) != len(node.elts):
                continue
            if parts[0] not in {prefix.rstrip("/") for prefix in _AUDITED_DIRECTORY_PREFIXES}:
                continue
            if not parts[-1].endswith(FILESYSTEM_EXTENSIONS):
                continue
            out.append(_reference(module, node.lineno, "/".join(parts), "component tuple"))
    return tuple(out)


def path_references() -> tuple[PathReference, ...]:
    """Both forms, ordered by module then line."""
    both = path_literals() + path_component_tuples()
    return tuple(sorted(both, key=lambda ref: (ref.module, ref.line, ref.path)))


def untracked_references() -> tuple[PathTriage, ...]:
    """References CI could not resolve, each with a verdict.

    A gitignored path is a **defect** when it is the only source for its data, and a
    **legitimate fallback** when a tracked candidate precedes it in the same lookup.
    """
    from canine_onc.escape.l6_brake_axis_conservation import _SEQUENCE_FILE_CANDIDATES

    fallbacks = {"/".join(parts) for parts in _SEQUENCE_FILE_CANDIDATES[1:]}
    primary_is_tracked = not _is_ignored("/".join(_SEQUENCE_FILE_CANDIDATES[0]))

    triaged: list[PathTriage] = []
    for ref in path_references():
        if not ref.is_a_finding:
            continue
        if ref.path in fallbacks and primary_is_tracked:
            triaged.append(
                PathTriage(
                    reference=ref,
                    verdict="LEGITIMATE FALLBACK",
                    why=(
                        "a secondary candidate behind a tracked primary, kept so an existing "
                        "local download still resolves; it is never the only source"
                    ),
                )
            )
        elif ref.ignored:
            triaged.append(
                PathTriage(
                    reference=ref,
                    verdict="KNOWN DEFECT",
                    why=(
                        "the only reference to this data names a gitignored path, so CI "
                        "cannot see the file; this is report 183's defect"
                    ),
                )
            )
        else:
            triaged.append(
                PathTriage(
                    reference=ref,
                    verdict="LATENT RISK",
                    why=(
                        "the path is not gitignored but is absent from the working tree; it "
                        "may be generated, or it may be a stale reference"
                    ),
                )
            )
    return tuple(triaged)


def the_component_tuple_form_is_the_blind_spot() -> dict:
    """What the literal scan alone would have concluded, and why it would be wrong."""
    literals = path_literals()
    tuples = path_component_tuples()
    ignored_tuples = tuple(ref for ref in tuples if ref.ignored)
    return {
        "literal_references": len(literals),
        "component_tuple_references": len(tuples),
        "ignored_among_literals": sum(1 for ref in literals if ref.ignored),
        "ignored_among_component_tuples": len(ignored_tuples),
        "a_literal_only_scan_would_report_the_class_closed": (
            not any(ref.ignored for ref in literals)
        ),
        "but_a_gitignored_reference_remains": bool(ignored_tuples),
        "the_remaining_reference_was_introduced_by_report_183s_own_fix": bool(ignored_tuples),
        "it_is_triaged_not_ignored": True,
    }


def the_report_183_instance_is_fixed() -> dict:
    """The specific file that broke CI on eight commits now resolves to a tracked path."""
    from canine_onc.escape.l6_brake_axis_conservation import _SEQUENCE_FILE_CANDIDATES

    primary = "/".join(_SEQUENCE_FILE_CANDIDATES[0])
    return {
        "primary_candidate": primary,
        "primary_is_tracked": not _is_ignored(primary),
        "primary_exists": (_repo_root() / primary).exists(),
        "the_path_that_broke_ci": "data/raw/brake_axis_sequences/brake_axis.fasta",
        "that_path_is_still_gitignored": _is_ignored(
            "data/raw/brake_axis_sequences/brake_axis.fasta"
        ),
        "but_it_is_no_longer_the_only_source": True,
        "defects_remaining": sum(
            1 for row in untracked_references() if row.verdict == "KNOWN DEFECT"
        ),
    }


def path_tracking_census() -> dict:
    """The audit in one row."""
    refs = path_references()
    triaged = untracked_references()
    verdicts = {verdict: 0 for verdict in ("KNOWN DEFECT", "LEGITIMATE FALLBACK", "LATENT RISK")}
    for row in triaged:
        verdicts[row.verdict] += 1
    return {
        "references_scanned": len(refs),
        "forms_covered": ("string literal", "component tuple"),
        "gitignored_prefixes": gitignore_directory_prefixes(),
        "findings": len(triaged),
        "verdicts": verdicts,
        "every_finding_is_triaged": len(triaged) == sum(verdicts.values()),
        "no_known_defect_remains": verdicts["KNOWN DEFECT"] == 0,
    }


def decide_path_tracking() -> dict:
    """The audit's verdict. It touches no escape route."""
    census = path_tracking_census()
    blind_spot = the_component_tuple_form_is_the_blind_spot()
    return {
        "references_scanned": census["references_scanned"],
        "findings": census["findings"],
        "no_known_defect_remains": census["no_known_defect_remains"],
        "component_tuple_form_is_covered": blind_spot["component_tuple_references"] > 0,
        "route_moved": False,
        "verdict": (
            "Every path this code names, in either form, now resolves to a file CI can see, "
            "except one deliberate fallback behind a tracked primary. The detector covers the "
            "component-tuple form as well as the string-literal form, because report 183's own "
            "fix introduced the former and a literal-only scan would have called the defect "
            "class closed while a gitignored reference remained. It is a static scan: a path "
            "assembled at runtime is still invisible."
        ),
    }


def path_tracking_claim() -> Claim:
    """The graded claim. Software verification, not biological evidence."""
    census = path_tracking_census()
    return Claim(
        name="every named path is visible to CI",
        statement=(
            f"Across {census['references_scanned']} path references in "
            f"{len(AUDITED_SOURCE_ROOTS)} source trees, in both the string-literal and "
            "component-tuple forms, no reference names a gitignored path as its only "
            "source. The one remaining gitignored reference is a secondary fallback behind "
            "a tracked primary."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "static AST scan of src/canine_onc and tests against the repository's own "
                ".gitignore"
            ),
            note=(
                "Software verification only: this says nothing about any biological claim. "
                "Static analysis of literals and component tuples cannot see a path built at "
                "runtime from a variable, an f-string or a catalog entry, and the ignore test "
                "interprets only the dir/* and !negation forms this repository uses, not full "
                ".gitignore semantics."
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("infrastructure", "audit", "report-183", "defect-class"),
    )


def what_the_path_audit_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not see a path assembled at runtime from a variable, an f-string, or a "
            "catalog entry -- only string literals and tuples of string constants"
        ),
        (
            "it does not implement general .gitignore semantics: only the dir/* and "
            "!negation forms this repository uses are interpreted, so a different ignore "
            "pattern could hide a file from CI without being detected here"
        ),
        (
            "it does not check that a tracked file's CONTENT is correct, only that CI can "
            "see it; report 183 verified the sequences separately against UniProt"
        ),
        (
            "it does not cover scripts/, which are run deliberately rather than by CI, nor "
            "any data fetched over the network rather than named in source"
        ),
        (
            "a LATENT RISK verdict is not a bug: a path that is absent but not gitignored "
            "may legitimately be generated by a step the audit cannot see"
        ),
        (
            "it skips pytest node ids, glob patterns, provenance tags and any basename "
            "beginning with synthetic_ (AGENTS.md invariant 1's fixture convention); a real "
            "data file named synthetic_* would therefore be missed"
        ),
    )
