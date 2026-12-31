"""The status document is generated from the package, and says so by failing when it drifts."""

import pathlib
import re
import subprocess
import sys

import pytest

from canine_dsp.bone import candidates as cu
from canine_dsp.bone import escapes as el
from canine_dsp.bone import report
from canine_dsp.bone import sites as st

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "BONE_STATUS.md"
TOOL = ROOT / "tools" / "bone_status.py"
PACKAGE = ROOT / "src" / "canine_dsp" / "bone"


def _run(*args):
    return subprocess.run([sys.executable, str(TOOL), *args], cwd=ROOT, capture_output=True,
                          text=True, env={"PYTHONPATH": str(ROOT / "src"), "PATH": "/usr/bin:/bin"})


def test_the_document_matches_the_package():
    done = _run("--check")
    assert done.returncode == 0, done.stdout + done.stderr


def test_every_generated_block_has_exactly_one_pair_of_markers():
    text = DOC.read_text()
    for name in report.blocks():
        assert text.count(f"<!-- {name}:begin -->\n") == 1, name
        assert text.count(f"<!-- {name}:end -->") == 1, name
        assert text.index(f"<!-- {name}:begin -->") < text.index(f"<!-- {name}:end -->")


def test_the_check_fails_when_the_document_drifts(tmp_path, monkeypatch):
    original = DOC.read_text()
    try:
        DOC.write_text(original.replace("<!-- summary:begin -->\n",
                                        "<!-- summary:begin -->\nstale text\n", 1))
        assert _run("--check").returncode == 1
    finally:
        DOC.write_text(original)
    assert _run("--check").returncode == 0


def test_a_missing_marker_pair_stops_the_generator(tmp_path):
    original = DOC.read_text()
    try:
        DOC.write_text(original.replace("<!-- grid:end -->", "", 1))
        done = _run("--check")
        assert done.returncode != 0
        assert "grid" in (done.stdout + done.stderr)
    finally:
        DOC.write_text(original)


def test_the_current_answer_is_at_the_top_and_dated():
    text = DOC.read_text()
    head = text[:4000]
    assert "## Current answer: read this first" in head
    assert re.search(r"\*\*As of \d{4}-\d{2}-\d{2}", head)
    assert text.index("## Current answer: read this first") < text.index("<!-- summary:begin -->")


def test_the_verdict_in_the_document_is_the_one_the_code_computes():
    assert el.conjunction()["verdict"] in DOC.read_text()


def test_the_document_states_that_no_pull_request_exists_and_why():
    head = DOC.read_text()[:6000].lower()
    assert "no pull request" in head
    assert "closed unmerged" in head


def test_the_disease_is_never_named_in_the_new_files():
    # The naming rule for this line: the organ label only, in anything new.
    # The word itself is built here rather than written, so this file passes its own check.
    banned = re.compile("|".join(a + b for a, b in [("osteo", "sarcoma"), ("appen", "dicular")]),
                        re.I)
    for path in [DOC, TOOL, *sorted(PACKAGE.glob("*.py")), *sorted(ROOT.glob("tests/test_bone_*.py"))]:
        assert not banned.search(path.read_text()), path


def test_the_document_reports_the_same_counts_as_the_package():
    text = DOC.read_text()
    for n in (len(st.SITE_ROWS), len(el.ESCAPES), len(el.cells()), len(cu.CANDIDATES)):
        assert str(n) in text


def test_citations_in_the_document_are_rendered_as_links():
    text = DOC.read_text()
    assert "https://pubmed.ncbi.nlm.nih.gov/" in text
    # every PMID is inside a markdown link: "[PMID 1234](https://pubmed...)"
    bare = [m.start() for m in re.finditer(r"PMID \d+", text)
            if not re.match(r"PMID \d+\]\(https://pubmed", text[m.start():])]
    assert not bare, [text[i - 40:i + 20] for i in bare[:3]]
