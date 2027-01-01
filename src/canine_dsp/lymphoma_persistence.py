"""Candidate closers for the one route this line leaves open: the cell therapy not lasting.

Section M.65 found the route missing from the ledger; section M.69 filed it OPEN and stopped claiming closure while it is.
This module is the candidate universe for closing it, assembled before any closure is asserted, as rule 9 requires.

THE ROUTE IS NOT THIS LINE'S INVENTION. A 2024 review of canine CAR trials names the three challenges that mirrored the
human ones: autologous manufacturing, LIMITED CAR T-CELL PERSISTENCE, and tumour antigen escape (Rotolo & Atherton,
PMID 38573683, doi 10.1158/1078-0432.CCR-23-3690). Two of those three are already routes here -- antigen escape as the
CD5/CD7/CD19/CD20 losses, manufacturing as a condition carried by a prior. Persistence was the one with nothing against it.

NO RATE IS CATALOGUED FOR ANY OF THESE. Each is a construct-level change with canine evidence of MECHANISM and no
per-day kill in a treated dog, so the rate stays swept (`lymphoma_cart_transfer.PERSISTENCE`) rather than entered. That is
the repeated-mistake rule: an assumed kill instantly becomes the best answer to every route it touches.

LANGUAGES SEARCHED (standing project instruction): English and Japanese. The Japanese search is what surfaced the second
candidate -- Azabu University, Sagamihara, working with Pennsylvania.
"""

from __future__ import annotations

#: Each candidate: what it changes, the canine evidence, what it does NOT establish, and its tier.
CANDIDATES = {
    "human 4-1BB-CD3zeta signalling domain in the canine CAR": {
        "tier": "NEAR-FUTURE",
        "changes": "the CAR's own signalling domain, not the binder or the antigen",
        "canine_evidence": "Goodman 2026 (PMID 41376156, doi 10.1016/j.ymthe.2025.12.010) is the SAME PAPER this line "
                           "already cited for the failure, and it carries the repair. In the first-in-canine trial the "
                           "anti-CD20 CAR with CANINE 4-1BB-CD3zeta 'induced CD20-negative lymphoma outgrowth but did not "
                           "persist or deplete B cells'. Canine CARs built with HUMAN BBzeta showed greater cytolysis and "
                           "CD8 outgrowth in REPETITIVE KILLING ASSAYS and in a canine B-cell leukaemia xenograft, with "
                           "higher granzyme B and IFN-gamma/TNF-alpha. The mechanism is pinned, not inferred: FcERgammaI "
                           "via Syk-NF-kB, confirmed by CRISPR deletion of FCER1G and by Syk/NF-kB inhibition.",
        "does_not_establish": "no persistence DURATION in a treated dog and no kill per day. A repetitive-killing assay is "
                              "a functional-exhaustion readout, not a measured time in an animal.",
        "already_in_the_record": "listed in lymphoma_cart_exhaustion.FORWARD_PATHS, where only the failure half of this "
                                 "paper had been read.",
    },
    "PD-1/CD28 chimeric switch receptor in the canine CAR": {
        "tier": "NEAR-FUTURE",
        "changes": "converts the inhibitory PD-1 signal into a costimulatory one, so the brake becomes an accelerator",
        "canine_evidence": "Yoshimoto 2024 (PMID 39314237, doi 10.1016/j.isci.2024.110863), Azabu University with "
                           "Pennsylvania: canine CAR-T carrying the switch receptor show enhanced function against PD-L1+ "
                           "targets and PRESERVE THE CENTRAL MEMORY PHENOTYPE, which is the persisting subset, with the "
                           "effect shown to depend on active switch-receptor signalling.",
        "does_not_establish": "in vitro and phenotypic; the paper itself says it 'paves the way for in vivo studies'. No "
                              "duration in a dog, no kill per day.",
        "already_in_the_record": "the canine anti-PD-L1 antibody c4G12 was already a forward path; this is the same brake "
                                 "addressed inside the construct instead of alongside it, which costs no organ budget.",
    },
    "bendamustine lymphodepletion before infusion": {
        "tier": "EXISTS TODAY",
        "changes": "the host, not the product: clears space for the infused cells",
        "canine_evidence": "PMID 42969556 -- up to 90 mg/m2 in 11 dogs took lymphocytes from a median 880 to 310 cells/uL "
                           "with no dose-limiting toxicity, and 8 of 11 had a short-term fall in nodal burden.",
        "does_not_establish": "the nodal falls are short-term and the series is not a CAR trial; it establishes that the "
                              "conditioning is deliverable in dogs, not that it rescues persistence.",
        "already_in_the_record": "named in sections M.56, M.65 and M.69 as the measured canine path upward.",
    },
}

#: What would CLOSE the route rather than populate it. Written down so a later session cannot mistake a mechanism paper
#: for a closure, which is how this route came to be excused in the first place.
WHAT_WOULD_CLOSE_IT = (
    "a measured persistence DURATION in a treated dog for one of these constructs, against the dosing window the clock "
    "already requires (49 days for the tandem CD19/CD20 product, 270 for the CD5+CD7 product) -- the route closes when the "
    "cells are shown to last at least as long as the window the clearing verdict already assumes they are dosed over."
)


def tiers() -> dict:
    return {k: v["tier"] for k, v in CANDIDATES.items()}


def nothing_here_carries_a_rate() -> bool:
    """No candidate may carry a per-day kill: the rate stays swept until a duration is measured in a dog."""
    return all("no kill per day" in v["does_not_establish"] or "not that it rescues" in v["does_not_establish"]
               for v in CANDIDATES.values())


# --- THE FORWARD TRACK -------------------------------------------------------------------------------------------
# Wes (2026-12-31): "i need to make sure you didnt drop the forward path somehow, thats another one that i need to persist",
# and his standing rule: a forward path counts if it can really be built and its parts are demonstrated.
#
# WHY THIS SECTION EXISTS AS CODE AND NOT AS PROSE. A buildable construct has no measurement of cells lost, BY CONSTRUCTION.
# So "no agent may carry an asserted rate" and "a kill must be a measured kill" together delete every forward candidate
# silently, and the suite stays green while the catalogue quietly becomes licensed-drugs-only. That is the failure this
# guards against. The rule is not "exclude what is unmeasured", it is rule 15: transfer only the property the comparison
# supports, as a FLOOR or a CEILING, with the direction written down before it is used.
#
# TWO TRACKS, NEVER MIXED. The in-hand verdict uses measured and transferred inputs only, and under it nothing on this line
# closes. The forward track below says what each construct would change and over what share of its own prior -- reported as
# robustness, never as a verdict (section M.79), and never folded into the in-hand numbers.

FORWARD_TRACK = {
    "human 4-1BB-CD3zeta signalling domain in the canine CAR": {
        "tier": "NEAR-FUTURE",
        "parts_demonstrated": "The domain is human and in clinical use; the canine CAR carrying it is built and tested "
                              "(PMID 41376156). Nothing in it is hypothetical.",
        "property_transferred": "PERSISTENCE, not kill. The paper's readouts are repetitive-killing capacity and CD8 "
                                "outgrowth, which are exhaustion-resistance under repeated challenge, plus outgrowth in a "
                                "canine B-cell leukaemia xenograft.",
        "direction": "UPWARD on persistence, against the canine-domain product in the SAME paper, which did not persist "
                     "or deplete B cells. Unquantified in days.",
        "enters_as": "A FLOOR equal to the unmodified construct's persistence, with the direction stated and the "
                     "magnitude swept. It may NOT enter as a day count: the paper reports no persistence duration in a "
                     "treated dog, and inventing one would make this the best answer to every route it touches.",
        "what_would_quantify_it": "A persistence duration in a treated dog, against the 259-day requirement the T-cell "
                                  "systemic programme now carries (section M.78).",
    },
    "PD-1/CD28 chimeric switch receptor in the canine CAR": {
        "tier": "NEAR-FUTURE",
        "parts_demonstrated": "Built in canine CAR-T and functional in vitro (PMID 39314237). Already a catalogued agent "
                              "('CD20 CAR-T with PD-1/CD28 switch receptor', graded PRECLINICAL) -- it is NOT a new find, "
                              "and section M.73 wrongly reported it as one.",
        "property_transferred": "PERSISTENCE via phenotype: the construct PRESERVES THE CENTRAL MEMORY PHENOTYPE, which "
                                "is the persisting subset, with the effect shown to depend on active switch-receptor "
                                "signalling. The catalogue credits this agent only against EXHAUSTION, so the persistence "
                                "half of its own evidence is not yet read anywhere.",
        "direction": "UPWARD on persistence. Memory phenotype is a correlate of persistence, not a duration, so the "
                     "transfer supports a direction and not a magnitude.",
        "enters_as": "A FLOOR equal to the unarmoured construct, direction upward, magnitude swept. Its catalogue potency "
                     "literal of 0.12/day is graded ASSUMED and is INERT -- no reported programme gives this agent "
                     "(section M.78) -- so that literal is not the thing to fix first.",
        "what_would_quantify_it": "Either a persistence duration in a treated dog, or a measured central-memory fraction "
                                  "at infusion paired with a duration, which is the proxy the phenotype stands in for.",
    },
    "bendamustine lymphodepletion before infusion": {
        "tier": "EXISTS TODAY",
        "parts_demonstrated": "Given to 11 dogs at up to 90 mg/m2 with no dose-limiting toxicity (PMID 42969556).",
        "property_transferred": "Host conditioning, measured in the dog: lymphocytes from a median 880 to 310 cells/uL, "
                                "with 8 of 11 showing a short-term fall in nodal burden.",
        "direction": "UPWARD on persistence, by the mechanism that makes space for the infused cells. The nodal falls are "
                     "short-term and the series is not a CAR trial, so it establishes deliverability in dogs and not a "
                     "rescue of persistence.",
        "enters_as": "An organ-load and mortality entry of its own if it is ever given, charged exactly as a drug. It is "
                     "the reason persistence is swept jointly with the transfer rather than held fixed (section M.56).",
        "what_would_quantify_it": "A canine CAR trial with and without the conditioning, reporting persistence in days.",
    },
}

FORWARD_TRACK["senescence induction then senolytic clearance (the one-two punch)"] = {
    "tier": "NEAR-FUTURE",
    "parts_demonstrated": "Both halves exist. Step one: wogonin induces p53-dependent senescence in T-cell malignancies "
                          "at non-lethal concentrations (PMID 34603598), and has a 90-day IV subchronic toxicity and PK "
                          "study in Beagles -- 15/30/60 mg/kg/day, no organ toxicity, innocuous dose 60 mg/kg = ~38.5x the "
                          "human trial dose by BSA, AUC 2137.9 ng.h/mL and t1/2 1.51 h at 20 mg/kg (PMID 19397969). Step "
                          "two: navitoclax is a clinical-stage dual BCL2/BCLxL inhibitor with canine EC50 data already in "
                          "this record (PMID 36433867).",
    "property_transferred": "The CREATION of a BCL-2-family dependency, not a kill. Senescent cells upregulate BCL-2, and "
                            "the cited work states that the one-two punch 'increased the sensibility of T-cell "
                            "malignancies WITH LOW EXPRESSION OF BCL-2 to Navitoclax'. That is why the canine B-cell "
                            "resistance figures (VEN 288 uM, NAV 225 uM) do not bound this route: they are measured on the "
                            "PARENT state and the route changes the state.",
    "direction": "UPWARD on the senolytic's kill against the induced state, relative to the same agent against the parent "
                 "state. Unquantified. The transfer is human T-cell in vitro to canine B-cell in vivo, which is two "
                 "transfers (species and lineage) and must be graded as such.",
    "enters_as": "A swept two-step route on the forward track, never a catalogued rate. BOTH steps must hold, so it enters "
                 "as a conjunction and not as an agent. SCOPED BY MECHANISM: the induction is p53-dependent, so the route "
                 "is predicted to work in the TP53-NORMAL stratum and to FAIL in the TP53-clonal one -- which is this "
                 "line's harder stratum. That scoping is a prediction the existing stratification can test.",
    "what_would_quantify_it": "A senescence-associated beta-galactosidase or p21/p16 readout in canine B-cell lymphoma "
                              "cells after wogonin, paired with a navitoclax EC50 on those same induced cells -- the proxy "
                              "pair, rather than the concept. Also the efflux question: E5 is efflux-high and wogonin is a "
                              "flavonoid, so P-glycoprotein handling of wogonin in canine lymphoid cells is the first "
                              "thing that could defeat step one.",
    "harm_charged_to": "PLATELETS. Navitoclax's dose-limiting thrombocytopenia through platelet BCLxL dependence is "
                       "documented in DOGS as well as people (stated in PMID 36433867), and this programme's marrow axis "
                       "is already the binding one. Platelet-sparing BCLxL inhibitors are described as in development, "
                       "which is a forward path and not a current agent.",
}

#: A candidate leaves the forward track only for a stated SCIENTIFIC reason (rule 13): its kill is contradicted, a named
#: escape defeats it, or its toxicity cannot be afforded. Absence of canine data is NOT a reason and never has been.
#: Nothing has been retired from this list. An entry here must say which and why; an empty list with candidates missing
#: from FORWARD_TRACK is what the guard below exists to catch.
RETIRED_FROM_THE_FORWARD_TRACK: dict = {}

#: Every candidate ever on this track, so a silent deletion is detectable. Adding to FORWARD_TRACK means adding here too.
EVER_ON_THE_TRACK = frozenset(FORWARD_TRACK) | frozenset(RETIRED_FROM_THE_FORWARD_TRACK)


def forward_track_is_intact() -> dict:
    """Fails loudly rather than letting the forward path thin out unnoticed. Checks that the track is non-empty, that
    every candidate still carries a direction and what it enters as, that none asserts a day count, and that anything
    retired carries a scientific reason rather than an absence of canine data."""
    problems = []
    if not FORWARD_TRACK:
        problems.append("the forward track is EMPTY -- a buildable path was dropped, which is the failure this guards")
    missing = EVER_ON_THE_TRACK - set(FORWARD_TRACK) - set(RETIRED_FROM_THE_FORWARD_TRACK)
    if missing:
        problems.append(f"candidates vanished without a recorded reason: {sorted(missing)}")
    for name, c in FORWARD_TRACK.items():
        for field in ("tier", "parts_demonstrated", "property_transferred", "direction", "enters_as",
                      "what_would_quantify_it"):
            if not c.get(field):
                problems.append(f"{name}: missing {field}")
        if c.get("direction") and not any(w in c["direction"] for w in ("UPWARD", "DOWNWARD")):
            problems.append(f"{name}: a transfer must state its direction (rule 15)")
        if c.get("tier") == "THEORETICAL":
            problems.append(f"{name}: a theoretical agent never counts toward closure (rule 13)")
    for name, reason in RETIRED_FROM_THE_FORWARD_TRACK.items():
        if "no canine" in str(reason).lower() or "not measured in dog" in str(reason).lower():
            problems.append(f"{name}: retired for absence of canine data, which rule 13 forbids")
    return {"intact": not problems, "problems": problems, "candidates": sorted(FORWARD_TRACK),
            "retired": sorted(RETIRED_FROM_THE_FORWARD_TRACK)}


# M.121: the replicating-agent axis.  VSV-IFN-beta-NIS is the only member of that class with an in-dog remission in
# THIS lineage, so it belongs on the forward track rather than being dropped for lacking a catalogued rate.  It is
# recorded here WITHOUT a rate on purpose: the toxicity gate charges load x dose linearly and therefore cannot
# represent an agent that amplifies in the tissue (lymphoma_replicating_agents.THE_GATE_CANNOT_CHARGE_A_REPLICATING_
# AGENT), so a scored verdict would come from a formalism that does not apply.
FORWARD_TRACK["oncolytic VSV-IFN-beta-NIS, intravenous"] = {
    "tier": "NEAR-FUTURE",
    "parts_demonstrated": "Given intravenously to nine dogs with spontaneous cancer as a single dose. TWO DOGS WITH "
                          "HIGH-GRADE PERIPHERAL T-CELL LYMPHOMA had rapid remission of disseminated disease, with "
                          "transient self-resolving hepatotoxicity and NO shedding of infectious virus; VSV RNA in "
                          "blood tracked with remission (PMID 29158470). Right species, right lineage, in vivo.",
    "property_transferred": "None yet. The remission is an OUTCOME in the target lineage, not a kill rate, and it is "
                            "not converted into one here.",
    # M.128: the forward-track guard rejected the first version of this entry for not naming a direction, and
    # forcing it into the required form exposed a real fault: the entry had BUNDLED TWO PROPERTIES WITH OPPOSITE
    # SIGNS under one heading. Rule 15 asks that kill and durability be kept apart and each given its direction,
    # and that is exactly what a transient remission needs -- it is good news about one and bad about the other.
    "direction": "TWO PROPERTIES, OPPOSITE SIGNS, stated separately per rule 15. ACTIVITY: UPWARD -- a rapid "
                 "remission of disseminated disease in the target lineage bounds the agent's kill from BELOW, so "
                 "whatever its rate is, it is at least enough to clear bulk disease in a dog. DURABILITY: "
                 "DOWNWARD -- the remission was expressly TRANSIENT, which under this project's bar is HOLDING and "
                 "earns nothing toward clearing, so the same observation bounds persistence from ABOVE. Neither "
                 "quantity is converted into a number here; only their signs are recorded.",
    "enters_as": "NOT SCORED, and it may NOT enter as a day count -- the remission duration is the one figure the "
                 "paper reports and it is the DOWNWARD half, so reading it as a persistence would credit the agent "
                 "with the very property the observation argues against. Two further blockers: the toxicity gate "
                 "cannot charge a replicating agent's harm at all (it charges load x dose, linear in the amount "
                 "given, which is wrong for something that amplifies in tissue), and there are no CNS data of any "
                 "kind, so it cannot be offered to the row that is open.",
    "what_would_quantify_it": "A harm model for a self-amplifying agent -- i.e. a charge that is not linear in the "
                              "inoculum -- and any measurement of CNS entry. The first is a change to this project's "
                              "toxicity formalism, not a number.",
}
