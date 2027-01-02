"""Curated molecular knowledge for canine lymphoma (Phase 1 reference cancer).

Canine lymphoma is the mission's designated starting point, and the
epidemiological case holds (see ``reports/001_phase0_epidemiology.md``): it is
the most common canine hematopoietic malignancy, has a well-defined standard
protocol (CHOP) that is effective but rarely curative, and has the best public
molecular characterisation of any canine cancer.

Everything here is **curated literature knowledge with explicit provenance**,
not inferred by this platform. Each alteration carries an ``evidence_level`` and
a ``source`` (PubMed ID or a named clinical consensus). Frequencies are
order-of-magnitude literature estimates, flagged as such; cohorts are small and
breed-biased, so they are inputs to hypotheses, not fixed parameters.

Primary sources
---------------
* Elvers et al. 2015, Genome Research, PMID 26377837 -- exome sequencing of
  lymphomas from three dog breeds; recurrent TRAF3, POT1, FBXW7, SETD2, TP53,
  PTEN; breed-dependent patterns.
* Richards et al. 2013, Cancer Research, PMID 23783577 -- canine DLBCL gene
  expression; constitutive NF-kB activation resembling human ABC-DLBCL.
* Thamm et al. 2017, PMID 28370378 -- rabacfosadine (Tanovea) activity in canine
  lymphoma (therapeutic landscape, not a molecular-alteration source).
* Veterinary oncology consensus (ACVIM / AAHA) for subtype distribution and the
  CHOP standard of care.

The B-/T-cell split and subtype frequencies are population-level and vary with
breed and referral bias. They are labelled ``evidence_level="consensus"``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.propagation import InteractionNetwork

__all__ = [
    "CHOP",
    "DRUG_TARGET_LINKS",
    "PATHWAY_GENES",
    "RECURRENT_ALTERATIONS",
    "SUBTYPES",
    "GeneAlteration",
    "LymphomaSubtype",
    "TreatmentProtocol",
    "curated_network",
    "druggable_network",
    "pathway_membership_with_drug_targets",
]

_EVIDENCE_LEVELS = {"experimental", "consensus", "inferred"}


@dataclass(frozen=True)
class GeneAlteration:
    """A recurrent somatic alteration with provenance and an evidence level."""

    gene: str
    alteration_type: str  # e.g. 'missense/deletion', 'copy_number_gain'
    pathway: str
    subtype: str  # 'B-cell', 'T-cell', 'both'
    approx_frequency: float | None  # literature estimate in [0,1] or None
    evidence_level: str
    source: str  # PMID:xxxx or 'consensus:...'

    def __post_init__(self) -> None:
        if self.evidence_level not in _EVIDENCE_LEVELS:
            raise ValueError(f"evidence_level must be in {sorted(_EVIDENCE_LEVELS)}")
        if self.approx_frequency is not None and not 0 <= self.approx_frequency <= 1:
            raise ValueError("approx_frequency must be in [0,1] or None")


@dataclass(frozen=True)
class LymphomaSubtype:
    name: str
    lineage: str  # 'B-cell' / 'T-cell'
    approx_fraction_of_cases: float
    typical_behavior: str
    notes: str
    source: str


@dataclass(frozen=True)
class TreatmentProtocol:
    name: str
    agents: tuple[str, ...]
    description: str
    source: str


# --------------------------------------------------------------------- subtypes
SUBTYPES: tuple[LymphomaSubtype, ...] = (
    LymphomaSubtype(
        name="Diffuse large B-cell lymphoma (DLBCL)",
        lineage="B-cell",
        approx_fraction_of_cases=0.50,
        typical_behavior="aggressive; most common subtype; CHOP-responsive",
        notes="Constitutive NF-kB activation resembling human ABC-DLBCL.",
        source="PMID:23783577;consensus:ACVIM",
    ),
    LymphomaSubtype(
        name="Peripheral T-cell lymphoma (PTCL)",
        lineage="T-cell",
        approx_fraction_of_cases=0.20,
        typical_behavior="aggressive; shorter remission/survival than B-cell under CHOP",
        notes="Boxer and other breeds over-represented; worse prognosis.",
        source="consensus:ACVIM",
    ),
    LymphomaSubtype(
        name="T-zone lymphoma (TZL)",
        lineage="T-cell",
        approx_fraction_of_cases=0.12,
        typical_behavior="indolent; long survival; often CD45-negative",
        notes="Distinct indolent course; treating as aggressive would be an error.",
        source="consensus:ACVIM",
    ),
    LymphomaSubtype(
        name="Marginal zone / other indolent B-cell",
        lineage="B-cell",
        approx_fraction_of_cases=0.08,
        typical_behavior="indolent to intermediate",
        notes="Heterogeneous group.",
        source="consensus:ACVIM",
    ),
)

# ------------------------------------------------------------- recurrent lesions
RECURRENT_ALTERATIONS: tuple[GeneAlteration, ...] = (
    GeneAlteration("TRAF3", "loss-of-function/deletion", "NF-kB", "B-cell", 0.25,
                   "experimental", "PMID:26377837"),
    GeneAlteration("POT1", "missense/truncating", "telomere maintenance", "both", 0.15,
                   "experimental", "PMID:26377837"),
    GeneAlteration("FBXW7", "missense", "NOTCH/cell-cycle (degron)", "both", 0.10,
                   "experimental", "PMID:26377837"),
    GeneAlteration("TP53", "missense/truncating", "DNA damage/apoptosis", "both", 0.15,
                   "experimental", "PMID:26377837"),
    GeneAlteration("PTEN", "loss-of-function", "PI3K-AKT", "both", 0.10,
                   "experimental", "PMID:26377837"),
    GeneAlteration("SETD2", "loss-of-function", "epigenetic/chromatin", "both", 0.08,
                   "experimental", "PMID:26377837"),
    GeneAlteration("MYC", "copy_number_gain (CFA13 trisomy)", "proliferation", "B-cell", None,
                   "experimental", "PMID:26377837"),
    GeneAlteration("NFKBIA", "pathway activation (expression)", "NF-kB", "B-cell", None,
                   "experimental", "PMID:23783577"),
)

# Pathway -> representative gene membership (curated; used to seed the network).
PATHWAY_GENES: dict[str, tuple[str, ...]] = {
    "NF-kB": ("TRAF3", "NFKBIA", "NFKB1", "RELA", "CARD11", "BTK", "PLCG2"),
    "PI3K-AKT": ("PTEN", "PIK3CA", "AKT1", "MTOR"),
    "DNA damage/apoptosis": ("TP53", "BCL2", "MDM2", "BAX"),
    "proliferation": ("MYC", "CCND3", "CDK4", "RB1"),
    "NOTCH/cell-cycle (degron)": ("FBXW7", "NOTCH1", "MYC", "CCNE1"),
    "telomere maintenance": ("POT1", "TERT"),
    "epigenetic/chromatin": ("SETD2", "CREBBP", "EP300"),
}

# ------------------------------------------------------------------- CHOP
CHOP = TreatmentProtocol(
    name="CHOP (canine multicentric lymphoma standard of care)",
    agents=("cyclophosphamide", "doxorubicin", "vincristine", "prednisolone"),
    description=(
        "Cyclophosphamide (C), Doxorubicin/hydroxydaunorubicin (H), "
        "Vincristine/Oncovin (O), Prednis(ol)one (P). CHOP-based protocols "
        "(e.g. UW-Madison 19/25-week) give ~80-90% response and ~10-14 month "
        "median survival in B-cell disease but are not curative; relapse with "
        "multidrug resistance is expected. L-asparaginase is often added at "
        "induction in veterinary practice."
    ),
    source="consensus:ACVIM;consensus:AAHA",
)


# Drug-target genes -> curated pathway/effector links (systems pharmacology).
# Each tuple is (drug_target_gene, driver_gene_it_modulates, provenance_note).
# These are well-established target->pathway relationships, added so that agents
# can be propagated through the driver network. "DNA" is a deliberate
# lesion-level pseudo-node for genotoxic agents (alkylators / nucleotide
# analogs) that have no single protein target; it connects to the DNA-damage
# response hub, representing "genotoxic stress sensed by the DDR".
DRUG_TARGET_LINKS: tuple[tuple[str, str, str], ...] = (
    ("TOP2A", "MYC", "topoisomerase II; replication/transcription of proliferative genes"),
    ("TOP2A", "TP53", "double-strand breaks engage the TP53 DDR"),
    ("TUBB", "CCND3", "mitotic spindle; M-phase arrest couples to cell-cycle machinery"),
    ("NR3C1", "BAX", "glucocorticoid receptor drives pro-apoptotic signalling in lymphocytes"),
    ("NR3C1", "BCL2", "glucocorticoid-induced apoptosis modulates BCL2 balance"),
    ("KIT", "PIK3CA", "receptor tyrosine kinase signalling into PI3K"),
    ("KDR", "PIK3CA", "VEGFR2 angiogenic signalling into PI3K"),
    ("PDGFRB", "AKT1", "PDGFR signalling into AKT"),
    ("XPO1", "TP53", "nuclear export of tumour suppressors; inhibition re-localises TP53"),
    ("XPO1", "NFKBIA", "XPO1 inhibition retains IkB, dampening NF-kB"),
    ("PSMB5", "NFKBIA", "proteasome inhibition stabilises IkB, blocking NF-kB"),
    ("DNA", "TP53", "genotoxic lesions sensed by TP53"),
    ("DNA", "MDM2", "DDR activation via TP53-MDM2 axis"),
    ("DNA", "BAX", "unrepaired damage triggers apoptosis"),
)


def pathway_membership_with_drug_targets() -> dict[str, tuple[str, ...]]:
    """Driver-pathway membership extended to include drug-target genes.

    A drug acts *on* a druggable protein (e.g. doxorubicin->TOP2A) that modulates
    a driver (TOP2A->MYC via :data:`DRUG_TARGET_LINKS`); so for pathway-coverage
    scoring a drug target is counted into every pathway containing a driver it
    modulates. This lets the combination engine ask "which driver pathways does
    this pair engage?" rather than the ill-posed "is this drug target itself a
    driver?" (which is almost never true and made coverage uninformative).
    """
    extended = {k: set(v) for k, v in PATHWAY_GENES.items()}
    driver_to_pathways: dict[str, list[str]] = {}
    for pname, genes in PATHWAY_GENES.items():
        for g in genes:
            driver_to_pathways.setdefault(g, []).append(pname)
    for drug_target, driver, _note in DRUG_TARGET_LINKS:
        for pname in driver_to_pathways.get(driver, []):
            extended[pname].add(drug_target)
    return {k: tuple(sorted(v)) for k, v in extended.items()}


def curated_network() -> InteractionNetwork:
    """Small curated gene interaction network for Phase-1 lymphoma pathways.

    Edges connect genes that share a curated pathway in :data:`PATHWAY_GENES`
    (intra-pathway clique) plus a few well-established cross-pathway links
    (TP53<->MYC, PTEN/PI3K<->MYC via proliferation, BTK/NF-kB hub). This is a
    deliberately small, auditable hypothesis scaffold for propagation demos --
    **not** a comprehensive or experimentally complete interactome. Replace with
    a STRING/Reactome-derived canine-mapped network for real analysis (tracked
    in ROADMAP Phase 1 acceptance criteria).
    """
    genes: list[str] = sorted({g for members in PATHWAY_GENES.values() for g in members})
    idx = {g: i for i, g in enumerate(genes)}
    n = len(genes)
    import numpy as np

    A = np.zeros((n, n))

    def link(a: str, b: str, w: float = 1.0) -> None:
        if a in idx and b in idx and a != b:
            A[idx[a], idx[b]] = A[idx[b], idx[a]] = w

    for members in PATHWAY_GENES.values():
        for i in range(len(members)):
            for j in range(i + 1, len(members)):
                link(members[i], members[j], 1.0)
    # curated cross-pathway edges (weaker weight; established biology)
    for a, b in [("TP53", "MYC"), ("MDM2", "TP53"), ("AKT1", "MTOR"),
                 ("PTEN", "AKT1"), ("CARD11", "NFKB1"), ("BTK", "PLCG2")]:
        link(a, b, 0.5)
    return InteractionNetwork(nodes=genes, adjacency=A)


def druggable_network() -> InteractionNetwork:
    """:func:`curated_network` augmented with drug-target nodes.

    Adds the drug-target genes from :data:`DRUG_TARGET_LINKS` (plus the "DNA"
    lesion pseudo-node) and their links to the driver network, so that both
    targeted and cytotoxic agents in the therapy catalog have in-network entry
    points for propagation/complementarity. Same caveat as the driver network:
    a small, auditable scaffold, not a complete interactome.
    """
    import numpy as np

    base = curated_network()
    extra = sorted({src for src, _, _ in DRUG_TARGET_LINKS})
    nodes = list(base.nodes) + [g for g in extra if g not in base.nodes]
    idx = {g: i for i, g in enumerate(nodes)}
    n = len(nodes)
    A = np.zeros((n, n))
    A[: len(base.nodes), : len(base.nodes)] = base.adjacency
    for src, dst, _note in DRUG_TARGET_LINKS:
        if src in idx and dst in idx:
            A[idx[src], idx[dst]] = A[idx[dst], idx[src]] = 0.5
    return InteractionNetwork(nodes=nodes, adjacency=A)
