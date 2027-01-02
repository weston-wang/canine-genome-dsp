"""WHICH AGENT'S EVIDENCE IS SETTLED, BY WHICH COMMIT, AND THE FORWARD PATH KEPT SEPARATE FROM IT.

Wes, 2026-12-31: "i know some of the drugs numbers have real evidences, make sure to search all commit
history and files to check if thats the case, if so, make sure you dont end up coming back to the same
question again", and "i need to make sure you didnt drop the forward path somehow, thats another one
that i need to persist".

BOTH ASKS ARE ANSWERED BY THE SAME STRUCTURE: a register that says, per agent, what settled its
evidence and where, so the question is not re-asked; and a FORWARD track that is separate by
construction, so tightening the readout rule cannot silently empty it.

WHAT THE HISTORY ALREADY SETTLED, found by searching the whole log rather than re-deriving:

  a441e30  Reference check of every number in the computed path
  ee3b8ad  Correct the model to the verified source values; audit now fails what lacks backing
  89e14d0  Make the reference pass a test, and fix the correction that had not travelled
  2f3e37c  Compare what each record states against what the code consumes
  7092069  Price every agent that carries a kill, from papers already cited

So the agents carrying the reported counts are NOT unmodelled, and saying they were would have been
wrong. Each row below names the commit that settled it. What remains asserted is named as such, and the
one upgrade that would matter is recorded as impossible on the available evidence rather than pending.

THE TWO TRACKS, AND WHY THEY MUST NOT MERGE. A buildable agent that does not exist yet HAS NO
MEASUREMENT OF CELLS LOST BY CONSTRUCTION. So a strict readout rule, plus "no assumed rate enters the
catalogue", would delete every forward candidate silently -- which is not what either instruction meant.
Wes's standing rule stands: a forward path counts if it can really be built and its parts are
demonstrated, and an open corner is not an acceptable stopping point. A forward construct is therefore
carried with its kill DERIVED FROM ITS DEMONSTRATED PARTS, declared transferred or derived rather than
measured, with a prior and a sweep; it may not enter the in-hand catalogue and may not move the in-hand
count. A test fails if the forward list empties or a candidate is dropped without its reason recorded.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import buildable, sites
from . import which_kill_carries_the_day as wk


@dataclass(frozen=True)
class Settled:
    agent: str
    evidence: str
    kind: str          # CONCENTRATION_AGAINST_POTENCY | RESPONSE_DERIVED | TIME_DERIVED | ASSERTED
    qualifies_for_closure: bool
    settled_by: str    # the commit that settled it, so the question is not re-asked
    pointer: str


#: The agents that reach a reported count, with what settled each. Searched from the log, not recalled.
IN_HAND: tuple[Settled, ...] = (
    Settled("proteasome inhibitor (marizomib)",
            "target knockout measured in brain tissue after systemic dosing, with the kill calibrated "
            "to its own cytotoxic assay; apoptosis measured directly at 50-100 nM against an IC50 of "
            "241/244 nM, with caspase cleavage and a pan-caspase rescue",
            "CONCENTRATION_AGAINST_POTENCY", True, "b48d2dc", "PMID 39204194"),
    Settled("mebendazole",
            "dog plasma AUC against spinal-fluid AUC, corrected from total to unbound after the "
            "reference pass found the ratio was very nearly the free fraction; potency from a MEASURED "
            "canine glioma IC50; cells lost shown by caspase 3/7, cleaved PARP and a pan-caspase "
            "rescue at 250 nM in glioma cells (PMID 40568681, full text), the readout class that "
            "admitted the proteasome inhibitor",
            "CONCENTRATION_AGAINST_POTENCY", True, "ee3b8ad", "PMID 37701529"),
    Settled("low-dose lomustine",
            "objective response, 46% of 59 dogs, the only efficacy measurement on this line made in "
            "this disease in dogs; agrees with an independent relapse-derived band of 0.0206-0.0455/day",
            "RESPONSE_DERIVED", False, "a441e30", "PMID 17338159"),
)

#: HOW FAR EACH CREDITED SOURCE WAS READ. An agent sat as "not shown" for one commit because its
#: paper had been read as an abstract; the full text restored it. So read depth is recorded where
#: the code reads it, and no agent may qualify for closure on an abstract.
FULL_TEXT, ABSTRACT_ONLY, PRECURSOR_FULL_TEXT = "FULL TEXT", "ABSTRACT ONLY", "FULL TEXT OF ITS THESIS"
READ_DEPTH: dict[str, dict] = {
    "proteasome inhibitor (marizomib)": {
        "PMID 39204194": (FULL_TEXT, "potency and the death readout; b48d2dc"),
        "PMID 38619391": (FULL_TEXT,
            "recovery of proteasome activity. READ IN FULL ON 2026-12-31 AND IT IS A CLASS TRANSFER: "
            "the study is of bortezomib and carfilzomib, not of this agent, and publishes no "
            "half-time; 1.9 to 4.0 hours is this line's derivation from 'started immediately after "
            "1 hr pulse and approached a plateau after 8 hr'. What transfers is the mechanism: "
            "recovery after an IRREVERSIBLE inhibitor is new proteasome, blocked by cycloheximide, "
            "so it is a property of the cell. Direction of the error for this agent not determined."),
    },
    "mebendazole": {
        "PMID 37701529": (FULL_TEXT, "dog plasma and spinal-fluid exposure, confirmed against the "
                                     "text: AUC 2,119 and 87 ng.h/mL at 100 mg/kg; nine mixed-breed "
                                     "dogs, body weights not reported"),
        "PMID 28078780": (PRECURSOR_FULL_TEXT, "potency. The journal text is not open; the thesis "
                                               "from the same laboratory on the same line is. "
                                               "Viability only, no death assay."),
        "PMID 40568681": (FULL_TEXT, "the death readout: caspase 3/7, cleaved PARP, Z-VAD rescue"),
        "PMID 40667566": (FULL_TEXT, "annexin V/PI at IC25 and IC50; maximum effect 58-82%"),
    },
    "low-dose lomustine": {
        "PMID 17338159": (ABSTRACT_ONLY, "no open full text. Nothing rests on the unread part: a "
                                         "response share is refused for closure whatever it says."),
    },
}

#: What is still asserted, named rather than quietly carried. None of these reaches a reported count.
STILL_ASSERTED: dict[str, str] = {
    "fifteen catalogue potencies, 0.06-0.30/day": (
        "Labelled ASSUMED on the face of catalogue.py since before the reference pass. They live in "
        "the combination search and the ledger layers, which publish no closure, and a structural test "
        "fails if one enters sites.site_kill. Settled by ee3b8ad; NOT a pending question."),
    "duty 0.80/0.30 and the cycling fraction 0.20": (
        "Carried as uncited since the 2026-12-30 reference pass (a441e30) and declared as a signature "
        "default so no other check can miss them."),
}

#: THE FORWARD TRACK. Separate by construction: derived from demonstrated parts, never measured, swept
#: rather than valued, and barred from the in-hand catalogue and the in-hand count.
FORWARD: dict[str, dict] = {
    "a BCL-xL blocker given with the mitotic arrest (stop, then kill the stopped)": {
        "*** NOT INDEPENDENT OF THE METABOLIC PAIR, FOUND 2027-01-02 ***":
            "Arginine starvation reaches THE SAME STATE this entry's arrest reaches: the cycle pause "
            "drops CDK2, CDK2 drops MCL1 and its S64 phosphorylation, and the cell is left on BCL-xL "
            "alone -- the identical sentence this entry already uses for the arrest. So the forward "
            "list holds TWO ROUTES WITH TWO FIRST AGENTS AND ONE SECOND AGENT, and under this line's "
            "own rule (a second closer must fail for an UNRELATED reason) they are ONE ROUTE WITH TWO "
            "FRONT HALVES. One correction to the BCL-xL blocker takes both, and the correction is named: "
            "thrombocytopenia, which this entry already charges at 10 of 26, is BCL-xL's own mechanism "
            "in platelets and cannot be engineered away at that target. The platelet-sparing degrader "
            "serves both routes too, so the shared dependency moves from a molecule to a molecule class "
            "rather than being removed. PMID 39898973, DOI 10.1158/1078-0432.CCR-24-2548, read in full.",
        "why_it_can_be_built": "Both parts exist. The arrest itself strips the cell of MCL-1 and leaves it "
                               "on BCL-xL alone; blocking BCL-xL then took death from 14-95% to 89-100% of "
                               "cells in four lines (PMID 21546570). Navitoclax has been dosed in people and "
                               "its parent compound in dogs; a platelet-sparing degrader has a human phase 1 "
                               "(PMID 41225624).",
        "what_it_would_close": "Brain tissue across the whole 0.58-0.82 cells-lost share, if a third to two "
                               "thirds of its in-dish effect is achieved there. Lifts soft organs and joints "
                               "to 3.4-3.6% short and no further: it kills stopped cells, it does not stop "
                               "more. Not bone, eye or marrow.",
        "rate": "DERIVED and swept, never credited; solved as a crossover, ceiling a cells-lost share of 1.0.",
        "kept_by": "core/arrest_then_senolytic.py"},
    "arginine depletion": {
        "why_it_can_be_built": "A metabolic DEPENDENCY rather than a drug that must arrive: the cell "
                               "cannot make the building block, so the agent works in plasma and never "
                               "has to cross a barrier.",
        "what_it_would_close": "The two peripheral rows, by carrying part of the shortfall. Measured "
                               "effect: a second mechanism at a third of the shortfall moves perfused "
                               "soft tissue from 79% to 86% of the arrest prior and the uvea 73% to "
                               "82%, WITH NO CHANGE TO THE CENTRAL MARGIN -- the gain is in the share "
                               "of the prior, which a margin-maximising optimiser cannot see.",
        "rate": "*** THE SWEPT POTENCY OF 0.05-0.20/day IS CONTRADICTED FOR THE AGENT ALONE, 2027-01-02. "
                "MEASURED IN SARCOMA: CYTOSTASIS, NOT KILL. Fifteen sarcoma lines, ADI-PEG20 to 1 ug/ml "
                "over three days -- 'no evidence of cell death in any of the cell lines tested', static "
                "counts, reduced S-phase entry, and xenografts that still grew, with ASS1 re-expressed in "
                "5 of 5 resistant tumours at two months (PMID 27735949, DOI 10.1038/cddis.2016.232, read "
                "in full; corroborated PMID 39898973, PMID 27683125, PMID 23549872). The class IS lethal "
                "alone in leukaemia, melanoma, small-cell lung, prostate and mesothelioma, so the sweep "
                "was borrowing from the tumours where it works. THE MONOTHERAPY RATE IS ZERO BY "
                "MECHANISM, not small and unmeasured, and arrest is not kill. DERIVED and swept for the "
                "PAIRED route only; access 0.30-1.00 unchanged, since the dependency still never has to "
                "arrive. ***",
        "kept_by": "core/metabolic.py",
    },
    "arginine depletion paired with an autophagy block (starve, then forbid the survival route)": {
        "*** THE HOST MATTERS AND THE CORRECTION RUNS AGAINST THIS ENTRY ***":
            "The in vivo evidence for this pairing is in IMMUNE-DEFICIENT NUDE MICE with a nonsyngeneic "
            "xenograft. A syngeneic host resupplies the starved cell with arginine through "
            "macropinocytosis of stromal vesicles, and in a syngeneic model the single agent does "
            "NOTHING (PMID 39898973; PMID 37339179, DOI 10.1158/1078-0432.CCR-22-2642). A DOG IS A "
            "SYNGENEIC HOST. What partly answers it is that the autophagy block has TWO jobs here rather "
            "than one -- it forbids the survival route AND blocks the lysosomal step that recycles the "
            "macropinocytosed vesicles -- so the same member answers both resistance mechanisms. THAT IS "
            "NOT A SECOND INDEPENDENT CLOSER, IT IS ONE MEMBER DOING TWO JOBS, which is the opposite of "
            "what this line counts as independence. A SECOND PAIRING EXISTS WITH BETTER IN VIVO "
            "EVIDENCE (syngeneic, immune-competent, neither agent alone effective) AND ITS SECOND MEMBER "
            "IS THE BCL-xL BLOCKER THIS LIST ALREADY CARRIES -- see that entry.",
        "why_it_can_be_built": "Both members exist and BOTH ARE ALREADY IN THIS LINE'S CATALOGUE, each "
                               "scored alone and each correctly found inert -- arginine depletion with no "
                               "enterable rate, hydroxychloroquine reaching no claim at all. ADI-PEG20 is "
                               "in phase 3; chloroquine and hydroxychloroquine are licensed. And the "
                               "second member is A FUNCTION RATHER THAN A MOLECULE: pepstatin A with "
                               "E64D, and genetic knockdown of ATG5 or of ATG7, each reproduce the death "
                               "with no chloroquine present, so the pair does not stand on one drug's "
                               "brain access (PMID 27735949, DOI 10.1038/cddis.2016.232, read in full).",
        "what_it_would_close": "NOTHING YET, AND IT IS HERE BECAUSE ITS FAILURE MODE IS UNRELATED TO THE "
                               "SUPPRESSION FOLD BOTH OPEN ROWS REST ON. What is demonstrated: neither "
                               "agent alone kills, the pair kills (cell count P=0.001, death P<0.001 at "
                               "day 3), and in vivo the combination reduced tumour volume (P<0.001) where "
                               "chloroquine alone did nothing and ADI-PEG20 alone only delayed growth. "
                               "Death is NECROPTOTIC -- necrostatin and shRIP1/shRIP3 protect, RIP1 "
                               "co-precipitates RIP3 -- because starvation itself depletes cIAP1, caspase "
                               "3 and caspase 8, so the first member SELECTS the death pathway rather "
                               "than merely supplying stress.",
        "rate": "NO RATE IS ENTERED AND NONE IS AVAILABLE: the readouts are death fraction at day 3 by "
                "propidium iodide and tumour volume at 24 days, neither of which is logs per day in brain "
                "parenchyma, and the xenografts are SUBCUTANEOUS FLANK rather than intracranial. "
                "CHARGED HIGHER, NOT LOWER: necroptosis is lytic and inflammatory, and this row's own "
                "coupling is that killing inside parenchyma releases cytokines into parenchyma AS the "
                "mechanism, so a necroptotic killer is worse on that axis than an apoptotic one. "
                "AGAINST THE TRANSFER: 606 of 701 human sarcomas across 45 histologies carry no ASS1 "
                "signal and 13 of 15 lines are ASS1-low, while this line's own 12-line CANINE panel had "
                "only 4 of 12 fail in arginine-free medium -- stated as a discrepancy rather than "
                "smoothed. BARRED CO-MEDICATION: 5-aza-2'-deoxycytidine accelerates ASS1 re-expression "
                "and abrogates the effect.",
        "kept_by": "core/metabolic.py"},
    "CSF1R inhibition": {
        "why_it_can_be_built": "Licensed today, and CSF1R is the lineage receptor of the macrophage "
                               "and histiocyte lineage, which is the lineage this tumour IS.",
        "what_it_would_close": "Nothing, and it is kept because a MEASURED NEGATIVE IS WORTH MORE THAN "
                               "AN ASSUMED POSITIVE: derived from its own placebo-controlled response "
                               "threshold it supplies 0.0061/day against the marrow's 0.0582.",
        "rate": "DERIVED from a response threshold in another disease; refused on its own number.",
        "kept_by": "core/lineage_receptor.py",
    },
    "a translation or mTORC1 block beside the proteasome inhibitor": {
        "why_it_can_be_built": "Target resynthesis was COMPLETELY blocked by cycloheximide, so the "
                               "mechanism is demonstrated; the clinical parts exist.",
        "what_it_would_close": "A non-responder's rows, by stretching the recovery half-life 2.6-fold "
                               "-- 99% of the stated prior at fourfold resistance, 18% at tenfold.",
        "rate": "DERIVED from the measured resynthesis block, swept.",
        "kept_by": "core/target_resynthesis.py",
    },
}

FORWARD.update({
    "a leptomeningeal-adherent cell product for the fluid spaces": {
        "why_it_can_be_built": "The requirement was DERIVED rather than waited for. Dog cerebrospinal "
                               "fluid is formed at 0.065 mL/min in 12-17 kg dogs, measured by inulin "
                               "clearance (PubMed PMID 1119314, DOI "
                               "10.1111/j.1600-0404.1975.tb01354.x), so the compartment is replaced "
                               "roughly 1 to 16 times a day and a cell that neither divides nor "
                               "adheres washes out with a half-life of 1 to 18 hours. That is shorter "
                               "than the fastest doubling time a lymphocyte achieves even at the "
                               "unfavourable corner. SO PERSISTENCE IN THIS COMPARTMENT IS AN "
                               "ADHESION REQUIREMENT, not a missing report, and adhesion to a "
                               "meningeal surface is a property a construct is designed for.",
        "what_it_would_close": "The one row this line cannot close twice: the fluid spaces inside the "
                               "skull in a dog with deposits visible on imaging, whose only closer "
                               "with a measurement is the radiation field. A product that stays there "
                               "fails on adhesion and expansion rather than on radiosensitivity.",
        "rate": "DERIVED and swept over the same 0 to 0.30/day cell-kill grid as every other cell "
                "product on this list, and credited nowhere in hand. What has NO figure in any "
                "language searched is the ADHESION property that decides whether the product is "
                "present in the compartment at all, and that half is named as missing rather than "
                "swept, because sweeping a property that may be absent would price a construct that "
                "does not stay.",
        "kept_by": "core/the_cns_stress_test.py",
    },
    "engineered cell therapy against CD204": {
        "why_it_can_be_built": "CD204 is positive in 50 of 50 canine tumours of this type and "
                               "negative in 80 of 81 others (PMID 22901707); the platform exists in "
                               "dogs, and the gap its own authors name is stable expression in place "
                               "of transient RNA, which is engineering rather than mechanism.",
        "what_it_would_close": "Computed below per row, because ITS EARLIER REJECTION WAS SCOPED TO "
                               "THE BRAIN EDGE: it was scored when this model held two compartments, "
                               "both inside the skull, against a route (antigen loss) that binds "
                               "there. It was never re-scored after seven sites were added. Lysis by "
                               "a cell is cells lost BY MECHANISM, and it is not marrow-toxic by "
                               "chemistry, so it is the right shape for the marrow as well.",
        "rate": "DERIVED and swept over the grid already declared in core/buildable.py, 0 to "
                "0.30/day; no canine construct has produced a kill rate.",
        "kept_by": "core/buildable.py",
    },
    "bispecific engager, antibody-drug conjugate and radionuclide against CD204": {
        "why_it_can_be_built": "Same target evidence; the protein, linker, payload and radiolabelling "
                               "chemistries are mature, the caninised antibody is not.",
        "what_it_would_close": "All three were rejected on antibody access of 0.001 at the brain edge; "
                               "outside the skull this line's own antibody access is 0.05 to 0.20, "
                               "so that reason does not transfer. THE ENGAGER IS RE-SCORED in "
                               "the_engager_outside_the_skull(). The conjugate and the radionuclide "
                               "add a marrow-limiting payload to the same antibody and are not swept. "
                               "CD204 is on normal macrophages; that harm is PRICED in "
                               "metabolic.NORMAL_SCAVENGER_HARM_DEATHS as a class assumption at "
                               "maximum effect and the gate passes at both ends. *** NARROWED 2027-01-02: THE GATE PASSES ON THE RECOVERABLE POPULATIONS ONLY. Both class anchors behind that rate are liposome depletions, and the rat one states that clodronate liposomes DID NOT DEPLETE MICROGLIA (PMID 11438173) -- what it depletes is perivascular and meningeal macrophages, repopulating from day 14, with the peripheral effect restored within a week. Microglia are established before birth and maintained by local self-renewal, so they are the population this charge cannot cover, AND THEY ARE PRICED AT NOTHING BECAUSE NOTHING MEASURES THEM. The harm is still PRICED rather than a veto, and the priced part is still affordable; what is withdrawn is that the gate covers the whole on-target cost. ***",
        "rate": "DERIVED and swept for the engager over the cell-kill grid at antibody access.",
        "kept_by": "core/buildable.py",
    },
    "MTA-cooperative PRMT5 inhibitor (brain-penetrant) for the co-deleted subset": {
        "why_it_can_be_built": "In clinical development; viability GI50 20 nM over 7 days for the "
                               "brain-penetrant compound (reference pass, commit ee3b8ad).",
        "what_it_would_close": "Only dogs with BOTH copies gone, 2 of 46 = 4.3% (PMID 21615919), "
                               "carried as a prior and never as a test gate.",
        "rate": "DERIVED from a viability figure, which is arrest-satisfiable, so it cannot enter a "
                "closure sum as it stands; swept.",
        "kept_by": "availability_tiers.py",
    },
    "paxalisib": {
        "why_it_can_be_built": "In clinical development and brain-penetrant by design.",
        "what_it_would_close": "A parallel-pathway escape in the brain compartments; nothing outside.",
        "rate": "DERIVED; its unbound brain ratio of 0.31 was NOT verified in the reference pass, so "
                "it stays swept.",
        "kept_by": "availability_tiers.py",
    },
})

FORWARD["allogeneic marrow graft from a matched sibling"] = {
    "why_it_can_be_built": "It exists: done in client-owned dogs at four facilities, and in a 10 kg "
                           "dog (PMIDs 35789057, 25875671). Restored after Wes said he had not "
                           "barred it.",
    "what_it_would_close": "The marrow, the one site whose kill ceiling was below its requirement. "
                           "Scored in core/the_marrow_graft_restored.py: obtainable, affordable only "
                           "in remission, and 2.5 to 5.5 logs short of zero before the donor cells' "
                           "own effect, which is unmeasured in this disease.",
    "rate": "NOT A RATE. The conditioning's kill is DERIVED from a class radiosensitivity range and "
            "swept; the graft's immune effect is left as the named unknown.",
    "kept_by": "core/the_marrow_graft_restored.py",
}

#: A forward candidate may only leave the list with its reason recorded here.
DROPPED_WITH_REASONS: dict[str, str] = {
    "ponatinib": "Its canine-HS IC50 of 90.4 nM has no locatable PubMed source, so the number is "
                 "unused. Dropped for want of a source, not for want of a mechanism; recorded in the "
                 "reference check so it is not re-proposed as new.",
    "engineered cell therapy against CD18": "Rejected on the TARGET, not the platform: CD18 is on "
                                            "every leukocyte and its inherited absence is a fatal "
                                            "immunodeficiency, so a persistent construct against it "
                                            "would reproduce that disease (core/buildable.py).",
    "RGN3067-class oral tubulin destabiliser": "Retired on its class marrow rate of 36.3%, and no "
                                               "dose exists anywhere for it. Its 616 nM figure came "
                                               "from a 144-hour assay and its 20 uM was total plasma, "
                                               "97-98% bound (reference pass, commit ee3b8ad).",
    "enucleation and castration": "Removing the eye is barred by Wes, and for the eye the "
                                  "operation was measured and bought nothing.",
}


CELL_KILL_GRID_PER_DAY = (min(buildable.CAR_POTENCY_GRID), max(buildable.CAR_POTENCY_GRID))


def what_the_cell_therapy_would_have_to_supply(modality: str = "cell") -> dict:
    """The forward construct against each open row, solved for the crossover rather than sampled.

    Shortfall = the clearing threshold minus the row's margin from cells-lost endpoints alone.
    Required potency = shortfall / the site's access for a trafficking cell. The share is the part of
    the DECLARED GRID at or above it: a statement about the grid, never odds for a dog, and nothing
    here moves the in-hand count.
    """
    r = wk.both_readings()
    lo, hi = CELL_KILL_GRID_PER_DAY
    rows = {}
    for key, row in r["detail"].items():
        site = next(k for k in sites.SITES_BY_KEY if repr(k) in key)
        access = getattr(sites.SITES_BY_KEY[site], modality)
        short = max(0.0, r["clearing_threshold_per_day"]
                    - row["margin_from_CELLS_LOST_endpoints_only"])
        need = short / access
        rows[key] = {"shortfall_per_day": round(short, 4), "cell_access": access,
                     "potency_needed_per_day": round(need, 4),
                     "share_of_the_grid_at_or_above": round(max(0.0, (hi - need) / (hi - lo)), 3)}
    closes_nowhere_on_the_grid = [k for k, x in rows.items()
                                  if x["share_of_the_grid_at_or_above"] == 0.0]
    worst = max(rows.values(), key=lambda x: x["potency_needed_per_day"])
    return {
        "rows": rows,
        "rows_examined": len(rows),
        "modality": modality,
        "rows_out_of_reach_of_the_whole_grid": len(closes_nowhere_on_the_grid),
        "hardest_row_needs_per_day": worst["potency_needed_per_day"],
        "smallest_share_of_the_grid": min(x["share_of_the_grid_at_or_above"] for x in rows.values()),
        "moves_the_in_hand_count": False,
        "what_it_does_not_close": (
            "A clone that has stopped displaying the target. An antigen-directed construct cannot "
            "clear it by construction, and the antigen-independent margin beneath it is the same "
            "cells-lost margin that is short today. So the forward construct closes the "
            "antigen-positive population and leaves antigen loss as the named residual route."),
        "what_is_not_yet_charged": (
            "On-target loss of normal macrophages, which display the same receptor, and the "
            "manufacturing weeks. Neither has a rate on this line, so neither is priced and the "
            "construct is not reported as survivable."),
    }


def the_engager_outside_the_skull() -> dict:
    """The bispecific engager re-scored where its rejection reason does not apply.

    It was rejected on antibody access of 0.001 at the brain edge. Outside the skull this line's own
    antibody access is 0.05 to 0.20. It recruits the same killer cell as the cell therapy, so it is
    swept over the same declared grid; only the access differs. The conjugate and the radionuclide
    are NOT swept beside it: both add a marrow-limiting payload to the same antibody, so on this
    line's budget they are the engager plus a charge, and neither has a payload anchor read here.
    """
    return what_the_cell_therapy_would_have_to_supply("antibody")


def register() -> dict:
    return {
        "in_hand": {s.agent: {"kind": s.kind, "qualifies_for_closure": s.qualifies_for_closure,
                              "settled_by": s.settled_by, "pointer": s.pointer} for s in IN_HAND},
        "agents_qualifying_for_closure": sum(s.qualifies_for_closure for s in IN_HAND),
        "still_asserted": STILL_ASSERTED,
        "forward_candidates": len(FORWARD),
        "dropped_with_reasons": len(DROPPED_WITH_REASONS),
        "the_two_tracks_do_not_merge": (
            "A forward construct is derived from demonstrated parts, declared not measured, swept not "
            "valued, and barred from the in-hand catalogue and the in-hand count. Without that "
            "separation the strict readout rule would delete every forward candidate silently, since "
            "an agent that does not exist yet cannot have measured a cell being lost."),
        "why_this_is_not_a_pending_question": (
            "Every in-hand rate names the commit that settled it. The fifteen asserted potencies were "
            "settled as asserted, not left unexamined, and a structural test fails if one enters the "
            "path the counts run through."),
    }
