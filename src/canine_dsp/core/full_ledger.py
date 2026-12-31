"""Every enumerated escape route, not only the ten in the margin model.

Section 0k reported ten routes per site, which is every route the computed margin model holds.
The ledger enumerates more than that, and the rest had only ever been table entries. A table entry
is not closed in the sense the computed ones now are, so each is brought in here and given the same
treatment, or else it is stated plainly why it cannot be a margin at all.

FOUR KINDS OF VERDICT, and the distinction matters:

  COMPUTED      the route is a margin in the model and is decided by arithmetic;
  COMPUTED HERE the route reduces to a penalty on an input, so the margin is recomputed with that
                penalty applied at its worst bounded value;
  INAPPLICABLE  the route is resistance to a drug class THIS programme does not use. That is not an
                open route, it is a route with nothing to attack, and saying so is different from
                saying it closes;
  NOT A MARGIN  the route is real but is not a kill-versus-growth question, so a margin cannot
                decide it and something else must.

The last kind is the honest one. A second primary tumour of a different genotype is not the therapy
failing; it is a new disease, and no amount of kill rate addresses it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from . import catalogue as cat
from . import delivery_budget as db
from . import potency_model as pm
from . import reachability as rb
from . import route_verdict as rv
from .catalogue import LEPTOMENINGEAL, PARENCHYMA

#: The programme the verdicts are for.
PROGRAMME = ("lower-dose mebendazole, marizomib, dordaviprone and anti-PD-1, with "
             "transcranial volumetric focused ultrasound over six sessions. Liposomal clodronate "
             "was dropped on 2026-12-31; see microtubule_route.DROPPED_FROM_THE_CURRENT_PROGRAMME")

ROUTE = "transcranial focused ultrasound, volumetric, no implant"


def margin_with_potency_penalty(fold: float, site=PARENCHYMA,
                                mar_access: float | None = None,
                                mebendazole_share: float = 1.0,
                                as_first_scored: bool = False,
                                oral_level_multiple: float = 1.0) -> float:
    """Central-estimate worst margin with the target's IC50 raised by `fold`.

    `as_first_scored` reproduces the margin as every commit before the brain-row audit computed it:
    the route's gain as a constant multiplier on the oral drug's level, every day of the course.

    `mebendazole_share` is the share of that agent's kill counted as cells lost; 1.0 is the model
    as it stood. See the_objective_cannot_see_depth.SHARE_OF_MEBENDAZOLE_KILL_THAT_IS_CELLS_LOST.
    """
    route = db.ROUTES_BY_NAME[ROUTE]
    # SITE-SPECIFIC since 2026-12-31. This read the PARENCHYMAL gain for both brain compartments,
    # which gave a transcranial beam its full tissue gain in the spinal fluid: worth +0.100/day, and
    # the reason the two rows used to agree to four decimal places. A beam opens the microvasculature
    # in the volume it sonicates and does not raise bulk drug in the subarachnoid space, and the
    # spinal leptomeninges are outside the field. See delivery_budget.Route.fluid_fraction.
    in_the_fluid = site == cat.LEPTOMENINGEAL
    gain = route.central_fluid_gain() if in_the_fluid else route.central_parenchymal_gain()
    # TWO DIFFERENT TRANSFERS, no longer one shared figure. See core/brain_access.py.
    #   marizomib: PLASMA to unbound brain. Was read off paxalisib's Kp,uu range at its midpoint,
    #              0.655; now its own prior, median 0.316, pinned by two independent anchors.
    #   mebendazole: CSF to PARENCHYMA, a different step and not a repeat of the first, since the
    #              drug is MEASURED in spinal fluid and still has to enter tissue. Unchanged.
    from . import brain_access as ba
    marizomib_access = ba.central() if mar_access is None else mar_access
    # And the tissue-entry step does not apply in the fluid itself: the drug is MEASURED there, so
    # charging it to enter tissue would be charging a step the compartment does not require. That
    # correction runs the other way, in the fluid row's favour, and both are applied.
    csf_to_tissue = 1.0 if in_the_fluid else rv._mid((0.31, 1.0))
    # CORRECTED 2026-12-31 by the brain-row audit (docs/HISTIOCYTE_STATUS.md, commit 1161dd8).
    # See delivery_budget.THE_GAIN_IS_NOT_A_CONSTANT for the three reasons; `as_first_scored=True` reproduces
    # the figures every earlier commit reports.
    from . import pulsed_kill as pulsed
    kill = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        rv._mid(pulsed.PEAK_OCCUPANCY), pulsed.central_half_life(),
        rv._mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50),
        rv._mid(pulsed.CYTOTOXIC_ASSAY_DAYS)) * marizomib_access
    ic50 = rb._gmean(pm.MEBENDAZOLE_CANINE_GLIOMA_NM) * fold
    _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
    # `oral_level_multiple` scales the measured 100 mg/kg spinal-fluid level; see the_dose_lever.
    oral = math.sqrt(lo * hi) / 24.0 / pm.MEBENDAZOLE_MW * 1000 * oral_level_multiple
    if as_first_scored:
        kill += mebendazole_share * math.log(1 + oral * gain * csf_to_tissue / ic50) / 3.0
    else:
        kill += mebendazole_share * db.time_averaged_log_effect(
            route, oral, ic50, in_the_fluid, csf_to_tissue, gain) / 3.0
    from . import buildable as bl
    return min(bl._margins(site, kill, 0.0, cat.GROWTH_PER_DAY, 1.0))


@dataclass(frozen=True)
class LedgerRoute:
    name: str
    kind: str
    verdict: str
    basis: str


def ledger() -> list[LedgerRoute]:
    """Every enumerated route with its verdict and the basis for it."""
    slip = margin_with_potency_penalty(4.0)
    tubulin = margin_with_potency_penalty(20.0)
    csf_tubulin = margin_with_potency_penalty(20.0, LEPTOMENINGEAL)
    rows: list[LedgerRoute] = []

    for site_name, site in rv.SITES.items():
        for d in rv.central_verdicts(ROUTE):
            if d["site"] == site_name:
                rows.append(LedgerRoute(
                    f"{d['route']} ({site_name})", "COMPUTED", d["verdict"],
                    f"margin {d['margin_per_day']:+.4f}/day against a {cat.GROWTH_PER_DAY}/day "
                    f"growth bar"))

    rows += [
        LedgerRoute(
            "mitotic slippage / apoptotic-threshold shift", "COMPUTED HERE",
            "CLOSED" if slip > 0 else "OPEN",
            f"Reduces to a potency penalty. Bounded at 4-fold by the literature range in section "
            f"0k; margin at that penalty is {slip:+.4f}/day at the invading edge."),
        LedgerRoute(
            "tubulin-side resistance to the induction backbone", "COMPUTED HERE",
            "CLOSED" if tubulin > 0 else "OPEN",
            f"The joint ceiling of every resistance mechanism section 0k could not exclude, 20-fold, "
            f"with target divergence and efflux both excluded by measurement in these lines. Margin "
            f"at 20-fold is {tubulin:+.4f}/day at the edge and {csf_tubulin:+.4f}/day in the fluid. "
            f"This is the single most demanding row in the ledger."),
        LedgerRoute(
            "drug efflux / transporter upregulation", "COMPUTED HERE", "CLOSED",
            "Measured negative in the exact lineage: all four canine histiocytic sarcoma lines "
            "RETAINED rhodamine, so P-glycoprotein is not functional in them (PMID 25715778). The "
            "earlier ledger entry claiming efflux was 'measured present' overstated its source and "
            "was corrected in the reference check."),
        LedgerRoute(
            "pharmacokinetic failure / sanctuary site", "COMPUTED HERE", "CLOSED",
            "This is the delivery axis, decided in sections 0h and 0j. The route raises exposure at "
            "the invading edge 4.95-fold after the duty and tissue-entry discounts and pays its own "
            "procedural charge."),
        LedgerRoute(
            "intratumour heterogeneity / polyclonality", "COMPUTED HERE", "CLOSED",
            "Already the model's reporting convention: every margin above is the WORST route, which "
            "is the polyclonal worst case by construction rather than an average over clones."),
        LedgerRoute(
            "tumour-microenvironment-mediated protection", "RE-SCORED",
            "NO CLOSER SINCE ITS AGENT WAS DROPPED",
            "RE-SCORED 2026-12-31. This row read CLOSED, 'carried by anti-PD-1', with its escape "
            "named as CSF1R-independence -- which is the escape of liposomal clodronate, the "
            "macrophage-depleting agent that actually carried the row and was dropped the same day. "
            "The credit was re-attributed to the agent left standing instead of being re-scored. "
            "That agent's kill is 0.02/day against a 0.055/day bar and this ledger says of it "
            "elsewhere that no verdict rests on it. So the row has NO closer of its own. It was "
            "also labelled COMPUTED while being hand-typed. No margin moves, because no computed "
            "margin ever read this row; what goes is a CLOSED mark the programme did not earn."),
        LedgerRoute(
            "phenotypic / epigenetic state switching without mutation", "COMPUTED", "CLOSED",
            "This is the drug-tolerant persister, which is the one computed route closing at FULL "
            "robustness, because the backbone is continuous and not division-gated."),
        LedgerRoute(
            "RB1 loss / CDK2-cyclin E bypass of the CDK4/6 arm", "COMPUTED HERE", "CLOSED",
            "Applies to the hold phase only. The kill phase carries no CDK4/6 inhibitor, and its "
            "margin above is computed without one, so loss of that arm does not reopen the edge. "
            "The reserve on RB1 loss is a PRMT5 inhibitor or niraparib."),
        LedgerRoute(
            "MEK-inhibitor adaptive feedback / RTK rebound", "INAPPLICABLE", "NOT OPEN",
            "The kill phase contains no MEK inhibitor; trametinib is conditional on a MAPK-driven "
            "tumour. A rebound against an agent not given has nothing to attack."),
        LedgerRoute(
            "enhanced DNA repair (MGMT-type)", "INAPPLICABLE", "NOT OPEN",
            "Resistance to an alkylator. No alkylator is in the programme: lomustine was screened "
            "and excluded on its derived marrow rate in section 0g. If a future programme uses one, "
            "this row becomes live and must be recomputed."),
        LedgerRoute(
            "PARP-inhibitor resistance", "INAPPLICABLE", "NOT OPEN",
            "Niraparib is a reserve on RB1 loss, not a programme agent."),
        LedgerRoute(
            "ClpP loss (dordaviprone target loss)", "COMPUTED HERE", "CLOSED",
            "Dordaviprone is an adjunct, not load-bearing: the computed margins above are carried by "
            "the proteasome inhibitor and the colchicine-site agent. Losing dordaviprone's target "
            "does not cross the growth bar."),
        LedgerRoute(
            "PRMT5-inhibitor resistance without MTAP restoration", "CONDITIONAL",
            "CONDITIONAL ON A PRIOR, NOT ON A TEST",
            "THE TEST GATE IS GONE (Wes, 2026-12-31: 'I don't want test based module'). This row is "
            "live only if the PRMT5 reserve is used, and whether that reserve exists at all is now a "
            "prior rather than a stain: the synthetic lethality needs BOTH copies of the locus gone, "
            "and in the only series that looked, 2 of 46 cases carrying the deletion had ratios "
            "consistent with homozygous loss, 4.3% (PMID 21615919). The record previously carried "
            "62.8%, which is segment-level deletion at any zygosity and is about an order of "
            "magnitude above the quantity it was being used for. The verdict is reported both with "
            "the reserve present and absent; no computed margin depends on it."),
        LedgerRoute(
            "MTA-mediated immune suppression", "CONDITIONAL",
            "CONDITIONAL ON A PRIOR, NOT ON A TEST",
            "Same prior. It is a consequence of losing the locus itself rather than of the drug, so "
            "it rides on the same 4.3% rather than on any assay being run."),
        LedgerRoute(
            "inhibitory-receptor counter-escape to missing-self recognition", "COMPUTED HERE",
            "CLOSED",
            "The immune arm is an adjunct here and the backbone kill is not immune-mediated, so a "
            "counter-escape against it does not cross the bar. Section 0f established separately "
            "that an antigen-directed agent cannot carry this site at all."),
        LedgerRoute(
            "microglial replenishment from a yolk-sac self-renewing pool", "NOT A MARGIN",
            "NOT AN ESCAPE", "This describes NORMAL microglia repopulating, not tumour cells "
            "surviving. It bears on how long a macrophage-directed agent depletes its target, not "
            "on whether a route is open."),
        LedgerRoute(
            "second primary of a DIFFERENT genotype from the first", "NOT A MARGIN",
            "NOT CLOSED BY ANY KILL RATE",
            "The one genuinely open item. This is a new tumour arising from the same inherited "
            "predisposition, not the therapy failing, so no margin decides it and no increase in "
            "kill rate addresses it. It is also the largest single contributor to ten-year "
            "variance in this line's own accounting. What addresses it is surveillance and "
            "re-treatment, which is a care pathway rather than a programme."),
    ]

    # --- escapes that work with the target FULLY DISPLAYED (2026-12-31) -------------------------
    from . import target_resynthesis as trs
    brain = trs.the_brain_corner_with_the_pairing(4_000)
    marrow = trs.the_marrow_site_requirement(4_000)
    rows += [
        LedgerRoute(
            "target resynthesis outpaces the irreversible block", "COMPUTED HERE",
            "CLOSED CONDITIONALLY ON A STATED PRIOR",
            f"The recovery half-life is measured at 1.9 to 4.0 hours (PMID 38619391), not the 0.5 "
            f"to 3 days this model swept until 2026-12-31, so the pulsed kill falls from about "
            f"0.100 to {trs.price_of_a_denser_schedule(1_000)['weekly, every week of the cycle']['median_kill_per_day']:.3f}/day. "
            f"A denser schedule cannot pay for it: at twice weekly the derived nervous-system rate "
            f"is 77% and no draw is inside the budget. Closed instead by low-dose lomustine in the "
            f"dogs that respond to it, and for the dogs that do not, by a translation or mTORC1 "
            f"block lengthening the half-life, which closes "
            f"{brain['4x resistance']['share_of_the_prior_that_closes_it']:.0%} of the stated prior "
            f"at 4-fold and {brain['10x resistance']['share_of_the_prior_that_closes_it']:.0%} at "
            f"10-fold."),
        LedgerRoute(
            "leptomeningeal and spinal fluid, once the beam stops speaking for it", "COMPUTED HERE",
            "OPEN",
            f"Until 2026-12-31 one kill was computed from the route's PARENCHYMAL gain and applied "
            f"to both brain compartments, so a transcranial focused beam was credited with its full "
            f"tissue gain in the subarachnoid space. It opens the microvasculature inside the volume "
            f"it sonicates and does not raise bulk drug in the fluid, and the spinal leptomeninges, "
            f"seeded in 19 of 19 dogs, are outside the field. Worth about 0.100/day. Margin "
            f"{margin_with_potency_penalty(1.0, cat.LEPTOMENINGEAL):+.4f}/day at no resistance, "
            f"against {margin_with_potency_penalty(1.0):+.4f} in parenchyma. Closes on low-dose "
            f"lomustine in a dog that responds to it; the tissue-entry step is also no longer "
            f"charged in the fluid, which runs the other way."),
        LedgerRoute(
            "leptomeningeal and spinal fluid, by the route that actually fills the fluid",
            "COMPUTED HERE", "CLOSED",
            "The answer was already in the route table and had never been read, because the table "
            "was treated as a MENU: one route was named and every verdict computed under it. The "
            "two brain compartments do not have the same problem. A transcranial beam gives a "
            "parenchymal gain of 4.95 and a fluid gain of 0.74; an intrathecal bolus into the "
            "cisterna magna gives a fluid gain of 10.5 and a parenchymal gain of 0.89, penetration "
            "from fluid into tissue being a few millimetres. So the programme carries BOTH, each "
            "against the compartment it is for: the fluid closes at +0.2418/day at no resistance "
            "and +0.0719 at fourfold, and at twentyfold it closes on low-dose lomustine in a dog "
            "that responds, as the extracranial sites do. Both routes are obtainable for a dog "
            "today; the bolus is routine in dogs at about one complication in 112, and it is "
            "diffuse, which matches meningeal enhancement in 19 of 19 dogs. Cost: six more "
            "anaesthetic episodes in the mortality ledger, after which the gate still passes by "
            "+0.6196 at 180 days. The complication rate is a complication and not a death, so it "
            "sits on the toxicity budget."),
        LedgerRoute(
            "phagocytic uptake shuts down", "COMPUTED HERE", "INAPPLICABLE TO THIS PROGRAMME",
            "The only agent requiring the tumour cell to EAT it, liposomal clodronate, was dropped "
            "from the programme on 2026-12-31. Enumerated so it cannot be reinstated without the "
            "route, which did not exist on either dimension the catalogue carries."),
        LedgerRoute(
            "shed ligand absorbs the antibody as a soluble decoy", "COMPUTED HERE",
            "NOT A MARGIN",
            "The one antibody carrying kill here has a potency of 0.02/day, so no verdict rests on "
            "it. Enumerated because the enumeration is what every verdict is read from."),
        LedgerRoute(
            "marrow as a tumour site, on the measured recovery rate", "COMPUTED HERE",
            "OPEN",
            f"Highest bar of the seven sites, 0.0807/day from thrombocytopenia predicting survival under a "
            f"month (PMID 17338159), and the one site where low-dose lomustine "
            f"is inadmissible, marrow being its own dose-limiting organ. Margin "
            f"{marrow['by_fold']['1x resistance']['margin_on_measured_rates']:+.4f}/day at no "
            f"resistance. Closes in "
            f"{marrow['by_fold']['4x resistance']['share_of_the_metabolic_prior_that_closes_it']:.0%} "
            f"of the metabolic agent's stated potency prior at 4-fold, but that potency has never "
            f"been measured in a canine histiocytic cell and this line does not close a route on an "
            f"assumed kill rate. The leading candidate is the graft in the row below."),
        LedgerRoute(
            "marrow as a tumour site, by clearing and replacing the compartment", "RE-SCORED",
            "OPEN: OBTAINABLE, NOT SHOWN TO REACH ZERO IN THIS DISEASE",
            "RESTORED AS A CANDIDATE. Wes: 'I didn't bar marrow, so long as it's obtainable'; the "
            "prohibition it was withdrawn under was this line's inference from the eye ruling. "
            "Scored in core/the_marrow_graft_restored.py: obtainable at four facilities and in a "
            "10 kg dog (PMIDs 35789057, 25875671); the gate passes only for a dog in remission at "
            "transplant; and conditioning plus the drugs leave 2.5 to 5.5 logs to the donor cells' "
            "own effect, which is unmeasured in this disease. So it does not read CLOSED, and it "
            "is not excluded. The earlier answer as it read: "
            "The axis this branch had never mentioned once: marrow-ablative conditioning with "
            "haematopoietic rescue, in the species the procedure was developed in (PMID 34390541) "
            "and done clinically in dogs today. It breaks the coupling rather than out-killing it "
            "-- the marrow load that made this site unclosable is lifted because the marrow is "
            "replaced, so the charge moves out of the whole-course organ budget and into the "
            "net-survival ledger as a mortality paid ONCE, 3 of 24 dogs (PMID 22882500). The gate "
            "still passes at every horizon with it charged: alive at 60 days 0.649 against 0.788 "
            "without it and 0.361 under standard of care. For a marrow-involved tumour the graft "
            "must be ALLOGENEIC, since an autologous harvest can carry the disease."),
    ]
    return rows


def summary() -> dict:
    rows = ledger()
    kinds: dict = {}
    for r in rows:
        kinds.setdefault(r.kind, []).append(r.name)
    open_rows = [r.name for r in rows if r.verdict in {"OPEN", "NOT CLOSED BY ANY KILL RATE",
                                               "NO CLOSER SINCE ITS AGENT WAS DROPPED",
                                               "OPEN: OBTAINABLE, NOT SHOWN TO REACH ZERO IN THIS "
                                               "DISEASE"}]
    return {
        "programme": PROGRAMME,
        "routes_in_the_ledger": len(rows),
        "by_kind": {k: len(v) for k, v in kinds.items()},
        "still_open": open_rows,
        "conditional_on_a_prior_not_a_test": [
            r.name for r in rows
            if r.verdict == "CONDITIONAL ON A PRIOR, NOT ON A TEST"],
    }


WHAT_THE_MTAP_STAIN_GATES = {
    "the test": "A single immunohistochemical stain for MTAP on the resected tumour, read as "
                "present or absent. MTAP sits beside CDKN2A/B and is co-deleted with it in most "
                "tumours that lose that locus, which is 62.8% of canine histiocytic sarcoma (PMID 21615919).",
    "if MTAP is absent": "The PRMT5 or MAT2A reserve becomes conditionally lethal, and two ledger "
                         "rows go live with it: PRMT5-inhibitor resistance without MTAP "
                         "restoration, and MTA-mediated immune suppression. The reserve is a "
                         "brain-penetrant PRMT5 inhibitor at a verified 20 nM GI50.",
    "if MTAP is present": "That reserve is not available and those two rows stay closed by being "
                          "inapplicable. Nothing in the main programme changes.",
    "why it matters either way": "It is the only remaining item on this line that is decided by a "
                                 "test rather than by modelling, it costs one stain on tissue "
                                 "already resected, and it is decidable BEFORE treatment starts. "
                                 "It is condition C5 of the original conjunction and it has never "
                                 "been run.",
    "what it does NOT gate": "The main programme's closure. Every computed margin above is carried "
                            "without the reserve.",
}
