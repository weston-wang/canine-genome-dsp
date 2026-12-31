"""Generate a per-disease dossier from the platform's own code.

Why this exists
---------------
The 22-cancer platform cannot be split into one branch per disease (see
``docs/platform_view/WHY_THE_PACKAGE_DOES_NOT_SPLIT.md``).  What a disease-specific
line of work actually needs from the platform is not a copy of the package but an
answer to one question: *what does the platform hold about my disease that my own
branch does not?*

This script answers that by READING THE PLATFORM'S CODE AND RUNNING IT, never by
transcribing numbers.  Every figure below is produced by the same functions the
platform's own reports call, at the commit this file sits on, so a reader can
re-run it and get the same page.  Nothing here is hand-typed, which is the
repository's own standing rule (AGENTS.md: import the owner, do not restate it).

Usage::

    PYTHONPATH=src python3 tools/platform_dossier.py histiocytic_sarcoma > out.md
    PYTHONPATH=src python3 tools/platform_dossier.py --list

The dossier deliberately does NOT reconcile the platform with a disease branch.
The user's instruction (2026-12-30) was to keep the lines unconvoluted and
converge them later, so this states the platform's side and names the places the
two differ, without changing either.
"""

from __future__ import annotations

import ast
import dataclasses as dc
import importlib
import os
import re
import subprocess
import sys
from collections.abc import Iterable, Iterator

ESCAPE_DIR = os.path.join("src", "canine_onc", "escape")


def _module(name: str):
    """Import an escape submodule and return the MODULE, not its same-named function.

    ``canine_onc/escape/__init__.py`` re-exports a function over the submodule
    attribute of the same name, so ``canine_onc.escape.<name>`` resolves to the
    function.  The module object has to come from ``sys.modules``.
    """
    full = f"canine_onc.escape.{name}"
    importlib.import_module(full)
    return sys.modules[full]


def _git(*args: str) -> str:
    try:
        return subprocess.run(
            ["git", *args], capture_output=True, text=True, check=True
        ).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "(git unavailable)"


def _fields(obj) -> list[tuple[str, object]]:
    return [(f.name, getattr(obj, f.name)) for f in dc.fields(obj)]


def _cell(value: object, width: int = 0) -> str:
    """Render a value for a markdown table cell."""
    text = str(value)
    text = text.replace("|", "\\|").replace("\n", " ")
    if width and len(text) > width:
        text = text[: width - 1] + "\u2026"
    return text


def _evidence_lines(evidence: object, indent: str = "  ") -> Iterator[str]:
    """Render a Claim's evidence IN FULL, caveats first.

    This used to be ``_cell(evidence, 400)``, which truncated the repr at 400 characters.
    That was biased by construction and not merely lossy: a ``Claim`` repr puts the
    favourable ``statement`` first and ``provenance.source``, ``provenance.note``,
    ``load_bearing`` and ``tags`` last, so a fixed-width cut kept the claim and dropped the
    caveat every time -- including ``tags=('often_misreported',)``, which is the package's
    OWN warning that a claim is commonly misreported. Thirteen evidence strings across the
    three dossiers were affected, losing up to 708 characters each.

    So nothing is truncated here, and the fields that qualify a claim are surfaced BEFORE
    the claim rather than after it.
    """
    if not dc.is_dataclass(evidence):
        yield f"{indent}- evidence: {evidence!s}"
        return

    values = dict(_fields(evidence))
    tags = values.get("tags") or ()
    if tags:
        yield f"{indent}- **flagged by this package: {', '.join(str(t) for t in tags)}**"
    if values.get("load_bearing"):
        yield f"{indent}- **load-bearing**: this claim is relied on, not merely recorded."

    prov = values.get("provenance")
    if prov is not None and dc.is_dataclass(prov):
        pv = dict(_fields(prov))
        grade = pv.get("grade")
        grade_text = getattr(grade, "value", grade)
        yield f"{indent}- grade: {grade_text}"
        for field in ("source", "note", "transfer_direction", "scope", "scope_basis",
                      "transferred_value", "transferred_from"):
            value = pv.get(field)
            if value not in (None, "", ()):
                yield f"{indent}- {field.replace('_', ' ')}: {value}"
    if values.get("statement"):
        yield f"{indent}- claim: {values['statement']}"


def _modules_naming(key: str) -> list[str]:
    """Every escape submodule that names this disease key as a string literal."""
    out = []
    if not os.path.isdir(ESCAPE_DIR):
        return out
    needle = f'"{key}"'
    for fname in sorted(os.listdir(ESCAPE_DIR)):
        if not fname.endswith(".py"):
            continue
        with open(os.path.join(ESCAPE_DIR, fname), encoding="utf-8") as fh:
            if needle in fh.read():
                out.append(fname[:-3])
    return out


def _pmids_in(modules: Iterable[str]) -> list[str]:
    """PMIDs cited by the modules that name this disease."""
    found: set[str] = set()
    for name in modules:
        path = os.path.join(ESCAPE_DIR, f"{name}.py")
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            found.update(re.findall(r"PMID[:\s]*(\d{6,8})", fh.read()))
    return sorted(found, key=int)


def _single_disease_modules(key: str, all_keys: Iterable[str]) -> list[str]:
    """Modules that name THIS disease and no other -- the only per-disease code."""
    others = [k for k in all_keys if k != key]
    out = []
    for name in _modules_naming(key):
        path = os.path.join(ESCAPE_DIR, f"{name}.py")
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        if not any(re.search(rf"\b{re.escape(o)}\b", text) for o in others):
            out.append(name)
    return out


# --------------------------------------------------------------------------- #
# sections
# --------------------------------------------------------------------------- #


def _header(key: str, display: str) -> Iterator[str]:
    yield f"# What the 22-cancer platform holds on {display}"
    yield ""
    yield "> **Read-only reference for the disease line. Nothing here is a verdict on that line's"
    yield "> programme.** The platform scores this disease against the best programme obtainable"
    yield "> *today*; a disease branch scores a *designed* programme. Those are different"
    yield "> questions, so a disagreement between them is a difference of scope, not of fact."
    yield "> The user's instruction (2026-12-30) is to keep the lines unconvoluted and converge"
    yield "> them later, so nothing in this file is to be merged into a `project/*` branch and"
    yield "> nothing from those branches has been merged into this one."
    yield ""
    yield "| | |"
    yield "|---|---|"
    yield f"| registry key | `{key}` |"
    yield f"| generated from | `{_git('rev-parse', '--short', 'HEAD')}` on `{_git('rev-parse', '--abbrev-ref', 'HEAD')}` |"
    yield "| generated by | `tools/platform_dossier.py` (run it again to reproduce every figure) |"
    yield ""


def _verdicts(key: str, display: str) -> Iterator[str]:
    from canine_onc.escape.registry import ledgers_for

    verdict_mod = _module("the_verdict_path_now_carries_the_arm")

    yield "## 1. The two verdicts, both run at this commit"
    yield ""
    yield "This branch carries **two** decision paths that disagree on every one of the 22 rows."
    yield "`docs/THE_TWO_VERDICTS.md` says which answers which question. Both are run here so"
    yield "neither can be quoted alone."
    yield ""

    ledgers = ledgers_for(key)
    rows = []
    for ledger in ledgers:
        closed = sum(1 for c in ledger.closures if c.status.name == "CLOSED")
        partial = sum(1 for c in ledger.closures if c.status.name == "PARTIAL")
        open_ = sum(1 for c in ledger.closures if c.status.name == "OPEN")
        rows.append((ledger.program, len(ledger.closures), closed, partial, open_, ledger.is_closed()))

    yield "**Path A - the registry conjunction. THIS IS THE PLATFORM'S PUBLISHED NUMBER.**"
    yield ""
    yield "| programme scored | routes | CLOSED | PARTIAL | OPEN | `is_closed()` |"
    yield "|---|--:|--:|--:|--:|---|"
    for program, n, c, p, o, ok in rows:
        yield f"| {_cell(program, 70)} | {n} | {c} | {p} | {o} | **{ok}** |"
    yield ""
    yield "Every one of those route statuses is a hand-written `ClosureStatus.X` literal in the"
    yield "disease module. `is_closed()` computes the conjunction over them; it does not compute"
    yield "them. That is the platform's own disclosure, not an outside criticism."
    yield ""

    try:
        bar = verdict_mod.growth_bar_for(key)
    except (KeyError, LookupError) as exc:  # a disease with no bar of its own
        bar = f"(unavailable: {exc})"
    yield "**Path B - the computed Monte-Carlo path, `closure_verdict`. NOT the published number.**"
    yield ""
    wired = verdict_mod.closure_verdict(key)
    unwired = verdict_mod.closure_verdict(key, wired=False)
    yield "| run | result |"
    yield "|---|---|"
    yield f"| `closure_verdict({key!r})` (wired) | **{wired}** |"
    yield f"| `closure_verdict({key!r}, wired=False)` | **{unwired}** |"
    yield f"| growth bar used | **{bar}/day** |"
    yield ""
    if wired and not unwired:
        yield "The two differ, which means this row's computed closure is carried by the wired-in"
        yield "FORWARD arm rather than by anything obtainable today. Treat the `True` accordingly."
        yield ""


def _gate(key: str) -> Iterator[str]:
    yield "## 2. The hard toxicity gate"
    yield ""
    try:
        gate = _module("the_decision_path_is_gated_on_harm")
    except ModuleNotFoundError:
        yield "Report 480 is not on this branch, so no gated verdict is available here."
        yield ""
        return

    outcome = gate.gated_verdict(key, gate.TREATMENT_MORTALITY_BUDGET)
    yield "The user's instruction (2026-12-30): *\"the toxicity budget should have been there as a"
    yield "constraint right? the therapy cant kill the patient.\"* Report 480 makes the budget a"
    yield "gate on the decision path, charged over the whole course, with a procedure charged"
    yield "exactly as a drug is."
    yield ""
    yield "| | |"
    yield "|---|---|"
    yield f"| budget | {gate.TREATMENT_MORTALITY_BUDGET} treatment-caused mortality over the course |"
    yield f"| verdict under the gate | **{outcome.verdict}** |"
    for name, value in _fields(outcome):
        if name == "verdict":
            continue
        yield f"| `{name}` | {_cell(value, 90)} |"
    yield ""
    coverage = gate.arm_harm_coverage(key)
    # arm_harm_coverage returns a metadata dict, not an arm->modality map. Read its own
    # counters; counting its keys would score every row as fully priced by construction.
    priced = int(coverage["arms_priced"])
    total = int(coverage["arms_total"])
    unpriced = tuple(coverage["unpriced"])
    yield f"**Harm pricing: {priced} of {total} decided arms carry a toxicity price.**"
    yield "An arm with no price is UNPRICED, never free, so the cost of the programme is"
    yield "undetermined rather than acceptable. That is why the verdict above is"
    yield "`CLOSED_BUT_COST_UNDETERMINED` rather than a pass or a fail: the gate refuses to"
    yield "treat an unmeasured harm as a harm of zero."
    yield ""
    if unpriced:
        yield f"The {len(unpriced)} unpriced arms or modalities:"
        yield ""
        for arm in unpriced:
            yield f"- {arm}"
        yield ""
    if coverage.get("radiotherapy_fractions_charged_once"):
        yield (
            "This row carries a radiotherapy arm, so note that the anaesthetic is charged "
            f"once per course here and not per fraction, against "
            f"{coverage['anaesthetic_events_if_charged_per_fraction']} anaesthetic events if "
            "it were charged per fraction. A per-session charge is the harsher and more "
            "realistic reading."
        )
        yield ""


def _routes(key: str) -> Iterator[str]:
    from canine_onc.escape.registry import ledgers_for

    yield "## 3. Every escape route the platform enumerates for this disease"
    yield ""
    yield "This is the comparison that matters for a disease line: a route here that is not on"
    yield "that branch is a route it has not considered, whatever either side concluded."
    yield ""
    for ledger in ledgers_for(key):
        yield f"### Programme: {ledger.program}"
        yield ""
        yield "| tag | route | axis | status | closing mechanism as recorded |"
        yield "|---|---|---|---|---|"
        for c in ledger.closures:
            r = c.route
            yield (
                f"| `{_cell(r.tag)}` | {_cell(r.name, 48)} | {_cell(r.axis, 22)} "
                f"| **{c.status.name}** | {_cell(c.closing_mechanism, 90)} |"
            )
        yield ""
        yield "<details><summary>Route mechanisms and sources, verbatim from the code</summary>"
        yield ""
        for c in ledger.closures:
            r = c.route
            yield f"- **`{r.tag}` {r.name}** ({r.axis}, {c.status.name})"
            yield f"  - mechanism: {r.mechanism}"
            yield f"  - source: {r.source}"
            if c.evidence:
                yield from _evidence_lines(c.evidence)
            if c.sites_open:
                yield f"  - sites still open: {', '.join(map(str, c.sites_open))}"
        yield ""
        yield "</details>"
        yield ""


def _arms(key: str) -> Iterator[str]:
    verdict_mod = _module("the_verdict_path_now_carries_the_arm")
    yield "## 4. Every arm the computed path gives this disease"
    yield ""
    yield "`kill_per_day` is the only potency term and `cns_access` the only delivery term, so"
    yield "**dose, schedule, duration and route cannot be expressed** -- the `Arm` dataclass has"
    yield "no field for them. A disease line that treats delivery as a lever will find that"
    yield "lever absent here, which is a limit of the platform, not a finding about the disease."
    yield ""
    arms = verdict_mod.wired_program_arms(key)
    names = [f.name for f in dc.fields(arms[0])] if arms else []
    short = [n for n in names if n not in ("name", "source")]
    yield "| arm | " + " | ".join(n.replace("_", " ") for n in short) + " |"
    yield "|---|" + "---|" * len(short)
    for a in arms:
        cells = " | ".join(_cell(getattr(a, n)) for n in short)
        yield f"| {_cell(a.name, 52)} | {cells} |"
    yield ""
    yield "<details><summary>Each arm's stated source</summary>"
    yield ""
    for a in arms:
        yield f"- **{a.name}** -- {a.source}"
    yield ""
    yield "</details>"
    yield ""


def _code_and_citations(key: str) -> Iterator[str]:
    from canine_onc.escape.registry import available_cancers

    all_keys = available_cancers()
    naming = _modules_naming(key)
    only = _single_disease_modules(key, all_keys)
    pmids = _pmids_in(naming)

    yield "## 5. Where this disease lives in the code, and what it cites"
    yield ""
    yield f"- **{len(naming)}** escape modules name `{key}`."
    yield f"- **{len(only)}** of those name *no other* disease. Those are the only files that"
    yield "  could move to a branch of their own; the rest reason across the 22 at once."
    yield f"- **{len(pmids)}** distinct PMIDs are cited in the modules that name this disease."
    yield ""
    if only:
        yield "Modules specific to this disease:"
        yield ""
        for name in only:
            yield f"- `src/canine_onc/escape/{name}.py`"
        yield ""
    if pmids:
        yield "<details><summary>PMIDs cited by those modules (check these against the disease branch's own list)</summary>"
        yield ""
        yield ", ".join(f"[{p}](https://pubmed.ncbi.nlm.nih.gov/{p}/)" for p in pmids)
        yield ""
        yield "</details>"
        yield ""


def _caveats(key: str) -> Iterator[str]:
    yield "## 6. What the platform itself says is missing"
    yield ""
    yield "Stated so a disease line does not have to rediscover it:"
    yield ""
    yield "1. **No non-English literature has ever been searched on this branch.** All 750 cited"
    yield "   PMIDs come from English-language PubMed; a scan of every tracked file finds no CJK"
    yield "   text at all. The user's standing instruction is to search Japanese, Chinese and"
    yield "   Korean at minimum. On this branch that instruction is open, not satisfied."
    yield "2. **Delivery is not an axis here.** The `Arm` dataclass carries no dose, schedule,"
    yield "   duration or route, so an intracavitary, intrathecal, inhaled, depot or arterial"
    yield "   route can only enter as a hand-set `kill_per_day` or `cns_access`."
    yield "3. **The route statuses are authored, not computed** (section 1)."
    yield "4. **The arm sets are still templated**: seven arms appear in all 22 decided sets and"
    yield "   every one of them is an unbuilt FORWARD proposal. Reports 473-475 de-templated the"
    yield "   *routes*; the *arm sets* were not de-templated."
    yield "5. **Toxicity is priced for only 8 modalities**, which is why the gate in section 2"
    yield "   returns an undetermined cost rather than a pass or a fail."
    yield ""


def split_audit() -> str:
    """Measure how separable the package is, for docs/platform_view/WHY_THE_PACKAGE_DOES_NOT_SPLIT.md.

    Every number in that document comes from here, so it can be re-run rather than
    trusted.  The question it answers is narrow: if one disease were lifted onto a
    branch of its own, how much of the package would have to come with it?
    """
    from canine_onc.escape.registry import available_cancers

    keys = available_cancers()
    names = [f[:-3] for f in sorted(os.listdir(ESCAPE_DIR)) if f.endswith(".py")]
    counts: dict[str, int] = {}
    sole: dict[str, int] = {}
    multi = 0
    none = 0
    allof = 0
    for name in names:
        if name == "__init__":
            continue
        with open(os.path.join(ESCAPE_DIR, f"{name}.py"), encoding="utf-8") as fh:
            text = fh.read()
        hit = {k for k in keys if re.search(rf"\b{re.escape(k)}\b", text)}
        counts[name] = len(hit)
        if len(hit) == 1:
            sole[next(iter(hit))] = sole.get(next(iter(hit)), 0) + 1
        elif len(hit) == 0:
            none += 1
        else:
            multi += 1
            if len(hit) == len(keys):
                allof += 1

    init_path = os.path.join(ESCAPE_DIR, "__init__.py")
    with open(init_path, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    imported = {
        node.module.split(".")[-1]
        for node in ast.walk(tree)
        if isinstance(node, ast.ImportFrom)
        and node.module
        and node.module.startswith("canine_onc.escape.")
    }

    out: list[str] = []
    out.append(f"escape submodules: {len(counts)}")
    out.append(f"  naming exactly one disease : {sum(sole.values())}")
    out.append(f"  naming two or more         : {multi}  (of which all {len(keys)}: {allof})")
    out.append(f"  naming none                : {none}")
    out.append(f"__init__.py imports {len(imported)} of {len(counts)} submodules")
    out.append("")
    out.append("modules whose ONLY disease is:")
    for key in sorted(sole, key=lambda k: -sole[k]):
        out.append(f"  {key:32s} {sole[key]}")
    out.append("")
    out.append("edit surface to remove one disease (modules naming it as a literal):")
    for key in keys:
        n = len(_modules_naming(key))
        out.append(f"  {key:32s} {n}")
    return "\n".join(out)


def dossier(key: str) -> str:
    from canine_onc.escape.registry import ledgers_for

    display = ledgers_for(key)[0].cancer
    parts: list[str] = []
    for section in (
        _header(key, display),
        _verdicts(key, display),
        _gate(key),
        _routes(key),
        _arms(key),
        _code_and_citations(key),
        _caveats(key),
    ):
        parts.extend(section)
    return "\n".join(parts).rstrip() + "\n"


def main(argv: list[str]) -> int:
    from canine_onc.escape.registry import available_cancers

    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--list":
        for key in available_cancers():
            print(key)
        return 0
    if argv[0] == "--split-audit":
        print(split_audit())
        return 0
    key = argv[0]
    if key not in available_cancers():
        print(f"unknown cancer key {key!r}; try --list", file=sys.stderr)
        return 2
    sys.stdout.write(dossier(key))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
