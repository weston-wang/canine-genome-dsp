"""Escape rates with a source behind each one (docs/LYMPH_NODE_STATUS.md section M.38).

WHY THIS FILE EXISTS. Every escape in the catalogue carried a `seeding_rate` that was an order-of-magnitude convention
(1e-8 "mutation", 1e-7 "phenotypic state", 1e-9 "rare"); `core/lymphoma_universe.py` says so itself. Those conventions were
load-bearing: `division_budget_reachable_depth()` multiplies them by the division budget to conclude that no cell ever carries
three escapes, and the whole "closed at every reachable depth" claim rested on that. Two of them were contradicted by
citations already in the record (P-glycoprotein is in >=10% of tumour cells in a quarter of dogs before any treatment; a TP53
lesion is clonal in a quarter of dogs), and none of the rest had a derivation.

WHAT REPLACES THEM. Each escape gets one of five bases:
  PRESENT    measured to be common at diagnosis or near-universal at relapse; treated as already in the tumour (rate 1.0).
  STRATUM    clonal at diagnosis in a measured share of dogs; rate 1.0 in those dogs, the gene-loss rate in the rest. The two
             strata are reported separately, because the status is measurable at diagnosis.
  FRACTION   a measured cell fraction.
  GENE_LOSS  loss of one gene's function: measured somatic mutation rate per base per division x the number of bases at which
             a change destroys function. DERIVED, and cross-species (no dog measurement of the per-division rate exists).
  POINT      one specific base change: the same per-base rate / 3.
  UNSOURCED  no measurement and no derivation found. NOT given a number. The closure is reported as a TOLERANCE instead: the
             highest rate these escapes could have with the programme still closed.

REACHABILITY replaces "depth". A combination of escapes is reachable if the division budget x the product of the rates of its
de-novo members expects at least one cell; escapes that are PRESENT cost nothing. A programme is closed if no reachable
combination grows.
"""

from __future__ import annotations

from itertools import combinations

from . import lymphoma_grounded_inputs as gi
from . import lymphoma_joint as J
from . import lymphoma_sustained as S
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import SYSTEMIC

#: Somatic single-nucleotide mutation rate per base pair per mitosis, measured by single-cell whole-genome sequencing of primary
#: fibroblasts: human 2.66e-9, mouse 8.1e-9 (Milholland et al. 2017, PMID 28485371, doi:10.1038/ncomms15183). Not measured in
#: the dog; the two species bracket it, and the bracket is carried through instead of choosing a point.
MU_PER_BP_PER_DIVISION = {"low": 2.66e-9, "high": 8.1e-9}
#: Bases in one gene at which a single change destroys function. A typical coding sequence is 1-2 kb; nonsense, frameshift,
#: splice and critical missense sites are a fraction of it. 300 and 1,000 are used as the two ends. This is a stated
#: approximation, not a measurement, and it is the weakest term in the derivation.
LOSS_OF_FUNCTION_TARGET_BP = {"low": 300.0, "high": 1000.0}


def gene_loss_rate(end: str) -> float:
    return MU_PER_BP_PER_DIVISION[end] * LOSS_OF_FUNCTION_TARGET_BP[end]


def point_mutation_rate(end: str) -> float:
    return MU_PER_BP_PER_DIVISION[end] / 3.0


PRESENT, STRATUM, FRACTION, GENE_LOSS, POINT, UNSOURCED = "PRESENT", "STRATUM", "FRACTION", "GENE_LOSS", "POINT", "UNSOURCED"

#: escape-name prefix -> (basis, value or None, where the basis comes from)
BASIS = {
    "P-glycoprotein": (PRESENT, 1.0, "P-gp in >=10% of tumour cells in 27-25% of dogs before treatment and 73-83% at relapse "
                                     "(91 samples, PMID 8646690). Treated as present in every dog."),
    "BCRP": (PRESENT, 1.0, "ABCG2 up at relapse, especially T-cell (PMID 25475167); no pre-treatment fraction found, so treated "
                           "like P-gp (conservative)."),
    "TP53": (STRATUM, 0.256, "TP53 lesion in 25.6% (11/43) of canine DLBCL by whole-genome sequencing (PMID 39922874). Applied to "
                             "T-cell disease as a cross-lineage TRANSFER; one TP53 missense confirmed in 16 T-cell cases "
                             "(PMID 29854308)."),
    "E1 ": (PRESENT, 1.0, "prednisone resistance 'essentially universal', median onset 68 d (PMID 31943234)."),
    "E5 ": (FRACTION, 1e-2, "progenitor fraction ~1% (PMID 21777289)."),
    "BCR / NF-kB": (PRESENT, 1.0, "TRAF3 lesion in 58.1% of DLBCL (PMID 39922874). Defeats no agent in the closing programmes."),
    "PI3K": (PRESENT, 1.0, "PI3K/AKT enrichment with PTEN down in canine CD4+ PTCL (PMID 38166662). Defeats no programme agent."),
    "E4 ": (PRESENT, 1.0, "6/7 non-indolent canine B-cell cancers resistant to venetoclax (PMID 36433867). Defeats no programme agent."),
    "E7 ": (PRESENT, 1.0, "human CD19-low share 17% before CAR-T (PMID 42671910); TRANSFER, treated as present."),
    "E9 ": (PRESENT, 1.0, "RFC promoter methylation in 8% of human systemic DLBCL (PMID 15327516); TRANSFER, treated as present."),
    "CD20 antigen loss": (GENE_LOSS, None, "exon 4-5 deletion seen after CD20 CAR-T in a dog (PMID 32002286)."),
    "CD19 antigen loss": (GENE_LOSS, None, "gene loss; human CAR-T transfer."),
    "CD7 antigen": (GENE_LOSS, None, "gene loss; human CAR-T transfer."),
    "CD5 antigen": (GENE_LOSS, None, "gene loss; human CAR-T transfer."),
    "antigen-presentation": (GENE_LOSS, None, "loss of B2M / MHC / CD58."),
    "E2 ": (GENE_LOSS, None, "loss of dCK (PMID 24972933, human)."),
    "E3 ": (GENE_LOSS, None, "loss or down-regulation of TOP2A (PMID 18574145, mouse)."),
    "E8 ": (POINT, None, "one specific substitution, XPO1 C528S (PMID 27634897)."),
    "T-cell exhaustion": (UNSOURCED, None, "PD-L1 is raised on malignant canine B cells (PMID 29380929) and tracks relapse risk "
                                           "(PMID 34209830), but no per-cell rate of functional effector silencing exists. Not "
                                           "treated as PRESENT, because the graft, antibody and add-back kills are calibrated on "
                                           "dog outcomes that already include whatever PD-L1 those tumours carried."),
    "drug-tolerant persister": (UNSOURCED, None, "no rate of entry into the non-dividing state measured in canine lymphoma."),
    "autophagy independence": (UNSOURCED, None, "no measurement of any kind."),
    "B-lineage identity": (UNSOURCED, None, "cross-lineage cases exist in diagnostic series (PMID 37837199); no rate."),
    "E10 ": (UNSOURCED, None, "canine CD47/SIRPa axis is functional (PMID 27856424); prevalence not found."),
    "MGMT": (UNSOURCED, None, "no rate found."),
    "E11 ": (UNSOURCED, None, "rabacfosadine resistance: its own trial shows ORR 74%, CR 45% and median PFI 108 d in relapsed "
                              "B-cell disease (PMID 28891260), so the escape is common, but no per-cell rate exists."),
    "E12 ": (UNSOURCED, None, "ALDH-mediated cyclophosphamide inactivation is the classical mechanism (PMIDs 7742535, 3365687) "
                              "but has no measured rate in canine lymphoma."),
}


def basis_for(name: str):
    for k, v in BASIS.items():
        if name.startswith(k):
            return v
    raise KeyError(f"escape with no rate basis: {name}")


def division_budget(growth: float | None = None) -> float:
    n = G.BURDEN_EARLY_DETECTED
    g = G.GROWTH_PER_DAY if growth is None else growth
    return 2 * n + n * g * 3650


def rate_table(ip: str, tp53_clonal: bool, end: str, unsourced: float) -> dict:
    out = {}
    for e in J._escapes(ip):
        kind, value, _ = basis_for(e.name)
        if kind in (PRESENT, FRACTION):
            out[e.name] = value
        elif kind == STRATUM:
            out[e.name] = 1.0 if tp53_clonal else gene_loss_rate(end)
        elif kind == GENE_LOSS:
            out[e.name] = gene_loss_rate(end)
        elif kind == POINT:
            out[e.name] = point_mutation_rate(end)
        else:
            out[e.name] = unsourced
    return out


def programme(ip: str, extras=()) -> list:
    """The lineage's lawful-today programme plus any named additions, after toxicity de-rating."""
    pool = S.lawful_pool(ip, SYSTEMIC)
    allag = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[SYSTEMIC]
    reg = [[v for k, v in pool.items() if k.startswith(x)][0] for x in S.LAWFUL_PROGRAMS[ip]]
    for x in extras:
        reg.append(next(a for k, a in allag.items() if k.startswith(x)))
    return G.derate(reg, gi.EFFLUX_CO_DOSE_MULTIPLIER_CANINE_PROXY)[0]


def reachable_growing(ip: str, extras=(), *, tp53_clonal: bool, end: str, unsourced: float, growth: float | None = None,
                      max_de_novo: int = 5, car_t_armoured: bool = True, agents=None) -> dict:
    """Every reachable escape combination that still grows under the programme. Empty `growing` means closed.

    `car_t_armoured`: the catalogue's CAR-T agents carry `resists_axis_independence=True`, i.e. they are SPECIFIED as engineered
    against immune exhaustion (a PD-1/CD28 switch receptor). That is a design requirement, not a measured property of any dog
    product. False removes it: a cell in the exhausted / immunosuppressed state is then not killed by any CAR-T."""
    g = G.GROWTH_PER_DAY if growth is None else growth
    # `agents` overrides the built programme, for the STORED REPORTED PROGRAMME of section M.44, whose agents already carry
    # their chosen dose (and, for a CAR-T, the exhaustion floor). No de-rating is applied to those: the doses were solved
    # against the organ budget at the 90th percentile of each load's own posterior, so cutting them again would double-charge.
    agents = programme(ip, extras) if agents is None else list(agents)
    rates = rate_table(ip, tp53_clonal, end, unsourced)
    esc = J._escapes(ip)
    base = tuple(e for e in esc if rates[e.name] >= 1.0)
    rest = [e for e in esc if rates[e.name] < 1.0]
    budget = division_budget(growth)
    worst, growing, n = None, [], 0
    for k in range(0, max_de_novo + 1):
        any_reachable = False
        for c in combinations(rest, k):
            expected = budget
            for e in c:
                expected *= rates[e.name]
            if expected < 1.0:
                continue
            any_reachable = True
            n += 1
            exhausted = (not car_t_armoured) and any(e.name.startswith("T-cell exhaustion") for e in base + c)
            m = sum(a.effective_kill for a in agents if G.covers_conjunction(a, base + c)
                    and not (exhausted and "CAR-T" in a.name)) - g
            if worst is None or m < worst:
                worst = m
            if m <= 0:
                growing.append((tuple(e.name for e in c), m, expected))
        if not any_reachable:
            break
    growing.sort(key=lambda r: r[1])
    return {"present_at_start": tuple(e.name for e in base), "reachable_combinations": n, "worst_margin": worst,
            "growing": growing, "closed": not growing}


UNSOURCED_GRID = (1.0, 1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9)


def unsourced_tolerance(ip: str, extras=(), *, tp53_clonal: bool, end: str, growth: float | None = None,
                        car_t_armoured: bool = True, agents=None):
    """The highest rate (on a decade grid) the UNSOURCED escapes could have with the programme still closed; None if it is open
    even at 1e-9."""
    for r in UNSOURCED_GRID:
        if reachable_growing(ip, extras, tp53_clonal=tp53_clonal, end=end, unsourced=r, growth=growth,
                             car_t_armoured=car_t_armoured, agents=agents)["closed"]:
            return r
    return None
