"""Closing the marrow site by replacing the marrow, which this line had never examined.

WHY THIS EXISTS

After the proteasome recovery half-life was measured on 2026-12-31, bone marrow as a TUMOUR site was
the one site of the nine left open, and it was open for a structural reason rather than for want of
potency. It has the highest growth bar of the nine (0.0807/day, from thrombocytopenia below 100k
predicting survival under one month, PMID 17338159) and perfect access, and the agent that closes
every other site -- lomustine at a reduced dose -- is inadmissible there, because marrow is its own
dose-limiting organ. At that site the efficacy gate and the toxicity gate read the SAME TISSUE, so
every agent that kills the tumour there spends the budget that keeps the dog alive.

THE AXIS NOBODY LOOKED AT. Another line found that a source cited for one claim can carry an unused
intervention, and the lever it suggested -- re-read your own citations for INTERVENTIONS rather than
for numbers -- points at something this branch has never mentioned once in any module or document:
marrow-ablative conditioning with haematopoietic rescue. The dog is not a speculative species for it.
The dog is the species in which the whole procedure was developed (PMID 34390541), and it is done
clinically in dogs today.

WHY IT BREAKS THE COUPLING, which is the only reason it is worth anything here. Total body irradiation
is antigen-indifferent by physics, reaches marrow at access 1.0 by physics, and is not a proteasome
drug, a tubulin drug or an alkylator, so it is independent of every escape and every resistance fold
this line carries. The point is not that it is a stronger agent. The point is that ITS MARROW
TOXICITY STOPS BEING A CONSTRAINT, because the marrow is then replaced. The charge moves out of the
whole-course organ budget, where it was binding, and into the net-survival ledger as a mortality paid
ONCE -- which is this line's own established distinction: a procedure paid once can carry a mortality
that a per-session one cannot.

WHAT IS MEASURED, IN DOGS

Autologous peripheral-blood CD34+ transplantation after 10 Gy total body irradiation, 24 dogs with
B-cell lymphoma (PMID 22882500): harvest above 2x10^6 CD34+ cells/kg in 23 of 24; engraftment in 21
of 24; 2 of 24 died in hospital and one more died at day 45 of delayed engraftment, so
transplant-related mortality is 3 of 24; median disease-free interval 271 days and overall survival
463 days from transplant; 5 of 15 transplanted before relapse still in remission at a median 524
days. The same group in T-cell disease, 15 dogs (PMID 24467413): engraftment 13 of 15, 2 of 15 died
in hospital, median disease-free interval 184 days and survival 240 days.

THE OBJECTION THAT DECIDES WHICH GRAFT. An autologous graft is the dog's own mobilised cells, and the
disease here is IN THE MARROW, so the harvest can carry tumour with it. That is not a small caveat for
this site specifically: it is the one site where autologous rescue risks re-infusing the thing being
treated. An allogeneic DLA-matched littermate graft avoids it and adds graft-versus-host disease, and
that is exactly the procedure the canine model was built on (PMID 34390541). So for a marrow-involved
tumour the admissible form is the allogeneic one, and the autologous figures above are carried as the
nearest measured denominator rather than as the right one.

WHAT IS NOT CLAIMED. 10 Gy total body irradiation is not a brain treatment: it is far below the dose
this disease needs at an intracranial site, so nothing here touches the parenchymal or leptomeningeal
rows. And the kill is a FINITE ABLATION at one moment, not a rate -- an agent cannot be credited with
a kill for longer than it is given, which another line found over-stating one of its agents elevenfold
on a ten-year horizon. It is charged here as a one-off log-kill inside its own window and nothing
after it.
"""

from __future__ import annotations

from . import net_survival as ns

#: Transplant-related mortality, as its own episode with its own denominator, charged ONCE. The
#: numerator is 3 of 24: two in-hospital deaths and one at day 45 from delayed engraftment
#: (PMID 22882500). The T-cell series gives 2 of 15 in hospital (PMID 24467413), which is the same
#: rate on a smaller denominator, so the larger cohort is used and the smaller is quoted in `why`.
TRANSPLANT_RELATED_MORTALITY = ns.Episode(
    "marrow-ablative conditioning with haematopoietic rescue", 3, 24, times=1,
    conditioning=(1.0, 1.5), paid_by_day=30.0, species="dog", stratified="none",
    why="Charged in full BY DAY 30 although one of the three deaths was on day 45, because two were "
        "in hospital within days and charging the whole episode at the earliest checkpoint is the "
        "conservative reading of this ledger's convention. Charged ONCE, as a procedure, and NOT against the toxicity budget: the marrow load that "
        "made this site unclosable is lifted precisely because the marrow is replaced. The "
        "conditioning range runs UP from the published rate rather than down, for two reasons that "
        "both cut against the programme: these were dogs transplanted in remission on a lymphoma "
        "protocol at a single academic centre, and a dog with marrow-involved histiocytic sarcoma "
        "arrives thrombocytopenic in 56.7% of disseminated cases (PMID 36136714), which is a worse "
        "starting marrow than any dog in that series. The T-cell series gives 2 of 15 in hospital.",
    source="24 dogs, autologous peripheral-blood CD34+ transplant after 10 Gy total body "
           "irradiation: 2 in-hospital deaths and 1 death at day 45 from delayed engraftment "
           "(PMID 22882500); canine HCT model reviewed in PMID 34390541")

#: Days over which the ablation's kill may be credited. It is a single exposure, so the window is the
#: conditioning itself plus the aplastic interval before engraftment, NOT the rest of the course.
ABLATION_WINDOW_DAYS = (1.0, 21.0)


def the_programme_with_the_rescue() -> tuple:
    """The programme of record with the transplant episode added."""
    return tuple(ns.PROGRAMME_OF_RECORD) + (TRANSPLANT_RELATED_MORTALITY,)


def does_the_gate_still_pass(control_share: float = 1.0) -> dict:
    """Net survival with the transplant charged, against the same standard of care.

    The whole question for this route: it closes the one open site, and the price is a mortality
    paid once. The gate is what decides whether that price is affordable, and it is computed in the
    same calculation as the tumour rather than compared against a cap.
    """
    before = ns.score_curve("programme of record", control_share,
                            episodes=tuple(ns.PROGRAMME_OF_RECORD))
    after = ns.score_curve("programme of record with marrow rescue", control_share,
                           episodes=the_programme_with_the_rescue())
    rows = {}
    for b, a in zip(before.points, after.points):
        rows[f"{b.horizon_days:g} days"] = {
            "alive_without_the_rescue": round(b.alive_under_the_programme, 4),
            "alive_with_it": round(a.alive_under_the_programme, 4),
            "standard_of_care": round(b.alive_under_standard_of_care, 4),
            "net_with_it": round(a.alive_under_the_programme
                                 - a.alive_under_standard_of_care, 4),
        }
    return {
        "passes_without_the_rescue": before.passes,
        "passes_with_the_rescue": after.passes,
        "failing_horizons_with_it": after.failing_horizons,
        "treatment_death_with_it_at_a_year": round(after.points[-1].treatment_death, 4),
        "by_horizon": rows,
        "what_it_buys": "The one site of the nine that no agent in the catalogue can close, because "
                        "there the efficacy gate and the toxicity gate read the same tissue.",
        "which_graft": "ALLOGENEIC, DLA-matched littermate. An autologous graft is the dog's own "
                       "mobilised cells and this disease is in the marrow, so the harvest can carry "
                       "tumour; this is the one site where autologous rescue risks re-infusing what "
                       "is being treated. The measured denominators above are autologous, which is "
                       "the nearest cohort and not the right one, and graft-versus-host disease is "
                       "the cost the allogeneic form adds and this ledger does not yet price.",
    }


#: HOW THIS SITE CLOSES IS NOT A MARGIN, and saying otherwise would be the error this line made with
#: the eye. 10 Gy total body irradiation with rescue is not a per-day kill rate; it empties the
#: compartment at one moment and repopulates it from a graft, which is why engraftment -- donor
#: marrow taking in 21 of 24 dogs (PMID 22882500) -- is the evidence that the host compartment was
#: cleared. So this is a FOURTH kind of answer beside the three marks this line already keeps, and it
#: must carry its own caution, which the ocular series supplied: removing a compartment that does not
#: control the disease buys nothing. What makes it worth something HERE and not there is that the
#: marrow is one site of nine with a systemic programme covering the other eight, and that total body
#: irradiation is not a local route at all. What it does NOT do is treat the brain: 10 Gy is far below
#: the dose this disease needs at an intracranial site, so no brain row moves.
HOW_THE_SITE_CLOSES = {
    "mark": "CLOSED BY CLEARING AND REPLACING THE COMPARTMENT, not by a kill rate",
    "evidence_the_compartment_is_cleared": "engraftment of the graft in 21 of 24 dogs, which "
        "requires the host compartment to have been emptied (PMID 22882500)",
    "price": "transplant-related mortality 3 of 24, charged once in the net-survival ledger and NOT "
             "against the whole-course organ budget, because the organ whose load was binding is the "
             "organ being replaced",
    "the_caution_the_eye_supplied": "an operation that removes a site and buys nothing is not a "
        "closure. This differs on two counts: the marrow is one site of nine with a systemic "
        "programme covering the rest, and total body irradiation is not a local route.",
    "what_it_does_not_do": "treat the brain, at 10 Gy",
}
