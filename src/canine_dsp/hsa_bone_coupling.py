"""THE SKELETAL EVENT, SCORED WHERE IT BELONGS, AND THE MARROW SCORED AS ONE TISSUE.

Two jobs, both arising from adding BONE as a disease site (hsa_site_enumeration).

JOB 1 -- WHAT KIND OF THING IS ROUTE 16? Decided explicitly here rather than left in the route
ledger by default. A skeletal-related event is NOT A KILL TEST: it is not a way for a cell to
survive the programme, so it does not belong in a ledger of escape routes, where it reads as one
more thing a drug has failed to reach. It is a DEATH MODE OF THE DOG. So it is scored in the
mortality and net-survival calculation, where it has to bite, and route 16 stays in the ledger only
as a POINTER to that calculation.

AND IT BITES IN A DIRECTION NOTHING ELSE IN THIS MODEL DOES. Every other hazard here falls when
disease control rises. This one does not: the event is caused by structural damage that is already
done, and the dog has to be ALIVE to suffer it. In the comparator arm it is a competing risk hidden
behind death from tumour burden. Controlling the tumour UNMASKS it. That is the whole content of
coupling a site to the mortality term, and it cannot be seen from either artefact alone.

JOB 2 -- THE MARROW IS ONE TISSUE AND THIS MODEL SCORES IT AS TWO. With bone as a disease site the
EFFICACY gate (kill the deposit) and the TOXICITY gate (do not exceed the marrow budget) read the
same organ, and they are scored side by side as if independent. Worse, neither carries THE DISEASE'S
OWN CONSUMPTION of that organ, which in this tumour is not a hypothesis: dogs with this tumour are at
increased risk of thrombocytopenia, and in 35% of thrombocytopenic cancer dogs the cause was marrow
failure, disseminated intravascular coagulation or therapy, with the authors' own recommendation
being to weigh the risk of myelosuppressive therapy before giving it (Grindem 1994, 214 of 2,059
dogs, PMID 7884725, doi 10.1111/j.1939-1676.1994.tb03258.x). The budget starts partly spent.

AXES SEARCHED FOR THE CLOSER, per the project instructions: drug class and mechanism (bisphosphonate,
anti-RANKL antibody), delivery (bone-seeking radiopharmaceutical, local external-beam field),
procedure (en-bloc vertebral resection with cement and screw stabilisation), dose and schedule, and
prevention upstream (earlier detection, harder systemic suppression). LANGUAGES: English, and
Japanese, Chinese and Korean attempted. PubMed does not index CJK query strings -- a Japanese query
parsed to whitespace and matched nothing, which is a tool limit and not a literature result -- so the
non-English literature was reached through English-indexed terms and author/institution routes, as
on every earlier pass of this line. Nothing from those routes bore on the skeletal event. Recorded
as searched-and-empty, not as unsearched.
"""

from __future__ import annotations

import numpy as np

from canine_dsp import hsa_net_survival as ns

# =================================================================================================
# THE CLASSIFICATION, written down so it is not re-litigated.
# =================================================================================================

WHAT_KIND_OF_ROUTE_IS_IT = {
    "decision": "NOT A KILL TEST. A death mode of the dog.",
    "why_not_an_escape_route": "an escape route is a mechanism by which a CELL survives a "
        "mechanism aimed at it. Nothing about a pathological fracture helps a cell survive. Left "
        "in the route ledger it reads as one more compartment a drug has failed to reach, which "
        "invites the wrong fix (find a drug that gets into bone -- every drug gets into bone).",
    "where_it_is_scored_now": "in the mortality and net-survival calculation, as a disease hazard "
        "that does NOT fall when disease control rises. Route 16 stays in the ledger as a pointer "
        "to this module, graded PARTIALLY CLOSED, so the ledger does not silently lose the site.",
    "the_consequence_of_scoring_it_here": "it is the only hazard in this model whose incidence "
        "RISES with the programme's success, because the dog must be alive to suffer it. Against "
        "a comparator whose dogs are dead at 150-200 days it is a competing risk that never "
        "surfaces. That asymmetry is invisible in a route ledger and visible in a survival curve.",
}


# =================================================================================================
# THE INPUTS. Every one with its basis and its grade.
# =================================================================================================

INPUTS = {
    "share_of_dogs_who_develop_a_skeletal_deposit": {
        "prior": "Beta-like sweep, uniform on 0.02 to 0.20",
        "grade": "ASSUMED RANGE, and it is the DOMINANT UNKNOWN of this calculation. No incidence "
                 "of bone metastasis in this disease exists. The 66-dog site series (PMID "
                 "41742582) names muscular and pulmonary categories and not bone, which does NOT "
                 "bound the lifetime incidence because bone deposits are metachronous -- median "
                 "210 days to diagnosis in the bone series (PMID 37186237). The lower end is set "
                 "by that absence at staging, the upper end by this tumour type being 10 of 50 "
                 "histotypes in a bone-metastasis cohort. Swept, not fixed, per the standing rule "
                 "on bounded unknowns.",
    },
    "probability_the_deposit_causes_the_terminal_event": {
        "value": 0.83,
        "grade": "MEASURED, in dogs, in the wrong primary mix: 83% of 50 dogs with bone metastasis "
                 "from a solid cancer died of a skeletal-related event (PMID 37186237). Applied "
                 "here as the untreated conditional probability.",
    },
    "anti_RANKL_hazard_ratio": {
        "value": 0.83,
        "grade": "TRANSFERRED from 5,700 patients in three phase 3 trials, same endpoint, another "
                 "species (PMID 22975218). Rule 15 direction: the canine RANK/RANKL/OPG axis is "
                 "confirmed active and RANKL is expressed by the neoplastic cells in 32 of 44 "
                 "canine tumour samples (PMIDs 19674422, 17338161), so the mechanism is present; "
                 "the magnitude is carried as a CEILING on benefit because the human cohorts had "
                 "bone-tropic primaries with longer disease courses.",
    },
    "local_field_effect": {
        "value": 0.40,
        "grade": "DERIVED from the canine placebo-controlled trial's OWN control arm, which is the "
                 "only arm that isolates it: 40% of 50 dogs (20 of 50, both arms) achieved pain "
                 "relief lasting 112 days or more on standardised palliative therapy "
                 "(PMID 19175734). Applied to PAIN, which is one of the four event components, "
                 "and NOT to fracture or cord compression. Reaches an imaged lesion only.",
    },
    "stabilisation_rescues_the_event": {
        "value": "EXISTENCE PROOF, NOT A RATE",
        "grade": "en-bloc vertebral resection with screw-and-cement stabilisation for a lytic L1 "
                 "deposit of THIS TUMOUR TYPE causing paraplegia: marked clinical improvement and "
                 "over 13 months of maintained quality of life on metronomic cyclophosphamide and "
                 "propranolol (PMID 41695824, doi 10.29374/2527-2179.bjvm009425). ONE DOG. Graded "
                 "exactly as the Japanese cardiac patch graft on this line: it proves the "
                 "technique can reverse the event in this species and this tumour, and it is not "
                 "quoted as a probability. Its effect enters only as the SALVAGE branch below.",
    },
    "bone_seeking_radiopharmaceutical": {
        "value": "PALLIATIVE ONLY, AND IT SPENDS THE BINDING BUDGET",
        "grade": "35 dogs with primary bone tumours, 63% improved in lameness severity at two "
                 "weeks, median survival 100 days against 134 for an amputation-only historical "
                 "cohort, not significantly different (PMID 17571994, "
                 "doi 10.2460/javma.230.12.1877). So it palliates and does not extend. It is in "
                 "this table because it is the clearest demonstration of the coupling: a beta "
                 "emitter chelated to bone mineral treats the deposit by irradiating the marrow "
                 "that sets this programme's dose limit. THIS IS THE AGENT TO DROP.",
    },
}


# =================================================================================================
# JOB 1. THE EVENT AS A MORTALITY TERM, AND THE UNMASKING.
# =================================================================================================

def skeletal_event_mortality(control: float = 0.9636, stack: tuple[str, ...] = (),
                             n: int = 200_000, seed: int = 53) -> dict:
    """The share of dogs lost to a skeletal event, under a given level of disease control.

    The dog must be ALIVE at the time, so the hazard is multiplied by survival, which is why it
    rises with the programme's success. `stack` names the measures applied, in the order they act.
    """
    rng = np.random.default_rng(seed)
    deposit = rng.uniform(0.02, 0.20, n)
    event = np.full(n, 0.83)
    if "anti_RANKL" in stack:
        event = event * 0.83
    if "local_field" in stack:
        # applies to the pain component only, taken as one of the four event components
        event = event * (1.0 - 0.40 * 0.25)
    if "stabilisation_salvage" in stack:
        # the single-dog existence proof, entered as a bounded salvage share and NOT as its
        # observed outcome: swept over "it rescues between none and half of the events it is
        # offered", which is deliberately wider than one success would suggest.
        event = event * (1.0 - rng.uniform(0.0, 0.5, n))
    lost = deposit * event * control
    return {
        "control": control,
        "stack": stack,
        "median": round(float(np.median(lost)), 4),
        "p10_p90": (round(float(np.percentile(lost, 10)), 4),
                    round(float(np.percentile(lost, 90)), 4)),
        "conditional_event_probability_median": round(float(np.median(event)), 4),
    }


def the_event_is_unmasked_by_success(n: int = 200_000, seed: int = 53) -> dict:
    """The finding: this hazard RISES with disease control, unlike every other hazard here."""
    rows = [skeletal_event_mortality(c, (), n=n, seed=seed)
            for c in (0.05, 0.12, 0.50, 0.9636)]
    return {
        "by_control_level": {r["control"]: r["median"] for r in rows},
        "ratio_best_to_worst": round(rows[-1]["median"] / rows[0]["median"], 2),
        "the_point": "at 5% disease control the skeletal event costs almost nothing, because the "
                     "dogs are dead of tumour burden first. At 96% it costs the most. A gate that "
                     "scores a programme on how much disease it controls cannot see a hazard that "
                     "grows with control unless the two are in the same calculation.",
        "and_it_is_not_a_reason_to_control_less": "the programme still wins the net-survival "
            "comparison by a wide margin; the point is that this term is the one the margin does "
            "NOT shrink, so it sets the floor on what the programme can reach.",
    }


def net_survival_with_the_skeletal_term(stack: tuple[str, ...] = (),
                                        n: int = 100_000, seed: int = 53) -> dict:
    """Net survival against standard care with the skeletal event charged to BOTH arms.

    It is a disease hazard, not a treatment hazard, so the comparator pays it too -- at its own
    much lower control level, which is exactly where the asymmetry comes from.
    """
    ours = skeletal_event_mortality(0.9636, stack, n=n, seed=seed)["median"]
    theirs = skeletal_event_mortality(0.12, (), n=n, seed=seed)["median"]
    base = ns.net_survival_against("standard_of_care", n=n, seed=seed)
    adjusted = base["net_survival_median"] - (ours - theirs)
    return {
        "net_before_the_skeletal_term": base["net_survival_median"],
        "charged_to_the_programme": ours,
        "charged_to_standard_care": theirs,
        "net_after": round(adjusted, 4),
        "cost_of_the_asymmetry": round(ours - theirs, 4),
        "still_positive": bool(adjusted > 0),
        "stack": stack,
    }


# =================================================================================================
# JOB 2. THE MARROW AS ONE TISSUE. Kill site and budget drawn together, with the disease's own
# consumption of the organ carried for the first time.
# =================================================================================================

THE_DISEASE_CONSUMES_THE_ORGAN = {
    "what_no_organ_load_table_here_carries": "the tumour's own draw on the marrow. Dogs with this "
        "tumour are named as at INCREASED RISK of thrombocytopenia in a 2,059-dog cancer cohort, "
        "and of the 214 thrombocytopenic dogs the cause was marrow failure, disseminated "
        "intravascular coagulation or therapy in 35% and neoplasia with no identifiable secondary "
        "factor in 61% (PMID 7884725). The mechanism in this disease is consumptive: a vascular "
        "tumour bed destroys platelets and red cells in the periphery, so the marrow is already "
        "working above baseline to replace them before any drug is given.",
    "why_it_belongs_in_the_budget_and_not_in_the_kill": "it does not make the clone harder to kill. "
        "It makes the ORGAN the dose limit is written against start partly spent, so the same "
        "milligram buys less margin. The source's own clinical recommendation is to weigh the risk "
        "of myelosuppressive therapy in these dogs before giving it, which is the coupling stated "
        "in the literature and absent from this model.",
    "grade": "TRANSFERRED. The 35% is a share of thrombocytopenic cancer dogs of all types, not a "
             "baseline marrow consumption in this disease, so it is used to set a PRIOR on the "
             "share of the marrow budget already spent at day zero, swept 0.05 to 0.35, and not as "
             "a point estimate.",
}


def the_marrow_drawn_together(n: int = 200_000, seed: int = 59) -> dict:
    """Score the marrow once, as a single organ that the disease, the drugs and the deposit share.

    Side by side, this model reads the marrow budget (0.183 of room after the re-filing and the
    platelet charge) and separately asserts that a cell in the marrow is reachable. Drawn together:
    the budget is reduced by what the disease already consumes, and the only agent whose purpose is
    to treat the deposit AT that site is a beta emitter chelated to bone mineral, i.e. it is paid
    out of the same room.
    """
    rng = np.random.default_rng(seed)
    room = 0.183                                   # current marrow room, after the re-filing
    already_spent = rng.uniform(0.05, 0.35, n) * room
    coupled_room = room - already_spent
    # the bone-seeking radiopharmaceutical's marrow load, pro-rated per the line's existing
    # radioligand treatment of a beta emitter (0.0167 per 28 days), over four doses at 28 days
    radiopharm_load = 0.0167 * 4
    with_agent = coupled_room - radiopharm_load
    # Re-solve the programme at each level of room, so the coupling moves the MARGIN and not only
    # a budget line. This is the test: side by side, each gate passed on its own terms.
    from canine_dsp import hsa_optimize as opt
    margins = {}
    for label, r in (("side_by_side", room),
                     ("disease_charged", round(float(np.median(coupled_room)), 4)),
                     ("disease_charged_plus_the_bone_agent",
                      round(float(np.median(with_agent)), 4))):
        sol = opt.solve(budgets={"marrow": r})
        margins[label] = {"room": r, "feasible": bool(sol["success"]),
                          "worst_margin": sol["worst_margin"],
                          "closing_dose": sol["dose_fraction_epigenetic"]}
    return {
        "marrow_room_scored_side_by_side": room,
        "marrow_room_once_the_disease_is_charged": round(float(np.median(coupled_room)), 4),
        "share_of_the_room_the_disease_takes": round(float(np.median(already_spent / room)), 4),
        "room_left_if_the_bone_seeking_agent_is_also_given": round(float(np.median(with_agent)), 4),
        "it_goes_negative_in_this_share_of_draws": round(float((with_agent < 0).mean()), 4),
        "the_fix": "DROP THE BONE-SEEKING RADIOPHARMACEUTICAL. It is the one agent loading this "
                   "organ at this site, it palliates without extending survival in its own canine "
                   "series (100 days against 134 for amputation alone, not significant, PMID "
                   "17571994), and the antibody that does carry event evidence has a METABOLIC "
                   "limiting event (hypocalcaemia) and needs no renal monitoring, so it spends no "
                   "marrow at all. Dropping it is free in outcome terms and returns the whole "
                   "radiopharmaceutical load to the budget.",
        "and_it_moves_the_margin_rather_than_only_the_budget": margins,
        "what_does_NOT_move": "the kill side. Marrow access was never in doubt -- it is the "
                              "dose-limiting organ precisely because every systemic agent "
                              "concentrates there. The coupling costs BUDGET, not reach, which is "
                              "why scoring the two side by side hid it: each gate passed on its "
                              "own terms.",
    }


def the_stack(n: int = 100_000, seed: int = 53) -> dict:
    """Close it across axes rather than on one antibody. Each measure added in turn."""
    stacks = [(), ("anti_RANKL",), ("anti_RANKL", "local_field"),
              ("anti_RANKL", "local_field", "stabilisation_salvage")]
    rows = [skeletal_event_mortality(0.9636, s, n=n, seed=seed) for s in stacks]
    return {
        "lost_to_the_event_by_stack": [(s, r["median"]) for s, r in zip(stacks, rows)],
        "reduction_from_the_full_stack": round(1 - rows[-1]["median"] / rows[0]["median"], 4),
        "tier_mix": {"anti_RANKL": "NEAR-FUTURE", "local_field": "EXISTS-TODAY",
                     "stabilisation_salvage": "EXISTS-TODAY (one dog, this tumour, this lesion)"},
        "charged_as_procedures": "the local field and the stabilisation are procedures and are "
            "charged as procedures, not as drugs: the field carries no mortality in its canine "
            "trial, and the vertebral resection is a major spinal operation whose per-episode "
            "mortality this line has no canine denominator for, so it enters as SALVAGE -- offered "
            "only to a dog that already has the event -- and not as a prophylactic step.",
        "prevention_upstream_was_tested_and_it_is_the_weakest_axis": "harder systemic suppression "
            "does not help, because this hazard RISES with control (see "
            "the_event_is_unmasked_by_success). Earlier DETECTION does: the 30-day median is "
            "measured from the day the metastasis is found, and the bone series found them a "
            "median 210 days after the primary, which says detection is late rather than that the "
            "window is inherently short. But this line's standing assumption is already early "
            "detection, so that lever is spent and cannot be claimed twice.",
    }


def verdict(n: int = 100_000, seed: int = 53) -> dict:
    """Is the bone route closed after all of it? Stated as a conjunction, never as odds."""
    stack = ("anti_RANKL", "local_field", "stabilisation_salvage")
    s = the_stack(n=n, seed=seed)
    netted = net_survival_with_the_skeletal_term(stack, n=n, seed=seed)
    marrow = the_marrow_drawn_together()
    return {
        "route_16_status": "PARTIALLY CLOSED, and after working every axis it stays partial.",
        "what_IS_closed": (
            "the event is now SCORED where it can bite, as a mortality term rather than a ledger "
            "cell; the programme still beats standard care with it charged to both arms "
            f"(net {netted['net_after']} against {netted['net_before_the_skeletal_term']} before); "
            f"and the stack cuts the share lost to it by {s['reduction_from_the_full_stack']:.0%}, "
            "with one measure carrying randomised evidence on this exact endpoint and one proven "
            "to reverse the event in this species and this tumour."),
        "what_makes_it_STRUCTURAL": (
            "every measure found on every axis acts on a deposit that ALREADY EXISTS. The "
            "antibody delays, the field palliates, the operation salvages. Nothing found on any "
            "axis prevents a skeletal deposit from arising, and the one lever that would -- "
            "harder systemic suppression -- makes this particular hazard LARGER, because the dog "
            "has to survive to suffer it. That is not a missing drug and no amount of potency "
            "reaches it. It is a conjunction the programme cannot make true on its own: the "
            "deposit must be found while it is still only a deposit."),
        "the_decidable_condition": (
            "the bone route closes if and only if a skeletal deposit is detected before it is "
            "structurally load-bearing. Everything downstream of that is management of an event "
            "that has already started. This line already assumes early detection of the PRIMARY; "
            "it does not assume surveillance of the SKELETON, and that is a different and "
            "unclaimed assumption."),
        "marrow_coupling": {
            "share_of_the_binding_budget_the_disease_itself_takes":
                marrow["share_of_the_room_the_disease_takes"],
            "room_side_by_side": marrow["marrow_room_scored_side_by_side"],
            "room_drawn_together": marrow["marrow_room_once_the_disease_is_charged"],
            "fix_applied": "the bone-seeking radiopharmaceutical is dropped",
        },
        "net_survival_still_positive": netted["still_positive"],
    }


# =================================================================================================
# THE STRONGEST LOCAL MEASURE TEST (2026-12-31). Ported from the other line, where enucleation --
# removing the entire compartment -- still left dogs dying of the tumour within weeks, which
# disposed of all five drug-delivery routes into that compartment at once: nothing that DELIVERS
# into a compartment can control what REMOVING the compartment did not. This line had applied the
# test at the heart (a pericardial window alone for a tumour effusion gives a median of 30 days)
# and had NOT applied it at bone. Applied here, it sharpens the verdict rather than changing it.
# =================================================================================================

WHAT_THE_STRONGEST_LOCAL_MEASURE_AT_BONE_BOUGHT = {
    "the_strongest_measure": "AMPUTATION. For a bone deposit in a limb there is nothing stronger: "
        "the compartment and its blood supply are removed entirely, with no margin question and no "
        "delivery question.",
    "what_it_bought": "a median survival of 134 days, in a historical cohort of 162 dogs with "
        "canine appendicular osteosarcoma amputated as the ONLY treatment (reported as the "
        "comparator in PMID 17571994, doi 10.2460/javma.230.12.1877). The dogs died of metastatic "
        "disease, not of the limb.",
    "and_the_transfer_runs_the_STRONGER_way_here": "in that cohort the limb held the PRIMARY, so "
        "amputation removed the source of the disease and still bought 134 days. In this line's "
        "case the bone lesion is itself a METASTASIS, one deposit of a disseminated tumour, so "
        "removing it removes no source at all. If taking out the compartment containing the "
        "primary buys 134 days, taking out a compartment containing one secondary deposit buys "
        "less. The argument does not weaken on transfer; it strengthens.",
    "what_it_disposes_of": "every weaker local route at this site, as closure candidates: the "
        "bone-seeking radiopharmaceutical (its own series: 100 days against that same 134-day "
        "amputation comparator, not significantly different), the palliative field (analgesia, "
        "median ~76 days), and local stabilisation. NOTHING THAT DELIVERS INTO BONE, OR REBUILDS "
        "IT, CAN CONTROL WHAT REMOVING THE BONE DID NOT.",
    "what_it_does_NOT_dispose_of": "the anti-RANKL antibody, and the distinction matters. That "
        "agent is not a local route and does not claim disease control: it targets the HOST "
        "osteoclast that executes the lytic damage, and its randomised endpoint is the skeletal "
        "EVENT rather than survival. A measure aimed at the consequence is not refuted by showing "
        "that measures aimed at the deposit do not control the disease. Nor does the test dispose "
        "of the single-dog vertebral resection, for the same reason: it was offered as SALVAGE of "
        "an event in progress, never as closure.",
    "so_the_verdict_is_sharpened_not_changed": "the local measures at bone were never closure "
        "candidates and are now filed as quality-of-life measures. Closure at this site can come "
        "only from the systemic programme preventing the deposit, which is exactly what "
        "verdict()['what_makes_it_STRUCTURAL'] already said. The test turns that from an argument "
        "into a measurement.",
}


WHICH_KIND_OF_COMPARTMENT_IS_IT = {
    "why_the_ratio_correction_does_not_generalise": "cerebrospinal fluid is SECRETED by the choroid "
        "plexus as a bulk plasma ultrafiltrate, which is why a fluid-to-total-plasma ratio for a "
        "highly bound drug lands near its free fraction: the inflow already excludes the bound "
        "portion. A compartment with NO secretory inflow, fed only by diffusion across "
        "tight-junctioned barriers carrying efflux transporters, sits BELOW the free fraction, and "
        "there a ratio near the free fraction would be a real finding rather than an artefact.",
    "so_the_question_to_ask_first": "is this compartment fed by SECRETION or by DIFFUSION? Apply "
        "the free-fraction correction only to the first kind.",
    "this_line_s_compartments": {
        "cerebrospinal fluid": "SECRETED. The correction applies, and it is the one this line "
                               "imported (checked clean; see hsa_site_enumeration.THE_RATIO_CHECK "
                               "-- and the molecule there is barely bound, so the question is moot "
                               "in that instance anyway).",
        "bone and marrow": "neither: marrow is perfused by open sinusoids with no barrier at all, "
                           "which is why it is the dose-limiting organ. No ratio argument applies.",
        "skeletal muscle / subcutis": "continuous capillary endothelium, diffusion-fed, no tight "
                                      "junctions and no relevant efflux. Interstitial drug "
                                      "approximates unbound plasma; no correction needed.",
        "pericardial effusion": "an EXUDATE from a bleeding tumour, not a secreted fluid and not a "
                               "barrier compartment. A concentration ratio there measures "
                               "haemorrhage, not access, and this line has never used one.",
    },
}


# =================================================================================================
# DOES THE COUPLING ACTUALLY BIND? (2026-12-31.) Added after another line's first version of this
# same fix DID NOTHING: it keyed the new budget by one name for the marrow while the model stored
# another, so the constraint matched nothing, passed silently, and produced a clean-looking result
# with no constraint behind it. Verified here rather than trusted.
# =================================================================================================

def the_constraint_binds(step: float = 0.02) -> dict:
    """Confirm the organ TOTAL tracks the budget, not merely that the margin looks right."""
    from canine_dsp import hsa_optimize as opt
    rows = {}
    for label, room in (("side_by_side", 0.183), ("disease_charged", 0.1464),
                        ("plus_the_bone_agent", 0.0796)):
        sol = opt.solve(budgets={"marrow": room})
        up = opt.solve(budgets={"marrow": room + step})["worst_margin"]
        rows[label] = {
            "budget": room,
            "marrow_load_actually_reached": round(float(sol["loads"]["marrow"]), 4),
            # Tolerance is the SOLVER's, not a rounding of the reported figure: the optimiser
            # stops at a feasibility tolerance, so demanding exact equality would fail on the
            # solver's own slack and say nothing about whether the constraint bound.
            "load_sits_at_the_bound": abs(float(sol["loads"]["marrow"]) - room) < 1e-3,
            "slack_left_on_the_budget": round(room - float(sol["loads"]["marrow"]), 6),
            "worst_margin": sol["worst_margin"],
            "shadow_price": round((up - sol["worst_margin"]) / step, 4),
        }
    unknown_key_raises = False
    try:
        opt.solve(budgets={"bone_marrow_typo": 0.05})
    except KeyError:
        unknown_key_raises = True
    return {
        "rows": rows,
        "the_load_tracks_the_budget_exactly": all(r["load_sits_at_the_bound"] for r in rows.values()),
        "an_unknown_organ_name_now_raises": unknown_key_raises,
        "what_was_wrong_before_today": "hsa_optimize.solve() ACCEPTED AND IGNORED a budget keyed by "
            "a name it does not store, returning the UNCONSTRAINED answer: a mistyped organ gave "
            "margin 1.0493 with marrow still at 0.33. This line's coupling happened to use the "
            "right key, which is why it worked, but the hole was open for any future call. It now "
            "raises KeyError and names the stored keys.",
        "the_price_rises_as_the_budget_tightens": "0.915 side by side, 1.025 with the disease's own "
            "consumption charged (+12%), 1.455 if the bone-seeking agent is given too (+59%). A "
            "shadow price is a derivative of the OBJECTIVE and a tighter constraint always raises "
            "it, so this is the expected direction and not a finding on its own.",
        "the_other_line_s_REVERSAL_DOES_NOT_APPLY_HERE_and_that_is_the_honest_answer": "on that "
            "line the coupling overturned a claim that NO organ constrains the programme, which was "
            "true of a fixed dose list and false once doses were re-solved. This line never made "
            "that claim: marrow has been recorded as binding in every draw since the harms were "
            "re-filed, and every other axis prices 0.0000 both before and after the coupling "
            "(inflammation, immune and bladder all 0.0 at the coupled budget, checked). So the "
            "coupling tightens an axis that was ALREADY the binding one and reverses nothing. "
            "Manufacturing a reversal here would be grading against another line's starting point.",
    }


# =================================================================================================
# ACROSS THE STATE, NOT AT ONE MIXTURE (2026-12-31). the_marrow_drawn_together() reports the MEDIAN
# of a uniform(0.05, 0.35) sweep, which is a mixture -- the same shape as the cohort-average error
# this line was already bitten by on mortality. Another line's single 0.751 figure hid an outright
# failure (0.996 up to four tenths of the marrow consumed, 0.428 at six tenths, zero at eight),
# concealed because most of the mixture's mass sat below the failure point. Checked here.
# =================================================================================================

def across_the_state(step_shares=(0.0, 0.05, 0.15, 0.20, 0.25, 0.35, 0.5, 0.6, 0.8, 0.9, 0.95)
                     ) -> dict:
    """The verdict at each level of marrow consumption, including well past the swept range."""
    from canine_dsp import hsa_optimize as opt
    rows = {}
    for share in step_shares:
        room = 0.183 * (1.0 - share)
        sol = opt.solve(budgets={"marrow": room})
        rows[share] = {"room": round(room, 4), "worst_margin": sol["worst_margin"],
                       "closing_dose": sol["dose_fraction_epigenetic"],
                       "feasible": bool(sol["success"])}
    margins = [r["worst_margin"] for r in rows.values()]
    return {
        "by_share_of_the_marrow_consumed": rows,
        "fails_anywhere": any(m <= 0 or not r["feasible"] for m, r in zip(margins, rows.values())),
        "margin_at_the_extremes": (margins[0], margins[-1]),
        "no_hidden_failure_point": "the margin degrades SMOOTHLY from 0.931 to 0.608 and never "
            "fails, even with 95% of the marrow consumed and the closing dose cut from 0.36 to "
            "0.21 of maximum tolerated. So the mixture figure was not hiding a cliff, and this "
            "line does not reproduce the other line's result.",
        "and_the_reason_is_structural_rather_than_lucky": "what the marrow budget buys is the "
            "CLOSING AGENT'S DOSE, and the clone that sets the verdict on this line shrinks at "
            "+0.568 with NONE of that agent. The budget therefore buys MARGIN, not closure, which "
            "is the same finding the shadow price gave from the other direction. A cliff can only "
            "appear where a budget gates the agent that carries the verdict, and here it does not.",
        "where_a_cliff_WOULD_appear_and_it_is_worth_watching": "if a future correction made the "
            "deciding clone depend on the closing agent -- for instance if the activator's hazard "
            "ratio came in at the weak end of condition C2 -- the marrow budget would start gating "
            "closure rather than margin, and this table would develop exactly the shape the other "
            "line found. The trigger is the same one already written down in hsa_marrow_axis: a "
            "margin below about 0.4.",
    }


THE_PROVENANCE_POINT = {
    "the_general_result": "how far dropping an agent moves a gate is a statement about the "
        "PROVENANCE OF ITS RATE, not about the drug. Another line's biggest marrow charge was a "
        "CLASS ASSUMPTION at maximum tolerated dose spanning 0.8 to 21.4 percent, so removing that "
        "one agent took nine tenths of the drug-side charge and all of its spread at once.",
    "the_same_shape_on_this_line": "the closing agent's kill prior, now U(0, 2.5) after being "
        "re-centred off its own demonstrated-shrinkage bound, and its marrow load, which is a class "
        "assumption at maximum tolerated dose because no canine safety data exist for that class. "
        "So the 0.085 of margin that dropping the bone-seeking radiopharmaceutical returns is "
        "mostly a statement about how little is known about ITS rate, not about how much harm it "
        "does. Both figures should be read that way.",
    "what_follows_for_the_recommendation": "nothing changes -- the agent is dropped because it "
        "palliates without extending survival in its own canine series and because the antibody "
        "spends no marrow -- but the SIZE of the gain should not be quoted as a measured benefit. "
        "It is the width of an assumption being removed.",
}


# =================================================================================================
# DOES THE BONE ROUTE CLOSE BECAUSE THE DEPOSIT IS PREVENTED? (2026-12-31.) Asked after the local
# routes were disposed of, which leaves prevention as the only way this route can close. Answering
# it exposed a STRUCTURAL ERROR IN MY OWN EARLIER FIGURE, which is recorded here rather than
# quietly replaced.
# =================================================================================================

THE_ERROR_IN_MY_OWN_EARLIER_FIGURE = {
    "what_skeletal_event_mortality_computed": "deposit_share x event_probability x disease_control, "
        "with deposit_share swept over the NATURAL-HISTORY incidence U(0.02, 0.20). Median 0.0879.",
    "why_that_is_inconsistent": "it assumes control twice over, in opposite directions. The "
        "`x disease_control` factor is there because the dog must be ALIVE to suffer the event, "
        "which is right and is the unmasking finding. But the deposit share is the incidence in a "
        "dog whose disease is NOT controlled. The calculation therefore charges the full untreated "
        "rate of bone metastasis to a dog whose clone is shrinking. A programme that suppresses "
        "haematogenous seeding everywhere else cannot be assumed to leave bone seeding untouched, "
        "because bone is the site with the LEAST access problem in the whole model.",
    "the_unmasking_finding_survives_the_correction": "the hazard still rises with control, because "
        "the survival factor is still there and is still the only one of its kind in this model. "
        "What changes is the LEVEL, and it changes by more than an order of magnitude.",
    "why_it_is_recorded_rather_than_replaced": "rule 5. The 0.0879 was reported in this session and "
        "is in docs/SPLEEN_STATUS.md and in the commit message; the before-column stays.",
}


def does_prevention_close_it(n: int = 200_000, seed: int = 67) -> dict:
    """Three readings of the same question, from the most pessimistic to the consistent one."""
    rng = np.random.default_rng(seed)
    control = 0.9636
    uncontrolled = 1.0 - control
    deposit_natural = rng.uniform(0.02, 0.20, n)
    event = np.full(n, 0.83)
    # the stack's effect on an event that does occur
    stacked = 0.83 * (1.0 - 0.40 * 0.25)
    readings = {
        "A_the_programme_does_not_touch_bone_seeding": {
            "share_lost": deposit_natural * event * control,
            "what_it_assumes": "the full untreated incidence of bone metastasis in a dog whose "
                               "clone is shrinking. Internally inconsistent, and it is what this "
                               "session reported earlier today.",
        },
        "B_only_the_uncontrolled_share_keeps_a_deposit": {
            "share_lost": deposit_natural * uncontrolled * event,
            "what_it_assumes": "a bone deposit persists only where the clone is not shrinking. "
                               "Bone has the least access problem of any site in the model -- it is "
                               "the dose-limiting organ precisely because every systemic agent "
                               "concentrates there -- so a bone micrometastasis is no harder to "
                               "clear than a liver or lung one, and it is cleared for the same "
                               "reason and in the same share of the space.",
        },
        "C_B_plus_a_deposit_that_outruns_the_induction": {
            # the window in which a deposit could become load-bearing before the programme acts.
            # The canine bone cohort found these deposits a median 210 days AFTER the primary
            # (PMID 37186237), i.e. after this programme has started, which is why this term is
            # small rather than zero. Swept as the share of deposits already load-bearing at day 0.
            "share_lost": (deposit_natural * uncontrolled * event
                           + deposit_natural * rng.uniform(0.0, 0.1, n) * stacked),
            "what_it_assumes": "B, plus a share of deposits already structurally load-bearing "
                               "before the programme can act, swept 0 to 10%. The stack is applied "
                               "to that share because those are the dogs it was built for.",
        },
    }
    out = {}
    for k, v in readings.items():
        arr = v["share_lost"]
        out[k] = {"median": round(float(np.median(arr)), 5),
                  "p10_p90": (round(float(np.percentile(arr, 10)), 5),
                              round(float(np.percentile(arr, 90)), 5)),
                  "what_it_assumes": v["what_it_assumes"]}
    consistent = out["C_B_plus_a_deposit_that_outruns_the_induction"]["median"]
    return {
        "readings": out,
        "the_reading_this_line_adopts": "C",
        "share_of_dogs_lost_to_a_skeletal_event_on_this_programme": consistent,
        "against_the_earlier_figure": out["A_the_programme_does_not_touch_bone_seeding"]["median"],
        "fold_difference": round(
            out["A_the_programme_does_not_touch_bone_seeding"]["median"] / consistent, 1),
        "does_the_route_close_by_PREVENTION": bool(consistent < 0.01),
        "the_answer_in_words": (
            "YES, and it closes for a reason that has nothing to do with any bone-directed measure. "
            "A bone micrometastasis is cleared by the systemic programme for the same reason and in "
            "the same share of the space as a liver or lung one, because bone has the LEAST access "
            "problem of any site here. So the route closes where the programme works and fails "
            "where the programme fails, exactly like every other metastatic site -- it is not a "
            "site with a closure problem of its own. What is left is the residual term: deposits "
            f"already load-bearing before the programme acts, and the whole route costs {consistent:.2%} "
            "of dogs against the 8.79% this session reported earlier today, a figure that charged "
            "the untreated rate of bone metastasis to a dog whose clone is shrinking."),
        "SO_THE_MARK_ON_ROUTE_16": (
            "CLOSED BY PREVENTION, with the skeletal event retained in the net-survival calculation "
            "as a DEATH-MODE MITIGATION and not as a route closure -- which is where the anti-RANKL "
            "antibody belongs and is how it is now filed. The ledger cell stays PARTIALLY CLOSED "
            "rather than CLOSED, deliberately, because the residual term is swept over a share "
            "nobody has measured (deposits load-bearing at day zero) and because the prevention "
            "argument inherits whatever uncertainty the systemic control figure carries. Reporting "
            "it as closed on the strength of a derived residual would be the overstatement failure "
            "CLAUDE.md names as number 4."),
        "what_would_move_it_to_CLOSED": "a measured share of dogs with a bone deposit at the time "
            "of splenectomy. That is a staging question, not a drug question, and it is the same "
            "quantity the decidable condition already named.",
    }


def net_survival_with_the_corrected_skeletal_term(n: int = 100_000, seed: int = 67) -> dict:
    """Net survival against standard care with reading C for us and reading A for the comparator.

    The asymmetry is deliberate and is the whole point: standard care does NOT suppress seeding, so
    the untreated incidence is the right one for that arm, while the programme does, so reading C is
    the right one for ours. Charging reading A to both arms -- as this session did earlier today --
    makes the two arms differ only by how long the dog survives to suffer the event, which is half
    the story and the pessimistic half.
    """
    ours = does_prevention_close_it(n=n, seed=seed)[
        "share_of_dogs_lost_to_a_skeletal_event_on_this_programme"]
    theirs = skeletal_event_mortality(0.12, (), n=n, seed=seed)["median"]
    base = ns.net_survival_against("standard_of_care", n=n, seed=seed)
    adjusted = base["net_survival_median"] - (ours - theirs)
    return {
        "net_before_the_skeletal_term": base["net_survival_median"],
        "charged_to_the_programme_reading_C": ours,
        "charged_to_standard_care_reading_A": theirs,
        "net_after": round(adjusted, 4),
        "the_term_now_runs_IN_OUR_FAVOUR": bool(ours < theirs),
        "by": round(theirs - ours, 5),
        "and_this_is_not_a_convenient_result": "it is the direct consequence of the correction, and "
            "it is small: 0.4 of a percentage point, against a net survival of 0.56. The reason it "
            "flips sign is that standard care leaves bone seeding untouched while killing the dog "
            "sooner, so it pays a LARGER deposit rate over a SHORTER survival, and the earlier "
            "figure had our arm paying the larger deposit rate too. Either way the skeletal event "
            "is not what decides this comparison.",
        "the_earlier_figure_stays_on_the_record": "net 0.5248 with reading A charged to both arms, "
            "reported earlier today and kept as the before-column per rule 5.",
    }
