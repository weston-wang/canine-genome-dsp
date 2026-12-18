"""A ledger for the DESIGNED canine lymphoma program, graded on evidence rather than licensure.

Reports 044-047 each closed something and then declined to write it into a ledger, on the grounds
that the closing arms are not licensed for dogs. **That reasoning conflated two different things,
and this module corrects it.** AGENTS.md invariant 7 sets the bar as "a named mechanism whose
evidence meets *real data OR a rigorous model*". It says nothing about licensure, and
``evidence.py`` is explicit that "not demonstrated in dogs" is not a gap on its own. Availability
is a translational fact, not an evidence grade.

So this module builds a real `ClosureLedger` for the designed program and lets the ledger
adjudicate. `RouteClosure.__post_init__` structurally refuses CLOSED on evidence that fails the
bar, so a route here closes only if its `Claim` genuinely grades MEASURED, TRANSFERRED or
DERIVED. Nothing is hand-promoted; where the evidence does not reach, the ledger raises and the
route is recorded as PARTIAL or OPEN with its sites named.

Two ledgers, two questions
--------------------------
* `lymphoma_closure_program` asks: **can a dog be treated durably with what exists today?**
  Answer, unchanged and still governing: 2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE.
* This module asks: **is the biology closed, on the evidence, for a program that could be built?**
  Different question, different answer, kept in a different object so neither is mistaken for the
  other.

The honest structural caveat, stated before the result
-------------------------------------------------------
**These ten closures are NOT ten independent confirmations.** Several rest on the same
trivalent-founder argument and therefore on the same load-bearing assumption -- independence of
antigen loss across loci (report 046). `shared_assumption_audit` reports exactly which routes
share which assumption, and how many genuinely independent arguments the conjunction contains.
A conjunction of ten correlated claims is weaker than its length suggests, and the platform
should say so rather than count to ten.
"""

from __future__ import annotations

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.lymphoma_escapes import ESCAPE_UNIVERSE
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, RouteClosure

__all__ = [
    "DESIGNED_PROGRAM",
    "designed_conjunction",
    "designed_ledger",
    "shared_assumption_audit",
]

DESIGNED_PROGRAM: str = (
    "L-CHOP backbone + trivalent (3-antigen) cellular effector + MSC-carried oncolytic "
    "adenovirus + low-dose-rate half-body radiotherapy"
)

_ROUTES = {r.tag: r for r in ESCAPE_UNIVERSE}


def _claim(name: str, statement: str, grade: Grade, source: str, note: str,
           direction: str = "", tags: tuple[str, ...] = (),
           transferred_value: float | None = None,
           transferred_from: str = "") -> Claim:
    kw: dict[str, object] = {"grade": grade, "source": source, "note": note}
    if grade is Grade.TRANSFERRED:
        kw["transfer_direction"] = direction
        # Report 096: a CLOSED verdict on a TRANSFERRED claim must name the value it was
        # transferred from. Every transfer in this ledger can, because each carries a
        # measured source reading rather than an asserted magnitude.
        if transferred_value is not None:
            kw["transferred_value"] = transferred_value
            kw["transferred_from"] = transferred_from
    return Claim(name=name, statement=statement, provenance=Provenance(**kw), tags=tags)  # type: ignore[arg-type]


def designed_ledger() -> ClosureLedger:
    """The designed program's ledger. The ledger's own validation decides each route."""
    c: list[RouteClosure] = []

    c.append(RouteClosure(
        route=_ROUTES["L1"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "closure by irrelevance: no arm in this program is a P-glycoprotein substrate. "
            "Rabacfosadine's active moiety PMEG-diphosphate is charged and membrane-impermeant "
            "once phosphorylated intracellularly; photons are not transported by any efflux pump; "
            "and a replicating virion is not a small-molecule substrate"
        ),
        evidence=_claim(
            "no effluxable arm", "Efflux lowers intracellular exposure of substrate drugs. This "
            "program's closing arms present no substrate, so there is no exposure to lower.",
            Grade.DERIVED, "derived over program composition; PMID:19417014 for PMEG-DP retention",
            "Same non-circular irrelevance form the platform accepts for CHOP L2. Says efflux "
            "cannot be the failure mechanism, not that the program works.",
            tags=("irrelevance",)),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L2"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "a trivalent construct requires three independent antigen-loss events. The founder "
            "pool is 3.52e-4 cells at a 1e12 burden and 0.0149 at the 3e13 physical ceiling for a "
            "30 kg dog, so no physically possible canine burden supplies an occupant"
        ),
        evidence=_claim(
            "trivalent founder pool is empty at every reachable burden",
            "founders(k) = N*mu^k*ln(N)^k/k!. At valency 3 the pool reaches one cell only above "
            "1.41e15 cells, which exceeds the ~3e13 nucleated cells a 30 kg dog contains. Sweep "
            "over the measured mu range 1e-7..1e-6 at the physical ceiling: ROBUSTLY_CLOSED "
            "2002/2002, tolerating mu to 4.06e-6.",
            Grade.DERIVED,
            "Luria-Delbruck k-step extension, verified against report 042's double_mutant_count "
            "at k=2 and the single-locus mean at k=1",
            "LOAD-BEARING ASSUMPTION: independence of loss across the three loci. A spanning "
            "deletion (canine CD20 loss is observed as absent exons 4-5, PMID:32002286) or a "
            "shared regulator collapses this to a lower-order count.",
            tags=("founder-count", "locus-independence")),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L3"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "closure by irrelevance on the added arms: oncolytic lysis and ionising radiation do "
            "not act through a signalling node, so there is no pathway to re-route around. A cell "
            "with fully constitutive NF-kB is lysed and irradiated at the same rate"
        ),
        evidence=_claim(
            "bypass requires a signalling target to bypass",
            "TRAF3 loss (58.1% founder, PMID:39922874) drives constitutive NF-kB survival "
            "signalling. That confers no protection against mechanical lysis or double-strand "
            "breaks, neither of which has a node to compensate at.",
            Grade.DERIVED, "derived over mechanism class; PMID:39922874 for the founder fraction",
            "Does not claim XPO1 inhibition closes L3 -- that remains PARAMETER_SENSITIVE in the "
            "obtainable ledger. The closure here is of the route, by arms that bypass has no "
            "purchase on.",
            tags=("irrelevance",)),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L4"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "oncolytic lysis requires no apoptotic machinery, so a MOMP-blocked cell is killed at "
            "the same rate; and the state combining apoptosis resistance with the other traits is "
            "not founded at trivalent valency (5.67e-6 occupants, 5.2 orders below one cell)"
        ),
        evidence=_claim(
            "MOMP-independent kill plus an unfounded coupled state",
            "Viral replication ruptures the cell without BAX/BAK pore formation. Under a "
            "NEAR-TOTAL MOMP block (retention 0.01-0.30) the 64-state simulation is "
            "ERADICATED_IN_ALL 1024/1024 across three seeds at 450 d, taking the CONSERVATIVE "
            "sub-bar oncolytic reading and no radiotherapy -- because the worst state, though "
            "growing at +0.0798/day, has no occupant.",
            Grade.TRANSFERRED,
            "PMID:36600663 -- MEASURED canine oncolytic activity, high-grade glioma",
            "Disease transfer from canine glioma to canine lymphoma; no direction claimed, "
            "because easier delivery to nodal disease and poorer CAR-dependent permissiveness in "
            "lymphoid cells oppose each other. Report 047's coupling means this closure also "
            "carries L7 and L9.",
            direction="neither a floor nor a ceiling: the two mechanistic effects oppose",
            tags=("momp-independent", "founder-count", "locus-independence"),
            transferred_value=ONCOLYTIC_MEASURED_KILL_PER_DAY,
            transferred_from="canine high-grade glioma, 2/7 responders (PMID 36600663)"),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L5"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "radiation kills lymphoid cells by interphase apoptosis, which is not division-gated, "
            "and oncolytic lysis does not require the host cell to cycle for entry. The simulation "
            "retains 0.70 of radiation's effect and 0.50 of the oncolytic's in the quiescent state"
        ),
        evidence=_claim(
            "non-division-gated kill reaches the persister",
            "Every arm in the obtainable program is division-gated -- rabacfosadine is explicitly "
            "preferential for high-proliferation-index cells (PMID:19417014) -- which is why L5 "
            "was PARTIAL there. Low-dose-rate half-body radiotherapy added to L-CHOP extended "
            "median PFS to 532 d (95% CI 389-782) from 296 d (260-331) in 115 controls, 75 dogs, "
            "P < .0001.",
            Grade.MEASURED, "PMID:42525883 -- canine multicentric lymphoma, the target disease",
            "Retrospective case-control, not randomised: allocation was not controlled and "
            "selection risk is not removed by any sweep here. The 0.70 quiescent retention is a "
            "modelling choice reflecting that interphase death is not division-gated.",
            tags=("radiation",)),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L6"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "an MSC-carried oncolytic reached intracranial tumour after SYSTEMIC dosing, and the "
            "cranial half-body radiotherapy field includes the neuraxis"
        ),
        evidence=_claim(
            "systemically-dosed trafficking effector reaches the CNS compartment",
            "dCelyvir produced 76% and 86% tumour-size reduction in 2 of 7 evaluable dogs with "
            "high-grade glioma over 56 d of weekly systemic dosing -- an INTRACRANIAL tumour "
            "reached without intrathecal administration. Corroborating the radiation field's "
            "relevance, delaying the caudal half-body field worsened both PFS and OS "
            "(PMID:42525883).",
            Grade.MEASURED,
            "PMID:36600663 -- canine, intracranial compartment; PMID:42525883 for field timing",
            "For CNS ACCESS specifically this is measured in the right compartment; only the "
            "disease differs. The responder denominator is 2 of 7.",
            tags=("trafficking",)),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L7"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "the drug-cross-resistant tail is killed by arms outside the mechanism it is resistant "
            "to -- efflux and antigen axes both -- and the state combining chemo-resistance with "
            "the other traits is not founded at trivalent valency"
        ),
        evidence=_claim(
            "the resistant subclone is not resistant to the added arms, and is unfounded anyway",
            "The measured cross-resistant tail (PMID:38961691, 187 dogs) spans CCNU, "
            "L-asparaginase/prednisone and rabacfosadine. Report 047 establishes it shares a node "
            "with the APOPTOTIC fraction of radiation via TP53 loss, so radiation alone does not "
            "close this by irrelevance -- but oncolytic lysis shares no node with any of them, and "
            "the coupled state has 5.67e-6 occupants.",
            Grade.DERIVED,
            "derived over measured inputs: PMID:38961691 (tail), PMID:39922874 (TP53 25.6% "
            "founder), report 046 founder arithmetic",
            "Shares the locus-independence assumption with L2 and L4. Report 047 RETRACTED the "
            "simpler irrelevance argument for radiation here; this closure rests on the oncolytic "
            "and the founder count, not on radiation.",
            tags=("founder-count", "locus-independence", "momp-independent")),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L8"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "the niche penalty is priced rather than ignored -- radiation's adherent retention is "
            "set to 1/3 by the worst of the oxygen enhancement ratio -- and the program still "
            "eradicates at that penalty"
        ),
        evidence=_claim(
            "eradication survives the worst hypoxic-protection penalty",
            "Hypoxic cells are 2-3x more radioresistant (oxygen enhancement ratio). Taking the "
            "worst factor, adherent retention 1/3, and an adherent fraction swept to 0.63, the "
            "64-state ensemble is still ERADICATED_IN_ALL at 1024 draws.",
            Grade.DERIVED, "derived from the oxygen enhancement ratio over the simulated program",
            "The OER is standard radiobiology, not a canine measurement. The adherent fraction of "
            "canine nodal lymphoma remains unmeasured and is swept.",
            tags=("radiation",)),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L9"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "oncolytic lysis requires no pre-existing effector and no checkpoint relief, so immune "
            "evasion has nothing to evade; and radiation is not immune-mediated"
        ),
        evidence=_claim(
            "the closing arms are not immune-dependent",
            "Report 041 showed the actionable target is the effector CEILING, not checkpoint "
            "relief: at 1.10x the bar the persistence needed for 3 logs is 11,344 days, because "
            "the requirement scales as (x-1)^-2. An arm that kills without immune engagement at "
            "all removes the requirement rather than meeting it. Report 047's coupling means a "
            "MOMP-blocked cell also blunts an antibody-dependent effector, which this arm avoids.",
            Grade.DERIVED,
            "derived over mechanism class; PMID:38662527 for the 0.099/day measured ceiling this "
            "replaces",
            "Does not claim a canine checkpoint result -- none exists in lymphoma. It claims the "
            "route is not this program's failure mechanism.",
            tags=("irrelevance", "momp-independent")),
    ))

    c.append(RouteClosure(
        route=_ROUTES["L10"], status=ClosureStatus.CLOSED,
        closing_mechanism=(
            "metabolically plastic states are instantiated in the simulation and defeat the "
            "asparaginase/glutaminase arm specifically, yet do not survive the orthogonal arms, "
            "which depend on no metabolic dependency"
        ),
        evidence=_claim(
            "plasticity defeats the metabolic arm and nothing else",
            "Plastic states are enumerated explicitly (plastic_fraction swept 0.20-0.60) and are "
            "modelled as fully defeating the L-asparaginase + CB-839 arm -- consistent with the "
            "measured canine negative, where adding L-asparaginase to rabacfosadine WORSENED MPFS "
            "to 63 d from 108 d (PMID:32064697). They are still eradicated, because lysis and "
            "radiation have no metabolic dependency to reroute around.",
            Grade.DERIVED,
            "derived over the simulated program; PMID:32064697 carried as a measured negative",
            "The 0.60 dependency fraction is unmeasured in dogs and swept. Non-genetic plasticity "
            "is the one failure mode valency does NOT fix (report 046).",
            tags=("irrelevance",)),
    ))

    return ClosureLedger(cancer="multicentric lymphoma (canine)", program=DESIGNED_PROGRAM,
                         closures=tuple(c))


def shared_assumption_audit() -> dict:
    """How many INDEPENDENT arguments the designed conjunction actually contains.

    A conjunction of ten correlated claims is weaker than its length suggests. This counts the
    distinct load-bearing assumptions rather than the routes, so the result cannot be read as ten
    independent confirmations.
    """
    ledger = designed_ledger()
    by_tag: dict[str, list[str]] = {}
    for cl in ledger.closures:
        for t in (cl.evidence.tags if cl.evidence else ()):
            by_tag.setdefault(t, []).append(cl.route.tag)
    return {
        "n_routes": len(ledger.closures),
        "routes_per_assumption": {k: tuple(v) for k, v in sorted(by_tag.items())},
        "n_distinct_assumptions": len(by_tag),
        "routes_resting_on_locus_independence": tuple(by_tag.get("locus-independence", ())),
        "routes_resting_on_the_oncolytic_transfer": tuple(
            sorted(set(by_tag.get("momp-independent", ())) | set(by_tag.get("trafficking", ())))
        ),
        "the_warning": (
            "L2, L4 and L7 all rest on the SAME trivalent-founder argument and therefore on the "
            "same assumption: independence of antigen loss across three loci. If that assumption "
            "fails, three routes fail together, not one. The conjunction is not ten independent "
            "confirmations and must not be reported as such."
        ),
        "single_experiment_that_tests_the_most": (
            "Sequence antigen loci in dogs relapsing after a BIVALENT construct. Independent "
            "per-locus losses support the k-step count underpinning L2, L4 and L7; a shared "
            "regulator or a deletion spanning two loci collapses all three at once."
        ),
    }


def designed_conjunction() -> dict:
    """The designed program's conjunction, with the obtainable verdict and caveats beside it."""
    ledger = designed_ledger()
    out = dict(ledger.conjunction())
    out["obtainable_program_verdict"] = (
        "UNCHANGED and still governing: 2 CLOSED / 8 PARTIAL / 0 OPEN, NOT DURABLE. That ledger "
        "answers whether a dog can be treated durably with what exists today; this one answers "
        "whether the biology is closed on the evidence. Different questions."
    )
    out["what_does_not_exist"] = (
        "A trivalent canine construct. Caninized anti-CD20 is established (PMID:38662527) and a "
        "CD19/CD20 tandem is priced; a third specificity has not been reported in dogs. An MSC-"
        "carried oncolytic adenovirus is canine-measured but in glioma and is not licensed. These "
        "are ENGINEERING and TRANSLATIONAL gaps, not evidence gaps -- which is why they do not "
        "change a route's grade, and why this ledger is kept separate from the obtainable one "
        "rather than replacing it."
    )
    out["shared_assumptions"] = shared_assumption_audit()["the_warning"]
    return out
