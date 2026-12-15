"""Canine urothelial (transitional cell) carcinoma: escape universe, graded honestly.

The third worked cancer. It is the sharpest demonstration of what the
escape-closure method is *for*: canine urothelial carcinoma (UC) carries a
defining, druggable driver -- BRAF V595E (the orthologue of human BRAF V600E) --
in a majority of cases, yet there is **no obtainable, canine-corroborated BRAF
inhibitor** in standard use. The method surfaces that the signature lesion is
pharmacologically OPEN in dogs, rather than hiding it behind the (human)
druggability of the target. That is a decision-relevant negative result and a
concrete comparative-oncology hypothesis (the mission's §12 theme).

Grounded facts:

* BRAF V595E is present in ~59% of canine UC by IHC/ddPCR (and ~70-85% in some
  series), homologous to human V600E, and highly clonal (rare intratumour
  heterogeneity, ~4%) (Aeschlimann et al. 2024, Vet Comp Oncol, PMID 38659202).
* The established medical standard is an NSAID (piroxicam, COX-2 is overexpressed)
  +/- vinblastine; this is palliative/cytoreductive, not curative (ACVIM
  consensus).
* No BRAF-targeted agent is registered or routinely effective in canine UC;
  human BRAF inhibitors (vemurafenib/dabrafenib class) are human-designed and
  their canine V595E response is unestablished -- so a transfer is NOT corroborated
  and the route stays OPEN under the bar, not promoted on human efficacy.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "UROTHELIAL_PROGRAM", "urothelial_ledger"]

UROTHELIAL_PROGRAM = "piroxicam (COX-2) + vinblastine (established medical standard)"

_ACVIM = "consensus:ACVIM-urothelial"
_BRAF = "PMID:38659202"  # Aeschlimann 2024, Vet Comp Oncol, BRAF V595E in canine UC

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux",
                "Efflux lowers intracellular vinblastine exposure; MDR limits the cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "BRAF V595E driver (target escape)",
                "The defining BRAF V595E oncogenic driver has no obtainable, canine-corroborated "
                "inhibitor in the standard program.",
                "target", _BRAF),
    EscapeRoute("L3", "MAPK reactivation / paradoxical activation",
                "RAF-inhibitor resistance via RAF dimerization and paradoxical MAPK reactivation -- "
                "the known escape even where a BRAF inhibitor is applied.",
                "bypass", _BRAF),
    EscapeRoute("L4", "Apoptosis resistance",
                "Apoptosis dysregulation blunts cytotoxic-induced death.",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy",
                "A non-dividing sub-population survives division-gated cytotoxics.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Local trigonal invasion / obstructive sanctuary",
                "Trigonal/urethral invasion and obstruction create a locally protected, "
                "poorly-perfused compartment.",
                "sanctuary", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity",
                "Subclonal escape; note BRAF V595E itself is highly clonal (rare heterogeneity).",
                "heterogeneity", _BRAF),
    EscapeRoute("L8", "Prostaglandin / COX-2 microenvironment",
                "COX-2-driven prostaglandin signalling supports proliferation, angiogenesis and "
                "immune suppression in the tumour microenvironment.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion",
                "No tumour-directed immune effector is engaged beyond COX-2-mediated effects.",
                "immune", _ACVIM),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency is targeted by this program.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def urothelial_ledger() -> ClosureLedger:
    """Escape closure of canine UC under the established medical standard. OPEN."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none (vinblastine is a P-gp substrate; MDR not addressed)", None),
        # BRAF: OPEN -- druggable driver, but no obtainable canine-corroborated inhibitor.
        # Human BRAF inhibitors are NOT a corroborated transfer, so the bar is not met.
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none obtainable (BRAF V595E has no canine-registered/corroborated inhibitor; "
                     "human BRAF inhibitors' canine V595E response is unestablished)", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (paradoxical MAPK reactivation is the known RAF-inhibitor escape; "
                     "not addressed with obtainable agents)", None),
        RouteClosure(_U["L4"], ClosureStatus.PARTIAL,
                     "cytotoxic (vinblastine) induces some apoptosis; transient and incomplete",
                     Claim("uc-vinblastine",
                           "Vinblastine produces measurable (partial, non-durable) cytoreduction in canine UC.",
                           Provenance(Grade.MEASURED, source=_ACVIM,
                                      note="established palliative activity; not curative")),
                     sites_open=("chemoresistant-clones",)),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (division-gated agents do not kill the non-dividing persister pool)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (trigonal invasion/obstruction is a locally protected compartment)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (subclonal escape unaddressed; the clonal BRAF driver itself is unclosed)", None),
        # COX-2 microenvironment: PARTIAL -- piroxicam targets the overexpressed COX-2 axis,
        # the one genuinely addressed route (established canine activity).
        RouteClosure(_U["L8"], ClosureStatus.PARTIAL,
                     "piroxicam targets the overexpressed COX-2/prostaglandin axis",
                     Claim("uc-piroxicam",
                           "NSAID (piroxicam) targeting of overexpressed COX-2 has measurable, "
                           "established antitumour activity in canine UC (standard of care).",
                           Provenance(Grade.MEASURED, source=_ACVIM,
                                      note="established canine clinical activity; partial, not curative")),
                     sites_open=("COX-independent-signalling",)),
        RouteClosure(_U["L9"], ClosureStatus.OPEN,
                     "none (no tumour-directed immune effector engaged)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger("canine urothelial (transitional cell) carcinoma", UROTHELIAL_PROGRAM, tuple(c))
