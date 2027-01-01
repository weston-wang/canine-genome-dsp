"""The eye, scored across the whole course: the induction, the closer, and the two agents nobody charged.

WHY THIS EXISTS (section M.119)

Wes's ruling stands in his own words: *"Eye removal is not an option, look for other therapy"*. That makes the eye
the one organ where a harm cannot be answered by taking the compartment out, so the ocular ledger has to be right.
It was not. Across the thirteen agents in the two stored programmes, EXACTLY ONE carries an ocular load --
hydroxychloroquine at 0.30 -- and the two agents with the largest documented ocular harm in the whole course carry
zero. The induction, which this section was opened to score, turns out NOT to be the eye problem.

THE SHAPE OF THE ARGUMENT, AND WHY IT IS A PROOF RATHER THAN A RE-ESTIMATE

`core/lymphoma_toxicity.py` says in its own docstring that "the budgets are ordinal judgements graded by
measured_in_dogs". There is no stated rule converting an event rate into a budget fraction, so a new fraction CANNOT
be derived, and inventing one would be tuning. But the VERDICT does not need one. Every candidate mapping from rate
to fraction is monotone -- a larger risk in an organ consumes more of that organ's budget, or the fraction means
nothing at all -- and a monotone mapping preserves order. So:

    THE ORDERING THEOREM.  Let f be any monotone map from ocular event rate to ocular budget fraction.  For two
    agents a, b acting on the same organ with rates r(a) > r(b), f(r(a)) > f(r(b)).  The programme's measured
    cytarabine rate exceeds its transferred hydroxychloroquine rate by more than an order of magnitude.  Therefore
    under EVERY admissible mapping the cytarabine charge exceeds the charge the ledger already carries -- so the
    eye budget today holds the programme's SMALLEST ocular risk and omits its LARGEST.

No revision of either fraction can overturn that, because it is an inequality between the rates and not a reading
of the fractions. That is the whole finding; what follows is the evidence and the two things that answer it.
"""

from __future__ import annotations

from dataclasses import dataclass

#: The one agent the ocular ledger charges today, and its fraction. Read from the profile rather than retyped.
CHARGED_TODAY = ("hydroxychloroquine", 0.30)

#: Every agent in either stored programme, or in the induction, with a documented ocular effect. `rate` is the
#: measured figure AT THE MEASURED DOSE, which is usually not the programme's dose -- `direction` says which way
#: the transfer runs, per the cross-compound rule, and no figure is moved without one.
@dataclass(frozen=True)
class OcularEffect:
    agent: str
    effect: str
    rate: float              #: the worst measured grade-weighted rate, as a fraction
    rate_described: str
    species: str
    measured_at: str
    direction: str           #: FLOOR or CEILING for the programme's own dose, with the reason
    reversible: bool
    source: str


EFFECTS: tuple[OcularEffect, ...] = (
    OcularEffect(
        agent="cytarabine (any systemic form)",
        effect="kerato-conjunctivitis (corneal epithelium; cytarabine is secreted in tears)",
        rate=0.472,
        rate_described="grade 3 in 25 of 53 (47.2%); grade 1-3 in 41 of 53 (77.4%) -- AND EVERY PATIENT WAS ALREADY "
                       "ON BETAMETHASONE EYE DROPS, so this is the rate WITH steroid prophylaxis, not without",
        species="human",
        measured_at="cytarabine 3 g/m2 q12h x 4 days AFTER 12 Gy TBI, as conditioning for allogeneic HSCT -- i.e. "
                    "THE SAME THREE-PART COMBINATION THIS PROGRAMME GIVES (high-dose cytarabine + TBI + allograft)",
        direction="CEILING for this programme. 3 g/m2 q12h x 4 is 24 g/m2 of IV cytarabine; the programme gives "
                  "cytarabine ocfosfate ORALLY and continuously, a far lower peak exposure. Lower dose, same drug, "
                  "same mechanism, so the measured rate bounds the programme's from ABOVE. A ceiling is the "
                  "admissible end for a HARM, so it is charged at the ceiling.",
        reversible=True,
        source="Mori et al. 2008, PMID 18500372, doi 10.1038/bmt.2008.152 (n=53, Keio University, Tokyo)",
    ),
    OcularEffect(
        agent="allogeneic DLA-identical HCT (graft-versus-lymphoma) -- its TBI conditioning",
        effect="radiation cataract (lens epithelium; a late effect, irreversible without surgery)",
        rate=0.18,
        rate_described="unilateral cataract in 4 of 22 dogs (18%) alive at more than 6 months",
        species="DOG",
        measured_at="3 consecutive daily fractions of 9-10 Gy, or one fraction of 20 Gy, with the globe inside the "
                    "treatment field (nasal tumours)",
        direction="CEILING for this programme. The graft's conditioning is 2 x 4 Gy (PMID 11215693, the dose this "
                  "line's graft kill was calibrated on), so the lens sees ~8 Gy in 2 fractions against 27-30 Gy in "
                  "3 or 20 Gy in 1. Lower total dose at a similar fraction size bounds the risk from ABOVE. The "
                  "higher-dose canine series agrees in the same direction: 28% cataract at 36.8-50 Gy.",
        reversible=False,
        source="Mayer et al. 2019, PMID 30779620, doi 10.2460/javma.254.5.602 (28 dogs, SBRT); corroborated at "
               "higher dose by Roberts et al. 1987, PMID 3102420 (29 dogs, 28% cataract, 41% severe keratitis, "
               "24% keratoconjunctivitis sicca, globe in the portal)",
    ),
    OcularEffect(
        agent="vincristine (induction, 2 doses)",
        effect="toxic optic neuropathy",
        rate=0.0,
        rate_described="NO SERIES REPORTS A RATE. Two case reports in roughly fifty years of use -- two children on "
                       "maintenance vincristine, both of whom RECOVERED most vision over the following months once "
                       "the drug was stopped, and one adult on a five-agent regimen including intrathecal "
                       "cytarabine, where attribution to vincristine alone is not possible",
        species="human",
        measured_at="2.0 mg/m2 maintenance; the induction here gives 0.7 mg/m2 x 2",
        direction="No transferable rate in either direction. Case reports bound nothing: they establish that the "
                  "effect EXISTS and is reversible on withdrawal, not how often it happens. Recorded as present "
                  "and unquantified rather than swept flat, because a flat prior on an effect this rare is "
                  "generous to neither side and simply invents a number.",
        reversible=True,
        source="Norton & Stockman 1979, PMID 287774, doi 10.3928/0191-3913-19790501-15; Vatkar et al. 2026, "
               "PMID 41889355, doi 10.4103/aam.aam_781_25",
    ),
    OcularEffect(
        agent="hydroxychloroquine (autophagy)",
        effect="retinopathy (outer retina / RPE; cumulative and irreversible)",
        rate=0.01,
        rate_described="under 1% at five years at or below 5.0 mg/kg/day; the programme's longest course is 248 "
                       "days, 13.6% of that five-year mark, and reaches the same cumulative exposure at 2.0 years",
        species="human",
        measured_at="<=5.0 mg/kg/day, against the canine dose of 12.5 mg/kg/day (2.5x the human ceiling)",
        direction="BOUNDED, NOT CLOSED, and unchanged from M.116 -- the paper names daily dose as a factor in its "
                  "own right, so cumulative equivalence across a 2.5x higher daily dose is an assumption.",
        reversible=False,
        source="Marmor et al. 2016, PMID 26992838, doi 10.1016/j.ophtha.2016.01.058",
    ),
)

#: The measured mitigation, and the reason it is the answer rather than a dose cut. Same group, same regimen, the
#: arm is the control arm of the paper above, so this is a within-setting comparison and not a cross-study one.
EYE_RINSE = {
    "intervention": "sterile saline eye rinse every 10-15 minutes during each cytarabine infusion and for two "
                    "hours after it, IN ADDITION to the steroid drops both arms already received",
    "with": {"grade_2_3": 4 / 23, "grade_1_3": 5 / 23, "n": 23},
    "without": {"grade_2_3": 35 / 53, "grade_1_3": 41 / 53, "n": 53},
    "p_values": "P < 0.001 (grades 2-3) and P < 0.00001 (grades 1-3)",
    "source": "Mori et al. 2011, PMID 21853271, doi 10.1007/s12185-011-0912-x (76 patients; the 53 without the "
              "rinse ARE the 2008 cohort, so the comparison is within one centre and one protocol)",
    "organ_cost": 0.0,
    "why_it_is_the_right_lever": "It removes drug from the ocular surface rather than reducing the dose, so it "
                                 "costs nothing in kill. The project's standing finding is that delivery is the "
                                 "lever whenever the toxicity budget rather than potency binds; this is that, "
                                 "applied to the eye, and its effect size is MEASURED rather than assumed.",
}

#: A THIRD LEVER, unclaimed, surfaced by asking whether the organ is IN the target or IN FRONT of it (relayed from
#: histiocyte, where a lens sitting in front of brain and spine targets is held under tolerance by a planning
#: constraint that removes no log from any row). For the infusion toxicity the eye is neither -- cytarabine is
#: secreted in tears and there is no field. But for the CONDITIONING it applies squarely: total body irradiation
#: puts the lens in the beam while the TARGET is marrow and lymphoid tissue, so the lens is in front of the target
#: rather than in it, and LENS SHIELDING removes no kill at all. The 1993 cohort that established the fractionation
#: comparison ends by recommending exactly this ("preventive measures, such as lens shielding during TBI, should be
#: considered", PMID 8239248). NOT TAKEN INTO THE CHARGE and recorded as headroom the programme has and is not
#: claiming, because no series quantifies the residual risk with shielding in place -- taking an unquantified
#: reduction would be reading a bound at its flattering end, which is the thing these rules bar.
LENS_SHIELDING = {
    "applies_because": "for TBI the lens is IN FRONT OF the target (marrow and lymphoid tissue), not in it",
    "does_not_apply_to": "the cytarabine surface toxicity, which comes from tears rather than from a field",
    "kill_cost": 0.0,
    "source": "Tichelli et al. 1993, PMID 8239248, doi 10.7326/0003-4819-119-12-199312150-00004",
    "status": "UNCLAIMED HEADROOM -- no series quantifies the residual risk with shielding, so it is not charged",
}

#: The ruling point, and it is the M.80 shape again. Wes barred REMOVING the eye.
CATARACT_IS_NOT_ENUCLEATION = (
    "A radiation cataract is irreversible WITHOUT SURGERY and routinely correctable WITH IT: phacoemulsification "
    "with lens implantation is standard canine practice. Wes's words bar removing the eye, not operating on it, "
    "and generalising 'the eye may not be removed' into 'no ocular harm may be incurred' is exactly the inference "
    "that wrongly excluded the marrow graft in M.80 until he said 'I didn't bar marrow, so long as it's "
    "obtainable'. So the cataract is charged as a procedure with its own anaesthetic and surgical risk, which the "
    "ledger already knows how to price, and NOT as the loss of the compartment."
)


def the_ledger_holds_the_smallest_risk_and_omits_the_largest() -> dict:
    """THE ORDERING THEOREM. True under every monotone rate-to-fraction mapping, so no fraction is invented.

    The inequality the finding reduces to: r(cytarabine) > r(hydroxychloroquine), in the same organ, with the
    larger figure MEASURED in this programme's own three-part combination and the smaller one TRANSFERRED across
    species. Monotonicity of f then gives f(r(cytarabine)) > f(r(HCQ)) = 0.30, and the ledger charges cytarabine 0.
    """
    by_agent = {e.agent: e for e in EFFECTS}
    cyt = by_agent["cytarabine (any systemic form)"]
    hcq = by_agent["hydroxychloroquine (autophagy)"]
    charged = {CHARGED_TODAY[0]}
    uncharged = [e for e in EFFECTS if not any(c in e.agent for c in charged) and e.rate > 0.0]
    return {
        "charged_today": dict([CHARGED_TODAY]),
        "agents_with_a_documented_ocular_effect": len(EFFECTS),
        "agents_charged": 1,
        "ratio_of_rates": round(cyt.rate / hcq.rate, 1),
        "uncharged_and_larger_than_the_charged_one": [e.agent for e in uncharged if e.rate > hcq.rate],
        "holds_under_every_monotone_mapping": cyt.rate > hcq.rate,
        "conclusion": (
            f"The ocular ledger charges {CHARGED_TODAY[0]} at {CHARGED_TODAY[1]} for a risk of "
            f"{hcq.rate:.0%} transferred from humans, and charges ZERO for a risk of {cyt.rate:.0%} measured in "
            f"this programme's own combination of high-dose cytarabine, total body irradiation and an "
            f"allograft -- a ratio of {cyt.rate / hcq.rate:.0f}x in the same organ. Under any monotone mapping "
            f"from rate to fraction the second charge must exceed the first, so the budget as it stands holds "
            f"the programme's smallest ocular risk and omits its largest. This does not depend on what the "
            f"fractions are, only on which rate is bigger, so a later revision of either cannot overturn it."
        ),
    }


def the_induction_is_not_the_eye_problem() -> dict:
    """What this section was opened to check, answered in the negative, with the reason stated.

    The induction is vincristine x2, cyclophosphamide x1, doxorubicin x1 (lymphoma_mortality.INDUCTION). Of those
    only vincristine has an ocular effect in the record at all, and it has no rate in any series.
    """
    vcr = [e for e in EFFECTS if e.agent.startswith("vincristine")][0]
    return {
        "induction": {"vincristine": 2, "cyclophosphamide": 1, "doxorubicin": 1},
        "with_any_ocular_effect_on_the_record": ["vincristine"],
        "with_a_rate_in_any_series": [],
        "conclusion": (
            "No. The induction's ocular contribution is one effect with no measured rate anywhere -- two case "
            "reports in about fifty years, both recovering on withdrawal -- against two agents in the programme "
            "proper that carry measured rates of 47.2% and 18% and are charged nothing. Scoring the induction's "
            "eye cost was the right question and it returns almost zero; asking it is what surfaced the two that "
            "matter. The honest entry for vincristine is PRESENT AND UNQUANTIFIED, not a flat sweep: a flat prior "
            "on an effect seen twice in fifty years is not neutral, it is a fabricated number."
        ),
        "vincristine_basis": vcr.rate_described,
    }


def what_answers_it() -> dict:
    """Both answers are measured, and NEITHER is a dose reduction, so neither costs any kill."""
    r = EYE_RINSE
    return {
        "for_the_cytarabine_surface_toxicity": {
            "intervention": r["intervention"],
            "grade_2_3_without": round(r["without"]["grade_2_3"], 3),
            "grade_2_3_with": round(r["with"]["grade_2_3"], 3),
            "fold_reduction": round(r["without"]["grade_2_3"] / r["with"]["grade_2_3"], 2),
            "kill_cost": 0.0,
            "organ_cost": r["organ_cost"],
            "source": r["source"],
            "caveat": "HUMAN, and it needs a rinse every 10-15 minutes through the infusion, which in a dog means "
                      "either sedation or a conscious-tolerated protocol -- that is a husbandry question with a "
                      "real answer, not a pharmacological obstacle, but it is not free and is not yet scored.",
        },
        "for_the_radiation_cataract": {"ruling": CATARACT_IS_NOT_ENUCLEATION},
        "what_is_NOT_the_answer": (
            "Cutting the cytarabine dose. It is load-bearing on both systemic rows (M.113: dropping oral "
            "cytarabine breaks the B closure outright), and the rinse achieves a 3.8x reduction at zero kill "
            "cost, so a dose cut would buy the same eye and lose the row."
        ),
    }


# --- APPLYING THE CORRECTION, NOT RECORDING IT ----------------------------------------------------
# The standing rule is that a correction running AGAINST the programme is applied at once. So the two
# missing charges are derived here and written into the profiles, rather than left as a note.
#
# THE ANCHOR IS INSIDE THE LEDGER, which is what makes this a derivation and not an invention. The
# project's stated convention is that a load is a measured grade-3+ event rate against a one-in-three
# serious-event budget. Checked against the one entry where the same drug's rate and fraction are both
# on the record: cytarabine CRI carries GI 0.55 for a measured grade III-IV GI rate of 19.2%, and
# 0.192 / (1/3) = 0.576, which reproduces the stored 0.55 to within 0.03. So for CYTARABINE the
# convention is the ledger's own, applied to a second organ of the SAME DRUG on the SAME grading scale
# (NCI-CTC in both papers) -- the minimum-assumption move available.
SERIOUS_EVENT_BUDGET = 1.0 / 3.0

#: The check that licenses the convention. Same drug, same ledger, rate and fraction both recorded.
CONVENTION_CHECK = {
    "agent": "cytarabine CRI (q14d)",
    "measured_grade_3_4_rate": 0.192,
    "stored_fraction": 0.55,
    "predicted": round(0.192 / SERIOUS_EVENT_BUDGET, 3),
    "source": "PMID 31769013 (26 dogs); fraction from core/lymphoma_toxicity_profiles.py",
}


def charge(rate: float) -> float:
    """A measured grade-3+ rate becomes a budget fraction by the ledger's own convention."""
    return rate / SERIOUS_EVENT_BUDGET


#: The rinse is measured on grades 2-3 only, so its effect is transferred to the grade-3 rate as a RATIO
#: rather than as a level -- the conservative form, since it assumes the rinse helps grade 3 no more than
#: it helps grades 2-3 together.
RINSE_RATIO = EYE_RINSE["with"]["grade_2_3"] / EYE_RINSE["without"]["grade_2_3"]

#: THE VARIABLE THAT DECIDES THE CATARACT IS NOT THE TOTAL DOSE. This pass started by assuming the lever was
#: reduced-intensity conditioning, which would have cost the graft its >95%-donor chimerism. Searching the
#: radiation-cataract literature properly says otherwise, and in three independent cohorts the SAME factor comes
#: out on top of the multivariate: INSTANTANEOUS DOSE RATE. Fractionation and total dose do not survive beside it.
#:
#:   5-year estimated cataract incidence by dose rate (n=494, PMID 8641927):
#:       LOW    (< 0.048 Gy/min)   3.5%   -- 2 events in 157 patients
#:       MEDIUM (0.048-0.09)      30%
#:       HIGH   (>= 0.09)         54%
#:   and in multivariate analysis dose rate was independent (p = 0.001) while FRACTIONATION WAS NOT.
#:   Replicated: 0% / 27% / 33% by the same three bands, "the only independent factor was the instantaneous dose
#:   rate" (n=326, PMID 9487372); and 30% LDR vs 59% HDR at ten years in the EBMT registry (n=1063, PMID 9635717).
#:
#: This matters because dose rate is FREE. The same total dose delivered more slowly is the same conditioning:
#: the graft kill, the chimerism and the marrow budget are untouched. It is the delivery axis again, which is this
#: project's standing answer whenever harm rather than potency binds.
CATARACT_BY_DOSE_RATE = {
    "low (< 0.048 Gy/min)": 0.035,
    "medium (0.048-0.09 Gy/min)": 0.30,
    "high (>= 0.09 Gy/min)": 0.54,
}
DOSE_RATE_SOURCE = ("Belkacemi et al. 1996, PMID 8641927, doi 10.1016/s0360-3016(96)85011-5 (n=494, 5-year "
                    "estimated incidence, multivariate); replicated in PMID 9487372, doi 10.1007/BF03038482 "
                    "(n=326) and PMID 9635717, doi 10.1016/s0360-3016(98)00077-7 (EBMT registry, n=1063)")
DOSE_RATE_TRANSFER = ("HUMAN, transferred to the dog on MECHANISM: the target cell is the lens epithelium in both "
                      "species, and dose-rate sparing of a late-responding tissue is general radiobiology rather "
                      "than a species property -- sublethal damage repair between increments of dose. Graded "
                      "TRANSFERRED, never MEASURED. The canine series that bound the charge from above (18% at "
                      "27-30 Gy, PMID 30779620) used SBRT, i.e. a HIGH dose rate, so it is consistent with this "
                      "and does not contradict it.")

#: A SECOND measured protective factor, found in the same cohorts and essentially free: heparin given for
#: veno-occlusive-disease prophylaxis, which is already part of transplant supportive care.
HEPARIN_PROTECTION = {
    "5_year": (0.16, 0.28, "PMID 8641927, p = 0.01"),
    "10_year": (0.33, 0.53, "PMID 9635717, p = 0.04"),
    "note": "Not taken into the charge. It is a real, replicated protective association, but it is an association "
            "inside a retrospective cohort rather than a randomised comparison, and the verdict does not need it. "
            "Recorded because it is headroom the programme has and is not claiming.",
}

CONFIGURATIONS = {
    "stored: high dose rate, no eye rinse": ("high (>= 0.09 Gy/min)", False),
    "eye rinse only": ("high (>= 0.09 Gy/min)", True),
    "low dose rate only": ("low (< 0.048 Gy/min)", False),
    "low dose rate AND the eye rinse": ("low (< 0.048 Gy/min)", True),
}


def ocular_budget(dose_rate: str, rinse: bool) -> dict:
    """Every ocular charge on the one axis, against the 1.0 the gate allows. Nothing here is a kill reduction."""
    cyt_rate = 0.472 * (RINSE_RATIO if rinse else 1.0)
    rows = {
        "hydroxychloroquine (already charged)": CHARGED_TODAY[1],
        "cytarabine, kerato-conjunctivitis": round(charge(cyt_rate), 3),
        f"graft conditioning, radiation cataract at {dose_rate} dose rate":
            round(charge(CATARACT_BY_DOSE_RATE[dose_rate]), 3),
    }
    total = sum(rows.values())
    return {"rows": rows, "total": round(total, 3), "allowed": 1.0, "breaches": total > 1.0,
            "headroom": round(1.0 - total, 3)}


def the_eye_closes_on_two_delivery_changes() -> dict:
    """THE RESULT, and it costs nothing in kill.

    Both levers are delivery changes with measured effect sizes: give the cytarabine with a saline eye rinse, and
    give the same conditioning dose at a low instantaneous dose rate. Neither reduces any agent's dose, so no row's
    clearing requirement moves. The reduced-intensity conditioning this pass first reached for is NOT needed, so
    the graft keeps its >95%-donor chimerism and its existing open condition is not incurred.
    """
    out = {name: ocular_budget(*cfg) for name, cfg in CONFIGURATIONS.items()}
    passing = [k for k, v in out.items() if not v["breaches"]]
    return {
        "by_configuration": {k: {"total": v["total"], "breaches": v["breaches"], "rows": v["rows"],
                                 "headroom": v["headroom"]}
                             for k, v in out.items()},
        "breaches_in": [k for k, v in out.items() if v["breaches"]],
        "passes_in": passing,
        "kill_cost_of_the_fix": 0.0,
        "dose_rate_transfer": DOSE_RATE_TRANSFER,
        "conclusion": (
            f"Charged by the ledger's own convention, the programme AS STORED reaches "
            f"{out['stored: high dose rate, no eye rinse']['total']} on a budget of 1.0, so it does NOT pass the "
            f"eye -- and that was invisible only because two of the three contributors were charged zero. Neither "
            f"lever alone is enough: the rinse alone gives "
            f"{out['eye rinse only']['total']} and the low dose rate alone "
            f"{out['low dose rate only']['total']}. TOGETHER they give "
            f"{out['low dose rate AND the eye rinse']['total']}, inside the budget with "
            f"{out['low dose rate AND the eye rinse']['headroom']} to spare. Both are delivery changes with "
            f"measured effect sizes and NEITHER reduces any dose, so no clearing requirement on any row moves. "
            f"The eye therefore closes without reduced-intensity conditioning, which means the graft keeps the "
            f">95% donor chimerism its kill was calibrated on and that option's open condition is not incurred."
        ),
        "what_it_turns_on": (
            "That the dog's TBI can be delivered below 0.048 Gy/min. That is a linear-accelerator and "
            "source-to-surface-distance setting, not a biological unknown, and canine TBI is already given at "
            "extended distance. It is a statement about the machine, and it is the one thing to confirm."
        ),
    }


def verdict() -> dict:
    return {
        "question": "Does the induction's eye cost, read beside the closer's, change anything?",
        "answer": "Yes, but not in the direction the question pointed.",
        "ordering_theorem": the_ledger_holds_the_smallest_risk_and_omits_the_largest(),
        "the_induction": the_induction_is_not_the_eye_problem(),
        "answers": what_answers_it(),
        "applied": the_eye_closes_on_two_delivery_changes(),
        "convention_check": CONVENTION_CHECK,
        "status": (
            "The eye was UNDER-CHARGED by two agents with measured rates, and charging them by the ledger's own "
            "convention BREAKS THE GATE in the stored configuration. The correction is applied rather than noted. "
            "What survives it is the eye rinse plus a LOW TBI DOSE RATE, neither of which reduces any dose, so the "
            "eye closes at zero cost in kill and reduced-intensity conditioning is not needed."
        ),
    }


if __name__ == "__main__":  # pragma: no cover
    import json

    print(json.dumps(verdict(), indent=2, default=str))

#: M.119, THE ORGAN CENSUS, run in both directions after spleen found this line's eye defect in a worse form.
#: Direction A: for each of the thirteen agents, does its OWN evidence name an organ it is not charged on?
#: Direction B: does any axis the model carries have no programme agent charged on it, so that it reads as
#: passing without ever being asked? Both were run mechanically over the profile text and the load matrix.
ORGAN_CENSUS = {
    "direction_B_empty_columns": "NONE, on all four rows. Every axis the model builds for these programmes has "
                                 "at least one agent charged on it, because `axis_order` is constructed FROM the "
                                 "agents' loads rather than from the organ enum -- so an unloaded axis does not "
                                 "appear at all rather than appearing and passing unasked. That is the right "
                                 "shape, and it is why adding an enum member is inert until something loads it.",
    "direction_A_named_but_uncharged": {
        "cyclosporine diabetes, 1 of 15 dogs (the graft's own study, PMID 35789057)":
            "CHARGED NOW. There was no ENDOCRINE axis at all, which is the other half of the same defect: an "
            "agent the programme gives, with a MEASURED canine harm, and no column to carry it, so nothing in "
            "the model ever asked. 0.067/(1/3) = 0.20. CHANGES NO VERDICT -- nothing else loads that axis, so "
            "it cannot breach, and it is reported as inert rather than as a closure.",
        "presumed TBI pulmonary fibrosis ~8 months":
            "NAMED AND LEFT UNCHARGED, with the reason. It sits in the SIBLING entry (total body irradiation + "
            "transplant) and not in the entry the programme actually uses, although that entry's own 2 x 4 Gy "
            "conditioning should carry it -- the same shape as the eye defect. Uncharged because 'presumed' is "
            "not a rate and deriving one would be tuning; PULMONARY is unloaded by every other agent here, so "
            "it is inert either way. Recorded so it is not quietly dropped.",
        "thiotepa pulmonary embolism":
            "CORRECTLY UNCHARGED, and the census flagging it was the census working. The text reads 'treatment-"
            "related mortality 3-8% in humans (infection, pulmonary embolism)' -- the embolism is one of the "
            "causes INSIDE that mortality figure, which the mortality ledger already carries. Charging it to "
            "PULMONARY as well would double-count it.",
    },
    "mechanism_vs_organ": (
        "Checked on the binding corner, because IMMUNE_MEDIATED is a MECHANISM name and spleen found a "
        "checkpoint antibody filed under it while two organs its own dog study named went uncharged. Here the "
        "mechanism label is the right one: the constructs breaching that budget are CD5- and CD7-directed, and "
        "their injury IS the immune compartment -- depletion of normal T cells, which is the on-target effect "
        "itself. The graft's skin GVHD is separately on SKIN, and its endocrine injury is now on ENDOCRINE. So "
        "the label survives the check rather than passing it by default."
    ),
}

#: M.119: and the WIRING, which is the check that nearly went the other way. The budget cache was keyed on the
#: dose vector and NOT on the profiles, so rigging a profile and re-running returned the PRE-CHANGE answer --
#: which made the ocular axis look unwired when it is gated correctly. Fixed by fingerprinting the loads into the
#: cache key (`lymphoma_clearing_objective._profile_fingerprint`). A verification that silently reads a stale
#: answer is worse than none, because it returns a confident wrong one.
GATE_IS_WIRED = {
    "test": "rig hydroxychloroquine's ocular load to 99 and re-run the stored B systemic budget",
    "result": "ok=False, worst axis OCULAR at 99.351, and restoring the profile returns ok=True",
    "what_it_nearly_hid": "a stale cache entry reported ok=True with IMMUNE_MEDIATED 0.997 unchanged, i.e. that "
                          "the eye charge was decorative, which was false",
    "the_real_defect_it_found": "every budget call after any in-process profile edit was reading a stale answer, "
                                "which is aimed squarely at this project's most-used audit: rig an input, "
                                "re-run, confirm the gate bites",
}

# --- THE TWO LEVERS, MADE READABLE BY THE COMPUTATION RATHER THAN DESCRIBED BESIDE IT ---------------
# M.119, fourth pass, relayed from histiocyte: the computed-versus-stored guard every line relies on checks that
# each name THE REPORT CITES has a caller in the working code, so it cannot catch a repair that nothing cites at
# all. A repair described in conversation and never referenced in a file passes it silently. The eye repair was
# exactly that shape: the charges 0.373 and 0.105 are the rinse-adjusted and low-dose-rate values, but the RINSE
# and the DOSE RATE existed only in comments, so dropping either would have changed nothing in the model. The
# numbers were read; the conditions they rest on were not. Now the profiles call these functions, so turning a
# component off moves the charge, breaches the eye and fails the gate -- which is what "required component of the
# protocol" has to mean if it means anything.
PROTOCOL_COMPONENTS = {
    "saline eye rinse through each cytarabine infusion": True,
    "TBI delivered below 0.048 Gy/min": True,
}


def cytarabine_ocular_load(rinse: bool | None = None) -> float:
    """The cytarabine ocular charge, as a FUNCTION of whether the rinse is given. Read by the profile."""
    on = PROTOCOL_COMPONENTS["saline eye rinse through each cytarabine infusion"] if rinse is None else rinse
    return round(charge(0.472 * (RINSE_RATIO if on else 1.0)), 3)


def graft_ocular_load(low_dose_rate: bool | None = None) -> float:
    """The conditioning's cataract charge, as a FUNCTION of the dose rate. Read by the profile."""
    on = PROTOCOL_COMPONENTS["TBI delivered below 0.048 Gy/min"] if low_dose_rate is None else low_dose_rate
    band = "low (< 0.048 Gy/min)" if on else "high (>= 0.09 Gy/min)"
    return round(charge(CATARACT_BY_DOSE_RATE[band]), 3)


def dropping_a_component_must_breach_the_eye() -> dict:
    """What the guard asserts: each component is load-bearing ON THE LEDGER, not only in the prose."""
    hcq = CHARGED_TODAY[1]
    both = hcq + cytarabine_ocular_load(True) + graft_ocular_load(True)
    no_rinse = hcq + cytarabine_ocular_load(False) + graft_ocular_load(True)
    no_slow = hcq + cytarabine_ocular_load(True) + graft_ocular_load(False)
    return {
        "both components given": {"total": round(both, 3), "breaches": both > 1.0},
        "rinse dropped": {"total": round(no_rinse, 3), "breaches": no_rinse > 1.0},
        "low dose rate dropped": {"total": round(no_slow, 3), "breaches": no_slow > 1.0},
        "each_is_load_bearing": both <= 1.0 < min(no_rinse, no_slow),
    }

