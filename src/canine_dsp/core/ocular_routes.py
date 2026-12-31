"""The eye closed by therapy, with eye removal withdrawn as a closure.

    Wes, 2026-12-31: "Eye removal is not an option, look for other therapy"

ENUCLEATION IS WITHDRAWN, AND THE EVIDENCE SAYS IT SHOULD HAVE BEEN ANYWAY

I had recorded the intraretinal and vitreal site as closing by enucleation, and said plainly that the
compartment was removed rather than treated. Searching for the therapy instead turned up the series
that should have retired that answer before Wes did.

    26 dogs with histiocytic sarcoma first detected in the eye, confirmed CD18-positive and
    Melan-A-negative. SURVIVAL 5 DAYS TO 6 MONTHS AFTER ENUCLEATION. 16 of 19 dogs with follow-up
    died of causes related to the tumour. In 15 of the 26 there were no concurrent systemic signs at
    diagnosis. The authors' own conclusion: "Ocular HS is considered to be a manifestation of a
    systemic disease even when the disease is first recognized in the eye." (PMID 17445080)

So removing the eye removes the compartment and does not touch the disease. That also disposes of
every LOCAL route as a closure, for exactly the same reason: if taking the whole globe out does not
control the dog, then delivering a drug into the globe cannot either. The eye closes on the SYSTEMIC
programme or it does not close.

Rottweilers were the commonest breed in that series, 8 of 26, which agrees with the finding in the
102-dog central-nervous-system cohort that Rottweilers with this disease had exclusively disseminated
tumours (PMID 31919895). The ocular presentation is a window onto systemic disease, not a site of its
own.

AND THE SYSTEMIC PROGRAMME DOES REACH WHERE THIS DISEASE SITS IN THE EYE

Canine ocular histiocytic sarcoma is a uveal tumour, and the uvea is the half of the eye OUTSIDE the
inner blood-retinal barrier: the choriocapillaris is fenestrated. The intraretinal and vitreal
compartment, which is the part behind both barriers, is not a site this disease is reported to occupy
in its own right. So the site that needs no local route is the site the disease actually uses.

Two further things push access at a DISEASED eye above the figure carried for a healthy one. The
presenting sign of intraocular neoplasia is uveitis, and inflammation breaks down the blood-retinal
barrier the same way an enhancing brain tumour marks a broken blood-brain barrier. And the series
above reports buphthalmos and secondary glaucoma, which are signs of a globe whose barriers are
already disrupted.
"""

from __future__ import annotations

from dataclasses import dataclass

# ---------------------------------------------------------------- the superseded answer, kept

SUPERSEDED_ENUCLEATION = {
    "what_it_was": "the intraretinal and vitreal site recorded as closing by removing the eye, "
        "charged as one procedure and one anaesthetic episode in core/sites.COMPARTMENT_REMOVALS.",
    "why_it_is_withdrawn": "Wes ruled it out, and the evidence agrees with him. 26 dogs with ocular "
        "histiocytic sarcoma survived 5 days to 6 months AFTER enucleation and 16 of 19 with "
        "follow-up died of the tumour (PMID 17445080). It was never a closure; it was a closure of "
        "the compartment.",
    "why_it_is_kept_visible": "the comparison is the informative part. An operation that removes the "
        "site and buys nothing is the cleanest demonstration on this line that LOCAL CONTROL IS NOT "
        "DISEASE CONTROL, which is the same lesson the standard-of-care comparator taught in the "
        "mortality gate.",
    "what_it_cost_when_it_was_in": "0.86 percentage points of whole-course treatment mortality for "
        "the two compartment removals together, against a gate that still passed. Cheap, and useless.",
}


# ---------------------------------------------------- is the blood-retinal barrier the CSF story?

BARRIER_COMPARISON = {
    "the_question": "the spinal-fluid ratio on this line turned out to be very nearly just the free "
        "fraction, so the fluid was never a sanctuary. Is the vitreous the same story, with both "
        "sides of the ratio the same quantity?",
    "the_answer": "NO, and the mechanism is specific rather than a matter of degree. Spinal fluid is "
        "SECRETED: the choroid plexus produces it continuously as a bulk plasma ultrafiltrate, so for "
        "a passively permeable drug the fluid approaches unbound plasma by bulk flow, which is why "
        "the measured ratio lands on the free fraction. The vitreous has no secretory inflow of that "
        "kind. Drug enters it only by diffusion across the retinal pigment epithelium and the retinal "
        "capillary endothelium, both of which have tight junctions and both of which express "
        "P-glycoprotein and BCRP. A compartment fed by diffusion across two efflux-bearing barriers "
        "sits BELOW the free fraction, not at it.",
    "so_the_figures_carried_are": "the parenchymal ones, 0.021 for a small molecule and 0.001 for an "
        "antibody, which is what core/sites.py already assigns to the intraretinal and vitreal site.",
    "WHAT_I_COULD_NOT_FIND_AND_AM_ASSERTING_FROM_MECHANISM": "a measured canine vitreous-to-unbound-"
        "plasma ratio for any agent in this programme. Searches for a vitreous-to-plasma ratio stated "
        "as unbound on both sides returned nothing. The conclusion above is therefore an argument "
        "from barrier anatomy and transporter expression, not a measurement, and it is flagged here "
        "rather than left to read as sourced. It errs toward keeping the site hard, which is the "
        "direction an unmeasured access figure should err in.",
    "and_the_direction_disease_pushes_it": "upward. Uveitis is the presenting sign of intraocular "
        "neoplasia and inflammation breaks down the blood-retinal barrier, so a diseased eye is more "
        "permeable than the figure above. Not credited in the margin, because no canine figure "
        "quantifies it.",
}


# ---------------------------------------------------------- the local routes, charged as procedures

@dataclass(frozen=True)
class OcularRoute:
    name: str
    reaches: str
    repeated: str
    per_procedure_harm: str
    anaesthetic_episodes: int
    obtainable: str
    verdict: str


#: Per-injection infectious endophthalmitis after intravitreal injection: 0.03% with povidone-iodine
#: preparation across more than 20 studies (PMID 24807232), and 0.077%, one per 1,291 injections, in a
#: single-centre series (PMID 19357558). BOTH FIGURES ARE HUMAN and are labelled as a cross-species
#: assumption. They are also NOT MORTALITY: endophthalmitis is sight loss, so it belongs on the
#: toxicity budget as an ocular organ event and must not be summed into the mortality ledger. What
#: goes in the mortality ledger is the ANAESTHETIC EPISODE, because a dog cannot be given an
#: intravitreal injection under topical anaesthesia the way a person can.
ENDOPHTHALMITIS_PER_INJECTION = (0.0003, 0.00077)
ENDOPHTHALMITIS_IS_NOT_A_DEATH = (
    "sight loss, not death. It is charged on the toxicity budget against the ocular organ, never in "
    "core/net_survival.py. Summing a non-fatal organ event into a mortality table is the category "
    "error that module audits its own harm table for."
)

ROUTES = (
    OcularRoute(
        "intravitreal injection",
        reaches="the vitreal compartment directly, at local concentration, bypassing both barriers",
        repeated="monthly, so six injections across a six-cycle programme, each needing its own "
                 "anaesthetic episode in a dog",
        per_procedure_harm="endophthalmitis 0.03 to 0.077% per injection in people "
                           "(PMID 24807232, PMID 19357558), carried as a cross-species assumption; "
                           "plus cataract, raised intraocular pressure and retinal detachment, none "
                           "with a canine per-injection denominator",
        anaesthetic_episodes=6,
        obtainable="yes, routine in veterinary ophthalmology",
        verdict="DOES NOT CLOSE THE SITE. Not for want of reaching it: the route reaches the "
                "compartment better than anything systemic can. It fails for the same reason "
                "enucleation fails, which is that the ocular lesion is one lesion of a systemic "
                "disease and controlling it does not control the dog."),
    OcularRoute(
        "suprachoroidal injection",
        reaches="the suprachoroidal space, so the choroid and outer retina, with a microneedle",
        repeated="as for intravitreal",
        per_procedure_harm="no canine series; human experience is in uveitis rather than tumour",
        anaesthetic_episodes=6,
        obtainable="the format is demonstrated in people; not established in dogs",
        verdict="DOES NOT CLOSE THE SITE, and is also aimed at the compartment that already closes "
                "systemically, since the choroid is fenestrated."),
    OcularRoute(
        "sustained-release intraocular implant or depot",
        reaches="the vitreous over months from one placement",
        repeated="one placement rather than six injections, which is why it looks attractive",
        per_procedure_harm="the whole complication rate is paid AT PLACEMENT, which on this line's "
                           "own delivery rule is what disqualified the implanted and depot variants "
                           "of the transcranial route; no cytotoxic intraocular implant exists",
        anaesthetic_episodes=1,
        obtainable="the format is licensed for corticosteroids in people; no cytotoxic version exists "
                   "for any species",
        verdict="DOES NOT CLOSE THE SITE, and is not buildable today as a cytotoxic device."),
    OcularRoute(
        "subconjunctival or retrobulbar depot",
        reaches="the uvea by transscleral diffusion",
        repeated="per cycle",
        per_procedure_harm="minor; no canine denominator for a cytotoxic agent",
        anaesthetic_episodes=6,
        obtainable="yes as a route, no as a formulation",
        verdict="DOES NOT CLOSE THE SITE, and again aims at the compartment that already closes."),
    OcularRoute(
        "ocular radiotherapy or episcleral plaque brachytherapy",
        reaches="the globe, eye-sparing, and is the standard eye-sparing answer for uveal melanoma in "
                "people",
        repeated="one course",
        per_procedure_harm="radiation retinopathy and cataract in people; NO CANINE SERIES AT ALL -- "
                           "searches for brachytherapy or plaque therapy in canine intraocular "
                           "neoplasia return nothing, so eye-sparing radiotherapy for an intraocular "
                           "tumour is not established in dogs",
        anaesthetic_episodes=1,
        obtainable="not in dogs for this indication",
        verdict="DOES NOT CLOSE THE SITE, and cannot be charged honestly either, having no canine "
                "denominator of any kind."),
)


THE_STRUCTURAL_ANSWER = {
    "plainly": "the eye does not need a local route and cannot be closed by one. It closes on the "
        "systemic programme, and the systemic programme reaches the compartment this disease "
        "actually occupies in the eye, which is the uvea.",
    "why_a_local_route_cannot_be_the_answer": "enucleation is the strongest local route there is -- it "
        "removes the entire compartment -- and 26 dogs given it survived 5 days to 6 months with 16 "
        "of 19 dying of the tumour (PMID 17445080). Any route that delivers drug into the globe is "
        "weaker than removing the globe at controlling the globe, so none of them can control what "
        "removing the globe did not.",
    "what_IS_structural_about_the_remaining_half": "the intraretinal and vitreal compartment sits "
        "behind two efflux-bearing barriers with no secretory inflow, so it is genuinely harder than "
        "the spinal fluid was and the parenchymal access figures are the right order. What keeps it "
        "from being an open route is not a drug but a fact about the disease: it is not a compartment "
        "canine ocular histiocytic sarcoma is reported to occupy on its own, the reported tumour "
        "being uveal. The honest statement is that this compartment is not shown to be OCCUPIABLE in "
        "this disease, which is the same pruning test two of this project's lines have used before, "
        "rather than that it is shown to be treatable.",
    "what_would_change_it": "a canine series reporting vitreal or intraretinal involvement by this "
        "tumour in its own right. If one existed, the site would be open, and the honest report would "
        "be that no real therapy closes it within the toxicity gate -- because the only routes that "
        "reach it are weaker than an operation that has already been measured and found not to work.",
}


def verdict(n: int = 20_000) -> dict:
    """The eye, after enucleation comes out. Computed from the site margins, not asserted."""
    from . import sites

    uveal = sites.derived_bar_verdicts()["derived"][sites.UVEAL]
    return {
        "uveal, where this disease sits in the eye": {
            "closes_on": "the systemic programme, with no local route and no operation",
            "why": "the choriocapillaris is fenestrated, so the uvea is outside the inner "
                   "blood-retinal barrier",
            "bar_per_day": uveal["bar_per_day"],
            "where_the_bar_came_from": "the eye was a barless site until this search. The 26-dog "
                "ocular series concludes the ocular presentation IS systemic disease even when "
                "nothing else is detected (PMID 17445080), which makes the disseminated cohort its "
                "right survival anchor, so the bar is now DERIVED rather than swept.",
            "margins_1x_4x_20x": uveal["margins"],
            "verdict": "CLOSED, and it never depended on enucleation",
        },
        "intraretinal and vitreal": {
            "closes_on": "nothing, and no local route can close it either",
            "verdict": "NOT SHOWN TO BE OCCUPIED by this disease in its own right; see "
                       "THE_STRUCTURAL_ANSWER rather than reading this as closed",
            "local_routes_examined": [r.name for r in ROUTES],
            "all_of_them": "DO NOT CLOSE THE SITE",
        },
        "enucleation": "WITHDRAWN as a closure; see SUPERSEDED_ENUCLEATION",
        "axes_searched": "mechanism class, delivery route and formulation (intravitreal, "
            "suprachoroidal, sustained-release implant and depot, subconjunctival and retrobulbar, "
            "ocular radiotherapy and plaque brachytherapy), dose and schedule, and engineered "
            "constructs",
        "languages_searched": "English, Japanese, Chinese and Korean. The non-English searches "
            "returned nothing on eye-sparing therapy for this tumour in dogs; the Korean search "
            "re-surfaced the intracranial case report already on this line's record and a cryotherapy "
            "report for an eyelid tumour in a dog at high anaesthetic risk, which is a procedure-"
            "sparing principle but not an intraocular route.",
    }
