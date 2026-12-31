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
