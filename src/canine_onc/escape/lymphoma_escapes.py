"""Canine B-cell multicentric lymphoma: the escape universe, graded honestly.

This is the worked example of the escape-closure method inside ``canine_onc``:
the finite set of ways canine B-cell multicentric lymphoma survives a therapy,
and, for two programs (standard-of-care CHOP and a candidate anchored program),
whether each route is CLOSED / PARTIAL / OPEN under the stated bar. The verdict
is the boolean conjunction (:class:`~canine_onc.escape.routes.ClosureLedger`),
never odds.

**Provenance and credit.** The enumeration and every grounded number here are
ported from the lymphoma durable-response work on
``origin/claude/duplicate-codex-prefix-branch-lt1qh6`` (``docs/LYMPHOMA_STATUS.md``,
``docs/LYMPHOMA_COVERAGE_LEDGER.md``, ``docs/LYMPHOMA_DURABLE_RESPONSE.md``),
which itself ports the method from ``origin/claude/canine-hs-analysis-graft``.
Nothing is invented here. Where that branch recorded a route as open at every
evidence grade, it is OPEN here; the method forbids promoting it.

**The honest headline both programs reach.** Neither CHOP nor the candidate
closes the conjunction. The branch's settled finding stands: *with licensed and
off-label agents only, nothing outcome-graded clears the B-cell persister, and
the CNS sanctuary is open at every evidence grade.* A decade-durable response is
therefore NOT established for an obtainable canine program; the ledger names
exactly which routes are open rather than smearing the result into a probability.

Key grounded facts carried over (see that branch for the derivations):

* The growth/efflux bar (~0.090/day) is set by P-glycoprotein; a canine
  randomised trial of valspodar + doxorubicin (n=20, PMID 28357033) showed no
  survival difference -- efflux is not closed from the drug side with chemo.
* CD20 antigen loss is observed in dogs (exons 4 and 5 absent, PMID 32002286),
  so anti-CD20 carries a target-escape route.
* TP53 (25.6%) and TRAF3 (58.1%) are founder lesions (PMID 39922874) -- present
  from diagnosis, so earlier detection cannot remove them.
* Low-dose-rate half-body irradiation added to CHOP improves first-remission
  durability (39% vs 8.7% at 2y; 18% vs 4.4% at 5y; n=75 vs 115, PMID 42525883).
* Caninized anti-CD20 products are established (PMID 38662527); measured CAR-T
  persistence in dogs is ~14-50 days (PMID 32002286, 35898541).
* Smallest anchored B-cell set that maximises the margin: doxorubicin + caninized
  anti-CD20 antibody + verdinexor (XPO1) (+0.101/day; TP53 closes on strict
  potency at only +0.009; the persister remains short by ~1.16x).
* Rescue after first-line CHOP does not durably salvage the resistant-relapse tail:
  in 187 dogs, short PFI during/after CHOP predicted lower rescue response and shorter
  post-rescue PFI/survival with CCNU, L-asparaginase/prednisone or rabacfosadine (the
  canine-licensed relapse agent); immunophenotype affected only rabacfosadine PFI
  (Parker/Thamm 2024, JVIM, PMID 38961691). A measured negative: the heterogeneity/
  relapse tail (L7) is open on real data, not branch inference alone.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import LYMPHOMA_GROWTH_BAR, MarginResult, derive_margin
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "CANDIDATE_PROGRAM",
    "CHOP_PROGRAM",
    "ESCAPE_UNIVERSE",
    "candidate_ledger",
    "candidate_margin_checks",
    "chop_ledger",
]

_BRANCH = "branch:duplicate-codex-prefix-branch-lt1qh6/docs/LYMPHOMA_STATUS.md"
# 2026 latest-research check (PubMed-verified): the first-in-canine anti-CD20 CAR-T
# with canine BBz did NOT persist and drove CD20-NEGATIVE antigen-loss outgrowth;
# human-BBz/FceRgI improvements are preclinical (Goodman 2026, Mol Ther).
_CART26 = "PMID:41376156"
# Bendamustine lymphodepletion pilot (preconditioning only, 11 dogs; Lenz 2026).
_BENDA = "PMID:42969556"
# Creative fix for the CD20-loss escape: a tandem CD19/CD20 CAR (TCAR) built to
# eliminate CD19- and/or CD20-expressing canine DLBCL -- in-vitro only, no canine
# patient data yet (Peng 2026, Mol Cancer Ther).
_TCAR = "PMID:42480604"
# XPO1 inhibitor verdinexor (KPT-335) + doxorubicin/vincristine suppressed canine
# lymphoma cell proliferation more than single agents -- in-vitro only (Primarizky 2026).
_XPO1INV = "PMID:41285475"
# BH3-mimetic (venetoclax) sensitivity is T-cell-restricted in vitro: neoplastic canine
# T lymphocytes are VEN-sensitive (EC50 ~0.023 uM) but most non-indolent B-cell cancers
# are RESISTANT (EC50 ~288 uM); BCL2 level does not predict it (Jegatheeson 2023, JVIM).
_BH3 = "PMID:36433867"
# Rescue-after-CHOP outcome in 187 dogs: short PFI during/after 1st-line CHOP predicts
# lower rescue response and shorter PFI/survival with CCNU, LAP or rabacfosadine; early
# progressors are not durably salvaged (Parker/Thamm 2024, JVIM) -- a measured negative
# grounding the resistant-relapse tail (L7) rather than branch inference alone.
_RESCUE = "PMID:38961691"
# MRD / molecular-relapse DETECTION (not eradication) in canine lymphoma. ASO-PCR/NGS
# detects molecular relapse 42-168 days before clinical manifestation (Kang 2026, J Vet
# Sci review, PMID 42847792); a companion liquid-biopsy review (PMID 42794612) surveys
# ctDNA/CTC/EV MRD assays across canine OSA/HSA/lymphoma/mammary/melanoma. These quantify
# that the persister pool exists and is trackable -- they bound the L5 falsification window
# -- but neither supplies an agent that ERADICATES the dormant pool, so L5 stays OPEN.
_MRD = "PMID:42847792"
_LIQBIOPSY = "PMID:42794612"
# Bendamustine lymphodepletion as preconditioning for autologous canine CAR-T: prospective
# dose-escalation pilot, 11 dogs with relapsed lymphoma, up to 90 mg/m2 well tolerated,
# peripheral lymphodepletion (880 -> 310 cells/uL), IL-6 drop, short-term nodal response in
# 8/11 (Lenz 2026, JVIM, PMID 42969556). The paper states canine CAR-T expansion/persistence
# remains LIMITED; this is a preconditioning step, not a durable immune-effector closure.
_CART_PRECOND = "PMID:42969556"
#: The gilvetmab pivotal trial enrolled 15 dogs with stage III-V lymphoma alongside its
#: melanoma and MCT cohorts and reported NO objective responses in any of them. That is a
#: measured null for checkpoint blockade in canine lymphoma, which is a stronger reason for
#: L9 to stay OPEN than "no effector is engaged": here an effector WAS engaged and the
#: escape held. Recorded as a negative result, per AGENTS.md.
_GILVETMAB_LYMPHOMA_NULL = "PMID:42247661"

_RAB_PK = "PMID:19417014"     # Vail 2009 -- GS-9219 phase I/II, 38 dogs: intracellular PMEG-DP
                              # high and prolonged, plasma PMEG undetectable; 79% response
_RAB_REL = "PMID:28891260"    # Saba 2018 -- RAB relapsed B-cell, 50 dogs: ORR 74%, CR 45%,
                              # median PFI 108 d (172 responders / 203 CRs)
_RAB_DOX = "PMID:28370378"    # Thamm 2017 -- alternating RAB/DOX naive, 54 dogs: ORR 84%,
                              # CR 68%, median PFI 194 d; 2 dogs grade 5 pulmonary fibrosis
_RAB_ASP = "PMID:32064697"    # Cawley 2020 -- RAB + L-asparaginase relapsed, 52 dogs: ORR 67%,
                              # MPFS 63 d -- adding the metabolic arm did NOT extend PFS

RAB_PROGRAM = (
    "rabacfosadine monotherapy (Tanovea; canine-licensed relapse program, 1.0 mg/kg IV q21d)"
)
CHOP_PROGRAM = "CHOP (cyclophosphamide, doxorubicin, vincristine, prednisolone)"
CANDIDATE_PROGRAM = (
    "doxorubicin + caninized anti-CD20 antibody + verdinexor (XPO1) "
    "-- smallest anchored B-cell set"
)


# --------------------------------------------------------------------------
# The escape universe: one route per capability axis the external taxonomy
# (canine_onc.escape.audit.EXTERNAL_TAXONOMY) demands. Disease-level routes for
# canine B-cell multicentric lymphoma; closure is graded per program below.
# --------------------------------------------------------------------------
ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute(
        "L1", "P-glycoprotein / ABCB1 drug efflux",
        "Membrane efflux lowers intracellular exposure of substrate drugs; sets the "
        "~0.090/day growth bar the program must beat.",
        "pharmacokinetic", _BRANCH,
    ),
    EscapeRoute(
        "L2", "CD20 antigen loss",
        "Loss/truncation of CD20 (exons 4-5 absent, PMID 32002286) removes the epitope "
        "that antigen-targeted agents depend on.",
        "target", _BRANCH,
    ),
    EscapeRoute(
        "L3", "Constitutive NF-kB survival via TRAF3 loss",
        "TRAF3 loss-of-function (58.1% founder, PMID 39922874) drives constitutive "
        "NF-kB pro-survival signalling independent of the targeted node.",
        "bypass", _BRANCH,
    ),
    EscapeRoute(
        "L4", "Apoptosis resistance via TP53 loss",
        "TP53 loss-of-function (25.6% founder, PMID 39922874) blunts the intrinsic "
        "apoptotic response that cytotoxics rely on.",
        "apoptosis", _BRANCH,
    ),
    EscapeRoute(
        "L5", "Drug-tolerant persister / dormancy",
        "A non-dividing (duty-cycled) sub-population survives division-gated agents; "
        "the two-state persister wall (f=1, r=1).",
        "phenotypic", _BRANCH,
    ),
    EscapeRoute(
        "L6", "CNS pharmacological sanctuary",
        "The blood-brain barrier shields CNS-resident disease from agents that do not "
        "penetrate; relapse seeds from the privileged site.",
        "sanctuary", _BRANCH,
    ),
    EscapeRoute(
        "L7", "Clonal heterogeneity / resistant subclone",
        "Pre-existing or acquired resistant subclones form a late drug-resistant tail "
        "(~3% at the bar) not removed by clearing the bulk.",
        "heterogeneity", _BRANCH,
    ),
    EscapeRoute(
        "L8", "Microenvironment / niche protection",
        "Stromal and marrow-niche signalling can shelter residual cells; unscoped in "
        "dogs (no canine mechanistic data found).",
        "microenvironment", _BRANCH,
    ),
    EscapeRoute(
        "L9", "Immune evasion / checkpoint",
        "Downregulated antigen presentation and checkpoint engagement let cells evade "
        "immune effectors not recruited by the program.",
        "immune", _BRANCH,
    ),
    EscapeRoute(
        "L10", "Asparagine metabolic dependency escape",
        "Tumour asparagine-synthetase status governs dependence on exogenous "
        "asparagine; the ASNS-low subset is the asparaginase-sensitive compartment.",
        "metabolic", _BRANCH,
    ),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


# --------------------------------------------------------------------------
# CHOP -- standard of care. Effective (median PFS ~176 d) but not curative; the
# conjunction is OPEN, with most routes unaddressed by a cytotoxic backbone.
# --------------------------------------------------------------------------
def chop_ledger() -> ClosureLedger:
    """Escape closure of canine B-cell lymphoma under CHOP. Verdict: OPEN."""
    c = [
        # L1 efflux: OPEN. Doxorubicin and vincristine are P-gp substrates; the
        # valspodar RCT showed no survival benefit, so efflux is not closed.
        RouteClosure(
            _U["L1"], ClosureStatus.OPEN,
            "none (doxorubicin/vincristine are P-gp substrates; valspodar RCT negative)",
            None,
        ),
        # L2 antigen loss: CLOSED by irrelevance -- CHOP carries no antigen-targeted
        # agent, so CD20 loss cannot mediate escape FROM CHOP. A real, non-circular
        # derivation, not a demonstration claim.
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: CHOP uses no antigen-targeted agent, so CD20 loss cannot "
            "mediate escape from it",
            Claim(
                "chop-no-antigen-dependence",
                "CHOP depends on no surface antigen, so antigen loss is not an escape route from it.",
                Provenance(Grade.DERIVED, source="derivation:no-antigen-targeted-agent-in-CHOP",
                           note="closure by non-dependence, not by demonstration"),
            ),
        ),
        # L3 NF-kB bypass: OPEN -- CHOP does not target NF-kB; TRAF3-loss survival persists.
        RouteClosure(
            _U["L3"], ClosureStatus.OPEN,
            "none (CHOP does not target NF-kB; constitutive survival signalling persists)",
            None,
        ),
        # L4 apoptosis/TP53: PARTIAL -- cytotoxic kill clears the TP53-wt bulk, but the
        # 25.6% TP53-null founder fraction resists. The obvious creative apoptosis-targeting
        # fix (a BH3-mimetic) is specifically shown NOT to rescue this disease: canine
        # Non-indolent B-cell lymphoma has a venetoclax EC50 *population mean* far above
        # reach, but the published summary does not characterise the distribution. See
        # escape.personalization: an SD 2.4x the mean of a non-negative quantity admits a
        # sensitive subset, bounded distribution-free at 0-85.5%. The route stays PARTIAL
        # either way -- this is a precision fix to an over-stated claim, not a promotion.
        RouteClosure(
            _U["L4"], ClosureStatus.PARTIAL,
            "cytotoxic DNA damage clears TP53-wt bulk; TP53-null founders resist. The BH3-mimetic "
            f"fix is NOT ruled out, only unevidenced: the non-indolent B-cell venetoclax EC50 "
            f"MEAN is ~288 uM (SD ~700 uM, 18 dogs, in vitro) against ~0.023 uM in neoplastic "
            f"T cells, PMID {_BH3.split(':')[1]}. The mean is unreachable; the distribution is "
            f"uncharacterised (individual EC50s unpublished) and admits a sensitive subset of "
            f"0-85.5%. This matters because BH3-mimetics act at MOMP, DOWNSTREAM of the p53 "
            f"transcriptional programme, so a sensitive subset would not be defeated by the "
            f"TP53-null founders that are this route's residual -- the one agent class that "
            f"could address them is the one the summary statistics cannot adjudicate",
            Claim(
                "chop-tp53wt-kill",
                "CHOP clears the TP53-wt bulk (median PFS ~176 d); the TP53-null "
                "founder fraction (25.6%) is the residual.",
                Provenance(Grade.DERIVED, source="derivation:founder-fraction+PMID:39922874",
                           note="TP53-null founder frequency bounds the resistant fraction"),
            ),
            sites_open=("TP53-null-founder-subclones",),
        ),
        # L5 persister: OPEN -- division-gated cytotoxics miss non-dividing persisters.
        # Actively TESTED creatively: pharmacologic autophagy inhibition (the canonical
        # persister-survival mechanism) with hydroxychloroquine + doxorubicin in a 30-dog
        # canine phase I trial achieved PD-confirmed autophagy blockade in tumours (100x
        # plasma HCQ) and ORR 93.3%, but PFI (~5 mo) was only COMPARABLE to single-agent
        # doxorubicin (Barnard 2014, Autophagy, PMID 24991836) -- target engaged, no
        # durability gain, so the persister route is tested-but-unclosed, not merely assumed.
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none (division-gated cytotoxics miss the non-dividing pool; autophagy inhibition "
            "with hydroxychloroquine+doxorubicin was pharmacodynamically achieved in canine "
            "lymphoma but did not improve PFI over doxorubicin, PMID 24991836). MRD monitoring "
            f"now confirms the residual pool empirically -- ASO-PCR/NGS detects molecular relapse "
            f"42-168 d before clinical disease (PMID {_MRD.split(':')[1]}; liquid-biopsy survey "
            f"PMID {_LIQBIOPSY.split(':')[1]}) -- but detection is not eradication, so L5 stays OPEN. "
            "See canine_onc.escape.persister for the two-state model whose eradication condition "
            "(rate >= beta+kp) this 42-168 d window now bounds",
            None,
        ),
        # L6 CNS sanctuary: OPEN -- CHOP does not reliably penetrate the CNS.
        RouteClosure(
            _U["L6"], ClosureStatus.OPEN,
            "none (CHOP agents do not reliably cross the blood-brain barrier)",
            None,
        ),
        # L7 heterogeneity: PARTIAL -- bulk cleared, ~3% late drug-resistant tail remains.
        RouteClosure(
            _U["L7"], ClosureStatus.PARTIAL,
            "bulk cleared; ~3% late drug-resistant tail at the bar",
            Claim(
                "chop-late-tail",
                "CHOP clears bulk disease but leaves a ~3% late drug-resistant tail (branch inference). "
                "The resistant-relapse fraction is not durably salvaged: in 187 dogs, short PFI during/"
                "after 1st-line CHOP predicted lower rescue response and shorter post-rescue PFI/survival "
                "with CCNU, L-asparaginase/prednisone or rabacfosadine (immunophenotype affected only "
                f"rabacfosadine PFI) (PMID {_RESCUE.split(':')[1]}) -- a measured negative corroborating "
                "that the tail is open, not an inference alone.",
                Provenance(Grade.DERIVED, source=_BRANCH + "+" + _RESCUE,
                           note="late-tail fraction inferred from the grounded clock; rescue-failure "
                                "measured in 187 dogs (early progressors not salvaged)"),
            ),
            sites_open=("late-drug-resistant-tail", "early-CHOP-progressors-fail-rescue"),
        ),
        # L8 microenvironment: OPEN -- not addressed; unscoped in dogs.
        RouteClosure(
            _U["L8"], ClosureStatus.OPEN,
            "none (niche protection not addressed; no canine mechanistic data)",
            None,
        ),
        # L9 immune: OPEN -- prednisolone is immunosuppressive; no immune effector engaged.
        RouteClosure(
            _U["L9"], ClosureStatus.OPEN,
            "none (CHOP engages no tumour-directed immune effector; prednisolone is immunosuppressive). "
            "The rational immune-effector path -- autologous CAR-T on the human B-cell template -- has a "
            f"real 2026 canine step: bendamustine lymphodepletion preconditioning (11 dogs, up to 90 mg/m2, "
            f"880 -> 310 cells/uL, nodal response 8/11; PMID {_CART_PRECOND.split(':')[1]}), but that same "
            "report states canine CAR-T expansion/persistence is still LIMITED, so the effector is not yet "
            "a closure. The cheaper effector was tested and failed outright: the gilvetmab pivotal trial "
            f"gave a caninized anti-PD-1 to 15 dogs with stage III-V lymphoma and recorded NO objective "
            f"responses, against a 46% ORR in MCT and 20% in melanoma in the same study "
            f"(PMID {_GILVETMAB_LYMPHOMA_NULL.split(':')[1]}). Checkpoint blockade is therefore not the "
            "missing arm here, and L9 stays OPEN for a measured reason rather than an untested one",
            None,
        ),
        # L10 metabolic: OPEN for base CHOP (no asparaginase). L-asparaginase addition
        # (L-CHOP) would close the ASNS-low subset -- a different program.
        RouteClosure(
            _U["L10"], ClosureStatus.OPEN,
            "none in base CHOP (L-asparaginase, not in this backbone, would close the ASNS-low "
            "subset). A second metabolic dependency is a NAMED CANDIDATE, not a closure: glutaminase "
            "is over-expressed in canine large-cell alimentary lymphoma lines and the glutaminase "
            "inhibitor CB-839 (telaglenastat) induced dose-dependent growth suppression, G0/G1 arrest "
            "and apoptosis with glutamine accumulation and TCA-intermediate depletion in vitro (Sakai "
            "2025, PMID 40988645) -- canine cell-line data only (no in-vivo/clinical evidence) and in "
            "alimentary, not multicentric, disease, so the route stays OPEN",
            None,
        ),
    ]
    return ClosureLedger("canine B-cell multicentric lymphoma", CHOP_PROGRAM, tuple(c))


# --------------------------------------------------------------------------
# Candidate anchored program. Closes NF-kB and tightens efflux / apoptosis /
# immune / heterogeneity relative to CHOP, but the CNS sanctuary and the
# persister remain OPEN -- so the conjunction is still OPEN. This is the
# branch's honest result, not a win.
# --------------------------------------------------------------------------
def candidate_ledger() -> ClosureLedger:
    """Escape closure under the smallest anchored B-cell set. Verdict: OPEN."""
    c = [
        # L1 efflux: PARTIAL -- verdinexor is not meaningfully P-gp-effluxed and the
        # antibody is not a substrate, but doxorubicin still is.
        RouteClosure(
            _U["L1"], ClosureStatus.PARTIAL,
            "verdinexor (non-substrate) and antibody bypass efflux; doxorubicin arm remains a substrate",
            Claim(
                "verdinexor-efflux-floor",
                "Verdinexor and the anti-CD20 antibody are not meaningfully P-gp effluxed, "
                "giving an exposure floor the chemo arm lacks.",
                Provenance(Grade.TRANSFERRED, source="consensus:XPO1-inhibitor-efflux+" + _BRANCH,
                           transfer_direction="verdinexor is less P-gp-effluxed than selinexor; "
                           "transfer bounds exposure from BELOW (a floor), never raises the native bar"),
            ),
            sites_open=("doxorubicin-arm-efflux",),
        ),
        # L2 CD20 antigen loss: OPEN -- anti-CD20 is vulnerable; tandem CD19/CD20 (not in
        # this set) would be needed.
        RouteClosure(
            _U["L2"], ClosureStatus.OPEN,
            "none in this set (anti-CD20 is vulnerable to CD20 loss; tandem CD19/CD20 not included). "
            "The 2026 latest-research check confirms the escape: first-in-canine anti-CD20 CAR-T drove "
            "CD20-NEGATIVE outgrowth and did not persist (PMID 41376156). The creative fix aimed "
            "squarely at this escape -- a tandem CD19/CD20 CAR that kills CD19- and/or CD20-positive "
            "canine DLBCL (PMID 42480604) -- is in-vitro only with no canine-patient data, as is "
            "XPO1-inhibitor (verdinexor) + CHOP-agent synergy (PMID 41285475); antigen loss is "
            "measured, not hypothetical, and remains unclosed. Even the enabling step for a durable "
            "cell therapy is still being built: bendamustine lymphodepletion preconditioning was "
            "tolerable in an 11-dog pilot with a short-term nodal decrease in 8/11 but no efficacy or "
            f"persistence endpoint (PMID {_BENDA.split(':')[1]})",
            None,
        ),
        # L3 NF-kB bypass: CLOSED -- XPO1 inhibition retains IkB/p53 in the nucleus,
        # dampening constitutive NF-kB survival signalling; verdinexor has anchored
        # canine anti-lymphoma activity.
        RouteClosure(
            _U["L3"], ClosureStatus.CLOSED,
            "verdinexor (XPO1 inhibition) nuclear-retains IkB, suppressing constitutive NF-kB",
            Claim(
                "verdinexor-nfkb",
                "XPO1 inhibition retains IkB (and p53) in the nucleus, suppressing "
                "constitutive NF-kB survival signalling; verdinexor is anchored in canine lymphoma.",
                Provenance(Grade.TRANSFERRED, source="consensus:XPO1-IkB-mechanism+" + _BRANCH,
                           transfer_direction="XPO1->IkB nuclear-retention mechanism conserved "
                           "human->dog; canine verdinexor has measured anti-lymphoma activity, "
                           "so the transfer is corroborated natively, not merely assumed",
                           # Report 096. The MECHANISM is corroborated and its IkB-dependency
                           # is knockdown-validated (PMID 33975179, selinexor in neuroblastoma:
                           # IkB nuclear retention, synergy abrogated by IkB siRNA). The
                           # MAGNITUDE is not measured in any species, so it is declared here
                           # rather than left in prose. Report 091 closed this route by
                           # COMPOSING two such suppressors to 0.99 against a 0.95 requirement;
                           # one agent at 0.90 does not close it, so the granted number cannot
                           # have been reverse-engineered from the requirement -- which is the
                           # signature closure_guard_audit's demonstration claim carries.
                           stipulated_inputs=(
                               (
                                   "a single XPO1->IkB suppressor achieves >=0.90 fractional "
                                   "NF-kB suppression: mechanism corroborated (PMID 33975179, "
                                   "IkB-dependency knockdown-validated, neuroblastoma), "
                                   "magnitude unmeasured in any species"
                               ),
                               (
                                   "the two named suppressors (XPO1->IkB nuclear retention; "
                                   "GR->p65 transrepression) are <44.4% redundant (report "
                                   "091's critical redundancy)"
                               ),
                           )),
            ),
        ),
        # L4 apoptosis/TP53: PARTIAL -- XPO1 inhibition restores nuclear TP53 (helps
        # TP53-wt) but TP53-null persists; the branch margin is razor-thin (+0.009).
        RouteClosure(
            _U["L4"], ClosureStatus.PARTIAL,
            "XPO1 inhibition restores nuclear TP53 in TP53-wt cells; TP53-null persists (+0.009 margin)",
            Claim(
                "candidate-tp53",
                "Nuclear TP53 restoration closes TP53-wt on strict potency at only +0.009/day; "
                "TP53-null founders are not covered.",
                Provenance(Grade.DERIVED, source=_BRANCH,
                           note="razor-thin derived margin; not a robust closure"),
            ),
            sites_open=("TP53-null-founder-subclones",),
        ),
        # L5 persister: OPEN -- per branch, nothing obtainable clears the B-cell
        # persister (short by ~1.16x).
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none obtainable (B-cell persister short by ~1.16x; no licensed/off-label agent closes it)",
            None,
        ),
        # L6 CNS sanctuary: OPEN -- closes in the model only with trial-stage CD20 CAR-T
        # + craniospinal RT + HBI on four ASSUMED potencies; not in this obtainable set.
        # The 2026 check weakens even that modelled path: canine CD20 CAR-T did not
        # persist (PMID 41376156), and preconditioning is still at the pilot stage
        # (bendamustine lymphodepletion, PMID 42969556).
        RouteClosure(
            _U["L6"], ClosureStatus.OPEN,
            "none in this set (CNS closes only with trial-stage CD20 CAR-T + craniospinal RT "
            "on assumed potencies; 2026 canine CAR-T did not persist, PMID 41376156, and "
            "lymphodepleting preconditioning is still a pilot, PMID 42969556)",
            None,
        ),
        # L7 heterogeneity: PARTIAL -- early detection removes rare mutational escapes but
        # not phenotypic ones; late tail remains.
        RouteClosure(
            _U["L7"], ClosureStatus.PARTIAL,
            "early detection removes rare mutational escapes; phenotypic late tail remains",
            Claim(
                "candidate-heterogeneity",
                "The three-filter search removes rare mutational escapes but not phenotypic "
                "(persister-linked) ones; a late tail remains.",
                Provenance(Grade.DERIVED, source=_BRANCH,
                           note="mutational vs phenotypic escape distinction from the search"),
            ),
            sites_open=("phenotypic-late-tail",),
        ),
        # L8 microenvironment: OPEN -- unscoped in dogs.
        RouteClosure(
            _U["L8"], ClosureStatus.OPEN,
            "none (niche protection unscoped; no canine mechanistic data)",
            None,
        ),
        # L9 immune: PARTIAL -- the caninized anti-CD20 antibody recruits effector-cell
        # killing (established product), but checkpoint/MHC evasion is not addressed
        # (anti-PD-1 potency ASSUMED).
        RouteClosure(
            _U["L9"], ClosureStatus.PARTIAL,
            "caninized anti-CD20 recruits Fc effector killing; checkpoint/MHC evasion not addressed",
            Claim(
                "candidate-adcc",
                "An established caninized anti-CD20 antibody depletes circulating B cells in "
                "dogs, measured by flow cytometry; ADCC/CDC is the presumed mechanism of that "
                "depletion and was not itself assayed. Checkpoint and antigen-presentation "
                "evasion remain uncovered.",
                Provenance(Grade.TRANSFERRED, source="PMID:38662527",
                           transfer_direction="antibody Fc effector mechanism established for canine "
                           "anti-CD20 products; direction: engages effector killing, does not address "
                           "checkpoint/MHC evasion"),
            ),
            sites_open=("checkpoint-and-MHC-evasion",),
        ),
        # L10 metabolic: OPEN -- no asparaginase in this set.
        RouteClosure(
            _U["L10"], ClosureStatus.OPEN,
            "none in this set (no asparaginase; ASNS-low subset uncovered)",
            None,
        ),
    ]
    return ClosureLedger("canine B-cell multicentric lymphoma", CANDIDATE_PROGRAM, tuple(c))


# --------------------------------------------------------------------------
# Canine-LICENSED relapse program, enumerated because its absence was a gap: it
# is the registered indication for rabacfosadine. Its distinguishing feature is
# that efflux (L1) genuinely CLOSES -- the active moiety is a charged, trapped
# metabolite and no arm is a P-gp substrate -- yet the conjunction stays OPEN on
# the persister, sanctuary, apoptosis, niche, immune and metabolic routes. A
# closed route is not a closed program.
# --------------------------------------------------------------------------
def rabacfosadine_ledger() -> ClosureLedger:
    """Escape closure under licensed rabacfosadine monotherapy. Verdict: OPEN."""
    c = [
        # L1 efflux: CLOSED. PMEG is delivered as a double prodrug and phosphorylated
        # INTRACELLULARLY to PMEG-diphosphate, a charged, membrane-impermeant species
        # that is not an efflux substrate; and this program has no P-gp-substrate arm.
        # Non-circular: established prodrug pharmacology, confirmed by measured canine
        # intracellular persistence with undetectable plasma parent.
        RouteClosure(
            _U["L1"], ClosureStatus.CLOSED,
            "not effluxable: the active moiety PMEG-diphosphate is charged and "
            "membrane-impermeant once phosphorylated intracellularly, and no arm of this "
            "program is a P-gp substrate",
            Claim(
                "rabacfosadine-trapped-metabolite",
                "Rabacfosadine delivers PMEG as a double prodrug; intracellular "
                "phosphorylation yields PMEG-diphosphate, which cannot recross the membrane "
                "and is not a P-glycoprotein substrate. Measured canine data show high and "
                "prolonged intracellular PMEG-DP in PBMCs with plasma PMEG below detection, "
                "so efflux does not deplete the active moiety; effective efflux-mediated "
                "exposure loss derives to zero.",
                Provenance(
                    Grade.DERIVED,
                    source=f"derivation:trapped-charged-metabolite+{_RAB_PK}",
                    note="derived from measured canine inputs (intracellular PMEG-DP "
                         "persistence, undetectable plasma PMEG) by stated, non-circular "
                         "prodrug pharmacology; see reports/026",
                ),
            ),
        ),
        # L2 antigen loss: CLOSED by irrelevance, exactly as for CHOP -- this program
        # carries no antigen-targeted agent, so CD20 loss cannot mediate escape from it.
        RouteClosure(
            _U["L2"], ClosureStatus.CLOSED,
            "not engaged: rabacfosadine is not antigen-targeted, so CD20 loss cannot "
            "mediate escape from it",
            Claim(
                "rabacfosadine-no-antigen-target",
                "Rabacfosadine acts as a nucleotide analogue on DNA, carrying no "
                "antigen-directed arm, so loss of a surface antigen cannot confer escape.",
                Provenance(
                    Grade.DERIVED,
                    source="derivation:no-antigen-targeted-agent-in-rabacfosadine",
                    note="same non-circular irrelevance argument already applied to CHOP L2",
                ),
            ),
        ),
        # L3 NF-kB / parallel survival: OPEN -- nothing in this program targets it.
        RouteClosure(
            _U["L3"], ClosureStatus.OPEN,
            "none (monotherapy carries no NF-kB- or survival-pathway-directed arm; "
            "DNA damage alone does not suppress the bypass)",
            None,
        ),
        # L4 apoptosis resistance: OPEN -- no steroid and no BH3-mimetic in this program.
        RouteClosure(
            _U["L4"], ClosureStatus.OPEN,
            "none (no glucocorticoid and no BH3-mimetic arm; apoptotic threshold untouched)",
            None,
        ),
        # L5 persister: OPEN, and measured-mechanistic rather than merely unaddressed --
        # the agent is PREFERENTIALLY cytotoxic to cells with a high proliferation index,
        # so a non-dividing pool is inherently less targeted.
        RouteClosure(
            _U["L5"], ClosureStatus.OPEN,
            "none, and disfavoured by design: rabacfosadine is preferentially cytotoxic to "
            f"cells with a HIGH proliferation index ({_RAB_PK.split(':')[1]}), so a "
            "non-dividing persister pool is inherently less targeted; the finite median PFI "
            f"of 108 d in relapsed disease ({_RAB_REL.split(':')[1]}) is consistent with regrowth "
            "from that pool",
            None,
        ),
        # L6 CNS sanctuary: OPEN -- no canine CNS-penetration data for this agent.
        RouteClosure(
            _U["L6"], ClosureStatus.OPEN,
            "none (no canine CNS-penetration data for rabacfosadine; delivered fraction at "
            "the sanctuary site is unmeasured)",
            None,
        ),
        # L7 clonal heterogeneity: OPEN -- most dogs do not reach CR.
        RouteClosure(
            _U["L7"], ClosureStatus.OPEN,
            "none: only 45% of relapsed dogs achieve a complete response "
            f"({_RAB_REL.split(':')[1]}), so a majority retain residual disease and the "
            "worst-covered subclone is uncovered by a single genotype-independent agent",
            None,
        ),
        # L8 niche / stromal protection: OPEN.
        RouteClosure(
            _U["L8"], ClosureStatus.OPEN,
            "none (no niche-disruptor arm; stromal protection at residual sites untouched)",
            None,
        ),
        # L9 immune evasion: OPEN -- and the agent is itself lymphodepleting.
        RouteClosure(
            _U["L9"], ClosureStatus.OPEN,
            "none (no immune-directed arm; the agent preferentially targets lymphoid cells, "
            "so it does not recruit host immunity against the tumour)",
            None,
        ),
        # L10 metabolic: OPEN, with a measured NEGATIVE against the obvious fix --
        # adding L-asparaginase did not extend PFS.
        RouteClosure(
            _U["L10"], ClosureStatus.OPEN,
            "none, and the obvious metabolic addition is a measured negative: concurrent "
            f"L-asparaginase gave MPFS 63 d ({_RAB_ASP.split(':')[1]}), shorter than "
            f"rabacfosadine alone in relapse (108 d, {_RAB_REL.split(':')[1]}), so asparagine "
            "depletion does not close the metabolic route here",
            None,
        ),
    ]
    return ClosureLedger("canine B-cell multicentric lymphoma", RAB_PROGRAM, tuple(c))


# --------------------------------------------------------------------------
# Derived kill-vs-bar margins (the quantitative layer behind the grades).
# Only kill rates the lymphoma branch actually DERIVED are ported; nothing is
# fabricated. On that branch, verdinexor's derived B-cell kill is 0.27/day; its
# other anchored agents' rates are not reproduced here (they would be ASSUMED
# without the branch's grounded IC50/exposure inputs), so they are omitted rather
# than invented.
#
# The lesson this layer makes concrete: verdinexor out-kills regrowth on its own
# axis (margin > 0), yet the PROGRAM conjunction is still OPEN -- clearing the
# growth bar says nothing about the CNS sanctuary or the persister duty-cycle,
# which are separate routes closed on their own terms (and are not).
# --------------------------------------------------------------------------
_VERDINEXOR_KILL_B_CELL_PER_DAY = 0.27  # branch-DERIVED (B-cell); see _BRANCH


def candidate_margin_checks() -> list[MarginResult]:
    """Kill-vs-bar margins for the candidate's agents whose kill rate is anchored.

    Returns a list of :class:`~canine_onc.escape.margin.MarginResult`. Each is a
    recomputation here (``kill - bar``) of a rate the branch derived, not a fresh
    assertion. Agents without a ported kill rate are deliberately absent.
    """
    return [
        derive_margin("verdinexor (XPO1)", _VERDINEXOR_KILL_B_CELL_PER_DAY, LYMPHOMA_GROWTH_BAR),
    ]
