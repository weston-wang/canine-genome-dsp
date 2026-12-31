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

THREE KINDS OF TREATMENT EFFECT, AND THIS ROUTE IS THE SECOND. Taxonomy adopted from the blood line,
which closed its body compartment the same way, because treating the three alike produces nonsense in
both directions:

  1. A DRUG has a kill per day while it is given, and nothing after it stops.
  2. A GRAFT IS NOT A RATE AT ALL. Either the donor marrow takes and holds, or it does not.
     Engraftment in 21 of 24 is the evidence, and it is a proportion, not a margin.
  3. THE IRRADIATION IS CONDITIONING. In the published canine protocol 10 Gy is there to let the
     graft take, not as a therapy in its own right.

This is what lets the route escape the "a closed route is not a cleared tumour" objection that the
bladder line raised and that `log_kill` runs against every other row here: an all-or-nothing
replacement is not a rate that stops when the course stops, so it is not subject to the arithmetic.
It is the only closure on this line of which that is true.

WHAT IS NOT CLAIMED, AND ONE CORRECTION TO MY OWN FIRST VERSION. 10 Gy total body irradiation is not
a brain treatment: it is far below the dose this disease needs at an intracranial site, so nothing
here touches the parenchymal or leptomeningeal rows. AND NO KILL IS CREDITED TO THE IRRADIATION AT
ALL. The first version of this module defined ABLATION_WINDOW_DAYS = (1.0, 21.0), "days over which
the ablation's kill may be credited", and NOTHING CONSUMED IT -- a field read only by its own
docstring, which is the precise fault the mammary line had sent round two hours earlier and which I
had just grepped this package for. It is removed rather than wired in, because wiring it in would be
wrong twice: the irradiation is conditioning by category, and the published outcomes this route
rests on (engraftment 21 of 24, disease-free interval 271 days) ALREADY INCLUDE IT, so crediting a
kill on top would count the same 10 Gy a second time.

THE TEN-YEAR EVIDENCE, and it is the strongest in the project, from the blood line: of nine dogs
transplanted from a tissue-matched littermate while in remission, one died of the disease and eight
lived past four years, and every dog past two years passed four. Against two treatment-related
deaths in fifteen. That is a survival SHAPE a rate model cannot produce -- a plateau rather than a
decay -- and it is the strongest argument that a compartment replacement is categorically different
from a drug.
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

#: Escapes that apply ONLY to a half-matched (haploidentical) graft and must NOT be charged against a
#: fully matched littermate, which has no mismatched tissue type to lose. Wiring check copied from the
#: blood line, where exactly this was being charged against the wrong variant of the procedure.
ESCAPES_THAT_NEED_A_MISMATCHED_DONOR = (
    "loss of the mismatched tissue type",
    "loss of the mismatched HLA haplotype",
)

#: Which variant of the procedure this line's figures are for. The measured denominators are
#: AUTOLOGOUS (PMID 22882500) and the admissible form here is ALLOGENEIC from a matched littermate,
#: because the disease is in the marrow and an autologous harvest can carry it. Neither is
#: haploidentical, so no escape in the tuple above applies to this route.
GRAFT_VARIANT = "allogeneic, DLA-matched littermate"


def escapes_charged_to_this_route(all_escapes: tuple[str, ...]) -> list[str]:
    """Escapes admissible against the graft actually used. The mismatch-dependent ones are not."""
    return [e for e in all_escapes if e not in ESCAPES_THAT_NEED_A_MISMATCHED_DONOR]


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
                            episodes=tuple(ns.PROGRAMME_OF_RECORD),
                            grid=ns.WITHIN_A_YEAR_GRID)
    after = ns.score_curve("programme of record with marrow rescue", control_share,
                           episodes=the_programme_with_the_rescue(),
                           grid=ns.WITHIN_A_YEAR_GRID)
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
        "WITHDRAWN": (
            "Wes barred replacing a compartment as well as removing one (2026-12-31). This "
            "computation is kept because the figures are real and the reasoning is on the record, "
            "but the route is not available and the marrow site is OPEN. Read WITHDRAWN and "
            "THE_OPEN_REQUIREMENT in this module before quoting anything below."),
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
    "mark": "WITHDRAWN (Wes barred replacing a compartment); it read CLOSED BY CLEARING AND "
            "REPLACING THE COMPARTMENT, not by a kill rate",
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


#: WITHDRAWN 2026-12-31 ON WES'S OWN INSTRUCTION, which extends his prohibition on REMOVING a
#: compartment to REPLACING one. Kept visible rather than deleted, exactly as the enucleation result
#: was kept, because the honest answer stays available if the patient model changes.
#:
#: WHAT IS LOST IS THE ONLY CLINICAL CURE EVIDENCE ON THIS LINE: five of fifteen dogs in remission at
#: 524 days with nothing being given (PMID 22882500), which cannot be explained by holding, since a
#: multiplier on a growth rate does nothing after the last dose. That readout REMAINS PERMITTED as a
#: kind of evidence -- what is barred is the intervention, not the measurement -- so if any future
#: therapy produces a tail of that shape it licenses a clearing claim on the same reasoning.
WITHDRAWN: dict[str, str] = {
    "why": "Replacing a compartment is removing it. The dog is given a different marrow, and the "
           "disease is cleared from the site by taking the site away, which is the same move as "
           "enucleation and is barred for the same reason.",
    "what_it_was_worth": "The marrow was the one site CLOSED BY CLEARING AND REPLACING THE "
                         "COMPARTMENT, a fourth mark distinct from the other three. That mark is now "
                         "vacant and the site returns to OPEN.",
    "what_is_kept": "The arm, its mortality figures and its 524-day remission share stay on the "
                    "record as a SUPERSEDED answer. Nothing is deleted.",
    "what_survives_the_withdrawal": "The bone line's rule that a share still free of disease many "
                                    "course-lengths after the last dose is clearing evidence. That "
                                    "is about the readout, not the intervention, and it stands.",
}

#: What the marrow site now needs, with the rescue barred. Computed, not estimated: the site's own bar
#: is the highest on the line and the standard drug is inadmissible there, because marrow is its own
#: dose-limiting organ.
THE_OPEN_REQUIREMENT: dict[str, object] = {
    "margin_today": {"1x": +0.0128, "4x": -0.0419, "20x": -0.0582},
    "needed_at_20x_per_day": 0.0582,
    "from_what": "A mechanism that is NOT marrow-toxic, since the efficacy gate and the toxicity gate "
                 "read the same organ at this site and are already coupled.",
    "the_only_candidate_in_the_catalogue": "arginine depletion, whose rate is ASSUMED and therefore "
                                          "not credited. It closed the site in 62-100% of its "
                                          "potency prior, and this line does not close a route on an "
                                          "assumed rate.",
    "so_the_honest_mark": "OPEN. It holds at no resistance and fails beyond it, and nothing with a "
                          "measured rate covers the gap.",
}
