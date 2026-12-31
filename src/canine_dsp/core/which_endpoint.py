"""A CYTOSTATIC POTENCY ASSAY LANDS BACK AT THE CEILING, and this is the sharpest challenge the line
has had, because it reaches the two kills everything else rests on.

From the mammary line, which tried the re-derivation route on an agent that had BOTH halves -- a
canine pharmacokinetic figure and a laboratory potency -- and failed mechanically: the potency assay
measured the concentration that halves PROLIFERATION, a cytostatic endpoint whose maximum effect is
total arrest, so the normalised kill is exactly 1.0 and the agent sits back under the same cap. WHAT
ESCAPES THE CEILING IS A CYTOTOXIC ENDPOINT -- clonogenic survival or an LC50 -- not any
concentration-against-potency pairing.

THE ARITHMETIC THAT DECIDES IT, and it is unkind to this line's figures. In a viability assay read at
time t against a control that has grown, COMPLETE ARREST ALREADY PRODUCES A SIGNAL OF 2^(-t/T) OF
CONTROL, where T is the doubling time. At 24 h in a line doubling in about 24 h that is 50% of
control: an IC50 at 24 h is EXACTLY what total arrest produces and distinguishes nothing. At 48 h it
is 25% of control, so an IC50 is reached BEFORE full arrest. Either way a 50%-of-control endpoint is
satisfiable by pure cytostasis, and only a signal below the TIME-ZERO value proves cells were lost.

WHAT EACH OF THIS LINE'S POTENCY FIGURES ACTUALLY IS:

  proteasome inhibitor  IC50 241/244 nM, viability read at 24 AND 48 h (PMID 39204194). A viability
                        readout, not clonogenic survival and not an LC50. By the arithmetic above
                        THIS FIGURE ALONE CANNOT BE SHOWN TO BE CYTOTOXIC. What argues it is, is
                        CLASS MECHANISM rather than this endpoint: proteasome inhibition is
                        pro-apoptotic, and the screen that put this class forward found the
                        histiocytic line sensitive at 10-16 nM (PMID 38880614). That is an inference,
                        and it is now labelled as one.
  mebendazole           IC50 in canine glioma cells (PMID 28078780). Endpoint not named in this
                        line's record, which is itself the defect the mammary line is pointing at.
  standard drug         Not a potency figure at all: an objective RESPONSE share, i.e. measured
                        shrinkage of disease in dogs. It is the ONLY one of the three whose endpoint
                        is unambiguous about cells being lost.

NOTHING IS RE-CREDITED OR DISCREDITED HERE. What this module does is compute the verdict BOTH WAYS,
so the line's result is read against the worst reading of its own endpoints rather than only the
favourable one.
"""

from __future__ import annotations

# NO CONSTANT IS DECLARED HERE. A clearing threshold was written in this module and read by nothing,
# which this line's own consumer guard caught on the first run -- the third time a dead field has been
# written here hours after grepping for exactly that fault. The threshold lives in
# `holding_against_clearing.side_by_side`, which computes it, and is read from there.


def verdict_under_the_strict_reading(n: int = 4_000, seed: int = 5) -> dict:
    """If BOTH concentration-derived kills are growth-inhibition endpoints, only the shrinkage-derived
    kill subtracts and the other two become bar multipliers.

    Reported over every site and both response states, since response is a state of the dog.
    """
    import random

    from . import log_kill as lk
    from . import sites
    from . import target_resynthesis as trs

    rng = random.Random(seed)
    lom = sum(trs.lomustine_kill_per_day(rng, True) for _ in range(n)) / n
    bars = sites.derived_bar_verdicts()["derived"]

    rows = hold = clear = 0
    detail = {}
    for key, b in bars.items():
        bar = b["bar_per_day"]
        for state, kill in (("responds", lom), ("does_not_respond", 0.0)):
            for fold in (1.0, 4.0, 20.0):
                rows += 1
                m = kill - bar
                h = m > 0
                c = h and lk.logs_removed(m, lk.LONGEST_DOCUMENTED_DOSING_DAYS) >= 6.5
                hold += h
                clear += c
                detail[(key, fold, state)] = {"margin": round(m, 4), "HOLDS": h, "CLEARS": c}
    return {
        "shrinkage_derived_kill_per_day": round(lom, 4),
        "rows": rows,
        "hold": hold,
        "clear": clear,
        "detail": {str(k): v for k, v in detail.items()},
        "what_collapses": (
            "CLEARING GOES TO ZERO, at every site, in every response state, at every resistance "
            "fold. Not because the shrinkage-derived kill is small but because it is the ONLY term "
            "left that subtracts, and an arrest term multiplies a positive growth rate and can never "
            "reach it. Holding survives in 12 of 30 rows, all of them responder rows at sites whose "
            "own bar is below that kill, and the marrow fails even there because its bar is the "
            "highest on the line."),
        "what_does_not_collapse": (
            "The DECOMPOSITION this line published stays true in form and reverses in content: under "
            "the favourable reading all 22 holding rows hold on a kill, and under the strict reading "
            "12 rows hold on a kill and the rest would hold only because a bar fell. So the "
            "distinction was the right one to publish; it is the INPUT to it that is in question, "
            "not the arithmetic."),
        "the_single_largest_open_item_on_this_line": (
            "WHICH ENDPOINT THE PROTEASOME INHIBITOR'S IC50 IS. Nothing else outstanding can move the "
            "result this far: it is the difference between 8 clearing rows and none. It is answered "
            "by a figure, not by an assay this line has to run -- either the cited paper reports "
            "signal below the time-zero value, or a clonogenic-survival or LC50 figure exists for "
            "this class in these lines. Until one of those is in hand the credited rate is unchanged "
            "and BOTH verdicts are reported."),
    }


def the_two_uncertainties_are_reported_as_a_pair() -> dict:
    """The mammary line's reporting rule: they decompose EXACTLY, because clearing is binary.

    The parameter draw decides whether a world clears at all; the per-dog draw decides which dogs the
    operation failed to cure. Multiplying them describes no world that exists.
    """
    return {
        "epistemic": (
            "The swept share: what fraction of OUR PARAMETER SPACE admits the result. Reported on "
            "this line as the share of the prior in which a row closes, e.g. 86.5% for the distant "
            "deposit and 79-89% for the two arrest-dependent rows."),
        "aleatory": (
            "The per-dog share: 36-51% of DOGS by site have a residual burden and response state "
            "jointly permitting clearance. A statement about dogs, not about our ignorance."),
        "never_multiplied": True,
        "why": (
            "A product of the two describes no world that exists. In a world at the favourable end "
            "of the parameter space a large share of dogs clear; in a world at the unfavourable end "
            "none do, whatever the dog. This line already reports them apart, and the rule is now "
            "written down so a later summary cannot helpfully combine them."),
    }


#: WHICH ENDPOINTS MAY LICENSE A CLEARING CLAIM. Structural form adopted from the soft tissue line,
#: which put the cytostatic readout into a forbidden list beside the response rate, so such a figure
#: enters at the HOLDING reading and never at clearing. That makes the strict reading the DEFAULT
#: until a cytotoxic figure is in hand, rather than an alternative reported beside it -- which is the
#: right way round, because this line's own rule is that it does not close a route on an assumed rate.
PERMITTED_FOR_CLEARING: frozenset = frozenset({
    "clonogenic survival",
    "LC50, i.e. signal below the time-zero value",
    # ADDED 2026-12-31 after reading the source rather than its abstract. The two entries above were
    # a PROXY for the real requirement, which is that the readout DISTINGUISHES CELLS LOST FROM CELLS
    # STOPPED. An annexin V share with caspase 3/7 activity, cleaved caspase 3 and cleaved PARP, and
    # a PAN-CASPASE INHIBITOR THAT SUPPRESSES ALL OF IT, does that directly and interventionally.
    # Arrest does not cleave PARP and cannot be rescued by Z-VAD-FMK.
    "annexin V apoptosis with caspase cleavage and a pan-caspase rescue",
})

FORBIDDEN_FOR_CLEARING: dict[str, str] = {
    "viability IC50 against a growing control":
        "satisfiable by total arrest, since complete arrest alone gives 2^(-t/T) of control",
    "growth-inhibition IC50 (GI50)":
        "cytostatic by definition; its maximum effect is arrest",
    "objective response share":
        "a share of dogs whose measurable disease shrank, and a response is not a cleared site",
    "survival or progression-free time":
        "capped at the whole growth rate, because no treatment removes more than 100% of a rate",
}

#: Every kill credited on this line, by the endpoint its figure actually comes from.
ENDPOINT_OF_EACH_CREDITED_KILL: dict[str, str] = {
    # CORRECTED 2026-12-31. This read "viability IC50 against a growing control", which is where the
    # DEPTH comes from and is not the whole of what the paper measures. According to PubMed, the same
    # study (DOI 10.3390/ph17081089, PMID 39204194) measures apoptosis directly: FITC-annexin V with
    # propidium iodide by flow cytometry at 50 and 100 nM over 24 and 48 h, caspase 3/7 activity at
    # the same concentrations, cleaved caspase 3 and cleaved PARP by Western blot, and the
    # pan-caspase inhibitor Z-VAD-FMK suppressing the apoptosis and reducing both cleaved products.
    # THE DEMONSTRATION IS BELOW THE IC50, 50-100 nM against 241/244 nM, which is the strong
    # direction: death is shown at concentrations under the one the model credits, so the viability
    # curve at the credited concentration is reporting cells lost rather than cells stopped.
    "proteasome inhibitor (marizomib)":
        "annexin V apoptosis with caspase cleavage and a pan-caspase rescue",
    "mebendazole": "viability IC50 against a growing control",
    "lomustine at a reduced dose": "objective response share",
}


def clearing_is_admissible() -> dict:
    """Does ANY credited kill rest on an endpoint that may license a clearing claim?"""
    admissible = {a: e for a, e in ENDPOINT_OF_EACH_CREDITED_KILL.items()
                  if e in PERMITTED_FOR_CLEARING}
    return {
        "agents_whose_endpoint_permits_a_clearing_claim": sorted(admissible),
        "agents_refused_for_clearing": {
            a: FORBIDDEN_FOR_CLEARING[e]
            for a, e in ENDPOINT_OF_EACH_CREDITED_KILL.items()
            if e in FORBIDDEN_FOR_CLEARING},
        "clearing_admissible": bool(admissible),
        "consequence": (
            "ONE CREDITED KILL NOW RESTS ON A CYTOTOXIC ENDPOINT, the proteasome inhibitor's, so "
            "clearing is admissible and the conditional count becomes the default. WAS ZERO until "
            "2026-12-31, when reading the source rather than its abstract showed that the same study "
            "measures apoptosis directly and below the credited concentration. The other two kills "
            "remain refused for clearing and are unaffected for holding, which is the right split: a "
            "viability IC50 and a response share are both fine evidence that the treatment beats the "
            "tumour while it is given."),
        "the_caveats_that_travel_with_it": (
            "TWO, and neither is dissolved by the finding. (1) An annexin V share is a share of "
            "CELLS, not a depth of kill, so the DEPTH still comes from the viability IC50 and the "
            "apoptosis data license the READING of that figure rather than replacing it. (2) The "
            "lines are HUMAN GLIOBLASTOMA, not canine histiocytic sarcoma. Which readout a figure is "
            "transfers between species because it is a property of the experiment; the potency does "
            "not, and that is handled by this line's potency model and not here."),
        "what_would_strengthen_it": (
            "Clonogenic survival for this class in these cells would also measure REPRODUCTIVE "
            "death, which annexin V at a single timepoint does not, and would calibrate the depth "
            "at the credited concentration rather than licensing a reading of it."),
    }


#: WES, 2026-12-31: "yes this whole thing is meant to be after debulking". The entry condition is the
#: RESIDUAL AFTER RESECTION, which is what the clearing count already uses, and the chance of getting
#: the dog to that state is outside the search. Two consequences, both checked here rather than
#: assumed, because an entry condition is the easiest thing in a model to get for free.
AFTER_DEBULKING_IS_THE_ENTRY_CONDITION: dict[str, str] = {
    "the_clearing_count_already_assumes_it": (
        "side_by_side runs with after_debulking=True for the reported figure: 6 of 24 rows clear from "
        "the residual, against 2 from the full presentation burden. Both counts are published."),
    "the_harm_of_getting_there_IS_charged": (
        "CHECKED, not assumed. The craniotomy sits in net_survival.PROGRAMME_OF_RECORD at 21 of 160 "
        "dogs by day 30 (PMID 30668253) and is THE LARGEST SINGLE MORTALITY TERM ON THE LINE, with ten "
        "anaesthetic episodes for the radiation course and six more for the sonications. So the "
        "0.692-alive-at-ten-years figure, which is one minus whole-course treatment mortality, "
        "already pays for the operation that delivers the entry condition. It is not too kind."),
    "what_state_each_credited_rate_WAS_measured_in": (
        "PROTEASOME INHIBITOR: cells in a dish, which is neither bulk nor residual disease, so the "
        "question does not arise for the figure carrying the clearing claim. MEBENDAZOLE: a "
        "concentration against a potency, no cohort and no disease state. LOMUSTINE: 46% of 59 dogs "
        "with MEASURABLE disease, i.e. BULK, and this programme is given against residual -- the one "
        "credited rate where the states differ."),
    "which_direction_that_mismatch_runs": (
        "NOT DETERMINED, and said so rather than guessed. The argument one way is that a residual "
        "deposit is small and better perfused, so a per-cell kill measured against bulk understates "
        "it. The argument the other way is that a response threshold in measurable disease says "
        "nothing about the last decade of logs, which is precisely what a clearing claim needs. The "
        "line does not resolve it, and the consequence is already carried: the response share is on "
        "the FORBIDDEN list for clearing, so the mismatched rate contributes to holding only."),
}
