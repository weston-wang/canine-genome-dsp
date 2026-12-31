"""The verdict: every escape route at every occupied site, computed, under both gates.

HOW THE VERDICT IS STATED (rule 12). Not as odds. The headline is a conjunction: for each of the
665 route-by-site cells, is the site cleared when that route is working, with the toxicity budget
respected and net survival positive against surgery alone? The swept share is reported beside each
cell as the ROBUSTNESS of that verdict -- a statement about this line's inputs, never about a dog.

WHAT THE PROGRAMME HAS TO BEAT. Clearing a site means taking ln(burden) below zero, so over a
course of T days at growth g the programme's average kill must satisfy

    (kappa_bar - 1) * g * T  >=  ln(burden)

which at the derived bar and a burden of a million cells comes to kappa_bar >= 1.33: a sustained
kill a third again as fast as the tumour grows, for the whole course. That is the bar, it is
computed rather than asserted, and this module reports where the catalogue stands against it.
"""

from __future__ import annotations

import numpy as np

from canine_dsp import mammary_catalogue as cat
from canine_dsp import mammary_escapes as es
from canine_dsp import mammary_model as mm
from canine_dsp import mammary_net_survival as ns
from canine_dsp import mammary_sites as st
from canine_dsp import mammary_toxicity as tox
from canine_dsp.mammary_evidence import LEDGER

#: The programme this line reports, chosen below by `best_programme` from what passes the
#: toxicity gate. Named so that every figure in the record is traceable to one object.
#: THE METABOLIC TABLET IS OUT OF THE RECORDED PROGRAMME, and this records why, because it was in it
#: for several entries and was called the most valuable agent on the line.
#:
#: Two corrections in this session cut what it delivers and raised what it costs. Entry 21 graded its
#: caliper-measured shrinkage as a CEILING, halving it; entry 22 charged it only to the dogs in the
#: responding state, 6 of 16, cutting it again. Together 1.37 -> 0.26 natural logs. Entry 26 then
#: attached the grade 1 anaemia in 5 of 19 that had been registered and wired to nothing.
#:
#: THE TRADE, measured both ways rather than argued:
#:     with it:    binding organ MARROW,            worst load 0.2858, 64.1% of the swept space
#:                 inside the budget
#:     without it: binding organ SKIN AND THE WOUND, worst load 0.1411, 97.6% of the space
#: What it buys is 0.26 natural logs against a starting burden of about 12.7 -- two per cent of one
#: axis, on the axis that clears nothing -- and exactly zero on the holding axis, since a one-off
#: contributes no kappa.
#:
#: So it costs a third of the programme's robustness to buy two per cent of a non-closing axis. Wes's
#: standing preference decides it: when margin trades against confidence, take confidence. The same
#: preference decided the firocoxib and lapatinib doses earlier on this line.
#:
#: THE VERDICT IS UNCHANGED EITHER WAY. The kappa sum does not move, because this agent never
#: contributed to it, so nothing holds in any stratum with or without the tablet. What changes is the
#: programme's composition and how much of the swept space it survives.
WITH_THE_METABOLIC_TABLET = tox.Programme(
    "the recorded programme plus the metabolic tablet",
    {"mastectomy": 1.0, "bed_gene_transfer": 1.0, "in_situ_cpmv": 1.0, "dichloroacetate": 1.0,
     "cytokine_vaccine": 1.0, "firocoxib": 1.0, "lapatinib": 1.0},
    note="Kept visible, not deleted. It is the only SYSTEMIC agent on this line with measured "
         "shrinkage in this disease, and an adjuvant programme aims at a deposit nobody can find, "
         "so if its anaemia charge were ever shown not to apply at an adjuvant schedule this is the "
         "programme to return to.")

RECORDED = tox.Programme(
    "surgery, two depots in the bed, the vaccine, a COX-2 inhibitor and a kinase inhibitor",
    {"mastectomy": 1.0, "bed_gene_transfer": 1.0, "in_situ_cpmv": 1.0,
     "cytokine_vaccine": 1.0, "firocoxib": 1.0, "lapatinib": 1.0},
    note="Every member exists today and every member has been given to a dog. The two agents with "
         "the largest measured effects in this disease are in it; the cytotoxics are not, because "
         "their measured kill here is near zero while their marrow and gut charges are real. "
         "EVERY MEMBER IS AT FULL DOSE, AND THE TWO DOSE CUTS THIS LINE CARRIED FOR TEN ENTRIES "
         "WERE AN ARTEFACT THROUGHOUT. They were reported as the largest pair the toxicity budget "
         "allowed, at a stated gut load of 0.19. The gut load was wrong: these harm figures are "
         "shares of DOGS measured over a trial, and the engine was compounding them as though they "
         "were per-cycle rates -- the vaccine's over nineteen cycles, the kinase inhibitor's over "
         "thirteen, the COX-2 inhibitor's year-long withdrawal rate over its own year. With every "
         "row declaring the exposure its figure covers, the budget does not constrain the drug "
         "doses at all: the binding organ is SKIN AND THE WOUND at 0.139, which the operation "
         "charges, and it is the same at full dose as at three quarters and a half. This is the "
         "one correction on this line that runs in the programme's favour, and it runs a long way. "
         "It changes no verdict. At full dose the catalogue delivers 0.47 against a requirement of "
         "4.64 in the strata where an adjuvant programme is given -- so the budget was never what "
         "stood between this programme and a closure, and finding that out cost the line its best "
         "remaining excuse for the shortfall.")


def kill_required(burden_log10: float = 6.0, course_days: int = 540,
                  stage: str = "stage IIIB") -> dict:
    """The average kill, as a multiple of growth, needed to clear a site. Computed, not asserted.

    PER STRATUM, because growth is. The default is stage IIIB only so that the figure this line
    has reported throughout stays reproducible; it is the EASIEST of the five, and
    `the_requirement_by_stage()` is the honest reading.
    """
    g = LEDGER.get(mm.GROWTH_BY_STAGE[stage], "closure").central()
    ln_n = burden_log10 * np.log(10.0)
    return {"burden (log10 cells)": burden_log10, "course days": course_days, "stage": stage,
            "growth per day": g, "kappa needed": 1.0 + ln_n / (g * course_days)}


HOW_EACH_AGENTS_KILL_WAS_MEASURED = {
    # Read from each input's own derivation, NOT from a word search over it -- four guards on this
    # line have already inferred a mechanism from wording and been wrong.
    "mastectomy": "time",            # a survival ratio, and its own note forbids reading it as burden
    "bed_gene_transfer": "shrinkage",  # 3 partial and 1 complete response of 5 measurable dogs
    "cytokine_vaccine": "time",      # 1 - 579/788 and 1 - 252/876 from Finocchiaro 2018
    "firocoxib": "time",             # 1 - 63/570 from Lavalle 2012
    # CORRECTED IN ENTRY 16. Entry 15 recorded this as "potency" and therefore uncapped, which the
    # code contradicts: `_kappa` on the CONCENTRATION_VS_POTENCY path returns
    # `kill.cytotoxic_adjuvant`, a kappa BORROWED from the cytotoxic class and itself derived from
    # survival. The concentration against the IC50 sets only whether the drug ARRIVES. So it is
    # capped at 1.0 like the rest, and the uncapped share of the kappa sum is ZERO, not 0.034.
    "lapatinib": "time",
    "in_situ_cpmv": "shrinkage",     # but it scores on the ONE-OFF axis, so it adds 0 to this sum
}

# The survival gain each time-derived agent's kappa rests on, and the days it was dosed for, both
# read from the agent's own source. From the spleen line, reached from this line's ceiling result.
# Every potency figure on this line, with the ENDPOINT its assay measured. A re-derivation onto the
# concentration-against-potency footing escapes the arrest cap only if the endpoint is cytotoxic.
POTENCY_ENDPOINTS = {
    "access.lapatinib_ic50_canine_mammary_cells": (
        "cytostatic",
        "its own words: 'lapatinib concentration that HALVES PROLIFERATION of canine mammary "
        "carcinoma cells'. A proliferation IC50's maximum possible effect is no growth at all"),
}

A_PROLIFERATION_IC50_CANNOT_ESCAPE_THE_CAP = """A SIBLING LINE OFFERS THE CONSTRUCTIVE MOVE: AN AGENT
CAN BE RE-DERIVED ONTO AN ADMISSIBLE FOOTING RATHER THAN REPLACED -- for a drug, a laboratory potency
against the free level achievable in a dog, which needs no new trial. The method is sound. On this
line it does not work, and the reason is mechanistic rather than evidential.

The one agent here with both halves is lapatinib: a measured concentration in resected tumour
(1.0-6.5 uM, itself already graded a ceiling) and a laboratory potency in this disease's own canine
cells (0.1-3.0 uM). So the re-derivation is available today. But read what the potency ASSAY measured:

    "lapatinib concentration that HALVES PROLIFERATION of canine mammary carcinoma cells"

That is a CYTOSTATIC endpoint. Its maximum possible effect is 100% inhibition of division -- which is
arrest, which is kappa = 1.0 exactly. A proliferation IC50 can establish that a drug completely stops
cells dividing; it cannot establish that the drug kills, because "fewer cells than you started with"
is not on the assay's scale. So re-deriving lapatinib from concentration against this potency lands
back at the same ceiling, by the same argument as the survival-derived kills.

THE GENERAL FORM, and it narrows what to search for: concentration-against-potency escapes the arrest
cap ONLY IF THE POTENCY IS A CYTOTOXIC ENDPOINT -- a clonogenic survival fraction, an LC50, an EC50
for death -- never a growth-inhibition endpoint (IC50, GI50). Most published figures are proliferation
assays, so most such re-derivations land back at the cap, and a line counting them as uncapped has
mis-sorted its own evidence. What this line would need is a clonogenic survival or LC50 figure for a
catalogued agent in canine mammary carcinoma cells; that is a specific, searchable thing, and it is
recorded here so the next pass searches for the endpoint rather than for another drug."""


def potency_endpoints() -> dict:
    """Which potency figures could carry an uncapped kill, by the endpoint their assay measured."""
    cytotoxic = {k: v for k, v in POTENCY_ENDPOINTS.items() if v[0] == "cytotoxic"}
    return {
        "by figure": {k: {"endpoint": v[0], "why": v[1]} for k, v in POTENCY_ENDPOINTS.items()},
        "could carry an uncapped kill": tuple(cytotoxic),
        "verdict": (
            f"{len(cytotoxic)} of {len(POTENCY_ENDPOINTS)} potency figures here have a cytotoxic "
            f"endpoint. A proliferation IC50's ceiling is total arrest, i.e. kappa 1.0, so "
            f"re-deriving an agent from concentration against one lands back at the same cap. What "
            f"would change it is a clonogenic survival fraction or an LC50 in this disease's canine "
            f"cells, which is a specific searchable thing rather than another drug"),
    }


WHAT_EACH_KIND_OF_EVIDENCE_BOUNDS = """THREE KINDS OF EVIDENCE, AND THE SPLIT IS ABOUT WHAT EACH
ONE BOUNDS RATHER THAN ABOUT WHICH IS LICENSED.

    TIME-DERIVED (a lengthened survival). Bounds the SUSTAINED kill, and is capped at 1.0 -- the whole
    growth rate removed, no more -- because stopping a drug that only stalls lets growth resume at
    once. 88% of this catalogue. Only a gain outlasting the dosing window escapes the cap.

    RESPONSE-DERIVED (a measured fall in tumour volume). Bounds the DEPTH of kill -- a one-off
    log-kill -- and says NOTHING about clearance. It is not capped, because a mass that halves has
    halved however fast it was growing.

    CONCENTRATION-AGAINST-POTENCY. Establishes ARRIVAL. On this line it carries no depth at all:
    `_kappa` on that path returns a borrowed cytotoxic kappa (see entry 16), so the third category is
    EMPTY here, whatever it may be elsewhere.

A SIBLING LINE PUT IT AS "response-derived evidence is not licensed to carry a depth of kill at all",
and that is too strong in one direction and not strong enough in the other. Too strong: a volume
falling from 13.8 to 1.3 cm3 IS a measurement of mass removed, and refusing it any depth throws away
the only direct measurement of mass removed that exists in this disease. The thing a response cannot
establish is CLEARANCE -- that the last cell went -- and this model never asks it to: a response
enters on the one-off log-kill axis while clearance is the separate condition min_t ln N(t) <= 0, and
the two are reported separately by the_two_axes(). Not strong enough: the objection that bites is not
the evidence CLASS but the MEASUREMENT. A volume read with a caliper, in a paper whose authors warn
that oedema, inflammation and mastitis contribute and who report swelling falling, is a CEILING on
depth. That is a property of the instrument, not of the category, and it is now wired as one --
the ceiling halves the central estimate, taking this agent from 1.37 to 0.69 natural logs."""


HOLDING_IS_NOT_CLEARING = """HOLDING AND CLEARING COME APART, AND THIS LINE FAILS THE FIRST ONE.

The requirement identity is kappa_needed = 1 + ln(10)*B/(g*T). The leading 1.0 is HOLDING -- the kill
exactly matching growth, so the burden stops rising. Everything above it is the CLEARING EXCESS, and
it is the whole growth rate removed a second time, over and over, for the length of the course.

    EXCESS AS A FRACTION OF THE GROWTH BAR = kappa_needed - 1 = ln(10)*B/(g*T)

That ratio is a property of THE DOSING WINDOW AND THE BURDEN, not of the drugs: with 540 days and a
residual of 10^6, a slow tumour needs a far larger multiple of its own small growth rate than a fast
one needs of its large one. On this line it runs from 21% of the bar in stage IIIB to 331% in stage 0.

AND THE FIRST THING TO SAY IS THAT NOTHING HOLDS. The catalogue delivers 0.059 to 0.480 depending on
the stratum, so it does not reach 1.0 anywhere -- the burden rises under the recorded programme in
every stratum, and the clearing excess is a second question that does not arise yet. Every figure
this line reports as "N times too weak" is therefore a multiple of what is needed to CLEAR, and the
holding verdict is reported beside it so the two are never conflated."""


def holding_and_clearing() -> dict:
    """Both thresholds per stratum, with the clearing excess as a fraction of that stratum's bar."""
    out = {}
    for stage, v in the_requirement_by_stage().items():
        needed, have = v["kappa needed"], v["kappa delivered"]
        out[stage] = {
            "holding threshold": 1.0,
            "clearing threshold": needed,
            "clearing excess as a fraction of this stratum's own growth bar": needed - 1.0,
            "the catalogue delivers": have,
            "holds": have >= 1.0,
            "clears": have >= needed,
        }
    return {
        "by stratum": out,
        "holds anywhere": any(v["holds"] for v in out.values()),
        "clears anywhere": any(v["clears"] for v in out.values()),
        "verdict": (
            "NOTHING HOLDS. The catalogue reaches 0.480 at best against a holding threshold of 1.0, "
            "so the burden rises in every stratum and the clearing excess -- 21% of the growth bar "
            "in stage IIIB, 331% in stage 0 -- is a second question that does not arise yet. The "
            "excess is a property of the 540-day window and the residual, not of the drugs"),
    }


GAIN_AGAINST_DOSING = {
    # agent: ((gain in days, what the gain is), dosing days, the comparison)
    "cytokine_vaccine": ((209, 624), 540,
                         "788 d against a historical 579 at stage II (gain 209) and 876 against 252 "
                         "at stage III (gain 624); dosed five weekly then tapering over 540 days"),
    "firocoxib": ((507, 327), 180,
                  "570 d for carboplatin WITH firocoxib against 63 for surgery alone (gain 507), and "
                  "390 with piroxicam (gain 327); firocoxib dosed for six months"),
    "lapatinib": ((0, 0), 365,
                  "its kappa is borrowed from kill.cytotoxic_adjuvant, whose derivation is FIVE "
                  "controlled comparisons in this disease in dogs showing NO survival difference, so "
                  "the gain behind it is zero"),
}

THE_DISCRIMINATOR_BETWEEN_SHRINKING_AND_STALLING = """A SURVIVAL GAIN THAT OUTLASTS THE DOSING
PERIOD CANNOT BE PURE ARREST. Stop an arresting drug and growth resumes at once, so an agent dosed
for D days can shift a survival curve by at most D days by stalling alone. A gain LONGER than D means
the tumour either shrank while the drug was given or something durable changed -- and a shrinking
tumour is not capped at kappa 1.0.

So the 88% of this catalogue that is time-derived splits, and it splits on each agent's own numbers
rather than on an assumption:

    CAPPED FOR CERTAIN -- lapatinib, whose gain is zero (its kappa is borrowed from a figure derived
    from five controlled comparisons that found NO survival difference), and the vaccine at stage II,
    whose 209-day gain sits well inside its 540 days of dosing.

    CANDIDATE FOR UNCAPPED KILL -- firocoxib, whose 507-day gain outlasts its 180 days of dosing by
    2.8x, and the vaccine at stage III, whose 624-day gain outlasts its 540 by 1.16x.

THIS RUNS AGAINST ENTRY 15's OWN CLAIM, which was that only a shrinkage-measured or potency-measured
agent can pass 1.0. Firocoxib is neither and its own data argue it may. THE CAVEAT THAT KEEPS IT A
CANDIDATE RATHER THAN A FINDING: the 570-day arm is carboplatin WITH firocoxib against a seven-dog
surgery-alone comparator, so the gain belongs to a combination, and this line's own figure for
carboplatin in this disease is near zero. Attributing all 507 days to the COX-2 inhibitor is
therefore the generous reading of a thin arm, which is why it is recorded as a candidate and the
model still scores it capped."""


def gain_against_dosing() -> dict:
    """Split the time-derived kill by whether each gain outlasts its own dosing period."""
    out = {}
    for key, (gains, dosing, how) in GAIN_AGAINST_DOSING.items():
        longest = max(gains)
        out[key] = {
            "longest gain in days": longest,
            "days it was dosed for": dosing,
            "gain divided by dosing": (longest / dosing) if dosing else float("inf"),
            "capped at 1.0 for certain": longest <= dosing,
            "how it was read": how,
        }
    return {
        "by agent": out,
        "capped for certain": tuple(k for k, v in out.items() if v["capped at 1.0 for certain"]),
        "candidates for uncapped kill":
            tuple(k for k, v in out.items() if not v["capped at 1.0 for certain"]),
        "what the model does with it": (
            "nothing yet, deliberately. The model still scores every one of these capped, which is "
            "the conservative choice, and the candidates are recorded as candidates. Promoting "
            "firocoxib would rest on attributing a combination arm's whole gain to one member of it"),
    }


TWO_AXES_AND_THE_KAPPA_SUM_HOLDS_ONLY_ONE = """ENTRY 15's SPLIT DESCRIBED ONE AXIS OF TWO AND
GOT THE UNCAPPED SHARE WRONG IN BOTH DIRECTIONS. Corrected here.

(a) LAPATINIB'S KILL IS NOT ITS CONCENTRATION MEASUREMENT. `_kappa` on the CONCENTRATION_VS_POTENCY
path returns `kill.cytotoxic_adjuvant`, a kappa BORROWED from the cytotoxic adjuvant class and
itself derived from survival. The concentration against the IC50 sets only whether the drug ARRIVES,
which the code says plainly. So it is capped at 1.0 by the same arrest argument as the rest, and
THE UNCAPPED SHARE OF THE KAPPA SUM IS ZERO, not the 0.034 entry 15 reported.

(b) THE ONE-OFF LOG-KILLS WERE NEVER IN THE KAPPA SUM AT ALL. `bed_gene_transfer` reading 0.000 in
that split is not a zero contribution: it delivers 2.00 natural logs on a different axis, and the
operation delivers 4.50 (already inside the starting burden, so zeroed in the curve). A one-off log
is genuinely uncapped. So the catalogue has uncapped kill after all -- just not of the kind that
keeps a curve falling.

WHAT THE TWO AXES MEAN TOGETHER, and this is the decidable form:

    a one-off drops ln N once, then growth resumes at g(1 - sum kappa);
    so clearing needs EITHER sum kappa > 1, which keeps the curve falling,
    OR one-off logs >= the whole starting burden, which clears at t = 0.

sum kappa is 0.868 and every part of it is capped at 1.0 by mechanism, so the first can never be
met by this catalogue at any dose. The one-offs total 2.53 natural logs (excluding the operation,
already counted) against a starting burden of 13.8, so the second is not close either. NOTHING
CLEARS, and now for a stated reason rather than a shortfall."""


BARRING_IS_STRONG_THE_CEILING_IS_RIGHT = """A sibling line asks, rightly, whether
entry 17's stage scoping is OVER-applied: an agent whose trial enrolled advanced dogs is currently
BARRED from an early stratum, and barring is a stronger claim than bounding, since the inversion test
yields a ceiling rather than a zero. An over-conservative input is as wrong as a flattering one and
far less likely to be challenged, because nobody audits a number that makes the answer harder.

Run properly, the bound is not only available -- it is a SHARPER result than the barring it replaces,
and it does not come from the drug at all. It comes from what the dogs die of.

A SURVIVAL-DERIVED KILL IS kappa = 1 - T0/T. In an early stratum T0 is already long, and T cannot run
past the point where the dog dies of something else. So the ceiling on any kill that is EVIDENCED BY A
LENGTHENED SURVIVAL TIME is set by competing mortality:

    kappa_max = 1 - (the stratum's own surgery-alone median) / (its all-cause median)

Both terms are in this ledger. The all-cause median is derived from `nh.alive_2y_any_cause`, which is
this disease's own cohort followed for death from ANY cause, exactly the quantity that bounds T.

WHAT THIS DOES TO THE VERDICT: nothing, and that is the point of computing it. The ceiling in the
early strata is a fifth to a quarter of growth, against the 1.0 that merely HOLDS a tumour steady -- so
the early strata are not merely unclosed, they are UNPROVABLE BY SURVIVAL EVIDENCE: a drug cannot be
shown to hold a stage 0 tumour by any trial reporting survival, because the comparator already lives
most of the way to the dog's own mortality. Barring and bounding therefore give the same verdict, and
the bound is the honest version of the claim.

So, to the question of which corrections the verdict depends on: NOT this one. Replacing the bar with
the ceiling leaves every stratum short by the same multiple it was short by before."""


#: Every survival-derived kill on this line, with WHICH survival time it was read off. A sibling
#: line found that a survival figure includes the months a dog lives AFTER the cancer has already
#: come back, which no amount of cell killing explains, and measured the error at 2.34-fold where
#: it could read both numbers in the same dogs.
KILL_READ_OFF_WHICH_TIME = {
    "kill.cox2_inhibitor_adjuvant": (
        "time to DEATH", 63.0, 570.0,
        "1 - 63/570 from Lavalle 2012: surgery alone 63 days in 7 advanced dogs against 570 days on "
        "carboplatin with firocoxib in 9. Both figures are MEDIAN SURVIVAL. The independent sign of "
        "the same effect (Arenas 2016) reports disease-free survival p=0.015 and overall survival "
        "p=0.048 with no medians published, so this line has no same-dogs interval pair for it."),
    "kill.vaccine_in_the_bed_adjuvant": (
        "time to DEATH", 579.0, 788.0,
        "1 - 579/788 from Finocchiaro 2018, explicitly MEDIAN OVERALL SURVIVAL -- not even "
        "cancer-specific -- against the same group's historical controls."),
    "kill.cytotoxic_adjuvant": (
        "null results across BOTH", 0.0, 0.0,
        "0.0-0.17 from five controlled comparisons that found NO difference, across "
        "recurrence-free interval, time to metastasis AND overall survival alike. A null is a null "
        "on either endpoint, so the tail question does not move this figure."),
}


#: An arm shorter than this cannot hold a disease-free interval plus a post-relapse course, so it
#: carries no tail. Stated, not fitted: the comparator it bears on is 63 days and the shortest arm
#: that could plausibly hold both intervals is a few months.
AN_ARM_TOO_SHORT_TO_HOLD_A_TAIL_DAYS = 120.0


def what_the_post_relapse_tail_does(tail: float | None = None) -> dict:
    """Re-read each survival-derived kill off time to RELAPSE instead of time to DEATH.

    THE KEY RESULT IS THAT IT DOES NOT CANCEL UNIFORMLY, and the reason is the same one the sibling
    line gave: the tail grows with the survival, so a SHORT comparator has almost no room for one.
    Where both arms are long the tail cancels in the ratio; where the comparator is short it does
    not, and the kill is overstated.
    """
    # ENTRY 32. THESE WERE A BARE DEFAULT ARGUMENT, `tail: float = 0.58`, which is an UNDECLARED
    # FIGURE -- no grade, no source, no subject -- and therefore invisible to every guard on this
    # line, which is the fault this line found twice tonight in other people's fields. Stored as
    # two ledger figures, separately, because the mechanism IS that the arms differ: one number
    # applied to both arms asserts the cancellation that is the thing in question.
    long_arm = LEDGER.get("nh.post_relapse_share_long_arm", "the post-relapse tail")
    short_arm = LEDGER.get("nh.post_relapse_share_short_arm", "the post-relapse tail")
    tail = long_arm.central() if tail is None else tail
    out = {}
    for key, (endpoint, t0, t1, why) in KILL_READ_OFF_WHICH_TIME.items():
        if t1 <= 0.0:
            out[key] = {"endpoint": endpoint, "kappa as read": None, "kappa off relapse": None,
                        "moves": False, "why": why}
            continue
        as_read = 1.0 - t0 / t1
        # A comparator too short to contain a tail keeps its figure; the sibling line sets the
        # factor to one in exactly that case. 63 days from surgery to death leaves no room for a
        # disease-free interval plus a post-relapse course, so only the treated arm is shortened.
        short = t0 < AN_ARM_TOO_SHORT_TO_HOLD_A_TAIL_DAYS
        # ONE LIMITATION OF THIS TREATMENT, AND IT RUNS TOWARD THE PROGRAMME. The cancellation in
        # the both-arms-long case is exact only if the tail is the SAME FRACTION of each arm. The
        # tail grows with the survival, so a treated arm living 788 days plausibly spends a larger
        # fraction after relapse than a comparator living 579. If so the vaccine's kill also falls,
        # by less than the COX-2 figure. Applying one fraction to both arms is the neutral choice
        # and is therefore slightly generous to the vaccine; no same-dogs pair exists here to
        # resolve it, so it is stated rather than swept into the figure.
        t0_dfi = t0 * (1.0 - short_arm.central()) if short else t0 * (1.0 - tail)
        t1_dfi = t1 * (1.0 - tail)
        off_relapse = max(0.0, 1.0 - t0_dfi / t1_dfi)
        out[key] = {
            "endpoint": endpoint,
            "comparator days": t0, "treated days": t1,
            "comparator too short to hold a tail": short,
            "kappa as read": as_read,
            "kappa off relapse": off_relapse,
            "moves": abs(off_relapse - as_read) > 0.01,
            "why": why,
        }
    moved = {k: v for k, v in out.items() if v.get("moves")}
    return {
        "tail fraction applied": tail,
        "where that fraction comes from": (
            f"{long_arm.grade}, second-hand: {long_arm.second_hand}. A second-hand figure may "
            f"weight or orient and never carry a closure, so this correction is REPORTED and NOT "
            f"applied to the catalogue"),
        "is it applied to the catalogue": False,
        "per figure": out,
        "which move": tuple(moved),
        "verdict": (
            "THE TAIL CANCELS IN A RATIO ONLY WHEN BOTH ARMS ARE LONG. The vaccine's comparator is "
            "579 days and its treated arm 788, so shortening both by the same fraction leaves the "
            "ratio almost untouched -- 0.265 against 0.265 as read. The COX-2 figure's comparator "
            "is 63 days, which cannot contain a disease-free interval plus a post-relapse course "
            "at all, so only the treated arm shortens and the kill falls from 0.889 to 0.736. So "
            "the correction is real, it is confined to the agent whose comparator is short, and it "
            "runs AGAINST the programme. It does not change the verdict: the holding threshold is "
            "1.0 and the catalogue's best stratum delivers 0.475, so a 17% cut to one agent moves "
            "how far away the answer is, not whether it is reached."),
    }


THE_METABOLIC_DEPENDENCY_CLASS_IS_ASSESSED_AND_EXCLUDED_ON_PREVALENCE = """The seventeenth and
eighteenth classes. A sibling line supplied the distinction and it is load-bearing: a metabolic
DEPENDENCY -- a substrate the cell cannot make for itself -- is categorically unlike a signalling
target, because THE TREATMENT NEVER HAS TO ARRIVE. Depleting the substrate in plasma starves the cell
wherever it is, so no barrier and no efflux pump defeats it, which on a line whose hardest sites are
behind barriers is exactly the property worth having.

THE CLASS IS REAL AND HAS A CLINICAL-STAGE AGENT. Argininosuccinate synthetase (ASS1) is silenced in
many solid tumours, making them arginine auxotrophs, and pegylated arginine deiminase (ADI-PEG20)
kills ASS1-deficient breast cancer cells in culture and in xenografts; dietary arginine restriction
alone slowed an ASS1-deficient breast cancer xenograft. The mechanism is worked out -- arginine
starvation induces asparagine synthetase, exhausts aspartate and breaks the malate-aspartate shuttle.
So under rule 13 this is NEAR-FUTURE, not theoretical: clinical-stage in the counterpart human
disease, a stated path to the dog, and a mechanism rather than a hope.

IT IS RULED IN AS A TARGET AND OUT AS A CLOSURE, ON PREVALENCE. ASS1 is low or absent in MORE THAN 60%
OF 149 human breast cancer biosamples. A closure on this line has to hold in EVERY dog, and 60% cannot
carry one -- the same arithmetic that ruled out IGF1R at 41% here and PIK3CA at 15% on a sibling line.
Worse for the transfer, the 60% is in the human counterpart; no canine mammary measurement of ASS1
exists at all (searched, nothing). So the class enters the record with no kill rate, per the standing
rule that a new agent's rate stays OUT of the catalogue until it is measured -- an assumed rate would
instantly become the best answer to every route it touches.

AND THE CLASS HAS TWO EXITS, NOT ONE. The sibling line's enumeration gives enzyme re-expression, which
is route C8 here. Genome-wide CRISPR/Cas9 knockout screening in two breast lines found a SECOND,
INDEPENDENT factor: activation of the TREM1/CCL2 axis through AKT, mTOR and STAT3 confers full
resistance WITHOUT the enzyme coming back, and over-expressing the enzyme alone gave only moderate
resistance. That is route C9, and it is the stronger of the two. So closing the obvious exit would not
close the class, and a single enzyme-reversal row would have understated it.

SEPARATELY, THE REWIRING ROW. A pyruvate dehydrogenase kinase inhibitor is not a dependency agent
wearing another name: it exploits nothing the cell cannot make, it must arrive, and its way out is the
reverse flux shift. It is re-filed from `targeted small molecule` -- where it inherited every
growth-signal bypass and had no escape of its own -- into its own class with route C10, inheriting
neither the targeted class's bypasses nor the dependency class's C8 and C9."""


THE_MIDDLE_PEAK_IS_SPECIFIC_TO_A_SPREAD_BASED_AXIS = """Stage IIIA having the most to win -- 62.3
points against 4.6 in stage 0 and 22.1 in stage IIIB -- is one of the more quotable results on this
line, and it DOES NOT GENERALISE. A sibling line reproduced the same prize calculation and its prize
falls MONOTONICALLY with grade, with no middle peak at all: 0.688 of dogs alive at two years and 0.205
at five with the cancer gone, a pot of at most 22.7 points at two years and a prize running from 8.2
points down to 1.1.

The difference is in what the axis measures. This line's strata are a SPREAD-BASED axis: how far the
disease has gone. Its top stratum therefore holds dogs who die of the cancer whatever is done, and that
is what bends the curve back -- stage IIIB's 0.080 two-year survival leaves little room for any gain,
so the peak falls one stratum below the top. The sibling line grades by HOW MUCH TUMOUR WAS LEFT
BEHIND, and its competing risk is age rather than the disease, so nothing bends its curve and the prize
simply shrinks as the grade improves.

So the correct statement is: ON A SPREAD-BASED STAGING AXIS THE PRIZE PEAKS BELOW THE TOP STRATUM,
because the top stratum's dogs are lost to the disease itself; on a residual-disease axis it does not.
The conclusion for this line stands, the generalisation does not, and it is written down here because
the result is quotable enough to travel without its reason."""


#: A harm row that exists, is charged to no agent and is read by nothing costs the programme
#: nothing. Each one here must say why that is right, and a test fails on any row not listed.
HARM_ROWS_DELIBERATELY_NOT_CHARGED = {
    "harm.piroxicam_death": (
        "One treatment death in five dogs given piroxicam after surgery for this disease. Piroxicam "
        "is not an agent in this catalogue -- firocoxib is the COX agent, chosen because its canine "
        "safety is measured over 52 weeks. Under rule 15 this figure may not simply be moved onto "
        "firocoxib: piroxicam is a NON-SELECTIVE COX inhibitor and firocoxib is COX-2 selective, and "
        "that difference pushes gastrointestinal and renal toxicity DOWNWARD, so 1 of 5 is a CEILING "
        "for firocoxib rather than a value. It is left uncharged because firocoxib carries its own "
        "measured anchors in the same organs from a larger cohort -- 2 of 39 gut withdrawals and 0 "
        "of 39 serious renal events over a year -- and a measured figure in the right drug outranks "
        "a bounded transfer from a different one. The row is kept visible because it is the only "
        "evidence on this line that the COX class can kill a dog with this disease, and because if "
        "firocoxib's own anchors were ever withdrawn this is what the class would fall back to."),
}


THE_MODEL_CAN_NOW_SCORE_DELAY_AND_NOT_ONLY_CLEARING = """Entry 24 found the one genuine remaining
calibration failure and named its cause: the clearing condition is BINARY, so a kill below 1.0 times
growth drives nobody to one cell and registers as exactly zero, while the trial measured the SLOWING.
The treated and untreated arms predicted 0.477 and 0.487 -- one point apart -- for a programme that
really does lengthen survival.

THE SECOND QUANTITY HAS A CLOSED FORM, and deriving it is what makes it worth having rather than
another simulation. Let the residual start at ln N0 natural logs and a deposit be detectable at
ln N_det. Untreated it grows at g, so detection comes at (ln N_det - ln N0)/g. Under a programme
lasting D days, a one-off removes L natural logs at the start and the sustained kill reduces the net
rate from g to g(1 - kappa) for those D days, after which growth resumes at g. The burden the
programme never has to regrow is therefore L + g*kappa*D natural logs, and dividing by g:

    DELAY, IN DAYS  =  L / g  +  kappa * D

Two things fall straight out of that form.

    THE SUSTAINED TERM IS CAPPED BY THE DOSING WINDOW. kappa <= 1, so kappa*D <= D: a drug given for
    D days cannot postpone detection by more than D days by stalling alone, whatever its potency.
    That is the same discriminator this line derived earlier between shrinking and stalling, arrived
    at here from the arithmetic rather than from the evidence.

    THE ONE-OFF TERM IS NOT CAPPED, AND IT IS DIVIDED BY GROWTH. L/g means the same depth of kill
    buys far more time in a slow tumour: one natural log removed is worth about sixteen times as
    many days in stage 0 as in stage IIIB, since growth runs 0.0077 against 0.1208 per day.

    THE TOTAL STILL RUNS THE USUAL WAY, AND AN EARLIER DRAFT OF THIS NOTE HAD IT BACKWARDS. It
    claimed this was the first quantity on the line to favour the early strata; the computed totals
    say otherwise -- 46 days in stage 0 against 476 in stage IIIB -- because the STALLING term
    dominates and kappa is ten times larger in the late strata (0.085 against 0.854). The per-log
    advantage of a slow tumour is real and is visible in the depth column alone (66 days in stage I
    against 12 in stage IIIB), but it does not survive being added to kappa*D. Stage 0 buys 46 days,
    essentially all of it from stalling, because no one-off agent is credited there at all.

WHAT IT DOES NOT DO. A delay is not a cure, and this quantity must never be read as one -- the ten-year
standard is on the clone being gone, not postponed. It is the right quantity for CALIBRATION, because
it is what the trials measured, and the wrong one for the verdict."""


def delay_delivered(stage: str = "stage II", site_key: str = "operated field",
                    programme=None) -> dict:
    """How many days the programme postpones a detectable deposit. The trials' own endpoint."""
    import numpy as _np
    prog = programme if programme is not None else RECORDED
    axes = the_two_axes(prog, site_key, stage)
    kappa_by_agent = axes["sustained kill, as a multiple of growth (capped at 1.0 by arrest)"]
    logs = axes["sum of those"]
    g = LEDGER.get(mm.GROWTH_BY_STAGE[stage], "the delay").central()

    # EACH AGENT STALLS ONLY WHILE IT IS DOSED. The first version of this function multiplied the
    # SUM of kappa by the LONGEST agent's window, which credited firocoxib -- dosed for 180 days in
    # its own trial, and 180 in this catalogue -- with stalling over the vaccine's 540. The right
    # form is the sum of kappa_i * D_i, which is also what makes the cap meaningful per agent.
    per_agent = {k: min(1.0, v) * float(cat.agent(k).days) for k, v in kappa_by_agent.items()}
    from_stalling = sum(per_agent.values())
    days = float(max((cat.agent(k).days for k in kappa_by_agent), default=0))
    kappa = min(1.0, sum(min(1.0, v) for v in kappa_by_agent.values()))
    from_one_off = logs / g
    return {
        "stratum": stage,
        "growth per day": g,
        "sustained kill as a multiple of growth": kappa,
        "one-off natural logs": logs,
        "course days": days,
        "days bought by the one-off kill": from_one_off,
        "days bought by stalling": from_stalling,
        "days bought by stalling, per agent": per_agent,
        "days bought in total": from_one_off + from_stalling,
        "stalling is capped at the dosing window": all(
            v <= float(cat.agent(k).days) + 1e-9 for k, v in per_agent.items()),
        "reading": (
            f"In {stage} the programme postpones a detectable deposit by "
            f"{from_one_off + from_stalling:.0f} days: {from_one_off:.0f} from the depth of kill, "
            f"which is divided by growth and so buys more time the slower the tumour, and "
            f"{from_stalling:.0f} from stalling, which cannot exceed the {days:.0f} days of dosing "
            f"however potent the drugs. A DELAY IS NOT A CURE and this number must not be read as "
            f"one; it is the quantity the trials measured and therefore the right one to calibrate "
            f"against, not the right one for the verdict."),
    }


def delay_across_the_strata(programme=None) -> dict:
    """The delay in every stratum, and the asymmetry it exposes."""
    out = {s: delay_delivered(s, programme=programme)
           for s in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB")}
    early = out["stage 0"]["days bought in total"]
    late = out["stage IIIB"]["days bought in total"]
    return {
        "per stratum": {s: {"days": v["days bought in total"],
                            "of which from depth": v["days bought by the one-off kill"],
                            "of which from stalling": v["days bought by stalling"]}
                        for s, v in out.items()},
        "verdict": (
            f"The programme buys {early:.0f} days in stage 0 against {late:.0f} in stage IIIB, so "
            f"this quantity runs the SAME way as every other one on this line, not the opposite. "
            f"The per-log advantage of a slow tumour is real -- the depth term is L/g, worth about "
            f"sixteen times as many days per log in stage 0 as in stage IIIB -- but it is "
            f"outweighed by the stalling term kappa*D, kappa being ten times larger in the late "
            f"strata. Stage 0's days are almost entirely stalling, no one-off agent being credited "
            f"there at all. And it remains a POSTPONEMENT: the burden still rises in every stratum "
            f"and the ten-year standard is on the clone being gone, not later."),
    }


def what_competing_mortality_allows(stage: str = "stage 0") -> dict:
    """How much outcome a PERFECT cancer treatment could buy in a stratum, given what else kills.

    Stated as outcome headroom rather than as a ratio of medians, because where the cure fraction
    exceeds a half the cancer-specific median is infinite and the ratio is undefined -- which is
    true of stage 0 here (79.9% cured) and would have made a median-based ceiling meaningless.
    """
    from canine_dsp import mammary_net_survival as _ns
    tag = stage.replace("stage ", "")
    all_cause, _n = LEDGER.get(f"nh.alive_2y_any_cause.{tag}",
                               "the competing-mortality ceiling").value
    cancer = float(_ns.SURGERY_ALONE[stage].cancer_survival(730.0))
    # Taking the two causes as independent, which is the GENEROUS reading: a dog whose cancer is
    # advanced is also likelier to die of something else, and correlation would shrink the headroom.
    non_cancer = min(1.0, all_cause / cancer) if cancer > 0 else 0.0
    best_possible = non_cancer                     # i.e. cancer-specific survival raised to 1.0
    headroom = max(0.0, best_possible - all_cause)
    return {
        "stratum": stage,
        "alive at two years, any cause": float(all_cause),
        "alive at two years, cancer-specific": cancer,
        "survival from non-cancer causes alone": non_cancer,
        "best possible at two years if the cancer were cured outright": best_possible,
        "outcome headroom, percentage points": headroom * 100.0,
        "reading": (
            f"In {stage}, curing the cancer OUTRIGHT -- every dog, no relapse -- moves two-year "
            f"survival from {all_cause:.3f} to {best_possible:.3f}, a gain of "
            f"{headroom * 100.0:.1f} points. Everything a drug could ever achieve in this stratum "
            f"lives inside that gap, because the rest of the deaths are not from this disease."),
    }


def the_prize_as_an_area_not_a_gap(stage: str = "stage 0", horizon_days: float = 3650.0) -> dict:
    """Days of life a perfect cure buys, as the AREA between the two curves.

    WHY THIS REPLACES THE VERTICAL GAP AS THE HEADLINE. `what_competing_mortality_allows` reports the
    difference in survival PROBABILITY at 730 days. That is a correct quantity and the wrong one for a
    ten-year question, for the reason a sibling line gives: REMOVING A CAUSE OF DEATH DOES NOT HAND
    BACK ITS SHARE OF THE DEATHS AS EXTRA YEARS, because the dogs saved then die of something else.
    The gain is the area between the curve with the cancer and the curve without it.

    The user's bar is TEN YEARS ALIVE, so the horizon is ten years and not two.

    THE NON-CANCER CURVE IS BUILT FROM ONE MEASURED POINT and that is the weak step, declared here
    rather than buried: this cohort publishes all-cause and cancer-specific survival at two years, so
    non-cancer survival at two years is their ratio, and extending it needs a hazard shape. A CONSTANT
    hazard is used, which is GENEROUS -- the median dog is eleven at surgery and real non-cancer
    hazard climbs steeply from there, so a flat hazard overstates the years available to be saved and
    therefore overstates the prize. Every figure below is an upper bound for that reason.
    """
    from canine_dsp import mammary_net_survival as _ns
    import numpy as _np

    tag = stage.replace("stage ", "")
    all_cause, _n = LEDGER.get(f"nh.alive_2y_any_cause.{tag}", "the prize as an area").value
    cancer_at_2y = float(_ns.SURGERY_ALONE[stage].cancer_survival(730.0))
    non_cancer_at_2y = min(1.0, all_cause / cancer_at_2y) if cancer_at_2y > 0 else 0.0
    # Constant non-cancer hazard through that one point.
    lam = -_np.log(max(non_cancer_at_2y, 1e-9)) / 730.0

    grid = _np.linspace(0.0, horizon_days, 20001)
    s_non_cancer = _np.exp(-lam * grid)
    s_cancer = _np.array([float(_ns.SURGERY_ALONE[stage].cancer_survival(x)) for x in grid])

    with_the_cancer = float(_np.trapezoid(s_cancer * s_non_cancer, grid))
    cancer_cured = float(_np.trapezoid(s_non_cancer, grid))
    gain = cancer_cured - with_the_cancer

    # AGE IS NOT A FACTOR IN THE SEARCH (Wes, 2026-12-31: "dont look at age as part of this, im saying
    # that shouldnt be a factor in our search from the getgo"). The competing-risk term above IS how
    # long the dog would otherwise live, so using `gain` to rank strata or to bound what the search may
    # aim for is the barred move. THE PRIMARY FIGURE IS THEREFORE THIS ONE: years of life the CANCER
    # takes, integrated against its own curve with no competing risk at all. It is what the disease
    # does, independent of the animal's other mortality.
    years_the_cancer_takes = float(_np.trapezoid(1.0 - s_cancer, grid)) / 365.0

    return {
        "stratum": stage,
        "years the cancer takes (no competing risk) -- THE PRIMARY FIGURE": years_the_cancer_takes,
        "horizon, years": horizon_days / 365.0,
        "non-cancer survival at two years, from this cohort's own two figures": non_cancer_at_2y,
        "expected days alive, surgery alone": with_the_cancer,
        "expected days alive, cancer cured outright": cancer_cured,
        "days a perfect cure buys": gain,
        "years a perfect cure buys": gain / 365.0,
        "share of the horizon it buys": gain / horizon_days,
        "the vertical gap at two years, for comparison, in points":
            what_competing_mortality_allows(stage)["outcome headroom, percentage points"],
        "reading": (
            f"In {stage} this cancer takes {years_the_cancer_takes:.2f} years of life over a "
            f"ten-year horizon, which is the figure to rank strata and set effort by. Carried "
            f"beside it, and NOT as a bound on what the search may aim for: with the animal's "
            f"other mortality also counted, a perfect cure adds {gain / 365.0:.2f} years against "
            f"{with_the_cancer / 365.0:.2f} lived under surgery alone."),
        "why the competing-risk figure is not the headline": (
            "it is bounded by how long the dog would otherwise live, which is barred as an input "
            "to the search. Counting it DEMOTES stage IIIB from second place to fourth, and that "
            "demotion is entirely the 'those dogs die of something else anyway' argument"),
    }


def barring_against_bounding() -> dict:
    """Does the verdict depend on BARRING a kill from an early stratum rather than bounding it?"""
    out = {}
    for s in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB"):
        r = what_competing_mortality_allows(s)
        out[s] = {"headroom, points": r["outcome headroom, percentage points"],
                  "alive at 2y any cause": r["alive at two years, any cause"],
                  "best possible at 2y": r["best possible at two years if the cancer were cured "
                                          "outright"]}
    early = out["stage 0"]["headroom, points"]
    late = out["stage IIIB"]["headroom, points"]
    return {
        "per stratum": out,
        "verdict": (
            f"The headroom runs {early:.1f} points in stage 0 against {late:.1f} in stage IIIB, so "
            f"the stratum where the operation cures most dogs is also the one where a drug has "
            f"least left to win -- the same asymmetry the harm side already showed, arriving from "
            f"the benefit side. THE MIDDLE PEAK IS SPECIFIC TO A SPREAD-BASED AXIS, however: "
            f"stage IIIB's dogs are lost to the disease whatever is done, which bends the curve "
            f"back, and a line grading by residual disease rather than spread sees the prize fall "
            f"monotonically with grade. THE VERDICT DOES NOT REST ON BARRING: whether an advanced-stage "
            f"kill is barred from stage 0 or merely bounded there, the most it could buy is "
            f"{early:.1f} points of two-year survival, and the requirement of 4.311 times growth "
            f"is unchanged by which of the two is used. Bounding is still the right FORM, being "
            f"the weaker and better-supported claim."),
    }


A_STRATUM_REPORT_MUST_BE_SCORED_OVER_THAT_STRATUM = """A sibling line found a stratum check scoring
the stratum over a programme that contained none of the agent in question, so a 6.7-fold swing in
depth moved not one cell while printing rows that read like a tested stratum. The same fault was
here, in this function.

`the_two_axes` filtered `only_at_sites` and NEVER `only_in_stages`. Entry 17 scoped every kill to the
strata its cohort covers; this report was not updated, so it credited every agent's kill and every
agent's one-off depth in every stratum, including the two early strata where entry 17 found the
delivered kill to be 73 and 75 times too generous.

THE VERIFICATION THAT MATTERS IS A SWING, NOT A READING. Cutting each agent's kill to a quarter and
asking which strata move: firocoxib (scoped IIIA/IIIB) moves IIIA and IIIB only; the cytokine vaccine
(II/IIIA/IIIB) moves those three only; the three un-scoped systemic agents move all five. The one-off
agents move NO stratum on the kappa axis, and that is correct rather than a fault -- their depth is on
the other axis, which is why this function has to report both and has to report them PER STRATUM."""


def the_two_axes(programme=None, site_key: str = "operated field",
                 stage: str = "stage IIIB") -> dict:
    """Both kill axes side by side, FOR ONE STRATUM, because the kappa sum holds only one of them."""
    import numpy as _np
    rng = _np.random.default_rng(7)
    prog = programme if programme is not None else RECORDED
    keys = list(prog.doses) if hasattr(prog, "doses") else list(prog)
    kappa, logs = {}, {}
    for key in keys:
        a = cat.agent(key)
        if a.only_at_sites and site_key not in a.only_at_sites:
            continue
        # THE SCOPE THAT WAS MISSING. A kill measured in advanced dogs is not credited in a stratum
        # its cohort never covered; entry 17 established that and this report ignored it.
        if a.only_in_stages and stage not in a.only_in_stages:
            continue
        kappa[key] = float(_np.mean(mm._kappa(a, rng, 4000, None)))
        lg = float(_np.mean(mm._one_off_logs(a, rng, 4000)))
        logs[key] = 0.0 if key in mm.ONE_OFF_ALREADY_IN_THE_STARTING_BURDEN else lg
    lethal = LEDGER.get("nh.lethal_burden_log10", "the two axes").central()
    burden = LEDGER.get("nh.residual_burden_log10", "the two axes").central()
    # ENTRY 31. THIS COLUMN IS AN UPPER BOUND AND MUST SAY SO. It sums each agent's kill at FULL
    # dose, with no site access and no weighting by how much of the course that agent is dosed for,
    # whereas the verdict path (what_the_catalogue_supplies) applies all three. The two answer
    # different questions, but the raw sum sits beside a holding threshold of 1.0 in the report, so
    # a reader compares it to 1.0 and reads the line as closer than it is. Both are now returned.
    delivered = what_the_catalogue_supplies(prog, "lung", stage=stage)["kappa delivered"]
    return {
        "stratum": stage,
        "sustained kill, as a multiple of growth (capped at 1.0 by arrest)": kappa,
        "sum of it": sum(kappa.values()),
        "what that sum is": ("AN UPPER BOUND: every agent at full dose, no site access, and no "
                             "weighting by its share of the course. Not comparable to the holding "
                             "threshold of 1.0."),
        "delivered, which IS comparable to 1.0": delivered,
        "how far the upper bound sits above it": sum(kappa.values()) - delivered,
        "one-off log-kills, in natural logs (uncapped)": logs,
        "sum of those": sum(logs.values()),
        "starting burden in natural logs": burden * float(np.log(10.0)),
        "route one: sum kappa above 1.0 keeps the curve falling": sum(kappa.values()) > 1.0,
        "route two: one-offs clear the whole burden at t=0":
            sum(logs.values()) >= burden * float(np.log(10.0)),
        "verdict": (
            f"sum kappa {sum(kappa.values()):.3f}, every part capped at 1.0 by mechanism, so route "
            f"one cannot be met at any dose; one-offs {sum(logs.values()):.2f} natural logs against "
            f"a burden of {burden * float(np.log(10.0)):.2f}, so route two is not close. Both "
            f"routes OPEN, and the reason is mechanical rather than a shortfall in degree"),
    }


def the_virus_under_both_readings(stage: str = "stage I") -> dict:
    """The injected-virus measurement read as a one-off and as a sustained rate, which is the same
    two-readings discipline the bed depot's own input already uses.

    THE KAPPA READING IS GROWTH-DEPENDENT, so it MUST be drawn against the same dog's growth as the
    requirement it is compared with -- kappa = 1 + |net|/g, and drawing g twice would score a fast
    tumour's drug against a slow tumour's growth. Here both sides read the same stratum's g, which
    is why this function takes a stage rather than a rate."""
    g = LEDGER.get(mm.GROWTH_BY_STAGE[stage], "the virus under both readings").central()
    lo_logs, hi_logs = LEDGER.get("surgery.log_kill_in_situ_cpmv", "both readings").value
    days = 14.5
    out = {}
    for label, logs in (("weakest of the 11 dogs", lo_logs), ("strongest of the 11", hi_logs)):
        net = -logs / days                       # natural logs per day, net of growth
        out[label] = {
            "as a one-off, natural logs": logs,
            "as a sustained rate, kappa": 1.0 - net / g,
            "clears this stratum as a sustained rate":
                (1.0 - net / g) >= requirement_with_the_burden_coupled(6.0, stage=stage),
        }
    return {
        "stage": stage,
        "growth per day, the SAME draw both sides read": g,
        "requirement": requirement_with_the_burden_coupled(6.0, stage=stage),
        "readings": out,
        "which reading applies is a DELIVERY question, not an efficacy one": (
            "the measurement is two injections a week apart into a tumour that is then removed. As a "
            "one-off it is worth 0.06 to 1.00 natural logs and changes nothing. As a sustained rate "
            "it is kappa 1.53 to 9.93 in this stratum and the strong end CLEARS. The difference is "
            "entirely whether the virus can be delivered to the bed repeatedly rather than twice, "
            "which is the depot-at-the-margin axis -- the same route the gene-transfer depot already "
            "uses, so it is not a new capability. The model scores the ONE-OFF, which is the "
            "conservative reading, and states the sustained one as the condition"),
    }


ARREST_CANNOT_SUM_PAST_ONE = """KILLING SUBTRACTS FROM THE GROWTH RATE; ARRESTING MULTIPLIES IT, and
the consequence for THIS line is the opposite of the one the bladder line found.

Their defect was scoring an absolute kill against a shrinking baseline, which credits an arresting
agent with nothing or with a negative. It cannot occur here, because this model is NORMALISED BY
GROWTH: d(lnN)/dt = g(1 - sum kappa). Put both mechanisms through the identity kappa = 1 - T0/T and
they give the same answer -- a kill at rate k gives T = T0*g/(g-k) and kappa = k/g; an arrest of
fraction a gives T = T0/(1-a) and kappa = a. So the identity is MECHANISM-AGNOSTIC and applying their
correction here would be wrong.

What their finding does expose is a constraint this model was missing. ARREST IS BOUNDED BY ONE: you
cannot remove 150% of a growth rate, so any kappa whose evidence is a lengthened survival time has a
hard ceiling of 1.0 however much drug is given, and no number of arresting agents can sum past it.
Killing has no such ceiling. Therefore:

    CLOSURE REQUIRES AT LEAST ONE AGENT WHOSE KAPPA COMES FROM MEASURED SHRINKAGE OR FROM A
    CONCENTRATION AGAINST A POTENCY, because the requirement exceeds 1.0 in every stratum
    (1.21 to 4.31) and arrest alone cannot reach 1.0, let alone pass it.

This is the mechanism-level form of the kill identity already on this line (kappa < 1 for every
finite survival ratio): the arithmetic says a time-derived kill is below growth, and the mechanism
says that for an arresting agent this is not a limit of the evidence but of the biology."""


def the_ceiling_arrest_imposes(programme=None, site_key: str = "operated field") -> dict:
    """Split the delivered kappa by HOW it was measured, and state the ceiling each part can reach."""
    supplied = what_the_catalogue_supplies(programme=programme, site_key=site_key)
    by_how: dict[str, float] = {"time": 0.0, "shrinkage": 0.0, "potency": 0.0, "unclassified": 0.0}
    for key, value in supplied.get("per agent", {}).items():
        by_how[HOW_EACH_AGENTS_KILL_WAS_MEASURED.get(key, "unclassified")] += float(value)
    can_pass_one = by_how["shrinkage"] + by_how["potency"]
    hardest = max(v["kappa needed"] for v in the_requirement_by_stage().values())
    return {
        "delivered in total": supplied["kappa delivered"],
        "by how it was measured": by_how,
        "could be arrest, so ceiling 1.0 however much is given": by_how["time"],
        "can exceed 1.0 because it is a kill": can_pass_one,
        "hardest requirement in any stratum": hardest,
        # NOT a verdict on closure: the kappa sum is one of two axes, and the one-off log-kills are
        # genuinely uncapped and sit entirely outside it. See the_two_axes().
        "can any of the SUSTAINED kill pass 1.0": can_pass_one > 0.0,
        "verdict": (
            f"{by_how['time']:.3f} of the delivered {supplied['kappa delivered']:.3f} rests on a "
            f"lengthened survival time and so is capped at 1.0 by mechanism; {can_pass_one:.3f} rests "
            f"on measured shrinkage or on a concentration against a potency and has no ceiling. The "
            f"hardest requirement is {hardest:.3f}. EVERY part of the sustained kill is capped, so "
            f"route one -- a curve driven downward and held there -- cannot be met at any dose. The "
            f"one-off log-kills are uncapped but sit on a different axis entirely and are not in "
            f"this sum; see the_two_axes() for both together"),
    }


ONE_TERM_ENTERS_FROM_BOTH_ENDS = """The residual burden after mastectomy sets BOTH ends of the
requirement and the two were never coupled.

kappa_needed = 1 + ln(10) * B / (g * T), and this line derives each stratum's g from that same B:
g = ln(10) * (11.25 - B) / T_med. Substituting, the ln(10) cancels and so does every other term of
the growth derivation:

    kappa_needed = 1 + B * T_med / ((11.25 - B) * T)

So B appears twice with opposite sign: a larger residual is more logs to kill (harder) AND, because
the tumour had less room to reach a lethal burden in the observed survival time, a slower tumour
(harder again, since g sits in the denominator). The two do NOT cancel -- they compound. Drawing B
independently in the two places understates the spread at the high end by 2.11x and overstates the
requirement at the low end by 1.3x.

Found from the histiocyte line, where the same defect class sits on the residual after debulking.
The symptom to look for is two independent routes to one quantity that have never been compared."""


def requirement_with_the_burden_coupled(burden_log10: float, stage: str = "stage IIIB",
                                       course_days: float = 540.0) -> float:
    """The requirement with one burden draw feeding both ends. Use this, not kill_required, whenever
    the burden is being varied."""
    t_med = float(np.log(2.0) / ns.SURGERY_ALONE[stage].hazard_per_day)
    lethal = LEDGER.get("nh.lethal_burden_log10", "the closing requirement").central()
    if not 0.0 < burden_log10 < lethal:
        raise ValueError(f"burden {burden_log10} must lie between 0 and the lethal burden {lethal}")
    return 1.0 + burden_log10 * t_med / ((lethal - burden_log10) * course_days)


def does_earlier_detection_rescue_the_early_strata(stage: str = "stage I") -> dict:
    """Wes's standing assumption is "assuming early detection", so this has to be answered rather
    than assumed. It is computed COUPLED, because screening moves the burden and the burden moves
    the growth rate too; uncoupled it reads 3.21 at two logs instead of 2.60."""
    delivered = what_the_catalogue_supplies()["kappa delivered"]
    rows = {}
    for b in (9.0, 7.0, 6.0, 4.0, 3.0, 1.0):
        k = requirement_with_the_burden_coupled(b, stage=stage)
        rows[f"residual 10^{b:.0f}"] = {
            "kappa needed": k, "times more than the programme delivers": k / delivered}
    return {"by residual burden": rows,
            "screening is worth about two logs": {
                "from": requirement_with_the_burden_coupled(6.0, stage=stage),
                "to": requirement_with_the_burden_coupled(4.0, stage=stage)},
            "verdict": ("earlier detection does NOT rescue this line: at two logs of benefit the "
                        "requirement falls from 4.31 to 2.60 and the programme delivers 0.48, so it "
                        "is still 5.4x short. The requirement reaches 1.0 only at ZERO residual, and "
                        "no amount of screening finds a tumour that is not there")}


def the_requirement_by_stage(burden_log10: float = 6.0, course_days: int = 540) -> dict:
    """What clearing actually needs in each stratum, and what the programme delivers against it.

    THE HEADLINE THIS LINE REPORTED IS THE EASIEST OF THE FIVE. 1.330 is stage IIIB's, derived
    from the fastest-growing stratum; the requirement rises as growth falls, so the early strata
    -- the ones where an adjuvant programme is actually given -- need far more, not less.
    """
    out = {}
    for stage in mm.GROWTH_BY_STAGE:
        need = kill_required(burden_log10, course_days, stage)["kappa needed"]
        have = what_the_catalogue_supplies(stage=stage)["kappa delivered"]
        out[stage] = {"kappa needed": need, "kappa delivered": have,
                      "shortfall": need - have,
                      "how many times stronger the programme would have to be": need / have}
    return out


def what_the_catalogue_supplies(programme: tox.Programme | None = None,
                                site_key: str = "lung",
                                cross_compartment_credit: float = 1.0,
                                stage: str = "stage IIIB") -> dict:
    """The average kill the programme actually delivers at a freely perfused site.

    `cross_compartment_credit` scales the response half of the credit at a site where no trial on this
    disease measured a response. See mammary_model for why access and response are two halves.
    """
    programme = programme or RECORDED
    rng = np.random.default_rng(11)
    d = mm.draw_shared(rng, 8000, stage)
    kappas, _oneoff, _c, T = mm._kill_profile(programme, site_key, rng, d, (), stage,
                                              cross_compartment_credit)
    weighted = sum(float(np.median(k)) * min(days, T) / T for k, days in kappas.values())
    return {"site": site_key, "course days": T, "kappa delivered": weighted,
            "per agent": {k: round(float(np.median(v[0])) * min(v[1], T) / T, 3)
                          for k, v in kappas.items()}}


def cells(programme: tox.Programme | None = None, n: int = 4000,
          stage: str = "stage IIIB") -> tuple[dict, ...]:
    """Every route-by-site cell, with the site's state while that route is working."""
    programme = programme or RECORDED
    rng = np.random.default_rng(4242)
    d = mm.draw_shared(rng, n)
    out = []
    for route_key, site_key in es.cells_to_score():
        r = es.route(route_key)
        res = mm.margin(programme, site_key, np.random.default_rng(4242), d,
                        defeated=tuple(r.defeats), stage=stage)
        out.append({"route": route_key, "site": site_key, "state": res["state"],
                    "margin": res["margin"],
                    "share of the space closed": res["share of the space closed"]})
    return tuple(out)


def conjunction(programme: tox.Programme | None = None, n: int = 2000) -> dict:
    """The whole verdict, as a conjunction over cells, gates and conditions."""
    programme = programme or RECORDED
    rows = cells(programme, n)
    by_state: dict[str, int] = {}
    for c in rows:
        by_state[c["state"]] = by_state.get(c["state"], 0) + 1
    t = tox.gate(programme, np.random.default_rng(1), 8000)
    # The benefit the survival gate is allowed to credit is the SAME clearance share the model
    # computes, not a number chosen for it. Where the model clears nothing, it is zero.
    share = LEDGER.get("clear.share_of_sites_cleared_by_the_programme", "closure").central() \
        if any(k in mm.OUTCOME_CALIBRATED for k in programme.doses) else 0.0
    surv = {s: ns.gate(programme, s, share, np.random.default_rng(2), 4000)
            for s in ns.mi.STAGES}
    need = kill_required()
    have = what_the_catalogue_supplies(programme)
    return {
        "programme": programme.key,
        "route-by-site cells": len(rows),
        "by state": by_state,
        "sites open on every reading": tuple(sorted(
            {c["site"] for c in rows}
            - {c["site"] for c in rows
               if c["state"] in (mm.CLOSED, mm.CLOSED_ON_THE_OUTCOME)})),
        "sites closed on the arithmetic": tuple(sorted(
            {c["site"] for c in rows if c["state"] == mm.CLOSED})),
        "toxicity gate": {"binding organ": t["binding organ"], "worst load": t["worst load"],
                          "passes": t["passes at the central estimate"]},
        "benefit credited to the survival gate": share,
        "net survival by stage": {s: {"worst net": v["worst net"],
                                      "passes": v["passes at every checkpoint"],
                                      "share of harm that buys nothing":
                                          v["share of the harm that buys nothing"]}
                                  for s, v in surv.items()},
        "kill needed": need["kappa needed"],
        "kill delivered": have["kappa delivered"],
        "shortfall": need["kappa needed"] - have["kappa delivered"],
        "closed on the arithmetic": by_state.get(mm.CLOSED, 0) == len(rows),
        "closed on either reading": (by_state.get(mm.CLOSED, 0)
                                     + by_state.get(mm.CLOSED_ON_THE_OUTCOME, 0)) == len(rows),
    }


def break_even_table() -> str:
    """What a treatment that kills one dog in ten has to achieve, by stratum."""
    p = tox.Programme("a treatment that kills one dog in ten",
                      {"mastectomy": 1.0, "high_dose_with_graft": 1.0})
    out = ["| stratum | share of any harm that buys nothing | share of the uncured dogs a "
           "treatment killing 1 dog in 10 must cure, just to break even |", "|---|---|---|"]
    for s in ns.mi.STAGES:
        b = ns.harm_paid_by_dogs_who_never_needed_it(s)
        k = ns.kill_needed_to_break_even(p, s)
        out.append(f"| {s} | {b['share of any harm that buys nothing']:.0%} | "
                   f"{'impossible: more than all of them' if k >= 0.999 else f'{k:.0%}'} |")
    return "\n".join(out)


def the_shortfall_at_both_cross_compartment_readings() -> dict:
    """The gap under the whole and the halved reading of distant credit. Asked for, not implied.

    Every kill rate on this line was measured in a trial whose endpoint was the survival of a dog
    after removal of a PRIMARY tumour, or its local relapse. None measured what a drug does to an
    established deposit in bone, brain, marrow or the coverings of the cord. Access to those sites
    is measured separately and per barrier class; the RESPONSE is not, and until this was checked
    the two halves were treated alike -- access scaled per site and the response carried over
    whole. Halving the unmeasured half is the conservative reading a sibling line adopted after
    finding the same fault. On this line it can only widen the gap.
    """
    need = kill_required()["kappa needed"]
    out = {"kappa the closure needs": need}
    for label, dc in (("figure travels whole", 1.0), ("figure travels at half", 0.5)):
        have = what_the_catalogue_supplies(cross_compartment_credit=dc)["kappa delivered"]
        out[label] = {"kappa delivered": have, "shortfall": need - have,
                      "as a multiple of what is delivered": (need - have) / have if have else
                      float("inf")}
    out["what the halving changes about the verdict"] = (
        "nothing, and that is the point: every one of the route-by-site cells is already OPEN at "
        "the whole reading, so the halving cannot move a state. What it moves is the DISTANCE, "
        "and naming that distance is more useful than calling the gap structural -- it says how "
        "much of the claim rested on crediting a primary-tumour response at a site nobody "
        "measured.")
    return out


def why_the_catalogue_cannot_reach_the_requirement() -> dict:
    """The shortfall is not a shortage of good drugs. It is a property of the EVIDENCE TYPE.

    Every sustained-kill term this programme carries is derived from a survival-time ratio. Write
    the burden as ln N(t) = ln N0 + (g - k)t. A cohort that lives T instead of T0 reaches the same
    lethal burden later, so g*T0 = (g - k)*T, which gives

        kappa = k/g = 1 - T0/T.

    T0 and T are both positive, so KAPPA < 1 FOR EVERY FINITE SURVIVAL RATIO, however good the
    trial. Clearing a site needs kappa above 1, because the burden has to fall rather than merely
    rise more slowly. So no number of survival-calibrated agents can clear a site, and adding more
    of them cannot close the gap -- not because each is weak, but because a survival ratio is
    incapable of expressing a kill that exceeds growth.

    Only three kinds of evidence can exceed 1: a measured SHRINKAGE (carried here as a one-off
    log-kill, not as a rate), a measured CONCENTRATION against a measured potency, and an OUTCOME
    calibration (dogs observed free of disease). That is why this line reports two readings and
    keeps them apart, and it is why the 594-against-0 split between them is the finding rather
    than a presentational quirk.
    """
    sustained, one_off, concentration = [], [], []
    for a_ in cat.AGENTS:
        if a_.key not in RECORDED.doses:
            continue
        if a_.kill_kind == cat.KAPPA:
            sustained.append(a_.key)
        elif a_.kill_kind == cat.ONE_OFF:
            one_off.append(a_.key)
        elif a_.kill_kind == cat.CONCENTRATION_VS_POTENCY:
            concentration.append(a_.key)
    need = kill_required()["kappa needed"]
    return {
        "kappa the closure needs": need,
        "agents whose kill is a rate derived from a survival ratio": tuple(sustained),
        "the ceiling that identity puts on any one of them": 1.0,
        "so the most a survival-calibrated catalogue could ever deliver, per agent": 1.0,
        "agents carrying a one-off log-kill instead": tuple(one_off),
        "agents carrying a concentration against a potency instead": tuple(concentration),
        "is the gap closable by adding more survival-calibrated agents": False,
        "what kind of evidence could close it": (
            "a measured shrinkage, a measured concentration against a measured potency, or an "
            "outcome calibration"),
        "why this matters more than the size of the gap": (
            "a shortfall of 0.90 reads like a drug problem and invites a search for a stronger "
            "drug. It is not one. Every rate in this programme comes from how much LONGER dogs "
            "lived, and that measurement cannot describe a tumour getting smaller. The search "
            "that could close it is for shrinkage, concentration or clearance -- not for potency."),
    }


def what_the_innate_arm_would_have_to_deliver(programme: tox.Programme | None = None,
                                             n: int = 2000) -> dict:
    """What a CD47-blockade-style innate agent would have to kill at, to close the shortfall.

    The agent is in the catalogue with NO kill term, because its only quantified result is a
    combination whose partner cannot be supplied in this disease (see the agent's note). Asserting
    a rate for it would be the repeated mistake this project has recorded: an assumed rate instantly
    becomes the best answer to everything. So this function runs the question the other way round
    and reports the REQUIREMENT, which needs no rate at all.

    Two things make the requirement a fair question rather than a rhetorical one. Its effector is
    innate, so it is not defeated by the three escapes that switch off the T cell -- that is in the
    agent's `not_defeated_by` and is a structural fact, not an effect size. And its organ charge is
    the marrow, which this programme has largely spent on nothing else, so there is budget for it.
    """
    programme = programme or RECORDED
    need = kill_required()["kappa needed"]
    have = what_the_catalogue_supplies(programme)["kappa delivered"]
    gap = need - have
    agent = cat.agent("cd47_blockade")
    rng = np.random.default_rng(11)
    fits = 0.0
    for dose in (1.0, 0.9, 0.8, 0.75, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1):
        trial = tox.Programme(programme.key + " + the innate agent",
                              {**programme.doses, agent.key: dose})
        if tox.gate(trial, np.random.default_rng(11), n)["passes at the central estimate"]:
            fits = dose
            break
    with_it = tox.Programme(programme.key + " + the innate agent",
                            {**programme.doses, agent.key: 1.0})
    g = tox.gate(with_it, rng, n)
    return {
        "kappa the closure needs": need,
        "kappa the catalogue delivers": have,
        "kappa this one agent would have to add": gap,
        "as a multiple of everything else combined": gap / have if have else float("inf"),
        "largest dose of it the whole-course budget allows": fits,
        # Kill linear in dose fraction is this line's conservative convention, so a dose cut
        # raises the kill-per-full-dose the agent would need by exactly its reciprocal.
        "kappa it would need at full dose, given that cut": gap / fits if fits else float("inf"),
        "does the budget have room for it at full dose": g["passes at the central estimate"],
        "binding organ once it is added at full dose": g["binding organ"],
        "worst load once it is added at full dose": g["worst load"],
        "escapes it is not defeated by": tuple(k for k, _ in agent.not_defeated_by),
        "is its rate known": False,
        "why the rate is not asserted": agent.note.split(". ")[0] + ".",
        # NOT "a measurement would settle it". That answer is ruled out on every line in this
        # project, in the user's own words, twice. The unknown is bounded, so it gets a prior and
        # a sweep: see innate_arm_sweep() below, which answers the question both ways and reports
        # the share of the prior where each holds.
        "answered by": "mammary_closure.innate_arm_sweep()",
    }


# The prior on the innate agent's single-agent kill. It lives HERE and not in the catalogue, on
# purpose: an assumed kill rate put into a catalogue instantly becomes the best answer to every
# open route and displaces measured ones, which is a mistake this project has already made once.
# Nothing reads this but the sweep.
#
# How the two ends are set, since a prior with no stated basis is just a guess:
#   LOW  0.27 -- the bottom of the range of the two IMMUNE agents this line already carries with
#                evidence, the cytokine vaccine (0.27-0.71, derived in this disease) and the
#                caninised checkpoint antibody (0.40-0.62, measured in dogs in another tumour).
#                An innate immunotherapy with no rate is not assumed to be weaker than the two
#                adaptive ones that do have rates.
#   HIGH 1.50 -- DELIBERATELY ABOVE WHAT THE EVIDENCE SUPPORTS, so that the sweep can report the
#                share of the space in which the site clears rather than returning zero by
#                construction. The top of this prior is a question, not a claim. The only thing
#                pointing that high is a cure in mice carrying canine cells, which is an
#                immunodeficient host and a combination, so it anchors nothing on its own.
INNATE_KAPPA_PRIOR = (0.27, 1.50)


def innate_arm_sweep(programme: tox.Programme | None = None, n: int = 20000,
                     site_key: str = "lung") -> dict:
    """Sweep the joint space with the innate agent's kill as a bounded unknown.

    Reports the verdict BOTH WAYS -- with the agent and without it -- the share of the prior in
    which the site clears, and which unknown carries the variance. The agent is charged at the
    largest dose the whole-course budget allows, because a kill it cannot be dosed to is not a
    kill, and its kill is scaled linearly by that dose fraction.
    """
    programme = programme or RECORDED
    rng = np.random.default_rng(23)
    d = mm.draw_shared(rng, n)
    need = np.asarray(kill_required()["kappa needed"], dtype=float)
    have = what_the_catalogue_supplies(programme)["kappa delivered"]
    fits = what_the_innate_arm_would_have_to_deliver(programme, n=1500)[
        "largest dose of it the whole-course budget allows"]

    lo, hi = INNATE_KAPPA_PRIOR
    kappa_innate = rng.uniform(lo, hi, n) * fits

    # The requirement varies with the residual burden and the growth rate, both already drawn.
    burden = d.burden_log10
    growth = d.growth
    course = 540.0
    # The SAME identity kill_required() uses, drawn rather than at the central estimate. The
    # leading 1.0 is the whole point and must not be dropped: the burden has to FALL, so the kill
    # must first match growth and only then start removing cells.
    need_i = 1.0 + np.log(10.0) * burden / (growth * course)

    if float(np.median(need_i)) <= 1.0:
        raise ValueError("the requirement came out at or below growth, which cannot clear a site; "
                         "the leading 1.0 of the clearing identity has been dropped")
    without = have >= need_i
    with_it = (have + kappa_innate) >= need_i

    # Which unknown carries it: compare the share inside each quartile of each unknown.
    def spread(v):
        qs = np.quantile(v, [0.25, 0.5, 0.75])
        bands = [with_it[v <= qs[0]], with_it[(v > qs[0]) & (v <= qs[1])],
                 with_it[(v > qs[1]) & (v <= qs[2])], with_it[v > qs[2]]]
        means = [float(b.mean()) for b in bands if len(b)]
        return max(means) - min(means)

    axes = {"residual burden after surgery": spread(burden),
            "growth rate of the tumour": spread(growth),
            "the innate agent's own kill": spread(kappa_innate)}
    dominant = max(axes, key=axes.get)
    return {
        "site": site_key,
        "prior on the innate agent's kill, at full dose": INNATE_KAPPA_PRIOR,
        "dose fraction the budget allows": fits,
        "share of the space where the site clears WITHOUT it": float(without.mean()),
        "share of the space where the site clears WITH it": float(with_it.mean()),
        "share of the prior's own range that would be enough, at the median burden and growth":
            float(((rng.uniform(lo, hi, n) * fits + have) >= float(np.median(need_i))).mean()),
        "kill it would have to reach at full dose to clear at the median": float(
            max(0.0, (float(np.median(need_i)) - have) / fits)),
        "is that inside the prior": bool(
            lo <= (float(np.median(need_i)) - have) / fits <= hi),
        "how the unknowns rank, by how much the verdict moves across each": axes,
        "the dominant unknown": dominant,
        "what this is not": "a probability that a dog is cured. It is the share of a stated prior "
                            "over unmeasured inputs in which the arithmetic clears the site, and "
                            "rule 12 keeps it as a sensitivity statement beside the "
                            "route-by-route verdict, never in place of it.",
    }


def what_is_missing() -> tuple[dict, ...]:
    """Named, computed statements of what this line does not have. Not a list of absences.

    Rule 11: an item belongs here only if its basis is missing or contradicted, not if it is
    merely undemonstrated in the dog. Each entry says which code path would have to change.
    """
    need = kill_required()["kappa needed"]
    have = what_the_catalogue_supplies()["kappa delivered"]
    rows = [
        {"what": "a sustained kill that exceeds the tumour's growth",
         "state": "FAILS",
         "because": f"clearing a site needs an average kill {need:.2f} times the growth rate for "
                    f"the whole course, and every agent in this disease with a measured effect "
                    f"adds up to {have:.2f}. The shortfall is {need - have:.2f}, so the gap is "
                    f"not a detail of scheduling: no combination of the measured agents holds "
                    f"the tumour still, let alone clears it.",
         "which code path would change": "mammary_inputs.kill.* would have to carry a larger "
                                         "measured or transferred kappa, or mammary_catalogue "
                                         "would have to hold an agent that is not there yet."},
        {"what": "an escape specific to natural-killer-cell killing",
         "state": "NOT ENUMERATED",
         "because": es.route_or_effector_note("natural-killer-cell killing"),
         "which code path would change": "mammary_escapes.ROUTES would gain a route, and every "
                                         "cell count in the record would change with it."},
        {"what": "a single-agent kill rate for CD47 blockade in a dog",
         "state": "NO RATE IN ANY DOG",
         "because": "The agent is in the catalogue and its target escape is now enumerated (C7), "
                    "but its only quantified result is a COMBINATION in mice carrying canine "
                    "lymphoma cells, and the partner is an antibody against CD20, a lineage "
                    "antigen a mammary carcinoma does not carry. Asserting a single-agent rate "
                    "would transfer the partner's contribution too. The requirement is reported "
                    "instead: it would have to add 0.82 on its own, about 1.6 times everything "
                    "else in the catalogue combined, and the whole-course budget allows it at "
                    "0.8 of dose, so about 1.03 at full dose. Not impossible; entirely "
                    "unmeasured.",
         "which code path would change": "mammary_closure.what_the_innate_arm_would_have_to_"
                                         "deliver() would be replaced by a kill_key on "
                                         "mammary_catalogue.agent('cd47_blockade')."},
        {"what": "CD47 on the surface of THIS tumour's cells",
         "state": "MEASURED ON THE WRONG CELL",
         "because": "The one canine mammary CD47 measurement is in the circulating MONOCYTES of "
                    "tumour-bearing dogs. A monocyte displaying CD47 is not a tumour cell hiding "
                    "behind it. The escape is carried as EXPECTED on the conserved mechanism, "
                    "with its prevalence named as unmeasured rather than assumed. The proxy is a "
                    "CD47 immunostain of canine mammary carcinoma tissue.",
         "which code path would change": "the basis of mammary_escapes.route('C7') would move "
                                         "from EXPECTED to SHOWN IN DOGS, and the agent would "
                                         "gain a prevalence to be scaled by."},
        {"what": "an antigen with a measured prevalence in this disease for an antibody, an "
                 "engager or a cell therapy to aim at",
         "state": "ONE CANDIDATE, AT 41%",
         "because": "This is now a sharper statement than 'not assessed', and it is sharp in both "
                    "directions. HER2 is ruled OUT on measurement: not one of 350 invasive canine "
                    "mammary carcinomas scored 3+, which is why intrathecal trastuzumab -- the "
                    "one agent with clinical-stage evidence in the leptomeningeal compartment, "
                    "14 of 19 patients free of neurological progression at 8 weeks -- cannot be "
                    "used here. IGF1R is ruled IN as a target and OUT as a closure: 41% of 150 "
                    "tumours at a 3+ score, which cannot carry a closure that must hold in every "
                    "dog. The same gap keeps three classes unassessed AND keeps the innate agent "
                    "without its eat-me partner, so it is load-bearing twice over.",
         "which code path would change": "mammary_catalogue.CANDIDATE_UNIVERSE would move three "
                                         "classes from NOT YET ASSESSED into the model, each "
                                         "scaled by the measured prevalence of its antigen."},
    ]
    return tuple(rows)
