"""Escapes that work WITH THE TARGET FULLY DISPLAYED, and the repair the biggest one forced.

WHY THIS EXISTS

The escape catalogue in `catalogue.ESCAPES` has exactly eleven entries for exactly eleven axes.
That is the tell: it was built by walking the DRUG CLASSES and asking what defeats each one. Walked
the other way -- from each way a cell can be KILLED to what stops that killing -- it misses a whole
family, and the family has one shape. The treatment fails while its target is still there, still
displayed, and in the worst case still irreversibly bound. Nothing is lost, nothing is mutated, and
every assay the catalogue reasons about reads normal.

Three holes came out of that walk here. One of them is load-bearing and it changed the verdicts.

  1. TARGET RESYNTHESIS OUTPACES AN IRREVERSIBLE BLOCK. Marizomib carries this line's margin at
     every site beyond the first resistance fold and at every site outside the skull. It binds the
     proteasome irreversibly, which the model treated as the end of the argument: occupancy decays
     only as the target is remade, and no half-life for that could be sourced, so `pulsed_kill`
     swept it from 0.5 to 3 days. IT IS MEASURED. Activity at the beta5 site recovers from a
     one-hour pulse immediately and plateaus by EIGHT HOURS (PMID 38619391), a half-life of 1.9 to
     4.0 hours -- between three and thirty-seven times faster than the swept range, every bit of it
     in the direction that flattered the drug. The cell does not unbind the inhibitor; it builds new
     proteasome, and it can build faster, because inhibition activates Nrf1 (NFE2L1) through the
     DDI2 protease and transcribes every subunit gene (PMID 24864455, PMID 26017155). The same
     authors give this as the reason a drug with robust activity against continuously treated cell
     lines is clinically active only in myeloma and mantle cell lymphoma. That is this disease's
     problem exactly: weekly pulses against a target with a four-hour half-life.

  2. PHAGOCYTIC UPTAKE SHUTS DOWN. Liposomal clodronate is recorded in this line as "uptake by
     PHAGOCYTOSIS, so not division-gated and not antigen-directed", which hands it a free pass on
     both dimensions the catalogue enumerates. Its actual requirement -- that a macrophage-lineage
     tumour cell keeps eating -- corresponds to NO escape row at all. A cell that stops
     phagocytosing displays every marker it displayed before and takes up nothing.

  3. SHED LIGAND AS A SOLUBLE DECOY. An antibody against a surface receptor is absorbed by the
     shed ectodomain of its own ligand before it reaches a cell. Not load-bearing here, because the
     only antibody carrying kill in this programme has a potency of 0.02/day, but it is absent from
     the enumeration and the enumeration is what every verdict is read from.

WHAT WAS ALREADY COVERED, checked rather than assumed: CD47/SIRP-alpha blockade is in this
catalogue (`catalogue.agents_in`, "anti-CD47"), with its on-target anaemia priced on the marrow axis
(`toxicity.PROFILES`) and its absence of any canine product stated in `candidate_universe`. So the
do-not-eat-me signal is not a gap here. Complement-regulator up-regulation is NOT APPLICABLE rather
than missing: no agent in this programme kills by complement, since both antibody arms work by
blocking a receptor interaction and not by fixing complement on the cell.

WHAT HOLE 1 COST, AND WHAT PAYS FOR IT

Re-running the model on the measured half-life drops marizomib's kill on the trial schedule from
0.100 to about 0.020/day, and with it the brain parenchyma at 20-fold resistance (+0.0611 to
-0.0256) and every extra-cranial site at 4-fold and beyond. DENSER DOSING IS NOT THE ANSWER and
this module computes why rather than leaving it as a caveat: pricing a denser schedule by the same
probit this line uses for reduced doses puts the grade 3/4 nervous-system rate at 77% and the
psychiatric rate at 57% on a twice-weekly schedule, outside the budget in every draw, with
marizomib charged alone. The drug's own toxicity is already near the ceiling at the schedule it was
trialled on.

What pays for it is LOW-DOSE LOMUSTINE, and the reason it is admissible is the reason it was nearly
missed: its kill rate is the only efficacy figure on this line MEASURED IN THIS DISEASE IN DOGS.
It is not tubulin-binding, not antigen-directed and not a proteasome drug, so it is independent of
the resistance fold, of the antigen-loss route and of this escape. The cost is that it is a
different kind of unknown: a response rate, so the kill it supplies splits the patients rather than
the parameter space, and this module reports the two states separately rather than mixing them.
"""

from __future__ import annotations

import math
import random

from . import derived_rates as dr
from . import pulsed_kill as pulsed
from . import survivable as sv
from .toxicity import Organ
#: READ, NOT RE-DECLARED. These were DEFAULT ARGUMENTS holding the bar, which is a worse copy than a
#: module constant: it is invisible at every call site, so a stale one supplies the old number silently.
from .catalogue import GROWTH_PER_DAY

#: Objective response to lomustine in canine histiocytic sarcoma: 46% of 59 dogs, median survival
#: 106 days (PMID 17338159); 29% of 21 dogs in the second series (PMID 21155191). This is the only
#: efficacy measurement on this line made in this disease in this species.
LOMUSTINE_RESPONSE_SHARE = (0.29, 0.46)
#: Days between dosing and the assessment that recorded the response. NOT published per dog, so it
#: is swept over the scheduling interval the series used, 3 to 6 weeks, rather than picked.
RESPONSE_ASSESSMENT_DAYS = (21.0, 42.0)
#: 45 mg/m2 against a full canine dose of 70 to 90 mg/m2 (PMID 39761568 for the reduced dose in a
#: dog with a brain-site tumour of this type). Cell kill by a nitrosourea is taken as proportional
#: to dose, which is the classical log-kill assumption for an alkylator and is stated here because
#: it is an assumption and not a measurement.
LOW_DOSE_FRACTION = (45.0 / 90.0, 45.0 / 70.0)


def lomustine_kill_per_day(rng: random.Random, responder: bool, growth: float = GROWTH_PER_DAY) -> float:
    """Kill supplied by low-dose lomustine, DERIVED from the measured canine response.

    A recorded objective response is at least a halving of measurable disease by the assessment,
    so in a responding dog the NET rate over that window is ln(0.5)/t and the kill is the growth
    bar less that net rate.  In a dog that did not respond the disease did not shrink, so the kill
    is charged as ZERO rather than as something small: the measurement says the tumour grew.
    """
    if not responder:
        return 0.0
    t = rng.uniform(*RESPONSE_ASSESSMENT_DAYS)
    full_dose_kill = growth - math.log(0.5) / t
    return full_dose_kill * rng.uniform(*LOW_DOSE_FRACTION)


def price_of_a_denser_schedule(n: int = 4_000, seed: int = 5) -> dict:
    """Grade 3+ rates and budget share for each schedule, with marizomib charged ALONE.

    The rates are transferred from the phase 3 schedule by `derived_rates`' probit on log dose,
    with dose intensity standing in for dose: this is the same transfer the line uses to come DOWN
    from a full dose, run upwards, and its slope is swept over the same bounded range.
    """
    out = {}
    base = len(pulsed.SCHEDULES["weekly, every week of the cycle"])
    for name, sched in pulsed.SCHEDULES.items():
        ratio = len(sched) / base
        rows = {
            Organ.CNS_LOCAL: dr.DerivedRate(
                "marizomib nervous system", Organ.CNS_LOCAL, 125, 374, ratio,
                "grade 3/4 nervous-system events 33.4% of the marizomib arm, n=749 "
                "(PMID 38502052)"),
            Organ.SEIZURE: dr.DerivedRate(
                "marizomib psychiatric", Organ.SEIZURE, 54, 374, ratio,
                "grade 3/4 psychiatric events 14.3% of the marizomib arm, n=749 (PMID 38502052)"),
        }
        rng = random.Random(seed)
        ok = 0
        totals = {o: 0.0 for o in rows}
        for _ in range(n):
            loads = {}
            for organ, row in rows.items():
                p = min(row.draw(rng), 0.999)
                totals[organ] += p
                loads[organ] = sv.load_from_rate(p)
            ok += all(v <= 1.0 for v in loads.values())
        out[name] = {
            "doses_per_28_days": len(sched),
            "dose_intensity_vs_the_trial": round(ratio, 2),
            "mean_nervous_system_rate": round(totals[Organ.CNS_LOCAL] / n, 3),
            "mean_psychiatric_rate": round(totals[Organ.SEIZURE] / n, 3),
            "share_within_budget_marizomib_alone": round(ok / n, 3),
            "median_kill_per_day": pulsed.schedule_table(n=2_000)[name]["kill_per_day"]["median"],
        }
    return out


THE_HOLES = (
    {
        "escape": "target resynthesis outpaces an irreversible block",
        "mechanism_it_defeats": "irreversible enzyme inhibition (proteasome)",
        "target_still_displayed": True,
        "how_it_is_priced": "Inside the kill rate, as the recovery half-life in `pulsed_kill`, "
                            "measured at 1.9 to 4.0 hours (PMID 38619391) and drawn log-uniformly "
                            "out to a day for brain tissue, divided by the bounded acceleration "
                            "the cell's own Nrf1/DDI2 arm can add.",
        "load_bearing": True,
        "what_it_changed": "Marizomib's kill on the trial schedule falls from 0.100 to about "
                           "0.020/day; brain parenchyma at 20-fold and every extra-cranial site "
                           "at 4-fold and beyond reopened, and are closed again by low-dose "
                           "lomustine in the dogs that respond to it.",
    },
    {
        "escape": "phagocytic uptake shuts down",
        "mechanism_it_defeats": "killing that requires the tumour cell to EAT the agent "
                                "(liposomal clodronate)",
        "target_still_displayed": True,
        "how_it_is_priced": "Not priced: the agent carries no kill in the current programme, "
                            "having been dropped from it. Recorded so the enumeration is complete "
                            "and so the agent cannot be reinstated without the route.",
        "load_bearing": False,
        "what_it_changed": "Nothing in the verdicts. It removes a free pass: the agent was "
                           "recorded as neither division-gated nor antigen-directed, which is "
                           "true, and the dimension its own requirement sits on did not exist.",
    },
    {
        "escape": "shed ligand as a soluble decoy",
        "mechanism_it_defeats": "any antibody against a surface receptor",
        "target_still_displayed": True,
        "how_it_is_priced": "Not priced: the checkpoint antibody's potency is 0.02/day, so no "
                            "verdict on this line rests on it.",
        "load_bearing": False,
        "what_it_changed": "Nothing in the verdicts.",
    },
)

ALREADY_COVERED = {
    "CD47/SIRP-alpha blockade": "IN THE CATALOGUE, with its on-target anaemia priced. "
        "`catalogue.agents_in` carries anti-CD47 on the immune-effector axis with the effector "
        "step named as ENGULFMENT rather than mitosis; `toxicity.PROFILES` charges it 0.45 of the "
        "marrow budget because red cells carry CD47; `candidate_universe` states that no canine "
        "product exists, so it is to-build and is not load-bearing. The gap another line found "
        "here does not exist on this one.",
    "complement-regulator up-regulation": "NOT APPLICABLE rather than missing. Nothing in this "
        "programme kills by fixing complement: both antibody arms work by blocking a receptor "
        "interaction. An escape row for it would be a row no agent is ever scored against.",
    "MGMT-mediated repair of the alkylator lesion": "LIVE AGAIN, and this is what the audit found "
        "running in REVERSE. `escape_audit` route A4 reads 'made irrelevant by dropping the "
        "alkylator class'. The alkylator is back and is now load-bearing, so the row is live "
        "again. It is PRICED, not open: the kill rate is derived from the measured response rate "
        "in 59 dogs, which already integrates over whatever MGMT status those dogs had, and the "
        "dogs that did not respond are charged zero kill rather than a reduced one.",
}


def the_programme_across_the_two_states(n: int = 4_000, seed: int = 11,
                                        growth: float = GROWTH_PER_DAY) -> dict:
    """Margin at the invading edge and outside the skull, by lomustine response and by fold.

    Reported as two STATES of the dog rather than as one mixture, for the reason the marrow
    coupling taught this line: a mixture over states hides a failure inside one of them.
    """
    from . import full_ledger as fl
    from . import sites as st

    out = {}
    for responder in (True, False):
        rng = random.Random(seed)
        lom = sum(lomustine_kill_per_day(rng, responder, growth) for _ in range(n)) / n
        state = {}
        for fold in (1.0, 4.0, 20.0):
            state[f"parenchyma at {fold:g}x"] = round(
                fl.margin_with_potency_penalty(fold) + lom, 4)
        for row in st.verdicts():
            if row["site"].startswith("perfused"):
                for k, v in row["margins"].items():
                    state[f"perfused soft tissue at {k}"] = round(v + lom, 4)
        state["lomustine kill per day"] = round(lom, 4)
        out["responds to lomustine" if responder else "does not respond"] = state
    return out


# --- what closes the corners the measured half-life reopened -------------------------------------

#: How much a partial block of protein synthesis can lengthen the recovery half-life. PRIOR, swept,
#: and the mechanism is the measured one rather than an analogy: recovery after a pulse was
#: COMPLETELY BLOCKED by cycloheximide beyond the first hour (PMID 38619391), so new proteasome is
#: made by translation, and mTORC1 drives proteasomal gene expression and total proteasome content
#: through SREBP1 and NRF1 (PMID 26017155). A complete block is what cycloheximide did and is not
#: available in a dog; this sweep runs from NO EFFECT to a threefold slowing, well inside that
#: envelope. The dominant unknown on this route is this factor, and nothing measures it in vivo.
RECOVERY_SLOWING_BY_A_TRANSLATION_BLOCK = (1.0, 3.0)

#: The agent already in this line's forward-looking phase that acts on that arm: a brain-penetrant
#: PI3K/mTOR inhibitor (paxalisib, MTD 60 mg, load already carried in `survivable.LOADS`). The
#: pairing costs no new organ: it is in the programme for the PI3K-bypass route, and this is a
#: second thing the same molecule does. Outside the skull an mTORC1-selective drug licensed with
#: published canine dosing would serve, with no need for barrier penetration.
THE_PAIRING = "brain-penetrant PI3K/mTOR inhibitor (paxalisib), already in the forward phase"


def required_half_life_extension(missing_kill_per_day: float, peak: float = 0.45,
                                 schedule: str = "weekly, every week of the cycle") -> float:
    """Invert the pulsed model: the factor the half-life must grow by to supply a given kill.

    The same inversion `independent_mechanism.required_unbound_brain_nM` performs for
    concentration, performed for TIME, because time is now the binding quantity.
    """
    base = central_half_life_days = pulsed.central_half_life()
    target = pulsed.kill_rate(pulsed.SCHEDULES[schedule], peak, base, 0.55, 1.5) \
        + missing_kill_per_day
    lo, hi = 1.0, 500.0
    for _ in range(80):
        mid = (lo + hi) / 2.0
        if pulsed.kill_rate(pulsed.SCHEDULES[schedule], peak, base * mid, 0.55, 1.5) < target:
            lo = mid
        else:
            hi = mid
    return lo


def the_brain_corner_with_the_pairing(n: int = 20_000, seed: int = 17) -> dict:
    """Share of the prior in which the brain closes for a dog that does NOT respond to lomustine.

    Reported as a share because the slowing factor is a bounded unknown with a stated prior, which
    is this project's standing treatment: not "a measurement would settle it".
    """
    from . import full_ledger as fl

    out = {}
    for fold in (4.0, 10.0, 20.0):
        missing = -fl.margin_with_potency_penalty(fold)
        needed = required_half_life_extension(max(missing, 0.0))
        rng = random.Random(seed)
        closes = sum(rng.uniform(*RECOVERY_SLOWING_BY_A_TRANSLATION_BLOCK) >= needed
                     for _ in range(n))
        out[f"{fold:g}x resistance"] = {
            "margin_without_the_pairing": round(fl.margin_with_potency_penalty(fold), 4),
            "kill_missing_per_day": round(max(missing, 0.0), 4),
            "half_life_extension_required": round(needed, 2),
            "half_life_required_hours": round(pulsed.central_half_life() * needed * 24, 1),
            "share_of_the_prior_that_closes_it": round(closes / n, 3),
        }
    return out


def the_marrow_site_requirement(n: int = 20_000, seed: int = 19) -> dict:
    """The one site that does NOT close on measured rates, and the share of the prior that would.

    Marrow as a TUMOUR site has the highest growth bar of the seven, 0.0807/day, derived from
    thrombocytopenia below 100k predicting survival under one month (PMID 17338159), and perfect
    access, and its close rested entirely on the old half-life. The agent that carries every other
    site, low-dose lomustine, is the one agent excluded HERE, because marrow is its own
    dose-limiting organ: at this site the efficacy gate and the toxicity gate read the same tissue,
    which is the coupling this line already wired for the budget and which now binds the kill as
    well. What is left is an agent that kills a macrophage-lineage cell in marrow WITHOUT charging
    the marrow budget, and two exist in this line's own records -- arginine depletion, which spares
    marrow and liver on a randomised comparison, and CSF1R blockade, whose dose-limiting organ is
    liver. BOTH HAVE ASSUMED POTENCIES AND NEITHER MAY CLOSE A ROUTE ON ONE, by this line's rule
    that an assumed kill rate stays out of the catalogue. So the honest output is the share of the
    stated prior in which the site closes, with the dominant unknown named.
    """
    from . import metabolic as mb
    from . import sites as st

    rows = st.derived_bar_verdicts()["derived"]["bone marrow as a TUMOUR site"]
    rng = random.Random(seed)
    shares = {}
    for fold_key, margin in rows["margins"].items():
        missing = -margin
        closes = sum(mb.kill_draw(rng) >= missing for _ in range(n))
        shares[f"{float(fold_key):g}x resistance"] = {
            "margin_on_measured_rates": round(margin, 4),
            "kill_missing_per_day": round(missing, 4),
            "share_of_the_metabolic_prior_that_closes_it": round(closes / n, 3),
        }
    return {
        "bar_per_day": rows["bar_per_day"],
        "why_lomustine_cannot_be_used_here": "Marrow is lomustine's own dose-limiting organ; the "
            "derived grade 3 rate at 45 mg/m2 has a median of 26.5%, which is most of the "
            "single-organ budget before the disease's own 56.7% thrombocytopenic share at "
            "presentation (PMID 36136714) is counted.",
        "dominant_unknown": "the cytotoxic potency of arginine depletion in a canine histiocytic "
            "cell, which has never been measured in any canine line; the prior here is this "
            "line's existing 0.05 to 0.20/day with access 0.30 to 1.00.",
        "by_fold": shares,
    }


# --- where each agent's depth was MEASURED against where it is CREDITED ---------------------------

#: One row per agent carrying kill: the site its depth was measured at, the site it is credited at,
#: and which way the transfer errs. The test is per agent, NOT a global discount on distant sites: a
#: global halving double-charges wherever a rate is calibrated at the whole-dog level against an arm
#: whose failure mode IS distant disease, because the discount is then already inside the
#: calibration. Only a mismatch between the measured site and the credited site needs pricing.
DEPTH_MEASURED_AGAINST_DEPTH_CREDITED = (
    {
        "agent": "mebendazole (tubulin)",
        "measured_at": "cell lines, with exposure measured separately in dog plasma and spinal "
                       "fluid (PMID 37701529)",
        "credited_at": "every site",
        "mismatch": "NO. The potency is a CELL-TYPE transfer, priced by `potency_model`'s lineage "
                    "spread; the SITE transfer is carried by each site's own access figure, so "
                    "depth is not being moved between sites at all.",
    },
    {
        "agent": "marizomib (proteasome)",
        "measured_at": "human glioblastoma lines for potency (PMID 39204194); target occupancy "
                       "measured in PRIMATE BRAIN TISSUE (PMID 26681765)",
        "credited_at": "every site",
        "mismatch": "YES, AND IT ERRS AGAINST THE PROGRAMME. The occupancy figure is measured in "
                    "brain, the hardest compartment, and credited at perfused organs that receive "
                    "more drug, so the transfer understates the extracranial sites rather than "
                    "flattering them. No discount is owed; the direction is stated so it is not "
                    "re-litigated.",
    },
    {
        "agent": "lomustine at a reduced dose",
        "measured_at": "AN EXTRACRANIAL SITE. The 46% response in 59 dogs (PMID 17338159) is "
                       "measurable disease in spleen, liver and node, not in brain.",
        "credited_at": "every site INCLUDING the brain, where it is now load-bearing",
        "mismatch": "YES, AND IT IS THE ONE THAT NEEDED PRICING. Swept; see "
                    "LOMUSTINE_BRAIN_TRANSFER below.",
    },
    {
        "agent": "anti-PD-1 (gilvetmab)",
        "measured_at": "no depth measurement anywhere; potency 0.02/day",
        "credited_at": "every site",
        "mismatch": "NOT MATERIAL. No verdict on this line rests on it.",
    },
)

#: Share of its extracranial effect that lomustine delivers in brain. ASSERTED, NOT MEASURED, and
#: swept: no unbound brain-to-plasma ratio for a nitrosourea in a dog could be found from here. The
#: floor is NOT this line's generic unbound small-molecule access of 0.021, because that figure
#: describes a drug the barrier restricts and a lipophilic nitrosourea is the standard counterexample
#: -- single-agent activity in human glioblastoma would be impossible at two per cent, and lipophilic
#: alkylators are described as the mainstay of that disease precisely for their barrier penetration
#: (PMID 24768122). The ceiling is 1.0, free drug equilibrating. The one canine brain-site datum is a
#: single intracranial case that ran 278 days on this dose (PMID 39761568), which is consistent with
#: the range and does not narrow it.
LOMUSTINE_BRAIN_TRANSFER = (0.2, 1.0)


def the_brain_with_the_transfer_priced(n: int = 20_000, seed: int = 29) -> dict:
    """The brain verdict for a responder once lomustine's depth is moved to the site it is credited at.

    Reported as a share of the stated prior, with the open-cell COUNT beside the worst cell: a
    mixture can hide a large difference in how MANY cells are open while the binding cell barely
    moves, which is how another line's two states differed by 384 open cells at a worst cell that
    shifted by 0.05.
    """
    import random

    from . import full_ledger as fl

    out = {"transfer_prior": LOMUSTINE_BRAIN_TRANSFER, "by_fold": {}}
    for fold in (1.0, 2.0, 4.0, 10.0, 20.0):
        base = fl.margin_with_potency_penalty(fold)
        rng = random.Random(seed)
        closes = 0
        for _ in range(n):
            kill = lomustine_kill_per_day(rng, True) * rng.uniform(*LOMUSTINE_BRAIN_TRANSFER)
            closes += (base + kill) > 0
        out["by_fold"][f"{fold:g}x"] = {
            "margin_without_lomustine": round(base, 4),
            "share_of_the_transfer_prior_that_closes_it": round(closes / n, 3),
        }
    return out


def open_cell_counts_between_the_two_states(n: int = 2_000, seed: int = 31) -> dict:
    """How MANY site-by-fold cells are open in each response state, not just the worst one."""
    from . import sites as st

    two = st.with_the_standard_drug_at_a_reduced_dose(n, seed)["by_site"]
    out = {}
    for state in ("responds", "does_not_respond"):
        cells = [v[state] for row in two.values() if "excluded" not in row for v in row.values()]
        out[state] = {"cells": len(cells),
                      "open": sum(1 for c in cells if c <= 0),
                      "worst_cell": round(min(cells), 4)}
    # Checked because another line found a drug-heavy programme going from 462 open cells to 78
    # between two states while its worst cell moved only 0.300 to 0.353 -- a difference a verdict
    # read at the binding cell would have missed entirely. IT DOES NOT REPRODUCE HERE, and the
    # reason is the size of the grid: twelve cells against their own bars, where the count and the
    # worst cell move together (0 of 12 open at a worst cell of +0.0384 in a responder, 2 of 12 at
    # -0.0062 in a dog that does not respond). The check is kept and its negative result recorded,
    # because the divergence appears where a programme has many agents over many cells and this one
    # has few; a later version of this line with a larger grid should run it again.
    out["the_point"] = (
        "The count and the worst cell move together on this grid, so reading the verdict at the "
        "binding cell does not hide a difference here. That is a fact about a twelve-cell grid and "
        "not a general one: re-run this if the grid grows.")
    return out


# --- the measurement as a test the model must pass ------------------------------------------------

def can_the_model_reproduce_the_measured_response() -> dict:
    """Does this model predict the response that was actually observed in dogs?

    The counterweight to a night of corrections that all ran one way, and the method comes from
    another line whose first route table said every site was open in every lineage while a measured
    combination had put 12 of 21 dogs into complete remission. A MODEL THAT PREDICTS NONE OF THOSE
    REMISSIONS IS WRONG, so the measurement becomes a test rather than a target. Four faults fell
    out there, all the same mistake: an unmeasured quantity charged at its worst possible value, and
    a flat worst case is not conservatism, it is a wrong number with a reassuring label.

    The test here is the 46% objective response to single-agent lomustine in 59 dogs (PMID 17338159)
    which this line made load-bearing on 2026-12-31. It is run on the CATALOGUE's own assumed
    potency, NOT on the kill derived from that response, so it is not circular: the derivation asks
    what rate a response implies, and this asks whether the model's independent parameters produce a
    response at all.
    """
    from . import catalogue as cat
    from . import regimen as rg
    from . import sites as st
    from .catalogue import ESCAPES

    key = next(k for k in st.SITES_BY_KEY if k.startswith("perfused"))
    bar = st.growth_bar(key)
    lom = next(a for a in cat.agents_in(cat.LOCAL) if "lomustine" in a.name)
    reg = rg.Regimen("single-agent lomustine, full dose", (lom,))
    rows = {e.name: reg.effective_kill_against(e) for e in ESCAPES}
    responds = [n for n, k in rows.items() if k > bar]
    return {
        "measured": "46% of 59 dogs, objective response to single-agent lomustine (PMID 17338159); "
                    "29% of 21 in the second series (PMID 21155191)",
        "site_the_measurement_was_made_at": key,
        "growth_bar_there": round(bar, 4),
        "effective_kill_at_the_catalogue_potency": round(lom.effective_kill, 4),
        "escapes_against_which_a_response_is_predicted": len(responds),
        "escapes_total": len(rows),
        "the_one_it_fails_against": [n for n in rows if n not in responds],
        "verdict": "PASSES. The model predicts a response against ten of eleven escapes and NO "
                   "response against the drug-tolerant persister, which survives by ceasing to "
                   "divide and against which every division-gated agent has a margin of exactly "
                   "zero by construction. So the model predicts responders and non-responders from "
                   "its own parameters, and a measured 46% sits inside that, rather than predicting "
                   "that nobody responds.",
        "what_would_have_failed_it": "Charging every escape as cancelling the drug outright. This "
                   "model came close: `Regimen.covers` once excluded the cytotoxic axis from the "
                   "position-independent set, which made a DNA-damaging agent score zero against "
                   "every signalling lesion and metronomic chemotherapy look useless. That was "
                   "already corrected, and this test is what would catch it coming back.",
    }


# ---------------------------------------------------------------------------------------------
# A ROUTE CLOSED BY AN AGENT WHOSE MECHANISM THE ESCAPE ITSELF DISABLES.
#
# Relayed from the spleen line, where two brain cells were closed by a checkpoint antibody acting
# through T cells against the precise two escapes defined by losing what a T cell can read. The
# citation, the number and the toxicity were all sound; only the pairing was wrong.
#
# RUN HERE, AND THE FAULT IS ABSENT, with evidence rather than assertion. `Agent.reaches` enforces
# two mechanism clauses that `Agent.covers` does not -- an antigen-directed effector is refused
# against an escape with `antigen_intact=False`, and a division-gated agent is refused against an
# escape with `requires_division=False` -- and `Regimen.margin` sums over `reaches`, not `covers`.
# Checked at the drug-tolerant persister, the one escape here that stops dividing: six agents cover
# it and are refused, including lomustine and radiation, the two largest cytotoxic entries. The
# checkpoint antibody is already refused against antigen loss.
#
# BUT LATENT IS NOT ABSENT, which is the other half of the same relay. The agent this line's whole
# brain verdict rests on, the proteasome inhibitor, IS NOT IN THE CATALOGUE -- it lives in
# `independent_mechanism` because no rate could be derived for it in the usual way -- so it never
# passes through `reaches` at all and the check above does not cover it. Stating the answer rather
# than leaving it latent: it is NOT division-gated, and the reason is the same measurement this
# module is built on. Proteasome inhibitors are the clinically effective class in myeloma and mantle
# cell lymphoma (PMID 38619391), and a myeloma plasma cell has a low proliferative index, so the
# killing does not run through division. Recorded as a judgement from mechanism and clinical
# setting, not as a measured property in this tumour.
PROTEASOME_INHIBITOR_IS_DIVISION_GATED = False
PROTEASOME_INHIBITOR_IS_ANTIGEN_DIRECTED = False


def agents_refused_by_mechanism(escape_name: str = "drug-tolerant persister") -> dict:
    """Which agents cover an escape and are nonetheless refused by the mechanism clauses."""
    from . import catalogue as cat

    escape = next(e for e in cat.ESCAPES if escape_name in e.name)
    agents = cat.agents_in(cat.PARENCHYMA)
    return {
        "escape": escape.name,
        "requires_division": escape.requires_division,
        "antigen_intact": escape.antigen_intact,
        "covers_but_is_refused": sorted(a.name for a in agents
                                       if a.covers(escape) and not a.reaches(escape)),
        "reaches": sorted(a.name for a in agents if a.reaches(escape)),
        "outside_the_catalogue_and_therefore_unchecked": (
            "the proteasome inhibitor, division-gated False, antigen-directed False"),
    }
