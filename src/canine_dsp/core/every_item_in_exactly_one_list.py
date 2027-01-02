"""EVERY ITEM CREDITED WITH A KILL MUST APPEAR IN EXACTLY ONE LIST.

From the spleen line: A CHARGE REACHES ZERO WITH NOBODY DECIDING IT WHEN AN ITEM SITS IN NEITHER THE
DRUG LIST NOR THE EXCLUSION LIST. Two of its procedures went unpriced that way, and it caught itself
adding a drug during a repair and never pricing it. This programme has surgery, radiation,
anaesthetics, a focused-ultrasound route, an intrathecal bolus and now a graft, so the check is owed.

WHAT IT FOUND HERE: RADIATION. It carries the LARGEST single kill in the catalogue, 0.0173/day, and:
 * its MORTALITY is charged, in `net_survival.PROGRAMME_OF_RECORD`, as a radiation course plus ten
   per-fraction anaesthetic episodes;
 * its TOXICITY is priced at 0.80 on normal-brain tolerance and 0.55 on the seizure axis, MEASURED
   IN DOGS -- but only in `toxicity.PROFILES`, the table no current verdict reads;
 * it appears in NO phase of `survivable.LOADS`, the table the live gate does read, and on no
   exclusion list of that gate.
So the live gate charges radiation NOTHING, and nobody decided that. Worse, the old durability layer
had decided the opposite and recorded why: offered to its gate with everything else, radiation was
REJECTED because brain irradiation and osmotic barrier opening both load the seizure axis, taking it
to 1.15 and oversubscribing it, against 0.60 without. That is a measured canine figure and a real
rejection, and it did not travel to the live gate.

IT IS LATENT, NOT LOAD-BEARING, AND THE DIFFERENCE IS STATED RATHER THAN ASSUMED. `sites.site_kill`
sums the proteasome inhibitor and mebendazole only, so radiation's 0.0173/day reaches no current
margin; the catalogue's `agents_in` is read by the escape-coverage machinery, not by the verdicts.
But latent is not absent: the moment radiation enters a phase, the gate would credit the programme
with a radiation course it charges nothing for.

WHAT IS NOT DONE HERE, deliberately. No rate is invented for radiation in the live table. Its figure
there is an ordinal budget fraction, which the audit grades as a judgement, and back-converting a
judgement into an event rate would manufacture a measurement. What is needed is a published grade 3+
rate for canine brain irradiation on the normal-brain and seizure axes; another line reports six
canine series over 126 dogs, which is where to look. Until then radiation sits on the EXCLUDED list
with that reason, and the suite fails if it is ever given a kill in a phase without a load.
"""

from __future__ import annotations

from . import catalogue as cat
from . import net_survival as ns
from . import survivable as sv

#: Items credited with a kill that are deliberately NOT charged on the live toxicity gate, each with
#: the reason and where the charge does sit. An item may be here OR in `survivable.LOADS`, never
#: both and never neither.
EXCLUDED_FROM_THE_LIVE_TOXICITY_GATE: dict[str, str] = {
    "radiation":
        "IN THE MORTALITY LEDGER, NOT THE TOXICITY ONE, and that is a gap rather than a decision. "
        "Its measured canine toxicity (0.80 normal-brain tolerance, 0.55 seizure axis) is priced "
        "only in toxicity.PROFILES, which no current verdict reads, and the old durability layer "
        "REJECTED it for taking the seizure axis to 1.15 against 0.60 without. It reaches no "
        "current margin because sites.site_kill sums two agents and radiation is not one of them. "
        "No rate is invented: an ordinal budget fraction cannot be back-converted into an event "
        "rate. ASKED AND ANSWERED 2026-12-31: another line's six canine radiation series are ALL "
        "PELVIC -- bladder and urethra late effects, incontinence and stricture, over 126 dogs -- "
        "and a late effect is organ-specific by definition, so none of it transfers to a "
        "normal-brain or seizure axis. Sending a pelvic incontinence rate for a seizure axis would "
        "be the borrowed-cohort fault. WHAT TRANSFERS IS THE METHOD: read late harm from the DOSE "
        "through a dose-response across this line's own brain series rather than charging a class "
        "figure, make the LIVE gate read it, and recheck the 1.15 seizure figure AT THE DOSE "
        "ACTUALLY PROPOSED, since that line's own exclusion turned out to have costed several "
        "courses at once. Until that derivation exists the exclusion stands with this reason.",
    "CD204 cell therapy":
        "DOES NOT EXIST FOR DOGS, and the buildable screen showed it cannot lift the route the gate "
        "reads, since any construct is antigen-directed by construction. Not in any phase.",
    "intrathecal sustained release":
        "THE FORMULATION DOES NOT EXIST -- DepoCyt was discontinued in 2017. Its successor on this "
        "line is the intrathecal BOLUS, whose cost is six anaesthetic episodes in the mortality "
        "ledger and a complication rate on the toxicity budget, not a drug load.",
    "trametinib (MEK)": "In survivable.LOADS under its dose, 'trametinib 0.5 mg/m2/day'.",
    "lomustine (nitrosourea)":
        "In the model as the REDUCED dose, whose marrow load is derived in derived_rates; the "
        "catalogue entry is the full-dose class member and is not in a phase.",
    "liposomal clodronate": "In survivable.LOADS, at the budget ceiling for want of an anchor.",
    "anti-PD-1 (gilvetmab)": "In survivable.LOADS, measured in 51 dogs.",
    "ERK inhibitor": "No product; never in a phase. Placeholder for the axis.",
    "PI3K/AKT inhibitor": "In the model as paxalisib or duvelisib, both in survivable.LOADS.",
    "CSF1R inhibitor": "Dropped on the lineage-escape route; never in a phase.",
    "parthenolide / DMAPT (NF-kB)": "Never in a phase; the NF-kB axis closes without it.",
    "sulfasalazine (system xc-)": "Never in a phase; assumed potency, flagged.",
    "hydroxychloroquine (autophagy)": "Dropped (report 0, autophagy route closes elsewhere).",
    "lipophilic statin (mevalonate)": "Never in a phase.",
    "anti-CD47": "No canine product exists; not in a phase.",
}

#: Procedures credited with no kill but with a cost, each charged in the mortality ledger.
PROCEDURES_IN_THE_MORTALITY_LEDGER = tuple(e.name for e in ns.PROGRAMME_OF_RECORD)


def _in_a_phase(name: str) -> bool:
    return any(name == a for phase in sv.PHASES.values() for a in phase)


def audit() -> dict:
    """Every agent with a kill, and which single list it is on."""
    charged, excluded, in_neither, in_both = [], [], [], []
    for a in cat.agents_in(cat.PARENCHYMA):
        on_gate = a.name in sv.LOADS
        on_excluded = a.name in EXCLUDED_FROM_THE_LIVE_TOXICITY_GATE
        if on_gate and on_excluded and not EXCLUDED_FROM_THE_LIVE_TOXICITY_GATE[a.name].startswith(
                "In survivable.LOADS"):
            in_both.append(a.name)
        elif on_gate:
            charged.append(a.name)
        elif on_excluded:
            excluded.append(a.name)
        else:
            in_neither.append(a.name)
    return {
        "charged_on_the_live_gate": sorted(charged),
        "excluded_with_a_reason": sorted(excluded),
        "IN_NEITHER_LIST": sorted(in_neither),
        "in_both_without_a_pointer": sorted(in_both),
        "procedures_in_the_mortality_ledger": PROCEDURES_IN_THE_MORTALITY_LEDGER,
        "radiation_is_in_a_phase": _in_a_phase("radiation"),
        **_the_aiding_agents_audited(),
        **_the_reporting_gate_audited(), **_the_deposited_data_check_audited(),
    }


#: Aiding agents contribute no kill, so they appear in NEITHER of the two lists above by
#: construction -- and that is exactly how a whole catalogue of them sat outside the computation for
#: as long as it did. An agent with no kill still has a HARM, so the audit owes the same
#: in-exactly-one-list question about the charge rather than about the kill.
def _the_aiding_agents_audited() -> dict:
    from . import the_verdicts_as_theorems as thm
    scored = thm.the_aiding_agent_catalogue_read_by_the_computation()
    options = scored["the_options_scored_against_this_rows_requirement"]
    charged, uncharged = [], []
    for name, entry in options.items():
        if entry["multiplier"] is None:
            continue
        # An option is charged where this line already prices what it costs: a procedure through the
        # anaesthetic count, an implant at implantation. A co-dosed drug is priced nowhere.
        if "inhibitor co-dose" in name:
            uncharged.append(name)
        else:
            charged.append(name)
    return {
        "aiding_agents_now_read_by_the_computation": sorted(options),
        "aiding_agents_whose_cost_this_line_prices": sorted(charged),
        "AIDING_AGENTS_CHARGED_NOWHERE": sorted(uncharged),
        "why_they_were_in_neither_kill_list": (
            "They contribute no kill, so the two lists above cannot hold them by construction. THAT "
            "IS HOW A SCORED CATALOGUE STAYED OUTSIDE EVERY VERDICT: an audit that asks which kill "
            "list an agent is on cannot see an agent that does not kill. The question it owes is "
            "about the CHARGE."),
    }


def _the_deposited_data_check_audited() -> dict:
    """Relayed from the spleen line, which lost a figure to the wrong column of a public dataset.

    Wired into the audit rather than declared a test-only analysis, because a check that nothing in
    the computation path reads is the defect this repository has found three times already.
    """
    from . import before_it_is_reported as bir

    out = bir.the_deposited_data_check_run_over_the_passing_figures()
    return {
        "EVERY_PASSING_FIGURE_IS_COVERED_BY_THE_DEPOSITED_DATA_CHECK":
            out["every_passing_figure_is_covered"],
        "figures_checked_for_deposited_per_case_data": out["number_checked"],
        "FIGURES_WHERE_A_DEPOSIT_WAS_FOUND": out["figures_where_a_deposit_was_found"],
        "AND_IT_IS_SWEPT_RATHER_THAN_CLEARED": out["WHAT_IT_CANNOT_DO"],
    }


def _the_reporting_gate_audited() -> dict:
    """The audit reads the gate, so a provisional figure cannot reach a verdict unnoticed."""
    from . import before_it_is_reported as bir

    out = bir.the_gate_run_over_everything_standing()
    order = bir.the_order_of_work_checked()
    provisional = out["*** PROVISIONAL, WITH WHAT IS MISSING ***"]
    return {
        "figures_registered_with_a_provenance_record": len(bir.THE_FIGURES_REPORTED_TONIGHT),
        "figures_that_may_be_reported_as_results": sorted(out["may_be_reported_as_a_result"]),
        "FIGURES_THAT_ARE_PROVISIONAL": {k: list(v) for k, v in provisional.items()},
        "CONCLUSIONS_WHOSE_INPUTS_WERE_NOT_AUDITED_FIRST":
            sorted(order["*** WHICH FAILED AND WHAT IT COST ***"]),
        "papers_carrying_a_published_correction":
            sorted(order["papers_carrying_a_published_correction"]),
        "why_the_audit_reads_this": (
            "An audit that checks whether caveats are RECORDED finds every record honest. This one "
            "asks whether a figure short of the gate is carrying a verdict, which is the question "
            "that catches a withdrawal before it is reported rather than after."),
    }
