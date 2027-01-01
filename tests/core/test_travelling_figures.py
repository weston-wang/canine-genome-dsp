"""A figure that travels between records must carry its pointer in every record it lands in.

WHY THIS IS A TEST AND NOT ANOTHER SWEEP. Every reference pass on this line has been a SNAPSHOT: it
read the record as it stood and reported what was wrong with it. A snapshot cannot cover a record
written afterwards, which is exactly how two defects survived their own corrections by hours on
2026-12-31 -- the wrong pointer for the deletion frequency was replaced in the module where it was
found and left standing in four others, and two ledger rows went on reading "gated on an immunostain"
after the prose had retired that gate. A test runs on every later commit; a sweep never runs again.

WHAT IT CHECKS. For each figure below that is stated in more than one module, every PROSE record that
states the figure IN THE CONTEXT OF ITS CLAIM must name the paper reporting it. A record is a
docstring paragraph or a comment block, because that is the unit a reader checks.

AND THE STRUCTURAL CAUSE. A record holding two claims and one pointer attaches that pointer to
whichever claim the reader happens to check, which is the same bundling fault as a site row holding
two organs, one level down. test_a_record_does_not_bundle_two_claims_behind_one_pointer fails on it.

Matching figures by their digits alone is useless here and the collisions are instructive: 46% is a
lomustine response rate AND a neuropathy incidence, 44 is a median in days AND a stable-disease
share, 0.077 is a margin per day AND an endophthalmitis rate per injection. The same digits carry
different claims, which is the reason a pointer has to attach to the CLAIM and not to the number.
"""
from __future__ import annotations

import ast
import io
import pathlib
import re
import tokenize
from dataclasses import dataclass

SRC = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp"

#: A pointer that was corrected. It may appear only in a record that says it is wrong.
RETRACTED = {
    "21341759": "a molecular-dynamics paper on graphene nanostructures, cited for the canine "
                "deletion frequency until 2026-12-31. The number it carried was right, which is "
                "why every on-topic citation check passed it.",
}


@dataclass(frozen=True)
class Figure:
    claim: str
    figure: str   # the figure as it is written
    context: str  # what identifies the CLAIM, so a digit collision is not a match
    pmid: str


REPORTED_FIGURES: tuple[Figure, ...] = (
    Figure("standard of care, median 44 days",
           r"44[- ]day|median of 44|44 DAYS", r"median|benchmark|standard of care", "31919895"),
    Figure("segment-level CFA11q16 deletion, 62.8% at any zygosity",
           r"62\.8", r"deletion|CFA11q16|CDKN2A|MTAP", "21615919"),
    Figure("homozygous loss of that locus, 2 of 46 = 4.3%",
           r"4\.3%|2 of 46", r"homozygous|both copies|BOTH copies|zygosity", "21615919"),
    Figure("the marrow growth bar, 0.0807/day",
           r"0\.0807", r"bar|marrow|thrombocytopeni", "17338159"),
    Figure("lomustine response, 46% in 56 dogs",
           r"46%", r"response rate|response in 56", "17338159"),
    Figure("lomustine prospective response, 29% in 21 dogs",
           r"29%", r"prospectiv", "21155191"),
    Figure("thrombocytopenia at presentation, 56.7% of disseminated cases",
           r"56\.7%", r"thrombocytopeni", "36136714"),
    Figure("mebendazole dog plasma AUC 2,119 against spinal fluid 87",
           r"2,?119", r"AUC|plasma", "37701529"),
    Figure("ocular disease, survival 5 days to 6 months after enucleation",
           r"5 days to 6 months|5 DAYS TO 6 MONTHS", r"enucleation|ocular", "17445080"),
    Figure("mebendazole grade 3 hepatotoxicity, 4 of 15",
           r"4 of 15|4/15", r"hepatotox|liver|grade 3", "33506200"),
    Figure("craniotomy, 21 deaths of 160 dogs within 30 days",
           r"\b160\b", r"craniotom|cytoreductive surgery", "30668253"),
)


def _prose_records(path: pathlib.Path) -> list[str]:
    """The unit a reader checks a pointer in.

    A record is one whole STATEMENT that contains prose, or one run of comment lines. Implicitly
    concatenated string literals are one statement and therefore one record, which matters: this
    codebase writes a claim and its pointer across several adjacent literals, and splitting them per
    token would have reported a pointer two lines away as missing.
    """
    src = path.read_text()
    out: list[str] = []
    try:
        tree = ast.parse(src)
        toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    except (SyntaxError, tokenize.TokenError, IndentationError):  # pragma: no cover
        return [src]

    for node in ast.walk(tree):
        if not isinstance(node, ast.stmt):
            continue
        if not any(isinstance(n, ast.Constant) and isinstance(n.value, str)
                   for n in ast.walk(node)):
            continue
        seg = ast.get_source_segment(src, node)
        if not seg:
            continue
        # A long table-like statement is split on blank lines; a claim and its pointer are never
        # separated by one.
        out.extend(re.split(r"\n\s*\n", seg))

    run: list[str] = []
    for tok in toks:
        if tok.type == tokenize.COMMENT:
            run.append(tok.string)
        elif tok.type not in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT):
            if run:
                out.append("\n".join(run))
                run = []
    if run:
        out.append("\n".join(run))
    return out


def _modules() -> list[pathlib.Path]:
    return sorted(p for p in SRC.rglob("*.py") if "__pycache__" not in str(p))


#: How close the words identifying the claim must sit to the figure itself. A long table-like
#: statement mentions many things; only a context word NEAR the figure says this occurrence is that
#: claim rather than a digit collision.
NEAR = 240


#: TWO PAPERS CAN REPORT THE SAME PERCENTAGE IN DOGS. The lomustine response share (46% of 56 dogs)
#: and the checkpoint antibody's mast-cell response share (46% of 26 dogs) collide on the digits and on
#: the word "dogs", so context alone cannot tell them apart. Where ANOTHER paper's pointer sits beside
#: the figure, the occurrence belongs to that paper and this guard must not claim it: a figure attached
#: to the WRONG paper is a different defect, caught by the citation-subject screen. What stays caught
#: here, which is what this guard is for, is A FIGURE WITH NO POINTER ANYWHERE NEAR IT.
_ANY_POINTER = re.compile(r"PMID\s*(\d+)")


def _claims_in(record: str) -> list[Figure]:
    found = []
    for f in REPORTED_FIGURES:
        for m in re.finditer(f.figure, record):
            window = record[max(0, m.start() - NEAR):m.end() + NEAR]
            if not re.search(f.context, window):
                continue
            others = {p for p in _ANY_POINTER.findall(window) if p != f.pmid}
            if others and f.pmid not in window:
                continue
            found.append(f)
            break
    return found


def test_every_travelling_figure_carries_its_pointer_where_it_lands():
    missing = []
    for path in _modules():
        for record in _prose_records(path):
            for fig in _claims_in(record):
                if fig.pmid not in record:
                    missing.append(f"{path.name}: {fig.claim} stated without PMID {fig.pmid} in "
                                   f"-> {record.strip()[:120]!r}")
    assert not missing, (
        "A figure is stated without the paper that reports it, in the same record:\n"
        + "\n".join(missing))


def test_a_record_does_not_bundle_two_claims_behind_one_pointer():
    """The structural cause, one level down from a site row that held two organs."""
    bundled = []
    for path in _modules():
        for record in _prose_records(path):
            claims = _claims_in(record)
            needed = {f.pmid for f in claims}
            if len(claims) >= 2 and len(needed) > len({p for p in needed if p in record}):
                bundled.append(f"{path.name}: {[f.claim for f in claims]} share "
                               f"{sorted(p for p in needed if p in record)}")
    assert not bundled, (
        "A record states two claims and carries fewer pointers than claims, so the pointer "
        "attaches to whichever claim the reader checks:\n" + "\n".join(bundled))


def test_a_retracted_pointer_appears_only_where_it_is_named_as_wrong():
    """Read over a neighbourhood of the raw file, because a correction is usually written in the
    sentences around the quoted wrong pointer rather than in the same literal."""
    live = []
    for path in _modules():
        src = path.read_text()
        for pmid, why in RETRACTED.items():
            for m in re.finditer(re.escape(pmid), src):
                near = src[max(0, m.start() - 600):m.end() + 600]
                if not re.search(r"graphene|wrong|WRONG|21615919|retract", near):
                    live.append(f"{path.name}: PMID {pmid} cited as a live source ({why}) at "
                                f"-> {src[max(0, m.start() - 90):m.end() + 40]!r}")
    assert not live, "\n".join(live)


def test_no_module_still_gates_anything_on_a_stain_being_run():
    """Wes, 2026-12-31: 'I don't want test based module'. The prose retired this gate hours before
    four modules stopped saying it, which is the same snapshot hole this file exists to close."""
    gated = []
    pattern = re.compile(r"(stain|immunostain)[^.]{0,80}(remains the gate|is the gate|gates (the|this))"
                         r"|gated on (the |one )?(MTAP )?(immuno)?stain", re.I)
    for path in _modules():
        for record in _prose_records(path):
            if pattern.search(record) and not re.search(r"NO STAIN GATES|gate is gone|no longer|"
                                                        r"until 2026-12-31|prior", record, re.I):
                gated.append(f"{path.name}: -> {record.strip()[:140]!r}")
    assert not gated, ("A module still defers to a test being run:\n" + "\n".join(gated))


def test_the_collision_narrowing_did_not_defang_the_pointer_guard():
    """The narrowing above must catch strictly less than before and nothing that matters. Three cases,
    asserted together so a later session cannot read it as a weakening:

      * a figure with NO pointer anywhere near it is still claimed and still fails -- the whole point;
      * a figure sitting beside its OWN pointer is claimed and passes, as before;
      * the SAME digits reported by a DIFFERENT paper, beside that paper's pointer, is no longer
        claimed, which is the false positive the narrowing exists for.
    """
    fig = next(f for f in REPORTED_FIGURES if f.pmid == "17338159")
    bare = "the lomustine response rate, 46%, is what the count runs on"
    beside_another = ("objective response rate 20% in 25 dogs with melanoma and 46% in 26 dogs with "
                      "mast cell tumour (PMID 42247661)")
    beside_its_own = f"the lomustine response rate, 46% (PMID {fig.pmid})"

    assert _claims_in(bare) and fig.pmid not in bare, "a figure with no pointer must still fail"
    assert not _claims_in(beside_another), "another paper's identical figure must not be claimed"
    claimed = _claims_in(beside_its_own)
    assert claimed and fig.pmid in beside_its_own, "a figure with its own pointer must pass"
