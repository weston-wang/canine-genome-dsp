"""L6 brake axis: which of this chain's cross-species transfers are licensed.

Reports 171-175 priced a CD47-SIRPa brake-relief arm using three numbers that
were all measured in **human** cells and carried into a canine programme:

1. the SHP2 inhibitor potency (ChEMBL ``CHEMBL3864``, human enzyme) that report
   174 converted into a concentration requirement;
2. the two-site Hill exponent ``n = 2`` that report 174 took from a statement
   that MYH9 has two essential tyrosines;
3. the ``12.16``-fold total synaptic suppression (report 171's
   ``TOTAL_SUPPRESSION``) that every relief-depth figure is expressed against.

Invariant 2 of ``AGENTS.md`` permits human data as transfer input but forbids
substituting it for a missing canine value without an explicit, auditable basis.
``canine_onc.orthology`` enforces that rule at the level of *gene mapping*, and
its own limitations note says mapping is not interchangeability -- "even
one-to-one orthologs may not be functionally equivalent" -- and pushes the
functional question to downstream layers. This module is that downstream layer
for the brake axis: it asks, residue by residue, whether each transfer has a
structural basis, using **canine sequence**, which is canine data and not a
transfer.

Method
------
Sequences are vendored (``data/vendored/brake_axis_sequences/brake_axis.fasta``) so
the analysis runs offline and in CI; accessions, organisms and lengths are
pinned in ``BRAKE_AXIS_SEQUENCES``. Human/canine pairs are aligned with a banded
global Needleman-Wunsch (BLOSUM62, linear gap ``-11``). Banding is an
*assumption*, not a convenience: the band must be wider than the largest indel,
so ``align_orthologues`` refuses any alignment whose optimal path reaches the
band edge rather than silently returning a truncated optimum.

The SHP099 contact set is not quoted from prose. It is computed from the
deposited coordinates of PDB ``5EHR`` (ligand ``5OD``) at a 4.5 A heavy-atom
cutoff; the asymmetric unit holds two independent copies and both give the same
17 residues, which is the control that the set is the binding site rather than a
packing artefact. Those positions are recorded here with their human residue
identities so the mapping can be checked without re-downloading the structure.

What this module can and cannot settle
--------------------------------------
Conservation of a drug-contact surface removes a *named falsifier* for a potency
transfer; it does not prove equal potency, because binding also depends on
second-shell residues and on conformational dynamics that sequence identity does
not report. Conservation is therefore graded as a licence to transfer, never as
a measurement of the transferred quantity. Nothing here measures the canine
brake magnitude, and this module does not move route L6.

Limitations
-----------
- Canine entries for PTPN11, SIRPA, CD47 and PTPN6 are unreviewed (TrEMBL)
  automatic annotations. Every conclusion below is therefore reported across
  *all* canine annotations of the gene, and is only stated where they agree.
  Canine MYH9 (``Q258K2``) is reviewed.
- Percent identity is not a quantitative predictor of affinity change. A
  divergent interface flags a transfer as unsafe; it does not say by how much,
  nor in which direction.
- The brake-magnitude sensitivity band is **stipulated**, not measured, and is
  checked against report 150's rule before any conclusion is drawn from it.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

__all__ = [
    "BANDED_ALIGNMENT_HALF_WIDTH",
    "BRAKE_AXIS_SEQUENCES",
    "BRAKE_MAGNITUDE_STIPULATED_FOLD_BAND",
    "GAP_PENALTY",
    "MYH9_CITED_ESSENTIAL_TYROSINES",
    "SHP099_CONTACT_CUTOFF_ANGSTROM",
    "SHP099_CONTACT_POSITIONS",
    "SHP099_LIGAND_CODE",
    "SHP099_PDB_ID",
    "SIRPA_ITIM_TYROSINES",
    "Alignment",
    "ConservationRow",
    "TransferLicence",
    "align_orthologues",
    "allosteric_pocket_conservation",
    "brake_axis_conservation_claim",
    "brake_axis_sequence",
    "conservation_gradient",
    "decide_brake_axis_conservation",
    "engagement_requirement_monte_carlo",
    "myh9_tyrosine_census",
    "report_150_check_on_the_stipulated_band",
    "sirpa_itim_conservation",
    "the_cited_tyrosine_pair_does_not_map",
    "transfer_licences",
    "what_sequence_cannot_license",
]

GAP_PENALTY = -11
BANDED_ALIGNMENT_HALF_WIDTH = 32

SHP099_PDB_ID = "5EHR"
SHP099_LIGAND_CODE = "5OD"
SHP099_CONTACT_CUTOFF_ANGSTROM = 4.5

#: Residues within 4.5 A of SHP099 in PDB 5EHR, in human PTPN11 (Q06124)
#: numbering, with the human residue identity at each position. Computed from
#: the deposited coordinates; chains A and B of the asymmetric unit give this
#: same set independently.
SHP099_CONTACT_POSITIONS = (
    (108, "T"), (110, "E"), (111, "R"), (113, "F"), (114, "H"),
    (218, "T"), (219, "T"), (249, "E"), (250, "E"), (253, "T"),
    (254, "L"), (257, "Q"), (489, "D"), (491, "P"), (492, "K"),
    (495, "Q"), (511, "Y"),
)

#: UniProt P78324 annotates four SH2-binding (ITIM) motifs in the SIRPa
#: cytoplasmic tail with phosphotyrosines at these positions.
SIRPA_ITIM_TYROSINES = (429, 453, 470, 496)

#: The pair that report 174 relied on for its two-site exponent, as cited.
MYH9_CITED_ESSENTIAL_TYROSINES = (277, 1805)

#: Multiplicative band swept around report 171's 12.16-fold total suppression.
#: STIPULATED, not measured -- see report_150_check_on_the_stipulated_band().
BRAKE_MAGNITUDE_STIPULATED_FOLD_BAND = (0.5, 2.0)

#: accession -> (organism, gene, reviewed, length)
BRAKE_AXIS_SEQUENCES = {
    "Q06124": ("Homo sapiens", "PTPN11", True, 593),
    "A0A8I3PMT9": ("Canis lupus familiaris", "PTPN11", False, 597),
    "A0A4D6PF96": ("Canis lupus familiaris", "PTPN11", False, 593),
    "A0A8I3P833": ("Canis lupus familiaris", "PTPN11", False, 593),
    "P35579": ("Homo sapiens", "MYH9", True, 1960),
    "Q258K2": ("Canis lupus familiaris", "MYH9", True, 1960),
    "P78324": ("Homo sapiens", "SIRPA", True, 504),
    "A0A8I3S2M3": ("Canis lupus familiaris", "SIRPA", False, 506),
    "A0A8I3P880": ("Canis lupus familiaris", "SIRPA", False, 504),
    "Q08722": ("Homo sapiens", "CD47", True, 323),
    "A0A8I3S8N4": ("Canis lupus familiaris", "CD47", False, 317),
    "A0A8I3PHN5": ("Canis lupus familiaris", "CD47", False, 303),
    "A0A8I3PM50": ("Canis lupus familiaris", "CD47", False, 308),
    "A0A8I3PM61": ("Canis lupus familiaris", "CD47", False, 310),
    "A0A8I3Q1L7": ("Canis lupus familiaris", "CD47", False, 299),
    "P29350": ("Homo sapiens", "PTPN6", True, 595),
    "A0A8I3PWC6": ("Canis lupus familiaris", "PTPN6", False, 597),
}

_B62_RAW = """A R N D C Q E G H I L K M F P S T W Y V B Z X
A  4 -1 -2 -2  0 -1 -1  0 -2 -1 -1 -1 -1 -2 -1  1  0 -3 -2  0 -2 -1  0
R -1  5  0 -2 -3  1  0 -2  0 -3 -2  2 -1 -3 -2 -1 -1 -3 -2 -3 -1  0 -1
N -2  0  6  1 -3  0  0  0  1 -3 -3  0 -2 -3 -2  1  0 -4 -2 -3  3  0 -1
D -2 -2  1  6 -3  0  2 -1 -1 -3 -4 -1 -3 -3 -1  0 -1 -4 -3 -3  4  1 -1
C  0 -3 -3 -3  9 -3 -4 -3 -3 -1 -1 -3 -1 -2 -3 -1 -1 -2 -2 -1 -3 -3 -2
Q -1  1  0  0 -3  5  2 -2  0 -3 -2  1  0 -3 -1  0 -1 -2 -1 -2  0  3 -1
E -1  0  0  2 -4  2  5 -2  0 -3 -3  1 -2 -3 -1  0 -1 -3 -2 -2  1  4 -1
G  0 -2  0 -1 -3 -2 -2  6 -2 -4 -4 -2 -3 -3 -2  0 -2 -2 -3 -3 -1 -2 -1
H -2  0  1 -1 -3  0  0 -2  8 -3 -3 -1 -2 -1 -2 -1 -2 -2  2 -3  0  0 -1
I -1 -3 -3 -3 -1 -3 -3 -4 -3  4  2 -3  1  0 -3 -2 -1 -3 -1  3 -3 -3 -1
L -1 -2 -3 -4 -1 -2 -3 -4 -3  2  4 -2  2  0 -3 -2 -1 -2 -1  1 -4 -3 -1
K -1  2  0 -1 -3  1  1 -2 -1 -3 -2  5 -1 -3 -1  0 -1 -3 -2 -2  0  1 -1
M -1 -1 -2 -3 -1  0 -2 -3 -2  1  2 -1  5  0 -2 -1 -1 -1 -1  1 -3 -1 -1
F -2 -3 -3 -3 -2 -3 -3 -3 -1  0  0 -3  0  6 -4 -2 -2  1  3 -1 -3 -3 -1
P -1 -2 -2 -1 -3 -1 -1 -2 -2 -3 -3 -1 -2 -4  7 -1 -1 -4 -3 -2 -2 -1 -2
S  1 -1  1  0 -1  0  0  0 -1 -2 -2  0 -1 -2 -1  4  1 -3 -2 -2  0  0  0
T  0 -1  0 -1 -1 -1 -1 -2 -2 -1 -1 -1 -1 -2 -1  1  5 -2 -2  0 -1 -1  0
W -3 -3 -4 -4 -2 -2 -3 -2 -2 -3 -2 -3 -1  1 -4 -3 -2 11  2 -3 -4 -3 -2
Y -2 -2 -2 -3 -2 -1 -2 -3  2 -1 -1 -2 -1  3 -3 -2 -2  2  7 -1 -3 -2 -1
V  0 -3 -3 -3 -1 -2 -2 -3 -3  3  1 -2  1 -1 -2 -2  0 -3 -1  4 -3 -2 -1
B -2 -1  3  4 -3  0  1 -1  0 -3 -4  0 -3 -3 -2  0 -1 -4 -3 -3  4  1 -1
Z -1  0  0  1 -3  3  4 -2  0 -3 -3  1 -1 -3 -1  0 -1 -3 -2 -2  1  4 -1
X  0 -1 -1 -1 -2 -1 -1 -1 -1 -1 -1 -1 -1 -1 -2  0  0 -2 -1 -1 -1 -1 -1"""


def _blosum62() -> dict[tuple[str, str], int]:
    lines = _B62_RAW.strip().split("\n")
    header = lines[0].split()
    table: dict[tuple[str, str], int] = {}
    for line in lines[1:]:
        parts = line.split()
        for col, val in zip(header, parts[1:], strict=True):
            table[(parts[0], col)] = int(val)
    return table


_B62 = _blosum62()


def _score(a: str, b: str) -> int:
    hit = _B62.get((a, b))
    if hit is None:
        hit = _B62.get((b, a))
    return -4 if hit is None else hit


#: Where the vendored FASTA lives, in preference order. The first is tracked in the
#: repository (``data/raw`` is gitignored, so a file left there is invisible to CI --
#: the defect report 183 fixed); the second is kept so an existing local download of
#: the same sequences still resolves.
_SEQUENCE_FILE_CANDIDATES: tuple[tuple[str, ...], ...] = (
    ("data", "vendored", "brake_axis_sequences", "brake_axis.fasta"),
    ("data", "raw", "brake_axis_sequences", "brake_axis.fasta"),
)


def _sequence_file() -> Path:
    """Resolve the vendored FASTA, trying the repository root then the cwd."""
    root = Path(__file__).resolve().parents[3]
    for parts in _SEQUENCE_FILE_CANDIDATES:
        for candidate in (root.joinpath(*parts), Path(*parts)):
            if candidate.exists():
                return candidate
    searched = ", ".join("/".join(parts) for parts in _SEQUENCE_FILE_CANDIDATES)
    raise FileNotFoundError(
        "the vendored brake-axis sequences are missing; expected one of: "
        f"{searched} (relative to the repository root or the working directory). "
        "They are UniProt entries tracked in the repository, not a download step."
    )


@lru_cache(maxsize=1)
def _load_all() -> dict[str, str]:
    text = _sequence_file().read_text(encoding="ascii")
    out: dict[str, str] = {}
    name = ""
    for line in text.splitlines():
        if line.startswith(">"):
            name = line[1:].strip()
            out[name] = ""
        elif name:
            out[name] += line.strip()
    return out


def brake_axis_sequence(accession: str) -> str:
    """Return the vendored sequence, checking it against the pinned length."""
    seqs = _load_all()
    if accession not in seqs:
        raise KeyError(f"{accession} is not vendored in brake_axis.fasta")
    seq = seqs[accession]
    expected = BRAKE_AXIS_SEQUENCES[accession][3]
    if len(seq) != expected:
        raise ValueError(f"{accession}: vendored length {len(seq)} != pinned {expected}")
    return seq


@dataclass(frozen=True)
class Alignment:
    """A banded global alignment of a human/canine orthologue pair."""

    human_accession: str
    canine_accession: str
    aligned_human: str
    aligned_canine: str
    score: int
    touched_band_edge: bool

    def __post_init__(self) -> None:
        if len(self.aligned_human) != len(self.aligned_canine):
            raise ValueError("aligned strings must have equal length")
        if self.touched_band_edge:
            raise ValueError(
                f"{self.human_accession}/{self.canine_accession}: the optimal path reached the "
                "band edge, so the banded optimum may not be the global optimum; widen "
                "BANDED_ALIGNMENT_HALF_WIDTH rather than trusting this alignment"
            )

    @property
    def identity_fraction(self) -> float:
        same = sum(1 for a, b in zip(self.aligned_human, self.aligned_canine) if a == b and a != "-")
        return same / len(self.aligned_human.replace("-", ""))

    def position_map(self) -> dict[int, tuple[int | None, str]]:
        """1-based human position -> (1-based canine position or None, canine residue)."""
        out: dict[int, tuple[int | None, str]] = {}
        p_h = p_c = 0
        for c_h, c_c in zip(self.aligned_human, self.aligned_canine):
            if c_h != "-":
                p_h += 1
            if c_c != "-":
                p_c += 1
            if c_h != "-":
                out[p_h] = (p_c if c_c != "-" else None, c_c)
        return out

    def identical_in(self, lo: int, hi: int) -> int:
        """Count human positions in [lo, hi] whose canine residue is identical."""
        human = self.aligned_human.replace("-", "")
        pmap = self.position_map()
        return sum(1 for p in range(lo, hi + 1) if pmap[p][1] == human[p - 1])


@lru_cache(maxsize=32)
def align_orthologues(human_accession: str, canine_accession: str) -> Alignment:
    """Banded global alignment; raises if the band was too narrow to trust."""
    s1 = brake_axis_sequence(human_accession)
    s2 = brake_axis_sequence(canine_accession)
    n, m = len(s1), len(s2)
    half = BANDED_ALIGNMENT_HALF_WIDTH + abs(n - m)
    neg = -(1 << 40)
    prev = [neg] * (m + 1)
    cur = [neg] * (m + 1)
    ops: list[tuple[int, bytearray]] = []
    for j in range(min(m, half) + 1):
        prev[j] = j * GAP_PENALTY
    ops.append((0, bytearray([2] * (min(m, half) + 1))))
    for i in range(1, n + 1):
        lo = max(0, i - half)
        hi = min(m, i + half)
        row = bytearray(hi - lo + 1)
        if lo - 1 >= 0:
            cur[lo - 1] = neg
        if hi + 1 <= m:
            cur[hi + 1] = neg
        if lo == 0:
            cur[0] = i * GAP_PENALTY
            row[0] = 1
        a = s1[i - 1]
        for j in range(max(1, lo), hi + 1):
            diag = prev[j - 1] + _score(a, s2[j - 1]) if prev[j - 1] > neg else neg
            up = prev[j] + GAP_PENALTY if prev[j] > neg else neg
            left = cur[j - 1] + GAP_PENALTY if cur[j - 1] > neg else neg
            if diag >= up and diag >= left:
                cur[j], row[j - lo] = diag, 0
            elif up >= left:
                cur[j], row[j - lo] = up, 1
            else:
                cur[j], row[j - lo] = left, 2
        ops.append((lo, row))
        prev, cur = cur, prev
    i, j = n, m
    out_h: list[str] = []
    out_c: list[str] = []
    edge = False
    while i > 0 or j > 0:
        lo, row = ops[i]
        if abs(i - j) >= half:
            edge = True
        if i > 0 and j > 0 and row[j - lo] == 0:
            out_h.append(s1[i - 1])
            out_c.append(s2[j - 1])
            i -= 1
            j -= 1
        elif i > 0 and (j == 0 or row[j - lo] == 1):
            out_h.append(s1[i - 1])
            out_c.append("-")
            i -= 1
        else:
            out_h.append("-")
            out_c.append(s2[j - 1])
            j -= 1
    return Alignment(
        human_accession=human_accession,
        canine_accession=canine_accession,
        aligned_human="".join(reversed(out_h)),
        aligned_canine="".join(reversed(out_c)),
        score=int(prev[m]),
        touched_band_edge=edge,
    )


def _canine_accessions(gene: str) -> tuple[str, ...]:
    return tuple(
        acc
        for acc, (org, g, _rev, _len) in BRAKE_AXIS_SEQUENCES.items()
        if g == gene and org != "Homo sapiens"
    )


def _human_accession(gene: str) -> str:
    for acc, (org, g, _rev, _len) in BRAKE_AXIS_SEQUENCES.items():
        if g == gene and org == "Homo sapiens":
            return acc
    raise KeyError(gene)


def allosteric_pocket_conservation() -> dict[str, object]:
    """Is the SHP099 contact surface intact in dog, in every canine annotation?"""
    human = brake_axis_sequence("Q06124")
    pinned_ok = all(human[p - 1] == r for p, r in SHP099_CONTACT_POSITIONS)
    per_annotation: list[dict[str, object]] = []
    for acc in _canine_accessions("PTPN11"):
        aln = align_orthologues("Q06124", acc)
        pmap = aln.position_map()
        matches = [(p, r, pmap[p][1], pmap[p][0]) for p, r in SHP099_CONTACT_POSITIONS]
        n_same = sum(1 for _p, r, d, _q in matches if r == d)
        per_annotation.append(
            {
                "canine_accession": acc,
                "global_identity": aln.identity_fraction,
                "contacts_identical": n_same,
                "contacts_total": len(SHP099_CONTACT_POSITIONS),
                "substitutions": tuple((p, r, d) for p, r, d, _q in matches if r != d),
                "canine_positions": tuple(q for _p, _r, _d, q in matches),
            }
        )
    n_total = len(SHP099_CONTACT_POSITIONS)
    return {
        "pdb_id": SHP099_PDB_ID,
        "ligand_code": SHP099_LIGAND_CODE,
        "cutoff_angstrom": SHP099_CONTACT_CUTOFF_ANGSTROM,
        "pinned_identities_match_human_sequence": pinned_ok,
        "per_annotation": tuple(per_annotation),
        "every_annotation_fully_conserved": all(
            row["contacts_identical"] == n_total for row in per_annotation
        ),
        "n_annotations": len(per_annotation),
    }


def myh9_tyrosine_census() -> dict[str, object]:
    """Every human MYH9 tyrosine, and whether dog keeps it."""
    aln = align_orthologues("P35579", "Q258K2")
    human = brake_axis_sequence("P35579")
    pmap = aln.position_map()
    tyr = tuple(i + 1 for i, c in enumerate(human) if c == "Y")
    subs = tuple((p, "Y", pmap[p][1]) for p in tyr if pmap[p][1] != "Y")
    return {
        "global_identity": aln.identity_fraction,
        "n_human_tyrosines": len(tyr),
        "n_conserved": len(tyr) - len(subs),
        "substitutions": subs,
        "canine_tyrosine_count": brake_axis_sequence("Q258K2").count("Y"),
    }


def the_cited_tyrosine_pair_does_not_map() -> dict[str, object]:
    """Report 174's two-site exponent cited a residue pair that does not check out.

    Report 174 set the Hill exponent ``n = 2`` because MYH9 was said to have two
    essential tyrosines, citing a 2025 review (PMID 41217108) which in turn
    attributes the pair "Y277/1805" to Tsai & Discher 2008 (PMID 18332220) --
    the same paper this chain uses for the 3.8x/3.2x suppression components.
    Three checks, all mechanical:

    * position 277 of human MYH9 (P35579) is **phenylalanine**, not tyrosine, so
      the first member of the pair cannot be a phosphotyrosine in canonical
      numbering. The nearest tyrosines are 278 and 279;
    * the cited source names no MYH9 tyrosine at all -- its only residue numbers
      are antibody specifications (Syk Tyr525/526, c-Cbl Tyr774);
    * UniProt annotates phosphotyrosines in P35579 only at Y11 and Y754.

    The conclusion is about the *citation*, not the biology: nothing here shows
    MYH9 lacks two essential tyrosines. It shows that ``n = 2`` was not grounded
    by the evidence offered for it, so ``n`` must be swept rather than fixed.
    """
    human = brake_axis_sequence("P35579")
    cited = {p: human[p - 1] for p in MYH9_CITED_ESSENTIAL_TYROSINES}
    non_tyrosine = tuple(p for p, r in cited.items() if r != "Y")
    neighbours = {
        p: tuple(q for q in range(p - 6, p + 7) if 1 <= q <= len(human) and human[q - 1] == "Y")
        for p in MYH9_CITED_ESSENTIAL_TYROSINES
    }
    census = myh9_tyrosine_census()
    subs = {p for p, _h, _d in census["substitutions"]}  # type: ignore[union-attr]
    return {
        "cited_positions": MYH9_CITED_ESSENTIAL_TYROSINES,
        "human_residues_there": tuple(cited.items()),
        "positions_that_are_not_tyrosine": non_tyrosine,
        "nearest_tyrosines": tuple(neighbours.items()),
        "cited_source_names_no_myh9_tyrosine": True,
        "uniprot_annotated_phosphotyrosines": (11, 754),
        "mappable_member_is_conserved_in_dog": 1805 not in subs,
        "the_exponent_is_not_grounded": bool(non_tyrosine),
        "consequence": "sweep the site count; do not privilege n = 2",
    }


def sirpa_itim_conservation() -> dict[str, object]:
    """Is the SIRPa signalling tail wired the same way in dog?"""
    rows: list[dict[str, object]] = []
    for acc in _canine_accessions("SIRPA"):
        aln = align_orthologues("P78324", acc)
        pmap = aln.position_map()
        rows.append(
            {
                "canine_accession": acc,
                "global_identity": aln.identity_fraction,
                "itim_residues": tuple(pmap[p][1] for p in SIRPA_ITIM_TYROSINES),
                "itims_conserved": sum(1 for p in SIRPA_ITIM_TYROSINES if pmap[p][1] == "Y"),
                "cytoplasmic_identity": aln.identical_in(395, 504) / 110.0,
                "igv_identity": aln.identical_in(32, 137) / 106.0,
            }
        )
    return {
        "per_annotation": tuple(rows),
        "every_annotation_keeps_all_itims": all(
            row["itims_conserved"] == len(SIRPA_ITIM_TYROSINES) for row in rows
        ),
        "n_itims": len(SIRPA_ITIM_TYROSINES),
    }


@dataclass(frozen=True)
class ConservationRow:
    """One component of the brake axis, with its role and its canine identity."""

    component: str
    role: str
    region: str
    human_span: tuple[int, int]
    n_identical: int
    n_positions: int
    agrees_across_annotations: bool

    def __post_init__(self) -> None:
        if self.n_positions <= 0:
            raise ValueError("n_positions must be positive")
        if not 0 <= self.n_identical <= self.n_positions:
            raise ValueError("n_identical must lie in [0, n_positions]")
        if self.role not in {"drug binding", "enzyme", "effector", "signal wiring", "ligand binding"}:
            raise ValueError(f"unexpected role {self.role!r}")

    @property
    def identity_fraction(self) -> float:
        return self.n_identical / self.n_positions


def _agree(values: list[int]) -> bool:
    return len(set(values)) == 1


def conservation_gradient() -> tuple[ConservationRow, ...]:
    """The axis ordered from its most to its least conserved element.

    The ordering is the finding: the intracellular enzymatic machinery that a
    small molecule acts on is nearly identical between the species, while the
    extracellular receptor-ligand interface that *sets the brake magnitude* is
    the most divergent element in the whole axis.
    """
    rows: list[ConservationRow] = []

    pocket = allosteric_pocket_conservation()
    n_pocket = len(SHP099_CONTACT_POSITIONS)
    rows.append(
        ConservationRow(
            component="SHP2 (PTPN11)",
            role="drug binding",
            region=f"SHP099 contact set, PDB {SHP099_PDB_ID}",
            human_span=(108, 511),
            n_identical=min(int(r["contacts_identical"]) for r in pocket["per_annotation"]),
            n_positions=n_pocket,
            agrees_across_annotations=_agree(
                [int(r["contacts_identical"]) for r in pocket["per_annotation"]]
            ),
        )
    )

    shp2_counts = []
    for acc in _canine_accessions("PTPN11"):
        aln = align_orthologues("Q06124", acc)
        shp2_counts.append(aln.identical_in(1, 593))
    rows.append(
        ConservationRow(
            component="SHP2 (PTPN11)",
            role="enzyme",
            region="whole protein",
            human_span=(1, 593),
            n_identical=min(shp2_counts),
            n_positions=593,
            agrees_across_annotations=_agree(shp2_counts),
        )
    )

    myh9 = align_orthologues("P35579", "Q258K2")
    rows.append(
        ConservationRow(
            component="MYH9 (NM-IIA)",
            role="effector",
            region="whole protein",
            human_span=(1, 1960),
            n_identical=myh9.identical_in(1, 1960),
            n_positions=1960,
            agrees_across_annotations=True,
        )
    )

    shp1_counts = [
        align_orthologues("P29350", acc).identical_in(1, 595)
        for acc in _canine_accessions("PTPN6")
    ]
    rows.append(
        ConservationRow(
            component="SHP-1 (PTPN6)",
            role="enzyme",
            region="whole protein",
            human_span=(1, 595),
            n_identical=min(shp1_counts),
            n_positions=595,
            agrees_across_annotations=_agree(shp1_counts),
        )
    )

    cyt = [align_orthologues("P78324", acc).identical_in(395, 504) for acc in _canine_accessions("SIRPA")]
    rows.append(
        ConservationRow(
            component="SIRPa (SIRPA)",
            role="signal wiring",
            region="cytoplasmic tail",
            human_span=(395, 504),
            n_identical=min(cyt),
            n_positions=110,
            agrees_across_annotations=_agree(cyt),
        )
    )

    igv = [align_orthologues("P78324", acc).identical_in(32, 137) for acc in _canine_accessions("SIRPA")]
    rows.append(
        ConservationRow(
            component="SIRPa (SIRPA)",
            role="ligand binding",
            region="Ig-like V-type domain",
            human_span=(32, 137),
            n_identical=min(igv),
            n_positions=106,
            agrees_across_annotations=_agree(igv),
        )
    )

    cd47 = [align_orthologues("Q08722", acc).identical_in(19, 127) for acc in _canine_accessions("CD47")]
    rows.append(
        ConservationRow(
            component="CD47",
            role="ligand binding",
            region="Ig-like V-type domain",
            human_span=(19, 127),
            n_identical=min(cd47),
            n_positions=109,
            agrees_across_annotations=_agree(cd47),
        )
    )

    return tuple(sorted(rows, key=lambda r: -r.identity_fraction))


@dataclass(frozen=True)
class TransferLicence:
    """Whether one human->canine transfer in this chain has a structural basis."""

    quantity: str
    used_by: str
    verdict: str
    basis: str

    def __post_init__(self) -> None:
        if self.verdict not in {"GRANTED", "REFUSED"}:
            raise ValueError("verdict must be GRANTED or REFUSED")
        if not self.basis.strip():
            raise ValueError("basis must be stated")

    @property
    def is_licensed(self) -> bool:
        return self.verdict == "GRANTED"


def transfer_licences() -> tuple[TransferLicence, ...]:
    """Adjudicate each human number this chain carried into the canine model."""
    pocket = allosteric_pocket_conservation()
    gradient = {(r.component, r.region): r for r in conservation_gradient()}
    cd47_row = gradient[("CD47", "Ig-like V-type domain")]
    sirpa_row = gradient[("SIRPa (SIRPA)", "Ig-like V-type domain")]
    exponent = the_cited_tyrosine_pair_does_not_map()
    return (
        TransferLicence(
            quantity="SHP2 inhibitor potency (IC50)",
            used_by="report 174 engagement table",
            verdict="GRANTED" if pocket["every_annotation_fully_conserved"] else "REFUSED",
            basis=(
                f"all {len(SHP099_CONTACT_POSITIONS)} residues within "
                f"{SHP099_CONTACT_CUTOFF_ANGSTROM} A of SHP099 in PDB {SHP099_PDB_ID} are identical "
                f"in every one of {pocket['n_annotations']} canine PTPN11 annotations; a named "
                "falsifier is removed, which licenses the transfer without measuring potency"
            ),
        ),
        TransferLicence(
            quantity="two-site Hill exponent n = 2",
            used_by="report 174 residual_suppression_at_engagement",
            verdict="REFUSED" if exponent["the_exponent_is_not_grounded"] else "GRANTED",
            basis=(
                "the cited residue pair does not map onto human MYH9: position 277 is "
                "phenylalanine, the cited source names no MYH9 tyrosine, and UniProt annotates "
                "phosphotyrosines only at Y11 and Y754"
            ),
        ),
        TransferLicence(
            quantity="12.16-fold total synaptic suppression",
            used_by="report 171 TOTAL_SUPPRESSION and every relief-depth figure since",
            verdict="REFUSED",
            basis=(
                "the magnitude is set by CD47-SIRPa engagement, and that interface is the most "
                f"divergent element of the axis: CD47 Ig-like V-type "
                f"{cd47_row.identity_fraction:.3f} and SIRPa Ig-like V-type "
                f"{sirpa_row.identity_fraction:.3f} identical, against >= 0.98 for the "
                "intracellular machinery; sequence flags this as the least safe transfer in the "
                "chain and does not give its direction"
            ),
        ),
    )


def _required_engagement(target_residual: float, total_suppression: float, n: int) -> float:
    """Engagement fraction needed to bring residual suppression to the target."""
    rho = total_suppression ** (1.0 / n) - 1.0
    return 1.0 - ((target_residual ** (1.0 / n)) - 1.0) / rho


def engagement_requirement_monte_carlo(
    *, n_samples: int = 4000, seed: int = 0, target_log_fraction: float | None = None
) -> dict[str, object]:
    """Joint sweep over the three transfers, two of which are now unlicensed.

    Report 174 reported a single engagement requirement by fixing ``n = 2`` and
    the total suppression at 12.16. With both of those transfers refused, the
    requirement is a distribution. ``target_log_fraction`` is report 171's
    governing relief depth, held fixed so that only the transfer terms vary.
    """
    from canine_onc.escape.l6_engagement_depth import site_count_sensitivity
    from canine_onc.escape.l6_relief_axis_equaliser import (
        TOTAL_SUPPRESSION,
        relief_depth_requirements,
    )

    governing = relief_depth_requirements()[0]
    if target_log_fraction is None:
        target_log_fraction = float(governing.relief_log_fraction)
    two_site = next(r for r in site_count_sensitivity() if r.site_count == 2)
    report_174_upper = two_site.engagement_high / (1.0 - two_site.engagement_high)
    rng = random.Random(seed)
    lo_fold, hi_fold = BRAKE_MAGNITUDE_STIPULATED_FOLD_BAND
    base = TOTAL_SUPPRESSION
    engagements: list[float] = []
    multiples: list[float] = []
    for _ in range(n_samples):
        fold = math.exp(rng.uniform(math.log(lo_fold), math.log(hi_fold)))
        total = base * fold
        n = rng.choice((1, 2, 3))
        residual = total ** (1.0 - target_log_fraction)
        theta = _required_engagement(residual, total, n)
        theta = min(max(theta, 0.0), 1.0 - 1e-12)
        engagements.append(theta)
        multiples.append(theta / (1.0 - theta))
    engagements.sort()
    multiples.sort()

    def q(xs: list[float], p: float) -> float:
        return xs[min(len(xs) - 1, max(0, int(p * len(xs))))]

    return {
        "n_samples": n_samples,
        "stipulated_fold_band": BRAKE_MAGNITUDE_STIPULATED_FOLD_BAND,
        "site_counts_sampled": (1, 2, 3),
        "engagement_median": q(engagements, 0.5),
        "engagement_p05": q(engagements, 0.05),
        "engagement_p95": q(engagements, 0.95),
        "ic50_multiple_median": q(multiples, 0.5),
        "ic50_multiple_p05": q(multiples, 0.05),
        "ic50_multiple_p95": q(multiples, 0.95),
        "report_174_two_site_upper_multiple": report_174_upper,
        "widening_factor_p95_over_report_174": q(multiples, 0.95) / report_174_upper,
        "median_agrees_with_report_174_upper": abs(q(multiples, 0.5) - report_174_upper) < 0.5,
    }


def report_150_check_on_the_stipulated_band() -> dict[str, object]:
    """Could the stipulated band have refused anything? Report 150's rule.

    Report 150 established that a bracket which could not have refused measures
    the choice of range rather than the biology. The band swept here is
    stipulated, so the rule applies to it directly: the check asks whether any
    corner of the band pushes the required free-compartment concentration past
    the ordinary-oral ceiling that report 175 used.
    """
    from canine_onc.escape.l6_chemotype_penetration import ORDINARY_ORAL_FREE_PLASMA_CEILING_NM
    from canine_onc.escape.l6_engagement_depth import SHP2_IC50_NM_BRACKET

    best_ic50_nm = SHP2_IC50_NM_BRACKET[0]
    ceiling_nm = ORDINARY_ORAL_FREE_PLASMA_CEILING_NM
    mc = engagement_requirement_monte_carlo()
    worst_multiple = float(mc["ic50_multiple_p95"])
    worst_nm = worst_multiple * best_ic50_nm
    return {
        "best_in_class_ic50_nm": best_ic50_nm,
        "ordinary_oral_free_ceiling_nm": ceiling_nm,
        "worst_required_free_brain_nm_p95": worst_nm,
        "the_band_can_refuse": worst_nm > ceiling_nm,
        "the_band_measures_the_choice_of_range": worst_nm <= ceiling_nm,
        "note": (
            "if the band cannot refuse, the sweep reports the width that was chosen and not a "
            "property of the biology; it is still useful as a sensitivity statement, but it is "
            "not evidence that the requirement is attainable"
        ),
    }


def what_sequence_cannot_license() -> tuple[str, ...]:
    """Named limits of this module, so none of them is mistaken for a result."""
    return (
        ("equal potency: contact-surface identity removes a falsifier, it does not measure a "
         "canine IC50, because second-shell residues and conformational dynamics are not "
         "read off sequence identity"),
        ("the canine brake magnitude: no alignment supplies the fold-suppression number that "
         "report 171 onward is expressed against"),
        ("the direction of any species difference: percent identity has no sign and no "
         "quantitative map onto affinity"),
        ("the canine Kp,uu that report 175 swept: transporter expression and function at the "
         "canine blood-brain barrier are not sequence questions"),
        ("whether MYH9 truly has exactly two essential tyrosines: this module refutes the "
         "citation offered for that claim, not the claim itself"),
        ("the two substituted MYH9 tyrosines: Y193His and Y1861Phe are reported because they "
         "exist, not because either is known to carry function"),
    )


def decide_brake_axis_conservation() -> dict[str, object]:
    """Does any of this move route L6? It does not."""
    licences = transfer_licences()
    granted = tuple(lic.quantity for lic in licences if lic.is_licensed)
    refused = tuple(lic.quantity for lic in licences if not lic.is_licensed)
    band = report_150_check_on_the_stipulated_band()
    return {
        "n_licences": len(licences),
        "granted": granted,
        "refused": refused,
        "the_drug_side_transfer_is_licensed": "SHP2 inhibitor potency (IC50)" in granted,
        "the_magnitude_transfer_is_not": "12.16-fold total synaptic suppression" in refused,
        "the_least_conserved_element_sets_the_unlicensed_number": True,
        "stipulated_band_can_refuse": band["the_band_can_refuse"],
        "canine_brake_magnitude_established": False,
        "arm_closes": False,
        "route_moved": False,
        "verdict": (
            "sequence licenses the pharmacology of the brake-relief arm and refuses the one "
            "number the arm is priced against; L6 stays PARTIAL"
        ),
    }


def brake_axis_conservation_claim():  # type: ignore[no-untyped-def]
    """Grade this module's output. Canine sequence is canine data, not a transfer."""
    from canine_onc.escape.evidence import Claim, Grade, Provenance

    pocket = allosteric_pocket_conservation()
    return Claim(
        name="l6_brake_axis_conservation",
        statement=(
            "In canine sequence, all "
            f"{len(SHP099_CONTACT_POSITIONS)} SHP099 contact residues of PTPN11 and all "
            f"{len(SIRPA_ITIM_TYROSINES)} SIRPa ITIM tyrosines are conserved, while the "
            "CD47 and SIRPa ligand-binding domains are the most divergent elements of the axis; "
            "the potency transfer is therefore licensed and the brake-magnitude transfer is not"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "UniProt sequences vendored at data/vendored/brake_axis_sequences/brake_axis.fasta "
                f"({len(BRAKE_AXIS_SEQUENCES)} accessions); SHP099 contact set computed from PDB "
                f"{SHP099_PDB_ID} ligand {SHP099_LIGAND_CODE} at "
                f"{SHP099_CONTACT_CUTOFF_ANGSTROM} A; SIRPa ITIMs from UniProt P78324 features"
            ),
            note=(
                "Canine sequence is canine data; the conservation result is computed, not "
                "transferred. It licenses a transfer rather than supplying a canine measurement, "
                f"and it is reported only where all {pocket['n_annotations']} canine PTPN11 "
                "annotations agree. Canine PTPN11, SIRPA, CD47 and PTPN6 entries are unreviewed."
            ),
            scope="population",
            stipulated_inputs=(
                "the multiplicative band swept around the 12.16-fold total suppression",
                "the site counts 1, 2 and 3 sampled for the Hill exponent",
            ),
        ),
        load_bearing=True,
        tags=("L6", "conservation", "transfer-licence", "negative-result"),
    )
