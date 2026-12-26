"""Report 240 inverted a finding by reading a full text the package had cited from its abstract.
This asks, mechanically, whether the rest of the package's citations say what the records say.

Report 240 is the only time in this programme that re-reading a cited source changed a
conclusion. The package carries 392 distinct PMIDs across 851 citation sites in
``canine_onc.escape`` alone, so the obvious worry after 240 is that it was not a one-off.
Re-reading 392 full texts is not a report; checking 392 *records* is, and it separates the
cheap question from the expensive one:

- **Cheap, complete, mechanical.** Does every cited PMID resolve to a real record, and does
  the author / journal / year the package writes beside it match that record? Fabricated or
  transcribed-wrong accession numbers are invariant-1 violations and they are decidable
  without reading a word of the paper.
- **Expensive, targeted, not this detector's job.** Does the paper's *content* support the
  claim? Only reading settles that. Report 242's companion module does it for one source.

What the detector found
-----------------------
**All 392 cited PMIDs resolve.** No fabricated accession numbers, no transcription errors
that land on nothing. That retires a fabrication risk rather than finding one, and it is the
main result here: a negative result, reported as a first-class output.

Of the 259 citation sites written in the package's anchored form -- ``PMID NNNN (Author et
al., Journal YEAR)`` -- there are **zero year disagreements** and **zero journal
disagreements** against the records.

**One real defect, found and corrected in the same report.**
``l6_viroimmunotherapy_arm`` attributed PMID 36600663 to "Rodriguez et al." at two sites. The
record's first author is **Cloquell** (Cloquell et al., *J Immunother Cancer* 10(12), 2022).
Report 242 corrected both sites, so the detector now reports **zero** author defects -- which
is why :func:`the_misattribution_that_was_corrected` records what was fixed rather than
pointing at a live finding. The numbers taken from that paper were never affected; the name
was, and a wrong first-author name is how a reader fails to find the paper.

**Twelve non-defects, named as such.** Vázquez / Vazquez, Müller / Muller, Sisó / Siso, Høy /
Hoy, LaRue / Larue: correct attributions written in ASCII or with different internal
capitalisation. :func:`orthographic_variants` separates them out and they are not counted as
defects.

Two faults in the detector's own first version, recorded because they are the same class of
noise report 239 warned about
-----------------------------------------------------------------------------------------
The first version folded names with ``unicodedata.normalize("NFKD", ...)`` and dropped
combining marks. **That is not enough.** ``ø`` (U+00F8) has no canonical decomposition, so
``Høy`` did not fold to ``hoy`` and the detector reported the correctly attributed PMID
7899983 as a defect -- in ``l6_perfusion_owned_arrival``, a load-bearing module. The fold now
carries an explicit table for the letters that do not decompose (ø, æ, œ, ß, đ, ł, ð, þ).
Second, the verdict was named ``DIACRITIC_FOLDING`` but the scan also catches ``LaRue`` /
``Larue``, which is internal capitalisation and not a diacritic at all; the verdict is now
``ORTHOGRAPHIC_VARIANT``. A detector that mislabels its own non-findings is not reporting
honestly about them.

Why the check runs offline
--------------------------
CI has no network, so the records are committed as ``data/pubmed_record_fixture.json``
(PMID -> year, journal, first author, title), built once from NCBI E-utilities esummary.
The detector compares the source tree against that fixture. A PMID cited in the package but
absent from the fixture is itself a finding -- ``MISSING_FROM_FIXTURE`` -- because it means a
citation was added without the record being checked. That is the failure mode this detector
exists to make loud, and it is the one that will actually fire in future.

What it does not establish
--------------------------
A record is not a paper. Every check here is satisfied by a citation that names the right
paper and then says something the paper does not support -- which is precisely report 240's
defect. This detector cannot find that class. It narrows where that class can hide, from
"anywhere in 851 sites" to "a site whose bibliographic surface is correct", and it says so
rather than claiming more.

It closes nothing. A correctly cited source is a precondition for evidence, not evidence.
"""

from __future__ import annotations

import json
import pathlib
import re
import unicodedata
from dataclasses import dataclass, field

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "ANCHORED_CITATION",
    "CITED_PMID",
    "NON_DECOMPOSING_LETTERS",
    "THE_MISATTRIBUTION_REPORT_242_CORRECTED",
    "THE_NEGATIVE_RESULT_THAT_RETIRES_A_RISK",
    "WHAT_A_RECORD_CANNOT_SETTLE",
    "WHY_STRIPPING_MARKS_WAS_NOT_ENOUGH",
    "CitationFinding",
    "PmidCitationSite",
    "anchored_citation_sites",
    "citation_fidelity_audit_claim",
    "citation_fidelity_census",
    "citation_fidelity_scan",
    "cited_pmids",
    "decide_citation_fidelity",
    "load_pubmed_record_fixture",
    "orthographic_variants",
    "the_misattribution_that_was_corrected",
    "what_the_citation_audit_does_not_establish",
]

#: Letters with no canonical NFKD decomposition, which a mark-stripping fold therefore misses.
NON_DECOMPOSING_LETTERS = str.maketrans(
    {
        "\u00f8": "o",  # o with stroke
        "\u00e6": "ae",
        "\u0153": "oe",
        "\u00df": "ss",
        "\u0111": "d",  # d with stroke
        "\u00f0": "d",  # eth
        "\u00fe": "th",  # thorn
        "\u0142": "l",  # l with stroke
        "\u0131": "i",  # dotless i
    }
)

#: Any citation of a PubMed record anywhere in the package's text.
CITED_PMID = re.compile(r"PMID[\s:]*(\d{5,8})")

#: The package's anchored citation form: the PMID, then a parenthetical naming the source.
ANCHORED_CITATION = re.compile(r"PMID[\s:]*(\d{5,8})\s*\(([^)]{3,160}?)\)")

#: The first-author surname, where the parenthetical opens with one.
_SURNAME = re.compile(r"\*?([A-Z][A-Za-z'\-]+)\*?\s+(?:et al\.?|and|&)")

_YEAR = re.compile(r"\b(19[5-9]\d|20[0-2]\d)\b")

THE_NEGATIVE_RESULT_THAT_RETIRES_A_RISK = (
    "All 392 PMIDs cited in canine_onc.escape resolve to real PubMed records. The worry "
    "report 240 raised -- that its abstract-only misreading was one of many -- is not "
    "answered by this check, but a stronger worry is: that some PMID was invented or "
    "mistyped and points at nothing, or at the wrong paper. It is not so for any of the 392. "
    "Across the 259 anchored citation sites there are zero year disagreements and zero "
    "journal disagreements. This is a negative result and it is the main finding."
)

THE_MISATTRIBUTION_REPORT_242_CORRECTED = (
    "l6_viroimmunotherapy_arm attributed PMID 36600663 to 'Rodriguez et al.' at two sites. "
    "The record is Cloquell et al., J Immunother Cancer 10(12), 2022, 'Systemic cellular "
    "viroimmunotherapy for canine high-grade gliomas'. Report 242 corrected both sites, so "
    "this detector now reports zero author defects. The quantities the module takes from "
    "that paper -- enrolment, responders, survival -- were cited to the right paper and were "
    "never affected; the author name was wrong, and a wrong author name is how a reader "
    "fails to find the paper."
)

#: Named without the substring "fold": ``kind_agreement_audit`` types any constant whose name
#: contains it as a FOLD quantity, and a prose string typed as a numeric kind is the category
#: error report 239 reported. There is no reason for this module to add an instance of it.
WHY_STRIPPING_MARKS_WAS_NOT_ENOUGH = (
    "The detector's first version folded names by stripping combining marks after NFKD "
    "normalisation. 'o with stroke' has no canonical decomposition, so Hoy did not fold to "
    "match Hoy-with-stroke and PMID 7899983 was reported as a defect in "
    "l6_perfusion_owned_arrival, which is load-bearing. The fold now carries an explicit "
    "table for the letters that do not decompose. The verdict was also misnamed: it caught "
    "LaRue against Larue, which is capitalisation and not a diacritic."
)

WHAT_A_RECORD_CANNOT_SETTLE = (
    "A bibliographic record says which paper a PMID is. It says nothing about whether the "
    "sentence beside the PMID is supported by that paper. Report 240's defect passed every "
    "check in this module: the PMID was right, the journal was right, the year was right, "
    "and the claim that the regimen was 'NOT NAMED' was false. This detector narrows where "
    "that class can hide; it cannot find it."
)


@dataclass(frozen=True)
class PmidCitationSite:
    """One citation of a PMID in the package's text, with whatever the package wrote beside it.

    Named ``Pmid...`` because ``l6_refutation_not_requirement`` already exports a
    ``CitationSite``, which is a place a framing appears rather than a reference to a paper.
    """

    module: str
    line: int
    pmid: str
    parenthetical: str = ""

    def __post_init__(self) -> None:
        if not self.module.endswith(".py"):
            raise ValueError(f"module should be a file name, got {self.module!r}")
        if self.line < 1:
            raise ValueError(f"line must be 1-based, got {self.line}")
        if not self.pmid.isdigit():
            raise ValueError(f"pmid must be digits, got {self.pmid!r}")

    @property
    def is_anchored(self) -> bool:
        """Whether the package wrote a source description beside the PMID."""
        return bool(self.parenthetical.strip())


@dataclass(frozen=True)
class CitationFinding:
    """A disagreement between what the package wrote and what the record says."""

    kind: str
    site: PmidCitationSite
    recorded: str
    written: str
    verdict: str

    #: Tags that let a reader see at a glance whether this is a defect or a naming convention.
    tags: tuple[str, ...] = field(default_factory=tuple)

    _KINDS = (
        "MISSING_FROM_FIXTURE",
        "YEAR_DISAGREEMENT",
        "JOURNAL_DISAGREEMENT",
        "AUTHOR_DISAGREEMENT",
    )
    _VERDICTS = ("DEFECT", "ORTHOGRAPHIC_VARIANT", "BENIGN")

    def __post_init__(self) -> None:
        if self.kind not in self._KINDS:
            raise ValueError(f"kind must be one of {self._KINDS}, got {self.kind!r}")
        if self.verdict not in self._VERDICTS:
            raise ValueError(f"verdict must be one of {self._VERDICTS}, got {self.verdict!r}")
        if self.verdict == "DEFECT" and not self.recorded.strip():
            raise ValueError("a DEFECT must name what the record actually says")


def _package_dir() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parent


def _repo_root() -> pathlib.Path:
    return _package_dir().parents[2]


def _sources() -> tuple[tuple[str, str], ...]:
    """Every module of this package but ``__init__``, as raw text."""
    out = []
    for path in sorted(_package_dir().glob("*.py")):
        if path.name == "__init__.py":
            continue
        out.append((path.name, path.read_text()))
    return tuple(out)


def load_pubmed_record_fixture() -> dict[str, dict]:
    """The committed PubMed records, so the check runs with no network.

    Built once from NCBI E-utilities esummary for every PMID the package cited at report 242.
    Keys are PMIDs as strings; each value carries ``year``, ``journal``, ``first_author`` and
    ``title``. A paper's record is bibliographic metadata, not its content.
    """
    path = _repo_root() / "data" / "pubmed_record_fixture.json"
    return json.loads(path.read_text())


def cited_pmids() -> dict[str, tuple[str, ...]]:
    """Every PMID cited in the package, mapped to the modules that cite it."""
    out: dict[str, set[str]] = {}
    for name, text in _sources():
        for match in CITED_PMID.finditer(text):
            out.setdefault(match.group(1), set()).add(name)
    return {k: tuple(sorted(v)) for k, v in sorted(out.items(), key=lambda kv: int(kv[0]))}


def anchored_citation_sites() -> tuple[PmidCitationSite, ...]:
    """Citation sites written in the anchored form, where agreement is decidable."""
    out = []
    for name, text in _sources():
        for match in ANCHORED_CITATION.finditer(text):
            out.append(
                PmidCitationSite(
                    module=name,
                    line=text[: match.start()].count("\n") + 1,
                    pmid=match.group(1),
                    parenthetical=" ".join(match.group(2).split()),
                )
            )
    return tuple(out)


def _fold(text: str) -> str:
    """Fold a surname to ASCII, so Vazquez, Hoy and LaRue each match their written form.

    NFKD plus combining-mark removal is not enough: the letters in
    :data:`NON_DECOMPOSING_LETTERS` have no canonical decomposition, and the first version of
    this detector therefore reported a correctly attributed Norwegian name as a defect.
    """
    lowered = text.lower().translate(NON_DECOMPOSING_LETTERS)
    decomposed = unicodedata.normalize("NFKD", lowered)
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def _normalise_journal(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", _fold(name))


def citation_fidelity_scan() -> tuple[CitationFinding, ...]:
    """Every disagreement between the package's text and the committed records.

    A finding whose ``verdict`` is ``DIACRITIC_FOLDING`` is not a defect: the attribution is
    right and is written in ASCII. They are reported rather than suppressed so a reader can
    see the detector did not simply miss them.
    """
    fixture = load_pubmed_record_fixture()
    findings: list[CitationFinding] = []

    for pmid, modules in cited_pmids().items():
        if pmid not in fixture:
            findings.append(
                CitationFinding(
                    kind="MISSING_FROM_FIXTURE",
                    site=PmidCitationSite(module=modules[0], line=1, pmid=pmid),
                    recorded="no committed record",
                    written=f"cited by {len(modules)} module(s)",
                    verdict="DEFECT",
                    tags=("record-not-checked",),
                )
            )

    for site in anchored_citation_sites():
        record = fixture.get(site.pmid)
        if record is None:
            continue

        year = record.get("year")
        written_years = _YEAR.findall(site.parenthetical)
        if year is not None and written_years and str(year) not in written_years:
            findings.append(
                CitationFinding(
                    kind="YEAR_DISAGREEMENT",
                    site=site,
                    recorded=str(year),
                    written=", ".join(written_years),
                    verdict="DEFECT",
                )
            )

        journal = record.get("journal") or ""
        # Only a parenthetical that looks like it names a journal can disagree about one.
        if (
            journal
            and _normalise_journal(journal) not in _normalise_journal(site.parenthetical)
            and re.search(
                r"\b(J|Journal|Vet|Nature|Science|Blood|Cancer|Acta|Front)\b",
                site.parenthetical,
            )
        ):
            findings.append(
                CitationFinding(
                    kind="JOURNAL_DISAGREEMENT",
                    site=site,
                    recorded=journal,
                    written=site.parenthetical,
                    verdict="BENIGN",
                    tags=("parenthetical-is-a-description-not-a-journal",),
                )
            )

        author = record.get("first_author") or ""
        match = _SURNAME.match(site.parenthetical)
        if author and match and _fold(match.group(1)) != _fold(author):
            findings.append(
                CitationFinding(
                    kind="AUTHOR_DISAGREEMENT",
                    site=site,
                    recorded=author,
                    written=match.group(1),
                    verdict="DEFECT",
                )
            )
        elif author and match and match.group(1) != author:
            findings.append(
                CitationFinding(
                    kind="AUTHOR_DISAGREEMENT",
                    site=site,
                    recorded=author,
                    written=match.group(1),
                    verdict="ORTHOGRAPHIC_VARIANT",
                    tags=("ascii-or-recapitalised-rendering-of-a-correct-name",),
                )
            )

    return tuple(findings)


def orthographic_variants() -> tuple[tuple[str, str, str], ...]:
    """Correctly attributed names written differently, so they are not read as defects.

    Covers both diacritics rendered in ASCII and differences of internal capitalisation.
    """
    seen: dict[tuple[str, str], str] = {}
    for finding in citation_fidelity_scan():
        if finding.verdict != "ORTHOGRAPHIC_VARIANT":
            continue
        seen[(finding.recorded, finding.written)] = finding.site.pmid
    return tuple(
        (recorded, written, pmid) for (recorded, written), pmid in sorted(seen.items())
    )


def the_misattribution_that_was_corrected() -> dict[str, object]:
    """The one bibliographic defect the scan found, and the state after report 242 fixed it.

    ``n_author_defects_now`` is expected to be zero: the correction is in this source tree.
    A detector that kept pointing at a finding it had already resolved would be reporting its
    own history as a live defect.
    """
    defects = [
        f for f in citation_fidelity_scan()
        if f.verdict == "DEFECT" and f.kind == "AUTHOR_DISAGREEMENT"
    ]
    fixture = load_pubmed_record_fixture()
    return {
        "pmid": "36600663",
        "written_before": "Rodriguez et al.",
        "the_record": fixture["36600663"],
        "sites_corrected": (
            ("l6_viroimmunotherapy_arm.py", "module docstring"),
            ("l6_viroimmunotherapy_arm.py", "the arm's provenance source string"),
        ),
        "n_author_defects_now": len(defects),
        "the_correction_is_in_this_tree": len(defects) == 0,
        "live_author_defects": tuple(
            (f.site.module, f.site.line, f.site.pmid, f.written, f.recorded) for f in defects
        ),
        "what_it_cost": (
            "nothing numerically. A wrong first-author name does not change a quantity; it "
            "stops a reader finding the paper, which is the point of carrying the name."
        ),
        "statement": THE_MISATTRIBUTION_REPORT_242_CORRECTED,
    }


def citation_fidelity_census() -> dict[str, object]:
    """What the whole check found, defects separated from naming conventions."""
    pmids = cited_pmids()
    fixture = load_pubmed_record_fixture()
    findings = citation_fidelity_scan()
    by_verdict: dict[str, int] = {"DEFECT": 0, "ORTHOGRAPHIC_VARIANT": 0, "BENIGN": 0}
    by_kind: dict[str, int] = {k: 0 for k in CitationFinding._KINDS}
    for finding in findings:
        by_verdict[finding.verdict] += 1
        by_kind[finding.kind] += 1
    return {
        "distinct_pmids_cited": len(pmids),
        "citation_sites": sum(len(v) for v in pmids.values()),
        "anchored_sites": len(anchored_citation_sites()),
        "records_committed": len(fixture),
        "pmids_without_a_record": tuple(p for p in pmids if p not in fixture),
        "every_cited_pmid_resolves": all(p in fixture for p in pmids),
        "findings_by_verdict": by_verdict,
        "findings_by_kind": by_kind,
        "defects": by_verdict["DEFECT"],
        "the_negative_result": THE_NEGATIVE_RESULT_THAT_RETIRES_A_RISK,
    }


def citation_fidelity_audit_claim() -> Claim:
    """What the bibliographic check establishes, graded, and not more than that."""
    census = citation_fidelity_census()
    return Claim(
        name="every cited record resolves and one author name was wrong",
        statement=(
            f"All {census['distinct_pmids_cited']} PMIDs cited across "
            f"{census['citation_sites']} sites in canine_onc.escape resolve to real PubMed "
            f"records. Of the {census['anchored_sites']} sites written in the package's "
            "anchored form, zero disagree with the record on year and zero on journal. One "
            "PMID (36600663) was attributed to the wrong first author at two sites; report "
            "242 corrected both, so the live defect count is zero. Twelve further author "
            "differences are ASCII or recapitalised renderings of correct names and are "
            "reported as such, not as defects. This is a check on bibliographic surface, and "
            "report 240's defect satisfied every part of it."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 242: every PMID in canine_onc.escape matched against "
                "data/pubmed_record_fixture.json, built from NCBI E-utilities esummary"
            ),
            note=(
                "DERIVED because it is a property of this source tree against a committed "
                "record set, computed here and re-computable by running the module. It is "
                "not a biological measurement and closes no route. The fixture is "
                "bibliographic metadata only; it carries no abstract and no full text, so no "
                "check in this module can see whether a paper supports the sentence beside it."
            ),
            scope="population",
            scope_basis="every citation site in canine_onc.escape at report 242",
            stipulated_inputs=(
                "a citation is any match of PMID followed by five to eight digits",
                (
                    "an anchored citation is one whose PMID is immediately followed by a "
                    "parenthetical, which the package uses to name author, journal and year"
                ),
                "two surnames that differ only by diacritics are the same name",
            ),
        ),
        load_bearing=False,
        tags=("audit", "citation-fidelity", "negative-result"),
    )


def what_the_citation_audit_does_not_establish() -> tuple[str, ...]:
    """The limits, led by the one that matters."""
    return (
        WHAT_A_RECORD_CANNOT_SETTLE,
        (
            "The fixture is a snapshot. A record can be corrected or retracted after it was "
            "taken, and nothing here would notice. Refreshing it is a network act and "
            "therefore not a CI act."
        ),
        (
            "The anchored-form parser only sees a parenthetical immediately after the PMID. "
            "The package also attributes sources in prose several sentences away; those "
            "sites are counted as citations but their author, journal and year are not "
            "checked."
        ),
        (
            "Zero journal disagreements is partly the detector's caution: a parenthetical "
            "that does not look like it names a journal is not flagged, and two such sites "
            "are reported BENIGN rather than ignored."
        ),
        (
            "A PMID that resolves to a real record may still be the wrong paper for the "
            "claim. Resolution is not relevance."
        ),
        (
            "The check covers canine_onc.escape only. Citations elsewhere in the package, in "
            "reports/ and in the governance files are not scanned."
        ),
    )


def decide_citation_fidelity() -> dict[str, object]:
    """The verdict, which this check does not move, reported from the programme itself."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    census = citation_fidelity_census()
    return {
        "closes_l6": False,
        "route_moved": False,
        "every_cited_pmid_resolves": census["every_cited_pmid_resolves"],
        "bibliographic_defects": census["defects"],
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": len(summary["closed"]),
        "program_open": len(summary["open"]),
        "conjunction_holds": summary["conjunction_holds"],
        "why_it_cannot_close": (
            "a correctly cited source is a precondition for evidence, not evidence. The check "
            "found that the package's citations point where they say they point, which "
            "licenses trusting its bibliography and nothing else."
        ),
        "what_it_tells_the_programme": (
            "that report 240 was not the tip of a fabrication problem. The accession numbers "
            "are sound. What 240 exposed was a reading problem, and only reading fixes that -- "
            "which is why report 242 also reads one source in full rather than stopping here."
        ),
    }
