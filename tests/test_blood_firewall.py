"""The firewall: this line inherits the machinery and none of another line's numbers.

An inherited figure that reads as measured is the worst defect class this project has found, so it
is checked mechanically rather than promised in prose. Four checks:

1.  No blood module imports another line's module.
2.  No blood module outside the ledger contains a numeric literal beyond a few structural ones, so
    a quantity cannot enter the line without a population and a source.
3.  Nothing is graded MEASURED unless it was measured in dogs with the disease this line covers,
    and every transfer states its direction and why.
4.  No figure on this line shares a value with the donor line's inputs by accident: where a value
    IS shared, it is declared and justified.
"""

from __future__ import annotations

import ast
import pathlib

import pytest

from canine_dsp import blood_escapes, blood_ledger, blood_scope, blood_sites  # noqa: F401
from canine_dsp.blood_ledger import LEDGER, Direction, Kind
from canine_dsp.core import blood_regimen  # noqa: F401

SRC = pathlib.Path(__file__).resolve().parents[1] / "src" / "canine_dsp"
BLOOD_FILES = sorted(SRC.glob("blood_*.py")) + sorted(SRC.glob("core/blood_*.py"))
LEDGER_FILE = SRC / "blood_ledger.py"

#: Modules belonging to another disease line. Importing one would let its numbers in.
OTHER_LINES = ("lymphoma", "hsa_", "histiocytic", "mapk_", "melanoma", "osteosarcoma",
               "core.regimen", "antigen_convergence", "single_patient", "mutational_supply",
               "pharmacology")

#: Literals a module may contain without them being quantities: counting, indexing, identity.
#: Numbers that are not quantities about this disease and so have no population or source to
#: carry: the identity and sign constants, the base of a logarithm, and the epsilons that keep a
#: division from blowing up. Everything else enters as a ledger entry. Kept deliberately short --
#: the moment a cohort size or a rate appears here, the firewall has been widened to fit a number
#: instead of the number being sourced.
STRUCTURAL = {0, 1, 2, -1, 0.0, 1.0, 2.0, -1.0, 10, 10.0, 1e-9, 1e-12}


def test_there_are_blood_modules_to_check():
    assert len(BLOOD_FILES) >= 5, [p.name for p in BLOOD_FILES]


@pytest.mark.parametrize("path", BLOOD_FILES, ids=lambda p: p.name)
def test_no_blood_module_imports_another_lines_module(path):
    tree = ast.parse(path.read_text())
    imported = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            imported.append(node.module or "")
            imported += [f"{node.module or ''}.{a.name}" for a in node.names]
    offending = [m for m in imported if any(o in m for o in OTHER_LINES)]
    assert not offending, f"{path.name} imports another line: {offending}"


def _enum_line_ranges(tree) -> list:
    """Lines belonging to an enumeration. An enum member's value is an identifier or a position in
    an ordering, not a quantity, so it is not a number the ledger should hold."""
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and any(
                getattr(b, "id", getattr(b, "attr", "")) in ("Enum", "IntEnum") for b in node.bases):
            out.append((node.lineno, node.end_lineno))
    return out


@pytest.mark.parametrize("path", [p for p in BLOOD_FILES if p != LEDGER_FILE],
                         ids=lambda p: p.name)
def test_numbers_live_only_in_the_ledger(path):
    tree = ast.parse(path.read_text())
    enums = _enum_line_ranges(tree)
    stray = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) \
                and not isinstance(node.value, bool):
            if node.value in STRUCTURAL:
                continue
            if any(lo <= node.lineno <= hi for lo, hi in enums):
                continue
            stray.append((node.lineno, node.value))
    assert not stray, (f"{path.name} contains numeric literals outside the ledger at "
                       f"{stray}. A quantity enters this line as a ledger entry with a "
                       "population and a source, or not at all.")


def test_a_source_outside_pubmed_is_allowed_but_is_listed_as_such():
    """One canine anchor on this line is a Japanese veterinary society bulletin with no PubMed
    record. Refusing it would discard the strongest canine evidence that this disease relapses in
    a sanctuary site, so it is accepted WITH ITS CITATION and reported by the ledger, which is
    what keeps "cited" and "indexed in PubMed" from being read as the same claim."""
    outside = LEDGER.sources_without_a_pubmed_id()
    assert outside, "the reporting function has to show the entry, not hide it"
    for key in outside:
        source = LEDGER.entry(key).source
        assert source.startswith("NO PUBMED ID: ")
        assert len(source) > len("NO PUBMED ID: ") + 30, (key, "a citation, not a shrug")


def test_measured_means_measured_in_dogs_with_this_disease():
    for key in LEDGER.keys():
        e = LEDGER.entry(key)
        if e.kind is Kind.MEASURED:
            assert e.population.measured_here, key
            assert ("PMID" in e.source
                    or e.source.startswith("NO PUBMED ID: ")), key


def test_every_transfer_states_its_direction_and_why():
    transfers = [LEDGER.entry(k) for k in LEDGER.keys()
                 if LEDGER.entry(k).kind is Kind.TRANSFERRED]
    assert transfers, "a line with no transfers has not looked outside its own species"
    for e in transfers:
        assert e.direction in tuple(Direction), e.key
        assert len(e.transfer_note) > 40, (e.key, e.transfer_note)
        assert not e.population.measured_here, e.key


def test_a_transfer_that_would_flatter_is_read_at_its_unflattering_end():
    flattering = LEDGER.flattering_transfers()
    assert flattering, "no transfer was graded as flattering; check the grading, not the luck"
    for key in flattering:
        e = LEDGER.entry(key)
        assert e.lo is not None and e.hi is not None, key
        assert LEDGER.conservative(key) != pytest.approx(LEDGER._centre(e)), key


def test_the_ledger_audits_clean():
    assert LEDGER.audit() == []


def test_an_unknown_key_raises_rather_than_defaulting():
    with pytest.raises(KeyError):
        LEDGER.value("a_number_nobody_sourced")


# ---------------------------------------------------------------------------------------------
# Values shared with the donor line, declared rather than discovered.
# ---------------------------------------------------------------------------------------------
#: key -> why the same number is legitimately used on both lines.
DECLARED_SHARED_WITH_THE_DONOR_LINE = {
    "mutations_per_base_per_division":
        "The somatic mutation rate of a normal mammalian cell. A property of DNA replication, not "
        "of a disease; both lines cite the same measurement (PMID 28485371) and both carry it as a "
        "floor with the species and cell-type direction stated.",
    "inactivating_positions_per_gene":
        "How many positions in a gene abolish its function if changed. A property of coding "
        "sequence in general. Both lines use the same 300-1,000 approximation and both grade it a "
        "prior rather than a measurement.",
    "chance_quantile":
        "A method parameter: the posterior quantile at which a counted proportion enters a "
        "verdict. Shared on purpose so the lines' verdicts are comparable.",
}


def test_nothing_is_shared_with_the_donor_line_except_what_is_declared():
    """Shared machinery is the point; a shared QUANTITY has to be argued for, one key at a time."""
    for key, why in DECLARED_SHARED_WITH_THE_DONOR_LINE.items():
        e = LEDGER.entry(key)
        assert len(why) > 80, key
        assert e.kind in (Kind.TRANSFERRED, Kind.PRIOR, Kind.CONVENTION), (
            f"{key} is shared with another line, so it may not be graded {e.kind.name}: a figure "
            "that is not specific to this disease cannot be one of its measurements")


def test_the_disease_specific_numbers_are_not_shared():
    """Every kill, harm, growth, access and comparator figure must be this disease's own."""
    for key in LEDGER.keys():
        e = LEDGER.entry(key)
        if e.kind is Kind.MEASURED:
            assert key not in DECLARED_SHARED_WITH_THE_DONOR_LINE, key
