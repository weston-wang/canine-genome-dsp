"""Canine transmissible venereal tumour (CTVT): the escape universe as a POSITIVE control.

CTVT matters here precisely because it is the counter-example: it is the one
common canine cancer that vincristine monotherapy reliably *cures*. If the
escape-closure method were rigged to always return OPEN, CTVT would expose that.
It does not: most routes CLOSE on MEASURED canine complete-remission data, and the
conjunction falls short of fully CLOSED only because of the small, documented
vincristine-resistant / metastatic / immunosuppressed-host minority. The method
tracks the biology -- a near-closed conjunction for a near-curable disease.

Grounded facts:

* Vincristine monotherapy (0.025 mg/kg weekly) produced complete clinical
  remission in 100/100 dogs in a prospective study (time-to-remission varied with
  tumour mass, age and season) (Scarpelli et al. 2010, Vet J, PMID 19109042).
* Even extragenital/ocular CTVT reached complete remission in all but one of 25
  dogs with vincristine +/- excision (Komnenou et al. 2015, Vet Rec, PMID 25888603).
* CTVT is a clonally transmissible allograft (a single ~11,000-year-old lineage)
  that is genetically stable relative to a carcinoma, undergoes an
  immune-mediated regression phase, and metastasises only rarely (higher in
  neonatal/immunocompromised hosts) (consensus).

So a MEASURED complete remission/cure is direct evidence that the enumerated
survival routes are not operative in the immunocompetent host: those routes are
CLOSED. The documented real failure modes -- P-gp-mediated vincristine resistance,
rare metastasis, and progression in immunosuppressed hosts -- are the PARTIAL
routes, named with the site still open.

Latest-research check (2026, PubMed-verified) -- confirmatory, no status change:

* A transcriptomic pilot of vincristine response grouped CTVT tumours into complete
  response, partial response and resistant, and found resistant tumours upregulate
  stress-adaptation/resistance genes (XPO1, GNG4, KCNJ3) while complete responders
  upregulate immune genes (CD79A, CD19) (Lopez-Valbuena et al. 2026, Res Vet Sci,
  PMID 42001618). This gives a molecular basis for the SAME resistant minority that
  the L1 efflux/resistance PARTIAL already names -- it strengthens, and does not
  overturn, the positive-control structure (7/10 CLOSED, 3 PARTIAL).
* Silver nanoparticles were cytotoxic to a CTVT cell line in vitro (Palacios Estrada
  et al. 2026, Front Vet Sci, PMID 42339102): preliminary cell-line work, not a
  closure and not needed -- vincristine already cures the immunocompetent case.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["CTVT_PROGRAM", "ESCAPE_UNIVERSE", "ctvt_ledger"]

CTVT_PROGRAM = "vincristine monotherapy (weekly until remission)"

_CONSENSUS = "consensus:CTVT-biology"
_VCR = "PMID:19109042"       # Scarpelli 2010, Vet J, 100 dogs -> complete remission
_OCULAR = "PMID:25888603"    # Komnenou 2015, Vet Rec, extragenital/ocular CTVT remission
_TXN = "PMID:42001618"       # Lopez-Valbuena 2026, Res Vet Sci, vincristine-response transcriptomics


def _remission_claim(name: str, statement: str, source: str = _VCR) -> Claim:
    """A closure grounded on the MEASURED complete-remission outcome.

    `source` exists because report 482 found this claim asserting the 2026
    transcriptomic finding while its provenance cited only the remission trial:
    the transcriptomics PMID sat in the adjacent `closing_mechanism` string.
    A claim must carry every source its own statement rests on, because an
    audit that reads provenance alone cannot see the neighbouring field.
    """
    return Claim(name, statement,
                 Provenance(Grade.MEASURED, source=source,
                            note="complete clinical remission in 100/100 dogs directly evidences "
                            "that this survival route is not operative in the immunocompetent host"),
                 tags=("often_misreported",))


ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux",
                "P-gp upregulation is the documented mechanism of the rare vincristine-resistant CTVT.",
                "pharmacokinetic", _CONSENSUS),
    EscapeRoute("L2", "Mitotic/microtubule target escape",
                "Loss of vincristine's mitotic-arrest effect; CTVT is highly proliferative and sensitive.",
                "target", _VCR),
    EscapeRoute("L3", "Parallel survival-pathway bypass",
                "An alternative survival pathway bypassing vincristine cytotoxicity.",
                "bypass", _VCR),
    EscapeRoute("L4", "Apoptosis resistance",
                "Resistance to vincristine-induced mitotic catastrophe/apoptosis.",
                "apoptosis", _VCR),
    EscapeRoute("L5", "Drug-tolerant persister / relapse after remission",
                "A persister pool regrowing after clinical remission; CTVT remission is typically durable/curative.",
                "phenotypic", _VCR),
    EscapeRoute("L6", "Metastatic reservoir",
                "Spread beyond the primary (rare in immunocompetent hosts; higher in neonatal/"
                "immunocompromised dogs).",
                "sanctuary", _CONSENSUS),
    EscapeRoute("L7", "Clonal heterogeneity",
                "Resistant subclones; CTVT is a genetically stable clonal allograft with uniform response.",
                "heterogeneity", _VCR),
    EscapeRoute("L8", "Host microenvironment",
                "Whether the host microenvironment shelters the tumour; in CTVT host immunity drives "
                "the regression phase.",
                "microenvironment", _CONSENSUS),
    EscapeRoute("L9", "Immune evasion",
                "MHC downregulation lets CTVT evade host immunity in the progressive phase and in "
                "immunosuppressed hosts.",
                "immune", _CONSENSUS),
    EscapeRoute("L10", "Metabolic dependency escape",
                "A metabolic route to survival; none is documented as a CTVT failure mode.",
                "metabolic", _VCR),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def ctvt_ledger() -> ClosureLedger:
    """Escape closure of CTVT under vincristine. The highest closure fraction by far.

    Verdict is strictly OPEN only because of the documented rare failure minority
    (vincristine resistance, metastasis, immunosuppressed hosts); 7/10 routes CLOSE
    on MEASURED complete-remission data -- the method's positive control.
    """
    c = [
        # L1 efflux: PARTIAL -- rare P-gp-mediated vincristine resistance (doxorubicin salvage).
        RouteClosure(_U["L1"], ClosureStatus.PARTIAL,
                     "vincristine clears typical CTVT; rare P-gp-mediated resistance (doxorubicin salvage); "
                     "resistant tumours upregulate XPO1/GNG4/KCNJ3 (" + _TXN + ")",
                     _remission_claim("ctvt-efflux",
                                      "Vincristine achieves complete remission in the large majority; "
                                      "P-gp-mediated resistance is a documented but uncommon exception, and "
                                      "2026 transcriptomics link the resistant minority to XPO1/stress-"
                                      "adaptation gene upregulation.",
                                      source=_VCR + "+" + _TXN),
                     sites_open=("rare-P-gp-vincristine-resistant-cases",
                                 "XPO1/GNG4/KCNJ3-high-resistant-transcriptome")),
        RouteClosure(_U["L2"], ClosureStatus.CLOSED,
                     "vincristine mitotic arrest clears highly-proliferative CTVT (complete remission)",
                     _remission_claim("ctvt-mitotic",
                                      "Vincristine (microtubule inhibitor) induces complete remission "
                                      "in CTVT, closing the mitotic-target route.")),
        RouteClosure(_U["L3"], ClosureStatus.CLOSED,
                     "no effective bypass in sensitive disease (complete remission achieved)",
                     _remission_claim("ctvt-bypass",
                                      "Complete remission shows no parallel survival pathway rescues "
                                      "typical CTVT from vincristine.")),
        RouteClosure(_U["L4"], ClosureStatus.CLOSED,
                     "vincristine-induced death is not resisted in typical CTVT (complete remission)",
                     _remission_claim("ctvt-apoptosis",
                                      "Complete remission shows vincristine-induced mitotic "
                                      "catastrophe/apoptosis is effective.")),
        RouteClosure(_U["L5"], ClosureStatus.CLOSED,
                     "remission is typically durable/curative (no persister relapse in the usual case)",
                     _remission_claim("ctvt-persister",
                                      "CTVT remission after vincristine is typically durable and "
                                      "curative, evidencing clearance of any persister pool.")),
        # L6 metastasis: PARTIAL -- rare, higher in immunocompromised hosts.
        RouteClosure(_U["L6"], ClosureStatus.PARTIAL,
                     "primary (incl. extragenital/ocular) clears; metastasis is rare but real",
                     Claim("ctvt-metastasis",
                           "Extragenital/ocular CTVT reaches complete remission with vincristine "
                           "(+/- excision); metastasis is uncommon and concentrated in "
                           "neonatal/immunocompromised hosts.",
                           Provenance(Grade.MEASURED, source=_OCULAR,
                                      note="extragenital response measured; metastatic minority remains")),
                     sites_open=("rare-metastatic-and-immunocompromised-hosts",)),
        RouteClosure(_U["L7"], ClosureStatus.CLOSED,
                     "clonal, genetically stable allograft; uniform vincristine response",
                     _remission_claim("ctvt-heterogeneity",
                                      "CTVT is a single clonal transmissible lineage with uniform "
                                      "vincristine sensitivity, so clonal heterogeneity does not rescue it.")),
        RouteClosure(_U["L8"], ClosureStatus.CLOSED,
                     "host immunity drives regression rather than sheltering the tumour",
                     Claim("ctvt-microenv",
                           "The CTVT host microenvironment mediates an immune regression phase, "
                           "aiding rather than sheltering; it is not a survival route for the tumour.",
                           Provenance(Grade.DERIVED, source=_CONSENSUS,
                                      note="documented regression phase; microenvironment is pro-clearance"))),
        # L9 immune evasion: PARTIAL -- MHC downregulation in progressive phase / immunosuppressed hosts.
        RouteClosure(_U["L9"], ClosureStatus.PARTIAL,
                     "vincristine clears disease and immunity regresses it; MHC-low evasion persists in "
                     "immunosuppressed hosts",
                     Claim("ctvt-immune",
                           "CTVT downregulates MHC to evade immunity in the progressive phase; this "
                           "matters mainly where host immunity is impaired, while vincristine still clears "
                           "the immunocompetent host.",
                           Provenance(Grade.DERIVED, source=_CONSENSUS,
                                      note="immune-evasion phase documented; load-bearing in immunosuppression")),
                     sites_open=("immunosuppressed-host-progression",)),
        RouteClosure(_U["L10"], ClosureStatus.CLOSED,
                     "no metabolic escape is a documented CTVT failure mode (cure achieved regardless)",
                     Claim("ctvt-metabolic",
                           "No metabolic survival route is demonstrated in CTVT, and vincristine achieves "
                           "complete remission, so no metabolic escape is load-bearing in the usual case.",
                           Provenance(Grade.DERIVED, source=_VCR,
                                      note="derived from the measured cure: no un-addressed metabolic escape operative"))),
    ]
    return ClosureLedger("canine transmissible venereal tumour (CTVT)", CTVT_PROGRAM, tuple(c))
